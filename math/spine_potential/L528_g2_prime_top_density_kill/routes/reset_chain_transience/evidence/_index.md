---
name: spine_potential/L528_g2_prime_top_density_kill/routes/reset_chain_transience/evidence
desc: |
  Machine evidence for the route's foundation: an independent exact
  re-verification of the pd reset law on thousands of consecutive-pd
  gaps at large scales, with full pd/fd classification of every sampled
  prefix and a certified D3 horizon.
tags: []
sources: []
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T17:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/reset_chain_transience/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/reset_chain_transience/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/reset_chain_transience/evidence/main.py|main.py]]:
stdlib only, exact integer arithmetic throughout, no floating point. Exits
nonzero on any identity failure, on fewer than 500 classified gaps, or if
the sample fails to reach values beyond 64 bits.

***

**What it checks.** The route's foundation, independently re-implemented:
for consecutive pd times s < s' with gap L = s' − s on a T-orbit,

    3 v2(x_{s'} + 1) = D3(x_{s+1}) + 2(L − 1),   exactly,

with "pd" computed from scratch — D3 is evaluated by backward recursion
D3(x_k) = max(3 v2(x_k+1), D3(x_{k+1}) − 2) off a terminal value taken at
the certified horizon H(x) = floor(12.5 log2(x+1)) + 1 (certificate
3^75 < 2^119, asserted at run time), never imported from the route's
derivation. Each open interval between consecutive selected pd times is
additionally checked to contain no pd index, so the gaps are genuinely
consecutive.

**Committed profile.** Twelve deterministic seeds (rng seed 20260729) at
starting bit-lengths 96–112, 384 T-steps per seed: 2,657 consecutive-pd
gaps (2,565 distinct endpoint/gap records), maximum gap 19, maximum
sampled value bit-length 112, zero intervening pd indices, zero identity
failures. The same script at width 32 (a bounded probe run) classified
7,006 gaps with values past bit-length 118 and zero failures.

**What it does not check.** Nothing here touches the route's unproved
content — the liminf-form excursion inequality coupling banked funding to
reset seeds. The law verified is the coordinate identity only.
