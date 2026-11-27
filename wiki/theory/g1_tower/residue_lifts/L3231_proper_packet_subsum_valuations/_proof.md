---
name: theory/g1_tower/residue_lifts/L3231_proper_packet_subsum_valuations/_proof
title: "Proof of L3231"
desc: "Complete author-recorded argument for L3231, with its scope limitations."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Proof of L3231

***

Expanding the compatible chain gives

    X_*+sum_(i<n)X_i=2^B_n m_n.

The carry valuations v2(X_i)=B_i are strictly increasing. A subsum not
containing X_* therefore has one uniquely least-valued summand, and its
valuation is the corresponding B_j.

For a proper subsum containing X_*, subtract its omitted carries from the
full sum. At least one carry is omitted. Their sum has valuation B_j at
the first omission, while the full sum has valuation B_n>B_j because m_n
is odd. The difference has valuation B_j.

Finally expand the chain only through cut j and multiply by 3^(A_n-A_j):

    X_*+sum_(i<j)X_i=3^(A_n-A_j)2^B_j m_j.

This establishes the full statement, including the endpoints j=0 and j=n.

**Arithmetic limitation.** The last identity retains the whole intermediate
bank m_j. Nondegeneracy of proper subsums gives no upper bound on that
coefficient's size or its prime factors outside {2,3}. The complete sum
does have terminal precision B_n. It is precisely that complete compatible
sum which remains outside the proposed uniform estimate.
