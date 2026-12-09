---
name: theory/models_computation/L9926_finite_successor_local_obstruction/_proof
title: "Finitely many local successor records cannot rank every core: proof"
desc: "Arbitrary nonlinear functions of finitely many actual core heights, reset-machine states and fixed-centre valuations cannot give natural or finite lexicographic descent."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-12-09T08:21:53Z
---

# Finitely many local successor records cannot rank every core: proof

***

Let d>=0 and A be a fixed finite set of integer centres. Write h(x)
for bitlen(x), U for the complete odd/even core map, and q for the
machine of [[theory/models_computation/L9883_local_feature_circulation/_index|L9883]],
whose eight-digit reset sends all states to 41. Define

```text
O_d(m)=((h(U^j(m)),q(2U^j(m)),(v2(U^j(m)+a))_(a in A)))_(0<=j<=d).
```

Use fixed total conventions after the halt and at a zero centre. Suppose
F factors through O_d and is natural-valued, or takes values in a fixed
finite lexicographic tuple of naturals. We prove that it cannot strictly
decrease on every sufficiently large core edge. This includes the
stronger scalar weighted-payment requirement. The underlying integers
U^j(m) themselves and their complete digit/profile data are not included
in O_d. There is no regularity or algebraic restriction on the function
of O_d. The proof constructs every record from one ordinary integer.

**A fixed actual prefix.** Write P=(1^9 0)^d 1. The parity bijection gives
its residue r0 modulo 2^L, L=10d+1. Every sufficiently large integer in
that residue has k=9,a=1 on its first d complete core transitions. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Their
common affine map is

```text
U(x) = (19683*x+19171)/1024 = lambda*x+b,
lambda=19683/1024, b=19171/1024.
```

Choose C>L and extend r0 to a residue r modulo 2^C such that, for every
j<=d and a in A, v2(U^j(r)+a)<C-10j. Such a choice exists once
2^(C-L)>(d+1)|A|. To see this directly, put r=r0+2^L t. Each U^j(r) is an
actual integer and varies with t by 3^(9j)*2^(L-10j)t. For a given centre,
the forbidden divisibility by 2^(C-10j) is either impossible or excludes
one t modulo 2^(C-L). A finite union cannot exclude every extension.
Increase C if needed; all actual large inputs make the centres nonzero.

Thus all the listed valuation records are fixed on this binary residue.
The loss of 10j bits under U^j has been included; preserving C bits at the
source does not preserve C bits at every quotient.

**One joint ternary state.** Put M=3^8 and also impose 2m=-1 mod M.
It is compatible with the binary residue. The actual canonical ternary
word of 2m ends in eight 2s and therefore has state 41. Since k=9,a=1,

```text
2U(x) = 3^9*(x+1)/2^9 - 1 = -1 mod M,
```

so q(2U^j(m))=41 for every j<=d as well. These are consequences of one
source's actual prefixes, not separately selected endpoint states.

**A common height profile.** For each j, U^j(x)=lambda^j x+b_j with fixed
b_j. Among t in (1,2), the finitely many equalities lambda^j*t=2^e cut
the interval into finitely many cells. Choose one open cell J0, a compact
interval I inside it, and an even smaller compact interval I0 in the
interior of I. For all sufficiently large h and normalized mantissa
m/2^(h-1) in J0 away from its endpoints, there are fixed integers c_j with

```text
h(U^j(m)) = h+c_j  (j<=d).
```

This follows from the exact affine formula: b_j/2^(h-1) tends uniformly
to zero. For each large h let R(h) consist of the actual positive integers
with height h, mantissa in I, residue r mod 2^C, and 2m=-1 mod M. R(h) is
nonempty because it is one ordinary CRT residue in an interval whose
length tends to infinity. Every member is an odd ternary unit.

**A finite set of climb lengths returns to I.** The number
alpha=log2(3/2) is irrational, since any rational value would give an
equality between powers of 2 and 3. There exists a finite K such that,
for every positive real x, one of x*(2/3)^s, 0<=s<=K, has normalized
mantissa in I0. This elementary finite-cover fact needs no equidistribution
assumption: pigeonhole multiples of alpha to find a nonzero circular step
delta smaller than the length of the target log interval. Consecutive
multiples of that step, in either circular direction, form a finite
delta-net. The corresponding finite set of nonnegative multiples of
alpha is contained in {0,...,K}*alpha. Translating that net by any starting
phase still meets the target interval. For the first tests below, K is
certified by unions of exact rational intervals, without logarithmic
floating-point arithmetic.

Now take m in R(h), put J=1+ceil(h/2), let b0=13=ceil(log2 M), and set

```text
g_max=J-2C-b0-1,
g=g_max-s, 0<=s<=K,
D=C+g+1,
W=2C+g+1.
```

For large h, every g is at least 8. Preserve the first C binary bits of m.
By the triangular parity bijection, choose the next bits to force the
parity segment

```text
1^g, 0, the first C parity bits of r.
```

This fixes exactly the bits below W. In the next b0 bits choose the unique
lift z in [0,M) that makes the resulting m' satisfy 2m'=-1 mod M. Keep all
bits above W+b0 from m. This is possible because the coefficient 2^W is a
unit modulo M and M<2^b0. All altered bits lie in [C,J). In particular
|m'-m|<2^J, so m' has the same height and, for large h, stays in J0.

Let y=T^D(m'). Its first C parity bits repeat those of r, so y=r mod 2^C.
The preceding 0 and the repeated first parity bit 1 make it an actual
next-core boundary. The g consecutive native odd steps imply 2y=-1 mod M.
No intermediate halt is possible: every path value is at least
m'/2^(C+1), which tends to infinity.

To check the mantissa return rather than assume it, let s_C be the number
of 1s in the initial C-bit parity prefix and write
T^C(x)=(3^s_C*x+c_C)/2^C on that cylinder. Then exactly

```text
y = Lambda_g*m' + (3/2)^g*(c_C+2^C)/2^(C+1) - 1/2,
Lambda_g = 3^s_C/2^(C+1) * (3/2)^g.
```

Uniformly over the finite choices of s,

```text
y/(Lambda_g*m) = 1 + O(2^(J-h)) + O(2^(-h)).
```

The finite phase cover chooses s so that the ideal Lambda_g*m has
mantissa in I0. The displayed error puts the actual y in I for sufficiently
large h. Also h(y)>h because g tends to infinity. Consequently y belongs
to R(h') for a strictly larger h'. All its first d quotient valuations,
q states and height offsets are the same fixed records used to define R.

**The minimum contradiction.** Let Psi(h) be the minimum of F on the
finite nonempty R(h), and choose its minimizer m. The integers m and m'
have exactly the same O_d record, hence F(m')=F(m)=Psi(h). If scalar
payment held on every sufficiently large core, its telescope along the
actual path would give

```text
Psi(h) = F(m') >= F(y)+D >= Psi(h')+D,  h'>h.
```

All intermediate core heights tend to infinity with h, so an eventual
payment assertion suffices. Iteration yields an infinite strict descent
of natural minima, a contradiction. If only strict scalar descent is
assumed, telescoping still gives Psi(h)>Psi(h'), which is enough for the
same contradiction. For a fixed finite lexicographic natural tuple, use
its lexicographic minimum instead. Each actual core edge is strictly
decreasing, so Psi(h)>lex Psi(h'); no scalar time bound is asserted for
this case. The well-foundedness of a fixed finite lexicographic natural
tuple gives the same contradiction.

For a rank on the original unit map, the actual path from 2m to 2U(m)
has length w(m). Thus a putative rank whose even-source readout consists
only of these records would induce the forbidden strict core rank even
without assuming a scalar normalization. Even-input centres reduce to
the listed kind: v2(2x+a) is zero for odd a, and is 1+v2(x+a/2) for even a.
Since a=1 on the constructed core prefixes, the odd-run exits E(x)=2U(x)
are also among the preserved actual records. Adding any fixed number of
these local source/exit records, nonlinear products or guarded pieces
therefore cannot repair the original local-data class.

**First test and limits.** `evidence/util/adjacent_local.py` under the finite-window research owner constructs 27 ordinary
source/insertion/landing triples, at heights 512,768,1024, depths d=1,2,3,
and at the low, high and central positions of the mantissa fibre. It
verifies all composed parities, quotients, valuations, canonical terminal
states, and relative height profiles. Exact rational phase covers use
17,29,53 choices respectively. The minimum argument, not these finite
triples, proves the theorem.

The test also checks F_2 on all 171 complete core edges in these literal
climbs: every edge pays, with minimum margin zero. One height-512 example
has F_2(m)=267300, F_2(m')=393358, F_2(y)=393140 and D=218. Thus F_2
does respond to information that the local record misses. On that same
pair the original Q2 values are 3838095976 and 3714670792, and their
actual successor Q2 values are 4231697022 and 4213622870. They are not
preserved. No claim against the complete adjacent/Q2 class follows.
