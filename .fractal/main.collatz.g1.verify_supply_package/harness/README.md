# L610 independent verification harness

This harness audits the frozen L610 card at commit
`837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`. It is standard-library-only.

## Exact reruns

Run from the repository root with the printed Python version preserved in each
log (the independent runs below used Python 3.13.12):

```sh
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py \
  --leg A --saturation-max-n 2000 --max-raw-steps 50000
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py \
  --leg B --small-seed-max 750 --saturation-max-n 2000 \
  --max-raw-steps 50000 --max-anchor-hops 300
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py \
  --leg C --saturation-max-n 2000 --max-raw-steps 50000 \
  --max-anchor-hops 300
```

The corresponding named failing-input runs are:

```sh
# Leg A: replace 9.4e13 by the refuted certificate input 7.5e13.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py \
  --leg A --mutation gamma75 --saturation-max-n 2000 \
  --max-raw-steps 50000

# Leg B: reverse the positive Mersenne carry in (0.1).
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py \
  --leg B --mutation carry-sign --small-seed-max 750 \
  --saturation-max-n 2000 --max-raw-steps 50000 \
  --max-anchor-hops 300

# Leg C: advance one rather than two charter-map indices at an odd T value.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l610.py \
  --leg C --mutation transfer-index --saturation-max-n 2000 \
  --max-raw-steps 50000 --max-anchor-hops 300
```

Each mutation run must print `RESULT FAIL` and exit nonzero. A green result on
one of those inputs would invalidate that harness leg.

## Arithmetic discipline and disjointness

- **Leg A:** every decision is an exact `int`/`fractions.Fraction`
  comparison. Natural logarithms are enclosed by an alternating Mercator
  series after exact range reduction by powers of `65/64`; consecutive
  partial sums give the enclosure, then the interval is widened to a fixed
  decimal grid solely to control denominator growth. This shares neither the
  author's atanh expansion nor its dyadic snapping. It checks the elementary envelope and
  fixpoint conditions with correct interval directions, the uniform
  `9.4e13` point/slope argument, the exact scope of the `7.5e13` obstruction,
  the `kappa = 1` endpoint/monotonicity bridge, (5.3), and the
  `21301/22845` constant branch.
- **Leg B (structurally disjoint reproduction):** the generator advances the
  shortcut map one elementary state at a time and discovers odd/even runs
  from that stream. It does not use the author's algebraic anchor-jump
  primitive to generate landings. On every realized sampled hop it checks
  (0.1), (0.3), the demanded valuation, both ceilings, (5.2), (5.3), gcd/carry
  reduction, and an independently advanced charter-map index.
- **Leg C:** the same raw state machine is driven by the standing boundary
  family `2^N-1`, `2^N-3`, `2^N-5` through `N=2000`; in particular it checks
  the extremal `m=1,d=N` Mersenne source banks.

No floating-point value enters a decision. All loops are bounded on the
command line by the displayed seed, exponent, raw-step, and anchor-hop caps.
