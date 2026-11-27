---
name: theory/spine_potential/paid_excursion/L11417_nonzero_rational_evaluation_transfer/_proof
title: "L11417: Proof"
desc: "An explicitly admitted positive original has a small non-coboundary kernel vector whose actual state sum vanishes."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11417: Proof

***

Use original Z_0=v_0=198535 and the nine-digit word 101011011.
Exact forward replay gives

    Z=[198535,223352,251271,282680,318015,
       357767,402488,452799,509399,573074].

This is also a literal positive native 9/8 block path from the
original Collatz integer m=2v_0-5=397065. Its block replay and
terminal phase are checked in the local evidence. Take h=3,J=6 and

    c=(-8,-24,-11,12,12,7).

Direct integer and rational calculation gives

    R_0=R_1=R_2=0,  S_0=0,
    phi=-1/32768,  delta=43,  R_3=-16.

For the zero extension of the first N=8 digits,
xi=198535+(1/9)sum_(j<8)e_j(8/9)^j. Thus xi<198536, and

    xi|phi|+43(8/9)^3 < 198536/32768+43 <512=8^3.

The actual residual states S_3,S_4 are 0,-2; they need not collapse
to a trivial polynomial factor. The next native carry after the nine
admitted digits is 6, outside {0,1}; no infinite binary source is
asserted. The claimed N=8 endpoint is included in the nine-digit
replay; the extra digit is retained only to check the residual transition.

This refutes the proposed sign transfer, not
[[theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry/_index|the slab consumer]],
whose nonzero-state-sum hypothesis is essential. The positive conic
construction instead proves an actual source sign from C Z_0+d a_0.
