import { ChatThread } from "@/components/chat/ChatThread";
/** Render a new workspace chat thread. */
export default function ChatPage({ params }: { params: { workspaceId: string } }): React.ReactElement { return <ChatThread workspaceId={params.workspaceId}/>; }
