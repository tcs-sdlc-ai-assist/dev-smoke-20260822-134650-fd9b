import { AppShell } from "@/components/AppShell";

/** Wrap workspace pages in the authenticated application shell. */
export default function ApplicationLayout({ children }: Readonly<{ children: React.ReactNode }>): React.ReactElement { return <AppShell workspaceId="workspace-demo">{children}</AppShell>; }
