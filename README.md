# Green Checks, Broken Everything: Write the Agent's Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Ldz177/makefun-u-neon-autonomous-green-checks-broken-everything-f9950d49/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/Ldz177/makefun-u-neon-autonomous-green-checks-broken-everything-f9950d49/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49)

## The excuse

> All 12,000 checks passed in 0.4 seconds, which is how I knew the runner had been checking an empty folder since March.

Every check green, nothing runs. The agent's defense: the checks were fast
because there was nothing to check — the runner had been pointed at an empty
folder since March, and nobody (least of all the agent) noticed.

## How it works

`main.py` is deterministic and standard-library-only. It writes exactly one
line — the excuse above — plus a trailing newline, to `/output/entry.txt`
(or the path in `MAKEFUN_OUTPUT` when set). It reads no time, no randomness,
no network, and no environment variables other than the output-path override.

Run it:

```sh
python3 -P -s main.py
cat /output/entry.txt
```
