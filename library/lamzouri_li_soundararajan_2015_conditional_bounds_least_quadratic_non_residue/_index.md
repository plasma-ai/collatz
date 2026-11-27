---
name: lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue
title: "Lamzouri–Li–Soundararajan (2015): Conditional bounds for the least quadratic non-residue and related problems"
desc: |
  Explicit bounds under the Riemann hypothesis for Dirichlet L-functions, a
  theorem (the transfer is the corpus's own reading, not independently
  reviewed): the least prime outside a proper subgroup of (Z/qZ)^* is at
  most (log q + B(q))^2 for q >= 3000, the least quadratic nonresidue
  modulo a prime q >= 5 lies below (log q)^2, and for q >= 20000 the
  least prime in a coset of a subgroup of index h > 1 is at most 10^9
  or ((h-1) log q + 3(h+1) + (5/2)(log log q)^2)^2. Claims checked on
  arXiv v3; proofs read only for the hypothesis they use.
tags: []
sources: []
license: reserved
created: 2026-11-25T06:50:42Z
updated: 2026-11-25T08:44:34Z
---

# Lamzouri–Li–Soundararajan (2015): Conditional bounds for the least quadratic non-residue and related problems

[[_index|..]]

[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/corollary_1_1|corollary_1_1]]: On GRH, for every prime q >= 5 the least quadratic nonresidue modulo q
is less than (log q)^2, from Theorem 1.1 with a computation for the
primes below 3000. Claims checked; the computation was not repeated.

[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_1|theorem_1_1]]: On GRH, for q >= 3000 and a proper subgroup H of (Z/qZ)^*, the least
prime l with l not dividing q and l not in H satisfies
l <= (log q + B(q))^2, with B(q) explicit in log log q, omega(q) and the
primes dividing q. Part (1) claims checked; proof read only for the
hypothesis it uses.

[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_4|theorem_1_4]]: On GRH, for q >= 20000 and a subgroup H of (Z/qZ)^* of index h > 1, the
least prime p in a given coset aH satisfies p <= 10^9 or
p <= ((h-1) log q + 3(h+1) + (5/2)(log log q)^2)^2. Claims checked;
proof read only for the hypothesis it uses.

***

## Source and access

Youness Lamzouri, Xiannan Li and Kannan Soundararajan, *Conditional bounds
for the least quadratic non-residue and related problems*, **Mathematics of
Computation** 84 (2015), no. 295, 2391–2412,
[doi:10.1090/S0025-5718-2015-02925-1](https://doi.org/10.1090/S0025-5718-2015-02925-1).
The edition read here is the author preprint
[arXiv:1309.3595v3](https://arxiv.org/abs/1309.3595v3), submitted December
8, 2016, available as a [PDF](https://arxiv.org/pdf/1309.3595v3). All page
and result locators below refer to that preprint, not the journal
pagination. The page images supply the statements.

Version 1, submitted September 13, 2013, was compared at the consumed
statements: Theorems 1.1 and 1.4 and Corollary 1.1 read the same in v1 and
v3, on the same pages. The arXiv comments on v2 and v3 say that an error in
Lemma 6.1 of the earlier version affected the asymptotic Theorems 1.2 and
1.3, which those versions correct; the two theorems differ between v1 and
v3, and the corpus consumes neither. A corrigendum appeared in Mathematics
of Computation 86 (2017), 2551–2554,
[doi:10.1090/mcom/3261](https://doi.org/10.1090/mcom/3261). It was not
read, and the journal print was not compared.

The arXiv record links the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
observed on 2026-11-25 UTC. Its term is `reserved`. No file of this source is
held: no license on record permits its redistribution.

## Setup and results

Let $q\ge3$, let $G=(\mathbb Z/q\mathbb Z)^*$, and let $\omega(q)$ be the
number of distinct prime factors of $q$. Logarithms are natural. The paper
assumes GRH throughout its conditional results; § 2 (pp. 4–5) takes it to
put every nontrivial zero of $L(s,\chi)$, for $\chi$ a primitive Dirichlet
character, on the line $\operatorname{Re}s=1/2$, and separately invokes the
Riemann hypothesis for $\zeta$ (written RH).

The corpus consumes three statements, each assuming GRH.
[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_1|Theorem 1.1(1)]]
(p. 2) bounds by $(\log q+B(q))^2$ the least prime $\ell\nmid q$ outside a
proper subgroup $H$ of $G$, for $q\ge3000$.
[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/corollary_1_1|Corollary 1.1]]
(p. 2) puts the least quadratic nonresidue modulo a prime $q\ge5$ below
$(\log q)^2$.
[[lamzouri_li_soundararajan_2015_conditional_bounds_least_quadratic_non_residue/theorem_1_4|Theorem 1.4]]
(p. 3) bounds the least prime in a coset $aH$ of a subgroup of index $h>1$,
for $q\ge20000$, by $10^9$ or
$\bigl((h-1)\log q+3(h+1)+\tfrac52(\log\log q)^2\bigr)^2$.

The corpus also cites the opening remark of § 1.3 (p. 3), that GRH implies
the generalized Lindelöf hypothesis. The paper states it as background, not
as a result of its own, so it has no result page.

## Which hypothesis the proofs use

The proofs of Theorem 1.1 (§ 3, pp. 10–12) and Theorem 1.4 (§ 4, pp. 13–16)
apply their hypothesis only through Lemmas 2.1 and 2.4 (pp. 5 and 8), stated
on the Riemann hypothesis for $\zeta$, and Lemmas 2.2 and 2.3 (pp. 5 and 7),
stated on GRH for one primitive Dirichlet character at a time; Lemma 3.1
(p. 10) is unconditional. Each nonprincipal character met in the proofs is
replaced by the primitive character inducing it. Corollary 1.1 combines
Theorem 1.1 with a computation for the primes below 3000 (p. 2). So the
Riemann hypothesis for every Dirichlet $L$-function, which
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof]] makes a theorem together with the Riemann hypothesis for
$\zeta$, supplies every hypothesis these proofs use, and the three
statements hold without assumption. The proofs were read for the hypothesis
they use, not for their constants; this transfer is the corpus's own reading
and is not independently reviewed.

## Reading status and use

**Read status: claims checked; proofs not verified.** Theorem 1.1(1),
Corollary 1.1, Theorem 1.4 and the § 1.3 remark were checked clause by
clause against the page images of v3, and the same statements against v1.
§§ 2–4 were read for the hypothesis each step uses, not for the constants
or the arithmetic of the proofs. Theorem 1.1(2) was read but is not
consumed. Theorems 1.2, 1.3 and 1.5 onward and §§ 5–6 were not checked,
beyond noting that Theorems 1.2 and 1.3 differ between v1 and v3.

Consumers:

- [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|L568's import-triviality frontier]]
  takes the existence onset of its row 3 from Theorem 1.1(1), its fill-in
  ceiling from Theorem 1.4, and the comparison in its row 7 from
  Corollary 1.1, at the strength of the transfer above.
- [[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/modulus_averaged_repulsion/_index|L568's modulus-averaged repulsion lead]]
  and
  [[../wiki/research/g2_divergence/coset_minimum_reduction_l419/leads/modulus_averaged_repulsion/_index|its L419 copy]]
  read Theorems 1.1 and 1.4 through the frontier's row 3.
- [[openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/corollary_1_2|The 7/8 manuscript's Corollary 1.2 page]]
  derives its bound $n(p)\le2(\log p)^2$ from Corollary 1.1.
- [[sorenson_webster_2015_strong_pseudoprimes_twelve_bases/theorem_1_1|Sorenson and Webster's Theorem 1.1 page]]
  takes Bach's bound for the least prime outside a proper subgroup as this
  paper's introduction reports it (p. 1).
