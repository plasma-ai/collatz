---
name: theory/spine_potential/record_incidence/L8727_positive_partition_cost
title: "Positive partitions fail the specified large-parameter test"
desc: "Positive partitions fail the specified large-parameter test."
tags: []
sources: []
id: L8727
statement: "Suppose conditionally that a fixed positive source k_0 has an infinite path under F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, with every A run of length at most M. For a length-n prefix ending in B, let b be its B count, m_j its A count before the j-th B, r=n+b, L=n+2b, ell_j=m_j+3(j-1), R_j=m_j+2j, X=3^r k_0 and U_j=2^ell_j 3^(r-R_j). Partition the U_j into any g nonempty positive sums, keep X separate, and divide the resulting vector by its integer gcd to obtain z. For coordinate forms at infinity and three, and the total-sum form and all nonsource coordinates at two, let P(z) be the product of their absolute values, with |p|_p=p^(-1). Then P(z)>=(9/8)^n/[2^M k_0 (k_0 3^(M+2))^g]. Consequently, uniformly over all such partitions, P(z)<=(g+1)^(-(g+1)) eventually fails. This is the necessary product test of the stated large-Q quantitative Subspace Theorem application, not a statement that the hypothetical path exists."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Positive partitions fail the specified large-parameter test

[[theory/spine_potential/record_incidence/_index|..]]

[[theory/spine_potential/record_incidence/L8727_positive_partition_cost/_proof|_proof]]: A source-aware primitive normalization and a uniform obstruction over all positive partitions.

[[theory/spine_potential/record_incidence/L8727_positive_partition_cost/evidence/_index|evidence/]]: Exact author replay for the stated finite obligations.

***

## Statement and conventions

Suppose conditionally that a fixed positive source k_0 has an infinite path under F_A(k)=3k/2 on even k and F_B(k)=(9k+1)/8 on k congruent to 7 modulo 8, with every A run of length at most M. For a length-n prefix ending in B, let b be its B count, m_j its A count before the j-th B, r=n+b, L=n+2b, ell_j=m_j+3(j-1), R_j=m_j+2j, X=3^r k_0 and U_j=2^ell_j 3^(r-R_j). Partition the U_j into any g nonempty positive sums, keep X separate, and divide the resulting vector by its integer gcd to obtain z. For coordinate forms at infinity and three, and the total-sum form and all nonsource coordinates at two, let P(z) be the product of their absolute values, with |p|_p=p^(-1). Then P(z)>=(9/8)^n/[2^M k_0 (k_0 3^(M+2))^g]. Consequently, uniformly over all such partitions, P(z)<=(g+1)^(-(g+1)) eventually fails. This is the necessary product test of the stated large-Q quantitative Subspace Theorem application, not a statement that the hypothetical path exists.

The partial map is always the literal positive-integer map, with the branch
congruences retained. Counts of finite residues do not assert that one fixed
ordinary source realizes all their depths.

## Standing

Proved at author standing (tier 0). The [full argument](_proof.md) records
its hypotheses and scope. No independent mathematical review or Lean
verification is claimed. The finite checks do not replace the argument's
infinite or asymptotic steps.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L8727_positive_partition_cost/evidence/main.py
```

The evidence index states the checked scope. The shared full replay takes
about a minute; the selected claim's check is no longer than that.

## Roadmap

The stated proposition has no remaining mathematical obligation at author
standing. Its limitations and role in the still-open exclusion problem are
recorded in the [[research/spine_potential/record_incidence/_index|conditional
counting sketch]].
