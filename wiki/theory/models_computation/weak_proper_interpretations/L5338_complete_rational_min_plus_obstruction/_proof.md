---
name: theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction/_proof
desc: "Author proof with exact hypotheses, integral comparisons, and stated limits."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction/_proof

***

## Finite control without changing inequality direction

There is an exact finite-control reduction for complete rational
min-plus digit matrices. Clear denominators of all rational finite weights.
For a row state z with at least one finite entry, set

    z'_j=min_i(z_i+A_ij),  c=min_j z'_j,  delta'_j=z'_j-c.

Every entry of z' is finite. If

    D=max_(digit,i,j,k) |A_(digit,i,j)-A_(digit,i,k)|,

then 0<=delta'_j<=D for every j: compare the two column minima using the
same candidate row i. The normalized coordinates are integers, so only
finitely many normalized states occur after the first digit. The initial
state, possibly with infinite coordinates, adds at most one state.

Record c as the additive transition weight, and record
min_j(delta_j+beta_j) as the terminal weight. The accumulated transition
weights plus that terminal weight recover the original scalar exactly,
including an initial normalization constant. This is a deterministic finite
weighted automaton. Its unique path has the same value whether evaluated
in min-plus or max-plus. Arbitrary missing terminal entries are allowed,
provided the original series is finite on every word. [[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_index|The max-plus exclusion]]
therefore rules out a proper weak complete rational min-plus system as well.
This is an exact reduction, not a rational approximation of inequalities.


## A finite-window counterexample

Use a length clock. For L>=1 take
states 0,...,L, both digit matrices with weight 1 on i->min(i+1,L) and
weight L+1 on every other edge, start at state 0, and set beta_i=-i. The
exact value on every word is

    W(n)=max(0,|b(n)|-L).

The clock path supplies the upper bound. Any other path has a costly edge,
so when N<=L it has nonnegative readout; when N>L, all paths have cost at
least N and terminal weight at least -L. This proves the formula. For L=8,
the nine-state complete system passes sources 2 through 17 and the endpoints 27->445 and 41->167 but fails
511->767, with values 0 and 1. This is a finite first test and an explicit
readout-delay counterexample, not a global certificate or a class decision from any small-dimensional search.


## Boundary

For real algebraic weights the normalized coordinates need not form a
discrete set, even with a uniform compact bound; L5339 gives a concrete
proper example with infinitely many such states that fails weakness.
For sparse matrices even the compact coordinate bound can fail. Neither
class is excluded by this finite-control reduction. A rational stationary
circulation argument requiring nonpositive displacement has no automatic
premise here: properness would force every accessible normalized-control
cycle to have strictly positive accumulated displacement.
