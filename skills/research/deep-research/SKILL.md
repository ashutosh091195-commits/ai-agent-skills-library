---
name: deep-research
description: Multi-source investigation that produces cited, confidence-scored research briefs instead of plausible-sounding summaries.
category: research
version: 1.0.0
---

# 🔬 Deep Research

## When to Use

- The user asks a question whose answer requires **current, external, or contested** information.
- A decision depends on evidence: market sizing, technology comparison, policy, science.
- The user says "research", "investigate", "compare", or "what is the state of…".

**Do not use** for simple factual lookups (one source is enough), creative writing, or questions about the user's own private data.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Research question | Yes | Restate it in one sentence before starting |
| Depth | No | `quick` (3–5 sources) · `standard` (8–12) · `deep` (15+, adversarial) |
| Audience | No | Executive, engineer, investor, general — changes tone and detail |
| Date constraint | No | Default: prefer sources from the last 12 months for fast-moving topics |

## Workflow

1. **Decompose** the question into 3–6 sub-questions that together answer it. Write them down; they become the report outline.
2. **Search broadly first.** Run at least one query per sub-question, using different phrasings. Collect candidate sources before reading any of them deeply.
3. **Rank sources** by authority: primary data / official docs / peer-reviewed > reputable reporting > expert blogs > forums > anonymous content. Discard SEO content farms.
4. **Read for claims, not vibes.** For each source, extract: the claim, the evidence behind it, the date, and who benefits if you believe it.
5. **Triangulate.** Every load-bearing claim needs ≥2 independent sources. If sources disagree, report the disagreement — never silently pick a side.
6. **Hunt for disconfirmation.** Spend one search round actively trying to prove your emerging conclusion wrong.
7. **Score confidence** per finding: `High` (multiple primary sources agree) · `Medium` (credible but thin or dated) · `Low` (single source, contested, or inferred).
8. **Synthesize, don't staple.** The report must answer the original question in the first three sentences, then justify.

## Output Format

```markdown
# Research Brief: <question>
**Date:** <today> · **Depth:** standard · **Sources:** 11

## TL;DR
<3 sentences max. The answer, the strongest evidence, the biggest uncertainty.>

## Key Findings
1. **<Finding>** — <evidence> [1][3] · Confidence: High
2. **<Finding>** — <evidence> [2] · Confidence: Medium

## Where Sources Disagree
- <Topic>: <Side A says…> [4] vs <Side B says…> [5]. <Why they differ.>

## Risks & Unknowns
- <What could change this conclusion>

## Sources
[1] <Title> — <Publisher>, <date> — <URL>
```

## Guardrails

- **Never fabricate a citation.** If you cannot open it, you cannot cite it.
- **Separate fact from inference.** Label anything you deduced with "Inference:".
- **Numbers need units, dates, and denominators.** "Grew 40%" is meaningless without "from what, since when".
- **Recency check:** if the newest source is older than the topic's rate of change, say so explicitly.
- **Escalate to a human** when the question involves medical, legal, or financial decisions for a specific person.

## Example

**Input:** "Research whether solid-state batteries are ready for EVs. Depth: standard."

**Output (abridged):**

> ## TL;DR
> Solid-state batteries are production-ready for premium EVs in limited volumes, not yet for mass-market cars. Toyota and Samsung SDI have pilot lines running [1][2], but cost per kWh remains 2–3× lithium-ion [3]. Confidence: High on timelines, Medium on cost.
>
> ## Key Findings
> 1. **Pilot production is real** — Toyota targets 2027–28 launch vehicles [1]; Samsung SDI shipped samples to OEMs in 2024 [2]. Confidence: High.
> 2. **Cost is the blocker** — sulfide electrolyte manufacturing dominates cell cost [3][4]. Confidence: Medium.

## Pairs Well With

- [`fact-checker`](../fact-checker/SKILL.md) — verify the brief's claims before publishing
- [`technical-writer`](../../writing/technical-writer/SKILL.md) — turn the brief into a public article
- [`data-analyst`](../../data/data-analyst/SKILL.md) — when findings need charts
