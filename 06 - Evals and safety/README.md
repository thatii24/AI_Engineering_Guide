# Phase 6 · Evals and safety

## Goal

You cannot unit-test an LLM with exact string matches, but you still have to test it. Put a repeatable eval harness and a basic safety review on your Phase 5 app. Build a golden set, score changes, and treat safety as part of quality, not an afterthought.

## Time

4–6 weeks at 10–15 hours a week.

## Skills

- [ ] Golden sets and offline evals you can rerun on every change
- [ ] Retrieval metrics such as recall at k, kept separate from answer quality
- [ ] LLM-as-judge, calibrated against labels you have checked yourself
- [ ] Safety: prompt injection, data leakage, jailbreaks, and the OWASP LLM Top 10
- [ ] Tracing so you can see why a run failed

## Projects

- [ ] An eval harness for your RAG app, with a labelled question set and scores you can compare over time
- [ ] A safety review of the same app: injection tests, refusals, and a short list of fixes

Save your work in the folders below:

- `projects/01 - Eval harness for RAG app/` — An eval harness for your RAG app, with a labelled question set and scores you can compare over time
- `projects/02 - Safety review/` — A safety review of the same app: injection tests, refusals, and a short list of fixes

## Topics

- `01 - Golden sets and offline evals/` — Golden sets and offline evals you can rerun on every change
- `02 - Retrieval metrics/` — Retrieval metrics such as recall at k, kept separate from answer quality
- `03 - LLM-as-judge/` — LLM-as-judge, calibrated against labels you have checked yourself
- `04 - Safety and OWASP LLM Top 10/` — Safety: prompt injection, data leakage, jailbreaks, and the OWASP LLM Top 10
- `05 - Tracing/` — Tracing so you can see why a run failed

## Resources

- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html) — Hamel Husain
- [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Anthropic
- [Evals guide](https://developers.openai.com/api/docs/guides/evals) — OpenAI
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) — OWASP

## Page

[AI Engineering Roadmap: Beginner to Master](https://cursor.com/canvas/store-50c8e4d6-1db6-4037-a852-63348544b50a/8f736c07-af5d-42dd-a087-d4974c513392)
