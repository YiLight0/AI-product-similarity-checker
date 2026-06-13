# HTML And PDF Report Design

Generate a designed static HTML report, then convert it to PDF when browser tooling is available. The HTML is the source of truth; the PDF is an export.

## Visual Direction

Design tone: refined Chinese AI product similarity report, editorial technology dossier, evidence-first, white background with crisp green accents.

Avoid generic dashboard styling, oversized marketing hero layouts, nested cards, purple-blue AI gradients, and heavy dark neon themes.

Use:

- white and soft green background
- dark readable text
- crisp green accent with subtle lime support
- thin rules
- precise tables
- compact evidence blocks
- high-quality typography
- print-friendly continuous page flow
- clear similarity badges
- subtle grid patterns and controlled green highlights

Suggested palette:

- background: `#f7fbf7`
- surface: `#ffffff`
- ink: `#15251d`
- muted text: `#65756c`
- green: `#16b873`
- deep green: `#0f8f5d`
- lime: `#92d84f`
- border: `#d9eadf`
- high risk: `#c6465d`
- medium risk: `#a46e00`
- low risk: `#0f8f5d`
- gradients: `linear-gradient(135deg, #0f8f5d, #16b873, #92d84f)`

## Report Layout

Recommended page structure:

1. Cover band: report title, product name, date, scan mode, and comparison case target.
2. Similarity verdict strip: overall score, novelty risk, detected product family, source count.
3. Executive summary.
4. Compact search scope notice block using the actual queries/modules/sources used in this run.
5. AI Product DNA table.
6. Similar projects evidence board.
7. Similarity breakdown table with dimension scores.
8. Prior-art timeline if dated sources exist.
9. Novelty diagnosis as an ordered list.
10. Differentiation suggestions as an ordered list.
11. Compact limitations notice block at the end.
12. Appendix: representative queries and lower-confidence sources when useful.

Do not label search channels as primary or secondary in the visual report. Show actual evidence and source URLs instead.

Do not expose internal scoring arithmetic such as exact differentiation discount rules in the visual report. Important differences should appear in each source card and in the novelty/differentiation sections.

Do not include generic explanatory blocks unrelated to the current task. Keep necessary caveats compact in the final limitations notice block.

## HTML Requirements

The generated HTML must be standalone:

- inline CSS
- no required JavaScript
- no build step
- works when opened directly in a browser
- print CSS for A4 PDF export
- responsive enough for desktop and narrow screens

Use semantic structure:

- `header`
- `main`
- `section`
- `table`
- `aside`
- `footer`

Use `@media print`:

- set A4 margins
- keep page flow continuous
- do not force every block onto a new PDF page
- preserve background colors with `print-color-adjust: exact`

## PDF Conversion

Preferred conversion path:

```bash
python scripts/html_to_pdf.py report.html report.pdf
```

The script uses Playwright/Chromium if available. If Playwright is missing, report the dependency clearly:

```bash
python -m pip install playwright
python -m playwright install chromium
```

Do not silently skip PDF generation. If PDF conversion fails, still deliver the HTML file and state the reason.

## File Naming

Use stable, readable names:

```text
ai_product_similarity_report_<slug>_<YYYYMMDD>.html
ai_product_similarity_report_<slug>_<YYYYMMDD>.pdf
```

Write generated reports to a user-visible output directory, such as `reports/` in the current project, unless the user specifies another path.
