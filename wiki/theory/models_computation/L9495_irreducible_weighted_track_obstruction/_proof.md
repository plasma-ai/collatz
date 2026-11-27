---
name: theory/models_computation/L9495_irreducible_weighted_track_obstruction/_proof
title: "Block extrema for deterministic weighted tracks"
desc: "A strongly connected finite-state mean contradicts the literal odd-chain length gain."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Block extrema for deterministic weighted tracks

Use radix b=2^a*3^c, a,c>=1, and the matrix readout and unit payment of L9494.


Suppose each
digit matrix has exactly one positive entry in every column. Write that
entry as a(q,d)>=1, at row delta(q,d). The union graph of delta is assumed
strongly connected. Zero rows and noninjective transitions are allowed.

For a word w the readout has the exact path expansion

    h(w)=sum_q v_q o_(delta_w(q))*exp W_q(w),
    W_q(w)=sum_path log a(q,d).

Whenever h(w)>0, its logarithm is between min_q W_q(w) and
max_q W_q(w)+C_0, where C_0 depends only on o and v. This remains true
when only some paths contribute to the terminal readout: every contributing
coefficient is a positive integer. No track-ratio bound is required.

Uniform digits give an irreducible finite Markov chain on q. Let mu be
its stationary mean log weight. Solving its finite Poisson equation, as
in L9491 section 1, gives uniformly in q

    E |W_q(U_l)-mu*l|=O(sqrt(l)).

Consequently the expected minimum and maximum over all q are
mu*l+O(sqrt(l)). Block these scalar path costs and use the AP transfer
in L9494. The actual starting state of a block can be arbitrarily correlated
with its digits; the minimum and maximum bracket it pointwise. Thus

    E log h(n_0) <= (mu+O(l^(-1/2)))L_0+O_l(1),
    E log max(1,h(n_R)) >= (mu-O(l^(-1/2)))L_R-O_l(1),

with the same negligible power-of-two exception. If mu>0 these inequalities
contradict the literal-chain monotonicity inequality, first sending R and then l to infinity. If mu=0, every
weight a(q,d) is one, since all stationary state probabilities are positive
and all log weights are nonnegative. The readout is then bounded by
(sum v_q)*max o_q and cannot pay R odd steps for unbounded R.

This excludes irreducible weighted deterministic tracks, including zero-row resetting matrices. It does not classify arbitrary
nonnegative matrix families, block permutations with internal branching,
or reducible systems with transient exponential excursions.


For completeness, the finite-state estimate does not require aperiodicity. Let g(q) be the mean edge log weight and P the uniform-digit transition matrix. Irreducibility gives a positive stationary law pi and a solution of (I-P)u=g-mu, where mu=pi*g. The bounded increments log a(q,d)-mu+u(next)-u(q) are martingale differences. Their sum has second moment O(l); the remaining endpoint term is bounded. Cauchy-Schwarz gives O(sqrt(l)). The expected maximum absolute error over the finitely many initial states is at most the sum of those bounds.

The lengths are L0=R+R log_b 2+O(1) and LR=R+R log_b 3+O(1), from n_j=3^(j+1)*2^(R-j)*z-1 with b^R<=z<2*b^R. Every inequality concerns the same positive integer orbit segment. Native cycle controls apply to complete all-edge payment, including the leading domain flag.
