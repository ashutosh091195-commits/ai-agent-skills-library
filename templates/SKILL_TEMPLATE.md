<!--
HOW TO USE THIS TEMPLATE
1. Copy this file to skills/<category>/<your-skill-id>/SKILL.md
   (skill-id is kebab-case and must match the frontmatter `name`).
2. Replace every <placeholder>. Delete these comments.
3. Add your skill to skills.json.
4. Run: python scripts/validate_skills.py
5. Open a PR. CI runs the same validator.
-->

---
name: <your-skill-id>
description: <One sentence. What it does and the outcome it produces. This is what agents read to decide whether to load the skill — make it specific.>
category: <research | coding | data | writing | automation | security | your-new-category>
version: 1.0.0
---

# <Emoji> <Skill Name>

> <Optional one-line philosophy. The mindset that makes this skill work.>

## When to Use

- <Concrete trigger: the kind of request that should activate this skill>
- <Another trigger, phrased the way users actually ask>
- <A third trigger, or a situation where this skill beats improvising>

**Do not use** <the nearest-neighbor task this skill must NOT swallow, and what to use instead>.

## Inputs

| Input | Required | Notes |
|---|---|---|
| <primary input> | Yes | <format, constraints> |
| <optional input> | No | <default behavior when absent> |

## Workflow

1. **<Step name>.** <What to do, concretely. A step should change what the agent does next, not restate the goal.>
2. **<Step name>.** <Include decision points: "If X, do A; otherwise B.">
3. **<Step name>.** <Name tools to use and in what order, if tools apply.>
4. **<Step name>.** <Include a verification step: how the agent checks its own work.>
5. **<Step name>.** <End by producing the output contract below.>

## Output Format

```markdown
## <Output Title>: <subject>

### <Section>
<Exact structure the agent must emit, with <placeholders> for variable parts.>

### <Section>
<Include required fields, ordering, and any labels/scales used.>
```

## Guardrails

- **<Failure mode this skill is prone to>** — <how to prevent or detect it>.
- **<Safety boundary>** — <what the agent must never do, and when to escalate to a human>.
- **<Honesty rule>** — <what to say when data/tools are missing instead of improvising>.

## Example

**Input:** "<A realistic request, exactly as a user would phrase it>"

**Output (abridged):**

> <A filled-in slice of the output format. Show, don't describe. This is the part agents pattern-match hardest — make it excellent.>

## Pairs Well With

- [`<other-skill>`](../../<category>/<other-skill>/SKILL.md) — <how they chain: what this skill hands off, or receives>
