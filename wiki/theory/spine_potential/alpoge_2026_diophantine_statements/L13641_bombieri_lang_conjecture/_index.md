---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture
desc: |
  L13641 (provisional statements-only import from Alpöge
  BombieriLangConjecture.lean): weak and effective Bombieri-Lang (ack 17),
  strong Lang-Vojta over finitely generated rings of char 0, and Brody
  hyperbolic finiteness. Tier 0 conditional premise; proof unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (BombieriLangConjecture.lean), https://alpo.ge/statements_only.tar.gz"
id: L13641
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge BombieriLangConjecture.lean; proof unreleased, treated as proved for conditional research).
  All four conjectures hold:
  (1) BombieriLang: for every number field k, every projective variety V/k of
  dimension n > 0 of general type, and every number field F/k, V(F) is not
  Zariski dense in V.
  (2) BombieriLangWith(g -> ack(17, g+5)): for every g in N, number field
  k = Q(theta), projective variety V/k with M + m <= g, coordinate transcendence
  basis t = (X_{T(l)}/X_b) with AlgOfSize g and BigDivisorial pluricanonical
  forms f_0, ..., f_n of QuotOfSize g, every F/k and x in V(F) with x_b != 0
  satisfies either Exceptional(ack(17, g+5), x_T / x_b) or
      (log H_F(x)) / deg(F/Q) <= ack(17, g + deg(F/Q) + 5) * (1 + log |D_F|).
  (3) LangVojtaGenerated: for every finitely generated field k/Q of char 0,
  every model Y of log general type with respect to degree-d boundary g_0, ...,
  g_{s-1} not all vanishing on Y, there exists homogeneous G not vanishing on Y
  such that for every finitely generated F/k and finite T subseteq F, the
  integral-closure(Z[T])-points of Y \ (D union V(G)) are finite.
  (4) HyperbolicFinite: for every number field k embedded in C and homogeneous
  G over k, if V(G)(C) is Brody hyperbolic (no nonconstant entire curve
  C -> V(G)), then V(G)(F) in P^(N-1)(F) is finite for every number field F/k.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/evidence/_index|evidence/]]: Structural checks for L13641: exact Bounded g P size-primitive checks on
Fermat quartic X^4 + Y^4 - Z^4 = 0, genus formula (d-1)(d-2)/2 >= 2 for
plane curves of general type, and log-canonical degree check on P^1 \ {0,1,inf}.

***

## Source specification and fidelity notes

Imported from `BombieriLangConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See [[../library/alpoge_2026_diophantine_statements/bombieri_lang_conjecture|the library result page]] for the full transcription and header-only Lean signatures.

**Stage-1 audit verdict:** `CLEAN` (zero formalization quirks; all edge cases $m = 0$, $n = 0$, $d = 0$, and non-geometrically-integral `ProjVariety` verified sound).

## Collatz scope

`LangVojtaGenerated` yields qualitative finiteness for $S$-integral points on log-general-type pairs $(Y, D)$ even over finitely generated function fields (subsuming qualitative Evertse for `L580` and fixed-$r$ `L13499`), while `BombieriLangWith` gives effective height bounds at `ack 17`. For quantitative Collatz $S$-unit problems, `L13653`, `L13674`, and `L13647` are much sharper.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/evidence/main.py
```

## Current standing

Proved, tier 0 — provisional statements-only import. The source file `BombieriLangConjecture.lean` in `https://alpo.ge/statements_only.tar.gz` (SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`) states `theorem statement : Statement := sorry`; its proofs are unreleased and have not been locally rebuilt or kernel-replayed. It is treated as proved for conditional Collatz research, and any downstream theorem consuming `L13641` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit against Mathlib and Lean 4 typecheck completed (`CLEAN`).
- [x] Library result page, theory import card, and runnable structural checks assembled.
- [ ] Replace provisional standing if and when proofs are released and independently kernel-checked.

**Next:**

1. Use `LangVojtaGenerated` for qualitative finitely-generated-ring finiteness; use `L13674` or `L13647` when effective bounds are needed.
