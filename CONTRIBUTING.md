# 🤝 Contributing

Thanks for helping make agents smarter. This library grows one great skill at a time — here's how to add yours.

## Ways to Contribute

- **New skill** — a playbook for a task agents currently improvise badly.
- **Sharpen an existing skill** — better workflow steps, tighter guardrails, a stronger example.
- **New example** — a real pipeline composing existing skills.
- **Bug report** — a skill that misfires, a broken link, a validator false positive.

## Adding a New Skill (30–60 minutes)

1. **Check for overlap.** Search [`skills.json`](skills.json) and open issues. If a skill nearly covers your task, improving it beats duplicating it.
2. **Copy the template:**
   ```bash
   mkdir -p skills/<category>/<your-skill-id>
   cp templates/SKILL_TEMPLATE.md skills/<category>/<your-skill-id>/SKILL.md
   ```
3. **Write it** following the [`docs/skill-spec.md`](docs/skill-spec.md). The short version:
   - Frontmatter: `name` (= folder), `category` (= parent folder), `version`, router-ready `description`.
   - Required sections: When to Use, Workflow, Output Format, Guardrails, Example.
   - Every line must change agent behavior. Cut fluff without mercy.
4. **Register it** in `skills.json` (id, name, category, version, difficulty, description, path, tags).
5. **Validate:**
   ```bash
   python scripts/validate_skills.py
   ```
6. **Test it for real.** Load the skill into an agent and run it on 2–3 realistic tasks. Paste one run into your PR description. Skills that were never executed don't merge.
7. **Open a PR** with a title like `feat(skills): add <skill-id> — <one-line value>`.

## Quality Bar

Reviewers check, in order:

1. **Trigger clarity** — would a router activate this for the right tasks and *only* those?
2. **Workflow concreteness** — numbered steps with decision points, not advice.
3. **Output contract** — exact format, and the example obeys it.
4. **Guardrails** — names real failure modes and human-escalation points.
5. **No fluff** — if a sentence doesn't change behavior, it goes.

## Improving an Existing Skill

- Bump the `version` in frontmatter and `skills.json` (see versioning rules in the spec).
- Explain the failure you observed and how your change fixes it. "I ran it on X, it did Y wrong, now it does Z" is the perfect PR description.

## Commit Style

```text
feat(skills): add <skill-id> — <value>
fix(skills): <skill-id> — <what was wrong>
docs: <what changed>
ci: <what changed>
```

## Code of Conduct

Be kind, be specific, critique skills not people. Assume good faith; most disagreements here are about taste, and taste gets settled by testing.

## License

By contributing, you agree your contributions are licensed under the [MIT License](LICENSE).
