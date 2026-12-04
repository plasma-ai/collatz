---
name: theory/g0_cycles/L7933_scheduled_half_target_supplier/_refutation
desc: "A six-step scheduled source has no three-step target under any multiplier permutation."
tags: []
sources: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# theory/g0_cycles/L7933_scheduled_half_target_supplier/_refutation

***

For the periodic multiplier schedule m=(23,37,19), take

    e=(1,4,2,3,13,5), x=(3,35,81,385,1107,5).

These are exact positive odd equations 2^e_i x_next=m_i x_i+1.
The value period is six, t=3,a=14,D=215,M=32553, and
h=(-7,-5,4), S=(769,2227,161), U=(-1,13,1). Thus the source
avoids 1 and has nonconstant absolute half-height.

For any multiplier ordering m and positive word v of length three,
unroll rho(v)=sum_j (product_(k>j)m_k)2^(sum_(i<j)v_i).
An ordinary target requires D|rho(v). The retained exact checker
enumerates all binomial(13,2)=78 positive words of total14 for EACH
of the six multiplier permutations; none has this divisibility.
It also reconstructs every source edge and both full mode identities.

This refutes only the statement on this card. Here a<2t is false,
product m differs from 3^t, and some coordinates are divisible by3.
It does not refute the actual constant-3 odd-half-period supplier.
The matched-conductor repair and its three half targets are given in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/scheduled_controls|the scoped schedule tests]].
