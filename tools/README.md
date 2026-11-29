# Tools

- `validate_sources.py` — standard-library checker for local links, heading anchors, images, SVG validity, balanced code fences and accidental personal data. Run from the repository root: `python3 tools/validate_sources.py` (`--root PATH` checks an extracted copy, `--json FILE` saves the result). It does not check factual correctness.
- `render_final_pdf.py` — builds `Final_Markdown_Content.pdf` from the README, outline, resource map, all three modules and the references. Needs `pandoc` and Chrome/Chromium. Formulas are rendered as MathML and figures come from the local `assets/` folders.
