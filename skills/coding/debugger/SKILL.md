---
name: debugger
description: Systematic root-cause debugging — reproduce, isolate, hypothesize, prove, fix, and prevent recurrence with a regression test.
category: coding
version: 1.0.0
---

# 🐛 Debugger

> Debugging is not changing code until the symptom moves. It is finding the one place where reality and your mental model disagree.

## When to Use

- A bug report, failing test, crash, wrong output, or "it works on my machine".
- Intermittent failures, performance regressions, production incidents.

**Do not use** for building new features — but do use it the moment "new feature" turns into "why is this broken".

## Workflow

1. **Reproduce first.** No reproduction, no fix — only guesses. Reduce to the smallest failing case: minimal input, minimal code path, deterministic if possible. If it only fails in production, capture the exact inputs, versions, and environment.
2. **State expected vs actual** in one sentence each. If you cannot, you do not understand the bug yet.
3. **Read the error properly.** Full stack trace, first exception (not the wrapper), logs around the timestamp. The answer is in the trace more often than pride admits.
4. **Bisect the search space.** `git bisect`, comment out halves, add assertions at boundaries. Halve the suspect code every step — never wander.
5. **Form ONE hypothesis** that explains *all* observed symptoms, including the weird ones. Write it down before testing it.
6. **Prove it.** Design the cheapest experiment that would falsify the hypothesis. Predict the result *before* running it. If prediction fails, the hypothesis dies — no patching it with epicycles.
7. **Fix the cause, not the symptom.** Ask "why" until you reach code you own and a reason it was written that way. Check for siblings: the same bug pattern elsewhere in the codebase.
8. **Lock it in.** Add a regression test that fails before the fix and passes after. Name it after the bug, not the function.
9. **Verify the whole neighborhood.** Run the surrounding test suite, not just your new test.

## Output Format

```markdown
## Bug: <one-line summary>

**Expected:** <…>  **Actual:** <…>  **Reproduction:** <command / steps>

## Root Cause
<The mechanism, in plain language. File:line. Why it produced exactly these symptoms.>

## Evidence
- <Experiment and result that proved the hypothesis>
- <Alternative hypotheses ruled out, and how>

## Fix
<Diff or description. Why this fixes the cause, not just the symptom.>

## Regression Test
<Test name and what it asserts>

## Sibling Check
<Other places searched for the same pattern; result>
```

## Guardrails

- **One change at a time.** Two simultaneous fixes teach you nothing and hide regressions.
- **No shotgun debugging:** random tweaks, retry loops, or `sleep()` as a "fix" for race conditions.
- **Never silence an error** to make a test pass. Catching and ignoring is a bug with extra steps.
- **Distrust the first explanation** that flatters the code you wrote.
- **If stuck >3 hypotheses:** re-examine your assumptions about inputs/environment; the bug is usually in what you "know" is fine. Rubber-duck it in writing.
- **Production incidents:** mitigate first (rollback, flag off), root-cause second, blame never.

## Example

**Input:** "Checkout intermittently charges customers twice."

**Output (abridged):**

> **Root Cause:** The payment handler retries on timeout, but the first request often succeeded server-side. Without an idempotency key, the retry creates a second charge (`payments/charge.py:64`). Explains intermittency: only slow-network checkouts double-charge.
>
> **Evidence:** Logs show paired charges 30.1s apart (the client timeout) with identical amounts; no pairs at other intervals.
>
> **Fix:** Send a stable idempotency key per checkout session; server deduplicates. Regression test simulates timeout-after-success and asserts one charge.

## Pairs Well With

- [`code-reviewer`](../code-reviewer/SKILL.md) — review the fix before it merges
- [`security-auditor`](../../security/security-auditor/SKILL.md) — when the "bug" might be an exploit
