---
name: erdos_1985_my_problems_number_theory_i_would
title: "Erdős (1985): On some of my problems in number theory I would most like to see solved"
desc: |
  Erdos's selection of his most-wanted number theory problems, opening with
  the minimum-modulus covering-congruence problem and representations
  n = 2^k + p, p + 2^k1 + ... + 2^kr and 2^k + squarefree, and including
  prime-gap distribution questions and the squared-totative-gap conjecture.
  Context for the covering-congruence programs of the L526 and L527 leads.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:16:06Z
---

# Erdős (1985): On some of my problems in number theory I would most like to see solved

[[_index|..]]

[[erdos_1985_my_problems_number_theory_i_would/conjecture_13|conjecture_13]]: The conjecture, about 45 years old by the paper's account, that for an
absolute constant c and every n the squared gaps between consecutive
integers coprime to n sum to less than c n^2/phi(n), with its prime
analogue (14).

[[erdos_1985_my_problems_number_theory_i_would/question_p79_distinct_gaps|question_p79_distinct_gaps]]: Asks for upper and lower estimates of h(x), the largest h such that for some
n < x the h consecutive prime gaps from d_n on are all distinct, with the
expectation h(x) > (log x)^alpha and the guess (12) that h(x)/log x -> 0.

[[erdos_1985_my_problems_number_theory_i_would/question_p80_missing_gap|question_p80_missing_gap]]: Defines r(x) as the smallest integer t for which d_n = t has no solution
with n <= x, and records Erdős's expectation that r(x)/log x -> infinity,
with his remark that even r(x) -> infinity cannot be attacked.

[[erdos_1985_my_problems_number_theory_i_would/question_p80_totative_gaps|question_p80_totative_gaps]]: Asks to determine or estimate the smallest integer f(k) not of the form
a_{i+1} - a_i, where the a_i are the integers in [1, n_k - 1] coprime to
the product n_k of the first k primes.

[[erdos_1985_my_problems_number_theory_i_would/theorem_p80_limit_points|theorem_p80_limit_points]]: Records the result, credited in the paper to Ricci and Erdős and proved by
Brun's method, that the set of limit points of d_n/log n has positive
measure, with the conjecture that d_n/log n is dense in (0, infinity).

***

Paul Erdos, On some of my problems in number theory I would most like to see
solved. Number Theory (Ootacamund, 1984), Lecture Notes in Mathematics 1122,
Springer, 74-84 (1985). No notice is printed in the file (pp. 74--75 and 83--84
carry no copyright or license line); the hosting archive's site footer speaks
for the site, not the paper (https://users.renyi.hu/~p_erdos/, read 2026-10-02,
prints "(C) 2005-2007 All rights reserved. All material on this site is for
scientifics purposes only."); the card records no DOI, so the publisher's
chapter page was not consulted and no Crossref license is recorded; the term is
unstated.

A short selection of the number theory problems Erdos most wanted solved,
drawing on Guy's problem book and the Erdos-Graham monograph, and including
consecutive prime differences, prime-counting inequalities and totatives of
primorials. Among prime-gap questions he asks for estimates on h(x), the
largest number of consecutive prime gaps d_n, ..., d_{n+h(x)-1} that are all
distinct for some n < x, noting h(x) -> infinity follows from Brun's method and
expecting h(x) > (log x)^a and possibly h(x)/log x -> 0. He defines r(x) as
the smallest t for which d_n = t has no solution with n <= x, expects
r(x)/log x -> infinity, and says even r(x) -> infinity cannot be attacked by
available methods. He also recalls his result with Ricci that the set of limit
points of d_n/log n has positive measure while not a single finite limit point
is known. He passes to the totatives
1 = a_1 < a_2 < ... < a_{phi(n_k)} = n_k - 1 of the primorial n_k, that is the
integers below n_k with all prime factors exceeding p_k, and asks only to
determine or estimate the smallest integer f(k) that is not of the form
a_{i+1} - a_i, saying he has not done so. He ends that section with his
roughly 45-year-old prize conjecture that sum (a_{i+1}-a_i)^2 over totatives
of n is less than c n^2/phi(n), and the unreachable prime analog
sum (p_{k+1}-p_k)^2 < c x log x; the next section recalls the Hensley-Richards
theorem that pi(x+y) <= pi(x) + pi(y) is incompatible with the prime k-tuple
conjecture.

Source: <https://users.renyi.hu/~p_erdos/1985-17.pdf>.

**Read status.** Claims checked: every statement on the result pages below
was read clause by clause on the page images of the print (pp. 78--80). The
paper proves nothing on these pages; the Ricci-Erdos theorem is recalled
without proof or reference.

**Results.**
[[erdos_1985_my_problems_number_theory_i_would/question_p79_distinct_gaps|question on h(x), with (12)]] (pp. 79--80);
[[erdos_1985_my_problems_number_theory_i_would/question_p80_missing_gap|question on r(x)]] (p. 80);
[[erdos_1985_my_problems_number_theory_i_would/theorem_p80_limit_points|limit points of d_n/log n]] (p. 80, recalled);
[[erdos_1985_my_problems_number_theory_i_would/question_p80_totative_gaps|question on f(k) for the primorial]] (p. 80);
[[erdos_1985_my_problems_number_theory_i_would/conjecture_13|Conjecture (13), with (14)]] (p. 80).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result: no claim or lead cites the
paper, and it proves nothing. Section 1, opening on p. 74, which no result
page records and which was read for this paragraph only, not clause by clause
on the page images, starts with Erdos's favourite problem: for every c, is
there a finite system of congruences a_i (mod n_i) with
c = n_1 < n_2 < ... < n_k that every integer satisfies? The record he gives
is n_1 = 24. He recalls that a covering system yields an arithmetic
progression with no term of the form 2^k + p, which answered Romanoff's
question, and that a positive answer would give, for every r, a progression
with no term 2^k + theta_r with theta_r having at most r distinct prime
factors. He then asks about the integers of the form
p + 2^{k_1} + ... + 2^{k_r} and whether n = 2^k + theta with theta
squarefree is solvable for every n not divisible by 4, and says he does not
expect covering congruences to answer either. Covering congruences are among
the programs that
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity/_index|L526's auxiliary-modulus obstruction]]
closes: a program reading the cycle closure demand modulo an M coprime to
Delta excludes no word. The paper recounts how Erdos came to the method and
where he expected it to fail, and offers nothing that meets that obstruction.
The minimum-modulus problem is not the odd-moduli covering question, whose
relaxations are the setting of the object that
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/odd_frame_periodic_relaxation/_index|L527's odd-frame lead]]
receives; [[erdos_1957_unsolved_problems/_index|Erdős (1957)]] poses that
question as item 14. For representations by powers of 2 the section is
context only, and the paper says nothing about the 3x+1 map.
