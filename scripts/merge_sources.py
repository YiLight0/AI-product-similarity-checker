#!/usr/bin/env python3
"""Merge and deduplicate AI product similarity candidate sources."""

from __future__ import annotations

import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from typing import Any, Dict, Iterable, List
from urllib.parse import urlsplit, urlunsplit


def normalize_url(url: str) -> str:
    if not url:
        return ""
    parts = urlsplit(url.strip())
    scheme = parts.scheme.lower() or "https"
    netloc = parts.netloc.lower()
    path = re.sub(r"/+$", "", parts.path)
    return urlunsplit((scheme, netloc, path, "", ""))


def text_quality(value: Any) -> int:
    return len(str(value or "").strip())


def source_quality(source: Dict[str, Any]) -> int:
    score = 0
    score += 4 if source.get("url") else 0
    score += 3 if source.get("evidence") else 0
    score += 2 if source.get("summary") else 0
    score += 1 if source.get("year") else 0
    return score


def similar_title_platform(a: Dict[str, Any], b: Dict[str, Any]) -> bool:
    title_a = str(a.get("title") or "").lower().strip()
    title_b = str(b.get("title") or "").lower().strip()
    platform_a = str(a.get("platform") or "").lower().strip()
    platform_b = str(b.get("platform") or "").lower().strip()
    if not title_a or not title_b:
        return False
    if platform_a and platform_b and platform_a != platform_b:
        return False
    return SequenceMatcher(None, title_a, title_b).ratio() >= 0.88


def merge_lists(*values: Any) -> List[Any]:
    merged = []
    seen = set()
    for value in values:
        if value is None:
            continue
        items = value if isinstance(value, list) else [value]
        for item in items:
            key = json.dumps(item, sort_keys=True, ensure_ascii=False) if isinstance(item, (dict, list)) else str(item)
            if key not in seen:
                seen.add(key)
                merged.append(item)
    return merged


def merge_source(existing: Dict[str, Any], incoming: Dict[str, Any]) -> Dict[str, Any]:
    merged = dict(existing)
    if source_quality(incoming) > source_quality(existing):
        for field in ("title", "url", "source_type", "platform", "year", "summary", "evidence"):
            if incoming.get(field):
                merged[field] = incoming[field]

    for field in ("queries", "matched_dimensions", "important_differences", "uncertainties"):
        merged[field] = merge_lists(existing.get(field), incoming.get(field))

    for field in ("summary", "evidence", "similarity_reason"):
        if text_quality(incoming.get(field)) > text_quality(merged.get(field)):
            merged[field] = incoming.get(field)

    existing_similarity = existing.get("estimated_similarity")
    incoming_similarity = incoming.get("estimated_similarity")
    similarities = [s for s in (existing_similarity, incoming_similarity) if isinstance(s, (int, float))]
    if similarities:
        merged["estimated_similarity"] = max(similarities)

    merged["dimension_scores"] = {
        **(existing.get("dimension_scores") or {}),
        **(incoming.get("dimension_scores") or {}),
    }
    merged["modules"] = merge_lists(existing.get("modules"), existing.get("module"), incoming.get("modules"), incoming.get("module"))
    return merged


def extract_sources(payload: Any) -> List[Dict[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]
    if isinstance(payload, dict):
        if isinstance(payload.get("candidate_sources"), list):
            return [item for item in payload["candidate_sources"] if isinstance(item, dict)]
        if isinstance(payload.get("sources"), list):
            return [item for item in payload["sources"] if isinstance(item, dict)]
        modules = payload.get("modules")
        if isinstance(modules, list):
            sources: List[Dict[str, Any]] = []
            for module in modules:
                sources.extend(extract_sources(module))
            return sources
    return []


def merge_sources(sources: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
    merged: List[Dict[str, Any]] = []
    by_url: Dict[str, int] = {}

    for source in sources:
        item = dict(source)
        normalized = normalize_url(str(item.get("url") or ""))
        if normalized:
            item["url"] = normalized
            if normalized in by_url:
                idx = by_url[normalized]
                merged[idx] = merge_source(merged[idx], item)
                continue

        matched_index = None
        if not normalized:
            for idx, existing in enumerate(merged):
                if similar_title_platform(existing, item):
                    matched_index = idx
                    break

        if matched_index is not None:
            merged[matched_index] = merge_source(merged[matched_index], item)
        else:
            if normalized:
                by_url[normalized] = len(merged)
            merged.append(item)

    return sorted(
        merged,
        key=lambda src: (
            float(src.get("estimated_similarity") or 0),
            source_quality(src),
            text_quality(src.get("evidence")),
        ),
        reverse=True,
    )


def load_payloads(paths: List[str]) -> List[Any]:
    if not paths:
        return [json.load(sys.stdin)]
    payloads = []
    for path in paths:
        with open(path, "r", encoding="utf-8") as handle:
            payloads.append(json.load(handle))
    return payloads


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="*", help="JSON files. Reads stdin when omitted.")
    args = parser.parse_args()

    try:
        payloads = load_payloads(args.inputs)
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Could not load input: {exc}") from exc

    sources: List[Dict[str, Any]] = []
    for payload in payloads:
        sources.extend(extract_sources(payload))

    print(json.dumps({"sources": merge_sources(sources)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
