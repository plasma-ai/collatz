---
name: theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence
desc: |
  Verification suite for L13677 checking L13653 top-node monotonicity,
  inductive closure of Effective Evertse L_eff across |S_0| in {0, 1, 2, 5, 20},
  dual-prime (K, J') partition, weighted Evertse recursion E_wt and U(M),
  L13653 vs L13637 dominance on L4770, and L4771 Z_a non-vacuity.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence

[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|..]]

[[theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence/main.py|main.py]]: Executable verification suite for `L13677`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence/main.py

Exit status 0 means every check passed. Both full and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Primitive-scaling and `r = 2` exclusion:** Verifies `4^r (r + 1)^2 < B(r, R, 1, 0)` across `2 <= r <= 30`, including `144 < B(2, 3, 1, 0)`.
2. **Effective Evertse `L_eff` top-node monotonicity and inductive closure:** Verifies strict top-node dominance across recursion depths (`n <= 40`, `t_0 <= 1000`), uniform Case-2 hyperplane overhead domination across `|S_0| in {0, 1, 2, 5, 20}` and `2 <= m <= 49`, full Subcases 2a and 2b closure, and a concrete dual-prime `(K, J')` partition test.
3. **Weighted Effective Evertse `E_wt(r, A)` and `{2, 3}`-unit `U(M)`:** Verifies monotonicity of `E_wt` and `U(M)` and exact base/step inequalities for `r = 2, 3, 4` and `M = 2, 3, 4`.
4. **Effective `L4770` (`L13653` vs `L13637`) and `L4771`:** Certifies exact `E(2, 3, 1, 0)` and `E(2, 3, 1, 1)`, strict dominance `C_eps^Sub < C_eps^abc` for all `n_eps >= 0`, exact `(Z)` slack `<= 11` for `eps <= 1/10`, and `Z_a = 7(3^(3a + 2) - 1)/22` integral `Dset` non-vacuity.

**What the run cannot show.** The provisional statements-only imports `L13653` and `L13637` have unreleased proofs and are assumed as premises.
