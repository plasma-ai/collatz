---
name: theory/models_computation/L12016_power_family_retracing/_proof
title: "Power-family descent and retracing: proof"
desc: "Exact binary guards, source-height bounds and a same-exponent construction prove the stated domains."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Power-family descent and retracing: proof

***

Write integer D>=1 with D=1 mod 4, n=2*3^D+1,
h=bitlen(n), and

    z=T^4(n)=(3^(D+3)+23)/8=(27n+19)/16 > n.

## Descent domains

- D=1 mod 16 gives the literal word 1110100 and
  128*T^7(n)=81n+73. Since n>=7, the endpoint is strictly smaller.
- D=9 mod 32 gives the literal word 11101010 and
  256*T^8(n)=243n+283. Here n>=2*3^9+1>283/13, so again it is smaller.

The parity guards are n=7 mod 128 and n=199 mod 256, respectively.
They follow by substituting the initial exponent and the elementary
orders of 3 modulo 64 and 128. Adding the displayed exponent period
preserves the full word. The words have no early halt on these source
classes. Unit invariance supplies a smaller unit, and 7,8<=2h^2.
These cover respectively 1/4 and 1/8 of the D=1 mod 4 exponent
classes, not all exponents. This is an exact residue proportion, not a
probabilistic assertion about the unresolved orbits.

The residual exponent classes after these two repairs are D=5 mod 8
and D=25 mod 32. Earlier merger guards such as D=5 mod 64 still apply
inside them. No branch is discarded because it is a thin progression.

## The original-clock inequality

Let K=v2(z+1), v=(z+1)/2^K, E=3^K v-1, and b=v2(E).
The first subsequent complete odd/even run ends at time 4+K+b.
Because z<2n, K<=h+1, and
E+1<=3^(h+1)<2^(2h+2), we have b<=2h+1. Therefore

    4+K+b <= 3h+6 <= 2h^2,    h>=3.                   (O1)

At the endpoint y=E/2^a, 1<=a<=b, let p be its ACTUAL halted incoming
unit-root depth and a_0=A(y). An exact original-source test is

    a_0<n  iff
    2^p [3^K(27n+35)+2^(K+4)(2^a-1)]
       < 3^p 2^(K+a+4)(n+1).                         (O2)

This follows from a_0+1=(2/3)^p(y+1), with no relaxed source cone.
When O2 holds, O1 puts this smaller-unit merger within the original window.
It is not established that some endpoint satisfies O2. For example
D=13 and D=21 do not. Clock room within one return is proved; payment
there is false in general.

## Infinite retracing domains

For every K>=2 choose v_0=1 for odd K, v_0=3 for even K, and take a
positive integer R solving

    81^R = 2^(K+3)*v_0-31 mod 2^(K+5),
    D=4R-3>0.                                       (O3)

Such R exists because 81 generates the subgroup 1 mod 16 modulo
2^(K+5): LTE gives v2(81^r-1)=4+v2(r), hence its order is exactly
2^(K+1), the subgroup size. One can add that period to ensure D>0.
Thus O3 gives an infinite positive exponent progression for each K.
For its single actual n,z above, z+1=2^K v with
v=v_0 mod 4, so K is exact and

    v2(3^K v-1)=1.

The same exponent, not independent residues, has realized both the
new odd run and its one-halving image. Put y=(3^K v-1)/2. Then
v3(y-1)=1 for K>=2, while z=1 mod 3 and v is a ternary unit. The
one-loop expansion used by B is

    Z=1+4(y-1)/3,  Z+1=2*3^(K-1)*v.

Its exact incoming odd-root depth is K-1 and A(Z)=2^K v-1=z.
Also A(y)=y and y>z>n. Therefore

    B(y)=z>n.                                       (O4)

Every interior point of the odd run from z has incoming root z and
is 2 mod 3, so the loop option is unavailable there. Consequently B
finds no smaller head throughout this entire second run. Together
with the retained first-four-step equality this rules out B payment
by time K+5 on these progressions. K is unbounded. This is not a
failure of the full window: K+5 still satisfies O1 and can be far below
2h^2. Other heads and later endpoints are not excluded by O4.


## Definitions and verification standing

A is the smallest halted incoming odd unit root from
[[theory/models_computation/L12009_incoming_odd_root_coordinates/_index|the native root construction]].
For unit y>1, B(y) is the minimum of A(y) and A(1+4^d u) when 1+4^d u
is a unit, where d=v3(y-1), u=(y-1)/3^d and y=1 mod 3; otherwise B=A.
This is the [[theory/models_computation/L12012_growing_loop_heads/_index|one-loop head]],
not the unrestricted minimum over all incoming words.
The initial no-smaller-head statement uses the same direct formulas:
B(n)=n, the first three odd images have incoming root n and are 2 mod 3,
and B(z)=n. Thus the retracing conclusion includes every time through K+5.

The proof is author-recorded, with no independent examination, Lean
construction or imported external theorem. The elementary order formula
follows by successive squaring, or LTE. The exact finite tests are linked
from the claim card; neither the tests nor the one-return bound proves
coverage through an unbounded number of later returns.
