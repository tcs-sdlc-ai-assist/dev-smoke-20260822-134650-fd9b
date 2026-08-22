import { DocumentWorkspace } from "@/components/documents/DocumentWorkspace";
/** Render the workspace document library. */
export default function DocumentsPage({ params }: { params: { workspaceId: string } }): React.ReactElement { return <DocumentWorkspace workspaceId={params.workspaceId}/>; }
