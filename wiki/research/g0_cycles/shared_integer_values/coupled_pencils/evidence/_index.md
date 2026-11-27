---
name: research/g0_cycles/shared_integer_values/coupled_pencils/evidence
desc: >-
  Fresh exact carry, prime-power, finite-field and coefficient-content checks, with separate compact witnesses and finite searches.
tags: []
sources: []
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T23:07:57Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/evidence

[[research/g0_cycles/shared_integer_values/coupled_pencils/_index|..]]

[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/main.py|main.py]]: ...

[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/produce.py|produce.py]]: ...

***

This is author evidence for
[[research/g0_cycles/shared_integer_values/coupled_pencils/_index|the coupled-pencil argument]]
and L2519-L2529. From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/coupled_pencils/evidence/main.py
```

The default check reconstructs every decisive witness and all retained
finite grids. `--quick` omits the two 12625-source grids, the separate
36-state and 49-state pencil coefficient checks, the Green-profile
rational-interval replay, and the compiled critical-cell carries. It retains
the fixed carry and elimination algebra, the prime-power and common-root witnesses, the coefficient-split
tests, adjacent-firing coefficient checks, cell calibration, the bounded
prime-offset cycle screen, and all nine physical controls.
Explicit checks remain active with optimized Python; a failed check exits
nonzero. The checker reports a reduced scope when that option is used.
No independent verification or whole-target conclusion is asserted.

`--critical-only` runs just the critical-cell carry replay and its six
small Python comparisons; its output explicitly names that reduced scope.
It requires a C++17 compiler available as `c++`, compiles the retained
`util/legal_sweep.cpp` under ignored `output/`, and removes the temporary
binary afterward. Allow about two minutes for this leg. It and `--quick`
are mutually exclusive. The default includes the critical leg as well as
all other listed checks. A missing compiler, exhausted cap, timeout,
overflow, or failed exact row produces a nonzero result.

## Inputs and arithmetic

`assets/inputs.json` holds exact lane periods, mark positions, prime-power
roots, the 17-state counterexample and the fixed elimination certificates.
The checker recomputes the polynomial identities, complete resultant
factorizations, recursive Lucas primality certificates and multiplicative
orders. Comparison with retained constants is an equality test of fresh
arithmetic, not a saved success report. The algebraic definitions of C and
both E_v, the eight carry triples and the promotion ladders are constructed
in `util/third_state_algebra.py` and `util/uniform_shadows.py`.

Python integers, fractions and python-flint polynomials supply exact
arithmetic. Imports resolve relative to the evidence tree and reuse the
existing `residual_shadows/`, `paired_anchors/` and `balanced_returns/`
arithmetic. There is no workspace-specific path, private input, network
request or held-paper dependency. Disposable reports go only under the
ignored `output/` directory.

The complete words at five-power levels t=1,2,3, the 83895-state 941
witness and the 867-state same-root 71 witness are reconstructed, legally
stabilized and evaluated at every stated modular root. The 941-square
witness of length 78945195 is checked using the exact compact defining
formulas and the uniform carry theorem; its whole word is not materialized.
Neither these modular checks nor the eight compact five-power tests
compute a huge complete C_2. They prove the stated full-power divisibility.

Both possible closing-mark values are covered in the fixed elimination.
Five full-word checks also replay the third-state formula and polynomial
identity, at periods five, seventeen and sixty-five. All eight local
Boolean traces are checked, so no untested mark interaction is omitted.
Each displayed exceptional prime has a recursive Lucas certificate
(trial division at the small leaves), and the needed orders are checked
with complete factorizations. Uniformity comes from the mathematical
elimination argument, not extrapolation from those five words.

## Full coefficient and finite source checks

`util/pencil_coefficients.py` evaluates the two-state determinant at
n+1 integers, where n is its anchor degree, reconstructs its polynomial
by exact rational Newton interpolation, checks that every coefficient is
integral, and checks two more values outside the grid. It takes the gcd
of those coefficients. A gcd of the evaluated values would be a different
and potentially false computation of content.

The finite source domain is every primitive cyclic composition with
3<=K<=13, total E equal to ceil(K*log2(3)) or one greater, and all phases
at least three. E is selected by integer powers; rotation representatives
are canonical, and there are 12625 sources. All have Jhat_2<D in this
finite domain; five strictly refine C_2. The separate 36-state neutral-zero
and 49-state rotation witnesses give pencil cores 833521 and 25.

The second pass constructs the short-prefix detector, bounded balanced
form and exact odd-spacing test. Its Green-profile selection is floating
point only. Every one of the 616 selected exclusions is then independently
verified with 64-bit dyadic root brackets, integer power comparisons and
rational intervals. Thus only the interval pass warrants those exclusions.
Nine physical controls survive both the appropriate interval tests and
the coefficient consumer. Signed controls use their physical forcing;
the positive-dissipation stabilization assertion is not applied to them.

`util/content_split.py` reconstructs 218 complete two-state coefficient
polynomials and their scaled cyclotomic factors: the 215 domain sources
with K<=9, the 17-state witness, and two boundary words. It checks every
prime power of D, including partial saturation and ramification. Four
three-state tests reconstruct all mixed coefficients by interpolation in
two variables. Out-of-grid evaluations check each reconstruction; the
content is always taken from coefficients. These checks run in default and quick modes.

## Adjacent firing, calibration, and critical cells

`util/adjacent_firing.py` checks L2529 on all 215 small sources through
K=9, comparing the difference pencil with the two observed-state pencil.
Each selected firing is legal after a power-of-two multiple of the
original entry. Full coefficients and the explicit leading and subleading
formulas are reconstructed. Two constant-forcing algebraic witnesses
give cores (25,5) and (5,25), testing both ramification directions; those
two witnesses are not claimed to be legal firings. Nine actual signed,
changed-multiplier and changed-forcing cycles retain their full divisor.

The same checker reconstructs the source K=47468,E=75235 with marks
{1,5,6,11}. It computes its exact true divisor one and the full modular
gcds of the two observations with both anchors. The long source and its
all-phase height bound are defined in
[[research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells|the critical-cell construction]].
No stored high-degree resultant or success log is consumed.

`util/critical_carries.py` plants those marks by exact residue subset
selection, verifies the positive primitive literal word and stable entry,
and computes two complete legal carry states with the compiled sweep.
Wide arithmetic updates are overflow-guarded. Python replays every final
integer odometer row, including closure and terminal stability, then
checks finite-field polynomial gcds, which include all extension roots.
The compiled order is compared with the existing exact Python order on
six small stabilizations. The all-phase lower bound uses exact integers.

`util/cell_calibration.py` verifies first descent for every odd start
3<=n<1200000, the exact base-family and long-cell comparisons, every row
of the specified descending literal return, and the six-word counting
counterexample. `util/prime_cycle_screen.py` reruns the explicitly bounded
prime-offset discovery, checks all 103 physical cycles and their reduced
denominators, and evaluates the exact alias screens. Its caps delimit a
finite search and are not a claim that all cycles were found. These two
checks and the adjacent-firing check run in both default and quick modes.

## Optional discovery replay

These commands reproduce the tested mechanisms and write only disposable
reports. They are not necessary to verify the retained fixed witnesses.

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/coupled_pencils/evidence/produce.py --mode cofactor
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/coupled_pencils/evidence/produce.py --mode distinct_roots
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/coupled_pencils/evidence/produce.py --mode shared_root
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/coupled_pencils/evidence/produce.py --mode third_probe
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/coupled_pencils/evidence/produce.py --mode global
```

The cofactor mode computes 46 full residual-resultant pairs: all two-mark
choices at periods five and seven, and five specified choices at each of
eleven, thirteen and seventeen. Allow several minutes. Its passing proposed
period/correction divisor is refuted by the retained 941 input; the search
does not establish that proposal. The other modes reconstruct the targeted
941 lift, the same-root 71 search, the failed constant next-carry boundary,
and the deterministic 17-state search, respectively. Their bounded search
counts have no asymptotic interpretation. The default checker validates
the resulting witnesses directly and does not require rediscovery.
