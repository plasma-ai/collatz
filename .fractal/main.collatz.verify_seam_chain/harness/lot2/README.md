# Lot 2 independent verifier harness

This is the structurally disjoint reproduction and attack leg for
`REPORT.md` section `# Lot 2 — even-bank ledger cap`.

## Exact rerun

From the repository root:

```sh
.fractal/main.collatz.verify_seam_chain/tmp/venv-lot1/bin/python \
  .fractal/main.collatz.verify_seam_chain/harness/lot2/verify_lot2.py \
  --telescope-max-a 4095 --cut-mode exact --fence-head 128 \
  --max-stage 8 --stage-extra-gains 1
```

The interpreter used for the filed output is Python 3.13.12. The program is
standard-library-only and every decision uses `int` or `fractions.Fraction`.
It imports none of the frozen author's code.

## Why this route is disjoint

The frozen driver detects anchors by forward shortcut-orbit enumeration,
checks its fence head at one huge common denominator, and infers the
stage-doubled infinite claim from nine finite stage endpoints. This verifier:

1. enumerates legal exit parameters `A` directly and telescopes the half-open
   even cut algebraically, without generating an orbit;
2. encloses the fence series by a short exact rational head plus a closed
   geometric tail;
3. treats a stage as an exact comparison between powers
   `3^(2A+B)` and `2^(3A+2B)`, reproduces the frozen fixed rational
   `A_n=floor(r*4^n)+2` rule, and sums the ordered stage geometrically.

Thus the verdict carrier cannot share the author's anchor-detection or
finite-endpoint-to-infinite-series bug class.

## Inputs that make the legs fail

- `--cut-mode include-next` includes the next odd anchor in the even bank and
  fails `telescope-window-cut` (the endpoint/off-by-one control).
- `--fence-head 64` leaves the independent majorant too coarse to certify
  `<31` and fails `fence-whole-series-below-31`.
- `--stage-extra-gains 0` removes one safety gain from every frozen displayed
  stage and fails `stage-extra-gain` at the first stage, so the geometric
  refutation certificate is not silently applied without its premise.

`output.txt` is a convenience snapshot only. The rerun is the evidence.
