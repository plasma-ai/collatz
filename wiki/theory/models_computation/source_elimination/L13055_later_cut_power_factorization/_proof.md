---
name: theory/models_computation/source_elimination/L13055_later_cut_power_factorization/_proof
title: "Later-cut factorization with arbitrary odd work — proof"
desc: "A bounded even budget forces every affordable later merger through a complete power-exit fiber; exact banks exclude a fixed long source prefix at26 spare even steps."
tags: []
sources: []
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# Later-cut factorization with arbitrary odd work — proof

***

Verification record: author-recorded, tier 0. The displayed argument and
executable obligations have no independent review or formal verification.

Let N,r,D be integers with N>=1, r>=1 and D>=0. Let T be the
shortcut 3x+1 map, S_N=3^N-1, and let W be the actual
length-r word from S_N, where r>=1. Write a for its odd count. In
shifted coordinates z=x+1,

    T_W(z)=(3^a z+C)/2^r,
    O(z)=3z/2, E(z)=(z+1)/2,
    inverse O(z)=2z/3, inverse E(z)=2z-1.

Here 0<=C<=3^(r-1): an E at position j adds 2^j to C, and
an O triples C, so induction gives this bound. Let D>=0 and

    N>=3D+8r+10.                                             (1)

Suppose an ordinary positive q<2^N reaches T^r(S_N) by a native
word using at most D even letters, with no bound on its odd count
or its length. Then the word has length at least r. Reversing its
last r letters reaches exactly S_M, where

    M=N+a-o,                                                (2)

and o is the odd count in those r letters. Their shifted affine
constant equals C. In particular M>=N-r>=1.

Consequently, for any original price n<2^N, the entire question of
q<n at this later cut with at most D even letters is equivalent to:

    choose o in the complete constant fiber F_r(C), r-o<=D;
    find an original q<n reaching S_(N+a-o)
    with at most D-r+o even letters.                         (3)

Each implication retains the original q and its full clock. (3) does
not select a paying member of the fiber. For the exponential source
family below, its source clock is N+9+r. If a residual bank
word reaches S_M in time ell, the donor clock is ell+r.

## Proof

For every native forward step on a positive integer, its shifted
value multiplies by 3/2 at O and does not increase at E. If an
incoming word has total odd count b, its endpoint Z therefore obeys

    3^N/2^r <= Z <= (3/2)^b*(q+1) <= (3/2)^b*2^N.

Since (3/2)^(2r)>2^r for r>=1, this forces

    b>N-2r.                                                (4)

In particular the incoming word is longer than r under (1).

Run its inverse word from

    Z=(3^(N+a)+C)/2^r

and, in parallel, apply the same rational affine operations to the
comparison value c=C/2^r. After j inverse letters, o_j of them O,
their difference is exactly

    2^(j-r)*3^(N+a-o_j).                                   (5)

For j<=r the difference is 3-adically integral, since N>r.
Actual inverse states are positive integers. Hence all comparison
states through that clock are 3-adically integral as well. The
comparison denominator divides 2^(r-j)*3^o_j. At j=r it has no
dyadic factor, so its 3-adic integrality makes it an ordinary integer
z. The actual state at this clock is

    3^K+z, K=N+a-o_r>=N-r.                                 (6)

Every inverse rule satisfies |z'|+1<=2(|z|+1) over the rationals.
Thus at this first integer clock

    |z|+1 <= C+2^r <= 3^(r-1)+2^r,
    bit_length(|z|)<=2r+2 when z!=0.                        (7)

Assume z!=0. Along a legal integer comparison path it stays
nonzero: 2z-1 cannot vanish at an integer, and 2z/3 can vanish
only at zero. At E its absolute value grows by at most 3; at O
it is multiplied by 2/3. Consequently, after e<=D even letters
and k odd letters,

    1 <= |z_final| <= 3^D*(2/3)^k*|z|.

Writing B=bit_length(|z|), and using 3<(3/2)^3 and
2<(3/2)^2, gives

    k<3D+2B<=3D+4r+4.                                    (8)

This comparison cannot stop being an integer comparison by silently
using an actual-only O. Before the K-th further O, the difference
in (6) is still an integer multiple of 3, so the next actual O is
legal if and only if the comparison O is legal. Condition (1)
makes K>=3D+4r+4. Reaching that K-th O would already violate (8).
Thus the comparison remains native for the whole incoming word,
and its total odd count is

    b<r+3D+4r+4=3D+5r+4.

This contradicts (4) and (1). Therefore z=0. Equation (6) then
gives shifted actual state 3^M and hence actual state S_M, with
M as in (2). Reversing the r-letter prefix back to the meeting,
the equality 3^(M+o)=3^(N+a) forces its affine constant to be C.

Conversely, take a word V in F_r(C), with odd count o. At shifted
input 3^(N+a-o), its final numerator equals the numerator of W at
3^N, so the endpoint is the same integer. Final binary integrality
forces each prefix to be integral and native; a first nonintegral
dyadic denominator cannot be repaired by either forward rule.
The input is positive. Any native incoming word to this S_M then
concatenates with V, at the even budget in (3). This proves the
claimed equivalence.

## Relation to the held tools and limits

The complete support F_r(C), its possible holes, and its unique word
at each odd count are held in L5281. The new argument justifies using
that support as a *complete* later-cut reduction under (1), including
arbitrary long odd work and nonpower original donors.
It does not rely on the selected-pair affine bound L13048 or on
L13052's short post-burst tails. A donor may have a tail of order N.

For the present original, put D=(r-a)+B_extra. Then the residual
budget at shift s=a-o is B_extra-s. A positive shift is allowed,
but it consumes that much of the spare even budget and its bank
must still pay the old n. It is unsound to price it at 2^(N+s).

This does not imply that any fixed D, any bounded r, or any chosen
subset of the fiber suffices. The whole-original supplier remains
open. No assertion is made for arbitrary rational or 2-adic q:
ordinary integer comparison states and the lower bound |z|>=1
are used in (8). For 3x-1 and 5x+1 the shifted odd inverse has
a nonzero additive constant, so zero is not the same absorbing
comparison state and this proof does not transfer as written.

## Executable checks

The factorization evidence exhausts 96 literal panels with r=1,...,8,
D=0,...,5 and N=3D+8r+10 or the next integer. All 13,406 visited
inverse states and all 170 paying endpoints obey the factorization.
These are checks of the written proof, not a finite extrapolation.

The same script obtains a complete fiber by decoding one possible
word for each o=0,...,r, at the positive S_(N+a-o), and checking
its whole affine constant. L5281's uniqueness proves completeness.
It agrees with the independent recurrence at r=8,16,32,64. This
quadratic decoder tests one possible word at each odd count; a capped
recurrence is never used as a complete fiber.

## Consequence for the unchanged long-delay original

Put P=243*2^3940, A=3^P, h=3500, H=2^3501, and

    u=3^2479*(A-1)/2^3942 modulo H,
    t0=(-3+2^3500)*u^(-1) modulo H, 0<=t0<H,
    t=t0+H*((8-t0)*H^(-1) modulo 9),
    Delta=P*t, N=527+Delta, n=(512*2^N-1129)/729.

The inverses exist: u is odd and H is prime to 9. The binary valuation
identity v2(v(t)-v(s))=v2(t-s), with
v(t)=3^2479*(A^t-1)/2^3942, follows directly from v2(A-1)=3942.
For binary precision at most 3942 the binomial terms after the linear
term vanish, so v(t)=u*t modulo H. This proves t>0, t=8 modulo 9
and v2(v(t)+3)=3500. All modular powers are computed without
expanding A. The original n is positive odd, n<2^N, and
n>2^(N-1)-1. The native word U=OOOOEOOOEE has affine data
(2187,2363,1024) and reaches 3*2^(N-1)-1 from n; its next N-1
O letters reach S_N at full source clock N+9. U has exactly three
E letters. The complete native constant fibers at
r=541 and r=7500 have exactly the shifts

    s=a-o in {0,1,14,15,16,17,24,25,32,33}.                 (9)

The shift support is monotone under the actual forward source path.
Append its next native letter to both equal-constant words: their
constants remain equal, their odd counts change by the same amount,
and the shift is unchanged. Thus the equality of the supports at
541 and 7500 alone proves (9) at every intervening source cut, including r=7443,7444,7450.
The interior supports follow from monotonicity.
The default evidence uses the two endpoint decodings.

The independent price-bank evidence tests *every* s=0,...,29,
not just (9). With M=N+s, it compiles the complete inverse bank at
S_M using at most 29-s E letters, keeping price q<n. All 30
panels complete and all are empty of payers; together they visit
6,521,490 states. There is no odd-length or source-reserve cutoff.

For any actual later cut, put D=(r-a)+29 and suppose (1) holds.
Every paying factor in (3) would have s<=29. The complete panels
exclude all nonnegative s. Thus a payer at that budget would force
s<0 in its constant fiber, and the cheaper pure power
2^(N+s)-1 would already pay at that cut. Conversely such a
negative shift supplies that pure-power payer within the budget.
This conclusion holds for every r satisfying (1). It does not bound the even excess needed by
other donors.

At r=7500 the source has a=5476 and r-a=2024. Formula (9) contains
no negative shift. Therefore **no q<n reaches this actual cut with
at most 2053 E letters**, even when arbitrary odd work is allowed.
The source n itself reaches this cut with 3+2024=2027 E letters.
Thus n is the exact minimum among all positive originals reaching
this cut within the 2053-E budget.

It also excludes every earlier actual source meeting of the same
n whose donor uses at most 26 more E letters than the source has
used by that meeting. Append the remaining actual source path to
such a hypothetical merger: its even count at the last cut would
be at most 2027+26=2053. This includes the long initial odd burst
and the first shadow exit. The last source clock is N+7509.

The already paid calibration t*=7429+2^2048 is retained separately.
At r=7359 its complete fiber includes shift -1 with odd counts
3644 and 3645, recovering full clocks N+7368 and N+7358 and
the original donor 2^(N-1)-1. The calibration evidence checks this
and replays all four stipulated positive control cycles.

## Completeness of the finite price banks

Starting from shifted S_M+1=3^M, extract an arbitrary initial O run,
leaving 2^(M-m)*3^m. Before crossing the remaining ternary reserve, after
R E letters and u further O letters, the shifted state is

    2^(M+R-d)*3^d-H, d=m-u>=0, 0<=H<2^R.

An E gives J=2H+1. Uncrossed O interruptions b=0,...,v3(J) give
H'=2^b*J/3^b. A first crossing forces d=v3(J)=a. Writing J=3^a*C,
the excess odd length v is bounded exactly by

    v3(2^(M+R)-2^a*C),

and every interruption gives the genuine shifted state

    (2^(M+R+v)-2^(a+v)*C)/3^v.

Uncrossed states cannot pay: their shifted value is at least
2^(M+R)-(2^R-1)>2^M, while the old n<2^N<=2^M. After crossing,
keep the exact state (2^(M+b)+B)/3^k, every legal O interruption,
and every E. An unshifted multiple of 3 that has not paid has only
growing E descendants and can be discarded. Equal uncrossed H at the
same E count is represented by its least consumed u; this covers all
remaining d and even preserves the full donor clock.

This covers all initial reserves, all separated E blocks and all O lengths
at a fixed E budget. It is finite because the actual valuations
are finite, and any precision exhaustion is an error, not a negative answer.
The independent literal inverse trees at N=41 and 527 agree through six
E letters, including 20 paying endpoints in the latter panel. The compiler also admits the known ternary payer.


For M=N+s the final shifted state is (2^(M+b)+B)/3^k. Its exact
old-price numerator is

    729*3^k*(n-q)
      =(512*3^k-729*2^(s+b))*2^N-400*3^k-729*B.

Every comparison uses this numerator. A fixed integer bit-length bound
justifies leading-term dominance at this specified enormous N; no
floating-point sign is used. The required panels must finish their
declared layers and have no payer. Any state or precision limit before
completion fails the evidence. No optional larger search or saved output
is a premise for the finite exclusions.
