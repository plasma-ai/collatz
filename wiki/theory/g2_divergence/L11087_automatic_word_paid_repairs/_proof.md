---
name: theory/g2_divergence/L11087_automatic_word_paid_repairs/_proof
title: "Two paid repairs for the automatic obstruction \u2014 argument"
desc: "Complete argument, controls and exact limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Two paid repairs for the automatic obstruction — argument

***

Use the exact A_L and contacts from
[[theory/g2_divergence/L11086_all_order_face_obstruction/_index|L11086's fixed-word construction]].
The polynomial B_L=D(X^L) is primitive, has norm 6 and B_L(1)=0,
so Q=3. Its numerator has degree at most11L-1 and the product
agrees through degree 34L-1. Thus the declared parameters retain all
K=23L-1 contacts; there is no determinant or content division.

For x=b/a in (0,1), B_L(x) tends to 1 and
|B_L(x)F(x)-A_L(x)|<=3*x^(34L)/(1-x).
Since F(x)>0, A_L(x) tends to F(x)>0. On one hypothetical fixed
positive ordinary source, q=a^h B_L(x) and p=a^h A_L(x) therefore
satisfy J=a*y_0*q+M*p>0 eventually. This uses the sign of M and
the same positive y_0; it does not change a CRT source or optimize a
tail. The complete consumer
[[theory/g2_divergence/L11084_finite_source_flatness/_index|L11084]] gives

```text
1<=J/b^ell
 <= xi*(a/b)^(11L+1)*|D((b/a)^L)|/b^(23L-1)
       +3c/a^(23L-1)
 <=6*a*xi*(a^11/b^34)^L+3c*a^(1-23L).
```

If a^11<b^34 this tends to zero, a contradiction. The finite source
from L11086 is not cheap: at L=1 its charge is
648469938604743874658354062185. It is not extended beyond 34 digits.
The limiting argument fixes a hypothetical infinite source instead.

For the explicit positive-direction repair, w_0=w_1=0 implies that E's first two
blocks of length P=34L are equal. With h=P and K=11L,
B=1-X^P therefore has contacts (BF)_(P+k)=E_(P+k)-E_k=0 for
1<=k<=K. Its first-difference projection is 1+...+X^(P-1),
with complete coefficient content1 and intrinsic massP. The
saturated integer lattice of this rank-one projected span has that
primitive generator. This line is selected explicitly; it need not be
the span of a minimal polyhedral face of the full contact cone. Its
nonvanishing and price are proved directly below. No full-kernel
basis height is required.

Since a>b and M>0, a positive source is strictly increasing. Its
pairing is S=y_(P+1)-y_1>0. Here Q(B)=1 and the exact full price is

```text
xi*(a/b)*[(a/b)^(34L)-1]/b^(11L)+c/a^(11L)
 <xi*(a/b)*(a^34/b^45)^L+c/a^(11L).
```

The condition a^34<b^45 makes it tend to zero on the SAME source.
It holds for (243,128),(9,8),(2187,2048), but fails for complete
three and complete five. The first extra-contact construction also
excludes this particular code for (3,2,1) and (5,2,1); it makes no
assertion about the other words of either map. Signed cycles do not
satisfy the positive-sign premise used for the eventual numerator.

The exact finite tests use L=1,34,1156, reconstruct every coefficient
and contact, and retain both primitive prices. Xi=2 in those tests is
a formal price parameter, not an asserted ordinary realizer. The
infinite conclusion follows from the identities and limits above.
In particular the same E lacks every-order faces at (22L,11L) but
has an explicitly paid positive direction at (34L,11L). No theorem here forces these
alternative structures for an arbitrary ordinary sparse source.


**Verification record.** Author-recorded complete argument, not independently reviewed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|Finite executable evidence]] checks the displayed witnesses and algebra; it does not prove an unspecified infinite source estimate.
