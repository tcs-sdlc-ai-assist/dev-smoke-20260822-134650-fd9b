"use client";
import { useEffect, useState } from "react";
import { Icon } from "@/components/common/Icon";

/** Toggle and persist the document color scheme. */
export function ThemeToggle(): React.ReactElement {
  const [dark, setDark] = useState(false);
  useEffect(() => setDark(document.documentElement.dataset.theme === "dark"), []);
  const toggle = (): void => { const next = !dark; setDark(next); document.documentElement.dataset.theme = next ? "dark" : "light"; localStorage.setItem("docmind-theme", next ? "dark" : "light"); };
  return <button type="button" onClick={toggle} aria-label={`Switch to ${dark ? "light" : "dark"} theme`} style={{ border:0, background:"transparent", color:"var(--muted)", padding:8, display:"grid", placeItems:"center" }}><Icon name={dark ? "sun" : "moon"} /></button>;
}
