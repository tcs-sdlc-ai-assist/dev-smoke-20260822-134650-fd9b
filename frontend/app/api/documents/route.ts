import { proxyToApi } from "@/lib/apiClient";

/** Proxy document listing requests to FastAPI. */
export async function GET(request: Request): Promise<Response> { return proxyToApi(request, "documents", { method: "GET" }); }
/** Proxy multipart document uploads to FastAPI. */
export async function POST(request: Request): Promise<Response> { return proxyToApi(request, "documents", { method: "POST", body: await request.formData() }); }
