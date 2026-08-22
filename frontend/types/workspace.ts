/** Represents a workspace member and their role. */
export interface WorkspaceMember {
  userId: string;
  name: string;
  email: string;
  role: "OWNER" | "ADMIN" | "MEMBER" | "VIEWER";
  joinedAt: string;
}

/** Represents the workspace usage totals returned by the API. */
export interface UsageSummary {
  promptTokens: number;
  completionTokens: number;
  embeddingTokens: number;
  queryCount: number;
  costEstimateUsd: number;
}
