---
name: theory/g0_cycles/L2132_near_source_primewise_selector/_refutation
desc: "A complete denominator-1753 witness satisfies the local screen and both prime tests, while an exact minimum bound excludes its entire unit half cell."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T03:11:31Z
---

# theory/g0_cycles/L2132_near_source_primewise_selector/_refutation

***

Take

```text
w=(1,1,1,1,1,1,1,4,1,3,1,4),
t=6, a=10, D=295=5*59, M=d=1753.
```

Its primitive positive rational unit cycle has numerators

```text
2599,4775,8039,12935,20279,31295,
47819,72605,13723,21461,8267,13277
```

over 1753. Substitution verifies the literal transitions and
closure. The values are distinct and the denominator is reduced
at every phase. Their minimum exceeds one. At the displayed cut,

```text
h=(-4,-4,-1,-1,1,1), H=(4,4,1,1,1,1),
alpha=(1,4,1,2,1,1),
S=(51,85,17,27,21,33),
1753U=(-6235,3795,2355,4409,3745,4741),
c=(243,162,864,576,768,512).
```

Every absolute difference exceeds one. The sole crossing in a
half period is at zero. There alpha=1<H=4 and
$3\cdot6235/1753+1=20458/1753<16$. The other half follows by
the twist. All local screen hypotheses are therefore met.
Because d is coprime to 6D, these rational values are also integral
at 2, 3 and every prime dividing D; the literal inverse dyadic
congruences hold. They do not make U an ordinary integer.

There are separate admissible prime solutions:

```text
q=(0,0,0,0,0,0), v=(1,4,1,2,1,1), N(q)=3125,
q=(1,2,0,0,0,1), v=(2,2,1,2,2,1), N(q)=4366=59*74.
```

The first N is divisible by 5 and the second by 59. Their
literal unit targets start at 625/59 and 37/5 respectively;
neither is ordinary. Complete enumeration has 79 admissible lifts,
24 solving the first congruence and four solving the second.
The absence of a common solution follows without relying on those
counts, by excluding the whole half cell as follows.

If a positive ordinary cycle of length six and total exponent ten
has minimum n, then

$$2^{10}=\prod_{i<6}(3+1/y_i)\le(3+1/n)^6.$$

But $19^6=47045881<47775744=2^{10}6^6$. Hence n<6, and the
minimum must be 1,3 or 5. From 1 the six exponents total twelve.
From 3 or 5 the orbit reaches 1 without returning to its start.
None gives the required cell. A q satisfying D|N(q) would give
exactly such a cycle by the strip consumer, a contradiction.

Multiplication by d makes the full source ordinary at forcing d.
Since gcd(d,D)=1, its target test D|dN(q) is still D|N(q).
This also refutes a forcing-covariant version of the screen with
both source coordinates ordinary. At unit forcing, however, every
U has exact denominator 1753. The witness cannot be substituted
for the ordinary unit source in the original selector.

CRT combines unrestricted residues of integers. Here different
legal q solve its two tests, and the constrained word sets have
empty intersection. This refutation neither proves independence
of the source conductors nor prohibits nonlinear use of ordinary
unit U in a compatibility argument.
