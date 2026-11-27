---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests
desc: Finite arithmetic-state repair tests with exact constraints and explicit solver limitations.
tags: []
sources: []
created: 2026-10-26T16:32:00Z
updated: 2026-10-26T16:34:53Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests/evidence/_index|evidence/]]: Reproduce bounded arithmetic-state solver reports and exact finite offset graphs.

***

These are first tests of extensions outside the precise previous-depth
class in [[theory/spine_potential/L1546_previous_depth_clock_classification/_index|L1546]].
Their role is to decide whether the tested finite repairs give a map worth
developing. Solver reports below are author-recorded diagnostics without
retained UNSAT certificates. They are not premises excluding larger-state
maps or hypothetical divergent integers.

## Exact classes tested

Use v'=(3^d v+c_d)/2^(d+1), c_d=2^(d-2)-3^(d-2). A common slope
p/q and state offset B_s/q give y=(p v+B_s)/q. Every input edge is
required to have an output with identical length d+1 and odd count d.
Its permitted deposits form the complete set

```text
C_(d,k)=3^d+2^k*3^(d-k)-2^(d+1), 0<=k<=d.
```

For an edge s -> s', the exact solver constraint is

```text
p*c_d+2^(d+1)*B_s'-3^d*B_s = q*C_(d,k)
```

for at least one k. In every class -10q<=B_s<=-5q. The tested
classes, including all their additional guards, are as follows.

| State and input depths | Slope and guards | Report |
| --- | --- | --- |
| Last h depths, h=2,3, depths {2,3,4} | q=3^(2h), 0<p<36q; exclude p with no prime factors except 2,3; integer values on the full residue modulo q determined by those h transitions | UNSAT for each h |
| Previous depth and v modulo 19, depths {2,5}, zero residue | 0<p<608; integer output and original odd-prefix guard | SAT, exact witness checked |
| Same, all 18 nonzero residues | Same | UNSAT |
| Previous depth and every v residue modulo 17, depths {2,3,4} or {2,5} | 0<p<544; same two guards | UNSAT for each alphabet |
| Previous depth only, q=1, depths {2,3} or {2,4} | 0<p<32; same guards | SAT for each positive control |
| Previous depth and v modulo 27, slope denominator q=3, depths {2,3,4} | 0<p<96; all 39 states satisfying 8v=1 modulo 3^(r-2), integer output and original odd-prefix guard | UNSAT on all 117 edges |

For odd q coprime to three, state (r,s) has residue s modulo q and
the two guards are p*s+B_(r,s)=0 modulo q and
p+8B_(r,s)+8q=0 modulo 3^(r-2). For the q=3 test, the latter becomes
p*s+B_(r,s)+q=0 modulo q*3^(r-2), on the stated modulo-27 states.
These guards pay the r-2 legal odd predecessors at the original source.
They are not a theorem that every possible integer operation uses this
state or one of these denominators.

For history state (d_1,...,d_h), start C=0,D=1 and replace
(C,D) by (3^d*C+c_d*D,2^(d+1)*D) for each depth. The tested residue
is C/D modulo q. Its output guard is p*(C/D)+B_s=0 modulo q.
This specifies the full finite experiment, including the excluded unit
slopes; it does not silently claim a complete unrestricted history theorem.

## Exact finite graph controls

There is a useful denominator distinction before the full state solver.
For rational offsets b/q in [-10,-5], iterate the rational 3x+1 shortcut
with odd q and require every three-step word to have exactly two odd
symbols. For q=19 the complete graph has 96 vertices and 33 edges;
its only infinite survivors are -10,-7,-5. For q=17 the graph has 86
vertices and 29 edges. Besides those fixed points it has the cycles

```text
(-146/17,-143/17), (-130/17,-125/17), (-103/17,-101/17).
```

Thus the particular denominator-19 offset obstruction cannot be asserted
for all odd denominators. The full denominator-17 state tests above still
return no map in their specified classes. The finite graph computation
uses exact integer numerators and exhausts every vertex; it requires no
solver.

A separate complete 108-case test of a common slope 0<a<36, previous
depth in {2,3,4}, matching counts and full second-anchor integrality gives
only a=32 with offsets (-5,-5,-5), and a=256/9 with offsets
(-5,-47/9,-50/9). These are ordinary predecessor shifts, not paid source
descent. L1546 is the stronger arbitrary-clock classification at the
specified first and second anchors.

## Reproduction and scope

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests/evidence/main.py
```

The program uses the installed z3-solver, the Python standard library and
the repository Checker harness. It runs one solver at a time, with a
30-second limit per solver call; normal runtime is seconds. All twelve
check groups must pass. SAT outputs are substituted independently into
every rational edge and integer guard. UNKNOWN fails reproduction rather
than becoming an absence claim. The UNSAT outputs remain uncertified
solver reports. Exact inputs are in the program; the ignored JSON output
is never read as a premise.

These finite failures leave larger arithmetic state, future-context
information, changed output clocks outside L1546's state class and
source-dependent domains open. They do not select a descent operation
for every actual minimum-completion source. The distinction between
formal state graphs and one ordinary positive integer remains essential.
