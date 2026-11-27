---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/evidence
desc: Exact reconstruction of residual areas, deciding sign witnesses and literal controls, with three explicitly bounded propagation probes.
tags: []
sources: []
created: 2026-10-27T20:20:00Z
updated: 2026-10-27T20:26:26Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/evidence/main.py
```

The entry point uses integer and Fraction arithmetic, the standard library,
the shared Checker, and the adjacent rank-lift arithmetic helper. It resolves
that helper from its own path. It reads no success cache and needs no private
input. Disposable discovery output goes only to ignored `output/`.

The five checks have distinct scopes:

- Full forcing descent reconstructs 17 sources and 94 dyadic states, checking
  both prime orders at each state, f=-k, integrality and the exact rank cone.
- Area checks verify the Gram/minor identity, all literal controls, the
  twelve-digit normal form, both normalized-area signs and the artificial
  nonconstant-forcing counterexample. There are 29 surviving retained
  rational-unit states with positive area. These states include later scales;
  the finite test is not the proof of L2602.
- The composition test covers K=2,...,12 and
  3^K<2^E<(10/3)^K, up to cyclic rotation: 14235 words, 196
  distinct-positive rank-spaced sources and one tested state surviving every
  required floor. Scales are exactly those listed in `util/word_search.py`.
- Structured trials cover mechanical, one-run and the explicitly selected
  two-run words through K=300: 1489 trials and 193 surviving tested states.
  The chosen scales and split positions are fixed in `util/families.py`.
- The offset test searches odd offsets 5 through 101 coprime to three and
  odd seeds at most 5000. It reconstructs 94 primitive cycles; four normalized
  unit states pass the tested floors. No path reaches its 2000-step or
  256-bit guard. This is a seed-bounded search, not classification of those
  offsets. Cycle words are regenerated into ignored output.

The exact deciding inputs are embedded seed/length pairs, words, controls
and rational vectors in the helpers. Sources are reconstructed, not read from
a cached ledger. In particular the sign witnesses are the rational closures
of the first 29 ordinary exponents from 573 and 899, and the nonconstant
forcing witness uses word (1,1,3), twelve-digits (2,3,0) and tail (2,1,4)/5.
The eight literal controls are trivial +1, 3x-1 through 5 and 17, 5x+1
through 13 and 17, offset-five through 19 and 187, and offset-59 through 217.

Every failed check exits nonzero, including under Python optimization. A
surprise integer source in the bounded unit searches also fails explicitly.
No absence inference is made outside the stated finite domains. This evidence
does not independently review the universal initial proof and does not prove
positivity propagation. The full replay normally takes a few minutes and
less than 4 GiB; no Lean build is used.
