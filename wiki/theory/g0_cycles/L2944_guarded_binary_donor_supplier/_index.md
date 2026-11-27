---
name: theory/g0_cycles/L2944_guarded_binary_donor_supplier
desc: "A primitive positive changed-forcing binary source above the normalized minimum guard can have only its canonical donor target."
tags: []
sources: []
id: L2944
statement: |
  For every primitive nonconstant binary word e of length K and sum A
  with Delta=2^A-3^K>0, let rho_i be its rotated cyclic numerators,
  G=gcd(Delta,rho_0), c=Delta/G and X_i=rho_i/G. Suppose
  min_i X_i/c>33. Put a_i=1 when (e_i,e_(i+1))=(2,1), zero
  otherwise. There is a vector d, zero on source-one positions and
  binary on source-two positions, with sum d=sum a and d!=a, for
  which f_i=1 on source-one positions and f_i=2+a_i-d_i on
  source-two positions has G dividing rho_f. Thus the positive
  integer cycle 3X_i+c=2^e_i X_(i+1), with the normalized minimum
  guard, always has a nonidentity admitted target in this donor family.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:14:03Z
---

# theory/g0_cycles/L2944_guarded_binary_donor_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2944_guarded_binary_donor_supplier/_refutation|_refutation]]: A complete primitive K17,A27 counterexample at forcing71515, with every source phase and every donor choice checked.

***

**Standing.** Refuted as stated, author tier 0. The source has forcing
71515, so this does not refute the forcing-one supplier or L526.
The [_refutation.md](_refutation.md) gives its complete integer rows
and the finite 252-choice admission test.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/donors|larger
positive-composition face]] repairs this witness and every binary source
class in the finite K17,A27 test cell. That finite repair does not prove
ordinary-source coverage.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py`.
It reconstructs the exact source, exhausts all 252 donor choices and
checks the stated larger-family repairs. No cached success is an input.

## Roadmap

The quantified changed-forcing assertion is false. A unit-source theorem
or a different target family requires additional mathematics.
