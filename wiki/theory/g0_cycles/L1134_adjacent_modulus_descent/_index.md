---
name: theory/g0_cycles/L1134_adjacent_modulus_descent
desc: >-
  Refuted with stated logarithm premises: failure of all weighted-pair
  certificates forces adjacent smooth-modulus descent of the positive
  four-sum minimum. An exact rational word has a strict local trap.
tags: []
sources: []
id: L1134
statement: >-
  Let w=(e_0,...,e_(K-1)) be a primitive word of positive integers with
  at least three letters greater than one, A=sum(e_i), and D=2^A-3^K>0.
  Put rho(w)=sum_(j<K) 3^(K-1-j)2^(sum_(i<j)e_i) and x_i=rho(sigma^i w)/D.
  Assume every nonzero x_i-epsilon*2^u*3^v*x_j has
  H(x_i-epsilon*2^u*3^v*x_j)>=1, for all i,j, all integers u,v,
  epsilon in {-1,1}, and H(z)=|z||z|_2|z|_3 with |p|_p=p^(-1).
  For a,b>=0 define F(a,b) as the minimum of
  (x_i+x_j+x_k+x_l)/(2^a*3^b) over all phase multisets whose sum is zero
  modulo 2^a*3^b; an empty minimum is infinity. Rational residues are
  defined since D is prime to 6. Whenever 1<=F(a,b)<infinity, one of
  (a-1,b),(a+1,b),(a,b-1),(a,b+1) with nonnegative coordinates has a
  strictly smaller F value.
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T18:03:07Z
updated: 2026-10-24T20:24:14Z
---

# theory/g0_cycles/L1134_adjacent_modulus_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1134_adjacent_modulus_descent/_refutation|_refutation]]: Exact six-modulus minima give a local trap and its optimal escape barrier. Complete weight checks retain two published logarithm premises.

[[theory/g0_cycles/L1134_adjacent_modulus_descent/evidence/_index|evidence/]]: Reconstruct the two swapped words, complete six-modulus minima, lifted residue transfer, global envelopes, integer controls, and source-qualified all-weight reductions from canonical input.

***

**Refuted, tier 0, with explicit external premises.** Exchange zero-based
letters 155 and 147 of the
[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|retained L1057 word]].
The resulting primitive positive rational cycle has $(K,A,m)=(306,485,110)$.
At $(a,b)=(4,7)$ its minimum is strictly above one and strictly below
each of its four adjacent minima. Thus the proposed scalar descent fails.
The absence of every weighted-pair certificate uses the published
Bugeaud–Laurent and Matveev bounds through the explicit specialization in
L1057; the [refutation](_refutation.md) identifies the consumed fragments
and recomputes all word-dependent data. It does not infer anything from
the universal statement refuted by L1057.

The finite local trap and its exact minimum barrier use only integer and
rational arithmetic. The infinite weight-tail exclusion retains the two
published source premises; their proofs are not reconstructed here. No
independent examination or formal verification is claimed.

**Consequence for the cycle attack.** This principle would turn failure
of the pair certificate into a positive four-sum certificate by strict
descent on a finite set of moduli. The counterword rules out that
particular supplier. It does not refute
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]],
the pair-or-four-sum covering assertion, or a principle restricted to
actual integer cycles. The diagonal exchange $(4,7)\mapsto(3,8)$ gives
a certificate on this same counterword.

## Roadmap

The specified descent principle is refuted. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|lifted residue and height argument]]
retains the complete finite construction and the remaining uniform
exchange obligation. A repair must allow simultaneous changes in the
two exponents, control a temporary increase, or use integrality before
forming the rank. No such uniform supplier is proved. The simultaneous radius-one scalar
and integer-part proposals are also refuted by
[[theory/g0_cycles/L1135_simultaneous_modulus_descent/_index|the exact eight-neighbor counterwords]].
