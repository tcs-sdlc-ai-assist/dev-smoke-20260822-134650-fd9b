import { redirect } from "next/navigation";
/** Send the root entry point to the available workspace. */
export default function HomePage(): never { redirect("/workspaces/workspace-demo/documents"); }
