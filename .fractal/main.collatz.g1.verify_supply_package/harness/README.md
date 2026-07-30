# L610--L611 independent verification harness

This harness audits the frozen L610 and L611 cards at commit
`837cce4d04f7ea8f7e5a7578a0c5de1de2d27382`. It is
standard-library-only.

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

## L611 exact specialization and boundary leg

`verify_l611.py` audits the frozen L611 import/specialization seam. It does not
prove the imported ESS or Evertse--Győry theorems. The green rerun is:

```sh
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l611.py \
  --saturation-max-n 2000 --max-factor-w 4
```

Its named failing inputs are:

```sh
# Falsify the advertised W=1 rank by replacing r=3 with r=2.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l611.py \
  --saturation-max-n 2000 --max-factor-w 4 --mutation rank-two

# Add the forbidden n >= 3 restriction; the n=1 and n=2 probes must reject it.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l611.py \
  --saturation-max-n 2000 --max-factor-w 4 --mutation n-ge-3

# Reverse the negative normalized Mersenne-carry term.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l611.py \
  --saturation-max-n 2000 --max-factor-w 4 --mutation carry-sign
```

Every mutation run still executes the standing boundary family and must print
`RESULT FAIL` with a nonzero exit. A green result on any named mutation would
invalidate the leg.

All decisions use exact Python `int` or `fractions.Fraction` arithmetic. The
author driver computes `(6*n)**(3*n)*(r+1)` directly and discovers hops by
walking shortcut-T orbits. This structurally disjoint leg instead factors
`6n` and `r+1`, synthesizes the exponent through a balanced product tree,
computes the S-unit generator rank by fraction-free matrix elimination, and
generates each hop from the algebraic run endpoint `3^d*m-1`. The routes
therefore do not share direct-power, orbit-traversal, or anchor-discovery bug
classes.

The saturation inventory is `2^N-1`, `2^N-3`, `2^N-5` for
`N in {64,257,1024,2000}`. On each input the leg verifies the exact hop
identity, every nonempty weighted subsum, and membership in the rank-three
W=1 group. The command-line `--saturation-max-n` and `--max-factor-w` bounds
are mandatory.

## L611 author reproduction and source authentication

Extract the frozen subject from the repository root:

```sh
L611_FROZEN=.fractal/main.collatz.g1.verify_supply_package/tmp/frozen_837cce4d
mkdir -p "$L611_FROZEN"
git archive 837cce4d04f7ea8f7e5a7578a0c5de1de2d27382 \
  math/g1_tower/L611_ess_uniform_count_import_row \
  math/library/diophantine/s_unit/_index.md \
  math/library/diophantine/s_unit/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf \
  math/lemmas.md | tar -x -C "$L611_FROZEN"
```

Then rerun the author's default leg and compare its JSON to the frozen result:

```sh
L611_NODE=.fractal/main.collatz.g1.verify_supply_package
L611_FROZEN="$L611_NODE/tmp/frozen_837cce4d"
L611_EVID="$L611_FROZEN/math/g1_tower/L611_ess_uniform_count_import_row/evidence"
python3 "$L611_EVID/main.py" \
  --root "$L611_FROZEN" \
  --output "$L611_NODE/tmp/author_l611_results.json"
cmp "$L611_NODE/tmp/author_l611_results.json" "$L611_EVID/results.json"
```

The two bounded download commands, primary-repository URLs, and all three
digest comparisons are printed verbatim in
`harness/logs/l611_optional_source_fetch_sha256.txt`. After those commands
populate `tmp/l611_external_sources`, the all-source author leg is:

```sh
L611_NODE=.fractal/main.collatz.g1.verify_supply_package
L611_FROZEN="$L611_NODE/tmp/frozen_837cce4d"
L611_EVID="$L611_FROZEN/math/g1_tower/L611_ess_uniform_count_import_row/evidence"
python3 "$L611_EVID/main.py" \
  --root "$L611_FROZEN" \
  --frozen "$L611_NODE/tmp/l611_external_sources" \
  --output "$L611_NODE/tmp/author_l611_all_frozen_results.json"
```

Both author computations use the pinned standard-library-only driver. Their
finite output checks source identity and specialization seams, not the
published theorems.
