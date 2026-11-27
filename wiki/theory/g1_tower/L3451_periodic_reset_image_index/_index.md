---
name: theory/g1_tower/L3451_periodic_reset_image_index
desc: A two-block reset prefix has exact integral image index with odd part 2^r-1, a unique coefficient lift, and a paid primitive bank bound.
tags: []
sources: []
id: L3451
statement: |
  Let r>=3, D=r+1 and L=2r+2. Take initial reset depth three,
  g_j=1 for 0<=j<2r, and d_j=1+[r divides j] for 1<=j<=2r,
  followed by any reset continuation. Put
  P_r=sum_(j=0..r-1)2^j X^j and Q_0=1-2^r X^(r+1).
  The full integral degree-D Padé denominator kernel at order L has
  basis Q_0 and Q_1=(1-2^(r-1))X+2^(r-1)(X^2+...+X^(r+1)).
  Its integral evaluation image at 2/3, cleared by 3^D, has exact
  index 2^(4r+1)(2^r-1), and exact common precision 4r+1.
  The raw class A=1 mod 3 is empty exactly when r is even.
  The first image is (9(4^r-3^r),3^(r+1)-2^(2r+1)); its unique
  integral polynomial preimage has maximum coefficient 2^r.
  Its complete original-bank content is nine, and the primitive
  polynomial (4^r-3^r)+3(3^(r+1)-2^(2r+1))M has no integer root
  and coefficient l1 norm 7*4^r-10*3^r. Every compatible positive
  integer bank therefore satisfies M>=2^(4r+1)/(7*4^r-10*3^r).
  The full endpoint is S=2r+3, T=4r+2,
  E=(4^r-3^r)(3^(r+1)+2^(2r+1)). No cofinal occurrence of these
  blocks on an arbitrary H1 orbit is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3444]
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3451_periodic_reset_image_index

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3451_periodic_reset_image_index/_proof|_proof]]: The full two-dimensional integer kernel gives the exact index, primitive original-bank form, and least coefficient lift at one cut.

[[theory/g1_tower/L3451_periodic_reset_image_index/evidence/_index|evidence/]]: Exact finite specializations of the full periodic-prefix kernel, image, content and lift formulas.

***

**Standing.** Complete author-recorded proof, tier 0. Six exact specializations
test the formulas and kernel completeness; they are not independent review.

**Dependency role.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444
supplies the exact source and prefix identity]]. All kernel, index, content and
lift calculations are proved in [_proof.md](_proof.md).

The odd image factor grows exponentially in the degree. Its prime divisors are
unbounded. Nevertheless this family has a useful primitive bank polynomial,
including the even periods where the raw mod-three class is empty. Its actual
coefficient lift and entire odd image index can be charged at the same cut.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3451_periodic_reset_image_index/evidence/main.py`.

## Roadmap

The stated family is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/integral_images|whole-target image argument]] still needs an actual H1 block selector with comparable
image, lift and original-prefix costs. A different finite prefix for each
$r$ is not a cofinal family for one original integer.
