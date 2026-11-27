---
name: theory/models_computation/L9886_uniform_lipschitz_readout_barrier/periodic_tails
desc: "Exact dyadic remainder counts and extremal block bounds control periodic readout rates without a reset assumption."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9886_uniform_lipschitz_readout_barrier/periodic_tails

***

The following remainder counts supply the periodic tails. They concern
ordinary finite digit words, not generic infinite Collatz trajectories.

For h>=3, powers of three modulo 2^h run through exactly the residues
congruent to 1 or 3 modulo 8. Indeed, 3 has order 2^(h-2), as follows
inductively from v2(3^(2^k)-1)=k+2 for k>=1; its powers belong to those
two classes, which have that cardinality. The ternary expansion of 1/2^h
therefore has period 2^(h-2). An ell-block has value floor(3^ell x/2^h)
for one of these remainders x. Its interval has length 2^h/3^ell, and
contains the mean number 2^(h-2)/3^ell of permitted residues with error
at most two. Thus every fixed block law tends to uniform as h grows.
Any cyclic rotation and either reading direction have the same conclusion.

For a deterministic machine in one closed component, partition a long
periodic word into ell-blocks and bound each block cost by the smallest and
largest costs over all incoming states. Average the partitions over every
possible block offset. The preceding block law and the concentration
derivation's estimates give limiting extremal rates within O(ell^(-1/2))
of the stationary mean, after the period parameter tends to infinity.
Then let ell grow. No normality at one fixed stride is asserted.


The relevant concentration bounds are on [word concentration](word_concentration.md).
This author-recorded argument is restated from the elementary derivation
associated with L7716. It concerns complete deterministic machines in a
closed component; no assertion about sparse nondeterministic paths is used.
