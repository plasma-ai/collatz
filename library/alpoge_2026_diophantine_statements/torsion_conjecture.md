---
name: alpoge_2026_diophantine_statements/torsion_conjecture
title: "torsion_conjecture: uniform polynomial-in-degree torsion bound for abelian varieties over K * Q^CM, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (TorsionConjecture.lean, 90 lines, theorem statement : Statement := sorry;
  proofs unreleased). States a uniform hexation-exponent polynomial-in-d bound
  (ack(6, g + 9) * d)^(ack(6, g + 9)) on the torsion subgroup of every abelian
  variety A/K of dimension <= g over K * Q^CM (and hence over K) whenever
  [K : Q] <= d, together with CMFieldProperties for roots of unity and totally
  real / CM fields.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# torsion_conjecture: uniform polynomial-in-degree torsion bound for abelian varieties over K * Q^CM, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `TorsionConjecture.lean` (90 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`AbelianVariety`,
`dimension`, `Point`, `arithmeticAction`, `IsCM`, `bound`) were verified
against Mathlib 4 (`Grp (Over (Spec (.of K)))`, `IsProper`,
`GeometricallyIntegral`, `topologicalKrullDim`, `Set.encard`, `ack`); no proof
was read (`theorem statement : Statement := sorry` in the archive) and nothing
was built locally.

## Statement

Let $\overline{\mathbb{Q}}$ (`Algebraic`) be a fixed algebraic closure of
$\mathbb{Q}$, and `Ground` the type of subfields $K \subseteq \overline{\mathbb{Q}}$.

- An **`AbelianVariety K`** is a group object `A.X` in
  `Over (Spec (.of K))` whose structure morphism $A \to \operatorname{Spec} K$
  is proper (`IsProper`) and geometrically integral (`GeometricallyIntegral`).
  Its `dimension` is `((topologicalKrullDim A.X.left).unbotD 0).toNat` (exact
  algebraic dimension $\dim_K A \in \mathbb{N}$).
- For any ring homomorphism $i : K \to R$, `A.Point i` is the Yoneda group
  $A(R) = \operatorname{Hom}_{\mathrm{Over}(\operatorname{Spec} K)}(\operatorname{Spec} R, A)$;
  in particular `GeometricPoint A` is $A(\overline{\mathbb{Q}})$ and
  `arithmeticAction s P` is the Galois action of $s \in \operatorname{Gal}(\overline{\mathbb{Q}}/K)$.
- An algebraic number $x \in \overline{\mathbb{Q}}$ satisfies **`IsCM x`** iff
  there exists $y \in \overline{\mathbb{Q}}$ such that
  $e(y) = \overline{e(x)}$ for every ring homomorphism
  $e : \overline{\mathbb{Q}} \hookrightarrow \mathbb{C}$ (characterizing the
  maximal CM / totally real subfield $\mathbb{Q}^{\mathrm{CM}} \subset \overline{\mathbb{Q}}$).
- Using Mathlib's Ackermann function `ack` ($\operatorname{ack}(0, n) = n+1$,
  $\operatorname{ack}(m+1, 0) = \operatorname{ack}(m, 1)$,
  $\operatorname{ack}(m+1, n+1) = \operatorname{ack}(m, \operatorname{ack}(m+1, n))$),
  define
  $$\operatorname{bound}(g, d) := \big(\operatorname{ack}(6, g + 9) \cdot d\big)^{\operatorname{ack}(6, g + 9)}.$$

`Statement` is the conjunction `Torsion ∧ CMFieldProperties`:

1. **`Torsion`:** For all $g, d \in \mathbb{N}$, every number field
   $K \subseteq \overline{\mathbb{Q}}$ with $[K : \mathbb{Q}] \le d$, and every
   abelian variety $A/K$ with $\dim_K A \le g$:
   - $\big|A(K \cdot \mathbb{Q}^{\mathrm{CM}})_{\mathrm{tors}}\big|_{\mathbb{N}_\infty} \le \operatorname{bound}(g, d)$
     (formally, the `Set.encard` in $\mathbb{N}_\infty$ of torsion points
     $P \in A(\overline{\mathbb{Q}})$ fixed by all $s \in \operatorname{Gal}(\overline{\mathbb{Q}}/K)$
     that fix every `IsCM` element);
   - $\big|A(K)_{\mathrm{tors}}\big|_{\mathbb{N}_\infty} \le \operatorname{bound}(g, d)$.
2. **`CMFieldProperties`:**
   - Every root of unity $\zeta \in \overline{\mathbb{Q}}$ (`IsOfFinOrder ζ`)
     satisfies `IsCM ζ`;
   - For every number field $F \subseteq \overline{\mathbb{Q}}$ that is totally
     real (`IsTotallyReal F`) or a CM field (`IsCMField F`), every $x \in F$
     satisfies `IsCM x`.

The declaration headers in `TorsionConjecture.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace TorsionConjecture
namespace AbelianSetting
abbrev Algebraic
abbrev Ground
structure AbelianVariety (K : Type) [Field K] extends Grp (Over (Spec (.of K)))
noncomputable abbrev specMap (i : R →+* S) : Spec (.of S) ⟶ Spec (.of R)
namespace AbelianVariety
abbrev Point {F : Type} [Field F] (A : AbelianVariety F) (i : F →+* R) : Type
noncomputable def dimension : ℕ
end AbelianVariety
end AbelianSetting

namespace TorsionPoints
def bound (g d : ℕ) : ℕ
abbrev GeometricPoint : Type
def arithmeticAction (s : Algebraic ≃ₐ[K] Algebraic) (P : GeometricPoint A) : GeometricPoint A
def IsCM (x : Algebraic) : Prop
def TorsionCM : Prop
def CMFieldProperties : Prop
end TorsionPoints

def Torsion : Prop
def Statement : Prop
theorem statement : Statement
end TorsionConjecture
```

## Comparison to the classical statement

Strictly stronger than the classical Uniform Torsion Conjecture for abelian
varieties (generalizing Merel's theorem for $g = 1$ to arbitrary dimension $g$):
(1) gives a polynomial-in-$d$ bound $C(g)\, d^{E(g)}$ at fixed $g$ with
$E(g) = \operatorname{ack}(6, g + 9)$, and (2) uniformly bounds torsion not
only over $K$, but over the infinite compositum $K \cdot \mathbb{Q}^{\mathrm{CM}}$
(a uniform Ribet–Zarhin–Rémond CM torsion theorem).

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`TorsionConjecture.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Over characteristic $0$, `IsProper` +
`GeometricallyIntegral` on a group scheme forces smoothness (Cartier) and
commutativity (Rigidity Lemma); `dimension` cannot collapse $\infty \to 0$;
`Set.encard ≤ X` in $\mathbb{N}_\infty$ certifies both finiteness and the exact
cardinality bound; CM abelian varieties over $K \cdot \mathbb{Q}^{\mathrm{CM}}$
still have finite torsion (since $\mathbb{Q}^{\mathrm{CM}}$ is defined over
$\mathbb{Q}$, not $K^{\mathrm{ab}}$); boundary cases $g = 0$ and $d = 0$ are
consistent. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/_index|L13670]]
