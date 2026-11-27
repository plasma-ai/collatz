---
name: theory/g2_divergence/L11337_literal_ray_incidence/_proof
title: Exact weighted incidence test for a literal original ray — proof
desc: "Normalized determinant signatures detect every representation of a target ray in a declared positive partial-clearing pair bank."
tags: []
sources: []
created: 2026-10-29T12:00:00Z
updated: 2026-10-29T12:00:00Z
---

# Exact weighted incidence test for a literal original ray — proof

***

Use the complete clearing construction from
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328, which supplies the forced conductor divisor and complete coefficient normalization]].
Before its forced division by $3^q$, the pair is
$V=W_jF_i-W_iF_j$. With $\Delta_i=\det(F_i,r)$,

$$\det(V,r)=W_j\Delta_i-W_i\Delta_j.$$

Both weights are positive ternary units. Since $s_i<s_j$, the leading
coefficient of $V$ has ternary order exactly $s_i$; in particular it
is nonzero. Signature equality is therefore equivalent to $V$ being a
nonzero rational multiple of $r$. Division by $3^q$, then by the entire
signed coefficient gcd with positive leading sign, gives precisely $r$.
The assumption $An+B\ne0$ ensures eligibility. Necessity is the same
calculation reversed.

A zero common signature would make $F_i,F_j$ proportional. This cannot
happen when $s_i<s_j$: $C_t/3^{s_t}$ increases strictly at every odd step
and is unchanged at even steps. Thus zero signatures can be discarded.

Process endpoints in increasing order. For each exact key
$(q,\Delta_i/W_i)$ keep its first record. Its endpoint and odd count
are minimal among the key's records. If any two records can pair with
strictly increasing odd counts, the first one also pairs with the later
one. Equal-endpoint and equal-odd-count pairs remain excluded. This proves
completeness of the finite incidence test without enumerating all pairs.

A useful necessary filter is $v_3(A)<s_i$. Indeed $V$ has leading
order $s_i$, and division by the positive conductor $3^q$ already lowers
that order by at least one; the full gcd can only lower it further.
Equal valuations of the two determinants alone are not a sufficient
filter or a provenance test. The full weighted equality is essential.

The same algebra works natively for five. It supplies an acquisition
certificate, not a three-map renewal or uniform-budget theorem.

**Verification record.** Author proof, tier 0; no independent review.
The retained replay checks all positive-conductor clearings in its exact
pre-descent domains, reconstructs each positive witness with both full
gcds, and distinguishes finite-domain absence from infinite-bank absence.
