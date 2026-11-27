---
name: theory/g1_tower/L3359_formal_h1_source_price
desc: "Tending formal H1 with the complete real envelope forces real descent and subexponential full positive source price."
tags: []
sources: []
id: L3359
statement: |
  For a formal a=3 parity word with both step types recurrent, let
  R update by 3R/2 or (R+eta)/2, eta in {1,-1}, and impose R_t>=2^d_t.
  If depths tend to infinity at present-dominated times for 3d_t-2t,
  then R_t tends to infinity. More precisely R_t<=B, B>=2, gives a
  future present-dominated time within 3 log2(B)/c and depth at most
  2 log2(B)/c, c=5-3 log2(3). For eta=1 and fixed Y=R_0>=1,
  the complete source f_m=2^J_(m-1)(2^e_m-1), including f_0,
  with even gaps e_m, J_m=sum_(i<=m)e_i and J_-1=0,
  satisfies log(Y+sum_(i<=m) f_i(2/3)^i)=o(m).
  These are formal-envelope conclusions and do not supply bank mismatch.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3359_formal_h1_source_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3359_formal_h1_source_price/_proof|_proof]]: Tending formal H1 with the complete real envelope forces real descent and subexponential full positive source price.

[[theory/g1_tower/L3359_formal_h1_source_price/evidence/_index|evidence/]]: Exact affine shadows, source increments and bounded-state constants.

***

Author-recorded, tier 0. The written argument and executable author checks have not received independent review. No whole-pillar proof is asserted.

The [proof](_proof.md) gives the stated scope and its limitations. The [evidence](evidence/_index.md) recomputes the declared finite checks.

## Roadmap

[[theory/g1_tower/L3361_sparse_source_value_countermodels/_index|The sparse countermodels show why bounded price and nonrationality do not imply dyadic bank mismatch]].

[[theory/g1_tower/L3362_formal_word_continuations/_index|The continuation theorem fixes the quantifier boundary for the full word class]].
