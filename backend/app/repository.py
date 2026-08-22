"""Provide a deterministic in-memory persistence boundary for DocMind."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from .ingestion import TextChunk


def now() -> datetime:
    """Return the current UTC timestamp.

    Returns:
        A timezone-aware timestamp.
    """
    return datetime.now(timezone.utc)


@dataclass
class Workspace:
    """Store workspace metadata and member roles."""

    workspace_id: str
    name: str
    members: dict[str, str]
    created_at: datetime = field(default_factory=now)


@dataclass
class Document:
    """Store an uploaded document and deterministic ingestion output."""

    document_id: str
    workspace_id: str
    filename: str
    mime: str
    payload: bytes
    uploaded_by: str
    status: str = "PROCESSING"
    chunks: list["StoredChunk"] = field(default_factory=list)
    created_at: datetime = field(default_factory=now)


@dataclass
class StoredChunk:
    """Associate a text chunk with its document and tenant."""

    chunk_id: str
    document_id: str
    workspace_id: str
    text: str
    offset_start: int
    offset_end: int
    token_count: int


@dataclass
class Message:
    """Store a conversation message and optional evaluation feedback."""

    message_id: str
    role: str
    content: str
    citations: list[dict]
    created_at: datetime = field(default_factory=now)
    feedback: dict | None = None


@dataclass
class Conversation:
    """Store a user-owned conversation thread within a workspace."""

    conversation_id: str
    workspace_id: str
    user_id: str
    title: str
    messages: list[Message] = field(default_factory=list)
    updated_at: datetime = field(default_factory=now)


@dataclass
class UsageEvent:
    """Store deterministic per-request token usage."""

    workspace_id: str
    user_id: str
    prompt_tokens: int
    completion_tokens: int
    embedding_tokens: int
    created_at: datetime = field(default_factory=now)


class InMemoryRepository:
    """Maintain deterministic tenant-scoped domain state for local execution."""

    def __init__(self) -> None:
        """Initialize empty state collections."""
        self.workspaces: dict[str, Workspace] = {}
        self.documents: dict[str, Document] = {}
        self.conversations: dict[str, Conversation] = {}
        self.usage_events: list[UsageEvent] = []

    def create_workspace(self, name: str, owner_id: str) -> Workspace:
        """Create a workspace with the caller as owner.

        Args:
            name: Human-readable workspace name.
            owner_id: Authenticated creator identity.

        Returns:
            Newly persisted workspace.
        """
        workspace = Workspace(str(uuid4()), name, {owner_id: "OWNER"})
        self.workspaces[workspace.workspace_id] = workspace
        return workspace

    def require_member(self, workspace_id: str, user_id: str, admin: bool = False) -> Workspace:
        """Resolve membership and optionally require an administrative role.

        Args:
            workspace_id: Requested tenant identifier.
            user_id: Authenticated caller identity.
            admin: Whether member role must be owner or admin.

        Returns:
            Authorized workspace.

        Raises:
            KeyError: If the workspace is absent.
            PermissionError: If caller lacks membership or required role.
        """
        workspace = self.workspaces.get(workspace_id)
        if workspace is None:
            raise KeyError(workspace_id)
        role = workspace.members.get(user_id)
        if role is None or (admin and role not in {"OWNER", "ADMIN"}):
            raise PermissionError(workspace_id)
        return workspace

    def add_document(self, workspace_id: str, filename: str, mime: str, payload: bytes, user_id: str, chunks: list[TextChunk]) -> Document:
        """Persist a synchronously processed text document.

        Args:
            workspace_id: Authorized tenant identifier.
            filename: Original upload name.
            mime: Upload media type.
            payload: Original bytes.
            user_id: Uploading user identity.
            chunks: Extracted chunks to store.

        Returns:
            Ready document with tenant-scoped chunks.
        """
        document = Document(str(uuid4()), workspace_id, filename, mime, payload, user_id)
        document.chunks = [StoredChunk(str(uuid4()), document.document_id, workspace_id, item.text, item.offset_start, item.offset_end, item.token_count) for item in chunks]
        document.status = "READY"
        self.documents[document.document_id] = document
        return document

    def retrieve(self, workspace_id: str, question: str, document_ids: list[str] | None) -> list[StoredChunk]:
        """Return tenant-scoped chunks ranked by deterministic lexical overlap.

        Args:
            workspace_id: Authorized tenant identifier.
            question: Natural-language question.
            document_ids: Optional caller-selected documents within the tenant.

        Returns:
            Relevant chunks ordered by overlap score.
        """
        terms = set(question.lower().split())
        candidates = [chunk for document in self.documents.values() if document.workspace_id == workspace_id and document.status == "READY" and (document_ids is None or document.document_id in document_ids) for chunk in document.chunks]
        scored = [(len(terms.intersection(chunk.text.lower().split())), chunk) for chunk in candidates]
        return [chunk for score, chunk in sorted(scored, key=lambda item: (-item[0], item[1].chunk_id)) if score > 0][:8]

    def delete_document(self, document_id: str) -> None:
        """Hard-delete a document and its embedded chunks.

        Args:
            document_id: Existing document identifier.
        """
        del self.documents[document_id]

    def get_or_create_conversation(self, workspace_id: str, user_id: str, conversation_id: str | None, question: str) -> Conversation:
        """Resolve an owned thread or create a new thread for a question.

        Args:
            workspace_id: Authorized tenant identifier.
            user_id: Authenticated caller identity.
            conversation_id: Optional existing thread identifier.
            question: First question used for a title.

        Returns:
            Caller-owned conversation.

        Raises:
            KeyError: If the requested conversation is absent.
            PermissionError: If its tenant or owner differs.
        """
        if conversation_id is None:
            conversation = Conversation(str(uuid4()), workspace_id, user_id, question[:80])
            self.conversations[conversation.conversation_id] = conversation
            return conversation
        conversation = self.conversations.get(conversation_id)
        if conversation is None:
            raise KeyError(conversation_id)
        if conversation.workspace_id != workspace_id or conversation.user_id != user_id:
            raise PermissionError(conversation_id)
        return conversation
