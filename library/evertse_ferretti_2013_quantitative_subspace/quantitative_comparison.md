---
name: evertse_ferretti_2013_quantitative_subspace/quantitative_comparison
title: "Quantitative Subspace Theorems: parameters and reading route"
desc: "A comparison of the selected 2002 preprint and 2013 journal bounds, preserving normalization, quantifier and effectivity limits."
tags: []
sources: []
created: 2026-10-27T17:40:07Z
updated: 2026-12-09T06:13:11Z
---

# Quantitative Subspace Theorems: parameters and reading route

***

This is a guide to the canonical statements, not an additional theorem.
Every row requires the full hypotheses on its linked result page. ES means
the 105-page Evertse–Schlickewei author preprint associated with the 2002
publication; its journal version is held, and of it only the statement of
Theorem 2.1 (printed p 27) has been compared, agreeing in (2.14)–(2.18).
EF means Evertse–Ferretti's 2013 journal edition, printed pp 513–590. ES printed pages equal file pages;
EF printed page $p$ is file page $p-512$. All checks described here are
author statement comparisons, not verification of the source proofs.

Start with the two definitions pages. Then choose a twisted-height theorem
for fixed weights, a simultaneous-inequality theorem for fixed local
exponents, or a product theorem when only the product is controlled.
These are different inputs. The
[[evertse_ferretti_2013_quantitative_subspace/consumer_interfaces|consumer interface map]]
explains which use is actual and which still needs an application estimate.

## Conventions that cannot be merged

| Parameter or object | ES preprint | EF journal |
| --- | --- | --- |
| Definitions | [[evertse_schlickewei_2002_quantitative_absolute_subspace/definitions\|Normalized values and Euclidean heights]], pp 2,5–10 | [[evertse_ferretti_2013_quantitative_subspace/definitions\|Normalized values and sup heights]], pp 513,518–520,523,534–536 |
| Dimension and form count | Dimension $n\ge2$; rank-$n$ family of $r$ forms, with repetitions allowed | Dimension $n\ge2$; $r$ distinct forms and a real bound $R\ge r$ |
| Twisted height | Divides each local maximum by the local determinant to power $1/n$ | No determinant division in the height; the smallness test has factor $\Delta_{\mathcal L}^{1/n}$ |
| Weights | Finite support, global sum zero, sum of local maxima at most one | Finite support, sum zero at **each place**, sum of local maxima at most one |
| Ordinary height | $H_2$: Euclidean at archimedean places, sup at finite places | $H$: sup at every place; $H_2$ is separately used for subspace height |
| Coefficients in absolute inequalities | Section 3 uses projective coefficient fields and $H_2(L)$; Section 20 also requires a coefficient equal to one | Actual coefficient fields and inhomogeneous height $H^*(L)=H(1,\text{coefficients})$ |
| Degree parameter | $D$ bounds each form's field degree over the base field | Same individual-degree role, with actual rather than projective coefficients |

For identical local forms and weights admissible in both setups, the two
twisted heights differ by the global determinant factor
$\Delta_{\mathcal L}^{1/n}$. This identity does not equate their weight
hypotheses, form counts, cutoff exponents or editions. For a primitive
rational integer vector, $H=\max_i|x_i|$ and
$H\le H_2\le\sqrt n H$. That norm comparison alone does not transfer
an entire normalized system without changing its local inequalities.

Here $n$ is linear-algebra dimension, not the rank of a multiplicative
group. The latter belongs to the distinct
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|three-author ESS solution-count theorem]].
Neither its count nor a height theorem of another source is silently
inserted into the two-author quantitative statements below.
In particular, the full product group of rational $\{2,3\}$-units in
$n$ coordinates has multiplicative rank $2n$, not $2$: each coordinate
has independent powers of both primes. An application using a smaller
subgroup must establish its actual rank and keep one common equation and
group before applying a solution count.

## Counts and cutoffs

All logarithms in this table have the source's natural-log convention.
$\mathcal H$ and $H_{\mathcal L}$ are the respective determinant heights;
the coefficient bounds $H$ and $H^*$ are different objects. Put
$d_K=[K:\mathbb Q]$ to avoid confusing field degree with dimension.
The symbol $s$ denotes the number of places in the finite set $S$.

| Canonical result and location | Parameter range and cutoff | Explicit number bound | Exact kind of conclusion |
| --- | --- | --- | --- |
| [[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_2_1\|ES Theorem 2.1]], pp 7–8 | $0<\delta\le1$; $Q>\max\{\mathcal H^{1/\binom rn},n^{2/\delta}\}$ | $4^{(n+8)^2}\delta^{-n-4}\log(2r)\log\log(2r)$ | One member of a fixed list contains all small algebraic points at each $Q$ |
| [[evertse_schlickewei_2002_quantitative_absolute_subspace/corollary_2_2\|ES Corollary 2.2]], p 8 | Same cutoff; maximum over all conjugates over $E\subseteq K$ | Same bound | Same quantifier, with spaces defined over $E$ |
| [[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1\|ES Theorem 20.1]], pp 90–91 | $0<\delta\le1$; $H_2(x)>\max\{H,n^{2n/\delta}\}$ | $2^{3(n+8)^2}\delta^{-n-4}\log(4rD)\log\log(4rD)$ | A union covers the fixed simultaneous system |
| [[evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_3_1\|ES Theorem 3.1]], pp 10–11 | $0<\delta<1$; $H_2(x)>\max\{n^{4n/\delta},H\}$ | $(3n)^{2ns}2^{3(n+9)^2}\delta^{-ns-n-4}\log(4D)\log\log(4D)$ | A union covers the product inequality |
| [[evertse_ferretti_2013_quantitative_subspace/theorem_2_1\|EF Theorem 2.1]], p 520 | $0<\delta\le1$; $Q\ge C_0=\max\{H_{\mathcal L}^{1/R},n^{1/\delta}\}$ | $10^6 2^{2n}n^{10}\delta^{-3}\log(3\delta^{-1}R)\log(\delta^{-1}\log(3R))$ | One member of a fixed list contains all small algebraic points at each $Q$ |
| [[evertse_ferretti_2013_quantitative_subspace/theorem_2_2\|EF Theorem 2.2]], p 521 | $1\le Q<C_0$; points in $K^n$ only | Printed: $\delta^{-1}((90n)^{nd_K}+3\log\log(3H_{\mathcal L}^{1/R}))$ | Single-space quantifier contradicted; union with this same count unresolved |
| [[evertse_ferretti_2013_quantitative_subspace/proposition_4_4\|EF Proposition 4.4]], pp 527–528 | $A\ge1$; $A\le Q<2A^{1+\delta/2}$; points in $K^n$ | $(80n)^{nd_K}$ | Same single-space defect; class argument supports a union, subject to its stated dependencies |
| [[evertse_ferretti_2013_quantitative_subspace/theorem_3_1\|EF Theorem 3.1]], pp 523–524 | $0<\varepsilon\le1$; $H(x)\ge C_1=\max\{(H^*)^{1/(3RD)},n^{n/\varepsilon}\}$ | $10^9 2^{2n}n^{14}\varepsilon^{-3}\log(3\varepsilon^{-1}RD)\log(\varepsilon^{-1}\log(3RD))$ | A union covers the fixed simultaneous system |
| [[evertse_ferretti_2013_quantitative_subspace/corollary_3_2\|EF Corollary 3.2]], p 524 | $0<\varepsilon\le1$; printed $H(x)\ge H_0$, numerical cutoff unresolved here | $(9n^2\varepsilon^{-1})^{ns}10^{10}2^{2n}n^{15}\varepsilon^{-3}\log(3\varepsilon^{-1}D)\log(\varepsilon^{-1}\log(3D))$ | Printed product count only; **partial coverage**, not a complete numerical premise |

The simultaneous systems impose their own exponent conditions. ES requires
total exponent at most $-n-\delta$ and sum of local maxima at most $n$;
individual exponents may be positive. EF requires every exponent nonpositive
and total exactly $-n-\varepsilon$. A small total product does not specify
one fixed admissible exponent system across a sequence of points.

The small-$Q$ qualification is not an OCR repair: both the journal and the
May 3, 2012 author preprint print the stronger quantifier. The explicit
rational witness and the conditional interval-union argument are on the
Proposition 4.4 page. A separate defect in the final numerical simplification
on journal p 530 leaves a union with Theorem 2.2's printed count unresolved;
failure of that estimate does not refute the same-count union assertion.
The canonical Theorem 2.2 page gives a distinct author-recorded bound
$N_++(80n)^{nd_K}N_-$, with the interval counts $N_+,N_-$ defined there,
conditional on the stated class-cover lemma. It is not the printed bound
or an independently accepted replacement. No published correction or defect
in the large-$Q$ theorem is asserted. The unresolved $H_0$ in Corollary 3.2 is separate:
the identification in the simultaneous proof does not by itself check the
product reduction's losses.

## Interval bounds and exceptional spaces

| Canonical result | Number of intervals | Width exponent | What is not located |
| --- | --- | --- | --- |
| [[evertse_ferretti_2013_quantitative_subspace/theorem_2_3\|EF Theorem 2.3]], pp 521–522 | $\lfloor10^5 2^{2n}n^{10}\delta^{-2}\log(3\delta^{-1}R)\rfloor$ | $\omega_0=\delta^{-1}\log(3R)$ | Endpoints $Q_j\ge C_0$ of $[Q_j,Q_j^{\omega_0})$ |
| [[evertse_ferretti_2013_quantitative_subspace/theorem_3_3\|EF Theorem 3.3]], pp 524–525 | $\lfloor10^8 2^{2n}n^{14}\varepsilon^{-2}\log(3\varepsilon^{-1}RD)\rfloor$ | $\omega_1=3n\varepsilon^{-1}\log(3RD)$ | Endpoints $H_j\ge C_1$ of $[H_j,H_j^{\omega_1})$ |

Each result also allows the initial range below its cutoff and exempts a
distinguished proper space. In the twisted theorem that space is defined
by the weight-maximizing rule on its canonical page and satisfies
$H_2(T)\le(\max_{v,i}H_2(L_i^{(v)}))^{4^n}$ (p 522; Proposition 17.5,
p 579). This is a bound for that space, not all spaces in a covering list.
Computing the distinguished space does not compute the unknown interval
locations or eliminate its points. A bounded number of exceptional spaces
is not an effective last height for solutions.

## When the dimension grows

For fixed saving and a form count growing at most polynomially in $n$,
the displayed ES parametric bound has logarithm of order $n^2$, whereas
the displayed EF large-$Q$ bound has logarithm of order $n$. These are
growth rates of the published **upper bounds**, not lower bounds for the
number of spaces actually needed. The latter bound still does not furnish
an $\exp(o(n))$ count. In the small-$Q$ range, the printed expression
contains $(90n)^{nd_K}$ but is not established here as a union bound.
The separate conditional union bound contains $(80n)^{nd_K}N_-$ and
also supplies no subexponential dimension estimate. These expressions
give no lower bound on the number of spaces actually needed. The product
bound adds a factor growing as a power of $n$ with exponent proportional
to $ns$.

A proposed uniform application must specify $n,R,D,s,\delta$ or
$\varepsilon$, the determinant and coefficient heights, and the conversion
from its actual product to the relevant system. Shrinking the saving,
increasing the field degree or enlarging the place set changes the cost.
The substitution in EF's simultaneous proof is
$\delta=\varepsilon/(n+\varepsilon)$,
$Q=H(x)^{1+\varepsilon/n}$, not $\delta=\varepsilon$.
Reapplying a theorem after changing forms, weights or dimension gives new
exceptional spaces. Neither the count nor the interval theorem supplies
a bound for the constants introduced by an application's successive
restriction to those spaces.

The abstract theorems are independent of the sign of a Collatz offset or
the choice of multiplier. A native $3x+1$ separation must therefore enter
through the consumer's actual forms, positive integer identities, source
costs, nonvanishing and treatment of exceptions. Those obligations are
not consequences of these numerical source bounds.
