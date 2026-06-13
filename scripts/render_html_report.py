#!/usr/bin/env python3
"""Render a designed static HTML AI product similarity report from JSON."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple


DNA_FIELDS: List[Tuple[str, str]] = [
    ("product_name", "产品名称"),
    ("one_sentence_pitch", "一句话定义"),
    ("problem", "解决的问题"),
    ("target_user", "目标用户"),
    ("usage_scenario", "使用场景"),
    ("user_input", "用户输入"),
    ("ai_capability", "AI 能力"),
    ("ai_workflow", "AI 工作流"),
    ("output", "输出形式"),
    ("interaction_form", "交互形式"),
    ("interface_or_hardware_form", "界面 / 硬件形态"),
    ("data_source", "数据来源"),
    ("technical_mechanism", "技术机制"),
    ("product_value", "产品价值"),
    ("demo_appeal", "Demo 吸引力"),
    ("novelty_claim", "创新主张"),
]

SCORE_FIELDS: List[Tuple[str, str]] = [
    ("problem", "问题"),
    ("target_user", "目标用户"),
    ("usage_scenario", "使用场景"),
    ("ai_capability", "AI 能力"),
    ("ai_workflow", "AI 工作流"),
    ("output", "输出"),
    ("interaction_form", "交互形式"),
    ("interface_or_hardware_form", "界面 / 硬件形态"),
    ("data_source", "数据来源"),
    ("technical_mechanism", "技术机制"),
    ("novelty_claim", "创新主张"),
]


def esc(value: Any, default: str = "Unknown") -> str:
    if value is None or value == "":
        return html.escape(default)
    if isinstance(value, list):
        return html.escape(", ".join(str(item) for item in value) if value else default)
    return html.escape(str(value))


def plain(value: Any, default: str = "Unknown") -> str:
    if value is None or value == "":
        return default
    if isinstance(value, list):
        return ", ".join(str(item) for item in value) if value else default
    return str(value)


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]+", "-", value.strip()).strip("-")
    return slug[:60] or "ai-product"


def risk_class(risk: Any) -> str:
    value = str(risk or "").lower()
    if "very" in value or "high" in value:
        return "risk-high"
    if "medium" in value:
        return "risk-medium"
    return "risk-low"


def score_class(score: Any) -> str:
    try:
        numeric = float(score)
    except (TypeError, ValueError):
        return "risk-low"
    if numeric >= 61:
        return "risk-high"
    if numeric >= 41:
        return "risk-medium"
    return "risk-low"


def list_items(values: Iterable[Any]) -> str:
    items = [f"<li>{esc(item, '')}</li>" for item in values if plain(item, "")]
    return "\n".join(items) if items else "<li>None recorded</li>"


def source_card(source: Dict[str, Any], index: int) -> str:
    url = plain(source.get("url"), "")
    link = f'<a href="{esc(url, "")}">{esc(url, "")}</a>' if url else "Unknown"
    matched = source.get("matched_dimensions") or []
    differences = source.get("important_differences") or []
    similarity = source.get("estimated_similarity")
    return f"""
    <article class="evidence-card">
      <div class="evidence-index">来源 {index:02d}</div>
      <div class="evidence-main">
        <h3>{esc(source.get("title"))}</h3>
        <dl class="source-meta">
          <div><dt>链接</dt><dd>{link}</dd></div>
          <div><dt>平台</dt><dd>{esc(source.get("platform"))}</dd></div>
          <div><dt>类型</dt><dd>{esc(source.get("source_type"))}</dd></div>
          <div><dt>年份</dt><dd>{esc(source.get("year"))}</dd></div>
        </dl>
        <p>{esc(source.get("summary"))}</p>
        <blockquote>{esc(source.get("evidence"), "未记录直接证据摘录。")}</blockquote>
        <p><strong>相似原因：</strong>{esc(source.get("similarity_reason"))}</p>
        <p><strong>重要差异：</strong>{esc(differences)}</p>
        <div class="chips">{''.join(f'<span>{esc(item, "")}</span>' for item in matched)}</div>
      </div>
      <div class="source-score {score_class(similarity)}">{esc(similarity, "N/A")}</div>
    </article>
    """


def render(payload: Dict[str, Any]) -> str:
    dna = payload.get("ai_product_dna") or payload.get("dna") or {}
    confidence = payload.get("dna_confidence") or {}
    sources = payload.get("sources") or []
    similarity = payload.get("similarity") or payload.get("similarity_scores") or {}
    dimension_scores = similarity.get("dimension_scores") or payload.get("dimension_scores") or {}
    explanations = similarity.get("dimension_explanations") or payload.get("dimension_explanations") or {}
    search = payload.get("search_strategy") or {}
    pattern = payload.get("pattern_analysis") or {}
    novelty = payload.get("novelty_diagnosis") or {}
    suggestions = payload.get("differentiation_suggestions") or []
    limitations = payload.get("limitations") or [
        "这不是法律意义上的抄袭判断。",
        "这不是原创性保证。",
        "搜索覆盖可能不完整。",
        "相似度分数是启发式判断。",
        "高相似来源需要人工复核。",
    ]
    report_date = plain(payload.get("report_date"), date.today().isoformat())
    product_name = plain(dna.get("product_name"), "AI Product Idea")
    overall = similarity.get("overall_similarity", "N/A")
    novelty_risk = similarity.get("novelty_risk", "Unknown")
    family = plain(pattern.get("family") or payload.get("detected_family"), "Unknown")
    scan_depth = plain(search.get("scan_depth"), "简洁")
    case_target = plain(search.get("case_target") or search.get("comparison_case_target"), "10")

    dna_rows = "\n".join(
        f"<tr><th>{label}</th><td>{esc(dna.get(key))}</td><td>{esc(confidence.get(key), 'unspecified')}</td></tr>"
        for key, label in DNA_FIELDS
    )
    score_rows = "\n".join(
        f"<tr><th>{label}</th><td class=\"num\">{esc(dimension_scores.get(key), '')}</td><td>{esc(explanations.get(key), '')}</td></tr>"
        for key, label in SCORE_FIELDS
    )
    evidence = "\n".join(source_card(source, index) for index, source in enumerate(sources, 1)) or "<p>No candidate sources were provided.</p>"
    dated = sorted([s for s in sources if s.get("year")], key=lambda s: str(s.get("year")))
    timeline = list_items([f"{plain(s.get('year'))}: {plain(s.get('title'))} ({plain(s.get('url'))})" for s in dated])

    if isinstance(novelty, dict):
        novelty_html = "\n".join(
            f"<li><strong>{esc(key.replace('_', ' ').title(), '')}:</strong> {esc(value)}</li>"
            for key, value in novelty.items()
        ) or "<li>Unknown</li>"
    else:
        novelty_html = f"<li>{esc(novelty)}</li>"

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AI 产品相似度查重报告 - {esc(product_name, '')}</title>
  <style>
    :root {{
      --bg: #f7fbf7;
      --paper: #ffffff;
      --paper-2: #f1faf4;
      --ink: #15251d;
      --muted: #65756c;
      --line: #d9eadf;
      --green: #16b873;
      --green-2: #0f8f5d;
      --lime: #92d84f;
      --mint: #dff8e9;
      --high: #c6465d;
      --medium: #a46e00;
      --low: #0f8f5d;
      --wash: #edf9f1;
      --gradient: linear-gradient(135deg, #0f8f5d 0%, #16b873 52%, #92d84f 100%);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background:
        radial-gradient(circle at 10% 6%, rgba(22,184,115,.13), transparent 30%),
        radial-gradient(circle at 86% 10%, rgba(146,216,79,.12), transparent 24%),
        linear-gradient(90deg, rgba(15,143,93,.055) 1px, transparent 1px),
        linear-gradient(0deg, rgba(15,143,93,.04) 1px, transparent 1px),
        var(--bg);
      background-size: auto, auto, 40px 40px, 40px 40px, auto;
      color: var(--ink);
      font-family: "Noto Sans SC", "PingFang SC", "Microsoft YaHei", "Aptos", sans-serif;
      font-size: 16px;
      line-height: 1.58;
    }}
    a {{ color: var(--green-2); overflow-wrap: anywhere; }}
    .page {{ max-width: 1180px; margin: 0 auto; padding: 36px 24px 72px; }}
    .cover {{
      background:
        linear-gradient(135deg, rgba(22,184,115,.12), rgba(146,216,79,.08) 52%, rgba(255,255,255,.90)),
        var(--paper);
      border: 1px solid var(--line);
      padding: clamp(28px, 5vw, 64px);
      position: relative;
      overflow: hidden;
      box-shadow: 0 24px 70px rgba(40, 91, 61, .12);
    }}
    .cover::before {{
      content: "";
      position: absolute;
      inset: 18px 18px auto 18px;
      height: 6px;
      background: var(--gradient);
      border-radius: 999px;
    }}
    .cover::after {{
      content: "";
      position: absolute;
      right: -58px;
      top: -42px;
      width: 220px;
      height: 220px;
      background:
        repeating-linear-gradient(135deg, rgba(15,143,93,.11) 0 8px, transparent 8px 16px),
        linear-gradient(135deg, rgba(22,184,115,.14), rgba(146,216,79,.10));
      transform: rotate(9deg);
      border: 1px solid rgba(15,143,93,.14);
    }}
    .eyebrow {{
      position: relative;
      z-index: 1;
      display: inline-flex;
      align-items: center;
      gap: 10px;
      color: #ffffff;
      font-size: .78rem;
      font-weight: 900;
      letter-spacing: .08em;
      text-transform: uppercase;
      background: var(--green);
      border: 1px solid rgba(15,143,93,.08);
      padding: 7px 11px;
    }}
    .eyebrow::before {{ content: ""; width: 28px; height: 6px; background: #ffffff; display: inline-block; opacity: .88; }}
    h1, h2, h3 {{ line-height: 1.12; margin: 0; }}
    h1 {{
      max-width: 13ch;
      margin-top: 22px;
      position: relative;
      z-index: 1;
      font-family: "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
      font-size: clamp(2.5rem, 7vw, 5.8rem);
      font-weight: 700;
      letter-spacing: 0;
    }}
    h2 {{
      font-family: "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
      font-size: clamp(1.55rem, 3vw, 2.35rem);
      margin-bottom: 18px;
    }}
    h3 {{ font-size: 1.1rem; margin-bottom: 10px; }}
    .subtitle {{ position: relative; z-index: 1; max-width: 68ch; color: #405047; font-size: 1.08rem; margin-top: 22px; }}
    .cover-meta {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin-top: 36px;
    }}
    .meta-box {{
      border-top: 1px solid var(--line);
      padding-top: 10px;
      min-width: 0;
      position: relative;
      z-index: 1;
    }}
    .meta-box span {{ display: block; color: var(--muted); font-size: .78rem; text-transform: uppercase; letter-spacing: .06em; }}
    .meta-box strong {{ font-variant-numeric: tabular-nums; }}
    .verdict {{
      display: grid;
      grid-template-columns: 1.1fr 1fr 1.4fr 1fr;
      gap: 1px;
      margin: 20px 0;
      background: var(--line);
      border: 1px solid var(--line);
    }}
    .verdict > div {{
      background:
        linear-gradient(180deg, #ffffff, #f6fbf7);
      padding: 20px;
      min-width: 0;
      position: relative;
      overflow: hidden;
    }}
    .verdict > div::after {{
      content: "";
      position: absolute;
      right: 12px;
      top: 12px;
      width: 34px;
      height: 34px;
      border-top: 3px solid var(--green);
      border-right: 3px solid var(--lime);
      opacity: .85;
    }}
    .score {{ font-family: "Noto Serif SC", Georgia, serif; font-size: 3.1rem; line-height: 1; font-variant-numeric: tabular-nums; }}
    .label {{ color: var(--muted); font-size: .78rem; text-transform: uppercase; letter-spacing: .06em; }}
    .risk-high {{ color: var(--high); }}
    .risk-medium {{ color: var(--medium); }}
    .risk-low {{ color: var(--low); }}
    section {{
      background:
        linear-gradient(180deg, rgba(22,184,115,.035), rgba(255,255,255,.90)),
        var(--paper);
      border: 1px solid var(--line);
      margin-top: 20px;
      padding: clamp(22px, 4vw, 40px);
      box-shadow: 0 14px 44px rgba(40, 91, 61, .09);
      position: relative;
      overflow: hidden;
    }}
    section::before {{
      content: "";
      position: absolute;
      left: 0;
      top: 0;
      width: 7px;
      height: 100%;
      background: var(--gradient);
      opacity: .95;
    }}
    table {{ width: 100%; border-collapse: collapse; font-size: .95rem; }}
    th, td {{ border-bottom: 1px solid var(--line); padding: 11px 10px; text-align: left; vertical-align: top; }}
    tr:nth-child(even) td, tr:nth-child(even) th {{ background: rgba(22,184,115,.035); }}
    th {{ width: 24%; color: #1d3d2c; font-weight: 900; }}
    td:last-child {{ color: var(--muted); }}
    .num {{ text-align: right; font-variant-numeric: tabular-nums; color: var(--ink) !important; }}
    .evidence-card {{
      display: grid;
      grid-template-columns: 90px minmax(0, 1fr) 72px;
      gap: 18px;
      padding: 20px 0;
      border-top: 1px solid var(--line);
      background: linear-gradient(90deg, rgba(22,184,115,.055), transparent 34%, rgba(146,216,79,.055));
      padding-left: 14px;
      padding-right: 14px;
    }}
    .evidence-index {{ color: var(--muted); font-size: .78rem; text-transform: uppercase; letter-spacing: .06em; }}
    .source-score {{ font-family: Georgia, "Times New Roman", serif; font-size: 2rem; text-align: right; font-variant-numeric: tabular-nums; }}
    .source-meta {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 8px 18px;
      margin: 8px 0 14px;
    }}
    .source-meta div {{ min-width: 0; }}
    dt {{ color: var(--muted); font-size: .72rem; text-transform: uppercase; letter-spacing: .06em; }}
    dd {{ margin: 2px 0 0; }}
    blockquote {{
      margin: 14px 0;
      padding: 12px 16px;
      border-left: 4px solid var(--green);
      background: linear-gradient(90deg, var(--wash), rgba(255,255,255,.85));
      color: #254334;
    }}
    .chips {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }}
    .chips span {{
      border: 1px solid var(--line);
      background: var(--wash);
      padding: 4px 8px;
      font-size: .78rem;
      color: #254334;
    }}
    .notice-grid {{ margin-top: 16px; }}
    .notice {{
      background: rgba(255,255,255,.78);
      border-left: 4px solid var(--green);
      border-top: 1px solid var(--line);
      border-right: 1px solid var(--line);
      border-bottom: 1px solid var(--line);
      padding: 14px 18px;
      position: relative;
      box-shadow: none;
      font-size: .92rem;
    }}
    .notice h3 {{ color: var(--green-2); margin-bottom: 8px; font-size: .95rem; }}
    .notice ul {{ margin: 0; }}
    .notice.final-note {{ margin-top: 30px; }}
    ul {{ padding-left: 1.2rem; }}
    li + li {{ margin-top: 8px; }}
    footer {{ color: var(--muted); font-size: .88rem; margin-top: 20px; text-align: center; }}
    @media (max-width: 820px) {{
      .cover-meta, .verdict, .source-meta {{ grid-template-columns: 1fr; }}
      .evidence-card {{ grid-template-columns: 1fr; }}
      .source-score {{ text-align: left; }}
      th {{ width: auto; }}
    }}
    @media print {{
      @page {{ size: A4; margin: 14mm; }}
      body {{ background: var(--bg); print-color-adjust: exact; -webkit-print-color-adjust: exact; }}
      .page {{ max-width: none; padding: 0; }}
      a {{ color: var(--ink); text-decoration: none; }}
    }}
  </style>
</head>
<body>
  <div class="page">
    <header class="cover">
      <div class="eyebrow">AI 产品相似度查重报告</div>
      <h1>{esc(product_name, "")}</h1>
      <p class="subtitle">{esc(dna.get("one_sentence_pitch"), "Conceptual prior-art and product-pattern similarity analysis.")}</p>
      <div class="cover-meta">
        <div class="meta-box"><span>报告日期</span><strong>{esc(report_date, "")}</strong></div>
        <div class="meta-box"><span>搜索模式</span><strong>{esc(scan_depth, "")}</strong></div>
        <div class="meta-box"><span>案例目标</span><strong>{esc(case_target, "")}</strong></div>
      </div>
    </header>

    <aside class="verdict">
      <div><div class="label">最终相似度</div><div class="score {score_class(overall)}">{esc(overall, "N/A")}</div></div>
      <div><div class="label">新颖性风险</div><strong class="{risk_class(novelty_risk)}">{esc(novelty_risk, "未知")}</strong></div>
      <div><div class="label">产品家族</div><strong>{esc(family, "未知")}</strong></div>
      <div><div class="label">有效来源</div><strong>{len(sources)}</strong></div>
    </aside>

    <main>
      <section>
        <h2>结论摘要</h2>
        <p>{esc(payload.get("main_finding") or pattern.get("main_finding") or pattern.get("summary"), "未记录摘要结论。")}</p>
      </section>

      <aside class="notice">
        <h3>本次搜索范围</h3>
        <ul>
          <li><strong>搜索模块：</strong>{esc(search.get("modules_used"))}</li>
          <li><strong>代表 query：</strong>{esc(search.get("representative_queries"))}</li>
          <li><strong>语言：</strong>{esc(search.get("languages"))}</li>
          <li><strong>来源类型：</strong>{esc(search.get("source_types"))}</li>
        </ul>
      </aside>

      <section>
        <h2>AI Product DNA</h2>
        <table>{dna_rows}</table>
      </section>

      <section>
        <h2>相似项目</h2>
        {evidence}
      </section>

      <section>
        <h2>相似度分解</h2>
        <table>{score_rows}</table>
      </section>

      <section>
        <h2>已有项目时间线</h2>
        <ul>{timeline}</ul>
      </section>

      <section>
        <h2>新颖性诊断</h2>
        <ol>{novelty_html}</ol>
      </section>

      <section>
        <h2>差异化建议</h2>
        <ol>{list_items(suggestions)}</ol>
      </section>
      <aside class="notice final-note">
        <h3>限制说明</h3>
        <ul>
          <li>{esc(search.get("limitations"), "未记录搜索限制。")}</li>
          {list_items(limitations)}
        </ul>
      </aside>
    </main>
    <footer>skill开发者：艺雨YiLight</footer>
  </div>
</body>
</html>
"""


def load_payload(path: str | None) -> Dict[str, Any]:
    try:
        if path:
            with open(path, "r", encoding="utf-8") as handle:
                return json.load(handle)
        return json.load(sys.stdin)
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Could not load input: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file. Reads stdin when omitted.")
    parser.add_argument("-o", "--output", help="Output HTML path. Defaults to a generated file name.")
    args = parser.parse_args()

    payload = load_payload(args.input)
    dna = payload.get("ai_product_dna") or payload.get("dna") or {}
    name = plain(dna.get("product_name"), "ai-product")
    output = args.output or f"ai_product_similarity_report_{slugify(name)}_{date.today().strftime('%Y%m%d')}.html"
    html_text = render(payload)
    Path(output).write_text(html_text, encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
