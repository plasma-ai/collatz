---
name: theory/models_computation/unit_return_trace/L8156_minimum_split_count/_proof
title: "Exact word counts by the unique walk minimum \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Exact word counts by the unique walk minimum — proof

***

Two walk values at different times differ by a nonzero integer multiple of
s minus an integer. Irrationality of s, which follows from unique prime
factorization, makes them unequal. A finite word therefore has a unique
minimum at some time p. Reverse the first p steps: their increments become
a-s and the reversed prefix starts at that minimum. The suffix has increments
s-a and also starts at the minimum. Both walks lie in [0,d]. Conversely,
reversing any R-prefix and adjoining an F-suffix makes a unique-minimum word.
This is a bijection and proves

    N(n,d) = sum_(p=0)^n R(p,d)*F(n-p,d).

For a cumulative exponent B at time j, the possible values are

    ceil(js-d) <= B <= floor(js)       for F,
    ceil(js) <= B <= floor(js+d)       for R.

The value at B is the sum of the previous counts at integers strictly less
than B, since each exponent is positive. Starting with count one at B=0
gives a finite exact recurrence. At width one each step has exactly one
admissible cumulative exponent, so F(n,1)=R(n,1)=1 and N(n,1)=n+1.

For the tail count let the initial height vary in [0,d]. Cutting a confined
walk after t steps gives at most M(t,d) choices and at most M(n-t,d)
continuations, proving submultiplicativity. Normalizing a word's minimum
to zero places its initial height at q-ps for 0<=p<=n and some integer q.
When 1<=d<2, at most two q occur for each p. Consequently

    N(n,d) <= 2(n+1) M(n,d)
            <= 2(n+1) M(L,d)^k M(j,d), n=kL+j.

This is a whole-word normalization. It does not assume that the minimum
occurs in an arbitrarily prescribed prefix.

## Exact finite evaluation

The evidence enumerates all possible interval endpoints q-ps and
d+q-ps, 0<=p<=L, lying in [0,d]. A word is feasible on a closed interval
of starting heights; the maximum count is attained at one of these endpoints.
For each endpoint the same cumulative-exponent recurrence counts confined
words. Certified rational series enclosures of ln(2) and ln(3) decide all
floors and ceilings. Every ambiguous enclosure is an error, not rounded
silently. This gives the two displayed M(1200,d) values and all shorter M.

| d | N(10,d) | N(20,d) | N(30,d) | N(50,d) | N(100,d) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 21/20 | 11 | 30 | 66 | 196 | 2144 |
| 11/10 | 21 | 94 | 260 | 1472 | 114176 |

Direct word enumeration through length 12 cross-checks the recurrence.
The larger count certificate is a finite integer computation, rerun by
the shared evidence rather than accepted from cached output.

For comparison, an endpoint sum U(1,1)=4 and M(8,1)=2 do not bound
N(9,1)=10 by their product. A minimum lying beyond the proposed prefix
invalidates that mixed product. The valid bound above uses whole-word
minimum positions. These counts are not traces of a unit-addition map.
