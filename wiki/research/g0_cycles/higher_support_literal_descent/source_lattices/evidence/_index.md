---
name: research/g0_cycles/higher_support_literal_descent/source_lattices/evidence
desc: "Exact source-lattice arithmetic, literal folds, complete-lap repairs, positive rounding and native scope controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:05:24Z
---

# research/g0_cycles/higher_support_literal_descent/source_lattices/evidence

[[research/g0_cycles/higher_support_literal_descent/source_lattices/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/main.py|main.py]]: ...

[[research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/produce.py|produce.py]]: ...

***

The executable evidence recomputes the finite statements in the
[[research/g0_cycles/higher_support_literal_descent/source_lattices/_index|source-lattice argument]].
It supplies finite checks of
[[theory/g0_cycles/L2551_balanced_word_conductor/_index|the balanced-word conductor formula]],
whose universal proof is separate. Everything here is author evidence.

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/main.py
```

The optional `--only arithmetic`, `--only construct` and `--only lifts`
select the three groups. The complete run uses integer, Fraction and SymPy rational
arithmetic, writes no files, and uses optimization-safe Checker guards.

`assets/arithmetic.json` pins exact source words, folded coefficients,
quotients in the stated number field, the illegal formal beta move, and
the same-count unit congruence. The driver regenerates all of them. It
also checks 102200 mechanical-word cases: 1<=K<=200, K<=A<=3K,
m in {3,5}, every phase for K<=25 and phase zero otherwise. Rotation
invariance and the prose proof handle the untested phases and counts.

`assets/constructions.json` declares twelve source/mode cells, their
exact witnesses and expected finite counts. The driver enumerates every
positive target necklace at the specified counts, filters by actual
conductor and original primitive rank, and solves the exact image
lattice over canonical carries c_j=(j-p_j) modulo the reduced length.
The eight-phase full cell tests all eight target rootings and all 8!
permutations, 322560 pairs, with eight accepted certificates. The
source-height label restriction tests sixteen pairs and accepts none.
The fifteen-phase fold stops at its first accepted certificate after
seven label pairs; it does not claim complete label coverage. Its
target-necklace census is complete. All native control cells retain
their full declared label coverage, including eighteen accepted pairs
for the 5x+1 cycle through 13. Negative controls use absolute maxima.

Each certificate is reconstructed from its source and target words.
The driver checks every window, actual weighted source identity,
crossing correction, affine incident equation, joint denominator,
literal edge and closed affine state. Odd numerators and denominators
at every edge certify the exact 2-adic valuations. The target conductor
must divide the source conductor; rank is measured against the original
primitive source. No rational calibration is treated as an ordinary
positive unit-forcing example. Finite nonemptiness or finite failure
does not settle the universal selector.

`assets/lifts.json` contains eleven explicit source/target certificates:
eight actual-affine constructions, one coefficient-local label exchange,
one eight-phase span-thirteen construction and one nonlocal rounding
example. `util/lifts.py` rechecks the windows and crossing sums, builds
a positive finite-lap split, verifies dyadic affine coefficients and
replays every incident equation and the full seam. The coefficient-local
inputs are also replayed by the original checker. The inputs came from
exact finite integer-constraint searches or the proved rounding construction;
no saved solver success substitutes for their replay.

`util/lift_checks.py` also checks the twelve immutable modal residues,
rounds all35 reduced (5,8) words with both monotone label orders, verifies
the multiplier-five nonlocal rounding example, and computes the exact
eight-phase lower bound for every independent-box center. The scope
controls include polynomial conductor growth, a rational target outside
the ordinary slope interval, shared cyclotomic primes, rational and
offset-101 rank increases, and native five17's inadmissible smaller
rational target. The universal proofs are
[[theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_index|the direct crossing rank criterion]]
and [[theory/g0_cycles/L2553_positive_lap_rounding/_index|the sufficient positive rounding theorem]].
The lifts group takes a few seconds and writes no files.

The optional `produce.py` takes one named source from `util/common.py`,
uses Z3 exact integer/rational constraints, and writes proposed witnesses
only to ignored `output/proposed_lifts.json`. For example, from the root:

```sh
uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_lattices/evidence/produce.py eight --span 18 --correction-bound 12 --local-mode actual
```

Both height orders are tried with a default timeout of20 seconds each.
`--fold` uses the reduced matrix; `--local-mode coefficient` uses the
stronger individual denominator criterion. A timeout is reported as
unknown, never as an empty image. Discovery does not establish a universal
supplier; accepted inputs must be retained and checked by `main.py`.
