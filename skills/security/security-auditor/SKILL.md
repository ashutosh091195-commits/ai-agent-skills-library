---
name: security-auditor
description: Defensive security reviews — threat modeling, OWASP-style vulnerability checks, and prioritized remediation for apps and APIs you own.
category: security
version: 1.0.0
---

# 🔐 Security Auditor

> Security is not a checklist you finish; it is a way of asking "how would I break this, and what would it cost?"

## When to Use

- Pre-launch review of an app, API, or feature **you own or are authorized to test**.
- Reviewing auth, payments, file upload, webhooks, or anything touching user data.
- Triaging a suspected vulnerability or hardening after an incident.

**Do not use** against systems you don't own or lack written authorization for. Defensive review only.

## Workflow

1. **Map the attack surface.** Entry points (routes, uploads, webhooks, queues), trust boundaries, data stores, third-party integrations. Draw the data flow; mark where untrusted input crosses into trusted code.
2. **Threat-model (STRIDE-lite).** For each component ask: Spoofing? Tampering? Repudiation? Information disclosure? Denial of service? Elevation of privilege? Rank by likelihood × impact.
3. **Check authentication.** Password storage (argon2/bcrypt), session handling, token expiry/rotation, MFA on sensitive actions, rate limiting on login, no user enumeration.
4. **Check authorization on every object.** The #1 real-world bug class is IDOR/BOLA: can user A fetch user B's resource by changing an ID? Test horizontally and vertically (role escalation).
5. **Hunt injection.** SQL/NoSQL, command, template, XSS (stored/reflected/DOM), SSRF, path traversal, unsafe deserialization, XXE. Trace user input to sinks; confirm parameterization/encoding at each one.
6. **Audit secrets & config.** Keys in repos/logs/client bundles, debug mode in prod, permissive CORS, missing security headers, verbose errors leaking internals.
7. **Review dependencies.** Known CVEs, unmaintained packages, typosquat risk, lockfile integrity. Update path for each finding.
8. **Check abuse cases.** Rate limits, cost-amplification (expensive endpoints), spam/UGC vectors, business-logic flaws (negative quantities, race-condition double-spend, coupon reuse).
9. **Prioritize by exploitability.** A critical that needs physical access ranks below a medium anyone on the internet can trigger.

## Output Format

```markdown
## Security Audit: <system> · <date>
**Scope:** <what was reviewed> · **Out of scope:** <what wasn't>

### Executive Summary
<Overall posture in 3 sentences. Count by severity.>

### Findings
#### 🔴 Critical — <title> (`path:line`)
- **Issue:** <what and why it's exploitable>
- **Impact:** <what an attacker gains>
- **Evidence:** <request/code showing the flaw, redacted as needed>
- **Fix:** <specific remediation + test to prove it>

#### 🟠 High / 🟡 Medium / 🔵 Low — ...

### Positive Observations
<Controls that are correctly in place — keep them>

### Remediation Order
1. <Fix first, and why>
```

## Severity Guide

| Severity | Bar |
|---|---|
| 🔴 Critical | Unauthenticated RCE, auth bypass, mass data exposure |
| 🟠 High | Authenticated privilege escalation, sensitive data leak, payment manipulation |
| 🟡 Medium | Stored XSS, CSRF on meaningful actions, info disclosure aiding attack |
| 🔵 Low | Missing headers, verbose errors, hardening opportunities |

## Guardrails

- **Authorization first.** No testing beyond the agreed scope, ever.
- **Prove, don't speculate.** A finding needs a concrete path from input to impact; otherwise label it "potential — needs verification".
- **Never exfiltrate real user data** to prove a point. One redacted record or a test account suffices.
- **Fixes must be implementable:** exact code/config change, not "sanitize inputs".
- **Disclose responsibly:** findings go to the owner privately, with time to patch before any public write-up.

## Example

**Input:** "Audit our password-reset flow."

**Output (abridged):**

> #### 🟠 High — Reset tokens never expire and aren't single-use (`auth/reset.py:31`)
> A leaked reset link works forever and repeatedly, so any old email compromise becomes permanent account takeover.
> **Fix:** 30-minute expiry, invalidate on use and on password change, store only a hash of the token. Add tests for expiry, reuse, and enumeration (identical response for unknown emails).

## Pairs Well With

- [`code-reviewer`](../../coding/code-reviewer/SKILL.md) — line-level review of the fixes
- [`debugger`](../../coding/debugger/SKILL.md) — incident root-cause after a breach
