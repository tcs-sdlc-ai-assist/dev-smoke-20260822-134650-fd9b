import test from "node:test";
import assert from "node:assert/strict";
import { parseSseFrames, parseSseJson } from "../lib/sse";

test("parseSseFrames emits typed frames and retains an incomplete tail", () => {
  const result = parseSseFrames("event: token\ndata: {\"token\":\"Hello\"}\n\nevent: citations\ndata: {\"citations\":[]}\n\nevent: done\ndata: {");
  assert.deepEqual(result.frames, [{ event:"token",data:'{"token":"Hello"}' },{ event:"citations",data:'{"citations":[]}' }]);
  assert.equal(result.remainder, "event: done\ndata: {");
});

test("parseSseFrames supports CRLF payloads and default message events", () => {
  const result = parseSseFrames("data: {\"ok\":true}\r\n\r\n");
  assert.deepEqual(result.frames, [{ event:"message",data:'{"ok":true}' }]);
  assert.equal(result.remainder, "");
});

test("parseSseJson returns typed values and fails closed for invalid JSON", () => {
  assert.deepEqual(parseSseJson<{ token: string }>("{\"token\":\"A\"}"), { token:"A" });
  assert.equal(parseSseJson("not json"), null);
});
