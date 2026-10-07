---
name: research/wall/adelic/halo_law_l219/leads/chim_wild_prime_cap
desc: |-
  Open lead: Chim 2025 (J. Number Theory 266, two p-adic
  logarithms) bounds v_p(alpha1^b1 - alpha2^b2) with explicit
  constants and log B dependence. At (2, 3): an effective
  per-prime cap v_p(2^A - 3^K) <= C(p) log max(A, K) for every
  wild p >= 5 -- the terrain where L219's O2 door holds no law,
  L221's Form C(i) names a factorization black box, and L75's
  smoothness cap names Bugeaud-Laurent's quadratic bound beside
  Yu's C(p) log B linear one. Chim card: claims checked.
  Tier-0 lead material.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:36:48Z
---

# research/wall/adelic/halo_law_l219/leads/chim_wild_prime_cap

[[research/wall/adelic/halo_law_l219/leads/_index|..]]

***

**Status: open.** One published bound, three corpus windows that
name its object.

**Where it points.** This claim's open wild-prime door wants a
wild-prime analog of the halo law and holds none of any shape:
[[research/wall/adelic/halo_law_l219/doors/o2_wild_prime_analog/_index|the
o2_wild_prime_analog door records that no rule reading only the
run multiset computes v_p of the word sums -- killed at p = 5 by an
exact same-cell pair, machine-refuted for every wild p <= 59, open
beyond and for finer statistics]]. On the family's exclusion frontier,
[[research/wall/adelic/deep_agreement_rigidity_l221/doors/wild_places_obstruction/_index|L221's
wild-places obstruction door wants exclusion input at the odd
primes of Delta, with the per-word Form C(i) blocked by a
factorization black box -- nothing computes v_p(Delta) for Delta =
2^{p'} - 3^{q'}]] -- the same absence
[[../library/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|the
s-unit shelf's Bugeaud-Corvaja-Zannier card records in its
wild-places routing]]. And
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218's
place-by-place ledger reads |R|_p = p^{-v_p(Delta)} at every wild
p >= 5 with the factorization of Delta unknown, and names the
remaining difficulty a distribution problem at these places and
the archimedean window]].

**The published instrument.** Kwok Chi Chim, *Lower bounds for
linear forms in two p-adic logarithms*
([[../library/chim_2025_jnt/_index|carded, its open-access PDF held, claims checked for Theorem 2.1]]), Journal
of Number Theory 266 (2025), 295-349, doi 10.1016/j.jnt.2024.07.012,
bounds exactly the object these windows name: v_p(alpha1^{b1} - alpha2^{b2})
for fixed algebraic alpha1, alpha2, with explicit constants of
"reasonable size" and -- per the published abstract -- dependence
log B on the exponent height in place of the (log B)^2 of
[[../library/bugeaud_laurent_1996_padic_distance_powers/bugeaud_laurent_1996_padic_distance_powers.pdf|the
held Bugeaud-Laurent 1996, the linear-forms shelf's specialized
two-variable p-adic instrument]]. Specialized at the pair (2, 3) it
reads as an effective per-prime cap v_p(2^A - 3^K) <=
C(p) log max(A, K) for every wild prime p >= 5. (That shape is this
lead's reading of the abstract: mixed_exponent_prime_frontier reads
the same cap as C(p) log A log K; the Chim card's check of
Theorem 2.1 finds the exponents enter through one logarithm, this
lead's shape above a p-dependent floor and not the route's product.)
The log B shape is the sharpest possible:
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76's ray rigidity law --
lifting the exponent along a ray, v_p(D(g)) = v_p(D(e)) +
v_p(g/e) at the multiples of the rank of apparition e]] already
forces v_p(2^A - 3^K) to grow logarithmically in the exponents
along apparition multiples, so no sub-logarithmic cap exists and
log B is the optimum a two-logarithm bound can print. The cap also
sharpens a named corpus instrument:
[[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|L75's
bhv-primitive-ladder door names Bugeaud-Laurent's Theorem 3 bound
(prefactor 24 p g/((p - 1)(log p)^4) times a squared logarithmic max
term, quadratic in log b') and Yu's C(p) log B linear bound, both
effective at the pair (2, 3), as its smoothness-cap exit]] -- Chim
works in Bugeaud-Laurent's specialized two-logarithm genre and
reaches the log B dependence Yu's general bound already prints; its
gain over Bugeaud-Laurent is that dependence, not the constant, which
the print's own comparison (page 299) calls much larger than
Bugeaud-Laurent's. The copy is held:
[[../library/chim_2025_jnt/_index|the linear-forms shelf's Chim card holds
the publisher's open-access PDF, claims checked for Theorem 2.1, pages
298–299]]; its
abstract (page 295) and introduction (page 297) state the log B
dependence in place of the (log B)^2 of Bugeaud-Laurent, and its main
statement is Theorem 2.1 (pages 298-299), whose check on the card
supports the one-logarithm shape above; the (2, 3)-specialized
constants C(p) remain unextracted. Tier-0 context: a published cap calibrates and prices these
windows, it verifies nothing.

**What a cap is not.** The O2 door's refutations are untouched by
this instrument: the door asks whether v_p is COMPUTED from word
statistics, and Chim bounds it from above without computing
anything word-wise -- a cap is compatible with the recorded
p <= 59 counterexamples and decides nothing about laws beyond 59.
Equally, a per-prime cap alone does not open L221's Form C(i): at
corner scale the wild part of Delta has ~ p' bits spread over
unknown primes, and a log-size cap per prime bounds each factor
without locating any. The lead asserts navigation -- the named
missing input now has a published effective shape -- never
standing.

**Chains toward G0.** The corner-exclusion route: L221's Form C(i)
wants, per admissible word, some wild prime power p^{v_p(Delta)}
failing to divide the matching discrepancy, and L218's ledger wants
the p >= 5 distribution of Delta's mass. An effective per-prime
valuation cap at (2, 3) is the named missing input, and Chim prints
it with specialized two-log constants at the log B dependence the
Yu genre already carries -- it bounds how much of Delta any single
wild prime can carry at corner scale Delta = 2^{p'} - 3^{q'}, the
exact quantity the black box hides.

**Upgrade.** The paper is on the linear-forms shelf beside the
Bugeaud-Laurent 1996 card; extract the (2, 3)-specialized
constants C(p) per wild prime from its Theorem 2.1, benchmarking
them against the explicit p-adic bounds already on that shelf (Yu's
papers, and palojarvi_seppala_2022, a Pade-approximation bound whose
appendix restates Yu's); then test the cap in exact arithmetic
against the in-corpus witnesses -- the O2 sweep's fifteen wild
primes p <= 59 with their same-cell pairs, and the corner Delta's
parameters -- before any door consumes it. Until a door consumes
the extracted constants, the paper is tier-0 context and this
entry is its only corpus record.
