---
name: research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form
desc: |
  Open reformulation lead, equivalent direction: no divergent orbit
  iff V = max(id, V o T) has a pointwise-finite solution (minimal
  solution = orbit sup); bridge = the divergence dichotomy plus a
  short lemma. Successor of the max-plus Martin organizer material,
  with the circularity obstruction stated: the stop kernel's Green
  entry is the orbit supremum itself, so Martin leverage needs a
  depth-weighted kernel and a non-circular comparison, both open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T18:20:00Z
updated: 2026-10-07T21:15:51Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form/evidence/_index|evidence/]]: Exact truncated Bellman recursion on an initial segment: every
computed value equals the independently walked stopped-orbit
maximum, the max-head mutation fails, and the 5n+1 calibration
registers unbounded growth as blow-up of truncated minima.

***

**Status: open.** Tier 0 throughout. **Implication direction: equivalent.**
**Bridge obligation:** [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i)
(tier 1, read live) plus one short lemma, recorded here as lead prose.

**The statement.** L529 holds iff the max-plus Bellman (Poisson) equation

```
V(n) = max( n , V(T(n)) )        (n >= 1)
```

has a pointwise-finite solution `V : Z_{>=1} -> [1, ∞)`. (⟸) A solution
majorizes the identity and is non-increasing along orbits, so every orbit
is bounded. (⟹) If no orbit diverges, every orbit is bounded by L29(i),
and `V*(n) := sup_k T^k(n)` solves the equation with equality — the minimal
solution and the minimal max-plus superharmonic majorant of the identity.
Truncated exactly: on `[1, 100000]` every Bellman value equals the
independently walked stopped-orbit maximum (zero failures; dropping the
`max(n, ·)` head fails at n=4), and for the 5n+1 shortcut the truncated
minima blow up with the threshold (stopped maxima 183 to 110,435,483 across
10^2..10^8) — the form registers genuine growth as Bellman blow-up.

**Why it could matter.** Every potential-function attack is a guess at one
`V`; this form makes the target the finiteness of the MINIMAL one, and the
max-plus Martin / weak-KAM literature (Akian–Gaubert–Walsh) classifies all
of them at once: divergence certificates become boundary rays, per-ray
word-level objects the corpus's instruments are built to kill. It is a
pointwise/topological instrument — it does not factor through the measure
algebra, so it stays outside the quarantine of this shelf's
[[research/spine_potential/no_divergent_orbit_l529/leads/dissipative_skew_product_frame/_index|dead measure frame]];
that frame's reopening condition also demands a result its orbit-algebra
rows do not already carry, which the reformulation alone does not supply.

**The obstruction, stated so it is not rediscovered.** The natural
homogeneous kernel (stop state `†`, reward 0 on `n -> T(n)`, reward `log n`
on `n -> †`) makes finite harmonic vectors exactly the solutions above —
and its Green entry `A*_{n,†}` IS `u*(n) = sup_k log T^k(n)`: constructing
the Martin kernel already computes the orbit supremum, and the
representation theorem supplies no alternative from nonexistence of a
finite vector to a calibrated ray. Martin leverage is therefore CIRCULAR
as posed. What would unlock it: a depth-weighted operator together with a
non-circular comparison theorem against the stop kernel — that pair is
this lead's open question and its only worthwhile increment.

**Sign-site.** Finiteness of `V` is archimedean; the descent T owns is
carry exhaustion, so any candidate majorant must read residue/digit data:
the constant-stride ghost has `V ≡ ∞` while satisfying every counting and
geometry axiom, so no axiom-level construction of a finite `V` exists. The
+1 enters at records (a new argmax exists only through the odd step's
carry), at the depth-descent identity `v2(T(x)+1) = v2(x+1) − 1` (a
superharmonic ingredient the corpus already holds), and at the coupling
`g = v2(3^d m − 1)` on the tower-horn rays.

**Novelty.** The max-plus vocabulary lives in two recorded places (the
cross-gap door's Martin entry and the organizer material); neither states
the equivalence — the anchor here is that L529 IS the finiteness of the
minimal max-plus harmonic majorant of the identity. No published Collatz
instance found (Akian–Gaubert–Walsh is the general theory); a formal
prior-art pass is owed before any claim-of-record filing.
