---
name: adamczewski_bell_2017_mahler_functions/theorem_1_3
desc: |
  Characteristic-zero series that are Mahler in two independent bases are rational.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T10:55:59Z
---

# adamczewski_bell_2017_mahler_functions/theorem_1_3

***

Source: [[adamczewski_bell_2017_mahler_functions/_index|Adamczewski–Bell (2017)]],
Theorem 1.3, published p. 1306; Definition 1.1 on p. 1303.
Read status: **claims checked**; proofs not verified.

Let $K$ be a field of characteristic zero, and let $k,\ell\ge2$ be integers
such that $k^a\ne\ell^b$ for all positive integers $a,b$. For $F(z)\in K[\![z]\!]$,

$$
F\text{ is both }k\text{-Mahler and }\ell\text{-Mahler}
\quad\Longleftrightarrow\quad F\in K(z).
$$

The source's $k$-Mahler convention is the existence of polynomials
$Q,P_0,\ldots,P_d\in K[z]$, not all zero, for which

$$
Q(z)+\sum_{i=0}^{d}P_i(z)F(z^{k^i})=0.
$$

The equation is an identity of formal series, and the analogous identity for
$\ell$ must concern this very same $F$. No convergence or evaluation point is
part of this theorem. The print's theorem calls $k$ and $\ell$ two
multiplicatively independent positive integers; its independence convention
(p. 1306) is stated for integers larger than 1, and Definition 1.1 takes
$k\ge2$, which is the range written above.

This can disqualify a proposed nonrational function possessing two exact
finite Mahler grammars. Distinct functions encoding the same orbit, or equal
special values of different functions, do not meet the simultaneous-equations
hypothesis. Rationality of the function does not identify the arithmetic
nature of a Collatz starting point without an additional bridge. The paper
notes that its proof ultimately uses Cobham's theorem; no proof reconstruction
or independent verification is recorded here.
