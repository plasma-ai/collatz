---
name: theory/g0_cycles/L2500_strict_stabilized_norm_supplier
desc: >-
  L2500: the strict stabilized norm bound on primitive minimum-three unit sources remains open.
tags: []
sources: []
id: L2500
statement: >-
  For every primitive positive-label word with D=2^E-3^K>0
  and every closed unit source value at least three, the anchored
  stabilized certificate C_stab defined in L2495 is less than D.
status: open
depends_on: [L2495]
created: 2026-10-27T15:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2500_strict_stabilized_norm_supplier

[[theory/g0_cycles/_index|..]]

***

**Dependency role.** [[theory/g0_cycles/L2495_anchored_stabilized_norm_consumer/_index|L2495]] defines a positive
finite certificate and proves D-divisibility on an integer source.
The proposed strict inequality would therefore imply L526. Its
converse and any claim that it is strictly weaker are unknown.

The [[research/g0_cycles/shared_integer_values/balanced_returns/examples|retained first tests]] give strict prefix bounds
on all six principal sources, including a neutral zero at noncoprime
counts. The nineteen-state surplus calibration has a complete
100-state orbit with gcd equal to its true divisor; its physical
offset-125 clearing has a one-state orbit whose certificate is D.
These examples do not exclude the full-divisor unit-entry case.

The [[research/g0_cycles/shared_integer_values/balanced_returns/_index|whole-target sketch]] also keeps a literal-return
consumer. A forcing-sensitive estimate or a global return on an
integer unit source is missing. More samples, or a proof that the
certificate merely equals gcd(D,N), would not settle that gap.

**Standing.** Open; no proof tier is claimed.

The [[research/g0_cycles/shared_integer_values/balanced_returns/evidence/_index|exact evidence contract]] describes the
retained witnesses and finite checks. Computation does not prove
an unstated uniform supplier.

## Roadmap

- [ ] Prove the strict stabilized-norm bound on primitive minimum-three integer unit sources (excluding the full-divisor unit-entry case), or refute it.
- [ ] Pair a proof with [[theory/g0_cycles/L2495_anchored_stabilized_norm_consumer/_index|the L2495 consumer]] or the alternative literal-return route in [[research/g0_cycles/shared_integer_values/balanced_returns/_index|the balanced-returns sketch]] toward [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
