---
name: theory/g1_tower/L3965_nonconvex_full_content_image
desc: "Two-free complete contacts need separated endpoint valuations, and full odd content repairs the paid selection."
tags: []
sources: []
id: L3965
statement: |
  Let a_k be nonzero rational numbers integral at two, with a_0 odd
  and w_k=v2(a_k) strictly increasing. Put F=sum_(k>=0)a_k in Z_2.
  Choose 3<=s<t, set C_i=sum_(k=s..t-1)a_(k-i), i=0,1,2,
  U=sum_i b_i, and V=-sum_i b_i sum_(k=0..s-1-i)a_k.
  If u=w_(s-1)-w_(s-2) and v=w_(t-1)-w_(t-2) differ, the image
  of ker_(Z_2) C under (U,V) is exactly UF+V=0 modulo 2^P,
  where P=w_(t-2)+min(u,v). No convexity or restriction on the
  intervening increments is required. After a complete original
  shortcut-T prefix of length T and initial odd-run depth D, the
  original image has cutoff H=T+D+P and an odd first-coordinate basis.
  For its integral image matrix J with Smith factors d1|d2, write
  q=oddpart(d2). If R J V=diag(d1,d2), then
  q^(-1) J V diag(q/d1,1) Z^2 is the complete odd saturation,
  exactly the actual-source congruence lattice of index 2^H.
  Its full coefficient-paid norm is the original rational-lift norm;
  any even primitive division must shorten the actual cutoff.
  In the gap-one moment model, if d_(t-1)>d_(s-1), the common image
  clearing is 3^ell, ell=S_(s-2), and v3(d2)=ell+D+o, where o is
  the number of odd steps in the complete original prefix. None of
  these statements supplies a cofinal paid-height bound.
status: proved
tier: 0
depends_on: [L3960, L3229]
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T04:16:13Z
---

# theory/g1_tower/L3965_nonconvex_full_content_image

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3965_nonconvex_full_content_image/_proof|_proof]]: Endpoint valuation separation replaces convexity at two free coefficients.

[[theory/g1_tower/L3965_nonconvex_full_content_image/evidence/_index|evidence/]]: Exact nonconvex endpoint images, full odd saturation, and fully paid primitive witnesses.

***

**Standing.** Author-recorded, tier 0. This closes the two-free rank and
source-precision selection link through arbitrary intervening depths and
even gaps. Useful cofinal height remains open. It is not a proof of L527.

For run depths $d_k$ and even gaps $g_k$, the actual moments are

$$
a_k=(2^{g_k}-1)2^{G_k}(2/3)^{S_k},\qquad
S_k=\sum_{j=1}^k d_j,\quad G_k=\sum_{j=0}^{k-1}g_j.
$$

Thus $w_k=S_k+G_k$ and $w_k-w_{k-1}=d_k+g_{k-1}$.
An H1 integer orbit has unbounded odd-run depths. Fixing $s$ and choosing
$t-1$ at later sufficiently deep runs gives $v>u$ cofinally. Every
intervening run and gap remains in the contact row. This use of H1 is
only an occurrence argument; it would also hold under weaker unboundedness
and is not the required height supplier.

**Why the full content matters.** Optimizing a coefficient lattice for
content away from six, then dividing the full gcd on a few sampled rays,
can miss the directions which cancel large powers of three in the image
denominator. For the same retained TM contact systems the full rational
lift has the following certified successive-minimum gains at cutoff $H$:

| Boundaries | $H$ | First gain | Independent gain |
|---|---:|---:|---:|
| $3,14$ | 189 | 49.1950 | 46.6807 |
| $23,26$ | 612 | 145.1210 | 145.1113 |
| $22,27$ | 652 | 155.3663 | 153.8995 |

The last two systems had only negative gains in the earlier sampled
directions. Their full image Smith factors have three-adic exponents
$434$ and $399$, respectively. The coefficient lifts and all their costs
are included here; this is not a free content dividend. Primitive division
can lower a displayed form's actual cutoff, which the evidence measures.

The same construction checks 58 nonsingular rectangular systems on the
affine, P2, TM and bounded-defect tapes; two singular systems are retained
as singular. The bounded-defect cases use the actual image valuation,
since the strict-convexity formula can differ in either direction.
The finite positive results are not asymptotic bounds.

**Controls and integrality.** The complete seed-seven preperiod gives
full-rank images with arbitrarily increasing cutoffs, but the first
minimum is the exact zero at seven. The nonconstant $3x-1$ cycle through
$17$ behaves similarly. Their independent forms do not give unbounded
gain. Constant signed and multiplier-five cycles give geometric, singular
contacts. Every retained form is evaluated at its one original source;
no separately chosen finite realizers are composed into an orbit.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/full_odd_selection|The full odd selection and remaining height problem]]
retains the real two-axis description, shallow-burst tests and the open
actual-source minimum bound. The general convex image of
[[theory/g1_tower/L3961_unequal_block_source_image/_index|L3961]] remains
useful for higher degree; its hypothesis is unnecessary for this
two-free specialization with separated endpoint increments.
