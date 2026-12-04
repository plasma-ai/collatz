---
name: theory/g0_cycles/L7935_common_prefix_local_nonemptiness/_refutation
desc: "Arbitrarily close changing-height unit pairs have only pure-power common prefixes."
tags: []
sources: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# theory/g0_cycles/L7935_common_prefix_local_nonemptiness/_refutation

***

Write B=2^k and low(n)=2^nu_2(n). For any odd K>=5 take

    P=2^K-1, Q=2^K+2=2(2^(K-1)+1).

The normalized height is H=1; both underlying odd values are greater
than one, and both normalized coordinates are coprime to three. At
alpha=1 they have ordinary literal unit successors

    P'=3*2^(K-1)-1,
    Q'=3*2^(K-1)+4,

of valuations zero and two, so the next height is two. The odd-core
minima tend to infinity with K, and |P-Q|/(P+Q) tends to zero.

Nevertheless EVERY common-offset dyadic prefix has odd core one.
For B<=|P-Q|=3 no common rounding is possible. For 4<=B<=2^K,
the common interval straddles the multiple 2^K but excludes its two
neighboring B-multiples. Its only possible output is 2^K. For B>2^K,
the only positive common output is B. Both are powers of two.

Thus even all common offsets have no eligible local candidate. This is
a proved refutation of local nonemptiness from ordinary unit edges,
nontrivial cores, coprimality to three, changing height, large values
and a small relative pair gap. It is NOT a full source counterexample:
the two paths have not been closed with the required exchanged seam.

The finite evidence tests K=5,11,61. It also tests the symmetric height-zero
family (2^K-3,2^K+3) for even K=6,12,60, with the same pure-power
obstruction. The family proof, not a numerical extrapolation, covers
unbounded K.
