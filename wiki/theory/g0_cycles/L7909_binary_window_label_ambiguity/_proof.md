---
name: theory/g0_cycles/L7909_binary_window_label_ambiguity/_proof
desc: "Overlapping binary windows determine two rows only up to independent label swaps across separated disagreement components."
tags: []
sources: []
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:39:01Z
---

# theory/g0_cycles/L7909_binary_window_label_ambiguity/_proof

***

One-bit marginals are projections of the r-bit windows. They fix all
agreement bits and the disagreement set. At a disagreement position,
exactly one row has bit 1, so specifying its label determines the two
bits there.

A window containing two disagreement positions fixes their relative
labels: its two words say whether their 1 bits lie in the same row
or different rows. Consecutive disagreements at distance less than r
lie in a common window. Their relative labels propagate throughout
each connected component. Hence each component has at most two
possible orientations.

When the gap between consecutive disagreement positions is at least
r, no r-bit window contains positions on both sides. Exchanging the
row labels on either whole component therefore preserves every
window. Agreement bits between components are unchanged. Thus the
component orientations are independent and exhaust the possibilities.
There are $2^C$ labeled orientations, and exchanging all labels pairs
them into $2^{C-1}$ distinct unordered pairs. Upper zero bits are
agreement bits and add no constraint between components.

For the anchor version, select a disagreement position j. Its two
possible labels distinguish the rows. The unordered joint distribution
of the bit at j with the bit at each k then fixes both bits at k,
including agreement bits. This recovers the pair up to exchanging
both labels at every position.

For example, $65\mathbin{\mathrm{xor}}164=229$ has disagreement
positions $\{0,2,5,6,7\}$. At $r=3$ its components are $\{0,2\}$ and
$\{5,6,7\}$. Exchanging just the first gives the different pair
$\{68,161\}$ with identical three-bit windows. At $r=4$ all positions
join, so those pairs are distinguished. This does not assert failure
for every fixed window length or a universal sufficient window length
for the Collatz problem.
