---
name: theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound
desc: "An unchanged-source primitive price gives an explicit finite stopping bound with a paid cycle case."
tags: []
sources: []
id: L9030
statement: |
  Let x_j be the positive shortcut-three orbit of m, lambda_j its
  coefficient, sigma(m) its first coefficient below1, and N_j the
  primitive-factor count of its live prefix. Suppose q>3/2, C>=1,
  and q^N_j<=C(x_j+1) for every j<sigma(m), at this one original.
  Put K=8/(1-2^(-1/40)), B_m=m exp((K/3)m^(-1/40)),
  r=log(3/2)/log(q/(3/2)) and H_m=B_m[C(B_m+1)]^r.
  Then sigma(m) is finite and at most
  floor(H_m)+1+8H_m log(H_m/m).
  If q=8/5 and the same C works for every positive m, then for some
  finite B_C, sigma(m)<=B_C m^8 log(m+1) for every m, and
  sup_(integer X>=2) X^(-1) sum_(1<=m<X) sigma(m)^(1/169)<infinity.
  No arithmetic supplier for the assumed price is asserted.
status: proved
tier: 0
depends_on: [L6000, L9003, L9017]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:03:05Z
---

# theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_proof|_proof]]: Author proof of L9030 with its precise domain and controls.

[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/evidence/_index|evidence/]]: Exact finite tests supporting L9030, with the infinite scope left to its proof.

***

This result is author-recorded. It establishes only its stated
conditional conclusion or countermodel, with no independent verification
and no proof of L529. Read [the full argument](_proof.md).

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite distinct-segment carry bound]]; [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the primitive coefficient bound]]; [[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017 supplies the factorization count]].

## Verification

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/evidence/main.py`.
The [evidence scope](evidence/_index.md) distinguishes the finite tests
from the all-horizon argument.

## Roadmap

The stated proposition has an author proof. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|arithmetic continuation analysis retains the unresolved source price and ordinary tail]].
