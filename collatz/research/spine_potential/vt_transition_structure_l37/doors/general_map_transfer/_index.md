---
name: research/spine_potential/vt_transition_structure_l37/doors/general_map_transfer
desc: |
  Door (walled): carry the deterministic spine (ii) to general odd
  (a,b) Syracuse maps, or to the weaker scope v2(a-b) = 1. Walled by
  the converse half of (ii) in _proof.md: the exact spine
  characterizes a - b = 2; explicit witness maps break every wider
  scope.
tags: []
sources: []
status: walled
created: 2026-07-23T12:04:02Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/vt_transition_structure_l37/doors/general_map_transfer

[[research/spine_potential/vt_transition_structure_l37/doors/_index|..]]

***

**The approach.** Read the spine (ii) as a fact about trailing-ones
arithmetic alone and transfer it to other Syracuse maps (an+b)/2^{v}: at
its widest, "every part except the (3,1)-specific branch criterion holds
for any odd a, b"; more cautiously, "the spine holds whenever
v2(a - b) = 1". Either transfer would hand every cousin map a free
deterministic spine and let cousin-kill arguments reuse (3,1) symbol
dynamics wholesale.

**The wall.** Both readings are false, and not by a repairable margin --
the converse half of (ii) in [_proof.md](../../../../../theory/spine_potential/L37_vt_transition_structure/_proof.md) (this claim's own
theorem, so the brick is a theorem) shows the exact spine holds precisely
for the maps with a - b = 2:

- (5,1) (so v2(a-b) = 2) breaks v = 1 outright: n = 3 has t = 2 but
  v = v2(16) = 4.
- (5,-1) and (7,1) (both v2(a-b) = 1) keep v = 1 on t >= 2 but the
  landing t' VARIES -- (5,-1) lands t' = 3, 2, 4 from n = 3, 11, 19;
  (7,1) lands t' = 2, 3 from n = 3, 11; (9,-1) jumps t: 3 -> 5 at n = 7.
  No corrected constant drop exists for these maps: writing
  u = (a-b)/2, the landing valuation is min-capped by v2(u-1) for every
  member of every deep enough class, so the drop t' = t - 1 fails on
  full classes whenever u != 1.

`evidence/main.py` (leg 7) re-runs the witnesses and a systematic scan:
every odd map 3 <= a <= 9, |b| <= 9, a - b != 2 admits a spine
counterexample below 4096, and the a - b = 2 maps (3,1), (5,3), (7,5),
(9,7) admit none.

**What survives.** Consequence for method, not a reopening: cousin-map
arguments must compute their own symbol dynamics from (iv) -- which does
hold for any odd a, b -- rather than borrow the (3,1) spine. Any argument
in the area that leaned on spine transfer for a cousin map is unsound as
stated.
