---
name: maynard_2020_primes_arithmetic_progressions_large_moduli_iii
title: "Maynard (2020): Primes in arithmetic progressions to large moduli III: Uniform residue classes"
desc: |
  Primes to moduli just past x^(1/2), uniformly over residue classes: a
  weak-error extension of Bombieri-Vinogradov, three-factor and minorant
  versions, and primes in every primitive class modulo almost all suitably
  factored moduli. A possible technique for primes in prescribed classes,
  as in the conditional-routes market's GRH-ARTIN row; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-11-25T12:58:45Z
---

# Maynard (2020): Primes in arithmetic progressions to large moduli III: Uniform residue classes

[[_index|..]]

[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/corollary_1_4|corollary_1_4]]: Maynard's corollary that for delta > 0 sufficiently small, outside a set of
at most x^(1/2+delta)/(log x)^A moduli, every q <= x^(1/2+delta) with a
divisor in [x^(2/5+delta), x^(3/7)] has pi(x,a;q) of the order pi(x)/phi(q)
for every a coprime to q.

[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_1|theorem_1_1]]: Maynard's theorem that, for moduli q_1 q_2 with q_1 near Q_1 <=
x^(1/10-3delta)/(log x)^C and q_2 near Q_2 <= x^(4/10+4delta)(log x)^C, the
sum over the moduli of the largest discrepancy over all primitive residue
classes is O_C(delta pi(x) + x(log log x)^2/(log x)^2).

[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_2|theorem_1_2]]: Maynard's theorem that for 0 < delta < 1/1000 and Q_1 Q_2 Q_3 = x^(1/2+delta)
in a stated range, primes are equidistributed with error O(x/(log x)^A) on
average over moduli q_1 q_2 q_3, uniformly over residue classes whose class
modulo q_1 q_2 does not depend on q_3.

[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_3|theorem_1_3]]: Maynard's theorem that for delta > 0 sufficiently small there is a minorant
rho of the prime indicator with sum up to x at least pi(x)/8 that is
equidistributed with error O(x/(log x)^A), uniformly over primitive residue
classes, on average over moduli q_1 q_2 with q_1 <= Q_1 in [x^(2/5+5delta),
x^(3/7)] and q_2 <= x^(1/2+delta)/Q_1.

***

James Maynard, Primes in arithmetic progressions to large moduli III: Uniform
residue classes. Mem. Amer. Math. Soc. 306 (2025), no. 1544. DOI:
10.1090/memo/1544. arXiv:2006.08250. The copy read for this card is
arXiv:2006.08250v1 (15 Jun 2020). The arXiv record names arXiv's non-exclusive
distribution license (arXiv:2006.08250), every other right reserved.

The paper extends Bombieri-Vinogradov to moduli of size x^{1/2+delta} with
conveniently sized divisors, with estimates that are completely uniform over
residue classes, unlike the earlier Bombieri-Fouvry-Friedlander-Iwaniec results
tied to a single fixed class a. Theorem 1.1 gives a uniform equidistribution
statement with a weak error term for moduli q_1 q_2 with Q_1 <=
x^{1/10-3delta}/(log x)^C and Q_2 <= x^{4/10+4delta}(log x)^C, bounding the sum
of suprema over residue classes by
O_C(delta pi(x) + x(log log x)^2/(log x)^2).
Theorem 1.2 gives almost uniform equidistribution for moduli factoring as Q_1
Q_2 Q_3 = x^{1/2+delta} with explicit constraints on Q_2, Q_3, and Theorem 1.3
constructs, for delta sufficiently small, a prime minorant rho with uniform
equidistribution and sum_{n<=x} rho(n) >= pi(x)/8; Corollary 1.4 then shows that
outside a sparse bad set, every primitive residue class modulo q <=
x^{1/2+delta} with a divisor in [x^{2/5+delta}, x^{3/7}] contains the expected
order of primes. The technique combines Type II estimates, a de-amplifying
refinement requiring three conveniently sized factors, and triple divisor
function bounds. A remark on p. 4 says that the implied constants of Theorems
1.1-1.3 are ineffective because of a possible Siegel zero. Read here, the one
ineffective input of the three proofs is the Siegel-Walfisz condition
(Definition 1, p. 8) that the Type II estimates ask of one factor, and, for
Theorem 1.2, of both factors (Lemma 6.11, p. 17), and for the sequences the
proofs use, the condition rests on the Siegel-Walfisz theorem
for the primes and the Möbius function. No Dirichlet L-function has a real
zero in (1/2, 1), by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
so that theorem holds with effectively computable constants, and the implied
constants of Theorems 1.1-1.3 are effectively computable in principle. No
explicit value is computed here. This is the corpus's reading of the proofs,
set out on the theorem pages and not independently reviewed; it takes the
lemmas the paper cites from other works, not read apart from the one the read
status names, to contain no other ineffective step. The Riemann hypothesis
for Dirichlet L-functions does not give these theorems by itself: for one
modulus its error term, of order x^{1/2}(log x)^2, exceeds the main term once
the modulus passes about x^{1/2}/(log x)^2, and the theorems reach moduli up
to x^{1/2+delta}.

Source: <https://arxiv.org/abs/2006.08250v1>.

Read status: claims checked for Theorems 1.1-1.3 and Corollary 1.4 (arXiv v1,
pp. 3-4), each recorded on its result page; the proofs of Theorems 1.1, 1.2
and 1.3 (Sections 7, 8 and 9, pp. 18-25) were read for structure, and the
lemmas and propositions behind them only for the inputs they use, as each
result page lists; the lemmas the paper cites from other works were not read,
except the proof of Part I's Lemma 10.2 (arXiv v2; cited here as
[May1, Lemma 9.2]), read for its definition of the coefficients alpha_d and
beta_d; and nothing here is independently reviewed.

**Results.** Labels and pages are those of v1.
[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_1|Theorem 1.1]] (p. 3, uniform equidistribution with a weak
error term);
[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_2|Theorem 1.2]] (p. 3, almost uniform equidistribution to
three-factor moduli);
[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/theorem_1_3|Theorem 1.3]] (p. 4, an equidistributed minorant for the
primes);
[[maynard_2020_primes_arithmetic_progressions_large_moduli_iii/corollary_1_4|Corollary 1.4]] (p. 4, primes in every primitive class for
almost all suitably factored moduli). The two remarks on p. 4, on ineffective
constants and on improving the error terms of Theorems 1.2 and 1.3 by
excluding bad moduli, are recorded on the theorem pages. Propositions 5.1-5.4
(pp. 8-10), the Type II and ternary-divisor estimates the theorems are deduced
from, and Corollary 5.5 (p. 10) on the ternary divisor function are proof
inputs and have no pages.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The GRH-ARTIN row of
[[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|the conditional-routes market under L315]]
takes its reservoir of primes with ord_p(2) = p - 1 from
[[openai_2026_primitive_roots_every_admissible_integer_base/_index|OpenAI (2026), primitive roots for every admissible integer base]],
whose prime construction (its Proposition 2.1) finds many primes in one
prescribed class u modulo a fixed M with p - 1 of a prescribed shape, through
a sieve with Bombieri-Vinogradov distribution; the row's target is
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|L568's dlog_avoidance_count lead]].
Theorems 1.1-1.3 carry equidistribution in residue classes past x^{1/2},
uniform or almost uniform in the class, for the primes or for a minorant of
them, and Corollary 1.4 puts the expected order of primes in
every primitive class modulo every q <= x^{1/2+delta} with a divisor in
[x^{2/5+delta}, x^{3/7}] outside a sparse exceptional set. That is a possible
technique for finding primes in prescribed classes to large moduli, not a
consumed result: the theorems need delta small, allow exceptional moduli and
give no explicit constants, they say nothing about ord_p(2) or about the prime
divisors of a rung 2^E - 3^k, and they advance none of the market's bridges
THIN-ARTIN, CRT-ORDER and DL-POSITION. The row's kill for L568's every-rung
target, by
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 (vi)]],
stands as the market records it.
