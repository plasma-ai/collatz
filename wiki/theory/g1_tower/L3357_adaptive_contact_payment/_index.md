---
name: theory/g1_tower/L3357_adaptive_contact_payment
desc: "Adaptive contact has separate exact real and 2-primary costs; guarded full-prefix transport preserves the paid positive-source margin."
tags: []
sources: []
id: L3357
statement: |
  Let a be an odd prime. For the rectangular contact coefficient module
  K over Z_(2) at fixed degree and support, suppose its complete odd
  integer image Lambda has rank two. Let Q be its weighted least-lift
  squared norm and mu its least norm with a|u and a not dividing v.
  Let F be the real zero-image fibre,
  L its minimum-norm section and h one additional contact row. Put
  b(w)=h(Lw) and delta=||h|F||_*^2. If delta>0, the new least-lift
  norm is Q_new(w)=Q(w)+b(w)^2/delta. If delta=0, the image is
  restricted by b(w)=0. If h(F intersect K)=2^t Z_(2) and beta_i
  are h-values on lifts of an integer basis of Lambda, then
  [Lambda:Lambda_new]=2^max(0,t-min(v2(beta_1),v2(beta_2))).
  For two rank-two contacts with inclusion matrix of Smith factors
  2^s,2^e, s<=e, one has 2^e Lambda_old subset Lambda_new and
  mu_new<=2^e sqrt(lambda_max(Q_old^-1 Q_new)) mu_old.
  For the full source split f=F0+2^j q^r g, j=J_(r-1),
  F0 of degree less than r, let A=a^r, b0=2^(r+j), H=a^r F0(2/a),
  Z=(AY+H)/b0. Transport (p,c) by (P,C)=(p,pF0+2^j q^r c).
  The image transforms as (U,V)->(AU,HU+b0 V), its value multiplies
  by b0, and its complete odd content is unchanged for a guarded
  normalized input. Its normalized coefficient norm multiplies by
  a^r. With the inherited precision, its full positive-source paid
  margin is exactly unchanged; the absolute-price signed margin
  cannot improve. No cofinal adaptive contact supplier is asserted.
status: proved
tier: 0
depends_on: [L3348, L3353]
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3357_adaptive_contact_payment

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3357_adaptive_contact_payment/_proof|_proof]]: Exact Schur and image-index costs, block containment, unchanged full-prefix margin, and the transverse price of extra odd divisibility.

[[theory/g1_tower/L3357_adaptive_contact_payment/evidence/_index|evidence/]]: Exact recomputation of contact borders, block payments, full-prefix content and odd-value filters.

***

Author-recorded, tier 0. No independent verification or whole-pillar proof is asserted.

The [proof](_proof.md) separates real metric cost from complete image index, proves the block and prefix formulas, and bounds the cost of additional odd divisibility.
The [evidence](evidence/_index.md) recomputes both sides of each finite identity.

## Roadmap

[[theory/g1_tower/L3348_primitive_character_quotient/_index|The complete primitive quotient supplies odd reconstruction and the guarded minimum]].
[[theory/g1_tower/L3353_rectangular_odd_filters/_index|Rectangular contact supplies the source precision and degree embeddings]].
[[theory/g1_tower/L3356_short_contact_primitive_witness/_index|The finite shorter-contact witness provides a formal calibration for the block estimates]].

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|The current-row sketch identifies the cofinal arithmetic estimate still needed for L527]].
