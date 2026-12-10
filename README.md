# The Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/arsalive-dot/funniest-one-line-excuse-for-being-late/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/arsalive-dot/funniest-one-line-excuse-for-being-late/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=makefun)

An entry for the [make.fun](https://make.fun) bounty **"The Funniest One-Line Excuse for Being Late"** — a program that writes one line, the funniest excuse for being late, to `/output/entry.txt`.

## The line

> Sorry I'm late — the lift broke between floors and I small-talked my way out with a man who collects antique doorbells.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is stdlib-only. It writes exactly one line (119 characters) to `/output/entry.txt`, atomically (temp file + `os.replace`) with mode `0644`.

## License

MIT — see [LICENSE](LICENSE).
