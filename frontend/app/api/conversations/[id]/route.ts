import { proxyToApi } from "@/lib/apiClient";

/** Proxy a full conversation fetch to FastAPI. */
export async function GET(request: Request, context: { params: { id: string } }): Promise<Response> { return proxyToApi(request, `conversations/${context.params.id}`, { method: "GET" }); }
/** Proxy a conversation deletion to FastAPI. */
export async function DELETE(request: Request, context: { params: { id: string } }): Promise<Response> { return proxyToApi(request, `conversations/${context.params.id}`, { method: "DELETE" }); }
