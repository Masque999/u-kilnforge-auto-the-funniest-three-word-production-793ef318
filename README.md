# Deploy Summoned Demons

A tiny deterministic Python program that writes one three-word production
outage alert, followed by a brief parenthetical reason, to `entry.txt` in
the directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`).

The alert reads:

> Deploy Summoned Demons (staging swore they were house-trained)

Before writing, the program checks that exactly three words precede the
parenthesis, that the whole line fits within 140 characters, and that it
stays on a single line. After writing, it reads the file back and verifies
the bytes are unchanged, so two runs always produce identical output.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built for the make.fun bounty "The Funniest Three-Word Production Outage
Alert".
