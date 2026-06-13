# Agent Reach Search Channels

Use this reference when Agent Reach is installed. Agent Reach is a selector, installer, health checker, and router for upstream internet tools. For this skill, use it only for search, read, transcript, and evidence-gathering operations that support AI product similarity analysis.

Source: Agent Reach installation and skill docs from `https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/install.md`.

## Safety And Workspace Rules

- Do not clone repos or create persistent files inside the user's workspace for Agent Reach operations.
- Use `/tmp/` or the system temp directory for temporary outputs.
- Use `~/.agent-reach/` only for Agent Reach config, tokens, and upstream tool data.
- Do not run `sudo`, modify system files, disable security settings, or install unlisted packages unless the user explicitly approves.
- For platforms requiring cookies, recommend a dedicated or secondary account.
- Prefer read-only operations. Do not post, comment, like, follow, or otherwise write unless the user explicitly asks and the platform risk is understood.

## Health And Backend Selection

Before using multi-backend platforms, run:

```bash
agent-reach doctor --json
```

Use each platform's `active_backend` when choosing commands. If Agent Reach is unavailable, record that limitation and use other available search tools.

Useful checks:

```bash
agent-reach doctor
agent-reach check-update
agent-reach watch
```

## Web Search And Reading

Use Exa for high-quality web, technical, and code-related discovery:

```bash
mcporter call 'exa.web_search_exa(query: "query", numResults: 5)'
mcporter call 'exa.get_code_context_exa(query: "code question", tokensNum: 3000)'
```

Use Jina Reader for general page extraction:

```bash
curl -s "https://r.jina.ai/https://example.com/article"
```

Use web-reader MCP when image retention or output format control is useful:

```bash
mcporter call 'web-reader.webReader(url: "https://example.com")'
mcporter call 'web-reader.webReader(url: "https://example.com", retain_images: true)'
mcporter call 'web-reader.webReader(url: "https://example.com", return_format: "text")'
```

Use RSS for product blogs, AI launch feeds, or news feeds:

```bash
python3 -c "import feedparser; [print(f'{e.title} — {e.link}') for e in feedparser.parse('FEED_URL').entries[:5]]"
```

AI product similarity use: discover public products, launch pages, startup pages, blog posts, product docs, technical writeups, and product family evidence.

## GitHub And Code Search

Use GitHub CLI for repositories, code, issues, releases, and metadata:

```bash
gh search repos "query" --sort stars --limit 10
gh search code "query" --language python
gh repo view owner/repo
gh issue list -R owner/repo --state open
gh release list -R owner/repo
gh api repos/owner/repo
```

AI product similarity use: find open-source prototypes, hackathon repos, implementation templates, README claims, demo links, stars, and repo dates.

## Twitter / X

Run `agent-reach doctor --json` and use the active backend.

Primary `twitter-cli` commands:

```bash
twitter search "query" -n 10
twitter feed -n 20
twitter tweet URL_OR_ID
twitter article URL_OR_ID
twitter user-posts @username -n 20
twitter user @username
```

Search retry chain:

1. Retry once: `twitter search "query" -n 10`
2. Upgrade and retry: `pipx upgrade twitter-cli && twitter search "query" -n 10`
3. Desktop fallback: `opencli twitter search "query" -f yaml`
4. If search is still unavailable, use `twitter feed`, `twitter user-posts`, or direct tweet/article reads.

AI product similarity use: find launches, maker posts, repeated hackathon phrasing, complaints, and discussions around similar AI ideas.

## Reddit

Reddit requires login state. Run `agent-reach doctor --json` and choose the active backend.

OpenCLI desktop backend:

```bash
opencli reddit search "query" -f yaml
opencli reddit read POST_ID -f yaml
opencli reddit subreddit LocalLLaMA -f yaml
opencli reddit hot -f yaml
opencli reddit popular -f yaml
opencli reddit subreddit-info LocalLLaMA -f yaml
```

rdt-cli backend:

```bash
rdt search "query" --limit 10
rdt read POST_ID
rdt sub python --limit 20
rdt popular --limit 10
rdt all --limit 10
```

AI product similarity use: find niche community reception, repeated project ideas, user pain points, and product comparisons.

## XiaoHongShu / 小红书

Run `agent-reach doctor --json` and choose the active backend. XiaoHongShu requires login state for reliable use.

OpenCLI desktop backend:

```bash
opencli xiaohongshu search "query" -f yaml
opencli xiaohongshu note "NOTE_URL" -f yaml
opencli xiaohongshu comments NOTE_ID -f yaml
opencli xiaohongshu feed -f yaml
opencli xiaohongshu user USER_ID -f yaml
```

xiaohongshu-mcp server backend:

```bash
mcporter call 'xiaohongshu.check_login_status()' --timeout 120000
mcporter call 'xiaohongshu.get_login_qrcode()' --timeout 120000
mcporter call 'xiaohongshu.search_feeds(keyword: "query")' --timeout 120000
mcporter call 'xiaohongshu.get_feed_detail(feed_id: "...", xsec_token: "...")' --timeout 120000
```

xhs-cli legacy backend:

```bash
xhs search "query"
xhs read NOTE_ID_OR_URL
xhs comments NOTE_ID_OR_URL
xhs hot
xhs feed
```

Important: XiaoHongShu uses `xsec_token`; search or feed first, then read using the returned full URL or ID/token. Avoid high-frequency crawling.

AI product similarity use: find Chinese consumer demos, lifestyle product positioning, creator reactions, and informal product-family saturation.

If OpenCLI/xiaohongshu-mcp/xhs-cli are unavailable, do not treat a raw `xiaohongshu.com` page load as successful search coverage. The page may be JavaScript-rendered or login-influenced, and visible HTML may not contain reliable note cards. Report 小红书 as unavailable or partially covered.

## Bilibili / B站

Do not use `yt-dlp` for Bilibili. Use `bili-cli` or OpenCLI.

```bash
bili search "query" --type video -n 5
bili hot -n 10
bili rank -n 10
bili video BVxxx
bili audio BVxxx
opencli bilibili subtitle BVxxx
opencli bilibili search "query" -f yaml
opencli bilibili video BVxxx -f yaml
```

Zero-config API fallback:

```bash
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
curl -s -c /tmp/bili_ck.txt -o /dev/null -A "$UA" "https://www.bilibili.com/"
curl -s -b /tmp/bili_ck.txt -A "$UA" -e "https://www.bilibili.com/" \
  "https://api.bilibili.com/x/web-interface/search/all/v2?keyword=QUERY&page=1"
```

AI product similarity use: find Chinese demo videos, subtitles, hardware demos, creator comparisons, and comments around similar AI products.

If `bili` is unavailable, a best-effort public API fallback can be attempted and should be labeled as such. Only cite results after extracting actual video entries from `result_type=video`.

## YouTube

Use `yt-dlp` for YouTube metadata, search, subtitles, and comments:

```bash
yt-dlp --dump-json "URL"
yt-dlp --dump-json "ytsearch5:query"
yt-dlp --write-sub --write-auto-sub --sub-lang "zh-Hans,zh,en" --skip-download -o "/tmp/%(id)s" "URL"
yt-dlp --write-comments --skip-download --write-info-json \
  --extractor-args "youtube:max_comments=20" \
  -o "/tmp/%(id)s" "URL"
```

If no subtitles exist, use transcription when configured:

```bash
agent-reach transcribe "https://www.youtube.com/watch?v=VIDEO_ID"
agent-reach transcribe ./local_audio.mp3 -o /tmp/transcript.txt
```

AI product similarity use: find demo videos, launch videos, walkthroughs, user comments, and repeated demo claims.

## V2EX

V2EX public API requires no authentication:

```bash
curl -s "https://www.v2ex.com/api/topics/hot.json" -H "User-Agent: agent-reach/1.0"
curl -s "https://www.v2ex.com/api/topics/show.json?node_name=python&page=1" -H "User-Agent: agent-reach/1.0"
curl -s "https://www.v2ex.com/api/topics/show.json?id=TOPIC_ID" -H "User-Agent: agent-reach/1.0"
curl -s "https://www.v2ex.com/api/replies/show.json?topic_id=TOPIC_ID&page=1" -H "User-Agent: agent-reach/1.0"
curl -s "https://www.v2ex.com/api/members/show.json?username=USERNAME" -H "User-Agent: agent-reach/1.0"
```

AI product similarity use: find Chinese developer discussion, indie product reactions, and AI tool comparisons.

## LinkedIn

LinkedIn scraper requires valid login state. Use when company, hiring, founder, or job-signal evidence matters.

```bash
mcporter call 'linkedin-scraper.get_person_profile(linkedin_url: "https://linkedin.com/in/username")'
mcporter call 'linkedin-scraper.search_people(keyword: "AI engineer", limit: 10)'
mcporter call 'linkedin-scraper.get_company_profile(linkedin_url: "https://linkedin.com/company/xxx")'
mcporter call 'linkedin-scraper.search_jobs(keyword: "software engineer", limit: 10)'
```

Fallback:

```bash
curl -s "https://r.jina.ai/https://linkedin.com/in/username"
```

AI product similarity use: confirm company existence, hiring around a product category, founder/company profiles, and job-market signals.

## Xiaoyuzhou / 小宇宙 Podcasts

Use podcast transcription when a relevant episode is found and Groq/OpenAI transcription is configured:

```bash
~/.agent-reach/tools/xiaoyuzhou/transcribe.sh --polish "https://www.xiaoyuzhoufm.com/episode/EPISODE_ID"
agent-reach transcribe "AUDIO_OR_VIDEO_URL"
```

AI product similarity use: extract discussion evidence from podcast episodes about AI products, startups, design demos, or market categories.

## Xueqiu / 雪球

Agent Reach supports Xueqiu as an optional channel for stock行情 and hot posts when cookies are configured. Use it only when the AI product similarity question needs public company, market, or investor-discussion context.

Configuration usually requires:

```bash
agent-reach configure --from-browser chrome
agent-reach configure proxy http://user:pass@ip:port
```

If no command route is available in `agent-reach doctor --json`, state that Xueqiu was unavailable and use other public finance/news sources.

## Evidence Extraction For This Skill

For each Agent Reach result, normalize into `source_extraction_schema.md`:

- `title`
- `url`
- `source_type`
- `platform`
- `year`
- `module`
- `queries`
- `summary`
- `evidence`
- `matched_dimensions`
- `estimated_similarity`
- `similarity_reason`
- `important_differences`
- `uncertainties`

Do not over-count many social posts that repeat the same source. Merge posts pointing to the same product, repo, video, paper, or launch page.
