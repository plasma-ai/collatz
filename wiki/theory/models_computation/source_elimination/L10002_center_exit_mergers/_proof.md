---
name: theory/models_computation/source_elimination/L10002_center_exit_mergers/_proof
desc: "Eight fixed originals have guarded native mergers with positive integral donors below their unchanged original rank."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10002_center_exit_mergers/_proof

***

Write A0=121033243190 and DA=125524238436, so A=A0+DA*j and v2(DA)=2.
For distinct j,j', LTE gives

    v2(3^(A0+DA*j)-3^(A0+DA*j'))=4+v2(j-j').

Consequently every t-letter native source word, and every t-letter
companion word after multiplication by the unit 3^d, depends only on
j modulo 2^(t-4). All formal constants, odd counts and clocks in the
statement are determined by these words. No bit is chosen after the
original is fixed.

The evidence regenerates the table from its eight j0 values. It computes
Y=3^A modulo 2^(t+12), replays each native word and updates c by
c->3c+2^s at an O, leaving c unchanged at an E. It checks the initial
shadow exit, the first floor crossing, the first positive constant and
the displayed equal affine endpoint. It searches all offsets -t through
t at every preceding clock. This is complete for formal meetings:
equal coefficients require d'=o_s-p_s, whence |d'|<=s. These are exact
finite integer checks, not a sampled prediction of later words.

Equality of the affine maps gives an integer meeting. L5511 supplies
T^(N+36)(n)=3^A-10. For h=2*3^(A+d-1)-1 one has
T(h)=3^(A+d)-1 and rank(h)=2^(A+d). The table's offsets satisfy
-81<=d<=43, so 1<=A+d<N-1 for every N>=N0. From L5511,
R=2^30*K-4 with K=(2^(N+6)+17)/3^23 gives R>2^(N-1).
Thus rank(h)<R for every member of every guard, including members
smaller than its displayed representative. The guard has j>=0 as a
separate condition; no negative original is used.

The general monotone-sum identity also shows that after the first floor
crossing the source never re-blocks. The finite certificate itself only
needs the word through t. These eight guards are not an exhaustion of
the progression or of all positive originals.
