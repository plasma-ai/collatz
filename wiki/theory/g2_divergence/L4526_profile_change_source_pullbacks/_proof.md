---
name: theory/g2_divergence/L4526_profile_change_source_pullbacks/_proof
title: "A depth-six source from a depth-three B phase"
desc: "Three inverse odd steps are integral at the changed phase and pay the original weighted source through nine depth-two returns."
tags: []
sources: []
created: 2026-10-27T09:25:00Z
updated: 2026-10-27T09:25:00Z
---

# A depth-six source from a depth-three B phase

***

This proves
[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_index|L4526]].
Put $x=T^{6+3k}n$ and $y=B(x)$. The input phase has depth
three, followed by depth two and two further odd steps. Direct
evaluation gives

\[
y=\frac{17x-55}{32},\qquad d(y)=3.
\]

The initial five-odd return followed by $k$ depth-two returns gives

\[
x+5=\frac{3^{2k+2}(27n+59)}{2^{6+3k}},\qquad
y+1=\frac{17(x+5)}{32}-\frac{27}{8}.
\tag{1}
\]

For $k\ge1$, the first term in $y+1$ has 3-adic valuation
$2k+2\ge4$, whereas the second has valuation $3$. Since
$y+1$ is an integer, $v_3(y+1)=3$. Therefore

\[
m+1=\frac{8(y+1)}{27},\qquad
m=\frac{17\cdot3^{2k-1}(27n+59)}{2^{8+3k}}-2
\tag{2}
\]

is integral. Its depth is $6$. The three successive odd steps from
$m$ are literal and end at $y$, because an initial run of three
odd steps sends $m+1$ to $(27/8)(m+1)=y+1$.

Set $\alpha_k=(153/256)(9/8)^k$. Equation (2) becomes

\[
m+1=\alpha_k(n+59/27)-1.
\tag{3}
\]

For $n\ge31$, its right side is positive, already at $k=1$.
Since $d(n)=5$, for $1\le k\le9$ we have

\[
\frac{J(m)}{J(n)}
 =\frac1{256}\left(\frac{m+1}{n+1}\right)^9
 <\frac1{256}\left(\frac{28}{27}\alpha_9\right)^9<1.
\tag{4}
\]

The last strict inequality is an exact rational comparison. Also
$\alpha_5>1$ and $59\alpha_5/27-2>0$, so $m>n$ for
$k\ge5$. This ordinary expansion is paid by the source-depth
increase from five to six. No divisibility condition on the original
$n$ by a power of three was used.

If the stated entire D23 future holds, the literal B orbit from $y$
is divergent with bounded depth by
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500]].
The three-step finite prefix gives the same divergence and H2 property
for $m$. Hence (4) contradicts the minimum in
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523]].

## The delay bound is a real limitation of this formula

For $k=10$, $\alpha_{10}^9>256$, so the leading height
ratio exceeds one on the original binary cylinder. In particular,
the ordinary source and its literal pullback

\[
n=17948509257119,\qquad m=34834138427455
\]

satisfy the required prefix, integrality and endpoint identity, but
$J(m)>J(n)$. Thus the operation does not pay every finite delay.
This counterexample concerns the displayed construction, not all
inverse words or all profile-dependent operations.

On the signed $3x-1$ control, B is the identity on the positive
cycle $5,7,10$. On the quinary control its leading coefficient
on the corresponding two/three phases is negative. The shared
evidence checks both. The proof above uses positive ordinary
integers and the exact positive ternary carry; it does not extend
from a formal affine contraction alone.
