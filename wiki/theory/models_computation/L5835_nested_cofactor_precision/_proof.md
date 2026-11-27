---
name: theory/models_computation/L5835_nested_cofactor_precision/_proof
desc: "Exact cofactor precision and arbitrary second runs; exact argument and limitations."
tags: []
sources: []
created: 2026-10-27T19:45:13Z
updated: 2026-10-27T19:45:13Z
---

# theory/models_computation/L5835_nested_cofactor_precision/_proof

Conventions: S has literal branches o(x)=(3x+1)/2 on odd x,
u(x)=3x/4 on x=0 mod4, and p(x)=(x-2)/4 on x=2 mod4.
Words act left to right. Its inverses are P(y)=4y+2, U(y)=4y/3
on 3|y, and V(y)=(2y-1)/3 on y=2 mod3. Every claimed capture
uses a nonnegative integer endpoint below one unchanged positive original.
Formal shadows certify only the guards explicitly transferred from them.

On r=2^h-1, the post-packet prefix op o^(h+2) ends at

```text
Z_h = 3^(h+2) A_h-1,
A_h = (9^(2^h)-1)/2^(h+3).
```

Squaring gives

```text
A_(h+1)=A_h+2^(h+2) A_h^2.
```

Every A_h is odd. For g>h, the first term in the telescoping difference
A_g-A_h has valuation h+2 and every later term has greater valuation.
Consequently

```text
v2(A_g-A_h)=h+2,
v2(L-A_h)=h+2,                                      (2.1)
```

where L is the odd 2-adic limit of this sequence. The recurrence defines
L without an external logarithm theorem; in usual notation it is
log(9)/8. For even g-h, the elementary factorization identity gives
v2(3^(g-h)-1)=2+v2(g-h). Hence, if v2(g-h) differs from h,

```text
v2(Z_g-Z_h)=2+min(h,v2(g-h)).                        (2.2)
```

When the two valuations tie there can be further cancellation, and (2.2)
must not be extended to that case. Exact fixtures include:

| h | g | v2(g-h) | v2(Z_g-Z_h) |
| --- | --- | --- | --- |
| 2 | 6 | 2 | 7 |
| 2 | 10 | 3 | 4 |
| 4 | 20 | 4 | 11 |
| 4 | 36 | 5 | 6 |
| 6 | 134 | 7 | 8 |

For fixed h, set g_j=h+2^j with j>h. Then g_j tends to h in Z_2,
but v2(Z_(g_j)-Z_h) stays h+2. Thus the exact family has no continuous
extension at h, let alone an analytic similarity.

**Repair, proved.** Z_infinity(h)=3^(h+2)L-1 is a similarity on each
parity class, and agrees with Z_h modulo2^(h+2). A finite suffix using
at most h+2 binary bits may use this substitute for its forward guards.
After those bits are consumed, the exact error must be retained. Small
2-adic error never justifies a real endpoint inequality. This repairs a
local query only; it supplies no replenishment or outer decrease.

## The retained odd cofactor

In the full family write r+1=2^h u, u positive and odd. The actual peak is

```text
A_h(u)=(9^(2^h u)-1)/2^(h+3),
Z(h,u)=3^(h+2) A_h(u)-1.
```

For distinct odd u,v, direct factorization gives

```text
v2(A_h(u)-A_h(v))=v2(u-v).                           (3.1)
```

Thus this map is bijective on odd residues at every finite binary
precision. Z(h,u) covers all even residues. Restricting to the u-ending
guard Z=0 mod 4 and taking its next state 3Z/4 leaves every possible binary
residue available. The new itinerary is not constrained by h alone.

For any fixed h>=1 and any k>=1, choose A_h(u) modulo2^(k+3) so that

```text
Z(h,u)=(4/3)(2^k-1) mod 2^(k+3).
```

Equation (3.1) supplies an odd u. The state after u is 2^k-1 modulo
2^(k+1), so its next odd run has exactly k letters. There are arbitrarily
large positive representatives in that u class. One full-integer fixture
is h=2, k=3, u=57, r=227, with prefix opoooouooo. The test constructs
k=1,3,8,16,32,64 for each h=1,2,4,8.

## The next center and state closure

For even h, A_h=1 mod 4 and Z_h takes u. Its next odd-run length is

```text
s(h)=v2(3^(h+3) A_h+1)-2.
```

There is a unique even eta in Z_2 with

```text
3^(eta+3)L=-1.                                      (4.1)
```

Indeed L=5 mod 8, so -1/(27L)=1 mod 8. The map h ->3^h on even
parameters is bijective onto 1+8Z_2, by its finite compatible bijections
and the same valuation identity. The computed center satisfies

```text
eta=1120710636 mod 2^32,
```

and the evidence retains 120 bits. For even integer h put k=v2(h-eta),
possibly infinity. The limiting numerator in s(h) has valuation k+2;
the cofactor error has valuation h+2. Hence

```text
s(h)=min(k,h) if k!=h.                              (4.2)
```

At k=h further cancellation requires the actual next digits. Examples
are s(4)=3, s(12)=5, s(44)=6 and s(108)=7. This does not prove strict
descent for all h. The critical case and the plateau k>h cannot be
discarded because the small tested integers miss them.

**The rational-center premise remains open at (4.1).** No rationality, irrationality or suitable
integer approximation bound for eta is proved here. The estimate
v2(dh+c)<=log2(dh+|c|) cannot be invoked before actual fixed rational
coefficients d,c have been established. A general approximation theorem
would require additional input from a Diophantine frame; none is used.

Even s(h)<h does not close the state family. At h=4,

```text
A_4=14476720225405,   s(4)=3,
(3^7 A_4+1)/2^5=989393347905023,
A_3=672605.
```

The actual new odd cofactor is not A_s. Induction for the u=1 family at
parameter s cannot be applied to that successor. Restoring its cofactor
returns to the unrestricted-unit issue above. Run-length control, state
closure and payment below the original are three separate obligations.

## Verification standing

This is an author-recorded argument. Finite checks test the displayed inputs and identities; they do not replace the universal deductions or supply outer termination.
