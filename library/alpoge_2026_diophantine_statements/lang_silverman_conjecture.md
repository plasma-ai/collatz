---
name: alpoge_2026_diophantine_statements/lang_silverman_conjecture
title: "lang_silverman_conjecture: uniform Lang-Silverman height lower bound, height gap, and regulator bound, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (LangSilvermanConjecture.lean, 381 lines, theorem statement : Statement :=
  sorry; proofs unreleased). States the uniform higher-dimensional
  Lang-Silverman Height Lower Bound Conjecture, unstable ground-field Néron
  height and regulator bounds (OverGround), and uniform non-torsion height gap
  and lattice-point count (HeightGap), with polynomial-in-degree constant
  B(g, d) = (2 d)^(ack(32, g)) uniform over all ample projective embeddings.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# lang_silverman_conjecture: uniform Lang-Silverman height lower bound, height gap, and regulator bound, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `LangSilvermanConjecture.lean` (381 lines) in Levent Alpöge's
archive `https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all definitions (`Embedding`, `Generates`,
`canon`, `reg`, `Below`, `Over`, `LangSilverman`, `OverGround`, `HeightGap`)
were verified against Mathlib 4 (`Height.logHeight`, `Nat.sqrt`, `ack`); no
proof was read (`theorem statement : Statement := sorry` in the archive) and
nothing was built locally.

## Statement

Let $K \subset \overline{\mathbb{Q}}$ be a number field of degree
$d = [K:\mathbb{Q}]$, $A/K$ an abelian variety of dimension $g$, and put
$$B = B(g, d) = (2 d)^{\operatorname{ack}(32, g)}.$$

- **Projective embedding (`Embedding A m`):** An open cover $U_0, \dots, U_{m-1}$
  of $A$ with regular functions $s_{j, i} \in \mathcal{O}_A(U_j)$
  ($s_{j, j} = 1$, $U_j \cap U_i = D(s_{j, i})$) obeying the cocycle relation
  and separating $R$-points for every field $R/K$ (a finite morphism
  $\phi : A \to \mathbb{P}^{m-1}_K$ pulling back $\mathcal{O}(1)$ to an ample
  line bundle $\mathcal{L}$).
- **Canonical height & regulator:** For $P \in A(K)$, `c.height P` is the Weil
  absolute logarithmic height $h(\phi(P))$, `c.canon P` is
  $\hat{h}_{\mathcal{L}}^{\mathrm{quad}}(P) = \lim_{n \to \infty} h(\phi(n P))/n^2$,
  and for $P_1, \dots, P_r \in A(K)$, `c.reg P` is the regulator
  $R_{\mathcal{L}}(P_1, \dots, P_r) = \det\!\bigl(\frac{1}{2}(\hat{h}(P_i + P_j) - \hat{h}(P_i) - \hat{h}(P_j))\bigr)$.
- **Generation (`Generates S`):** There exists $n \in \mathbb{N} \setminus \{0\}$
  such that $\{Q \in A(K) : n Q \in \operatorname{End}_K(A) \cdot S\}$ is
  Zariski dense in $A$.
- **Height/conductor upper predicates:**
  - `Below A H`: $H \ge 1$; there exists a finite set $S$ of primes of
    $\mathcal{O}_K$ outside which $A$ has good reduction with
    $\sum_{w \in S} \log N(w) \le H$; and for every regular `TopFormModel`
    $\omega$ of $A$, (i) `DegreeBelow` holds eventually for `smoothMultipliers`
    with bound $H$, (ii) $\omega.\mathrm{relFaltingsHeight} \le d \cdot H$, and
    (iii) every semistable or proper `SmoothModel` $\mathcal{N}/\mathcal{O}_K$
    satisfies `DegreeBelow` with bound $H$.
  - `Over A H`: $H \ge 1$ and for every regular `TopFormModel` $\omega$, both
    `smoothMultipliers` over $\mathcal{O}_K$ and every Néron model
    $\mathcal{N}/\mathcal{O}_K$ satisfy `DegreeBelow` with bound $H$ (bounding
    the unstable ground-field Néron height $h_{\text{Néron}, K}(A) \le H$).

`Statement` is the conjunction of three theorems, universally quantified over
all $K \subset \overline{\mathbb{Q}}$, $A/K$, $m \in \mathbb{N}$, and
`c : Embedding A m`, with $B = (2[K:\mathbb{Q}])^{\operatorname{ack}(32, g)}$
(independent of $m$ and $\deg \mathcal{L}$):

1. **`LangSilverman`:** If $g \ne 0$ and $P \in A(K)$ satisfies
   `Generates {P}`, then `Below A (B * c.canon P)`.
2. **`OverGround`:** If $g \ne 0$, then:
   - for all $P \in A(K)$ with `Generates {P}`, `Over A (B * c.canon P)`;
   - for all $t \in \mathbb{R}$ with `Generates {P | c.canon P ≤ t}`,
     `Over A (B * t)`;
   - for all $r \in \mathbb{N}$ and $\mathbb{Z}$-linearly independent
     $P : \operatorname{Fin} r \to A(K)$ with `Generates (range P)`,
     `Over A ((B * r)^r * c.reg P)`.
3. **`HeightGap`:**
   - Every non-torsion $P \in A(K)$ satisfies
     $\hat{h}_{\mathcal{L}}^{\mathrm{quad}}(P) \ge 1 / B$.
   - For all $r, T \in \mathbb{N}$ and every subgroup $\Gamma \le A(K)$ of
     rank $\le r$,
     $$\#\bigl\{P \in \Gamma : \hat{h}_{\mathcal{L}}^{\mathrm{quad}}(P) \le T\bigr\} \le B \cdot \bigl(\lfloor \sqrt{B T} \rfloor + 1\bigr)^r.$$

The declaration headers in `LangSilvermanConjecture.lean` read as follows; the
prose above states the definition bodies in mathematical form.

```lean
namespace LangSilvermanConjecture
structure Arithmetic.AbelianHeights.TopFormModel ...
def Arithmetic.AbelianHeights.TopFormModel.relFaltingsHeight : EReal
structure Arithmetic.AbelianHeights.AbelianVariety (F : Type) [Field F]
def Arithmetic.AbelianHeights.Semistable.IsSemistable ... : Prop
def Arithmetic.AbelianHeights.RelativeForm.HeightBelow (K : Type) [Field K] [NumberField K] (A : AbelianVariety K) (m : TopFormModel K A.functionField A.dim) (H : ℝ) : Prop
structure CanonicalHeights.Embedding (A : AbelianVariety K) (m : ℕ)
def CanonicalHeights.module (S : Set (RationalPoint A)) : AddSubgroup (RationalPoint A)
def CanonicalHeights.Generates (S : Set (RationalPoint A)) : Prop
def CanonicalHeights.Embedding.height (P : RationalPoint A) : ℝ
def CanonicalHeights.Embedding.canon (P : RationalPoint A) : ℝ
def CanonicalHeights.Embedding.reg (P : Fin r → RationalPoint A) : ℝ
def CanonicalHeights.Below (A : AbelianVariety K) (H : ℝ) : Prop
def CanonicalHeights.PolynomialBounds.ForAllData ... : Prop
def CanonicalHeights.PolynomialBounds.LangSilverman : Prop
def CanonicalHeights.PolynomialBounds.HeightGap : Prop
def CanonicalHeights.PolynomialBounds.Over {K : Ground} [NumberField K] (A : AbelianVariety K) (H : ℝ) : Prop
def CanonicalHeights.PolynomialBounds.OverGround : Prop
def Statement : Prop
theorem statement : Statement
end LangSilvermanConjecture
```

## Comparison to the classical statement

States the full higher-dimensional Lang–Silverman Height Lower Bound Conjecture
(generalizing Lang 1978 and Hindry–Silverman / David–Hindry), strengthened with
(1) polynomial dependence on $[K:\mathbb{Q}]$ (exponent $\operatorname{ack}(32, g)$),
(2) uniformity over all ample projective embeddings `c` without dependence on
$m$ or $\deg \mathcal{L}$, and (3) ground-field unstable Néron height and
Minkowski-scaled regulator bounds (`OverGround`), plus the uniform torsion
and lattice-point count (`HeightGap`).

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`LangSilvermanConjecture.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** All edge cases were verified: $m = 0$ is
impossible because the open cover cannot be empty; `Embedding.height` takes the
exact supremum $h_K(\phi(P)) \ge 0$; `Generates ∅` and
`Generates {P | c.canon P ≤ 0}` are false whenever $g \ne 0$, preventing
contradictions with $1 \le H$; quadratic twists and isogenous product factors
are consistent; `HeightGap` at $T = 0$ yields $|A(K)_{\text{tors}}| \le B$. No
quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/_index|L13660]]
