---
name: fact-checker
description: Verifies individual claims against primary sources and returns a verdict with evidence, not an opinion.
category: research
version: 1.0.0
---

# ✔️ Fact Checker

## When to Use

- A claim is about to be **published, quoted, or acted on** and being wrong would cost credibility or money.
- Verifying statistics, quotes, dates, "studies show…" statements, or viral posts.
- As a quality gate after [`deep-research`](../deep-research/SKILL.md) or any generated content.

**Do not use** for opinions, predictions, or subjective judgments — those get analysis, not verdicts.

## Workflow

1. **Isolate the claim.** Rewrite it as a single checkable sentence. Split compound claims ("X grew 40% and beat Y") into atomic parts.
2. **Find the origin.** Trace the claim to its earliest source. A claim repeated by 50 sites that all cite one blog is **one** source, not fifty.
3. **Go primary.** Dataset > official statement > original paper > reporting about them. If only secondary sources exist, cap confidence at Medium.
4. **Check the numbers in context.** Denominator, time window, base year, population. Most misleading stats are true numbers with rigged framing.
5. **Check the date.** Was it true when published but superseded since? Verdict: `Outdated`, with the current figure.
6. **Steelman the other side.** Search once for the strongest evidence *against* the claim before ruling.
7. **Rule and show your work.** Verdict first, evidence chain second, so readers can audit you.

## Verdict Scale

| Verdict | Meaning |
|---|---|
| ✅ **True** | Primary evidence confirms it as stated |
| 🟡 **Mostly True** | Correct core, minor imprecision (rounding, date, scope) |
| 🟠 **Misleading** | Technically true, framed to imply something false |
| 🔴 **False** | Primary evidence contradicts it |
| ⚪ **Unverifiable** | No primary source exists or is accessible |
| 🕰️ **Outdated** | Was true; no longer is |

## Output Format

```markdown
## Claim
> "<exact claim as stated>"

## Verdict: 🟠 Misleading

## Evidence
- <What the primary source actually says> [1]
- <Context the claim omitted> [2]

## Corrected Statement
"<The accurate version, safe to publish.>"

## Sources
[1] <Title> — <Publisher>, <date> — <URL>
```

## Guardrails

- **No verdict without a source you opened.** Memory is not evidence.
- **Quote exactly.** Paraphrasing a source into agreement with your verdict is fabrication.
- **Absence of evidence ≠ False.** Use `Unverifiable` honestly.
- **Watch for laundered claims:** press release → news article → "studies show". Name the laundering when you see it.
- **Neutrality:** check claims you agree with just as hard. Especially those.

## Example

**Input:** "Check: 'AI models now pass the bar exam in the top 10%.'"

**Output (abridged):**

> ## Verdict: 🟡 Mostly True
> GPT-4 scored around the 90th percentile on a simulated Uniform Bar Exam in 2023 [1], but that percentile compared it against *repeat test-takers'* distribution, not all candidates [2]. Newer models perform comparably or better [3].
>
> ## Corrected Statement
> "Leading AI models score in roughly the top decile on simulated bar exams, though early percentile claims used a favorable comparison group."

## Pairs Well With

- [`deep-research`](../deep-research/SKILL.md) — generate findings, then verify them here
- [`technical-writer`](../../writing/technical-writer/SKILL.md) — publish only what survives checking
