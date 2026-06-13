# Search Query Patterns

Generate queries from AI Product DNA. Use broad and narrow searches so the scan captures direct products, product-family overlap, and hidden demo patterns.

## Query Counts

- Quick scan: at least 15 queries.
- Deep scan: at least 30 queries.
- Default language coverage: English and Chinese unless the user restricts language.

## Query Categories

1. Direct product keyword queries: `"<product phrase>"`, `"<product phrase>" AI`.
2. Synonym and paraphrase queries: alternate names, metaphors, user-language variants.
3. AI capability queries: `LLM`, `AI agent`, `computer vision`, `RAG`, `voice AI`, `recommendation`, `memory`.
4. Target user queries: `AI <capability> for students`, `AI <workflow> for elders`.
5. Workflow queries: combine input, transformation, and output.
6. Interface or hardware form queries: `desktop companion`, `AI mirror`, `receipt printer AI`, `browser agent`.
7. Demo pattern queries: `hackathon demo`, `prototype`, `Tamagotchi`, `copilot for`, `wrapper`.
8. Product-market queries: `startup`, `app`, `tool`, `SaaS`, `product`, `launch`.
9. Hackathon-specific queries: `site:devpost.com`, `MLH`, university hackathon pages.
10. GitHub/open-source queries: `site:github.com`, repo-specific keyword combinations.
11. Academic/HCI queries: `HCI`, `CHI`, `UIST`, `IUI`, `CSCW`, `HRI`, `arXiv`, `paper`.
12. Patent/prior-art queries: `patent`, `prior art`, `invention`, `device`.
13. Chinese web queries: Chinese translations of target user, capability, workflow, form factor, and demo.
14. Broad AI product family queries: `AI companion`, `AI tutor`, `AI meeting assistant`, `AI browser agent`, `AI copilot for <domain>`.

## Platform Patterns

Use platform-specific searches when relevant:

```text
site:devpost.com "<idea keywords>"
site:github.com "<idea keywords>"
site:producthunt.com "<idea keywords>"
site:youtube.com "<idea keywords> demo"
site:bilibili.com "<Chinese idea keywords>"
site:acm.org "<idea keywords>" HCI
site:arxiv.org "<idea keywords>"
site:patents.google.com "<idea keywords>"
```

When Agent Reach is installed, map query groups to upstream channels:

- Exa: broad English web/product/research discovery.
- Jina Reader or web-reader: extract content from source URLs.
- GitHub: repos, code, templates, hackathon open-source demos.
- Twitter/X: real-time product launches, builder posts, discussion, complaints.
- Reddit: community discussion, niche subreddits, product feedback.
- 小红书: Chinese consumer use cases, lifestyle demos, creator posts.
- Bilibili: Chinese demos, hardware/product videos, subtitles.
- YouTube: international demo videos, launch videos, comments, subtitles.
- V2EX: Chinese developer and product-builder discussion.
- RSS: product blogs, AI tool feeds, launch feeds.
- LinkedIn: company, people, hiring, and startup signals.
- 小宇宙: podcast episodes and transcripts when an AI product is discussed in audio.

## Example: AI Pet Companion

```text
AI pet companion
LLM desktop pet
AI Tamagotchi
AI companion device
emotional AI companion
AI hardware companion
desktop AI companion robot
LLM emotional companion
AI pet hackathon
AI companion hackathon project
site:devpost.com AI pet companion
site:devpost.com LLM Tamagotchi
site:github.com LLM pet companion
site:producthunt.com AI companion
site:youtube.com AI pet companion demo
AI 陪伴宠物
AI 桌面宠物
LLM 情绪陪伴硬件
AI 电子宠物 项目
AI 陪伴机器人 demo
```

## Example: AI Bartender

```text
AI bartender
AI cocktail recommender
robotic bartender AI
LLM cocktail generator
personalized drink recommender
emotion-aware cocktail generator
AI bartender hackathon
site:devpost.com AI bartender
site:github.com AI cocktail recommender
site:producthunt.com AI bartender
AI 调酒
智能调酒机
AI 鸡尾酒推荐
情绪饮品 推荐
调酒机器人 AI
```

## Expansion Heuristics

Combine dimensions in multiple ways:

- `AI capability + target user`
- `AI capability + output`
- `workflow verb + interface form`
- `hardware form + AI`
- `demo appeal + hackathon`
- `novelty claim + product family`
- Chinese translation + platform term

Avoid searching only the proposed product name. Most similar projects use different names.
