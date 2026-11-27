---
name: research/models_computation/finite_binary_carry_surgery/source_row_reassembly
title: "Complete factor tests and integer row reassembly"
desc: "A sharp factor-length bound, homogeneous source means and their exact saturation limits separate valid constructions from the missing closure supplier."
tags: []
sources: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:00:49Z
---

# Complete factor tests and integer row reassembly

***
Let C be a positive integer T_s cycle of maximum M, for positive odd s.
An output must be a positive integer cycle of the same map with maximum
strictly below M. For the unit target, positive excess E=2k-p excludes
the terminal cycle. All results here are author-recorded; no universal
output existence is asserted.

## Every possible factor closure is a finite class

Suppose a source arc of length L starts at n and closes as a different
integer cycle starting at x, with output maximum below M. They share
the first L prescribed parities. Subtracting the affine formulas gives

    2^L*(n_L-x)=3^k*(n-x).

Thus 2^L divides n-x. The difference is nonzero, since a shared literal
integer label identifies the full forward cycle. Also |n-x|<=M-1, so

    L <= H=floor(log_2(M-1)).

This is the matched-run argument behind
[[theory/models_computation/L5213_closed_seam_run_bounds/_index|L5213]],
applied to an entire closed output word. It covers factors of arbitrarily
many source windings. Enumerating every source start and every L<=H is
therefore complete for factor extraction, with no heuristic period cutoff.

The exact tests first require D>0, E>0 and all rational phases below M,
then check integrality and literal closure:

| s, source minimum | M | H | real cap-valid factors | integral outputs (minimum,maximum,period) |
| --- | ---: | ---: | ---: | --- |
| 5,19 | 76 | 6 | 0 | none |
| 5,23 | 58 | 5 | 0 | none |
| 13,131 | 2786 | 11 | 29 | (319,842,8), (259,1364,8) |
| 55,209 | 836 | 9 | 5 | none |
| 119,125 | 2392 | 11 | 49 | none |
| 283,821 | 35078 | 15 | 209 | none |
| 71,3985 | 52174 | 15 | 98 | none |
| 149,667 | 11596 | 13 | 121 | none |
| 991,6481 | 53756 | 15 | 188 | none |
| 13085,82463 | 201898 | 17 | 74 | (60191,151786,5), (49723,198892,5) |

The minimum remaining denominator is 47 for the offset-55 real candidates
and 5 for those at 119,283,71,149,991. The complete failures at 5 through
19 and 119 through 125 occur despite smaller heavy cycles. They motivate
a construction that can change parity at each new row.

## Homogeneous-parity means preserve the literal injection

Choose source labels x,z of the same parity and a rational coefficient
theta. Require y=theta*x+(1-theta)*z to be an integer of that same
parity. Direct substitution gives

    T_s(y)=theta*T_s(x)+(1-theta)*T_s(z).

The coefficients sum to one, so the injection remains exactly s; at s=1
it remains +1. The next y may be re-expressed using a different source
pair. A finite graph whose vertices are such integer values in (0,M),
with literal T_s edges, emits a valid output whenever it contains a
directed cycle. Only complete closed positive-integer output rows are
accepted. Their binary expansions terminate and their actual carry rows
have the zero high boundary supplied by
[[theory/models_computation/L5200_finite_carry_cylinder/_index|the finite-diagram equivalence]].
No bounded copying rule for the original tiles is asserted.

Positive convex means automatically satisfy the full height bound. At
offset 5 the source (19,31,49,76,38) gives (23,37,58,29,46), with
maximum 58<76, through these exact certificates (y,x,z,a,d):

    (23,19,31,2,3), (37,31,49,2,3), (58,38,76,9,19),
    (29,19,49,2,3), (46,38,76,15,19).

Each means y=(a*x+(d-a)*z)/d. All literal transitions are checked.
This construction succeeds where the complete factor class fails.

For each parity b let l_b,u_b be its extreme source labels. Positive
convex saturation is exactly the integers of parity b strictly between
them: represent each with theta=(u_b-y)/(u_b-l_b). Thus all positive
convex means have a finite exact test without a denominator cutoff.
At offset 119 this graph has the heavy cycle through 161, period 31 and
maximum 1960; the smallest denominator bound admitting it is 273. At
offset 13 it contains seven smaller period-8 heavy cycles. At offset
283 through 821 it has no cycle at all. The smaller heavy cycle through
53 has labels below the source minimum, outside the convex class.

## Signed repair and adaptive denominators

Allow -2<=theta<=3 and explicitly check 0<y<M, actual parity and integer
division. The complete denominator-31 class has no heavy output at 119 or
283. To find the first successful bound, enumerate every smaller literal
cycle, then every matching-parity source pair for each of its labels y.
The coefficient is forced by theta=(z-y)/(z-x). Minimize its reduced
denominator per row, maximize over a cycle, and minimize over eligible
heavy cycles. This is an exact computation of a finite class, not an
existence theorem for smaller cycles.

The resulting first bounds are 91 at offset 119 and 81 at offset 283.
Their outputs have (minimum,maximum,period,odd count,excess)
(161,1960,31,18,5) and (53,18590,89,51,13). Bottleneck certificates include

    1960=(24*754+67*2392)/91,
    424=(91*3284-10*26450)/81.

The second output also has 53=3*5681-2*8495. The checker reconstructs
the optimal certificate for every row. These outputs change type and
winding: five copies of the 119 source and three copies of its output
have equal excess, as do thirteen copies of the 283 source and seventeen
copies of its output. This bookkeeping represents supplied outputs; it
does not generate their existence independently.

Unrestricted signed saturation has a precise limitation. A positive heavy
cycle at positive offset has at least two distinct labels of each parity.
If it had only one even phase, 2^(k+1)>3^k would force k<=1, contrary
to positive excess; it then also has at least three odd phases. Two
distinct source labels of a given parity express every integer of that
parity as a rational affine mean. If coefficients 0 and 1 are excluded,
every smaller-cycle label is still represented, since such a cycle cannot
share a source label. Consequently unrestricted signed saturation has
exactly the cycles of the entire literal graph below M. Representation
completeness supplies no new closed walk.

## Uniform weighted source flow cannot force closure

A proposed invariant coupling with uniform total weighted source usage
would impose

    y=sum_i alpha_(y,i)*n_i,   sum_i alpha_(y,i)=1,
    sum_y pi_y*alpha_(y,i)=1/p.

Its stationary output mean must then equal the source mean:
sum_y pi_y*y=(1/p)sum_i n_i. Fixed-coefficient pairings with uniform
marginals are a special case. Uniform unweighted marginals alone, with
correlated variable weights, would not imply this identity.

At offset 5 the source through 19 has mean 213/5. The complete smaller
cycle list is (1,4,2), (5,10), (23,37,58,29,46), whose means are
7/3,15/2,193/5. Every stationary probability on a finite deterministic
graph is a convex combination of uniform cycle measures: transient
vertices carry no stationary mass. All smaller stationary means are
therefore at most 193/5<213/5. The proposed coupling cannot exist here,
although the row-reassembly descent does. Nonuniform weighted source
usage escapes this obstruction, but no corresponding forced stationary
measure has been constructed.

## Controls and remaining supplier

The affine identity also holds for 3x-1 and 5x+1. In the same signed
denominator-31 class, the 3x-1 source through 5 emits its terminal fixed
point 1, which has positive excess. The source through 17 emits 1 and
the cycle through 5. For 5x+1, the source through 13 emits the terminal
cycle and the cycle through 17, both of excess -1; the source through 17
emits only the terminal cycle. The plus-three nonterminal/positive-excess
criterion therefore cannot be transported to these controls.

The [[research/models_computation/finite_binary_carry_surgery/offset_calibration|complete least-offset controls]]
exclude generic closure claims. The open unit link is to choose compatible
nonuniform row representations, or simultaneous word edits, so that the
entire integer congruence and every phase cap close with positive excess.
The literal unit source must supply that choice; neither convexity,
saturation nor a stationary-mean identity forces it.

From the repository root, [the common evidence entry](evidence/main.py)
rebuilds every factor class, the stated convex and signed classes, the
adaptive thresholds, all row certificates, native controls and the
complete stationary-mean counterexample. The largest manufactured defect
source is omitted only from convex saturation, not from factor extraction.
