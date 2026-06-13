# Intake Questions And Scope

Before searching, ask the user a compact set of questions. The goal is to clarify the idea's claimed novelty and comparison dimensions, not to make the user write a full product spec.

## Default Intake Prompt

Ask these questions in one message:

1. What is the AI product idea in one or two sentences?
2. Who is the target user, and in what scenario would they use it?
3. What do you think are the top 1-3 innovation points?
4. What is the core AI workflow? For example: user input -> AI processing -> output/action.
5. What form does it take: app, web tool, agent, hardware, wearable, robot, browser extension, or something else?
6. Are there any known similar products you already worry about?
7. What search depth do you want: 简洁, 详细, or 深度? If unsure, recommend `简洁`.

If the user is in a hurry, ask the short version:

1. Idea:
2. Claimed innovation:
3. Target user/scenario:
4. Product form:
5. Scan depth: 简洁 / 详细 / 深度

## Handling Missing Answers

If the user skips a question, proceed with cautious assumptions only if they explicitly ask to continue. Put all inferred details into the AI Product DNA `assumptions` field.

Do not invent specific technical mechanisms, datasets, business partnerships, or hardware capabilities.

## Scan Depth Profiles

Use these default profiles unless the user chooses otherwise.

### 简洁 Scan

Default recommendation. Use when the user wants a lightweight first-pass check.

- Comparison case target: 10 cases.
- Query count: about 8-12.
- Sources to inspect: about 10.
- Sources in final report: 5-8 key cases.
- Platforms: include 小红书 and B站 when available, plus one or two auxiliary searches if needed.
- Report length: compact HTML, about 4-6 sections.
- Best for quick hackathon screening, early idea checks, and live discussion.

### 详细 Scan

Use when the user wants a fuller but still practical check.

- Comparison case target: 30 cases.
- Query count: about 20-35.
- Sources to inspect: about 30.
- Sources in final report: 10-15 key cases.
- Platforms: include 小红书 and B站 when available; add web/GitHub/Product Hunt/Devpost/YouTube/V2EX as relevant.
- Report length: full HTML report, about 8-10 sections.
- Best for project positioning, demo day preparation, and stronger differentiation advice.

### 深度 Scan

Use when the user explicitly wants broad coverage.

- Comparison case target: as many relevant cases as feasible, capped at 100.
- Query count: 60+ if needed.
- Sources to inspect: up to 100.
- Sources in final report: 20-35 key cases, with appendix for lower-similarity cases.
- Platforms: 小红书, B站, web, GitHub, Product Hunt, Devpost, YouTube, Twitter/X, Reddit, V2EX, academic/HCI, patents, LinkedIn when relevant.
- Report length: expanded HTML report with evidence appendix and timeline.
- Best for startup positioning, grant applications, or research framing.

## Search Priority

Default coverage:

- 小红书: consumer scenarios, Chinese demos, lifestyle positioning, creator posts, audience reactions.
- B站: demo videos, hardware/prototype demos, subtitles, tutorials, product walkthroughs.
- Auxiliary web: product pages, AI directories, Product Hunt, Devpost, GitHub, YouTube, V2EX, Twitter/X, Reddit, academic/HCI, patents, RSS, LinkedIn.

Do not rank 小红书 or B站 in the final visual report. They are search channels, not report hierarchy.

Do not over-index on social posts. Social evidence shows pattern saturation and user perception; product pages, repos, videos, papers, and official pages are stronger prior-source evidence.

## Default Recommendation

If the user is unsure, choose `简洁`:

- It keeps the workflow lightweight enough for real use.
- It still catches the most obvious 小红书/B站 pattern overlap.
- The user can upgrade to `详细` if the first-pass result looks ambiguous or high-risk.
