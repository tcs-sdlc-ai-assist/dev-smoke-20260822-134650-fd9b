# Codebase Architectural Report

> **Auto-generated** by graphify knowledge graph analysis  
> **Purpose**: Dependency map, connection analysis, subsystem breakdown, and quality hotspots.

---

## 1. Executive Summary

- **Total Components**: `53`
- **Total Connections**: `162`
- **Subsystem Modules**: `9`
- **Dependency Types**: `9`

**Key Architectural Hubs:**

| # | Component | File | Type | Connections |
|---|-----------|------|------|-------------|
| 1 | `main.py` | `backend/app/main.py` | file | 25 |
| 2 | `test_backend.py` | `backend/tests/test_backend.py` | file | 16 |
| 3 | `repository.py` | `backend/app/repository.py` | file | 14 |
| 4 | `TextChunk` | `backend/app/ingestion.py` | class | 12 |
| 5 | `InMemoryRepository` | `backend/app/repository.py` | class | 11 |
| 6 | `models.py` | `backend/app/models.py` | file | 9 |
| 7 | `StoredChunk` | `backend/app/repository.py` | class | 9 |
| 8 | `ingestion.py` | `backend/app/ingestion.py` | file | 7 |

---

## 2. Dependency & Connection Analysis

### Relationship Types

| Relationship | Count | Share |
|-------------|-------|-------|
| `rationale_for` | 46 | 28% |
| `contains` | 31 | 19% |
| `references` | 20 | 12% |
| `imports` | 16 | 10% |
| `calls` | 16 | 10% |
| `imports_from` | 13 | 8% |
| `uses` | 7 | 4% |
| `method` | 7 | 4% |
| `inherits` | 6 | 4% |

### Hub Dependency Diagram

```mermaid
flowchart TD
    backend_app_main["main.py"]
    backend_tests_test_backend["test_backend.py"]
    backend_app_repository["repository.py"]
    backend_app_ingestion_textchunk["TextChunk"]
    backend_app_repository_inmemoryrepository["InMemoryRepository"]
    backend_app_models["models.py"]
    backend_app_repository_storedchunk["StoredChunk"]
    backend_app_ingestion["ingestion.py"]
    backend_app_ingestion <--> backend_app_ingestion_textchunk
    backend_app_ingestion <--> backend_app_main
    backend_app_ingestion <--> backend_app_repository
    backend_app_ingestion <--> backend_tests_test_backend
    backend_app_ingestion_textchunk <--> backend_app_repository
    backend_app_ingestion_textchunk <--> backend_app_repository_inmemoryrepository
    backend_app_ingestion_textchunk <--> backend_app_repository_storedchunk
    backend_app_main <--> backend_app_models
    backend_app_main <--> backend_app_repository
    backend_app_main <--> backend_app_repository_inmemoryrepository
    backend_app_main <--> backend_app_repository_storedchunk
    backend_app_main <--> backend_tests_test_backend
    backend_app_repository <--> backend_app_repository_inmemoryrepository
    backend_app_repository <--> backend_app_repository_storedchunk
    backend_app_repository <--> backend_tests_test_backend
    backend_app_repository_storedchunk <--> backend_tests_test_backend
```

### Most Connected Pairs

| Component A | Component B | Shared Connections |
|-------------|-------------|-------------------|
| `Provide the DocMind FastAPI backend package.` | `app/__init__.py` | 1 |
| `chunk_text()` | `ingestion.py` | 1 |
| `extract_text()` | `ingestion.py` | 1 |
| `TextChunk` | `ingestion.py` | 1 |
| `Implement deterministic document extraction and overlapping chunking.` | `ingestion.py` | 1 |
| `ingestion.py` | `main.py` | 1 |
| `ingestion.py` | `repository.py` | 1 |
| `ingestion.py` | `test_backend.py` | 1 |
| `TextChunk` | `chunk_text()` | 1 |
| `Represent an extracted span with source offsets.` | `TextChunk` | 1 |

---

## 3. Subsystem & Module Breakdown

### 3.1 backend
**Nodes**: `12`  
**Files**: `backend/app/ingestion.py`, `backend/app/main.py`, `backend/app/prompting.py`, `backend/app/repository.py`, `backend/tests/test_backend.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `main.py` | file | `backend/app/main.py` | 25 |
| `StoredChunk` | class | `backend/app/repository.py` | 9 |
| `answer_events()` | method | `backend/app/main.py` | 7 |
| `create_app()` | method | `backend/app/main.py` | 7 |
| `build_prompt()` | method | `backend/app/prompting.py` | 6 |
| `UsageEvent` | class | `backend/app/repository.py` | 6 |
| `extract_text()` | method | `backend/app/ingestion.py` | 4 |
| `prompting.py` | file | `backend/app/prompting.py` | 4 |
| `test_prompt_defense_labels_document_as_untrusted_data()` | method | `backend/tests/test_backend.py` | 4 |
| `sse()` | method | `backend/app/main.py` | 3 |

**External dependencies:** `test_backend.py` (5), `repository.py` (3), `ingestion.py` (2), `TextChunk` (2), `chunk_text()` (2)


### 3.2 backend/app
**Nodes**: `10`  
**Files**: `backend/app/ingestion.py`, `backend/app/repository.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `repository.py` | file | `backend/app/repository.py` | 14 |
| `TextChunk` | class | `backend/app/ingestion.py` | 12 |
| `ingestion.py` | file | `backend/app/ingestion.py` | 7 |
| `Message` | class | `backend/app/repository.py` | 5 |
| `.add_document()` | method | `backend/app/repository.py` | 5 |
| `datetime` | function | `` | 4 |
| `Document` | class | `backend/app/repository.py` | 4 |
| `Conversation` | class | `backend/app/repository.py` | 4 |
| `now()` | method | `backend/app/repository.py` | 3 |
| `.get_or_create_conversation()` | method | `backend/app/repository.py` | 3 |

**External dependencies:** `main.py` (4), `InMemoryRepository` (4), `StoredChunk` (3), `chunk_text()` (2), `test_backend.py` (2)


### 3.3 backend/tests/test_backend.py
**Nodes**: `10`  
**Files**: `backend/tests/test_backend.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `test_backend.py` | file | `backend/tests/test_backend.py` | 16 |
| `test_api_success_feedback_and_usage()` | method | `backend/tests/test_backend.py` | 6 |
| `test_tenant_isolation_blocks_documents_and_query()` | method | `backend/tests/test_backend.py` | 6 |
| `AsyncClient` | class | `` | 5 |
| `create_workspace()` | method | `backend/tests/test_backend.py` | 5 |
| `upload()` | method | `backend/tests/test_backend.py` | 5 |
| `client()` | method | `backend/tests/test_backend.py` | 4 |
| `reset_repository()` | method | `backend/tests/test_backend.py` | 3 |
| `fixture` | function | `` | 2 |
| `anyio` | function | `` | 2 |

**External dependencies:** `ingestion.py` (1), `chunk_text()` (1), `main.py` (1), `prompting.py` (1), `build_prompt()` (1)


### 3.4 backend/app/models.py
**Nodes**: `8`  
**Files**: `backend/app/models.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `models.py` | file | `backend/app/models.py` | 9 |
| `BaseModel` | class | `` | 6 |
| `QueryRequest` | class | `backend/app/models.py` | 5 |
| `WorkspaceCreate` | class | `backend/app/models.py` | 4 |
| `MemberChange` | class | `backend/app/models.py` | 4 |
| `RoleChange` | class | `backend/app/models.py` | 4 |
| `FeedbackRequest` | class | `backend/app/models.py` | 4 |
| `DocumentSummary` | class | `backend/app/models.py` | 3 |

**External dependencies:** `main.py` (6), `answer_events()` (1), `datetime` (1), `Define API request and response models for DocMind.` (1), `Accept workspace creation details.` (1)


### 3.5 backend/app/repository.py
**Nodes**: `7`  
**Files**: `backend/app/repository.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `InMemoryRepository` | class | `backend/app/repository.py` | 11 |
| `Workspace` | class | `backend/app/repository.py` | 5 |
| `.create_workspace()` | method | `backend/app/repository.py` | 3 |
| `.require_member()` | method | `backend/app/repository.py` | 3 |
| `.retrieve()` | method | `backend/app/repository.py` | 3 |
| `.__init__()` | method | `backend/app/repository.py` | 2 |
| `.delete_document()` | method | `backend/app/repository.py` | 2 |

**External dependencies:** `TextChunk` (2), `repository.py` (2), `main.py` (1), `Store workspace metadata and member roles.` (1), `StoredChunk` (1)


### 3.6 backend
**Nodes**: `2`  
**Files**: `backend/app/ingestion.py`, `backend/tests/test_backend.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `chunk_text()` | method | `backend/app/ingestion.py` | 7 |
| `test_chunking_preserves_overlap()` | method | `backend/tests/test_backend.py` | 3 |

**External dependencies:** `test_backend.py` (2), `ingestion.py` (1), `TextChunk` (1), `Split text into deterministic overlapping whitespace-token chunks. Args: text:…` (1), `main.py` (1)


### 3.7 backend/app/main.py
**Nodes**: `2`  
**Files**: `backend/app/main.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `current_user()` | method | `backend/app/main.py` | 3 |
| `Header` | class | `` | 1 |

**External dependencies:** `main.py` (1), `Authenticate the development caller from the required user header. Args:…` (1)


### 3.8 backend/app/__init__.py
**Nodes**: `1`  
**Files**: `backend/app/__init__.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `app/__init__.py` | file | `backend/app/__init__.py` | 1 |

**External dependencies:** `Provide the DocMind FastAPI backend package.` (1)


### 3.9 backend/tests/__init__.py
**Nodes**: `1`  
**Files**: `backend/tests/__init__.py`

| Component | Type | File | Connections |
|-----------|------|------|-------------|
| `tests/__init__.py` | file | `backend/tests/__init__.py` | 1 |

**External dependencies:** `Contain DocMind backend tests.` (1)


---

## 4. API Reference

Public classes and functions by subsystem.

### backend

| Name | Type | File | Connections |
|------|------|------|-------------|
| `StoredChunk` | class | `backend/app/repository.py` | 9 |
| `UsageEvent` | class | `backend/app/repository.py` | 6 |
| `FastAPI` | class | `` | 2 |

### backend/app

| Name | Type | File | Connections |
|------|------|------|-------------|
| `TextChunk` | class | `backend/app/ingestion.py` | 12 |
| `Message` | class | `backend/app/repository.py` | 5 |
| `datetime` | function | `` | 4 |
| `Document` | class | `backend/app/repository.py` | 4 |
| `Conversation` | class | `backend/app/repository.py` | 4 |

### backend/tests/test_backend.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `AsyncClient` | class | `` | 5 |
| `fixture` | function | `` | 2 |
| `anyio` | function | `` | 2 |

### backend/app/models.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `BaseModel` | class | `` | 6 |
| `QueryRequest` | class | `backend/app/models.py` | 5 |
| `WorkspaceCreate` | class | `backend/app/models.py` | 4 |
| `MemberChange` | class | `backend/app/models.py` | 4 |
| `RoleChange` | class | `backend/app/models.py` | 4 |
| `FeedbackRequest` | class | `backend/app/models.py` | 4 |
| `DocumentSummary` | class | `backend/app/models.py` | 3 |

### backend/app/repository.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `InMemoryRepository` | class | `backend/app/repository.py` | 11 |
| `Workspace` | class | `backend/app/repository.py` | 5 |

### backend/app/main.py

| Name | Type | File | Connections |
|------|------|------|-------------|
| `Header` | class | `` | 1 |

---

## 5. Code Quality & Architectural Risk Hotspots

### Component Type Distribution

| Type | Count | Share |
|------|-------|-------|
| method | 24 | 45% |
| class | 18 | 34% |
| file | 8 | 15% |
| function | 3 | 6% |

### High-Connectivity Hotspots

**2** component(s) with >15 connections:

| Component | File | Connections |
|-----------|------|-------------|
| `main.py` | `backend/app/main.py` | 25 |
| `test_backend.py` | `backend/tests/test_backend.py` | 16 |

### Dependency Cycles

**66** circular dependency loop(s) detected:

| # | Cycle Path |
|---|-----------|
| 1 | `backend_tests_test_backend → backend_tests_test_backend_upload → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 2 | `asyncclient → backend_tests_test_backend_upload → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 3 | `backend_tests_test_backend → backend_tests_test_backend_test_api_success_feedback_and_usage → backend_tests_test_backend_upload` |
| 4 | `anyio → backend_tests_test_backend_test_api_success_feedback_and_usage → backend_tests_test_backend_upload → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 5 | `asyncclient → backend_tests_test_backend_test_api_success_feedback_and_usage → backend_tests_test_backend_upload` |
| 6 | `backend_tests_test_backend_create_workspace → backend_tests_test_backend_test_api_success_feedback_and_usage → backend_tests_test_backend_upload → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 7 | `backend_tests_test_backend → backend_tests_test_backend_create_workspace → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 8 | `asyncclient → backend_tests_test_backend_create_workspace → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 9 | `backend_tests_test_backend → backend_tests_test_backend_client → asyncclient → backend_tests_test_backend_test_tenant_isolation_blocks_documents_and_query` |
| 10 | `backend_tests_test_backend → backend_tests_test_backend_reset_repository → fixture → backend_tests_test_backend_client` |

### Orphaned Components

No orphaned components detected.

---

## 6. How to Navigate

1. **Interactive D3 Map** — open `graph.html` to explore node connections visually.
2. **Knowledge Graph Queries** — use MCP tools (`graph_query`, `graph_explain_node`, `graph_impact_radius`).
