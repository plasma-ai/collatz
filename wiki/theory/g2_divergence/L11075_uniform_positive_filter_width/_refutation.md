---
name: theory/g2_divergence/L11075_uniform_positive_filter_width/_refutation
title: "Universal width-three positive first-difference filters \u2014 refutation"
desc: "Complete author argument with its hypotheses, contents and scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Universal width-three positive first-difference filters — refutation

***

This establishes [[theory/g2_divergence/L11075_uniform_positive_filter_width/_index|L11075 the stated result]] (author standing).


Take $K=6$, $h=18$ and

$$
y_0=4905304974015985548634528880340565450266203722660970496.
$$

This positive integer is $106\pmod {115}$. Its first 25 normalized
digits are $0000000100010100110111101$, verified by the actual recurrence.
For $w=(11,19,23,21,16,7)$ the values of its consecutive length-six
windows at starting positions $1,\ldots,19$ are

$$
0,7,16,21,23,26,27,28,39,40,41,42,48,51,65,74,78,79,81.
$$

They strictly increase. For the first-difference contact matrix
$\Delta_{n,j}=e_{n-j}-e_{n-j-1}$, every entry of $w^T\Delta$
is therefore positive. If $C\geq0$ were nonzero and $\Delta C=0$,
then $w^T\Delta C>0=0$, a contradiction.
Changing the lag cannot help, because
$1-X^p=(1-X)(1+X+\cdots+X^{p-1})$; a nonnegative lag-$p$ filter
would give a nonnegative lag-one filter at the same total degree.

The analogous width-two assertion also fails. With $K=5$, $h=10$,
take
$y_0=346555993050322616401207176290369536$, again $106\pmod{115}$.
Its 16 digits are $0000001001010110$ and the separator
$w=(3,5,7,6,3)$ gives window values
$0,3,6,7,8,9,10,11,13,14,16$ at positions $1,\ldots,11$.
The same proof excludes every lag.

Both examples are finite positive ordinary sources. They do not replace
the separate 18-digit fixture and do not produce an infinite GE source.
They refute universal finite widths, while selected renewal on one
hypothetical infinite source remains open. Higher differences as in
L11074 repair some tested faces, with their full price retained.
