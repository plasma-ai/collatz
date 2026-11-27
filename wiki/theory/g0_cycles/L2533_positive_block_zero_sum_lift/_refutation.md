---
name: theory/g0_cycles/L2533_positive_block_zero_sum_lift/_refutation
desc: "A primitive ordinary offset cycle has seven positive blocks and proper zero sums, but no ordinary proper selection."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# theory/g0_cycles/L2533_positive_block_zero_sum_lift/_refutation

***

Let $U=(1,3,1)$, $V=(2,2,1)$ and $W=(1,2,2)$, and take the source
$e=U^5VW$ with offset $b=4779877033$. Its totals are $(21,35)$, and

$$
D=2^{35}-3^{21}=23899385165=5b,\qquad
\rho_e=145022071415.
$$

The starting value $b\rho_e/D=29004414283$ is an odd integer.
The fixed-word carry formula and its rotations give a literal ordinary
cycle. Its minimum and maximum are respectively $17808694607$ and
$47845721033$. The word has primitive period 21; this can be checked
against the proper divisors $1,3,7$ or directly from its phase values.

There are seven positive blocks, and their unit-offset translations
modulo five are $(3,1,4)$. Multiplication by b rescales the translations
by a unit, since $b\equiv3\pmod5$; their zero sums are unchanged.
The total is zero, and the two-block selection VW
is already a proper zero sum. Yet

$$
D_{VW}=2^{10}-3^6=295,\qquad \rho_{VW}=1735,
$$

so its cyclic point has reduced denominator 59 for this offset b.

To check every possible repair by reordering or selecting other blocks,
take lengths $1\le t\le6$, at most five copies of U, and at most one
each of V and W. There are exactly 117 ordered label words. For each,
compute the positive carry $\rho_f$ and test

$$
2^{5t}-3^{3t}\mid b\rho_f.
$$

None passes. Ten choices are zero sums modulo five, representing four
cyclic words, so the failure is not absence of a proper zero sum. The
[[research/g0_cycles/higher_support_literal_descent/evidence/_index|executable finite check]]
enumerates precisely these 117 words and tests their literal cycles.
The finite reduction is exhaustive because the listed multiplicities
and lengths describe every nonempty proper submultiset and every order.

The arithmetic explains the missing information. For each $1\le t\le6$,

$$
\gcd(32^7-27^7,32^t-27^t)=5,
\qquad \gcd(b,32^t-27^t)=1.
$$

These six gcds can also be checked directly. Thus source integrality
and the translation congruence supply only the factor five, leaving
the rest of the selected word's determinant unsupported. The witness
uses an ordinary positive affine source throughout, but has nonunit
forcing; its scope is exactly the statement above.
