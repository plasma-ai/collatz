---
name: alpoge_2026_diophantine_statements/fueter_polya_explicit
title: "fueter_polya_explicit: explicit tower(6, 421) threshold for rational injectivity of x^n + 3 y^n, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (FueterPolyaExplicit.lean, 21 lines, theorem statement : Statement := sorry;
  proofs unreleased). States that for every odd natural number n >= tower(6,
  421), the polynomial map (x, y) |-> x^n + 3 y^n from Q x Q to Q is injective,
  resolving Harvey Friedman's problem with a single-expression explicit bound.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# fueter_polya_explicit: explicit tower(6, 421) threshold for rational injectivity of x^n + 3 y^n, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `FueterPolyaExplicit.lean` (21 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: the 21-line statement was read against Mathlib
4 (`Odd`, `Function.Iterate`, `Function.Injective`); no proof was read
(`theorem statement : Statement := sorry` in the archive) and nothing was built
locally.

## Statement

Let $T_6(z) = (x \mapsto 2^x)^{[6]}(z) = 2^{2^{2^{2^{2^{2^z}}}}}$ (`tower 6 z`).
Then `Statement` (`Arithmetic.Deduction.RationalValues.InjectiveFrom 421`)
asserts:

For every odd natural number $n \ge T_6(421) = 2^{2^{2^{2^{2^{2^{421}}}}}}$,
the map
$$(x, y) \mapsto x^n + 3 y^n \quad : \quad \mathbb{Q} \times \mathbb{Q} \to \mathbb{Q}$$
is injective.

The declaration headers in `FueterPolyaExplicit.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace FueterPolyaExplicit
namespace Arithmetic.Deduction.RationalValues
def InjectiveFrom (z : ℕ) : Prop
end Arithmetic.Deduction.RationalValues

def Statement : Prop
theorem statement : Statement
end FueterPolyaExplicit
```

## Comparison to the classical statement

Directly resolves Harvey Friedman's polynomial-injection problem (existence of
a polynomial injection $\mathbb{Q}^2 \to \mathbb{Q}$, proved conditionally on
Bombieri–Lang by Poonen 2010) with a clean single-expression explicit threshold
$T_6(421)$, strictly sharper than the fifth conjunct of
[[alpoge_2026_diophantine_statements/fueter_polya_conjecture|fueter_polya_conjecture]]
(whose `24 + 2 * termsConst` has tower height ~8–9). It contains only the
rational-injection statement and omits `PairingUnique`, `NotOntoNat`,
`NoIntPairing`, and `NoRatPairing`.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`FueterPolyaExplicit.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** `Odd n` in Mathlib is $\exists k \in \mathbb{N},\; n = 2k + 1$,
and `(fun x : ℕ => 2 ^ x)^[6] 421` is exact 6-fold iteration. There are no
subtraction, division, or empty-set edge cases. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/_index|L13658]]
