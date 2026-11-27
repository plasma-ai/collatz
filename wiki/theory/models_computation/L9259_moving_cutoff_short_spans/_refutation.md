---
name: theory/models_computation/L9259_moving_cutoff_short_spans/_refutation
title: "Refutation by an ordinary ternary chain"
desc: "A nonzero short span at width 41 becomes zero at width 60."
tags: []
sources: []
created: 2026-10-28T19:35:00Z
updated: 2026-10-28T19:35:00Z
---

# Refutation by an ordinary ternary chain

Let b_0=106, epsilon_j=(-4b_j) modulo 3 in {0,1,2}, and
b_(j+1)=(4b_j+epsilon_j)/3. This defines a positive ordinary chain.
At m=20,d0=41 the integer polynomial

~~~text
f=-3X+X^10+X^11+X^20-X^21-X^25-X^28-X^32+X^38-X^39-X^40+X^41
~~~

has norm 14, lies in ker M_(20,41), and satisfies
14<T_41=3^20/(108(4/3)^41+2). Thus S_41 is nonzero.
At d1=60, all 61 columns of M_(20,60) are nonzero and
T_60=3^20/(108(4/3)^60+2)<2. A nonzero integer vector of norm less than
2 is a signed unit vector; none is in that kernel. Hence S_60={0},
and padding the nonzero f cannot preserve its short span.

The evidence regenerates the integer chain, checks every matrix entry
used, tests the polynomial, compares both rational cutoffs exactly, and
checks every final column. No lattice reduction is needed for this witness.
For a fixed cutoff T, padding *does* preserve the short span. This
counterexample concerns decreasing cutoffs on a ternary ordinary chain;
it is neither a binary GE_bin counterexample nor a disproof of a
fixed-cutoff coherence theorem.

**Verification.** Exact finite counterexample, author-recorded tier 0.
No independent review or formal verification is claimed.
