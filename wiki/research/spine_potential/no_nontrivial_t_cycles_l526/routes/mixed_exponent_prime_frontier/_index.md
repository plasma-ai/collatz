---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier
desc: |
  Open route: compose two-variable p-adic two-log valuation caps on
  v_p(2^A - 3^K) (Bugeaud-Laurent 1996; Chim 2025 line) with L328's
  uniform size floor into the first stated effective GPF bound
  uniform in BOTH exponents, P(2^A - 3^K) >= P*(A) ~
  sqrt(A)/polylog. Posed: the constants audit deciding whether the
  corner value clears 3.33e8 (bracket 2.8e8-2.0e9). Wall carried:
  GPF-class theorems yield existence, already banked at the corner;
  the residue consumer needs a NAMED prime.
tags: []
sources: []
status: open
created: 2026-07-30T23:02:38Z
updated: 2026-10-21T03:28:39Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/_index|word_sensitive_selection/]]: Original-conductor selectors from periodic residuals, legal-state
capacity, repeated factors, block commutators, bounded digit carries
and exact integer return defects.
Exact valuations and whole-gcd bounds retain every component.
Structural extraction from unrestricted integral words remains open.

***

**Status: open.** A researched route atop the literature frontier map
below; author-recorded, no tier. Consumers: the corner ground's
surviving one-more-prime shape (a prime factor of Delta above the
recorded 3.33e8 threshold), and the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/_index|conductor-discrepancy
orbit]]'s large-prime bridge. Citation audit:
`research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p2_cf_sunit_citations.md`
(one canonical copy). Tiers below are read live from `wiki/lemmas.md`.

## The mechanism (the moved edge)

The frontier table below records that no published theorem is uniform
in both exponents. The route is the composition that manufactures the
missing uniformity from two effective inputs that ARE on the shelf:

1. **Two-variable p-adic valuation caps.** For a fixed prime p, the
   two-log linear-forms bounds in the p-adic metric (Bugeaud-Laurent
   1996; the Chim 2025 refinement line — Chim, J. Number Theory 266
   (2025), [[../library/chim_2025_jnt/_index|carded, claims checked]]) cap
   v_p(2^A - 3^K) by
   C(p) * log A * log K with explicit C(p) polynomial in p and in
   1/log p — effective, and uniform in A and K because only the two
   logarithms 2 and 3 enter the form. The cap shape read here, the
   product C(p) log A log K, differs from the single log
   C(p) log max(A, K) read on
   [[research/wall/adelic/halo_law_l219/leads/chim_wild_prime_cap/_index|L219's chim_wild_prime_cap lead]];
   neither reading was taken from the print, and no consumer page
   consumes a numbered statement of Chim; its Theorem 2.1 ((2.4)-(2.6),
   page 299) carries H log A_1 log A_2 with the exponents entering only
   through log b' inside H — a single logarithm of the exponents, not
   the product read here. Bugeaud-Laurent's Theorem 3 (page 4) has the
   square of a single logarithm instead,
   (max{log b' + log log p + 0.4, 10 log p / D, 10})^2 log A_1 log A_2
   with log A_1 log A_2 again in the heights of 2 and 3
   ([[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|its
   result page]]), so neither source prints the product shape; both
   printed shapes are polylogarithmic in the exponents.
2. **The uniform size floor.** L328 (tier 1, read live) floors
   log |2^A - 3^K| linearly in A on the near-critical corridor, so
   the total valuation budget sum_p v_p(Delta) * log p grows linearly
   in A.

Summing the caps over all primes p <= P and comparing against the
floor: if every prime factor of Delta were below P, the budget would
be bounded by pi(P) * max_p C(p) * log A * log K, which grows only
polylogarithmically in A at fixed P — contradiction for A large once
P < P*(A) ~ sqrt(A)/polylog. The output is the first stated effective
greatest-prime-factor bound for 2^A - 3^K uniform in BOTH exponents,
exactly the quantifier shape the table's rows individually miss.

## Posed sub-problem (child-sized, self-contained)

**The constants audit.** Extract the explicit constants from the named
sources (Bugeaud-Laurent 1996, Theorem 3, the two-variable p-adic
bound; the Chim 2025 refinement, Theorem 2.1), assemble the composition
above with L328's displayed constants, and settle whether P*(corner A)
clears the recorded 3.33e8 corner threshold. The recorded working bracket spans
2.8e8-2.0e9 — the audit's job is to collapse it to one side. Exact
rational arithmetic end to end; days-scale; no new mathematics
consumed. Success feeds the corner's one-more-prime consumer AND the
orbit route's bridge; failure quantifies the gap honestly (the bracket's
low side names the deficit).

## The existence/identity wall (carried on this route)

Every theorem of this class — GPF bounds, omega lower bounds, radical
bounds — yields EXISTENCE of a large prime divisor. Existence is
already banked at the corner: the recorded sieve is clean to 1e11 and
the known divisor 17,218,217 carries v_17218217(Delta) = 1, with full
generator order (ord_p(g) = p - 1 = 17,218,216, an exact anchor
carried on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|the
small-order strata sieve route]]). The corner's residue consumers need
a NAMED prime — explicitness, a modulus one can compute in — so the
route's landing yields the threshold crossing, and the consumer sentence
reads: the composition names the SCALE the corner demands, and the
named-prime step remains a separate obligation each consumer carries on
its own face. A landing that proves P(Delta) > 3.33e8 without naming
the prime upgrades the frontier; it does not by itself execute the
residue kill.

## The mixed-exponent quantifier wall

| statement | source | status | effective? | fit | gap |
| --- | --- | --- | --- | --- | --- |
| P(a x^m + b y^n) >> ((log m)(log log m))^(1/2) at fixed a, b, n (Shorey 1980, Corollary); >> log m (Bugeaud 1998) | Shorey 1980, Corollary p. 22 (held scan, read); Bugeaud 1998 for the log m power (abstract only, not held) | proved (Shorey; statement read on the print, proof not read); Bugeaud's power stated in the abstract, unchecked | YES, constants depend on the FIXED a, b, n | fixed-K ray only | on 2^A - 3^K the exponent K grows with A; the constant's dependence on n = K destroys the uniform threshold |
| P(u_n) > n exp(log n / (104 log log n)) | Stewart 2013 (Lucas/Lehmer) | proved | asymptotically effective in a fixed recurrence | fits 3^n - 2^n | mixed near-critical A != K pairs are not terms of one fixed Lucas/Lehmer recurrence |
| five-term S-unit equations over {inf, 2, 3} | Bajpai-Bennett (2024; current preprint line) | proved under fixed coefficients and nondegeneracy | YES, computable height bounds | each separately fixed bounded quotient slice | the corridor's quotient moves; without a prior uniform quotient reduction the fixed-coefficient hypothesis is not met |

The Shorey row's primary is held:
[[../library/shorey_1980_greatest_prime_factor/_index|the Shorey (1980)
card holds the journal scan (no text layer), its Corollary claims
checked against this row]]. As read on the page image, the Corollary
(page 22) bounds P(a x^m + b y^n) below by an effectively computable
constant depending only on a, b, n times sqrt((log m) log log m), for
n > 1, a, b nonzero and all nonzero x, y, m with |x| > 1,
(ax, by) = 1 and m > e^e; the paper prints no stronger power. The
log m power is Bugeaud 1998's, recorded from the note's abstract on
the citation audit named above; that note is not held and its
statement is not checked. The row's fit and gap columns hold for
either power: both bounds are stated with an effective constant
depending on the fixed n (Bugeaud's per its abstract).

`NO PUBLISHED FIT — nearest miss: Bugeaud's fixed-n
greatest-prime-factor theorem — gap: its effective constant depends on
n=K, whereas the Collatz corridor requires one bound uniform as A and
K grow together.`

No checked row gives a uniform extra prime divisor, a uniform
omega(2^A - 3^K) lower bound, or P(2^A - 3^K) > 3.33e8 over all
near-critical pairs.

## The exact exemplar (what a uniform theorem would need to produce)

At the (j, r) = (7, 5) cell of the non-adjacent area-3 pin census, the
conductor factors as D_5 = 19 * 29 * 17021 * 44835377399, and the
SINGLE prime 44,835,377,399 already certifies the stratum's total
window miss (zero in-window signed-state triples; least positive pin
modulo that prime 2,147,978 against window 203,490) -- the full
evidence lives on the conductor-discrepancy orbit route. This is an
exact one-cell instance of the large-prime consumer: a uniform theorem
forcing such a divisor of later conductors, with its signed orbit
sumset avoiding the window, is precisely what the shelf does not
supply.

## What would upgrade this map

1. The mechanism section above IS this row, moved: the two-variable
   p-adic composition states the uniform-in-both-exponents bound; what
   remains is its constants audit (the posed sub-problem). An audit
   landing above 3.33e8 would upgrade this map (the named-prime step
   stays a separate obligation).
2. A uniform quotient reduction that fixes the moving coefficient --
   it would put the Bajpai-Bennett row in play beyond bounded slices.
3. A divisibility mechanism (order conditions, primitive-divisor kin)
   forcing a large prime of D_r along the conductor ladder -- feeds the
   orbit route's bridge.

## Lens, twin, fences

Delta's prime structure is twin-symmetric and carries no kill content
alone; the sign is spent by the consumers (the corner route's
Delta > 0 integrality demand; the orbit route's joint window). No row
above is treated as an exclusion. L5/L118/L167 respected; L575(iii):
N/A (no corner word family designed); fixed bar: N/A.
