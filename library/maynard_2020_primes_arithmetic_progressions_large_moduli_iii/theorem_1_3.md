---
name: maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_3
title: "Theorem 1.3 (p. 4): a minorant for the primes equidistributed to moduli past root x"
desc: |
  Maynard's theorem that for delta > 0 sufficiently small there is a minorant
  rho of the prime indicator with sum up to x at least pi(x)/8 that is
  equidistributed with error O(x/(log x)^A), uniformly over primitive residue
  classes, on average over moduli q_1 q_2 with q_1 <= Q_1 in [x^(2/5+5delta),
  x^(3/7)] and q_2 <= x^(1/2+delta)/Q_1.
created: 2026-10-08T15:54:55Z
updated: 2026-11-25T12:58:45Z
---

***

**Source.** Theorem 1.3, p. 4, of James Maynard, *Primes in arithmetic
progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1
(15 Jun 2020), published in Mem. Amer. Math. Soc. 306 (2025), no. 1544,
doi:10.1090/memo/1544. Labels and pages are those of the arXiv version named
on the [[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/_index|source card]].

**Read depth.** Claims checked, and proof read only for the inputs it uses:
the statement was read clause by clause on the printed page; the proof
(Section 9, pp. 21-25) was read for structure; and, to find where its constant
becomes ineffective, Definition 1 (p. 8), Lemma 6.8 (pp. 13-14), Lemma 10.7
(p. 27), Lemma 11.2 (pp. 30-33), and Lemma 11.9 with the proof of
Proposition 5.1 (pp. 51-55) were read, and the whole paper was searched for
its uses of the Siegel-Walfisz condition and of the Bombieri-Vinogradov
theorem. The lemmas the paper cites from other works were not read, except
the proof of Part I's Lemma 10.2 (arXiv v2; cited here as [May1, Lemma 9.2]),
read for its definition of the coefficients $\alpha_d$ and $\beta_d$. Nothing
here is independently reviewed.

## Statement

**Theorem 1.3** (p. 4). Let $\delta>0$ be sufficiently small. Then there is a
function $\rho:\mathbb N\to\mathbb R$ such that:

1. $\rho$ is a minorant for the primes: $\rho(n)\le 1$ if $n$ is prime and
   $\rho(n)\le 0$ otherwise;
2. $\sum_{n\le x}\rho(n)\ge \pi(x)/8$;
3. for any $Q_1\in[x^{2/5+5\delta},x^{3/7}]$, $Q_2=x^{1/2+\delta}/Q_1$ and $A>0$,

$$
\sum_{q_1\le Q_1}\ \sum_{q_2\le Q_2}\ \sup_{(a,q_1q_2)=1}
\Bigl|\sum_{\substack{n\le x\ n\equiv a\ (\mathrm{mod}\ q_1q_2)}}\rho(n)
-\frac{1}{\phi(q_1q_2)}\sum_{\substack{n\le x\ (n,q_1q_2)=1}}\rho(n)\Bigr|
\ \ll_{\delta,A}\ \frac{x}{(\log x)^A}.
$$

The residue class is fully uniform here, chosen separately for each pair
$(q_1,q_2)$. The paper gives no explicit value for how small $\delta$ must be
(p. 4). A remark on p. 4 states that the implied constant is ineffective
because of a possible Siegel zero, and that the error term could be improved
to $O(x^{1-\epsilon})$ and made effective if a small set of bad moduli were
excluded. The section Effectivity below gives this card's reading: with no
real zero of a Dirichlet $L$-function in $(1/2,1)$, the implied constant is
effectively computable in principle.

## Proof pointer

Section 9 (pp. 21-25). Working with $n\sim x$, the indicator of the primes is
decomposed by Harman's sieve; components with a factor in a range $\mathcal G$
are equidistributed by Proposition 5.1 (p. 8), short logarithmic ranges
$\mathcal B$ contribute negligibly, and the components that cannot be handled
are dropped, which keeps $\rho$ a minorant. Bounding the Buchstab function
by $1$ in the resulting integrals gives
$\sum_{n\sim x}\rho(n)\ge\frac18\sum_{p\sim x}1$ for $x$ large and $\delta$
small (p. 25).

## Dependencies

Proposition 5.1 of the same paper (p. 8, proved in Section 11), with the
sieve lemmas of Section 6.

## Effectivity

The proof's one ineffective input is the Siegel-Walfisz condition of
Definition 1 (p. 8), which Proposition 5.1 asks of one factor of each bilinear
sum. The proof of Proposition 5.1 uses the condition once, in the
Barban-Davenport-Halberstam estimate Lemma 10.7 (p. 27), applied in the proof
of Lemma 11.2 (p. 33); the paper notes that the implied constant of Lemma 10.7
depends on the implied constants of the condition. The paper notes (p. 8)
that $1$, the Möbius function and the indicator of the primes satisfy the
condition, and it does not check the condition for each component of
Harman's sieve with a factor in $\mathcal G$ that it hands to Proposition 5.1
(p. 23). Read here, those components are built from primes, integers without
small prime factors and the bounded sieve coefficients of Lemma 6.2, which
Part I (arXiv v2, the proof of its Lemma 10.2, cited here as
[May1, Lemma 9.2]) defines as signed counts of products of primes, so the
condition for them rests on the Siegel-Walfisz theorem for the primes. That
theorem is ineffective only through Siegel's theorem, which bounds a possible
real zero near $1$ of the $L$-function of a real Dirichlet character without
a computable constant. The other parts ask nothing of this kind: the trivial
components are counted directly in progressions (p. 24), the majorant of
Lemma 6.8 rests on the divisor-function estimate Lemma 6.4, and the lower
bound $\sum_{n\sim x}\rho(n)\ge\frac18\sum_{p\sim x}1$ comes from the prime
number theorem and Lemmas 6.5 and 6.8 (pp. 24-25). The paper says (p. 4)
that an explicit bound for how small $\delta$ must be could be given with
more effort.

No Dirichlet $L$-function has a real zero in $(1/2,1)$, by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]].
With that input the Siegel-Walfisz theorem for the primes holds with an
effectively computable constant, so Lemma 10.7 does too, and the implied
constant in the third claim of Theorem 1.3, for each $A$ and $\delta$, is
effectively computable in principle. No explicit value is computed here. This
is the corpus's reading of the proof, not independently reviewed; it takes the
lemmas the paper cites from other works, not read apart from the definition
named above, to contain no other ineffective step. The Riemann hypothesis
for Dirichlet $L$-functions does not give this theorem by itself: for one
modulus its error term, of order $x^{1/2}(\log x)^2$, exceeds the main term
once the modulus passes about $x^{1/2}/(\log x)^2$, and the theorem reaches
moduli up to $x^{1/2+\delta}$.

## Bears on

- [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|The conditional-routes market under L315]]:
  context only; a possible technique for finding primes in prescribed classes,
  a step in the construction behind the GRH-ARTIN row's prime reservoir, as the
  [[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/_index|source card]]
  says.
