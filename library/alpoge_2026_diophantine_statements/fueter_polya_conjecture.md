---
name: alpoge_2026_diophantine_statements/fueter_polya_conjecture
title: "fueter_polya_conjecture: Fueter-Pólya uniqueness, non-bijectivity on Z^2 and Q^2, and Friedman polynomial injection, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (FueterPolyaConjecture.lean, 284 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States five results: the Fueter-Pólya conjecture
  (Cantor polynomials are the unique polynomial bijections N^2 -> N), no
  f in Q[X,Y] maps Z^2 onto N, no polynomial bijection Z^2 -> Z or Q^2 -> Q,
  and injectivity of (x, y) |-> x^n + 3 y^n on Q^2 for all odd n > 24 + 2 *
  termsConst.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# fueter_polya_conjecture: Fueter-Pólya uniqueness, non-bijectivity on Z^2 and Q^2, and Friedman polynomial injection, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `FueterPolyaConjecture.lean` (284 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all five clauses and the full 41-step
`termsConst` recursion were read and checked for `Nat`-subtraction safety; no
proof was read (`theorem statement : Statement := sorry` in the archive) and
nothing was built locally.

## Statement

`Statement` is the conjunction `IntegerStatement ∧ RationalCase`, comprising
five propositions:

1. **`PairingUnique` (Fueter–Pólya Conjecture):** For every real bivariate
   polynomial $f \in \mathbb{R}[X_0, X_1]$ and every bijection
   $e : \mathbb{N} \times \mathbb{N} \simeq \mathbb{N}$, if $f(x, y) = e(x, y)$
   for all $(x, y) \in \mathbb{N}^2$, then
   $$2 f = (X_0 + X_1)^2 + 3 X_0 + X_1 \qquad \text{or} \qquad 2 f = (X_0 + X_1)^2 + X_0 + 3 X_1$$
   (i.e., $f$ is one of the two Cantor quadratic pairing polynomials).
2. **`NotOntoNat`:** For every rational bivariate polynomial
   $f \in \mathbb{Q}[X_0, X_1]$,
   $$f(\mathbb{Z}^2) \ne \mathbb{N} \quad (\text{as subsets of } \mathbb{Q}).$$
3. **`NoIntPairing`:** For every rational bivariate polynomial
   $f \in \mathbb{Q}[X_0, X_1]$, the map $(x, y) \mapsto f(x, y)$ is not a
   bijection from $\mathbb{Z}^2$ onto $\mathbb{Z} \subset \mathbb{Q}$.
4. **`NoRatPairing`:** For every rational bivariate polynomial
   $f \in \mathbb{Q}[X_0, X_1]$, the map $(x, y) \mapsto f(x, y)$ is not a
   bijection from $\mathbb{Q}^2$ onto $\mathbb{Q}$.
5. **`RatInjective (24 + 2 * termsConst)`:** Written in the file as
   `∀ A : ℕ, A = termsConst → RatInjective (24 + 2 * A)`. For every odd natural
   number $n > 24 + 2 \cdot \mathrm{termsConst}$, the polynomial map
   $$(x, y) \mapsto x^n + 3 y^n \quad : \quad \mathbb{Q} \times \mathbb{Q} \to \mathbb{Q}$$
   is injective.

Here `termsConst` is an explicit natural number defined via a 41-step closed
recursion over $\mathbb{N}$:

- $\mathrm{constantSizeC}(k) = 2^{2^{2^{k+4}}}$,
- $\mathrm{comparisonConstant}(b, n, k) = 100 b n E^3 A_b Y^{2b} + 100$ with
  $E = 100(b+1)k(10^4 b^2 (2b)^b k + 1)$, $A_b = 4n(5 + (b+2)E + 2b)$,
  $H = (3^{25+b} E^{b+2})^{8n^2}$, $Y = 7 n H b E^3 A_b^2$, and
  $\mathrm{comparisonConstantDiagonal}(k) = \mathrm{comparisonConstant}(k^2, k, k)$,
- $\mathrm{auxiliaryConstant}(m) = 2^{2^{100000 m + 100000}}$,
  $\mathrm{constantM}(D, P, k) = P(2k \cdot D(20 k^4))$,
  $\mathrm{constantC}(F, k) = (F(\mathrm{constantSizeC}(k)) + 1)\,\mathrm{constantSizeC}(k)$,
  $\mathrm{constantH}(F, k) = (10^4 k^8 (F(1000 k^8) + 1))^2$,
  $\mathrm{constantZero} = \mathrm{constantH}(\mathrm{constantC}(\mathrm{constantM}(\mathrm{comparisonConstantDiagonal}, \mathrm{auxiliaryConstant})))$,
- $\mathrm{primitiveElementConstant}(d) = 16(d+1)^3$,
  $\mathrm{normFormConstant}(d) = 16(d+2)^5$,
  $\kappa_1(d, k) = 128(k+2)^2(d+2)^5$,
  $\mathrm{blockSize}(k) = 32(k+1)^2(\kappa_1(k, k) + \mathrm{normFormConstant}(k) + \mathrm{primitiveElementConstant}(k))$,
- followed by the explicit subspace-theorem constant cascade $\kappa_2$ through
  $\kappa_{41}$, giving
  $\mathrm{subspaceConstant} = \kappa_{40}(\kappa_{39}(\kappa_{41}, \kappa_{34}, \kappa_{33}(\kappa_{32}), \kappa_{35}(\kappa_{34}), \kappa_{36}))$
  and
  $$\mathrm{termsConst} = \mathrm{subspaceConstant}(2, 1, 0) + \mathrm{subspaceConstant}(3, 1, 0)$$
  (roughly tower height 8–9 in base 2).

The declaration headers in `FueterPolyaConjecture.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace FueterPolyaConjecture
namespace Arithmetic.Deduction.BinaryValues
abbrev BinaryPolynomial : Type
def evaluation (f : BinaryPolynomial) (z : ℚ × ℚ) : ℚ
def integerEvaluation (f : BinaryPolynomial) (z : ℤ × ℤ) : ℚ
def NotOntoNat : Prop
def PairingUnique : Prop
def NoIntPairing : Prop
end Arithmetic.Deduction.BinaryValues

namespace Arithmetic.Deduction.RationalValues
def NoRatPairing : Prop
def RatInjective (N : ℕ) : Prop
def subspaceConstant : ℕ → ℕ → ℕ → ℕ
def sumOfTwoBounds (A : ℕ → ℕ → ℕ → ℕ) : ℕ
def termsConst : ℕ
end Arithmetic.Deduction.RationalValues

def IntegerStatement : Prop
def RationalStatement (c : ℕ) : Prop
def RationalCase : Prop
def Statement : Prop
theorem statement : Statement
end FueterPolyaConjecture
```

## Comparison to the classical statement

Combines five classical open problems in one file: (1) the Fueter–Pólya
conjecture (1923, previously known only for degrees $\le 4$); (2) the no binary
polynomial onto $\mathbb{N}$ conjecture (Lew–Rosenberg / Vsemirnov / Zagier);
(3) the $\mathbb{Z}^2 \to \mathbb{Z}$ Fueter–Pólya conjecture; (4) the
impossibility of a polynomial bijection $\mathbb{Q}^2 \to \mathbb{Q}$ (Poonen
2010 conditional on Bombieri–Lang); and (5) Harvey Friedman's problem on the
existence of a polynomial injection $\mathbb{Q}^2 \to \mathbb{Q}$, here
concretely $(x, y) \mapsto x^n + 3y^n$ for all odd $n > 24 + 2 \cdot \mathrm{termsConst}$.
For the fifth clause alone, [[alpoge_2026_diophantine_statements/fueter_polya_explicit|fueter_polya_explicit]]
gives a strictly sharper threshold $\operatorname{tower}(6, 421)$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`FueterPolyaConjecture.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `MINOR QUIRK` (all five mathematical clauses are
completely sound).** Both Cantor polynomials and all truncated `Nat`
subtractions in `kappa1`–`kappa41` were checked (no underflow on evaluated
inputs), and odd $n \ge 3$ has no trivial sign-flip or axis collisions in
$x^n + 3y^n$. Three benign quirks were recorded:

1. `RationalStatement` uses `∀ A : ℕ, A = c → RatInjective (24 + 2 * A)`
   instead of `RatInjective (24 + 2 * c)` (logically identical extraction
   artifact).
2. `termsConst` is an unsimplified 220-line cascade of 41 proof-extraction
   helpers (tower height ~8–9), strictly weaker than
   [[alpoge_2026_diophantine_statements/fueter_polya_explicit|fueter_polya_explicit]]'s
   `tower(6, 421)`.
3. `PairingUnique` quantifies over $\mathbb{R}[X_0, X_1]$ while `NotOntoNat`,
   `NoIntPairing`, and `NoRatPairing` quantify over $\mathbb{Q}[X_0, X_1]$
   (mathematically equivalent for polynomials mapping $\mathbb{Z}^2$ into
   $\mathbb{Q}$, by bivariate interpolation).

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/_index|L13657]]
