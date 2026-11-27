---
name: theory/g1_tower/L3589_projected_contact_sections
desc: A bivariate integer box supplies small projected high-contact sections on sparse word sources, with the affine specialization explicitly allowed to vanish.
id: L3589
statement: |
  Let f_x(q)=sum_(j=0..J) x^j q^(s_j), where J>=0 and all
  s_j are nonnegative integers. Fix r>=2, n,D>=0, N>n+1,
  v=r(n+1)(D+1), m=(N-n-1)(D+rJ+1), and
  R=(J+1)+5*sum_(j=2..r)(J+1)^j. If v>m and the integer
  K>=1 satisfies K^(v-m)>=(R+1)^m, there are integer
  polynomials A_1,...,A_r of q-degree at most n and x-degree
  at most D whose specialization P_j(q)=A_j(2,q) is not
  identically zero for at least one j. With f=f_2 and B the
  truncation through q-degree n of
  P_1*f+(3q-2)*sum_(j=2..r) P_j*f^j, the residual H after
  subtracting B has order at least N. Put S=v*K*2^D,
  F=2^(J+1)-1 and T=F+5*sum_(j=2..r) F^j. Then
  sum_j ||P_j||_1<=S, ||B||_1<=S*T, ||H||_1<=2*S*T.
  For n>=8 the hypotheses hold for r=2, N=floor(14n/5),
  D=40(J+1), K=(R+1)^20; they also hold for every r>=2
  with N=floor((r+1/2)n), D=4r^2(J+1), K=(R+1)^(8r).
  With r fixed and J=o(n), these norm bounds have logarithm o(n).
  No nonzero affine specialization (P_1(2/3),B(2/3)) is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T01:05:27Z
updated: 2026-10-27T01:05:27Z
---

# theory/g1_tower/L3589_projected_contact_sections

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3589_projected_contact_sections/_proof|_proof]]: Counting residual coefficient arrays, removing common x-minus-two factors, and explicit dimension inequalities give the stated finite sections.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
uses a finite pigeonhole count and exact polynomial division; it has
not been independently reviewed or formally verified.

Repeated exponents $s_j$ are allowed. The individual letter index $j$
is retained before specializing $x=2$. No infinite integer realization
or H1 property is assumed.

**How to verify.** Read the full count and parameter inequalities. The
[[research/spine_potential/g1_tower_kill_l527/positive_contact/evidence/_index|finite evidence]]
checks parameter instances and actual specialized coefficient kernels;
it is separate from the all-parameter proof.

## Roadmap

The construction reaches contact ratios usable by the
[[theory/g1_tower/L3588_positive_contact_root_consumer/_index|positive-root consumer]],
but the affine image can vanish. Dividing a common factor $3q-2$
then introduces an unprojected nonlinear term. The
[[research/spine_potential/g1_tower_kill_l527/positive_contact/_index|application sketch]]
retains this missing nonzero-image estimate and the separate problem
of shallow-burst costs on arbitrary H1 words.
