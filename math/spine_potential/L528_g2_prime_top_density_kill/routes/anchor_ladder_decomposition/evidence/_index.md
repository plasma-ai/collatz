---
name: spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence
desc: |
  Machine evidence for the route's step (i): the exact block
  decomposition of the supercritical mass S(N) at tame endpoints over
  consecutive-pd segments reassembles byte-exactly, with the L325(c)
  telescope, the reset law, and the registered packing envelopes
  checked per block on integer orbits and the capped rational control.
tags: []
sources: []
created: 2026-07-29T22:15:00Z
updated: 2026-07-29T22:15:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence/main.py|main.py]]:
stdlib only, exact `int`/`Fraction` arithmetic throughout, no floating
point on any decisive path. Exits nonzero on any reassembly, telescope,
reset-law, or packing-envelope failure, or on an empty decisive test
class.

***

**What it checks.** Step (i) of the route's kill battery, sharpened to the
exact statement the script tests. With the pd times in [0, N) augmenting
the two endpoint fragments into blocks B_i = [b_i, b_{i+1}), A(n) =
3^{O(n)}/2^n, and the block's endpoint-filtered supercritical submass
Q_i^sc(N) = Σ_{j∈B_i, w_j=1, A(j)<A(N)} 1/A(j), the tested reassembly is

    S(N) = Σ_i (A(N)/3) · Q_i^sc(N),   byte-exactly as canonical fractions.

Per block it also checks the unfiltered L325(c) telescope Q_i =
3·x_0(P_{b_i} − P_{a_i}) on distinct-value integer prefixes, the
consecutive-pd reset law 3·v2(x_{s'}+1) = D3(x_{s+1}) + 2(s'−s−1) at
genuine reset boundaries, and two diagnostic packing envelopes (the
L326-shaped P-cap weakening P_b < (194/125)·⌈(3b−2)^{1/9}⌉ and the
depth-stratified capacity #{x ∈ [2^j, 2^{j+1}) : v2(x+1) ≥ 3} ≤ 2^{j−3}+1)
— prices attached to the table, correctly marked inapplicable on the
periodic rational control, whose values repeat and are nonintegral.

**Committed profile** (the script's bare run, deterministic): 137 orbit
records — the odd seeds ≤ 255 (a bounded subset of L581's least-realizer
census), reference seeds 703 and 26623, and six deterministic 96–112-bit
seeds on the reset evidence's RNG profile (rng seed 20260729) — plus the
exact 2-adic rational orbit of 1/5 under the capped (100)^∞ stream:
6,807 tame endpoints, 354,023 block instances, 350,370 genuine
consecutive-pd reset blocks, zero failures. A wider deterministic run of
the same script (flags: `--small-seed-max 511 --large-seeds 12`) covered
271 records, 14,586 tame endpoints, 690,544 blocks, zero failures; the
periodic control reassembled S = 1/2 and received no illicit
distinct-integer packing price.

**What it does not check.** The decomposition half only. L325(c)
telescopes the UNFILTERED block mass Q_i, never the endpoint-dependent
supercritical submass Q_i^sc(N): controlling that filter across the
anchor and tame clocks is exactly the route's clock-coupling residual,
and nothing here assumes it. No packing-vs-mass dominance (step (ii)) and
no mechanical-word control (step (iii)) is tested here, and no finite run
bears on SC_HIRC itself.
