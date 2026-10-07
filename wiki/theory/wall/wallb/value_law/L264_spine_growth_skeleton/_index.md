---
name: theory/wall/wallb/value_law/L264_spine_growth_skeleton
desc: |
  L264 (spine-growth skeleton): rung/spine budgets B_u(r) and
  ladder-defined B~_u(r); the frontier law E_fail(r) =
  min_u[e_u + B~_u(r)] - s at all 14 (sign, r) pairs with strict
  undercuts; value-law form forced by the r = 4, c = -1 entry tie
  (argmin not unique); monotone floor B_u(r+1) >= B_u(r) + 1; P1
  box corollary (B attained in [1, D_r]^r); honest-negative
  mechanism probe (dB wobbles in {1, 2, 3, 4}, no period r <= 7).
  Proved; map: M_{q,c}.
tags: []
sources: []
id: L264
statement: |
  CONVENTIONS. M_{q,c}, INTO-a chains, WALK-order words (f_1
  anchor-adjacent), budgets E, rho from the margin identity,
  census minima mu(r, E), the anchor loop letter s = v_2(q + c) at
  loop-admitting (q, c), and the equality locus EQ_c(r, E) as
  fixed on L253, L243, and L254; D_r = ord_{q^r}(2). OBJECTS. A
  RUNG is a non-leaf anchor preimage of 1: odd u != 1 with
  q u + c = 2^{e_u} exactly and q not dividing u. At q = 3 the
  rungs with e_u <= 16 (c = +1) resp. e_u <= 19 (c = -1) are
  (5, 4), (85, 8), (341, 10), (5461, 14), (21845, 16) resp.
  (11, 5), (43, 7), (683, 11), (2731, 13), (43691, 17),
  (174763, 19); the excluded q-divisible preimages (backward
  leaves) are 21, 1365 at c = +1 and 3, 171, 10923 at c = -1. The RAW
  spine budget B_u(r) is the min E over realized depth-r backward
  words into u; the LADDER-DEFINED budget B~_u(r) is the same min
  restricted to words whose beater image cell (r + 1, e_u + E)
  sits over a realized rank-r INTO-1 BASE cell
  (r, e_u + E - s) -- the -s offset sits on the base cell, not the
  image cell. RESULTS (q = 3 both signs, r <= 7; windows
  E_WIN = 34 for spines, E_HI = 30 for INTO-1; everything
  in-window, claimed nowhere beyond). (1) THE FRONTIER LAW:
  E_fail(r) = min_u [e_u + B~_u(r)] - s at ALL 14 (sign, r)
  pairs, where E_fail(r) is the first EQ-failure budget of the
  L243 locus; the two sides aggregate one census by different
  paths (EQ locus vs B~ tables), the raw B values are additionally
  computed two independent ways (DFS from u vs INTO-1 table
  restricted to first walk letter e_u), and the undercut is
  STRICT at every frontier cell. Frontier achievers: c = +1 is 85
  at r = 1 then 5 at r = 2..7; c = -1 is 43, 43, 11, {11, 43},
  11, 11, 11; slacks E_fail - E_firstrealized = 6, 3, 2, 1, 1, 2,
  2 resp. 6, 7, 8, 9, 10, 11, 11 at r = 1..7. (2) VALUE-LAW FORM
  FORCED: the r = 4, c = -1 frontier is an ENTRY TIE
  e_11 + B~_11(4) = 5 + 9 = 7 + 7 = e_43 + B~_43(4) = 14 -- the
  achiever set is NOT a singleton, and 43 wins on image-cell
  VALUE (cheapest composed rho 383 < 869, and 383 = mu(5, 14) --
  the 43-branch attains the cell minimum) -- so the law is stated
  on VALUES E_fail and F = min_u [e_u + B~_u(r)], never on
  achievers; the c = +1 achiever sets are singletons in-window
  (the u = 5 stabilization of L254 is well-posed). (3) MONOTONE
  FLOOR LEMMA (proved, all odd q, both signs, every anchor):
  B_u(r + 1) >= B_u(r) + 1 -- dropping the last walk letter of a
  depth-(r + 1) argmin word leaves a realized depth-r word and
  removes a letter e >= 1. (4) P1 BOX COROLLARY (proved):
  composed P1 down-shifts (L254) reduce any realized word into
  the letter box [1, D_r]^r without raising E, so B_u(r) is
  attained in the box; every tabulated B is exact at every r,
  since the enumeration bounds the total budget by E_WIN and a
  cheaper word would lie inside it (window stability, B
  identical at e_max 34 vs 24 on every doubly-windowed cell, is
  a consistency check). (5) MECHANISM PROBE, HONEST NEGATIVE:
  the increments dB_u(r) = B_u(r + 1) - B_u(r) are NOT eventually
  constant in-window -- they wobble in {1, 2, 3, 4} with no
  period visible at r <= 7 (u = 5, c = +1: 4, 1, 1, 2, 3, 2;
  u = 11, c = -1: 4, 1, 2, 2, 2, 1; u = 43, c = -1: 2, 3, 1, 3,
  2, 2); increment periodicity tied to D_r is REFUTED by this
  scan; the in-window slope ~ 2 both signs is an observation, not
  a claim; the mechanism question is the page's named open. (6)
  THE LADDER-DEFINED CONSTRAINT IS LOAD-BEARING: at c = -1,
  r = 1, u = 11 every INTO-11 letter is even while every realized
  rank-1 INTO-1 budget is odd, so B~_11(1) is VOID by parity
  though B_11(1) = 2 exists. (7) FRESH-Q LEGS: at (5, +1),
  non-loop-admitting, s does not exist and the EQ frame is
  refused while the rung census stays exact ((3, 4), (51, 8),
  (819, 12); 51 = 3 x 17 is KEPT -- rungs exclude multiples of
  q = 5, not of 3); at (5, -1) the law holds on every testable
  cell r <= 3 -- at E <= 22 the r = 1 cell is window-skipped
  honestly (no EQ failure and no ladder-defined spine in-window),
  and widening to E <= 24 with the rung census extended to
  e_u = 22 exposes the cell and the law HOLDS there:
  E_fail(1) = 22 = F - 2 with F = 24 attained through the rung
  ((2^22 + 1)/5, 22) = (838861, 22); a corrupted frontier F - 1 violates the law at (3, +1),
  r = 2 (the law leg can fail). RUNG-CUTOFF SOUNDNESS: every
  omitted rung has e_u >= 20 (c = +1) resp. e_u >= 23 (c = -1),
  strictly above every in-window frontier value F <= 18 resp.
  F <= 19, so no omitted rung can achieve a frontier min. NAMED
  OPEN: a closed form or growth law for B_u(r) -- by (4) a
  shortest-vector question in the realized residue-class complex
  mod D_r; the value-law form means a growth law must reproduce
  the E_fail values without resolving achiever ties [map:
  M_{q,c}; q = 3 both signs r <= 7 within the stated windows,
  q = 5 legs as stated; the floor lemma and box corollary alone
  are window-free; nothing else is claimed at r >= 8 or beyond
  the stated windows]
status: proved
tier: 0
depends_on: [L254, L243]
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T22:43:59Z
---

# theory/wall/wallb/value_law/L264_spine_growth_skeleton

[[theory/wall/wallb/value_law/_index|..]]

[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_proof|_proof]]: Proof of L264: the rung census with leaf exclusions, the
prepend bijection behind the two-path B computation, the
monotone floor lemma, the P1 box corollary with the exactness
of the tabulated budgets, the frontier-law verification
bookkeeping with rung-cutoff soundness, the entry-tie and
parity-void arithmetic, and the honest-negative scoping of the
mechanism probe.

[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/evidence/_index|evidence/]]: Machine evidence for L264: rung censuses with cutoff
arithmetic, spot values and argmin replays, two-path B
agreement, the frontier law at all 14 (sign, r) pairs with
achiever/slack pins and strict undercuts, the entry tie
(383 < 869), the monotone floor with prefix replays,
box-minimality with shift-reduce round trips, window stability,
the increment tables, the parity-void cell, fresh-q legs with
the widened (5, -1) window, and the negative control. Quick
~0.1 s, full ~0.2 s.

***

**Significance.** The equality locus of
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]] fails
exactly where some non-trailing branch of the census undercuts the
trailing-one ladder; this page prices those branches. The frontier
law reduces the ENTIRE first-failure profile E_fail(r) -- both
signs, every depth in-window -- to one spine quantity per rung,
the ladder-defined budget B~_u(r): the equality locus's boundary
is a minimum of entry letter plus spine budget over finitely many
rungs, with the omitted tail of rungs provably priced out. That
turns the general-E collapse question of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]]
(there the c = +1 face, the INTO-5 vs INTO-1 comparison at
discount 4) into a growth question about a single sequence per
rung. The structural decision the tie datum forces is permanent:
because the r = 4, c = -1 frontier has TWO achievers at equal
budget, any spine-growth law must be stated on values, never on
achievers -- a law that names the winning rung is refutable at
that cell before it prices anything. What the page does NOT
deliver is the growth mechanism itself: the increments dB_u(r)
wobble irregularly in-window, the going-in periodicity hypothesis
is refuted by the page's own scan, and the mechanism is filed as
the live door.

**Conventions.** Walk words are anchor-outward (f_1
anchor-adjacent); "dropping the last walk letter" removes the
source-end letter f_{r+1}. Rungs are anchored at u itself: B_u
counts letters of INTO-u chains, and the beater image cell
composes the entry letter e_u in front of an INTO-u word to make
an INTO-1 word of depth r + 1 (the first walk letter e_u forces
the first backward value to be u). The equality-locus objects
EQ_c, E_fail, and the ladder value q mu + 2^E are those of
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]];
letter-box reduction and D_r are those of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]].
The slack sequences equal the strip widths w_c(r) of L254's width
law where both are defined (the depth-6, 7 values 2, 2 resp. 11,
11 sit outside L254's r <= 5 fence and match the depth-8 census
of the slack-frontier row L262).

**Scope.** The floor lemma and the box corollary are proved for
every odd q >= 3, both signs, every anchor (see
[_proof.md](_proof.md)); they are the page's only window-free
claims. The frontier law, achiever/slack tables, tie analysis,
parity-void cell, and increment tables are exact statements about
the stated q = 3 windows (r <= 7, E_WIN = 34, E_HI = 30) and the
stated q = 5 windows, verified there and claimed nowhere else. In
particular the law's general-r form is NOT claimed: it is the
open target the door records, and the honest-negative increment
scan is the reason no extrapolation is offered.

**How to verify.** Run `evidence/main.py` (quick ~0.1 s: the
whole battery at the reduced fence r <= 5, E_WIN = 28,
E_HI = 26 -- 10 of the 14 law cells, including the tie cell, the
parity-void cell, and both fresh-q legs; full ~0.2 s: the stated
fences, all 14 law cells, the r = 6, 7 achiever/slack pins, the
box and window-stability sweeps, and the wider (5, -1) window).
See [_proof.md](_proof.md) for the proofs and the derivation
bookkeeping.

**Area frame.** [[theory/wall/_index|The wall chapter's frontier pricing with
its tie discipline: the entire first-failure profile reduces to one
budget sequence per rung, the r = 4 entry tie forces any growth law to
be stated on values and never on achievers, and the honest-negative
increment scan is exactly why no extrapolation is offered]].

**Standing.** Proved as fenced (see [_proof.md](_proof.md)): the
floor lemma and box corollary unconditionally, the frontier law
and its companion tables as in-window theorems verified by
machine on both aggregation paths. Machine evidence green in
quick and full modes: rung censuses with leaf exclusions and
cutoff arithmetic, hand-value spot checks with argmin replays,
the two-path B agreement, the 14/14 law with strict undercuts,
achiever and slack pins, the entry tie with the exact 383 < 869
value comparison, floor and prefix replays on every
doubly-defined cell, box-minimality with shift-reduce round
trips, window stability, the parity-void cell, both fresh-q legs
including the widened window, and the negative control -- all in
exact integer arithmetic. Recorded by its author. On 2026-10-07 the
statement's c = -1 leaf list was corrected from 3, 171 to 3, 171,
10923: f = 15 gives (2^15 + 1)/3 = 10923 = 3 x 3641, a q-divisible
preimage inside e_u <= 19 (see [_proof.md](_proof.md) section 1); the
rung list is unchanged. On 2026-10-07 statement (4) and the exactness
fence of [_proof.md](_proof.md) section 4 were corrected: they had
proved the tabulated B exact only at r <= 2 through the box and
offered window stability as evidence at r >= 3, but the enumeration
caps the total budget at E_WIN, so a word cheaper than a tabulated B
lies inside the window and every tabulated B (and B~) is exact at
every r; window stability is now a consistency check.

## Roadmap

- [x] Proved as fenced: the frontier law at all 14 (sign, r) pairs
  with strict undercuts, the value-law form forced by the r = 4,
  c = -1 entry tie, the parity-void cell, and both fresh-q legs;
  the floor lemma and box corollary window-free (see
  [_proof.md](_proof.md)).
- [x] Tier 0 (author-recorded). Machine evidence green quick and
  full: two-path B agreement, achiever/slack pins, box-minimality
  with shift-reduce round trips, window stability, and the negative
  control.
- [ ]
  [[research/wall/wallb/value_law/spine_growth_skeleton_l264/doors/spine_growth_mechanism/_index|spine_growth_mechanism]]
  (open): a closed form or growth law for B_u(r) -- the shortest-vector question
  in the realized residue-class complex mod D_r; the dB increments wobble with
  no period visible at r <= 7.
- [ ] The law's general-r form is not claimed; nothing is claimed
  at r >= 8 or beyond the stated windows.

**Next:** 1. The door's depth extension: a state-deduped level DP
(min budget per backward value per depth) reaching depths near 28,
to expose or kill medium-period structure in the dB tables.
2. The door's rung-side ray analysis: classify cheap-ray deaths at
the frontier rungs and test whether the dB wobble aligns with death
events. 3. Run the spine budgets at both signs: the anchored-census
transport of
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]] does
not halve this surface, since its exhibit E2' records the spine tables
B_u(r) as coupled reads that differ across signs; only uncoupled
parts of mechanism work transport. Any candidate law clears the
door's fence discipline first: the 14 E_fail values, the tie on
values, the parity-void cell.

## Research

Approaches and exploratory work concerning L264 are collected in
[[research/wall/wallb/value_law/spine_growth_skeleton_l264/_index|its research collection]].
