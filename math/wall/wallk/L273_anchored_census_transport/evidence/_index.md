---
name: wall/wallk/L273_anchored_census_transport/evidence
desc: |
  Machine evidence for L273: the Lemma T shift battery with doctored
  controls, the half-order involution, the complete min-rep-box
  transport bijection with equal counts both signs, the Lemma N
  residue sweep, the recomputed sign-split slack profiles, the
  entry-letter parity ledger, the coupled spine increment profiles,
  the corrupted-shift negative control, the below-frontier ladder
  schema consistency, and the exact subgroup fence with the q = 7
  emptiness and q = 5 equal-count probe.
tags: []
sources: []
created: 2026-07-23T21:54:06Z
updated: 2026-07-23T21:54:06Z
---

# wall/wallk/L273_anchored_census_transport/evidence

[[wall/wallk/L273_anchored_census_transport/_index|..]]

[[wall/wallk/L273_anchored_census_transport/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.2 s --quick, ~0.8 s full):
Fact W and the order values ord_{3^r}(2) = 2*3^(r-1) for r <= 12, the
Lemma T shift battery with doctored controls, the transport bijection
tau_r on complete min-rep boxes (equal counts 1, 6, 324, 157464 per
sign; involution on classes), the Lemma N residue sweep mod 27, a
corrupted-shift negative control, the sign-split slack profiles and
rung-ledger exhibits recomputed from a fresh census, the coupled spine
increment profiles, ladder-schema consistency below the frontier, and
the exact subgroup fence with the (7, -1) emptiness and the q = 5
equal-count probe.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.2 s with boxes r <= 3
and census budget cap 30; full ~0.8 s with boxes r <= 4 and cap 34)
checks, in order: the order values ord_{3^r}(2) = 2*3^(r-1) with
Fact W 2^(3^(r-1)) = -1 mod 3^r for r <= 12; the Lemma T battery
(2778 replays at r <= 3, both signs: D_r letter shifts at every
position, 2*3^r anchor shifts, doctored non-realized controls); the
transport theorem on complete min-rep boxes -- tau_r maps
realized(+1) onto realized(-1) and back with equal counts per sign
(1, 6, 324, and at full caps 157464) and squares to the identity on
classes; the Lemma N sweep over all odd residues mod 27 at depth 2
(26 residue-sign pairs, letter-identical pattern sets); the
corrupted-shift negative control (3^(r-1) + 1 breaks the bijection
at every box r); exhibit E1 -- both slack profiles recomputed from
a fresh census equal the committed sign-split lists; exhibits E0 +
E2 -- the entry-letter parity split with exact rung lists, the
three window cardinalities (3, 4)/(5, 4)/(5, 6) whose majority
flips, the loop-admitting sets on [3, 33], and the depth-1 budget
minima s = v_2(3 + c); exhibit E2' -- the spine increment-profile
multisets differ across signs with rung labels abstracted; schema
consistency -- the ladder identity is exact at every defined cell
below the frontier, both signs, r <= 6; and the exact fence --
-1 in <2> mod q and q^2 at q = 3, 5, 11, 13 but not 7, 15, the
(7, -1) depth-1 emptiness against (7, +1), and equal q = 5 pattern
counts both signs at r <= 3. Nothing is written to `output/`.
