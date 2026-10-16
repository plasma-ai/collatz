---
name: nicolas_1971_repartition_des_nombres_hautement_composes
title: "Nicolas (1971): Répartition des nombres hautement composés de Ramanujan"
desc: |
  The highly composite numbers below X number O((log X)^(1+c)) and at least
  (log X)^(1+c'), through the Diophantine approximation of
  theta = log(3/2)/log 2 = log2(3) - 1 and Feldman's effective measure.
  Context for the effective irrationality measures of log2(3) in G1 and G0.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T18:17:13Z
---

# Nicolas (1971): Répartition des nombres hautement composés de Ramanujan

[[_index|..]]

[[nicolas_1971_repartition_des_nombres_hautement_composes/conjecture_p117|conjecture_p117]]: Nicolas's conjecture that log Q(X)/log log X tends to the constant
1 + (log(3/2) + log(5/4))/(4 log 2), which equals log 30/log 16, that is
about 1.2267, although the print gives the value as 1.277....

[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_1|theorem_1]]: Nicolas's bound on the benefit of a highly composite number A relative to
the superior highly composite number N_ε preceding it: there are constants
γ > 0 and C > 0 with bén A <= C x^{-γ}, where x = 2^{1/ε}.

[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_2|theorem_2]]: Nicolas's formula for the exponent b of a prime λ below the largest prime
factor p of a highly composite number: log(1+1/b) and log(1+1/(b+1))
bracket log λ log 2/log p up to an error O(p^{-γ}).

[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_3|theorem_3]]: Nicolas's bound for the number of highly composite numbers between two
consecutive superior highly composite numbers N and N': for some constant
c, Q(N') - Q(N) = O((log N)^c).

[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_4|theorem_4]]: Nicolas's upper bound for the counting function of highly composite
numbers: Q(X) = O((log X)^{1+c}), with c the constant of Théorème 3,
so Q(X) stays below a fixed power of log X.

[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_5|theorem_5]]: Nicolas's lower bound Q(X) >= (log X)^{1+c'} for the number of highly
composite numbers below X, a reproof of Erdős's 1944 bound whose argument
allows any c' < (θ+θ')(1−τ)/3 = 0.113..., against Erdős's 3/32.

***

Nicolas, Jean-Louis, Répartition des nombres hautement composés de Ramanujan.
Canadian J. Math. 23 (1971), no. 1, 116-130. The copy read prints no copyright
line, only the page footer "Downloaded from https://www.cambridge.org/core. 04
Sep 2026 at 08:49:33, subject to the Cambridge Core terms of use."; the
journal's article page, to which https://doi.org/10.4153/cjm-1971-012-6
resolves, states "Copyright © Canadian Mathematical Society 1971" and names no
open-access license
(https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/repartition-des-nombres-hautement-composes-de-ramanujan/4E3B60B2BC31651C55D01FFC9ECB4497),
every other right reserved.

This French-language paper studies how Ramanujan's highly composite numbers are
distributed between consecutive superior highly composite numbers, relating the
question to diophantine approximation of theta = log(3/2)/log 2 and of the
linear forms sum u_k theta_k with theta_k = log(1+1/k)/log 2, and using
Feldman's refinement of Baker's theorem on linear forms in logarithms. Theorem 1
bounds the 'benefit' of a highly composite number A, relative to the superior
highly composite number N = N_epsilon preceding it, by C x^{-gamma} with x =
2^{1/epsilon}. Theorem 2
improves the Alaoglu-Erdos formulas for the exponent of a prime lambda in a
highly composite number, with error O(p^{-gamma}). Theorem 3 shows the count of
highly composite numbers between consecutive superior highly composite numbers
N, N' is O((log N)^c), and Theorem 4 deduces the upper bound Q(X) = O((log
X)^{1+c}) for the number Q(X) of highly composite numbers less than X; Theorem 5
reproves Erdos's lower bound Q(X) >= (log X)^{1+c'} with a slightly larger
constant c' by a pigeonhole argument on fractional parts {u theta + v theta'}.
The paper also conjectures that log Q(X)/log log X tends to 1 +
(log(3/2)+log(5/4))/(4 log 2) = log 30/log 16 = 1.2267... (the print gives 1.277
on p. 117 and p. 130, a misprint of the exact expression).

Source: <https://doi.org/10.4153/cjm-1971-012-6>.

**Results.**
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_1|Théorème 1]]
(p. 120, the benefit bound bén A <= C x^{-gamma});
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_2|Théorème 2]]
(p. 124, the exponents of a highly composite number);
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_3|Théorème 3]]
(p. 125, the count between consecutive superior highly composite numbers);
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_4|Théorème 4]]
(p. 127, the upper bound for Q(X));
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_5|Théorème 5]]
(p. 127, the lower bound for Q(X));
[[nicolas_1971_repartition_des_nombres_hautement_composes/conjecture_p117|the conjecture on log Q(X)/log log X]]
(p. 117, unnumbered).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, a worked application of the Diophantine approximation
of log2(3) that the corpus relies on. The paper's theta = log(3/2)/log 2 is
log2(3) - 1, so its linear form v theta - u is v log2(3) - (u + v), and the
continued-fraction denominators of theta are those of log2(3). The proof of
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_1|Théorème 1]]
spaces the values log d(M_h), -H <= h <= H, of its comparison family by at
most ||v_n theta|| log 2, v_n a continued-fraction denominator of theta, and
Feldman's refinement of Baker's theorem, |v theta - u| > c_1/v^kappa
(p. 122), bounds that spacing by a negative power of H. That is the kind of
input the [[../wiki/theory/g1_tower/_index|G1 tower]] takes from
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the anchored depth law]],
the effective measure |log2(3) - p/q| > 1/(360 q^14.3) with its
continued-fraction-denominator control form, and the convergents and
semiconvergents of log2(3) are where
[[../wiki/theory/g0_cycles/L3_cycle_product_identity/_index|L3's cycle product identity]]
and [[../wiki/theory/g0_cycles/L46_records_are_rungs/_index|L46's rung ladder]]
place the near-misses of G0 cycles.
[[nicolas_1971_repartition_des_nombres_hautement_composes/theorem_5|Théorème 5]]
works the other way, by Dirichlet's pigeonhole principle on the fractional
parts {u theta + v theta'}. The paper shows how an effective measure for
log2(3) becomes a counting bound, a possible technique; it uses Feldman's
measure rather than L328's, proves nothing about the Collatz map, and no lead
or claim consumes it.
