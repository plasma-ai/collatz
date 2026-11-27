---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/reprice_by_s_discriminator
desc: |
  Open route (lead): the corrected Chebotarev pricing of breaking
  primes and its empirical discriminator. Lemma P1 verifies at theorem
  level, but the corollary re-pricing mis-conditions by a factor S —
  making the T7 splitting door finite-range and the size/capacity door
  structurally unavoidable. The discriminator: a complete prime-S
  factorization sweep through periods ~45–75, where one found breaking
  prime settles the pricing and hands the front its first live prime-S
  residual layer.
tags: []
sources: []
status: open
created: 2026-07-31T16:05:00Z
updated: 2026-11-25T16:02:42Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/reprice_by_s_discriminator

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

***

**Status: open.** Lead language throughout. Serves the roadmap's
door-weighting on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/general_orbit_cardinality_criterion/_index|general_orbit_cardinality_criterion]],
where the corrected corollary re-pricing is folded in place (the
decisive strata evidence lives there). Periodic-face material only;
the wall prices every import (L260 tier 0, L261 tier 0, L321 tier 0).

**What stands.** Lemma P1 verifies at theorem level (proof complete for
all ℓ including ℓ = 2; Kummer degree ℓ^{e−1}(ℓ−1)·ℓ^e exact for base 3
— the ℓ = 2 entanglement caveat is real in general via √2 ∈ Q(ζ_8) but
vacuous for base 3; density 1/(S(S−1)) for prime S exactly Chebotarev). The
corollary's re-pricing MIS-CONDITIONS by a factor S: splitting is
implied by p | F ∧ p ≡ 1 (mod S) — P1's own content — not an
independent 1/S thinning, so expected breaking primes are
≈ ln ln F/(S−1) per layer. Strata test decides FOR the corrected rate
(obs/E_page grows like ℓ^e, up to 27.8× at ℓ^e = 19; obs/E_corr flat
0.5–1.5); a fresh sweep of all 32 prime-S layers of periods 29–44
completely factored found zero breaking primes — consistent with both
pricings at this depth (corrected expectation ≈ 0.8, P(0) ≈ 0.45): the
sweep does not discriminate, the strata test does. The over-all-primes
density has a formal statement in
[[../library/mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div|the theorem tendsto_split_primeIdealZetaSum_div of a community Lean formalization]]:
for the field Q(3^{1/S}), whose normal closure is Q(ζ_S, 3^{1/S}), it gives
the primes that split completely the Dirichlet density
1/[Q(ζ_S, 3^{1/S}):Q], which is 1/(S(S−1)) for prime S by a degree count
supplied separately; it is an outside Lean proof, not built here, it gives
no error term and nothing uniform in S, it says nothing about the prime
divisors of 3^Δ − 2^S, where the re-pricing mis-conditions, and it supports
no claim.

**Consequence.** The T7-prime splitting door is FINITE-RANGE
(cumulative expectation diverges, ≈ 0.1/period past ~28; first failure
plausibly in periods ~35–70) — the size/capacity door ([T3]/[PC]) is
structurally unavoidable, not a fallback for rare accidents.

**Posed sub-problem (the discriminator; spawnable, compute-heavy).**
Extend complete prime-S factorizations through periods ~45–75
(ECM/SNFS-grade, or opportunistic partial factorization + cofactor
primality). One found breaking prime settles the pricing empirically
AND hands the front its first live prime-S residual layer (P1 then
forces its complete splitting — a free consistency check); continued
zero through ~75 (corrected expectation ≳ 3) is evidence against the
random-index model on this family.

**Sign-site.** The lane is coset-blind in the modulus; sensitivity is
confined to ℓ = 2 legs exactly (flips under a plus-form twin conductor
reading; unchanged on odd-ℓ legs). The +1 enters at the conductor
itself: `3^Δ = 2^S` in `F_p^*` is its fingerprint.
