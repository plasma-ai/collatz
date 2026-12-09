---
name: theory/models_computation/L1007_generated_field_smoothing
title: "L1007: Eventual smoothing of the generated positive field"
desc: "The eventual three-fifths bound for the 64th moment is open; it would supply a positive uniform phase rate."
tags: []
sources: []
id: L1007
statement: "For F_0=1 and F_m=K_m[phi*F_(m-2)] as defined in L1006, with terminal child 1 at m=1,2, there exists m_0 such that for every m>=m_0, sum_(3 does not divide r)(K_m F_m)(r)^64 <= (3/5) sum_(3 does not divide r)F_m(r)^64."
status: open
depends_on: [L1006]
created: 2026-10-25T02:30:00Z
updated: 2026-12-09T08:08:24Z
---

# L1007: Eventual smoothing of the generated positive field

[[theory/models_computation/_index|..]]

***

## Statement

For F_0=1 and F_m=K_m[phi*F_(m-2)] as defined in L1006, with terminal child 1 at m=1,2, there exists m_0 such that for every m>=m_0, sum_(3 does not divide r)(K_m F_m)(r)^64 <= (3/5) sum_(3 does not divide r)F_m(r)^64.

This is **H-S64**, an open sufficient input. The all-m version is false:
the exact ratio at m=2 is 0.7172528489347849..., whereas at m=4 it is
0.24444016162787102.... These finite comparisons do not establish an eventual
bound. Positive-definite fields with one or two exact generation steps admit
ratios greater than 99/100 at arbitrarily large conductors; they start from
different boundary laws. The original boundary condition remains available.

The first test is to quantify concentration of the actual 64th-moment mass
on nearly invariant intervals of powers of two, with a bound on the mass
outside each interval. The tested power window through conductor 3^1024
shows no flattening, but covers only a small subset of primitive frequencies.
A suitable global mass bound or invariant is missing. Necessity, equivalence
to EO, and strict weakness relative to (H) or the conjecture are unknown.

**Definition and implication.**
[[theory/models_computation/L1006_generated_moment_smoothing/_index|L1006 defines the original field and proves the conditional moment inequality]].
Its [proof](../L1006_generated_moment_smoothing/_proof.md) and
[exact evidence](../L1006_generated_moment_smoothing/evidence/_index.md)
give the finite comparisons and the stated scope of the obstructions.

## Roadmap

- [ ] Prove the eventual three-fifths 64th-moment smoothing bound (H-S64) on the original generated field $F_m$ (using the original boundary condition to control mass concentration outside nearly invariant intervals), or exhibit a counterexample.
- [ ] Combine a proof with [[theory/models_computation/L1006_generated_moment_smoothing/_index|L1006]] to supply uniform exponential decay of $F_n$ and the joint mixing estimate (H).
