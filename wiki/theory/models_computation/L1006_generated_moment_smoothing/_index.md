---
name: theory/models_computation/L1006_generated_moment_smoothing
title: "L1006: moment contraction from generated-field smoothing"
desc: "A quadratic height-gap estimate bounds the whole-frequency moment; eventual 64th-moment smoothing remains an open sufficient input."
tags: []
sources: []
id: L1006
statement: "Let p(b)=(b-1)2^(-b), b>=2, phi(t)=7/8+cos(2*pi*t)/8, and K_m g(s)=sum_b p(b)g(s*2^(-b) mod 3^m). For m>=1, integer p>=2, and a nonzero nonnegative function f on the units modulo 3^m, put R=sum_units f^p, sigma=sum_units(K_m f)^p/R, a=7/8 and W_p=1-a^p-p*a^(p-1)/8. If f is lifted to the units modulo 3^(m+2), then sum_units(K_(m+2)[phi*f])^p <= [9*a^p+W_p*(153/98)*sigma^(1-2/p)]R. For the field F_0=1, F_m=K_m[phi*F_(m-2)] with terminal child 1 at m=1,2, eventual sigma_(m,64)<=3/5 consequently implies R_(n,64)<=C*(31/32)^(n/2), uniform exponential decay of F_n on units, and the joint mixing estimate (H) through L1171. The eventual smoothing premise is not proved."
status: proved
tier: 0
lean: Collatz.L1006.claim
depends_on: [L1171]
created: 2026-10-25T02:30:00Z
updated: 2026-12-09T08:08:24Z
---

# L1006: moment contraction from generated-field smoothing

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1006_generated_moment_smoothing/_proof|_proof]]: Positive cyclic laws, a quadratic branch bound, exact height-gap resolvents and the remaining full-boundary input.

[[theory/models_computation/L1006_generated_moment_smoothing/evidence/_index|evidence/]]: Rational cyclic laws and finite branch witnesses; separate optional floating diagnostics reproduce larger finite tests.

***

**Standing: author-recorded, tier 0.** The proved assertion is an operator
inequality and its conditional consequence. No eventual smoothing, joint
mixing rate, or positive-integer convergence is claimed. The declaration named
in the `lean:` field, `Collatz.L1006.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it proves the operator inequality and the conditional
consequence, with the comparison it uses from L1171 and L1168 proved inside
its own module. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays 0.

## Statement

Let p(b)=(b-1)2^(-b), b>=2, phi(t)=7/8+cos(2*pi*t)/8, and K_m g(s)=sum_b p(b)g(s*2^(-b) mod 3^m). For m>=1, integer p>=2, and a nonzero nonnegative function f on the units modulo 3^m, put R=sum_units f^p, sigma=sum_units(K_m f)^p/R, a=7/8 and W_p=1-a^p-p*a^(p-1)/8. If f is lifted to the units modulo 3^(m+2), then sum_units(K_(m+2)[phi*f])^p <= [9*a^p+W_p*(153/98)*sigma^(1-2/p)]R. For the field F_0=1, F_m=K_m[phi*F_(m-2)] with terminal child 1 at m=1,2, eventual sigma_(m,64)<=3/5 consequently implies R_(n,64)<=C*(31/32)^(n/2), uniform exponential decay of F_n on units, and the joint mixing estimate (H) through L1171. The eventual smoothing premise is not proved.

All sums use unnormalized counting on units. In phi*f the phase is evaluated
at r/3^(m+2), and f at r modulo 3^m. At p=2 the exponent zero has value one,
including at zeros of K_m f. The recurrence starts from the original constant
boundary and defines a consistent positive Fourier law.

The [proof](_proof.md) derives the moment identity, the exact nine-lift
quadratic expansion, the height-gap resolvents, and the coefficient 153/98.
It also records the precise failures of arbitrary-input and short-history
repairs, along with a base-five obstruction to extrapolating finite tests.

**Dependency role.**
[[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|L1171 consumes uniform exponential decay of this positive comparison field to obtain (H)]].
The operator inequality itself is derived directly without a mixing premise.

## Remaining inputs

[[theory/models_computation/L1007_generated_field_smoothing/_index|L1007 states the eventual 64th-moment smoothing input]].
[[theory/models_computation/L1008_quadratic_branch_supplier/_index|L1008 states the alternative 32nd-moment two-height input]].
Neither input is known to be necessary or strictly weaker than (H).
[[research/models_computation/height_preserving_phases/whole_frequency_moments|The research sketch keeps the separate density and integrality interfaces explicit]].

## Verification

Run `uv run --no-sync python wiki/theory/models_computation/L1006_generated_moment_smoothing/evidence/main.py`.
The [evidence description](evidence/_index.md) separates exact finite checks
from optional floating diagnostics and the analytic proof.

## Roadmap

The stated moment-smoothing operator inequality and conditional mixing implication are closed at author standing (tier 0), with `Collatz.L1006.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Discharge one of the open sufficient smoothing inputs, [[theory/models_computation/L1007_generated_field_smoothing/_index|L1007]] or [[theory/models_computation/L1008_quadratic_branch_supplier/_index|L1008]], in [[research/models_computation/height_preserving_phases/whole_frequency_moments|the whole-frequency moments sketch]].
