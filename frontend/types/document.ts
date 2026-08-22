/** Represents one document tracked by a workspace ingestion job. */
export interface DocumentRecord {
  documentId: string;
  filename: string;
  status: "UPLOADED" | "PROCESSING" | "READY" | "FAILED";
  pages: number | null;
  chunkCount: number;
  createdAt: string;
  failureReason?: string | null;
}

/** Represents a paginated backend document response. */
export interface DocumentListResponse {
  items: DocumentRecord[];
  page: number;
  size: number;
  total: number;
}
