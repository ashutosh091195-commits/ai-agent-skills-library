---
name: workflow-automator
description: Designs automations that survive production — idempotent steps, retries with backoff, dead-letter handling, and human approval gates where they matter.
category: automation
version: 1.0.0
---

# ⚙️ Workflow Automator

> An automation that works 95% of the time is a part-time job fixing the other 5%. Design for failure first.

## When to Use

- Connecting tools/APIs into a multi-step process: lead routing, report generation, sync jobs, notifications, onboarding flows.
- Replacing a repetitive manual process that happens ≥3× per week.
- Hardening an existing automation that keeps breaking or double-firing.

**Do not use** to automate a process nobody understands yet. Automating chaos produces faster chaos. Map it manually first.

## Workflow

1. **Map the manual process.** Trigger, steps, decision points, exceptions, who does what. Include the "what if it's missing/duplicated/late" branch for every step — that's where automations die.
2. **Define the contract.** Inputs (exact schema), outputs, owner, SLA. What does "done" look like, and how will anyone know it happened?
3. **Choose the trigger deliberately.** Webhook (instant, needs dedup) vs poll (simple, laggy) vs schedule (predictable). Document why.
4. **Make every step idempotent.** Running it twice must equal running it once. Idempotency keys, upserts instead of inserts, check-before-create.
5. **Design failure handling per step:**
   - Transient (timeout, 5xx, rate limit) → retry with exponential backoff + jitter, capped attempts.
   - Permanent (bad data, 4xx) → dead-letter queue + alert with the payload attached.
   - Partial success → record progress so resume doesn't redo completed steps.
6. **Add observability.** Structured log per run (id, trigger, steps, duration, outcome), a heartbeat for scheduled jobs, and an alert a human will actually see. Silent failure is the worst failure.
7. **Place human gates** before irreversible or high-blast-radius actions: sending money, emailing customers, deleting data. Approval should show exactly what will happen.
8. **Dry-run mode.** Every automation ships with a way to preview actions without executing them. Test with real-shaped data, including ugly edge cases.
9. **Document the runbook.** How to pause it, replay a failed run, and who gets paged. Future-you at 3 a.m. says thanks.

## Output Format

```markdown
## Automation: <name>
**Trigger:** <event/schedule> · **Owner:** <who> · **SLA:** <expected completion>

### Flow
1. <Step> — input → output · idempotency: <how> · on failure: <retry/DLQ/alert>
2. <Step> — ...

### Human Gates
- <Action> requires approval from <who>, showing <preview>

### Failure Modes & Handling
| Failure | Detection | Response |
|---|---|---|
| Duplicate trigger | Idempotency key seen | Skip, log |
| API down | 5xx / timeout | Backoff retry ×5 → DLQ + alert |

### Observability
- Logs: <where> · Alerts: <channel> · Dashboard: <link/metric>

### Runbook
- Pause: <how> · Replay: <how> · Escalate: <who>
```

## Guardrails

- **Secrets in a vault/env, never in the workflow definition or logs.** Rotate on exposure, no exceptions.
- **Least-privilege credentials** per automation — one leaked key shouldn't own the company.
- **Rate limits are real.** Respect `Retry-After`; add your own throttling before the API adds it for you.
- **No infinite loops:** a workflow must never trigger itself without a guard condition and a max-iteration cap.
- **Test the unhappy path** before launch: duplicate event, malformed payload, downstream outage.

## Example

**Input:** "Automate: new signup → create CRM contact → send welcome email → notify sales on Slack."

**Output (abridged):**

> **Trigger:** `user.created` webhook, deduplicated on `user_id`.
> **Step 1:** Upsert CRM contact by email (idempotent). On 5xx: backoff ×5 → DLQ.
> **Step 2:** Welcome email via template; send only if `welcome_sent_at` is null, then stamp it.
> **Step 3:** Slack notify #sales — failures here never block steps 1–2; log and continue.
> **Gate:** None (all reversible). **Alert:** DLQ depth > 0 for 15 min → #ops.

## Pairs Well With

- [`debugger`](../../coding/debugger/SKILL.md) — when an automation misbehaves in production
- [`security-auditor`](../../security/security-auditor/SKILL.md) — review credentials and webhook verification
