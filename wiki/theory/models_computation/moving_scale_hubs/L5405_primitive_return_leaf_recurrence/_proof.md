---
name: theory/models_computation/moving_scale_hubs/L5405_primitive_return_leaf_recurrence/_proof
title: "Odd cohorts have an exact selected-leaf source: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Odd cohorts have an exact selected-leaf source: argument

***

Halving does not change a first-exit label while both vertices lie
below the height. Each halving ray has one odd representative. Splitting
the odd starts below \(2A\) into those below \(A\) and those in
\([A,2A)\) proves \(R_{2A}=K_AR_A+\xi_A\), with no duplicated starts.

Every start in \([A,2A)\) exits \(2A\) or returns below \(A\) within
two steps. An even start halves; an odd start maps to at least \(3A/2\).
If that image has not exited, its next step either halves below \(A\)
or exceeds \(9A/4\). A returning odd start lands at
\(m=(3n+1)/4\), and these are exactly the points of \(Z_A\), each
with unique preimage \(n=(4m-1)/3\). At a direct exit there is at most
one preimage for each of the one-step and two-step alternatives, hence
\(d_A(a)\le2\). Routing the returns proves
\(\xi_A=d_A+K_A\eta_A\).

Each selected \(m\) is \(1\pmod3\) and at least \(3A/4\); it has no
odd predecessor, and \(2m\ge A\). Thus it is an internal leaf. If it
is odd, its next step exits \(A\); the entire odd component is a singleton.
In a non-singleton component every selected \(m\) is even. Pair its odd
ray representative with \(u=(m-1)/3\), an odd integer in \([A/4,A/3)\).
The two rays are distinct, and \(T(u)=m/2\), so they belong to the same
component. Different selected leaves give different \(u\). The highest
doubling of \(u\) below \(A\) is \(2u\in[A/2,2A/3)\), outside
\(Z_A\), so no paired \(u\) represents another selected leaf.

There is one further unselected odd member: the final internal
predecessor \(n=(2b-1)/3\) of the upper label. It exceeds \(A/3\).
It has no even predecessor inside the interval; for the component to be
non-singleton it must admit an odd predecessor, so \(n\equiv2\pmod3\).
It is neither selected nor one of the paired \(u\). Thus
\(R_A(b)\ge2\eta_A(b)+1\).

At \(A=2048,b=2294\), the exact odd members are
\(\{603,679,905,1019,1529\}\), and the selected leaves are
\(\{1810,2038\}\). Hence \(R=5,\eta=2\), attaining the half bound
and refuting the one-third bound. The evidence recomputes the complete
component, not only the displayed paths.

Old boundary returns are also leaves: for \(b\in[A,3A/2)\),
\(b\equiv2\pmod3\), a return is \(b/2\) or \((3b+1)/4\).
It lies in \([A/2,A)\) and is \(1\pmod3\). Distinct boundary labels
return to distinct leaves (the two cases lie on opposite sides of
\(3A/4\)). Following their old components, with cycle detection,
reconstructs \(K_A\). Different leaves can lie in the same component;
this observation gives no injectivity of the final transport.
