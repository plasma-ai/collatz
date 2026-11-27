---
name: theory/models_computation/sparse_transport/L8067_balanced_difference_source_transfer/_proof
title: "Balanced differencing preserves the source-height obligation"
desc: "Balanced differencing preserves the source-height obligation."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# Balanced differencing preserves the source-height obligation

***

## Positive integer dynamics and the two limits

The actual pair recurrence is the one supplied by L8064. Subtract adjacent
equations, writing Z_n=y_(n+1)-y_n:

    B Z_n=A Z_(n-1)+D(epsilon_n-epsilon_(n-1)).

Since D divides A and gcd(D,B)=1, D divides Z_n for n>=1. Also
B Z_n=H y_n+C+D epsilon_n>0. Division gives the claimed positive W recurrence.
Let delta_(n+1)=epsilon_(n+1)-epsilon_n. Its nonzero values alternate.
An eventually zero delta tail forces divisibility of a fixed positive W
by arbitrarily high powers of B, which is impossible.

With lambda=A/B and q=1/lambda, the real limit
xi=lim_n W_n lambda^(-n) exists and satisfies

    W_n-xi lambda^n=-(1/A) sum_(j>=0) q^j delta_(n+1+j).

The alternating-series estimate is strict in absolute value by 1/A,
because infinitely many switches are necessary. If xi=0 this contradicts
positive integrality; if xi<0 it contradicts positivity for large n.
For an infinite integer path a separate 2-adic summation gives

    sum_(j>=0) q^j delta_(j+1)=-A W_0.

If epsilon were eventually periodic, its corresponding tail delta series
would be an algebraic rational geometric sum, identical as a rational in
both completions. Its real absolute value is at most 1, whereas the value
-A W at that tail has magnitude at least A. This excludes eventual
periodicity. An arbitrary real solution of a periodically forced recurrence
can still have a growing homogeneous term; boundedness of all real solutions
is neither asserted nor used.

For a finite length L, put T_L=sum_(j<L)delta_(j+1)B^j A^(L-1-j).
Then B^L W_L-A^L W_0=T_L and |T_L|<=A^(L-1). Consequently

    |W_L/A^L-W_0/B^L|<=1/(A B^L).

The two endpoint smallness conditions are not independent savings. All of
these statements are about positive integer normal paths. A converse lift
to an original must also satisfy H | (D B W-C-D epsilon) and the full source
guards; arbitrary normal-form integers are not declared admitted originals.

## Targets and polynomial forms

At a shifted index where W is integral, let E=sum epsilon_j X^j and
F=sum (epsilon_(j+1)-epsilon_j)X^j. Formal subtraction gives
X F=(1-X)E-epsilon_0. Summing the original pair recurrence 2-adically gives

    beta=-A(Hy+C)/(D H), beta_F=-A W,
    (1-q)beta-epsilon_0=q beta_F.

The reduced denominator t of beta divides the odd integer H, because A/D
is an integer. Both targets retain a quantity proportional to source section
height; in particular beta_F is an integer whose magnitude is A W.

From Q_E E-P_E set Q_F=X Q_E and
P_F=(1-X)P_E-epsilon_0 Q_E. Then

    Q_F F-P_F=(1-X)(Q_E E-P_E).

The degree increases by at most one and the total coefficient norm by at
most two. Formal contact is unchanged. At q the same identity relates
evaluated zero and nonzero, and v2(1-q)=0. Conversely set
Q_E=(1-X)Q_F and P_E=X P_F+epsilon_0 Q_F. The error is multiplied by X,
so the contact rises by one and the binary valuation by 63.

For degree bound d in the forward direction define

    I_E=t A^d[Q_E(q)beta-P_E(q)],
    I_F=A^(d+1)[Q_F(q)beta_F-P_F(q)].

Both are integers and I_F=(H/t)I_E. The multiplier is a fixed odd integer,
so a change to difference coordinates alone gives no all-height escape.

## Evidence and scope

The selection evidence tests full saturated kernels at r=1,2,4,8,12 on five
complete originals, with 32 basis forms. Both directions and the cleared
identity are checked using the same source, companion and guards. A finite
normal-form census through L=15 separately refutes the finite assertion
that W<2^(62L) forces a zero delta run of length at least L/4: its L=15
word is 0000100110000110 and its longest zero run is 3. That word is not
asserted to satisfy the additional original-source admission guards.
No effective lifetime bound or full positive occupation estimate is proved.
