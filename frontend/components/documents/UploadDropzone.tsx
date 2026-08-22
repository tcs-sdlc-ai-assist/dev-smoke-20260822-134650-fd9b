"use client";
import { useRef, useState } from "react";
import { Icon } from "@/components/common/Icon";

/** Upload a selected document through the BFF and report completion. */
export function UploadDropzone({ workspaceId, onUploaded }: { workspaceId: string; onUploaded: () => void }): React.ReactElement {
  const input = useRef<HTMLInputElement>(null); const [message, setMessage] = useState("");
  const upload = async (file?: File): Promise<void> => { if (!file) return; setMessage("Adding document…"); const form = new FormData(); form.append("file", file); form.append("workspaceId", workspaceId); const response = await fetch("/api/documents", { method:"POST", body:form }); setMessage(response.ok ? "Document is processing." : "Could not add the document."); if (response.ok) onUploaded(); };
  return <section aria-label="Upload document" style={{border:"1px dashed var(--border)",borderRadius:7,padding:"30px 24px",textAlign:"center",background:"var(--surface)"}} onDragOver={(event) => event.preventDefault()} onDrop={(event) => { event.preventDefault(); void upload(event.dataTransfer.files[0]); }}><Icon name="plus"/><p style={{margin:"8px 0 4px",fontWeight:600}}>Add a document</p><p style={{margin:0,color:"var(--muted)",fontSize:14}}>Drop PDF, text, Markdown, HTML, or DOCX here.</p><button type="button" onClick={() => input.current?.click()} style={{marginTop:16,border:"1px solid var(--border)",background:"transparent",borderRadius:6,padding:"8px 12px",color:"var(--foreground)"}}>Choose file</button><input ref={input} type="file" hidden onChange={(event) => void upload(event.target.files?.[0])}/><p aria-live="polite" style={{minHeight:22,margin:"10px 0 0",fontSize:13,color:"var(--muted)"}}>{message}</p></section>;
}
