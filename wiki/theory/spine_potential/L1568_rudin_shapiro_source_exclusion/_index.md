---
name: theory/spine_potential/L1568_rudin_shapiro_source_exclusion
desc: A three-row polynomial determinant proves a priced two-adic Rudin-Shapiro exclusion and its finite integer-source bound.
tags: []
sources: []
id: L1568
statement: |
  Let r_n=(-1)^popcount(n & (n>>1)), R(X)=sum r_n X^n,
  and S(X)=R(-X). Let q=2^a with a>=1 and let p>q be odd.
  If q^11>p^9, then 1,R(q/p),S(q/p), evaluated in Q_2,
  are linearly independent over Q. Without the strict inequality,
  for either sign sigma in {-1,1}, every integer chain
  q*y_(j+1)=p*y_j+(p-q)*(1+sigma*r_j)/2, 0<=j<N,
  satisfies q^(11t)<=1120*(abs(y_0)+1)*p^(9t)
  whenever t is a power of two and N>=11t.
  Under the strict inequality there is no infinite such integer
  chain. More generally, no infinite integer chain with two
  distinct fixed integer forcing values can be coded by either
  sign of any fixed suffix of r_n. If t>=4 and
  (q/p)^t<(p-q)*(q/p)^3/(6p), the normalized finite bound
  improves to q^(11t)<=320*(abs(y_0)+1)*p^(7t).
  Hence normalized infinite integer chains are excluded already
  when q^11>p^7. At this stronger threshold, positive integer
  chains with two distinct nonnegative fixed forcing values,
  coded by either sign of a fixed suffix, are also excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T08:40:46Z
updated: 2026-10-29T09:20:04Z
---

# theory/spine_potential/L1568_rudin_shapiro_source_exclusion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/_proof|_proof]]: Explicit polynomial rows, a nonzero rational determinant, its full denominator and its binary divisibility prove the structured exclusion.

[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/evidence/_index|evidence/]]: Exact polynomial, finite-source, native-guard and degeneracy checks for the coupled determinant and its priced prefix repair.

[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/prefix_price|prefix_price]]: A finite-defect extension retains its joint denominator, while a literal arbitrary-prefix encoding spends more than its binary contact gains.

[[theory/spine_potential/L1568_rudin_shapiro_source_exclusion/source_selected|source_selected]]: Integer-source separation selects the cheapest fixed minor and improves the structured threshold to q^11 greater than p^7.

***

The fixed suffix conclusion uses the same $p,q$ and the recurrence
$q y_{j+1}=p y_j+C_j$, where $C_j$ takes two distinct integer
values according to $r_{j+b}$, for a fixed $b\geq0$.
No boundedness or sign condition on the integer states is needed.

For shortcut Collatz this excludes a fixed Rudin-Shapiro ordering, and
any fixed suffix of that ordering, of each of the block pairs
${110,101}$, ${1101110,1110110}$, and
${11110111000,11110110100}$. The complete binary languages remain
open: an arbitrary ordering need not have this structure. No reduction
of an arbitrary divergent orbit to a Rudin-Shapiro tail is supplied.

## Verification

Author-recorded, tier 0. The proof displays its integer polynomial
matrix and proves nonvanishing for every rational coefficient direction
at every scale. Its source bound retains all denominator and real-size
costs. The executable checks verify the polynomial identities, finite
integer chains, full native parity guards, every chart coset at the first
scale, and the constant-word degeneracy control. They do not establish
an infinite conclusion by extrapolation. No independent examination or
formalization is claimed, and no external transcendence theorem is used.

From the repository root, run
`uv run --no-sync python wiki/theory/spine_potential/L1568_rudin_shapiro_source_exclusion/evidence/main.py`.

The [source-selected refinement](source_selected.md) improves the
integer-source threshold to $q^{11}>p^7$ with an explicit finite cutoff.
It uses integrality or positive real forcing to prove that one cheaper
minor is nonzero; full linear independence is only claimed at the
original $q^{11}>p^9$ threshold.

## Roadmap

The stated independence and structured-source exclusion are proved.
The [finite-defect repair](prefix_price.md) pays the location of the last
error and records why a literal arbitrary-prefix encoding fails.
The missing arbitrary-source acquisition belongs to
[[research/frontiers|the divergence frontier]]; this theorem supplies
neither a whole pillar nor a strictly weaker keystone classification.
