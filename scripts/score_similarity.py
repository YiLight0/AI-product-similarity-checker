#!/usr/bin/env python3
"""Compute weighted AI product conceptual similarity from dimension scores."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Dict, Mapping


DEFAULT_WEIGHTS: Dict[str, float] = {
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
    "novelty_claim": 0.04,
}


def novelty_risk(score: float) -> str:
    if score >= 81:
        return "Very High"
    if score >= 61:
        return "High"
    if score >= 41:
        return "Medium"
    return "Low"


def compute_similarity(
    dimension_scores: Mapping[str, Any],
    weights: Mapping[str, float] | None = None,
    differentiation_adjustments: Any = None,
) -> Dict[str, Any]:
    weights = dict(weights or DEFAULT_WEIGHTS)
    weighted_sum = 0.0
    used_weight = 0.0
    used_dimensions: Dict[str, float] = {}
    skipped_dimensions = []

    for dimension, weight in weights.items():
        raw = dimension_scores.get(dimension)
        if raw is None or raw == "":
            skipped_dimensions.append(dimension)
            continue
        try:
            value = float(raw)
        except (TypeError, ValueError):
            skipped_dimensions.append(dimension)
            continue
        value = max(0.0, min(100.0, value))
        weighted_sum += value * weight
        used_weight += weight
        used_dimensions[dimension] = value

    if used_weight <= 0:
        raise ValueError("No valid dimension scores were provided.")

    raw_score = round(weighted_sum / used_weight)
    discount = 0.0
    adjustments_used = []
    if isinstance(differentiation_adjustments, list):
        for item in differentiation_adjustments:
            if isinstance(item, dict):
                points = item.get("points", 0)
                label = item.get("label") or item.get("reason") or "differentiation"
            else:
                points = item
                label = "differentiation"
            try:
                points_value = max(0.0, float(points))
            except (TypeError, ValueError):
                continue
            discount += points_value
            adjustments_used.append({"label": str(label), "points": points_value})
    discount = min(discount, 35.0)
    score = max(0, round(raw_score - discount))
    return {
        "raw_similarity": int(raw_score),
        "differentiation_discount": int(round(discount)),
        "overall_similarity": int(score),
        "novelty_risk": novelty_risk(score),
        "used_dimensions": used_dimensions,
        "skipped_dimensions": skipped_dimensions,
        "differentiation_adjustments": adjustments_used,
    }


def load_json(path: str | None) -> Dict[str, Any]:
    try:
        if path:
            with open(path, "r", encoding="utf-8") as handle:
                return json.load(handle)
        return json.load(sys.stdin)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Invalid JSON: {exc}") from exc
    except OSError as exc:
        raise SystemExit(f"Could not read input: {exc}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file. Reads stdin when omitted.")
    args = parser.parse_args()

    payload = load_json(args.input)
    scores = payload.get("dimension_scores")
    if not isinstance(scores, dict):
        raise SystemExit("Input must contain a dimension_scores object.")

    try:
        result = compute_similarity(scores, differentiation_adjustments=payload.get("differentiation_adjustments"))
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
