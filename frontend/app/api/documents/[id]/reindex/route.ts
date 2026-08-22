import { proxyToApi } from "@/lib/apiClient";

/** Proxy a document reindex request to FastAPI. */
export async function POST(request: Request, context: { params: { id: string } }): Promise<Response> { return proxyToApi(request, `documents/${context.params.id}/reindex`, { method: "POST" }); }
