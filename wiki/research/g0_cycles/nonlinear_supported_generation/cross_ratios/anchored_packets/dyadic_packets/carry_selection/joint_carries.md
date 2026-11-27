---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_carries
desc: "Separate coprime conductor conditions and a native doubled target whose halves are both nonintegral."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_carries

***

For half words a,b of the same clock(l,A), let D=2^A-3^l and E=2^A+3^l.
Both are odd and coprime: a common divisor divides2*2^A and2*3^l, hence
divides2. Neither is divisible by3. The carry formula gives

    C_ab=3^l*C_a+2^A*C_b,
    DE divides C_ab iff C_a+C_b=0 modD and C_a-C_b=0 modE.

Rotation halves pay D from an integer source, but
[[theory/g0_cycles/nonlinear_supported_generation/L9113_rotation_splice_barrier/_index|their splice cannot lower its maximum]].
Nonrotation halves need not be individually integral cycles. Consider

    w=(1,1,1,1,1,1,5,2), C_w=8225, D=1631=7*233, E=14753,
    v=(1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4), C_v=66816337,
    8*C_v=E*(5*C_w-3*D).

These are the whole-word data behind
[[theory/g0_cycles/nonlinear_supported_generation/L9111_dyadic_packet_peak_transfer/_index|the doubled dyadic packet]].
Rotate v by seven letters and split it into two length-eight, sum-thirteen
halves. Their carries10489 and39995 differ by2E. Clear the reduced source
denominator233, rather than the full conductor1631. The literal native
offset-233 cycles are

    source: 1175,1879,2935,4519,6895,10459,15805,1489,
    target: 647,1087,1747,2737,2111,3283,5041,3839,
            5875,8929,6755,10249,7745,5867,8917,3373.

They close with maxima15805 and10249. The isolated half fixed points
are10489/7 and39995/7, both nonintegral, although their joint native
conductor is paid. The target is primitive because its word has a
unique4. Thus joint carry payment is not merely concatenation of
pre-existing integer cycles. The ordinary sum residue is
(10489+39995) mod1631=1554, so offset1 does not give an integer target.
Prime647 is absent from every source state and from233, showing a
separate support debt. The
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|exact reconstruction]] checks every displayed row,
both half denominators, the full identity and the unpaid prime.

The open input is an ordinary-source rule producing actual carry-code
members satisfying both congruences and the maximum condition. Solving
the congruences in an unrestricted lattice is not such a rule. A new
formal character or rank does not supply nonnegative closed occupation.
