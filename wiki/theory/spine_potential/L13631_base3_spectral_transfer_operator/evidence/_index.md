---
name: theory/spine_potential/L13631_base3_spectral_transfer_operator/evidence
desc: |
  Exact Python and 256-bit flint.arb verification for L13631: brute-force
  Fraction check of clause (a) at a = 3, direct arb contraction check of
  clause (b.1) at d = 1, a = 3, k = 2, exact 2-limb cube and 3-limb fourth-power
  checks on 505 entries each, and live zero-FFT factored integer certifications
  via clause (c) at d = 4 and d = 5.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:19:40Z
---

# theory/spine_potential/L13631_base3_spectral_transfer_operator/evidence

[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|..]]

[[theory/spine_potential/L13631_base3_spectral_transfer_operator/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python \
    wiki/theory/spine_potential/L13631_base3_spectral_transfer_operator/evidence/main.py
```

Exit status 0 means every check passed. `--quick` finishes in under two
seconds; the default full run finishes in under ten seconds.

**What is checked.**

1. **Exact Base-3 shift-autocorrelation recurrence (clause (a)).**
   Computes $P_{2,y}$, $P_{3,y}$, and $\Gamma_{3,\Delta}^{(3)}(x; y)$ by
   brute force in exact `Fraction` arithmetic at $a = 3$, $y = 1/3$, and
   $\Delta \in \{0, 1, 2, 5\}$, verifying all $108$ identities identically.
2. **Direct finite-rank contraction (clause (b.1)).** Evaluates
   $\overline{W}_2^{(1)}$ and $\overline{W}_3^{(1)}$ directly from exact
   `Fraction` autocorrelations at $d = 1, a = 3, y = 1/3, k = 2$ in 256-bit
   `flint.arb` and verifies $\overline{W}_3^{(1)} \le \mathcal{T}_{1, 1/3, 2}^{(3)}(\overline{W}_2^{(1)})$
   at all $18$ matrix entries.
3. **Exact multi-limb integer identities (clause (c)).** Verifies
   `cube_2limb_int64` on $505$ entries in $[0, 2^{24})$ (including
   $0, 1, 2, 2^{24}-1$) and `fourth_power_3limb_int64` on $505$ entries in
   $[0, 2^{21})$ (including $0, 1, 2, 2^{21}-1$) against arbitrary-precision
   Python `int`.
4. **Live zero-FFT factored exact integer certification (clause (c)).**
   Runs heuristic float64 FFT power iteration only to propose $V$, then
   runs the zero-FFT two-pass integer certification with pre-operation
   `int64` overflow guards and 256-bit `flint.arb` folded weights and tail
   ceilings:
   - `--quick` certifies $d = 4$, $y = 21/50$ across all three orders
     $k \in \{2, 3, 4\}$ (checking `int64`, 2-limb 72-bit, and 3-limb 84-bit
     paths).
   - Default full mode additionally certifies $d = 5$, $y = 21/50$ at
     $k = 2$ and $k = 3$, confirming $3^{k-1} \Lambda^k < 1.02$.

**What the run cannot show.** Finite instances confirm the identities,
contraction, multi-limb arithmetic, and clause (c) certification pipeline
on explicit parameters; the general statements for all $a, d, k, y$ are
proved in [_proof.md](../_proof.md).
