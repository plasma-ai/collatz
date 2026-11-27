---
name: mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line
title: "DedekindZetaZerosOnLine: the Riemann hypothesis for every Dedekind zeta function, stated"
desc: |
  A Lean definition, stated and not proved: for every number field K, every
  zero with 0 < Re s < 1 of any meromorphic continuation of the Dedekind zeta
  function of K has real part 1/2. The development derives it only from a
  statement it leaves unproved; the library cites only the definition, as a
  reference form of a hypothesis.
tags: []
sources: []
created: 2026-11-25T15:10:31Z
updated: 2026-11-25T16:02:27Z
---

# DedekindZetaZerosOnLine: the Riemann hypothesis for every Dedekind zeta function, stated

[[mccorvie_2026_lean_formalization_masullo_music_primes/_index|Source digest]]

***

**Source.** `def DedekindZetaZerosOnLine` in `Statements.lean`, at the root of
the development on the
[[mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]],
read at the card's commit. The file imports only Mathlib, and its docstring
says that this definition and `HeckeLZerosOnLine` are "the generality claimed
by Masullo: all number fields, all unitary Hecke characters."

**Read status.** Claims checked: the definition was read against Mathlib's
definitions of `NumberField.dedekindZeta` and `meromorphicOrderAt` at the
Mathlib revision the development pins (tag `v4.36.0`). It is a statement, and
there is no proof of it to read.

## Statement

For every number field $K$ and every function $f:\mathbb C\to\mathbb C$ that
is meromorphic on all of $\mathbb C$ and equals $\zeta_K(s)$ at every $s$ with
$\operatorname{Re}s>1$: every $s$ with $0<\operatorname{Re}s<1$ at which $f$
has positive order has $\operatorname{Re}s=1/2$. Here $\zeta_K$ is Mathlib's
`NumberField.dedekindZeta K`, the $L$-series $\sum_{n\ge1}a_nn^{-s}$ whose
coefficient $a_n$ is the number of ideals of norm $n$ in the ring of integers
of $K$. Mathlib defines it only as that series, so the definition speaks of
every meromorphic continuation instead of a named function, as the file's
docstring explains.

The definition, quoted from `Statements.lean` (Apache License 2.0, the
development's own text; `dedekindZeta` is `NumberField.dedekindZeta`, opened
in the file):

```lean
def DedekindZetaZerosOnLine : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] (f : ℂ → ℂ),
    MeromorphicOn f Set.univ → (∀ s : ℂ, 1 < s.re → f s = dedekindZeta K s) →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → 0 < meromorphicOrderAt f s → s.re = 1 / 2
```

## What it constrains

- **Fields.** Every number field, abelian over $\mathbb Q$ or not, and the
  Dedekind zeta function itself: no $L$-function of a character or of a
  representation enters.
- **Strip.** Only the zeros with $0<\operatorname{Re}s<1$. The definition says
  nothing about $\operatorname{Re}s\le0$, where $\zeta_K$ has its trivial
  zeros, or about $\operatorname{Re}s\ge1$. By classical theorems ($\zeta_K$
  has no zeros on $\operatorname{Re}s=1$, and its functional equation leaves
  only trivial zeros on $\operatorname{Re}s=0$) the zeros it covers are the
  nontrivial zeros of $\zeta_K$, so on this library's reading it is the
  Riemann hypothesis for every Dedekind zeta function in its classical form;
  those theorems are not part of the definition.
- **Counting zeros.** A zero is a point where $f$ has positive order.
  Mathlib's `meromorphicOrderAt` computes the order from the values of $f$
  near the point and not at it, so a value that a continuation takes at a pole
  or at any single point does not matter, and by the identity theorem two
  continuations have the same zeros. Multiplicities are not constrained.
- **Existence.** The definition does not assert that a meromorphic
  continuation exists; it constrains every continuation there is. That
  $\zeta_K$ has one is Hecke's classical theorem, not part of the definition.

## Standing

Stated, not proved. `Main.lean` states the theorem `dedekindZeta_zeros_re`
with this definition as its type and obtains it from the development's
library; the README says that it rests on `traceFormula_exteriorZeros`, which
the development leaves unproved, so this library takes nothing from that
theorem (see the
[[mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]]).
Its restriction to number fields abelian over $\mathbb Q$ follows from the
Riemann hypothesis for every Dirichlet $L$-function, a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
through the classical factorization of their zeta functions; for every other
number field it remains a hypothesis. A result that assumes the Riemann
hypothesis for the Dedekind zeta functions of some family of number fields
assumes the restriction of this statement to that family.

## Bears on

Each page below names this definition as a reference Lean form of its
hypothesis; none takes it as proved.

- [[kurlberg_2003_order_unimodular_matrices_modulo_integers/_index|Kurlberg (2003)]]:
  its GRH, the Riemann hypothesis for the Dedekind zeta function of every
  number field, is the whole definition; its Theorem 5 assumes only the
  instance at the one field $E$.
- [[moree_2012_artin_primitive_root_conjecture_survey/equation_9|Hooley's theorem as Moree states it]]
  and
  [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/bridge_obligations|the GRH-ARTIN obligations of the conditional-routes market under L315]]:
  Hooley's hypothesis is its restriction to the fields
  $\mathbb Q(\zeta_k,g^{1/k})$, $k$ squarefree, which the market takes at
  $g=2$, and the market's index-two variant its restriction to
  $\mathbb Q(\zeta_{2n},2^{1/(2n)})$, $n$ squarefree.
- [[kurlberg_pomerance_2013_problem_arnold_average_multiplicative_order/_index|Kurlberg and Pomerance (2013)]]:
  their hypothesis is its restriction to the Kummer fields
  $\mathbb Q(e^{2\pi i/n},g^{1/n})$, $n>1$.
- [[../wiki/research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p1_gcd_citations|The P1 citation audit]]:
  the conditional step in the proof of Cohen and Sonn's Theorem 2.1 uses its
  restriction to the fields
  $F_d=\mathbb Q(\mu_{NdN_0},a^{1/N_0},b^{1/N_0})$.
- [[openai_2026_primitive_roots_every_admissible_integer_base/_index|The primitive-roots release preprint]]:
  its card names this definition, at the fields
  $\mathbb Q(\mu_{12q},a^{1/q})$, as a reference form of the hypothesis that
  would supply the part of its Hecke input that is not a theorem.

Each identification is the corpus's reading, not independently reviewed.
