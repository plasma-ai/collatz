---
name: theory/g1_tower/L599_record_skeleton_package/_proof
desc: |
  Proofs (a)-(g) of the record-skeleton package: the 3/2-per-step
  decrement rate, the first-attainer identity from L577(B)'s closed
  form under the clip, the pd clearance cap from L577(E), the carry
  tax from THEOREM U with L579(vi)'s telescope, argmax/pd dominance,
  the tie-safe positive-face iff, and the deferral substitution; (h)
  rides by citation on the flat-face lead.
tags: []
sources: []
created: 2026-07-30T05:50:00Z
updated: 2026-07-30T05:50:00Z
---

# theory/g1_tower/L599_record_skeleton_package/_proof

[[theory/g1_tower/L599_record_skeleton_package/_index|..]]

***

Setting and notation as on the statement page; L577's parts (A), (B),
(D), (E) are cited by letter
([[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]), THEOREM U
per [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 0,
author-recorded, fenced to the hop identity).

**(a)** `a_t ≤ log2(x_t+1)`; per step `x+1` grows by factor `≤ 3/2` on
both branches (odd: exactly `3/2`; even: `(x+2)/2 ≤ (3/2)(x+1)`), so
`x_t+1 ≤ (3/2)^t·(x_0+1)`; substitute into `B_t = 3a_t − 2t`. ∎

**(b)** `M` is attained (kernel `d3_isGreatest` via L577's suffix bound
plus a nonempty integer set bounded above); the first attainer `j` is
pd by (e); an earlier pd anchor `h ∈ (i,j)` would have
`B_{ρ_h} ≥ B_{ρ_j} = M` (pd at `ρ_h` dominates later anchors) and
`B_{ρ_h} ≤ M` (`h > i`), so `B_{ρ_h} = M`, contradicting first
attainment. The identity: L577(B)'s closed form with the anchor suffix
max equal to the all-times suffix max under the clip (even times give
`2(e_i − j) ≤ 0`; in-run times are dominated by their own anchor via
`B_{r+i} = B_r − 5i`). Disjointness: `e_j = ρ_j + d_j > ρ_j`. ∎

**(c)** L577(E) at the anchor time: `pd(ρ_i) ⟺ 5d_i ≥ Q_i`; and
`d_i = v2(x_{ρ_i}+1) ≤ log2(x_{ρ_i}+1)`. L578(a)–(d) cited, never
restated. ∎

**(d)** divide THEOREM U by `3^{d_i} m_i`, take log2; `ε_i > 0` since
`2^{g_i} − 1 ≥ 1`; the Σε bracket is L579(vi)'s, cited (pre-periodic
segments are pairwise distinct; divergent orbits qualify by L29(i)). ∎

**(e)** every anchor `ρ > ρ_j` has `B_ρ ≤ M = B_{ρ_j}`; L577(A). ∎

**(f)** at `Q_i > 0` the clip is idle, so the reset term attains iff
`B_{ρ_{i+1}} = M`, iff `ρ_{i+1}` attains the future anchor max, iff
`ρ_{i+1}` is pd ((e) forward; pd dominance backward); immediacy gives
"first". ∎

**(g)** substitute `ρ_j − e_i = (e_h − e_i) + g_h` into (b)'s
positive-face identity. ∎

**(h)** rides by citation: statement, proof and evidence live on
[[theory/g1_tower/L599_record_skeleton_package/flat_face_identity/_index|the flat-face lead]]
("The identity" section) and are not restated here.
