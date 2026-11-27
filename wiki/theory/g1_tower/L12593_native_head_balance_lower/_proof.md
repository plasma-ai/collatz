---
name: theory/g1_tower/L12593_native_head_balance_lower/_proof
title: "A constant-head lower bound on the last native minimum \u2014 proof"
desc: |
  Exact head area and full lattice determinants refute four bare finite balance allowances without using an upper basis maximum.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# A constant-head lower bound on the last native minimum — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

If H
has rank two and determinant h, any r independent native vectors have two
independent head images. Their parallelogram has area >=h, while each head
norm is at most the full weighted Euclidean norm. Therefore

    lambda_r >= sqrt(h).                                          (HL)

Rank-one H gives its primitive generator's length; rank-zero gives no such
positive bound. The shared exact evidence uses full HNF and the exact whole
native Gram determinant, not a reduced-basis maximum.

For the sparse word product_(i>=1) 1^(i+3)0, all four tested H have rank two
and determinant one:

| m | log2 det_w(Lambda)^(1/r) | log2 lambda_r >= | bare budget (gamma-beta/2)m |
| --- | ---: | ---: | ---: |
| 50 | -6.167533 | 0 | 6.127812 |
| 65 | -8.198420 | 0 | 7.966156 |
| 80 | -10.230243 | 0 | 9.804500 |
| 100 | -12.898108 | 0 | 12.255625 |

Thus the bare constant-one (BAL) bound is FALSE at these orders, now by a
valid lower bound. Raising the inequalities to the rank reduces them to
integer comparisons using 2^(2(gamma-beta/2))=32/27. These finite examples
DO NOT refute an eventual bound with a constant or polynomial factor, or
the R2-relaxed bound: E_half=4,5,6,7 exceeds the displayed deficits. They do
not refute the selected cone-to-volume estimate, which asks for ONE cone vector rather than r independent
vectors. No stronger dismissal of the selected-volume route follows.
