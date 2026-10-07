---
name: research/g2_divergence/b1/faces_only_pessimal_exponent_l150/doors/placement_relabel
desc: |
  Walled door: the placement-relabel approach -- reread the displayed
  f as the friendliest placement (triples {4,6,8},...) and rebracket
  the "true" pessimal floor via f_min = (z^6+z^8)/(1-z^6). Cannot
  work: the start-4 menu has no map realization (realization lemma),
  the displayed f is the kill-smallest termwise minimum, both
  alternative placements are certified supercritical, and the f_min
  recipe double-kills the first triple.
tags: []
sources: []
status: walled
created: 2026-07-23T21:20:00Z
updated: 2026-10-07T21:03:07Z
---

# research/g2_divergence/b1/faces_only_pessimal_exponent_l150/doors/placement_relabel

[[research/g2_divergence/b1/faces_only_pessimal_exponent_l150/doors/_index|..]]

***

**The approach.** Reread the claim's placement labeling: take the
admissible triples to be {4, 6, 8}, {10, 12, 14}, ..., under which the
displayed surviving set {4, 6, 10, 12, ...} kills the LARGEST member of
each triple -- the placement most favorable to the counter. On that
reading the certified bracket (407/1024, 51/128) would be only the
faces-only CEILING, the true pessimal floor would come from killing the
smallest member of each start-4 triple, f_min = (z^6 + z^8)/(1 - z^6),
with a rebracketing run at the ~0.28-0.29 crossing this f_min scouts to
(float only, never certified), and the downstream atlas would reprice
(baseline overpriced by ~0.11, placement value-add underpriced).

**Why this cannot work.** Three independent bricks, each a theorem or an
exact certificate:

1. **No map realization.** Lemma 1 of [L150's _proof.md](../../../../../../theory/g2_divergence/b1/L150_faces_only_pessimal_exponent/_proof.md):
   every fertile odd value has least admissible shift 1 or 2 (the parity
   of the shift is forced by the value mod 3, since 2^k == (-1)^k mod
   3). A triple structure starting at shift 4 describes no backward
   C-step menu at any fertile odd value -- the reread quantifies over an
   empty inventory.
2. **The displayed f IS kill-smallest.** Under the fence's own p = 2
   menu {2, 4, 6, ...}, the sterile phase steps by 3 in the menu index
   (Lemma 2), so the three placements are kill-{2, 8, ...},
   kill-{4, 10, ...}, kill-{6, 12, ...}; the displayed
   f = (z^4 + z^6)/(1 - z^6) is the kill-smallest one and the termwise
   MINIMUM of the three (Lemma 3) -- the placement least favorable to
   the counter, exactly as the statement's parenthetical labels it.
3. **The alternatives are supercritical.** Exact rational certificates
   (`evidence/main.py`): the other two placements have mass > 1 at
   51/128, 27/64, and 21/32 (e.g. M(51/128) > 1.46 and > 1.73
   respectively), so neither placement can move the bracket downward;
   the kill-smallest bracket is the any-placement floor.

The f_min = (z^6 + z^8)/(1 - z^6) successor recipe is additionally
malformed on its own terms: on the true menu it kills both 2 and 4 in
the first triple, and Lemma 2 forces exactly ONE sterile child per
consecutive triple -- a double kill is not a 2-of-3 placement of this
fence. There is no residual open direction here: the pessimal floor is
not an open successor target, it is the certified bracket of the claim
itself.
