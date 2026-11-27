---
name: theory/g2_divergence/L11085_short_root_free_contacts/_proof
title: "Short contact polynomials with nonzero real evaluation \u2014 argument"
desc: "Complete argument, controls and exact limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Short contact polynomials with nonzero real evaluation — argument

***

Write F for the formal binary series, using only the stated finite guard
for every contact. First suppose a primitive B of declared degree h
has K contacts and B(b/a)=0. Since aX-b is primitive, polynomial
division over Q and Gauss's lemma give an integral primitive quotient
B=(aX-b)C, deg C<=h-1. Content preservation follows prime by prime
by reducing the product modulo a prime.

Set U_k=(CF)_k. Contacts give b*U_(k+1)=a*U_k, h<=k<h+K.
Coprimality implies

```text
U_(h+j)=a^j*b^(K-j)*z, 0<=j<=K, z in Z.
```

Binary coefficients imply |U_h|<=Q(C). If Q(C)<b^K, then z=0;
C has declared degree h-1 and K+1 contacts through the SAME endpoint.
Otherwise Q(C)>=b^K. This nonzero-defect branch is not discarded:
on an actual source direct substitution gives S_B=-M*U_h=-M*b^K*z.
In both branches reverse triangle inequality gives
(a-b)||C||_1<=||(aX-b)C||_1. These identities retain the real-kernel
charge rather than treating it as free.

Now set n=2K+1. The K binary contact rows send the (n+1)^n vectors
in {0,...,n}^n into at most (n^2+1)^K integer vectors. Since
(n+1)^n>(n^2+1)^K, two images agree. Divide their difference by its
complete coefficient content to obtain primitive B with
||B||_infinity<=n and ||B||_1<=n^2. This includes all rank drops.

Peel every factor aX-b. At the t-th division Q(C)<=n^2/(a-b)^t
is below b^(K+t), so the zero-defect branch always applies. The
original nonzero leading coefficient is divisible by a^t, whence
a^t<=n. Thus division terminates at the asserted q'!=0, with h',K'
and ell as stated. For x=b/a<1, |C(x)|<=||C||_1 and Q(C)<=||C||_1.
Substitute these bounds in

```text
P_Xi(C)=Xi*(a/b)^(h'+1)*|C(b/a)|/b^K'+c*Q(C)/a^K'.
```

The value factor loses a^t from (a/b)^(-t)*b^(-t), and the norm
loses (a-b)^t. The tail loses the same total factor. This proves
the displayed full bound. Its t=0 upper bound tends to zero if
b^3>a^2. For a fixed ordinary infinite source take Xi=y_0+c.
[[theory/g2_divergence/L11084_finite_source_flatness/_index|L11084 then forces each sufficiently cheap image onto the same source line]].
Since q'!=0 its pin is exactly y_0, not merely a rational shadow.
Excluding this persistent positive-integer pin remains open.

Actual prices need not decrease under peeling. On the fixed GE source
y_0=2608289966896035103518189240573311, with its 18 actual digits,
take (a,b,M)=(243,128,115), h=8,K=4 and

```text
B=128X^2-243X^3-128X^4+243X^5
 =(243X-128)(-X^2+X^4).
```

Here q=p=0 and P=371/243^4. The quotient C=-X^2+X^4 at (7,5)
has original integer charge -2567692715701458697327755; its full
price exceeds that magnitude. Thus the norm estimate is not a source
class contraction. The source, guard and endpoint have not changed.

The favorable condition b^3>a^2 holds for (243,128),(9,8) and
(2187,2048), but fails for complete-three and complete-five. On the
complete-three T1 controls, cheap q!=0 pairs can pin the positive
integer 1. No odd-prime or positivity nonvanishing certificate is
provided by the pigeonhole step itself.


**Verification record.** Author-recorded complete argument, not independently reviewed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|Finite executable evidence]] checks the displayed witnesses and algebra; it does not prove an unspecified infinite source estimate.
