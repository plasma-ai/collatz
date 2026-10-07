---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/esteady_coset_minimum
desc: |
  Closed (refuted): recorded against re-derivation; transposing the windowed
  coset-minimum geometry of the center gate to the E-steady anchors dies at the
  one-coset collapse — the <2>-coset space mod 3^D is a SINGLE coset with
  minimum 1, because 2 is a primitive root mod 3^k for every k. Consistent with
  L557(c) (tier 0). Reopens only on a genuinely different conductor family (a
  modulus at which <2> has index > 1 and the anchor stream actually cuts
  cosets).
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-08-01T06:48:00Z
updated: 2026-10-07T21:13:44Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/esteady_coset_minimum

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

***

**Status: dead.** Recorded to prevent re-attempting a transposition that
looks natural from the center gate's side.

**The idea.** The windowed_minimum_bound door seeks lower bounds on
windowed least representatives of `⟨2⟩`-cosets modulo the S-unit
conductors `|2^A − 3^K|`; the E-steady face carries
anchor streams with their own conductor tower — transpose the
coset-minimum geometry to the anchors and read repulsion there.

**The obstruction (exact).** The `⟨2⟩`-coset space mod `3^D` is ONE
coset with minimum 1: 2 is a primitive root mod `3^k` for every
`k ≥ 1`, so `⟨2⟩ = (Z/3^D)^×` and the coset decomposition carries no
information — there is nothing to force large. The exhibit is the
coset-collapse leg (part E, `ord(2 mod 3^k) = 2·3^(k−1)` for
`k = 1..11`) of
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/fifth_wall_kick_forcing/evidence/_index|fifth_wall_kick_forcing/evidence]]'s
`verify_core.py` (exit 0 when recorded). Consistent with L557(c)
(tier 0 in the live ledger): among the positive powers of 3 the only
S-unit conductor is `3 = |2^2 − 3^0|`, so the center gate's conductor
family meets the prime-power-3 tower only at 3.

**Reopen condition.** A genuinely different conductor family: a
modulus family at which `⟨2⟩` has index > 1 AND the E-steady anchor
stream provably cuts coset families (not merely inhabits the full
group). Absent both legs, any later attempt re-walks this death.
