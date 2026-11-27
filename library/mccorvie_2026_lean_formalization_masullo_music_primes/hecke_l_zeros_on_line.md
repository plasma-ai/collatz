---
name: mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line
title: "HeckeLZerosOnLine: the Riemann hypothesis for every unitary Hecke L-function, stated"
desc: |
  A Lean definition, stated and not proved: for every number field K and
  every unitary Hecke character chi of K, every zero with 0 < Re s < 1 of any
  meromorphic continuation of L(s, chi) has real part 1/2. The development
  derives it only from a statement it leaves unproved; the library cites
  only the definition, as a reference form of a hypothesis.
tags: []
sources: []
created: 2026-11-25T15:10:31Z
updated: 2026-11-25T16:02:27Z
---

# HeckeLZerosOnLine: the Riemann hypothesis for every unitary Hecke L-function, stated

[[mccorvie_2026_lean_formalization_masullo_music_primes/_index|Source digest]]

***

**Source.** `def HeckeLZerosOnLine` in `Statements.lean`, at the root of the
development on the
[[mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]],
read at the card's commit. The file imports only Mathlib, and its docstring
says that this definition and `DedekindZetaZerosOnLine` are "the generality
claimed by Masullo: all number fields, all unitary Hecke characters."

**Read status.** Claims checked: the definition was read against Mathlib's
definitions of `NumberField.HeckeCharacter`, `HeckeCharacter.LFunction`,
`HeckeCharacter.LSeries` and `meromorphicOrderAt` at the Mathlib revision the
development pins (tag `v4.36.0`). It is a statement, and there is no proof of
it to read.

## Statement

For every number field $K$, every Hecke character $\chi$ of $K$ with
$|\chi(x)|=1$ for every $x$, and every function $f:\mathbb C\to\mathbb C$
that is meromorphic on all of $\mathbb C$ and equals $L(s,\chi)$ at every $s$
with $\operatorname{Re}s>1$: every $s$ with $0<\operatorname{Re}s<1$ at which
$f$ has positive order has $\operatorname{Re}s=1/2$.

Here a Hecke character is Mathlib's `NumberField.HeckeCharacter (𝓞 K) K`, a
continuous homomorphism from the idele class group of $K$ to $\mathbb C$, and
$L(s,\chi)$ is `χ.LSeries s`, the $L$-series of Mathlib's
`HeckeCharacter.LFunction χ`: the Euler product, over the finite places $v$
of $K$ at which $\chi$ is unramified (trivial on the local units), of
$(1-\chi_v(\varpi_v)\,\mathrm Nv^{-s})^{-1}$ with $\varpi_v$ a uniformizer at
$v$. The places at which $\chi$ is ramified contribute no factor, and there
are no archimedean factors. Mathlib defines it only as that series, so the
definition speaks of every meromorphic continuation, as the file's docstring
explains.

The definition, quoted from `Statements.lean` (Apache License 2.0, the
development's own text; `HeckeCharacter` and the notation `𝓞 K` for the ring
of integers come from the namespace `NumberField`, opened in the file):

```lean
def HeckeLZerosOnLine : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] (χ : HeckeCharacter (𝓞 K) K), (∀ x, ‖χ x‖ = 1) →
    ∀ f : ℂ → ℂ, MeromorphicOn f Set.univ → (∀ s : ℂ, 1 < s.re → f s = χ.LSeries s) →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → 0 < meromorphicOrderAt f s → s.re = 1 / 2
```

## What it constrains

- **Characters.** Every unitary Hecke character of every number field, in the
  idelic sense, of finite order or not. The trivial character is unramified
  at every place with local values 1, so its $L$-series is that of the
  Dedekind zeta function, and the definition contains the content of
  [[mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|DedekindZetaZerosOnLine]]
  (this library's reading of Mathlib's definitions, not a Lean theorem read
  here). Characters that are not unitary, Artin $L$-functions of irreducible
  representations of dimension at least 2, and other automorphic
  $L$-functions are outside it.
- **Strip.** Only the zeros with $0<\operatorname{Re}s<1$ of the finite
  $L$-function. The archimedean factors of a unitary character have neither
  zeros nor poles there, so these are also the zeros of the completed
  $L$-function in that strip (this library's reading). The definition says
  nothing about $\operatorname{Re}s\le0$ or $\operatorname{Re}s\ge1$.
- **Counting zeros.** A zero is a point where $f$ has positive order, which
  Mathlib's `meromorphicOrderAt` computes from the values of $f$ near the
  point and not at it; values at poles do not matter, and two continuations
  have the same zeros. Multiplicities are not constrained.
- **Existence.** The definition does not assert that a meromorphic
  continuation exists; it constrains every continuation there is. That
  $L(s,\chi)$ has one is Hecke's classical theorem, not part of the
  definition.

## Standing

Stated, not proved. `Main.lean` states the theorem `heckeLFunction_zeros_re`
with this definition as its type and obtains it from the development's
library; the README says that it rests on `traceFormula_exteriorZeros`, which
the development leaves unproved, so this library takes nothing from that
theorem (see the
[[mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]]).
The Riemann hypothesis for Dirichlet $L$-functions, a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
gives this statement for a character only where its $L$-function is, up to
finitely many Euler factors and a shift of $s$ by a real multiple of $i$, a
product of Dirichlet $L$-functions; for every other character it remains a
hypothesis.

## Bears on

- [[openai_2026_primitive_roots_every_admissible_integer_base/_index|The primitive-roots release preprint]]:
  its Theorem 1.2 claims, without a hypothesis, a zero-free width $10^{-6}$
  for the finite-order Hecke $L$-functions of the cyclotomic fields
  containing the 12th roots of unity, and the card records that it follows
  from a theorem only for the characters whose $L$-functions are products of
  Dirichlet $L$-functions. The card names this definition as a
  reference Lean form of the hypothesis that would place the zeros of the
  remaining factors, those of the Kummer characters in the proof of its
  Lemma 9.1, on $\operatorname{Re}s=1/2$: its instance at the field
  $\mathbb Q(\mu_{12q})$ and the finite-order, hence unitary, Hecke
  characters that class field theory attaches to those Kummer characters (the
  corpus's reading, not independently reviewed). No page takes it as proved.
