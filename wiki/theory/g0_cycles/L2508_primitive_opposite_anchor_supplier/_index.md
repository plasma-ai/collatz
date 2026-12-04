---
name: theory/g0_cycles/L2508_primitive_opposite_anchor_supplier
desc: >-
  L2508: the strict opposite-anchor bound for normalized primitive minimum-three unit sources remains open.
tags: []
sources: []
id: L2508
statement: >-
  For every primitive cyclic word e of positive integers of length K>=2,
  put E=sum e_i, D=2^E-3^K>0 and let its closed literal unit source
  satisfy 3*y_i+1=2^e_i*y_(i+1), min_i y_i>=3. Root the word so that
  KS_i-Ei is minimal at i=0, set T_i=ceil(Ei/K), q_i=S_i-T_i>=0,
  f_i=2^q_i, epsilon_i=T_(i+1)-T_i and h_0=sigma(f).
  Then the certificate C_pm0 of L2507 satisfies C_pm0<D.
status: open
depends_on: [L2507]
created: 2026-10-27T17:23:23Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L2508_primitive_opposite_anchor_supplier

[[theory/g0_cycles/_index|..]]

***

This quantifies over normalized rooted words, including every permitted
minimum-discrepancy root. The finite necklace test checks one prescribed
cut per necklace; it is not an exhaustive test of all rooted versions.
The stronger bound C_pm<D is also unrefuted on the retained tests.

[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]] supplies the
conditional consequence: this bound would exclude every nontrivial
positive integer cycle. The converse implication is unknown. Neither
strictly weaker keystone standing nor a proof of the bound is claimed.

The [[research/g0_cycles/shared_integer_values/paired_anchors/repairs|exact repairs]]
show why normalization and primitivity cannot be discarded. They also
exhibit surplus from different residue roots and after one stable
observation. No estimate controls that complete surplus uniformly.


**Standing.** Open; no proof tier or independent verification is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|exact evidence contract]] supplies the retained witnesses, full command and finite scope. Computation does not prove an unstated uniform bound.

## Roadmap

The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|whole-target sketch]] identifies the missing complete-divisor estimate. Prove this statement or find a counterexample inside all its literal, normalization, primitivity and height hypotheses.
