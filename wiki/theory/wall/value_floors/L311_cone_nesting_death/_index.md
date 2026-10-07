---
name: theory/wall/value_floors/L311_cone_nesting_death
desc: |
  L311 (cone-nesting death): the first candidate reader of the
  flat-return hunt -- cone-nesting depth at coast anchors -- is
  dead as a kill mechanism. Strict tightening is universal (the
  cross-anchor quantum is 2 x lag > 0 always), so the functional
  is the anchor count; its divergence merely restates the
  cofinal-coast case hypothesis; and the convergent family 2^j
  realizes exactly j - 1 coasts, so no true integral wall bounds
  what it reads. Proved dead-end verdict; map: T.
tags: []
sources: []
id: L311
statement: |
  Setting as on
  [[theory/wall/value_floors/L310_blindness_boundary/_index|L310]] (the
  shortcut map T, depth v(x) = v_2(x+1), coasts = indices with
  D3 = 0). CANDIDATE: the cone-nesting reader -- at coast anchor
  s_j, the count (or sup-normalization) of prior coast anchors
  whose cones the s_j-cone strictly tightens -- proposed as a
  functional that grows under divergence with cofinal coasts and
  could confront a wall. VERDICT: dead, refuted as a kill
  mechanism, on three exact grounds. (i) UNIVERSALITY: strict
  tightening is automatic -- the cross-anchor quantum equals
  twice the lag, positive at every coast pair on every orbit --
  so the strict-tightening count at anchor s_j equals j
  identically, and the excess beyond the automatic 2 x lag is
  identically zero: the candidate reads the anchor count and
  nothing else. (ii) TAUTOLOGY: the anchor count diverges on a
  tail if and only if coast times are cofinal, which is the
  defining hypothesis of the targeted divergence case; the
  candidate's separation is the case hypothesis restated and
  confronts nothing. (iii) NO WALL: no uniform integral-orbit
  wall bounds the anchor count -- the convergent family 2^j
  realizes exactly j - 1 coasts (D3(2^i) = 0 iff i >= 2 along
  the orbit, with D3(2) = 1 and D3(1) = 3), unbounded over the
  family -- so a wall bounding coast counts on integral orbits
  would be false, and an orbit-dependent bound is the divergence
  question itself.
status: proved
tier: 0
depends_on: [L310]
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/wall/value_floors/L311_cone_nesting_death

[[theory/wall/value_floors/_index|..]]

[[theory/wall/value_floors/L311_cone_nesting_death/_proof|_proof]]: Proof of L311 (cone-nesting death), a textbook dead end: strict
tightening is universal so the functional collapses to the
anchor count; the count's divergence is the cofinal-coast
hypothesis restated; and the convergent family 2^j realizes
unbounded coast counts, so no true integral wall bounds what
the candidate reads.

[[theory/wall/value_floors/L311_cone_nesting_death/evidence/_index|evidence/]]: Machine evidence for L311: strict-tightening count equals the
anchor index at every realized coast anchor, the quantum reads
depth off the coast stratum (teeth), and the 2^j family
realizes exactly j - 1 coasts at j in {2, 3, 8, 32, 64, 128,
200} with the boundary values D3(2) = 1, D3(1) = 3 pinned.
Quick ~0.5 s, full ~1 s; exit 0 = green.

***

**Significance.** The first gate of the reader hunt, and a clean
specimen of a candidate that dies at the arithmetic rather than
at an exhibit: the collapse lemma of
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]] already
reduces cone geometry to lags, and this page shows the counting
sector of that reduction is empty of content. The design lesson
is binding on every later candidate shape: a reader must carry a
CONFRONTABLE value -- bounded on integral orbits by a committed
or provable wall, or forced upward by divergence at a rate a wall
reads. Anchor-counting functionals carry neither. The value
sector of the lag sequence, where confrontation is possible, is
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]].

**Conventions.** As on L310. "Strictly tightens" means the newer
cone's bound is strictly lower at every future offset; by L310's
collapse lemma the tightening amount is exactly twice the lag.
The candidate's classification under L310's boundary: an
anchor-stream functional (class A) -- it factors through no
bounded window and no per-point column -- so it passes the gate
into evaluation and dies on its own arithmetic, not by the
boundary kills.

**Scope.** The death covers the candidate as registered: nesting
counts and sups of coast-cone tightening. It does not cover
lag-VALUE functionals -- those are the live candidate evaluated
on [[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]]. The 2^j
family is realized convergent data (orbit facts); no divergence
statement rides on it.

**Area frame.** [[theory/wall/_index|The wall chapter's grading vocabulary
has this claim as a pure dead-end verdict: the first reader
candidate of the flat-return hunt is killed at the arithmetic —
collapses to the anchor count, restates the case hypothesis,
admits no true integral wall — and the binding residue is the
design lesson that a reader must carry a confrontable value]].

**Standing.** Proved dead-end verdict (see
[_proof.md](_proof.md)); the universality is L310's collapse lemma
plus positivity of lags, the no-wall family is a two-line D3
computation. Machine evidence green in quick and full modes: the
strict-tightening count equals the anchor index at every realized
coast anchor of the documented battery; the 2^j family's coast
count is exactly j - 1 at j in {2, 3, 8, 32, 64, 128, 200} with
the boundary values D3(2) = 1, D3(1) = 3 pinned.

## Roadmap

- [x] Proved dead-end verdict on all three exact grounds --
  universality (the collapse plus lag positivity), tautology (the
  count restates the case hypothesis), no wall (the 2^j family) --
  with machine evidence green in quick and full modes.

Closed -- nothing open; a textbook dead end whose design lesson (a
reader must carry a confrontable value) binds later candidates; the
live value sector is
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]].
