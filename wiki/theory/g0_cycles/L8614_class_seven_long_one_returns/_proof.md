---
name: theory/g0_cycles/L8614_class_seven_long_one_returns/_proof
desc: "A same-chart class-seven return through arbitrary two-runs followed by at least three ones."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8614_class_seven_long_one_returns/_proof

***

At source boundaries use

$$
2^{s+4}w'=3^{s+2}w+d_s,
\qquad (d_0,d_1,d_2)=(0,1,5).
$$

Write $\rho(v)$ for the affine numerator of a positive exponent word:
$F_v(y)=(3^{|v|}y+\rho(v))/2^{\sum v}$. Define the charts

$$
A=14w+1,\quad F=28w+3,\quad G=84w+7,\quad I=112w+5.
$$

The exact rows are

| Entry | Source label | Target word | Exit |
|---|---:|---|---|
| A | 0 | 22 | A |
| A | 1 | 113 | A |
| A | 2 | 1211 | F |
| F | 2 | 1131 | F |
| F | 1 | 1112 | G |
| G | 1 | 12 | I |
| I | 1 | 521 | A |

For each row $(p,b)\to(p',b')$ with target counts $(k,a)$,
substitution verifies both coefficients:

$$
\frac{3^kp}{2^a}=\frac{p'3^{s+2}}{2^{s+4}},\qquad
\frac{3^kb+\rho(v)}{2^a}=b'+\frac{p'd_s}{2^{s+4}}.
$$

Thus the return on $2^a1^t$ is

$$
(1211)(1131)^{a-1}(1112)(12)(521)(113)^{t-3}.
$$

It has counts $(4a+3t,6a+5t)$, exactly those of the source, and
contains exponent five. Concatenation with L2934's existing generators
is legitimate at the common chart. If every maximal two-run exits to
zero or at least three ones, consume $2^a0$ or $2^a111$ and use the
remaining zero and one loops. The all-two word cannot support a
positive cycle because $2^{6n}<3^{4n}$. A word with no two uses the
zero and one loops directly.

For completeness, the closing argument uses the full source. If its
reduced denominator is $q$, every target value constructed along these
dyadic rows lies in $q^{-1}\mathbb Z[1/2]$. Cyclic composition at a
target cut expresses it as a rotated positive numerator divided by
$\Delta=2^A-3^K$, which is prime to six. Thus its denominator divides
$q$. The rotated numerators are odd, so every prescribed exponent is
native. For an ordinary source $q=1$, all target values are odd positive
integers. Positive unit forcing and $\Delta>0$ give positivity even
without a local positivity check. A nonzero source label gives $A<2K$,
excluding the trivial positive target cycle. If the target is primitive,
an exponent at least three makes its block count strictly less than
$A-K=b_{\rm source}$; if it repeats, its primitive excess is smaller.

This conditional descent excludes a least-rank ordinary source in the
displayed language. It does not select a return for every paired word.
