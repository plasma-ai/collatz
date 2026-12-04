---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/terminal_potential
desc: |
  A uniform terminal-count region contracts both moment and full-carry potentials; an actual integer word refutes a stronger universal cutoff.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-04T04:12:38Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/terminal_potential

***

## A full-carry envelope

[[theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope/_proof|The proof page of L12659]] holds the envelope (ENV) and its proof, with alpha=1/32, s=33/64, q=3^s and mu=(1+q)/2. For a proper word of length H>=1 with w ones and 20w<=11H it proves (LOW): M_H<(989/1000)^H M_0 and Y_H<(5953/6000)Y_0.

This proves neither the region's native density nor an infinite sequence
of admitted originals in it. The explicit infinite class in
[[research/moving_height_block_potential/source_carry_phase/native_transport/paired_sources|the common-height source construction]]
is separate. Sources with20w>11H still need signed accounting; not all
are demands.

## Why the cutoff cannot simply be increased

The stronger universal9/16 cutoff fails on an actual positive integer:

    y=2^4097-(2^1793+1)/3, H=4096.

This is odd and has height4096. Its forced odd step gives

    z=(3y+1)/2=2^1792(3*2^2304-1), R_0=1/3,Z_0=2/3.

The next H actual bits are0^1792 1^2304. Thus w=9H/16,
R_H>2^1790 and V_0<6001. The exact comparison

    3^(33*2304)2^3580 >6001^64 mu^(64*4096)

implies (M_H/M_0)R_H^(1/32)>6001, so Y_H>Y_0.
This is a counterexample to a universal terminal-word envelope. No
preceding native first block is supplied for y, so it does not refute
a statement restricted to the two-block core. It is not a nonconvergent orbit.

For the zeros-first extremal words the asymptotic carry base is
q^theta 2^(alpha(1-theta))/mu. Its threshold is approximately0.55278119,
between11/20 and9/16. The proof uses rational comparisons, not this decimal.

## Separate signs and verification

Moment and carried terminal signs may differ on the native core.
For x=4328551,h22,t20,A23,H30,w17, exact intervals give

    0.9468238256 <M_H/M_0<0.9468238259,
    1.0115993 <Y_H/Y_0<1.0115995.

Thus g_p<0<g_Y. This source is outside20w<=11H; a p-demand
classification cannot automatically be used for Y.

The proof is author-recorded, with no independent tier. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|exact evidence]]
checks the constants, the integer word and initial coordinates, the
native distinct-sign source, and finite full-carry replay. No finite run
establishes a native population bound. The argument uses multiplier3
and positive carry; neither is silently substituted into the controls.
