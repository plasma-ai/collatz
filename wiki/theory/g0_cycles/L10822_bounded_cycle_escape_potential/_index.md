---
name: theory/g0_cycles/L10822_bounded_cycle_escape_potential
desc: "Absence of a smaller actual cycle yields bounded visit potentials and phase-independent eventual stabilization across all dyadic scales."
tags: []
sources: []
id: L10822
statement: |
  Let c be positive odd and x_i a positive odd integer cyclic source for
  S_c(y)=oddpart(3y+c), wholly above c, with minimum m and length K.
  Let B be the odd integers strictly between c and m, b=|B|. Suppose
  there is no actual S_c cycle wholly above c with minimum below m.
  Kill trajectories when they reach y<=c. Each trajectory visits every
  element of B at most once. Its total number Psi(y) of B visits exists
  even if the trajectory never terminates, satisfies 0<=Psi<=b and
  Psi(y)-Psi(S_c(y))=1_B(y) for y>c, with Psi=0 below or at c.
  In the L10820 graph at dyadic scale J, the least nonnegative escape
  potential Phi_J exists and increases with J on common odd vertices.
  For each (i,y), eventually present, Phi_J(i,y)<=Psi(y) and Phi_J(i,y)
  eventually equals Psi(y). Thus its limit is independent of source
  phase. A common finite stabilization scale exists on all phase-tagged
  B seeds, without an asserted effective bound. The partial next-return
  map on B has a directed cycle exactly when an actual cycle wholly
  above c has minimum below m. Finite graph absence of a bad cycle alone
  gives only the bound K*b, not the value-only bound b.
status: proved
tier: 0
depends_on: [L10820]
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:55:01Z
---

# theory/g0_cycles/L10822_bounded_cycle_escape_potential

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10822_bounded_cycle_escape_potential/_proof|_proof]]: Under no smaller actual cycle, visit potentials are bounded, phase independent in the limit and pointwise eventually stable.

***

**Standing.** Author-recorded proof, tier 0; no independent review or
formal verification.

**Dependency roles.** [[theory/g0_cycles/L10820_unit_reset_cycle_graph/_index|L10820]]
supplies the exact finite band graphs and their escape-potential alternative.
The [_proof.md](_proof.md) adds the global no-smaller-cycle hypothesis to
obtain the value-only bound and stabilization, without assuming arbitrary
orbits terminate.

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/escape_flux|flux and marked-return argument]] explains why
graph size alone cannot contradict leastness and preserves both exit classes.

**How to verify.** Read the trajectory proof and, from the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/main.py
```

The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/evidence/_index|finite evidence]] reconstructs seven graphs,
their exact fluxes and the complete native first-return forest.

## Roadmap

The conditional stabilization theorem is complete at author standing.
A source-conditioned contradiction or useful recurrent component remains
unproved; stabilization itself does not supply one.
