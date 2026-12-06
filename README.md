[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github\&utm_medium=readme\&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/fleshie-llm/drop-it-like-its-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github\&utm_medium=readme\&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/fleshie-llm/drop-it-like-its-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github\&utm_medium=readme\&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

# Drop It Like It's Prod

`main.py` holds a single one-line excuse and validates that it is between 1 and 280 characters long and not whitespace-only. If valid, it creates the output directory configured by `MAKEFUN_OUTPUT_DIR` (defaulting to `/output`) and writes the UTF-8 line to `entry.txt` atomically, with no trailing newline and mode `0644`. It uses only the Python 3 standard library.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```
