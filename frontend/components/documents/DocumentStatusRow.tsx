import type { DocumentRecord } from "@/types/document";
import { Icon } from "@/components/common/Icon";

/** Display a document’s ingestion state and available maintenance action. */
export function DocumentStatusRow({ document, onReindex }: { document: DocumentRecord; onReindex: (id: string) => void }): React.ReactElement {
  const label = document.status === "READY" ? "Ready" : document.status === "FAILED" ? "Needs attention" : "Processing";
  return <li style={{display:"grid",gridTemplateColumns:"28px 1fr auto",gap:12,alignItems:"center",padding:"17px 0",borderBottom:"1px solid var(--border)"}}><span style={{color:"var(--muted)"}}><Icon name="file" size={19}/></span><div><strong style={{font:"600 14px Arial,sans-serif"}}>{document.filename}</strong><span style={{display:"block",fontSize:13,color:"var(--muted)"}}>{document.pages ? `${document.pages} pages · ` : ""}{document.chunkCount} chunks</span></div><div style={{textAlign:"right"}}><span role="status" style={{font:"500 12px Arial,sans-serif",color:document.status === "FAILED" ? "var(--error)" : "var(--muted)"}}>{label}</span>{document.status === "FAILED" && <button type="button" onClick={() => onReindex(document.documentId)} style={{display:"block",marginTop:5,border:0,background:"transparent",color:"var(--accent)",fontSize:12}}>Reindex</button>}</div></li>;
}
