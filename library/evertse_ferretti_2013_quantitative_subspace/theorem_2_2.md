---
name: evertse_ferretti_2013_quantitative_subspace/theorem_2_2
title: "Theorem 2.2: printed small-parameter count and conditional union bound"
desc: "The printed single-space conclusion is contradicted; a separate conditional union bound avoids the defective final count simplification."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Theorem 2.2: printed small-parameter count and conditional union bound

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Printed theorem

Assume the complete
[[evertse_ferretti_2013_quantitative_subspace/definitions|common twisted-height hypotheses]],
and write $d=[K:\mathbb Q]$ and
$C_0=\max\{H_{\mathcal L}^{1/R},n^{1/\delta}\}$.
Define $S_Q(K)$ as in
[[evertse_ferretti_2013_quantitative_subspace/proposition_4_4|Proposition 4.4]].
Theorem 2.2 prints a list of proper spaces
$U_1,\ldots,U_{t_1}\subset K^n$ with

$$
t_1\le\delta^{-1}\left((90n)^{nd}
       +3\log\log(3H_{\mathcal L}^{1/R})\right),
$$

followed by the assertion that for every $1\le Q<C_0$ there is one member
$U_i$ containing the whole set $S_Q(K)$. Here $d$ is the field degree,
$n$ the dimension, and $R$ the form-count bound. The domain is $K^n$;
it is not the all-algebraic domain of Theorem 2.1. The lower endpoint
$Q=1$ is included; $Q=C_0$ is excluded.

**The printed single-space conclusion is contradicted.** The rational
example on the Proposition 4.4 page satisfies the hypotheses and gives two
independent points at $Q=2<C_0=16$. This is not a transcription error.
The May 2012 preprint p 11 prints the same wording. No author-issued erratum
has been established by the bounded version comparison.

## The printed count does not follow from the final simplification

The class argument supports a finite union, but its combination on
journal p 530 does not justify that union with the printed $t_1$ bound.
The final strict numerical comparison, after cancelling its common
$3\delta^{-1}\log\log(3H_{\mathcal L}^{1/R})$ term and multiplying
by $\delta$, requires

$$
2\delta+4(80n)^{nd}\log\log(4\sqrt n)<(90n)^{nd}.
$$

This is false for $n=2$, $d=1$, $\delta=1$. These parameters are
admissible with $K=\mathbb Q$, coordinate forms at every place, all
weights zero, $R=2$ and $H_{\mathcal L}=\Delta_{\mathcal L}=1$.
Indeed, $\log 2>2/3$ and

$$
e<1+1+\frac12+\frac16+
       \frac{1/24}{1-1/5}=\frac{87}{32}<\frac{25}{9}.
$$

The logarithm bound follows from the positive series
$\log2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$; the exponential bound sums
the first four terms and bounds the tail by a geometric series. Thus
$\log(4\sqrt2)=(5/2)\log2>5/3>\sqrt e$, giving
$\log\log(4\sqrt2)>1/2$. The left side of the disputed comparison
minus its right side therefore exceeds

$$
2+4\cdot160^2\cdot\frac12-180^2=18802>0.
$$

This refutes the displayed simplification, not a finite-union assertion
with the printed count: an excessive upper estimate is not a lower bound
on the number of spaces needed. The same-count union assertion remains
unresolved here. It is separate from the refuted single-space quantifier.

## A separate conditional finite-union bound

Keep all the common hypotheses (2.4)–(2.10) and definitions
(2.11)–(2.15): a fixed number field $K$ of degree $d$, dimension
$n\ge2$, fixed independent local tuples of $K$-linear forms, their finite
distinct-form set of size $r\le R$, and fixed finitely supported weights
whose sum is zero at every place and whose summed local maxima are at
most one. Let $0<\delta\le1$ be fixed. Assume the class-cover statement
of Lemma 4.3 on p 527, with the norm factors in (4.7), as recorded on the
[[evertse_ferretti_2013_quantitative_subspace/proposition_4_4|conditional interval-union page]].
That lemma's externally cited proof has not been re-derived here.

All logarithms are natural. Put $a=1+\delta/2$, $B=n^{1/\delta}$,
and define the nonnegative integers

$$
N_+=\left\lceil
 \frac{\log(\log C_0/\log B)}{\log a}
 \right\rceil,
\qquad
N_-=\left\lceil
 \frac{\log\bigl(1+\log n/(2\log2)\bigr)}{\log a}
 \right\rceil.
$$

Here $C_0\ge B>1$, so every logarithm is defined and $N_+=0$ when
$C_0=B$; also $N_-\ge1$. Under the stated class-lemma premise there is
a fixed list of proper $K$-linear spaces $V_1,\ldots,V_t\subset K^n$
such that

$$
\bigcup_{1\le Q<C_0}S_Q(K)\subseteq\bigcup_{i=1}^tV_i,
\qquad
t\le N_++(80n)^{nd}N_-.
$$

This is an author-recorded conditional derivation, not the printed
Theorem 2.2, a published erratum, or an independently accepted replacement.
The selected space may depend on both the point and $Q$. The bound applies
to $K$-points, includes $Q=1$, excludes $Q=C_0$, and makes no claim for
points of unbounded algebraic degree. No coefficient-height or effective
last-height bound for the covering spaces is supplied.

### Interval inputs

Write $H_Q=H_{\mathcal L,c,Q}$ and $D_0=\Delta_{\mathcal L}^{1/n}$.
For $Q\ge A\ge1$, the local maxima
$\theta_v=\max_i c_{iv}\ge0$ have sum at most one. Comparing the local
factors gives

$$
H_A(x)\le (Q/A)^{\sum_v\theta_v}H_Q(x)
          \le(Q/A)H_Q(x).
$$

For $A\ge B$ and $A\le Q<A^a$, a point of $S_Q(K)$ consequently
satisfies $H_A(x)<D_0A^{-\delta/2}$: use
$Q^{-\delta}\le A^{-\delta}$ and $Q/A<A^{\delta/2}$.
For any $n$ such $K$-points, the local determinant estimates in the proof
of Proposition 4.2, pp 526–527, yield

$$
\prod_{v\in M_K}\|\det(x_1,\ldots,x_n)\|_v
 \le\Delta_{\mathcal L}^{-1}n^{n/2}
          \prod_{j=1}^n H_A(x_j)
 <n^{n/2}A^{-n\delta/2}\le1.
$$

The factor $n^{n/2}$ comes from Hadamard's inequality at the infinite
places, with normalized archimedean degrees summing to one; finite places
use the ultrametric inequality. Local weight sums vanish, cancelling the
twists in each determinant. The product formula forces every such
determinant to vanish, so their $K$-span is proper. This proves the needed
$K$-point specialization of the upper-interval input without a descent
from algebraic points.

For $A\ge1$ and $A\le Q<2A^a$, the same comparison instead gives
$H_A(x)<2D_0A^{-\delta/2}$. The conditional class argument on the
Proposition 4.4 page covers all these points by at most $(80n)^{nd}$
proper $K$-spaces, fixed for the whole interval. In that argument
Lemma 4.3 is used with $M=2^n$ at each infinite place. If there are
$r_\infty\le d$ such places, its combined class count is at most
$((20n)^n2^{2n})^{r_\infty}\le(80n)^{nd}$. Within each class the
norm-weighted determinant estimate gives a product strictly less than
$2^{-n}(2A^{-\delta/2})^n=A^{-n\delta/2}\le1$.
The product formula again gives a proper span. This retains the norm
factors in (4.7), rather than the stronger, incomplete display (4.9).

### Counting the intervals

For the upper range put $B_j=B^{a^j}$ for $j\ge0$. The definition of
$N_+$ gives $B_{N_+}\ge C_0$. Thus the $N_+$ intervals
$[B_j,B_{j+1})$, $0\le j<N_+$, cover $[B,C_0)$; each uses the
one-space input. There are none when $C_0=B$.

For the lower range put $A_0=1$ and $A_{k+1}=2A_k^a$. Directly,

$$
\log A_k=\frac{2\log2}{\delta}(a^k-1),
\qquad
A_k\ge B\quad\Longleftrightarrow\quad
a^k\ge1+\frac{\log n}{2\log2}.
$$

Hence $A_{N_-}\ge B$, and the $N_-$ intervals
$[A_k,A_{k+1})$, $0\le k<N_-$, cover $[1,B)$; each costs at most
$(80n)^{nd}$ spaces. Combining the two fixed lists proves the stated
bound. Shared endpoints belong to the next interval. Equality of a final
endpoint with $B$ or $C_0$ requires no extra interval, since the target
ranges are half-open. Zero is contained in every resulting linear space.

The source's expressions $1+\lfloor\cdot\rfloor$ in (4.10)–(4.11)
can add one interval at logarithmic equality; they can serve as safe
overcounts, but are not always the minimal integers characterized just
before those displays. The ceiling counts here resolve that endpoint
distinction. For example, $n=2$, $\delta=1$, $H_{\mathcal L}=1$ gives
$N_+=0$, $N_-=1$. At $n=3$, $d=1$, $\delta=1$,
$H_{\mathcal L}=1$, the bound is $2\cdot240^3=27648000$, whereas
the printed expression is $270^3+3\log\log3<19683003$.
Thus retaining exact interval counts does not itself recover the smaller
printed constant. Neither count is asserted optimal.

A consumer may use a separately justified elementary finite-box cover
for its own rational system, as in the
[[evertse_ferretti_2013_quantitative_subspace/consumer_interfaces|growing-burst interface]].
That argument does not depend on either count here and gives no extension
to arbitrary algebraic points or subexponential dimension control.

## Coverage and dependencies

**Read status: printed statement checked; single-space conclusion refuted,
same-count union unresolved; replacement bound conditional and
author-recorded. Source proof not verified.** The journal statement p 521
(file 9), definitions (2.1)–(2.15) on pp 518–520 (files 6–8), the gap and
class arguments on pp 525–528 (files 13–16), and the proof of Theorem 2.2
on pp 529–530 (files 17–18) were compared on images at those scopes.
The local determinant and interval derivation above is an author check,
conditional on the stated Lemma 4.3, whose external proof is not covered.
It does not inherit independent coverage of an earlier extraction.
May 2012 preprint p 11 was checked for the same statement wording, not
whole-version equivalence or the validity of its count derivation. The
[[evertse_ferretti_2013_quantitative_subspace/theorem_2_1|large-Q theorem]]
uses a different deduction; no defect in it follows from these findings.
