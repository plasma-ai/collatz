---
name: maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_2
title: "Theorem 1.2 (p. 3): almost uniform equidistribution of primes to three-factor moduli"
desc: |
  Maynard's theorem that for 0 < delta < 1/1000 and Q_1 Q_2 Q_3 = x^(1/2+delta)
  in a stated range, primes are equidistributed with error O(x/(log x)^A) on
  average over moduli q_1 q_2 q_3, uniformly over residue classes whose class
  modulo q_1 q_2 does not depend on q_3.
created: 2026-10-08T15:54:55Z
updated: 2026-11-25T12:50:45Z
---

***

**Source.** Theorem 1.2, p. 3, of James Maynard, *Primes in arithmetic
progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250v1
(15 Jun 2020), published in Mem. Amer. Math. Soc. 306 (2025), no. 1544,
doi:10.1090/memo/1544. Labels and pages are those of the arXiv version named
on the [[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/_index|source card]].

**Read depth.** Claims checked, and proof read only for the inputs it uses:
the statement was read clause by clause on the printed page; the proof
(Section 8, pp. 20-21) was read for structure; and, to find where its constant
becomes ineffective, Definition 1 (p. 8), Lemma 6.11 (p. 17), Lemma 10.7
(p. 27), Lemma 11.2 (pp. 30-33), Lemma 12.3 and the proof of Proposition 5.2
(pp. 59-61), Lemma 13.2 and the proof of Proposition 5.3 (pp. 65-68), and
Lemma 14.6 with the proof of Proposition 5.4 (pp. 76-77) were read, and the
whole paper was searched for its uses of the Siegel-Walfisz condition and of
the Bombieri-Vinogradov theorem. The lemmas the paper cites from other works
were not read. Nothing here is independently reviewed.

## Statement

**Theorem 1.2** (p. 3). Let $0<\delta<1/1000$, $A>0$, and let
$Q_1,Q_2,Q_3\ge 1$ satisfy $Q_1Q_2Q_3=x^{1/2+\delta}$ and

$$
x^{40\delta}<Q_2<x^{1/20-7\delta},\qquad
\frac{x^{1/10+12\delta}}{Q_2}<Q_3<\frac{x^{1/10-4\delta}}{Q_2^{3/5}}.
$$

Then

$$
\sum_{q_1\le Q_1}\ \sum_{q_2\le Q_2}\ \sup_{(b,q_1q_2)=1}\ \sum_{q_3\le Q_3}\sup_{\substack{(a,q_1q_2q_3)=1\ a\equiv b\ (\mathrm{mod}\ q_1q_2)}}
\Bigl|\pi(x;q_1q_2q_3,a)-\frac{\pi(x)}{\phi(q_1q_2q_3)}\Bigr|
\ \ll_{A,\delta}\ \frac{x}{(\log x)^A}.
$$

The class $b$ modulo $q_1q_2$ is chosen once for each pair $(q_1,q_2)$; the
class $a$ modulo $q_1q_2q_3$ lies over $b$ and is otherwise free for each
$q_3$. The paper notes (p. 3) that the theorem extends the Polymath estimate
for one fixed residue class to a wider collection of moduli. A remark on p. 4
states that the implied constant is ineffective because of a possible Siegel
zero, and that the error term could be improved to $O(x^{1-\epsilon})$ and made
effective if a small set of bad moduli were excluded. The section Effectivity
below gives this card's reading: with no real zero of a Dirichlet $L$-function
in $(1/2,1)$, the implied constant is effectively computable in principle.

## Proof pointer

Section 8 (pp. 20-21). Heath-Brown's identity splits $\Lambda$ into terms with
a subproduct in $[x^{2/5}/4,4x^{3/5}]$, handled by the extended Type II
estimate Lemma 6.11 (p. 17), and the rest, which after relabeling are
convolutions of three smooth factors with a short factor, handled by
Proposition 5.4 (p. 10).

## Dependencies

Lemma 6.11 of the same paper, which rests on Propositions 5.2 (Type II
estimate near $x^{2/5}$, p. 9, proved in Section 12) and 5.3 (Type II estimate
near $x^{1/2}$ after Zhang, p. 9, proved in Section 13), and Proposition 5.4
(p. 10, proved in Section 14).

## Effectivity

The proof's one ineffective input is the Siegel-Walfisz condition of
Definition 1 (p. 8), which Lemma 6.11 (p. 17), and through it Propositions 5.2
and 5.3, ask of the factors of each bilinear sum. The condition is used in two
ways. It feeds the Barban-Davenport-Halberstam estimate Lemma 10.7 (p. 27),
through Lemma 11.2 in the proof of Lemma 12.3 (p. 60) for Proposition 5.2 and
through the same argument in Lemma 13.2 (p. 66) for Proposition 5.3; the paper
notes that the implied constant of Lemma 10.7 depends on the implied
constants of the condition. And it feeds the Bombieri-Vinogradov theorem for
convolutions that opens the proof of Proposition 5.3 (p. 67), which the paper
uses without a reference or proof; the corpus takes its standard proof (the
large sieve, with the condition used only at small moduli), which was not
read here, to give a constant that depends only on the constants of the
condition, with no other ineffective step. The paper notes
(p. 8) that $1$, the Möbius function and the indicator of the primes satisfy
the condition, and it does not check the condition for each piece of
Heath-Brown's identity with a subproduct in $[x^{2/5}/4,4x^{3/5}]$ that it
hands to Lemma 6.11 (p. 21). Read here, those pieces are built from the
Möbius function, $\log$ and $1$ on integers without small prime factors,
and the corpus reads the condition for them as resting on the Siegel-Walfisz
theorem for the primes and for the Möbius function. That theorem is
ineffective only through Siegel's
theorem, which bounds a possible real zero near $1$ of the $L$-function of a
real Dirichlet character without a computable constant. The remaining pieces
go to Proposition 5.4 (p. 21), which asks nothing of this kind and rests on
Deligne's bounds (p. 10).

No Dirichlet $L$-function has a real zero in $(1/2,1)$, by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]].
With that input the Siegel-Walfisz theorem for the primes and for the Möbius
function holds with effectively computable constants, so Lemma 10.7 and the
Bombieri-Vinogradov theorem for convolutions do too, and the implied constant
of Theorem 1.2, for each $A$ and $\delta$, is effectively computable in
principle. No explicit value is computed here. This is the corpus's reading
of the proof, not independently reviewed; it takes the lemmas the paper cites
from other works, which were not read, to contain no other ineffective step.
The Riemann hypothesis for Dirichlet $L$-functions does not give this theorem
by itself: for one modulus its error term, of order $x^{1/2}(\log x)^2$,
exceeds the main term once the modulus passes about $x^{1/2}/(\log x)^2$, and
the theorem reaches moduli up to $x^{1/2+\delta}$.

## Bears on

- [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|The conditional-routes market under L315]]:
  context only; a possible technique for finding primes in prescribed classes,
  a step in the construction behind the GRH-ARTIN row's prime reservoir, as the
  [[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/_index|source card]]
  says.
