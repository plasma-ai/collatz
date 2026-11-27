---
name: theory/g1_tower/L3534_unrestricted_width_growth
desc: "At every fixed positive odd bank, nondegenerate signed and positive packets have superlinear quality in their width despite a linear ternary envelope."
tags: []
sources: []
id: L3534
statement: |
  Fix a positive odd integer M. For every integer w>=4, with
  k=floor(log2 w)+2, there are coefficients c_i in {-1,1},
  exponents 0<=a_i<2^(k-1)<=2w and clocks
  0=b_1<b_2<...<b_w such that
  R=M+sum_(i=1)^w c_i*3^a_i*2^b_i is nonzero,
  V=v2(R)>=wk, and every nonempty subsum of these w+1
  coordinates is nonzero. Put E=max a_i and P=product |c_i|.
  Thus P=1 and V-lambda*log2(P)-kappa*E>=wk-2*kappa*w
  for every lambda>0,kappa>0. A positive version has
  c_i in {1,5}, P<=5^w, and quality at least
  wk-lambda*w*log2(5)-2*kappa*w. In either version, for
  each fixed 0<epsilon<1 and H the largest absolute coordinate,
  (V-log2(M)-log2(P)-epsilon*log2(H))/w tends to infinity
  along these constructions as w tends to infinity.
  No monotonicity of the ternary exponents, actual orbit
  compatibility, or fixed-width supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:15:00Z
updated: 2026-10-26T22:23:00Z
---

# theory/g1_tower/L3534_unrestricted_width_growth

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3534_unrestricted_width_growth/_proof|_proof]]: A residue-cover construction with exact prefix valuations and a fully charged height bound for unrestricted packet growth.

[[theory/g1_tower/L3534_unrestricted_width_growth/evidence/_index|evidence/]]: Deterministic exact construction and nondegeneracy certificates for signed and positive packets at fixed banks.

***

The explicit construction rules out every linear width bound on the
unrestricted packet class at one fixed positive integer bank. It
complements the fixed-width finiteness theorem
[[theory/g1_tower/L3532_envelope_signed_packets/_index|L3532]];
the width here grows, so the two statements are consistent.

The [elementary proof](_proof.md) uses the odd residue group modulo
a power of two and exact prefix valuations. It needs no external
Diophantine theorem. The
[[research/spine_potential/g1_tower_kill_l527/resonance_transport/ordered_packets/_index|ordered-packet research]]
uses this obstruction to identify why a width estimate must retain
more structure. This theorem neither refutes the actual-chain estimate
there nor settles [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

## Standing and verification

Author-recorded proof, tier 0. No independent examination is claimed.
The deterministic [evidence](evidence/_index.md) checks both constructions
for M in {1,7,12345} and w in {4,8,16,32,64,128}, including exact
prefix certificates for all subsums and exhaustive subset checks when
w<=8. The proof, not a finite extrapolation, establishes the all-width
statement.

## Roadmap

The unrestricted-width obstruction is proved. A pointwise linear loss
on the smaller class of compatible actual reset chains remains open.
