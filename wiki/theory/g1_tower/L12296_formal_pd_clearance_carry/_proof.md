---
name: theory/g1_tower/L12296_formal_pd_clearance_carry/_proof
title: "A later anchor can supply a formal deep-checkpoint clearance: proof"
desc: "A positive rational literal cycle has every pd depth above two while an immediate shallow anchor fails the proposed necessary next-depth inequality."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# A later anchor can supply a formal deep-checkpoint clearance: proof

***

This proves [[theory/g1_tower/L12296_formal_pd_clearance_carry/_index|L12296]] at author standing.

The length-18 word has eleven odd letters. Composing its affine
shortcut branches gives a rational fixed point
\(x=176123/84997>0\). Its denominator is odd, so parity is defined
by its numerator. Exact branch replay returns to this same rational
and gives precisely \(1^{10}010^6\). The remaining odd-run lengths
in one period are
\[
10,9,8,7,6,5,4,3,2,1,0,1,0,0,0,0,0,0.
\]
Let \(B_t=3d_t-2t\). Periodicity gives
\(B_{t+18}=B_t-36\), so every suffix comparison in the first
period is decided by that period and the following one. Direct
comparison gives pd times \(0,1,\ldots,7\), of depths
\(10,9,\ldots,3\). The computation therefore proves the infinite
periodic assertion, not merely a finite-suffix test.

The first even exit is at time 10. The following anchor is at time
11 with depth one, and its exit is at time 12. The depth-ten anchor
at time 18 contributes \(30-2(18-10)=14\) at the first exit
and \(30-2(18-12)=18\) at the second. All later repetitions
lose 36 in score. Thus the clearances are exactly 14 and 18, with
\[
14=\max\{0,3\cdot1-2\cdot1,18-2(1+1)\}.
\]
For \(V=2\), every pd depth exceeds \(V\), but the immediate-next
inequality would demand \(1>(10+2)/3=4\). The carried branch
explains the failure. A generator requiring that inequality samples
a sufficient subclass only; a covering argument must retain the later
anchor actually supplying the maximum. None of this constructs a
positive integer with the displayed infinite rational parity word.
