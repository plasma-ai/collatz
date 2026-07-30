---
name: harness/README
desc: Runnable exact-arithmetic reproduction and refutation legs for WELD, PERTIF, and MINGAP.
tags: []
sources: []
created: 2026-07-30T16:52:00Z
updated: 2026-07-30T16:55:14Z
---

# harness/README

All primary legs use only the Python 3 standard library, integer arithmetic,
and `fractions.Fraction`; no floating-point value carries a verdict. They were
run with CPython 3.13.12.

From the workspace root:

```sh
NODE_ROOT="$PWD/.fractal/main.collatz.research.verify_weld_wave"
python3 "$NODE_ROOT/memory/harness/lot_a/main.py"
python3 "$NODE_ROOT/memory/harness/lot_b/main.py"
python3 "$NODE_ROOT/memory/harness/lot_c/main.py"
python3 "$NODE_ROOT/memory/harness/lot_c/five_state_bounded_screen.py" \
  --max-counter 20 --cap 500
```

The first three scripts fail loudly on every assertion and run mutation
controls. The bounded five-state screen is explicitly finite corroboration,
not a proof of the unbounded theorem; both search bounds are required on its
command line.

`lot_c/main.py` reads only the preserved U2 transition asset
`lot_c/assets/u2_machine.json`, whose expected SHA-256 is checked in the
script. To validate that asset against Ivanov's primary appendix independently:

```sh
curl -L --fail --max-time 90 \
  https://theses.hal.science/tel-01272318/document \
  -o /tmp/ivanov-u2.pdf
pdftotext -layout /tmp/ivanov-u2.pdf /tmp/ivanov-u2.txt
python3 "$NODE_ROOT/memory/harness/lot_c/validate_u2_primary.py" \
  --text /tmp/ivanov-u2.txt \
  --asset "$NODE_ROOT/memory/harness/lot_c/assets/u2_machine.json"
```

The accepted primary PDF in this pass had SHA-256
`8acd4c88d77a3439fa377bdfcf66d0394e29f4d7b2b2d4ffd16b0d1ac3bd69c0`.
The parser requires exactly states 1 through 278 and fieldwise equality of
every instruction and target.
