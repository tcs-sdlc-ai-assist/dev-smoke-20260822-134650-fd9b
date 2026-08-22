"""Expose the DocMind FastAPI application and LLD-compatible routes."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator
from datetime import datetime
from typing import Annotated
from uuid import uuid4

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, Query, UploadFile
from fastapi.responses import Response, StreamingResponse

from .ingestion import chunk_text, extract_text
from .models import FeedbackRequest, MemberChange, QueryRequest, RoleChange, WorkspaceCreate
from .prompting import build_prompt
from .repository import InMemoryRepository, Message, StoredChunk, UsageEvent

repository = InMemoryRepository()


def current_user(x_user_id: Annotated[str | None, Header()] = None) -> str:
    """Authenticate the development caller from the required user header.

    Args:
        x_user_id: Caller identity supplied by the BFF or test client.

    Returns:
        Authenticated user identifier.

    Raises:
        HTTPException: If the identity header is missing.
    """
    if not x_user_id:
        raise HTTPException(401, "X-User-Id header is required.")
    return x_user_id


def authorize(workspace_id: str, user_id: str, admin: bool = False) -> None:
    """Enforce workspace membership without trusting a client tenant claim.

    Args:
        workspace_id: Tenant identifier from the route or body.
        user_id: Authenticated identity.
        admin: Whether elevated membership is required.

    Raises:
        HTTPException: If workspace is absent or caller lacks permission.
    """
    try:
        repository.require_member(workspace_id, user_id, admin)
    except KeyError as error:
        raise HTTPException(404, "Workspace not found.") from error
    except PermissionError as error:
        raise HTTPException(403, "Workspace membership is required.") from error


def sse(event: str, payload: dict) -> str:
    """Serialize a server-sent event frame.

    Args:
        event: Event name.
        payload: JSON-serializable frame content.

    Returns:
        Properly separated SSE frame.
    """
    return f"event: {event}\ndata: {json.dumps(payload)}\n\n"


async def answer_events(request: QueryRequest, user_id: str) -> AsyncIterator[str]:
    """Stream a deterministic grounded answer and record thread and usage state.

    Args:
        request: Authorized RAG query input.
        user_id: Authenticated caller identity.

    Yields:
        SSE frames for tokens, citations, and completion.
    """
    chunks = repository.retrieve(request.workspace_id, request.question, request.document_ids)
    if not chunks:
        yield sse("error", {"error": "RETRIEVAL_TOO_WEAK", "message": "No sufficiently relevant sources found for this question."})
        return
    build_prompt(request.question, chunks)
    answer = f"Based on the connected documents: {chunks[0].text}"
    for token in answer.split(" "):
        yield sse("token", {"token": token if token == answer.split(" ")[0] else f" {token}"})
    citations = [{"chunkId": chunk.chunk_id, "documentId": chunk.document_id, "page": None, "snippet": chunk.text[:200]} for chunk in chunks]
    yield sse("citations", {"citations": citations})
    try:
        conversation = repository.get_or_create_conversation(request.workspace_id, user_id, request.conversation_id, request.question)
    except (KeyError, PermissionError):
        yield sse("error", {"error": "CONVERSATION_FORBIDDEN", "message": "Conversation is unavailable."})
        return
    conversation.messages.extend([Message(str(uuid4()), "user", request.question, []), Message(str(uuid4()), "assistant", answer, citations)])
    conversation.updated_at = datetime.now(conversation.updated_at.tzinfo)
    assistant = conversation.messages[-1]
    repository.usage_events.append(UsageEvent(request.workspace_id, user_id, len(request.question.split()), len(answer.split()), 0))
    yield sse("done", {"messageId": assistant.message_id, "conversationId": conversation.conversation_id, "tokenUsage": {"promptTokens": len(request.question.split()), "completionTokens": len(answer.split())}})


def create_app() -> FastAPI:
    """Create the versioned DocMind API application.

    Returns:
        Configured FastAPI application.
    """
    app = FastAPI(title="DocMind API")

    @app.post("/api/v1/workspaces", status_code=201)
    def create_workspace(body: WorkspaceCreate, user_id: str = Depends(current_user)) -> dict:
        """Create a workspace for the authenticated user."""
        workspace = repository.create_workspace(body.name, user_id)
        return {"workspaceId": workspace.workspace_id, "name": workspace.name, "role": "OWNER"}

    @app.get("/api/v1/workspaces")
    def list_workspaces(user_id: str = Depends(current_user)) -> dict:
        """List only workspaces to which the caller belongs."""
        return {"items": [{"workspaceId": item.workspace_id, "name": item.name, "role": item.members[user_id]} for item in repository.workspaces.values() if user_id in item.members]}

    @app.get("/api/v1/workspaces/{workspace_id}/members")
    def list_members(workspace_id: str, user_id: str = Depends(current_user)) -> dict:
        """List members after verifying caller membership."""
        authorize(workspace_id, user_id)
        return {"items": [{"userId": member_id, "role": role} for member_id, role in repository.workspaces[workspace_id].members.items()]}

    @app.post("/api/v1/workspaces/{workspace_id}/members", status_code=201)
    def add_member(workspace_id: str, body: MemberChange, user_id: str = Depends(current_user)) -> dict:
        """Add a member when the caller administers the workspace."""
        authorize(workspace_id, user_id, admin=True)
        repository.workspaces[workspace_id].members[body.user_id] = body.role
        return {"userId": body.user_id, "role": body.role}

    @app.patch("/api/v1/workspaces/{workspace_id}/members/{member_id}")
    def update_member(workspace_id: str, member_id: str, body: RoleChange, user_id: str = Depends(current_user)) -> dict:
        """Replace a member role when the caller administers the workspace."""
        authorize(workspace_id, user_id, admin=True)
        if member_id not in repository.workspaces[workspace_id].members:
            raise HTTPException(404, "Member not found.")
        repository.workspaces[workspace_id].members[member_id] = body.role
        return {"userId": member_id, "role": body.role}

    @app.delete("/api/v1/workspaces/{workspace_id}/members/{member_id}", status_code=204)
    def remove_member(workspace_id: str, member_id: str, user_id: str = Depends(current_user)) -> Response:
        """Remove a member when the caller administers the workspace."""
        authorize(workspace_id, user_id, admin=True)
        repository.workspaces[workspace_id].members.pop(member_id, None)
        return Response(status_code=204)

    @app.post("/api/v1/documents", status_code=202)
    async def upload_document(workspace_id: Annotated[str, Form(alias="workspaceId")], file: Annotated[UploadFile, File()], user_id: str = Depends(current_user)) -> dict:
        """Upload and deterministically ingest a text-like document."""
        authorize(workspace_id, user_id)
        payload = await file.read()
        try:
            chunks = chunk_text(extract_text(payload, file.content_type or "application/octet-stream"))
        except ValueError as error:
            raise HTTPException(422, str(error)) from error
        document = repository.add_document(workspace_id, file.filename or "upload.txt", file.content_type or "application/octet-stream", payload, user_id, chunks)
        repository.usage_events.append(UsageEvent(workspace_id, user_id, 0, 0, sum(item.token_count for item in chunks)))
        return {"documentId": document.document_id, "filename": document.filename, "status": document.status}

    @app.get("/api/v1/documents")
    def list_documents(workspace_id: str = Query(alias="workspaceId"), status: str | None = None, page: int = 1, size: int = 20, user_id: str = Depends(current_user)) -> dict:
        """List only documents belonging to an authorized workspace."""
        authorize(workspace_id, user_id)
        items = [item for item in repository.documents.values() if item.workspace_id == workspace_id and (status is None or item.status == status)]
        return {"items": [{"documentId": item.document_id, "filename": item.filename, "status": item.status, "pages": None, "chunkCount": len(item.chunks), "createdAt": item.created_at.isoformat()} for item in items[(page - 1) * size:page * size]], "page": page, "size": size, "total": len(items)}

    @app.delete("/api/v1/documents/{document_id}", status_code=204)
    def delete_document(document_id: str, user_id: str = Depends(current_user)) -> Response:
        """Hard-delete an authorized workspace document."""
        document = repository.documents.get(document_id)
        if document is None:
            raise HTTPException(404, "Document not found.")
        authorize(document.workspace_id, user_id)
        repository.delete_document(document_id)
        return Response(status_code=204)

    @app.post("/api/v1/documents/{document_id}/reindex", status_code=202)
    def reindex_document(document_id: str, user_id: str = Depends(current_user)) -> dict:
        """Rebuild deterministic chunks for an authorized document."""
        document = repository.documents.get(document_id)
        if document is None:
            raise HTTPException(404, "Document not found.")
        authorize(document.workspace_id, user_id)
        extracted = chunk_text(extract_text(document.payload, document.mime))
        document.chunks = [
            StoredChunk(str(uuid4()), document.document_id, document.workspace_id, item.text, item.offset_start, item.offset_end, item.token_count)
            for item in extracted
        ]
        document.status = "READY"
        return {"documentId": document.document_id, "status": document.status}

    @app.post("/api/v1/query")
    async def query(body: QueryRequest, user_id: str = Depends(current_user)) -> StreamingResponse:
        """Stream a tenant-scoped deterministic grounded response through SSE."""
        authorize(body.workspace_id, user_id)
        return StreamingResponse(answer_events(body, user_id), media_type="text/event-stream")

    @app.get("/api/v1/conversations")
    def list_conversations(workspace_id: str = Query(alias="workspaceId"), page: int = 1, size: int = 20, user_id: str = Depends(current_user)) -> dict:
        """List only caller-owned threads in an authorized workspace."""
        authorize(workspace_id, user_id)
        items = [item for item in repository.conversations.values() if item.workspace_id == workspace_id and item.user_id == user_id]
        return {"items": [{"conversationId": item.conversation_id, "title": item.title, "updatedAt": item.updated_at.isoformat()} for item in items[(page - 1) * size:page * size]], "page": page, "size": size, "total": len(items)}

    @app.get("/api/v1/conversations/{conversation_id}")
    def get_conversation(conversation_id: str, user_id: str = Depends(current_user)) -> dict:
        """Return a caller-owned conversation and its citations."""
        conversation = repository.conversations.get(conversation_id)
        if conversation is None or conversation.user_id != user_id:
            raise HTTPException(404, "Conversation not found.")
        authorize(conversation.workspace_id, user_id)
        return {"conversationId": conversation.conversation_id, "workspaceId": conversation.workspace_id, "messages": [{"messageId": message.message_id, "role": message.role, "content": message.content, "citations": message.citations, "feedback": message.feedback} for message in conversation.messages]}

    @app.delete("/api/v1/conversations/{conversation_id}", status_code=204)
    def delete_conversation(conversation_id: str, user_id: str = Depends(current_user)) -> Response:
        """Delete a caller-owned conversation after tenant authorization."""
        conversation = repository.conversations.get(conversation_id)
        if conversation is None or conversation.user_id != user_id:
            raise HTTPException(404, "Conversation not found.")
        authorize(conversation.workspace_id, user_id)
        del repository.conversations[conversation_id]
        return Response(status_code=204)

    @app.post("/api/v1/messages/{message_id}/feedback")
    def submit_feedback(message_id: str, body: FeedbackRequest, user_id: str = Depends(current_user)) -> dict:
        """Record feedback only for the caller's assistant message."""
        for conversation in repository.conversations.values():
            if conversation.user_id == user_id:
                for message in conversation.messages:
                    if message.message_id == message_id:
                        message.feedback = {"rating": body.rating, "comment": body.comment}
                        return {"messageId": message_id, "feedback": message.feedback}
        raise HTTPException(404, "Message not found.")

    @app.get("/api/v1/workspaces/{workspace_id}/usage")
    def usage(workspace_id: str, user_id: str = Depends(current_user)) -> dict:
        """Aggregate authorized workspace usage events."""
        authorize(workspace_id, user_id)
        events = [item for item in repository.usage_events if item.workspace_id == workspace_id]
        return {"promptTokens": sum(item.prompt_tokens for item in events), "completionTokens": sum(item.completion_tokens for item in events), "embeddingTokens": sum(item.embedding_tokens for item in events), "queryCount": sum(1 for item in events if item.completion_tokens), "costEstimateUsd": 0.0}

    return app


app = create_app()
