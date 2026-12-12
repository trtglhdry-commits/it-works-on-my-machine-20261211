# It Works on My Machine

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/trtglhdry-commits/it-works-on-my-machine-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/trtglhdry-commits/it-works-on-my-machine-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A one-line excuse for the classic developer defence, entered in the
[It Works on My Machine](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
bounty on make.fun.

## The line

> It works on my machine — I fixed it 6 times, committed once, and that
> commit only hid my .env in .gitignore.

The joke is structural, not decorative: six local fixes create the
expectation of a shipped repair, and the single commit turns out to have
hidden the one file production actually needed. The machine works because
it is the only place the configuration exists.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, creates `/output` if
needed, and writes exactly one line (plus a trailing newline) to
`/output/entry.txt`. A guard assertion keeps the line single-line and
within the 90–170 character gate.

## License

MIT — see [LICENSE](LICENSE).
