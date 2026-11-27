---
name: theory/models_computation/burst_compression/L11439_repetition_source_bounds/_proof
title: Proof of L11439
desc: "Exact argument and limitations for repetition bounds for fixed positive sources."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11439

***

Use [[theory/models_computation/burst_compression/L11438_integer_span_consumer/_index|L11438]]
for the centered source bound. Equal future offset words of length
$\kappa$ give, by iterating the integral recurrence,

$$A^\kappa(x_m-x_{m'})=B^\kappa(x_{m+\kappa}-x_{m'+\kappa}).$$

Coprimality implies $B^\kappa\mid x_m-x_{m'}$.
Positivity, $A>B$, and positive offsets make $x_m$ strictly increasing.
Thus $x_m>x_m-x_{m'}\ge B^\kappa$ while
$x_m<\Gamma(A/B)^m$. Taking logarithms proves the stated bound.
If no repeat exists, set the first-repeat function to infinity.
The fixed $\log\Gamma$ disappears after division by $\kappa$.

If $p_u(\kappa)$ denotes the number of length-$\kappa$ factors of the
fixed infinite word, pigeonhole on positions $0,\ldots,p_u(\kappa)$
gives $r_u(\kappa)\le p_u(\kappa)$. Thus an asymptotic linear factor
complexity constant below $\log B/\log(A/B)$ is impossible.
In particular an eventually periodic word is excluded. For the three
literal shortcut languages, the constants are respectively

$$\frac7{5\log_2 3-7},\qquad
\frac3{2\log_2 3-3},\qquad
\frac{11}{7\log_2 3-11},$$

approximately $7.569,17.655,116.10$. The digit data are $(A,B,c)=$
$(243,128,287\text{ or }251)$, $(9,8,5\text{ or }7)$, and
$(2187,2048,2363\text{ or }2491)$; the evidence recomputes the six
literal parity words.

For the second assertion use the exact variables of
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467]]:

$$b_{j+1}=\frac{3^{2m_j+3}}{2^{3m_j+4}}b_j-1,
\qquad v_2(b_j)=3m_j+4,\quad m_j\ge1.$$

Write $L(w)=\sum_{m\in w}(3m+4)$ and $A(w)=\prod_{m\in w}3^{2m+3}$.
A repeated word gives $2^{L(w)}b_{J+\kappa}=A(w)b_J-C(w)$
with the same integer $C(w)$ at both occurrences. The terminal variables
are even by their exact valuations. Hence $b_J$ and $b_{J'}$ lie in the
same residue class modulo $2^{L(w)+1}$, because $A(w)$ is odd.

Each $b_j\ge128$, and every multiplier is at least $243/128$.
Therefore $b_{j+1}>b_j>0$. Also
$b_J<b_0\prod_{j<J}3^{2m_j+3}/2^{3m_j+4}$ for $J>0$.
Combining strict positivity of the earlier variable with the residue
separation gives

$$2^{L(w)+1}<b_J<b_0\,2^{\sum_{j<J}g(m_j)},\qquad
 g(m)=(2m+3)\log_2 3-(3m+4),$$

which proves the inequality. If $m_j\le\mu$, then $g$ is increasing,
$L(w)\ge7\kappa$, and a repeat requires
$J>(7\kappa+1-\log_2b_0)/g(\mu)$.
This is a partial exclusion of bounded schedules, not exclusion of every
bounded schedule. A family with sources increasing with word length
satisfies no fixed-source conclusion. Cycles do not satisfy this positive,
strictly increasing guarded schedule.
