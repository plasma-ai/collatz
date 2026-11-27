---
name: theory/g0_cycles/shifted_gcd/L2751_crossing_free_cancellation/_refutation
title: "No crossing forces unit cyclic cancellation"
desc: "Author-recorded argument for L2751."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# No crossing forces unit cyclic cancellation

***

Take e=(1,1,1,1,1,3,1,3,1,3). Then

    D=6487, H=2, M=3, tau=13, d=499,
    U=(1184,1776,2664,3996,5994,8991,3434,5151,1994,2991).

The shared exact replay verifies all closing rows, distinctness and
minimum greater than one. For every unordered phase pair it tests all
levels that can cross: once B^l(U_low-r/2)>U_high-r/2, larger levels
cannot cross. There is no strict crossing, but tau=13.
The heights are (5,5,5,5,6,6,5,6,5,5), and their balanced word is
(0,0,0,1,0,0,1,0,0,1). Thus a coprime rotation count is consistent
with nonunit cancellation. The control has r=499/3>1. It does not
refute a proof that genuinely uses r<1 and the exact nonconstant forcing.
