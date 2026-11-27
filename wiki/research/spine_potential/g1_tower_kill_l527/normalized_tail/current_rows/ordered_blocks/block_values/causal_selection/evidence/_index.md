---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/evidence
desc: "Deterministic exact checks of causal primitive pins, all-depth pd loss, unit-value failure, formal H1 width and separate contact thresholds."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/evidence/main.py
```

The default runs the complete domain below; there is no reduced quick mode.
Expected runtime is seconds to a few minutes in the repository environment.
Dependencies are the standard library, the repository's Checker and parser,
and python-flint, already declared by the repository. Integers, Fraction,
FLINT rationals and exact rational matrices decide every obligation. Floating
logarithms and decimal summaries are display values only.

Every failed mathematical check gives a nonzero exit under Python -O.
Inputs are the explicit seeds and generators in the retained helpers;
no search log, private path, cached result or external service is consumed.
Disposable products go only to ignored evidence/output.

- calibration.py recomputes the signed-three seed 17 price correction;
  the four exact saturation triples at seeds 2^k-1 with k=24,28,40,64;
  19 positive-degree coefficient identities for the P9 scalar equation;
  its nonzero first-order mismatch; and 15 coefficients for each of eight
  component equations.
- saturation.py replays the entire actual prefixes at k=6,4102,8198
  and independently certifies E=max(3k,k+14). The all-order bound is
  tested where k>=8. It verifies root lifts, primitive rounding, full
  polynomial clearing, causal minima and the cost of excluding the old ray.
- contact.py tests g=2,4,8,16,32,64,128 for positive-three,
  signed-three and positive-five. It independently reconstructs the
  complete projector and metric, compares the formulas, and verifies the
  integer image index and exact lower-bound argument for cost four.
- primitive.py checks fourteen causal windows for each of positive-three
  seeds 27,183,36633,2^64-1, signed-three seed 17 and positive-five seed 7:
  84 windows in all. Each has one fixed root lift, a complete prefix
  residue, an exact image, clearing, gcd and the stated primitive error.
- plateau.py recomputes the finite seed 1764009 and its k=4108
  fixed-depth family member, exact dual norm and full minima. At the base
  witness a separate Fraction implementation checks every triple.
  deep_plateau.py tests D=3,4,5,6,10,20,50,100 with k=2D+8,
  reconstructing actual full words and complete minima.
- pd_closure.py checks D=3,4,5,10,20,100 by exact three-adic
  exponent lifting. It regenerates T,O,v,G and the symbolic seed
  (2^T*(2^G+1)-v)/3^O-1. It never expands 2^G. Modular integrality,
  positivity, all initial parity letters and the exact subsequent halving
  tail prove the claimed pd scope without a conjecture about convergence.
  A small residue representative is explicitly not identified with this seed.
- unit_checks.py independently minimizes all triples at the unit-value
  counterexample seed 1179740239, pins the exact images and costs, and
  verifies prefix residues, full clearing, gcd, width and paid ratios.
  It also checks four fixed-root transport sequences (seeds 27,183,
  1764009,1179740239) and three source-priced error thresholds each.
- balanced_word.py checks 4096 exact full-word source updates and
  envelopes, exact width on windows 64,256,1024,4096, and the convex-hull
  reduction against all pairs on windows 8,16,32. It checks the explicit
  bank disagreement at the second anchor and 256 positive-five control
  updates at the admissible chart bank.
- selector_examples.py recomputes the first-witness failure at seed 183.
  The complete-word cycle guards fail if an orbit exhausts its bound;
  they never certify present domination from a truncated future.
- rank_scope.py reconstructs complete odd-index sources and contact
  projectors at (seed,n)=(255,16),(255,24),(27,56). It checks the exact
  rank boundary, without defining a metric past rank loss.

The written proofs establish universal and all-order statements. These
finite exact checks test their algebra and declared instances; they do not
prove an actual-H1 cumulative gain, solve L527 or confer independent
verification. The separate contact family is never identified with the
mixed-window optimizer.
