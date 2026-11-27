---
name: theory/models_computation/source_elimination/L5510_double_packet_companion/_proof
desc: "A changed negative-five companion cancels two independent long runs and returns to a proved merger head."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T22:50:25Z
---

# theory/models_computation/source_elimination/L5510_double_packet_companion/_proof

[[theory/models_computation/source_elimination/L5510_double_packet_companion/_index|..]]

***

Author-recorded mathematics only. Write T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even positive x. If y is the odd part of x, define rho(x)=(y+1)(2/3)^v3(y+1). The original n and its rank R remain fixed. H(R) denotes the induction hypothesis that every smaller canonical rank terminates. A positive companion of rank below R pays n under H(R) when their literal orbits meet. H(R) is not an unconditional convergence assertion.

## Cancellation of a packet and an independent odd-run length

Let ell>=2 and h>=5. Let K,u be positive integers satisfying

    9^ell*K=3+2^(h+1)*u,
    3 divides n=8^ell*K-5,
    V=3^(h-4)*u = 67948220347 modulo 2^38.

Set

    m=8^(ell-1)*K-5=(n-35)/8,
    S=EOEEEEEOEEOOEEOOEOEOEEOEEOEEEOEOEOEEEO,
    U=EOEEOOEEOEOOOOOEOEEEOOEEEEOEOEOEOEOOEE.

These tails each have length 38, with 14 and 18 odd letters respectively.
The full native words are

    source:    (OOE)^ell E O^h S,
    companion: (OOE)^(ell-1) EOOEE O^(h-4) U.

They meet at

    (3^18*V+202343848109)/2^38

at clocks 3ell+h+39 and 3ell+h+36. Both are positive integers and

    rho(n)=n+1=R,
    rho(m) <= (R-28)/12 < R.

For ell>=10 and h>=27 every source rank strictly before the meeting is
at least R. Every pair ell>=2,h>=5 has infinitely many positive original
lifts. The rank-prefix conclusion has its narrower ranges just stated.

Proof of the native prefixes. The equation and binary guard imply K,u odd
and v3(u)=1. The source packet ends at Q-5, Q=9^ell*K. Its next E
ends at 2^h*u-1; then h O letters end at 81V-1. The companion packet
ends at Q/9-5. At the reference value Q=3 this is -14/3, with native
path

    -14/3 -> -7/3 -> -3 -> -4 -> -2 -> -1

under EOOEE. The actual displacement has binary valuation h+1>=6,
so the five parities are the same. Exact affine composition gives

    T_EOOEE(Q/9-5)=(Q-35)/32=2^(h-4)*u-1.

The following h-4 O letters end at V-1. No new source or companion is
introduced at these endpoints; they are the actual original clocks.

The finite tail identity is

    T_S(81V-1)=T_U(V-1)=(3^18*V+202343848109)/2^38.

It is native on the displayed V residue. As in L5508, the finite
calculation is an identity between affine maps together with a complete
binary cylinder guard. Every intermediate parity before the last letter
is unchanged when V increases by 2^38. The two full words have equal odd
count and source length three more than companion length, consistent with
m=(n-35)/8.

Since ell>=2, n>=59 and m>=3. As 3 divides n, rho(n)=R and
m=2 modulo 3, so

    rho(m) <= (2/3)*(m+1)=(n-27)/12=(R-28)/12.

This proves strict eligibility without assuming any behavior of m's orbit.

Existence is also exact. Prescribe K=2*(-1)^ell modulo 3 in the original
equation. This fixes

    u = (3^(2ell)*(2*(-1)^ell modulo 3)-3) * 2^(-(h+1))
        modulo 3^(2ell+1).

Its ternary valuation is exactly one. The V guard fixes u independently
modulo 2^38. CRT supplies arbitrarily large positive u, and then positive
odd K in the required original class. These varying lifts establish
nonemptiness of each family, not persistence of one source.

For the no-early-rank-drop statement, throughout the source packet all
odd phase ranks are at least R. At the next odd checkpoint and until
the last odd letter of O^h, the rank is exactly

    2^(h+1)*u/3.

But

    R=(8/9)^ell*(3+2^(h+1)*u)-4
       <(8/9)^ell*2^(h+1)*u,

and (8/9)^ell<=1/3 for ell>=10. Thus these ranks are at least R.
At a tail odd checkpoint write the source as a_i V+b_i. Its ternary
valuation s_i=v3(b_i+1) is stable whenever h>=27; in fact the finite
checks use the stronger condition s_i<27-4+v3(a_i). The difference
between its rank and R is the affine function of u

    A_i=(2/3)^s_i*a_i*3^(h-4) - (8/9)^ell*2^(h+1),
    B_i=(2/3)^s_i*(b_i+1) - 3*(8/9)^ell + 4,
    rank_i-R=A_i*u+B_i.

At ell=10,h=27 its u coefficient and its value at u=1 are nonnegative
for every odd tail checkpoint. The exact coefficient table is in
the retained evidence, recomputed from S using exact rational arithmetic. Increasing
ell decreases the subtracted terms. Increasing h preserves and increases
the positive coefficient: its two leading terms scale by 3 and 2.
This proves the inequalities for all ell>=10,h>=27,u>=1.
The last source tail letter, at index 37, is O, so every even checkpoint
strictly before the meeting reaches a checked odd point within the prefix.
No assertion about the meeting's own rank is needed.

This is on the failed first-run sibling side: V=3 modulo 4 forces
u=-(-1)^h modulo 4. The B-merger at 2^h*u-1 requires the opposite
residue u=(-1)^h modulo 4. Thus this construction does not merely repeat
that earlier supplier. It changes the original companion to a -5 label.

One witness has ell=20,h=160 and the u,K in the retained coverage_inputs.json asset.
It meets at source/companion clocks 259/256, while its first forward rank
decrease is 803. The proof is the symbolic construction above; the witness
checks its literal clocks and distinguishes the coverage from forward descent.

## A reusable adapter, not just a single terminal tail

At the reduced pair (81V-1,V-1), both coordinates begin with E and then
O on V=3 modulo 4. Their relation after EO is X=81Y+20.
For V=27 modulo 32 the next words EEE on the source and EEO on the
companion produce

    X=(243V-1)/32, Y=(9V+13)/32, X=27Y-11.

The neighboring V=11 modulo 32 branch instead gives X=243Y+8.
Thus the exponent drops on one native branch and rises on another; it is
not an unconditional decreasing parameter.

A useful further return is available on V=-5 modulo 2^20. Put

    A=EOEEE E O E E O E (OOE)^3,
    B=EOEEO O^15,
    Q'=3^13*(V+5)/2^20.

Spaces only separate blocks: both A and B have length 20. They are native
because at V=-5 the reference source and companion are -406 and -6.
Their first five words lead to -38 and -1; the source word EOEEOE then
leads to -5 while six companion O letters fix -1; three source OOE
cycles and nine companion O letters finish. A displacement divisible by
2^20 preserves all twenty native letters. The exact return is

    T_A(81V-1)=Q'-5,
    T_B(V-1)=81Q'-1.

This is precisely the head pair of L5508, with the same original
companion m=(n-35)/8 and the same lag three. Appending its 23-letter
tails is legal if Q'=3662167 modulo 2^23. Equivalently,

    V=4620828016635 modulo 2^43.

It gives full clocks 3ell+h+44 and 3ell+h+41. For ell=20,h=160 the
retained exact lift in coverage_inputs.json meets at 264/261 before any forward rank decrease.
A uniform no-rank-drop threshold for this 43-letter head has not been
claimed; its literal merger and original rank payment already hold on
all its stated positive original guards.

The return proves that changed-center recycling can reconnect a new
interface to a held supplier while cancelling both unbounded parameters.
It does not prove that every complementary V guard returns to either
head or reaches any other terminal.

## Original atoms and controls

Here v2(n+1)=2 and 3 does not divide n+1, so the original atom is 4/R^2. For literal merger clocks a,b, the signed prefix difference H=sum_(i<a) delta_(T^i n)-sum_(j<b) delta_(T^j m) has boundary (I-T_*)H=delta_n-delta_m and weighted cost at most (a+b)*4/R^2. A merger transports this original mass; absorption still requires the actual terminal flux. Binary cylinder proportions are not estimates of original-source mass.

The original OO entry at n=3 modulo4 uses the plus-three odd formula: under either 3x-1 or 5x+1 its first odd image is even. The complete positive cycles through5 and17 for 3x-1 and through13 and17 for 5x+1 retain their positive cycle indicators. The executable evidence checks all four cycles. Every guard concerns the same original positive integer, not an infinite adic branch or a succession of different CRT lifts.
