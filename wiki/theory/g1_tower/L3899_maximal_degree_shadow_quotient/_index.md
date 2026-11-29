---
name: theory/g1_tower/L3899_maximal_degree_shadow_quotient
desc: The maximal-degree contact quotient is an exact residue lattice, and its second minimum differs from a rational-shadow floor by only a polynomial factor.
tags: []
sources: []
id: L3899
statement: |
  Let a>=3 be odd, eta in {1,-1}, e_j>=0 integers, J_j=sum_(i=0..j)e_i,
  J_-1=0, f_j=eta*2^J_(j-1)*(2^e_j-1), q=2/a, and theta=-sum_(j>=0)f_j q^j
  in Z_2. Fix N>=2, H=N-1, and suppose some f_j with 1<=j<=H is nonzero.
  For integer polynomials P of degree at most H put C=[Pf]_(<=H),
  iota(P)=a^H(P(q),C(q)), and ||P||_H^2=sum_l (2^l a^(H-l)P_l)^2.
  Let Lambda be the complete odd saturation of the integer image and Q
  its minimum real-lift metric. Set F_j=sum_(k<=j)f_k q^k,
  S=sum_(k<=H)|f_k|q^k, T=S-|f_0|>0, K=1+2|f_0|/T,
  E=N+J_0, M=2^E, and
  h=min{|A|+bS: A in Z, b>=1 integer, A=b theta mod M}.
  Then Lambda={(u,v) in Z^2: theta u+v=0 mod M}, and
  Q^(-1) has entries D_11=N, D_12=D_21=sum_(j<=H)F_j,
  and D_22=sum_(j<=H)F_j^2.
  Its second successive minimum lambda_2 satisfies lambda_2>=M/(sqrt(N)h).
  If S<=M, then lambda_2<=sqrt(20/3) K M/h. In particular
  0<=log2(lambda_2 sqrt(N)h/M)<=log2(K)+log2(20N/3)/2.
  The maximum of 2^e/(sqrt(N)(|A|+bS)) over 1<=e<=E and
  A=b theta mod 2^e is attained at e=E and equals M/(sqrt(N)h).
  If theta=Y in Z and M*T>N*(|Y|+S)^2, then h=|Y|+S,
  the shortest lattice direction is (1,-Y), and lambda_2 equals
  the shortest norm among images with Yu+v nonzero.
  For one fixed source with S_(N-1)=O(N^C) for some constant C,
  and a nonzero deposit after index zero, put N=2n and
  r_n=log2(lambda_2/(a^n*2^J_0))/n. If theta is rational,
  r_n tends to 2-log2(a). If theta is irrational,
  liminf r_n=1-log2(a). In particular at a=3, infinitely many
  r_n<=2/5 is equivalent to irrationality of theta under this
  polynomial-growth hypothesis; no irrationality is asserted.
  Every image in Lambda admits odd-denominator contact lifts approaching its
  real minimum. No integer orbit, source irrationality, or H1 size supplier
  is assumed.
status: proved
tier: 0
lean: Collatz.L3899.claim
depends_on: []
created: 2026-10-28T17:00:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/g1_tower/L3899_maximal_degree_shadow_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_proof|_proof]]: Adjacent coefficient images determine the exact dyadic lattice; its explicit dual metric compares successive minima with complete rational reconstruction.

[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/evidence/_index|evidence/]]: Exact endpoint-image, dual-metric, complete-shadow and sign/multiplier checks for the maximal-degree quotient.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) identifies
the entire specialized image and uses elementary two-dimensional lattice
reduction. The [evidence](evidence/_index.md) tests the image independently
against the complete coefficient map, both multiplier/sign controls, the
shadow minimum, and the finite inequalities. The declaration named in the
`lean:` field, `Collatz.L3899.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the card stays at the
recorded tier. No independent verification or all-H1 arithmetic estimate is
asserted.

This is the H=N-1 endpoint of
[[theory/g1_tower/L3897_variable_degree_contact/_index|the variable-degree full-contact construction]].
It permits an exact computation using two-dimensional reduction and the
partial sums F_j. It removes the geometric-excess estimate from this
endpoint route while keeping its full precision payment: at N=2n its
base is a^n*2^J_0, not a^n*2^J_(n-1).

The [source-shadow continuation](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows.md)
states the remaining arithmetic input and why a small-shadow lower bound
cannot be inferred from this comparison. L527 remains open. In particular,
the result does not identify the nonlinear three-phase moment family,
normalized affine tails, or positive-quadratic family with this quotient.

## Roadmap

The endpoint identities, comparison and conditional rate dichotomy are
closed at author standing. Irrationality of the compatible source on an
H1-selected formal family remains open in the linked continuation.
