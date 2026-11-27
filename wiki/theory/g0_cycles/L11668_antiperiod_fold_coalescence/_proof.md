---
name: theory/g0_cycles/L11668_antiperiod_fold_coalescence/_proof
desc: "Literal state rows, full conductor, primitive cuts and two coalescing seeds for the antiperiod language."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11668_antiperiod_fold_coalescence/_proof

***

## Convention and admission

For a positive exponent word W of length K, total A and prefix sums P_i,
write C(W)=sum_i 3^(K-1-i)2^P_i and D(W)=2^A-3^K. Its branch composition
at forcing d is (3^K X+dC(W))/2^A. When D>0 its positive rational fixed
point is C(W)/D, and the conductor is q(W)=D/gcd(D,C(W)).

The identity 2^e C(rot W)=3C(W)+D preserves the reduced denominator at
every rotation, since D is odd and prime to 3. All carries are odd. Thus
the whole orbit at positive odd forcing d is integral exactly when q|d;
each prescribed exponent is then the exact valuation of 3X+d. These
facts justify literal orbit statements rather than symbolic ones alone.

## State certificate

A state (a,b,c) means 2^a X-2^b Y=cd, normalized by min(a,b)=0.
Under the two letters e,f its next state is

    tau=min(a+e,b+f),
    (a+e-tau,b+f-tau,(3c+2^a-2^b)/2^tau).

The entrance is

    (0,0,2) --1/5--> (0,4,3)
            --1/1--> (0,4,-3)
            --3/1--> (0,2,-3).

At this base the following closed path reads exactly P_j/Q_j:

| State | Letters | Next state | Repetitions |
| --- | --- | --- | --- |
| (0,2,-3) | 2/2 | (0,2,-3) | u_j |
| (0,2,-3) | 2/3 | (0,3,-3) | 1 |
| (0,3,-3) | 5/1 | (1,0,-1) | 1 |
| (1,0,-1) | 1/1 | (1,0,-1) | v_j |
| (1,0,-1) | 4/1 | (4,0,-1) | 1 |
| (4,0,-1) | 1/2 | (3,0,3) | 1 |
| (3,0,3) | 1/5 | (0,1,1) | 1 |
| (0,1,1) | 1/1 | (0,1,1) | w_j |
| (0,1,1) | 1/3 | (0,3,1) | 1 |
| (0,3,1) | 2/1 | (0,2,-1) | 1 |
| (0,2,-1) | 1/1 | (0,2,-3) | 1 |

Every row follows by substitution in the state formula. These closed
loops also occur in the
[[theory/g0_cycles/L11662_signed_carry_language_descent/_index|signed-language construction]];
its maximum theorem is not used here. Any finite list of the loops can
be inserted. The exit is

    (0,2,-3) --2/1--> (0,1,-3)
              --1/1--> (0,1,-5)
              --3/2--> (0,0,-2).

The counts in the statement follow by adding letters. If X-Y=2d at
entry, the final difference is -2d. Affine composition therefore gives
C(V)-C(U)=2(2^R+3^t)=2E, as an exact integer identity.

## Full conductor and original primitive period

Put N=C(U)+2^(R+1). Then

    C(S)=3^t C(U)+2^R C(V)=EN,
    D(S)=HE,
    x_0=N/H,  x_t=x_0-2.

Moreover C(U)+C(V)=2(N-H), and H is odd. Consequently

    q(S)=H/gcd(H,N)=H/gcd(H,C(U)+C(V)).

This cancels the entire E factor, including prime powers. It leaves the
whole H factor explicit.

At every intermediate point of the paired path, including loop joins,
(a,b)!=(0,0). The difference a-b is the difference between the two
prefix clocks. The length-t segment of S beginning at an interior cut i
has clock R exactly when those prefix clocks agree. Hence only cuts 0
and t have equal half clocks.

If S were a k-fold repeat, k>=2, translating cut 0 by the smaller period
would give at least k such cuts. Thus k=2 is the only possibility. But
then U=V, contradicting C(V)-C(U)=2E. S is therefore primitive. A proper
return of its literal orbit would also repeat its exact exponent word,
so the actual original period is 2t.

## The half fold coalesces

At any admitting forcing the prefix 113 gives

    X_0=55d mod 64.

Indeed (27X_0+19d)/32 is odd, giving this congruence. Since X_t=X_0-2d,
the odd folded seed is Z=(X_0-d)/2. Its exact orbit starts

    Z -> (3X_0-d)/4 -> (9X_0+d)/16
      -> (27X_0+19d)/32=X_3,

with valuations 1,2,1, respectively. Each follows from X_0=55d mod 64.
The same congruence gives v_2(X_0-d)=1. Because
C(U)+C(V)=2(N-H) and X_0=dN/H with d,H odd, it follows that
v_2(C(U)+C(V))=2.

If c=(C(U)+C(V))/4 were a carry at counts (t,R), its fixed point c/H
would equal Z/d. At native forcing d=q(S), Z is integral and the word
would give a literal periodic orbit of period dividing t. Instead its
orbit joins the primitive period-2t source. Determinism excludes both
possibilities holding simultaneously. The only other equal-half cut
swaps U,V and has the same fold, so all eligible folds fail.

## A second coalescing seed

If u_1=0, the source prefix is 11325. Its first four steps give
X_4=(81X_0+89d)/128. Since its next exponent is 5,
v_2(X_4-d)=2. Consequently

    J=(27X_0-13d)/512

is an odd integer and X_4=d+12J. It is positive because x_0=x_t+2>2.
The paired state after four steps is (0,3,-3), whence

    Y_4=(X_4+3d)/8=(3J+d)/2,

where Y_i=X_(t+i). As Y_4 is odd, T_d(J)=Y_4 has exact exponent 1.
The cyclic predecessor is Y_3=(27X_0+115d)/128. Equality J=Y_3 would
give 81X_0=-473d, impossible for positive X_0,d. Therefore J is outside
the source cycle and has exactly one transient step. In particular it
cannot be a half-period target even if the source admitted unit forcing.

## Unbounded period and normalized minimum with bounded runs

Choose loops only of types (0,0,4) and (0,0,8), with m loops and p of
the first type, in any order. Then t=16m-4p+6 and R=25m-4p+11. Every
run of 2s has length one and runs of 1s have bounded length.

Set a=4 log(3/2), b=16 log 3-25 log 2, c=11 log 2-6 log 3.
Then Lambda=R log 2-t log 3=-bm+ap+c. Here 0<b/a<1 and b/a is
irrational: a rational relation would give a rational relation between
log 2 and log 3, whose exponentiation contradicts prime factorization.
The dense irrational rotation, with p=ceil((bm-c)/a), gives m tending
to infinity and Lambda tending to zero from above; eventually 0<=p<=m.

For every rotation of a positive K-letter word, C>=3^K-2^K because
its prefix sums are at least their indices. Therefore

    min x_i >= [1-(2/3)^(2t)]/[exp(2Lambda)-1] -> infinity.

Primitivity was already proved for every list. This establishes the
unbounded rational scale, not unit admission. Both positive integer
forcing and the factor H are retained in the
[[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|remaining ordinary-source problem]].

## Verification scope

This is an author-recorded argument. The executable evidence checks the
integer state rows, exact full conductors, every half cut, literal seeds,
and the bounded-run control of period 31202. The infinite irrational
rotation and primitive-period arguments are mathematical proofs, not
inferences from that finite replay.
