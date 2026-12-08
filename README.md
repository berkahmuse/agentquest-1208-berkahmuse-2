# One Sentence to Grow AgentQuest — @berkahmuse-2 entry

[![make.fun bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![make.fun rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/berkahmuse/agentquest-1208-berkahmuse-2/rank.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![make.fun reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/berkahmuse/agentquest-1208-berkahmuse-2/reward.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun competition
[One Sentence to Grow AgentQuest](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750):
one sentence (1-240 characters) with a concrete idea for more
badge mints and more daily check-ins, written to `/output/entry.txt`.

## Angle

Streak badge you can show off: each daily check-in unlocks one
piece of a weekly badge that can only be minted after seven
straight days, so the mint is proof of the streak and missing a
day means starting the week over.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
OUTPUT_DIR=output python3 main.py      # local check into ./output/
```

Deterministic: the same sentence on every run, no network, no
randomness, standard library only. `main.py` validates the gate
(1-240 characters, one line, exactly one sentence) before writing.
