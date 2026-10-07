---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier
desc: |
  Source-level frontier at prime-power conductors, corrected at
  inventory level: the Shparlinski 2014 prime-power paper exists and
  is held on its card, claims checked; the 1999 Konyagin-Shparlinski book
  carries no pointwise short-window
  prime-power statement; the p = 3, k growing, full-index regime is
  Korobov's, all equidistribution (enemy direction). The one pointwise
  repulsion species at theorem level is the p-adic two-log floor
  (Bugeaud-Laurent 1996, Chim 2025) at anchored windows.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T04:05:00Z
updated: 2026-10-07T20:38:48Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/prime_power_conductor_frontier

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open. Tier-0 source-level record: what the prime-power-conductor
literature actually contains, checked at inventory and theorem level, in
the direction vocabulary of the center gate (repulsion = least
representatives forced large over cut families; equidistribution/counting
= enemy direction, forcing small representatives to exist).**

**Corrected inventory (negative results, so the ground is not re-walked;
the first entry since corrected the other way).**

- A Shparlinski 2014 prime-power paper does exist: "Distribution of
  exponential functions modulo a prime power", J. Number Theory 143
  (2014) 224–231, held on
  [[../library/shparlinski_2014_exponential_functions_prime_power/_index|its card]]
  (publisher's PDF, claims checked there for Theorems 1–4 and
  Corollary 5); when this inventory was
  made, the 2013–2015 arXiv output (51 items) and the author's own
  publication list showed no such paper, and no preprint of it was
  found (the L528 korobov_repetend_reformulation route's rider). Its
  Theorems 1 and 2 (pages 226–227) are upper bounds on the number of m
  in an interval with a g^m in an interval modulo p^α, built on
  Korobov's bounds; the card records that the print states no lower
  bound on these counts and nothing about the least exponent landing in
  a window, so they do not touch the repulsion question below. The
  other Shparlinski prime-power items are the 1996 J. Number Theory
  paper (m = 2^k, complete sums only) and material in the 1999 book.
- The 1999 Konyagin–Shparlinski book (Character Sums with Exponential
  Functions and their Applications) carries NO pointwise short-window
  statement at fixed prime-power conductors: its inventory is prime
  moduli (core chapters), almost-all composite moduli, Gauss sums, and
  applications. For this ladder's use that is a double death:
  modulus-averaged and enemy-direction.
- The regime this ladder needs — p = 3 fixed, k → ∞, full-index subgroup
  ⟨2⟩ (2 is a primitive root mod 3^k) — is Korobov's (1972, carded at
  [[../library/korobov_1972_sbornik/_index|Korobov (1972)]] with Theorems 4
  and 5 transcribed, claims checked; book 1992, not held), per
  Shparlinski's own 2016 open-problems survey (Problem 30 comment).
  Korobov's bounds are equidistribution: at window lengths above the
  ceiling they force small representatives to EXIST, pricing the enemy
  side of the door's value obligation, never the kill side.

**The one repulsion species at theorem level.** P-adic linear forms in
two logarithms at anchored windows: Bugeaud–Laurent (1996), Cor. 1,
instantiated at (p; α1, α2) = (3; 2, m) with 3 ∤ m, gives
ν_3(m·2^s ∓ 1) ≤ 49.44·B²·log 3·max{log m, log 3} with
B = max{log(s/h′(m)) + 0.5, 10.99}, the degenerate m = 2^j line handled
by lifting-the-exponent; Chim (J. Number Theory 266 (2025), 295–349;
[[../library/chim_2025_jnt/_index|carded, claims checked]]) sharpens B²
toward B (Theorem 2.1, page 299, states H where Bugeaud–Laurent have
H², so with this display's B the gain is to the size of B, not to
log B), extending the floor's reach past the Korobov ceiling. (Caution:
the copy is held on the card (the publisher's open-access PDF, claims
checked there for Theorem 2.1, pages 298–299), and the consumers
disagree on the cap's shape — C(p) log max(A, K) on L219's
chim_wild_prime_cap lead against C(p) log A log K on
mixed_exponent_prime_frontier; the card reads both against the print:
in Theorem 2.1 the exponents enter only through the single logarithm
log b′ inside H, the lead's shape, and its one product of two
logarithms is in the heights of α1 and α2, not the route's
log A log K. The log B claim is what the abstract (page 295) and the
introduction (page 297) state, in the abstract's B, of the exponents'
size.) Read on this ladder: uniform over
adversarially cut families of anchored windows, it forces least
representatives of the stage-end cylinder family — the f = 1 stratum of
L557's factored normal form (L557 tier 0 per the ledger; as of
2026-09-18 it read tier 1) verbatim — up to exp(cn/log S). Through the
step identity carried by
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|ladder_step_closure]],
composition up the ladder pays one fresh two-term S-unit per rung
(two-log prices per rung, never n-log per reset). The 2-power-conductor
mirror of the same species is
[[research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law/_index|gap_cost_dlog_law]]'s
object; the two-log floor gives it a theorem-level rate at p = 2,
log2 m ≥ g/(C·(log d)²) − O(1) from Bugeaud–Laurent's Theorem 3 and
log d in place of (log d)² on Chim's sharpening, though that lead's
executed fit records that the bound does not deliver the offset-uniform
polylog law its fence asks for, since log m scales with the run's
offset.

**The boundary of the species (what it cannot see).** Baker-type
statements repel exponentially small forms only: an order-one gap at
conductor scale (the stage-end congruence read directly at 2^N) is
invisible to every tool of this family — direct linear-forms attacks on
the stage-end gap are dead at any fidelity, and value-side routes must
enter through the S-unit rung conductors instead. The isolated
remainder for the door's obligation: the Λ = 0 branch lands in
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]'s
dead terrain (tier 0 per the ledger); the band-wide many-term branch
restates the obligation as a p-adic many-log problem whose missing
ingredient is a constant polynomial in the reset count — the named open
question this lead points at.

**What would sharpen this.** A theorem-level many-log constant
polynomial in the number of terms at p = 3 (the open question above); or
the pre-registered finite check of the two-log floor on the f = 1
family (exhaustive window scan against the lifting-the-exponent plant
list, with a Poisson count control), which would convert the
instantiation from quoted to exhibited.
