---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/controls
desc: Forced normalization controls, bounded moving-form tests, terminating deep runs, and exact limits of the local recurrence inference.
tags: []
sources: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/controls

***

## Forced positive-word normalization

The executable controls use complete parity words and a positive ordinary
integer realizer. One source is retained across every prefix of each
fixture. They test the elementary construction in
[[theory/g1_tower/L3786_paid_h_separated_normal_form/_index|L3786]], not
the existence of an infinite H1 source.

For depths (6,6,6), stretches 0^162,0 and h=2, a source phase gap of
one forces absorption of clock 168 out of total 175. For depths (3,3),
stretch 0^18 and h=2, the whole prefix is absorbed. These controls
exercise the source inequality, which the random sample does not exercise.

For depths (6,6,6), stretches 0,0^54 and h=3, the toll phases are 6,4.
Their sum is 3^6+2^7(2^54-1), whose outside coefficient is

```text
C=9+128(2^54-1)/81,
(3^6-2^7)C>3^6(2^54-1).
```

Thus using the uncharged B_6 factor for this new merge is false. The
3^((h-1)(r-l)) factor in L3786 is necessary to the stated proof.
Depths (3,3,3,3), stretches 0,0^6,0^54 and h=2 give phases 6,5,4,
which merge twice to phase 4 and test the accumulated deficit.

The evidence also checks 800 random complete-chain cases, 24 regular or
burst prefix/separation choices, three phase-inversion families and a
smooth-source case. The 800 random cases have zero merges and zero source
absorptions; they are not coverage of those branches. The finite-exception
tests use h=2,3,5, depths h,h followed by 4h+3j for 1<=j<=8, initial
stretch 0^(2*3^(h-1)) and then unit zero gaps. Each fixed full-word source
is retained for prefixes of 2,4,8,9 resets. Absorbed clocks are respectively
8,21,167 for these h values, constant across those tested endpoints.

## Actual bounded-dimensional points

The regular and shallow-burst words have d_i=7+6i for 0<=i<=15.
The regular stretches are 0; the burst stretches are
0(110)^((G_i-1)/3), with G_i=(3d_(i+1)-d_i)/2. Each word uses one
least positive realizer across its 11-reset and 15-reset prefixes. The
original banks have respectively 839 and 1695 bits; their cost is paid.

For tested groups Y_r, put g=gcd(Y_r), p_r=Y_r/g,
c_r=out(p_r), u_r=p_r/c_r, retaining the signs in u_r. The exact
moving point and forms are

```text
u=(u_1:...:u_R), coordinate forms Z_1,...,Z_R,
L(Z)=sum c_r Z_r,
N_res=N-v2(g), Phi=N_res-sum log_2 c_r.
```

Nonzero outputs and L(u)=X/g are checked. For three signed outputs,
every proper subsum is also checked. The forms are in general position
because every c_r is nonzero. These finite conditions do not give an
infinite coherent coefficient field or nondegeneracy over that field.

For each 12-term row the enumeration includes 2,047 positive two-group
partitions, 86,526 positive three-group partitions, 177,147 signed pairs
Y_1=tau_0+sum z_i tau_i, z_i in {-1,0,1}, and all 519,156
one-pair shears (Y_r-Y_s,2Y_s,Y_other) of the three-group partitions.
The signed-pair class rejects its single zero-output case. Each 16-term
row has all 32,767 positive two-group partitions checked. Full primitive
gcds, point heights, coefficient heights and residual clocks are retained
in the diagnostic output.

All recorded maxima of Phi-.01 log_2 max|p_r| are negative in these
finite searches. The logarithms rank constructions; this is not a rigorous
global optimization theorem. The tested classes exclude arbitrary rational
matrices, large signed weights, and general word-dependent rational
centers. Their first tests supply no useful small-target hypothesis, but
do not refute a cofinal construction outside these bounds.

## Finite recurrence is not uniform source control

[[theory/g1_tower/L3788_terminating_deep_pd_runs/_index|L3788 constructs
terminating integer words (1^theta 0)^k 1^theta 0^G]] for all theta>=2
and k>=1. Every anchor is globally pd, all first k exits are non-pd,
and all pd depths before the last anchor are at least
ceil((3theta-2)/5). The final power of two certifies the entire terminating
tail. Hence no bound depending only on a depth threshold can bound the
length of every finite deep pd segment. The source varies with theta,k;
no infinite deep integer source is produced.

For comparison, fix s and let NR(s) mean that no positive orbit has an
infinite consecutive pd-anchor run with all depths at least s and all
exits non-pd. Let GAP1(s) assert R_raw<=a_s k+B(M,d_0,s) on every
finite such run, with a_s<s/100 and no uniformity in the original source.
NR(s) implies this bound with a_s=0: a fixed (M,d_0) determines one
orbit and one finite maximal run. Conversely the margin

```text
R_raw>(5/2-61a/40)F+(a-1)k-C(M,d_0), F>=sk,
```

contradicts GAP1(s) on an infinite run. Thus these two precisely
source-dependent assertions are equivalent, and each implies L527.
No converse L527=>NR(s), equivalence for a stronger uniform loss claim,
or strictly weaker keystone is proved. NR(1) is false on the 1,2 cycle:
M=1,d_i=1,G_i=1,A_i=1 gives R_raw=1.98k.

The fixed-window bound from L1452 and L1453 is, with p=(a-1)/a,

```text
K<[(1+epsilon)log_2 m_start+epsilon a d_start+c(k,epsilon)]
   /[a(2/5-p-epsilon)], 0<epsilon<2/5-p.
```

When the window moves, d_start cannot be hidden in a constant depending
only on k. A bound for log m_start does not bound log out(m_start),
a coefficient after full common-content division, or every representation
using the bank as a point coordinate. This calculation does not require
all fixed-dimensional constructions to be bank-free. The held geometric
selected-anchor obstruction also does not exclude every sparse
Hadamard-ratio subsequence or supply every diffuse-mesh hypothesis.

## Sign and multiplier controls

Seed seven has d_0=3,M=1 and first reset 2^2*7=3^3+1. Its admissible
source stays allowed; the following depth one is outside the s>=2 use
of L3786. In y=x-1 coordinates the 3x-1 cycle 5,7,10 has 8=9-1.
The positive toll product, positive subset comparisons and positive
correction estimates do not carry across this sign change. The y=0
fixed point remains outside the positive-bank chart, rather than becoming
a contradiction. For multiplier five, y=3x+1 retains the filter
2^d m=1 modulo 3 and cycle reset 32=25+7. The closing coefficient
1-.61 log_2(q) is positive at q=3 and negative at q=5. The decisive
step is the ternary-positive estimate, not the shared gcd bookkeeping.
