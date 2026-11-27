---
name: theory/g0_cycles/L1106_near_joint_spacing_counterexample/_proof
title: "Original and transformed spacing: exact near witness"
desc: "A fixed anchor, primitive integer-coefficient normalization, and the all-anchor limitation."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Original and transformed spacing: exact near witness

***

Take A=65 and the following 41 odd positions:

```text
0,3,6,7,8,11,12,14,15,16,18,19,23,27,29,31,33,34,35,36,37,
38,41,42,44,45,47,48,49,50,51,52,54,55,56,57,59,60,61,62,63
```

The point at the displayed anchor is
`n=876276220365317581571/D`, where `D=22131145802542991`.
The direct word reconstruction verifies positivity, exact parity and closure,
65 distinct states, and this reduced denominator. All 2080 original pairs
have spacing ratio at least `30149887099957285/D>1`.
Here the original ratio is `abs(z_j-z_l)/(2^r*3^o)`, where r is the
maximal common forward parity length and o counts odd branches in the
maximal common backward parity block of the two states.

The least Bezout choice is h=12,u=19, since 65*12-41*19=1;
3^12>2^19, so this choice is near. Let C_i=floor(65i/41),
`a_i=2^(q_i-C_i-min_j(q_j-C_j))`, and j=i-h modulo 41. Write

    L_i=2a_i,
    R_i=a_j       if 65i mod 41=0,
    R_i=2a_j      otherwise,
    G=gcd(L_0,...,L_40,R_0,...,R_40)=2,
    x_i=(L_i y_i-R_i y_j)/G,
    b_i=(L_i-R_i)/G,
    c_i=C_(i+1)-C_i.

Thus x would be integral if the original y were integral, and no removable
common coefficient factor weakens the test. The recurrence is exactly
`2^c_i x_(i+1)=3x_i+b_i`. All x_i are positive.

For two distinct transformed entries, match complete labels (c_i,b_i),
not parities of x. If the matching future block has total c equal to s,
and the matching past block contains t transitions, an integral difference
would be a nonzero multiple of 2^s*3^t: subtract the two identical affine
compositions in each direction. The rational reconstruction retains the
same denominator D. Every one of the 820 distinct-pair ratios exceeds one;
the minimum is `37253987557717308/D`, at transformed indices 21 and 26.
Six pairs have a nonempty matching future or past context.

The asset `near_joint_pairs` in
`wiki/research/g0_cycles/integer_cycle_divisibility/evidence/assets/spacing_controls.json`
and the shared spacing entry point re-execute these exact obligations.
Repeating the test at all 41 odd anchors gives two passing anchors. The
minimum across all anchors is `8316894255140195/D<1`, already attained
when the odd position 3 is used as the anchor. The stronger all-anchor
condition is therefore not refuted by this witness.

The varying source b is essential. Positivity and integrality of a solution
to this recurrence do not supply a new unit-offset Collatz cycle. A source
transport or an integer-preserving change of word remains an additional
obligation.
