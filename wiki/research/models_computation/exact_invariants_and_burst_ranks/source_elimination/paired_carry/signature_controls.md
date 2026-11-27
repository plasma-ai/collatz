---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_carry/signature_controls
title: "Signature crossings and terminal-head membership"
desc: "Exact all-phase controls and a finite prime-valuation test eliminate unjustified crossing and terminal-clock shortcuts."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T19:45:00Z
---

# Signature crossings and terminal-head membership

***

These are author-recorded calculations. Their finite phase tables
and prime-exponent equations are reproduced by the shared evidence.
The 3x-1 crossing example has a lower head on a different nonterminal
cycle; it refutes crossing alone. The stronger
[[theory/models_computation/source_elimination/L12884_moving_center_rank_failure/_index|moving-center control]]
has an actually terminating smaller original.

## Sign crossings on ordinary 3x+1 inputs
Use the ordinary pair `(X,Y)=(5,2)`, described by `u=4,lambda=1/4`.
Freeze the source and advance the native head. The fixed source root is
zero. After the first E step the head is 1 and its root is 4. Repeated OE
cycles give

    head at 1: r_Y=4;
    head at 2: r_Y=4-(16/3)*(4/3)^k,  k>=0.

The latter is negative and never zero; roots therefore alternate across
the source root indefinitely with no further collision. This is a fully
ordinary example, with paid original 2<5. It refutes sign crossing alone,
not a fair policy requiring both clocks to advance. The source could of
course be advanced to a valid closure.

## Fair crossings approaching zero: exact 3x-1 control

Take source 17 and lower head 5 for the shortcut 3x-1 map. These lie on
disjoint ordinary positive cycles:

    17,25,37,55,82,41,61,91,136,68,34;
    5,7,10.

Here `u=16`, `lambda=1/4`, and the reciprocal slopes over complete cycles
are `a=2048/2187` and `b=8/9`. At full-cycle clocks `11k` and `3l`,

    r_X=16*(1-a^k),  r_Y=16*(1-b^l).

Equality requires `11k=3l` and `7k=2l`, hence k=l=0. After leaving this
initial equality, repeatedly advance whichever full-cycle signature is
smaller. Both clocks advance without bound and the sign changes infinitely
often: a last sign change would leave one fixed signature below 16 while
the other increasing sequence eventually passes it. Both signatures tend
to 16, so their difference tends to zero, but they never meet again.

This is a native fair crossing schedule with ordinary integer inputs,
source price 17, and lower original 5. Denominators grow with the cycles;
small real separation supplies no discrete hit.

The complete all-prefix classification is also exact. Write each
signature as `u-H_i*a^k` or `u-J_j*b^l`. The source phase coefficients are

    H_i = 16                    for i=0,1,2,3,4,
          1280/81              for i=5,6,7,8,
          34304/2187           for i=9,
          11264/729            for i=10.

Every head phase has `J_j=16`, j=0,1,2. The last three source coefficient
types have, relative to 16, the respective prime factors 5, 67, and 11
outside {2,3}; they cannot match any head phase. The first type reduces
to the two exponent equations above. Therefore every all-clock signature
collision has source clock in 0..4 and head clock in 0..2, with root 0.
All those source endpoints are at least 17. No decreasing collision or
actual merger is available, exactly as the control requires.

## Exact all-prefix 5x+1 control

For source 13 and lower original 3, put `u=12,lambda=1/6`. Their native
cycles are

    13,33,83,208,104,52,26;
    3,8,4,2,1.

Over complete cycles, reciprocal slopes multiply by `128/125` and
`32/25`. At full-cycle clocks `7k,5l`, the signatures are

    12-12*(128/125)^k,  12-12*(32/25)^l.

Equality requires `7k=5l` and `3k=2l`, so only k=l=0. Alternately
advancing the larger signature's next whole cycle produces indefinitely
many crossings, without a whole-cycle collision.

For all prefixes, the source and head phase coefficients are

    H = (12,64/5,328/25,1656/125,1648/125,1632/125,64/5),
    J = (12,84/5,72/5,48/5,0).

A collision at phase i,j and cycle counts k,l is

    H_i*(128/125)^k = J_j*(32/25)^l.

Prime support outside {2,5} excludes every pair except source phase 0
with head phases 0 or 3. The former gives k=l=0. For the latter,

    7k=2+5l,  3k=1+2l,

so k=l=1. Thus the entire all-clock intersection is exactly

    clocks (0,0), root 0, source/head 13/3;
    clocks (7,8), root -36/125, source/head 13/2.

The second collision changes the ratio to 1/12 but leaves the source
displacement at 12. It cannot be accepted as source decrease. The source
cycle minimum is 13, and the two orbits are disjoint.

## What ordinary integrality must contribute

Positive rational 3x+1 inputs with odd denominators already defeat a
universal signature-hit claim. The native cycles through `19/5` and
`211/13` have words OOOEE and OOOOOEEE and reciprocal cycle multipliers
`32/27` and `256/243`. Set `u=14/5,lambda=495/91`; the two phase-zero
signatures are

    u-u*(32/27)^k,  u-u*(256/243)^l.

The exponent equations are `5k=8l,3k=5l`, so only k=l=0. The finite
phase calculation in `evidence/util/signature_controls.py` proves that this is their only all-prefix
signature intersection: every other phase ratio has a nontrivial prime
part outside {2,3}. That check enumerates 5x8 phase pairs and then solves
their integer exponent equations exactly; it is not a bounded clock
search. Swapping the orientation also gives a smaller rational head.

These are not ordinary integer counterexamples and do not refute C. They
show that positivity, native 2-adic parity, two free clocks and exact
signature arithmetic do not on their own use the indispensable ordinary
integer hypothesis. A theorem on the original actual source must identify
that use. In particular, no source-decrease theorem can follow only from
the prime-power denominators of the signatures.

## A terminal paid head gives a repaired exact membership test

Suppose the lower ordinary head has a terminating certificate, permitted
by strong induction, and at its first endpoint 1 its reciprocal slope is
q_H. Fix the actual parameter z. On its terminal OE cycles the head has

    at 1: root z;
    at 2: root z-(2/3)*q_H*(4/3)^k,  k>=0.

For a source prefix endpoint X_s with reciprocal slope q_s, the equality
test is therefore exactly

    X_s=1,
    or q_s*(X_s-1)=(2/3)*q_H*(4/3)^k for an integer k>=0.

The second test is a fixed {2,3}-unit membership condition with its
exponent relation, not mere closeness. It can be checked using rational
prime valuations without enumerating head clocks. A source-decrease or
price condition must still be checked separately. This removes one
unbounded head lookup, but it does not prove that the source will ever
visit such a shape. The remaining gap is forcing this visitation or another permitted closure.

The elementary sufficient lattice condition for a crossing proof is:
if the exact separation is known to have denominator d and
`|r_X-r_Y|<1/d`, then it is zero. A bounded denominator together with
separation tending to zero suffices. The controls show that allowing d to
grow without a quantitative compensating estimate invalidates that
argument. The corresponding estimate for an admitted two-sided macro is
not established here.

Freely changing the center does not by itself repair this. Given two
affine maps `az+b` and `cz+d` with a!=c, the center

    gamma=(c*b-a*d)/(c-a)

automatically makes their formal preimages of gamma equal. With an
unrestricted word-dependent rational gamma, recentering is generic
algebra. A useful repair must still supply ordinary source decrease and
a rank surviving changes of center; an unrestricted rational displacement
from gamma is not a nonnegative integer rank.

## Exact terminal fixtures

After division by (2/3)*q_H, the terminal phase-2 test requires that the
positive rational have no prime factor outside {2,3} and valuations
(v2,v3)=(2k,-k) for an integer k>=0. This removes every terminal head
clock at once, but proves no source visitation or source decrease.
Numerical mergers are accepted separately when the source reaches 1 or 2.

For ordinary source 7 and head 4, q_H=8. Source clocks 2,4,6 match
head clock 5 with source values 17,13,10, all above original 7; physical
source descent is available at clock 7. For source 27 and head 3,
q_H=416/9; no phase-2 hit occurs through source clock 80, while physical
descent occurs at clock 59. These finite checks demonstrate why unit
membership and original payment must remain separate predicates.

The ordinary 27/3 pair also obstructs one-sided primitive residual
descent at every block length. After one source O, the state is
(N_c,U,V)=(-2,39,2). At a global source clock s>=1 with a odd
letters, U=13*3^a, V=2^s and
N_c=26*3^a-2^s*(X_s-1), a nonzero even integer: zero would require
the source prefix to map formal input 1 to 1 despite starting OO.
For a head-only continuation with t>=1 and b odd letters,
q_Y/q_X=13*2^(t-1)/3^(b-1). After reduction U stays divisible by
13 while V has only factors 2 and 3. Zero would force 13 to divide
40V, impossible. At t=1 the residual is 12; at t>=2 it is even
because U is even and V odd. Thus neither side alone reaches
|N_c|<2. This is a second exact policy obstruction, not a bad source.
