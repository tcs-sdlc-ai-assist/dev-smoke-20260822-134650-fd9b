import { proxyToApi } from "@/lib/apiClient";

/** Proxy assistant-message feedback to FastAPI. */
export async function POST(request: Request, context: { params: { id: string } }): Promise<Response> { return proxyToApi(request, `messages/${context.params.id}/feedback`, { method: "POST", body: await request.text(), headers: { "Content-Type": "application/json" } }); }
