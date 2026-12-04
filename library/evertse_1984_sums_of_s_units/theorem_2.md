---
name: evertse_1984_sums_of_s_units/theorem_2
title: "Theorem 2: a lower bound for a sum with no vanishing subsum"
desc: |
  Over a number field K with a finite place set S containing the infinite
  places: for every eps > 0 there is a constant C, depending only on eps,
  S, K and n, such that every vector of n + 1 integers of K with no
  vanishing nonempty subsum satisfies the lower bound (14) at every
  nonempty subset T of S. The constant is asserted to exist and is not
  computed.
tags: []
sources: []
created: 2026-11-29T11:06:09Z
updated: 2026-12-04T03:28:21Z
---

# Theorem 2: a lower bound for a sum with no vanishing subsum

[[evertse_1984_sums_of_s_units/_index|Source digest]]

***

## Statement

Setting (pages 225–226). K is an algebraic number field of degree D with
ring of integers O_K. A prime on K is an equivalence class of nontrivial
valuations, and S_∞ is the set of the infinite ones. For every prime v on K
lying above a prime p on Q, the valuation ‖·‖_v is chosen such that
‖α‖_v = |α|_p^{[K_v : Q_p]} for all α in Q, where |·|_p is the ordinary
absolute value at the infinite prime of Q and the p-adic valuation "defined
in the usual way" at a prime number p. With this choice the product formula
∏_v ‖α‖_v = 1 holds for nonzero α in K (display (1)). For
x = (x_0, ..., x_n) in K^{n+1},
‖x‖ = max_{k, j} |σ_j(x_k)| over the embeddings σ_1, ..., σ_D of K in C
(display (2)).

Theorem 2 (page 228), as printed: Let n be a non-negative integer and S a
finite set of primes on K, enclosing S_∞. Then for every ε > 0 a constant C
exists, depending only on ε, S, K, n such that for each non-empty subset T
of S and every vector x = (x_0, x_1, ..., x_n) in O_K^{n+1} with

    x_{i_0} + x_{i_1} + ... + x_{i_s} ≠ 0                            (13)

for each non-empty subset {i_0, ..., i_s} of (0, 1, ..., n):

    (∏_{k=0}^{n} ∏_{v∈S} ‖x_k‖_v) ∏_{v∈T} ‖x_0 + x_1 + ... + x_n‖_v
        ≥ C (∏_{v∈T} max(‖x_0‖_v, ..., ‖x_n‖_v)) ‖x‖^{-ε}.           (14)

Over K = Q every exponent [K_v : Q_p] is 1, so ‖·‖_v is the ordinary
absolute value at the infinite prime and the p-adic absolute value at a
prime number p, and ‖x‖ is the largest absolute value of a coordinate.
The product formula (1) fixes the p-adic absolute value as |p|_p = 1/p;
this is a consequence of display (1), not a printed clause. The print
does not say that C is positive, and positivity is not a consequence
of the printed clauses: with C = 0, (14) holds for every x satisfying
(13), since (13) makes its left side positive. A consumer reads the
theorem with C > 0, the only reading in which (14) says anything; this
is a reading of the print, not a printed clause.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause on the page image of page 228 of the Numdam copy, and the
definitions it uses on the page images of pages 225 and 226. The printed
proof (§2, pages 230–234) derives the theorem from Schlickewei's p-adic
Thue–Siegel–Roth–Schmidt theorem (Theorem 4, page 231). It was not checked.
The print asserts that the constant C exists and gives neither a value nor
an effectivity remark.

Cautions for a consumer. S must contain the infinite primes, and T is any
nonempty subset of S. The coordinates are integers of K, not S-integers.
Condition (13) ranges over all nonempty subsets, the singletons and the
whole index set included, so every coordinate and the whole sum are
nonzero. The constant depends on n: a consumer that lets the number of
terms grow gets no uniform constant from this statement. The norm ‖x‖ of
display (2) is introduced on page 226 after the words "Let n be an integer
with n ≥ 1", while the theorem admits n = 0.

[[../wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 consumes display (14) over Q with S = {∞, 2, 3} and T = {2}]],
at each fixed number of consecutive odd runs of an orbit; its proof page
checks each hypothesis against this statement. The other consumers of
Theorem 2 are named on the
[[evertse_1984_sums_of_s_units/_index|source digest]].

[[../wiki/research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|Reports 3 and 5 of the page on word classes excluded in the logarithmic-depth family apply the theorem over Q at the places ∞, 2 and 3]],
at a fixed number of terms, after the terms that are 0 and the subsums
that vanish are removed. They are reports that the page does not
derive. A second reader judged that report 5 stands, and report 3 has
no second reader's judgment on file. Their constants are not computed.
