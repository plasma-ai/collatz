---
name: theory/g1_tower/L3912_first_entry_excursion/_proof
desc: Proof from the two ordinary integer predecessors and the excluded multiples of three.
tags: []
sources: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# theory/g1_tower/L3912_first_entry_excursion/_proof

***

Write x=x_(k-1) and y=x_k, and consider the first visit to the
specified finite original segment. Every positive integer y has the even
predecessor 2y, and has the odd predecessor (2y-1)/3 exactly when
y=2 mod3. The last point of the donor orbit before entry must be the
predecessor other than x; otherwise entry occurred one step earlier.

If x is even, x=2y and the other predecessor is (x-1)/3. It exists
exactly when x=4 mod6. This proves the even assertion.

Suppose x is odd. Then y=(3x+1)/2 and the other predecessor is
2y=3x+1. Follow the donor orbit backward from this point. None of the
values 2^i y can be its initial u, since they exceed x>u. The path
therefore leaves this doubling chain through an odd predecessor. As
y=2 mod3, this happens at an even power of two, giving

```text
r_j = (2^(2j+1)y-1)/3 = 4^j*x+(4^j-1)/3,  j>=1.
```

The donor passes through r_j and then 4^j y before entry, so
M>=4^j y. Since r_j>x>u, the donor reaches r_j from a distinct
smaller initial point. Hence 3 does not divide r_j: a positive multiple
of three has only the predecessors obtained by repeated doubling.
Moreover

```text
r_j = x+j mod3.
```

For x=1 mod3, j>=1 already gives M>=4y=6x+2.

For x=0 mod3, j=1 gives r_1=1 mod3. This point has no odd
predecessor, so the donor passes through 2r_1=8x+2. If j>=2,
the earlier bound M>=16y is stronger.

For x=2 mod3, j=1 is excluded because r_1 is divisible by three.
At j=2 one has r_2=1 mod3, so the donor passes through
2r_2=32x+10. At j>=3, M>=64y=96x+32 is stronger.

For the odd-run consequence, write its initial shifted value as
x_t+1=2^d m with m odd. Throughout its d odd steps,

```text
x_(t+i) = 3^i*2^(d-i)*m-1,  0<=i<=d.
```

For 1<=i<=d-1 the predecessor x_(t+i) is odd and congruent to
2 modulo 3. These are the second through d-th possible odd entries.
The exit x_(t+d)=3^d m-1 is 2 modulo 6; the following even
step admits no alternate odd predecessor. This gives the stated
consequence without placing any restriction on the donor's earlier word.

Integrality is essential. Division by three is always possible in the
2-adic integers, where the excluded predecessor branches do not give
this positive-integer argument. The constants also use the +1 toll;
the signed and quinary maps require their native inverse formulas.
