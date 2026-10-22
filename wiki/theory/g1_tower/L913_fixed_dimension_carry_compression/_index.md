---
name: theory/g1_tower/L913_fixed_dimension_carry_compression
desc: |
  L913: grouping the early gap-one carries and retaining a fixed number
  of final monomials gives a fixed-dimensional primitive equation with
  an explicit prime-to-6 content bound. Conditional on Evertse, this
  excludes repeated canonical landings on deep all-pd gap-one tails
  and uniformly geometric depth growth. Slow growth and general pd
  windows remain outside the conclusion.
tags: []
sources: []
id: L913
statement: |
  FIXED-DIMENSIONAL CARRY COMPRESSION. Use the positive shortcut map T,
  canonical odd-run anchors r_i, depths d_i=v2(T^(r_i)(n)+1), odd banks
  m_i=(T^(r_i)(n)+1)/2^d_i, and whole-future pd as in L577. On k gap-one
  hops, 2^(d_(i+1)+1)m_(i+1)=3^d_i m_i+1. Suppose d_i>=2 for 0<=i<k.
  Put D_k=sum_(i<k)d_i, A_i=sum_(1<=j<=i)(d_j+1), A_0=0, and
  t_i=2^A_i 3^(D_k-sum_(j<=i)d_j). For 1<=h<k let
  S_(k,h)=sum_(k-h<=i<k)d_i and G_(k,h)=sum_(i<k-h)t_i.
  (a) The h+3 integer coordinates
  (2^A_k m_k, -3^D_k m_0, -G_(k,h), -t_(k-h), ..., -t_(k-1))
  have sum zero, gcd 1 and no nonempty proper vanishing subsum. If
  H_k is their maximum absolute value and q_6(z)=|z|/(2^v2(z)3^v3(z)),
  then G_(k,h)=3^S_(k,h) B_(k,h), gcd(B_(k,h),6)=1, and
  3^(D_k-d_0-S_(k,h)) <= B_(k,h) < 9*3^(D_k-d_0-S_(k,h)); hence
  product q_6(z) < 9 m_0 m_k 3^(D_k-d_0-S_(k,h)) and H_k>=m_0 3^D_k.
  (b) Conditional on Evertse (1984), Corollary 1, on any one infinite
  positive gap-one anchor tail with d_i>=2, for each fixed integer h>=1
  and fixed 0<eta<1 there are only finitely many k>h with
  m_k<=3^(S_(k,h)-eta D_k). The source parameters are n=h+2,
  S_0={2,3}, c=9m_0 and d=1-eta; the conclusion is ineffective.
  (c) On such a tail, with alpha=log2(3), for each fixed h>=1,
  limsup_(k->infinity) (d_k+k+alpha S_(k,h))/D_k <= alpha-1.
  (d) Only finitely many k>=3 on such a tail can have both source
  anchors r_(k-2),r_(k-1) pd and m_k<=3^d_(k-1). For these k,
  D_k<80d_(k-2), and (b) applies with h=2 and eta=1/80.
  In particular, on an all-pd tail the hops eventually all satisfy
  m_k>3^d_(k-1), without a bound on the time between earlier small
  landings or on intermediate banks.
  (e) No such infinite positive tail has d_(i+1)>=rho d_i eventually
  for any fixed rho>1. One may use any fixed h>=1 with
  rho^(h+1)>log2(3). Clauses (c)-(e) inherit (b)'s external premise.
  These are restricted-face results: H1 does not imply an eventual
  gap-one all-pd tail or uniformly geometric depth growth. They supply
  no whole-H1 demand law or effective height-arrival bound. [map: T]
status: proved
tier: 0
depends_on: [L379, L577, L579]
created: 2026-10-20T23:28:50Z
updated: 2026-10-20T23:28:50Z
---

# theory/g1_tower/L913_fixed_dimension_carry_compression

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L913_fixed_dimension_carry_compression/_proof|_proof]]: A primitive equation with one grouped carry, exact valuations and an
explicit content bound; fixed-dimensional Evertse finiteness, its
terminal-mass consequence, and the canonical-landing and geometric
corollaries with their scope fences.

[[theory/g1_tower/L913_fixed_dimension_carry_compression/evidence/_index|evidence/]]: Exact positive-prefix checks of the compressed equation, its primitive
and nondegenerate form, the grouped carry valuations and prime-to-6
content, with an admissible seed-111 tuple and finite staircase and
escape controls. No numerical verification of the external finiteness
theorem or whole-H1 demand is claimed.

***

The growing number of interior unit carries can be replaced by one integer
coefficient when its entire prime-to-6 part is paid for. The remaining
equation has fixed dimension and an explicit height margin. This gives a
conditional exclusion of repeated canonical landings even when their hop
distances are unbounded, on the deep gap-one face specified in the statement.

**Standing.** Author-recorded, tier 0. Clause (a) is elementary. Clauses
(b)-(e) use
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's Corollary 1,
which gives finiteness for primitive nondegenerate integer equations with
small prime-to-S content]]. Its statement and norm convention were checked
against the printed pages 226-228; its proof is an external premise, not
reconstructed here. No independent examination or effective bound on the
exceptional tuples is asserted. The argument is due to Plasma AI.

**Dependency roles.**
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379 supplies the exact
gap-one hop identity]].
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies the
whole-future pd inequality for the final two source anchors]].
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579(vi) supplies
the bank telescope]], whose error is bounded directly here on the restricted
tail, without its L683-dependent stronger corollary.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter places this
restricted arithmetic exclusion beside the open tower-horn target]].

The proof is in [_proof.md](_proof.md). From the repository root,
`uv run --no-sync python wiki/theory/g1_tower/L913_fixed_dimension_carry_compression/evidence/main.py`
checks the finite identities, valuations, content bounds, and scope controls.
It does not test Evertse's infinite finiteness conclusion numerically.

## Roadmap

The stated conditional result is complete at author standing. Its
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|consumer
sketch]] retains the slow-growth free-hop and general-window gaps. In
particular, fixed-dimensional compression does not give the required demand
on the escape schedule. No claim is made to close L527 or to supply a
whole-word Psi bound before height arrival.
[[theory/g1_tower/L914_windowed_chain_finiteness/_index|L914 merges the
early history into the source bank instead and recovers clause (d) on every
divergent orbit]], without the gap-one tail, the depth floor or the fixed
initial bank.
