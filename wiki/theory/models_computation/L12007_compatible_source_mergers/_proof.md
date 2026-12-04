---
name: theory/models_computation/L12007_compatible_source_mergers/_proof
title: "Compatible lower-source merger domains: proof"
desc: "One literal shared endpoint transfers earlier certificates; explicit infinite domains move past the initial odd run."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Compatible lower-source merger domains: proof

***

Let T be the shortcut map halted at 1, h=bitlen, and use
the source-order dictionaries and window w of
[[theory/models_computation/L12006_source_ordered_natural_reserve/_index|L12006]].

Suppose all units a<n are already certified. If two actual halted
prefixes satisfy

```text
T^j(n)=T^k(a),  1<=a<n,  3 does not divide a,  j<=w(n),
```

then n is certified. Indeed the entire future of a was entered by
stage a. The forward prefix of n therefore meets an earlier entered
vertex by time j. If it first drops below n, that earlier unit is
already entered too. At j=0 the earlier certificate has entered n
itself. No bound on k is necessary once a's certificate is supplied.

For forward and incoming words with affine data (A,C,Q) and (P,D,V),
the required original source is exactly

```text
a=(V*(A*n+C)-Q*D)/(Q*P).
```

Its integrality, positivity, unit condition, strict inequality a<n,
and both literal word guards must all hold for this same n. This is
the tested repair, not independent realizers for its two endpoints.

Three all-height examples have one-letter incoming head 1. In each row
q is any nonnegative integer; restrict n to units when using unit induction.

| n | Forward word | Earlier unit a | Shared endpoint T(a) |
| --- | --- | --- | --- |
| 487+512q | 111011100 | 463+486q | 695+729q |
| 10151+16384q | 11101101011100 | 8131+13122q | 12197+19683q |
| 1703+2048q | 11101101100 | 1213+1458q | 1820+2187q |

Every a is odd, 1 mod3, positive and strictly below n. The forward
words have fixed binary residue guards with modulus 2^j as displayed.
Their affine coefficients prove the shared-endpoint identities. Every
nonempty forward prefix has A_i>2^i and positive carry, so all its
vertices remain above n. Thus the merger occurs strictly before first
descent, throughout each infinite domain. This is a genuine compatible
induction step, not an all-input payment theorem for K.

For n_D=2*3^D+1 these guards respectively include
D=5 mod64, D=13 mod2048 and D=45 mod256. They repair portions of the
open D=1 mod4 family. They do not exhaust it. The first guard pays
487 after nine steps through a=463 although tau(487)=20.

There is also a longer incoming head on the original Mersenne family:

```text
n=2^k-1, a=(512*n-617)/729,
T(n)=T^10(a), incoming word 1111011100.
```

The incoming affine identity is 1024*T^10(a)=2187*a+2363.
Integrality holds for k=41 mod486; the ancestor is a unit exactly in
the two lifts k=41 or 527 mod1458. In the lift k=1013 mod1458 it is
a nonunit and unit induction does not supply it. These residue statements
follow from the orders of 2 modulo 3^6 and 3^7 (486 and 1458), or
directly from v3(4^m-1)=1+v3(m), and the three explicitly checked lifts.
In the two unit lifts, 1<a<n and the forward prefix of n has length
one. This repairs part of k=5 mod18, the old 110 head's nonunit
exception. The finite head is not an assertion about an infinite
eleven-step block language. Tests at k=41,527,1013,1499,1985,2471
retain the rejected nonunit lift rather than silently accepting it.

## Further compatible domains

For n_D=2*3^D+1:

- If D is even, n_D=3 mod16, its first four bits are 1100, and
  16T^4(n_D)=9n_D+5<n_D*16. Thus tau=kappa=4.
- If D=3 mod4, n_D=23 mod32, its first five bits are 11100, and
  32T^5(n_D)=27n_D+19<n_D*32. Thus tau=kappa=5.
- If D=1 mod4, the first complete core is instead 1110 and
  16z=27n_D+19, so z>n_D. Writing D=4r+1 gives
  z=(81^(r+1)+23)/8. This branch remains open as a uniform
  certificate-cover input.

The first two rows give a valid induction step into a smaller **unit**
source, because units are invariant. They are a real repair on the
backward obstruction family; they do not cover all fresh unit sources.
The remaining row was first-tested at D=1,5,9,13,17,21,33,65;
the measured glides are 7,20,8,21,7,16,7,7, all inside their
stated windows. This finite test does not prove the remaining row.

The missing arithmetic is not a fixed number of further local records.
Indeed for distinct nonnegative r,s, LTE gives

```text
v2(z(r)-z(s))=1+v2(r-s).
```

Thus r modulo 2^(ell-1) bijects to odd z residues modulo 2^ell.
Every finite odd-start parity suffix can occur for some sufficiently
large ordinary exponent r, with its halt guard. By the same parity-cylinder argument, this
does not give one integer for an infinite word. It explains why another
fixed suffix table is not a uniform proof for this moving-exponent row.

## Lower-source transfer in the original creation family -- PROVED

For k=5 mod6, k>=5, put

```text
n=2^k-1, a=(2^(k+3)-13)/9.
```

Then 1<a<n and the literal word 110 maps a to n, since
9a+5=8n. Consequently a completed certificate for a already certifies
n; no separate window test at n is needed. At k=5 this is 27->31.
The first test checks k=5,11,17,23,29,35,95.

The unit qualification matters: a is divisible by 3 precisely for
k=5 mod18. For k=11 or 17 mod18, a is a smaller unit and the
unit-induction hypothesis supplies its certificate. For k=5 mod18,
one cannot assume that a nonunit is entered merely from earlier-unit
coverage. A compatible certificate for a, or a different smaller unit
ancestor, is still needed. This is why the original k=5 guard is explicit.

**OPEN after these repairs:** a source-compatible cover for every unit
which has not already been assigned. In a least failing unit argument,
even n and n=1 mod4 are eliminated by one/two forward steps. An odd
unit n=2 or 8 mod9 has the smaller **unit** predecessor (2n-1)/3,
so it is already assigned. The elementary residual classes are therefore

```text
n=7,19,23,31 mod36,
```

before applying longer actual-source certificates such as the 110
transfer. This congruence restriction is not a solution, and is not
presented as a smaller problem of known difficulty. The tested mechanism
is the growing source-ordered cover, with forward and backward guards;
the unknown all-height cover is the exact failure point.

For completeness, the binary guard in each table row is certified by
replaying its base residue; adding 2^j q preserves all j parity letters.
Its prefix at length i is affine with increment 3^{o_i}2^{j-i}q,
which also proves the all-height assertion. The inequalities in the table
keep every prefix above 1. For the ten-letter Mersenne head,
729a=512n-617 and n=2^k-1 force a modulo 1024 to be 1007;
replaying that residue gives exactly 1111011100. Positivity and its
large starting value exclude an early halt. Thus the affine identity
is accompanied by the required literal parity and halt guards.
