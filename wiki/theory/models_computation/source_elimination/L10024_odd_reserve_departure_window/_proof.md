---
name: theory/models_computation/source_elimination/L10024_odd_reserve_departure_window/_proof
desc: "Exact necessary first-departure windows for odd reserve, including all canonical normalization letters."
tags: []
sources: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10024_odd_reserve_departure_window/_proof

***

Use the positive native shortcut map T and canonical prices as in
[[theory/models_computation/source_elimination/L10023_signed_entrance_price/_index|L10023's full-head estimate]].
The reserve is the number of unused powers of 3 in the homogeneous term.
It is not an upper bound on the full word length.

## Critical stem and first departures

The inverse shadow follows 10 -> 7 -> 5 -> 10 under O,O,E. At either
O phase the alternative letter is E. At shadow 5 only E is possible
while the reserve is positive. Direct affine composition gives the
critical stem (OOE)^((B-1)/2)O and endpoint 2^(N+1)-7.

Departure at shadow 10 with f odd remaining powers takes E and has
shadow 20 and exponent delta=(5-3f)/2. Departure at shadow 7 with f
even remaining powers takes E and has shadow 14 and
delta=2-3f/2. The resulting roots are

    x=2^(N+delta)*3^f-c.

The prefix has used B-f O letters. This proves the two root formulas
and their permitted parities and ranges.

## Ancestor minima and the full canonical price

For U(x)=(3x-1)/2 on odd x and x/2 on even x, every ancestor of 20
is at least 20, and every odd ancestor is at least 27. To check this
without any convergence premise, exhaust all smaller starting values:
even starts below 20 reduce to odd starts, and the odd starts below 27
are contained in the following finite orbits:

    1 -> 1;
    3 -> 4 -> 2 -> 1;
    5 -> 7 -> 10 -> 5;
    9 -> 13 -> 19 -> 28 -> 14 -> 7;
    11 -> 16 -> 8 -> 4;
    15 -> 22 -> 11;
    17 -> 25 -> 37 -> 55 -> 82 -> 41 -> 61 -> 91
       -> 136 -> 68 -> 34 -> 17;
    21 -> 31 -> 46 -> 23 -> 34.

None contains 20. The bound is sharp since 27 -> 40 -> 20.
For 14, the invariant set {1,2,3,4,5,7,10} excludes all ancestors
below 9, and 9 reaches 14. Thus the choices are

    (c,nu,mu_c)=(20,20,80/27), (14,9,26/9).

Follow an actual inverse continuation for l letters and b<=f O letters.
Its positive integral U shadow c_l satisfies c_l>=nu and
2^l*c>=mu_c^b*c_l. Therefore

    x_l+1 >= (2^(N+delta)*mu_c^f/c-1)*c_l+1
           >= (nu/c)*2^(N+delta)*mu_c^f-nu+1.

The coefficient of c_l is positive. At N>=9 its smallest value is
already positive for f=1 at c=20 and f=2 at c=14; increasing f by 2
multiplies the positive coefficient before subtraction by mu_c^2/8>1.
These are exact rational inequalities.

Before reserve exhaustion this bounds all endpoints. After its f-th O
at most e additional O letters remain, because the departure prefix
used B-f. Inverse O multiplies W=x+1 by 2/3 and inverse E increases
it. Multiplying by (2/3)^e proves the stated bound on Q. In particular
the proof includes endpoints within a partial O run and all additional
canonical-normalization letters.

## Necessary windows

Compare this bound with the unchanged R and rearrange to obtain the
strict displayed inequality in the statement. Uniformly for N>=9 its
right side is at most

    (3/2)^e*alpha + max(0,(3/2)^e*beta+nu-1)/512.

For each c, K_c strictly increases along its allowed parity, by the
factor mu_c^2/8>1. The last f below this rational upper threshold is:

| e | c=20, odd f | c=14, even f |
|---:|---:|---:|
| 0,1,2 | none | none |
| 6 | 7 | 54 |
| 24 | 165 | 400 |
| 32 | 235 | 552 |
| 64 | 513 | 1166 |

The evidence compares the adjacent allowed f values exactly. It also
checks twelve ordinary critical stems and the lower bound on 707
actual c=20 and 612 actual c=14 canonical endpoints. Nine small
fixed-excess exhaustive searches with no payer are separate negative
tests; they are not substituted for the positive endpoint replays.

No endpoint or merger is supplied by a necessary window. The even-reserve
critical stem has different constants and parities. Nothing here bounds
the excess needed by a prescribed source, nor makes the original price
refresh at a new cut. The comparison with U preserves its positive cycles
and uses no convergence theorem; no generic conclusion about 5x+1 follows.
