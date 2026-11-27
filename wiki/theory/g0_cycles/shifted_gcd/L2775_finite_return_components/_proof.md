---
name: theory/g0_cycles/shifted_gcd/L2775_finite_return_components/_proof
title: "Proof of the finite component exclusion"
desc: "Complete local rows, exact potentials and finite ordinary acyclicity."
tags: []
sources: []
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# Proof of the finite component exclusion

***

## Conventions and exact subject

In cell (3,5), the ordinary shifted coordinate U and physical numerator n
satisfy n=14U-5. A permitted row has exponent e=1+3k, k>=0, and

    2^(1+3k) F(U)=3U+5(8^k-1)/7.

A canonical state S(l,a) represents (u,8^l*u-a). Both coordinates must be
positive ordinary integers. Normalize (l,a) to (l-2,(a-15)/64) whenever
l>=2 and a=15 modulo 64; at level zero exchange the roles if needed to
make a<=0. This uses the sibling identity of L2755. An edge records both
exact physical exponents, the resulting canonical state, the low affine
map u'=lambda*u+mu, and its complete input residue class.

The exact subject is the two row lists in
`wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/assets/component_certificate.json`.
They have respectively 834 and five states and 877 and five internal edges.
External exits are retained in the lists but are outside the periodic
exclusion. The first graph contains S(5,11176).

## Complete rows and potentials

The certificate supplies 830 signed-shadow trajectories. The replay checks
each ordinary numerator, its exact valuation, and its first forbidden row.
L2769 bounds the possible exponent differences from these rejections. For
each possible exponent pair the replay derives the two affine coordinates,
normalizes them, and solves the common-input congruence exactly. Equality
with the retained row list proves local completeness, including its exits.
This step uses no cutoff inference or unretained search graph.

Each internal edge i->j has rational lambda>0 and mu. The retained positive
integer V_i and integer B_i satisfy

    V_j >= lambda*V_i+1,
    B_j >= lambda*B_i+mu.

Along any nonempty internal closed walk, the first inequality composes to
V_i>=Lambda*V_i+c with c>0. Thus Lambda<1. The second composes to
B_i>=Lambda*B_i+b. If an actual periodic itinerary has coordinate
u=Lambda*u+b, subtraction gives B_i>=u. The same reasoning at every
rotation bounds every phase by its own B_i. This proves a bound for a
periodic itinerary; it asserts no upper bound for arbitrary finite paths.

## Finite ordinary contradiction

The replay enumerates exactly

    max(1,ceil((a+1)/8^l)) <= u <= B_(l,a)

at each retained state. It keeps an internal edge only when u belongs to
the edge's complete dyadic cylinder and its successor is an enumerated
ordinary vertex. There are 12320 and twelve such vertices. Repeatedly
removing vertices of indegree zero removes the whole graph in both cases.
An ordinary periodic itinerary would give a cycle in this finite graph,
which is impossible. The largest bounds are 1065 and five respectively.

At S(5,11176), B=1. Its sole local row has exponents (1,1), low map 3u/2,
and even ordinary input. Thus this root cannot occur in an internal
periodic itinerary for the particularly short reason 2<=u<=1.

## A rational complete return and the remaining gap

The separate `evidence/assets/root_loop.json` specifies a 118-edge return
through that root, with slope 3^118/2^280, a complete 280-bit input
cylinder and rational fixed low coordinate strictly between zero and one.
The incoming row is S(4,624)->S(5,11176), with exponents (4,1),
u'=(3u+5)/16 and u=9 modulo sixteen. The replay composes every row and
every cylinder. The formal return exists; ordinary closure on it does not.

An excursion may leave the 834-state graph and later re-enter. No bound on
such an excursion is proved here. In particular the theorem does not
exclude the root globally and gives no conclusion about the other two
selected roots or the other sixteen fifth-level roots.

## Verification and controls

`evidence/util/complete_component_checks.py`, called by the shared
`evidence/main.py`, uses only integers and exact fractions. It reconstructs
local edges and shadows from the mathematical data and checks both
potentials and the finite acyclicity. It does not import a discovery graph
or optimizer. These are separate author calculations, not independent
examination. The argument's ordinary positivity, dyadic cylinders and
positive-offset maps are essential; rational and changed-sign controls
are not excluded.
