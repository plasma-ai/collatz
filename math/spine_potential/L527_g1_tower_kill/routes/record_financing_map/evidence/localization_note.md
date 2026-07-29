---
name: spine_potential/L527_g1_tower_kill/routes/record_financing_map/evidence/localization_note
title: 'Cluster deepening: P6 no longer needs the carry-finiteness detour'
desc: |
  The one-line derivation of the spike localization from the
  first-attainer identity: for consecutive pd anchors i < j with h
  the anchor immediately before j, 3d_j - 2g_h = Q_i + 2(e_h - e_i),
  replacing the carry-finiteness and last-maximizer detour and
  stopping exactly at the divergent-orbit spike ban.
tags: []
sources: []
created: 2026-07-29T15:45:30Z
updated: 2026-07-29T15:45:30Z
---

# Cluster deepening: P6 no longer needs the carry-finiteness detour

Tier-0 experiment note.

Let \(i<j\) be consecutive pd anchors, and let \(h\) be the anchor immediately
preceding \(j\) in the full anchor stream.  Write \(e_\ell=\rho_\ell+d_\ell\)
and \(g_h=\rho_j-e_h\).  The [05-A]/[03-M1] first-attainer identity gives,
whenever \(Q_i>0\),

\[
Q_i=3d_j-2(\rho_j-e_i).
\]

But \(\rho_j-e_i=(e_h-e_i)+g_h\).  Therefore the score of the terminal hop
\(h\to j\) is exactly

\[
3d_j-2g_h=Q_i+2(e_h-e_i).
\]

In particular it is at least \(Q_i\), and it lands on the pd anchor \(j\).
Under H1 in route (E)'s clearance form, \(Q_i\to\infty\) along the infinite
pd-anchor skeleton.  Applying the displayed identity to each consecutive
pd-anchor pair gives infinitely many distinct terminal hops with
\(3d_j-2g_h\to\infty\).

Thus [02-B2]'s P6 localization is a direct algebraic corollary of the
first-attainer identity and pd recurrence.  It does not need P4's
divergent-orbit carry-finiteness estimate, P5's last-maximizer convention, or
an iteration through a separately proved reset recurrence.  Those statements
may remain useful as pricing information, but they are not load-bearing for
the localization implication.  The surviving obligation is exactly the
spike ban on divergent positive orbits.

