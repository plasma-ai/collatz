---
name: openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/corollary_1_2
title: "Corollary 1.2: the least quadratic nonresidue modulo p is at most C (log p)^A, and square roots mod p in deterministic polynomial time"
desc: |
  The manuscript's stated arithmetic consequence of its Dirichlet half-plane:
  n(p) <= C (log p)^A for every odd prime p, hence Vinogradov's conjecture,
  and deterministic polynomial-time square roots over F_p. Claims checked
  only. It holds with A = 2, C = 2, from the Riemann hypothesis for
  Dirichlet L-functions, a theorem.
created: 2026-10-06T23:57:54Z
updated: 2026-11-25T14:39:13Z
---

***

## Statement

For an odd prime $p$ let $n(p)$ be the least positive quadratic nonresidue
modulo $p$.

**Corollary 1.2.** Two absolute constants $A,C>0$ exist for which every odd
prime $p$ satisfies

$$
n(p)\le C(\log p)^A.
$$

Consequently $n(p)\ll_\delta p^\delta$ for every $\delta>0$, which the
manuscript identifies as Vinogradov's least quadratic nonresidue conjecture
(citing Tao's 2015 paper, Conjecture 1.1). Further, given an odd prime $p$
and $a\in\mathbb F_p$ in binary representation, "there is a deterministic
algorithm, with running time polynomial in $\log p$, that returns a square
root of $a$ or reports that none exists" (p. 7).

The proof mentions $A=32$ as one admissible value and says no optimization
is needed; the constant $C$ is not made explicit, and the algorithm's
stopping rule does not need it (pp. 7--8).

**Source.** OpenAI, *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane
Re(s)>7/8*, release folder
`preprints/The-Quasi-Riemann-Hypothesis-September-30-2026`; TeX file
`paper.tex`, label `cor:nonresidues-square-roots` (statement lines
325--337, proof lines 339--361), PDF pp. 7--8. The release's
Lean page says the paper's applications are not formalized. Provenance and
attestations are on
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|the card]].

**Read depth.** Claims checked: the statement was read clause by clause in
the TeX source, and its two-paragraph proof was read for structure; the
cited theorem of Bhargava, Ivanyos, Mittal and Saxena was not opened, and
nothing here is independently reviewed. As the manuscript argues it, the
corollary rests on
[[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|Theorem 1.1]];
its statement holds independently of the manuscript, as follows.

## What the theorem gives

The Riemann hypothesis for Dirichlet $L$-functions is a theorem, proved by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]],
and it gives the corollary with $A=2$ and $C=2$. Lamzouri, Li and
Soundararajan
([[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/corollary_1_1|their Corollary 1.1, whose card records the version read and how far]])
prove that, assuming GRH, the
least quadratic nonresidue modulo a prime $q\ge5$ lies below $(\log q)^2$;
their hypothesis concerns Dirichlet $L$-functions, so the bound holds
without it, on their proof. For $p=3$, $n(3)=2<2(\log3)^2=2.41\ldots$
(computed here). Hence every odd prime $p$ has

$$
n(p)\le2(\log p)^2,
$$

Vinogradov's conjecture follows as in the manuscript, and the manuscript's
algorithm finds a nonresidue among $2,3,\ldots,\lfloor2(\log p)^2\rfloor$,
so square roots modulo $p$ are computed in deterministic polynomial time.
The manuscript's own route also goes through: the theorem puts every
nontrivial zero of a primitive Dirichlet $L$-function on
$\operatorname{Re}s=1/2$, inside the strip $1/16<\operatorname{Re}s<15/16$
that the proof feeds to Bhargava, Ivanyos, Mittal and Saxena, so their
Theorem 6.7 gives the bound with $A=32$ (that paper was not opened). These
deductions are made here and are not independently reviewed.

## Proof pointer

Section 1, closing subsection (pp. 7--8). The manuscript argues that, by
Theorem 1.1 and the functional equation, every primitive Dirichlet
$L$-function has its nontrivial zeros in the strip
$1/8\le\operatorname{Re}s\le7/8$, hence in the open strip
$1/16<\operatorname{Re}s<15/16$. The manuscript says this supplies the
"weak-GRH" hypothesis (p. 7) of Bhargava, Ivanyos, Mittal and Saxena (their
Conjecture 6.3)
with parameter $\epsilon=7/16$, and that their Theorem 6.7 then gives the
displayed polylogarithmic bound on $n(p)$, with $A=32$ as an example. The
power form follows since each fixed power of $\log p$ is $O_\delta(p^\delta)$.
For the algorithm: treat $a=0$ directly, test a nonzero $a$ by Euler's
criterion, and when $a$ is a square scan $2,3,\ldots$ for a nonresidue by
Legendre symbols, a search the bound makes polynomial; feed the nonresidue to
the Tonelli--Shanks algorithm (cited to Galbraith's text, Section 2.9), whose
remaining steps are deterministic and polynomial, needing only the removal of
the factors of two from $p-1$.

## Dependencies

Theorem 1.1 of the manuscript (its Dirichlet case) and the functional
equation of primitive Dirichlet $L$-functions; Bhargava, Ivanyos, Mittal and
Saxena, ISSAC 2017, Conjecture 6.3 and Theorem 6.7 (the least nonresidue
under a weak-GRH strip hypothesis); Euler's criterion and the Tonelli--Shanks
algorithm (Galbraith, *Mathematics of Public Key Cryptography*, Section 2.9).
Tao's 2015 paper is cited only for the statement of Vinogradov's conjecture.
None was checked here.

## Bears on

- [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]:
  context only; row 7 cites this corollary, whose bound holds with
  $A=2$ as derived above, and the lead's verdict does not rest on it, as the
  [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/_index|source card]]
  explains.
