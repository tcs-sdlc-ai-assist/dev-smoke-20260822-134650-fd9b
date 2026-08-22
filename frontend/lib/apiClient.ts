import { NextResponse } from "next/server";

/** Read the configured internal FastAPI base URL. */
export function apiBaseUrl(): string { return process.env.FASTAPI_INTERNAL_URL ?? "http://localhost:8000/api/v1"; }

/** Forward a BFF request to FastAPI while preserving query parameters and server credentials. */
export async function proxyToApi(request: Request, path: string, init: RequestInit = {}): Promise<Response> {
  const url = new URL(path, `${apiBaseUrl()}/`); const source = new URL(request.url); source.searchParams.forEach((value, key) => url.searchParams.set(key, value));
  try {
    const response = await fetch(url, { ...init, headers: { ...Object.fromEntries(request.headers), ...init.headers, authorization: `Bearer ${process.env.DOCMIND_SERVICE_TOKEN ?? "development-token"}` }, cache: "no-store" });
    return new Response(response.body, { status: response.status, headers: { "Content-Type": response.headers.get("Content-Type") ?? "application/json", "Cache-Control": "no-store" } });
  } catch { return NextResponse.json({ error: "UPSTREAM_UNAVAILABLE", message: "The DocMind API is unavailable. Please retry." }, { status: 502 }); }
}
