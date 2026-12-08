---
name: alpoge_2026_diophantine_statements/class_groups_and_fields
title: "class_groups_and_fields: explicit field counting, weak Malle, and l-torsion bounds, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (ClassGroupsAndFields.lean, 142 lines, theorem statement : Statement := sorry;
  proofs unreleased). Simultaneously states explicit tower-5/6 upper bounds for
  five arithmetic-statistics conjectures: number fields unramified outside m,
  discriminant multiplicity, nearly-linear degree-d field counting, the weak
  Malle upper bound, and the l-torsion conjecture for ideal class groups.
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# class_groups_and_fields: explicit field counting, weak Malle, and l-torsion bounds, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `ClassGroupsAndFields.lean` (142 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: the statement and every helper definition were
read against Mathlib 4 (`Equiv.Perm.cycleType`, `AlgEquiv.arrowCongr`,
`ClassGroup`, `NumberField.discr`), with Lean 4 elaboration of `(1 / (g + 1) : ℝ)`
verified directly; no proof was read (`theorem statement : Statement := sorry`
in the archive) and nothing was built locally.

## Statement

Define the base-2 exponential tower $\operatorname{tower}(0, x) = x$ and
$\operatorname{tower}(h + 1, x) = 2^{\operatorname{tower}(h, x)}$.

Let $\mathrm{Subfields}$ be the type of finite extensions $K/\mathbb{Q}$ lying
inside a fixed algebraic closure $\overline{\mathbb{Q}}$
(`IntermediateField ℚ (AlgebraicClosure ℚ)` with `FiniteDimensional ℚ K`). For
a set $S \subseteq \mathrm{Subfields}$ and $x \in \mathbb{R}$,
$\operatorname{AtMost}(S, x)$ asserts that $S$ is finite and $|S| \le x$.

For $K \in \mathrm{Subfields}$ and $\sigma \in \operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q})$,
let $\pi_K(\sigma)$ be the permutation $\iota \mapsto \sigma \circ \iota$ of
$\operatorname{Hom}_{\mathbb{Q}}(K, \overline{\mathbb{Q}})$ (cardinality
$d = [K:\mathbb{Q}]$). Define the permutation index
$$\operatorname{index}(K, \sigma) = \sum_{c \in \operatorname{cycleType}(\pi_K(\sigma))} (c - 1) = [K:\mathbb{Q}] - \#\big(\text{orbits of } \sigma \text{ on } \operatorname{Hom}_{\mathbb{Q}}(K, \overline{\mathbb{Q}})\big),$$
so $\forall \sigma,\; \operatorname{index}(K, \sigma) = 0 \lor \operatorname{index}(K, \sigma) \ge a$
states that Malle's invariant $a(G_K) = \min_{1 \ne \tau \in G_K} \operatorname{ind}(\tau)$
satisfies $a(G_K) \ge a$.

Let $D_K = \operatorname{discr}(K) \in \mathbb{Z} \setminus \{0\}$ denote the
absolute discriminant of $K/\mathbb{Q}$, and define the two explicit constants
$$C_5(d, g) := \operatorname{tower}\!\big(5,\; 2^{7 (d + 4)^4} (g + 1)^6\big), \qquad C_6(g) := \operatorname{tower}\!\big(6,\; (g + 2)^{27}\big).$$

`Statement` is the conjunction `CountsFiveExponentials ∧ countsSixExponentials`:

**Part A (`CountsFiveExponentials` — decoupled $d$, $\ell$, and $g \in \mathbb{N}$):**

1. **Unramified outside $m$:** For all $d, g, m \in \mathbb{N}$ with $m > 0$,
   $$\#\big\{K \in \mathrm{Subfields} : [K:\mathbb{Q}] = d \;\wedge\; \forall p \text{ prime},\; p \mid D_K \Rightarrow p \mid m\big\} \le C_5(d, g)\, m^{\frac{1}{g+1}}.$$
2. **Discriminant multiplicity:** For all $d, g, D \in \mathbb{N}$ with $D > 0$,
   $$\#\big\{K \in \mathrm{Subfields} : [K:\mathbb{Q}] = d \;\wedge\; |D_K| = D\big\} \le C_5(d, g)\, D^{\frac{1}{g+1}}.$$
3. **Nearly linear field counting:** For all $d, g \in \mathbb{N}$ and $X \in \mathbb{R}$ with $X \ge 1$,
   $$\#\big\{K \in \mathrm{Subfields} : [K:\mathbb{Q}] = d \;\wedge\; |D_K| \le X\big\} \le C_5(d, g)\, X^{1 + \frac{1}{g+1}}.$$
4. **Weak Malle upper bound:** For all $d, a, g \in \mathbb{N}$ with $a > 0$ and $X \in \mathbb{R}$ with $X \ge 1$,
   $$\#\big\{K \in \mathrm{Subfields} : [K:\mathbb{Q}] = d \;\wedge\; |D_K| \le X \;\wedge\; \forall \sigma,\; \operatorname{index}(K, \sigma) = 0 \lor \operatorname{index}(K, \sigma) \ge a\big\} \le C_5(d, g)\, X^{\frac{1}{a} + \frac{1}{g+1}}.$$
5. **$\ell$-Torsion conjecture for ideal class groups:** For all $d, \ell, g \in \mathbb{N}$ with $\ell > 0$ and every number field $K$ (in `Type 0`) with $[K:\mathbb{Q}] = d$,
   $$\big|\operatorname{Cl}(\mathcal{O}_K)[\ell]\big| \le C_5((d + 1)\ell, g)\, |D_K|^{\frac{1}{g+1}}.$$

**Part B (`countsSixExponentials` — single-parameter $g$-coupled version):**
For all $g \in \mathbb{N}$, the same five bounds hold with $C_6(g)$ in place of
$C_5$, subject to $d \le g$ in (1)–(4), and $0 < \ell \le g$, $[K:\mathbb{Q}] \le g$
in (5). Every `AtMost` also explicitly certifies finiteness of the counted set.

The declaration headers in `ClassGroupsAndFields.lean` read as follows; the
prose above gives every definition body in mathematical form.

```lean
namespace ClassGroupsAndFields
namespace AbcStatement
def tower : ℕ → ℕ → ℕ
end AbcStatement

namespace CountingFields
abbrev Subfields : Type
def AtMost (S : Set Subfields) (x : ℝ) : Prop
def index (K : Subfields) (σ : AlgebraicClosure ℚ ≃ₐ[ℚ] AlgebraicClosure ℚ) : ℕ
def UnramifiedOutsideWith (C : ℕ → ℕ) : Prop
def DiscriminantMultiplicityWith (C : ℕ → ℕ) : Prop
def NearlyLinearWith (C : ℕ → ℕ) : Prop
def MalleUpperWith (C : ℕ → ℕ) : Prop
def ClassGroupTorsionWith (C : ℕ → ℕ) : Prop
end CountingFields

namespace ExplicitBounds.CountingFieldsBounds
def AllCountsWith (C : ℕ → ℕ) : Prop
namespace TowerConstants
def towerConst (g : ℕ) : ℕ
def countsSixExponentials : Prop
end TowerConstants
end ExplicitBounds.CountingFieldsBounds

namespace Arithmetic.Variants.ExplicitInequalities.Torsion
def UnramifiedOutsideWith (C : ℕ → ℕ → ℕ) : Prop
def DiscriminantMultiplicityWith (C : ℕ → ℕ → ℕ) : Prop
def NearlyLinearWith (C : ℕ → ℕ → ℕ) : Prop
def MalleUpperWith (C : ℕ → ℕ → ℕ) : Prop
def ClassGroupTorsionWith (C : ℕ → ℕ → ℕ → ℕ) : Prop
end Arithmetic.Variants.ExplicitInequalities.Torsion

namespace ExplicitBounds.CountingFieldsBounds.TowerConstants
def fiveExponentialsConstant (d g : ℕ) : ℕ
def CountsFiveExponentials : Prop
end ExplicitBounds.CountingFieldsBounds.TowerConstants

def Statement : Prop
theorem statement : Statement
end ClassGroupsAndFields
```

## Comparison to the classical statement

Simultaneously asserts five major open conjectures in arithmetic statistics with
explicit constants: (1) the Brumer–Silverman / Zhang / Ellenberg–Venkatesh
$\ell$-torsion conjecture for all degrees $d \ge 1$ and all positive integers
$\ell \ge 1$; (2) the Discriminant Multiplicity Conjecture; (3) the Weak Malle
Upper-Bound Conjecture (strengthened to sum simultaneously over all transitive
$G \le S_d$ with $a(G) \ge a$ uniformly in $a$); (4) the Unramified-Outside-$m$
Conjecture; and (5) nearly-linear degree-$d$ field counting $O_{d,\varepsilon}(X^{1+\varepsilon})$.

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`ClassGroupsAndFields.lean` ends in `theorem statement : Statement := sorry`;
the proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `MINOR QUIRK` (mathematically sound).** All boundary
cases ($d = 0$, $m = 1$, $g = 0$, $a \ge d$), `AtMost` finiteness guards, and
real-division elaborations (`1 / (g + 1) : ℝ`) were checked and are exact. Four
benign quirks were recorded:

1. `Subfields` counts subfields inside a fixed $\overline{\mathbb{Q}}$ rather
   than isomorphism classes (stronger by a factor $d / |\operatorname{Aut}(K)| \in [1, d]$).
2. `fiveExponentialsConstant d g` is tower-5 in $g$ at fixed $d$, but tower-6 in
   $d$ due to the inner $2^{7(d+4)^4}$ factor.
3. `NearlyLinearWith` is logically implied by `MalleUpperWith` at $a = 1$ (since
   every nontrivial permutation has $\operatorname{index} \ge 1$).
4. `UnramifiedOutsideWith` has $m^{1/(g+1)}$ on the right-hand side while the
   left-hand side depends only on $\operatorname{rad}(m)$; passing
   $m := \operatorname{rad}(m)$ recovers $\operatorname{rad}(m)^{1/(g+1)}$
   immediately.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/_index|L13644]]
