---
name: theory/models_computation/annular_gluing/L9316_conditional_binary_payment
title: "One original bank for a binary prefix and one continuation"
desc: "Conditional on GH, an explicit original bank pays the binary exit, a maximal falling tail and one rise, with no reset of scale or source."
tags: []
sources: []
id: L9316
statement: "Assume GH of L9313. For every positive odd m>=3, put J=floor(log2 m), Ncap=2+floor(log_64(m+3)) and K=3(m+3)+45(Ncap+1)+8J+12. Parse the actual odd orbit from m into the valuation blocks 12112 or 11212 until the first incompatible odd edge; then follow the maximal tail of valuations>=2 and at most one valuation 1 edge, stopping at 1 if reached. This stopped path is finite. At every prefix s of it, with x_s=2^A_s/3^s, S_s=x_s*n_s, j(n)=floor(log2 n), H_s=K-s-8j(n_s) satisfies H_s>=S_s+x_s and H_s-H_(s+1)=1+8(j(n_(s+1))-j(n_s)). Thus L9283 pays every completed chart or climb whose funded endpoint lies in this stopped path, with matched liabilities and one original bank."
status: proved
tier: 0
depends_on: [L9283, L9306, L9307, L9313]
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T16:01:16Z
---

# One original bank for a binary prefix and one continuation

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9316_conditional_binary_payment/_proof|_proof]]: A source-height clock, bounded carry, and exact falling-tail costs establish the stated stopped path without bank renewal.

[[theory/models_computation/annular_gluing/L9316_conditional_binary_payment/evidence/_index|evidence/]]: Exact retained checks selected from the binary integer-clock evidence owner, with full coverage and limitations stated there.

***

The [proof](_proof.md) chooses K at the actual original. No observed
hitting time, fresh center or replenishment is substituted at an exit.
The conclusion ends at the stated rise; it is not a universal renewal
theorem or an all-prefix Collatz bound.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L9313_binary_source_height/_index|L9313 supplies the explicitly assumed source clock]];
[[theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/_index|L9307 supplies binary block mass bounds]];
the proof of [[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_index|L9306 supplies the falling-tail and one-rise inequalities]],
which do not themselves require its mixed-language clock premise;
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283 lifts the scalar reserve to matched center liabilities]].

## Roadmap

The conditional theorem is closed. Uniform GH and continuation after the
paid rise remain separate open inputs of the
[[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/_index|whole-bank sketch]].

## Standing and verification

Author-recorded, tier0, **conditional on open GH**. No independent review
or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9316_conditional_binary_payment/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/evidence/_index|finite construction tests]]
replay2,126 originals and four native cycle controls. They do not prove
the uniform GH premise.
