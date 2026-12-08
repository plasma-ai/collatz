---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace
desc: |
  L13653 (provisional statements-only import from Alpöge EffectiveSubspace.lean):
  effective Schmidt Subspace Theorem with single-exponential threshold
  singleBound(r, R, d, n) and explicit hyperplane height bound
  h_proj(y) <= 4^r (r+1)^2 (1 + h(L)). Tier 0 conditional premise; proof
  unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (EffectiveSubspace.lean), https://alpo.ge/statements_only.tar.gz"
id: L13653
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge EffectiveSubspace.lean; proof unreleased, treated as proved for conditional research).
  Let K be a number field of degree d = deg(K/Q) and r >= 2. For x in K^r \ {0},
  let H_K(x) = (prod_{w | inf} ||x||_w^(w.mult)) * prod_{v nmid inf} ||x||_v be
  the multiplicative relative projective height (named relativeLogHeight in the
  Lean file), h_proj(x) = (1/d) log H_K(x) the projective absolute logarithmic
  height (named affineHeight in the Lean file), h_aff(l) = h_proj(1, l_0, ...,
  l_{r-1}), and h(L) = max_{j < R} h_aff(L_j) for L : Fin R -> K^r. Given a
  finite set T of finite places of K and frame maps f_I, f_F selecting r
  K-linearly independent forms from L at every infinite place w and every
  v in T, let
      Lambda(x) = (prod_{w | inf} prod_{i < r} (|L_{f_I(w,i)} . x|_w / ||x||_w)^(w.mult))
                  * prod_{v in T} prod_{i < r} (|L_{f_F(v,i)} . x|_v / ||x||_v),
  and define
      B(r, R, d, n) = 2^((16*(r + R + 1))^(3r + 70) * (d + 1)^7 * (n + 1)^6 * (floor(log_2((d+1)*(n+1))) + 1)^7).
  Then for all r, R, n in N with r >= 2, every K, L, T, frames (f_I, f_F), and
  x in K^r \ {0} satisfying
  (1) Lambda(x) <= H_K(x)^(-(r + 1/(n+1))), and
  (2) B(r, R, d, n) * (1 + h(L) + log |D_K| + sum_{v in T} log N(p_v)) < h_proj(x),
  there exists y in K^r \ {0} with y . x = 0 and
      h_proj(y) <= 4^r * (r + 1)^2 * (1 + h(L)).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/evidence/_index|evidence/]]: Structural checks for L13653: exact log_2(singleBound) instantiations
including B(3, 4, 1, 0) = 2^(2^567), r = 2 hyperplane-height contradiction,
and exact Schmidt product Lambda(x) = H_Q(x)^(-4) on 3-term S-unit sums.

***

## Source specification and fidelity notes

Imported from `EffectiveSubspace.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/effective_subspace|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict (`MINOR QUIRK`):**

- **Misleading identifier names (IMPORTANT):** `relativeLogHeight` is *multiplicative* ($H_K(x)$, not $\log H_K(x)$), and `affineHeight` is *projective* ($h_{\mathrm{proj}}(x)$, scale-invariant, not $h(1, x)$). Only `formHeight` prepends `1` via `Fin.cons 1 l` to produce a true affine height.
- **Parameter renaming:** `singleBound (n R d t)` uses `n` for dimension `r` and `t` for precision index `n`.
- **Edge cases verified clean:** $r \ge 2$ and `Frames` force $R \ge r \ge 2$; $x \ne 0$ prevents division by zero in `leftHandSide`; at $r = 2$, $h_{\mathrm{proj}}(y) = h_{\mathrm{proj}}(x)$ contradicts the hyperplane height bound, giving an automatic 2-variable effective Subspace/Ridout theorem.

## Collatz scope

- **Primary Shard-1 lever:** Upgrades `L580` (4-term consecutive-anchor hop $m \cdot 3^d + 2^g - m' \cdot 2^{g+d'} = 1$) from qualitative finiteness to an explicit polynomial/radical mantissa exclusion $\max(d \log 3, (g+d')\log 2) \le C_{\mathrm{hop}}(1 + \log\operatorname{rad}(6mm'))$ using $K = \mathbb{Q}$, $r = 3$, $R = 4$, $n = 0$ ($B(3, 4, 1, 0) = 2^{2^{567}}$, hyperplane height $\le 1024$). Also directly effectivizes `L13499`, `L13503`, and `L13512`.
- **Hard obstacle for growing dimension:** `singleBound` grows double-exponentially in dimension $r$, blocking direct attacks on growing-dimension targets (`(LF)`, `L13534`, `L9960`, unbounded-circuit `L526`/`L528`).

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `EffectiveSubspace.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13653` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`MINOR QUIRK`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Apply `L13653` at $r = 3, R = 4, n = 0$ to effectivize `L580` and fixed-dimension $S$-unit bounds (`L13499`, `L13503`, `L13512`).
