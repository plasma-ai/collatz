---
name: theory/models_computation/fixed_source_rigidity/L11302_bounded_edit_useful_rows/_proof
title: "L11302: proof"
desc: "Two clean windows of the same phase give a useful norm-two row at an explicit horizon, excluding a precisely stated structured infinite family."
tags: []
sources: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11302: proof

***

Call a start r in{0,...,R} clean when its length-k window contains none
of the edited positions. Each edit spoils at most k starts, so at most
hk starts are unclean. Since R>=hk+d, there are at least d+1 clean starts.
Two, say i<j, agree modulo d. Their unedited period words, and hence their
actual length-k windows, coincide.

Subtract their complete path identities. Coprimality and integer endpoints
give q^k divides y_j-y_i. Strict positive growth gives y_j-y_i>0. Also
y_j<(y0+1)(p/q)^j, so

    q^k <= y_j-y_i < (y0+1)(p/q)^R.

The integral relation delta_j-delta_i has norm2 and its weighted price
y_i+y_j is less than2(y0+1)(p/q)^R. Both its value and price use the
same actual source; all endpoints through R+k are required.

For the infinite conditional conclusion use R=hk+d_k at the fixed shift.
The displayed inequality would imply

    [q/(p/q)^(h+delta)]^k < (y_s+1)(p/q)^D

for cofinally many k. Its base is greater than1 while its right side
is fixed, a contradiction. The native charts, original pullback and
full content division remain those of the window identity; multiplying
and refunding value and price together does not change this contradiction.

For d_k=k+1, the largest integer h satisfying the strict inequality is16
at9/8,6 at243/128 and115 at2187/2048. These thresholds are checked by
p^(h+1)<q^(h+2), not rounded logarithms. The3/2 control allows only h=0;
no such periodic approximation of its actual infinite word is asserted.

The finite check covers all8148 cases d,k=1,...,4 and h=0,1,2, using
R=hk+d, every binary base and every exact-h edit set. In the retained
period-d=k+1 examples at k=96 and128, one edit at k-1 is repaired at
R=2k+1 by the clean starts(k,2k+1). These two horizons use the same
positive native GE original as their preceding R=2k tests.

The proof applies equally at any fixed shift, with its actual y_s. It
does not give constants uniform over all shifts or a universal bound
on the number of edits. Signed fixed points and other carry signs are
outside the strictly positive increasing state hypothesis.
