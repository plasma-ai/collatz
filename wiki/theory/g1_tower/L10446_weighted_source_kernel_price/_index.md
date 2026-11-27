---
name: theory/g1_tower/L10446_weighted_source_kernel_price
title: Dyadically weighted source kernels and conditional integer exclusion
desc: A linear coefficient profile yields subexponentially short weighted kernels; exclusion of an integer source still requires arithmetic escape.
id: L10446
statement: |
  Let F(z)=sum c_k z^k have nonnegative integer coefficients. Suppose,
  on its nonzero support, v2(c_k)=beta k+o(k) and
  log2(c_k)=beta k+o(k) for a fixed beta>=0. Fix 0<rho<1 and
  m=floor(rho n). There are nonzero integer vectors r=(r_0,...,r_n)
  with log2 ||r||_infinity=o(n) such that, for
  q_j=2^floor(beta j)r_j, Q=sum q_j z^j and P=[QF]_{<=n},
  [z^k]QF=0 for n<k<=n+m. For any such short vectors and fixed d>=1,
  a=3^n P(2/3), b=3^(n+d)Q(2/3) satisfy
  log2(|a|+|b|)<=max(log2(3),1+beta)n+o(n) when (a,b) is nonzero.
  If an ordinary positive integer M satisfies F(2/3)=-3^d M in Q_2,
  v2(a+bM)>=(1+beta)(n+m+1)-o(n), with v2(0)=infinity.
  Thus, if rho>log2(3)-1 and cofinally many short vectors give a
  nonzero primitive evaluated pair with no integer root, no such M exists.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:08:00Z
updated: 2026-10-28T20:51:41Z
---

# Dyadically weighted source kernels and conditional integer exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10446_weighted_source_kernel_price/_proof|_proof]]: Complete row division gives small integer coefficients, while a separate nonvanishing input is needed to consume one ordinary integer source.

***

Here $[QF]_{\leq n}$ means truncation through degree $n$. The primitive
pair is $(A,B)=(a,b)/\gcd(a,b)$, dividing by the **entire** positive gcd.
Having no integer root means $A+Bu\ne0$ for every $u\in\mathbb Z$.
The [[theory/g1_tower/L10446_weighted_source_kernel_price/_proof|proof]]
is elementary pigeonhole counting followed by exact archimedean and dyadic
estimates. It proves the price bound, not the cofinal escape hypothesis.

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels|full-word construction]]
specifies how one literal positive shortcut word produces these coefficients,
with every even letter retained. The profile holds on every tending-depth
unit-stretch tape and two explicit nonunit families. It is not asserted for
every H1 word. The
[[theory/g1_tower/L10447_sparse_source_head_obstruction/_index|same-support rational control]]
shows why shortness alone cannot imply escape. The
[[theory/g1_tower/L10448_dyadic_matrix_curvature/_index|dyadic curvature obstruction]]
delimits one attempted extension beyond fixed profiles. These are scope
controls, not premises of this theorem.

Standing is author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|exact evidence]]
replays retained kernels and finite positive-integer realizers with full
row gcds and primitive evaluated contents. It does not certify an asymptotic
escape supplier or L527.

## Roadmap

[[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_index|Paid evaluation-factor removal]]
strengthens the short-vector choice to a nonzero evaluated pair at every
sufficiently large order. Separately,
[[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|cofinal full evaluation rank]]
ensures unrestricted escaping directions for nonrational series, without
pricing them. Neither statement selects a cheap transverse direction.

The next missing input is a cofinal short vector outside the fixed
integer-root sublattice, first for tending unit words. A sufficient test is
$[z^n]P\not\equiv0\pmod3$. The whole-target extension also requires
prices for actual words without the stated profile.
