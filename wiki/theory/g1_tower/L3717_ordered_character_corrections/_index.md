---
name: theory/g1_tower/L3717_ordered_character_corrections
desc: Complete positive-real corrections in the ordered time and rational-character cone, with normalized finite approximants and convergent weighted moment certificates.
tags: []
sources: []
id: L3717
statement: |
  On the Haar character group of Z times Q_{>0}, let G and q be finite
  polynomials in nonnegative time powers, with q having constant monomial
  one and all other support in C={(t,r):t>0 or (t=0 and r>1)}. Put
  g=qG, w=|q|^2+|g|^2=e+P+conjugate(P), with supp(P) in C.
  Then H=e/(e+P) is time analytic, has |H|<=2, constant monomial one,
  and logarithmic means integral log|H|^2=integral log|H_0|^2=0.
  Its complete energy is E(qH)=e(1-I), I=integral |P|^2/|e+P|^2.
  Explicit finite polynomials H_k with constant monomial one and other
  support in C converge uniformly to H; qH_k have parameter-Hardy
  normalization integral log|(qH_k)_0|>=0. If nu_j=||P(e+P)^j||_2^2,
  M_k=(nu_{i+j+1}) and b_k=(nu_i), for 0<=i,j<k, then
  D_k=b_k^T M_k^{-1} b_k increases to I and E(qH)<=e(1-D_k),
  with the supremum over polynomial subspaces used if M_k is singular.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:06:00Z
updated: 2026-10-27T20:08:25Z
---

# theory/g1_tower/L3717_ordered_character_corrections

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3717_ordered_character_corrections/_proof|_proof]]: Ordered-cone Jensen normalization, exact full-pair descent and positive-real energy, and finite weighted moment certificates.

[[theory/g1_tower/L3717_ordered_character_corrections/arithmetic_consumer|arithmetic_consumer]]: Separated integer Hankel minors and fixed-source periodic-window divisibility give an explicit growing complete-energy threshold, including the switching parity bit.

[[theory/g1_tower/L3717_ordered_character_corrections/evidence/_index|evidence/]]: Exact complete Gram, recursive, resolvent and polynomial-approximation witnesses, ordinary-source reset identities and periodic and word-scope controls.

[[theory/g1_tower/L3717_ordered_character_corrections/source_resets|source_resets]]: Exact ordinary-source reset polynomials, signed correlations, and a logarithmic limit on the saving of zero-time corrections alone.

[[theory/g1_tower/L3717_ordered_character_corrections/switching_ladder|switching_ladder]]: Switch recurrence gives a distinct-prefix consumer with cutoff H+(3A+2)2^r+1, and its ladder differs from the original exponent ladder by at most one level.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
normalization, complete energy identity, finite approximants and moment
certificate. It also gives an exact polynomial descent step. No cofinal
source estimate or independent verification is recorded.

The [source reset identities](source_resets.md) supply the full signed
polynomials for ordinary shortcut orbits and quantify the limitation of
corrections depending on character parameters alone. The [exact
evidence](evidence/_index.md) checks the finite constructions, including
the complete following return after a depth-sixteen run and signed and
quinary periodic controls.

The [arithmetic consumer](arithmetic_consumer.md) proves an explicit
growing energy threshold from separated integer Hankel minors and the
periodic-window divisibility of one ordinary source. It includes the
extra parity state needed for the switching mark; it supplies no upper
estimate for the source-conditioned correction.

**How to verify.** Read both mathematical pages and run the evidence entry
point. Its checks concern finite polynomials; the analytic limiting argument
is the written proof, not an extrapolation from the experiments.

## Roadmap

The construction and certificate are proved at author standing. Compared
with the [[theory/g1_tower/L3714_positive_real_graph_corrections/_index|time-positive construction]],
the cone also permits zero-time character corrections with a valid
logarithmic normalization. The
[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_index|logarithmic moment majorants]]
give a second upper certificate from the same complete pairs.
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|ordinary-source H1 sketch]]
still needs a cofinal bound on the paid deficit, with both source cut and
correction level growing. Fixed-prefix convergence supplies no such bound.
