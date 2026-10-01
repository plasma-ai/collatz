---
name: library/tao_2019_almost_all_orbits/lemma_1_12
desc: |
  Tao Lemma 1.12: exact finite recursion for the Syracuse random-variable distribution, including depth zero.
tags: []
sources:
  - https://arxiv.org/abs/1909.03562v7
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T03:47:21Z
---

# library/tao_2019_almost_all_orbits/lemma_1_12

***

Source: Terence Tao, *Almost all orbits of the Collatz map attain almost
bounded values*, arXiv:1909.03562v7, 16 July 2026. The
[held PDF](tao_2019_almost_all_orbits.pdf) is identified byte-for-byte on the
[source card](_index.md). All page numbers below are both printed and
one-based file pages. The 2022 publisher edition has not been compared.


Write $S_n$ for the source's $\mathbf{Syrac}(\mathbb Z/3^n\mathbb Z)$
and $p_n(x)=\mathbb P(S_n=x)$ for its mass function. These are abbreviations,
not new random variables with a different law. The
[source-object definitions](proposition_1_17.md#source-objects-and-conventions)
record the offset formula, iid geometric inputs and modular reduction in
(1.5), Definition 1.7 and (1.22), on pages 5–6 and 9. The source uses
$\mathbb N=\{0,1,2,\ldots\}$.

## Statement

**Lemma 1.12 (page 10).** For every $n\in\mathbb N$ and every
$x\in\mathbb Z/3^{n+1}\mathbb Z$,

$$
p_{n+1}(x)=
\frac{
\displaystyle\sum_{\substack{1\leq a\leq 2\cdot3^n\\2^a x\equiv1\pmod3}}
2^{-a}\,p_n\!\left(\frac{2^a x-1}{3}\right)
}{1-2^{-2\cdot3^n}}.
$$

The summation variable $a$ is an integer. For each summand the quotient
$(2^a x-1)/3$ is interpreted as an element of $\mathbb Z/3^n\mathbb Z$,
as the statement specifies. The congruence in the summation condition
is modulo $3$, not modulo $3^{n+1}$. Both endpoints of the range for $a$
are included; the denominator has exponent $-2\cdot3^n$.

The range includes $n=0$. The paragraph after the proof on page 10
states the initial law: $S_0$ is $0\pmod1$ with probability one. This
records the source's initial condition; no distribution values have been
recomputed here. The recurrence is exact and has no asymptotic constant.

## Scope, reading coverage and proof pointer

The [[research/g2_divergence/b2/tao_consumption_map_l434/leads/headline_decay_pin/_index|headline_decay_pin
lead]] names this recursion alongside the two analytic propositions. It
specifies the finite distributions used in
[Proposition 1.17](proposition_1_17.md) and
[Proposition 1.14](proposition_1_14.md); extracting the recursion does not
prove their estimates or any class-level import.

**Read status: claims checked; proof not verified.** The statement on
page 10 was compared clause by clause with its image, including $n=0$,
the residue domains, congruence condition, sum range, weights, quotient
and denominator. Its object definitions on pages 5–6 and 9 and the
source-stated initial law on page 10 were checked as statements. This is
an author comparison, not independent acceptance.

The proof follows immediately on page 10. Its text is present on the same
image but was not audited. The numerical examples following it are not
verified computations in this extraction. No new evidence program or
claim tier is supplied.
