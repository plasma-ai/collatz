---
name: research/models_computation/weak_proper_interpretations/failed_sparse_models
desc: "Five exact sparse counter fits pass finite comparisons and fail actual odd edges; large initialization does not give a certificate."
tags: []
sources: []
created: 2026-10-27T11:57:14Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/failed_sparse_models

***

## A minimum genuinely active on all its arguments

The following rational maps use coordinates (A,B,C) and initial value
(308217/8,47/8,6989/4):

    G_0=(max(0,A-1), max(0,B-1),
         max(0,A-294257/8,B+6907/4,C-1)),
    G_1=(max(0,min(A+1/2,B+154081/4,C+36780)), B+3/2,
         max(0,A-36782,B+13793/8,C-9/4)).

Every min argument is uniquely active on reachable states: B at numeral
3, C at 7, and A at 509, with the floor inactive. Thus this fit is not a
max-plus map disguised by singleton or inactive min supports.

It passes its 49 necessary comparisons and every edge of the actual
segments 3->5, 27->445 and 41->167, containing 1, 23 and 25 edges.
It nevertheless has W(171)-W(257)=-9/8. The edges 339->509, 595->893,
659->989 and 675->1013 each have slack -3/2.

[[theory/models_computation/weak_proper_interpretations/L5986_self_row_counter_rate_filter/_index|L5986]] explains an infinite family of failures for this fit.
Its singleton zero self drift is z=-1 and its odd self weight is a=1/2.
At r=77055 the edge (4^(r+1)-1)/3 -> 2^(2r+1) has source counter 1/2,
target counter zero, and weakness slack -1/2. The symbolic integer and
exact bit replay are retained; a long initial plateau only delays failure.

## Four fits to a fixed three-level chain

The supports are S_0=({A},{B},{C}) and
S_1=({A,B},{B,C},{A,C}), with the first odd row min and all others max.
Each row has an outer zero floor. Exact rational weights, initial states,
all tested comparisons and five actual failing tuples per model are in
[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/_index|the evidence assets]].

| Fitted comparisons | First retained failing edge | Exact slack |
|---:|---|---:|
| 67 | 681->1022 | -23/4 |
| 72 | 1365->2048 | -41/48 |
| 77 | 2729->4094 | -81/16 |
| 82 | 5119->7679 | -27/2 |

All four pass every edge of the three control segments. The
[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/feedback|fixed-chain rate argument]] excludes their
support family for all finite real weights, independent of these fitted
values. The fits and failures are construction evidence, not premises of
that rate proof.

## The repaired necessary problem

The retained 87-comparison formula contains all these actual failing edges
and the full control segments. It permits the 385 support profiles that
the reductions of L5984 and L5985 leave, arbitrary finite real weights,
and arbitrary nonnegative initial states. It includes the necessary
leading-state decrease, the one-digit region at threshold 7/12, and the
self-sum bound 4/9 only on its stated singleton-zero/self-min supports. No
coefficient box is imposed.

The optional producer reconstructs that formula. The retained observation
is UNKNOWN at a 30-second limit; no SAT candidate or infeasibility
certificate was obtained for it. Even a SAT result would only be a finite
fit and would still need the four invariant sets of the
[[research/models_computation/weak_proper_interpretations/counter_construction|universal construction]],
and none exists: [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281]] excludes every floored counter of this format.

## Controls and interpretation

The weak consumer permits the bounded 3x-1 cycle 5->7->10->5 and the
bounded 5x+1 cycle 1->3->8->4->2->1. W=max(3,L) is constant on both;
it fails the 3x+1 edge 15->23 and is not a global certificate.

Exact finite control paths with parity 1^t 0 1^K use different affine
coordinates. For 3x-1, take x=2^t*c+1,
c=(a*2^(K+1)+1)/3^t and y=a*3^K+1 with even a in the required residue.
For 5x+1, take x=(2^t*c-1)/3,
c=(a*2^(K+1)-1)/5^t and y=(a*5^K-1)/3, with even a satisfying the
modulus 5^t condition and a=2^K modulo 3. The multiplicative coordinate
is 3n+1 in the latter case. The checker replays six such finite paths.

Distinct growing segments are distinct starts. None proves a divergent
control-map orbit or extends the closed-support theorem to a control map.
