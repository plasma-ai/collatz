---
name: theory/g1_tower/L3882_rational_bank_conductor/_proof
desc: The rational parity orbit of minus a reciprocal power of three clears its conductor with a retained offset, and odd depths need more than two even steps.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:40:00Z
---

# theory/g1_tower/L3882_rational_bank_conductor/_proof

***

Dyadic parity of a rational a/b with b odd is its residue modulo two.
This defines the same two affine maps as for integers. At a reduced state
`a/3^r`, r>0, an even letter divides the numerator by two and preserves
the denominator. An odd letter gives

```text
(a+3^(r-1))/(2*3^(r-1)).
```

For r>1 the new numerator is still a ternary unit, so exactly one power
of three is removed. For r=1 the result is an integer. Starting at
`-1/3^d`, the first letter is odd; for d>=2 its image is positive.
Every subsequent numerator is positive. Only finitely many consecutive
even divisions can occur before the numerator is odd. Thus the conductor
clears after finitely many steps, with exactly d odd letters. At d=1
the first image is zero. At d>=2 the first integral image is positive,
so b_d>=1.

Now let d>=3 be odd. After the first odd step the state is
`(3^(d-1)-1)/(2*3^(d-1))`. Its even-run length is
`1+v2(d-1)`. The elementary identity used here is

```text
v2(3^m-1)=2+v2(m)   for positive even m.
```

Indeed 3^(2u)-1=(3^u-1)(3^u+1); for odd u the two valuations
are one and two, while each further doubling of an even exponent adds
one because 3^(even)+1 is two modulo eight.

If d is one modulo four, this first even run already contains at least
three letters. If d is three modulo four, it contains exactly two and
the resulting state is

```text
(3^(d-1)-1)/(8*3^(d-1)).
```

Its next odd-run depth is

```text
v2(3^(d+1)-1)-3=v2(d+1)-1<d-1.
```

The strict inequality follows from `d+1<2^d` for d>=3. An additional
even letter therefore occurs before the remaining d-1 odd letters can
clear the conductor. In both cases at least three even letters occur
before the dth odd letter, proving ell_d>d+2.

Finally suppose the integer relation in the statement holds. It gives

```text
M-(-1/3^d)=2^h N/3^d.
```

The two dyadic rational inputs therefore have the same first h parities.
Until clock ell_d their difference is multiplied by 3 on every odd
step and divided by two on every step. There are d odd steps, so the
difference becomes `2^(h-ell_d)N`. The rational path is then b_d,
proving the asserted exact transport identity.

The integer transport is conditional on ell_d<=h. No parity information
past the known modulus is inferred, and the positive offset is not removed.
