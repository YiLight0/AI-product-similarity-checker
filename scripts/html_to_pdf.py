#!/usr/bin/env python3
"""Convert a static HTML report to PDF using Playwright/Chromium."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path


async def convert(input_html: Path, output_pdf: Path) -> None:
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:
        raise SystemExit(
            "Playwright is required for PDF export. Install it with:\n"
            "python -m pip install playwright\n"
            "python -m playwright install chromium"
        ) from exc

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        page = await browser.new_page()
        await page.goto(input_html.resolve().as_uri(), wait_until="networkidle")
        await page.pdf(
            path=str(output_pdf),
            format="A4",
            print_background=True,
            margin={"top": "14mm", "right": "12mm", "bottom": "14mm", "left": "12mm"},
        )
        await browser.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_html", help="Input HTML file")
    parser.add_argument("output_pdf", help="Output PDF file")
    args = parser.parse_args()

    input_html = Path(args.input_html)
    output_pdf = Path(args.output_pdf)
    if not input_html.exists():
        raise SystemExit(f"Input HTML file does not exist: {input_html}")
    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    asyncio.run(convert(input_html, output_pdf))
    print(output_pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
