# Adapters

An adapter translates this registry into whatever a host expects. The library works without any adapter: every skill is a Markdown file with YAML frontmatter following the Agent Skills layout, so a host that reads `SKILL.md` files can use it directly.

## Two modes

| Mode | What it needs | What it does |
|---|---|---|
| Markdown-only | A model that can read files | Read `SKILL.md`, follow the procedure |
| Router | Python 3.9+ | `scripts/router.py` selects a shortlist from the registry; the host executes |

The router is side-effect free: it prints a plan, it never executes a step.

## Adapter contract

An adapter must provide:

1. **Discovery** — a path where `SKILL.md` files are found, with `name` and `description` read from frontmatter.
2. **Loading** — progressive disclosure: the body loads only when the skill is selected, references only when the procedure needs them.
3. **Tool mapping** — a table from the tools a skill names (`web_fetch`, `cloud_browser`, `python3`, `git`) to the host's actual capability, or an explicit "unavailable" so the skill can fall back.
4. **Permission mapping** — R0 to R4 mapped to the host's own approval model. The host's model always wins.
5. **Refusal** — a skill that asks for more than the host grants must be refused, not silently downgraded.

## Writing one

Keep it small. An adapter that guesses at tool names is worse than no adapter: the skill will claim a capability the host does not have.
