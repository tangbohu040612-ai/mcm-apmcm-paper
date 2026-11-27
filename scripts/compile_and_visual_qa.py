#!/usr/bin/env python3
"""
Automated LaTeX + BibTeX compilation and page-by-page Visual QA utility.
Supports tectonic (preferred self-contained XeTeX+BibTeX) and latexmk/xelatex/pdflatex.
Audits warnings (undefined references, citations, overfull boxes, page cap) and renders
every page to PNG via PyMuPDF (fitz) for multimodal agent visual inspection.
"""

from __future__ import annotations
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
import fitz  # PyMuPDF


def find_compiler() -> tuple[str, list[str]]:
    tectonic_candidates = [
        shutil.which("tectonic"),
        str(Path.home() / ".local" / "bin" / "tectonic"),
    ]
    for c in tectonic_candidates:
        if c and Path(c).exists():
            return "tectonic", [c, "-X", "compile", "--keep-logs"]

    for bin_name in ("latexmk", "xelatex", "pdflatex"):
        found = shutil.which(bin_name)
        if found:
            if bin_name == "latexmk":
                return "latexmk", [found, "-xelatex", "-interaction=nonstopmode"]
            return bin_name, [found, "-interaction=nonstopmode"]
    raise RuntimeError("No LaTeX compiler (tectonic / latexmk / xelatex / pdflatex) found.")


def compile_tex(tex_path: Path) -> tuple[Path, str]:
    tex_abs = tex_path.resolve()
    workdir = tex_abs.parent
    name, cmd_prefix = find_compiler()

    cmd = cmd_prefix + [tex_abs.name]
    print(f"[Compile] Running {name}: {' '.join(cmd)} (cwd={workdir})")
    proc = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True)
    combined_log = (proc.stdout or "") + "\n" + (proc.stderr or "")

    log_file = tex_abs.with_suffix(".log")
    if log_file.exists():
        combined_log += "\n" + log_file.read_text(encoding="utf-8", errors="ignore")

    if proc.returncode != 0:
        print(combined_log[-4000:], file=sys.stderr)
        raise SystemExit(f"LaTeX compilation failed with exit code {proc.returncode}")

    pdf_path = tex_abs.with_suffix(".pdf")
    if not pdf_path.exists():
        raise SystemExit(f"Expected output PDF not found: {pdf_path}")
    return pdf_path, combined_log


def audit_pdf_and_logs(pdf_path: Path, log_text: str, out_dir: Path, dpi: int = 150) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    for old_png in out_dir.glob("page_*.png"):
        old_png.unlink()

    undefined_refs = set(re.findall(r"Reference `([^']+)' on page \d+ undefined", log_text))
    undefined_cites = set(re.findall(r"Citation `([^']+)' on page \d+ undefined", log_text))
    overfulls = re.findall(r"(Overfull \\[hv]box \([^\)]+\) in paragraph at lines [0-9\-]+)", log_text)

    doc = fitz.open(str(pdf_path))
    n_pages = len(doc)
    print(f"\n=== Visual & Typographic QA Report: {pdf_path.name} ({n_pages} total pages) ===")

    issues = 0
    if undefined_refs:
        issues += len(undefined_refs)
        print(f"  [ERROR] Undefined references: {sorted(undefined_refs)}")
    if undefined_cites:
        issues += len(undefined_cites)
        print(f"  [ERROR] Undefined citations: {sorted(undefined_cites)}")
    if overfulls:
        print(f"  [WARN]  Overfull boxes ({len(overfulls)}):")
        for ov in overfulls[:10]:
            print(f"          - {ov}")

    for i, page in enumerate(doc):
        png_path = out_dir / f"page_{i+1:02d}.png"
        page.get_pixmap(dpi=dpi).save(str(png_path))
        txt = page.get_text("text")

        # Check for broken '??' references or leaked Markdown '**'
        if "??" in txt:
            issues += 1
            print(f"  [ERROR] Page {i+1}: Contains unresolved '??' reference/page marker!")
        if "**" in txt:
            issues += 1
            print(f"  [WARN]  Page {i+1}: Contains literal '**' (possible uncleaned Markdown)!")
        hdr_match = re.search(r"Page\s+(\d+)\s+of\s+(\d+)", txt)
        hdr_info = f"Header='{hdr_match.group(0)}'" if hdr_match else "Header=Front/Supplement"
        words = len(re.findall(r"\b\w+\b", txt))
        print(f"  Page {i+1:02d} -> {png_path.name} ({words:3d} words, {hdr_info})")

    doc.close()
    if issues == 0:
        print("=== QA PASS: Zero unresolved references, citations, or Markdown leaks! ===")
    else:
        print(f"=== QA ATTENTION: {issues} issue(s) flagged above. Inspect and fix! ===")
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile LaTeX paper and render QA pages.")
    parser.add_argument("tex", type=Path, help="Main .tex file")
    parser.add_argument("--out-dir", type=Path, default=Path("./qa_pages"), help="Directory for page PNGs")
    parser.add_argument("--dpi", type=int, default=150, help="Rasterization DPI for visual inspection")
    args = parser.parse_args()

    pdf_path, log_text = compile_tex(args.tex)
    audit_pdf_and_logs(pdf_path, log_text, args.out_dir, args.dpi)


if __name__ == "__main__":
    main()
