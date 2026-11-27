---
name: theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/_proof
desc: "Suffix factorization, exclusion of its constant term, and a graph requiring four maximizing coordinates."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T16:56:28Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/_proof

## Suffix factorization

Write x(p) for the state after reading the canonical binary digits below
the leading 1 of p. A suffix v of length k and binary value b, including
leading zero digits, appends to p to give p*2^k+b. Composition of affine
max-plus maps is affine max-plus. Thus for each suffix there are coefficients
h(v,j) and C(v) such that

    g(p*2^k+b) = max(C(v), max_j (x(p)_j+h(v,j))).                 (1)

All coefficients may be -infinity. Each displayed g is finite by hypothesis.
The constant C(v) is independent of p. No monotonicity or domain assumption
beyond the stated formulas is used here.

Call a positive-integer T-path mixed if its source vertices include both
an even integer and an odd integer greater than 1. Under either strictness
alternative in the statement, every mixed path gives a strict comparison
between its endpoints. No path below executes T at 1.

## Distinct maximizing coordinates

A cell is a pair (p,v), with value g(p*2^k+b). If a mixed path goes from
this number to q*2^k+b with q>=1, then (1) gives

    g(p*2^k+b) > g(q*2^k+b) >= C(v).

Consequently some nonconstant coordinate attains the cell's maximum.
Choose one such coordinate as the cell's color.

For cells (p,v) and (q,w), suppose two mixed paths pair their two numbers
with the crossed numbers p followed by w and q followed by v. Then

    g(pv)+g(qw) > g(pw)+g(qv).                                  (2)

If both diagonal cells had maximizing coordinate j, (1) would instead give

    g(pw)+g(qv)
      >= x(p)_j+h(w,j)+x(q)_j+h(v,j)
       = g(pv)+g(qw).

The four terms on the last line are finite because j attains both finite
diagonal values. Thus (2) forces different colors. Any graph of such cells
and certified edges is therefore d-colorable.

## A direct obstruction in dimension two

Use prefix rows 2,3,4 and suffix columns ft, the empty suffix, and t,
where f is binary zero and t binary one. The table of numbers is

| Prefix | ft | empty | t |
| --- | ---: | ---: | ---: |
| 2 | 9 | 2 | 5 |
| 3 | 13 | 3 | 7 |
| 4 | 17 | 4 | 9 |

Select the diagonal cells with values g(9),g(3),g(9).
Their constants are excluded using respectively the same-suffix numbers
5,1,5. The mixed paths needed for these exclusions and the three edges
are subpaths of

    9 -> 14 -> 7 -> 11 -> 17 -> 26 -> 13 -> 20 -> 10 -> 5,
    3 -> 5 -> 8 -> 4 -> 2 -> 1.

For the first pair use 9 to 13 and 3 to 2; for the second use
9 to 17 and 9 to 5; for the third use 9 to 7 and 3 to 4.
Each path is mixed. The three cells form a triangle and require three
nonconstant coordinates. This excludes d<=2 without a solver.

## The dimension-three certificate

The retained asset `evidence/assets/distinct_states.json` specifies 35 cells
and 78 edges. Each cell includes its constant-exclusion path; each edge
includes its two mixed comparison paths. The checker verifies their
positive integer domain, the literal T relation at every step, both
parities, the same-suffix condition, and the crossed endpoint pairing.
It does not infer any comparison from numerical magnitude or from a
stopping-time estimate.

The checker then searches all three-colorings. At each stage it selects
one uncolored vertex deterministically and tries each color not already
used by its neighbors. Already used color names remain available; unused
colors are interchangeable, so only the next unused color need be tried.
This symmetry reduction loses no coloring: rename a previously unused
color by its order of first appearance. The recursion assigns one vertex
at each level and exhausts all branches. It finds no three-coloring.
A separate four-color search returns a coloring, and every edge of that
coloring is checked. These are small finite checks over the retained graph,
not a solver verdict taken as a premise.

The graph therefore requires more than three colors, contradicting the
d-coloring supplied by (1)-(2) when d<=3. This proves the claim.

## Scope and arithmetic

The proof uses actual finite canonical numerals and finite positive-integer
paths. It assumes neither convergence of arbitrary orbits nor the absence
of nonterminal cycles. A rational fixed word or a 2-adic itinerary supplies
none of the retained same-string prefix/suffix identities by itself.

Only addition, maxima, and comparisons of finite real values enter the
factorization argument. In particular, no nonnegative-weight hypothesis,
uniform strict margin, rationality, spectral assumption, support condition,
well-foundedness, or universal A/B orientation is needed. A certificate for
the literal mixed-base system whose scalar output has form (1) would imply
the forbidden comparisons on canonical numerals and is therefore excluded
in these dimensions. Other orders or output functions require their own
reduction to (1).
