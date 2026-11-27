---
name: theory/g0_cycles/shifted_gcd/L2772_two_higher_crossing_exclusions/_proof
title: "Two higher crossing classes have no infinite ordinary pair"
desc: "Author-recorded proof of L2772."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# Two higher crossing classes have no infinite ordinary pair

***

The input `additional_crossing_covers.json` contains two complete disjoint
dyadic covers. The replay validates every physical row and exact valuation,
and verifies total cylinder mass one with no overlaps or unresolved leaves.

At S(6,92583) the cover has four leaves: three forced rejections and one
allowed transition. On the latter u is even, the paired exponent words are
(1) and (4), the raw signature becomes S(5,17359), and high-sibling
stripping gives S(1,4). The transported low coordinate is 3u/2.

At S(6,89738) the cover has seventeen leaves: sixteen forced rejections
and one transition with words (1,4,1,1) and (1,10,1,10). Its canonical
target is S(1,7). The additional complete covers in
`small_boundary_graph.json` give S(1,7) -> S(0,-1) -> S(1,4), with
every other leaf rejecting. The replay checks these two implications and
their complete domains explicitly.

If both positive ordinary paths were infinite, they would reach S(1,4).
Its only possible continuing return is (243u+1045)/2048, whose fixed point
11/19 is below every positive ordinary input. Repeated returns cannot
remain positive integral. This is precisely the strong interface supplied
by L2748, not merely a prohibition of two phases of one cycle.

The high-sibling identity preserves each successor and ordinary positivity,
so every finite height of lift inherits the same strong exclusion. The
result does not exclude the other new targets S(6,89658) or S(7,745018),
nor either of the original three fifth-level roots.
