---
name: theory/g2_divergence/L4546_shadow_predecessor_odd_surplus/_proof
title: "Shadow-prefix descent requires an odd-count surplus \u2014 argument"
desc: "Every cheaper predecessor meeting 8^N-5 during its initial shadow uses extra odd steps; a ternary residue guard gives a literal example beyond that boundary."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:40:00Z
---

# Shadow-prefix descent requires an odd-count surplus — argument

***

The statement is [[theory/g2_divergence/L4546_shadow_predecessor_odd_surplus/_index|L4546]].

Write T for positive shortcut Collatz, d(x)=v2(x+1), and
u(x)=(x+1)/2^d(x). The input n=8^N-5 has literal prefix (110)^N:
each phase value 9^r 8^(N-r)-5 for r<N is 3 modulo 8, and
T^3(x)=(9x+5)/8 on that cylinder. This proves the phase formula
used below by induction. These are ordinary finite histories; they
are not asserted divergent or globally minimal.

**Proposition.** Let N>=3, n=8^N-5, and let 0<=t<=3N. Suppose a positive
integer z meets the actual input at T^L z=T^t n. If the L-step path
from z uses no more odd steps than the t-step path from n, then

    (u(z),d(z)) >= (u(n),d(n)).                  (P4)

There is no bound on L, on z, or on the choice of inverse word. Thus
every cheaper positive predecessor meeting the input during this shadow
must use a strictly positive surplus of odd steps. This is not an
assertion that such a surplus is unavailable.

It suffices to prove the statement at t=3r, r<=N. For an intermediate
time, append the remaining literal input steps to the next multiple of
three. This adds the same number of odd steps to both paths, preserving
the proposed surplus. At a complete-cycle phase the input is

    x=9^r 8^(N-r)-5.

Let v be a predecessor word of length L and weight s<=2r, with carry c.
Its source is

    z=2^L 3^(2r-s) 8^(N-r) - m,
    m=(5*2^L+c)/3^s.                            (P5)

The first term is an ordinary integer. Hence integrality of z forces m
to be an integer, and the SAME word v is the literal negative orbit
from -m to -5. This is the point at which spending only the existing
2r powers of three makes the negative integer control binding. Write

    d=v2(m-1), r0=ceil(s/2),
    gamma0=2^(L+2-3r0-d) 3^(2r0-s).

The following all-height negative-predecessor lemma replaces the
bounded search used for its first test.

**Negative-predecessor lemma.** For every negative integer -m with a
literal word to -5, gamma0>=1. Equality occurs only for m=5 along the
cycle, or m=9 followed by that cycle. In the latter case the first-hit
word has L=7,s=4,d=3. All other cases have gamma0>=3/2.

Proof. Reflect to the native positive 3x-1 map and stop at the FIRST
visit to 5. Before that visit every odd state is at least 7: the smaller
positive states equal the fixed point 1 or feed it, while 5 has not yet
been visited. For an odd a>=7,

    3a-1 > sqrt(8)*a,

because a^2-6a+1>0. Even steps are exact halvings. Consequently

    2^(L-3s/2) >= m/5,

with strictness when the word has an odd step. If s is even, gamma0 is
a power of two greater than 4/5, so gamma0>=1. If s is odd, gamma0 is
three times a power of two, greater than 12/(5 sqrt(8))>3/4, so it is
at least 3/2. Pure even words satisfy the bound directly.

For equality in the even case, the same inequality forces
m=2^d+1. If m>5, its initial d steps are odd and cannot reach 5, since
those odd steps strictly increase it. They end at 3^d+1. Apply the
sqrt(8) bound to the remaining steps to obtain

    gamma0 >= 4(3^d+1)/(5*2^(3d/2)).

This exceeds one for every d>=4 (already 328/320 at d=4, increasing
thereafter). The only remaining first-hit possibilities are m=5 and
m=9. The latter path is 9,13,19,28,14,7,10,5 and has the stated
counts. Appending the 5,7,10 cycle adds (L,s)=(3,2), leaves gamma0
unchanged, and accounts for every longer path to the same endpoint.
This proves the lemma.

Return to (P5), and set

    B=2^L 3^(2r-s) 8^(N-r),
    gamma=4B/(2^d 8^N)=gamma0*(9/8)^(r-r0).

If gamma is not one, the lemma and this last expression give
gamma>=9/8. The maximum carry of a length-L, weight-s word is
2^(L-s)(3^s-2^s), so

    m/B <= 4/[9^r 8^(N-r)] + 2^(r-3N)
         <= 4/8^N + 1/4^N <= 3/128.            (P6)

The first-hit path from any m>5 has length greater than d. A nonempty
cycle word from 5 also has length greater than d=2. Thus the leading
term B has 2-adic valuation greater than d, and d(z)=d. The sole
exception is the empty word from -5 at r=N; then d(z)=0<2, which only
increases u(z). In all cases d(z)<=d. If gamma>1, therefore,

    u(z) > (8^N/4) gamma*(1-m/B)
         >= (8^N/4)*(9/8)*(125/128)
         > 8^N/4 > u(n).

If gamma=1, the equality classification gives z=n or z=2n+1.
The latter has exactly the same odd part as n and depth three rather
than two. Neither is cheaper. This proves (P4), including arbitrarily
long inverse paths and the original source price.

The bounded positive inverse-tree replay is only a finite check.
The all-length conclusion rests on the negative-predecessor argument
and the uniform carry estimate, not on a search bound.

**Control and limitation.** The proof explicitly uses the native
3x-1 positive cycle as an obstruction; it does not assert that cycle
is divergent or that it disappears. The 9/8 input cycle multiplier,
the integer perturbation in (P5), and the sqrt(8) comparison are
specific. They have not been replaced by a 5x+1 assertion. No theorem about other negative cycles is asserted.
The argument supplies no bound when s>2r: then the perturbation in
(P5) can have a ternary denominator, and the shadow need not be an
ordinary negative integer. That is a real escape from this obstruction.

## A literal surplus operation

For any positive n with d(n)=2 and 81 | 8n+3, define

    W=(8n+3)/81,  a=16W-1=(128n-33)/81.         (P7)

**Proved:** a is positive, has (u(a),d(a))=(W,4), and

    T^8 a=T n,
    W=(8n+3)/81 < (n+1)/4=u(n).

Indeed its literal word is 11110100. The first four odd steps give
8n+2, and 0100 then leads to (3n+1)/2. The inequality is
32n+12<81n+81, valid for every positive n. This is a smaller ORIGINAL
stable order, although a itself can be larger than n. The word uses
five odd steps against the input prefix's one, a surplus of four.
It changes the early parity word, so it also escapes the frozen-prefix
obstruction. No endpoint or lift is being changed.

For n=8^N-5 with N odd, 81 | 8n+3 is equivalent to
N=13 mod18. This follows by checking the nine odd exponent classes;
8 has order 18 modulo 81. Thus (P7) removes an infinite ordinary
subfamily of the opening shadow family. As a small completely explicit
one-even-first-gap example, n=1083 has order (271,2), a=1711 has order
(107,4), and both paths reach 1625 at their indicated clocks. The map
is not a native control commutation: with the same positive integers,
T_-^8(1711)=1621 whereas T_-(1083)=1624; for 5x+1 the endpoints are
4179 and 2708.

The intermediate predecessor with word 0100 to x_1=T(n) is
z=(16*x_1-2)/3=8n+2. The numerator correction is essential.

**Open at the exact missing input.** Neither H2 nor the complete
grand-orbit minimum has been shown to force the congruence in (P7),
or a replacement congruence for another positive, original-price
operation with enough odd surplus. In particular, the other eight
odd classes modulo 18 were not covered by (P7). Its successful guard
cannot be promoted to a source-dependent supplier merely by allowing
an unbounded menu of guards. One must prove that some menu item is
integral and paid for the one fixed ordinary seed.
