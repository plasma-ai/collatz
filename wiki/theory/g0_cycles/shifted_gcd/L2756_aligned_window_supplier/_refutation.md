---
name: theory/g0_cycles/shifted_gcd/L2756_aligned_window_supplier/_refutation
title: "An aligned-window size supplier is false"
desc: "Author-recorded refutation for L2756."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# An aligned-window size supplier is false

***

Use the word in `wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/assets/union_failure_word.json`. The shared replay reconstructs every numerator and closing row. It verifies K=15601, E=24727, H=2, tau=gcd(D,T_0)=1, distinct phases, minimum greater than one and absence of every strict crossing by L2754. Its height range is 35.

Construct precisely the adjacent defects in the statement, including both wrap choices. There are 5677 distinct stripped nonzero cores. Every one exceeds D/3, indeed by a factor greater than 30200000000. The following exact reduction checks every pair without retaining a quadratic table.

Put Q=floor(D/3), t2=12, t3=7. If core23(C-C')<=Q, at least one of

    C=C' modulo 2^12,
    C=C' modulo 3^7,
    |C-C'|<=Q*2^11*3^6

holds. Otherwise v2(C-C')<=11, v3(C-C')<=6 and the last strict inequality is reversed, forcing its core above Q. The replay checks all pairs in these three exceptional families: 21056 comparisons with repetitions, including one ordinary size-window pair. Every exceptional core exceeds Q; their least value is 7D. This does not assert that 7D is the minimum over omitted pairs. The covering inequality suffices to exclude them too. Thus neither alternative in the statement holds.

For the single-defect version alone, the 41-letter increment word in `assets/aligned_window_word.json` gives

    D=420491770248316829, tau=1,
    min W_i=79303883134040374435,
    min core23(J)=236487613661486539.

It is primitive, positive above one and crossing-free, and 3 min core23(J)>D. A two-core difference has 3 core23(C-C')=1490220278182695<D, explaining why this short witness does not refute the repaired statement. The long witness does.

Every full J is divisible by tau, but its individual expansion terms need not be. For H=2 and k=(1,0,1,0,1,0,0,0,0,0), D=6487 and tau=13. The adjacent phases (s,t)=(9,6), heights (3,2), have j=1 summand 13122=5 modulo 13. This is a separate exact failure of termwise divisibility; the whole defect remains divisible.

The long word also refutes range(h)<=ceil(log_B K)+1: its sides are 35 and 8. None of these witnesses has r<1. They rule out the unrestricted suppliers precisely as stated and leave a lattice-dependent failure-cell theorem open.
