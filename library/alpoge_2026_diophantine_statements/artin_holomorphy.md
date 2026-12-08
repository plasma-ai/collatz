---
name: alpoge_2026_diophantine_statements/artin_holomorphy
title: "artin_holomorphy: Artin's holomorphy conjecture for Artin L-functions, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (ArtinHolomorphy.lean, 62 lines, theorem statement : Statement := sorry;
  proofs unreleased). States Artin's holomorphy conjecture: for every finite
  Galois extension L/K of number fields and every nontrivial irreducible
  finite-dimensional complex representation rho of Gal(L/K), local Euler
  factors exist at every nonzero prime v of O_K and their Euler product on
  Re(s) > 1 extends to an entire function on C.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# artin_holomorphy: Artin's holomorphy conjecture for Artin L-functions, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `ArtinHolomorphy.lean` (62 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: the statement and every helper definition were
read against Mathlib 4 (`Ideal.inertia`, `IsArithFrobAt`, `HeightOneSpectrum`,
`HasProd`, `Differentiable`); no proof was read (`theorem statement : Statement := sorry`
in the archive) and nothing was built locally.

## Statement

Let $K$ and $L$ be number fields (in `Type 0`) with $L/K$ a finite Galois
extension (`[Algebra K L] [IsGalois K L]`) and Galois group
$G = \operatorname{Aut}_K(L)$. Let $V$ be a nontrivial finite-dimensional
complex vector space ($1 \le \dim_{\mathbb{C}} V < \infty$), and let
$\rho : G \to \operatorname{GL}_{\mathbb{C}}(V)$ be a complex representation
satisfying:

1. **Irreducibility:** every $\rho(G)$-invariant $\mathbb{C}$-subspace
   $W \subseteq V$ is either $\{0\}$ or $V$;
2. **Nontriviality:** there exists $g \in G$ with $\rho(g) \ne \mathrm{id}_V$.

For each nonzero prime ideal $v \in \operatorname{Spec}^{(1)}(\mathcal{O}_K)$
(`HeightOneSpectrum (𝓞 K)`):

- For an ideal $Q \subseteq \mathcal{O}_L$, the inertia subgroup
  $I_Q = \{\sigma \in G : \forall x \in \mathcal{O}_L,\; \sigma(x) - x \in Q\}$
  defines the invariant subspace
  $V^{I_Q} = \{w \in V : \forall \sigma \in I_Q,\; \rho(\sigma) w = w\}$
  (`inertiaInvariants ρ Q`).
- An element $\sigma \in G$ satisfies `IsFrobeniusAt v σ Q` iff for all
  $x \in \mathcal{O}_L$, $\sigma(x) - x^{|\mathcal{O}_K / v|} \in Q$
  (arithmetic Frobenius).
- A function $P : \mathbb{C} \to \mathbb{C}$ satisfies `IsEulerFactor ρ v P`
  iff there exist a prime ideal $Q \subset \mathcal{O}_L$ lying over $v$
  ($Q \cap \mathcal{O}_K = v$), an arithmetic Frobenius $\sigma \in G$ at $Q$
  over $v$, and a $\mathbb{C}$-linear endomorphism
  $A \in \operatorname{End}_{\mathbb{C}}(V^{I_Q})$ whose restriction matches
  $\rho(\sigma)$ on $V^{I_Q}$ (i.e., $A(x) = \rho(\sigma)(x)$ in $V$ for all
  $x \in V^{I_Q}$), such that
  $$P(z) = \det\!\big(\mathrm{id}_{V^{I_Q}} - z A\big) \qquad \forall z \in \mathbb{C}.$$

`Statement` (equal to `ArtinLSeries.ArtinConjecture`) asserts:

1. For every nonzero prime $v$ of $\mathcal{O}_K$, there exists
   $P : \mathbb{C} \to \mathbb{C}$ satisfying `IsEulerFactor ρ v P`;
2. For every choice $v \mapsto P_v$ with `IsEulerFactor ρ v (P_v)` for all $v$,
   there exists an entire function $f : \mathbb{C} \to \mathbb{C}$
   (`Differentiable ℂ f`) such that for every $s \in \mathbb{C}$ with
   $\operatorname{Re}(s) > 1$, the Euler product converges unconditionally
   (`HasProd`) to $f(s)$:
   $$\prod_{v \in \operatorname{Spec}^{(1)}(\mathcal{O}_K)} P_v\!\big(\operatorname{absNorm}(v)^{-s}\big)^{-1} = f(s).$$

The declaration headers in `ArtinHolomorphy.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace ArtinHolomorphy
namespace ArtinLSeries
def inertiaInvariants (ρ : Representation ℂ (L ≃ₐ[K] L) V) (Q : Ideal (𝓞 L)) : Submodule ℂ V
def IsFrobeniusAt (v : HeightOneSpectrum (𝓞 K)) (σ : L ≃ₐ[K] L) (Q : Ideal (𝓞 L)) : Prop
def IsEulerFactor (ρ : Representation ℂ (L ≃ₐ[K] L) V) (v : HeightOneSpectrum (𝓞 K)) (P : ℂ → ℂ) : Prop
def ArtinConjecture : Prop
end ArtinLSeries

def Statement : Prop
theorem statement : Statement
end ArtinHolomorphy
```

## Comparison to the classical statement

This is an exact match to Artin's holomorphy conjecture (1923). By Maschke's
theorem, every finite-dimensional $\mathbb{C}$-representation without a trivial
constituent decomposes into nontrivial irreducibles, so holomorphy for
nontrivial irreducibles is equivalent to the general formulation. Using
arithmetic Frobenius matches Neukirch/Serre/Martinet conventions; geometric
Frobenius merely replaces $\rho$ by its contragredient $\rho^*$, which is also
quantified over. Uniqueness of $f$ follows from the identity theorem on
$\operatorname{Re}(s) > 1$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`ArtinHolomorphy.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `CLEAN`.** All edge cases were checked: $Q \cap \mathcal{O}_K = v$
forces $Q \ne (0)$; `IsFrobeniusAt` forces $\sigma$ to stabilize $Q$ and
normalize $I_Q$, making $P_v(z)$ independent of $(Q, \sigma)$; $V^{I_Q} = 0$
yields $\det = 1$; for $\operatorname{Re}(s) > 1$, $\operatorname{absNorm}(v) \ge 2$
and eigenvalues of $A$ are roots of unity, so $P_v(N(v)^{-s}) \ne 0$ and
`HasProd` converges unconditionally; $L = K$ is vacuously satisfied; universe
`Type 0` is lossless. No quirks or defects were found.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]]
