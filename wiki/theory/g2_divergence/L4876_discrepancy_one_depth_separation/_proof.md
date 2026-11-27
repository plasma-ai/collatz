---
name: theory/g2_divergence/L4876_discrepancy_one_depth_separation/_proof
title: "Complete envelopes for the geometric block pair"
desc: "Exact infinite-future inequalities and the first violated arithmetic parity."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-10-27T21:15:00Z
---

# Complete envelopes for the geometric block pair

***

Use the words in [[theory/g2_divergence/L4876_discrepancy_one_depth_separation/_index|L4876]].
Both j-th blocks have length 3r_j and weight r_j. Within a block
the input inserts one zero during the output run and pays that debt
with one additional one after it. Hence every prefix weight difference
is -1 or zero, returning to zero at each block boundary.

The block start is u_j=sum_(i<j)3r_i=3r_j-24. The cut
c_j=u_j+r_j+1=4r_j-23 is the first zero after U_j's second run.
At this cut the current depth is zero. For any later block k, the
scores at the starts of its first and second input odd runs are

    2c_j+48-39r_k/8,
    2c_j+46-39r_k/8.

For k=j+1 the larger is 2-7r_j/4<0, and both decrease for all
later k. Inside an odd run the score decreases with its starting
offset; zeros contribute nonpositive scores. Therefore the complete
future supremum at c_j is zero.

For V write t=u_j+z. If 0<=z<r_j, the current and next output
runs supply scores 3(r_j-z) and 2z. Their maximum is at least
6r_j/5. If r_j<=z<3r_j, the next run supplies 2z>=2r_j.
This proves the stated lower bound everywhere and D_V(t)->infinity.

The exact arithmetic test begins at the half-source state a=1,b=2.
While the output reads ones, this state forces input ones and stays
fixed. U requests its first zero at pair clock three, while V still
requests one. The actual input parity (b+e) mod 2 is one there, a
contradiction. Thus the construction fails the original-source coupling
on its first block; no finite completion or 2-adic argument repairs it.

The evidence checks nine blocks (12264 letters), all prefix differences,
finite instances of the score bounds and this first mismatch. The
infinite conclusions follow from the decreasing-score formulas above.
This purely combinatorial example also applies to freely prescribed
words for the native control maps and gives no map-specific exclusion.
