---
name: theory/models_computation/L9902_returned_budget_data/_proof
desc: "Author proof with exact integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T12:42:04Z
---

# theory/models_computation/L9902_returned_budget_data/_proof

***

[[theory/models_computation/L9883_local_feature_circulation/_index|L9883 supplies the literal local observation]].
[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893 supplies the complete-window and even-exit conventions]].

## Boundary data and the valuation identity

At n=2^(k+1)u-2, the next boundary congruent to 2 modulo 4 is
F(n)=(3^k u-1)/2^(s-1), after k+s native steps. Write
a=3^k, b=2^(k+s), c=2^s-1. If the next boundary has the SAME k,s,
then its odd parameter is u'=(au+c)/b. For Delta=(a-b)u+c,

```text
Delta'=(a-b)u'+c=(a/b)Delta.
```

Thus v2(Delta')=v2(Delta)-k-s whenever Delta is nonzero. This pays
only repeated run types, not switches. On the expanding branch a>b,
Delta>0 for every positive u, so d_exp is total there. Define it as
zero on the contracting branch. No claim that Delta is always nonzero
on contracting branches is needed. The small candidate
H+4k+2[d-k-s]_+ on expanding branches (zero excess otherwise)
already increases from 10 to 14 on the macrostep 50->38.

The bottom-row identity explains the other coordinates. For the width-two
counts,

```text
D1(h)=N01(h)+N11(h)-N10(h+1)-N11(h+1).
```

This counts ternary truncations of length h+1 ending in 1. Successive
positive ternary truncations shrink by a factor at least three, so there
is at most one of each binary length. Therefore D1(h) is 0 or 1 and
D1(h)^2=D1(h). Summing h^p D1(h) for h>=2 gives the stated B_p;
squaring this boundary indicator alone introduces no new information.

## Two actual returns

The first retained boundary path is

```text
2018,1514,142,242,182,206,350,890,334,566,638,1822,1154.
```

Each consecutive pair is the actual macrostep just defined. Its total
native length is 50. Both endpoints have
(q,H,b0,b1,b10,k,s,d_exp)=(207,11,1,0,2,1,1,0), and both B values
are zero. The full unguarded valuations v2(Delta) are 3 and 5; they
are NOT claimed to return. Thus the scope is the guarded valuation.

The second retained even-exit path is

```text
5282,3962,2972,1486,2510,4238,7154,5366,6038,6794.
```

Each consecutive pair is n->E(n/2), and the total native length is 25.
Both endpoints have f=(17,13,1,0,2) and Q0=31. Their Q1 values are
228 and 196, so adding Q1 is outside this return obstruction.

The exact checker replays every parity and halt guard and every
observation from the actual positive integers. A function of a returned
observation has equal endpoint values, contradicting strict descent along
the nonempty path. The same equality holds coordinatewise for any fixed
finite lexicographic tuple. No density, independent CRT assignment or
relaxed cone supplies an endpoint. These examples do not assert failure
of every growing-profile or run-dependent construction.
