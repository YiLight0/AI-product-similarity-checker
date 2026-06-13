# Internal Search Modules

Use modules selectively based on the AI Product DNA. Default to General Web, Hackathon, AI Product Directory, GitHub/Open Source, Chinese Web, Demo/Video, Social/Community, and Pattern Detection.

When Agent Reach is installed, use `agent_reach_search_channels.md` as the command router for collection. Run `agent-reach doctor --json` before Twitter/X, Reddit, 小红书, Bilibili subtitles, or other multi-backend channels, then choose the active backend. Store temporary outputs in `/tmp/` or the system temp directory, not inside the user's workspace.

## General Web Search Module

Purpose: Find public pages, product pages, blog posts, news, demos, portfolios, and launch pages.

Use for every AI product idea. Search product name, capability, target user, workflow, interaction form, output, and novelty claim. With Agent Reach, prefer Exa search for discovery and Jina Reader or web-reader for page extraction.

Output:

```json
{
  "module": "general_web_search",
  "queries_used": [],
  "candidate_sources": []
}
```

## Hackathon Project Search Module

Purpose: Find similar hackathon submissions and demo-day projects.

Priority sources: Devpost, Major League Hacking, university hackathon pages, demo-day pages, winner announcements, and hackathon blog posts.

Example queries:

```text
site:devpost.com "AI pet"
site:devpost.com "LLM companion"
site:devpost.com "AI tutor"
hackathon "AI pet companion"
hackathon "AI bartender"
hackathon "AI study buddy"
```

Look for whether the project won awards, uses the same demo appeal, shares the same workflow, or only shares a broad theme.

## AI Product Directory Search Module

Purpose: Find commercial or semi-commercial AI tools in AI directories.

Priority sources: Product Hunt, There's An AI For That, Futurepedia, SaaS AI lists, startup directories, app directories.

Look for product maturity, target user, pricing or availability, positioning, core workflow, and overlap with the novelty claim.

## Product Launch Search Module

Purpose: Find Product Hunt launches, startup landing pages, and public launch announcements.

Example queries:

```text
site:producthunt.com "AI companion"
site:producthunt.com "AI tutor"
site:producthunt.com "AI travel planner"
site:producthunt.com "AI agent"
```

Capture launch year, product positioning, feature description, and whether the idea is an AI wrapper around a known workflow.

## GitHub / Open Source Search Module

Purpose: Find existing repositories, prototypes, templates, demo code, and open-source versions.

Example queries:

```text
site:github.com "AI pet companion"
site:github.com "LLM Tamagotchi"
site:github.com "cocktail recommender"
site:github.com "AI travel planner"
site:github.com "browser agent"
```

Check README summaries, tech stack, demo links, repo age, completeness, and whether the repo implements a similar AI workflow.

With Agent Reach, use `gh search repos`, `gh search code`, and Exa code-context search for implementation overlap.

## Academic / HCI Search Module

Use when the idea involves HCI, AI hardware, companion agents, education, creativity tools, agentic interaction, robotics, social computing, or user studies.

Search terms should include `paper`, `HCI`, `CHI`, `UIST`, `TEI`, `DIS`, `IUI`, `CSCW`, `HRI`, `arXiv`, `ACM`, or `IEEE`.

Look for similar interaction concepts, system designs, evaluations, social robots, or AI-mediated workflows.

## Patent / Prior-Art Search Module

Use when the idea has a hardware device, physical output, robotics mechanism, or strong invention framing. Search Google Patents or public patent databases for broad concepts. Do not provide legal infringement conclusions.

## Chinese Web Search Module

Purpose: Capture Chinese-language projects, demos, hardware products, hackathon pages, app listings, Bilibili videos, Xiaohongshu posts, Zhihu discussions, and startup pages.

Translate not only the product name but also capability, target user, workflow, and hardware form.

With Agent Reach, use 小红书 search/read routes for consumer sentiment and creator demos, Bilibili search/video/subtitle routes for demo videos, and V2EX routes for developer/community discussion.

If Agent Reach/OpenCLI is not installed, do not imply that 小红书 was fully searched. A public web page may load, but login-gated or JavaScript-rendered note data may not be reliably extractable. State this as a coverage limitation.

## Demo / Video Search Module

Use when demo appeal matters, especially physical devices, voice interaction, robotics, AI pets, smart mirrors, printers, toys, or live generation.

Search YouTube, Bilibili, demo pages, and social posts. Capture what is visibly demonstrated versus what is claimed. With Agent Reach, use `yt-dlp` for YouTube metadata/subtitles/search/comments, `bili` for Bilibili search/video/hot/rank, and `opencli bilibili subtitle` when subtitles are needed.

If `bili` is unavailable, Bilibili's public web search API can sometimes be used as a read-only fallback. Treat it as best-effort and inspect whether `result_type=video` contains relevant results before citing it as evidence.

## Social / Community Discussion Module

Purpose: Find how builders and users discuss similar ideas on Twitter/X, Reddit, 小红书, Bilibili, V2EX, and similar communities.

Use when judging whether an idea is already common, meme-like, repeatedly built in hackathons, or crowded in a consumer/community setting.

Capture:

- recurring phrasing such as `AI companion`, `AI wrapper`, `copilot for X`, `LLM pet`, or Chinese equivalents
- user complaints and unmet needs
- repeated demo formats
- links from posts to products, repos, or videos
- evidence that the pattern is common versus isolated

Do not treat social popularity as proof of product existence. Use it as pattern and market-context evidence.

## Repeated AI Product Pattern Detection Module

After collecting sources, compare the idea against the taxonomy in `ai_product_pattern_taxonomy.md`. Identify whether the idea belongs to a crowded pattern and whether the novelty comes from packaging, workflow, target user, data source, deployment, or interaction form.
