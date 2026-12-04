---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles
desc: Exact finite small-toll generalized-cycle extrema, bank-unbounded closure tests, multiplier and sign controls, and the unresolved uniform loss gap.
tags: []
sources: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:21:11Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/evidence/_index|evidence/]]: Replay exact witnesses, all declared finite search exclusions and maxima, arithmetic cross-checks, and common-power controls for small-toll generalized cycles.

***

The uniform generalized-cycle loss statement L3789 remains unresolved. Exact
finite searches find small-toll multiedge cycles with substantial positive
mean loss, but no unbounded family. Common integer powers give increasing
separation while decreasing loss, as
[[theory/g1_tower/L8380_power_lift_cycle_loss_decay/_index|L8380 proves]].
Neither empirical survival nor the power-lift obstruction supplies a strength
classification of L3789 relative to L527.

## Object and scope

For a multiplier q, sign s in {-1,1}, and coprimality modulus g, consider

```text
2^K_i m_(i+1)=q^D_i m_i+s C_i,  m_t=m_0,
D_i,K_i>=h,  m_i,C_i>0,  gcd(m_i,g)=gcd(C_i,g)=1,
mu=((99/100)sum K_i-sum log_2 C_i)/t.
```

The native domain is q=3, s=1, g=6. L3789 asks whether some fixed
h>=1 admits a finite upper bound for mu over all such cycles, with no
bound on period, banks, exponents, or tolls. This is the statement inspected;
the proofs of L3786-L3791 are not audited here. No actual-word condition is
imposed, so these examples are not claimed Collatz cycles.

The subtraction control uses q=3, s=-1, g=6. The multiplier-five control
uses q=5, s=1, g=10, the natural domain prime to 2q. A separate literal
replacement control keeps g=6 with q=5. These two multiplier-five domains
are different; neither is silently substituted for the other.

A length t means a closed walk with t declared edges. Repeated banks,
parallel edges, repeated short cycles, and self-loops are allowed, as in the
target. The assets also retain the best walk using at least two distinct
banks. That restriction does not require minimal period t.

## Exact finite coverage

All searches use integer arithmetic and toll ceiling C_i<=127. Every
cutoff h=1,2,3,4 is reported.

| Search | Periods | Exponent ceilings | Bank domain | Models |
| --- | --- | --- | --- | --- |
| Two-edge closure | 2 | 4,8,16,32,64,128,256 | All positive integer banks | All four |
| Three-edge closure | 3 | 16 | All positive integer banks | Native, subtraction, natural multiplier five |
| Finite graph | 2,3,4,5,6 | 4,8,16,32,64,128,256 | Banks at most 511 | All four |
| Expanded finite graph | 2,3,4,5,6 | 256 | Banks at most 2047 | All four |

An exponent ceiling E means both D_i<=E and K_i<=E separately. These
boxes impose no extra ratio restriction. The closure searches do not impose
a bank ceiling; the graph searches do. Exact inputs, every row's attained
maximum and nonconstant maximum, empty cases, and exclusion counters are
retained in the [evidence assets](evidence/assets/manifest.json).

## Native extremal witnesses

The largest native mean in the declared searches belongs to the following
five-edge cycle. Its tolls are all at most 25, and its minimum exponent is
three.

| m_i | m_(i+1) | D_i | K_i | C_i | Exact equality |
| --- | --- | --- | --- | --- | --- |
| 1 | 173 | 11 | 10 | 5 | 177152=177147+5 |
| 173 | 73 | 3 | 6 | 1 | 4672=4671+1 |
| 73 | 1871 | 8 | 8 | 23 | 478976=478953+23 |
| 1871 | 37 | 4 | 12 | 1 | 151552=151551+1 |
| 37 | 1 | 3 | 10 | 25 | 1024=999+25 |

Every bank and toll is positive and prime to six. Its totals are
sum D_i=29, sum K_i=46, product C_i=2875, and

```text
mu=((99/100)*46-log_2(2875))/5,
6.810130751 < mu < 6.810130752.
```

Thus this witness forces A>6.810130751 when h<=3. It is a finite lower
bound only. It does not improve the larger lower bound supplied by the
seven-edge witness in L3790; its content is the small tolls and the declared
finite extremal coverage.

For h=4, the largest native mean found is a six-edge cycle with banks
1,77,293,11,47,67,1, exponent pairs
(9,8),(5,6),(9,19),(7,9),(6,9),(5,14), and tolls
29,41,49,7,41,103. Its mean is strictly between 5.611391617 and
5.611391618. Its complete equations are checked from the retained asset.

For the expanded graph box, the following intervals enclose the exact
maximum at each period and cutoff. The interval endpoints are bounds, not
rounded claims of equality.

| h | t=2 | t=3 | t=4 | t=5 | t=6 |
| --- | --- | --- | --- | --- | --- |
| 1 | [4.219560, 4.219561] | [6.047095, 6.047096] | [5.978610, 5.978611] | [6.810130, 6.810131] | [6.454156, 6.454157] |
| 2 | [4.219560, 4.219561] | [6.047095, 6.047096] | [5.978610, 5.978611] | [6.810130, 6.810131] | [6.454156, 6.454157] |
| 3 | [4.219560, 4.219561] | [6.047095, 6.047096] | [5.590211, 5.590212] | [6.810130, 6.810131] | [6.454156, 6.454157] |
| 4 | [4.219560, 4.219561] | [4.475263, 4.475264] | [4.411337, 4.411338] | [5.473230, 5.473231] | [5.611391, 5.611392] |


The bank-unbounded three-edge search reveals a distinct limitation of a
finite graph. At E=16 and h=1 its maximum has banks
19,177493,65,19, pairs (14,9),(1,13),(2,5), and tolls 5,1,23:

```text
512*177493=3^14*19+5,
8192*65=3*177493+1,
32*19=9*65+23,
6.628169983 < ((99/100)*27-log_2(115))/3 < 6.628169984.
```

It exceeds the graph box's three-edge maximum, while remaining below the
five-edge witness above. The same unbounded-bank search at h=2 and h=3
has maximum in [6.047095121,6.047095122], and at h=4 in
[4.475263766,4.475263767]. The largest bank among all its admissible
ordered cycles is 7099721. This is a maximum for the declared finite
exponent/toll box, not an a priori bank cutoff used by the algorithm.

## Exponent trends and controls

For the native graph with banks at most 511, the maximum over periods 2..6
has the following dependence on E.

| Exponent ceiling E | h=1 | h=2 | h=3 | h=4 |
| --- | --- | --- | --- | --- |
| 4 | [2.640000, 2.640000] | [1.993385, 1.993386] | empty | empty |
| 8 | [4.417228, 4.417229] | [4.417228, 4.417229] | [4.219560, 4.219561] | [4.219560, 4.219561] |
| 16 | [6.047095, 6.047096] | [6.047095, 6.047096] | [6.047095, 6.047096] | [4.787880, 4.787881] |
| 32 | [6.245748, 6.245749] | [6.245748, 6.245749] | [6.245748, 6.245749] | [5.611391, 5.611392] |
| 64 | [6.245748, 6.245749] | [6.245748, 6.245749] | [6.245748, 6.245749] | [5.611391, 5.611392] |
| 128 | [6.245748, 6.245749] | [6.245748, 6.245749] | [6.245748, 6.245749] | [5.611391, 5.611392] |
| 256 | [6.245748, 6.245749] | [6.245748, 6.245749] | [6.245748, 6.245749] | [5.611391, 5.611392] |


There are no new native graph edges between E=32 and E=256 in this box.
The native bank-unbounded two-edge search has maximum
[4.219560281,4.219560282], attained by repeating 2^8=3^5+13,
for every h<=4 once E>=8. Its cycle set stops changing at E=16 through
E=256. These finite plateaus are not eventual bounds on exponents.

The controls below give the maximum over periods 2..6 with banks at most
2047, E=256, and tolls at most 127. Empty means no such cycle of any of
those five lengths, within that exact box.

| Model and coprimality modulus | h=1 | h=2 | h=3 | h=4 |
| --- | --- | --- | --- | --- |
| 3 plus, 6 | [6.810130, 6.810131] | [6.810130, 6.810131] | [6.810130, 6.810131] | [5.611391, 5.611392] |
| 3 minus, 6 | [6.800273, 6.800274] | [6.800273, 6.800274] | [6.800273, 6.800274] | [6.800273, 6.800274] |
| 5 plus, 10 | [5.665851, 5.665852] | [5.665851, 5.665852] | [5.665851, 5.665852] | empty |
| 5 plus, 6 | [4.610152, 4.610153] | [3.901767, 3.901768] | [3.775143, 3.775144] | empty |


The subtraction maximum is already attained in two edges:

```text
2^4*5=3^4*1-1,
2^15*1=3^8*5-37,
6.800273317 < ((99/100)*19-log_2(37))/2 < 6.800273318.
```

Both exponent minima are four. The natural multiplier-five maximum is
strictly between 5.665851494 and 5.665851495, attained in five edges;
all exact inputs are retained separately from the literal-prime-six
control. No conclusion about actual affine-map orbits follows from these
generalized cycles.

## Closure arithmetic and complete exclusions

For two edges set A_i=q^D_i, B_i=2^K_i and
Delta=s(B_0 B_1-A_0 A_1). A positive cycle necessarily has Delta>0.
Elimination gives

```text
m_0=(A_1 C_0+B_0 C_1)/Delta,
m_1=(A_0 C_1+B_1 C_0)/Delta.
```

Thus a toll ceiling T forces
Delta<=T(A_1+B_0) and Delta<=T(A_0+B_1). For fixed D_0,D_1,K_0,
write Q=A_0 A_1, x=B_0, H=T(A_1+x). The allowed powers y=2^K_1
lie in the following exact integer intervals before the second bound is
applied:

```text
s=+1: floor(Q/x)+1 <= y <= floor((Q+H)/x),
s=-1: max(1,ceil((Q-H)/x)) <= y <= floor((Q-1)/x).
```

Intersect with 1<=K_1<=E. Since Delta is odd, B_0 is invertible modulo
Delta; for each allowed C_0, enumerate every C_1<=T in
C_1=-A_1 C_0 B_0^(-1) modulo Delta, then enforce its coprimality.
The code tests both numerator divisions and both original equations, as well
as positivity and all coprimalities. Modulus one is handled explicitly.
No rational-only closure is counted.

For three edges the numerator for m_0 is

```text
F_0=A_1 A_2 C_0+B_0 A_2 C_1+B_0 B_1 C_2,
Delta=s(B_0 B_1 B_2-A_0 A_1 A_2).
```

The other numerators are its cyclic rotations. Require Delta>0 and each
maximum numerator at C_i=T to be at least Delta. For each allowed pair
C_0,C_1, solve the single congruence F_0=0 modulo Delta for every
allowed C_2<=T, using the inverse of B_0 B_1. Recover the banks and
check all three exact equations. The retained counters account for every
exponent tuple, every sign or positivity exclusion, and every enumerated
coefficient pair; the full evidence run repeats these enumerations.

For the graph search, enumerate every m<=M, D<=E, C<=T in the domain.
Put v=q^D m+s C. If v<=0 reject it. An odd next bank forces
K=v_2(v), so there is exactly one possible K; retain the edge exactly
when h<=K<=E and n=v/2^K is positive, at most M, and prime to g.
This accounts for every edge in the box. Strongly connected components
remove only edges that cannot occur in any closed walk. Dynamic programming
from each source finds the maximum weight closed walk at every length 2..6.
It retains only the best edge per ordered bank pair for weights, and separately
retains multiplicities for the exact count of rooted closed walks.

Path comparison is exact: comparing (99/100)K-log_2 P with
(99/100)J-log_2 R reduces to comparing 2^(99(K-J)) R^100 with
P^100, moving a negative binary exponent to the other side. Directed
integer-squaring logarithm enclosures avoid most large comparisons; overlapping
intervals use the exact comparison. Reported decimal intervals use a separate
rational-series enclosure for logarithms. The small cross-checks use direct
coefficient enumeration, direct bank-pair enumeration, and depth-first walk
enumeration instead of the optimized routes.

## Family test and surviving gap

Repeating a cycle leaves its mean unchanged. Multiplying every bank and toll
by the same positive admissible integer lowers its mean by the logarithm of
that integer. Common powers are the more substantial tempting lift: they
increase every exponent and preserve positive integer closure. L8380 shows
that their toll charge forces the mean to tend to minus infinity.

For the native h=4 six-edge witness above, powers 1,2,4,8,16,32,64 give
means in [5.611391617,5.611391618], [-0.419173887,-0.419173886],
[-11.480307794,-11.480307793], [-32.602587208,-32.602587207],
[-73.847192431,-73.847192430], [-155.336588369,-155.336588368],
and [-317.316120828,-317.316120827], respectively. The same construction
and toll inequality are tested on both natural control domains.
For q=5 with the literal modulus six, even powers make every toll divisible
by three; only odd powers are retained in that separate control. Thus the
natural-domain preservation in L8380 is not silently asserted for modulus six
at multiplier five.

The exact remaining question is whether nonhomogeneous positive integer
closures, with all phase gaps beyond each prescribed h, can make mu
unbounded, or whether some fixed h admits a uniform bound as banks, period,
exponents, and tolls all vary. None of the finite exclusions answers it.
The bank-unbounded three-edge first test supports continuing with the closure
congruence rather than inferring a global bound from a finite-bank plateau:
it already finds a larger-bank extremum missed by that plateau. No scalable
nonhomogeneous family is established here. A further search needs a mechanism
that varies its integer banks and exponents together while controlling the
product of tolls; the common-power operation cannot provide that mechanism.

**Standing.** Author computations and the linked elementary proof only.
No independent review, universal loss estimate, refutation of L3789, or
strength ruling is claimed.
