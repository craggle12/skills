#!/usr/bin/env python3
"""Render a cheat-sheet HTML file to an A4 PDF with a running footer and page numbers.

Usage: python3 render_pdf.py <sheet.html> [out.pdf]

Tries Python Playwright (Chromium) first, which supports the "Page N" footer.
Falls back to a locally installed Chromium-based browser in headless mode (no page numbers).
"""
import html
import pathlib
import re
import shutil
import subprocess
import sys

BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "google-chrome", "chromium", "chromium-browser", "microsoft-edge",
]


def footer_text(src: str) -> str:
    m = re.search(r'<footer class="sheet">(.*?)</footer>', src, re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""


def with_playwright(src_path: pathlib.Path, out: pathlib.Path, footer: str) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    tpl = (
        '<div style="width:100%;font:8px Helvetica,Arial,sans-serif;color:#5b6470;'
        'padding:0 13mm;display:flex;justify-content:space-between">'
        f'<span>{html.escape(footer)}</span>'
        '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'
    )
    # Bundled Chromium first, then installed Chrome / Edge (avoids needing `playwright install`).
    for channel in (None, "chrome", "msedge"):
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(channel=channel) if channel else p.chromium.launch()
                page = browser.new_page()
                page.goto(src_path.resolve().as_uri(), wait_until="networkidle")
                page.add_style_tag(content="@media print { footer.sheet { display: none !important; } }")
                page.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True,
                         display_header_footer=True, header_template="<span></span>", footer_template=tpl)
                browser.close()
            return True
        except Exception:  # browser binary missing for this channel; try the next
            continue
    return False


def with_browser(src_path: pathlib.Path, out: pathlib.Path) -> bool:
    for b in BROWSERS:
        exe = b if pathlib.Path(b).exists() else shutil.which(b)
        if not exe:
            continue
        r = subprocess.run([exe, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                            f"--print-to-pdf={out}", src_path.resolve().as_uri()],
                           capture_output=True, timeout=120)
        if r.returncode == 0 and out.exists():
            return True
    return False


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src_path = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src_path.with_suffix(".pdf")
    footer = footer_text(src_path.read_text(encoding="utf-8"))
    if with_playwright(src_path, out, footer) or with_browser(src_path, out):
        print(out.resolve())
        return 0
    print("No PDF renderer found (install Chrome/Edge, or `pip install playwright && playwright install chromium`).",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
