---
name: theory/g2_divergence/L4585_actual_carry_offset_bit_obstruction/_proof
title: "Proof: Local carry integration and a high-offset-bit obstruction"
desc: "An exact event sweep avoids the full period, while two actual offsets show that low offset bits alone do not determine short-window mass."
tags: []
sources: []
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:40:00Z
---

# Proof: Local carry integration and a high-offset-bit obstruction

***

On one actual clock sector write

    alpha_s=3^a_s/2^s, a_s=ceil(s rho-theta),
    g(u)=1_{XOR_(s in S)c_6(alpha_s u)=0}.

Here c_6 is the vector of the parities of the first six ternary digits. For
integer start K and integer width U set

    Z=3^(max a_s+6),
    h_s=2^s 3^(max a_s-a_s).

The row changes at the integer grid positions h_s,2h_s,... in Z*u. Its
initial index is floor(KZ/h_s), its first following event is
h_s-(KZ mod h_s), and its code is the code of that index modulo 729.
Processing all coincident events together gives the exact integral of g.
This uses O(|S|) live state and at most

    sum_s (floor(729 alpha_s U)+2) <=2187 |S| U+2|S|

row events. It is independent of the full period 2^max(S). Rational endpoints
are accommodated by a common grid multiplier. The implementation was compared
to the independent retained full-period sweep on five offsets.

The dependence on the initial carry cannot simply be discarded. Take

    S={0,1054},  alpha=(1,3^665/2^1054), U=1.

The actual offsets 0 and 2^1053 have the same low b bits for every b<=1053.
The second row starts at phases 0 and 1/2 respectively, while the first row
has the same phase. The exact moving means satisfy

    mean at 0 >49/50,
    mean at 2^1053 <1/50.

Diagnostics are 0.9841102506 and 0.0013935388. A carrier using only those low
offset bits cannot approximate both means with error below 12/25. This is an
actual-clock witness, not an arbitrary causal target. It refutes fixed-bit
compression at this width, not a paid all-offset bound at a larger width.

At U=1055 both selected offsets have means below 1/3. The dense actual
support {0,...,24}, first sector, also passes at U=25 for offsets 0 and 2^23.
Those are calibration only. The universal initial-carry maximum is still open.
