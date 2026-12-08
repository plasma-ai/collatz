---
name: alpoge_2026_diophantine_statements/dedekind_conjecture
title: "dedekind_conjecture: Dedekind's zeta-quotient and compositum-quotient conjecture, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (DedekindConjecture.lean, 26 lines, theorem statement : Statement := sorry;
  proofs unreleased). States both Dedekind's conjecture (zeta_K(s)/zeta_k(s)
  extends to an entire function for every extension K/k of number fields) and
  the compositum quotient (zeta_{KM}(s) zeta_{K cap M}(s) / (zeta_K(s)
  zeta_M(s)) extends to an entire function for all finite subfields K, M of
  Qbar).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# dedekind_conjecture: Dedekind's zeta-quotient and compositum-quotient conjecture, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `DedekindConjecture.lean` (26 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: the statement and Mathlib's
`NumberField.dedekindZeta` / `LSeries.term` definitions were read and verified;
no proof was read (`theorem statement : Statement := sorry` in the archive) and
nothing was built locally.

## Statement

`Statement` is the conjunction `Quotient ∧ Compositum`:

1. **`Quotient` (Dedekind's conjecture):** For all number fields $k, K$ (in
   `Type 0`) with an extension structure `[Algebra k K]`, there exists an
   entire function $g : \mathbb{C} \to \mathbb{C}$ (`Differentiable ℂ g`) such
   that for all $s \in \mathbb{C}$ with $\operatorname{Re}(s) > 1$,
   $$g(s)\,\zeta_k(s) = \zeta_K(s),$$
   where $\zeta_F$ is Mathlib's `NumberField.dedekindZeta F`.
2. **`Compositum`:** For all finite subfields $K, M \subset \overline{\mathbb{Q}}$
   (`IntermediateField ℚ (AlgebraicClosure ℚ)` with `NumberField` instances on
   $K, M, K \sqcup M, K \sqcap M$), there exists an entire function
   $g : \mathbb{C} \to \mathbb{C}$ (`Differentiable ℂ g`) such that for all
   $s \in \mathbb{C}$ with $\operatorname{Re}(s) > 1$,
   $$g(s)\,\big(\zeta_K(s)\,\zeta_M(s)\big) = \zeta_{K \sqcup M}(s)\,\zeta_{K \sqcap M}(s).$$

The declaration headers in `DedekindConjecture.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace DedekindConjecture
def Quotient : Prop
def Compositum : Prop
def Statement : Prop
theorem statement : Statement
end DedekindConjecture
```

## Comparison to the classical statement

`Quotient` is the exact classical Dedekind conjecture (1877). `Compositum` is
the lattice-quotient corollary of Artin's holomorphy conjecture (Stark /
Foote–Murty / Kumar Murty): if $L/\mathbb{Q}$ is a Galois closure of $KM$ with
$G = \operatorname{Gal}(L/\mathbb{Q})$, $K = L^{H_1}$, and $M = L^{H_2}$, then
$K \sqcup M = L^{H_1 \cap H_2}$ and $K \sqcap M = L^{\langle H_1, H_2 \rangle}$;
for every irreducible representation $\pi$ of $G$, Frobenius reciprocity and
Grassmann's formula on $V_1 = \pi^{H_1}, V_2 = \pi^{H_2} \subseteq \pi^{H_1 \cap H_2}$
(with $V_1 \cap V_2 = \pi^{\langle H_1, H_2 \rangle}$) give
$$\dim \pi^{H_1 \cap H_2} + \dim \pi^{\langle H_1, H_2 \rangle} - \dim \pi^{H_1} - \dim \pi^{H_2} = \dim \pi^{H_1 \cap H_2} - \dim(V_1 + V_2) \ge 0,$$
with value $0$ at $\pi = 1$, so the virtual representation is effective with no
trivial constituent.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`DedekindConjecture.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** Mathlib's `dedekindZeta` skips the zero
ideal cleanly (`LSeries.term f s 0 = 0`); $\zeta_F(s) \ne 0$ for
$\operatorname{Re}(s) > 1$ determines $g$ uniquely by the identity theorem;
boundary cases ($k = K$, $K = M$, $K \subseteq M$) hold with $g \equiv 1$;
typeclass arguments on $K \sqcup M$ and $K \sqcap M$ are automatically
satisfiable for all finite subfields of $\overline{\mathbb{Q}}$. No quirks or
defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]]
