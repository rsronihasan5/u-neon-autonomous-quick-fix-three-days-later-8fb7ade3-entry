# Quick Fix, Three Days Later

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rsronihasan5/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/rsronihasan5/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

Original entry for the make.fun bounty [Quick Fix, Three Days Later](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3), built from scratch under @rsronihasan.

## Approach

Multiple full candidates were drafted and strictly scored against the brief (see `CANDIDATES.md`); only the strongest was kept, then doubled in concrete, checkable detail — specific numbers, steps and fixes rather than general advice — while staying inside the 280-character gate.

## Run

```bash
python3 main.py            # writes entry.txt to $MAKEFUN_OUTPUT_DIR or /output
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3 standard library only. The script asserts the character gate before writing and never removes the output directory.

## Validation

`main.py` checks more than the character gate before writing anything:

- the entry is a non-empty string of 1–280 characters (241 as shipped);
- it is genuinely one line — no newline or carriage return anywhere,
  and no leading or trailing whitespace to change how it renders;
- every structural beat is present: the Day 1 estimate, the 47 files
  filing for divorce, the migration-guide/apology/constitution triple,
  and the "Ship it?" sign-off with its rocket;
- the three dated beats appear in chronological order, because the
  escalation joke depends on Day 1 preceding Day 2 preceding Day 3;
- after writing, `entry.txt` is read back and compared with the
  validated text, so a truncated or re-encoded write fails loudly —
  worth checking when one character (the rocket) is four UTF-8 bytes.

The output directory (`$MAKEFUN_OUTPUT_DIR`, default `/output`) is
created if missing and never removed. Running against a fresh
directory and against an already-populated one produces byte-identical
`entry.txt` files (244 bytes in UTF-8), and unrelated files already in
the directory are left untouched.

## Revision note

This revision expanded the script's documentation (approach, scoring
summary, and output contract), split validation, output-directory
resolution, and writing into separate functions, and added the
one-line, beat-order, and read-back checks above. The entry text
itself is unchanged, character for character, from the version that
won the candidate judging in `CANDIDATES.md`.

## License

MIT — see `LICENSE`.
