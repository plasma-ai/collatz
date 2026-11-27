---
name: theory/g0_cycles/L9044_uniform_tail_balanced_rigidity/_proof
desc: "An unbounded fixed-tail dictionary forces a positive balanced cycle in its coefficient forcing."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9044_uniform_tail_balanced_rigidity/_proof

***

Put k=|P|, a=sum(P), u_n=P 2^n, K_n=k+n, A_n=a+2n,
and D_n=2^A_n-3^K_n. Restrict to sufficiently large admitted n,
so that D_n>0. Use the shortcut map T on rationals of odd denominator: T(x)=x/2 when x
is even in Z_2, and T(x)=(3x+1)/2 when it is odd. A positive literal
exponent word gives its actual rational cycle. Indeed, its rotated odd
numerators satisfy 2^e_i N_(i+1)=3N_i+D, with D odd and N_(i+1) odd.
Thus the exact odd-step valuations are the displayed exponents.

Write N_P=N(P), D_P=2^a-3^k. The source cycle point has the two limits

    x_n=N(u_n)/D_n -> 1                    in the real metric,
    x_n -> x_*=(2^a-N_P)/3^k              in the 2-adic metric.

More precisely,

    x_n-x_*=(1-x_*)2^A_n/D_n.

The factor 1-x_*=(N_P-D_P)/3^k is nonzero: equality would make P a
cycle through ordinary positive 1, whose itinerary is all twos.

Set y_n=lambda x_n+mu, z=lambda x_*+mu, C=lambda(1-x_*), and L=lambda+mu.
Then

    y_n-z=C 2^A_n/D_n,   y_n -> L>0,
    v_2(y_n-z)=A_n+v_2(C).

Each y_n is odd in Z_2, so z is also odd and has odd denominator. Its
non-three denominator divides Q. Choose a fixed integer
c>=max(0,1-v_2(C)), and put h_n=A_n-c. For sufficiently large n, h_n>=0.
The first h_n shortcut parities of z and y_n agree, and their endpoints
also have the same parity, because their initial difference has valuation
at least h_n+1. Let j_n be the number of odd steps in that prefix. Since
only c shortcut steps remain in the full t_n period,

    K_n-c <= j_n <= K_n.

The difference at the prefix endpoint is therefore

    T^h_n(y_n)-T^h_n(z)=C 2^c 3^j_n/D_n -> 0

in the real metric: 3^K_n/D_n is O((3/4)^n). The positive t_n cycle
returns from T^h_n(y_n) to y_n in c shortcut steps. Reversing each of
those steps increases a positive state by at most a factor two, so

    0 < T^h_n(y_n) <= 2^c y_n.

These endpoints are uniformly bounded. After sufficiently many odd
steps, every factor of three in z's denominator has cancelled: an odd
step reduces a nontrivial three-adic denominator by one factor three,
and an even step leaves that exponent unchanged. Since j_n tends to
infinity, T^h_n(z) lies in (1/Q)Z for large n. Its distance from a
positive bounded number tends to zero. Thus these endpoints belong to
a fixed finite set of nonnegative multiples of 1/Q.

Two endpoints coincide, so the fixed orbit of z is eventually periodic.
It cannot reach zero: a zero tail would have only finitely many odd
steps, contradicting j_n>=K_n-c. Its eventual cycle is therefore
positive. The odd frequency of this periodic orbit equals

    lim j_n/h_n = lim (k+n)/(a+2n-c)=1/2.

Consequently its period has A=2K. Multiplication by the odd integer Q
preserves parity and gives a positive integer 3x+Q cycle with the same
counts.

If that cycle is the constant odd state Q, then z eventually lies on
the shortcut cycle {1,2}. Pass to a subsequence where its endpoint phase
and the last c shortcut branch choices of t_n are fixed. There are only
finitely many such choices. Applying that fixed affine branch word to
T^h_n(y_n), and taking the real limit, gives

    L=T_b(1) or T_b(2).

Every branch of T_b has a power of two as denominator. Hence L is
dyadic, as claimed. This argument does not require b to be the actual
itinerary of 1 or 2; it uses its affine formula as a limit of the literal
t_n suffixes.

## The two elementary balanced-cycle classifications

For a positive odd integer 3x+Q cycle,

    2^A=product_i(3+Q/x_i).

If A=2K and all x_i>=Q, every factor is at most four, so equality forces
all x_i=Q. A nonconstant balanced cycle must therefore contain an odd
integer below Q.

For Q=1 no such positive odd integer exists. For Q=5 the only candidates
are 1 and 3. Their exact accelerated orbits are

    1 -> 1                         (exponent 3),
    3 -> 7 -> 13 -> 11 -> 19 -> 31 -> 49 -> 19
                                    (final cycle exponents 1,1,3).

Neither eventual cycle has A=2K. Thus the only balanced cycle for Q=5
is the constant odd state five. These computations are reproduced by the native-orbit evidence; this is a finite classification by the proved minimum
bound, not a search up to an unexplained height.


## Eventual word form


Use the same hypotheses and notation P,lambda,mu,Q. Let z=lambda x_*+mu.
The preceding proof shows that z eventually follows a positive rational balanced cycle;
its reduced forcing divides Q. Let R be its finite odd-step preperiod and
Z the odd-step word of its eventual primitive cycle, |Z|=d,sum(Z)=2d.

For all sufficiently large admitted n, the first A_n-c shortcut parities
of the literal target agree with this single fixed orbit. Strip the fixed
preperiod and as many complete Z periods as possible. At most c plus one
cycle's number of shortcut steps remain. Thus every sufficiently large
target has the form

    R Z^m Q_j,

where Q_j belongs to a finite list of possibly empty suffix words with
positive letters. For any suffix
occurring infinitely often, put h=|R|+|Q_j|-|P|. Counts require

    n=dm+h,
    sum(R)+sum(Q_j)=sum(P)+2h.                          (8)

If y_Z=N(Z)/(4^d-3^d), the two numerator coefficients of that target are

    C4=2^{sum(R)} (3^{|Q_j|}y_Z+N(Q_j)),
    C3=3^{|Q_j|} (N(R)-2^{sum(R)}y_Z).                 (9)

Equality with lambda N(P2^n)+mu D_n on infinitely many m forces the exact
two coefficient equalities

    C4=2^{sum(P)}4^h(lambda+mu),
    C3=3^h[lambda(N(P)-2^{sum(P)})-mu 3^{|P|}].        (10)

Conversely, (8)--(10) give a literal dictionary on that progression for
every admissible m. This is an eventual normal-form theorem; a finite
prefix search is not a completeness theorem for all possible R,Q_j.


## Denominator-five consequence and scope

Suppose lambda=alpha/gamma, mu=beta/gamma, 5 divides gamma but 25 does
not, 5 does not divide alpha, and all other prime factors of gamma are
two or three. For Q=5, the proved dyadic conclusion forces
alpha+beta=0 modulo five. Thus the affine dictionary admits an ordinary
integer only in class one modulo five. If lambda+mu<0, positive targets
cannot occur for arbitrarily large n; if it is zero, the same congruence
already holds. The conclusion uses a fixed map and an unbounded final
two-run with a fixed prefix. It does not rule out source-conditioned
maps, higher powers of five, or ordinary size bounds that truncate the tail.

For comparison the positive 3x+7 cycle 5,11 has balanced word 13 and gives
7N(1^r(13)^m)=6N(1^r2^(2m))-D. Its affine limit is 5/7,
which is not dyadic. The positive 3x+25 cycle 19,41,37,17 gives another
balanced word, 1232. These controls fall outside the uniqueness premise.
The proof uses the same literal rational cycles in the real and 2-adic
metrics. It makes no inference from arbitrary 2-adic or changed-forcing
cycles to an ordinary positive 3x+1 source.
