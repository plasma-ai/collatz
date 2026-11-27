---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/witnesses
desc: Actual deep finite cancellation families and a diffuse positional H1 word with infinitely many phase ties.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/witnesses

***

All finite realizers below are ordinary positive integers. Their sources
change with the displayed parameters. No infinite integer realizing the
positional word is claimed. Use the notation of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|complete
joint-clock row]]. The shared evidence regenerates every named witness
and checks the full parity word, not just the final affine equality.

## A shallow burst with a large ternary toll

Direct composition of u=0010011001001000000 gives G=19, o=5 and
A=3^12. Thus v3(A)-o=7, larger than 1+log_3(G/2). A pure-even
logarithmic valuation formula cannot simply be transferred to all stretches.

An actual finite family has selected depths (7,20,7), stretches u and
000, and N=430+512j for j>=0. Put t=N-32 and

```text
M=2^39 3^t-1,       m_1=3^(t+12),
m_2=(3^N+7)/2^10.
```

Since 3^N is 1017 modulo 2048, the second gap is exactly three and
m_2 is odd. The first reset follows from
3^12(3^t 2^39-1)+3^12=2^39 3^(t+12); direct parity iteration checks
the shallow stretch. Grouping source plus first carry against the second
carry gives C=2^39, primitive point (3^N,7), raw Gamma=t+12,
h_c=log_2 7 and residual clock K-v2(C)=10. The raw cancellation can
grow arbitrarily while the useful clock remains bounded.

## A family with every selected depth and finite clearance large

For s>=3 set G=2*3^(s-1), H=2G/3+s, K_0=G+H,
A=2^G-1 and B=A/3^s. The elementary order of 2 modulo powers of 3
gives v3(A)=s. Choose an arbitrarily large even N with

```text
3^N = 2^(s+3)-7 modulo 2^(s+4),       N>H+s.
```

Such N lie in an arithmetic progression of period 2^(s+2): the even
powers of 3 traverse the residues 1 modulo 8. The target is 9 modulo
16, so N=2 modulo 4. Put t=N-H-s and M=2^K_0 3^t-B. For selected
depths (s,H,s) and stretches 0^G,000, the exact banks are

```text
m_1=3^(s+t),       m_2=(3^N+7)/2^(s+3).
```

They are positive odd integers. The first exit satisfies
3^s M-1=2^G(2^H 3^(s+t)-1), proving its exact even gap. The second
exit satisfies v2(3^N-1)=3 and v2(3^N+7)=s+3. The selected anchor
scores strictly decrease in the retained finite word; its two local
clearances are 3s and 3s-6. This is a finite score claim, not a claim
about each anchor's complete infinite future.

For the partition source-plus-first-carry versus last carry,

```text
C=2^K_0,              primitive point=(3^N,7),
Gamma=s+t,           sum_i v3(A_i)=s,
K-B_prim=s+3-log_2 7,
(K-v2(C))/h_u=(s+3)/(N log_2 3).
```

The uncharged margin grows with s, but the residual-clock ratio tends
to zero; N grows at least exponentially in s. For each fixed epsilon>0,
the charged margin tends to minus infinity. High finite depths do not
justify omitting Gamma or the height term. L3780 absorbs the first reset
and explicitly charges K_0 to this large original source.

## Positional H1 and growth do not force eventual phase separation

At level s>=3 use G,H above and R=ceil(4G/s). A macro starts at depth
s, makes R one-even-letter transitions to depth s, takes 0^G to depth
H, and makes one one-even-letter transition back to depth s. Repeat
the macro G times before increasing s by one, using another one-even-letter
transition. Every anchor score 3d-2c strictly decreases, and all local
clearances are at least 3s-2. In a run of depth d with next-anchor
clearance Q, its pd depths are bounded below by min(d,ceil(Q/5)); an even
gap time is dominated by a later anchor whenever its clearance is positive.
Consequently the word satisfies positional H1.

At the long-even reset nu_i=D_i=s, while all other tolls are one. The
normalized phases therefore tie infinitely often. For one macro,

```text
D=(R+1)s+H,       K=D+R+G+1.
```

Since log_2(3)-1>7/12 and R>=4G/s,
(log_2(3))D-K is bounded below by a positive constant times G for
all s>=3. For example, writing (a-1)D-(R+G+1), the R contribution
is at least R(7s/12-1)>=G(7/3-4/s); the H contribution is at least
7G/18+7s/12, which makes the total positive even at s=3.
A level adds order G^2 to both elapsed time and logarithmic gain. A
single macro changes either by at most order G, and the previous level
already has order G^2 gain and time. Thus the homogeneous multiplier
tends to infinity even within macros, and the largest completed depth
divided by elapsed time tends to zero.

The finite test realizes one macro for each s=3,4,5,6, paying its
original bank. Consecutive partitions ending at good terminals have no
extra ternary cancellation but still have substantial coefficient heights
and negative charged margins. This does not refute arbitrary adaptive
grouping on a single hypothetical H1 integer. It shows why a positional
growth argument cannot replace the actual positive-bank potential.

## Several high-phase blocks and prescribed source cancellation

An additional normal-form control uses depths (2,2,2,2) and stretches
0^54,0^54,0. Here K=115, D=6, and the first two toll blocks have
phases 8 and 6. Their union has prefix clock 112. Write
H_*=(9+2^56)(2^54-1)/81. Let M_0 be the least bank in the complete
parity cylinder modulo 2^116. For t=5,20,100 impose additionally

```text
M = 3^t-H_* modulo 3^(t+1),       M=M_0 modulo 2^116.
```

The Chinese remainder theorem gives a positive bank with v3(M)=0 and
source-group excess exactly t. Every prescribed letter is checked at
that original integer. This tests several high blocks and large source
ties, beyond single-block examples. Absorption obeys L3780's original
outside-bank bound, and the remaining source coefficient is no larger.

## Signed and multiplier controls

The 3x-1 cycle 5,7,10 has two-reset signed terms (81,-9,-8) summing
to 64. A group need not be at least its positive bank term, so the
positive grouping proof does not transfer. The shortcut 5x+1 cycle
1,3,8,4,2 is checked in its chart y=3x+1 with the required residue
y=1 modulo 3. The local countercontrol 527,1318,659 in L3781 checks
the failure of transferring the paid-potential constants to multiplier five.
Seed seven retains the original bank M=1, including through prefixes
of its eventual cycle. None of these controls is excluded by the sketch.
