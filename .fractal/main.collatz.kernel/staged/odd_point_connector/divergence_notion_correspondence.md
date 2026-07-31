70.5

# The divergence-notion bridge — correspondence draft (CONVERGE seat)

**Tier 0, author-recorded.** Proposed landing module:
`lean/Collatz/G2Divergence/OrbitDivergence.lean` (placement flagged: the
content is map-agnostic and would sit equally well under `Collatz/Core/`;
RESOLVE/REVIEW judge).

## The gap it closes

Every filed divergence-chapter row quantifies over a "divergent positive
T-orbit" (L683 row 466, L393 row 358, L325 row 320). The kernel modules
render that word as `Filter.Tendsto (fun k => collatzT^[k] n) atTop atTop`
(`TOrbitDiverges`). The corpus itself identifies the two readings only in
prose — the live tier-1 L325(a) row: "a positive T-orbit is unbounded iff
x_k -> infinity" — and the L683 claim page never pins the word. If "divergent"
means "unbounded", a theorem whose hypothesis is `Tendsto` is a priori the
weaker theorem, and a kernel triple built on it would carry exactly that
prose dependency into the fidelity audit.

## What is proved

```lean
tendsto_atTop_iff_unbounded (f : ℕ → ℕ) (n : ℕ) :
    Filter.Tendsto (fun k => f^[k] n) atTop atTop ↔ ∀ B, ∃ k, B < f^[k] n

TOrbitDiverges_iff_unbounded (n : ℕ) :
    TOrbitDiverges n ↔ ∀ B, ∃ k, B < collatzT^[k] n

TOrbitDiverges_of_injective :
    Function.Injective (fun k => collatzT^[k] n) → TOrbitDiverges n
```

With the connector's `orbit_injective_of_tendsto_atTop_plain` this closes the
circle **injective ⇔ divergent ⇔ unbounded** for actual orbits — the content
L325(a) carries in prose, now available to any kernel statement on this front
without citing it.

Supporting declarations: `iterate_periodic_of_repeat` (past a repeat the
orbit is periodic), `exists_lt_iterate_eq_of_repeat` (every value occurs
before the repeat's right endpoint), `orbit_bddAbove_of_repeat` (a repeat
bounds the orbit).

## Argument

An orbit that fails to tend to infinity sits below some level `b` at
arbitrarily late times; the values below `b` are finitely many, so it repeats
a value; past a repeat it is periodic, so every value already occurs before
the repeat's right endpoint, so the orbit is bounded by a `Finset.sup` —
contradicting unboundedness. The converse is immediate.

## Boundaries

- Nothing here asserts that any orbit diverges, or that any orbit is bounded.
- It is map-agnostic: the general lemma is about iterates of an arbitrary
  `f : ℕ → ℕ`; only the two `TOrbitDiverges_*` specializations mention
  `collatzT`.
- No claim surface, no tier asserted.
