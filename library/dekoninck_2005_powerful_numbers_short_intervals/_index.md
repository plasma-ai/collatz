---
name: dekoninck_2005_powerful_numbers_short_intervals
title: "De Koninck–Luca–Shparlinski (2005): Powerful numbers in short intervals"
desc: |
  Proves infinitely many intervals between consecutive kth powers hold many
  k-full numbers, that ABC allows at most one k-full number in a shorter
  interval, and an unconditional sieve bound for squarefull numbers. Read
  for the k-full pair 2^A, 3^K, the ABC theorem is an abc-conditional lower
  bound on |2^A - 3^K|, the cycle-cell input of an L526 lead.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T16:39:21Z
---

# De Koninck–Luca–Shparlinski (2005): Powerful numbers in short intervals

[[_index|..]]

[[dekoninck_2005_powerful_numbers_short_intervals/theorem_1|theorem_1]]: For every integer kappa >= 2 there are infinitely many N for which the open
interval (N^kappa, (N+1)^kappa) contains at least
((3/8 + o(1)) log N / log log N)^(1/3) kappa-full integers.

[[dekoninck_2005_powerful_numbers_short_intervals/theorem_2|theorem_2]]: The ABC conjecture implies that for fixed kappa and delta > 0 there is L_0
such that for L > L_0 the interval (L, L + L^(1-(2+delta)/kappa)) contains at
most one kappa-full number.

[[dekoninck_2005_powerful_numbers_short_intervals/theorem_3|theorem_3]]: For any positive integers L and K the interval (L, L+K) contains at most
O(K log log K / log K) squarefull numbers.

***

De Koninck, Jean-Marie and Luca, Florian and Shparlinski, Igor E., Powerful
numbers in short intervals. Bull. Austral. Math. Soc. 71 (2005), 11--16.

For an integer kappa >= 2, Theorem 1 shows there are infinitely many N such that
the open interval (N^kappa,(N+1)^kappa) contains at least ((3/8+o(1)) log N /
log log N)^{1/3} kappa-full integers, extending the squarefull case of De
Koninck-Luca to all kappa. The proof replaces the continued-fraction argument by
Roth's theorem (or the fully effective Liouville theorem for a slightly weaker
uniform statement) combined with Dirichlet's simultaneous approximation theorem
applied to alpha_j = d_j^{-1/kappa} for the first 2l squarefree numbers d_j
greater than 1; this also gives a slightly better constant than the earlier
paper. In the other direction Theorem 2 shows the ABC conjecture implies that
for fixed kappa and delta>0 and large N the interval
(N,N+N^{1-(2+delta)/kappa}) contains at most one kappa-full number, and Theorem
3 gives the unconditional but much weaker bound O(K log log K/log K) for the
number of squarefull integers in an interval (L,L+K), hence for those that are
kappa-full for some kappa >= 2. Theorem 2 is empty when kappa = 2, since the
interval then has length below 1.

Source: <https://doi.org/10.1017/S0004972700037953>. No copyright line is
printed; the copy read carries the journal's permissions notice "Copyright
Clearance Centre, Inc. Serial-fee code: 0004-9727/05" on printed p. 11 and the
footer "Published online by Cambridge University Press" on every page, and names
no license, every other right reserved.

**Read status.** Claims checked: the statements of Theorems 1, 2 and 3 were
read clause by clause on the printed pages (pp. 11-16); the proofs were read
for structure only.

**Results.**

- [[dekoninck_2005_powerful_numbers_short_intervals/theorem_1|Theorem 1]]
  (p. 12): for each integer kappa >= 2 there are infinitely many N with at
  least ((3/8+o(1)) log N / log log N)^{1/3} kappa-full integers in
  (N^kappa,(N+1)^kappa).
- [[dekoninck_2005_powerful_numbers_short_intervals/theorem_2|Theorem 2]]
  (p. 14): the ABC conjecture implies that if kappa and delta > 0 are fixed,
  there is L_0 such that for L > L_0 the interval
  (L,L+L^{1-(2+delta)/kappa}) contains at most one kappa-full number.
- [[dekoninck_2005_powerful_numbers_short_intervals/theorem_3|Theorem 3]]
  (p. 15): for any positive integers L and K the interval (L,L+K) contains at
  most O(K log log K / log K) squarefull numbers.

Not given a page: Conjecture 1 (p. 14), the ABC conjecture as the paper states
it, which Theorem 2's page restates; and the closing remarks (pp. 15-16) on a
version of Theorem 1 uniform in kappa via Liouville's theorem, recorded on
Theorem 1's page.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible abc-conditional input, not a consumed result: no claim
or lead cites the paper. Read for the two numbers 2^A and 3^K, which are
kappa-full whenever A, K >= kappa, Theorem 2 says that under the ABC
conjecture they never lie together in one interval
(L,L+L^{1-(2+delta)/kappa}) with L > L_0, so |2^A - 3^K| is at least of order
min(2^A,3^K)^{1-(2+delta)/kappa} once both are large. With kappa large and
delta small this has the shape of the bound Delta >= c_eta (2^A)^{1-eta} that
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider/_index|L526's abc strip-collapse rider]]
derives directly from abc, through its radical identity, to collapse
[[../wiki/theory/g0_cycles/L371_t_equals_f/_index|L371]]'s cycle-cell
threshold T = 3^K/Delta. The paper does not state this reading, and its L_0
comes from the constant of the ABC conjecture, which is not explicit, so the
reading is no more effective than the rider and gives it a second derivation
only.
