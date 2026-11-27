---
name: theory/g1_tower/L3383_actual_minor_repeated_root
desc: |
  An actual positive Collatz prefix whose full source-minor image has
  a common double root throughout the two-vector volume norm budget.
tags: []
sources: []
id: L3383
statement: |
  Take the shortcut 3x+1 orbit starting at 837799 and its consecutive
  odd-run anchors x_j, depths d_j=v2(x_j+1), even gaps g_j, and banks
  m_j=(x_j+1)/2^d_j. Thus d_0=3 and M=m_0=104725.
  Define a_0=-3^d_0, b_0=-(2^g_0-1), and for j>=1 define
  a_j=(3/2)^d_j a_(j-1),
  b_j=(3/2)^d_j b_(j-1)-(2^g_j-1)2^(sum_(r<j)g_r).
  Put u_j=(a_j/a_(j-3))b_(j-3)-b_j.
  For 0<=i<6 and 0<=k<18 set U_ik=u_(3+i+3k) and
  W_ik(X)=a_(3+i+3k)X+b_(3+i+3k).
  Clear and primitively divide each row of U. Let K be any integral
  basis matrix of its full integer kernel, with basis vectors as rows.
  Clear W by one common positive denominator, form W K^T, and take
  the coefficient vectors of all its six-column determinants.
  Divide their full integer span by its one global coefficient gcd
  to obtain Gamma in Z[X]_(<=6). Gamma has rank 7 and its index Delta
  satisfies 2^4901<=Delta<2^4902. Set B=floor(Delta^(1/6)) and H=77B.
  The value and derivative ideals at M have binary orders 1106 and
  892, respectively. The exact inequalities 2^1106>H M^6 and
  2^892(M-1)>H M^5 hold. Every Q in Gamma of coefficient 1-norm at
  most H is divisible by (X-M)^2. Gamma contains two independent
  polynomials of coefficient sup norm at most B, but every such pair
  has a common repeated factor.
status: proved
tier: 0
depends_on: [L3164]
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:47:18Z
---

# theory/g1_tower/L3383_actual_minor_repeated_root

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3383_actual_minor_repeated_root/_proof|_proof]]: Exact source-kernel image reconstruction and two norm inequalities
force a repeated root at the original positive bank.

[[theory/g1_tower/L3383_actual_minor_repeated_root/evidence/_index|evidence/]]: Rebuild the actual seed 837799 source-minor image and check every
exact inequality forcing the common double root.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) combines
an exact finite construction with an elementary root estimate.
The [replay](evidence/_index.md) reconstructs the actual orbit, full
saturated source kernel, and all 924 determinant polynomials. It checks
both integral inclusions against the retained basis. It is author
evidence, not independent verification.

**Dependency role.**
[[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|The
two-vector lattice bound]] guarantees the two independent polynomials
at this budget. Its additional squarefree-common-factor hypothesis
fails here for every admissible choice of the pair.

The image is normalized by one global content division. It is not
normalized separately in each direction. Dividing an individual scalar
content preserves a repeated polynomial factor, but a larger image
vector divided individually has different precision and costs. The
statement does not extend the norm range to all such larger vectors.

**Integrality and controls.** M is the original positive bank of one
actual finite orbit, not a translated coordinate or a new CRT lift.
No infinite H1 realization is asserted. The claim excludes no orbit,
and in particular excludes neither the seed-seven root nor the positive
3x-1 and 5x+1 cycles. The replay checks those controls.

## Roadmap

The unconditional finite-chain short-squarefree supplier is false.
The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images|whole-target
minor-image sketch]] still needs an arithmetic escape theorem on
cofinal windows of a hypothetical H1 integer orbit. This finite prefix
does not refute that restricted supplier, actual-chain U, or L527.
