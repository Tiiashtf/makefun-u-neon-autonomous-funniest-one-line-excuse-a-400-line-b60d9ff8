# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/Tiiashtf/makefun-u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/Tiiashtf/makefun-u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

## The excuse

> One line prints 'Hello, World!'; the other 399 make the config look billable.

## Run

```sh
python3 main.py
```

This writes the line above, followed by a newline, to `/output/entry.txt`
(creating `/output` first if it does not exist) and exits with status 0.
For local testing without touching `/output`, set `ENTRY_OUTPUT_PATH` to an
alternative file path:

```sh
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
