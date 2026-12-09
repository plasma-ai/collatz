---
name: theory/spine_potential/L11977_residue_green_moment_limits/_proof
desc: "Complete author argument for L11977 at its stated scope."
tags: []
sources: []
created: 2026-10-29T10:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L11977_residue_green_moment_limits/_proof

***

[[theory/spine_potential/L11977_residue_green_moment_limits/_index|Claim L11977]]. All standing is author tier 0.


For the normalized uniform residue law on 2^m classes, the first
m parity bits of T are independent fair bits: the parity itinerary
is a bijection on the residue classes. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) For m>=t>=s, the first s
steps appear twice in f_s f_t and the remaining t-s steps once.
This proves the product formula. Put k=kappa(q), l=kappa(2q).
Both lie below one for 0<q<1/2. Summing the diagonal and the two
strict triangular parts yields

```text
sum_s l^s + 2 sum_s sum_(h>=1) l^s k^h
 =(1+k)/[(1-k)(1-l)].
```

This is a statement about the consistent Haar residue law, not
about a fixed positive original. Finite prefixes increase to the
displayed second moment by monotone convergence.

At a fixed future age s, f_s depends only on the starting residue
modulo 2^s. Its complete-residue mean is k^s and variance is
l^s-k^(2s). Cauchy-Schwarz on the finite residue space gives

```text
<mu_K,f_s>-k^s <= sqrt(D_s)*sqrt(l^s-k^(2s)).
```

Every destination band J>=s contains full periods, so positivity
gives <nu_K,f_s>>=(1-P_low)k^s. The criterion on the card follows
by rearranging; its strict A(1-P_low)>1 hypothesis is essential.
For the tilted horizon, the sum of squared individual word weights
is [p^2+(1-p)^2]^K. Collisions can only increase that sum, giving
D_s>=2^s[p^2+(1-p)^2]^K-1. The subtraction of one is necessary.

Finally, let a fixed finite law have distinct integer support
x_1,...,x_d and masses w_i. When 2^m exceeds the diameter of this
support, no two x_i coincide modulo 2^m. Its density against the
uniform residue law is 2^m w_i on each occupied class. Its squared
norm is therefore 2^m sum_i w_i^2, and its centered squared norm
subtracts one. This grows without bound for any nonzero law.

The early criterion also fails once s exceeds every destination
band, since then P_low=1. Thus neither the separate density norm
nor this early criterion pays all late ages. A signed comparison
could cancel the two fixed laws before an absolute estimate; these
observations do not rule that out or refute FF. The time-summed
positive occupation alternative has the more specific obstruction
L11970, and stopped comparisons retain their open supplier L11975.
