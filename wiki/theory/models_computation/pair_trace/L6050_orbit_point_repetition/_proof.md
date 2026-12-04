---
name: theory/models_computation/pair_trace/L6050_orbit_point_repetition/_proof
desc: "Actual integer residues give forward repetition bounds and full backward prime-power bounds; arbitrary incoming complexity remains unbounded."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6050_orbit_point_repetition/_proof

## Forward ORB and its actual dense-word consequence

Write a word u as (ell,o,C), with

    2^ell F_u(x) = 3^o x + C,  D = 3^o - 2^ell.

For D != 0 its periodic 2-adic realizer is p = -C/D. Indeed the compatible
residues of u, uu, uuu, ... give a unique 2-adic point. Shifting ell parity
symbols fixes it, so the affine equation gives p. D is odd. If the first m
symbols of the actual integer x agree with u-infinity, equality of the
length-m parity residues gives

    2^m | D x + C.

If the numerator is nonzero its absolute value is at least 2^m. For the
plus-three map, x > 0 and D > 0 make it strictly positive, and therefore

    2^m <= D x + C < 3^o (x + C/3^o).                 (ORB)

The use of one ordinary integer is exactly the nonzero-divisible-integer
size step. A 2-adic point or word ensemble has no such real size bound.

For an actual orbit with A_t >= 1 and x_t < L A_t this implies

    m - o lambda - log2 A_t < log2(L + psi_u),
    lambda = log2 3,  psi_u = C/3^o.                 (ORB-D)

### The uniform dense bound needs psi, not a periodic-shadow claim

Every length-three factor of X_D is one of 011,101,110,111. Its clock is
at least 9/8 and its normalized carry is at most 10/9. Grouping a finite
factor into triples, and bounding its last one or two symbols, proves

    0 <= psi_u < 10

for every finite dense factor u. Equivalently, extend it to an infinite
dense word and sum the geometric triple bounds. This is enough for ORB-D.

The stronger assertion `|p_u| <= 10` needs the additional condition that the
periodic continuation of u itself belongs to the dense language. It is
false for an arbitrary finite dense factor. For example

    u = (011)^6 0,
    D = 7153, C = 2692970,
    psi_u = 2692970/531441 < 10,
    |p_u| = 2692970/7153 > 10.

Here repeating u would create 00 at its boundary. This is a scope repair,
not a refutation of ORB. Using psi throughout avoids the issue.

A dense tail beginning at a full block entrance has A_t >= 1, growing
exponentially, and L <= x_0+10 directly from the carry bound. Thus any
actual positive dense word has

    sup MARGIN <= log2(x_0+20),
    MARGIN = m - o lambda - log2 A_t.                (1)

The inequality is strict for each margin. For completeness, a repeated
factor with 3^o<=2^ell cannot agree for ell+2 symbols: that would make
every cyclic triple of its period dense, forcing o>=2ell/3 and hence
3^o>2^ell. Thus m<=ell+1 in this case. Grouping a finite dense factor
into triples and at most two remaining symbols gives 3^o/2^ell>=1/2,
so its margin is at most 2, also less than log2(x_0+20).

Unbounded margin excludes that positive integer. This statement requires
no probability model, source substitution or assumption of first descent.

## Backward ORB: the full prime-power guard and a uniform version

Suppose an actual positive source y reaches x through v^r, with v of
length ell, count o and D=3^o-2^ell > 0. The exact affine identity is

    2^(r ell) (D x+C) = 3^(r o) (D y+C).

It implies the entire divisibility

    3^(r o) | D x+C,  3^(r o) <= D x+C.

At a positive orbit point with x < L A and A >= 1, a gain W=3^(r o)/2^(r ell)
above A therefore requires

    2^(r ell) < 3^o (L+psi_v).                      (2)

An arbitrary expanding word need not have bounded psi_v. For a uniform conclusion, use C <= 3^ell-2^ell and 3^o <= 3^ell in the preceding derivation:

    2^(r ell) < (L+1) 3^ell,
    r < lambda + log2(L+1)/ell.                     (3)

In particular a gaining exact square has
ell < log2(L+1)/(2-lambda). This bounds pure-power heads only. It is not an
upper bound on arbitrary incoming length, odd count, run count or excursion.

## Controls and evidence

The map is T(x)=(3x+1)/2 on odd integers and x/2 on even integers.
Its word carry is defined by 2^ell F_u(x)=3^o x+C. A dense word avoids
00 and 010; O_t counts its first t ones. The margin is
m-o log2(3)-O_t log2(3)+t for agreement with the period u for m letters.
The argument uses the ordinary absolute value of a nonzero integer.
On the 3x-1 cycle word 110 at 5 the numerator is zero, and it is
explicitly exempt. The affine identities also hold for 5x+1 and do not
exclude its divergent orbits. No universal repetition or pure-power-head
supplier is proved.

The local evidence entry checks literal forward residues, complete
backward prime-power guards, the zero-numerator controls, and the dense
factor whose periodic shadow exceeds ten. It uses exact arithmetic;
finite checks do not establish the quantified statements in place of
the derivation above.
