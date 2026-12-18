<div align="center">

# 🧠 AI Agent Skills Library

### Plug-in skills that turn a general-purpose AI agent into a specialist.

**Research · Coding · Data · Writing · Automation · Security**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-8_flagship-blue.svg)](#-skill-catalog)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Validate](https://github.com/ashutosh091195-commits/ai-agent-skills-library/actions/workflows/validate.yml/badge.svg)](https://github.com/ashutosh091195-commits/ai-agent-skills-library/actions/workflows/validate.yml)

*Stop re-prompting your agent from scratch. Give it a skill.*

</div>

---

## ✨ Why this library?

Most agent projects fail in the same place: the model is smart, but it has **no repeatable way of working**. Every run improvises — different steps, different quality, different output format.

A **skill** fixes that. Each skill in this library is a self-contained, battle-tested playbook that defines:

| Layer | What it gives your agent |
|---|---|
| 🎯 **Trigger** | Exactly when the skill should activate (and when it must not) |
| 🧭 **Workflow** | A step-by-step procedure, not vague advice |
| 🛠️ **Tools** | Which tools to use, in what order, with what inputs |
| 📦 **Output contract** | A strict, predictable format downstream systems can parse |
| 🛡️ **Guardrails** | Failure modes, safety checks, and when to ask a human |
| ✅ **Examples** | Worked input → output pairs the agent can pattern-match |

Skills are plain Markdown with YAML frontmatter — **framework-agnostic**. Use them with LangChain, CrewAI, AutoGen, the OpenAI / Anthropic APIs, or your own agent loop. No lock-in, no dependencies.

---

## 📚 Skill Catalog

| Skill | Category | What it does | Difficulty |
|---|---|---|---|
| 🔬 [Deep Research](skills/research/deep-research/SKILL.md) | Research | Multi-source investigation with citations and confidence scoring | Advanced |
| ✔️ [Fact Checker](skills/research/fact-checker/SKILL.md) | Research | Verifies claims against primary sources, flags misinformation | Intermediate |
| 👀 [Code Reviewer](skills/coding/code-reviewer/SKILL.md) | Coding | Senior-level PR reviews: bugs, security, performance, style | Advanced |
| 🐛 [Debugger](skills/coding/debugger/SKILL.md) | Coding | Systematic root-cause analysis instead of guess-and-patch | Advanced |
| 📊 [Data Analyst](skills/data/data-analyst/SKILL.md) | Data | From raw CSV/SQL to insight, charts, and honest caveats | Intermediate |
| ✍️ [Technical Writer](skills/writing/technical-writer/SKILL.md) | Writing | Docs, READMEs, and tutorials developers actually read | Beginner |
| ⚙️ [Workflow Automator](skills/automation/workflow-automator/SKILL.md) | Automation | Designs reliable multi-step automations with error handling | Advanced |
| 🔐 [Security Auditor](skills/security/security-auditor/SKILL.md) | Security | Threat modeling + vulnerability review for apps and APIs | Advanced |

> Machine-readable index: [`skills.json`](skills.json) — load it to let your agent discover skills at runtime.

---

## 🚀 Quick Start

### 1. Clone

```bash
git clone https://github.com/ashutosh091195-commits/ai-agent-skills-library.git
cd ai-agent-skills-library
```

### 2. Load a skill into your agent

**Python (any LLM API):**

```python
from pathlib import Path

skill = Path("skills/research/deep-research/SKILL.md").read_text()

messages = [
    {"role": "system", "content": f"You are an expert agent. Follow this skill exactly:\n\n{skill}"},
    {"role": "user", "content": "Research the current state of solid-state batteries."},
]
# Pass `messages` to your model provider of choice.
```

**Skill discovery from the catalog:**

```python
import json

catalog = json.load(open("skills.json"))
for skill in catalog["skills"]:
    print(skill["id"], "→", skill["path"])
```

### 3. Validate the library

```bash
python scripts/validate_skills.py
```

Every skill is checked for frontmatter, required sections, and a valid catalog entry. CI runs the same check on every push.

---

## 🧩 Compose skills into agents

Skills are designed to chain. Output contracts line up so one skill's result is the next skill's input:

```text
Deep Research ──▶ Fact Checker ──▶ Technical Writer ──▶ 📄 Publishable report
     │                                                        ▲
     └──────────── Data Analyst (charts & numbers) ───────────┘
```

See [`examples/research-to-report.md`](examples/research-to-report.md) for a complete worked pipeline, and [`docs/composition-guide.md`](docs/composition-guide.md) for patterns (pipeline, router, reviewer-loop, supervisor).

---

## 🗂️ Repository Structure

```text
ai-agent-skills-library/
├── skills/                  # The library itself
│   ├── research/            #   deep-research, fact-checker
│   ├── coding/              #   code-reviewer, debugger
│   ├── data/                #   data-analyst
│   ├── writing/             #   technical-writer
│   ├── automation/          #   workflow-automator
│   └── security/            #   security-auditor
├── templates/               # SKILL_TEMPLATE.md — start a new skill in minutes
├── docs/                    # Skill specification & composition guide
├── examples/                # End-to-end multi-skill pipelines
├── scripts/                 # validate_skills.py — quality gate
├── skills.json              # Machine-readable catalog
└── .github/workflows/       # CI validation on every push
```

---

## 🏆 The Quality Bar

A skill only enters this library if it passes **all** of these:

- [x] **Trigger clarity** — activation conditions are unambiguous
- [x] **Deterministic workflow** — numbered steps, decision points spelled out
- [x] **Output contract** — exact format, with a filled example
- [x] **Guardrails** — known failure modes and human-escalation rules
- [x] **No fluff** — every line changes agent behavior; nothing decorative
- [x] **Validated** — passes `scripts/validate_skills.py` in CI

Full spec: [`docs/skill-spec.md`](docs/skill-spec.md)

---

## 🗺️ Roadmap

- [ ] **v1.1** — Product, marketing, and finance skill packs
- [ ] **v1.2** — Skill scoring harness: benchmark each skill against eval tasks
- [ ] **v1.3** — One-command installer (`npx skills add deep-research`)
- [ ] **v2.0** — Community registry with ratings and versioned skills

Vote or propose skills in [Issues](../../issues).

---

## 🤝 Contributing

New skills, sharper workflows, and better examples are all welcome.
Start with [`CONTRIBUTING.md`](CONTRIBUTING.md) and the [skill template](templates/SKILL_TEMPLATE.md) — most good skills are written in under an hour.

## 📄 License

[MIT](LICENSE) — use it, fork it, ship it. Attribution appreciated, not required.

---

<div align="center">

**Built by [Ashutosh](https://github.com/ashutosh091195-commits)** · If this library makes your agent smarter, ⭐ star it so others find it.

</div>
