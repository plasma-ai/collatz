---
name: theory/g2_divergence/L11077_full_tape_normal_source_classes/_proof
title: "Full-tape normal classes in the weighted state consumer \u2014 proof"
desc: "Complete author argument with its hypotheses, contents and scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Full-tape normal classes in the weighted state consumer — proof

***

This establishes [[theory/g2_divergence/L11077_full_tape_normal_source_classes/_index|L11077 the stated result]] (author standing).


Let $b_t=g^{-O(t)}$, $B_0(X)=\sum_{t\geq0}b_tX^t$ and
$H_0(X)=\sum_{t\geq0}X_tX^t$, with L11076's notation. Since

$$
X_{t+1}-X_t=\frac{\operatorname{sign}\,2^t}{g-1}(b_t-b_{t+1}),
$$

formal summation gives

$$
(1-X)H_0(X)=y_0+
\operatorname{sign}\frac{(2X-1)B_0(2X)+1}{2(g-1)}.
$$

Thus $H_0$ is rational exactly when $B_0$ is rational. To recall the
finite-ratio argument of L1011, rational $B_0$ gives a fixed linear
recurrence for the nonzero $b_t$. A normalized state of consecutive
recurrence entries has finitely many possibilities, since consecutive
ratios lie in $\{1,1/g\}$. The recurrence makes each normalized
state determine its successor, so the ratios, and hence parity, are
eventually periodic. Conversely periodic ratios directly give a rational
series by summing its tail in period blocks.

For a positive divergent shortcut-three path, an eventual parity period
of length $L$ with $O$ odd steps gives the affine map
$(3^Oy+C)/2^L$. Its fixed point is $r=C/(2^L-3^O)$ with odd
denominator (including $r=0$ for the all-even period).
After $k$ periods the difference from $r$ is
$3^{kO}(y-r)/2^{kL}$. Integrality for all $k$ forces $y=r$
in the two-adic metric. Thus the path would be periodic and bounded.
Consequently $H_0$ is nonrational under divergence.

L1011's elementary leading-Hankel defect argument now applies to the
shifted sequence $X_{t+1}$. In its form used here: for a nonrational
formal power series over a field, its leading Hankel determinants are
nonzero at unbounded sizes. One solves the recurrence from a last
invertible block; its first later nonzero residual supplies a later
invertible block by expansion, and if there is no such residual the
series is rational. Removing its first coefficient preserves
nonrationality. This is the existing full-tape normal-index interface,
with its argument applied to the transformed state sequence.

For $K=h$, let $A_h$ have rows $s,D_0,\ldots,D_{h-1}$,
$s_i=y_{h+1-i}$. Reversing the columns of
$(X_{i+j+1})_{0\leq i,j\leq h}$ and multiplying column $i$ by
$v_i=2^ig^{O(h+1-i)}$ gives a matrix with rows indexed by $j$.
The source row is $2^{-(h+1)}$ times row zero. Contact row $D_j$
is $g^{j+1}2^{-(h+1+j)}$ times the difference of rows $j+1$ and $j$.
Multiplying these row and column factors yields

$$
\det A_h=(-1)^{h(h+1)/2}
\frac{g^{h(h+1)/2+\sum_{t=1}^{h+1}O(t)}}{2^{h^2+h+1}}
\det(X_{i+j+1})_{0\leq i,j\leq h}.
$$

At a nonzero determinant, the contact rows have rank $h$. Their signed
maximal minors give a kernel vector; dividing by the gcd of **all**
of them gives the primitive integer generator $\beta$. Expansion of
$\det A_h$ gives its nonzero source value divided by that same content,
up to the chosen sign. L11076 gives its integral charge and full price.
The determinant factors create no additional modulus saving. In particular
the conclusion does not supply a same-index upper bound on that price,
or transfer a sparse alphabet's allowance to these variable rows.
