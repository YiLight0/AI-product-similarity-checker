# AI Product DNA Schema

Use this schema before searching. It prevents shallow keyword matching and forces the analysis to compare product logic.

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

## Field Guidance

`product_name`: User-provided product name. If absent, create a neutral temporary descriptive name.

`one_sentence_pitch`: One concise sentence describing the AI product.

`problem`: The problem, pain point, or desire the product addresses.

`target_user`: Intended user group, such as students, creators, elders, developers, travelers, patients, bar customers, pet owners, researchers, or business teams.

`usage_scenario`: Context of use, such as study, work, travel, social interaction, meetings, health management, emotional companionship, entertainment, creativity, or hardware interaction.

`user_input`: What the user provides, such as text, voice, images, video, preferences, documents, sensor data, calendar events, emails, code, receipts, or physical actions.

`ai_capability`: What AI does, such as generation, recommendation, summarization, planning, recognition, conversation, memory, classification, agentic execution, hardware control, or multimodal reasoning.

`ai_workflow`: The step-by-step flow, for example `user takes photo -> vision model detects food -> LLM suggests recipe -> app creates shopping list`.

`output`: Final artifact or behavior, such as text, image, audio, action plan, recommendation, generated slide, hardware movement, printed receipt, robot behavior, or report.

`interaction_form`: Interaction pattern, such as chat, voice, camera capture, drag-and-drop, browser agent, app workflow, physical button, wearable, robot, or ambient display.

`interface_or_hardware_form`: Product form factor, such as web app, mobile app, browser extension, desktop pet, smart mirror, receipt printer, robot, wearable, toy, kiosk, or SaaS dashboard.

`data_source`: Data the system uses, such as user history, public web, calendar, email, photos, voice, location, sensors, documents, code repos, CRM, or proprietary domain data.

`technical_mechanism`: Stated or inferred mechanism, such as LLM, RAG, agent workflow, computer vision, speech recognition, diffusion model, recommender system, robotics control, or fine-tuning.

`product_value`: Claimed user value, such as productivity, companionship, learning, entertainment, safety, accessibility, wellness, creativity, automation, or decision support.

`demo_appeal`: What makes the demo compelling, such as cuteness, live generation, physical output, emotional reaction, autonomous execution, memory, voice interaction, or hardware control.

`novelty_claim`: The user's explicit or implied claim about why the idea is new.

`business_or_deployment_context`: Whether it is a hackathon demo, startup product, research prototype, HCI system, SaaS tool, consumer app, hardware device, or classroom project.

`assumptions`: Every inference not explicitly stated by the user.

## Confidence Rules

Use `high` confidence when the user states the detail directly. Use `medium` when it follows clearly from the idea. Use `low` when it is a cautious inference. Do not invent precise mechanisms, datasets, markets, or integrations unless the user provided them.
