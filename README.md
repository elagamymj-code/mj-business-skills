# MJ Business Skills

**Eight practical agent skills for business strategy, management, finance, sales and persuasion.**

Version 1.0.0 (public edition) · Maintained by M. G. Elagmy

Each skill turns a well-known body of business ideas into a working procedure: when to use it, the steps to follow, worksheets, deliverables and failure checks. Two skills include small Python calculators that run locally.

## Skill catalog

| Skill | Use it for | Ideas drawn from |
|---|---|---|
| [mj-good-strategy](skills/mj-good-strategy/SKILL.md) | Diagnose the challenge, choose a policy, coordinate actions | *Good Strategy/Bad Strategy*, Richard P. Rumelt |
| [mj-competitive-advantage](skills/mj-competitive-advantage/SKILL.md) | Industry structure, value chain, cost and differentiation | *Competitive Advantage*, Michael E. Porter |
| [mj-lean-startup](skills/mj-lean-startup/SKILL.md) | Validate hypotheses, design MVPs, decide pivots | *The Lean Startup*, Eric Ries |
| [mj-high-output-management](skills/mj-high-output-management/SKILL.md) | Improve operational output and managerial leverage | *High Output Management*, Andrew S. Grove |
| [mj-hard-thing-leadership](skills/mj-hard-thing-leadership/SKILL.md) | Hard leadership decisions, crises, hiring, scaling | *The Hard Thing About Hard Things*, Ben Horowitz |
| [mj-financial-intelligence](skills/mj-financial-intelligence/SKILL.md) | Statements, cash, ratios and capital projects | *Financial Intelligence*, Karen Berman and Joe Knight, with John Case |
| [mj-spin-selling](skills/mj-spin-selling/SKILL.md) | Consultative discovery and buyer commitments | *SPIN Selling*, Neil Rackham |
| [mj-influence](skills/mj-influence/SKILL.md) | Ethical persuasion and manipulation audits | *Influence: The Psychology of Persuasion*, Robert B. Cialdini |

These are independent study guides. The books are not included, and no affiliation with or endorsement by their authors or publishers is implied.

For a complete business plan, start with strategy and competitive advantage, validate the riskiest assumptions, check the economics, design operations and leadership, then plan sales and persuasion. See [skill routing and test scenarios](docs/skill-routing.md).

## Installation

Skills follow the [Agent Skills specification](https://agentskills.io/specification). Keep each skill folder together.

**Claude (web/desktop):** build the individual skill archives with `python3 tools/package.py --output dist`, then upload one skill ZIP at a time using the Skills or Plugins add interface. Enable file creation/code execution if required. See [Claude custom skill packaging](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**ChatGPT:** if the Skills upload feature is available in the account, use Plugins → Skills → Add → Upload from your computer and select the individual skill archive; complete any requested review. Availability and supported archive handling depend on account and workspace settings. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

**Claude Code and Codex:** from a copy of this repository, copy one or more complete directories from `skills/` to `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex) in the intended project, or to the corresponding user-level directory under the home directory. Start a new session and invoke the skill by name or a relevant task. See [OpenAI manual skill installation](https://developers.openai.com/api/reference/cli) and [Claude Code skill usage](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips).

Other clients implementing Agent Skills can load the same folders using their documented installation method. Hosts that lack a skill interface can use the relevant `SKILL.md` and reference files as task context. Platform feature availability, activation behavior and tool support vary; no platform-specific permission, connector, model setting or external service is required by the skill instructions.

## Repository layout

```text
skills/mj-<domain>/
  SKILL.md             instructions
  COPYRIGHT.md         ownership notice
  references/          worksheets and notes
  scripts/             calculators, where useful
docs/                  routing and validation record
tools/                 validator and packager
tests/                 automated regression tests
```

## Validate

Requires Python 3.9+ and PyYAML.

```sh
python3 -m pip install -r requirements-dev.txt
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package.py --output dist
```

GitHub Actions runs these checks on every push. See the [validation record](docs/validation.md).

## Copyright

You may download, install, use and share unmodified copies of these materials free of charge. Modifying or selling them requires written permission. See [COPYRIGHT.md](COPYRIGHT.md) for the exact terms. This is not an open-source license. Third-party works remain the property of their rights holders.
