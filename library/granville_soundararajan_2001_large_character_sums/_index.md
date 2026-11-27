---
name: granville_soundararajan_2001_large_character_sums
title: "Granville–Soundararajan (2001): Large character sums"
desc: |
  Under the Riemann hypothesis for Dirichlet L-functions, a theorem, every
  nonprincipal character sum up to x <= q is
  << Psi(x, (log q)^2 (log log q)^20), so it is o(x) once
  log x / log log q tends to infinity (that the theorem supplies the
  hypothesis is the corpus's own reading, not independently reviewed);
  unconditionally this range is best possible, some character mod each
  prime q having a sum >> x at x = (log q)^A. Claims checked on arXiv v1;
  proofs read only for the hypothesis they use.
tags: []
sources: []
license: reserved
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T08:44:34Z
---

# Granville–Soundararajan (2001): Large character sums

[[_index|..]]

[[granville_soundararajan_2001_large_character_sums/corollary_a|corollary_a]]: On GRH, the sum of a nonprincipal character mod q up to x is o(x) when
log x / log log q tends to infinity; without any hypothesis, for each
fixed A > 0 and every prime q some nonprincipal character mod q has a
sum >>_A x at x = (log q)^A. Claims checked; proofs not verified.

[[granville_soundararajan_2001_large_character_sums/theorem_2|theorem_2]]: On GRH, for a nonprincipal character chi mod q and 1 <= x <= q, the sum
of chi(n) over n <= x equals Psi(x, y; chi) up to O(Psi(x, y)/(log log q)^2)
for y >= (log q)^2 (log x)^2 (log log q)^12, and is
<< Psi(x, (log q)^2 (log log q)^20). Claims checked; proof read only for
the hypothesis it uses.

***

## Source and access

Andrew Granville and K. Soundararajan, *Large character sums*, **Journal of
the American Mathematical Society** 14 (2001), no. 2, 365–397,
[doi:10.1090/S0894-0347-00-00357-X](https://doi.org/10.1090/S0894-0347-00-00357-X).
The edition read here is the preprint
[arXiv:math/9903196v1](https://arxiv.org/abs/math/9903196v1), submitted
March 23, 1999, available as a [PDF](https://arxiv.org/pdf/math/9903196v1),
the only arXiv version. All page and result locators below refer to that
preprint, not the journal pagination; the journal print was not compared.
The page images supply the statements.

The arXiv abstract page links arXiv's
[assumed license for 1991–2003 submissions](https://arxiv.org/licenses/assumed-1991-2003/),
observed on 2026-11-25 UTC. Its term is `reserved`. No file of this source is
held: no license on record permits its redistribution.

## Setup and results

For a Dirichlet character $\chi$ mod $q$ the paper studies
$\sum_{n\le x}\chi(n)$ for $1\le x\le q$, and its estimate (1) (p. 1) is
the statement that this sum is $o(x)$. For an arithmetic function $f$,
$\Psi(x,y;f)$ sums $f(n)$ over the $y$-smooth $n\le x$, and
$\Psi(x,y)=\Psi(x,y;1)$ counts them (p. 2). The paper writes
$\log^2q$ for $(\log q)^2$.

The corpus consumes two statements.
[[granville_soundararajan_2001_large_character_sums/theorem_2|Theorem 2]]
(p. 4) assumes GRH and bounds every nonprincipal character sum up to
$x\le q$ by a constant times $\Psi(x,(\log q)^2(\log\log q)^{20})$.
[[granville_soundararajan_2001_large_character_sums/corollary_a|Corollary A]]
(p. 2) draws from it, on GRH, that the sum is $o(x)$ once
$\log x/\log\log q\to\infty$, and shows without any hypothesis that this
range is best possible: for each fixed $A>0$ and every prime $q$ some
nonprincipal character mod $q$ has a sum $\gg_A x$ at $x=(\log q)^A$.

## Which hypothesis the proofs use

Theorem 2 is proved in § 8 (pp. 27–30). The section states two standard
lemmas (8.1 and 8.2, pp. 27–28) under the hypothesis that $L(z,\chi)$ has no
zero in a stated rectangle to the right of a line $\operatorname{Re}z=\sigma_0$
with $\sigma_0\ge1/2$, and then assumes the Riemann hypothesis for
$L(s,\chi)$ itself, for the one character $\chi$ the theorem concerns
(p. 28), to take $\sigma_0=1/2$; the deduction also uses the smooth-number
estimates of Proposition 3.5, Corollary 3.6 and Lemma 3.7, which take no
hypothesis. The second part of Corollary A comes from Theorem 3 (p. 5),
which is stated without any hypothesis and which the paper says (p. 3) it
proves unconditionally; its proof (§ 7) was not read. So the Riemann hypothesis for every Dirichlet $L$-function,
primitive or not, which
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof]] makes a theorem, supplies the only hypothesis these statements
use, and they hold without assumption. The proofs were read for the
hypothesis they use, not for their constants or estimates; this transfer is
the corpus's own reading and is not independently reviewed.

## Reading status and use

**Read status: claims checked; proofs not verified.** Theorem 2 and
Corollary A, with the definitions they use, were checked clause by clause
against the page images of arXiv v1, and Theorem 3 was read as the source
of Corollary A's second part. § 8 was read for the hypothesis each step
uses, not for its estimates. The other theorems, conjectures and sections
were not read for this card.

[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
takes from these two statements the count-control part (b) of its row 3:
per-character cancellation on initial intervals far below Burgess range in
the asymptotic sense, with no explicit constants, at the strength of the
transfer above.
