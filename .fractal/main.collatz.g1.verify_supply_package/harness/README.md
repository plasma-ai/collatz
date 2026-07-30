# L610--L613 independent verification harness

This harness audits the frozen L610, L611, L612, and L613 cards at commit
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

## L612 low-low census and density-modulus audit

The executed audit used a scratch-only virtual environment.  There are no
third-party verdict-bearing dependencies; the environment inventory prints
only the bundled `pip==25.3`:

```sh
L612_NODE=.fractal/main.collatz.g1.verify_supply_package
python3 -m venv "$L612_NODE/tmp/venv_l612"
"$L612_NODE/tmp/venv_l612/bin/python" --version
"$L612_NODE/tmp/venv_l612/bin/python" -m pip freeze --all
```

The printed bootstrap and in-venv reproduction are preserved in
`harness/logs/venv_bootstrap_l612.txt` and
`harness/logs/venv_reproduction_l612.txt`.  The portable commands below use
`python3` because the harness is standard-library-only; substituting the
scratch venv's interpreter reproduces the filed logs exactly.

The independent L612 leg is:

```sh
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l612.py \
  --saturation-max-n 2000 --max-width 4 \
  --max-window-n 14 --max-window-k 4 \
  --max-block 10 --late-index 10000
```

Its named failing inputs are:

```sh
# Reverse every Mersenne-carry pair in the endpoint-only bridge.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l612.py \
  --saturation-max-n 2000 --max-width 4 \
  --max-window-n 14 --max-window-k 4 \
  --max-block 10 --late-index 10000 --mutation carry-sign

# Replace ceil(M/2) by floor(M/2); M=1,3,17 are explicit witnesses.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l612.py \
  --saturation-max-n 2000 --max-width 4 \
  --max-window-n 14 --max-window-k 4 \
  --max-block 10 --late-index 10000 --mutation drop-ceiling

# Swap uniform-window density for initial-prefix density.  The growing sparse
# block family has prefix density zero and upper Banach density one.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l612.py \
  --saturation-max-n 2000 --max-width 4 \
  --max-window-n 14 --max-window-k 4 \
  --max-block 10 --late-index 10000 --mutation quantifier-swap

# At epsilon=1, budget B_1 rather than the required C_M(2), which includes B_2.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l612.py \
  --saturation-max-n 2000 --max-width 4 \
  --max-window-n 14 --max-window-k 4 \
  --max-block 10 --late-index 10000 --mutation shrink-modulus
```

Every mutation still runs the standing saturation inventory
`2^N-1, 2^N-3, 2^N-5` for
`N in {64,257,1024,2000}`. Each must print `RESULT FAIL` and exit
nonzero; a green result on any named mutation invalidates the leg.

All decisions use exact Python `int` or `fractions.Fraction` arithmetic.
The author discovers anchors by walking raw shortcut-`T` states, computes
matrix rank by rational Gaussian elimination, and enumerates window words as
bit masks. The disjoint verifier instead generates each anchor hop from the
closed endpoint formula, certifies the rank-\(2W+1\) group through an explicit
valuation left inverse, and enumerates low positions by cardinality with
`itertools.combinations`. Thus the two routes do not share orbit-traversal,
rank-elimination, or window-generation bug classes.

Green in this audit means that the verifier's conclusions reproduce, including
the card-note refutation: the pinned note puts the first density-modulus scale
at \(\exp(4\cdot18^9)\), but the smallest allowed
\(\epsilon=1\) has \(K_\epsilon=2\) and therefore uses \(B_2\), whose exact
logarithmic exponent is \(6\cdot30^{15}=86093442000000000000000\).
The theorem display itself survives this attack.

## L612 author reproduction

The frozen subject was extracted from the repository root by:

```sh
L612_FROZEN=.fractal/main.collatz.g1.verify_supply_package/tmp/frozen_837cce4d_l612
mkdir -p "$L612_FROZEN"
git archive 837cce4d04f7ea8f7e5a7578a0c5de1de2d27382 \
  math/g1_tower/L612_low_low_hop_census math/lemmas.md \
  | tar -x -C "$L612_FROZEN"
```

The author's full deterministic leg and byte comparison are:

```sh
L612_NODE=.fractal/main.collatz.g1.verify_supply_package
L612_FROZEN="$L612_NODE/tmp/frozen_837cce4d_l612"
L612_EVID="$L612_FROZEN/math/g1_tower/L612_low_low_hop_census/evidence"
python3 "$L612_EVID/main.py" \
  --root "$L612_FROZEN" \
  --output "$L612_NODE/tmp/author_l612_results.json"
cmp "$L612_NODE/tmp/author_l612_results.json" "$L612_EVID/results.json"
```

The finite author run checks algebraic and combinatorial seams; it does not
prove ESS or the divergent-orbit quantifier.

## L613 pair-uniform census and Eulerian ceiling

The independent L613 leg is standard-library-only. The filed run used the
scratch venv recorded in `logs/venv_bootstrap_l613.txt`; `python3` below may be
replaced by that venv's interpreter.

```sh
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128
```

Its named failing inputs use the same finite bounds:

```sh
# Delete loops from the complete directed multigraph.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128 --break drop-loops

# Claim D^2 B rather than D^2 B + 1 vertices in the linear word.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128 --break word-length

# Demand a record 2D+1, strictly above the extremal word's 2D-1.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128 --break force-faster

# Replace the ordered-pair inventory D^2 by D.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128 --break swap-d2

# Assert occurrence injection after deleting L29(i)'s distinctness input.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128 --break drop-distinctness

# Replace the least possible record of D distinct positive odds, 2D-1, by D.
python3 .fractal/main.collatz.g1.verify_supply_package/harness/verify_l613.py \
  --saturation-max-n 2000 --max-anchor-hops 160 --max-span 3 \
  --max-window-n 50 --max-word-parameter 5 --max-word-depth 40 \
  --fresh-symbol-count 500 --log-terms 128 --break drop-odd-step
```

Every mutation run must print `RESULT FAIL` and exit nonzero. The green run
prints 24/24 and `RESULT PASS`. All seven runs include
`2^N-1, 2^N-3, 2^N-5` for
`N in {64,257,1024,2000}`. The `swap-d2` failure is the real-anchor window
`2^64-1`, `W=1`, `N=50`, `t=80`, `D=47`, `B=1`; the
`drop-distinctness` failure is the repeated source anchor 1 at indices 129 and
130.

All verdict-bearing calculations use exact Python `int` or
`fractions.Fraction`. In particular, the price check encloses
\(\log 2=\sum_{k\ge1}(k2^k)^{-1}\) between exact rational bounds; no
floating-point value enters a decision.

The author's sharpness leg builds the complete directed multigraph and walks it
with Hierholzer's mutable adjacency stacks. This verifier constructs the
order-two de Bruijn cycle by the closed FKM concatenation of the Lyndon words
whose lengths divide two, then verifies its pair multiset with `Counter`.
These routes share neither edge-walk state nor adjacency mutation and are
structurally disjoint. The same leg directly enumerates all exponent words in
its stated finite box, certifies rank by a valuation left inverse, checks real
anchor windows at realized multiplicity, and supplies explicit fresh-symbol
infinite extensions for the finite/infinite scope seam.

## L613 author reproduction

The frozen author driver and byte comparison are:

```sh
L613_NODE=.fractal/main.collatz.g1.verify_supply_package
L613_FROZEN="$L613_NODE/tmp/frozen_837cce4d_l613"
L613_EVID="$L613_FROZEN/math/g1_tower/L613_pair_uniform_census_rate/evidence"
"$L613_NODE/tmp/venv_l613_48_4/bin/python" "$L613_EVID/main.py" \
  --root "$L613_FROZEN" \
  --output "$L613_NODE/tmp/author_l613_results.json"
cmp "$L613_NODE/tmp/author_l613_results.json" "$L613_EVID/results.json"
```

The run prints fourteen `PASS` rows and byte-matches `results.json`. That
reproduces the separate card-note finding: the pinned evidence index advertises
“thirteen checks,” while both source enumeration and fresh output give
fourteen.
