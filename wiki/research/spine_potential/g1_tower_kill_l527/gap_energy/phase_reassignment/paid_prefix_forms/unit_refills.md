---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/unit_refills
desc: A plateau potential drops by its exact clock but a one-unit depth change can refill it arbitrarily.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/unit_refills

For one actual unit-gap row 2^(e+1)v=3^d u+1 with d,e>=2, define

    h_d(u)=(3^d-2^(d+1))u+1, H_d(u)=v2(h_d(u)).

The complete signed identity is

    2^(e+1)h_e(v)=3^e h_d(u)
        +u(3^e 2^(d+1)-3^d 2^(e+1)).                         (1)

For e=d, H decreases exactly by d+1. For e!=d, the old H equals
min(d,e)+1: use h_d(u)=2^(e+1)v-2^(d+1)u and the oddness of both banks.
The displayed correction also has valuation min(d,e)+1; its sign is that
of e-d. It cannot be dropped during a change of depth.

## An unbounded refill at a fixed jump

Fix d>=2, e=d+1 and n>=1. Set L=n(e+1)+1, c=3^e-2^(e+1), and
choose v by the two compatible congruences

    v=(2^L-1)c^(-1) mod 2^(L+1),
    v=2^(-e-1) mod 3^d.

The coprime moduli give a positive odd v. Then
u=(2^(e+1)v-1)/3^d is positive odd, H_d(u)=d+1 and H_e(v)=L.
The constant-e identity from (1) gives n subsequent unit rows; before each
one, H_e is at least e+2, forcing the exact valuation e+1 of 3^e v+1.
All banks stay positive since e>=3. Thus no price depending only on the
fixed depth jump can bound the refill. Each n uses one finite integer
source, and the sources are different; this is not an infinite orbit.

The witness d=31,e=32,n=16 refills H from 32 to 529 with a 561-bit bank.
The retained deep fixture, at its original source, has plateau values
3078,2565,2052,1539,1026,513 at depth 512. The jump to 513 refills H to
3084; it then falls by 514 per row until the next jump refills it to 3090.
The full signed correction is checked at each transition.

The [[theory/g1_tower/L3864_arithmetic_depth_ramps/_index|collective ramp
consumer]] avoids a bounded per-jump assumption. It handles every correction
together at one original source. Its extension to arbitrary depth sequences
remains the [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/general_forms|full height and nonvanishing
problem]]. The exact witness construction and deep reconstruction are part
of this research folder's evidence/main.py.
