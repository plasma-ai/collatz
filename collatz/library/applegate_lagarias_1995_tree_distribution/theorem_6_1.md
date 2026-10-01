---
name: library/applegate_lagarias_1995_tree_distribution/theorem_6_1
title: "Theorem 6.1: residue-conditioned average leaf counts"
desc: |
  Positive asymptotic constants for averages of pruned inverse-tree leaf counts.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 6.1: residue-conditioned average leaf counts

[[library/applegate_lagarias_1995_tree_distribution/_index|Source digest]]

***

Use the shortcut map `T(n)=n/2` for even integers and `(3n+1)/2` for odd
integers. A depth-`k` inverse tree rooted at `a` unrolls cycles, so the same
integer label can occur at different levels. Prune every node divisible by 3,
and let `N_k^*(a)` count the remaining nodes at depth exactly `k`.
The pruned tree structure depends only on `a mod 3^(k+1)`.

For a fixed integer `j>=1` and residue `l` with `3` not dividing `l`, define,
for `k+1>=j`,

    E_k^*[l mod 3^j] = 3^(j-k-1)
                      sum_{a mod 3^(k+1), a = l mod 3^j} N_k^*(a).

This is the uniform average over root residues extending the fixed class.
There exists a positive constant `W[l mod 3^j]` such that

    E_k^*[l mod 3^j] = (W[l mod 3^j] + o(1)) (4/3)^k

as `k` tends to infinity with `j,l` fixed. No uniformity as `j` grows, and no
individual-root asymptotic, is included in this statement.

**Read status: claims checked; proof not verified.** The definition and
Theorem 6.1 are on printed p. 204 of the
[journal PDF](https://emis.de/ft/51981). The proof continues in Section 6,
using recurrences from bottom branching and the unconditional mean identity
(6.2), attributed there to Lagarias–Weiss. The tree definitions are in
Sections 1–2. This result concerns actual inverse trees averaged over residue
classes; the earlier theorems about random branching processes have different
objects and hypotheses. It can inform congruence-based counting arguments,
provided the averaging operation is preserved in any downstream use.
