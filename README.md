# AI Product Similarity Checker

一个用于 **AI 产品 idea 查重** 的 Codex / Agent Skill。

## 为什么做这个 Skill

现在 AI 产品同质化越来越严重：很多项目都在做相似的 AI companion、AI tutor、AI copilot、AI wrapper、AI 硬件 demo，差异往往只是包装、场景或界面换了一层。尤其在黑客松比赛里，参赛者经常会遇到一个尴尬问题：

> 这个 idea 是不是已经被很多人做过了？

传统的论文查重、代码查重、专利检索，并不适合直接判断一个 AI 产品概念是否撞车。AI 产品的重复往往不是名字相同，而是 **产品逻辑、AI workflow、目标用户、交互方式、输出形式、demo pattern 和创新主张高度重合**。

所以这个 Skill 的目标是建立一套面向 AI 产品的查重机制：在做 demo、立项、参赛或路演之前，帮助团队快速扫描公开资料，找出相似项目，判断概念重合度，并给出差异化建议。

它不是法律意义上的抄袭判定工具，也不会断言某个团队“抄袭”。它更像一份 AI 产品版的 Turnitin-style conceptual similarity report，用来辅助创新判断和产品定位。

## 适合谁用

- 黑客松团队：提交前检查 idea 是否撞车。
- AI 产品经理 / 创业者：立项前判断赛道是否拥挤。
- 独立开发者：做 demo 前寻找相似开源项目和竞品。
- 投资人 / 评委 / 导师：快速理解某个 AI idea 的 prior-art overlap。
- Agent / Codex 用户：让智能体按固定流程完成 AI 产品相似度分析。

## 核心能力

- 先通过 intake 问题澄清 idea、创新点、目标用户和产品形态。
- 抽取结构化 `AI Product DNA`。
- 生成中英文、多平台、多角度搜索 query。
- 搜索公开来源，包括 Web、GitHub、Product Hunt、Devpost、YouTube、Bilibili、小红书、Reddit、Twitter/X、V2EX、论文和专利等。
- 合并、去重和规范化不同搜索模块返回的来源。
- 按维度计算 AI 产品概念相似度。
- 识别常见重复产品家族，例如 AI companion、AI tutor、AI wrapper、AI copilot for X。
- 对明显差异点降权，例如“手机模块化 AI 外设”相对“独立 AI 相机/打印设备”应显著降低重合率。
- 默认生成中文 HTML 静态报告，并可转成 PDF。
- 输出明确的差异化建议，而不是只给一个分数。

## 仓库结构

```text
ai-product-similarity-checker/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── agent_reach_search_channels.md
│   ├── ai_product_dna_schema.md
│   ├── ai_product_pattern_taxonomy.md
│   ├── html_pdf_report_design.md
│   ├── intake_questions_and_scope.md
│   ├── internal_search_modules.md
│   ├── limitations_and_safety.md
│   ├── report_template.md
│   ├── search_query_patterns.md
│   ├── similarity_rubric.md
│   └── source_extraction_schema.md
├── scripts/
│   ├── html_to_pdf.py
│   ├── merge_sources.py
│   ├── render_html_report.py
│   ├── render_markdown_report.py
│   └── score_similarity.py
└── assets/
    ├── html_report_template.html
    └── sample_report.md
```

真正被 Codex 加载的是根目录下的 `SKILL.md`。`references/` 存放分析流程、评分规则、搜索策略和报告模板；`scripts/` 提供评分、来源合并、报告渲染和 PDF 转换工具。

## 安装到 Codex Skills

把这个目录复制到 Codex 的 skills 目录：

```powershell
Copy-Item -Recurse . "$env:USERPROFILE\.codex\skills\ai-product-similarity-checker"
```

如果目标目录已存在，可以先删除旧版本后再复制：

```powershell
Remove-Item -Recurse -Force "$env:USERPROFILE\.codex\skills\ai-product-similarity-checker"
Copy-Item -Recurse . "$env:USERPROFILE\.codex\skills\ai-product-similarity-checker"
```

也可以直接从 GitHub 克隆到 skills 目录：

```powershell
git clone git@github.com:YiLight0/AI-product-similarity-checker.git "$env:USERPROFILE\.codex\skills\ai-product-similarity-checker"
```

## 如何触发

安装后，在 Codex 里提出类似请求即可触发：

```text
帮我查一下这个 AI 产品 idea 有没有人做过。
```

```text
这个黑客松 AI idea 会不会太常见？
```

```text
帮我做一份 AI 产品查重报告。
```

```text
这个 AI agent 工具和已有项目像不像？
```

```text
这个 AI wrapper 有没有差异化？
```

## 推荐使用流程

1. 用户提出 AI 产品 idea。
2. Agent 先询问 intake 问题，澄清产品定义。
3. Agent 抽取 `AI Product DNA`。
4. Agent 按“简洁 / 详细 / 深度”选择扫描范围。
5. Agent 生成中英文、多平台搜索 query。
6. Agent 搜索公开来源并提取证据。
7. Agent 合并和去重相似来源。
8. Agent 按维度评分并识别重复产品模式。
9. Agent 生成 HTML 报告。
10. 如果环境支持，Agent 继续导出 PDF。

## Intake 问题

默认先问这些问题，而不是立刻搜索：

1. 这个 AI 产品 idea 用一两句话怎么描述？
2. 目标用户是谁？他们在什么场景使用？
3. 你认为最重要的 1-3 个创新点是什么？
4. 核心 AI workflow 是什么？例如：用户输入 -> AI 处理 -> 输出 / 动作。
5. 产品形态是什么：App、网页工具、agent、硬件、可穿戴、机器人、浏览器插件，还是其它？
6. 有没有你已经担心会撞车的类似产品？
7. 希望扫描模式是简洁、详细还是深度？不确定时默认简洁。

快速版：

```text
1. Idea:
2. Claimed innovation:
3. Target user/scenario:
4. Product form:
5. 扫描模式：简洁 / 详细 / 深度
```

如果用户要求直接继续，Agent 可以谨慎推断，并把所有推断写入 `assumptions`。

## 扫描模式

| 模式 | 适合场景 | 案例目标 | 报告重点来源 |
|---|---|---:|---:|
| 简洁 | 默认推荐，快速初筛 | 约 10 个案例 | 5-8 个关键案例 |
| 详细 | demo 前检查或产品定位 | 约 30 个案例 | 10-15 个关键案例 |
| 深度 | 重要比赛、融资、立项前 | 最多约 100 个案例 | 20-35 个关键案例 |

默认覆盖：

- 小红书：中文消费场景、生活方式包装、用户讨论、创作者 demo。
- Bilibili：视频 demo、硬件原型、教程、字幕、UP 主讲解。
- Web / GitHub / Product Hunt / Devpost / YouTube / Reddit / Twitter/X / V2EX / 论文 / 专利 / LinkedIn / RSS 等辅助渠道。

## AI Product DNA

搜索前会把 idea 拆成结构化 DNA：

```json
{
  "product_name": "",
  "one_sentence_pitch": "",
  "problem": "",
  "target_user": "",
  "usage_scenario": "",
  "user_input": "",
  "ai_capability": "",
  "ai_workflow": "",
  "output": "",
  "interaction_form": "",
  "interface_or_hardware_form": "",
  "data_source": "",
  "technical_mechanism": "",
  "product_value": "",
  "demo_appeal": "",
  "novelty_claim": "",
  "business_or_deployment_context": "",
  "assumptions": []
}
```

## 相似度评分

总分为 `0-100`。评分重点不是名字是否相同，而是 AI capability、AI workflow、目标用户、交互方式和输出形式是否相似。

默认维度权重：

```python
weights = {
    "problem": 0.08,
    "target_user": 0.08,
    "usage_scenario": 0.08,
    "ai_capability": 0.16,
    "ai_workflow": 0.18,
    "output": 0.10,
    "interaction_form": 0.10,
    "interface_or_hardware_form": 0.08,
    "data_source": 0.06,
    "technical_mechanism": 0.04,
    "novelty_claim": 0.04
}
```

风险解释：

| 分数 | Novelty Risk | 含义 |
|---:|---|---|
| 0-40 | Low | 只发现弱主题相关，或暂时没有强相似来源 |
| 41-60 | Medium | 有相似产品，但 workflow、用户或输出仍有明显差异 |
| 61-80 | High | 多个维度强重合 |
| 81-100 | Very High | 产品逻辑几乎同构，可能主要是包装差异 |

评分会对真正影响产品定义的差异降权。比如形态、使用方式、用户仪式、输入输出完全不同，就不应该因为都用了 LLM 或都能生成图片而给出过高重合率。

## 报告输出

推荐输出路径：

```text
reports/ai_product_similarity_report_<slug>_<YYYYMMDD>.html
reports/ai_product_similarity_report_<slug>_<YYYYMMDD>.pdf
```

报告内容包括：

- Executive Summary
- AI Product DNA
- Search Scope
- Closest Prior Products / Posts / Projects / Demos
- Similarity Breakdown
- Repeated AI Product Pattern Analysis
- Prior-Art Timeline
- Novelty Diagnosis
- Differentiation Suggestions
- Limitations

报告默认中文，语气应保持分析性和非指控性。建议使用 “conceptual similarity / prior-art overlap / repeated AI product pattern / common AI product family / limited differentiation / unclear novelty / strong overlap” 等表达，避免使用“抄袭”“偷”“完全没原创”等断言。

## 脚本用法

### 计算相似度

从 JSON 文件读取：

```powershell
python .\scripts\score_similarity.py input.json
```

从标准输入读取：

```powershell
@'
{
  "dimension_scores": {
    "problem": 60,
    "target_user": 70,
    "usage_scenario": 65,
    "ai_capability": 85,
    "ai_workflow": 80,
    "output": 75,
    "interaction_form": 70,
    "interface_or_hardware_form": 50,
    "data_source": 40,
    "technical_mechanism": 45,
    "novelty_claim": 90
  }
}
'@ | python .\scripts\score_similarity.py
```

输出示例：

```json
{
  "overall_similarity": 70,
  "novelty_risk": "High",
  "used_dimensions": {
    "problem": 60.0,
    "target_user": 70.0
  },
  "skipped_dimensions": []
}
```

### 合并和去重来源

```powershell
python .\scripts\merge_sources.py sources_a.json sources_b.json
```

功能：

- 按 URL 去重。
- URL 缺失时按 `title + platform` 近似去重。
- 合并 `matched_dimensions`。
- 保留更高质量的 summary 和 evidence。
- `estimated_similarity` 取更高值。
- 按相似度排序。

### 生成 HTML 报告

```powershell
python .\scripts\render_html_report.py report_data.json -o reports\ai_product_similarity_report_demo_20260613.html
```

### 转换为 PDF

```powershell
python .\scripts\html_to_pdf.py reports\ai_product_similarity_report_demo_20260613.html reports\ai_product_similarity_report_demo_20260613.pdf
```

PDF 转换依赖 Playwright 和 Chromium：

```powershell
python -m pip install playwright
python -m playwright install chromium
```

如果 PDF 转换失败，仍应交付 HTML，并说明 PDF 阻塞原因。

### 生成 Markdown 报告备用

```powershell
python .\scripts\render_markdown_report.py report_data.json
```

## 报告输入 JSON 最小示例

```json
{
  "ai_product_dna": {
    "product_name": "AI Pet Device",
    "one_sentence_pitch": "A small AI pet device for companionship."
  },
  "search_strategy": {
    "scan_depth": "简洁",
    "case_target": 10,
    "modules_used": ["xiaohongshu", "bilibili", "web"],
    "representative_queries": ["AI 桌面宠物", "LLM desktop pet"],
    "languages": ["Chinese", "English"],
    "source_types": ["posts", "videos", "web pages"],
    "limitations": "Some login-only content may be unavailable."
  },
  "similarity": {
    "overall_similarity": 76,
    "novelty_risk": "High",
    "dimension_scores": {
      "ai_capability": 85,
      "ai_workflow": 82
    },
    "dimension_explanations": {
      "ai_capability": "LLM companion overlap.",
      "ai_workflow": "Similar memory workflow."
    }
  },
  "pattern_analysis": {
    "family": "AI Companion / AI Pet",
    "summary": "This fits a common LLM companion pattern."
  },
  "sources": [
    {
      "title": "Example 小红书 AI 宠物笔记",
      "url": "https://example.com/xhs",
      "platform": "小红书",
      "source_type": "social_post",
      "year": 2025,
      "estimated_similarity": 78,
      "matched_dimensions": ["ai_capability", "demo_appeal"],
      "summary": "Sample source.",
      "evidence": "Sample evidence.",
      "similarity_reason": "Similar companion positioning.",
      "important_differences": ["Different hardware."]
    }
  ],
  "novelty_diagnosis": {
    "common": "LLM pet companion",
    "potentially_original": "Physical interaction detail",
    "unclear": "Sensor design"
  },
  "differentiation_suggestions": [
    "Narrow the target user.",
    "Add a non-generic physical interaction."
  ],
  "main_finding": "The idea has strong overlap with common AI pet companion demos."
}
```

## 验证

验证 skill 结构：

```powershell
$env:PYTHONUTF8='1'
python "$env:USERPROFILE\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .
```

期望输出：

```text
Skill is valid!
```

脚本编译检查：

```powershell
python -m py_compile `
  .\scripts\score_similarity.py `
  .\scripts\merge_sources.py `
  .\scripts\render_markdown_report.py `
  .\scripts\render_html_report.py `
  .\scripts\html_to_pdf.py
```

## 安全和限制

这个 Skill 必须避免输出：

- “这个 idea 是抄袭。”
- “这个产品偷了别人。”
- “这个 idea 完全没有价值。”
- “网上没搜到，所以一定没人做过。”
- “我确定这是全球首创。”

报告需要明确说明：

- 这不是法律抄袭判断。
- 这不是原创性保证。
- 搜索覆盖可能不完整。
- 私有 hackathon 提交、未公开 demo、删除页面、未索引内容可能被遗漏。
- 相似度分数是启发式判断。
- 高相似来源需要人工复核。

## 当前状态

当前版本已经包含：

- 完整 Codex Skill 主文件。
- Agent Reach 搜索渠道整合说明。
- 小红书优先、B站其次的中文查重搜索策略。
- 预搜索 intake 问题。
- 简洁 / 详细 / 深度扫描模式。
- 结构化来源 schema。
- 相似度评分脚本。
- 来源合并去重脚本。
- Markdown 备用报告生成脚本。
- HTML 报告生成脚本。
- HTML 转 PDF 脚本。
- HTML 报告模板和示例报告。
