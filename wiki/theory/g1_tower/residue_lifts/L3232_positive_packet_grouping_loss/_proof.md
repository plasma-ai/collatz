---
name: theory/g1_tower/residue_lifts/L3232_positive_packet_grouping_loss/_proof
title: "Proof of L3232"
desc: "Complete author-recorded argument for L3232, with its scope limitations."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Proof of L3232

***

The first term of a grouped toll is 3^(S_t-S_(s+1)). Positivity implies

    log2(tau_[s,t)) >= alpha sum_(s<i<t)d_i.

Summing over the groups omits exactly their start indices J from S_n.
Also T_n=S_n+d_n-d_0+n. Subtracting gives the claimed bound for every
partition, including one chosen adaptively from the full word.

Suppose d_i=c*i+O(1), c>0, and k/n tends to theta. The sum of any k selected
depths is at most the sum of the k largest linear terms plus O(n), hence

    sum_(s in J)d_s <= (2theta-theta^2)S_n+o(S_n).

Divide the bound by S_n. If F is eventually nonnegative, then

    0 <= -(alpha-1)+alpha(2theta-theta^2).

For 0<=theta<=1 this is theta>=1-1/sqrt(alpha). When k=o(n), the selected
depth sum is o(S_n) directly, proving the negative limsup.

For d_i=log2(i+2)+O(1), S_n=n log2(n)+O(n). Any k terms have sum at most
k log2(n)+O(n); divide by S_n to obtain theta>=(alpha-1)/alpha. The same
estimate gives the o(n)-group obstruction without assuming a limit for k/n.

**Scope.** The h=3 word d_i=1+ceil(i/3) and the strict Thue--Morse word
d_(i+1)=d_i+1+tau(i), d_0=2, both satisfy the linear hypothesis. Unit-gap
words with nondecreasing depths and increments at most one also allow
arbitrarily slow tending depth. These are positional words. No existence of
an infinite integer realizer is used or inferred. The theorem concerns
positive consecutive grouping, not signed auxiliary identities.
