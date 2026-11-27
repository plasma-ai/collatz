---
name: theory/spine_potential/paid_excursion/L11421_native_coupled_shadow
title: "L11421: Native sign-coupled shadow and lattice"
desc: "A positive native recurrence gives a sign-coupled rational-power shadow, with an exact inverse only after retaining the native congruence class."
tags: []
sources: []
id: L11421
statement: |
  Let p>q>=2 be coprime, d=p-q, r>=0 an integer, and
  qv_(n+1)=pv_n+r+e_n hold for one infinite positive integer
  source with e_n in {0,1}. Put Z_n=dv_n+r and rho=p/q.
  Then Z_n=qk_n-e_n, Z_(n+1)=pk_n-e_n, and for some eta>0
  delta_n=eta rho^n-k_n belongs to [0,1/p] when e_n=0
  and [-1/p,0] when e_n=1. Conversely, suppose eta>0,
  Z_n=floor(q eta rho^n) is 0 or -1 modulo q, e_n is the
  corresponding digit, k_n=(Z_n+e_n)/q, and these coupled
  half-arc bounds hold. If also Z_0=r mod d and Z_0>r,
  then v_n=(Z_n-r)/d is precisely such a positive native orbit.
  Reflection Z->-1-Z, e->1-e preserves the all-integer recurrence
  but sends its native congruence class r to -1-r modulo d.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:05:34Z
---

# L11421: Native sign-coupled shadow and lattice

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11421_native_coupled_shadow/_proof|_proof]]: A positive native recurrence gives a sign-coupled rational-power shadow, with an exact inverse only after retaining the native congruence class.

***

This author argument uses no interval-exclusion theorem. The native congruence and positivity are part of the converse, so it does not freely transfer between reflected lattices or between multipliers.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/_index|exact retained witnesses]] check finite constructions and controls. They imply no unproved asymptotic estimate and confer no independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|whole-source sketch and joint height-margin gap]] distinguish this result from the open native exclusions and L529.
