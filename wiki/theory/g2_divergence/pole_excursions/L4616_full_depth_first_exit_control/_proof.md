---
name: theory/g2_divergence/pole_excursions/L4616_full_depth_first_exit_control/_proof
title: "Exact first-exit selection and a conditional source-cost bound \u2014 argument"
desc: "Complete-future witness jumps and the ordinary first-exit price lemma."
tags: []
sources: []
created: 2026-10-27T02:59:36Z
updated: 2026-10-31T21:28:12Z
---

# Exact first-exit selection and a conditional source-cost bound — argument

***

Let $T(x)=x/2$ on even ordinary integers and $T(x)=(3x+1)/2$
on odd ones. Write $P_n(t)=3^{O_n(t)}/2^t$,
$K_n(t)=(T^t(n)+1)/P_n(t)$, $d(x)=v_2(x+1)$, and
$D_n(t)=\max_{u\ge0}(3d(T^{t+u}(n))-2u)$. A bounded full-envelope
subsequence is the H2 condition. Negative rationals with odd denominator
are used only to specify finite binary cylinders; every claimed ordinary
history has fixed positive original sources.

## Exact full-envelope selection, with no skipped exits

There is a useful executable selector which uses the full future and
requires no named-state return. Its correctness is distinct from its
termination.

For an ordinary positive y and any s>=0,

    T^s(y)+1 <= (3/2)^s(y+1),
    3d(T^s(y))-2s <= 3 log2(y+1) + s log2(27/32).

The first inequality follows at both branches; the second uses the
ORDINARY inequality 2^d<=T^s(y)+1. In particular

    D(y) <= 3 log2(y+1).                              (P3)

The complete cutoff follows too: if B=bitlength(y+1), every
s>=13B has a negative score, because 3^39<2^62. Evaluate the first
13B steps and retain an actual maximizing offset j and its depth d.

For a chosen integer threshold W>=0, put h=floor(W/3). If D(y)<=W,
return this cut. Otherwise jump forward j+d-h steps on the SAME actual
output orbit and repeat the complete computation there. No finite jump
bound is claimed.

This skips no possible first exit. Before the witness starts, its score
at each later cut is still greater than W. From the start of its odd
run until the jump destination, the present depth is at least h+1,
so its own score is greater than W. Thus every skipped cut has FULL
D>W. The jump is strictly positive. If this procedure returns, its
answer is exactly the first full-D<=W cut at or after the entrance.

The L4614 two-burst q=32 example requires two jumps:

    relative time 0, D144 -> time49, D225 -> time170, D12.

For q=64,128,256, the second burst is already the maximizing witness at
the entrance, and one jump reaches the recorded full-D12 exit. These
checks use the finite ordinary cutoff alone for each decision, then
independently compare against complete trajectories followed to one.
The selector is a correct search, not a proof that an exit exists.
Infinite search for one fixed W only says that all later D exceed W;
it does NOT by itself say the output is H1 rather than H2 with a larger
bound. No uniform W has been supplied on the hypothetical source.

## A first-full-exit budget lemma

There is also a quantitative ordinary cost fact which does not depend
on the paired affine state. It removes the local price question before
the first sufficiently shallow full-envelope exit.

**Claim.** On an ordinary positive 3x+1 trajectory, let e be the first
time at or after r with D_m(e)<=1440. If e exists, then

    K_m(e)/K_m(r) < 8/7.                             (P4)

More generally, before a first exit at threshold W, if M is a positive
integer such that D(y)>W implies y>=M and 512 M^(-1/40)<1, then

    K_m(e)/K_m(r) < 1/[1-512 M^(-1/40)].              (P5)

Proof: if e=r the conclusion is immediate. For r<=i<e, (P3) and
integrality imply y_i>=2^480: y_i+1>2^480, so y_i>=2^480. These states
are distinct. Otherwise a repetition would make the future periodic,
and a first later D<=1440 cut would have already occurred in the first
traversal of that cycle. L6000's finite ordinary reciprocal estimate,
whose constant 8/(1-2^(-1/40)) is below 512, applied to this finite
pre-exit segment, gives

    sum_{r<=i<e} 1/y_i < 512 (2^480)^(-1/40) = 1/8.

At an odd step K is unchanged; at an even step

    K_m(i+1)/K_m(i) = 1+1/(y_i+1).

For nonnegative numbers a_i with S=sum a_i<1,
prod(1+a_i)<=1/(1-S). This follows from 1+a_i<=1/(1-a_i) and
prod(1-a_i)>=1-sum a_i. The product of the actual even-step factors is
therefore strictly below 8/7. The same proof gives (P5).

No convergence assumption or bound on e-r appears. The reciprocal
estimate uses distinct ordinary integers, the binary word census and
their actual endpoints. Its exact certificates are 5^40<2^55*3^24,
3^24<2^39 and 3^40<2^79, and its constant is below 512 by
2*63^40>64^40. This is inherited author mathematics, not an
independent verification of L6000.

If there is no such exit but the trajectory is nonrepeating, the same
bound holds at every finite future time and hence for the limiting K.
If a no-exit trajectory repeats, this reasoning cannot be used across
its repetitions. It could be a bounded cycle; growing entrances on one
fixed source would rule out that case, but a single entrance does not.

For comparison, the G entrance in L4614 has K_m(s)/Kx<61/1000, and
(8/7)(61/1000)<1/10. The H entrance in L4615, with its literal binary
guard, has K_m(s)/Kx<P0/2 for P0=3^23/2^36, and
(8/7)(P0/2)<9/10. Thus IF a first full-D<=1440
exit exists, it is still paid under the same original G or H cap. The
paired relation may leave every named graph state before that exit.

This lemma does not assert that 1440 is a universal exit threshold.
It does not prove an exit. The staggered consumer already dispenses
with exit repayment once cofinal paid entrances are supplied; (P4)
additionally resolves this local finite-interval price issue. It is
not a replacement for the consumer's missing source and exit supply.

## Controls, ordinary integers, and exact scope

The selector uses d(x) as the remaining odd-run length, which is the
3x+1 identity d(Tx)=d(x)-1 on an odd run. The price bound alone has
an analogue on nonrepeating positive 3x-1 segments: its odd steps
decrease (x+1)/P and the ternary reciprocal compression still holds.
This does not supply an exit or exclude any repeating cycle.

For 5x+1, the ordinary cycle 1,3,8,4,2 has D(1)=4>3 log2(2), so the
height step already fails. The reciprocal compression also needs a
threshold strictly between 1/2 and log_3(2), unavailable for five.

For positive rationals, the cycle word 1^d0^d, d=3000, starts at
(3^d-2^d)/(4^d-3^d), a number strictly between zero and one with depth d.
Its minimum full envelope is 3d/5=1800: at remaining odd-run depth l
the envelope is max(3l,d-2l), whose minimum is attained at l=d/5;
the even portion has envelope at least d. Thus the ordinary height
bound uses integrality decisively. This is not an ordinary counterexample.

The first-exit cost bound is conditional on existence. The exact search
can continue indefinitely, and failure for one W does not even imply
H1: the orbit might have H2 with a larger bound. The required source
supplier must still force one uniform finite W on cofinal actual
entrances. No state-return, delay, or price estimate asserts that fact.
