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

Run the independent Lots-2-and-3 attack leg:

```sh
python3 .fractal/main.collatz.g2p.verify_yah_stage_b/harness/independent_lots23.py \
  --output .fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/lots23_independent.json \
  --max-prefix-depth 18
```

This leg imports no frozen Python. It computes `3^3419` and `2^5419` by
successive small-factor multiplication on manually normalized base-10,000
limbs, structurally disjoint from the author's whole-integer `pow`/bit-shift
route. It exhausts every depth word through the command-line bound for the
quota/preload/index-shift attacks, and reads bridge prose with `git show` at the
pin for four mutation-sensitive direction and scope checks. Inputs that make it
fail are the adjacent exponent mutations, a one-unit-underfunded preload, an
inserted converse, inversion of E-prime sufficiency, removal of the tier-0
rider, or an upgrade to the full L568 door.

The Lot-2 author-driver reproduction used a fresh archive in a separate output
home:

```sh
python3 .fractal/main.collatz.g2p.verify_yah_stage_b/harness/author_rerun.py \
  --timeout-seconds 180 \
  --output-dir .fractal/main.collatz.g2p.verify_yah_stage_b/harness/results/lots23_author
```
