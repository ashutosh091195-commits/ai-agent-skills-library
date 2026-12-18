# 🔬➡️📄 Example: Research to Report

A complete pipeline using three skills from this library. The goal: turn one vague request into a publishable, verified report — without a human babysitting each stage.

## The Request

> "Write a report on whether our startup should build on AI agents in 2026. Something we can share with investors."

## The Pipeline

```text
Deep Research ──▶ Fact Checker ──▶ Technical Writer ──▶ Investor-ready report
     │                 │                    ▲
     └── research brief┘                    │
              verified claims + corrections─┘
```

---

## Stage 1 — Deep Research

**Skill:** [`skills/research/deep-research/SKILL.md`](../skills/research/deep-research/SKILL.md) · Depth: `standard`, Audience: investors

The skill forces decomposition before searching. Sub-questions produced:

1. How mature are agent frameworks and models in production today?
2. Where do agent deployments actually succeed vs fail?
3. What are the unit economics (inference cost per task)?
4. What do incumbents and well-funded startups already ship?
5. What regulatory/compliance risks apply?

**Output:** a research brief with TL;DR, 6 key findings with citations and confidence scores, a "where sources disagree" section, and risks/unknowns. Crucially, every load-bearing claim carries source references — which is what makes Stage 2 possible.

## Stage 2 — Fact Checker

**Skill:** [`skills/research/fact-checker/SKILL.md`](../skills/research/fact-checker/SKILL.md)

Each finding's claims are extracted and verified against primary sources. In a typical run:

| Claim from brief | Verdict | Action |
|---|---|---|
| "Agent market to reach $X by 2030" | 🟠 Misleading | Replaced with range + methodology note |
| "Framework Y has 100k GitHub stars" | 🕰️ Outdated | Updated figure, dated |
| "Company Z cut support costs 40%" | ⚪ Unverifiable | Removed; replaced with a sourced case study |
| Remaining 9 claims | ✅ True / 🟡 Mostly True | Kept, with corrected statements where needed |

**Handoff rule:** the writer only receives claims rated True/Mostly True, plus the corrected statements. Anything Misleading/False/Unverifiable never reaches the draft.

## Stage 3 — Technical Writer

**Skill:** [`skills/writing/technical-writer/SKILL.md`](../skills/writing/technical-writer/SKILL.md) · Audience: investors, task-first structure

The brief becomes a report:

```markdown
# Should We Build on AI Agents in 2026?

## Executive Summary        ← the answer in 3 sentences, up front
## What Changed             ← maturity evidence, verified numbers only
## Where Agents Win / Lose  ← success and failure patterns with cases
## Unit Economics           ← cost per task, margins, sensitivity
## Competitive Landscape    ← who ships what, where the gaps are
## Risks                    ← technical, regulatory, market
## Recommendation           ← build / buy / wait, with trigger conditions
## Appendix: Sources        ← every citation from Stage 1, as verified in Stage 2
```

## Why This Beats One Big Prompt

| One mega-prompt | This pipeline |
|---|---|
| Plausible text, invented statistics | Every number traced to a primary source |
| No way to audit quality | Each stage's output is inspectable |
| Failure = start over | Failure = re-run one stage |
| Same effort for a tweet or a report | Depth parameter scales the research stage |

## Running It Yourself

```python
from pathlib import Path

def load(skill_path):
    return Path(skill_path).read_text()

# Stage 1: research brief
brief = call_model(system=load("skills/research/deep-research/SKILL.md"),
                   user="Research: should a startup build on AI agents in 2026? Depth: standard.")

# Stage 2: verify every claim in the brief
verified = call_model(system=load("skills/research/fact-checker/SKILL.md"),
                      user=f"Verify each claim in this brief:\n\n{brief}")

# Stage 3: write the report from verified claims only
report = call_model(system=load("skills/writing/technical-writer/SKILL.md"),
                    user=f"Write an investor report using only these verified claims:\n\n{verified}")
```

Swap `call_model` for your provider of choice — the skills are framework-agnostic Markdown.

## Variations

- **Add Data Analyst** between Stages 1 and 3 when the report needs charts from your own metrics.
- **Add a Reviewer Loop:** run the draft through Fact Checker once more before publishing (see [`docs/composition-guide.md`](../docs/composition-guide.md)).
- **Human gate:** for investor-facing material, keep a human approval step after Stage 2. Verification catches false claims; only a human catches wrong strategy.
