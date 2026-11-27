---
name: maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_1
title: "Theorem 1.1 (p. 3): uniform equidistribution of primes with a weak error term"
desc: |
  Maynard's theorem that, for moduli q_1 q_2 with q_1 near Q_1 <=
  x^(1/10-3delta)/(log x)^C and q_2 near Q_2 <= x^(4/10+4delta)(log x)^C, the
  sum over the moduli of the largest discrepancy over all primitive residue
  classes is O_C(delta pi(x) + x(log log x)^2/(log x)^2).
created: 2026-10-08T15:54:55Z
updated: 2026-11-25T12:58:45Z
---

***

**Source.** Theorem 1.1, p. 3, of James Maynard, *Primes in arithmetic
progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1
(15 Jun 2020), published in Mem. Amer. Math. Soc. 306 (2025), no. 1544,
doi:10.1090/memo/1544. Labels and pages are those of the arXiv version named
on the [[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/_index|source card]].

**Read depth.** Claims checked, and proof read only for the inputs it uses:
the statement was read clause by clause on the printed page; the proof
(Section 7, pp. 18-20) was read for structure; and, to find where its constant
becomes ineffective, Definition 1 (p. 8), Lemmas 6.8-6.10 (pp. 13-17), Lemma
10.7 (p. 27), Lemma 11.2 (pp. 30-33), Lemma 11.9 and the proof of Proposition
5.1 (pp. 51-55), and Lemma 14.6 with the proof of Proposition 5.4 (pp. 76-77)
were read, and the whole paper was searched for its uses of the
Siegel-Walfisz condition and of the Bombieri-Vinogradov theorem. The lemmas
the paper cites from other works were not read, except the proof of Part I's
Lemma 10.2 (arXiv v2; cited here as [May1, Lemma 9.2]), read for its
definition of the coefficients $\alpha_d$ and $\beta_d$. Nothing here is
independently reviewed.

## Statement

Notation. $\pi(x;q,a)$ counts the primes $p\le x$ with $p\equiv a\pmod q$, and
$\pi(x)$ counts all primes up to $x$; the implied constant in $\ll_C$ depends
on $C$ only.

**Theorem 1.1** (p. 3). Let $C>0$ be a sufficiently large absolute constant and
$\delta>0$, and let $Q_1\le x^{1/10-3\delta}/(\log x)^C$ and
$Q_2\le x^{4/10+4\delta}(\log x)^C$. Then

$$
\sum_{Q_1\le q_1\le 2Q_1}\ \sum_{Q_2\le q_2\le 2Q_2}\ \sup_{(a,q_1q_2)=1}
\Bigl|\pi(x;q_1q_2,a)-\frac{\pi(x)}{\phi(q_1q_2)}\Bigr|
\ \ll_C\ \delta\,\pi(x)+\frac{x(\log\log x)^2}{(\log x)^2}.
$$

The supremum runs over every residue class coprime to the modulus, chosen
separately for each pair $(q_1,q_2)$, so the moduli reach size about
$x^{1/2+\delta}$ with full uniformity in the residue classes. The paper notes
(p. 3) that by Brun-Titchmarsh the trivial bound for the left side is
$\pi(x)$, so the theorem saves only a factor $O(\delta)$ and says nothing
unless $\delta$ is small. A remark on p. 4 states that the implied constant is
ineffective because of a possible Siegel zero, and that this theorem could be
made effective with explicit constants with more care. The section
Effectivity below gives this card's reading: with no real zero of a Dirichlet
$L$-function in $(1/2,1)$, the implied constant is effectively computable in
principle.

## Proof pointer

Section 7 (pp. 18-20). The weight $\Lambda(n)\mathbf 1_{P^-(n)\ge x^\epsilon}/\log x$
is decomposed by Heath-Brown's identity (Lemma 6.1) with $k=5$. Terms with a
subproduct in a range $\mathcal G$ between about $x^{2/5+6\delta}$ and
$x^{1/2-3\delta}$ are handled by Lemma 6.9 (p. 15), which rests on the Type II
estimate Proposition 5.1 (p. 8). Terms with a subproduct in the short ranges
$\mathcal B$ at either end of $\mathcal G$ are bounded by the sieve majorant
of Lemma 6.8, and the moduli $q_2$ with no divisor in
$[x^{28\delta}(\log x)^{5C},x^{1/100}]$ are counted by a sieve upper bound
and contribute trivially; these two bounds are where the weak error term
comes from. The remaining terms, three smooth factors and one short factor,
are handled through that small divisor of $q_2$ by Lemma 6.10 (p. 15), which
rests on Propositions 5.1 and 5.4; terms with a factor above $x^{3/5}$ go back
to Proposition 5.1.

## Dependencies

Propositions 5.1 (proved in Section 11) and 5.4 (proved in Section 14, using
Deligne's bounds) of the same paper, with the preparatory lemmas of Section 6.

## Effectivity

The proof's one ineffective input is the Siegel-Walfisz condition of
Definition 1 (p. 8), which Proposition 5.1 asks of one factor of each bilinear
sum. The proof of Proposition 5.1 uses the condition once, in the
Barban-Davenport-Halberstam estimate Lemma 10.7 (p. 27), applied in the proof
of Lemma 11.2 (p. 33); the paper notes that the implied constant of Lemma 10.7
depends on the implied constants of the condition. The paper notes (p. 8)
that $1$, the Möbius function and the indicator of the primes satisfy the
condition, and it does not check the condition for each piece of
Heath-Brown's identity that it hands to Proposition 5.1 (Lemma 6.9, p. 15;
the proof of Lemma 6.10, p. 16; and the last step of Section 7, p. 20). Read
here, those pieces are built from the Möbius function, $1$ and $\log$ on
integers without small prime factors and, in the last step of Section 7, from
the bounded coefficients of Lemma 6.2, which Part I (arXiv v2, the proof of
its Lemma 10.2, cited here as [May1, Lemma 9.2]) defines as signed counts of
products of primes, together with a prime below $x^\epsilon$; the paper does
not check the condition for them, and the corpus reads it as resting on the
Siegel-Walfisz theorem for the primes and for the Möbius function. That
theorem is ineffective only through Siegel's theorem, which bounds a possible
real zero near $1$ of the $L$-function of a real Dirichlet character without a
computable constant. In the proof of Lemma 6.10 the group handed on also
carries an arbitrary bounded coefficient; there the condition comes from its
factor $n_3$, an integer of size at least $x^\epsilon$ with no prime factor
below $x^\epsilon$. The other inputs
ask nothing of this kind: Proposition 5.4 rests on Deligne's bounds (p. 10),
the majorant of Lemma 6.8 rests on the divisor-function estimate Lemma 6.4,
and the moduli $q_2$ with no divisor in the window above are counted by a
sieve bound (p. 19).

No Dirichlet $L$-function has a real zero in $(1/2,1)$, by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]].
With that input the Siegel-Walfisz theorem for the primes and for the Möbius
function holds with effectively computable constants, so Lemma 10.7 does too,
and the implied constant of Theorem 1.1 is effectively computable in
principle. No explicit value is computed here. This is the corpus's reading of
the proof, not independently reviewed; it takes the lemmas the paper cites
from other works, not read apart from the definition named above, to contain
no other ineffective step. The Riemann hypothesis for Dirichlet
$L$-functions does not give this theorem
by itself: for one modulus its error term, of order $x^{1/2}(\log x)^2$,
exceeds the main term once the modulus passes about $x^{1/2}/(\log x)^2$, and
the theorem reaches moduli up to $x^{1/2+\delta}$.

## Bears on

- [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|The conditional-routes market under L315]]:
  context only; a possible technique for finding primes in prescribed classes,
  a step in the construction behind the GRH-ARTIN row's prime reservoir, as the
  [[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/_index|source card]]
  says.
