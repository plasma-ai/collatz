---
name: theory/g0_cycles/shifted_gcd/L2752_noncoprime_amplitude/_proof
title: "A necessary amplitude in the least consumer cell"
desc: "Author-recorded argument for L2752."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# A necessary amplitude in the least consumer cell

***

If gcd(K,m)>1, the contrapositive of L2750 gives a strict crossing.
L2748 excludes levels one and two, so l>=3. Write U_high=8^l U_low-a.
At l=3 the upper crossing inequality gives a< (5/14)(512-1)=182.5,
so a<=182. As U_low>=1,

    U_high/U_low=512-a/U_low>=512-182=330.

For l>=4 the weaker bound a<(5/14)(8^l-1) gives
U_high/U_low>(9/14)8^l+5/14>330. The global amplitude is at least
this phase-pair ratio. Neither arbitrary amplitude nor coprime K,m is
excluded by the argument.
