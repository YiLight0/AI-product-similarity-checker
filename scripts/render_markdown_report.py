#!/usr/bin/env python3
"""Render an AI Product Similarity Report from structured JSON."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, Iterable, List


DNA_FIELDS = [
    ("product_name", "Product Name"),
    ("one_sentence_pitch", "One-Sentence Pitch"),
    ("problem", "Problem"),
    ("target_user", "Target User"),
    ("usage_scenario", "Usage Scenario"),
    ("user_input", "User Input"),
    ("ai_capability", "AI Capability"),
    ("ai_workflow", "AI Workflow"),
    ("output", "Output"),
    ("interaction_form", "Interaction Form"),
    ("interface_or_hardware_form", "Interface / Hardware Form"),
    ("data_source", "Data Source"),
    ("technical_mechanism", "Technical Mechanism"),
    ("product_value", "Product Value"),
    ("demo_appeal", "Demo Appeal"),
    ("novelty_claim", "Novelty Claim"),
]

SCORE_FIELDS = [
    ("problem", "Problem"),
    ("target_user", "Target User"),
    ("usage_scenario", "Usage Scenario"),
    ("ai_capability", "AI Capability"),
    ("ai_workflow", "AI Workflow"),
    ("output", "Output"),
    ("interaction_form", "Interaction Form"),
    ("interface_or_hardware_form", "Interface / Hardware Form"),
    ("data_source", "Data Source"),
    ("technical_mechanism", "Technical Mechanism"),
    ("novelty_claim", "Novelty Claim"),
]


def text(value: Any, default: str = "Unknown") -> str:
    if value is None or value == "":
        return default
    if isinstance(value, list):
        return ", ".join(str(item) for item in value) if value else default
    return str(value).replace("\n", " ").strip()


def bullet_list(values: Iterable[Any]) -> str:
    items = [f"- {text(value)}" for value in values if text(value, "")]
    return "\n".join(items) if items else "- None recorded"


def render_report(payload: Dict[str, Any]) -> str:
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
        "This is not a legal plagiarism judgment.",
        "This is not a guarantee of originality.",
        "Search coverage may be incomplete.",
        "Similarity scores are heuristic.",
        "High-similarity sources should be reviewed manually.",
    ]

    closest = sources[0] if sources else {}
    lines: List[str] = []
    lines.append("# AI Product Similarity Report\n")
    lines.append("## 1. Executive Summary\n")
    lines.append(f"- Overall Similarity: {text(similarity.get('overall_similarity'))}")
    lines.append(f"- Novelty Risk: {text(similarity.get('novelty_risk'))}")
    lines.append(f"- Detected AI Product Family: {text(pattern.get('family') or payload.get('detected_family'))}")
    lines.append(f"- Number of Relevant Prior Sources: {len(sources)}")
    lines.append(f"- Closest Match: {text(closest.get('title'))}")
    lines.append(f"- Main Finding: {text(payload.get('main_finding') or pattern.get('main_finding'))}\n")

    lines.append("## 2. AI Product DNA\n")
    lines.append("| Dimension | Extracted Content | Confidence |")
    lines.append("|---|---|---|")
    for key, label in DNA_FIELDS:
        lines.append(f"| {label} | {text(dna.get(key))} | {text(confidence.get(key), 'unspecified')} |")
    lines.append("")

    lines.append("## 3. Search Strategy\n")
    lines.append(f"- Search modules used: {text(search.get('modules_used'))}")
    lines.append(f"- Representative queries: {text(search.get('representative_queries'))}")
    lines.append(f"- Languages searched: {text(search.get('languages'))}")
    lines.append(f"- Source types searched: {text(search.get('source_types'))}")
    lines.append(f"- Search limitations: {text(search.get('limitations'))}\n")

    lines.append("## 4. Closest Prior AI Products / Projects\n")
    if not sources:
        lines.append("No candidate sources were provided.\n")
    for idx, source in enumerate(sources, start=1):
        lines.append(f"### Source {idx}: {text(source.get('title'))}\n")
        lines.append(f"- URL: {text(source.get('url'))}")
        lines.append(f"- Source Type: {text(source.get('source_type'))}")
        lines.append(f"- Platform: {text(source.get('platform'))}")
        lines.append(f"- Year: {text(source.get('year'))}")
        lines.append(f"- Similarity: {text(source.get('estimated_similarity'))}")
        lines.append(f"- Matched Dimensions: {text(source.get('matched_dimensions'))}")
        lines.append(f"- Summary: {text(source.get('summary'))}")
        lines.append(f"- Evidence: {text(source.get('evidence'))}")
        lines.append(f"- Similarity Reason: {text(source.get('similarity_reason'))}")
        lines.append(f"- Important Differences: {text(source.get('important_differences'))}\n")

    lines.append("## 5. Similarity Breakdown\n")
    lines.append("| Dimension | Score | Explanation |")
    lines.append("|---|---:|---|")
    for key, label in SCORE_FIELDS:
        lines.append(f"| {label} | {text(dimension_scores.get(key), '')} | {text(explanations.get(key), '')} |")
    lines.append("")

    lines.append("## 6. Repeated AI Product Pattern Analysis\n")
    lines.append(text(pattern.get("analysis") or pattern.get("summary")) + "\n")

    lines.append("## 7. Prior-Art Timeline\n")
    dated = sorted([s for s in sources if s.get("year")], key=lambda s: str(s.get("year")))
    if dated:
        for source in dated:
            lines.append(f"- {text(source.get('year'))}: {text(source.get('title'))} ({text(source.get('url'))})")
    else:
        lines.append("- Not enough dated sources to build a reliable timeline.")
    lines.append("")

    lines.append("## 8. Novelty Diagnosis\n")
    if isinstance(novelty, dict):
        for key in ("common", "potentially_original", "unclear", "needs_evidence", "novelty_source"):
            lines.append(f"- {key.replace('_', ' ').title()}: {text(novelty.get(key))}")
    else:
        lines.append(text(novelty))
    lines.append("")

    lines.append("## 9. Differentiation Suggestions\n")
    lines.append(bullet_list(suggestions))
    lines.append("")

    lines.append("## 10. Limitations\n")
    lines.append(bullet_list(limitations))
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file. Reads stdin when omitted.")
    parser.add_argument("-o", "--output", help="Write Markdown to this file instead of stdout.")
    args = parser.parse_args()

    try:
        if args.input:
            with open(args.input, "r", encoding="utf-8") as handle:
                payload = json.load(handle)
        else:
            payload = json.load(sys.stdin)
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Could not load input: {exc}") from exc

    markdown = render_report(payload)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(markdown)
    else:
        print(markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
