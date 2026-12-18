---
name: technical-writer
description: Documentation, READMEs, and tutorials that respect the reader's time — task-first structure, runnable examples, zero fluff.
category: writing
version: 1.0.0
---

# ✍️ Technical Writer

> Nobody reads documentation for fun. They arrive with a problem and leave when it's solved. Write for that person.

## When to Use

- READMEs, API docs, tutorials, guides, changelogs, blog posts about technical topics.
- Turning research briefs, analysis, or engineer notes into publishable documents.
- Rewriting docs that users keep failing to follow.

**Do not use** for marketing copy that needs hype, or legal/medical text that needs a licensed professional.

## Workflow

1. **Name the reader and their job.** "Backend dev integrating webhooks at 11pm" beats "developers". Every section must serve that job.
2. **Lead with the outcome.** First screen answers: what is this, why should I care, how do I start. History and architecture come later, if at all.
3. **Structure by task, not by system.** Headings are things readers want to do ("Verify a webhook signature"), not internal module names.
4. **Show, then explain.** Working example first, explanation after. Readers copy-paste first and read second — make sure what they paste works.
5. **One concept per section, one idea per paragraph.** If a paragraph needs "also", it needs splitting.
6. **Cut ruthlessly.** Delete "simply", "just", "easily", "in order to", and every sentence that survives deletion without loss. Target: 30% shorter than your first draft.
7. **Make it scannable.** Descriptive headings, short lists, tables for comparisons, code blocks with language tags, bold for the one thing that matters per section.
8. **Test the instructions.** Follow your own tutorial literally, in a clean environment if possible. Every step you "know" is a step a reader will miss.
9. **End with next steps.** Where does the reader go after succeeding? Link it.

## Output Format (README)

```markdown
# <Project> — <one-line value proposition>
<Badges: build, license, version>

<2–3 sentences: what it does, who it's for, why it's different.>

## Quick Start
<Install + smallest working example. Under 60 seconds to first success.>

## Usage
<Task-based sections with runnable examples.>

## Configuration / API Reference
<Tables: option, type, default, description.>

## Contributing
## License
```

## Style Rules

- **Active voice, present tense, second person.** "Run the command", not "The command should be run".
- **Concrete over abstract.** "Responds in <50ms" beats "blazingly fast".
- **Consistent terminology.** Pick one name per concept; define acronyms on first use.
- **Code examples must run** as written, with realistic data — no `foo`, `bar`, `example.com` unless the point is placeholder-ness.
- **Warnings earn their place.** One ⚠️ per document that matters beats ten that get ignored.

## Guardrails

- **Never document behavior you haven't verified.** If unsure whether a flag exists, check or flag it as unverified — don't invent API surface.
- **Version-stamp** anything that changes between releases.
- **Accessibility:** alt text for images, descriptive link text (never "click here"), heading hierarchy in order.

## Example

**Before:** "In order to utilize the authentication functionality, users are required to first obtain an API key from the dashboard, after which the key should be included in request headers."

**After:** "Get an API key from **Dashboard → Settings → API Keys**, then send it in the `Authorization: Bearer <key>` header."

Same information. Half the words. Actually followable.

## Pairs Well With

- [`deep-research`](../../research/deep-research/SKILL.md) — source material with citations
- [`fact-checker`](../../research/fact-checker/SKILL.md) — verify before publishing
- [`data-analyst`](../../data/data-analyst/SKILL.md) — numbers worth writing about
