---
name: theory/models_computation/L9732_coupled_exponent_transfers
title: "L9732: Rational flattening and ordinary coupled transfers"
desc: "A rational minimum transfer loses integrality; coupled transfers recover it under an exact condition and supply strict ordinary descent on a residue language."
tags: []
sources: []
id: "L9732"
statement: "For positive exponent words of type (n,E), n>=2 and D=2^E-3^n>0, the unique rational cycle with least complete maximum is the mechanical word, up to rotation. At a nonmechanical word, transferring one unit from the exponent entering a minimum to the next exponent strictly lowers that maximum; if the source is ordinary and D>1, the resulting target has reduced denominator D at the changed window input. For any nonempty proper binary mask h, define the periodic solution 2^(a_i)u_(i+1)=3u_i+h_i and b_i=a_i+h_i-h_(i+1). When all b_i>=1, y_i=2^(h_i-1)(2x_i-u_i) is a positive same-type rational cycle. On an ordinary source it is ordinary exactly when D divides the weighted numerator S_h; it has smaller complete maximum exactly when u_i>2x_i-X at every selected cut. Every ordinary source with n>=3, 3^n<2^E<4^n, whose cyclic word is a concatenation of 12 and 3(15)^k2 (k>=0), admits such a strict ordinary same-type nonterminal target. No universal ordinary-source selector is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:54:02Z
---

# L9732: Rational flattening and ordinary coupled transfers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9732_coupled_exponent_transfers/_proof|_proof]]: Exact rational flattening, the integral mask criterion, and a residue-based ordinary descent supplier.

[[theory/models_computation/L9732_coupled_exponent_transfers/evidence/_index|evidence/]]: Rerunnable integer and rational checks of minimum transfers, source rounding kernels, residue languages, transient returns and native controls.

***

For positive exponent words of type (n,E), n>=2 and D=2^E-3^n>0, the unique rational cycle with least complete maximum is the mechanical word, up to rotation. At a nonmechanical word, transferring one unit from the exponent entering a minimum to the next exponent strictly lowers that maximum; if the source is ordinary and D>1, the resulting target has reduced denominator D at the changed window input. For any nonempty proper binary mask h, define the periodic solution 2^(a_i)u_(i+1)=3u_i+h_i and b_i=a_i+h_i-h_(i+1). When all b_i>=1, y_i=2^(h_i-1)(2x_i-u_i) is a positive same-type rational cycle. On an ordinary source it is ordinary exactly when D divides the weighted numerator S_h; it has smaller complete maximum exactly when u_i>2x_i-X at every selected cut. Every ordinary source with n>=3, 3^n<2^E<4^n, whose cyclic word is a concatenation of 12 and 3(15)^k2 (k>=0), admits such a strict ordinary same-type nonterminal target. No universal ordinary-source selector is asserted.

This is an author-recorded result, tier 0. The [_proof.md](_proof.md)
contains the complete elementary argument, including the positive-integer
height hypothesis. No independent review or formal verification is asserted.

The [evidence description](evidence/_index.md) specifies exact checks and
their limits. They do not establish the missing universal selector.

**Application.** A hypothetical nonterminal ordinary cycle of least
complete maximum cannot lie in the stated residue language: its supplied
ordinary nonterminal target would be smaller. The construction is only
on that source class; it neither excludes all positive cycles nor covers
all words containing exponents greater than two.

## Roadmap

**Remaining arithmetic.** The
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/transfer_limits|source-selector analysis]]
records the exact P/Q obstruction for the simplest source-forced mask,
the tested larger power-digit construction, and the unresolved whole-source
selection problem. The rational minimax theorem alone supplies no ordinary
target.
