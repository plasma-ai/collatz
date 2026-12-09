---
name: theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence
desc: |
  Verification suite for L13677 checking L13653 top-node monotonicity,
  inductive closure of Effective Evertse L_eff across |S_0| in {0, 1, 2, 5, 20},
  dual-prime (K, J') partition, weighted Evertse recursion E_wt and U(M),
  L13653 vs L13637 crossover at n_eps = 40 on L4770, and L4771 Z_a non-vacuity.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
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
3. **Weighted Effective Evertse `E_wt(r, A)` and `{2, 3}`-unit `U(M)`:** Evaluates `log_2 E_wt(r, A)` and `log_2 U(M)` recursively in 250-digit arithmetic (`mpmath`) across `r = 2, 3, 4` (`A in {1.0, 2.5, 100.0}`) and `M = 2, 3, 4, 5`, verifying strict monotonicity and exact base/step closure inequalities.
4. **Effective `L4770` (`L13653` vs `L13637` crossover) and `L4771`:** Certifies exact `E(2, 3, 1, 0)` and `E(2, 3, 1, 1)`, compares `log_2 log_2 C_eps^Sub` directly against `log_2 log_2 C_eps^abc = 12*n_eps + 90 + o(1)` confirming `C_eps^abc < C_eps^Sub` for all `0 <= n_eps <= 39` and `C_eps^Sub < C_eps^abc` for all `n_eps >= 40` (crossover between `n_eps = 39` and `n_eps = 40`), checks exact `(Z)` slack `<= 11` for `eps <= 1/10`, and checks `Z_a = 7(3^(3a + 2) - 1)/22` integral `Dset` non-vacuity.

**What the run cannot show.** The provisional statements-only imports `L13653` and `L13637` have unreleased proofs and are assumed as premises.
