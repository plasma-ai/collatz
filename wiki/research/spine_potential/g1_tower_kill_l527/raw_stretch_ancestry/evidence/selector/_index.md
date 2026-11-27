---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector
title: Exact integral-head and formal-staircase evidence
desc: Reconstructed source identities, integral kernels, formal H1 counterwords and multiplier controls; finite prices are not cofinal estimates.
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:07:10Z
---

# Exact integral-head and formal-staircase evidence

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/selector/main.py
```

The default runs every check below; there is no reduced quick mode.
Dependencies are the repository Python environment, `python-flint`, and
the shared `Checker`. Arithmetic is integer, rational, or over the finite
field of three elements; displayed decimal ratios are descriptive only.
Runtime is a few minutes on one core, with the largest expanded matrix
932 by 1056. Four GiB is sufficient for these domains. Disposable output
is written to the parent evidence folder's ignored `output/selector.json`.
No success log or machine-local artifact is an input.

The helpers in the parent `util/` implement these scopes:

- `selector_core.py` checks complete source unrolling and integral
  coefficients through 80 odd counts for native starts $2,7,26,795$
  and multiplier-five starts $3,7,21$. Exact filtered identities use
  $(n,m)=(24,16)$ and retain all product boundary terms. The seed-seven
  source-convention and rounding-center counterexamples are explicit.
- `selector_examples.py` reconstructs the four long-basis examples,
  three perturbed-block repairs, all seven closed-sum profile stage ends,
  and pd inequalities at indices $0,\ldots,999,2^{16},2^{32},2^{64}$
  for both block choices. It tests staircase differencing and finite
  recurrence updates at degrees $256,1024,4096$ on the automatic,
  slowly increasing and jittered unit tapes, and reconstructs the
  degree-128 positive source-bound polynomial and its factorization.
- `selector_forms.py` checks leading Hankel ranks through order 200
  on those three tapes, the augmented rows at every normal order, and
  exact degree-defect-one scalar kernels at $n=48,64,96,128$.
  Its complete formal matrices reconstruct all five literal rows in the
  graded-kernel table, the empty $n=64,L=4$ kernel, and the exact
  same-support rational-value control at $n=48,L=4$.
- `selector_weighted.py` retains every letter of the even-half word
  and both monomial endpoints. It checks the empty $L=8$ and repaired
  $L=32$ kernels at $n=32,m=25$, including every binary column weight.
- `selector_limits.py` checks the increasing-ternary-content example
  through 300 blocks and its primitive polynomial Hankel rank. It
  reconstructs the determinant $-2$ minor and the nonmonomial binary
  control staircase, re-evaluates the reconstructed degree-64 polynomial
  at multipliers three and five, and tests exact cycle roots. The entry
  point also replays the existing native seed-seven control.

Integer HNF retains every row gcd and torsion factor; the transformations
and every formal and specialized equation are checked. Weighted LLL
discovers finite representatives. Reported least observed norms are upper
bounds among those representatives, not global minima. The driver checks
the stated upper bounds and exact ranks, with explicit failures active
under `python -O`.

The proofs of
[[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|cofinal head existence]],
[[theory/g1_tower/L10452_formal_h1_oscillating_profile/_index|the oscillating-profile counterword]],
and [[theory/g1_tower/L10453_polynomial_primitive_h1_reduction/_index|the polynomial primitive counterword]]
are mathematical arguments on their claim pages. These finite tests do
not establish their infinite conclusions, the unpaid coset-height bound,
or the existence of an ordinary integer realizing a formal infinite word.
The consuming accounts are
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|the canonical source and conditional image closure]],
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/image_price_controls|the exact image-price repairs]],
and [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|the live graded lift construction]].
