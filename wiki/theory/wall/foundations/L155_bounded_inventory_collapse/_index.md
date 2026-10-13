---
name: theory/wall/foundations/L155_bounded_inventory_collapse
desc: |
  L155 (bounded-inventory channel collapse): along any arrival
  sequence of a positive C-orbit at germs of bounded inventory
  (q_i + |r_i| <= B), the depth sequence is a deterministic read-out
  of the arrival values and carries no more information -- depths
  force value floors, never conversely. The inventory hypothesis is
  necessary: an explicit word family gives germ points converging to
  1, so the bounded orbit 1 -> 4 -> 2 realizes unbounded depths at
  values <= 4. Proved; map: C.
tags: []
sources: []
id: L155
statement: |
  Charter map C on Z_2 (odd x -> 3x + 1, even x -> x/2; the shared
  tools package fixes the definition; v_2 is the 2-adic valuation,
  extended to rationals with odd denominator). Germs are rational
  points x = r/q of Z_2, q >= 1 odd, r nonzero, gcd(r, q) = 1, as in
  L110; at negative germs write r = -P, P > 0. Let n_0, n_1, ... be
  a positive integer C-orbit and (x_i, d_i, t_i) any sequence of
  germ arrivals: times t_i with d_i = v_2(n_{t_i} - x_i) >= 1 at
  germs x_i = r_i/q_i. Suppose the sequence has BOUNDED GERM
  INVENTORY: q_i + |r_i| <= B for a fixed B (equivalently
  q_i + P_i <= B at negative germs). Then:
  (1) READ-OUT: each depth is the deterministic function
  d_i = v_2(q_i n_{t_i} - r_i) of the arrival value and the germ --
  the depth sequence carries no information beyond the arrival
  values and germs.
  (2) FLOOR: at negative germs, n_{t_i} >= (2^{d_i} - P_i)/q_i and
  n_{t_i} >= (2^{d_i} - B)/B, so unbounded depths force unbounded
  values along the sequence. The converse fails: values never
  force depths (arrivals of arbitrarily poor saturation exist at
  every scale).
  Consequently any candidate divergence mechanism whose input is
  the depth sequence alone is equivalent, at bounded inventory, to
  one reading the arrival-value 2-parts along the orbit.
  (3) NECESSITY of the inventory hypothesis: for j >= 1 the words
  w_j = (100)^j (10)^j are realizable expanding golden-mean words
  (a = 2j odd symbols, e = 3j even symbols, no adjacent 1s,
  expansion 3^{2j}/2^{3j} = (9/8)^j > 1) whose germ points x_j
  satisfy x_j - 1 = 2 (3^j - 2^j) 4^j / (8^j - 9^j), so
  v_2(x_j - 1) = 2j + 1 exactly and x_j -> 1 in Z_2. The BOUNDED
  orbit 1 -> 4 -> 2 therefore realizes arrival depths 3, 5, ...,
  2j + 1, ... unbounded at values <= 4; the inventory
  q_j + |r_j| >= 2^{2j + 1} is unbounded, and the per-germ floor is
  vacuous along the sequence. Over germ sets of unbounded inventory
  even orbit BOUNDEDNESS is invisible to the depth sequence, so a
  depth-record reader carrying no explicit inventory bound cannot
  distinguish bounded orbits from divergent ones at all. [map: C]
status: proved
tier: 0
depends_on: [L110]
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:41:04Z
---

# theory/wall/foundations/L155_bounded_inventory_collapse

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L155_bounded_inventory_collapse/_proof|_proof]]: Proof of L155 (bounded-inventory channel collapse): the read-out
and floor are L110(i) applied along the sequence under the
inventory bound; necessity is the exact fixed-point computation of
the witness family (100)^j (10)^j, whose germ points converge to 1
with v_2(x_j - 1) = 2j + 1.

[[theory/wall/foundations/L155_bounded_inventory_collapse/evidence/_index|evidence/]]: Machine evidence for L155: exact reproduction of the witness
family (100)^j (10)^j to j = 40 (word validity, closed-form fixed
point, valuation 2j + 1, realizability, inventory blow-up, the
bounded orbit 1 -> 4 -> 2 arriving at depth 2j + 1), the pinned
B = 200 necessity contrast, and the corrected floor with read-out
determinism on the full bounded-inventory germ grid.

***

**Significance.** This page is the corrected sequence-level form of the channel
collapse that [[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]](iv)
states per germ: depth sequences carry no more than arrival values ALONG
BOUNDED-INVENTORY GERMS. The qualifier is the content. The per-germ floor
L110(i)(b) is exact at every fixed germ, yet promoting it to a germ-varying
arrival sequence without an inventory bound is false -- clause (3)'s witness
family produces a BOUNDED orbit realizing unbounded arrival depths, because the
germs themselves march toward the orbit 2-adically. The corrected clause turns
this into a falsifier constraint for the entry-tracking gap (the
[[research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking/_index|entry_tracking]]
door on [[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]]): any sound
mechanism must read WHERE arrivals land -- residue class, cycle phase,
[[theory/wall/foundations/L94_entry_chaining_rigidity/_index|L94]]'s tie condition --
and must carry an explicit germ-inventory bound; depth-record readers without
one see nothing. The cousin sharpens the constraint: the believed-divergent 5x+1
orbit of 7 finitely realizes the growing-depth-record configuration (L110's
evidence), so depth-only mechanisms also fail the map-genericity filter of
L65(iii)'s constraint stack.

**Conventions.** Map and germ apparatus are L110's; the witness
words are golden-mean words in L65's sense, and their germ points
are the affine fixed points of the word maps. The word (100)^j is
the j-fold block of the affine map n -> (3n + 1)/4 (fixed point +1,
slope 3/4) and (10)^j the j-fold block of n -> (3n + 1)/2 (fixed
point -1, slope 3/2); the composite fixed-point equation is
elementary and gives the closed form in the statement.

**The general authoring rule.** The repair this page encodes is
worth stating once, plainly: per-germ facts hold at a FIXED germ;
sequence-level sentences must carry an explicit inventory bound.
The measurand "depth at the germ set" is not the measurand "depth
at a germ", and the two differ by exactly the witness family here.

**Scope.** This page DOES: collapse the depth-only channel at
bounded inventory (read-out + floor), and prove the hypothesis
necessary by explicit construction. It DOES NOT: bound anything at
unbounded inventory (the witness shows nothing survives there);
prove any no-divergence statement; or bound tie-chain length or
cold-re-entry count. The floor direction is one-sided exactly as in
L110(iii)(c): values never force depths.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the deep-arrival lane's brick against depth-only mechanisms: at
bounded inventory the depth channel collapses onto arrival values,
and without an explicit inventory bound a depth-record reader
cannot even distinguish a bounded orbit from a divergent one — so
any mechanism pressing the lane's open gap must read where arrivals
land, not how deep]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. On 2026-10-07 the statement's floor (2) was corrected
from the chain n_{t_i} >= (2^{d_i} - P_i)/q_i >= (2^{d_i} - B)/B, whose
middle inequality fails when 2^{d_i} < P_i (B = 10, germ -9, n = 1,
d = 1: -7 < -4/5), to the two floors n_{t_i} >= (2^{d_i} - P_i)/q_i
and n_{t_i} >= (2^{d_i} - B)/B, each of which holds (L110(i)(b); the
second directly when 2^{d_i} >= P_i and trivially otherwise), with the
matching repair of the proof's section (1)-(2); and the proof's
section (3) justification that the per-germ floor is <= 1 was
corrected from "x_j > 1 makes r_j positive" (the germs x_j are
negative: x_1 = -7, x_2 = -143/17) to the depth-value lock
q_j + P_j >= 2^{2j + 1}.

## Roadmap

- [x] Proved: read-out and floor at bounded inventory, with the
  necessity of the inventory hypothesis proved by the explicit witness
  family (100)^j (10)^j ([_proof.md](_proof.md)).
- [x] Machine evidence: the witness family reproduced exactly to
  j = 40, the pinned B = 200 necessity contrast, and the corrected
  floor with read-out determinism on the full bounded-inventory germ
  grid.
- [ ] Independent fresh-context adversarial verification -- recorded at
  tier 0 by its author, while
  [[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]] (tier
  0 as well, read live) already defers its clause (iv) here.

**Next:**

1. Send the card through an independent adversarial verification: the
   supersession of L110(iv) makes it load-bearing, so the tier trigger
   has fired.
