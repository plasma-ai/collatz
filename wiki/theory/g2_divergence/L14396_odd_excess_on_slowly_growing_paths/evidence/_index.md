---
name: theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence
desc: |
  Exhaust the possible last negative differences and the
  projected positive odd sources. Check the meeting at
  equality in the spread bound after 23 odd returns.
tags: []
sources: []
created: 2026-12-23T02:50:09Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence

[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_index|..]]

[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/evidence/main.py --quick
~~~

Allow a few seconds for the full check. Both modes use the
repository tools, integers and exact fractions, with no data
files. The full run is needed for the exclusions in the
[[theory/g2_divergence/L14396_odd_excess_on_slowly_growing_paths/_proof|proof of L14396]].

For Section 1, start after the forced pair of gaps at every
$5\le c<400000$ with $c\equiv5\bmod8$. At each state test
both gaps for a meeting before pruning by spread. Compare
extrema as integers with the same power of two as denominator.
Fail on a meeting, an inconsistent offset parity or any
survivor of length 434. The tree has 977349 states, with
greatest depth 433.

For Section 2, follow every positive odd source below 200001
to one, failing if any needs more than 200 returns. At each
return with duration $b$ and count $r$, take all $d\ge0$ with
$2^{b+d}<3^r$ and retain the offsets satisfying (5).
Deduplicate the pairs before trying the 200 floor gaps.
All 106239 pairs must be rejected without meeting, with the
last rejection on gap 169.

Quick mode restricts the first search to $c<400$ and the
second to odd sources below 201. This gives 1880 nodes of
maximum depth 139 and 242 pairs rejected by gap 56. Both
modes replay 23 odd returns from 124445904889 and 62222952447,
check the common endpoint 170486354603 and compute the exact
reference spread from all 24 multipliers.

The two reductions to these finite ranges, the families
of realizations, the simultaneous minimum test and the
asymptotic bound are mathematical arguments. The script
does not check them.
