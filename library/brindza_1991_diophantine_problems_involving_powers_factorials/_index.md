---
name: brindza_1991_diophantine_problems_involving_powers_factorials
title: "Brindza–Erdős (1991): On some diophantine problems involving powers and factorials"
desc: |
  For each fixed r, no sum of r distinct large factorials is powerful
  (Theorem 1); by Baker's method, every solution of (p-1)! + a^(p-1) = p^k
  is bounded by an effective absolute constant (Theorem 2), and the exponent
  in x^2 + D = p^k is bounded (Theorem 3). Context only: a Ramanujan-Nagell
  companion to the held Beukers (1981) source.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-11-25T18:57:10Z
---

# Brindza–Erdős (1991): On some diophantine problems involving powers and factorials

[[_index|..]]

[[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_1|theorem_1]]: States that for every positive integer r there is n_0(r) such that no sum
n_1! + ... + n_r! with n_0(r) < n_1 < ... < n_r is powerful; the paper gives
no explicit value of n_0(r).

[[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_2|theorem_2]]: States that there is an effectively computable absolute constant C such that
every solution of (p-1)! + a^(p-1) = p^k in positive integers a, k, p, with
p > 2 prime, satisfies max{p, a, k} < C.

[[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_3|theorem_3]]: States that for a nonzero integer D every solution of x^2 + D = p^k in
positive integers x, p, k with k, p > 1 satisfies k/log k < C_3(p log p +
log|D|) p log p, with C_3 an effectively computable absolute constant.

***

B. Brindza, P. Erdos, On some diophantine problems involving powers and
factorials. Journal of the Australian Mathematical Society (Series A) 51 (1991),
1-7. doi:10.1017/S1446788700033255. The publisher's PDF prints "© 1991
Australian Mathematical Society 0263-6115/91 $A2.00 + 0.00" at the foot of its
first page and, on every page, the footer
"https://doi.org/10.1017/S1446788700033255 Published online by Cambridge
University Press", every other right reserved.

Motivated by Mahler's last question on squares of the form sum of e_i k^i with
e_i in {0, 1}, the paper asks whether sum e_i i! = x^z with e_i in {0, 1},
finitely many e_i nonzero and z > 1 has only finitely many solutions, and
observes that in this generality the question is hopeless. Theorem 1 proves the
fixed-summand result: for every positive integer r there is n_0(r) such that no
integer of the form n_1! + ... + n_r! with n_0 < n_1 < ... < n_r is powerful,
that is, each such integer has a prime dividing it to the first power only; the
proof combines an elementary product-of-primes inequality with a short-interval
prime estimate, display (4), which the paper introduces as "a strong theorem on
prime numbers for which there is no effective proof (though such a proof could
be constructed in principle)" (p. 2), and the paper gives no explicit n_0(r).
Theorem 2 shows that all solutions of equation (6), (p-1)! + a^{p-1}
= p^k in positive integers a, k, p with p > 2 prime, satisfy max{p, a, k} < C
for an effectively computable absolute constant C; the proof uses Baker's method
for the lower and upper bounds on k in (7), the upper one C_2 p^3 and the lower
one much larger in p. Theorem 3 bounds the exponent in the Ramanujan-Nagell
type equation x^2 + D = p^k: for nonzero integer D, every solution in positive
integers x, p, k with k, p > 1 has k/log k < C_3 (p log p + log|D|) p log p for
an effectively computable absolute constant C_3. Theorem 2 thus shows that (6)
has only finitely many solutions, which is what the Erdős-Graham question
quoted on p. 3 asks.

Source: <https://doi.org/10.1017/S1446788700033255>.

**Results.** Page numbers are those printed in the journal, pp. 1--7.

- [[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_1|Theorem 1]]
  (p. 2): for every positive integer r there is n_0(r) such that no sum
  n_1! + ... + n_r! with n_0(r) < n_1 < ... < n_r is powerful; no explicit
  value of n_0(r) is given.
- [[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_2|Theorem 2]]
  (p. 4): all solutions of (p-1)! + a^(p-1) = p^k in positive integers a, k,
  p with p > 2 prime satisfy max{p, a, k} < C for an effectively computable
  absolute constant C, proved by Baker's method.
- [[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_3|Theorem 3]]
  (p. 4): for any nonzero rational integer D, all solutions of x^2 + D = p^k
  in positive integers x, p, k with k, p > 1 satisfy k/log k < C_3 (p log p +
  log|D|) p log p, with C_3 an effectively computable absolute constant.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only.
[[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_3|Theorem 3]]
bounds the exponent $k$ in the Ramanujan–Nagell-type equation $x^2+D=p^k$
for every $p>1$ through the lower bound of Philippon and Waldschmidt for
linear forms in logarithms, the method of the
[[diophantine_linear_forms|linear-forms shelf]]. It is a companion to
[[beukers_1981_ramanujan_nagell/_index|Beukers (1981)]], which treats
$x^2-D=2^n$ by Padé approximants to $\sqrt2$. At $p=2$, Theorem 3 bounds $k$
by an unspecified effective constant times $\log|D|\log\log|D|$ for large
$|D|$, weaker than the explicit $n<435+10\log|D|/\log2$ of Beukers's
Corollary 1 (an observation of this card).
[[brindza_1991_diophantine_problems_involving_powers_factorials/theorem_2|Theorem 2]]
uses the same method, adding Yu's $p$-adic estimate for its lower bound on
$k$. Neither equation sets powers of $2$ against powers of $3$, nothing in
the paper concerns the Collatz map, and no claim or lead cites the source.
