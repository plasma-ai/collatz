---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights
desc: |
  L13642 (provisional statements-only import from Alpöge
  BombieriLangHeights.lean): 10 effective Bombieri-Lang, Lang-Vojta, and
  Kobayashi-hyperbolic height theorems (ack 17 to ack 21) plus a partial
  recursive hyperbolic height algorithm. Tier 0 conditional premise; proof
  unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (BombieriLangHeights.lean), https://alpo.ge/statements_only.tar.gz"
id: L13642
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge BombieriLangHeights.lean; proof unreleased, treated as proved for conditional research).
  Conjunction of WithForms, FromEquations, and ExplicitlyComputed (10 effective
  height theorems):
  (1) WithForms.1 (LangVojtaWith at ack(17, g+5)): for a bounded-size Pair P
  with n+1 divisorial log-m-forms of QuotOfSize g and independent ratios, every
  specialization y in F^(M+1) is either Exceptional(ack(17, g+5), y o T) or
      (log H_F(y))/deg(F/Q) <= ack(17, g+5)*truncCount_P(y) + ack(17, g+deg(F/Q)+5)*(1 + log |D_F|).
  (2) WithForms.2 (LogFormsAreDivisorial): every algebraic log form is divisorial.
  (3)-(5) ProjectiveHeights.Level (ack 19), General (ack 19), and Special
  (ack 21): removing QuotOfSize and decomposing points of large relative height
  log H_F(y) onto positive-dimensional non-general-type sites of size <= ack(21, g+5).
  (6) ProjectiveHeights.Hyperbolic (ack(21, g+6)): relative height bound for
  Brody-hyperbolic or Kobayashi-hyperbolic-modulo-{h=0} cones over Q(theta).
  (7)-(9) LogarithmicHeights.General (ack 19), Special (ack 21), and Hyperbolic
  (ack 21): logarithmic counterparts adding G(g)*count(B, e, y) (or boundary)
  to the RHS.
  (10) ExplicitlyComputed (HyperbolicAlgorithm): there exists a partial
  recursive function halting on every valid encoding of a projective cone V(G)
  over Q(theta) Kobayashi hyperbolic modulo V(H), outputting C in N such that
  log H_F(y) <= C * (1 + log |D_F|) for all F of degree d and y in V_t(G)(F) \ V_t(H)(F).
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/evidence/_index|evidence/]]: Structural checks for L13642: exact off-boundary truncated counting function
on P^1 \ {0, 1, inf}, verification of the relative-vs-absolute height scaling
factor [F:Q], and Ackermann level ordering across WithForms/FromEquations.

***

## Source specification and fidelity notes

Imported from `BombieriLangHeights.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/bombieri_lang_heights|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict (`MINOR QUIRK`):**

- **`finsum = 0` junk value on the boundary $D$:** In `Pair.truncCount` and `HeightTransfer.count`, if $\forall j, B_j(y) = 0$ ($y \in D$) while $y_0 = 1$, then $v(B_j(y)) < v(y_0)^{e_j}$ holds at all infinitely many finite places, so Mathlib's `∑ᶠ` returns `0`. Soundness of `Statement` is preserved (either `Exceptional` triggers automatically or $\exists j, B_j(y) \ne 0$ is required), but callers must verify $y \notin D$ before using `truncCount` or `count`.
- **Mixed relative vs. absolute height normalization:** `WithForms` divides by $[F:\mathbb{Q}]$ (absolute height), while `FromEquations` and `ExplicitlyComputed` use relative height $[F:\mathbb{Q}] h_{\mathrm{abs}}$. Track the $[F:\mathbb{Q}]$ factor when transferring bounds across sections.

## Collatz scope

`LogarithmicHeights.General`, `Special`, and `Hyperbolic` directly effectivize $S$-integral points on log-general-type pairs $(X, B)$ (hitting `L580` and fixed-$r$ `L13499`), and `HyperbolicAlgorithm` provides a computable bound for any verified Kobayashi-hyperbolic Collatz variety. However, `ack 17`–`ack 21` bounds are much weaker than `L13674` (`VojtaConjecture`, `tower 3`) and `L13653` (`EffectiveSubspace`), and fixed ambient dimension $M \le g$ blocks growing-length targets.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `BombieriLangHeights.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13642` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`MINOR QUIRK`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Enforce $y \notin D$ and consistent height normalization whenever invoking `L13642`; prefer `L13674` or `L13653` when elementary constants suffice.
