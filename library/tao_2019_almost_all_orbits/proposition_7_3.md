---
name: tao_2019_almost_all_orbits/proposition_7_3
desc: "Tao Proposition 7.3 bounds the positive white-point expectation by every inverse power, uniformly in depth and primitive frequency."
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: '2026-10-24T22:56:41Z'
updated: '2026-10-24T22:56:41Z'
---

# tao_2019_almost_all_orbits/proposition_7_3

***

Source: Terence Tao, Almost all orbits of the Collatz map attain almost
bounded values, arXiv:1909.03562v7, identified on the [source card](_index.md).
Page numbers are printed and one-based file pages.

## Positive majorant

For $n\geq1$ and $\xi$ prime to three modulo $3^n$, let $b_j$ be
independent with $\Pr(b_j=b)=(b-1)2^{-b}$ for $b\geq2$, and put
$B_j=b_1+\cdots+b_j$. Fix the sufficiently small positive constant
$\varepsilon$ used in Section 7. Define the centered phase

$$\theta(j,l)=
 \left\{\frac{\xi3^{2j-2}(2^{1-l}\bmod3^n)}{3^n}\right\}
 \in(-1/2,1/2].$$

A point is white when $|\theta(j,l)|>\varepsilon$.
Proposition 7.3, page 35, display (7.10), states that for every
fixed $A>0$,

$$\mathbb E\exp\left(-\varepsilon^3
  \#\{1\leq j\leq\lfloor n/2\rfloor:
      b_j=3,\ (j,B_j)\text{ is white}\}\right)
 \leq C_A n^{-A}.$$

The constant is uniform in $n,\xi$; Section 7 on page 33 specifies
this uniformity. The small constant $\varepsilon$ is fixed as in
the source argument. No explicit numerical $C_A$ is given.

The conditional pair factor on page 34, display (7.4), averages over
the two geometric letters with their sum fixed. For sum three,
Lemma 7.2 on page 35 gives the white-point contraction. This yields
the positive majorant before Proposition 7.3 is applied.

## Consumption and reading scope

[[../wiki/theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|L1174 uses this positive estimate to retain a total-size phase]]
and proves the extra conditioning argument. Exact size fixes the
phase after conditioning on all pair sums, including an unpaired
last letter when needed. The extracted source statement itself is
the untwisted positive bound above.

Read status: **claims checked; proof not verified** for Proposition
7.3. Page images 33-35 were checked for the frequency and probability
domains, uniformity, paired conditioning, centered phase, white-point
definition, and display (7.10). The proof of Proposition 7.3 later in
Section 7 was not reconstructed or independently reviewed here.
This does not extend the independent source-fidelity assessment of
the other selected statements.
