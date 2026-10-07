---
name: theory/g1_tower/L305_arrival_depth_atlas_ii
desc: |
  L305 (the manufacture instrument, arrival-depth atlas part II):
  per-window run/depth census at scale, the RL-defer exchange in
  vivo, and strata per run. Centerpiece: the exact ledger identity
  3 v(x_b) = 2 g + prof[a+1] on all 1,435,282 interior consecutive-pd
  stretches (floor 3 dep >= 2 g; strict-interior convention
  load-bearing), the 9/108 block-transition funding structure of the
  engineered deep-top schedule, and the census-exact run = depth
  profile. Proved as a computational census.
tags: []
sources: []
id: L305
statement: |
  THE MANUFACTURE INSTRUMENT (arrival-depth atlas part II):
  per-window run/depth census, the RL-defer exchange observed in
  vivo, and strata per run -- an instrument + data claim. On the
  stated legs (dense odd [3, 2^14) horizon 200; fresh odd
  [2^14 + 1, 2^15) horizon 120; the committed battery = the odd
  sweep [3, 1000) at horizon 50 plus six long members, 27/703/26623
  at horizons 300/300/400 and 2^20 - 1, 2^60 - 1, 2^181 - 1 at
  horizons 250/800/3000 -- all convergent or engineered prefixes at
  loud horizons, nothing here is a divergence statement): (a) the census is EXACT -- per-depth
  arrival counts (halving into odd y, depth v(y)) equal interior
  maximal-1-run length counts as multisets, and every unclipped
  interior run has length exactly v(run start): the run profile IS
  the depth profile. (b) THE LEDGER IDENTITY: for consecutive pd
  times a < b with g = b - a - 1 pd-free steps strictly between,
  3 v(x_b) = 2 g + prof[a+1] EXACTLY on all 1,435,282 raw interior
  stretches (41,529 distinct). The identity is ANCHOR-INDEPENDENT:
  non-pd indices unroll as prof[j] = prof[j+1] - 2, so it is a
  two-line theorem of the profile recurrence -- instrument
  self-consistency, verified as such, not an empirical census fact;
  the falsifiable census content of this claim is the pd set, the
  counts, the strata, and run = depth. prof >= 0 gives the RL-defer
  floor 3 dep >= 2 g (rate 2/3) as a corollary, slack = the carried
  D3 balance at the stretch head; deferral (g >= 1) always carries
  positive head balance in this census while immediate re-pay
  (g = 0) can run balance-flat; the floor is CONVENTION-BOUND --
  under the adjacent convention g' = b - a it fails on
  5,698/10,410/807 stretches per leg, so the strict-interior
  convention is part of the claim. (c) Per-window run-length
  spectra on the W-grid (64, 128, 256) with exact critical-line
  tags, and RL2's unconditional in-vivo form: max complete run x
  (b - a) <= D_w - m_w in EVERY window at both alphas (2/3 and the
  wall 39168/62539), while the plain cap max-run x (b - a) <= D_w
  FAILS (22,196/6,457/12 windows at alpha = 2/3, W = 64/128/256) --
  RL2's discrepancy must be anchored, not the bare prefix max.
  (d) Strata per run: the dense-leg critical-or-above stratum at
  W = 128 is EXACTLY EMPTY (0 of 294,463 eligible starts); the
  informative strata live on the battery (critical-or-above 36
  raw = 36 distinct, deep 7, pd 31/36; below-critical 1,659/347,
  deep 97, pd 1,612/1,659; hot-deep/total-deep = 7/104). (e) Under
  the same instrument, the engineered DEEPTOP schedule's 9 funded
  hops (of 108) are PRECISELY the block-transition hops (O = N - 3
  on every row, sign strictly +1, isolated, v_b = the next block's
  depth); the TOWER schedule (density exactly 1/2) and the cascades
  t0 in {4, 6, 9} carry ZERO funded hops, and cascades never defer
  past g = 5 -- engineered loudness pays continuously. (f) Wall
  touchpoint: exact full-word discrepancies at 39168/62539 (every
  depth-realizing engineered word sits above the wall and drifts up
  linearly; the TOWER word sits below and dies post-word). [map:
  q = 3 committed domain, T(x) = (3x+1)/2 for odd x, x/2 for even;
  germ(-1) depth v(x) = v_2(x+1); D3 backward profile prof[j] =
  max(3 v(x_j), prof[j+1] - 2) with one certified anchor, pd at j
  iff prof[j] = 3 v(x_j); Phi = x^24 2^(15 v) at pd points;
  stretches use the STRICT-INTERIOR convention g = b - a - 1]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T21:10:00Z
updated: 2026-10-07T22:39:17Z
---

# theory/g1_tower/L305_arrival_depth_atlas_ii

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L305_arrival_depth_atlas_ii/atlas|atlas]]: The exploration around the manufacture instrument, digested: the
lock-pinch package (anchored density floor, dip finiteness on
divergent orbits, the funded-window value floor and the L3 - 1
depth-rate ceiling), the preimage depth-spectrum theorem, the
chain-funding ledger (CL2 exchange rate, joint budget line,
balanced-ledger post-mortem), the channel map with the pd-shadow
finding, and the consolidated "what any G1 proof must read"
list. Fold-home of the lane's page-only satellites.

[[theory/g1_tower/L305_arrival_depth_atlas_ii/evidence/_index|evidence/]]: Machine evidence for L305: the manufacture-instrument census
re-executed from first principles -- orbits, parity words,
certified D3 profiles, pd predicate, exact Phi signs, CRT lifts
of the engineered words -- reproducing every frozen exact count
(MF0-MF5), with the census's multiset clause repaired to an
independent two-sided computation.

***

**Significance -- what the instrument is for.** The G1 face of the
tower program asks whether a divergent orbit can keep manufacturing
deep germ(-1) arrivals. This claim is the measuring apparatus for
that question, executed at scale: it ties the parity word to the
depth ledger exactly (runs ARE depths, census-exact), prices
deferral exactly (the ledger identity: every pd-free stretch of
length g is paid for by depth 2g/3 plus a third of the carried head
balance, under the strict-interior convention), and tags every run start
with the exact critical-density stratum of its manufacturing
window. Its headline structural finding: on the engineered deep-top
face, funding concentrates at block transitions (the 9/108
structure -- the escalation step itself is the funded event), while
cascades and the density-1/2 tower schedule run entirely in the pd
shadow -- engineered loudness pays continuously and never defers
past g = 5. The convergent-sample baseline is loud: the
critical-or-above stratum is nearly empty on searched legs -- deep
manufacture fed by critical-or-above stretches is not exhibited by
convergent data, so any divergent-orbit tower must live on a face
no convergent sample shows. The lemma family this instrument was
built to calibrate (the run ledger RL1/RL2/RL-defer/RL3a and the
alternation frame) is wall-owned -- see
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265, the wall's run-ledger
family this census calibrates]] and
[[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266, the
every-horizon demand law of the same band]]; the joint
wall confrontation that consumes this atlas is
[[theory/g1_tower/L308_tower_ledger/_index|L308, whose consumed channel
kills and cascade prior art live under this atlas's fold]] and
[[theory/g1_tower/L309_tower_forge/_index|L309, whose engineered staircases
instantiate this instrument's D3 profile, pd predicate and Phi ledger
conventions]].

**Provenance and context.** This claim is part II of the lane's
arrival-depth atlas; the surrounding exploration -- the lock-pinch
package (anchored density floor, dip finiteness on divergent
orbits, the funded-window value floor and depth-rate ceiling), the
preimage depth-spectrum theorem, the chain-funding ledger and its
balanced-ledger post-mortem, and the channel realizability map with
its pd-shadow finding -- is digested on [atlas.md](atlas.md), which
is the fold-home of the lane's page-only satellite rows. The
successor route (the kill-shapes reopening, funded by the L328
threshold collapse) is the door
[doors/killshapes_reopen](../../../research/g1_tower/arrival_depth_atlas_ii_l305/doors/killshapes_reopen/_index.md).

**How to verify.** Run `python3 evidence/main.py --quick` (~1 s:
the battery leg census, the engineered families, the wall
touchpoint) or in full mode (no flag, ~5 s: adds the dense and
fresh legs at scale -- the 1,435,282-stretch ledger census, the
dense-leg spectra, the empty hot stratum). The evidence recomputes
everything from first principles: its own orbits, parity words,
certified D3 anchors (stopping rule with soundness certificate
3^3 < 2^5, fail-loud cap), backward profiles, pd predicate, exact
Phi comparisons, CRT lifts of the engineered words, and exact
critical-line and wall comparisons -- all integer arithmetic, no
floats, nothing read from committed output.

**Standing.** Proved as a computational census, author-recorded at
tier 0: every frozen exact count reproduces on re-execution
(raw/distinct/fence counts, the
ledger identity on every stretch, the spectra, the strata, the
9/108 table row for row, the wall discrepancies). The ledger
identity's evidentiary role is calibrated honestly: it and the
RL-defer floor are anchor-independent theorems of the profile
recurrence (non-pd indices unroll as prof[j] = prof[j+1] - 2, and b
pd means prof[b] = 3 v(x_b), so 3 v(x_b) = 2 g + prof[a+1] follows
in two lines), so their exactness on all 1,435,282 stretches is
self-consistency of the instrument, not independent empirical
support; what the census genuinely puts at risk is the pd set, the
exact counts, the strata, and the run = depth law. Two encoding
repairs are carried, both noted loud in the evidence: (1) the
frozen census keyed both sides of its multiset-equality clause by
the same v(run start) call, making that clause structurally
tautological AS CODED (the substantive content -- run length =
v(start) -- was always non-tautological); here the two sides are
computed independently (arrival depths by valuation of the value at
each halving, run lengths by counting the parity word alone), so
the multiset equality is substantive. (2) The frozen record's
cascade "finals 116/158/136" are the engineered final-stage
lengths; the realized final depths are 116/159/138 -- the post-word
parity is not engineered, so the final stage's depth is pinned only
from below. The claim makes no divergence statement anywhere: all
legs are convergent prefixes or engineered members with caps stated
loud, and every "not found" is a fence datum. The strict-interior
convention is load-bearing (statement clause (b)) -- the
5,698/10,410/807 adjacent-convention violation counts are asserted
by the evidence as the convention's witness.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim on the structure line: the measuring apparatus of the coast
corridor — the run/depth census, deferral pricing, and stratum tags
that the tower ledger and forge consume]].

## Roadmap

- [x] Proved as a computational census, author-recorded at tier 0:
  every frozen exact count reproduces on re-execution (the ledger
  identity on all 1,435,282 stretches, the spectra, the strata, the
  9/108 table row for row, the wall discrepancies). Re-execution of the
  author's own census is author evidence and warrants no tier.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  paths and the date they were frozen, an independent fresh-context
  reviewer's report with its restatement, attacks and verdict, and a grade
  by a grader distinct from author and reviewer; no such review of this
  claim is described or recorded here.
- [x] The ledger identity's evidentiary role calibrated: an
  anchor-independent theorem of the profile recurrence; the
  falsifiable census content is the pd set, the counts, the strata,
  and run = depth.
- [x] Two encoding repairs disclosed and carried (the independent
  two-sided multiset computation; the realized final depths
  116/159/138).
- [ ]
  [[research/g1_tower/arrival_depth_atlas_ii_l305/doors/killshapes_reopen/_index|killshapes_reopen]]
  (open): the reopened, never-executed kill shapes (deep-top banking and
  moving-window recurrence), with legs the (v, m) moving-window pinch and the
  ch-1 price-gap push.

**Next:**

1. Execute the door's legs in order: re-derive the u = 1 reduction
   chain in-corpus (from L328's subtree where possible; L376's far
   clause (b) already states the reduction formula with L328
   consumed), then compose the 2^295 kill line (certified under the
   u = 1 depth-reduction formula) with the chain-ledger exchange rate,
   the joint budget line, and the mantissa-headroom ledger against
   the re-anchored funded tower.
2. The ch-1 price-gap push: extend the loudness-price scan from
   w < 2^13 toward 2^20..2^24 at t = 8..16, restructured with
   per-residue pruning or a loudness sieve so a null lands as fence
   data.
3. Book expectations per the door's binding caveats: the (v, m) leg
   is dichotomy-sharpening and fence movement (the realized carrier
   already churns mantissa), and the ceiling is a fence-push plus a
   lane-kill, not a G1 closure.

## Research

Approaches and exploratory work concerning L305 are collected in
[[research/g1_tower/arrival_depth_atlas_ii_l305/_index|its research collection]].
