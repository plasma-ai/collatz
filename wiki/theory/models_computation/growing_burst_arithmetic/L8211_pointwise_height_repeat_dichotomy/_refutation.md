---
name: theory/models_computation/growing_burst_arithmetic/L8211_pointwise_height_repeat_dichotomy/_refutation
title: "A pointwise binary height-or-repeat dichotomy"
desc: "The refutation at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# A pointwise binary height-or-repeat dichotomy

***

The asset `period_pairs.json` in the linked evidence retains two explicit binary period vectors a,b with coprime lengths u=361,v=367. On the specified prefix e_j=a_(j mod u)+b_(j mod v) is binary. Put t=u+v-1=727, N=968, L=726, M=N+L.

Write

    F=a(X)/(1-X^u)+b(X)/(1-X^v)=P/Q,
    Q=(1-X^u)(1-X^v)/(1-X), deg Q=t.

Both divisions defining Q and P are integral, deg P<t and gcd(P,Q)=1; these facts are checked exactly. Reduction of coefficient rows modulo Q is integral because its leading coefficient is a unit. For degree at most N, the tail coefficients of AF after index N-1 depend only on AP mod Q. The constraints at N+1,...,N+t-1 leave exactly one dimension of possible remainders. A generator is the primitive integer coefficient vector

    c=primitive(P^(-1)[-Q_t X^(N+t)] mod Q).

Indeed the sequence with numerator -Q_t X^(N+t) mod Q is the proper rational part of X^N(Q-Q_t X^t)/Q. Its value at N is nonzero and its next t-1 values vanish. Since Q_0 and Q_t are nonzero, these t-1 observations have rank t-1. Every integer remainder lies in Zc by primitiveness.

The infinity operator norm J of reducing 1,X,...,X^N modulo Q is exactly 4. Any integer rational-spanning family must have a row with nonzero remainder, so its height is at least ||c||_infinity/J. Exact integer arithmetic gives

    ||c||_infinity^4 9^(4N)2^N > J^4 8^(4(N+L)).

Thus the proposed height alternative fails. For each later block start j, a longest-common-prefix calculation finds the largest k shared with any earlier start. For every such j the checker verifies

    8^(4(k+j)) < 9^(4j)2^N.

This refutes the repeat alternative. The larger retained example u=541,v=547,N=1448 gives the same two failures. The computation constructs the inverse and primitive vector from the retained period words; no cached success or floating comparison is a premise.

Each finite prefix has a positive ordinary realization through the 110/101 dictionary, with all intermediate parities checked. These realizations use different large sources. The row (1-X^u)(1-X^v) is a cheap source-useful relation: its exact source price is given by the finite lemma linked from the repair sketch. The refutation does not concern an eventual, dense-cofinal or unchanged-source version of the supplier.
