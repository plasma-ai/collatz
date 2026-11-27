---
name: theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_proof
title: "Proof: Constant-fiber rescheduling and reserve exhaustion"
desc: "Equal affine constants decode smaller literal sources, including a legal suffix when the replacement exhausts its ternary reserve."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:38:36Z
---

# Proof: Constant-fiber rescheduling and reserve exhaustion

Verification record: author-recorded. Exact finite witnesses are
recomputed by the shared guarded-word evidence. No independent review
or formal verification is claimed.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd
n, put kappa(a)=2^v3(a)*a/3^v3(a). Let S be the positive even integers
not divisible by 3. Write R=2^i*w in S, with gcd(w,6)=1. Its canonical
odd head R-1 reaches the first even endpoint Psi(R)=3^i*w-1 by i odd
steps. The unique parent P is the first positive-time return on endpoints
congruent to 2 modulo 6. Its formulas and literal even costs are

    P(R)=(3^i*w+1)/2, c=1, if 3^i*w=3 mod4;
    P(R)=(3^(i-1)*w+1)/2, c=2, if i>=2 and 3^i*w=1 mod4;
    P(R)=kappa((R+2)/4), c=2, if i=1 and w=3 mod4.

The complete inverse children at X=2^i*w are

    B_s(X)=kappa(2X-1), cost1, if X=2 mod3,
      where s=v3(2X-1);
    S_0(X)=kappa(4X-2), cost2;
    S_j(X)=4(3/2)^j X-2, cost2, 1<=j<i.

Thus S_0(X)=4X-2 for X=1 mod3, and S_0(X)=2B_s(X) otherwise.
The complete finite minimum is

    M_d(X)=min(X,min_(Q,c in Child(X),c<=d) M_(d-c)(Q)).

It is the least canonical rank of a literal incoming odd head at Psi(X)
using at most d inverse doublings and any number of legal inverse odd
steps. The referenced parent and minimum theorems supply these interfaces;
the new deductions follow below. All budgets d are nonnegative integers.

Use shifted coordinates a=n+1 and forward letters

E(a)=(a+1)/2,       O(a)=3a/2.

A word W of length L and odd count o has

    W(a)=(3^o a+B_W)/2^L.                                  (19)

Start B=0 and at position j, numbered from zero, update B to B+2^j for
E and to 3B for O. The exact native binary guard is

    a = -B_W 3^(-o) mod 2^L.                               (20)

Final integrality implies every prefix is integral: after the first
nonintegral step its reduced denominator has a factor 2, and either next
operation increases that factor's exponent. Equivalently the final
numerator modulo 2^j is an odd multiple of the prefix numerator. Thus
(20) supplies each actual parity condition. From an integer a>=2, valid
steps remain >=2. This is where formal affine words become positive
integer trajectories.

Let F_L(B) be the set of odd counts of words having that length and
constant, retaining a word for each count. It obeys the exact recurrence

    F_0(0)={0}, F_0(B)={} for B!=0,
    F_L(B)=F_(L-1)(B-2^(L-1))
           union (1+F_(L-1)(B/3)),                         (21)

where the first term requires B>=2^(L-1), and the second 3|B. These
are respectively words ending in E and O. A fixed (L,B,o) has at most
one word: otherwise the common residue (20), realized by a positive
integer, would have two parity histories. Therefore the recurrence need
not choose between two different words at the same odd count.

Two useful exact bounds make (21) practical. If B>0 has binary valuation
t, the word starts with exactly t O's; remove them, divide B by 2^t and
subtract t from L. When B is odd, the word starts with E, and

    2^L-1 <= B <= 3^(L-1).                                 (22)

Indeed the zero-input state after E is 1/2; thereafter both operations
preserve the order bounds, the all-E word minimizes its value, and O
maximizes it after the second position. These are pruning proofs, not
assumptions about typical words. Exhaustive comparison with all words
through length 13 gives 7769 exact constant-fiber checks.

Now let W be the actual word from Psi(R) to Psi(A), R=2^i w and U=3^i w.
If V has the same L and B and has o+delta odd letters, 1<=delta<i, then

    W(U)=V(U/3^delta),
    Q=2^(i-delta)w=R/2^delta<R.                            (23)

The literal meeting words from canonical heads are O^i W and
O^(i-delta) V. They have the same total odd count and even costs
D=L-o and D-delta. Equation (20) proves all guards of V. Consequently
M_(D-delta)(A)<=Q. The original R is never replaced by A in this inequality.

F_L(B) is NOT always an interval of odd counts. Exhaustive enumeration
first finds holes at length 14:

    F_14(24573)={1,2,5,6},
    F_14(24609)={3,4,7,8}.                                 (27)

These exact fibers refute interval compression. Retain all counts and
literal words; no domination among their residual subtrees is asserted.

The boundary delta=i in (23) also works when w>1. The alternative starts
at the even physical head w-1. Remove its initial halving run to get an
odd head h. Its canonical rank is at most (w+1)/2<R, and removing that
run only reduces its even cost. If w=1, such a collision with an actual W
cannot occur: an integral word at shifted input 1 can use only E, whereas
V has i+o>0 odd letters.

For delta>i, the formal starting input is nonintegral. Do not discard V.
Replay it backwards from the actual meeting value with

    Ebar(a)=2a-1,       Obar(a)=2a/3 when 3|a.

If a prefix of V of length r remains, with constant B_rem, after p
inverse O's the exact current shifted value is

    a=(3^(i+o-p)w+B_rem)/2^r.                              (28)

As long as p<i+o, the next inverse O is legal: B_rem is divisible by
3 when that prefix ends in O, and so is the other summand. The current
value is an integer, hence divisible by 3. Every legal inverse step
preserves a>=2. After p=i+o, consume any following inverse E's. A next
inverse O still exists because delta>i; it fails exactly since

    a=(w+B_rem)/2^r,       3|B_rem, 3 does not divide w.      (29)

The suffix already replayed is a literal positive-integer path. Its
direct-cut payment criterion is precisely

    a<R  iff  B_rem < (2^(i+r)-1)w.                         (30)

If a is even its canonical rank is a, because 3 does not divide a.
If a is odd, the odd part h of a-1 has rank at most (a+1)/2<a. Thus
(30) suffices for a smaller canonical payer. Odd-part normalization may
also pay when (30) fails; that case must be tested rather than suppressed.
The decoded suffix contains i+o>=1 odd steps. Therefore its initial
halving run is completed before the meeting; removing that run stays
inside the literal suffix. The even cost is no greater than the inverse
E's already used.

For a fixed W,V,i this gives all sufficiently large positive w satisfying
the native guard. It supplies no eventual improving V. Two tests cross
the actual support holes in (27):

* B=24573, W=EOEEEEEEEEEEEO, V=EEEEOOEOEEOOEE, i=2,
  w=14867, R=59468. The meeting shift is 75. Reverse V consumes four
  O's and five E's, leaving EEEEO, r=5 and B_rem=45. The cut shift is
  466; the literal suffix OEOEEOOEE sends its odd head 465 to 74.
* B=24609, original odd count 4, i=2, w=5495, R=21980. Both
  alternatives with odd counts 7 and 8 stop at shift 688, with r=3,
  B_rem=9 and six O's/five E's consumed.

The originals in these tests also forward-descend. The tests establish
the decoder across support gaps, not new coverage of an unpaid class.

## Controls and scope

All deductions concern literal positive integer trajectories of 3x+1.
The native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain in the evidence as controls. Lower bounds and scoped
families give no universal convergence conclusion for those maps.
For the word decoder, equal-constant algebra also holds with the
opposite sign, so it is native guard coverage that would need to
separate that control. For multiplier 5, the
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|two long words]]
have different constants. The unresolved global coverage is explicit in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|the complete argument]].
