---
name: ai-product-similarity-checker
description: Analyze an AI product, AI application, AI agent, AI tool, AI hardware, or AI startup idea; search public sources for similar prior products and projects; detect repeated AI product patterns; and generate a Turnitin-like conceptual similarity report. Use this skill when the user asks whether an AI product idea has been done before, whether it is original, whether a hackathon AI idea is common, or wants AI product prior-art, novelty, or similarity checking.
---

# AI Product Similarity Checker

## Goal

Use this skill to evaluate conceptual similarity between a proposed AI product idea and existing AI products, hackathon projects, demos, open-source repos, research systems, product launches, or public prior-art. Focus on product logic, AI workflow, target user, interaction form, output, demo pattern, and novelty claims.

Do not make legal judgments. Do not accuse any person, team, or product of plagiarism. The report should help the user understand prior-art overlap and improve differentiation.

## Use And Avoid

Use this skill for:

- AI product, AI app, AI agent, AI tool, AI hardware, or AI startup idea similarity checks.
- Hackathon AI idea originality scans.
- AI wrapper, AI copilot, AI companion, AI tutor, AI assistant, or AI hardware prior-art checks.
- Reports that compare an AI idea against public products, demos, repos, papers, and launches.

Do not use this skill for:

- Non-AI business ideas.
- Code plagiarism checking.
- Essay or paper plagiarism checking.
- Legal patent infringement opinions.
- A general academic literature review without product similarity analysis.

## Core Workflow

1. Ask intake questions before searching.
2. Extract AI Product DNA from the user's idea and answers.
3. Select a scan depth profile: 简洁, 详细, or 深度.
4. Generate multilingual, multi-platform search queries.
5. Search relevant public sources, with 小红书 and B站 included when available for Chinese consumer/demo evidence.
6. Extract structured evidence from each candidate source.
7. Merge and deduplicate sources.
8. Score conceptual similarity by dimension.
9. Detect repeated AI product family or pattern.
10. Generate an HTML static report and convert it to PDF when tooling is available.
11. Provide concrete differentiation suggestions.
12. State limitations clearly.

## Internal Modules

Treat these as internal modules, not separate skills:

- AI Product DNA Extraction Module
- Search Query Expansion Module
- General Web Search Module
- Hackathon Project Search Module
- AI Product Directory Search Module
- Product Launch Search Module
- GitHub / Open Source Search Module
- Academic / HCI Search Module
- Patent / Prior-Art Search Module
- Chinese Web Search Module
- Demo / Video Search Module
- Repeated AI Product Pattern Detection Module
- Similarity Scoring Module
- Report Generation Module

## Reference Loading

Load only the references needed for the current task:

- `references/intake_questions_and_scope.md`: required pre-search questions, scan depth profiles, and default recommendations.
- `references/ai_product_dna_schema.md`: fields and confidence rules for extracting product DNA.
- `references/search_query_patterns.md`: query categories, multilingual patterns, and platform-specific queries.
- `references/internal_search_modules.md`: which search modules to run and what each module should collect.
- `references/agent_reach_search_channels.md`: Agent Reach search/read routes for Exa, Jina, GitHub, Twitter/X, Reddit, 小红书, Bilibili, YouTube, V2EX, RSS, LinkedIn, 小宇宙, and related channels.
- `references/source_extraction_schema.md`: normalized source/evidence schema.
- `references/similarity_rubric.md`: dimension weights, score bands, and novelty risk mapping.
- `references/ai_product_pattern_taxonomy.md`: common repeated AI product families and differentiation directions.
- `references/report_template.md`: required final report structure.
- `references/html_pdf_report_design.md`: visual design system and HTML/PDF report requirements.
- `references/limitations_and_safety.md`: language constraints and safety framing.

Use scripts when helpful:

- `scripts/score_similarity.py`: compute weighted overall similarity and novelty risk from dimension scores.
- `scripts/merge_sources.py`: deduplicate and merge candidate sources from different search modules.
- `scripts/render_markdown_report.py`: render a structured JSON analysis into a Markdown report.
- `scripts/render_html_report.py`: render a structured JSON analysis into a designed static HTML report.
- `scripts/html_to_pdf.py`: convert the HTML report to PDF using Playwright/Chromium when available.

Use `assets/html_report_template.html` as the visual template reference when adjusting report layout manually.

## Execution Rules

Ask intake questions first. When the user invokes this skill with only a rough idea, ask the compact question set in `references/intake_questions_and_scope.md`. Do not search until the user answers or explicitly says to proceed with assumptions.

Extract DNA after intake. Convert the idea into dimensions including problem, target user, usage scenario, user input, AI capability, AI workflow, output, interaction form, interface or hardware form, data source, technical mechanism, product value, demo appeal, novelty claim, deployment context, and assumptions.

Generate enough queries for the scan depth. For 简洁, collect about 10 comparison cases. For 详细, collect about 30 comparison cases. For 深度, collect as many relevant cases as feasible, capped at 100. Unless the user restricts language, search both English and Chinese where useful.

Prefer public sources with direct URLs. Include 小红书 and B站 when available, especially for Chinese consumer discussion, lifestyle demos, video demos, hardware prototypes, tutorials, and subtitles. Use auxiliary platforms such as web search, GitHub, Product Hunt, Devpost, YouTube, Twitter/X, Reddit, V2EX, academic/HCI sources, patents, LinkedIn, and RSS when they fit the idea.

When Agent Reach is installed, use it as the preferred search/read router for internet collection. Load `references/agent_reach_search_channels.md`, run `agent-reach doctor --json` before multi-backend platforms, and select commands based on the active backend. If Agent Reach is unavailable, fall back to the host agent's normal web/search tools and state the limitation in the report.

Extract evidence, not just names. For each source, capture the title, URL, platform, source type, year if available, summary, evidence snippet or paraphrase, matched dimensions, estimated similarity, differences, and uncertainty.

Score by conceptual dimensions, then apply clear differentiation discounts. Names and branding matter less than AI capability and AI workflow, but obvious product-defining differences matter a lot. For example, a smartphone modular accessory should score substantially lower against a standalone AI camera/printer than against another phone accessory. Use the rubric weights and differentiation discount rules in `references/similarity_rubric.md`. If dimensions are unknown, mark them as unknown rather than inventing details.

Detect crowded patterns. Classify the idea into likely AI product families such as AI companion, AI tutor, AI meeting assistant, AI browser agent, AI physical output device, AI copilot for X, or AI wrapper for an existing workflow.

## Output Style

Use terms such as:

- conceptual similarity
- prior-art overlap
- repeated AI product pattern
- common AI product family
- weak, moderate, or strong overlap
- limited differentiation
- unclear novelty

Avoid terms such as:

- plagiarized
- stolen
- copied
- fraud
- worthless
- no originality at all

Always distinguish facts, evidence-backed findings, inferences, and uncertainties. If search coverage is thin, say so. Never claim an idea is globally original just because no match was found.

## Final Report

The final deliverables should use Chinese by default and should be:

- a designed static HTML report file
- a PDF version of that HTML report when browser/PDF tooling is available
- a brief chat summary with paths to both files

The report should be titled `AI Product Similarity Report` and include:

- executive summary
- AI Product DNA
- search strategy
- closest prior AI products or projects
- similarity breakdown
- repeated AI product pattern analysis
- prior-art timeline when enough dates exist
- novelty diagnosis
- differentiation suggestions
- limitations

Use source URLs wherever available. Keep the tone analytical, practical, and non-accusatory. The visual style should feel like a polished plagiarism/similarity report for AI products: precise, editorial, evidence-heavy, and more refined than a plain academic PDF.
