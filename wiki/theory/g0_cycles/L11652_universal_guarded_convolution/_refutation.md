---
name: theory/g0_cycles/L11652_universal_guarded_convolution/_refutation
desc: "Exact argument and scope of L11652."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11652_universal_guarded_convolution/_refutation

***

Take w=(1,2,1,2,2). Its counts are K=5,A=8,D=13, and its literal
unit-forcing rational phases are

\[
 X=(319,485,367,557,421)/13.
\]

The slope window holds because 3^5<2^8 and 3^5*2^8<10^5. These phases
are distinct and every pair is separated by more than 2. The maximum is
M=557/13.

For any positive cyclic convolution let alpha_(j,t) be its normalized
nonnegative row weights. The exact crossing formula of L2788 is
Y_(sigma(j))=sum_t alpha_(j,t) X_(j-t)+E_j. If the source values are
ranked decreasingly, their spacing by at least 2 gives

\[
 M-\sum_t\alpha_{j,t}X_{j-t}
 \ge 2\sum_t\alpha_{j,t}\operatorname{rank}(X_{j-t})
 \ge 2\sum_{r=0}^{K-1}r\alpha_{j,(r)},
\]

where alpha_(j,(r)) is sorted decreasingly. Thus either the ordered or
sorted L2788 guard below 2 forces every target phase below
M+2=583/13. This inequality uses only the actual spacings here; the
source is rational, not ordinarily admitted.

There are binomial(7,4)=35 positive compositions of 8 into five parts.
Because five is prime and does not divide eight, every word is primitive
and every rotation class has size five. Thus there are exactly seven
necklaces. Removing w leaves the following exhaustive table:

| Target necklace | Maximum at unit forcing |
| --- | --- |
| (1,1,1,1,4) | 1121/13 |
| (1,1,1,2,3) | 797/13 |
| (1,1,1,3,2) | 905/13 |
| (1,1,2,1,3) | 665/13 |
| (1,1,2,2,2) | 653/13 |
| (1,1,3,1,2) | 761/13 |

Each value follows directly from the rotated fixed-point numerator
C(f)=sum_j 3^(4-j)2^H_j and denominator 13. All six maxima exceed
583/13. Hence no allowed target can satisfy either guard, regardless of
coefficient support, coefficient heights or carry span. This is not a
bounded search failure.

The counterexample has reduced conductor 13 and does not refute an
ordinary-only supplier. The ordinary integer domain, exact-spacing
guards, changed counts and other operations remain outside this refuted
assertion. In particular L526 is not refuted.
