---
name: theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/evidence
desc: |
  Verification suite for L13692 checking MixedShimura.Datum(7) axioms for G_m^6,
  column Hermite normal form, rank-3 independence and Perm 1/2 elimination,
  exhaustive 130-partition constant-bank sweep (123 rank-5 + 5 cycle + 2 mod-2),
  L328 cutoff d <= 97, infinite Type-I V_free family, Ostrowski factorization,
  and 2D optimal W' defect.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/evidence

[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/_index|..]]

[[theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/evidence/main.py|main.py]]: Executable verification suite for `L13692`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g1_tower/L13692_wild_prime_zp_l580_funnel_and_constant_bank/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a) `MixedShimura.Datum(7)` & trinomial irreducibility:** Verifies exact antisymmetry, Jacobi identity, grading, `Small 7`, and Killing form `diag(24, 0..0)` for `G_m^6`, column Hermite normal form `A V = [[d_1, 0], [r, d_2]]`, exact rank-3 multiplicative independence, and Perm 1/2 elimination under both `d_1 >= (g_0 + g_1)/(alpha - 1)` and `h(x_{c_1}) > (alpha/(alpha - 1))*(g_0 + g_1)`.
2. **Clause (b) exhaustive 130-partition constant-bank sweep:** Enumerates all 4140 set partitions of the 8-term `{2, 3}`-unit equation, verifying exactly `130` valid signed partitions = `123` rank-5 (base-anchored `||A^-1||_inf == 5`, all-pairs `== 4`) + `7` rank-deficient (`5` cycle + `2` mod-2), plus `L328` cutoff `d <= 97` and unique 1-circuit solution `(1, 1, 1)`.
3. **Clause (d) `V_free` boundary:** Verifies the infinite positive Collatz family `m_0 = (2^(g_0) + 1)/3`, `m_1 = m_2 = 1`, the 4-term Ostrowski factorization `u^2 + v - u*v - 1 = (1 - u)*(v - u - 1)` and `v_2(Z_0) = g_0` kill, and exact defect `3 = defect(W') = defect(W)` in `G_m^8`.

**What the run cannot show.** The provisional statements-only imports `L13675`, `L13676`, `L13653`, and `L13649` have unreleased proofs and are assumed as premises.
