---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/periodic_defects
title: "Periodic defects and creation accounting"
desc: "Exact periodic size budgets survive, while positive credit and simple creation ledgers fail to finance switching."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Periodic defects and creation accounting

***

For a word W of length ell in the 243/128 map put
A_W=p^ell-q^ell and E_W(t)=A_Wt-D_W. The ratio D_W/A_W lies in
[8/115,9/115], so E_W(t)>0 for every positive ordinary t. Repeating
W for N copies gives

```text
E_W(t_(ell N))=(p/q)^(ell N)E_W(t_0),
q^(ell N) divides E_W(t_0)>0,
A_Wt_0>=q^(ell N)+D_W.
```

This exact size budget controls periodic segments, not arbitrary switching.
The evidence tests all words of length 1 through 6 at repetition counts
1,2,3,7,20, for 630 exact instances. A literal 128-block Thue-Morse prefix
has a positive 896-bit source and no consecutive integer power above 2.
That is a finite cube-free first test, not a refutation of an unspecified
asymptotic repetition estimate or an infinite native realization.

[[theory/models_computation/L9908_periodic_prefix_valuation/_index|L9908 identifies F_K with the longest actual prefix matching a period at most K]].
It satisfies F_K(t')>=F_K(t)-1, but its creation can be arbitrarily large.
[[theory/models_computation/L9909_periodic_credit_creation/_index|L9909 gives an infinite counterfamily to adding positive fixed-period credit]]:
an actual root word 9 8^(K+201) has F_K(root)=K and image credit at least
K+201. The specified clipped rank increases on that one edge, with
source and quotient fully compatible. The retained K=1,...,6 witnesses
have raw rank drops -94 or -93; clipping does not hide them.

Changing the sign gives
Y=R_*+100H(root)^2-F_K, which pays at least 1 before clipping.
Its remaining floor Y>=1 on nonterminal sources is stronger than the
unmodified floor, so this sign cannot repair an existing floor violation.

If one charges every creation by a past ledger, write F_j=F_K(t_j),
A_0=0 and A_(j+1)-A_j=F_(j+1)-F_j+1. These increments are nonnegative,
but exactly

```text
A_B=F_K(t_B)-F_K(root)+B,
F_K(t_B)-A_B=F_K(root)-B.
```

Thus that repair is a root constant minus elapsed time. The same
telescoping holds for a fixed nonnegative weighted sum, including ranges
and weights chosen from the root. It does not exclude arbitrary nonlinear
interactions or adaptive history-dependent accounts.

The invariant root guard avoids switching between formulas at an internal
creation edge. Its definition and remaining unproved floor are on the
[root-reserve page](root_reserves.md). The guard is a tested replacement
for positive credit; none of these identities proves the required
actual-root stopping inequality.
