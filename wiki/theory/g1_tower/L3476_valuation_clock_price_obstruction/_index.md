---
name: theory/g1_tower/L3476_valuation_clock_price_obstruction
desc: A Gaussian source preserving both binary valuation clocks and all paid weights violates the sufficient bad-class lower bound at every sufficiently large order.
tags: []
sources: []
id: L3476
statement: |
  Replace the zero-tape source of L3473 by
       h*_k=2^(18k^2+k)/3^(29 binom(k,2)+32k+2), retaining its exact
       valuations at two and three and all weights W_j of L3474.
       Let Lambda*_n be the saturated integer contact kernel at m=4n,
       M*_n=covol_2(diag(W)Lambda*_n)^(1/(n+1)), and N(u)=sum_jW_j|u_j|.
       Then log2(M*_n)=[72+(580/3)log2(3)]n^2+O(n).
       There is an explicit nonzero u in Lambda*_n with u_(2n)=0 and
       log2 N(u)=[144+145log2(3)]n^2+O(n). Consequently for every
       sufficiently large n, N(u)<M*_n 2^(-26n).
       This model has the same parity guard and coordinate projection
       ideals at two and three as the actual zero tape. Thus those data
       alone do not imply the cofinal sufficient bad-class bound (S).
       The model is not an actual Collatz source. The claim does not refute
       (S) for the actual symbol or a direct good-class estimate.
       [map: shortcut T]
status: proved
tier: 0
depends_on: [L3474]
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:31:09Z
---

# theory/g1_tower/L3476_valuation_clock_price_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3476_valuation_clock_price_obstruction/_projection|_projection]]: Strictly convex valuation clocks determine local coordinate ideals, whose support bounds leave simultaneous unit constraints unpaid.

[[theory/g1_tower/L3476_valuation_clock_price_obstruction/_proof|_proof]]: A common Vandermonde divisor gives the exact leading covolume, while an explicit Gaussian polynomial lies far below the proposed bad-class threshold.

[[theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence/_index|evidence/]]: Exact Gaussian countervectors, determinant gcds and projection ideals check the scope of the valuation-only obstruction.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3476_valuation_clock_price_obstruction/_proof|written proof]] establishes the stated all-order result.
The [[theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence/_index|exact executable evidence]] checks the finite
instances and formulas stated there. It is not independent verification.

**Significance.** An explicit all-order countervector identifies the missing arithmetic: ignoring the numerator units loses information required by this proposed lower-bound route.

**Remaining gap.** A proof for the actual numerator units remains open. A direct bound for the good class could avoid the false inference in this model.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3476_valuation_clock_price_obstruction/evidence/main.py`.

## Roadmap

The statement is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/paid_class_geometry|paid-class research argument]] keeps the
conditional consumer, its missing price, and arbitrary-H1 selection separate.
