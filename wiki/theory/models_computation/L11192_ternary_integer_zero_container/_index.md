---
name: theory/models_computation/L11192_ternary_integer_zero_container
title: "A ternary container for all integer-source zero forms"
desc: "An exact cyclic character contains every integer-root relation; escape gives a primitive ternary root guard with its full original price."
tags: []
sources: []
id: L11192
statement: |
  Use Gamma,U,V,W,nu,D2,D3 and xi from L11178, and put
  c=2^11/3^7, y=35U+cV. The sublattice
  Gamma3={lambda in Gamma:v3(y(lambda))>=3} has index 3^(D3+3).
  It contains every lambda with 27MU+y=0 for any integer M.
  For lambda outside Gamma3, let D be the least denominator of
  (27U,y), g=gcd(27DU,Dy), and (a,b)=(27DU,Dy)/g.
  Then v3(a)>v3(b)=0, so aM+b is nonzero for every integer M.
  If xi=M, its binary valuation is at least K=nu+11+v2(D)-v2(g).
  Writing H=bit_length(max(|a|,|b|)), such a vector excludes every
  integer M with |M|+1<=2^(K-H) under the hypothesis xi=M.
status: proved
tier: 0
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A ternary container for all integer-source zero forms

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11192_ternary_integer_zero_container/_proof|_proof]]: An exact cyclic character contains every integer-root relation; escape gives a primitive ternary root guard with its full original price.

***

**Standing.** Author-recorded, tier 0. The result is uniform in the
binary tape and the parameters allowed in
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178, which supplies the conductor and local image]].
There is no assertion of a short vector outside the container.

The [[research/models_computation/source_arithmetic_tools/mahler/ternary_container|uniform shortest-vector escape problem]]
and the [[theory/models_computation/L11193_finite_ternary_separation/_index|finite separation certificates]]
retain different scopes. Escape need not be necessary for a useful
integer-source value: a nonzero value may come from inside Gamma3.

**Integrality and controls.** The root guard uses M in Z and the
conductor consumer additionally uses xi=M for one unchanged original.
A positive-integer source control has all its exact zero forms inside
Gamma3, so the lemma cannot falsely exclude that integer. Rational
originals require a separate denominator payment.

**How to verify.** Read the proof. The shared exact evidence replays
finite instances with `--part ternary`:

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part ternary
```

## Roadmap

The container and full-price implication are proved. A uniform
source-sensitive affordable escape remains open.
