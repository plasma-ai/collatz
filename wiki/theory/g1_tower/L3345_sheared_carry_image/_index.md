---
name: theory/g1_tower/L3345_sheared_carry_image
desc: |
  Narrow bands bound common rational-point multiplicity and give short carry images at positive even-step density, with an exact Newton criterion for nonzero bank values.
tags: []
sources: []
id: L3345
statement: |
  Let a>=3 be odd, eta in {1,-1}, kappa>=1 an integer, and
  f_x(q)=eta sum_(j=0..J) x^j q^(s_j), with
  0<=s_0<=...<=s_J<N. Let n,N,D be integers with 0<=n<N, D>=0,
  c>=0, and 0<=lambda<=log2(a/2). Use the support Sigma of
  integer pairs (i,l) with 0<=l<=n, i>=0 and
  |i-lambda*l-c|<=D. Put v=|Sigma|. Let m count the nonempty
  scalar coefficient equations [A f_x]_(x^e q^k)=0 for n<k<N.
  For each such k let delta_k be the oscillation of j-lambda*s_j
  over k-n<=s_j<=k, with empty oscillation zero, and
  delta=max({0} union {delta_k:n<k<N}).
  Then m<=(N-n-1)(2D+delta+2). If v>m and an integer B>=1
  satisfies B^(v-m)>=(J+2)^m, there are P in Z[q] minus {0}
  and C in Z[q] (possibly zero),
  an integer 0<=r<=n, and F(X)=a^(n-r)(kappa X P(2/a)+C(2/a))
  in Z[X] minus {0}, such that Pf_2-C=0 mod q^N,
  deg P,deg C<=n-r, a^r<=2^(2D)vB, and
  ||F||_1<=W:=kappa a^n binom(n,r)(2a)^(-r)
  *2^(c+D)vB(1+S_n), where S_n=sum_(s_j<=n)2^j(2/a)^(s_j).
  If kappa M+f_2(2/a)=0 mod 2^N at a positive integer M,
  then F(M)=0 or M>=2^N/W. Complete primitivization preserves this bound.
  At a=3 and n>=2, fix log2(3/2)<theta<1, N=floor((1+theta)n),
  D=ceil(theta(delta+2)/(1-theta)), c=D and
  B=(J+2)^ceil((1+theta)/(1-theta)). These parameters satisfy the
  counting hypotheses. If delta=o(n), J=O(n), and log2(1+S_n)=o(n),
  the margin is at least (1+theta-log2 3)n-o(n), at fixed kappa.
  An injective positive 3x+1 orbit supplies J=O(n) and
  log2(1+S_n)=O(log n); the sublinear oscillation and nonzero-value
  conditions are separate. Finally, for an infinite source with
  s_j tending to infinity and bank kappa M=-f_2(2/a) in Z_2,
  if c=D and the displayed finite source consists of all s_j<N,
  put gamma=min({0,J+1-lambda*N} union {j-lambda*s_j:0<=j<=J}).
  The deflated polynomial F has value divisible by
  2^V, V=ceil((1+lambda)N+lambda*r+gamma), with zero allowed;
  the same height W and complete-content calculation apply.
  A nonzero kernel polynomial A=sum a_(i,l)x^i q^l has exact finite image
  valuation mu if the minimum of v2(a_(i,l))+i+l+T(N-l) over its
  occupied coordinates is unique,
  where T(u)=min_(s_j>=u)(j+s_j), and the image here is formed
  before rational-point deflation. [no assertion that a short vector
  has this uniqueness property; no all-H1 selection or exclusion]
status: proved
tier: 0
depends_on: [L3344]
created: 2026-10-26T23:21:48Z
updated: 2026-10-27T00:12:25Z
---

# theory/g1_tower/L3345_sheared_carry_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3345_sheared_carry_image/_proof|_proof]]: A leading-coefficient divisibility bound makes band deflation sublinear; weighted derivatives retain the height gain and a unique tail valuation certifies a nonzero value.

[[theory/g1_tower/L3345_sheared_carry_image/evidence/_index|evidence/]]: Exact finite band kernels, nonzero common-factor tests, Newton valuations and actual signed cycle roots for the sheared carry construction.

***

**Standing.** Author-recorded proof. The [proof](_proof.md) supplies
the finite construction, multiplicity and weighted-precision bounds,
the asymptotic parameters and the exact Newton certificate. The
[evidence](evidence/_index.md) exercises nonzero deflation multiplicities,
finite kernels and the signed cyclic root controls. No independent
verification is claimed.

**Dependency role.**
[[theory/g1_tower/L3344_short_carry_weight_image/_index|The rectangular carry construction supplies the integral deflations and complete-content argument]].
The band bound controls the cost at the real evaluation point and
allows positive density of individual even steps. Its output can
still have the actual positive integer bank as its root.

The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/sheared_carry|band argument retains this root obligation and the missing arbitrary-H1 selection]].
It also distinguishes a finite congruence lattice computation from a
uniform size theorem. The original three-phase Hankel family and the
normalized neighboring cofactors are different constructions.
The [curved-clock application](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/prime_character.md)
pays a linear-width first-image budget with the enhanced precision;
its bank-value condition is still open.

## Roadmap

The stated finite theorem is proved at author standing. A cofinal
short vector with a certified nonzero value, and suitable bands on
arbitrary positive-integer H1, remain open applications.
