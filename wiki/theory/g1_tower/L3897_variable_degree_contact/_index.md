---
name: theory/g1_tower/L3897_variable_degree_contact
desc: Full fixed-order contact admits variable degree with an exact integral evaluation kernel, a complete image metric and paid odd-denominator lifts.
tags: []
sources: []
id: L3897
statement: |
  Let a>=3 be odd, f an integral formal power series, n>=1, N=2n, and
  h_n=det(f_(i+j+1))_(0<=i,j<n) nonzero. For n<=H<N let
  K_(H,N)={P in Z[q]:deg P<=H,[Pf]_k=0 for H<k<N},
  C=[Pf]_(<=H), iota(P)=a^H(P(2/a),C(2/a)), and
  ||P||_H^2=sum_l(P_l*2^l*a^(H-l))^2. Then K has rank
  2(H-n+1), its image has rank two, and its entire integral
  evaluation kernel is (aq-2)K_(H-1,N), with K_(n-1,N)=0.
  Every rational contact pair is a polynomial combination of any
  rational balanced basis, with multiplier degrees at most H-n.
  If B is an integral coefficient basis, I its image matrix and G
  its weighted Gram matrix, the real minimum-lift metric is
  Q=(I^t G^(-1) I)^(-1). Let Lambda be the complete odd saturation
  of the integral image. For every nonzero z in Lambda and epsilon>0
  there is an integral contact lift with image D z for an odd D>0
  and ||P||_H/D < sqrt(z Q z^t)+epsilon. Complete odd image
  division can only decrease that cost and preserves every fixed
  bank root decision. For H+1<N, Lambda_(H,N) is contained in
  Lambda_(H+1,N) and Q_(H+1,N)<=Q_(H,N).
  For the complete source of one positive integer orbit of the
  odd-step map (ax+eta)/2, eta in {-1,1}, let e_j count the even
  steps before odd ordinal j, J_j=sum_(i<=j)e_i, J_-1=0,
  f_j=eta*2^J_(j-1)*(2^e_j-1), and Y=(a-2)x_0+eta.
  Every odd-saturated image satisfies Yu+v=0 modulo
  2^(N+J_(N-H-1)). No cofinal small nonroot supplier is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# theory/g1_tower/L3897_variable_degree_contact

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3897_variable_degree_contact/_proof|_proof]]: Normality fixes the full contact rank; polynomial division identifies the integral kernel and odd-local density pays the real quotient minimum.

***

Author-recorded, tier 0. The [proof](_proof.md) includes the integral
kernel and the approximation that pays even denominators in a real
minimizer without dividing an integer witness by an even number.
The general quotient principle is also treated in L3348; the present
statement specifies the whole fixed-order source contact family.

The [shared exact evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence/_index.md)
compares two-local and full integral kernels, checks endpoint degrees,
and constructs explicit odd-cleared lifts. It is author evidence, not
independent verification.

## Roadmap

The structural identities are proved. A quantitative estimate for the
complete image metric and an escaping bank class remains open in
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/_index|the variable-degree supplier sketch]].
No conclusion about L527 follows from finite degree-extension gains alone.
