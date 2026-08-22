import type { Citation } from "@/types/citation";

/** Captures a user's quality assessment of an assistant message. */
export interface Feedback {
  rating: "up" | "down" | null;
  comment: string | null;
}

/** Represents a persisted chat message. */
export interface Message {
  messageId: string;
  role: "user" | "assistant";
  content: string;
  citations: Citation[];
  feedback: Feedback | null;
  createdAt: string;
}

/** Represents a conversation including its ordered messages. */
export interface Conversation {
  conversationId: string;
  workspaceId: string;
  title: string;
  messages: Message[];
  createdAt: string;
  updatedAt: string;
}

/** Represents the event metadata delivered at the end of a query stream. */
export interface QueryDoneEvent {
  messageId: string;
  conversationId: string;
  tokenUsage: { promptTokens: number; completionTokens: number };
}
