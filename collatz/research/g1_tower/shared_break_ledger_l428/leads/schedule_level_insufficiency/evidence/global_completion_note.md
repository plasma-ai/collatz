---
name: research/g1_tower/shared_break_ledger_l428/leads/schedule_level_insufficiency/evidence/global_completion_note
title: 'Deepening: every finite spike staircase has a convergent global realization'
desc: |
  The completion argument: the parity-cylinder affine law completes
  every finite spike staircase by a power-of-two tail to an orbit
  reaching 1, upgrading suffix records to global pd anchors on a
  convergent completion -- the residual obstruction to any spike ban
  is global, never finite-cylinder.
tags: []
sources: []
created: 2026-07-29T15:45:30Z
updated: 2026-07-29T15:45:30Z
---

# Deepening: every finite spike staircase has a convergent global realization

***

Tier-0 experiment note.

For the schedule checked by `probe.py`, let the \(k\)-th deep anchor have
\[
d_k=2k+3,\qquad \rho_k=k^2+5k.
\]
Between consecutive deep anchors is a shallow depth-\(1\) anchor, and every
even gap is \(1\).  Hence
\[
U_k=3d_k-2\rho_k=9-4k-2k^2
\]
strictly decreases, while the intervening shallow score is smaller than the
next deep score by \(6k+8\).  The shallow-to-deep hop has spike
\[
3d_{k+1}-2=6k+13.
\]
Thus any finite initial schedule has arbitrarily many increasing spikes, each
landing on a suffix-record deep anchor.

These can be made **global** pd anchors of a positive orbit that reaches
\(1\), not merely records at a truncated horizon.  For completeness, use the
parity-cylinder lemma.  A length-\(n\) parity word with \(q\) odd letters has
a residue \(r\bmod2^n\) and an integer \(A=T^n(r)\) such that
\[
T^n(r+k2^n)=A+3^qk\quad(k\ge0).
\]
End the prescribed word at its final odd letter.  Then \(A\not\equiv0\pmod3\).
Since \(2\) generates \((\mathbb Z/3^q\mathbb Z)^\times\), choose a sufficiently
large \(t\) with \(2^t\equiv A\pmod{3^q}\), and put
\(k=(2^t-A)/3^q\).  The positive seed \(r+k2^n\) realizes the whole prescribed
spike word, then reaches \(2^t\), and then halves to \(1\).  Choosing \(t\)
large also puts every later score below the last prescribed deep score, so
all prescribed deep landings are global pd anchors.

Consequently, for every \(L\) there is a **convergent** positive orbit with
\(L\) increasing genuine-coupling spikes landing on global pd anchors.
Therefore no bounded-window or finite-prefix consequence of the autonomous
\((d,m)\)-coupling can prove the divergent-orbit spike ban.  The unresolved
step is necessarily global and divergence-discriminating; this construction
does not give one positive divergent orbit or falsify the ban itself.

