---
name: theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence
desc: |
  Exact Python and 256-bit flint.arb verification for L13630: brute-force
  Fraction check of clause (a) at b = 5, direct arb contraction check of
  clause (b.1) at d = 2, b = 4, k = 3, and live zero-float exact integer
  certifications via clause (c) at d = 6 and d = 8.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence

[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|..]]

[[theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/spine_potential/L13630_base2_spectral_transfer_operator/evidence/main.py
```

Exit status 0 means every check passed. `--quick` finishes in under one
second; the default full run finishes in under five seconds.

**What is checked.**

1. **Exact Base-2 shift-autocorrelation recurrence (clause (a)).**
   Computes $\Gamma_{b,\Delta}(d; z)$ directly by brute force in exact
   `Fraction` arithmetic at $b = 5$ ($32$ residues) for both $z = 3/5 < 1$
   and $z = 7/5 > 1$ across $\Delta \in \{-2, -1, 0, 1, 2, 3\}$ and verifies
   all $384$ identities exactly.
2. **Direct finite-rank contraction (clause (b.1)).** Evaluates
   $\overline{W}_3^{(2)}$ and $\overline{W}_4^{(2)}$ directly from exact
   `Fraction` autocorrelations at $d = 2, b = 4, z = 3/5, k = 3$ in
   256-bit `flint.arb` and verifies $\overline{W}_4^{(2)} \le \mathcal{T}_{2, 3/5, 3}^{(2)}(\overline{W}_3^{(2)})$
   at all $8$ matrix entries.
3. **Zero-float exact integer certification (clause (c)).** Runs multigrid
   power iteration only to propose a strictly positive integer vector
   $V \in \mathbb{Z}_{\ge 1}^{P_d \times 2^d}$, then verifies
   $q_R^k (A_0^k + A_1^k) \le (p_R V)^k$ in exact arbitrary-precision Python
   integers with zero floating-point rounding and encloses
   $\frac{1}{2}\log_2(p_R / (v^2 q_R))$ in 256-bit `flint.arb`.
   - `--quick` certifies $(d=6, k=2, z=13/10)$ and $(d=6, k=3, z=3/5)$,
     checking that each strictly beats $F_{k,1}(z)$ and exceeds the
     universal lower bound $F_k^{\mathrm{lb}}(z)$.
   - Default full mode additionally certifies $(d=8, k=2, z=13/10)$ and
     $(d=8, k=32, z=13/10)$, confirming both strictly beat the direct
     $b = 20$ moment rates (`0.951645817` and `0.718047434`).

**What the run cannot show.** Finite instances confirm the identities,
contraction, and clause (c) certification pipeline on explicit parameters;
the universal quantifiers over all $b, d, k, z$ are established by the
proof in [_proof.md](../_proof.md).
