---
name: theory/g0_cycles/L2614_literal_unit_profile_dual/_proof
desc: A literal-unit cost and shared-vertex capacity dual exclude all eligible profiles at twelve stated dyadic scales.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2614_literal_unit_profile_dual/_proof

***

## Literal-unit inequality and exact finite graph

The graph, SCC and bounds are as in the statement. For a unit source,
multiply 2^e_i*Y_(i+1)=3Y_i+1 and cancel the same Y values to obtain

    E=sum_i log_2(3+1/Y_i).

Since 3^5<2^8, ln(1+x)<x, and ln2>2/3,

    E < (8/5)K + sum_i 1/(2H_i)                 (Y_i>=H_i).

The graph labels are at most the actual exponents, so the profile cycle
has negative w cost. The lower bound ln2>2/3 follows, for example,
from the first term and positive tail of the atanh series at 1/3.

All least graph labels lie in 1,...,t+1: for ell>=t the residues
2^ell modulo 3*2^t repeat with period two. For ell<t the usual
linear congruence enumerates every possible endpoint. Thus the graph
generator uses an exact cap, not a conjectural bound on cycle exponents.

## Capacity dual

If a vertex has no outgoing edge in the induced component, its charge is
zero; equivalently take the maximum of zero and the set of edge brackets.
For each edge, 1-beta*w+p_h-p_v<=rho_h. Sum around a simple cycle.
The potential terms cancel because each actual shared vertex occurs once
as input and once as output. Each rho is nonnegative and a simple cycle
uses each at most once, yielding

    |C|-beta*sum_C w <= sum_(h in C)rho_h <= U.

Thus U<Kmin excludes every negative-cost cycle of eligible size. The
same argument bounds the mass of any nonnegative circulation with
outgoing capacity at most one and nonpositive cost. Fractional or
disconnected circulations are a relaxation, never identified with a source.

## Complete finite exclusion

For each allowed maximum L, calculate S_L. Reject if Kmin>Kmax.
Otherwise sort the least available outgoing exponent at each vertex:
if no integer K between Kmin and Kmax has sum of the K cheapest labels
less than 2K, reject. This is necessary for a negative-cost cycle since
8/5+1/(2h)<2 for h>=7. Apply the same sorted-vertex relaxation to w;
if no such K has negative sum, reject. These filters retain any actual
negative-cost simple cycle, since it uses K distinct outgoing vertices.

Exactly 126 maxima remain over the twelve declared dyadic scales. The
fourteen rational certificates in the evidence cover them all. Their
component maxima, grouped by d, are:

    d4:17; d16:53; d128:497; d256:965,749;
    d512:2033,1205,965; d1024:5321,3953,965;
    d2048:9173,3077,917.

The verifier regenerates every threshold and every filter, checks each
certificate's component and beta>=0, recomputes every rho with rational
arithmetic, and proves U<1/4000. For every covered maximum its entire
S_L is contained in the certificate's component. Restricting a potential
and deleting edges can only decrease the required nonnegative charges;
the larger component's bound therefore excludes it. Every possible
profile has K>=2. No negative-carry filter is used: zero tails are included.

The coefficients were discovered numerically; the verifier uses only the
retained rational coefficients and performs no optimization. Its exact
full replay is part of this finite claim's warrant. It also compares all
4834 directed distinct vertex pairs at d=4,8,16 with direct label search.

## Actual-integer input and controls

The graph is a necessary relaxation of a source. Integer distinctness
supplies capacity one. Full floor comparison supplies Y>=H, and the
same actual value must occur in both incident equations. Ordinary
absorption can give H=Y; a rational source generally loses its floors.
The literal 3x-1 controls have wrong congruence; 5x+1 changes multiplier
and logarithm. With offset c>0 the estimate has c/(2H), not 1/(2H).
The trivial odd point 1 fails the stated vertex and length domains.
None of these finite exclusions is a uniform certificate construction.
