---
name: theory/g0_cycles/L2704_full_u_local_spacing_supplier/_refutation
desc: "A denominator-499 source has minimum real gap 1114/499 and both equal-state mixed cores 1853/499, while unrelated cuts give 17/499."
tags: []
sources: []
created: 2026-10-27T23:50:10Z
updated: 2026-10-27T23:50:10Z
---

# theory/g0_cycles/L2704_full_u_local_spacing_supplier/_refutation

***

Take the exponent word

```text
e=(1,1,1,2,1,2,1,1,2,1,1,2,1,2,2,1,1,1,6,2).
t=10, a=16, D=6487=13*499, M=124585.
```

Its physical unit phases are the following integers divided by 499:

```text
(4189,6533,10049,15323,11617,17675,13381,20321,30731,23173,
 35009,52763,39697,59795,44971,33853,51029,76793,115439,5419).
```

They are distinct positive odd numerators and satisfy every exact
recurrence 3X_i+499=2^e_i X_(i+1), including the closing edge.
Thus the word is primitive. The minimum is 4189/499>1. The first-half
signed coordinates are

```text
h=(-3,-3,-2,-2,-2,-1,-2,-2,-2,2),
U=(-3,-1,1,3,3,3,5,9,15,3).
```

The second half negates both arrays. In particular H is nonconstant
and every U is integral. Computing S_i=2^ell_i*x_i+2^r_i*x_(i+t)
gives reduced denominator 499 at every phase: ordinary unit S is absent.

Sorting all twenty physical phases gives minimum distance 1114/499>2,
attained between numerators 5419 and 6533. There are exactly two pairs
with equal signed states: (3,4) and (13,14). Their absolute numerator
gaps are 3706 and 14824. Removing their powers of two and three gives
the same mixed core 1853/499>1. Thus neither stated alternative holds.

The unrelated pair (4,7) has numerator gap 8704=2^9*17. Its exact
dyadic quotient is 17/499<1. The common forward context has length six
and total eight; the first unequal exponents have minimum one. This
also independently gives the exact valuation nine. The unrestricted
two-arc cut operation therefore succeeds on this counterexample.

Global leastness at actual forcing 499 is absent. A shorter nonfixed
ordinary cycle has phases and exact word

```text
X=(1,251,313,719,83,187,265,647,305,707,655,77,365,797,1445,
   2417,3875,3031,1199),
v=(1,2,1,5,2,2,1,3,1,2,5,1,1,1,1,1,2,3,12).
```

All nineteen transitions satisfy 3X_i+499=2^v_i X_(i+1).
The counterexample consequently refutes the stated full-U/size
relaxation, not the ordinary unit least-source target.

## A second local control

For the word

```text
(1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4)
```

the reduced denominator is 233, the minimum is 647/233>1, and all U
are integral. Its only repeated signed-state pairs are (3,4) and
(11,12); both return words are (2), with fixed point one, and both
mixed cores are 313/233>1. Unrelated cuts (1,4) give 1/233<1.
Here the minimum real gap is 8/233, so this example refutes the
equal-state restriction alone, not the disjunction. Its explicit shorter
forcing-233 cycle is retained in the shared evidence.
