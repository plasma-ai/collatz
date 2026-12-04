---
name: theory/models_computation/minimum_heads/L12181_short_f_companion_entrances
desc: "Two short complete heads enter the actual F companion with fully paid original prices."
tags: []
sources: []
id: L12181
statement: |
  For shortcut Collatz let A=110, B=101, lambda=9/8 and F(x)=5(x+3)/2.
  If a positive ordinary x has an infinite Z9 word beginning BAB, then
  b=(5x+11)/8 is positive integral, has head 1110111 into F(T^9(x)),
  diverges, and satisfies L(b)=(5/8)L(x). If its word begins ABAB,
  b=(15x+27)/32 has head 11110111 into F(T^12(x)) and satisfies
  L(b)=(15/32)L(x), with the same positivity, integrality and divergence.
  At block j of an original positive Z9 source the respective original
  prices are (5/8)lambda^j and (15/32)lambda^j, strictly below one
  exactly for integer j<=3 and j<=6. Thus a global completion minimum
  cannot have these paid entrances, irrespective of its later Z9 word.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# theory/models_computation/minimum_heads/L12181_short_f_companion_entrances

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12181_short_f_companion_entrances/_proof|_proof]]: Complete short F heads, literal parities and original-clock thresholds.

***

Two short complete heads enter the actual F companion with fully paid original prices.

[[theory/models_computation/minimum_heads/L12181_short_f_companion_entrances/_proof|The complete author proof]] states the reductions, native hypotheses and controls.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/ordinary_heads/evidence/_index|The exact evidence]] checks the finite identities, native histories and derived finite tables used here. From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/ordinary_heads/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/ordinary_heads/_index|The surrounding descent sketch]] retains the unpaid original-clock, actual-admission and ordinary-incidence obligations. E_min9 and H1 DOMAIN remain open.
