# DocMind

DocMind is a document-grounded Q&A workspace built from the supplied FastAPI + Next.js RAG architecture. Users can manage workspace documents, ask questions, receive streamed answers with source citations, review conversations, provide feedback, and inspect workspace members and usage.

## Architecture

- **Frontend:** Next.js 14 App Router, TypeScript, responsive minimalist workspace UI, BFF route handlers, SSE client parsing.
- **Backend:** FastAPI with workspace authorization, document ingestion/chunking, deterministic local embedding/retrieval, SSE RAG orchestration, conversations, feedback, and usage.
- **Persistence:** The sandbox build uses an in-memory repository adapter because no MongoDB connection URI/credentials were provided. The production target remains MongoDB Atlas + Vector Search, Redis workers, and S3-compatible storage as specified in the HLD/LLD.

## Run locally

### Backend

```bash
python3 -m venv --copies "$HOME/venvs/docmind"
"$HOME/venvs/docmind/bin/python" -m pip install -r backend/requirements.txt
cd backend
"$HOME/venvs/docmind/bin/python" -m uvicorn app.main:app --reload --port 8000
```

The sandbox identity adapter accepts `X-User-Id: user-demo` for the seeded demo workspace. Replace this with the LLD-defined NextAuth JWT validation and a Mongo-backed repository in a deployed environment.

### Frontend

```bash
cd frontend
npm install --no-bin-links
FASTAPI_INTERNAL_URL=http://localhost:8000/api/v1 NODE_ENV=production node node_modules/next/dist/bin/next dev
```

Open `http://localhost:3000`. The BFF route handlers proxy browser requests to the backend; `FASTAPI_INTERNAL_URL` is server-only.

## Verification

```bash
# API/unit suite
cd backend && "$HOME/venvs/docmind/bin/python" -m pytest -q

# frontend type and SSE tests
cd frontend && node node_modules/typescript/bin/tsc --noEmit
cd frontend && node --import tsx --test tests/sse.test.ts

# production build
cd frontend && NODE_ENV=production node node_modules/next/dist/bin/next build
```

The backend tests cover chunking/prompt containment, document/query behavior, SSE responses, and cross-workspace tenant isolation. The frontend tests cover SSE parser handling and invalid JSON failure behavior.

## Configuration

Production configuration follows the LLD: `MONGODB_URI`, `REDIS_URL`, `S3_BUCKET`, `EMBEDDING_PROVIDER`, `LLM_PROVIDER`, `JWT_SECRET` or `JWKS_URL`, plus frontend `NEXTAUTH_SECRET`, `NEXTAUTH_URL`, and `FASTAPI_INTERNAL_URL`. Never commit these secrets.
