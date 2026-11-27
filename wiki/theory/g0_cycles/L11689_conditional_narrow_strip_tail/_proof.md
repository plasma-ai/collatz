---
name: theory/g0_cycles/L11689_conditional_narrow_strip_tail/_proof
desc: "An explicit narrow-strip exclusion conditional on the stated logarithmic lower bound."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11689_conditional_narrow_strip_tail/_proof

***

Let p_R(l) count positive clock words whose raw prefix-height range,
including both endpoints, is strictly less than R. We bound p_(11/10).
Translate such a lift into (0,11/10). Its heights have the form

    {t+j theta}+b_j,  b_j in {0,1},  theta=log2(3).

The choice b_j=1 is allowed only when {t+j theta}<1/10. Strict range
allows t to avoid all phase and endpoint events. For m=3072, the exact
finite arc check in the evidence proves that at most 312 of the m+1
points {j theta}, 0<=j<=m, lie in any arc of length 1/10. It uses
rational enclosures of theta, verifies each fractional-part ordering and
separates every arc-boundary comparison; an unresolved comparison fails.

There are at most 2(m+1)=6146 open event cells as t varies. In each,
ignoring positive-clock restrictions only enlarges the set of bit
assignments. Each event cell and bit assignment fixes every clock
difference, so

    p_(11/10)(3072) <= 6146*2^312 < 2^325.

The same bound holds for a shorter remainder block: its points and
events are subsets of this set. Dividing any longer word into blocks gives

    log2 p_(11/10)(L) <= 325 ceil(L/3072).

For a putative source, [[theory/g0_cycles/L11688_seam_paid_window_separation/_index|the seam-paid window theorem]] puts every factor of length at most K in this strip. Since
epsilon=Lambda/log 2<=Omega<1.1, K>=3 implies A=K theta+epsilon<2K.
The assumed lower bound, and no stronger logarithmic theorem, give

    max x < (2^1.1/3) K A^13.3 < 2^13 K^14.3.

Set z=log2 K and L=ceil((14.3z+13.1)/theta). The equal-window
argument forces all K factors of length L to be distinct. Here L<K:
the linear bound below is less than 2^z for z>=7672. As theta>79/50,

    L <= (715z+734)/79,
    log2 p_(11/10)(L) <= (232375z+79112150)/242688.

For z>=7672 the last expression is strictly less than z, because
10313*7672>79112150. Thus K<=p_(11/10)(L)<K, a contradiction.

The finite arc maximum, arithmetic constants and a separate length-20
strip count are replayed by the evidence entry point. The mathematical
reduction from that finite maximum to the conditional tail is the
argument above. This proof neither establishes Lambda>=A^(-13.3) nor
excludes the remaining periods or wider strips. In particular an
asymptotic rate threshold near 1.94, without control of the relevant
continued-fraction coefficients, is not a uniform exclusion theorem.
