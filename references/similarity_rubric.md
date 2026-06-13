# Similarity Rubric

The score measures conceptual AI product similarity, not legal copying.

## Default Weights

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

AI capability and AI workflow are weighted highest because many AI products differ in name or packaging while sharing the same underlying product logic.

## Dimension Scoring

Use 0-100 for each dimension:

- `0-20`: weak or incidental relation.
- `21-40`: same broad theme, different implementation or scenario.
- `41-60`: moderate overlap across several details.
- `61-80`: strong overlap in product logic, workflow, user, or interaction.
- `81-100`: highly similar structure, differing mainly by branding, surface UI, or narrow packaging.

Use `null` or omit a dimension when evidence is insufficient. Renormalize weights across known dimensions.

## Overall Bands

- `0-20`: Low similarity. Only weak thematic relation found.
- `21-40`: Common AI theme only. Same large category, but target user, workflow, or output differs clearly.
- `41-60`: Moderate conceptual overlap. Several dimensions overlap but important differences remain.
- `61-80`: Strong conceptual overlap. AI capability, workflow, interaction form, or demo appeal overlaps clearly.
- `81-100`: Highly similar AI product pattern. Product logic is nearly isomorphic and may differ mainly by packaging, user segment, or interface.

## Novelty Risk

- `Low`: No strong related project found, or matches are only broad theme matches.
- `Medium`: Some similar AI products exist, but workflow, target user, output, or deployment differs materially.
- `High`: Multiple sources overlap strongly in AI capability, workflow, target user, interaction form, or demo appeal.
- `Very High`: Nearly isomorphic prior products exist and the stated novelty claim is already common.

Suggested mapping:

- `0-40`: Low
- `41-60`: Medium
- `61-80`: High
- `81-100`: Very High

Adjust upward if many high-quality sources independently show the same pattern. Adjust downward if sources are weak, speculative, or only share keywords.

## Differentiation Discount

Similarity must not be strict keyword or workflow matching. If the proposed product has a clear, user-visible, product-defining difference, apply a meaningful downward adjustment after the weighted score.

Use differentiation discounts when the difference changes how the product is used, bought, carried, shared, deployed, or understood. Do not treat every difference as cosmetic.

Recommended discounts:

- `-3 to -5`: Minor packaging difference, such as different tone, name, or visual style.
- `-6 to -10`: Clear interaction or output difference, such as roast/comment mode versus poetry mode.
- `-10 to -18`: Major form-factor or use-context difference, such as smartphone modular accessory versus standalone camera device.
- `-15 to -25`: Product-defining difference across form factor, social workflow, deployment context, and user ritual.
- `-25 to -35`: Same broad AI family, but the actual product behavior and use context are materially different.

Examples:

- If an existing source is a standalone AI camera but the user's idea is a modular smartphone accessory, reduce similarity substantially because product form, use flow, portability, and purchase logic differ.
- If an existing source prints generated poetry but the user's idea prints humorous social roasts, reduce similarity moderately because output tone and use ritual differ.
- If an existing source is a software-only receipt simulation but the user's idea is a physical paper-output device, reduce similarity substantially.

Suggested cap rule:

- If only one major dimension overlaps strongly and a product-defining differentiator exists, avoid scores above 60.
- If the core workflow overlaps but form factor and social use case are clearly different, scores should usually land in 45-65, not 70+.
- Reserve 70+ for cases where workflow, target user, interaction, form factor, and novelty claim are all strongly aligned.

In reports, show both:

- `raw_similarity`: weighted conceptual overlap before discounts.
- `adjusted_similarity`: final score after clear differentiation discounts.

## Language Rules

Avoid `plagiarism`, `stolen`, `copied`, `fraud`, and moralized claims. Use `conceptual similarity`, `prior-art overlap`, `repeated AI product pattern`, `limited differentiation`, or `unclear novelty`.
