import { ChatThread } from "@/components/chat/ChatThread";
/** Render the live conversation view for a workspace thread. */
export default function ConversationPage({ params }: { params: { workspaceId: string; conversationId: string } }): React.ReactElement { return <ChatThread workspaceId={params.workspaceId}/>; }
