"""Define API request and response models for DocMind."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class WorkspaceCreate(BaseModel):
    """Accept workspace creation details."""

    name: str = Field(min_length=1, max_length=120)


class MemberChange(BaseModel):
    """Accept a member identity and role."""

    user_id: str = Field(min_length=1, alias="userId")
    role: Literal["OWNER", "ADMIN", "MEMBER", "VIEWER"] = "MEMBER"


class RoleChange(BaseModel):
    """Accept a replacement membership role."""

    role: Literal["OWNER", "ADMIN", "MEMBER", "VIEWER"]


class QueryRequest(BaseModel):
    """Accept a workspace-scoped RAG query."""

    workspace_id: str = Field(alias="workspaceId")
    question: str = Field(min_length=1, max_length=4000)
    conversation_id: str | None = Field(default=None, alias="conversationId")
    document_ids: list[str] | None = Field(default=None, alias="documentIds")


class FeedbackRequest(BaseModel):
    """Accept a rating for an assistant message."""

    rating: Literal["up", "down"]
    comment: str | None = Field(default=None, max_length=1000)


class DocumentSummary(BaseModel):
    """Return public document metadata."""

    document_id: str = Field(alias="documentId")
    filename: str
    status: str
    pages: int | None = None
    chunk_count: int = Field(alias="chunkCount")
    created_at: datetime = Field(alias="createdAt")
