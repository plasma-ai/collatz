---
name: theory/models_computation/source_elimination/L5508_uniform_packet_merger/_proof
desc: "A uniform packet merger pays the clock-64 original families at an earlier meeting."
tags: []
sources: []
created: 2026-10-27T22:50:25Z
updated: 2026-10-27T22:50:25Z
---

# theory/models_computation/source_elimination/L5508_uniform_packet_merger/_proof

[[theory/models_computation/source_elimination/L5508_uniform_packet_merger/_index|..]]

***

Author-recorded mathematics only. Write T(x)=(3x+1)/2 for odd positive x and T(x)=x/2 for even positive x. If y is the odd part of x, define rho(x)=(y+1)(2/3)^v3(y+1). The original n and its rank R remain fixed. H(R) denotes the induction hypothesis that every smaller canonical rank terminates. A positive companion of rank below R pays n under H(R) when their literal orbits meet. H(R) is not an unconditional convergence assertion.

## A uniform version of the clock-59 merger

Let ell>=5, K positive, and assume

    3 divides n=8^ell*K-5,
    Q=9^ell*K = 3662167 modulo 2^23.

The binary guard forces K odd. Set

    m=2^(2ell+4)*K-1,
    S=EOEOOOOOOOEOEOEOEEOEOEO,
    U=EOOEEEOOEEEOOOEOEOEEOEE.

Then the native words (OOE)^ell S and O^(2ell+4) U meet at

    (3^14*Q+3027169)/2^23

at clocks 3ell+23 and 2ell+27 respectively. Moreover

    rho(n)=n+1=R,
    rho(m)=m+1=2^(2ell+4)*K<R.

For ell>=12 every source rank before the meeting is at least R.
There are infinitely many such positive K for every ell: the displayed
binary guard and K=2*(-1)^ell modulo 3 are compatible.

Proof. The packet word gives Q-5 after 3ell letters, and the companion
odd run gives 81Q-1 after 2ell+4 letters. Both tails have length 23;
S has 14 odd letters and U has 10. Direct affine composition gives

    T_S(Q-5)=T_U(81Q-1)=(3^14*Q+3027169)/2^23.

Both tails are native on precisely the displayed Q cylinder. This is
checked by composing their affine coefficients and checking their parities
at Q=3662167; adding 2^23 to Q changes every intermediate value before
letter 23 by an even integer. Thus it is a universal cylinder calculation,
not an extrapolation from samples. The earlier prefixes are native from
K odd. Positivity follows from the displayed positive labels and native T.
The ternary guard gives K prime to 3, so both rank formulas follow.
The strict inequality holds already at ell=5,K=1.

For the prefix-rank claim, packet phase starts are
9^j*8^(ell-j)*K-5, j<ell. Write P=9^j*8^(ell-j)*K. Both the phase-start odd point P-5
and its first odd image3P/2-7 have rank P-4: the increment
P-4 has ternary valuation0 and3P/2-6 has valuation1, using
3|n at j=0 and3|P at j>0. Since P>=8^ell*K, these ranks are
at least R. Intermediate even points have the rank of the
next odd point. Write the tail checkpoints as a_i Q+b_i. At each odd
checkpoint s_i=v3(b_i+1) is smaller than v3(a_i Q), for ell>=12.
Its rank is therefore

    (a_i*9^ell*K+b_i+1)*(2/3)^s_i.

At ell=12 its coefficient minus 8^12 is positive, and its value minus
R at K=1 is nonnegative. These exact finite inequalities, including their
coefficients and valuations, are in the exact rational coefficient checks recomputed by the retained evidence
from the two displayed words. Increasing ell preserves them:
the positive leading term gains a factor 9 while the original leading
term gains 8. All even checkpoints before the final meeting reach one of
the checked odd checkpoints within the known prefix. This proves the
all-ell, all-K statement.

At ell=12 the compatible K progression is

    K=5523767+3*2^23*t, t>=0,
    n=379590377851584507+3*2^59*t,
    m=1482774913482751+3*2^51*t.

The common endpoint is 3^39*t+889514701363490879. The formula holds for unbounded packet length as well as this fixed length.

The family contains the original labels of L5501(i),(ii), L5503,
L5504's clock-64 interface, L5506 and the corresponding L5507 interface.
Indeed, for the progression in those cards X=X0+3^33*j, with
X0=2845774708859980, hence X=12+3j modulo 16. The integral p guard in
L5501(i) forces X=5 modulo 16. The original equations in the other
families force the same residue. Therefore j=3 modulo 16 in each case.
The later exit-supplier obligations are bypassed on these original labels.
Their mathematics remains valid at its retained scope.

## Original atoms and controls

Here v2(n+1)=2 and 3 does not divide n+1, so the original atom is 4/R^2. For literal merger clocks a,b, the signed prefix difference H=sum_(i<a) delta_(T^i n)-sum_(j<b) delta_(T^j m) has boundary (I-T_*)H=delta_n-delta_m and weighted cost at most (a+b)*4/R^2. A merger transports this original mass; absorption still requires the actual terminal flux. Binary cylinder proportions are not estimates of original-source mass.

The original OO entry at n=3 modulo4 uses the plus-three odd formula: under either 3x-1 or 5x+1 its first odd image is even. The complete positive cycles through5 and17 for 3x-1 and through13 and17 for 5x+1 retain their positive cycle indicators. The executable evidence checks all four cycles. Every guard concerns the same original positive integer, not an infinite adic branch or a succession of different CRT lifts.
