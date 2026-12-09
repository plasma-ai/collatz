---
name: theory/g2_divergence/L4834_haar_full_pd_probability/_proof
title: "Proof of L4834"
desc: "Author proof of L4834: A rational run-length recurrence certifies positive full-pd probability in the independent parity model, without substituting that model for one ordinary integer orbit."
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L4834

For shortcut 3x+1, an odd state satisfies T(x)+1=(3/2)(x+1), so its 2-adic depth decreases by one until the first even state. Except for a null all-ones exception, d_t is therefore exactly the run length of ones in its parity sequence. Each length-L parity word determines one residue modulo 2^L, by successive parity lifting. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Haar bits are independent and fair.

Fix d_0=d, so the initial block is 1^d0, of probability 2^(-d-1). Inside this block every comparison holds automatically. In any later maximal run beginning at a, the comparison at its first position is strongest: the remaining run decreases by one at each step while d+floor(2h/3) is nondecreasing. Thus its length must be at most m_d(a).

Conditioned on a zero at a-1, the next run has length l with probability 2^(-l-1). The survival probability consequently satisfies

    f(a)=sum_(l=0)^m_d(a)2^(-l-1)f(a+l+1).

The probability of any later violating run is at most the sum over all possible starting positions of 2^(-m_d(a)-1). Because m_d(a+3)=m_d(a)+2, the sum from A onward is exactly

    T_A=(4/3)sum_(a=A)^(A+2)2^(-m_d(a)-1).

For any terminal start a>=A, survival is between 1-T_A and one. Backward application of the positive recurrence preserves these bounds, giving the two rational bounds in the statement. Exact arithmetic at A=126 certifies their widths and the three cumulative rational intervals. Enumeration of all words of lengths 8,12,16 supplies upper bounds independently: a run crossing the end remains unresolved and cannot be declared safe beyond that end.

Positive one-time probability implies infinitely many visits almost surely. The event of infinitely many selected times is unchanged by modifying finitely many bits, so it is a tail event. For every K, stationarity bounds the probability of the union of selected times t>=K below by the same positive one-time probability. Decreasing intersection over K leaves positive probability. A tail event is independent of every finite initial cylinder; approximating its own indicator by cylinder functions shows that its probability equals its square. Its positive probability is therefore one. This conclusion can also be obtained by the Bernoulli shift recurrence theorem; no frequency claim is needed here.

In the two-sided independent extension any specified past word is independent of the future full-pd event. That extension does not impose a small positive integer endpoint or the archimedean bound of L4833. Varying finite positive lifts likewise changes the source. Neither inference supplies a bound for the one original n retained through all cuts.
