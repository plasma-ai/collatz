---
name: theory/g2_divergence/L4824_signed_scale_tail_and_periodic_payment/_proof
title: "Proof of L4824"
desc: "Author proof of L4824: An exact signed-tail criterion, its sharp monotone envelope, and a full-successor periodic trial preserve a permanent source allowance."
tags: []
sources: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:11:37Z
---

# Proof of L4824

***

Fix a cut and abbreviate its original scale-closed space by V_r. All w_r are the full-successor minima from L4820. Direct summation gives

    A=(1/4)sum_(r=R+1)^(J-1)w_r+(3/4)(w_(J-1)-w_R).

When d=J-R-1 is between one and three, use w_r<=w_R in the d summands and then w_R>=w_(J-1) with coefficient (d-3)/4<=0. This gives A<=d*w_(J-1)/4. When d>=3, the first three summands are at most 3w_R, which cancels the negative term. The remaining terms have positive coefficients and may be bounded by g. The two formulas agree at d=3. They are sharp among decreasing profiles 0<=w_r<=g_r: choose w_r=min(c,g_r), where c=g_(J-1) in the short case and c=g_(R+3) in the long case. These sharp profiles are abstract controls, not asserted orbit minima.

If A<=2^(-R) and J>R, retaining the final row gives

    sum_(r<J)w_r
       =sum_(r<R)w_r+4w_R+4A-3w_(J-1)
       <=R+4+4*2^(-R).

For J<=R the same upper bound follows from w_r<=1. L4819 gives M_N<=log(4)(sum_(r<J)w_r+10/3)+N4^(-J), and L4820 gives N4^(-J)<=1/(16(L+1)). This proves the asserted mass bound with every boundary paid.

## Direct full-successor periodic trial

Suppose the same history has minimal preperiod K, period p and cofinal full shallow times. Put B=2^r. If B>=p and N>=K+2p+2B, take m=floor(B/p), z=s^p and

    v_j=N-K-jp, Phi_0=sum_(j=1)^m v_j(z^j+z^(-j)),
    Z=2 sum_(j=1)^m v_j, q=1-Phi_0/Z.

A shallow phase on the cycle recurs at least twice at each needed lag jp. No transient state recurs, by minimality of K, and the cycle states are distinct. Thus the zero-displacement correlation at jp is exactly v_j, and Phi_0 is the current column prescribed by L4816. It is present in the scale-closed bank without changing any old column coefficient.

The weights are positive and their maximum is at most twice their mean. Therefore

    ||1-q||^2=sum_j v_j^2/[2(sum_j v_j)^2]<=1/m<=2p/B,
    ||q||^2<=2.

The Laurent polynomial q vanishes at z=1, so q=(1-z)h. Each coefficient of h is a partial sum of the coefficients of q, has absolute value at most 1/2, and h has at most 2m coefficients. Hence ||h||^2<=m/2.

In Q_N=sum_(t<N)s^(t+1)u^(x_(t+1)), at most K transient states contribute mutually disjoint spatial blocks. Every cycle state contributes one finite block s^a u^b D_l(z), where D_l=1+...+z^(l-1). Its exact product is

    D_l q=(1-z^l)h.

In particular its terminal term is present. Spatial orthogonality and ||(1-z^l)h||^2<=4||h||^2 imply

    ||Q_N q||^2<=2K+2pm<=2K+2B.

The resulting cost is at most (2p+2)/B+2K/B^2. If B<p, w_r<=1 is enough for the stated bound. Otherwise, if N<K+2p+2B, the constant trial gives w_r<=N/B^2<=2/B+(K+2p)/B^2. Thus at all cuts and scales

    w_r<=C_r=alpha 2^(-r)+beta 4^(-r),
    alpha=2p+2, beta=2K+2p.

This argument works for any certified bounded positive history of the three maps. It supplies no K for an unknown history.

## Signed credit for the two completion families

For n=2^m, m>=3, and for n=(2^m-1)/3, even m>=6, the minimal preperiod is K=m-1 and p=2. Every repeated nonzero lag displacement is +1 or -1 from the cycle. Here is the complete support check.

Between two transient powers, the valuation of their difference identifies the smaller power, and at a fixed lag the larger power is then fixed. A transient power to 1 has an odd negative displacement; a transient power to 2 has valuation one; a difference between transient powers has valuation at least two. Thus these cases do not collide. Within each kind the initial power is uniquely determined by the displacement.

For an odd completion there is just one extra state n. A shift from n to a transient power could coincide with a power-to-1 shift only if n+1=2^a+2^b with both exponents at least two. But v2(n+1)=1. Allowing the terminal power 2 or a cycle displacement -1 gives n=2^a+1, equivalently 2^m=3*2^a+4, whose only possible even m>=4 solution is m=4: for a>=3 the right side has valuation two, and a=2 gives 16. A shift from n to 1 has valuation two, so matching two transient powers forces the smaller power to be 4 and n+3 to be a power of two. For m>=6, v2(n+3)=3, which would force n=5 and m=4. All remaining cross-types have incompatible parity, valuation or sign. Thus none occurs in the stated range.

Every original linear retained column therefore has spatial support in {-1,0,1}. Once the transient is included, Q_N has the m-3 distinct states 2^(m-1),...,8. Their translates by {-1,0,1} are mutually disjoint and disjoint from the translates of every other successor state. For every q in the original linear bank, with arbitrary time phases,

    ||Q_N q||^2 >= (m-3)||q||^2,
    w_R >= (m-3)/(4^R+m-3).

The second inequality follows by minimizing ||1-q||^2+4^(-R)(m-3)||q||^2 over the entire ambient Hilbert space. Put D=4^R and y=(m-3)/D. Summing C_r over r>=R+1 and retaining the negative w_R term gives

    A_N <= 3/(2 sqrt(D))+y/6+2/(3D)
                     -3y/[4(1+y)]+(3/4)C_(J-1).

If R>=4, then D>=256 and 1/4-3/D<=y<=1 for either family, because their bit lengths are respectively m+1 and m-1. The function f(y)=y/6-3y/[4(1+y)] is decreasing for 0<=y<=1. The bound obtained by replacing y by 1/4-3/D is decreasing in D>=256. At D=256 it is exactly -4019/486912. For each fixed source C_(J-1) tends to zero. Hence A_N<0 at all sufficiently late original cuts.

For R<4, including the smaller exceptional parameters, K<=4^R and p=2. Use the sharp envelope above with g_r=min(N/(N+4^r),C_r) and the larger value K=4^R. For fixed L=ceil(log_4 N), J is fixed and this positive envelope increases with N, so its value at N=4^L covers the interval. For larger L use

    A_N<=alpha 2^(-R-5)+beta/[3*4^(R+4)]+(3/4)C_(J-1),

valid once J>R+4, with a decreasing last term. The four exact certificates are:

| R | Last finite endpoint N | Largest finite envelope | Bound at every larger N | Allowance |
| --- | --- | --- | --- | --- |
| 0 | 16 | 1/17 | 253/512 | 1 |
| 1 | 64 | 1/17 | 253/1024 | 1/2 |
| 2 | 256 | 3/68 | 1419/16384 | 1/4 |
| 3 | 256 | 1/34 | 1103/16384 | 1/8 |

Each finite column uses only the endpoints 1,4,...,N displayed in that row; substitution into the envelope gives the listed maximum. These four rational calculations cover every small family parameter, and n=1 is the cycle case. The evidence reconstructs the four bounds and independently checks the small actual histories. This proves the completion-family statement while retaining its permanent source charge.

Products of columns can have spatial support outside {-1,0,1}. Although enlargement decreases each positive cost, it need not decrease A_N, whose coefficient at w_R is negative. The isolation argument is therefore limited to the original linear bank.
