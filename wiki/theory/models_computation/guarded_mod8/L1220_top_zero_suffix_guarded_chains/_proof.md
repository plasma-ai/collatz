---
name: theory/models_computation/guarded_mod8/L1220_top_zero_suffix_guarded_chains/_proof
desc: "Changing the rational wall freezes a suffix cost while pumping the leading zero run. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/guarded_mod8/L1220_top_zero_suffix_guarded_chains/_proof

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

## Guarded arithmetic of the rational family

For a cyclically 111-free parity block sigma of length m with k ones,
write its shortcut affine map as (a n+b)/2^m, a=3^k, and put
D=a-2^m>0. Its unique 2-adic fixed point is p=-b/D. The parity
coding of a block is the single residue -a^(-1)b modulo 2^m,
which equals p modulo 2^m; applying each prefix therefore gives
the stipulated parities at p. Repeating the block gives them at
arbitrarily high precision. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

For 0=B_0<...<B_L, s>=m+7 and odd z divisible by 3 with
2^(s+m B_L) z=b modulo D, set

    n_j=(a^B_j 2^(s+m(B_L-B_j)) z-b)/D.             (RW)

Here gcd(6,D)=1 for the specific walls used below, so CRT supplies z.
Since a=2^m modulo D, every n_j is an integer. The same formula for
each integer block index between B_j and B_(j+1) proves that the
actual map repeats sigma on each segment. At each block start the
number agrees with p in at least s low bits; after any block prefix
at least seven remain. The next seven parities contain no 111,
which is exactly avoidance of E4. A unit modulo 3 stays a unit
under every shortcut step: odd images are 2 modulo 3 and division
by 2 preserves units. In the stated walls the endpoints are 1
modulo 3. Increasing the source makes every point exceed H,
since the minimum within one block is at least its start divided
by 2^m, and successive block starts increase. Thus all points are
finite positive integers in Omega_H. The rational p only selects
their finite low residues; it is not used as a positive orbit.

### Define the proposed suffix first test precisely

Let J(n) be the number of consecutive ones immediately before terminal
011 in bin(n), with J=0 if that terminal pattern is absent. This is
the long wall suffix: on 2^S q-5 with q odd, J=S-3. Define

    Y(n) = 2^z(n) + P(J(n)),

where z is the zero run after the leading 1, and P is a fixed
polynomial; the tested case is P(X)=X^2. Our constructed numerals
are not powers of two, so their z is unambiguous. This definition
specifies which suffix counter is being tested.

### Rational-wall repair: PROVED

Use sigma=(110)^5 10. Its affine map and fixed point are

    F(n)=(a n+b)/2^m,
    a=177147, b=426983, m=17, D=a-2^m=46075,
    p=-b/D.

For integers 0=B_0<...<B_L, choose s>=64 and an odd z divisible by 3
satisfying 2^(s+m B_L) z=b modulo D. Define

    n_j=(a^B_j 2^(s+m(B_L-B_j)) z-b)/D.       (RW)

Every numerator is divisible by D since a=2^m modulo D. All endpoints
have low s bits equal to p, and are positive units modulo 3 when z
is sufficiently large. The same formula for every intermediate block
index proves that segment j consists of B_(j+1)-B_j copies of sigma.
The cyclic word is 111-free. Its low m+7 parity bits verify the E4
condition throughout a block; s=64 is more than enough. All points can
exceed any H by increasing z. This is an integer construction, not a
rational orbit being substituted for one.

The low 64 bits of p give J=13, so J(n_j)=13 for every j, regardless
of future alignment gaps. Thus the suffix polynomial is a constant
P(13), and the earlier circular comparison with a shrinking -5 tail
does not occur.

To obtain arbitrarily many increases, let h be the multiplicative
order of 2^m modulo D. Fix odd z=0 modulo 3 satisfying 2^s z=b
modulo D, and take all B_j multiples of h. This makes (RW) integral
for every final B_L. The rotation with step h log_2 a is irrational.
It visits the interior of every leading-digit cylinder infinitely
often. Choose the B_j successively so that z(n_j) strictly increases;
the fixed subtraction b/D cannot alter an interior cylinder once the
number is sufficiently large. Hence Y(n_0)<...<Y(n_L) for every
required L, and PA rules out a finite upper reset.

The finite evidence retains exact B_j and z as inputs, and checks
all displayed patterns and identities using integers. The indices can
be found by leading-digit alignment, but replay needs no floating point. Its exact result is:

    B_j = 0,25,87,607,1960,4192,37175
    z(n_j) = 2,4,6,8,10,12,14
    J(n_j) = 13 at all seven endpoints
    Y_top+J^2 = 173,185,233,425,1193,4265,16553.

The initial integer has 632245 bits. All 631975 shortcut steps are
covered by the exact block identity and the common guarded residue;
the program additionally replays a complete block at each selected
endpoint. It does not claim to have iterated all 631975 steps.

### Remaining shallow gap

This settles the named additive polynomial-suffix first test, not all
one-sided shallow automata. A general suffix can have polynomial
growth on every proposed rational tail, and a different accepted path
can have a larger suffix degree than the pumped path. Then a leading
coefficient and degree comparison is still required. Merely increasing
the leading heavy window does not prove it. Equidistribution alone gives no waiting-gap asymptotic of order 2^k;
only existence is used here.
