---
name: research/g0_cycles/trace_integrality/ordinary_cofactor/return_limits
desc: "Exact failures of completing the integer return map or dropping its simultaneous real size bounds."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/ordinary_cofactor/return_limits

***

[[theory/g0_cycles/L2653_integer_cofactor_return/_index|The finite return procedure]] uses the holes in the partial
integer row domains and the simultaneous component bounds. Two
attempted shortcuts past its uniform gap fail precisely when one
of those inputs is discarded.

## Monotone completion creates false returns

Put f(0)=0 and f(r)=2^nu_2(r) for 1<=r<=7. The total map
Fbar_v(Z)=floor((3Z+f(Z mod 8))/2^v) is nondecreasing. At counts
(3,5), the schedule (1,2,2) has the return

    5 -> 8 -> 6 -> 5.

It uses (15+1)/2=8, 24/4=6 and (18+2)/4=5. The middle row has
replaced the ordinary forcing eight by zero. The initial value 5
lies in the genuine enclosing interval [5,18], so that interval
alone does not remove the false return. The other completed returns
at this cell start at 6,8,10,12 and also have invalid original rows.

This is a counterexample to nonreturn of the completed map, not to
ordinary Collatz. The exact partial-map repair keeps every excluded
residue and every exact division. Its bound propagation is complete
for a fixed box but has no proved period-uniform emptiness invariant.

## All finite 2-adic rows still admit a rational control

Divide every state of [[theory/g0_cycles/L2650_mechanical_minimum_law/_index|the (23,37), b=272927 least control]]
by b. It becomes a positive rational 3x+1 cycle with q=9, canonical
heights at most two and the mechanical successor order. Its lifts
Z have odd denominator b and satisfy the exact rational identities

    3Z_i+2^h_i=2^v_i*Z_(i+1).

Consequently the same lifts belong to Z_2, have the specified exact
2-adic heights, and give compatible row congruences at every finite
precision. They are not ordinary integer states. The evidence
checks the rational identity itself and illustrates its reductions
at precisions 3,4,8,16,32,64,128, retaining extra input bits for
division. The identity proves the all-precision statement.

At precision 16 and above in these tests, every least nonnegative
residue lies outside its respective real integer box. Thus the
counterexample does not prohibit sufficiently precise residues
together with the simultaneous size bounds. It refutes only a
residue-only supplier that has discarded that ordinary input.

## Remaining construction

Finite propagation terminates either with an empty interval or with
an actual return. Its proof does not force the first outcome for
unbounded period. The needed invariant must keep exact integer
values, the mechanical schedule and literal final equality, or
justify a uniform reduction of them. Rational consistency, norm
divisibility, forcing-uniform leastness and monomial transport cannot
be substituted. No such invariant or lower-rank construction is
claimed here.
