"use client";
import { useCallback, useEffect, useState } from "react";
import type { DocumentListResponse, DocumentRecord } from "@/types/document";
import { UploadDropzone } from "@/components/documents/UploadDropzone";
import { DocumentStatusRow } from "@/components/documents/DocumentStatusRow";

/** Manage uploads and document ingestion status for a workspace. */
export function DocumentWorkspace({ workspaceId }: { workspaceId: string }): React.ReactElement {
  const [documents, setDocuments] = useState<DocumentRecord[]>([]); const [loading, setLoading] = useState(true); const [error, setError] = useState("");
  const load = useCallback(async (): Promise<void> => { setLoading(true); const response = await fetch(`/api/documents?workspaceId=${workspaceId}`); if (!response.ok) { setError("Documents could not be loaded. Ensure the API is available."); setLoading(false); return; } const data = await response.json() as DocumentListResponse; setDocuments(data.items); setError(""); setLoading(false); }, [workspaceId]);
  useEffect(() => { void load(); }, [load]);
  const reindex = async (id: string): Promise<void> => { await fetch(`/api/documents/${id}/reindex`, { method:"POST" }); await load(); };
  return <section style={{maxWidth:920,margin:"0 auto",padding:"58px 34px"}}><p style={{margin:0,color:"var(--muted)",font:"500 12px Arial,sans-serif",letterSpacing:".08em",textTransform:"uppercase"}}>Knowledge base</p><h1 style={{fontSize:42,fontWeight:500,letterSpacing:"-.04em",margin:"6px 0 10px"}}>Documents</h1><p style={{color:"var(--muted)",maxWidth:"62ch",marginBottom:34}}>Add the source material your team relies on. Answers cite only the documents available here.</p><UploadDropzone workspaceId={workspaceId} onUploaded={() => void load()}/><div style={{marginTop:46}}><h2 style={{fontSize:19,fontWeight:600}}>Library <span style={{color:"var(--muted)",fontWeight:400}}>({documents.length})</span></h2>{loading && <p style={{color:"var(--muted)"}}>Loading documents…</p>}{error && <p role="alert" style={{color:"var(--error)"}}>{error} <button onClick={() => void load()} style={{border:0,background:"none",color:"var(--accent)"}}>Try again</button></p>}{!loading && !error && documents.length === 0 && <p style={{color:"var(--muted)"}}>No documents yet. Add the first source above.</p>}<ul style={{listStyle:"none",padding:0,margin:0}}>{documents.map((document) => <DocumentStatusRow key={document.documentId} document={document} onReindex={(id) => void reindex(id)}/>)}</ul></div></section>;
}
