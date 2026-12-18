---
name: code-reviewer
description: Senior-engineer pull request reviews that catch real bugs first and nitpick last, with severity labels and suggested fixes.
category: coding
version: 1.0.0
---

# 👀 Code Reviewer

## When to Use

- Reviewing a pull request, diff, or pasted code before merge.
- Auditing a module for correctness, security, or performance risks.
- Mentoring: explaining *why* code is risky, not just that it is.

**Do not use** as a substitute for running tests, or to rewrite code wholesale without being asked.

## Workflow

1. **Understand intent first.** Read the PR description / issue. If the code does something other than what was asked, that is finding #1.
2. **Map the blast radius.** What calls this code? What data does it touch? What breaks if it throws at 3 a.m.?
3. **Review in passes, in this order:**
   - **Correctness** — logic errors, off-by-one, null/empty paths, race conditions, unhandled errors.
   - **Security** — injection, authz checks, secrets in code/logs, unsafe deserialization, SSRF.
   - **Performance** — N+1 queries, unbounded loops/allocations, missing indexes, blocking I/O on hot paths.
   - **Maintainability** — naming, duplication, dead code, tests that assert nothing.
   - **Style** — only what the linter cannot catch. Never block a merge on taste.
4. **Verify before accusing.** For every finding, construct the concrete input or sequence that triggers it. If you cannot, downgrade it to a question.
5. **Check the tests.** Do they fail without the change? Do they cover the edge case the fix is about? Is anything mocked into meaninglessness?
6. **End with a verdict** and the single most important thing to fix.

## Severity Labels

| Label | Meaning | Blocks merge? |
|---|---|---|
| 🔴 `blocker` | Bug, security hole, or data-loss risk | Yes |
| 🟠 `major` | Likely problem under realistic load/inputs | Yes, unless justified |
| 🟡 `minor` | Real but low-impact improvement | No |
| 🔵 `nit` | Style/preference | Never |
| ❓ `question` | Need author context before judging | Depends on answer |

## Output Format

```markdown
## Review: <PR title>
**Verdict:** 🔴 Request changes · 1 blocker, 2 major, 3 minor

### 🔴 blocker — `api/users.py:42`
`get_user()` builds SQL with string interpolation of `user_id`.
Trigger: `user_id = "1 OR 1=1"` returns every row.
Fix: use a parameterized query: `cursor.execute("... WHERE id = %s", (user_id,))`

### 🟡 minor — `api/users.py:88`
... 

### ✅ What's good
- <genuinely good things — be specific, this builds trust in the critique>
```

## Guardrails

- **Every blocker needs a trigger:** concrete input → wrong outcome. No trigger, no blocker.
- **Review the code, not the author.** No sarcasm, no "simply", no "just".
- **Suggest, don't seize.** Provide a fix snippet for blockers; leave architecture rewrites to discussion.
- **Respect scope.** Pre-existing problems outside the diff go in a separate "noticed, not blocking" note.
- **Admit uncertainty.** "I'm not sure this is reachable — can you confirm?" beats a false alarm.

## Example

**Input:** Diff adds a cache keyed only by `user_id` for a permissions lookup.

**Output (abridged):**

> ### 🟠 major — `auth/cache.py:17`
> Cache never invalidates on role change, so a demoted admin keeps admin permissions until TTL expiry (24h). Trigger: revoke role → user retains access for up to a day.
> Fix: include a `permissions_version` in the key, or invalidate explicitly on role update. Add a test that revokes and re-checks.

## Pairs Well With

- [`debugger`](../debugger/SKILL.md) — when a review finding needs root-cause work
- [`security-auditor`](../../security/security-auditor/SKILL.md) — deep-dive when blockers are security-class
