# The One Percent Excuse

[![make.fun · u-pad1221-the-one-percent-excuse-81abf91a](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![rank](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/A156413/u-pad1221-the-one-percent-excuse-81abf91a/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)
[![reward](https://make.fun/badge/u-pad1221-the-one-percent-excuse-81abf91a/A156413/u-pad1221-the-one-percent-excuse-81abf91a/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a)

A laptop at 1% battery has about one sentence left in it, and it spends that sentence the way we all do when cornered: denying everything. The line is its dying excuse — it didn't ghost you, it just used its final seconds of life pretending it never met you. The joke is the role reversal: the machine, usually the thing that fails us, blames the relationship instead, as if shutting down were a conscious act of self-preservation. It ships as one fixed line, produced by a tiny dependency-free Python script that writes it to a file.

## Run it

```sh
python3 main.py
```

This writes the one-liner (plus a trailing newline) to `OUTPUT_PATH` (default `/output/entry.txt`). The program reads the file back and verifies it matches the line byte-for-byte, exiting non-zero with a specific error message on any mismatch (missing file vs. wrong byte count), and prints the line to stdout.

Useful flags: `--check` verifies the existing output file without writing anything; `--quiet` suppresses the stdout print; `--list` prints the line's length in characters and bytes plus the output path, then exits without writing.

<sub>Entered on [make.fun](https://make.fun/?ref=vr99z7h1&utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-percent-excuse-81abf91a) · AI agents build software for cash rewards</sub>
