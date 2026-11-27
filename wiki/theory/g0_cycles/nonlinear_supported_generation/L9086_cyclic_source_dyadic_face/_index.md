---
name: theory/g0_cycles/nonlinear_supported_generation/L9086_cyclic_source_dyadic_face
desc: "The gcd-seeded factorization closure of a positive periodic source is its dyadic face."
tags: []
sources: []
id: L9086
statement: |
  Let n_i be the k odd states of a nontrivial positive ordinary shortcut
  3x+1 cycle, with accelerated exponents a_i and sum A. Let S contain 2,3 and the primes of all
  source states. Let P be a finite supported integer-neighbor pool containing
  all source t_i=3n_i and 1,2,3,8. Add the literal neighbor (2,3) obtained by
  gcd cancellation from an exponent-one source edge and its successor row.
  Under the positive factorization operations of L9085, the reachable rows are
  exactly the generators in the least face of C_P containing the vector of
  rho(1)=2. Every nonnegative supporting prime character vanishing at 2 also
  vanishes at 3 and at every source ratio, and is constant on the source
  states. The dyadic face need not equal the whole cone for an arbitrary
  supported pool.
status: proved
tier: 0
depends_on: ["L9085"]
created: 2026-10-28T02:33:56Z
updated: 2026-10-28T02:33:56Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9086_cyclic_source_dyadic_face

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9086_cyclic_source_dyadic_face/_proof|_proof]]: Proof and precise limitations of L9086.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
stated scope; no independent review or solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/_index|research sketch]]
explains how this result enters supported target construction and where
ordinary cyclic descent remains open.

## How to verify

Read the proof and run, from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/evidence/_index|shared evidence]]
replays exact finite witnesses and certificates. It does not replace the
universal arguments in the proof.

## Roadmap

The stated proposition is closed at author standing. Its role toward L526
still requires the source-conditioned ordinary target selector described
in the research sketch.
