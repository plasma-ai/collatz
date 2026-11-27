---
name: theory/g1_tower/L3320_priced_source_images
desc: |
  Odd-saturated Abel and value images give positive original-bank forms;
  a weighted basis sum is a sufficient, fully charged price bound.
tags: []
sources: []
id: L3320
statement: |
  Let Phi be a formal series with nonnegative integer coefficients, k>=0, xi=2/3,
  and integers 0<=D<L and V>=0. For integral polynomials B of degree
  at most D put A=[B Phi]_(<=D). Let Gamma_V consist of those B with
  B Phi-A=O(Z^L) and 3^D(B(xi)Phi_2(xi)-A(xi)) in 2^V Z_2.
  Put T={D} union {D-p:c_p>0,0<=p<=D}, y_n=3^n sum_(i<=n)B_i xi^i,
  and let M be the odd saturation of y(Gamma_V) in Z^T. Every point
  of M has an odd rational legal source lift and integral values
  u=3^k y_D, v=2^k sum_(p<=D)c_p 2^p y_(D-p).
  If M has full rank and integral basis h_i, it contains a strictly
  positive point with u+v<=S=sum_(i,n)a_n|h_(i,n)|, where
  a_n=1_(n=D)3^k+2^k c_(D-n)2^(D-n)>0.
  Alternatively, let E be the odd saturation in Z^2 of the evaluated
  image {(3^(D+k)B(xi),2^k 3^D A(xi)):B in Gamma_V}.
  Every (u,v) in E has an odd rational legal lift. If E has rank two,
  any integral basis e_1,e_2 supplies u>0,v>0 with
  u+v<=||e_1||_1+||e_2||_1. At any compatible positive integer
  Y with xi^k Phi_2(xi)=-Y, every such positive point satisfies
  2^(V+k)<=uY+v<=Y(u+v). Hence cofinal unbounded precision minus
  logarithmic positive price excludes one fixed compatible Y.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:04:35Z
---

# theory/g1_tower/L3320_priced_source_images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3320_priced_source_images/_proof|_proof]]: Finite Abel summation, odd legal lifts, integral box rounding,
and the same-positive-integer divisor inequality.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary integer linear algebra. It is a conditional price interface,
not a bound on the basis sum for arbitrary literal sources.

**Role.** The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/_index|priced-image route]]
retains complete source contact and the original bank while testing fewer
sign restrictions than whole-coefficient covering. Its finite witnesses
include reconstructed odd source lifts; no small coefficient norm is claimed.

[[theory/g1_tower/L3309_endpoint_pade_rank/_index|L3309 supplies cofinal rank-two evaluated images]]
for nonrational formal sources at its endpoint cuts. This is an application
input, not a premise of the conditional theorem. It does not bound price.

## Roadmap

The image and rounding statements are proved. A cofinal positive-price
bound using the literal finite cumulative powers and the actual H1 word
remains open. Full rank of every Abel image is unnecessary for the value
version. The original L3002 coefficient lattice and L1467 remain unresolved.
