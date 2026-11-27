---
name: theory/g0_cycles/L2689_least_full_u_denominator_supplier/_refutation
desc: "A globally least forcing-191 cycle has entire integer unit U and an empty half cell; its normalized minimum is below one."
tags: []
sources: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2689_least_full_u_denominator_supplier/_refutation

***

## Source and its missing premise

Take forcing f=191 and

```text
e=(2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4),
X=(47,83,55,89,229,439,377,661,1087,863,695,569,
   949,1519,1187,469,799,647,533,895,719,587,61,187).
```

Every phase is positive, odd and coprime to 191. The literal recurrence
holds at each edge and the seam, and the twenty-four values differ.
Here (t,a)=(12,23), D=7857167, M=8920049 and D/f=41137. Unit data are

```text
S_0=1325/191,
U=(-3,-1,3,5,15,15,13,23,19,15,3,2),
h=(-3,-4,-5,-4,-4,-3,-3,-3,-2,-2,1,0).
```

The second half negates U and h. All S phases have denominator 191.
Thus the complete unit-U condition holds, but ordinary unit S does not.
The normalized minimum is 47/191<1. No assertion retaining x_i>1
is contradicted by this witness.

## Complete period leastness certificate

For any ordinary positive forcing-f cycle with K steps, total A and
minimum m, multiplication of its recurrences gives

```text
2^A = product_i(3+f/X_i) <= (3+f/m)^K,
2^A > 3^K.
```

Let A_min(K) be the least integer with 2^A_min(K)>3^K. If a positive
integer B satisfies

```text
(3B+f)^K < 2^A_min(K) * B^K,
```

then m<B. The checker doubles B until the strict inequality holds for
each K=1,...,23; the largest resulting bound is 32768. It enumerates
every odd start below 32768 and follows at most twenty-three exact odd
steps, stopping if a smaller phase appears or on the first return.
This retains every possible cycle minimum. The sole return is the
fixed point 191, with word (2). The displayed source is therefore least
among all non-fixed ordinary forcing-191 cycles, without a
forcing-coprime restriction or an unproved search cutoff.

## Independent empty half-cell certificate

For total (12,23), the analogous strict inequality holds at B=256:

```text
(3*256+191)^12 < 2^23 * 256^12.
```

Any ordinary cycle with these totals, including a repetition of a shorter
primitive cycle, has an odd minimum below 256. Replaying twelve odd
steps from every such start gives a single return, (start,total)=(191,24).
There is no return with total 23, so the entire half cell is empty.
A legal q with D dividing f*N(q) would give a positive literal ordinary
cycle with those totals by direct cyclic reconstruction. Hence none exists.

This refutes adding period leastness alone to a denominator-preserving
full-U supplier. The stronger conjunction of full U, leastness and
normalized minimum above one remains open here.
