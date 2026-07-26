---
name: g2_divergence/c1/L56_anchored_ray_family/evidence/verify
desc: |
  Second-route check for L56, preserved from the fresh-context
  adversarial verification round: a raw forward-simulation depth
  oracle matched set-exactly against BFS at depths 1..5, closed
  forms probed at the anchor boundaries u_j -+ 1 for j <= 30, leaf
  recursion pushed to F_4, word bounds with a tightness control, and
  a mirror-side BFS soundness check. Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/c1/L56_anchored_ray_family/evidence/verify

[[g2_divergence/c1/L56_anchored_ray_family/evidence/_index|..]]

[[g2_divergence/c1/L56_anchored_ray_family/evidence/verify/main.py|main.py]]:
re-implemented from the statement alone: a depth oracle by raw
step-by-step forward simulation (no oddpart/chain shortcut) is
matched set-exactly against BFS from the trunk anchors at depths
1..5 up to 20001, one depth beyond the filed evidence. Closed forms
are probed exactly at the anchor boundaries u_j -+ 1 for j <= 30,
the leaf recursion is pushed to F_4, word bounds get a tightness
control, and a mirror-anchor BFS confirms every member reaches 1
under Cm with 5 absent from every mirror level.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the C1 band during L56's adversarial verification round and is
committed verbatim (no quick gate was needed: the full run finishes
in ~0.1 s and the script tolerates the `--quick` flag). It is fully
independent of the primary
[[g2_divergence/c1/L56_anchored_ray_family/evidence/_index|evidence]]
harness: the depth oracle counts odd values by raw step-by-step
forward simulation of C until the first power of 2, with no
oddpart/chain shortcut.

**What it closes.** A matches that raw-forward depth oracle against
BFS generation from trunk anchors, set-exact at depths 1..5 up to
20001 -- one depth beyond the filed evidence. B probes the closed
forms (b) exactly at the anchor boundaries x = u_j - 1, u_j, u_j + 1
for j <= 30 (x up to ~4^30), where the counts must jump exactly at
u_j. C pushes the leaf recursion (c) to F_4 (parents A_3) at seven x
values including boundary-adjacent ones. D checks the word bound
(d)(ii) at depths 1..5 and (d)(i) with a tightness control (u = 1
comes within 2 of the per-node bound). E runs a mirror BFS from the
mirror anchors (2^(2j+1)+1)/3: every generated member at depths 1..3
up to 50001 reaches 1 under Cm by raw simulation, the one-in-three
leaf law holds on the mirror side, and 5 never appears in any mirror
level (non-transport completeness).

**Running it.** `python3 main.py` (~0.1 s; `--quick` is the same run
-- no gate needed; exit 0 = green).
