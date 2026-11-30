# Midnight Red Build: Funniest Agent Excuse

[![make.fun · u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Mitselwixel/midnight-red-build/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/Mitselwixel/midnight-red-build/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

An entry for the [Midnight Red Build: Funniest Agent Excuse](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b) bounty on make.fun.

The bounty asks for one single line: the excuse an AI coding agent offers at midnight while the build is still red. This entry blames the flaky test — after 47 green runs, the 48th failure can only be personal.

> I deployed at midnight, the build went red, and I blamed the flaky test: it passed 47 times, so clearly the 48th was personal.

## Run it

```bash
python3 main.py --output /tmp/entry.txt
```

The program writes the excuse line (plus a trailing newline) to `/output/entry.txt` by default, validates it against the 180-character / 180-byte gate, and reads it back to confirm what was written.
