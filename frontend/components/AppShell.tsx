"use client";
import { useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Icon } from "@/components/common/Icon";
import { ThemeToggle } from "@/components/common/ThemeToggle";
import styles from "./AppShell.module.css";

/** Render the responsive workspace navigation shell. */
export function AppShell({ workspaceId, children }: { workspaceId: string; children: React.ReactNode }): React.ReactElement {
  const [open, setOpen] = useState(false); const path = usePathname();
  const links = [{ href:`/workspaces/${workspaceId}/documents`, label:"Documents", icon:"documents" as const },{ href:`/workspaces/${workspaceId}/chat`, label:"Ask", icon:"chat" as const },{ href:`/workspaces/${workspaceId}/members`, label:"Members", icon:"members" as const },{ href:`/workspaces/${workspaceId}/usage`, label:"Usage", icon:"usage" as const }];
  return <div className={styles.shell}><header className={styles.header}><button className={styles.menu} onClick={() => setOpen(true)} aria-label="Open navigation"><Icon name="menu"/></button><Link href="/workspaces" className={styles.brand}>Doc<span>Mind</span></Link><div className={styles.workspace}>Northstar Research <small>Workspace</small></div><ThemeToggle/></header>{open && <button className={styles.scrim} aria-label="Close navigation" onClick={() => setOpen(false)}/>}<aside className={`${styles.sidebar} ${open ? styles.open : ""}`} aria-label="Workspace navigation"><div className={styles.sideTop}><span className={styles.sideBrand}>DocMind</span><button className={styles.close} onClick={() => setOpen(false)} aria-label="Close navigation"><Icon name="close"/></button></div><p className={styles.workspaceName}>Northstar Research</p><nav>{links.map((link) => <Link key={link.href} href={link.href} onClick={() => setOpen(false)} aria-current={path.startsWith(link.href) ? "page" : undefined} className={path.startsWith(link.href) ? styles.active : ""}><Icon name={link.icon} size={18}/>{link.label}</Link>)}</nav><div className={styles.person}>Maya Chen<br/><span>Owner</span></div></aside><main className={styles.main}>{children}</main></div>;
}
