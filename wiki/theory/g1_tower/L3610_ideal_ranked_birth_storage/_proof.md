---
name: theory/g1_tower/L3610_ideal_ranked_birth_storage/_proof
desc: Decreasing pd scores certify the formal word, while vanishing rank averages give subquadratic reward against a quadratic phase price.
tags: []
sources: []
created: 2026-10-27T01:26:52Z
updated: 2026-10-27T01:26:52Z
---

# theory/g1_tower/L3610_ideal_ranked_birth_storage/_proof

***

Harmonic weights are included. The word specifies parities and depth
positions. Its infinite integer realization is not asserted.

## Present domination of the formal word

Let c_i be the anchor of the run with depth d_i=16+i and let
c_(i+1)=c_i+d_i+1. A position t of depth d is present dominated exactly
when its score 3d-2t is at least every later score. Inside an odd run
this score decreases by five at each step. Between consecutive anchors
its difference is

```text
(3d_(i+1)-2c_(i+1))-(3d_i-2c_i)=1-2d_i<0.
```

Thus every anchor is pd. At an interior odd position with remaining
depth h in run i, comparison with the next anchor is

```text
5h >= 3d_(i+1)-2.
```

The next anchor dominates all still later anchors and each following
run decreases its own score. Hence the smallest pd depth in run i is
ceil((3d_(i+1)-2)/5), which tends to infinity. The single even position
between runs is not pd, because the next anchor lies one step later
and has 3d_(i+1)-2>0 relative score. This proves positional H1.

From the first exit, the phase at the i-th later anchor and the elapsed
time to its exit are

```text
a_i=sum_(h=1..i-1)d_h=(i-1)*(i+32)/2,
N_i=sum_(h=1..i)(d_h+1)=i*(i+35)/2.
```

The complete depth mass F_i=N_i-i satisfies F_i/N_i tending to one,
and i=o(N_i). For each fixed R, the R largest depths through this exit
have sum O_R(i)=o(N_i). Thus the example does not depend on concentrating
a positive time fraction in a fixed number of runs. These are formal
clock facts, not a claim to satisfy every integer arithmetic premise.

## Even perfect separate storage has finite value

Place the ideal interval for birth i inside its own elapsed run, with
phase a_i. The intervals can be spatially disjoint and their phases are
nondecreasing. In this ideal model grant every interval its full length
d_i: there is no subtraction loss, phase mismatch or reuse penalty.
No assertion that these intervals occur in multiples of one integer
is needed for this upper test of a proposed guarantee.

At endpoint a_j the full collection of the first j intervals has reward
Q_j from the statement. Omitting intervals cannot increase this reward:
each ordered length statistic of the full collection is at least that
of any subcollection, and all weights are nonnegative. Charging only
the last selected phase therefore reduces the best value of every
subcollection to one of these prefix bounds.

Since every length is at most j+16,

```text
Q_j <= (j+16)*sum_(r=1..j)w_r.
```

The mean of a sequence tending to zero tends to zero. Consequently
Q_j=o(j^2), whereas a_j/j^2 tends to 1/2. For every fixed p>0,
Q_j-p*a_j tends to minus infinity. All remaining endpoints form a
finite set, so the ideal priced supremum is finite and attained.
This includes nonsummable vanishing weights: removing the summability
requirement in a reset does not remove this loss of average rank weight.

More generally, a selection with largest interval O(j) and total selected
length O(j^2) has weighted reward o(j^2) for every vanishing rank sequence.
For fixed R the first R weighted lengths are O_R(j); the remaining
weighted length is at most w_(R+1)*O(j^2). Take j to infinity first,
then R. Thus splitting the ideal births into more pieces of comparable
total length does not repair the endpoint price either.

## Exact geometric example

For w_r=2^(1-r) and s=12 all j excess lengths are positive, and
elementary finite geometric sums give

```text
Q_j=sum_(r=1..j)2^(1-r)*(j+5-r)=2j+6-6/2^j,
V_j=Q_j-a_j/100
   =2j+6-6/2^j-(j-1)*(j+32)/200.
```

For j>=2,

```text
V_j-V_(j-1)=2-(2j+30)/200+6/2^j.
```

This is positive for 2<=j<=185. For j=186 it is negative since
6/2^186<1/100, and both terms decrease thereafter. Hence j=185
is the unique maximizing positive endpoint, with

```text
V_185=4409/25-6/2^185>0.
```

The empty collection has value zero, so it does not change the maximum.
For example V_1000=-78721/25-6/2^1000, despite every depth exceeding
one thousand near that endpoint.

## Exact scope of the obstruction

This refutes the assertion that positional H1, vanishing rank weights
and lossless separate birth transport alone force an unbounded resource
at a fixed positive endpoint price. It does not refute the whole-L527
cofinal supplier, which concerns one positive integer. In particular,
the hypothetical source in the ideal model is not certified to be an
integer or a simultaneous family of its multiplication records.

An actual-orbit repair must establish additional capacity or exclude
the diffuse regime using integrality. Combining generations into a
longer run is outside the separate-birth model; so are a different
source price and arithmetic restrictions on which words can occur.
These would be additional inputs, not consequences of better subtraction
constants. Negative tolls, the multiplier-five mass coefficient and
the admissible seed-seven control are unchanged by this formal test.
