---
name: theory/wall/wallb/d2_d3/L643_margin_gate_theorem
desc: |
  L643 (the margin-event gate theorem, G1-G4): exact deviation
  identity below any margin event; below the margin's own 2-adic
  gate the chain's descent word and deviation ARE the margin's
  signed Syracuse orbit, every pre-gate row's steering decided by m
  alone; every negative-margin event fires strictly post-gate,
  within d steps (k*+1 <= j <= k*+1+d); an in-window l=1 event with
  m <= -5 is confined to a <= 3-step layer at Q in [t, t+2].
  Candidate proof, tier 0. Map: T, q = 3.
tags: []
sources: []
id: L643
statement: |
  CONVENTIONS (L646's spine objects, restated in-statement). q = 3;
  steered backstep 3 x_{i+1} = 2^(a_i+1) x_i - 1, a_i the least
  a >= 0 with (x_i << a) mod 9 in {2, 8}; margin
  m(x) = x - 3*2^(bitlen(x)-2), deep iff m <= 0; a margin event at
  epoch j is the first deep/shallow disagreement of head h vs its
  4^l companion, with event state x_j = 3*2^t + m (t = beta_j - 2,
  m odd, a unit mod 3). Event-side objects (the chain read DOWNWARD
  from the event; z_k = x_{j-k} is the forward Syracuse orbit of
  z_0 = x_j, L646 S): v_k = a_{j-1-k} + 1, Q_k = sum_{i<k} v_i (so
  Q_j = A_j = t + d, d the offset A_j - beta_j + 2),
  C_k = sum_{p<k} 3^(k-1-p) 2^(Q_p) (the event-side carry;
  zeta_j = C_j/3^j), N_k = 3^k m + C_k (the scaled deviation).
  Margin-orbit objects, intrinsic to m (no chain, no t, no head):
  m_0 = m, w_k = v2(3 m_k + 1), m_{k+1} = (3 m_k + 1)/2^(w_k),
  Qm_k = sum_{i<k} w_i; the GATE k* = min{k : w_k >= t - Qm_k}.
  steer(c) denotes the mod-9 steering gap of the residue class c.
  (G1, deviation identity; no hypothesis.) For every k <= j:
  3^k x_j = 2^(Q_k) x_{j-k} - C_k, equivalently
  x_{j-k} = 3^(k+1) 2^(t-Q_k) + N_k/2^(Q_k), and
  N_k = 3^k (m + zeta_k).
  (G2, governance.) For k < k* the forward orbit's true valuation
  at step k is w_k, and N_k = m_k 2^(Q_k) for k <= min(k*, j):
  below the gate, the chain's descent word and its deviation are
  the margin's own signed Syracuse orbit. Moreover
  x_{j-k} == m_k (mod 9) for 1 <= k <= min(k*, j-1) with
  t - Qm_k >= 0, so the steering LEGALITY of every pre-gate row is
  decided by m alone: steer(m_k mod 9) = v_{k-1} - 1.
  (G3, pre-gate emptiness, m < 0.) Negative orbits stay negative,
  so N_k < 0 while governed, i.e.
  zeta_k = |m| - |m_k| 2^(Q_k)/3^k < |m|. An event at m < 0 lies
  on L645(T3)'s eta_j > 0 arm, on the agreed prefix ending at that
  first event. There T3's event interval gives eta_j > |m| and
  L644(I) (equivalently repaired L645(T5)'s agreed-prefix
  envelope) gives eta_j < zeta_j. Hence zeta_j > |m|, i.e.
  N_j > 0. Hence k* < j: every negative-margin event fires
  strictly after its margin's own 2-adic gate -- at every margin,
  in every window, at every scale.
  (G4, the boundary layer.) At the gate Q_{k*+1} >= t; each later
  step adds >= 1; and Q_j = t + d exactly. Hence for every m < 0
  event with odd head (an even head 2^(e0) h' adds e0):
  k* + 1 <= j <= k* + 1 + d.
  CONSEQUENCE FOR THE DOOR. An in-window l=1 event with m <= -5
  (d <= 2) must fire within THREE steps of its margin's gate. The
  whole remaining P- obligation lives in an explicit <= 3-step
  layer at Q in [t, t+2], on a spine whose pre-gate rows are
  m-intrinsic (G2) and whose head is the door's algebraic locus
  h = (3^(j+1)+r)/2^dd, dd <= 2 (L644 (L)), read state-side.
  MACHINE CAPS. Asserted at every first mismatch (both l, exact
  arithmetic): the z-orbit retrace; G1 at every k <= j; G2's
  valuation and deviation equalities to the gate plus mod-9
  intrinsicality with the steering law at every governed row; G3's
  signs (N_k < 0 governed, N_j > 0 at the event, k* < j); G4's
  Q_{k*+1} >= t and j <= k*+1+d+e0 -- over all unit heads < 2^14
  (309 events, 303 with m < 0) and < 2^16 (466 events, 456 with
  m < 0); every positive-margin event in both runs is nonetheless
  post-gate (data, not theorem). Pure-orbit box: the identity
  N_k = m_k 2^(Qm_k) and the m < 0 sign asserted for every odd unit
  margin |m| <= 5001 to depth 300 (and |m| <= 20001 to depth 400).
  Even heads carry the exact e0 adjustment at the final step only.
  [map: T; q = 3 committed domain]
status: proved
tier: 0
depends_on:
  - L644
  - L645
  - L646
created: 2026-07-30T11:30:29Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d2_d3/L643_margin_gate_theorem

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L643_margin_gate_theorem/_proof|_proof]]: Proof of the gate theorem G1-G4: induction on the backstep
identity read event-side (G1), the valuation-mirroring division
recursion below the gate with the mod-9 reduction (G2),
orbit-sign preservation against the event's forced sign flip
(G3), and the gate-step valuation consumption plus the exact
offset ledger (G4).

[[theory/wall/wallb/d2_d3/L643_margin_gate_theorem/evidence/_index|evidence/]]: Machine evidence for L643: at every first mismatch over unit
heads < 2^14 (both bump levels) the z-orbit retrace, G1 at every
k <= j, G2's governance to the gate with the mod-9 steering law,
G3's signs with k* < j, and G4's boundary layer are asserted;
plus the pure-orbit box (identity + sign, every odd unit
|m| <= 5001, depth 300). Standard library only; exit 0 = green.

***

Author-recorded (tier 0); a candidate proof — exact arithmetic
throughout, all-assert driver green on every real event in the
swept domains, the argument uniform in t, h, j — pending
fresh-context adversarial verification. This is the gate form of
the P- obligation on
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|margin_events]]
(L247's F-a door), whose page carries the consequence prose: the
two-sided tension ("heavy word AND light window") becomes a
statement about <= 3 steps and the margin classes whose orbits are
spine-legal to their gate.

FRAGMENT-SURVIVAL NOTE. A batch fresh-context verification's
forward-first leg
independently checked G1-G4 on 55 genuine first events. G3
consumes only [[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|L645]]'s
exact event interval and positive-arm
agreed-prefix envelope at the first event; both survive the
repair. No G-clause consumes the false transition from the event
to its successor. The regenerated repair driver checks that
successor against the state-dependent general law solely to fence
the repaired L645 coverage. This is an author-recorded dependency
repair, not a tier move; the fresh whole-row cycle remains owed.

**Wall-custody pricing.**
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] (tier 0,
author-recorded, kernel declaration retained) /
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] (tier 0,
author-recorded, kernel declaration retained): G2 confines the
pre-gate word to the margin's orbit word — the CF-ladder terrain
prices only the post-gate layer now; no archimedean input is
consumed.
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0,
author-recorded): the sign is consumed at G3 through the orbit-sign
preservation AND the +1 carry recursion (C_{k+1} = 3 C_k + 2^(Q_k)
enters N with +); the twin variant of G3 is NOT derived here — no
twin transport is claimed, and the inherited twin data (the d = 3
family (9^(k+2)-1)/8 on
[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644]])
already shows the offset floor is sign-specific.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]: not
consumed. The constant-stride ghost (L34, bare id): no
steered-backstep states, no spine, no gate — scoped out; no
divergence-only conclusion is drawn anywhere (this is a
chain-existence fence inside L247's F-a clause).
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
dock: no mechanical/near-Sturmian word input anywhere — the
governed word is the margin's own orbit word, an exact object, not
a values-form.

**What is explicitly NOT claimed.** No door closure: P- is
confined to the boundary layer, not emptied of it; P+ is untouched
by G3 (positive orbits keep N_k > 0, the event sign, so governance
does not obstruct P+; the measured all-post-gate positive events
are data, not theorem). No twin statement (see pricing). The
finite runs are consistency checks of a uniform argument, not the
argument.

**Dependency roles.**
[[theory/wall/wallb/d2_d3/L646_spine_window_family/_index|L646 W, the window
law, supplies the in-window condition at l = 1]], `d <= 2`, that the door
consequence of G4 uses to give `j - k* <= 3`.

**How to verify.** Run from the repo root (standard library only,
~30 s):

```sh
python3 collatz/theory/wall/wallb/d2_d3/L643_margin_gate_theorem/evidence/main.py
```

## Roadmap

- [x] G1-G4 recorded with proof; all-assert machine leg green at
  heads < 2^14 with the pure-orbit box (a < 2^16 / depth-400 run
  reproduces at larger scale).
- [x] Gate form folded into the margin_events door's frontier
  prose.
- [ ] VERIFY DEBT: fresh-context adversarial verification owed;
  tier 0 until that pass lands.

**Next:**

1. Empty the boundary layer: which margins m <= -5 have orbits
   spine-legal to their gate AND can spend the layer's <= 2 spare
   valuation units so the drift crosses |m| at a legal row — the
   door's P- brick; emptiness closes P- outright.
2. Attack the uniform argument at its joints (the gate-step
   valuation consumption and the even-variant e0 accounting) — the
   verify pass's natural entry.
