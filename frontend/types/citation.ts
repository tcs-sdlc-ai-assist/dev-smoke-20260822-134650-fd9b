/** Identifies the source chunk that supports an assistant response. */
export interface Citation {
  chunkId: string;
  documentId: string;
  page: number | null;
  snippet: string;
}
