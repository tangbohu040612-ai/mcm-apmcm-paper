from __future__ import annotations
#!/usr/bin/env python3
"""
Render self-contained HTML/CSS/SVG technical roadmaps ("Our Work" diagrams,
model architecture schematics) into tightly cropped vector PDFs and 300-DPI PNGs
using Playwright Chromium + PyMuPDF (fitz).
"""

import argparse
from pathlib import Path
import fitz  # PyMuPDF
from playwright.sync_api import sync_playwright


def render_html_to_vector_pdf(
    html_path: Path, pdf_out: Path, png_out: Path | None = None, selector: str = "#diagram-root"
) -> None:
    html_abs = html_path.resolve()
    pdf_out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1200, "height": 900}, device_scale_factor=3)
        page.goto(html_abs.as_uri(), wait_until="networkidle")

        loc = page.locator(selector)
        if loc.count() == 0:
            loc = page.locator("body")
        box = loc.bounding_box()
        assert box is not None, "Could not measure diagram bounding box"

        w_px = int(box["x"] + box["width"] + 12)
        h_px = int(box["y"] + box["height"] + 12)

        # Print exact measured viewport without mutating box-sizing or wrapping
        page.add_style_tag(
            content=f"""
            @page {{
                size: {w_px}px {h_px}px;
                margin: 0;
            }}
            html, body {{
                margin: 0 !important;
                background: #ffffff !important;
                -webkit-print-color-adjust: exact !important;
                print-color-adjust: exact !important;
            }}
            """
        )
        page.pdf(
            path=str(pdf_out),
            width=f"{w_px}px",
            height=f"{h_px}px",
            print_background=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        browser.close()

    doc = fitz.open(str(pdf_out))
    if len(doc) > 1:
        doc.select([0])
        tmp_pdf = pdf_out.with_suffix(".clean.pdf")
        doc.save(str(tmp_pdf))
        doc.close()
        tmp_pdf.replace(pdf_out)
        doc = fitz.open(str(pdf_out))

    if png_out is not None:
        png_out.parent.mkdir(parents=True, exist_ok=True)
        doc[0].get_pixmap(dpi=260).save(str(png_out))
    doc.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Render HTML/SVG diagram to vector PDF + PNG.")
    parser.add_argument("html", type=Path, help="Input self-contained HTML file")
    parser.add_argument("pdf", type=Path, help="Output vector PDF path")
    parser.add_argument("--png", type=Path, default=None, help="Optional output PNG preview")
    parser.add_argument("--selector", type=str, default="#diagram-root", help="Root element selector")
    args = parser.parse_args()
    render_html_to_vector_pdf(args.html, args.pdf, args.png, args.selector)
    print(f"Rendered vector PDF -> {args.pdf}" + (f" and PNG -> {args.png}" if args.png else ""))


if __name__ == "__main__":
    main()
