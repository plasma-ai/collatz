---
name: theory/g0_cycles/L2512_periodic_lane_factorization
desc: >-
  L2512: Primitive literal periodic lanes admit an exact cyclic factor and a smaller residual denominator problem at arbitrarily high source values.
tags: []
sources: []
id: L2512
statement: >-
  For coprime n,m with n<m<2n and B=2^m>A=3^n, coprime p,q>=2,
  distinct nonzero epsilon-two phases i,j of the length-n upper mechanical
  word, and binary U,V of full periods p,q, form the stable forcing f and
  literal labels e by the construction on this card. The displayed word is
  primitive and minimum-discrepancy normalized. With the polynomials H,R
  defined on the card, P_f=HR, H is monic integral and divides F_0,
  D=H(3)S, g=H(3)*gcd(S,R(3)), and
  C_pm0=C_pm=H(3)*gcd(core Res(F_+,R),core Res(F_-,R)).
  Here S=(B^p-A^p)(B^q-A^q)/(B-A), deg R=n(p+q-1)-1,
  and min y>=n*3^(n-1)/(4(B-A)). This family has arbitrarily large
  minimum source value; on every fixed minimum-height tail, for every
  delta>0 some members satisfy g>D^(1-delta).
status: proved
tier: 0
depends_on: [L2494, L2507]
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2512_periodic_lane_factorization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2512_periodic_lane_factorization/_proof|_proof]]: Full argument location, exact scope and author standing for L2512.

***

The construction, including every polynomial in the statement, is
specified in the [proof](_proof.md). All sources are closed rational
literal unit sources. Ordinary integrality is not asserted.

The defining formulas, with all indices cyclic and r=pq, are

```text
epsilon_k=ceil(m(k+1)/n)-ceil(mk/n), T_k=ceil(mk/n),
f_(nb+i)=1+U_(b mod p), f_(nb+j)=1+V_(b mod q), f=1 elsewhere,
s_k=log_2 f_k, e_k=epsilon_k+s_(k+1)-s_k,
K=npq, E=mpq, Q=2^E, D=Q-3^K,
P_f=sum_k f_k*2^T_k X^(K-1-k), g=gcd(D,P_f(3)),
Y=X^n, G_l=sum_(a=0)^(l-1) B^a Y^(l-1-a),
P_0=sum_(k=0)^(n-1) 2^T_k X^(n-1-k), c_i=2^T_i X^(n-1-i),
U_p=sum_a U_a B^a Y^(p-1-a), V_q=sum_a V_a B^a Y^(q-1-a),
H=((X^K-Q)(X^n-B))/((X^(np)-B^p)(X^(nq)-B^q)),
R=P_0 G_p G_q+c_i U_p G_q+c_j V_q G_p.
```

The mechanical epsilon repeats every n phases. The certificates,
anchors F_0,F_+,F_- and core are those of L2507.

Dependency roles: [[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]]
supplies inverse positivity and the stable closure convention;
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]]
supplies nonzero anchor conventions. The factor and cofactor identities
are proved directly, including their full prime powers.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
