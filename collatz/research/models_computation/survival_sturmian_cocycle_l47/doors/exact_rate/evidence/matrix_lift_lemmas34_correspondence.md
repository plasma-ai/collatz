---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/evidence/matrix_lift_lemmas34_correspondence
title: "Matrix-lift Lemmas 3 and 4: correspondence"
desc: |
  Clause-to-declaration correspondence for the exploratory Lean
  construction of the matrix-lift Lemmas 3-4: proved scope, domains and
  assumptions, and the command that checks the file; outside the accepted
  Lean import closure, conferring no tier.
tags: []
sources: []
created: 2026-09-15T12:57:20Z
updated: 2026-09-17T15:18:18Z
---

# Matrix-lift Lemmas 3 and 4: correspondence

***

This exploratory construction targets the Construction and Lemmas 3–4 of
[the matrix-lift argument](../mather_language_lift.md) at revision
`37d5c2f5c2a4bf0437a24e46e1b029644ce34938`.
It is outside the accepted Lean import closure and confers no verification tier.

## Result and standing

The companion [Lean source](assets/matrix_lift_lemmas34.lean) proves the full
nonempty product identity, both product-norm conclusions, and the actual
finite-prefix specialization. Every declaration below is in namespace
`MatrixLiftLemmas34`. All five obligations are proved; there are no unfinished
mathematical clauses within this scope. The source also proves the separate
empty identity and the specified small exact examples.

This correspondence is an author check. It does not constitute an independent
whole-statement fidelity audit, an accepted kernel landing, or tier 2. The
construction consumes no Morris premise. It contains no path-language
bijection, infinite-path extension, rate assertion, periodic comparison or
actual L47 consumer identification.

## Clause-to-declaration map

| Clause | Final declarations | Hypotheses and proved scope |
| --- | --- | --- |
| 1. Entrywise block | `block`, `block_entry`, `block_mul`, `edgeMatrix` | Coordinates are `V × Fin d`. The occupied row is v and column is u. An edge uses v = t(e), u = s(e), M = A(label(e)). Multiplication matches the middle vertices or gives zero. |
| 2. Chronological products | `chronologicalProduct`, `chronologicalProduct_cons`, `chronologicalProduct_append`, `Compatible`, `compatible_iff_adjacent`, `product_cases`, `product_compatible`, `product_incompatible` | The mapped list is reversed before multiplication. Compatibility is exactly each adjacent equality t(eᵢ) = s(eᵢ₊₁). Nonempty lists have the endpoint block formula when compatible, and zero otherwise. |
| 2. Endpoints | `chronologicalProduct_nil`, `chronologicalProduct_singleton`, `compatible_nil`, `compatible_singleton` | The empty product is the full identity. Singletons are always compatible and carry their one factor. Only nonempty product statements use proof-bearing `head` and `getLast`. |
| 3. Euclidean action | `matrixOperator`, `matrixOperator_apply`, `matrixOperator_block_apply`, `inputBlock`, `inputBlock_apply`, `outputBlock`, `outputBlock_apply` | These are actual continuous linear maps on the named complex Euclidean spaces. The lifted output at (a,i) is the row sum ∑j M[i,j] x[(u,j)] when a = v, and zero otherwise. |
| 4. Exact induced norm | `inputBlock_norm_le`, `inputBlock_opNorm_le_one`, `outputBlock_norm`, `outputBlock_isometry`, `inputBlock_outputBlock`, `matrixOperator_block_factor`, `norm_block`, `norm_block_zero` | Input projection is contractive, output insertion is an isometry, and the lifted operator factors through them. The two norm bounds give equality for every M, including zero. |
| 4. Products as operators | `matrixOperator_zero`, `matrixOperator_one`, `matrixOperator_mul`, `matrixOperator_product`, `product_norm_compatible`, `product_norm_incompatible` | Matrix multiplication becomes composition in the same order. Consequently the chronological CLM product is the operator of the chronological matrix product. Its norm is the original product's operator norm for a compatible nonempty list and zero for an incompatible list. |
| 5. Actual source data | `sequenceShift`, `finitePrefix`, `sequenceTopology`, `SourceLanguage`, `Word`, `wordFintype`, `wordDecidableEq`, `wordNonempty`, `sourceVertex`, `targetVertex`, `firstLabel`, `sourceMatrix`, `SourceCompatible` | Words are finite-prefix subtypes realized by points of X. The source, target and first-letter label have actual definitions and membership proofs. Both vertex and edge types are finite and nonempty. |
| 5. Source coordinates and norm | `sourceVertex_apply`, `targetVertex_apply`, `firstLabel_apply`, `source_coordinate_count`, `source_matrix_entry`, `source_operator_apply`, `source_norm_block` | Prefix and suffix coordinates are explicit; the lifted dimension has d·card(Lₘ(X)) coordinates. The edge entry, Euclidean action and block norm specialize to these words. |
| 5. Source products | `source_product_cases`, `source_product_compatible`, `source_product_incompatible`, `source_product_norm_compatible`, `source_product_norm_incompatible`, `source_product_singleton`, `source_product_nil` | The complete product and norm statements, plus singleton and empty cases, retain finite nonempty S, d ≥ 1, m ≥ 1 and a nonempty closed forward-invariant X. |

### Domains and assumptions

Generic block products and norm theorems use `[Fintype V]` and
`[DecidableEq V]`. They do not need E or S to be finite, or d to be positive;
the source specialization supplies these restrictions explicitly. Decidable
equality is available classically and imposes no restriction on a finite graph.
No theorem assumes invertibility, a nonzero product, strong connectivity,
an onto shift, or matrix-label injectivity.

The `source_` conclusions in `SourceConclusions` explicitly bind `[Fintype S]`,
`[Nonempty S]`, `1 ≤ d` and `1 ≤ m`. Their `X : SourceLanguage S` contains
the set `carrier`, its nonemptiness, its closedness in `sequenceTopology S`,
and the forward-invariance proof. Unused source restrictions remain in these
signatures. Earlier definitions and coordinate helpers can work on a larger
domain without changing the source statements.

## Block and chronological conventions

`block v u M (a,i) (b,j)` is M[i,j] precisely when a = v and b = u, and is
zero otherwise. Thus `(block v' u' N) * (block v u M)` has middle-vertex test
u' = v and matrix factor N*M. This is the exact orientation used in the
induction for `product_cases`.

For a list `[e₁,…,eₙ]`, `chronologicalProduct f` is f(eₙ)…f(e₁).
`chronologicalProduct_append` explicitly gives P(es ++ fs) = P(fs)*P(es).
`Compatible` is `List.IsChain (fun e f => t e = s f)`;
`compatible_iff_adjacent` exposes the adjacent-index quantifier. It does not
depend on any label matrix or product value.

The nonempty endpoint theorem uses `es.head hne` and `es.getLast hne`, where
`hne : es ≠ []`. There is no default edge. `product_incompatible` derives
nonemptiness from incompatibility; its empty and singleton cases are impossible.
A compatible original product can vanish, and then its occupied block is zero.
No converse from zero to incompatibility is asserted.

## Euclidean interpretation and norm proof

`matrixOperator M` is
`LinearMap.toContinuousLinearMap (Matrix.toEuclideanLin M)`.
Its domain and codomain are `EuclideanSpace ℂ ι`, with norm
√(∑i ‖x i‖²). The small matrix uses ι = Fin d and the lifted matrix uses
ι = V × Fin d. No coordinate enumeration, Kronecker representation or
unproved coordinate permutation is used.

`matrixOperator_apply` proves the matrix-action sum explicitly.
`matrixOperator_block_apply` reduces the lifted sum to the input block u and
output block v. `matrixOperator_mul` identifies the action of M*N with the
composition of M's action after N's; `matrixOperator_product` carries this
identification through the reversed list product. Multiplication of CLM
endomorphisms is composition, and its identity is the identity map.

The proof of `inputBlock_norm_le` compares one nonnegative row sum of squared
coordinate norms with the total sum. The output insertion has exactly the
original square sum, proving `outputBlock_norm`; linearity then gives the
distance-preserving assertion `outputBlock_isometry`.
`matrixOperator_block_factor` states the actual CLM equality
output(v) ∘ matrixOperator(M) ∘ input(u).

For the upper bound in `norm_block`, apply M's operator bound after the
contractive input projection and use the output insertion's norm equality.
For the reverse bound, evaluate the lifted operator on `outputBlock u y` for
every y. Projection recovers y, insertion at v preserves ‖M y‖, and the full
input has norm ‖y‖. This supplies the original operator's bound by the lifted
operator norm without requiring a nonzero matrix, a maximizing vector or
positive operator norm.

Every norm conclusion is the exact induced norm of these CLMs. The zero matrix
and compatible vanishing products satisfy the same proofs.

## Finite-prefix specialization

Lean sequences are zero-based: `x 0` is the source's x₁, and
`sequenceShift x k = x (k+1)`. The fixed topology is the product topology of
the discrete alphabet; `sequenceTopology` explicitly supplies the discrete
topology `⊥` to `Pi.topologicalSpace`. Thus closedness has exactly the source's
meaning, without an extra arbitrary topology parameter.

`finitePrefix n x i = x i.val`. The type `Word X n` is the subtype of
`Fin n → S` satisfying `∃ x ∈ X.carrier, finitePrefix n x = w`.
It is exactly Lₙ(X). Finiteness comes from the finite function type and subtype;
`wordFintype` uses `Fintype.ofFinite`. Nonemptiness comes from a point of X.
These classical finite-type constructions do not assert an effective membership
algorithm for an arbitrarily presented closed X.

For e in `Word X (m+1)`, `sourceVertex X m e` uses `i.castSucc`, preserving
the first m indices; its realizing point is e's own realizing point.
`targetVertex X m e` uses `i.succ`, shifting each index by one; its realizing
point is the forward shift of that point, whose membership follows from
`X.shift_mem`. `firstLabel X m e` reads index 0. The membership proofs are
part of the definitions, and the three coordinate theorems expose their values.
No left predecessor, onto property or infinite-path extension is used.

Set V = `Word X m`, E = `Word X (m+1)`, s = `sourceVertex X m`,
t = `targetVertex X m`, and label = `firstLabel X m`.
`sourceMatrix` is the resulting `edgeMatrix`, so the specialized theorems
instantiate the proved generic statements directly. `source_coordinate_count`
relates these explicit block coordinates to the source's dimension d·|V|.

## Exact small checks

The source contains kernel proofs of the following controls, with entries in ℂ.
They are author correspondence checks.

| Check | Exact distinction |
| --- | --- |
| `check_shear_product`, `check_noncommuting`, `check_two_edges` | For a→b carrying M with rows (1,1),(0,1), then b→a carrying N with rows (1,0),(1,1), the product occupies block (a,a) and equals N*M with rows (1,1),(1,2). M*N differs. |
| `check_incompatible_repeat` | Repeating a→b with a ≠ b is incompatible and yields zero, while M² is nonzero. |
| `check_nilpotent_square`, `check_compatible_zero`, `check_compatible_zero_norm` | The self-loop carrying nonzero Z with rows (0,1),(0,0) is compatible; its square and lifted-product norm are zero. |
| `check_singleton`, `check_empty` | One edge has its own target/source block; the empty product is the full identity. |
| `check_source_first_letter` | The actual prefix edge 10 of the full binary language has source 1, target 0 and label 1. This discriminates first-letter from last-letter labeling. |

## Pinned definitions and rerun

The environment is Lean `leanprover/lean4:v4.32.0-rc1`, with Mathlib revision
`79aee35d9696d759b73eed71d7dde666750bc35e`. The relevant inspected definitions
have the following roles.

| Library declaration | Consumed meaning |
| --- | --- |
| `Matrix`, `Matrix.mul_apply`, `Matrix.mulVec`, `dotProduct` | Row/column function coordinates, ordinary matrix multiplication and row-sum action. |
| `List.reverse`, `List.prod`, `List.head`, `List.getLast`, `List.IsChain` | Reversal, ordered product with identity on empty lists, proof-bearing endpoints and consecutive relations. |
| `EuclideanSpace`, `PiLp`, `WithLp`, `PiLp.norm_eq_of_L2` | The complex square-sum norm and its coordinate wrapper. |
| `Matrix.toEuclideanLin`, `Matrix.toLpLin`, `Matrix.toLpLin_mul_same` | Matrix action on the wrapped coordinates and multiplication/composition correspondence. |
| `LinearMap.toContinuousLinearMap`, `ContinuousLinearMap.comp`, its `One`/`Mul` instances | Continuity in finite dimensions without changing the action; CLM identity and composition. |
| `ContinuousLinearMap.opNorm`, `opNorm_le_bound`, `le_opNorm` | The induced operator norm and its two bounding interfaces. |
| `Fintype.sum_prod_type`, `Fintype.ofFinite`, `Subtype.finite`, `Fin.castSucc`, `Fin.succ` | Coordinate-sum decomposition, finite prefix types, unchanged prefix indices and shifted suffix indices. |
| `Pi.topologicalSpace`, `IsClosed`, discrete topology `⊥` | The source's closed one-sided language domain. |

The command relies on the built Mathlib cache, so a fresh clone first runs
`lake exe cache get` in `lean/`, the installation step in the root
`AGENTS.md`. From the repository's `lean/` directory, using the pinned cached
environment:

```sh
lake env lean -DautoImplicit=false ../collatz/research/models_computation/survival_sturmian_cocycle_l47/doors/exact_rate/evidence/assets/matrix_lift_lemmas34.lean
```

The file prints signatures and axiom dependencies for every named definition,
instance and theorem, including every exported product, coordinate, norm and
source conclusion. The checked declarations use only subsets of `propext`,
`Classical.choice` and `Quot.sound`. The exact finite checks use ordinary
proof-producing tactics, with no native-evaluator shortcut. This command checks
the exploratory source; it is not the accepted corpus's full build and audit.
