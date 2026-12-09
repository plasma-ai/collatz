---
name: theory/g0_cycles/L1140_nonnegative_carry_closure
desc: "For a positive-conductor binary word, nonnegative canonical carries force zero carries and a positive integer cycle; all residues below half the modulus suffice."
tags: []
sources: []
id: L1140
statement: |
  Let w be a binary word of length N with K>=1 ones and d=2^N-3^K>0.
  For each cyclic rotation let rho_i be its shortcut numerator and let
  r_i be the least residue of -rho_i*3^(-K) modulo M=2^N. Define the
  integer q_i=(3^(w_i)*r_i+w_i-2*r_(i+1))/M, with cyclic indices.
  If every q_i>=0, then every q_i=0 and the r_i form a positive
  integer shortcut 3x+1 cycle with parity word w. In particular,
  every r_i<M/2 implies this conclusion. No primitivity is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1140_nonnegative_carry_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1140_nonnegative_carry_closure/_proof|_proof]]: An elementary sign argument for canonical carries, including the numerator bound and half-modulus closure criterion.

[[theory/g0_cycles/L1140_nonnegative_carry_closure/evidence/_index|evidence/]]: The L1140 entry point reruns every small-word carry check and the required rational, sign and multiplier controls.

***

The statement is an elementary closure criterion, proved in
[_proof.md](_proof.md). It does not exclude zero carries for primitive
nontrivial words. That missing exclusion remains the cycle problem.

The residues are the canonical least representatives, not arbitrary lifts.
Their parity and carry equations come from the rational cycle attached to the
word. Literal nonnegative integer representatives and the positive conductor
are used in the sign argument. No irrationality measure is needed here.

## Standing and evidence

Author-recorded proof, tier 0; no independent review or Lean warrant.
The finite checks cover all 1419 nonzero binary necklaces of lengths 2
through 13, and the rational, negative-sign and multiplier-five controls.
They test the identities and implications; the unbounded assertion rests on
the proof, not the enumeration. From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1140_nonnegative_carry_closure/evidence/main.py
```

## Consequences and remaining question

[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_index|L1141 uses this
criterion with a qualified height estimate to identify equivalent residue
tests for integer closure]].
[[research/g0_cycles/integer_root_arithmetic/_index|The integer-root argument
records why neither those tests nor pair separation supplies a uniform
exclusion]]. No open obligation remains in this lemma; exclusion of primitive
zero-carry words remains open.

## Roadmap

The stated nonnegative-carry closure criterion is closed at author standing (tier 0; no independent review or Lean formalization). Excluding primitive zero-carry words in [[research/g0_cycles/integer_root_arithmetic/_index|the integer-root sketch]] remains open.
