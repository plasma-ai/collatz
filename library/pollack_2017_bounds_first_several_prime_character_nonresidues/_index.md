---
name: pollack_2017_bounds_first_several_prime_character_nonresidues
title: "Pollack (2017): Bounds for the first several prime character nonresidues"
desc: |
  Every nontrivial Dirichlet character to a large modulus m has more than a
  fixed power of m prime nonresidues below the Burgess-Norton bound
  m^(1/(4 sqrt e) + eps); quadratic characters have (log m)^A prime residues
  below m^(1/4 + eps). Context for L568's import-triviality frontier and the
  quadratic-character clause (vi) of L73.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-11-25T09:15:18Z
---

# Pollack (2017): Bounds for the first several prime character nonresidues

[[_index|..]]

[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_1|theorem_1_1]]: Pollack's theorem that for each eps > 0 there are m_0(eps) and
kappa(eps) > 0 such that every nontrivial character chi mod m, m > m_0,
has more than m^kappa prime chi-nonresidues not exceeding
m^(1/(4 sqrt e) + eps).

[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_2|theorem_1_2]]: Pollack's theorem that for eps > 0 and k_0 >= 2 there are m_0(eps, k_0)
and kappa(eps, k_0) > 0 such that every nontrivial character chi mod m,
m > m_0, of order k >= k_0 has more than m^kappa prime chi-nonresidues
not exceeding m^(1/(4 u_{k_0}) + eps), where rho(u_k) = 1/k.

[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_3|theorem_1_3]]: Pollack's theorem that for eps > 0 and A > 0 there is m_0(eps, A) such
that every quadratic character chi modulo m > m_0 has at least
(log m)^A primes l <= m^(1/4 + eps) with chi(l) = 1.

***

Pollack, Paul, Bounds for the first several prime character nonresidues. Proc.
Amer. Math. Soc. 145 (2017), no. 7, 2815--2826, doi:10.1090/proc/13432. The
arXiv record names arXiv's non-exclusive distribution license
(arXiv:1508.05035), every other right reserved. The copy read for this card is
arXiv:1508.05035v2, and the pages cited are its pages.

Pollack proves (Theorem 1.1, p. 1) that for each $\varepsilon>0$ there are
$m_0(\varepsilon)$ and $\kappa(\varepsilon)>0$ such that for every $m>m_0$
and every nontrivial Dirichlet character $\chi$ mod $m$, more than $m^\kappa$
prime $\chi$-nonresidues (primes $\ell$ with $\chi(\ell)\notin\{0,1\}$) do
not exceed $m^{\frac1{4\sqrt e}+\varepsilon}$: the Burgess--Norton bound for
the least nonresidue holds for a power-sized set of prime nonresidues.
Theorem 1.2 (p. 2) generalizes this to characters of order $k\ge k_0$, with
exponent $\frac1{4u_{k_0}}+\varepsilon$, where $\rho(u_{k_0})=1/k_0$ for
Dickman's function $\rho$; Theorem 1.1 is the case $k_0=2$ (p. 3), as
$u_2=e^{1/2}$ (p. 2). Theorem 1.3 (p. 3) is a partial analogue for quadratic
characters: at least $(\log m)^A$ primes $\ell\le m^{\frac14+\varepsilon}$
with $\chi(\ell)=1$, for $m>m_0(\varepsilon,A)$, a count that falls short of a
power of $m$; its proof ends in a contradiction with Siegel's theorem
(p. 10), in the corpus's reading its only input with an ineffective
constant. Since no Dirichlet $L$-function has a real zero in $(1/2,1)$, the
corpus reads $m_0(\varepsilon,A)$ as effectively computable in principle,
without computing it and without independent review;
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_3|the page for Theorem 1.3]]
sets out the reading. The proof of Theorems 1.1 and 1.2 combines a sieve
fundamental lemma, Norton's version of the Burgess character-sum bounds,
and a theorem of Tenenbaum on smooth numbers subject to a coprimality
condition. The paper reads Theorems 1.1 and 1.3 as statements about
quadratic fields: many inert (resp. split) primes below a power of the
discriminant (p. 3). A remark on p. 8 states, with the proof only
outlined, a version for primes outside any proper subgroup of index at least
$k_0$ of $(\mathbf Z/m\mathbf Z)^\times$ (Theorem 2.7).

Source: <https://arxiv.org/abs/1508.05035v2>.

Read status: claims checked for Theorems 1.1, 1.2 and 1.3, Theorems 2.3, 2.4
and 2.7, Proposition 3.1 and the remarks of pp. 2, 3, 8 and 10, read clause by
clause on the page images; the deduction of Theorem 1.2 (§ 2.3) and the proof
of Theorem 1.3 (§ 3) followed, the proof of Theorem 2.4 (§ 2.2) read for
structure. Nothing here is independently reviewed. Result pages:
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_1|theorem_1_1]],
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_2|theorem_1_2]]
and
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_3|theorem_1_3]].

**Results.**

- [[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_1|Theorem 1.1]]
  (p. 1): for $m>m_0(\varepsilon)$ every nontrivial $\chi$ mod $m$ has more
  than $m^{\kappa(\varepsilon)}$ prime $\chi$-nonresidues not exceeding
  $m^{\frac1{4\sqrt e}+\varepsilon}$.
- [[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_2|Theorem 1.2]]
  (p. 2): the same with exponent $\frac1{4u_{k_0}}+\varepsilon$ for
  characters of order $k\ge k_0\ge2$, with $m_0$ and $\kappa$ depending on
  $\varepsilon$ and $k_0$; the page also records Theorem 2.7 (p. 8).
- [[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_3|Theorem 1.3]]
  (p. 3): for $m>m_0(\varepsilon,A)$ every quadratic $\chi$ mod $m$ has at
  least $(\log m)^A$ primes $\ell\le m^{\frac14+\varepsilon}$ with
  $\chi(\ell)=1$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, a candidate row and not a consumed result, for
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]],
which matches published character-sum bodies, Burgess in a composite
form and the bounds of the Riemann hypothesis for Dirichlet
$L$-functions among them, the latter theorems through
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of that hypothesis]],
against the deep regime at the S-unit conductors of L568's ladder.
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_1|Theorem 1.1]]
and
[[pollack_2017_bounds_first_several_prime_character_nonresidues/theorem_1_2|Theorem 1.2]]
put more than $m^\kappa$ prime $\chi$-nonresidues below
$m^{\frac1{4\sqrt e}+\varepsilon}$ (resp. $m^{\frac1{4u_{k_0}}+\varepsilon}$)
for every nontrivial character to a composite modulus $m$, through Norton's
form of the Burgess bound, and the remark recorded as Theorem 2.7 gives the
same for primes outside a proper subgroup of $(\mathbf Z/m\mathbf Z)^\times$
of index at least $k_0$. Each range is a power of the modulus, so, like
the Burgess row, the theorems say nothing at the frontier's
constant-length deep intervals, and they count primes outside a subgroup,
not the elements of a coset of $\langle2\rangle$ in a short interval that
the frontier's character cells count. For
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]],
whose clause (vi) ties the Legendre symbols $(2|p)$ and $(3|p)$ at every
prime $p$ dividing $2^n-3^k$, the paper is background on small primes in
prescribed classes of a quadratic character modulo a fixed $m$; it says
nothing about the characters at the prime divisors of a prescribed
integer. No lead or claim consumes it, and no verdict changes.
