---
name: green_2001_number_squares_b_h_g_sets
title: "Green (2001): The number of squares and B_h[g] sets"
desc: |
  Real functions of sum N on {1,...,N} have additive energy at least
  (4/7)N^3 for large N (Theorem 13), by a Fourier argument; hence sharper
  upper bounds for B_3, B_4 and B_2[g] sets in an interval. Context for the
  Sidon/B_h[g] counting step of L526's theta_phase_certificate lead and the
  additive-energy lane of the order-carrier omission route.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T15:54:55Z
---

# Green (2001): The number of squares and B_h[g] sets

[[_index|..]]

[[green_2001_number_squares_b_h_g_sets/theorem_12|theorem_12]]: For real f on {1,...,N} with sum N, viewed on Z_{2N+v}, the sum of
|f-hat(r)|^4 over 0 < |r| < X is at least (1/7)N^4(1 - C(v/N + N^2/(v^2 X) +
X^2/N)) with C absolute.

[[green_2001_number_squares_b_h_g_sets/theorem_13|theorem_13]]: Every real-valued f on {1,...,N} with sum N has M(f), the sum of
f(a)f(b)f(c)f(d) over a+b=c+d, at least (4/7)N^3 for all sufficiently large
N.

[[green_2001_number_squares_b_h_g_sets/theorem_15|theorem_15]]: The largest B_4 set in {1,...,N} has at most 7^(1/4) N^(1/4)(1+o(1))
elements, improving Lindstrom's constant 8^(1/4).

[[green_2001_number_squares_b_h_g_sets/theorem_17|theorem_17]]: The largest B_3 set in {1,...,N}, a set whose sums of three elements are
distinct up to order, has at most (7/2)^(1/3) N^(1/3)(1+o(1)) elements.

[[green_2001_number_squares_b_h_g_sets/theorem_22|theorem_22]]: For B_2k sets, alpha(2k) is at most the 2k-th root of pi^(1/2) k^(1/2) (k!)^2
(1+epsilon(k)), with epsilon(k) tending to 0 as k grows, improving Jia's
factor k to pi^(1/2) k^(1/2).

[[green_2001_number_squares_b_h_g_sets/theorem_23|theorem_23]]: For B_(2k-1) sets, alpha(2k-1) is at most the (2k-1)-th root of
pi^(1/2) k^(-1/2) (k!)^2 (1+epsilon(k)), with epsilon(k) tending to 0 as k
grows.

[[green_2001_number_squares_b_h_g_sets/theorem_24|theorem_24]]: The constant alpha(2,g), the upper limit of N^(-1/2) times the largest size
of a B_2[g] set in {1,...,N}, is at most sqrt(7g/2 - 7/4); in particular
alpha(2,2) is at most sqrt(21)/2.

[[green_2001_number_squares_b_h_g_sets/theorem_25|theorem_25]]: The largest B_2[g] set in {1,...,N} has at most (17/5)^(1/2) g^(1/2)
N^(1/2)(1+o(1)) elements, for every g, by combining the Fourier method of the
paper with that of Cilleruelo, Ruzsa and Trujillo.

***

Ben Green, The number of squares and B_h[g] sets. Acta Arithmetica 100 (2001),
no. 4, 365-390. doi:10.4064/aa100-4-6. The copy read for this card is the
author's typescript rather than the Acta Arithmetica edition; it prints no
notice, and no source page is recorded for it, so none was read; the term is
unstated.

Green studies how small the additive energy M(f), the sum of f(a)f(b)f(c)f(d)
over a+b=c+d, can be over real-valued functions f on {1,...,N} with sum N
(Problem 3, p. 8). Embedding {1,...,N} in Z_{2N+v} and pairing f with a smooth
test function, the author shows that the sum of |f-hat(r)|^4 over the nonzero
frequencies |r| < X is at least (1/7)N^4(1 - C(v/N + N^2/(v^2 X) + X^2/N))
(Theorem 12), hence M(f) >= (4/7)N^3 for all sufficiently large N (Theorem
13), against the value 2N^3/3 + O(N) of the indicator of the interval (Lemma
5). Feeding this into Erdős-Turán-type counting for B_h sets gives A(4,N) <=
7^(1/4) N^(1/4)(1+o(1)) (Theorem 15) and A(3,N) <= (7/2)^(1/3)
N^(1/3)(1+o(1)) (Theorem 17), improving the constants 8^(1/4) of Lindström and
(4 - 1/228)^(1/3) of Graham that the paper records, and, through Proposition
18, bounds for alpha(2k) and alpha(2k-1) as k grows (Theorems 22 and 23). For
B_2[g] sets the energy bound with (A*A°)(x) <= 2g gives alpha(2,g) <=
sqrt(7g/2 - 7/4) (Theorem 24), which the paper says improves the bound of
Cilleruelo, Ruzsa and Trujillo for g <= 68, and in particular alpha(2,2) <=
sqrt(21)/2; combining Green's method with theirs gives A(2,g,N) <= (17/5)^(1/2)
g^(1/2) N^(1/2)(1+o(1)) (Theorem 25), below their bound for every g. All the
bounds concern finite sets in an interval.

Labels and pages below are those of the typescript read, whose pages are
numbered 1--30. Read status: claims checked for the results linked below; no
proof was checked step by step.

Source: <https://doi.org/10.4064/aa100-4-6>.

**Results.**

- [[green_2001_number_squares_b_h_g_sets/theorem_12|Theorem 12]]
  (p. 14): the sum of |f-hat(r)|^4 over 0 < |r| < X is at least (1/7)N^4(1 -
  C(v/N + N^2/(v^2 X) + X^2/N)), with C absolute.
- [[green_2001_number_squares_b_h_g_sets/theorem_13|Theorem 13]]
  (p. 14): M(f) >= (4/7)N^3 for all sufficiently large N, for real f on
  {1,...,N} with sum N.
- [[green_2001_number_squares_b_h_g_sets/theorem_15|Theorem 15]]
  (p. 15): A(4,N) <= 7^(1/4) N^(1/4)(1+o(1)).
- [[green_2001_number_squares_b_h_g_sets/theorem_17|Theorem 17]]
  (p. 15): A(3,N) <= (7/2)^(1/3) N^(1/3)(1+o(1)).
- [[green_2001_number_squares_b_h_g_sets/theorem_22|Theorem 22]]
  (p. 19): alpha(2k) <= (pi^(1/2) k^(1/2) (k!)^2 (1+epsilon(k)))^(1/2k).
- [[green_2001_number_squares_b_h_g_sets/theorem_23|Theorem 23]]
  (p. 19): alpha(2k-1) <= (pi^(1/2) k^(-1/2) (k!)^2 (1+epsilon(k)))^(1/(2k-1)).
- [[green_2001_number_squares_b_h_g_sets/theorem_24|Theorem 24]]
  (p. 21): alpha(2,g) <= sqrt(7g/2 - 7/4), and alpha(2,2) <= sqrt(21)/2.
- [[green_2001_number_squares_b_h_g_sets/theorem_25|Theorem 25]]
  (p. 21): A(2,g,N) <= (17/5)^(1/2) g^(1/2) N^(1/2)(1+o(1)).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, not a consumed result. The counting step of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/_index|L526's closed theta_phase_certificate lead]]
bounds by 1653 the number of pins in any window, each pin a base point plus
three alphabet states, by fixing the first two states and using a certified
spacing of the alphabet; the lead files that step in the Sidon/$B_h[g]$
family. This paper sharpens that family's counting for sets in an interval:
an additive-energy lower bound for real functions of fixed sum
([[green_2001_number_squares_b_h_g_sets/theorem_13|Theorem 13]]) turns into
upper bounds for $B_4$, $B_3$ and $B_2[g]$ sets (Theorems 15, 17 and 24),
improving the constants the paper records. The exponential-sum lane of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|the order-carrier omission route]]
names additive energy as the currency of the count it demands, the number of
monotone-exponent words whose sum vanishes modulo $D=|2^E-3^r|$, through the
energy of the subgroup generated by $2$ modulo $D$. The paper's energy
bounds concern functions supported on an interval of integers, not
multiplicative subgroups or composite moduli, so they do not supply that
count, and the theta lead's bound is proved without them. No claim or lead
cites the source.
