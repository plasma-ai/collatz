---
name: openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/corollary_1_2
title: "Corollary 1.2: primes in progressions with error x^{11/12} log x uniformly for q ≤ x"
desc: |
  The prime number theorem in arithmetic progressions with an absolute
  effective error term x^{11/12} log x, uniform over all moduli q ≤ x, stated
  as a consequence of Theorem 1.1 by the explicit formula and not proved in
  the manuscript, checked at claims level only and unverified here. The
  Riemann hypothesis for Dirichlet L-functions, a theorem, gives the
  error x^{1/2} log x.
created: 2026-10-06T23:57:54Z
updated: 2026-11-25T11:20:18Z
---

***

## Statement

Let $\pi(x;q,a)$ count the primes $p\le x$ with $p\equiv a\pmod q$ and let
$\varphi$ be Euler's totient function. **Corollary 1.2.** For $x\ge2$,

$$
\sup_{\substack{1\le q\le x\\ (a,q)=1}}
\Bigl|\pi(x;q,a)-\frac1{\varphi(q)}\int_2^x\frac{dt}{\log t}\Bigr|
\ll x^{11/12}\log x,
$$

with an absolute and effective implied constant.

The supremum runs over every modulus up to $x$ and every reduced residue
class; the bound is a single power of $x$ with no dependence on $q$. The
manuscript introduces it with "By a standard explicit-formula argument (see
[6, Chapters 19–20]), Theorem 1.1 gives the following quantitative form of
the prime number theorem in arithmetic progressions." (p. 2); reference [6]
is Davenport's *Multiplicative Number Theory*.

**Source.** OpenAI, *The Quasi-Riemann Hypothesis*, OpenAI Math Release
preprint, folder `preprints/The-Quasi-Riemann-Hypothesis-October-5-2026`;
TeX source `paper2.tex`, label `cor:primes-ap` (lines 84--95), PDF p. 2 (the
manuscript's Corollary 1.2). Read in the TeX source. The
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/_index|card]]
records the provenance and attestations.

**Read depth.** Claims checked: the statement was read clause by clause. There
is no proof in the manuscript to read; the deduction from
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/theorem_1_1|Theorem 1.1]]
is referred to the literature and was not checked here. Nothing here is
independently reviewed.

## Proof pointer

None in the manuscript. The named route is the explicit formula for
$\psi(x,\chi)$ as a sum over zeros of $L(s,\chi)$, with every zero confined by
Theorem 1.1 to $\operatorname{Re}s\le11/12$, summed over the characters modulo
$q$ and converted to $\pi(x;q,a)$ by partial summation; the manuscript cites
Davenport's Chapters 19--20 for the argument and supplies neither the
truncation parameters nor the handling of the range $q$ close to $x$.

## What the theorem gives

The Riemann hypothesis for Dirichlet $L$-functions is a theorem, proved by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]],
and the manuscript's named route then gives the corollary with
$x^{1/2}\log x$ in place of $x^{11/12}\log x$:

$$
\sup_{\substack{1\le q\le x\\ (a,q)=1}}
\Bigl|\pi(x;q,a)-\frac1{\varphi(q)}\int_2^x\frac{dt}{\log t}\Bigr|
\ll x^{1/2}\log x
$$

with an absolute implied constant. In a line: for a primitive character
modulo $q\le x$, the truncated explicit formula at height $T=x^{1/2}$ has
error $O(x^{1/2}(\log x)^2)$, and with every nontrivial zero on
$\operatorname{Re}s=1/2$ and $O(\log(q(|t|+2)))$ zeros of height in
$[t,t+1]$ the sum over zeros is
$\ll x^{1/2}\sum_{|\gamma|<T}|\rho|^{-1}\ll x^{1/2}(\log x)^2$; passing to
imprimitive characters costs
$O((\log x)^2)$, averaging over the characters modulo $q$ gives
$\psi(x;q,a)=x/\varphi(q)+O(x^{1/2}(\log x)^2)$, and partial summation turns
that into the display. This is the classical deduction (Davenport's
Chapters 19--20, which the manuscript cites and which was not read here);
[[fan_2025_maximal_order_shifted_prime_divisor_function/grh_divisor_family|Fan and Pollack]]
cite the same bound for $\pi(x;d,1)$, in the range of $d$ they need, as
Montgomery and Vaughan's Corollary 13.8. It is written out here and is not
independently reviewed.

## Dependencies

[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_11_12/theorem_1_1|Theorem 1.1]]
of the manuscript (unverified here) and the explicit formula with the standard
zero-counting estimates for Dirichlet $L$-functions as in Davenport, Chapters
19--20. Neither the deduction nor the external inputs were checked here. That
is the manuscript's route. The corollary's statement does not need it: the
stronger bound of the section above uses the Riemann hypothesis for Dirichlet
$L$-functions, a theorem, and no result of the manuscript.

## Bears on

Context for
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]],
as the source card explains; no lead or claim consumes it.
