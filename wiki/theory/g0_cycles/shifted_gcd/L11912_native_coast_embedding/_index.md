---
name: theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding
title: "L11912: Native odd-map embedding of the binary coasts"
desc: "An ordinary binary cycle at odd offset d gives an exact positive cycle of the native odd 3x+d map."
tags: []
sources: []
id: L11912
statement: "For any positive odd d, an ordinary positive cycle z_i with v2(z_i)=422+x_i, x_i in {0,1}, and z_(i+1)=3^(266+x_i)*z_i/2^(422+x_i)+d embeds under y_i=(2^156-1)*z_i/2^156-d into a positive odd cycle of the native 3x+d map. Each A block has exponents 1 repeated 265 times then 157; each B block has 266 ones then 157. The boundary values satisfy y_i=-d modulo 2^156-1. At d=1 these boundary values exceed one, so such a cycle would be a nontrivial Collatz cycle. No exclusion or converse is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T10:33:42Z
updated: 2026-12-09T08:08:24Z
---

# L11912: Native odd-map embedding of the binary coasts

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11912_native_coast_embedding/_proof|_proof]]: An ordinary binary cycle at odd offset d gives an exact positive cycle of the native odd 3x+d map.

***

## Scope

The map in the statement is the accelerated odd map obtained by removing
the exact power of two from 3y+d at each step. The integer d is allowed
to change in the controls; only d=1 gives the native 3x+1 map. The
positive-three slopes, exact valuations and positivity hypotheses remain
part of the statement.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/fixed_source_scope|fixed-source implications explain why the offset-one exclusion is a necessary instance, with converse and strictness unknown]].


## Standing and verification

The [complete proof](_proof.md) is author-recorded, tier 0. The conclusion
concerns the stated arithmetic construction; it is not an ordinary-cycle
exclusion or an independent verification of one.

From the repository root, run the shared exact evidence:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page states the finite inputs, arithmetic and limits]].
The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|source-conditioned exclusion sketch uses this result while retaining its selection gap]].

## Roadmap

The stated native coast embedding is closed at author standing (tier 0; no independent review or Lean formalization). Closing the offset-one exclusion and source-conditioned selection gap in [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/_index|the same-radius switching sketch]] remains open.
