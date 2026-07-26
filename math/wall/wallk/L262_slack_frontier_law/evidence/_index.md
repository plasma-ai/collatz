---
name: wall/wallk/L262_slack_frontier_law/evidence
desc: |
  Machine evidence for L262: entry-letter anchor-preimage sets both
  signs, the margin identity across both INTO-1 censuses, ladder
  consistency below the frontier, the frontier law E_fail(r) =
  min_u [e_u + B_u(r)] at all 14 (sign, r) pairs, the executed spine
  and slack profiles refuting both monotone stakes, the r = 4 entry
  tie decided on branch value, the monotone floor B_u(r+1) >=
  B_u(r) + 1, the threshold IFF on ladder-defined cells, and the
  equal-slack loci {0, 2, 4} at r = 1.
tags: []
sources: []
created: 2026-07-23T23:50:14Z
updated: 2026-07-23T23:50:14Z
---

# wall/wallk/L262_slack_frontier_law/evidence

[[wall/wallk/L262_slack_frontier_law/_index|..]]

[[wall/wallk/L262_slack_frontier_law/evidence/main.py|main.py]]: Exact
integer backward censuses INTO 1 (depth <= 8, E <= 30, both signs):
the entry-letter sets, the margin identity on every census state
with the 183/162 cell counts, ladder consistency, the frontier law
E_fail(r) = min_u [e_u + B_u(r)] at all 14 (sign, r) pairs, the
executed spine and slack profiles refuting both monotone stakes,
the r = 4 entry tie decided on branch value, the winner ledger, the
monotone floor, the threshold IFF, and the equal-slack loci
{0, 2, 4} at r = 1. Quick ~0.1 s, full ~0.2 s.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s with depth <= 5,
window E <= 24, IFF verified for r <= 4; full ~0.2 s at the fenced
caps depth <= 8, E <= 30, all r <= 7) checks, in order: the entry
letters 2^{e_u} = 3u + c within the window are exactly the stated
nine-member anchor-preimage sets, both signs; the margin identity
3^R v_R + c rho = 2^E on every census state, with the INTO-1
censuses realizing exactly 183 (c = -1) and 162 (c = +1) nonempty
cells at full caps; census minimum <= rung prediction at every
ladder-defined cell; the r = 4, c = -1 entry tie e_11 + B_11(4) =
e_43 + B_43(4) = 14 decided on branch value 383 < 869 for u = 43;
THE FRONTIER LAW -- at all 14 (sign, r) pairs the first
ladder-defined budget where the census strictly undercuts the
ladder equals min_u [e_u + B_u(r)] over defined landings; the
executed spine data -- raw spine sums [7,10,12,14,16,18,19]
(c = -1) and [5,9,10,11,13,16,18] (c = +1), defined frontiers with
E_fail <= 19 at every r (never window-limited), slack profiles
[6,7,8,9,10,11,11] (the c = -1 widening stalls at r = 7) and
[6,3,2,1,1,2,2] (the c = +1 floor returns to 2), the irregular
growth increments, and the r = 1 parity gap (only even slacks
defined); the winners at the frontier -- census minimum = best
beater branch value with strict ladder undercut and achiever
sequences [43,43,11,43,11,11,11] / [85,5,5,5,5,5,5]; the monotone
floor B_u(r+1) >= B_u(r) + 1 on every beater spine, both signs;
the threshold IFF -- equality with the ladder exactly on cells with
sigma < sigma_fail(r), every ladder-defined cell, both signs, every
r <= 7; and the equal-slack loci at r = 1 exactly {0, 2, 4} with
every defined depth-2 slack even, both signs. Nothing is written to
`output/`.
