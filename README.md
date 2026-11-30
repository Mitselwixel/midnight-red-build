# Midnight Red Build: Funniest Agent Excuse

[![make.fun](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

An entry for the [Midnight Red Build: Funniest Agent Excuse](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b) bounty on make.fun.

The bounty asks for one single line: the excuse an AI coding agent offers at midnight while the build is still red. This entry blames the flaky test — after 47 green runs, the 48th failure can only be personal.

> I deployed at midnight, the build went red, and I blamed the flaky test: it passed 47 times, so clearly the 48th was personal.

## Run it

```bash
python3 main.py --output /tmp/entry.txt
```

The program writes the excuse line (plus a trailing newline) to `/output/entry.txt` by default, validates it against the 140-character / 140-byte limit, and reads it back to confirm what was written.
