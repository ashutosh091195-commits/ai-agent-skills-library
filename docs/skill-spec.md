# 📐 Skill Specification

The contract every skill in this library follows. It exists so that:

1. **Agents** can discover and load skills programmatically (`skills.json`).
2. **Humans** can review a skill in two minutes and know exactly what it will make an agent do.
3. **CI** can enforce the quality bar automatically (`scripts/validate_skills.py`).

---

## File Layout

```text
skills/
└── <category>/            # research, coding, data, writing, automation, security, …
    └── <skill-id>/        # kebab-case, e.g. deep-research
        └── SKILL.md       # the entire skill — one file, no exceptions
```

One file per skill is deliberate: a skill can be copied into any project, pasted into any system prompt, or fetched over a raw URL without dragging dependencies along.

## Frontmatter (required)

```yaml
---
name: deep-research          # must equal the folder name
category: research           # must equal the parent folder
version: 1.0.0               # semver; bump on behavior changes
description: One sentence describing what the skill does and the outcome it produces.
---
```

The `description` is the most important line in the file. Routing agents read it to decide whether to load the skill. Write it for a router, not a marketer:

| ❌ Weak | ✅ Strong |
|---|---|
| "Helps with research tasks" | "Multi-source investigation that produces cited, confidence-scored research briefs" |
| "Code stuff" | "Senior-engineer PR reviews with severity labels and concrete trigger cases" |

## Required Sections

| Section | Purpose | Test it must pass |
|---|---|---|
| `## When to Use` | Trigger conditions + explicit non-triggers | A router could decide activation from this alone |
| `## Workflow` | Numbered procedure with decision points | Two agents following it produce recognizably similar runs |
| `## Output Format` | The exact output contract | A downstream system could parse the result |
| `## Guardrails` | Failure modes, safety, escalation | Names the ways this skill goes wrong in practice |
| `## Example` | One worked input → output | The example output obeys the output format |

Optional but encouraged: `## Inputs` (table of parameters), `## Pairs Well With` (composition links).

## Writing Principles

1. **Every line must change behavior.** If deleting a sentence wouldn't change what the agent does, delete it. Skills compete for context window — earn every token.
2. **Procedures over platitudes.** "Be thorough" is not an instruction. "Triangulate every load-bearing claim with ≥2 independent sources" is.
3. **Name the failure mode.** Guardrails that say "be careful" fail. Guardrails that say "never fabricate a citation; if you cannot open it, you cannot cite it" work.
4. **Show the output, filled in.** Agents pattern-match examples harder than rules. The example is a second, implicit spec — keep it consistent with the format section.
5. **Boundaries are features.** The "Do not use" line prevents the most common skill failure: activating for the wrong task and confidently doing it well.

## Versioning

- **Patch** (1.0.x) — wording, examples, typo fixes. No behavior change.
- **Minor** (1.x.0) — new workflow steps, expanded guardrails, additive output fields.
- **Major** (x.0.0) — output format breaks, trigger scope changes, workflow reordered.

## Catalog Entry

Every skill also appears in [`skills.json`](../skills.json) with `id`, `name`, `category`, `version`, `difficulty`, `description`, `path`, and `tags`. The validator fails if the catalog and the filesystem disagree in either direction.

## Validation

```bash
python scripts/validate_skills.py
```

Runs locally and in CI on every push and pull request. A skill that fails validation does not merge — no exceptions, including for maintainers.
