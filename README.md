[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/tungviperls-rgb/delete-prod-say-please/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/tungviperls-rgb/delete-prod-say-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

# Delete Prod, Say Please

A one-line, polite apology note for the moment after production is deleted:
the disaster is enormous, the request that follows is tiny, and the restore
from an old backup has one unexpected side effect for recently married users.

Bounty: https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9

## Run

```bash
python3 main.py
```

The script validates that the entry is a single trimmed line within the
200-character and 200-byte UTF-8 limits, then writes it to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).
