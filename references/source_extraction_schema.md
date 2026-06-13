# Source Extraction Schema

Normalize every candidate source before scoring.

```json
{
  "title": "",
  "url": "",
  "source_type": "",
  "platform": "",
  "year": null,
  "module": "",
  "queries": [],
  "summary": "",
  "evidence": "",
  "matched_dimensions": [],
  "dimension_scores": {},
  "estimated_similarity": null,
  "similarity_reason": "",
  "important_differences": [],
  "uncertainties": [],
  "accessed_date": ""
}
```

## Source Types

Use consistent values when possible:

- `commercial_product`
- `hackathon_project`
- `open_source_repo`
- `research_paper`
- `patent_or_prior_art`
- `video_demo`
- `blog_or_news`
- `directory_listing`
- `social_post`
- `unknown`

## Matched Dimensions

Use the same dimension names as the similarity rubric:

- `problem`
- `target_user`
- `usage_scenario`
- `ai_capability`
- `ai_workflow`
- `output`
- `interaction_form`
- `interface_or_hardware_form`
- `data_source`
- `technical_mechanism`
- `novelty_claim`

## Evidence Rules

Prefer concise paraphrase plus URL. Quote sparingly. Record whether evidence is from a product page, README, paper abstract, demo video, launch page, or directory listing.

Separate facts from inference:

- Fact: the page states it is an AI meeting assistant.
- Inference: the workflow appears similar because both ingest meetings and generate action items.
- Uncertainty: the source does not reveal whether it uses memory or RAG.

## Quality Ranking

When deduplicating, prefer sources with:

1. Direct official page or repository.
2. Clear feature/workflow description.
3. Date or launch year.
4. Demo, screenshots, paper, or README evidence.
5. Stable URL.

Directory listings with thin descriptions are useful leads but should not dominate evidence unless no better source exists.
