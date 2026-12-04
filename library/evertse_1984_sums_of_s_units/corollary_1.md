---
name: evertse_1984_sums_of_s_units/corollary_1
title: "Corollary 1: the integer form over Q"
desc: |
  For c > 0, 0 <= d < 1, and a finite set S_0 of prime numbers, only finitely
  many integer tuples have vanishing sum, no vanishing proper subsum, gcd 1,
  and prod_k |x_k| prod_{p in S_0} |x_k|_p <= c ||x||^d; tuples composed of
  the primes in S_0 are the case where that left side is 1.
tags: []
sources: []
created: 2026-09-09T15:11:17Z
updated: 2026-12-04T03:28:21Z
---

# Corollary 1: the integer form over Q

[[evertse_1984_sums_of_s_units/_index|Source digest]]

***

## Statement

Corollary 1 (page 227), as printed: Let c, d be constants with c > 0,
0 ≤ d < 1, let S_0 be a finite set of prime numbers and let n be a positive
integer. Then there are only finitely many tuples x = (x_0, x_1, ..., x_n) of
rational integers such that

    x_0 + x_1 + ... + x_n = 0;                                       (9)

    x_{i_0} + x_{i_1} + ... + x_{i_s} ≠ 0                           (10)

for each proper, non-empty subset {i_0, i_1, ..., i_s} of {0, 1, ..., n};

    gcd(x_0, x_1, ..., x_n) = 1;                                    (11)

    ∏_{k=0}^{n} ( |x_k| ∏_{p∈S_0} |x_k|_p ) ≤ c · ‖x‖^d.            (12)

Here ‖x‖ = max_k |x_k| (display (2) with K = Q) and |·|_p is the p-adic
absolute value. Page 228 says the corollary "follows by (5) and the fact
that there are exactly two tuples (x_0, ..., x_n) of rational integers with
gcd 1 which can be chosen as homogeneous coordinates of a given projective
point in P^n(Q)". If every prime factor of every x_k lies in S_0, each
factor |x_k| ∏_{p∈S_0} |x_k|_p equals 1, so (12) holds with left side 1 for
any c ≥ 1 and d ≥ 0: finitely many gcd-1 integer tuples composed of the
primes in S_0 have vanishing sum and no vanishing proper subsum. Page 228
also records the Schlickewei and Dubois–Rhin precursor: finitely many
tuples in Z^{n+1} satisfy (9), (12) and max(|x_i|_p, |x_j|_p) = 1 for all
i ≠ j and p ∈ S_0, that is, no prime of S_0 divides two coordinates. The
introduction (page 225) states their result for integers that are
pairwise coprime and each composed of fixed primes, where the two
conditions coincide.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause on the page image of page 227, and the one-sentence
derivation from Theorem 1 on page 228 was read but not checked. No bound on
the number or the size of the tuples is printed.

[[../wiki/theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]]'s
evertse_primary_pass lead licenses the corollary as a bypass of the
projective-scaling seam: the coordinate −1 gives gcd 1 and (12) holds with
left side 1, so the corollary applies to the hop tuples directly, without a
scaling pin.
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/sunit_lattice_bank_exclusion/_index|The
S-unit-lattice bank route]] proposes it at the fixed set S_0 = {2, 3} ∪ S
for endpoint mantissas of any size in the S-unit lattice. The corollary
counts tuples, not projective points; the two gcd-1 representatives of a
projective point are negatives of each other.

[[../wiki/theory/g1_tower/L3883_finite_entry_potential_obstruction/_index|L3883]]
uses the corollary at three, four and six coordinates to bound every
competing finite-entry carry representation. Its constants remain
fixed-dimensional; no bound uniform in the number of terms is inferred.

[[../wiki/theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331 consumes the three-coordinate specialization at S_0={2,3}]]
to exclude a sublinear product of two local row prices and their residual
cores. Its elementary localization retains the complete common content;
its conclusion is qualitative and does not claim an effective height bound.
The published corollary remains an external proof dependency.

[[../wiki/theory/models_computation/L9906_bounded_switch_source_height/_index|L9906 uses the same corollary for a fixed switch bound]]
in the integer recurrence 128t'=243t-d, d in {8,9}. Its primitive
nondegenerate tuple has switch terms supported on {2,3} and two
endpoint coordinates whose non-{2,3} parts need not be 1. Finiteness
therefore yields an ineffective height inequality, with constants
depending on the fixed switch bound; it gives no uniform estimate as
the dimension grows.

[[../wiki/theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 uses the corollary as a lower bound for the left side of (12)]]:
at c = 1, a tuple with (9), (10) and (11) has that product at least
kappa ‖x‖^d, where kappa > 0 is the least of 1 and the finitely many
exceptional ratios. It applies this at each number of coordinates from
2 to R + 2, with S_0 the primes of the denominator and the numerators
of a recurrence q x' = m x + d, to the unfolded relation of a chain
with at most R non-zero d, after a largest vanishing set of terms is
removed. The two end coordinates have parts outside S_0 that need not
be 1. The constants depend on the number of coordinates and are not
computed. For this use the statement was read again on the page image
of page 227; the proof of the corollary was not checked.

[[../wiki/theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568 uses the corollary as a lower bound for the product of the parts prime to 6]],
at c = 1 and S_0 = {2, 3} and at each number of coordinates, for a
relation whose first term is a power of 3 times an integer and whose
last is a power of 2 times an integer. On its own page it passes to a
least set of terms with sum zero that holds the first term, which has no
vanishing proper subsum, and divides that tuple by its gcd. Its
constants depend on the number of coordinates and are not computed. The
statement was taken from this page; the print was not read again.

[[../wiki/theory/g1_tower/L913_fixed_dimension_carry_compression/_index|L913 applies the corollary to its carry tuples of fixed length]],
with n = h + 2, S_0 = {2, 3}, c = 9 m_0 and d = 1 − η, and
[[../wiki/theory/g1_tower/L914_windowed_chain_finiteness/_index|L914 applies it to its passage tuples with a fixed number E of even steps]],
with n = E + 1, S_0 = {2, 3}, c = 1 and d = 1 − η. Clause (a) of each
claim proves the vanishing sum, the gcd 1 and the absence of vanishing
proper subsums. Each conclusion is conditional on the corollary and
ineffective, and both claims are author-recorded at tier 0.
