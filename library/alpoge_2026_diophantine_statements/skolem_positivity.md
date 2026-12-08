---
name: alpoge_2026_diophantine_statements/skolem_positivity
title: "skolem_positivity: effective sign dominance and decidability of positivity for simple, tame, and order-5 linear recurrences, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (SkolemPositivity.lean, 215 lines, theorem statement : Statement := sorry;
  proofs unreleased). States 10 results on integer linear recurrence sequences:
  class-form existence and multiplicity bound modulo skolemPeriod(k), an
  effective sign-dominance threshold for all integer LRS, decidability of
  positivity and ultimate positivity for all simple LRS (arbitrary order), all
  simple-dominant LRS, all order-<=5 LRS, and all tame LRS outside the exact
  Ouaknine-Worrell critical class (dominantCount = 6 and IsCriticalClass 7).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# skolem_positivity: effective sign dominance and decidability of positivity for simple, tame, and order-5 linear recurrences, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `SkolemPositivity.lean` (215 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all helper definitions and all 10 conjuncts
were read against Mathlib 4 (`Polynomial.Separable`, `Computable`,
`Computable₂`); no proof was read (`theorem statement : Statement := sorry` in
the archive) and nothing was built locally.

## Statement

### Conventions and helper definitions

- **Forward-indexed linear recurrence:** $u : \mathbb{N} \to \mathbb{Z}$
  satisfies `IsLinearRecurrence a u` ($a : \operatorname{Fin} k \to \mathbb{Z}$)
  iff for all $m \in \mathbb{N}$,
  $$u(m + k) = \sum_{i = 0}^{k - 1} a_i\, u(m + i).$$
  Its characteristic polynomial is $\chi_a(X) = X^k - \sum_{i=0}^{k-1} a_i X^i \in \mathbb{Q}[X]$.
- **`IsRecurrence k H a u`:** `IsLinearRecurrence a u`, $\chi_a(0) \ne 0$,
  $|a_i| \le H$ for all $i$, and $|u(i)| \le H$ for all $i < k$.
- **List encoding:** `recurrenceStep a w` drops the head of $w$ and appends
  $\sum_i a_i w_i$; `listRecurrence a init m` is the head (default $0$) after
  $m$ steps. `IsRecList a init` requires $|\mathrm{init}| = |a|$ and
  $\chi_a(0) \ne 0$; `IsSimpleList a init` additionally requires $\chi_a$ to be
  separable in $\mathbb{Q}[X]$.
- **Universal Skolem–Mahler–Lech period:** $\mathrm{torsionBound}(d) = (2d)^{d+1}$
  and $L_k := \mathrm{skolemPeriod}(k) = (\mathrm{torsionBound}(k!))! = ((2 k!)^{k! + 1})!$.
- **Class form (`IsClassForm u L r β Q`):** $s \in \mathbb{N}$,
  $\beta : \operatorname{Fin} s \to \mathbb{C}$ injective with $\beta_i \ne 0$,
  $Q : \operatorname{Fin} s \to \mathbb{C}[X]$ with $Q_i \ne 0$, and
  $u(L m + r) = \sum_{i=0}^{s-1} Q_i(m)\,\beta_i^m$ for all $m \in \mathbb{N}$.
- **Dominant invariants:**
  $R = \max_i |\beta_i|$ ($0$ if $s = 0$),
  $I_{\mathrm{dom}} = \{i : |\beta_i| = R\}$,
  $D(x, m) = \operatorname{Re}\!\big(\sum_{i \in I_{\mathrm{dom}}} Q_i(x)\,\beta_i^m\big)$,
  $d_{\mathrm{dom}} = \max_{i \in I_{\mathrm{dom}}} \deg Q_i$,
  $\mathrm{dominantLead}(\beta, Q, m) = \operatorname{Re}\!\big(\sum_{i \in I_{\mathrm{dom}}} \operatorname{coeff}_{d_{\mathrm{dom}}}(Q_i)\,\beta_i^m\big)$,
  and $\mathrm{dominantCount}(\beta, Q) = \sum_{i \in I_{\mathrm{dom}}} (\deg Q_i + 1)$.
- **Class taxonomy:**
  - `IsStableClass`: $\exists X \in \mathbb{R},\; \forall x \ge X,\; \forall m \in \mathbb{N},\; D(x, m) \ge 0$;
  - `IsOscillatingClass`: $\exists m \in \mathbb{N},\; \mathrm{dominantLead}(\beta, Q, m) < 0$;
  - `IsCriticalClass c`: $\exists l, z \in \mathbb{C}$ with $|l| = |z| = 1$ and
    $\exists A, B, C \in \mathbb{R}$ with $A > 0$ and $0 < |B| < c A$ such that
    $D(x, m) = R^m\big((A x + C)(1 - \operatorname{Re}(l^m/z)) + B \operatorname{Im}(l^m/z)\big)$
    for all $x \in \mathbb{R}, m \in \mathbb{N}$;
  - `IsTameClass`: `IsStableClass` $\lor$ `IsOscillatingClass` $\lor$
    $\mathrm{dominantCount} \le 5$ $\lor$ $\mathrm{dominantCount} = 7$ $\lor$
    $(\mathrm{dominantCount} = 6 \wedge \neg\,\mathrm{IsCriticalClass}(7, \beta, Q))$.
- **`ClassesSatisfy P k u`:** For every $r < L_k$ and every class form
  $(s, \beta, Q)$ of $u(L_k m + r)$ with $s > 0$, $P(s, \beta, Q)$ holds.

### Ten conjuncts of `Statement`

1. **`ClassFormExists`:** Every `IsRecurrence k H a u` admits a class form on
   every residue class $r < L_k$.
2. **`ClassFormCount`:** Every such class form satisfies $\sum_i (\deg Q_i + 1) \le k$.
3. **`SignThresholdEffective`:** There exists a computable $N : \mathbb{N}^2 \to \mathbb{N}$
   such that for every `IsRecurrence k H a u`, $r < L_k$, and class form with
   $s > 0$,
   $$\forall m \ge N(k, H),\qquad u(L_k m + r) \cdot D(m, m) > 0.$$
4. **`PositivityStableOrOscillating`:** For $P := \mathrm{IsStableClass} \lor \mathrm{IsOscillatingClass}$,
   `ClassDichotomyEffective P` (computable $N, N' : \mathbb{N}^2 \to \mathbb{N}$
   such that either $\forall m \ge N(k, H),\; u(L_k m + r) \ge 0$, or else
   $u(L_k m + r) < 0$ both for some $m \in [N(k, H), N'(k, H)]$ and for
   infinitely many $m$), `PositivityDecisionOn P` (computable total decider for
   $\forall m,\; u(m) \ge 0$), and `UltimatePositivityDecisionOn P` (computable
   total decider for $\forall^\infty m,\; u(m) \ge 0$).
5. **`PositivityTame`:** The same three properties for `IsTameClass`.
6. **`PositivitySimpleDominant`:** `PositivityDecisionOn` and
   `UltimatePositivityDecisionOn` for all `IsRecList` whose nonzero $L_k$-classes
   have `dominantDegree = 0`.
7. **`PositivityOrderFive`:** Computable total deciders for Positivity and
   Ultimate Positivity on all `IsRecList a init` of order $|a| \le 5$.
8. **`simpleListDominant`:** Every `IsSimpleList a init` satisfies
   `IsRecList a init` and `ClassesSatisfy (dominantDegree = 0)`.
9. **`positivitySimple`:** Computable total decider for Positivity on all
   simple integer recurrences (`IsSimpleList`, arbitrary order).
10. **`ultimatePositivitySimple`:** Computable total decider for Ultimate
    Positivity on all simple integer recurrences (`IsSimpleList`, arbitrary
    order).

The declaration headers in `SkolemPositivity.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace SkolemPositivity
namespace Arithmetic.Roth.Subspace
def IsLinearRecurrence {k : ℕ} (a : Fin k → ℤ) (u : ℕ → ℤ) : Prop
def recurrenceCharPoly {k : ℕ} (a : Fin k → ℤ) : Polynomial ℚ
def torsionBound (d : ℕ) : ℕ
def expPolySum {F : Type*} [Field F] {n : ℕ} (α : Fin n → F) (P : Fin n → F[X]) (k : ℕ) : F
def skolemPeriod (N : ℕ) : ℕ
def recurrenceStep (a w : List ℤ) : List ℤ
def listRecurrence (a init : List ℤ) (m : ℕ) : ℤ
def IsSimpleList (a init : List ℤ) : Prop
end Arithmetic.Roth.Subspace

namespace Arithmetic.Roth.Positivity
def IsRecurrence (k H : ℕ) (a : Fin k → ℤ) (u : ℕ → ℤ) : Prop
def IsClassForm (u : ℕ → ℤ) (L r : ℕ) {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : Prop
def IsRecList (a init : List ℤ) : Prop
def dominantModulus {s : ℕ} (β : Fin s → ℂ) : ℝ
def dominantIndices {s : ℕ} (β : Fin s → ℂ) : Finset (Fin s)
def dominantPart {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) (x : ℝ) (m : ℕ) : ℝ
def dominantDegree {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : ℕ
def dominantLead {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) (m : ℕ) : ℝ
def dominantCount {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : ℕ
def IsStableClass {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : Prop
def IsOscillatingClass {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : Prop
def IsCriticalClass (c : ℝ) {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : Prop
def IsTameClass {s : ℕ} (β : Fin s → ℂ) (Q : Fin s → ℂ[X]) : Prop
def ClassesSatisfy (P : (s : ℕ) → (Fin s → ℂ) → (Fin s → ℂ[X]) → Prop) (k : ℕ) (u : ℕ → ℤ) : Prop
def ClassFormExists : Prop
def ClassFormCount : Prop
def SignThresholdWith (N : ℕ → ℕ → ℕ) : Prop
def SignThresholdEffective : Prop
def ClassDichotomyWith (P : (s : ℕ) → (Fin s → ℂ) → (Fin s → ℂ[X]) → Prop) (N N' : ℕ → ℕ → ℕ) : Prop
def ClassDichotomyEffective (P : (s : ℕ) → (Fin s → ℂ) → (Fin s → ℂ[X]) → Prop) : Prop
def PositivityDecisionOn (P : (s : ℕ) → (Fin s → ℂ) → (Fin s → ℂ[X]) → Prop) : Prop
def UltimatePositivityDecisionOn (P : (s : ℕ) → (Fin s → ℂ) → (Fin s → ℂ[X]) → Prop) : Prop
def PositivityStableOrOscillating : Prop
def PositivitySimpleDominant : Prop
def PositivityTame : Prop
def PositivityOrderFive : Prop
def simpleListDominant : Prop
def positivitySimple : Prop
def ultimatePositivitySimple : Prop
end Arithmetic.Roth.Positivity

def Statement : Prop
theorem statement : Statement
end SkolemPositivity
```

## Comparison to the classical statement

Extends Ouaknine–Worrell (2014) — who proved decidability of Positivity for
general LRS of order $\le 5$, Ultimate Positivity for all simple LRS, and
Positivity for simple LRS of order $\le 9$ — to full decidability of Positivity
for all simple LRS of arbitrary order (`positivitySimple`) and all
simple-dominant LRS of arbitrary order (`PositivitySimpleDominant`), together
with universal effective sign dominance (`SignThresholdEffective`) for all
integer LRS and `PositivityTame` up to the exact Ouaknine–Worrell inhomogeneous
Diophantine barrier (`dominantCount = 6 ∧ IsCriticalClass 7`).

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`SkolemPositivity.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** All edge cases were verified: reality of
`dominantPart` for real sequences; non-degeneracy after `skolemPeriod k`
(justifying strict inequality `0 < u(L_k m + r) * dominantPart`); order $k = 0$
consistency; Bohr almost-periodicity in `IsOscillatingClass`; uniformity of
$N, N'$ in $(k, H)$. Minor note: `IsRecList` requires $\chi_a(0) \ne 0$,
excluding zero characteristic roots without loss of generality after shifting
by at most $k$ terms. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13666_skolem_positivity/_index|L13666]]
