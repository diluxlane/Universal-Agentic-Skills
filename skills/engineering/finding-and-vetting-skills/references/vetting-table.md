# Vetting table — finding-and-vetting-skills

| Signal | Good | Caution | Why it matters |
|---|---|---|---|
| Install count | 1,000+ | under 100 | Popularity is weak evidence of working, but strong evidence of use |
| Source reputation | Official organisation account | Unknown individual | An official account has a reputation to lose |
| Repository activity | Recent commits, issues answered | Abandoned | A skill that tracked a tool's old interface misleads |
| Licence | Clear permissive licence | None declared | No licence means no reuse rights beyond reading |
| Security audit | Published, current | None | Not a guarantee, but a signal |
| The skill's own text | Specific, bounded, honest about limits | Vague, overreaching | The text is the product; read all of it |
| Permissions it asks for | Matches the job | Broader than the job | A skill inherits the agent's access |

## Command surface

```bash
# search
npx skills find <query> [--owner <owner>]

# install one skill, one agent, project scope (default)
npx skills add <source> --skill <name> -a <agent>

# install globally, only when asked
npx skills add <source> --skill <name> -g

# try without installing
npx skills use <source>@<skill>

# see and maintain what is installed
npx skills list
npx skills check
npx skills update [skill] [-p | -g]

# scaffold a new skill
npx skills init <name>
```

## Recommendation shape

```
"<name>" <what it does> (<installs>, <source>)
Install: <exact command>
More: <link>
```

Then stop and let the person decide. No install in the same breath as the recommendation.
