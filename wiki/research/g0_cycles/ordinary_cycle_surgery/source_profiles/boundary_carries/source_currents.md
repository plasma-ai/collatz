---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/source_currents
desc: "Exact source-interval currents detect known kernels but do not force surviving mass; normalization retains an explicit whole-source remainder."
tags: []
sources: []
created: 2026-10-28T20:45:23Z
updated: 2026-10-28T20:45:23Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/source_currents

The target is L526 through the strict-maximum consumer. These are
author-recorded arguments and exact finite tests. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns|maximum graphs]]
already reconstruct every integer target in their specified pattern,
without a clock or lap cutoff. The missing implication is that one actual
ordinary source forces a nonempty kernel in one of those graphs.

## The complete dual identity

Let F be any finite partial function on a vertex set S. Its matrix P
pushes a unit mass at v to F(v), or discards it when F(v) is undefined.
Let B be the set of vertices whose forward paths eventually reach a
cycle. Define h(v)=0 on B. Outside B, let h(v) be the number of inspected
vertices before the path exits; set h at the exit to zero. Then

    h(v)-h(F(v)) = 1 outside B, and 0 on B.

For every nonnegative mass vector w this gives the exact identity

    <h,(I-P)w> = sum_(v outside B) w(v).             (C1)

There is no sign estimate in (C1): expand the left side and apply the
preceding row identity. With N at least the number of vertices, all
surviving mass P^N w is on cycles. If L is a common multiple of their
periods, its cyclic average

    Pi(w) = (1/L) sum_(t=N)^(N+L-1) P^t w           (C2)

is a nonnegative circulation. Its total mass is exactly sum_(v in B)w(v).
Multiplication by L produces an integer circulation when w is integral.
In particular Pi(w) is nonzero exactly when the seed meets a cyclic basin.

Solving the conservation defect is insufficient by itself. The finite
identity

    w-(I-P) sum_(t=0)^(N-1) P^t w = P^N w           (C3)

leaves zero on every acyclic graph. There I-P is invertible, and the
unique correction simply consumes the entire seed. A proposed source
flow must prove the strict inequality

    <h,(I-P)w> < sum_v w(v),                        (C4)

or otherwise prove a nonzero surviving current. Conservation repair
alone has not established it. Equations (C1)-(C3) prove this exact
limitation for arbitrary finite functional graphs, not just examples.

## Source intervals as seeds

Use the complete boundary source

    q_j v_j+c(1-delta_j)=p_j v_next,
    q_j=3^(ell_j+1), p_j=2^(2ell_next+1+delta_j).

In the strict-maximum graph set

    L_j=floor(c/2^ell_j)+1,
    U_j=floor((M+c-1)/(2*3^ell_j)).

For odd M this is the same bound as the numerator M+c-2 in L2949.
The displayed form also applies to an even integer threshold: it is
exactly 2*3^ell_j*u-c<M. Define the source interval
I_j=[L_j,min(U_j,v_j)] and its indicator seed w. For an ordinary binary
source every I_j is nonempty, by L2949's source-boundary argument.

The declared first test uses every E9 no-retained or one-retained
pattern, E17 with no retained exit and with site 5 retained, and E10 with
no retained exit and with site 7 retained. Every vertex, edge, finite
escape rank and cyclic-basin edge is recomputed. Constant mass, the
indicator of I_j, and the nonnegative weight v_j+1-u on I_j each satisfy
(C1) exactly. For the indicator:

| source pattern | seed mass | surviving mass | dual pairing |
| --- | ---: | ---: | ---: |
| E9, no retained exit | 467 | 0 | 467 |
| E17, no retained exit | 18712476 | 0 | 18712476 |
| E17, retained site 5 | 19832844 | 10 | 19832834 |
| E10, no retained exit | 26532 | 0 | 26532 |
| E10, retained site 7 | 27071 | 4 | 27067 |

The larger seed detects all five E17 and both E10 decorated cycles,
which the individual source-coordinate seeds miss. This constructs
currents on these known changed-forcing targets. E17 without a retained
exit has every I_j nonempty and nevertheless loses its entire seed.
Thus even nonempty source subintervals do not force survival uniformly
in c. Every E9 one-retained graph also loses its whole seed. None is an
ordinary counterexample.

## Keeping the unit-source remainder

Normalize a native source by writing v_j=c*a_j+r_j, with
0<=r_j<c. Its exact integer row defect is

    eta_j=q_j*a_j+1-delta_j-p_j*a_next,
    c*eta_j=p_j*r_next-q_j*r_j.                    (C5)

For c=1 every r_j and eta_j is zero. At changed forcing, replacing v/c
by its floor drops this vector and does not produce an ordinary source.
For example E17 at retained site 5 has

    a=(5,81,122,11,4,16,18,21),
    eta=(-26,0,15,41,-19,1,-5,30).

Its unit-forcing comparison graph, with integer threshold ceil(M/c),
has 609 vertices and is acyclic even though all its source intervals
are nonempty. All eleven normalized comparison graphs are computed
completely; they supply no unit-source cycle because their nonzero
defects are retained. This comparison uses y<M/c exactly: for integer y
it is y<ceil(M/c), with the general bound above.

The attempted repair was to derive (C4) by telescoping the complete source
rows against escape ranks. The rows give (C5), but no identity connects
their vanishing defects to a strict saving in (C1). The escape-rank
identity instead accounts for all the mass lost in the acyclic controls.
No source-conditioned strict inequality has been proved.

## Remaining link

The unrestricted smaller-maximum ordinary supplier is equivalent to
L526 by leastness and vacuity. The restriction to these binary graph
patterns has no established strict-strength classification. A real
repair must connect all exact unit-source rows to nonzero surviving
mass; positive seeds and a solution of the conservation equations do
not suffice. The
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_mixtures|literal-mixture alternative]]
uses a different primitive-rank consumer and does not inherit a maximum
decrease from a mixture's coordinate averages.

The evidence is in `evidence/main.py`, with complete inputs and expected
graph data in `evidence/assets/`. No recognized external open problem is
known to be equivalent to this remaining source implication beyond the
cycle-exclusion target. No independent review or stronger tier is claimed.
