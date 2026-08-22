import { proxyToApi } from "@/lib/apiClient";

/** Proxy document deletion to FastAPI. */
export async function DELETE(request: Request, context: { params: { id: string } }): Promise<Response> { return proxyToApi(request, `documents/${context.params.id}`, { method: "DELETE" }); }
