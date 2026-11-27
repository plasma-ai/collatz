---
name: theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction
desc: "Invertible ordinary real matrices satisfying the exact binary-ternary carry identities cannot give a nonconstant scalar Collatz Lyapunov function."
tags: []
sources: []
id: L5351
statement: |
  Let F,T,A,B,C be invertible d by d real matrices, for a positive finite
  integer d, satisfying AF=FA, BF=TA, CF=FB, AT=TB, BT=FC and CT=TC.
  For real column vectors a and r define x(1)=a, x(2n)=F x(n) and
  x(2n+1)=T x(n) for n>=1, and g(n)=r^T x(n). If g(n)>=g(n/2) for
  every even n>=2 and g(n)>=g((3n+1)/2) for every odd n>=3, then g is
  constant on the positive integers. In particular these exact carry
  representations cannot provide strict scalar descent on either all
  even steps or all odd steps above 1. No sign, positivity, order-cone,
  margin or well-foundedness hypothesis is imposed on the matrices.
  The same conclusion holds if the five matrices are nonnegative and
  invertible, the six displayed equalities are replaced by entrywise
  >=, and (A+B+C)(F+T) is irreducible.
status: proved
tier: 0
lean: Collatz.L5351.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-11T20:50:35Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/_proof|_proof]]: Arithmetic normal form and a compact-phase averaging obstruction for invertible exact carries.

[[theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/evidence/_index|evidence/]]: Exact arithmetic tests of the carry reduction, canonical formula, finite residue phases and singular boundary examples.

***

The [proof](_proof.md) first derives an arithmetic representation from the
six carry identities. Its scalar binary values are finite sums of powers
of n, powers of the binary length, continuous mantissa factors, compact
phase factors and finite residue factors. Averaging the two Collatz
inequalities eliminates every nonconstant term.

This closes the invertible, exact-carry construction within the
[[research/models_computation/non_well_founded_loop_exclusion/_index|ordinary real loop-exclusion approach]].
It does not exclude singular matrices, weak carries with genuine slack,
or nonlinear output orders. An affine interpretation is covered when its
homogenized digit matrices satisfy these hypotheses and its scalar output
is affine. Leading-unit inequalities are not needed for this obstruction.

For the nonnegative corollary, a trace argument forces every carry slack
to vanish when (A+B+C)(F+T) is irreducible. In particular, it excludes
strictly positive invertible digit matrices satisfying the weak carries.

Invertibility matters. Arithmetic on residues modulo 3 has exact carry
matrices and the nonconstant weak potential g(n)=1 if 3 divides n, and
g(n)=0 otherwise. Its ternary matrices are singular. This potential is
not strict on every step of either parity and is not a cycle certificate.

## Verification

The general result is the written algebraic and analytic proof. The local
evidence checks the arithmetic identities and canonical-value formula on
several exact matrix families, a finite-residue invertible example, and
the singular boundary example:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/evidence/main.py
```

These checks test the reductions and their scope; they do not replace the
averaging argument or constitute independent verification.

## Standing

Proved, tier 0: author-recorded argument. The declaration named in the
`lean:` field, `Collatz.L5351.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). Its proof handles Sections 4-6 by phase recurrence in place
of the averaging. No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0). No independent review or solution of the
Collatz cycle problem is claimed.

## Roadmap

The stated exact-carry obstruction is complete. The certificate search
must retain singular maps, nonzero carry slack, or another output order.
