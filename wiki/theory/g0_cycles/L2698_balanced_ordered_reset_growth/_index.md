---
name: theory/g0_cycles/L2698_balanced_ordered_reset_growth
desc: "A single rational reference gives an exact integral ordered-reset recurrence, but bounded total slope permits linear reset growth."
tags: []
sources: []
id: L2698
statement: |
  For a positive exponent word W let lambda(W)=3^|W|/2^sum(W)
  and beta(W)=rho(W)/2^sum(W), where rho(empty)=0 and
  rho(Wv)=3rho(W)+2^sum(W). For any integer r and positive integer q, put k=r/q. Then
  R_k(W)=q*rho(W)-r*(3^|W|-2^sum(W)) is integral and
  R_k(VW)=3^|W|R_k(V)+2^sum(V)R_k(W).
  Let B=(1,1,1,1,1,1,1,1,2,2,1,1,3,5), C=(1,3),
  F=B^4 C and E=B^5 C. Starting with the empty word, append
  E when the current slope is at most one and F otherwise.
  Write f=lambda(F), e=lambda(E), beta_min=min(beta(F),beta(E))
  and beta_max=max(beta(F),beta(E)). Then 0<f<1<e,
  f<=lambda(W_n)<=e and
  n*beta_min*f/e<=beta(W_n)<=n*beta_max*e/f for every n>=1.
  In particular R_k(W_n)/(q*2^sum(W_n)) grows linearly to
  positive infinity for every fixed k, despite bounded total slope.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2698_balanced_ordered_reset_growth

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2698_balanced_ordered_reset_growth/_proof|_proof]]: Exact composition of single-reference resets and the balanced two-macro linear-growth argument.

***

The [elementary proof](_proof.md) replaces products of center denominators
with one reset coordinate. It also refutes a uniform constant reset bound
from bounded slope alone. **Standing:** author-recorded, tier 0.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
checks the identities, eight closed full-U source examples, and three
ordinary local lifts that do not close. The infinite conclusion follows
from the written inequalities, not those finite tests.

## Roadmap

The stated affine result is closed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts|ordered-cut argument]]
uses local differences to seek a source-dependent bound; it still lacks
a certificate for every admitted ordinary source.
