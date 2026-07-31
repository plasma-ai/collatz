# YAH stage-(b) hostile-audit harness

All mathematical decisions use Python arbitrary-precision integers and exact
token rewrites. No floating-point value is used for a verdict.

From the worktree root, re-run the frozen author programs (each subprocess is
bounded to 180 seconds):

```sh
python3 .fractal/main.collatz.g2p.verify_yah_stage_b/harness/author_rerun.py \
  --timeout-seconds 180 \
  --output-dir .fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/author
```

Run the independent Lot-1 attack legs:

```sh
python3 .fractal/main.collatz.g2p.verify_yah_stage_b/harness/independent_lot1.py \
  --output .fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/lot1_independent.json \
  --max-exhaustive-d 7 --max-orbit-d 192 --counter-max 8191
```

The independent runner derives generalized canonical transitions from integer
arithmetic and asks the frozen inventory to license them (map -> boundary word
-> rule lookup), the reverse direction from the author's registered-row
generation (rules/producer -> finite rows). Its counter leg exhausts all
integers through the command-line bound and tests carry/borrow boundaries near
powers of two up to 256 bits. Its built-in mutation teeth must all be rejected.
