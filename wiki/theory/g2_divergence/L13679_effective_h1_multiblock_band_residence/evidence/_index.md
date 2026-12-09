---
name: theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/evidence
desc: |
  Verification suite for L13679 checking L13587 recursion multipliers and
  singleBound monotonicity, L13588 (5/7) s* and Steps 1-4 inequalities with
  explicit B_sub, L13591 plane-count constant C(eta) and gamma_shift(9/1000)
  < 1/2, and L13611/L13633 window-maximum exponents.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/evidence

[[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_index|..]]

[[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/evidence/main.py|main.py]]: Executable verification suite for `L13679`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/evidence/main.py

Exit status 0 means every check passed. Both full and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a) (`L13587`):** Verifies the exact recursion multiplier `Lam * (2*Lam)^(k-1) + (2k-1)*Lam <= (3*Lam)^k` for `1 <= k <= 14`, `Lam >= 2`, and `singleBound` monotonicity + hyperplane domination across `k = 1..7`.
2. **Clause (b) (`L13588` / `L13613`):** Verifies `s* in (0.57685067, 0.57685068)`, `(5/7) s* in (0.4120361985, 0.4120361986) < 1/2`, all Steps 1–4 finite-size inequalities of `L13588(a)` under `B >= max(B_0, ceil(16/eps), B_sub)`, and the Clause `(b2)` envelope-drift and tolerance closure inequalities driven by `B_sub`, `B_low`, `B_fam`, and `B_word`.
3. **Clause (c) (`L13591`):** Verifies parameter margins, explicit plane-sum constant `C(eta)`, and exact `gamma_shift(9/1000) in (0.49944576, 0.49944577) < 1/2`.
4. **Clause (d) (`L13611` / `L13612` / `L13633`):** Verifies exact rational window-maximum exponents (`10000/5719 > 1.748557`, `10000/5711 > 1.751006 > 7/4`, `4999/10000 < 1/2`).

**What the run cannot show.** The provisional statements-only import `L13653` has an unreleased proof and is assumed as a premise.
