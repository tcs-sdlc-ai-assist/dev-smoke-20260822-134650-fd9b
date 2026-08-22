import type { Citation } from "@/types/citation";
import type { QueryDoneEvent } from "@/types/conversation";

/** Represents one decoded server-sent event frame. */
export interface SseFrame {
  event: string;
  data: string;
}

/** Parse complete SSE frames from a buffered text payload. */
export function parseSseFrames(buffer: string): { frames: SseFrame[]; remainder: string } {
  const normalized = buffer.replace(/\r\n/g, "\n");
  const boundaries = normalized.split("\n\n");
  const remainder = boundaries.pop() ?? "";
  const frames = boundaries.flatMap((block) => {
    const event = block.match(/^event:\s*(.+)$/m)?.[1] ?? "message";
    const data = block.split("\n").filter((line) => line.startsWith("data:")).map((line) => line.slice(5).trimStart()).join("\n");
    return data ? [{ event, data }] : [];
  });
  return { frames, remainder };
}

/** Decode a JSON SSE data payload without allowing malformed data to crash a stream. */
export function parseSseJson<T>(data: string): T | null {
  try {
    return JSON.parse(data) as T;
  } catch {
    return null;
  }
}

/** Stream a DocMind query and dispatch its typed SSE events to callers. */
export async function streamQuery(
  body: { workspaceId: string; conversationId?: string; question: string; documentIds?: string[] },
  handlers: { onToken: (token: string) => void; onCitations: (citations: Citation[]) => void; onDone: (event: QueryDoneEvent) => void; onError: (message: string) => void },
): Promise<void> {
  const response = await fetch("/api/query", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!response.ok || !response.body) { handlers.onError("The answer service is unavailable. Please retry."); return; }
  const reader = response.body.getReader(); const decoder = new TextDecoder(); let buffer = "";
  while (true) {
    const chunk = await reader.read();
    if (chunk.done) break;
    const parsed = parseSseFrames(buffer + decoder.decode(chunk.value, { stream: true })); buffer = parsed.remainder;
    parsed.frames.forEach((frame) => {
      if (frame.event === "token") { const value = parseSseJson<{ token: string }>(frame.data); if (value) handlers.onToken(value.token); }
      if (frame.event === "citations") { const value = parseSseJson<{ citations: Citation[] }>(frame.data); if (value) handlers.onCitations(value.citations); }
      if (frame.event === "done") { const value = parseSseJson<QueryDoneEvent>(frame.data); if (value) handlers.onDone(value); }
      if (frame.event === "error") { const value = parseSseJson<{ message: string }>(frame.data); handlers.onError(value?.message ?? "The answer stream ended unexpectedly."); }
    });
  }
}
