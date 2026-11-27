---
name: theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity
title: "L5920: odd-cycle nonexpansion characterizes the fixed point"
desc: "Cyclic closure turns a repeated odd-step exponent into a 3-adic expansion; the positive-unit product bound closes the distinct-exponent case."
tags: []
sources: []
id: L5920
statement: "Let C=(x_0,...,x_(r-1)) be a cycle of distinct positive odd integers with 2^(a_i)x_(i+1)=3x_i+1, a_i positive integers, and indices modulo r. The following are equivalent: C=(1); a polynomial F in Z_3[X] satisfies F(x_i)=x_(i+1) for every i; the successor is 3-adically nonexpanding on C; and the a_i are pairwise distinct. Nonexpansion means v_3(x_(j+1)-x_(i+1))>=v_3(x_j-x_i) for every i!=j."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:36:32Z
updated: 2026-10-27T08:36:32Z
---

# L5920: odd-cycle nonexpansion characterizes the fixed point

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity/_proof|_proof]]: Finite cyclic isometry, exact shift telescoping, and the positive-unit product inequality prove the four-way equivalence.

***

The [proof](_proof.md) is elementary and author-recorded, tier 0. It
does not use a polynomial period theorem or a finite period enumeration.
It also derives an exact signed valuation identity for every cyclic shift.

This is an equivalence on a complete cycle, not an existence assertion
for an interpolant. The assertion that every positive integer odd cycle
has an interpolant remains equivalent to exclusion of nonterminal cycles.
No nonterminal integer cycle is constructed or excluded by assuming
that interpolant without proof.

## Scope and verification

Closure is used to make every pair-distance invariant under a
nonexpanding cyclic permutation. The literal multiplier 3 then makes an
equal-exponent step strictly contracting. Positive integrality supplies
x_i>=1 to the real product bound; that bound is the only use of ordinary
integer membership, and the proof also works for rational cycles with all
labels at least one and positive integer exponents. A finite trajectory
prefix has no cyclic distance argument.

The [[research/models_computation/odd_cycle_interpolation/_index|odd-cycle interpolation analysis]]
states the unresolved supplier and the controls. Its
`evidence/main.py` reconstructs the controls, exact Newton coefficients,
the shift identity, and the trajectory conflict. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/odd_cycle_interpolation/evidence/main.py
```

These exact finite checks support the examples; the universal equivalence
is proved in prose. There is no independent verification or Lean warrant.

## Roadmap

The equivalence is closed at author standing. Constructing an interpolant
for every original integer cycle is the unresolved whole-target step.
The linked analysis records why the tested local repairs do not supply it.
