---
name: theory/g2_divergence/L13010_supported_contraction_preparation/_proof
title: "Proof of L13010"
desc: "Author-recorded proof of L13010, with finite coverage and remaining implications explicit."
tags: []
sources: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T13:50:00Z
---

# Proof of L13010

***

Write non6(z)=|z|/(2^v2(z)3^v3(z)). The initial original satisfies
q0=(X_60-X_56)/(P_60-P_56), where P_t=3^s_t/2^t. Set

    r=2^19/3^12, M=10460594176=1247*2^23,
    Q=10460353203=3^21, D=240973=73*3301,
    CS=non6(MQD)=300493331, 1247=29*43.

## The explicit schedules

Each row multiplies the current original by its ratio. Its deadline is the
next selected cut. The long schedule ends with deadline124.

| Cut | Ratio |
| --- | --- |
| 71 | 8388603/8388608 |
| 104 | 1487503360/1487503359 |
| 105 | r |
| 106 | 32805/32768 |
| 107 | (3^48-1)/3^48 |
| 108 | 1/1487503360 |
| 109 | 3^22/25 |
| 110 | 33480783/33554432 |
| 111 | 1/3^16 |
| 112 | 36315136 |
| 113..119 | r at each of the seven cuts |
| 120 | 2541865828329/2542620639232 |
| 121 | M/Q |
| 122 | D/M |
| 123 | M/D |

For the short schedule retain the first ten exchanges through112, use r at
113..117, then M/Q at123, D/M at124 and M/D at125, with deadline126.
The last recovery repeats the large original at the first of these three
cuts; freshness is not asserted. Every outgoing row pays its selected deadline;
intervening cuts need not pay.

## Exact replay

The retained `evidence/util/preparation_replay.py` consumes these explicit
ratios, the source and initial row, not a discovery search. It reconstructs
X_t,s_t,C_t from the actual shortcut map, checking2^t X_t=3^s_t n+C_t.
For each original q=E/A, B=E-An, it independently computes

    (a,b)=prim(2^t A,3^s_t B-A C_t), N=aX_t+b.

The value N/a agrees with P_t q. For two rows(a,N),(a',N'), put
G=gcd(a'N,aN'). The primitive triple is

    (a'N/G,-aN'/G,(aN'-a'N)/G),

and its complete price is G/(aa') times the product of all three non6
coordinates. This checks the price without importing a saved Jstar.
The program checks both leading squares against X_t^3, values in(0,2X_t],
a member at least X_t/2, 4Jstar<X_t, and Jstar^16<=X_t^15. It then checks
the outgoing original at the next selected cut, including the final deadline.

For q'/q=R/S reduced it checks non6(S)|non6(E) and that the nonnative
denominator divides the incoming one. The wider adaptive convention is

    q'=q+lambda(q/2-q), lambda=2(1-R/S).

The auxiliary q/2 pays its current body. It is an allowed auxiliary, not a
separately acquired edge. Repeated gcd division constructs explicit covers
for the output and both coefficient parts using the initial numerator and
actual differences |X_j-X_i| with i<j<=t; the initial denominator11 is also
allowed for coefficient denominators. All multiplicities remain charged by
the complete price. The regenerated outputs record the covers, local rows,
full prices and deadlines.

For each schedule the same checker reconstructs its direct qB-to-final
ratio, where qB is the104 output. The complete direct price exceeds X_t at
all44 cuts105..148. A composed comparison therefore cannot replace the
paid intermediate comparisons.

## The supported first-entry interface

The native continued-fraction enclosure of L13004, implemented in the
retained generator under L12992, encloses every eligible comparison in71..148.
Using the minimum X on that window and the maximum complete row height gives
45305 primitive triples. `supported_interface.py` regenerates them, strips
prime support by repeated gcd division against the product of initial cores
and all actual differences through148, and finds exactly61 supported triples.
Of these only(M,Q,D) above contains43 or3301. Both are absent initially.

The four positive comparison orientations of this triple are Q/M,M/Q,D/M,M/D.
Before either prime has been acquired, Q/M and D/M are forbidden by incoming
divisibility because their denominator core contains43; M/D is forbidden
because its denominator contains3301. Only M/Q is possible, and it acquires43.
This applies even with arbitrary intermediate blocks; it uses an enlarged
support set through148 and hence also covers causal support. The positive
schedules separately check support at each actual cut.

The source is one positive ordinary integer and first descends at149; it is
not a hypothetical divergent source. All calculations are author evidence.
The fixed alphabet cannot be a cofinal mechanism, and no H2 or global-leastness
forcing follows from these finite schedules.
