---
name: theory/g1_tower/L12224_coupled_reset_images
desc: "A complete two-reset image has two binary constraints; one extra degree improves its exact short norm from two endpoint factors to one."
id: L12224
statement: |
  Let p in {3,5}, h>=1, r>=2, a=2^r, A=a-1, k=2^h, B=p^h,
  and let F(z)=A+a z^h+2a z^(4h)+O(z^(4h+1)) be an integral
  formal power series. Put N=4h+1.
  For integral S with deg_Y<=4, deg_z<=D and S(z,F)=O(z^N), form
  the complete image p^D S(2/p,Y), in U=Y-A coordinates. At D=h
  the integral image has basis (-ka^3/2)+(Ba^2/2)U-kU^3,
  -kaU+BU^2, -kaU^2+BU^3, -kaU^3+BU^4, 2U^4 and is
  odd-saturated, with binary Smith exponents (0,0,0,2r-1,4h+4r+1).
  At D=2h its odd saturation is the integral degree-at-most-four part
  of (U^2-lambda^2,2(U-lambda),k^4 a^2) in Z_(2)[U], lambda=ka/B;
  its binary Smith exponents are (0,0,0,1,2r+4h).
  Let positive odd m,l satisfy Bm+1=2k^3 l, v2(B^3 l-1)=1,
  and (p-2)|(km-1), and put x0=a(km-1)/(p-2), C=(p-2)x0+1.
  This is one actual positive shortcut p x+1 source with the stated
  prefix. If r>=h, the exact uniform binary value conductors at D=h
  and D=2h are W=2r+5h+1 and W'=r+4h+2 respectively. Under
  conditions (A) and (B) in the proof, their original nonroot norm minima
  (the minimum of sum_j |[X^j]P(-X-A)|C^j over U-coordinate
  polynomials P with P(-C-A)!=0) are
  2^W ml and 2^W' l. For fixed h,m,l these conditions hold for
  all sufficiently large r. The latter minimum also holds at every
  intermediate integer cap h+1<=D<=2h.
status: proved
tier: 0
depends_on: [L12222]
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# theory/g1_tower/L12224_coupled_reset_images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12224_coupled_reset_images/_proof|_proof]]: Complete integral elimination, localized image ideals, explicit original norm thresholds, and exact finite-source hypotheses.

***

The [proof](_proof.md) retains the complete integer equations, denominators,
original coefficients and explicit thresholds for both norm minima.
Changing the allowed degree changes the image. At its full uniform conductor,
the improved optimum still has margin $-\log_2 l\le0$.

**Standing.** Author-recorded, tier 0. No independent review or formal warrant.
This finite block calculation does not assert cofinal occurrence on an H1
source. Additional precision of an individual polynomial is a separate issue.

**Controls.** The same full clearing is valid at multiplier five, using
$C=3x_0+1$ and $5^D$. It gives no positive margin there either.
Outside the prefix factor is not the same as outside the actual-value kernel.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/evidence/_index|complete kernel and original-image replay]].
It includes a genuine exit of twelve odd steps, the multiplier-five case,
and a small minimum certified by bounded enumeration instead of condition (A).

## Roadmap

The stated images and minima are proved at author standing. Their
[[theory/g1_tower/L12225_local_length_price_obstruction/_index|endpoint factor obstructs an unconditioned local-length estimate]].
The proposed global repair retains all intervening shallow blocks in a
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/selection|filtration by literal prefix factors]].
