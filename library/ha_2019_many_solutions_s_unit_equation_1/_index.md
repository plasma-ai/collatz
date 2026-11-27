---
name: ha_2019_many_solutions_s_unit_equation_1
title: "Ha–Soundararajan (2019): Many solutions to the S-unit equation a + 1 = c"
desc: |
  For every s some set S of s primes gives a + 1 = c at least of order
  exp(s^{1/4}/log s) solutions with every prime factor of ac in S, through an
  average count of products of primes in progressions. A superpolynomial-in-s
  lower bound beside Erdős–Stewart–Tijdeman's, for the S-unit counting routes
  over the cycle equation.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:25Z
---

# Ha–Soundararajan (2019): Many solutions to the S-unit equation a + 1 = c

[[_index|..]]

[[ha_2019_many_solutions_s_unit_equation_1/proposition_2|proposition_2]]: Ha and Soundararajan's main technical estimate: for y >= 10 and integers
1 <= l <= k <= y^{1/3}/(log y)^2, the number N(y; k, l) of prime tuples
with p_1...p_k = 1 mod q_1...q_l, p_i in (y/2, y] and q_j in (y/4, y/2], is
lambda^l P^k (1 + O(1/log y)) when l <= k/2, with an added error
O(l^{k-l} (4 lambda P)^l y^{k/2}) when k/4 <= l <= k/2.

[[ha_2019_many_solutions_s_unit_equation_1/theorem_1|theorem_1]]: Ha and Soundararajan's theorem that for every s some set S of s primes
gives the equation a + 1 = c at least of order exp(s^{1/4}/log s)
solutions with every prime factor of ac in S, improving the exponents
1/16 of Konyagin and Soundararajan and 1/6 - eps of Harper.

***

Junsoo Ha, Kannan Soundararajan, Many solutions to the S-unit equation a + 1 =
c. Acta Mathematica Hungarica 160 (2020), 153-160,
doi:10.1007/s10474-019-00948-z. arXiv:1902.07397. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:1902.07397), every other right
reserved.

Theorem 1 shows that for all s there exist sets S of s primes for which the
equation a + 1 = c has at least of order exp(s^{1/4}/log s) solutions with every
prime factor of ac lying in S, improving Konyagin-Soundararajan's exp(s^{1/16})
and Harper's exp(s^{1/6-eps}) for this special case of the binary S-unit
equation. The proof deduces Theorem 1 from Proposition 2, which, for integers
1 <= l <= k <= y^{1/3}/(log y)^2, evaluates N(y; k, l) asymptotically when l <=
k/2 and, with an added error term, when k/4 <= l <= k/2 (the ranges as
printed); N(y; k, l) counts the tuples of primes p_1, ..., p_k in (y/2, y] and
q_1, ..., q_l in (y/4, y/2] with p_1...p_k congruent to 1 modulo q_1...q_l, and
the paper views the result as an average statement on the equidistribution of
smooth numbers in arithmetic progressions. The introduction surveys the
surrounding landscape: Evertse's upper bound of 3 x 7^{2s+1} solutions for a + b
= c, Erdős-Stewart-Tijdeman's exp((4-eps)(s/log s)^{1/2}) and
Konyagin-Soundararajan's exp(s^{2-sqrt 2 -eps}) for the general equation, and,
when S is the first s primes, Lagarias-Soundararajan's exp(s^{1/8-eps}) under
GRH and Harper's unconditional exp(s^delta). Heuristics suggest exp(s^{1/2-eps})
solutions for a + 1 = c with S the first s primes and no more than
exp(s^{1/2+eps}) in general.

Lagarias and Soundararajan's GRH is the Riemann hypothesis for the zeta
function and for Dirichlet L-functions: their paper (Counting smooth solutions
to the equation A + B = C, Proc. London Math. Soc. (3) 104 (2012), 770-798,
as Ha and Soundararajan's reference list gives it; arXiv:1102.4911v2, p. 3)
states "all non-trivial zeros of the Riemann zeta function and Dirichlet
L-functions lie on the critical line". Both are theorems, proved by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
so their Theorems 1.2 to 1.4 hold without the hypothesis, on their paper's
proof: for each eps > 0 infinitely many primitive solutions of X + Y = Z have
every prime factor of XYZ below (log max(|X|, |Y|, |Z|))^{8+eps} (Theorem
1.2); for fixed kappa > 8 the number of such solutions up to H with every
prime factor below (log H)^kappa has the lower bound (1.6) (Theorem 1.3); and
when S is the first s primes, the primitive solutions of X + Y = Z with every
prime factor of XYZ in S number at least of order exp(s^{1/8-eps}) for each
eps > 0 (Theorem 1.4). This transfer is the corpus's own reading and is not
independently reviewed. Those statements and the definition were read on the
arXiv v2 pages (pp. 3-6); their proof was not read. They concern the general
equation X + Y = Z. For a + 1 = c with S the first s primes, Ha and
Soundararajan record the analogue as unknown (p. 2); no cited result gives it
from the hypothesis, so the theorem leaves it open.

Source: <https://arxiv.org/abs/1902.07397v1>.

**Results.** Pages are those of arXiv:1902.07397v1.

- [[ha_2019_many_solutions_s_unit_equation_1/theorem_1|Theorem 1]]
  (p. 2): For all s there are sets S of s primes such that a + 1 = c has at
  least of order exp(s^{1/4}/log s) solutions with all prime factors of ac in S.
- [[ha_2019_many_solutions_s_unit_equation_1/proposition_2|Proposition 2]]
  (pp. 2-3): For y >= 10 and integers 1 <= l <= k <=
  y^{1/3}/(log y)^2, N(y; k, l) = lambda^l P^k (1 + O(1/log y)) when l <= k/2,
  and the same plus O(l^{k-l} (4 lambda P)^l y^{k/2}) when k/4 <= l <= k/2 (the
  ranges as printed), where N(y; k, l) counts tuples of k primes in (y/2, y]
  and l primes in (y/4, y/2] whose first product is 1 mod the second, lambda is the sum of 1/q
  over primes q in (y/4, y/2] and P the number of primes in (y/2, y]; Theorem 1
  is deduced from it.
- Evertse's bound (cited, pp. 1-2): The binary S-unit equation has at most 3 x
  7^{2s+1} solutions; the authors know no better upper bound even for a + 1 = c.
- Heuristic (p. 2): For S the first s primes, a + 1 = c is expected to have
  exp(s^{1/2-eps}) solutions, with at most exp(s^{1/2+eps}) for general S.

The copy read for this card is the arXiv version, arXiv:1902.07397v1.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The cycle equation is a vanishing sum in the multiplicative group
generated by 2, 3 and a cycle element, and
[[../wiki/theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184, cycle subsum nondegeneracy]]
closes the degeneracy hatch that any S-unit counting route over it must pass.
The
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate door]]'s
route note rules out S-unit solution counting as the source of its
primitive-divisor rate law, since a count bounded by f(s) gives s = Ω(N^δ)
only for f polynomial in the number s of primes, and superpolynomial-in-s
lower-bound families are reported for the two-term equation in the
[[erdos_stewart_tijdeman_1988_many_solutions/_index|Erdős–Stewart–Tijdeman (1988)]]
lineage. Theorem 1 here is a member of that lineage: some set of s primes gives
the special case a + 1 = c at least of order exp(s^{1/4}/log s) solutions, a
weaker exponent than Erdős–Stewart–Tijdeman's exp((4 − ε)(s/log s)^{1/2}) for
x + y = z but with one term fixed at 1. That is context, a further limit on how
small a solution count can be in terms of the number of primes, not a consumed
result: the set S is constructed, not the primes 2 and 3 or the first s
primes, and the paper bounds no count from above. No claim or lead cites the
source.
