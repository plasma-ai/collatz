---
name: theory/models_computation/burst_compression/L12727_one_row_original_tail_consumer/_proof
title: "A row-relative first-tail certificate consumes one original row \u2014 argument"
desc: "One fully priced row suffices when its first omitted coefficient has less than 21n+10 bits of cancellation."
tags: []
sources: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:12:46Z
---

# A row-relative first-tail certificate consumes one original row — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the common profile conventions]].

## Conventions and exact tail

Use the fixed-word profile convention, with C_m=sum_(j=0)^(m-1) epsilon_j,
F_2(X)=sum_(m>=0) q^(binom(m,2)+C_m) X^m,
Q_r(X)=sum_(k=0)^(2n) r_k q^(Mk) X^k and P_r=[Q_r F_2]_(<=M).
Put tau=q^M z=(2/3)q^(8n+2). The vanished equations remove terms
M+1,...,M+n from the original product. If

    K=3(binom(M,2)+C_M)+7M,

then tail term M+i has valuation K+(24n+7)i+v2(m_i(r)). For i>=n+1,

    Phi(i+1-k)-Phi(i-k)=i-k+epsilon_(M+i-k)>=1-n.

The term at M+n+1+j therefore has valuation at least

    K+(24n+7)(n+1)+b(r)+(21n+10)j.

Under the displayed hypothesis, j=0 is uniquely smallest among all
nonzero tail terms. The series converges in Q_2: the valuations of the
original series terms grow quadratically, and Q_r has finite degree.
Thus the entire tail is nonzero with the first term's valuation. This
rederives the first-term mechanism of L4485 at the present parameters;
it imposes a row-specific certificate, not an automatic kernel property.

## Integral consumer and its price

Suppose F_2(z)=u/v with fixed integers u,v and v nonzero. Clear every
odd denominator of the complete original pair to obtain integers A,B.
Then vA-uB is a nonzero ordinary integer: it is a nonzero odd multiple
of minus v times the certified tail. Its two-adic valuation is the
certified tail valuation plus v2(v), whereas

    |vA-uB| <= (|u|+|v|) max(|A|,|B|).

The profile scaling of L9981 is also odd. Its lower bound for the strict
surplus is

    Credit(n,t)-log2 H(R),
    Credit(n,t)=(118.5-66log2(3))n^2+(73.5-46log2(3))n
                +7-log2(5)-2tlog2(3).

If this tends to infinity along the certified orders, it eventually
exceeds log2(|u|+|v|)-v2(v). The two inequalities then contradict the
fact that a nonzero integer has absolute value at least 2 to its
valuation. Neither independent original pairs nor Q_r(z) nonzero are
needed for this particular consumer.

A useful sufficient polynomial test is the following. Let e be the
minimum of ord R_k+Phi(n+1-k) over the nonzero coordinates, and let c be
the sum of their coefficients at that minimum. If v2(c)<=2, then at
q=8/9 the tail coefficient has valuation exactly 3e+v2(c), since every
higher power contributes at least 3e+3. Each input coordinate term has
valuation at least 3e; multiplying by 9^D preserves valuations. The
cancellation excess is at most two, so the certificate holds.

## Scope and controls

The supplier premise is still open. For an actual positive ordinary
ramp, L4467 supplies the fixed rational pin 1+b_0>=129. That bridge uses
one unchanged positive integer, not different realizers at different
orders. Irrationality for formal binary series would still leave the
acquisition and four language exclusions in the whole sketch unresolved.

The tail argument also works with q_b=8/b^2, z_b=128/b^5 for odd b>=3.
There is no ternary distinction in nonvanishing alone. Native-five
prices must include 25^D and the entire remaining power of five; the
retained controls are negative. Signed-three cycles have bounded
periodic run lengths and do not satisfy the increasing-ramp hypothesis.
The reflected ordinary pin is 1-b_0, not a positive pin.
