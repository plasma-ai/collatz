---
name: alpoge_2026_diophantine_statements/bombieri_lang_hypersurface
title: "bombieri_lang_hypersurface: Uniform single-hypersurface Bombieri–Lang bounds"
desc: |
  Provisional statements-only premise from Levent Alpöge's statements_only
  archive (BombieriLangHypersurface.lean). Effective single-hypersurface
  Bombieri-Lang bounds packing all F-rational points over all number fields
  with [F:Q] <= d and |Delta_F| <= D into one explicit integer hypersurface
  Psi, plus GeneralOver and SizedDataExist.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# bombieri_lang_hypersurface: Uniform single-hypersurface Bombieri–Lang bounds

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** File `BombieriLangHypersurface.lean` (194 lines) in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`).

**Read status.** Claims checked: all definitions and quantifiers were audited against Mathlib and typechecked in Lean 4; the archive contains only `theorem statement : Statement := sorry`, and no proof has been released or verified.

## Statement

Reusing `Bounded`, `Exceptional`, `AlgOfSize`, `QuotOfSize`, `ProjVariety`, `IsDivisorial`, `IsGeneralType`, and `BigDivisorial` identically from `bombieri_lang_conjecture`, `Statement` is the conjunction of four propositions:

1. **`WithForms` (`OneHypersurface (fun g => ack 17 (g + 5))`):** Under the exact hypotheses of `BombieriLangWith` plus $n > 0$: for all $d, D \in \mathbb{N}$, there exists a single homogeneous integer polynomial $\Psi \in \mathbb{Z}[X_0, \dots, X_M]$ whose image in $k[X_0, \dots, X_M]$ does not lie in $V.\mathrm{ideal}$, satisfying
   $$\mathrm{Bounded}\!\left(2^{(G(g)+3)^{g+2}} + 2^{20(d+1)^2 (d \cdot G(g+d)(\lfloor \log_2 D \rfloor + 2) + 1)}\right)\Psi,$$
   such that $\Psi(x) = 0$ for every number field $F/k$ with $[F:\mathbb{Q}] \le d$ and $|\Delta_F| \le D$ and every $x \in V(F)$.
2. **`FromEquations.1` (`GeneralOver (fun g => ack 19 (g + 6))`):** Replaces explicit forms `(m, f, BigDivisorial)` with `IsGeneralType k V.functionField n` and $V.M \le g$, concluding $x_b = 0 \lor \mathrm{Exceptional}(G(g), x \circ T / x_b) \lor \log H_F(x) \le G(g + [F:\mathbb{Q}])(1 + \log|\Delta_F|)$ (relative height).
3. **`FromEquations.2` (`OneHypersurfaceOver (fun g => ack 19 (g + 6))`):** Same single-hypersurface conclusion as `OneHypersurface` using `IsGeneralType` instead of `BigDivisorial`, with complexity bound $2^{(G(g)+3)^{g+2}} + 2^{20(d+1)^2 (G(g+d)(\lfloor \log_2 D \rfloor + 2) + 1)}$.
4. **`SizedDataExist`:** For every number field $k$ and every `V : ProjVariety k` with `IsGeneralType k V.functionField n`, there exist $\theta, b, hb, m, T, f, g_0$ satisfying all sized-data hypotheses of `BombieriLangWith` / `OneHypersurface` for every $g \ge g_0$.

Declaration headers in `BombieriLangHypersurface.lean`:

```lean
namespace BombieriLangHypersurface
def Arithmetic.DivisorialModels.OneHypersurface (G : ℕ → ℕ) : Prop
def Arithmetic.ProjectiveHeights.GeneralOver (G : ℕ → ℕ) : Prop
def Arithmetic.ProjectiveHeights.OneHypersurfaceOver (G : ℕ → ℕ) : Prop
def Arithmetic.VojtaInequality.SchemeSetting.SizedDataExist : Prop
def WithForms : Prop
def FromEquations : Prop
def Statement : Prop
theorem statement : Statement
```

## Comparison to the classical statement

Effective, quantitative, uniform-over-fields ($[F:\mathbb{Q}] \le d$, $|\Delta_F| \le D$) Bombieri–Lang conjecture: packs all rational points over all bounded-degree/discriminant extensions (finitely many by Hermite–Minkowski) into a single explicit integer hypersurface $\Psi \notin V.\mathrm{ideal}$.

## Standing

Provisional statements-only premise: `BombieriLangHypersurface.lean` ends in `theorem statement : Statement := sorry`, its proofs are unreleased, and nothing has been kernel-checked beyond statement typechecking. It is treated as proved for conditional Collatz research; any downstream result using it is conditional on this premise. Read status: claims checked.

**Stage-1 audit verdict:** `CLEAN` (no defects or quirks; $d = 0$ or $D = 0$ is cleanly witnessed by $\Psi = X_b$; `Nat.log 2 D + 2 >= 2 > 1 + log D` for $D \ge 1$; `SizedDataExist` holds at $n = 0$).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/_index|L13643]]
