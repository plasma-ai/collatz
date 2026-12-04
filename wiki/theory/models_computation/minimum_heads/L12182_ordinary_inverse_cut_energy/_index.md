---
name: theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy
desc: "Positive ordinary inverse endpoints bound the normalized forced-odd cut energy."
tags: []
sources: []
id: L12182
statement: |
  Let G_J(r) be the sum of (3^J/2^s)^2 over all 3x+1 inverse paths
  admitted at r modulo 3^J and stopped at their J-th odd inverse,
  with s their length. For every positive ordinary integer y and J>=1,
  G_J(y mod 3^J)<=(5/4)y^2. For an odd positive divergent shortcut
  source n with finite positive completion L(n), H_t=G_(O_t)(x_t
  mod 3^O_t)/A_t^2, at times O_t>=1, is nondecreasing and has a
  finite limit bounded by (5/4)L(n)^2. More precisely H_t is the
  sum of (L(n)/L(b))^2 over distinct positive odd inverse endpoints
  at that cut. If n_0>=3 is the least divergent positive integer,
  H_t<=L(n)^2/[2(n_0-1)]. Consequently a formal Z9 word with
  unbounded H_t has no positive ordinary realization.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T22:33:34Z
updated: 2026-10-29T22:33:34Z
---

# theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy

[[theory/models_computation/minimum_heads/_index|..]]

[[theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy/_proof|_proof]]: Positive distinct inverse endpoints and their reciprocal-square bound.

***

Positive ordinary inverse endpoints bound the normalized forced-odd cut energy.

[[theory/models_computation/minimum_heads/L12182_ordinary_inverse_cut_energy/_proof|The complete author proof]] states the reductions, native hypotheses and controls.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. [[research/minimum_source_descent/ordinary_heads/evidence/_index|The exact evidence]] checks the finite identities, native histories and derived finite tables used here. From the repository root:

```sh
uv run --no-sync python -O wiki/research/minimum_source_descent/ordinary_heads/evidence/main.py
```

## Roadmap

The stated result is closed at author standing.
[[research/minimum_source_descent/ordinary_heads/_index|The surrounding descent sketch]] retains the unpaid original-clock, actual-admission and ordinary-incidence obligations. E_min9 and H1 DOMAIN remain open.
