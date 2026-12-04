---
name: theory/models_computation/pair_trace/L7837_quarter_descent_reduced_cost/_proof
desc: "Complete argument and precise limits for L7837."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7837_quarter_descent_reduced_cost/_proof

***

## Exact cancellation

Use \(d_t=e_t-p_t\ge0\), with \(d_tU_t=0\), and
\(a_t=((2t-1)/(2t))^6\). The physical column gives

\[
p_r\le e_r\le a_sh_s(r)^2p_s,\qquad s=S(r)\le N.              \tag{1}
\]

A zero at an own record therefore propagates backwards on that same
record chain. For \(4\mid r\), the first later active point is
\(v=r/4\): \(r\equiv2\pmod3\) implies \(r/2\equiv1\)
and \(r/4\equiv2\pmod3\). The entry is even and \(r=4v\le64v\),
so it has a full unit debit.

Follow \(v=t_0<t_1<\cdots<t_m=s\). Let \(\delta_r(u)\)
be the debit retaining the earlier prefix from \(r\), and
\(\delta_{t_i}(u)\) the debit for the local prefix starting at
\(t_i\). Their values are zero outside the physical census, one
for a sibling entry, and \(1-a_u\) for an odd nonrecord entry.
The complete census implies \(\delta_r(u)\le\delta_{t_i}(u)\).
Iterating the local reverse equation along this actual chain gives

\[
e_r=\sum_{i<m}h_{t_i}(r)^2d_{t_i}+C_r.                         \tag{2}
\]

Here \(C_r\) consists exactly of the following terms. For every
active \(u\) strictly between \(t_i\) and \(t_{i+1}\), include
\(h_u(r)^2[\delta_{t_i}(u)-\delta_r(u)]p_u\).
For each intermediate chain record \(t_i\), \(0<i<m\), include
\(h_{t_i}(r)^2[1-a_{t_i}-\delta_r(t_i)]p_{t_i}\).
All are nonnegative: the intermediate chain records are entered through
odd steps, and deletion of an earlier prefix only relaxes the guard.
The terminal \(a_sp_s\) agrees in both expansions. At \(v\),
the even debit cancels \(p_v\), leaving \(d_v\). These cancellations
prove (2) with every squared affine clock retained.

If the entire segment remains at least \(r/64\), every relevant
prefix maximum is at most \(r\), and all the guard corrections vanish.
If \(d_{t_i}>0\), complementarity makes \(p_{t_i}=0\), whereas
\(e_{t_i}>0\). Equation (1) forces \(p_{t_{i+1}}>0\).
All subsequent record prices are then positive by (1), with zero
reduced costs. All preceding record prices and reduced costs are zero
by (1). Thus at most one reduced cost in (2) is positive.

## Actual counterexamples

The exact FULL \(N=512\) solution gives

\[
188\to94\to47\to71\to107\to161\to242,\qquad
380\to190\to95\to143\to215\to323\to485.
\]

At 47 and 95, both stock and price are zero, but the reduced costs are
positive. The respective starting stocks are positive, and (2) reads
\(p_{188}=d_{47}/16\), \(p_{380}=d_{95}/16\). Exact bounds are
\(0.805<188^2p_{188}<0.806\) and
\(0.896<380^2p_{380}<0.897\). Relative to the positive own-record
term, their retained fractions are

\[
\theta_{188}=a_{71}a_{107}a_{161}
 =\frac{4176088873797475881}{4565571811399696384},\qquad
\theta_{380}=a_{143}a_{215}a_{323}
 =\frac{6053445140625}{6327518887936}.
\]

This disproves the proposed arbitrary-future zero-price rule. It does
not disprove contraction using fuller histories or sums of actual
reduced costs. Canonical complementarity is essential to the assertion
that there is at most one positive reduced cost; an arbitrary fractional
selector need not have that property.

## Verification

Author-recorded, conditional on the declared L7829 construction. The
shared exact checker reconstructs the 170 prices and 544 source variables,
verifies all six interior quarter-descent identities, both displayed
witnesses and all seven failures of the arbitrary-future zero-price rule.
No finite test is used as a proof of (2) for every boundary.
