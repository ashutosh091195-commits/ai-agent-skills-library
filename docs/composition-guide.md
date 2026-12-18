# 🧩 Composition Guide

One skill makes an agent competent. Composed skills make it a **system**. This guide covers the four patterns that cover almost every multi-skill agent worth building.

---

## Pattern 1: Pipeline (sequential handoff)

Each skill's output contract is the next skill's input. Best when the task has natural stages.

```text
Deep Research ──▶ Fact Checker ──▶ Technical Writer ──▶ Publishable report
  (brief)          (verified claims)   (article)
```

**Rules:**
- Pass the *full* structured output between stages, not a summary of it. Summaries lose the citations the fact-checker needs.
- A stage may reject its input ("3 claims unverifiable") and bounce it back — build that loop in explicitly, with a max of 2 retries before escalating to a human.

**Example:** [`examples/research-to-report.md`](../examples/research-to-report.md)

## Pattern 2: Router (one skill per request)

A lightweight classifier reads `skills.json` descriptions and loads exactly one skill per task. Best for general assistants with many capabilities.

```python
import json

catalog = json.load(open("skills.json"))["skills"]
menu = "\n".join(f"- {s['id']}: {s['description']}" for s in catalog)
# Ask the model: "Given this request, which ONE skill id applies? Or 'none'."
# Then load only that SKILL.md into the system prompt.
```

**Rules:**
- Descriptions in `skills.json` are written for routers — keep them outcome-focused.
- Always allow `none`. Forcing a skill onto an unmatched request is worse than no skill.
- Loading one skill instead of all eight saves thousands of context tokens per call.

## Pattern 3: Reviewer Loop (quality gate)

A producer skill generates; a critic skill reviews against its own rubric; loop until pass or retry cap.

```text
              ┌─────────────────────────────────┐
              ▼                                 │ revise
  Debugger ──▶ fix ──▶ Code Reviewer ──▶ 🔴/🟠 findings
                             │
                             └── ✅ pass ──▶ merge
```

**Rules:**
- Producer and reviewer should be *different* skills (ideally different model calls). Self-review in one context rubber-stamps itself.
- Cap the loop (2–3 rounds). If it hasn't converged, a human decides — infinite loops burn budget, not bugs.
- The reviewer's severity labels are the loop condition: blockers/majors loop, minors ship.

## Pattern 4: Supervisor (parallel specialists)

A coordinator splits work across specialist skills running in parallel, then merges. Best for audits and broad investigations.

```text
                    ┌─▶ Security Auditor ─┐
  Supervisor ───────┼─▶ Code Reviewer ────┼─▶ Merged report
  (pre-launch       └─▶ Data Analyst ─────┘    (deduped, prioritized)
   checklist)
```

**Rules:**
- Give each specialist a *disjoint* scope in writing, or you'll merge three copies of the same finding.
- The supervisor owns deduplication and final prioritization — specialists over-rate their own findings.
- Parallelize only independent work. If B needs A's output, that's a pipeline wearing a costume.

---

## Choosing a Pattern

| Situation | Pattern |
|---|---|
| Fixed stages, each transforms the last output | Pipeline |
| Many capabilities, one applies per request | Router |
| Output quality matters more than speed | Reviewer Loop |
| Broad scope, independent sub-tasks | Supervisor |
| Real production system | Router on the outside, Pipeline + Reviewer Loop inside |

## Anti-Patterns

- **The mega-prompt:** pasting all skills into one system prompt "just in case". Contradictory guardrails, wasted context, worse routing. Load skills on demand.
- **Telephone game:** summarizing between pipeline stages until the original evidence is gone.
- **Unbounded loops:** reviewer loops and retry loops without caps or human escalation.
- **Skill soup:** two skills with overlapping triggers and no router priority. Fix the descriptions until they're disjoint.
