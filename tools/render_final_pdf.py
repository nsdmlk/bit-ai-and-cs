#!/usr/bin/env python3
"""Render the complete final Markdown content into one readable PDF.

Needs: pandoc and a Chromium/Chrome binary (google-chrome, chromium).
Usage: python3 tools/render_final_pdf.py [--out FILE.pdf] [--root PATH] [--files a.md b.md]
Formulas are rendered as MathML, figures are the local SVG files.
"""
import argparse, html, shutil, subprocess, tempfile
from pathlib import Path

FILES = [
    "README.md", "CONTENT-OUTLINE.md", "docs/RESOURCE-MAP.md",
    "content/Hardware/GENERAL.md", "content/Networks/GENERAL.md",
    "content/Behaviorist AI/OUTLINE.md", "content/Behaviorist AI/INTRODUCTION.md",
    "content/Behaviorist AI/AGENT.md", "content/Behaviorist AI/Q-LEARNING.md",
    "content/Behaviorist AI/POLICY-RULE.md", "content/Behaviorist AI/DQN.md",
    "content/Behaviorist AI/ROBOT.md", "content/Behaviorist AI/ANSWER-KEY.md",
    "REFERENCES.md",
]
CSS = """@page{size:A4;margin:16mm}body{font-family:Arial,Helvetica,sans-serif;font-size:10pt;line-height:1.42;color:#172033}
h1{font-size:22pt;color:#12355b;border-bottom:2px solid #58a6b8;page-break-before:always}h1:first-of-type{page-break-before:avoid}
h2{font-size:16pt;color:#12355b;margin-top:18pt}h3{font-size:12.5pt;color:#28556f}
table{border-collapse:collapse;width:100%;font-size:9pt}th,td{border:1px solid #aab7c4;padding:4pt;vertical-align:top}th{background:#edf4f7}
img{max-width:100%;max-height:200mm}pre,code{background:#f4f6f8;font-size:9pt}pre{padding:6pt;white-space:pre-wrap}
a{color:#185e86;text-decoration:none}"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--out", type=Path)
    ap.add_argument("--files", nargs="+", help="render only these Markdown files (relative to --root)")
    a = ap.parse_args()
    root = a.root.resolve()
    out = (a.out or root / "Final_Markdown_Content.pdf").resolve()
    chrome = next((shutil.which(c) for c in ("google-chrome", "chromium", "chromium-browser") if shutil.which(c)), None)
    if not shutil.which("pandoc") or not chrome:
        raise SystemExit("pandoc and Chrome/Chromium are required")
    parts = []
    for rel in (a.files or FILES):
        p = root / rel
        import re
        # an <a id=...></a> line directly above a heading would swallow it as raw HTML
        src = re.sub(r'^(<a id="[^"]*"></a>)[ \t]*\n', r'\1\n\n', p.read_text(encoding="utf-8"), flags=re.M)
        frag = subprocess.run(
            ["pandoc", "-f", "markdown+tex_math_dollars+raw_html-smart", "-t", "html5", "--mathml"],
            cwd=p.parent, input=src, capture_output=True, text=True, check=True).stdout
        # make relative image paths absolute so one combined page can load them
        frag = re.sub(r'src="(?!https?:|file:|data:)([^"]+)"',
                      lambda m: 'src="file://' + str((p.parent / html.unescape(m.group(1))).resolve()).replace(" ", "%20") + '"', frag)
        parts.append(frag)
    doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(parts)}</body></html>"
    with tempfile.TemporaryDirectory() as td:
        h = Path(td) / "all.html"
        h.write_text(doc, encoding="utf-8")
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", f"--print-to-pdf={out}", h.as_uri()],
                       check=True, capture_output=True)
    print("Wrote", out)

if __name__ == "__main__":
    main()
