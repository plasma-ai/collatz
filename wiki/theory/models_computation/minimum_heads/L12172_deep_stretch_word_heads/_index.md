---
name: theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads
desc: "Exact optimum over word-determined heads in a deep initial odd stretch."
tags: []
sources: []
id: L12172
statement: |
  For shortcut Collatz, put D(W)=C(W)-3^O(W)+2^|W|. Let R begin with 0,
  l=|R|, o=O(R), E=l-o, d>=3E, and J=max{O(U): |U|=l, D(U)=D(R)}.
  Among positive integer heads into the end of 1^d R, integral on the whole
  input parity cylinder and using at most d+o odd steps, the greatest head
  clock divided by input clock is 2^(J-o). It is attained by the source
  b=(n+1)/2^(J-o)-1 and head 1^(d+o-J)U for a maximizing U. If J=o,
  the only equal-price head is the original word and source. Appending the
  remaining actual suffix extends this conclusion to earlier prefix targets.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T12:23:46Z
updated: 2026-10-29T12:42:19Z
---

# theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_proof|_proof]]: Complete author proof with exact native guards and scope.

***

The statement is the exact maximum within its displayed odd-count budget.
A head of relative weight greater than one gives a smaller completion value
for a positive divergent source with finite completion. Extra odd steps,
later stretches and shadows with no common future are outside this class.

[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_proof|The proof]]
uses a native integer potential for the 3x-1 map and an exact decomposition at
the formal source -1. The latter is an algebraic device; every accepted donor
is admitted on the complete positive-integer source cylinder.

The length-14 census gives 4427 certified words and 3765 uncertified words out
of 8192. These are finite cylinders, not a family of divergent positive orbits.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/evidence/_index|The shared exact evidence]]
checks finite cases and the declared compiler comparisons; the mathematical
reduction remains part of the proof.

```sh
uv run --no-sync python wiki/research/minimum_source_descent/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/_index|The descent sketch]] retains the open
ordinary-source incidence and domain obligations.
