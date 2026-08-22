import type { Metadata } from "next";
import "./globals.css";

/** Define base page metadata for DocMind. */
export const metadata: Metadata = { title: "DocMind", description: "Grounded answers from your workspace documents." };

/** Render the root document and apply a saved theme before paint. */
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>): React.ReactElement {
  const themeScript = "try{var t=localStorage.getItem('docmind-theme');document.documentElement.dataset.theme=t||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')}catch(e){}";
  return <html lang="en"><body><script dangerouslySetInnerHTML={{ __html: themeScript }} />{children}</body></html>;
}
