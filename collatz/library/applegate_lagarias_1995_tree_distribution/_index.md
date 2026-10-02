---
name: library/applegate_lagarias_1995_tree_distribution
title: "The Distribution of 3x+1 Trees"
desc: |
  Inverse-tree statistics and branching models; Theorem 6.1 checked in the journal edition.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# The Distribution of 3x+1 Trees

[[library/_index|..]]

[[library/applegate_lagarias_1995_tree_distribution/applegate_lagarias_1995_tree_distribution.pdf|applegate_lagarias_1995_tree_distribution.pdf]]: ...

[[library/applegate_lagarias_1995_tree_distribution/theorem_6_1|theorem_6_1]]: Positive asymptotic constants for averages of pruned inverse-tree leaf counts.

***

David Applegate and Jeffrey C. Lagarias, *The Distribution of 3x+1 Trees*,
Experimental Mathematics **4**(3) (1995), 193–209,
[DOI 10.1080/10586458.1995.10504321](https://doi.org/10.1080/10586458.1995.10504321).
The inspected [journal full text at EMIS](https://emis.de/ft/51981) has 17 pages
and printed journal pagination. It is distinct from the author's longer
preprint titled *On the Distribution of 3x+1 Trees*. All page references here
use the journal edition. No explicit redistribution grant has been verified.
Held as
[applegate_lagarias_1995_tree_distribution.pdf](applegate_lagarias_1995_tree_distribution.pdf):
316,651 bytes, SHA-256
`cc3df1accda2bf5aa335f31c08215283f3354b4b490c1bfca19baeb98be02390`. Page 1
prints "© A K Peters, Ltd." with the journal's per-page fee code; no license is
stated.

**Read status: claims checked for Theorem 6.1 and its defining average in
Section 6, p. 204**, with the inverse-map and pruning definitions in Sections
1–2. The introduction was read for scope. Proofs and computational tables have
not been independently verified.

The paper studies deterministic backward trees for the shortcut map and compares
their leaf counts with stochastic branching models. Cycles are unrolled, and
nodes divisible by 3 are removed in the pruned trees. This separation matters:
a theorem about a repeated random branching process is not automatically a
statement about every actual inverse tree.

The extracted [[library/applegate_lagarias_1995_tree_distribution/theorem_6_1|Theorem 6.1]]
is instead a deterministic residue-class average. It supplies asymptotic leaf
counts for fixed congruence conditions on the root. The distinction between
this average and a bound for an individual root is the main reusable caution
for inverse-tree research. The source also offers a framework for comparing
local congruence information with probabilistic predictions; its model theorems
and conjectural extremal conclusions need their own readings before import.
