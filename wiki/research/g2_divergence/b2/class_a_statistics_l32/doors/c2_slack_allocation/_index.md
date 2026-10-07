---
name: research/g2_divergence/b2/class_a_statistics_l32/doors/c2_slack_allocation
desc: |
  Walled door: refute the theorem by designing a class-A member that
  allocates Ax3's full C2 N^(1/2) slack to every heavy itinerary
  word, inflating the heavy mass past the claimed density. Walled by
  the proof's own counting: at fixed depth the slack totals o(N),
  and part (ii) counts at depth k* = ceil((7/20) log2 N), inside
  Ax3's k <= (1/2) log2 N range, where at most 2 N^(7/20) words
  carry slack, so the slack mass is O(N^0.85) -- no member of A can
  beat the bound.
tags: []
sources: []
status: walled
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T21:02:35Z
---

# research/g2_divergence/b2/class_a_statistics_l32/doors/c2_slack_allocation

[[research/g2_divergence/b2/class_a_statistics_l32/doors/_index|..]]

***

**Status: walled** (by the proof's own counting -- the brick is
[_proof.md](../../../../../../theory/g2_divergence/b2/L32_class_a_statistics/_proof.md), a theorem, not a judgment call).

**The approach.** The theorem's only soft input is Ax3, which allows
each itinerary word an error of C2 N^(1/2). A refuter designs a member
that spends this budget adversarially: allocate
count(w, N) = N 2^(-k) + C2 N^(1/2) to EVERY heavy word, so the
heavy-itinerary mass becomes exp(-k/200) N + #heavy * C2 N^(1/2), and
try to push the second term to order N -- which would break the density
cap and, with it, both parts of the theorem.

**The wall.** The attack dies twice, once per part. In part (i) the
depth k is FIXED as N -> infinity, so the slack term is
O_k(N^(1/2)) = o(N) and the density cap exp(-k/200) survives any
allocation. In part (ii) the depth grows: the proof counts at
k* = ceil((7/20) log2 N), so at most 2^{k*} <= 2 N^(7/20) words carry
slack and the slack mass is at most
2 C2 N^(7/20 + 1/2) = 2 C2 N^(0.85) = o(N).
That cap comes from the proof's choice of depth (with the factor
exp(-k*/200) <= 1 dropped), not from Ax3's depth restriction
k <= (1/2) log2 N, which the proof only has to stay inside: part (i)
counts only at N >= 4^k, and part (ii) checks k* <= (1/2) log2 N for
N >= 2^7. No member of class A can realize the inflated mass.

**What survives the wall.** The attack calibrates the axioms: the
N^(1/2) slack is exactly big enough to admit the area's sparse-witness
constructions (a planted ray contributes O(log N) word-count mass --
inside the budget) and exactly too small to fake bulk statistics. The
door's design also shows where a REAL boundary lies: a class defined
with Ax3's N^(1/2) slack replaced by O(1) is strictly smaller, and its
divergence question is open in one case, an aperiodic-itinerary
divergent member -- that question lives as a door on L49 (two-track
witness), whose family quantifies the slack.
