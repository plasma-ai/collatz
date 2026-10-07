---
name: theory/wall/wallb/d2_d3/L646_spine_window_family
desc: |
  L646 (the event spine, the window law, and the in-window family):
  the states between head and margin event are one deterministic
  forward Syracuse chain per event state (t, m); an event is inside
  the level-l compared window iff j + S_j <= beta_j + 2l - 2; no
  m = -1 event is ever l=1-in-window; the in-window m = -1 events
  at l = 2 are exactly the family (3^(t+3)+5)/16, t = 0 mod 4, at
  every scale, with the firing lemma closed. Candidate proof,
  tier 0. Map: T, q = 3.
tags: []
sources: []
id: L646
statement: |
  CONVENTIONS (L247's backward search and L645's objects, restated
  in-statement). q = 3; steered backstep
  3 x_{i+1} = 2^(a_i+1) x_i - 1, a_i the least a >= 0 with
  (x_i << a) mod 9 in {2, 8}; beta = bitlen, cut B = 3*2^(beta-2),
  margin m(x) = x - B, deep iff m <= 0; bump level l in {1, 2}; the
  compared window of a head h at level l is the 4^l h companion's
  stage length (deficit bitlen - 1, each odd backstep burns
  1 + deep, jam row included). A margin event at epoch j is the
  first deep(x_j) != deep(y_j); S_j is the head's gap-word sum
  through epoch j.
  (S, spine.) If a margin event at epoch j has m_j = m and
  t = beta_j - 2, then x_j = 3*2^t + m, and the states between head
  and event are forced: x_{j-k} = z_k, the forward orbit
  z_{k+1} = (3 z_k + 1)/2^(v2(3 z_k + 1)) of z_0 = x_j, with
  realized gaps g_k = v2(3 z_k + 1) - 1. The backward orbit of a
  head retraces the chain iff steer(z_{k+1}) = g_k at every step
  below it; the head may also be an even variant 2^r z_j exactly
  when r + steer(2^r z_j) = g_{j-1} (legal one depth past the odd
  chain's death, never deeper). For m = -1:
  (S1) z_k = 3^(k+1) 2^(t-k) - 1 for k <= t-1, with gap g_k = 0
  for k <= t-2 and z_k == 8 (mod 9), legal, for 1 <= k <= t-1;
  (S2) the gate z_t = (3^(t+1)-1)/2^V, V = v2(3^(t+1)-1) = g_{t-1},
  is legal iff V = 1 iff t is even;
  (S3) For m = -1 the event is on L645's positive-drift arm. On
  the agreed prefix ending at the first event, repaired L645(T5)
  gives the necessary condition zeta_j > 1. The zero-gap segment
  has zeta_j < 1 for j <= t+1, so every m = -1 event has t even
  and j >= t+2. (S4) g_t = v2(t+2) (LTE on (3^(t+2)-1)/2), so
  g_t = 1 iff t == 0 (mod 4).
  (W, window law.) An event at epoch j lies inside the level-l
  compared window iff j + S_j <= beta_j + 2l - 2. (The deficit burn
  j + #deep and the bit-length drift
  beta_j = bitlen(head) + S_j - #deep cancel the deep counts
  exactly.)
  (F1, the l=1 kill for m = -1.) No m = -1 margin event lies inside
  the l = 1 window: j + S_j >= (t+2) + V + g_t >= beta_j + 2 >
  beta_j. This holds for every head variant (the even-variant shift
  r <= g_{j-1} cannot remove the gate or g_t contributions).
  (F2, the family.) The in-window m = -1 events at l = 2 are
  exactly, for every t == 0 (mod 4), head_t = (3^(t+3) + 5)/16,
  with the event at epoch t+2, state 3*2^t - 1, window t+3 (the
  last compared row). Integrality of head_t iff t == 0 (mod 4);
  head_t == 2 (mod 9) and z_{t+1} == 1 (mod 9) make every retrace
  step legal by fixed residues. Members t = 4, 8, 12 are the three
  events of record (137, 11072, 896807); the family crosses the
  2^60 floor at t = 40 and at every member beyond. The firing is
  proved by the companion's closed form
  y_j = 2^(c_j) 3^(t+3-j) + r_j with r_j the steered backward orbit
  of 5 (t-independent steering while the 3-part is >= 9), the
  contraction q_{j+1} < q_j/3 from q_3 = 11/64, and
  m(y_{t+2}) = r_{t+2} > 0 against the base's m = -1; the base word
  is (0,1,1,0^(t-1)) by fixed residues, and x_2's retrace legality
  (v2(t+2) = 1) IS the t == 0 mod 4 condition.
  MACHINE CAPS. Spine structure S1-S4 asserted for t = 2..120; the
  complete event-state box t <= 120 for -11 <= m < 0 and t <= 60
  for 0 < m <= 7 at depth t+60 (7492 candidate walks, 1394 distinct
  events) has its window law asserted on every event, exactly 30
  in-window events — the family exactly — zero in-window l = 1
  events, zero heads with both levels margined in-window, 21
  in-window events at heads >= 2^60; the firing lemma asserted
  member by member for all 100 members t <= 400 (largest 635 bits);
  the twin (3n-1) spine differs in every compared row. All
  arithmetic exact. The repaired S3 consumption is additionally
  checked on the regenerated 501-prefix/55-event forward sweep and
  on all 243 first events in L645's original corpus; every
  event-successor row is checked only against the new
  state-dependent general law, never against S3. [map: T; q = 3
  committed domain]
status: proved
tier: 0
depends_on:
  - L645
created: 2026-07-30T11:30:29Z
updated: 2026-10-07T20:45:39Z
---

# theory/wall/wallb/d2_d3/L646_spine_window_family

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L646_spine_window_family/_proof|_proof]]: Proof of the spine (forced descent, segment/gate legality by
residues, the even-variant law), the window law (deficit ledger),
the l=1 kill for m = -1 (forced gap contributions), and the
family (window equality, integrality, fixed-residue legality, and
the closed firing lemma via the companion's closed-form orbit).

[[theory/wall/wallb/d2_d3/L646_spine_window_family/evidence/_index|evidence/]]: Machine evidence for L646, two legs: the spine inventory (S1-S4
structure for t <= 120, the complete event-state box with the
window law asserted on every one of 1394 events, in-window census
= the family exactly, twin scoping) and the family firing lemma's
member-by-member structural asserts for all 100 members t <= 400.
Standard library only; exit 0 = green.

***

Author-recorded (tier 0); every clause is a candidate proof — exact
integer arithmetic throughout, no analytic input; the machine checks
are all-assert but finite while the residue arguments are uniform in
t — pending fresh-context adversarial verification. Composes on
[[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|L645]] (T1-T3's
objects and the envelope) inside
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|margin_events]]
(L247's F-a door), whose page carries the consequences: the m = -1
class is killed on the l = 1 arm, floor-guarded avoidance is dead at
every scale (the family), and the open l = 1 classes are m <= -5 and
m > 0. On 2026-10-07 the statement's S1 ranges were corrected from
"== 8 (mod 9) with gap 0, legal, for k <= t-1" to gap g_k = 0 for
k <= t-2 and residue 8, legal, for 1 <= k <= t-1, with the gate gap
g_{t-1} = V named in S2, by direct computation from the statement's
own definitions (t = 4: z_0 = 47 == 2 (mod 9), g_3 = 1), as the
spine inventory's S1 asserts already check. On 2026-10-07 the
proof's S1 and S2 index slips were repaired (gap 0 for k <= t-2,
residue 8 for k >= 1, gate legality as steer(z_t) = g_{t-1} = V
decided by z_t == -2^(-V) (mod 9)), and its S3 step now computes
zeta_j from the spine gaps (zeta_{t+1} = 1 - (2/3)^t/3 once the gate
forces V = 1) and cites L645 T5 only for the requirement zeta_J > 1.

FRAGMENT-SURVIVAL NOTE. A batch fresh-context verification refuted
old L645's all-epoch
recurrence, but independently reconstructed L646's spine, window
and family clauses. S3 consumes only repaired L645's positive-drift
agreed-prefix envelope, which remains valid through the first
event. No post-event head-free recurrence is consumed anywhere in
S1-F2. This author-recorded repair does not itself promote the row;
a fresh whole-row cycle remains owed.

**Wall-custody pricing.**
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] (tier 0,
author-recorded, kernel declaration retained) /
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] (tier 0,
author-recorded, kernel declaration retained): the window law
removes the archimedean route entirely — in-window-ness is a word
condition, not a CF-ladder decision; the CF terrain prices what
remains of L645's Case B (gap-rich words).
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1):
not consumed — and load-bearing in absence: the family shows no
irrationality-measure strengthening could have proved the refuted
avoidance statement.
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0,
author-recorded): sign consumption exhibited by run — the twin spine
differs in every compared row; the family constant +5 is a composed
+1-carry. The constant-stride ghost (L34, bare id) has no
steered-backstep states and no spine.

**What is explicitly NOT claimed.** No door closure: blocking
(both-l in-window at one head) is neither proved impossible nor
exhibited — the remaining obligation is stated exactly on the
margin_events door.

**How to verify.** Run from the repo root (standard library only,
~1 min):

```sh
python3 wiki/theory/wall/wallb/d2_d3/L646_spine_window_family/evidence/main.py
```

## Roadmap

- [x] Spine, window law, l=1 kill for m = -1, and the family with
  the closed firing lemma recorded; both machine legs green.
- [x] Consequences folded into the margin_events door's frontier
  prose.
- [ ] VERIFY DEBT: fresh-context adversarial verification owed;
  tier 0 until that pass lands.

**Next:**

1. Empty the boundary layer on the m <= -5 class
   ([[theory/wall/wallb/d2_d3/L643_margin_gate_theorem/_index|L643]]'s
   <= 3-step layer), which closes P- outright.
2. Extend the box sweep's completeness certificate (the window law
   prune) to a wider margin range if a consumer needs it; the
   uniform-in-t residue arguments are the object the verify pass
   should attack first.
