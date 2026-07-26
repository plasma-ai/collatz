---
name: g2_divergence/c1/L106_deviation_cell_derivation/evidence/verify
desc: |
  Second-route check for L106, preserved from the fresh-context
  adversarial verification round: the m = 3 deviation table verified
  by direct two-rig simulation at l = 15..20 (beyond the filed
  l <= 14), the closed-form trichotomy tested at fresh m in
  {7, 9, 11, 13}, and the window dictionary matched set-exactly
  against simulation at m = 7, 9. Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/c1/L106_deviation_cell_derivation/evidence/verify

[[g2_divergence/c1/L106_deviation_cell_derivation/evidence/_index|..]]

[[g2_divergence/c1/L106_deviation_cell_derivation/evidence/verify/main.py|main.py]]:
three-leg attack re-implemented from the statement alone, with both
rigs simulated step-by-step (no affine shortcuts): verifies the m = 3
deviation table at l = 15..20 — the region the primary's direct leg
(l <= 14) never reaches, where the (16,6) and (17,6) cells live —
tests the closed-form trichotomy at fresh m in {7, 9, 11, 13} against
direct two-rig simulation, and checks the window dictionary by exact
set equality at m = 7, 9. Exit 0 iff the attack fails to kill;
`--quick` trims only leg A's top level 20 -> 17.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the C1 band during L106's adversarial verification round and is
committed verbatim, except for a one-line quick gate (leg A's direct
table stops at l = 17 instead of l = 20 under `--quick`; both cells
in that region, (16,6) and (17,6), stay covered, and legs B and C
run at full strength). It is fully independent of the primary
[[g2_divergence/c1/L106_deviation_cell_derivation/evidence/_index|evidence]]
harness: no affine shortcuts on the direct side -- both rigs are
simulated step-by-step per class.

**What it closes.** A verifies the m = 3 table at full range: every
class at l = 15..20, j <= 7, is simulated in both rigs and the count
differences must equal the recorded cells -- the region the filed
evidence's direct leg (l <= 14) does not reach, where the (16,6) and
(17,6) cells live. B tests the trichotomy at fresh m in
{7, 9, 11, 13}, never touched by the filed evidence: the closed-form
column openings c* = (m^l - 2^l)/(m - 2), s* = -c* m^{-l} mod 2^l,
u* = (m^l s* + c*)/2^l against direct two-rig simulation at l <= 10,
j <= 5 -- zero cells below d_j = ord_{2^j}(m) and Delta(d_j, j) =
trichotomy(u* mod 2^j). C is a mutation-grade dictionary check: the
window-pinned state sets equal simulated state sets for m = 7, 9 at
l <= 9 (a wrong window edge or congruence side breaks set equality).

**Running it.** `python3 main.py` (~7 s; `--quick` ~1 s shrinks only
leg A's top level 20 -> 17; exit 0 = green).
