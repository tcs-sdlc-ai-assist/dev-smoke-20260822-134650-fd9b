import { proxyToApi } from "@/lib/apiClient";

/** Proxy a streaming RAG query without buffering its SSE body. */
export async function POST(request: Request): Promise<Response> { return proxyToApi(request, "query", { method: "POST", body: await request.text(), headers: { "Content-Type": "application/json", Accept: "text/event-stream" } }); }
