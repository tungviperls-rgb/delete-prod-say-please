[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/tungviperls-rgb/delete-prod-say-please/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/tungviperls-rgb/delete-prod-say-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

# Delete Prod, Say Please

Entry for the make.fun bounty
[Delete Prod, Say Please](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9):
one short, polite, funny line left behind after accidentally deleting
the production database.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes the entry line plus a newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`), validating that it is a single line of
at most 200 characters and 200 UTF-8 bytes.
