---
name: research/spine_potential/pointwise_slack/blocks
desc: |
  Shared projection maps pay boundary banks explicitly but leave the uniform arithmetic conversion open.
tags: []
sources: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T08:51:00Z
---

# research/spine_potential/pointwise_slack/blocks

The complete finite identities below are unchanged by restricting paths
to a lower clock profile. The
[[research/spine_potential/pointwise_slack/profiles|supplier scope analysis]]
separates the unprofiled AC statement from the active AC_phi alternative
and retains the linear carry when a single cycle is repeated.

[[research/spine_potential/pointwise_slack/_index|Path model and sketch]]

Use a=log2(3), B_j,E_j,N,X,Lambda and the positive leaves as defined
on the owner page. All logarithms are base two. Fix a block [s,t).
At horizon t write the old prefix g_s u with primitive u, and the
new leaves W. Put Q=sum u_i^2 and A=sum u_i. Then
g_s=3^(E_t-E_s)d_s and A=2^B_s m_s/d_s.

## First repair: one shared orthogonal denominator

The coefficient projector P=diag(uu^T/Q,I) makes every projected
row's old coordinates proportional to u. For projected integral
rows, every nonzero maximal minor uses at most one old column.
Multilinearity therefore shows its denominator divides Q, not a
power of Q indexed by the number of rows. Minors with two old
columns vanish. This is a valid sharing improvement over paying
each row independently. The exact finite check enumerates all maximal
minors at boundaries s=1,2,4 and new ranks r=2,3,4.

The projector's own rational height is Q, since gcd_i u_i=1 implies
gcd_(i,j)u_i u_j=1. Positivity gives A<=Q<=A^2, and the envelope gives
log Q<=2aB_s+2(log M+c). At geometric boundaries with B_t>=lambda B_s,
the sum of these costs is at most
2aN/(lambda-1)+2b(log M+c), where b is the number of blocks.

The old all-ones joining form projects to (A/Q)u, so it must also be
retained. The identity-pivot frame is [-W u^T/(g_s Q)|I]. The joint
height of its entries, A/Q and 1 is

```text
H_frame=max(g_s Q,g_s A,(max W)(max u))/G,
G=gcd(g_s Q,g_s A,all W).
```

Append the projection map's entries u_i u_j/Q to the same tuple.
Their numerator gcd is g_s; hence the full common gcd is d_t and

```text
H_orth=max(g_s Q,g_s A,(max W)(max u))/d_t
       >=3^(E_t-E_s).
```

Sharing the denominator is valid, but the ternary clock in the
complete construction does not disappear.

## Second repair: constant old coefficients

[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|L8842]]
proves that the oblique projector J=diag(1*u^T/A,I) fixes the
all-ones joining form and yields the frame [-W/S_s*1^T|I], where
S_s=g_s A. It retains all new toll leaves. Clearing each row separately
gives old coefficients -W_k/gcd(S_s,W_k) and new pivot
S_s/gcd(S_s,W_k); the first change is at boundary s and obeys the
exact divisibility by 2^K_s. Unlike a generic orthogonal lift, it
preserves the relevant constant-prefix structure.

With the map and coordinate 1 included, the exact joint height is

```text
H_all=3^(E_t-E_s)2^B_s(m_s/d_t)max(1,max W/S_s).
```

The factor 2^B_s and the divisor d_t are compulsory. The frame alone
would give 3^(E_t-E_s)m_s/gamma with gamma=gcd(m_s,C_s,...,C_(t-1)).
That cheaper formula omits the projection map. Conversely, charging
two separate heights needlessly pays the bank twice.

Define P_res(Pi)=sum_blocks(log H_all-a(E_t-E_s)). L8842 proves

```text
0<=P_res(Pi)<=sum_blocks[B_s+log(m_s/d_t)]+R_n,
R_n=log(X/(3^E_n M)).
```

For geometric cuts this is at most aN/(lambda-1)+b(log M+c)+R_n.
The coefficient is a, not a-1, because the map retains the historical
binary clock. The carry is o(n) on a hypothetical target path by
[[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_index|L8834]].
These are all-length height identities and bounds, not a bound for Lambda.

## Complete finite test

Start at n, choose the largest preceding s with lambda B_s<=B_t,
and repeat to zero. On the retained 256-edge path, N=10769,E=10715:

| lambda | cuts | sum log Q | orthogonal full price | constant-prefix full price | P_res |
| ---: | --- | ---: | ---: | ---: | ---: |
| 4 | 0,1,6,21,73,256 | 10688.9871 | 27671.8603 | 22327.3669 | 5344.4937 |
| 60 | 0,6,256 | 408.9203 | 17391.7935 | 17187.3334 | 204.4602 |
| 100 | 0,4,256 | 225.0647 | 17207.9379 | 17095.4056 | 112.5324 |
| 1000 | 0,256 | 0 | 16982.8732 | 16982.8732 | 0 |

The allowance .01log X+.02N is about 385.2087. All full prices
exceed it, by exact integer comparisons. At scale 60 the residual
consists of B_6=159 plus about 45.4602 bits for m_6. The large
remaining term aE=16982.8732 is present even for one block.

In general the complete price is at least aE. On a target path
m_n>=1 gives aE>=N-log M-R_n=N-log M-o(n). Therefore charging
the full height once per block fails asymptotically as a small-price
mechanism, even though its residual is now affordable. This is a
scoped failure of this price rule, not of every determinant argument.

## Remaining arithmetic conversion

[[theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion/_index|L8845]]
asks whether, at scale 60, a uniform arithmetic theorem can give

```text
Lambda<=.01log X+P_res(Pi)
  +A_h sum_i(1+log(K_i+1))+B_(M,c).                 (AC)
```

Its consumer is proved because .01a+a/59<.049. The inequality
itself is open. The single-block frame is only a rational normal
form of the original affine sum and still has one coordinate per
toll. Its point-dependent rows vanish at that point. Fixed-dimensional
estimates cannot be applied as if these were fixed height-one forms,
nor do they give the required constants uniformly in dimension.

On the 256-edge path the log-clock sum is about 1643.0442. Setting
B_(M,c)=0 only for a diagnostic, AC would require A_h>=1.3781 at
scale 60 and >=1.4340 at scale 100. The stronger bound with only
P_res+.02N and no additive constant fails exactly. No finite test
here refutes unknown A_h or B_(M,c).

## Third repair: positive packet compression pays the lost deficits

Grouping positive toll leaves to reduce the frame's dimension invokes
[[theory/g1_tower/pointwise_slack/L8840_packet_floor_tax/_index|L8840]].
For a packet I with tip u, its complete price is

```text
Delta(I)=log out(sum_(i in I)x_(i+1))-sum_(i in I)log C_i
   >=.049 sum_(i in I,i!=u)K_i+Holes(I).
```

Thus arbitrary positive packets, including packets with holes, cannot
freely preserve the original linear deficit when their tip clocks
sum to o(N). No general K_max=o(N) conclusion is assumed. Nor does
this bound eliminate source-containing joins with internal gcd credits.

More precisely, collapse each maximal toll-only subtree while keeping
its Delta. Apply a fixed-arity arithmetic estimate only on the source
chain. The complete conditional certificate is

```text
Lambda<=.01log X
  +1.01 sum_proper_source_nodes log out(A)
  -sum_source_nodes(r_v+.01)log out(g_v)
  +sum_packets Delta(P)+sum_source_nodes c(r_v,.01). (TC)
```

The tree identities on [[research/spine_potential/pointwise_slack/trees|the
tree page]] prove this by cancellation. No comparison of the constants
at different arities follows, so TC is not a classification of all
useful trees. A source subtotal with first omitted toll j and largest
included leaf s has v2(A)=B_j, v3(A)=E_n-E_s and
out(A)>=m_j 3^(E_s-E_j). Its actual bank and full gcd remain in TC.

No smooth excess is sufficient, not necessary, for Psi<=0. The
source-113 path has leaves 247131,81,180,32, total 128*1933,
smooth excess 128, and 2^Psi=128/565<1. This explicit control
prevents dismissing selective source joins through a false converse.

## Post-mortem, integrality and controls

The valid repair shares denominators and proves a small residual
boundary budget while retaining the map. Its missing input is the
arithmetic conversion AC, not another normalization. Packet compression
pays back the deficits it appears to remove. The original nonlocal
record construction remains unrefuted and must retain the internal
113-divisor test as well as the repeated-bank costs of long fixtures.

Ordinary integrality fixes primitive gcds, bank divisibility and
m_n>=1. One original source and one c pay all geometric boundaries.
Native minus gives primitive signed u=(9,-1), Q=82>A^2=64, so the
positive boundary bound fails. Native five gives u=(25,7), Q=674;
its algebra uses 5^(E_t-E_s), and its own floor must be derived.
None of the generalized finite paths is asserted to be one actual
Collatz orbit. The shared [[theory/g1_tower/pointwise_slack/evidence/_index|evidence]]
checks all complete heights and packet charges, including paid
polynomial entry/return controls with their actual floor failures.
