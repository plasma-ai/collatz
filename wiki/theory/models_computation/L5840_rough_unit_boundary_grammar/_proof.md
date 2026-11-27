---
name: theory/models_computation/L5840_rough_unit_boundary_grammar/_proof
desc: "Exact rough-unit boundary productions and retained excursion offsets; exact argument and limitations."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5840_rough_unit_boundary_grammar/_proof

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

Factor a nonnegative actual state as

```text
x+3 = w*2^L*3^K,       gcd(w,6)=1,
W = 2L+3K.
```

This is a factorization of an integer on the unchanged original's
trajectory, not a shadow or a limiting cofactor. At such a checkpoint,
the guarded inverse word (UV)^floor(K/2) gives the actual owner

```text
M_w(L,K) = w*2^(L+3 floor(K/2))*3^(K mod 2)-3.       (10.4)
```

For each UV step, x+3 divisible by 9 is exactly its pair of ternary
guards; the new value plus 3 is 8(x+3)/9. All intermediate values are
nonnegative. Reversing the word is a literal (ou)^floor(K/2) orbit.
There is no cancellation claim about mixed forward and inverse paths.

For a fixed w the value in (10.4) is strictly increasing in W. At even
W=2j its value plus 3 is w2^j; at odd W=2j+3 it is 3w2^j.
The adjacent admissible ratios are 3/2 and 4/3. Thus a lower W supplies
a smaller canonical owner at the same w. In particular, for the
original n=12*8^r-3, whose canonical address is

```text
(w,L,K)=(1,3r+2,1),       W0=6r+7,
```

any actual smooth checkpoint with w=1 and W<W0 proves capture, for
every r, by (10.4). This is a uniform guarded production conditional on
the checkpoint's occurrence, not a proof that every r reaches one.

At r=5, the state 69 has (L,K,W)=(3,2,12), whereas W0=37.
Formula (10.4) gives 61 immediately. It therefore handles the defect-29
example without equal potentials or a terminal Pi. It is compatible with
the actual-unit capture in L5826, which remains an allowed alternative.

## Three exact boundary productions retain the entire cofactor

If L>=3, a state w2^L3^K-3 follows ou to
w2^(L-3)3^(K+2)-3. Its intermediate o state is outside the same rough-unit
level: its value plus 3 is 2^(L-1)3^(K+1)w-1, coprime to 6 and greater
than w. Consequently these packets can be compressed without losing
a first return to a rough unit <=w. The pair (W,L) decreases
lexicographically during this finite compression: W is constant and L
decreases by 3.

At the boundary L in {0,1,2}, put N=w3^K. The following table gives the
actual next state y by specifying y+3:

| Input boundary | Guard | Literal word | y+3 |
| --- | --- | --- | --- |
| L=0 | N=3 mod 4 | u | 3(N+1)/4 |
| L=0 | N=1 mod 4 | p | (N+7)/4 |
| L=1 | all | o | 3N-1 |
| L=2 | all | op | 3(N+1)/2 |

Every quotient in the table is integral under its stated guard. Factor
y+3 exactly as w'2^ell3^k, then append (ou)^floor(ell/3). The resulting
boundary address is

```text
B(w,L,K) = (w', ell mod 3, k+2 floor(ell/3)).         (10.5)
```

This is a total faithful production at every positive input. The original
threshold is carried unchanged, and the finite affine word and its
counts accompany (10.5). No terminal basin is inferred from factoring.
For K>=1 the raw output's ternary exponent is 1 in the first and fourth
rows, and 0 in the second and third rows. A long ternary power becomes
part of the new rough unit and binary valuation; it is not discarded.

These formulas apply to the whole q8^r-3 family. Writing
q=w2^ell3^k, its r packets leave exactly the stated integer data, and
any remaining complete packets are compressed by (10.5). The delayed
stem's literal oouu word can be prepended while keeping its original
threshold. This establishes applicability for arbitrary r and cofactor,
not a return or descent theorem for all of them.

## All direct equal-unit boundary transitions are classified

In one application of (10.5), w'=w is possible only at

| Input n | Completed boundary word | Boundary endpoint | W change |
| --- | --- | --- | --- |
| 1 | op | 0 | 4 -> 3 |
| 3 | oou | 6 | 5 -> 6 |
| 6 | p | 1 | 6 -> 4 |
| 9 | op | 3 | 7 -> 5 |
| 18 | p | 4 | 3 -> 0 |

Proof: equality of the rough units in the rows containing N+1 or
3N-1 forces w to divide 1. The N+7 row forces w to divide 7, so only
w=1 or 7 remains. For w=1 the resulting equations are
3^K+1=2^j, 3^(K+1)-1=2^j, or 3^K+7=2^j, with the row's guards.
The first equation has only K=0,1: for positive even K its left side
has valuation 1, and for odd K valuation 2. In the second, an odd
K+1 has valuation 1; an even K+1 factors as
(3^s-1)(3^s+1), whose two power-of-two factors differ by 2, forcing
s=1. In the third, a positive guarded K is even, and reduction modulo
3 makes j even. Then

```text
(2^(j/2)-3^(K/2))*(2^(j/2)+3^(K/2))=7
```

forces K=2,j=4. At w=7 the N+7 row reduces to the first equation and
gives K=1. Checking positivity removes the extraneous zero or negative
inputs and leaves exactly the table. The packet normalization preserves
W and w, so adds no cases.

Thus a direct equal-unit transition cannot be a new high-weight
obstruction. This does not control an excursion through larger rough
units and back; that distinction is essential.

## Excursion offsets

For any finite forward word f of counts (a,b), define the integer D_f by

```text
f(x)+3 = (3^a*(x+3)+D_f)/2^b.
```

If both endpoint rough units are w, then

```text
D_f = w*(2^(b+L')3^K' - 2^L3^(a+K)),
```

so w divides D_f. This necessary condition uses the actual common
unit; it is not sufficient for either the guards or the endpoint equality.

D_f=0 occurs exactly for pure packet words (ou)^t. To see this,
D_f=0 means f(-3)=-3. Once an integer shadow takes a wrong literal
branch, it becomes a noninteger with a power-of-two denominator; every
subsequent branch strictly increases that reduced denominator. It
cannot return to an integer. A shadow word ending at -3 must therefore
follow the literal negative cycle -3,-4, and is exactly (ou)^t.
Prepending packets multiplies D_f by a power of 2; appending packets
multiplies it by a power of 3. Neither changes its divisors coprime to 6.

For the four raw boundary rows g, the triples (a_g,b_g,D_g) are

```text
u: (1,2,3),   p: (0,2,7),   o: (1,1,-2),   op: (1,3,12).
```

For two rows g,h separated by any number t>=0 of packets,

```text
D_(g(ou)^t h) = 3^(a_h+2t) D_g + D_h 2^(b_g+3t).  (10.6)
```

Thus a same-unit excursion must satisfy the exact congruence

```text
w | 3^a_h D_g 9^t + D_h 2^b_g 8^t.                (10.7)
```

When gcd(w,D_g)=1 this is a residue condition on (9/8)^t modulo w,
with the right side -D_h 2^b_g/(3^a_h D_g). Powers of 9/8 form a
finite periodic sequence modulo w. When a displayed denominator is
not invertible, (10.7) must be retained without cancellation. In
particular the raw p row's factor 7 is not a unit modulo every w.

Equation (10.6) is a symbolic identity for arbitrary t, not a cutoff
on the intervening packet. Independent affine composition checked all
16 row pairs at t=0,...,64, 1040 identities. It recovers the genuine
two-row exception 7->11->17: g=h=o,t=0 gives D=-10, with rough
unit 5 at the two endpoints. No guard or endpoint equality is inferred
merely from a divisor of D.

This supplies a tested compositional constraint on the next excursion
problem. It does not bound the number of boundary rows or force a
return from larger units. The original's unit remains an exact integer
parameter rather than being replaced by a rational or 2-adic center.

## Verification standing

This is an author-recorded argument. Finite checks test the displayed inputs and identities; they do not replace the universal deductions or supply outer termination.
