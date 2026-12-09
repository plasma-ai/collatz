---
name: theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/evidence
desc: |
  Verification suite for L13682 checking exact E(3, 4, 1, 0) = 2^567,
  r = 2 descent absorption, L13649 fixed-gap constant comparison, real-orbit
  4-term hop identities and gcd(m 3^d, m') | (2^g - 1), W-hop L580(b)
  bridges (W = 1..5), and change-of-depth n_* = 81, d >= 435, and M_0 guard.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/evidence

[[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|..]]

[[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/evidence/main.py|main.py]]: Executable verification suite for `L13682`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a1)–(a2) (`L580(a)`):** Verifies exact integer `E(3, 4, 1, 0) == 2^567`, `r = 2` descent absorption (`log_2 E(2, 3, 1, 1) < 525 << 567`), `3^(2^420) << 2^(2^567)`, and real-orbit consecutive anchor hops (`x_0 + x_1 + x_2 = 1`, primitivity, `rad(x_0 x_1 x_2) = rad(6 m m')`, `c != 0`, and `gcd(m 3^d, m') | (2^g - 1)`).
2. **Clause (b) (`L580(b)` `W`-hop bridges):** Verifies 15 real `W`-hop bridges (`W = 1..5`) for `2W + 2` terms, strict 2-adic valuation ladder, endpoint-only radical `rad(6 m_0 m_W)`, and the linear-in-`ln rad_T` hypergraph inequality.
3. **Clause (c) (Change-of-depth `d_0 <= 2^567`):** Certifies in 256-bit `flint.arb` and exact integer arithmetic: `n_* = 81`, `(5 log_2 6 + 1/2)/82 <= 1/6`, `E(2, 3, 1, 81) / 2^567 < 0.76` (hence `d_0 <= 2^567`), exact `v_2(K) = d`, `K != 0`, `0 < C_f < 2 F_f`, `|K| < 2 b < 2^(4d+1)`, Display (4) rounding slope turning positive at `d = 435` (`s(435) * 2^429 >> 5 * 435`), direct `(4) => (5)` congruence implication on `(w_4, w_5)`, and the universal `M_0` guard across `A in [10^-6, 10^100]`.

**What the run cannot show.** The provisional statements-only imports `L13653` and `L13649` have unreleased proofs and are assumed as premises.
