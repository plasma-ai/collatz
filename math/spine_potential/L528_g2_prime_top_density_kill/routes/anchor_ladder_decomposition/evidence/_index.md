---
name: spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence
desc: |
  Machine evidence for the route's kill battery: step (i)'s exact block
  reassembly of S(N) at tame endpoints (main.py), and steps (ii)-(iii)
  (steps_ii_iii.py) — per-block packing-vs-mass domination on honest
  orbits at depth cuts 2/3/4 with both word controls correctly denied
  the fixed-integer packing price.
tags: []
sources: []
created: 2026-07-29T22:15:00Z
updated: 2026-07-30T01:40:48Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence/main.py|main.py]]:
stdlib only, exact `int`/`Fraction` arithmetic throughout, no floating
point on any decisive path. Exits nonzero on any reassembly, telescope,
reset-law, or packing-envelope failure, or on an empty decisive test
class.

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence/mechanical_word.py|mechanical_word.py]]:
the certified mechanical-word generator steps_ii_iii.py loads for its
step-(iii) control (certified rational enclosures of log_3 2; zero
ambiguous-floor fallbacks on every run recorded here).

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence/steps_ii_iii.py|steps_ii_iii.py]]:
steps (ii)–(iii) of the battery (detailed below the step-(i) record).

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
and nothing here assumes it. No finite run bears on SC_HIRC itself.

***

[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence/steps_ii_iii.py|steps_ii_iii.py]]:
steps (ii)–(iii) of the battery, same arithmetic law (reuses main.py's
classified prefixes and the certified mechanical-word generator filed as
[[spine_potential/L528_g2_prime_top_density_kill/routes/anchor_ladder_decomposition/evidence/mechanical_word.py|mechanical_word.py]]).
Exits nonzero on any honest-orbit price failure at any depth cut, or if
either word control receives a fixed-integer packing price.

**What it checks.** Step (ii): on a bounded census of genuine positive
orbits, at every tested tame endpoint and pd-cut block, both the plain
and the depth-stratified (cuts 2, 3, 4) exact
`x_r · P_envelope · Σ 1/x_j` diagnostics dominate the block's
reciprocal-A mass, recording exact minimum slack. Step (iii): the same
decomposition on the certified critical mechanical word and on the
exact 2-adic period point 1/5 under the capped (100)^∞ stream must
reassemble cleanly while the fixed-integer packing price stays
UNAVAILABLE (mechanical: no one fixed positive integer supplies
pairwise-distinct block values, per-prefix realizers excluded by the
registered fence; periodic: nonintegral repeating realizer). A wider
deterministic run of the same script (`--small-seed-max 127
--small-steps 128 --reference-steps 384 --large-seeds 3 --large-bits 96
--control-steps 4096`) covered 210 record/depth-cut combinations, 9,393
tame endpoints, 522,222 blocks, 413,085 nonempty priced blocks, zero
failures, least exact price/mass ratio 194/125 at every depth cut, with
controls reassembling over 3,434 and 2,891 blocks and correctly
unpriced.

**Scope honesty.** The step-(ii) domination is termwise —
`1/A(j) = x_r·P(j)/x_j ≤ x_r·P(b)/x_j` with `P(b)` replaced by its
registered L326 envelope — so it cannot fail on honest orbits once the
factorization and envelope are accepted; the observed minimum 194/125
is the envelope constant on a tight one-term block, never emergent
contraction. The leg verifies implementations and the realizer fence;
the route's open content is the clock-coupling/summability residual,
untouched by any finite run here.
