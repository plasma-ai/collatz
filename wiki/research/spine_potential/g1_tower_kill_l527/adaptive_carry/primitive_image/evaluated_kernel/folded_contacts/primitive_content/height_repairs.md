---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/height_repairs
desc: "Exact scopes of the integer-pin argument, certified minima and failed quantitative repairs."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/height_repairs

***

## The integer ceiling does not prohibit a word-dependent estimate

Let $Q=2^H$, $h\ge\ell_1$ and
$C_H(\rho)=\{(A,B)\in\mathbb Z^2:A\rho+B=0\pmod Q\}$.
If $\rho=M$ is a positive integer, then $(1,-M)$ belongs to this
lattice. Its successive minima satisfy

$$
\lambda_1\le h(1,-M),\qquad \lambda_2\ge Q/M.
$$

Indeed two independent vectors contain one not on the zero line, and
$Q\le|AM+B|\le M h(A,B)$ for that vector. For a reduced rational
$p/q\in\mathbb Z_2$, use $(q,-p)$ and the integer $pA+qB$ to
obtain denominator $\max(|p|,|q|)$ in the second bound.

These inequalities prevent a conclusion uniform over an independently
arbitrary source while all norm data are frozen. They do **not** refute
an estimate for a norm and source jointly constructed from one word.
Replacing the source while freezing the word's exact coefficient norm
need not preserve the hypotheses. The contradiction with this ceiling
is precisely the intended use of
[[theory/g1_tower/L3229_paid_image_contraction/_index|the conditional paid-contraction criterion]].

For an explicit quantifier control let $\tau=\sum_{j\ge3}2^{j!}$,
let $b_n$ be its binary digits, and set
$h_n(A,B)=(1+b_n)|A|+|B|$, $H_n=n$. The norm sequence encodes its
source and is uniformly comparable with $\ell_1$. The source is
irrational because its binary digits have infinitely many ones and
unbounded gaps, so are not eventually periodic. This is a logical
control, not a Collatz construction.

For a fixed norm comparable with $\ell_1$,
$\lambda_2(C_H(\rho))/2^H\to0$ is equivalent to irrationality:
an irrational source has $\lambda_1\to\infty$ (otherwise a fixed
bounded vector would be an exact zero), and the planar minimum product
then gives the conclusion. The rational ceiling gives the converse.
For varying paid norms this equivalence fails: $h_n=2^{H_n}\ell_1$
has normalized cost at least one for every nonzero vector, even at an
irrational source. No strictly stronger problem or strictly weaker
keystone is established by these observations.

Nor does a nonterminating binary expansion suffice: $1/3$ has periodic
digits and exact zero $(3,-1)$. The guard $A$ odd, $3\mid A$,
$3\nmid B$ excludes integer roots but retains this rational zero.

## Certified finite minima and their missing asymptotic input

With $a=\operatorname{Area}\{h\le1\}$ the planar minimum inequalities
read $2\le\lambda_1\lambda_2 a/Q\le4$. Thus
$\lambda_2/Q\to0$ is equivalent to $a\lambda_1\to\infty$.
The latter still needs an actual-source arithmetic lower bound.
Area alone does not provide it. For $h=\ell_1$, source one and
$H\ge1$, the exact minima are $2,Q$; minimization need not balance them.

The executable evidence independently certifies the ten existing
two-free source metrics and all 36 scalar systems at anchors $12,20,40$,
degrees $2,4,8$, lengths $1,2,4,8$. It retains their actual original
cutoff rather than substituting a local index. Euclidean reduction of
the rational coefficient embedding is followed by a complete integer
enumeration: if its two columns have Gram matrix $G$ and both costs
are at most $R$, every better vector $(i,j)$ satisfies
$j^2\le R^2 G_{11}/\det G$. For fixed $j$, the cost in $i$ is convex
piecewise linear; the adjacent integers at a weighted median and their
neighbors cover the minimum and the optimum after excluding the first
minimum's line. The largest certified $|j|$ bound is two.
This is a proof of exhaustiveness for those finite metrics.

| System | $H$ | First gain | Independent gain |
|---|---:|---:|---:|
| P2 degree 2 | 157 | 48.1013 | 46.0256 |
| P2 degree 4 | 481 | 129.6017 | 129.2935 |
| P2 degree 8 | 1633 | 398.4111 | 397.6793 |
| TM degree 1 | 675 | 174.8884 | 173.8634 |
| TM degree 2 | 2378 | 553.9869 | 553.1277 |
| TM degree 3 | 5137 | 1163.4563 | 1161.1327 |
| TM twelve components | 8078 | 1790.6337 | 1790.0824 |
| TM blocks length 2 | 8126 | 1803.9935 | 1803.2717 |
| TM blocks length 3 | 38449 | 8227.6815 | 8227.6164 |
| TM blocks length 4 | 117768 | 24907.1800 | 24906.3671 |

All 46 products lie in $[2,4]$. Among the scalar cases the largest
imbalance is about 5.4284 bits at $(12,8,2)$, and the largest deviation
from the area-centered gain is about 3.5323 bits there. A small-imbalance
observation from ten examples therefore does not extend unchanged.
These are finite certified minima, not a cofinal rate or its impossibility.

## Forced coordinate divisibility

Restrict coefficient parameters to the lattice whose image content is
divisible by $s_2$ away from six. Let its weighted embedding, after the
common original clearing divided by $s_2$, be $T$. In the tested systems
every pair of unweighted coefficient rows is independent. Thus a nonzero
parameter vector has at most one zero coefficient. If $q_i$ is row $i$'s
integer gcd multiplied by its weight and common scale, then

$$
\lambda_1\ge\ell:=\sum_iq_i-\max_iq_i.
$$

The planar second-minimum bound gives $\lambda_2\le4/(a_T\ell)$.
A planar lattice basis exists at the second minimum: choose a primitive
first minimum; if an independent second vector generates a proper
sublattice, a nonzero class in its centered parallelogram has cost at
most $(\lambda_1+\lambda_2)/2\le\lambda_2$ and reduces the index.
It is not on the first line because that first vector is primitive.
Iterate to index one. An odd first-coordinate functional then gives
two independent odd-first-coordinate vectors of cost at most
$2\lambda_2$ by one addition. Dividing odd content preserves precision.
This gives sufficient paid gain

$$
H+\log_2(a_T\ell)-3.
$$

It is negative in all eight tested systems. At $(m,N)=(4,2),(4,4),(6,2)$
it is approximately $-1101.103,-7429.989,-7980.123$, while exact
parameter-lattice independent gains are $383.891,2466.388,2417.715$.
The first-minimum lower bounds are short by about $1484,9895,10396$
bits. Separate coordinate divisors miss the size jointly forced by
all contact equations. A sharper joint bound is unproved, not refuted.

## Area and positive-root exclusion

For the original paid norm let $k=\min_{x\ge1}h(1,-x)$ and
$R=2\sqrt{2^H/a}$. The area estimate supplies a nonzero vector of
cost at most $R$. Excluding every positive integer root by this method
requires $R<k$; positive surplus also requires $R<2^H$.
[[theory/g1_tower/L3962_area_positive_root_barrier/_index|L3962 proves $ak\le4$, making these inequalities incompatible]].
The exact polygon calculation checks all seventeen actual norms and
forty additional weighted norms. The scaled norm $\ell_1/4$ violates
the hypothesis and gives $ak=16$. This obstruction concerns the
particular area-plus-root certificate, not actual-word height arguments.

## Other explicit replacements and post-mortem

Twenty one-free modular block tests take $m=2,4,6,8$ and
$N=1,2,4,6,12$, matching only $S_s\bmod N$. All $N>1$ cases have
negative paid gain. Eleven full-signature one-free cases with
$m=2,4,6$ and $N=2,3,4,6$ also have negative paid gain;
$(6,6)$ has not reached the required multiplicity by position 600,
which is only a finite search limit. At $(4,2),(6,2),(6,3)$ the
paid gains are about $-2568.433,-17512.851,-94194.379$.
The long return spans overwhelm the surviving content in these examples.
The [two-free repair](_index.md) gives positive pairs in many cases,
so these negative columns are not universal upper bounds.

For $A(X)+B(X)F(X)+C(X)F(X)^2$ let $\deg B,\deg C\le m$,
let $A$ cancel through $m$, and impose $2m+1$ further contacts.
Compare the analogous one-free linear form. The 32 tests use both
P2 and TM at $m=1,2,3,4,6,8,10,12$. Substituting
$F=-81(M+1)/16$ and paying each coefficient of $F^j$ by
$(81/8)^j+\sum_{r\le m-k}[X^r]F^j$ gives the full original
polynomial charge after clearing and complete gcd division.

| Source | $m$ | Linear paid gain | Quadratic paid gain |
|---|---:|---:|---:|
| P2 | 4 | 7.674 | -91.860 |
| P2 | 8 | -65.338 | -972.039 |
| P2 | 12 | -295.585 | -3296.622 |
| TM | 4 | 2.531 | -126.893 |
| TM | 8 | -153.019 | -1284.748 |
| TM | 12 | -621.880 | -4437.574 |

Quadratic orders one and two have positive gain; the failure is at
the larger tested orders, not every quadratic direction. All 63
replacement forms retain their full coefficients, charge and exact
original and bank roots; none has a positive integer original root.
The 47 linear forms have no positive rational original root.

The identity $\log2+\log(3/2)=\log3$ is accounting, not a lower
height bound for every direction. Eliminating a real growth constant
between exact normalized orbit identities returns their finite affine
recurrence; it supplies no new real constraint on the original integer.
Real cancellation and full content still need separate estimates.

The useful lesson is to select complete interval content and span jointly,
then control the independent direction using the actual source. The exact
mixed-minor quotient provides the object to estimate. Neither a one-column
failure nor a norm argument with an independently arbitrary source closes
that route. The all-H1 supplier and a cofinal paid bound remain open.
