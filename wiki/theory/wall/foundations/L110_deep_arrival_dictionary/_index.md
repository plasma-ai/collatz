---
name: theory/wall/foundations/L110_deep_arrival_dictionary
desc: |
  L110 (deep-arrival dictionary): the exact depth <-> value
  dictionary at rational germs r/q of C. (i) depth-value lock
  2^d <= |qn - r| with depth cap, value floor at negative germs, and
  finite from-below depth at positive germs; (ii) exact affine
  transport with drift read-off; (iii) unconditional depth ceilings
  plus the 6-specific wedge price in budget form; (iv) channel
  collapse, superseded by L155's bounded-inventory form. Proved;
  map: C.
tags: []
sources: []
id: L110
statement: |
  Charter map C on Z_2 (odd x -> 3x + 1, even x -> x/2; the shared
  tools package fixes the definition; v_2 is the 2-adic valuation,
  extended to rationals with odd denominator). Germs are rational
  points x = r/q of Z_2 with q >= 1 odd, r a nonzero integer,
  gcd(r, q) = 1; the inventory of interest is the negative periodic
  points of C and their cycle phases (r = -P < 0). For a positive
  integer C-orbit n_0, n_1, ... write a(t), e(t) for the odd/even
  step counts through time t (a(t) + e(t) = t) and, between two
  times, a, e for the segment counts. All claims are exact integer /
  rational arithmetic; logarithms appear only in read-off
  corollaries, never in certificates. Then:
  (i) DEPTH-VALUE LOCK: for a positive integer n != x with depth
  d = v_2(n - x): v_2(n - x) = v_2(qn - r), the integer qn - r is a
  nonzero multiple of 2^d, and 2^d <= |qn - r|. Consequences, exact:
  (a) DEPTH CAP 2^d <= qn + |r| <= (q + |r|) n, so d <= log2 n +
  log2(q + |r|); (b) VALUE FLOOR at negative germs (r = -P, P > 0):
  qn + P is a positive multiple of 2^d, so n >= (2^d - P)/q -- a
  deep arrival at a negative germ forces an exponentially large
  value; (c) at positive germs (r > 0) an arrival from below
  (n < x) has 2^d <= r - qn < r, so d < log2 r finitely, and
  arrivals from above are value-capped as in (a). Unbounded depth
  at bounded values is impossible at any FIXED germ.
  (ii) EXACT TRANSPORT AND DRIFT: between orbit times t < t' with a
  odd and e even steps between (any C-path), 2^e n_{t'} = 3^a n_t +
  rho with rho = sum over odd steps of 3^{(odds after)} 2^{(evens
  before)}, an integer with 0 <= rho <= 2^e (3^a - 1)/2 (zero iff
  a = 0). Read-off: |log2 n_{t'} - log2 n_t - (a log2 3 - e)| <=
  log2(1 + 2^{e-1}/n_t), at most 1 when n_t >= 2^{e-1}.
  (iii) DEPTH CEILINGS AND THE WEDGE PRICE:
  (a) SEGMENT CERTIFICATE, unconditional: an arrival at x' = r'/q'
  with depth d' at time t' satisfies, from any earlier time t,
  2^{d' + e} <= (q' + |r'|)(3^a n_t + 2^e (3^a - 1)/2).
  (b) UNCONDITIONAL CEILING: n_t <= (3/2) 3^{a(t)} n_0 for every t,
  so every arrival (x, d, t) of the orbit satisfies 2^{d + 1} <=
  3^{a(t) + 1} (q + |r|) n_0: depth grows at most log2 3 bits per
  ODD step from a start-value offset, at every germ.
  (c) SATURATED INCREMENT: when 2^{e-1} <= n_t, (a) reads d' <=
  (a log2 3 - e) + log2 n_t + log2(q' + |r'|) + 1; under the
  EXPLICIT saturation hypothesis n_t <= s 2^d / q (the arrival at
  time t is depth-tight within factor s >= 1) this becomes the
  increment form d' - d <= (a log2 3 - e) + log2 s +
  log2((q' + |r'|)/q) + 1. Without the saturation factor NO
  increment bound is claimed: arrivals of arbitrarily poor
  saturation exist, and the dictionary is one-sided exactly there.
  (d) WEDGE PRICE, 6-specific, budget form: the per-step drift rate
  at odd-density beta is beta log2 3 - (1 - beta). At the natural
  density beta = 1/3, for 3x+1 the rate is (log2 3 - 2)/3 < -1/8
  per step (integer certificate 3^8 = 6561 < 8192 = 2^13);
  multiplicative exact form: a segment with e >= 2a has 3^a/2^e <=
  (3/4)^a. For 5x+1 the rate is (log2 5 - 2)/3 > +1/16 per step
  (certificate 5^16 = 152587890625 > 34359738368 = 2^35): natural
  density GAINS ceiling. Consequently on 3x+1 every stretch at
  density <= 1/3 depletes the drift-form ceiling at exact rate
  >= 1/8 bit per step, so any depth increment beyond what
  arrival-value slack (the saturation factor of (c)) and episode
  expansion at the followed germs fund must be repaid by
  above-threshold time somewhere in the inter-arrival span, at an
  exact exchange rate -- a BUDGET statement pricing candidate
  divergence mechanisms; on 5x+1 no such price exists. The budget
  is NOT connector-forcing: episodes at expanding germs are
  above-threshold stretches that self-fund the ceiling, and
  depth-record schedules exist with every connector at natural
  density, within all ceilings.
  (iv) CHANNEL COLLAPSE -- SUPERSEDED: at every arrival the depth
  is the deterministic read-out d = v_2(q n_t - r) of the arrival
  value and the germ, and at the negative inventory (i)(b) forces
  the value from the depth PER GERM; the sequence-level collapse
  (depth sequences carry no more information than arrival values)
  holds only under a bounded-germ-inventory hypothesis and is
  stated as [[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]],
  which supersedes this clause. [map: C]
status: proved
tier: 0
depends_on: [L65, L94]
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:13:10Z
---

# theory/wall/foundations/L110_deep_arrival_dictionary

[[theory/wall/foundations/_index|..]]

[[theory/wall/foundations/L110_deep_arrival_dictionary/_proof|_proof]]: Proof of L110 (deep-arrival dictionary): (i) by clearing the odd
denominator; (ii) by induction along the segment with the exact
carry bookkeeping; (iii) by combining (i) and (ii) with integer
certificates for the wedge rates; (iv) deferred to L155, where the
corrected sequence-level clause lives.

[[theory/wall/foundations/L110_deep_arrival_dictionary/evidence/_index|evidence/]]: Machine evidence for L110: the depth-value lock at all 294 arrival
events of the 27-orbit at the -5-cycle phases with the pinned
witnesses (94 at -10 depth 3; 15099's value 57334 at -10 depth
13), exact transport on 171 prefixes and 41 deep segments, the
segment certificate and unconditional ceiling, the wedge-price
certificates, the saturated increment with the 2^50 + 1
one-sidedness witness, and the 5x+1 cousin contrast (density band,
depth records 3 -> 16, richer-inventory 6-record sweep).

***

**Significance.** [[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]]
prices a single deep entry and
[[theory/wall/foundations/L94_entry_chaining_rigidity/_index|L94]] pins the two-germ
structure between deep entries; this page supplies the missing translation
layer: the exact dictionary between 2-adic arrival depth and archimedean value
at every rational germ. The lock (i) is two-sided per arrival -- depth caps
value growth logarithmically and, at negative germs, value is forced
exponentially by depth. The transport identity (ii) is the exact affine
bookkeeping of any orbit segment, and the ceilings (iii) convert it into
unconditional depth budgets with integer certificates. The wedge price (iii)(d)
is the one 6-specific clause: at natural odd-density the 3x+1 ceiling depletes
at >= 1/8 bit per step while 5x+1 gains, so both channels that L94(v) leaves
open -- tie chains and cold re-entries -- carry an exact price in
density-overshoot terms. The page proves no impossibility: it constrains and
prices candidate mechanisms for the entry-tracking gap (the
[[research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking/_index|entry_tracking]]
door), and its clause (iv), corrected as
[[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]], is what forces
any sound mechanism to read arrival positions rather than depths.

**Conventions.** The map is the charter map C on Z_2 throughout; the
germ apparatus (rational points with odd denominator, negative
periodic inventory) is fixed in-statement. The word apparatus is not
needed here: (ii) and (iii) hold along ANY C-path, golden-mean or
not, which is what makes the ceilings unconditional. The
stratification row
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44]]
supplies the germ inventory this page is applied to. The
drift-family rows
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]] and
[[theory/wall/drift/L64_zero_state_carry_defect/_index|L64]] do not rest
on this page: L63's exact floor bounds prefix drift from below through
n_p >= 1 alone, and L64 is T-side state counting.

**The saturation hypothesis is load-bearing.** The increment form
(iii)(c) carries its saturation hypothesis explicitly because the
unsaturated failure is realized: the value n = 2^50 + 1 arrives at
the germ -5 at depth 1 with ~49 bits of cap slack -- value never
forces depth. The only two-sided statements on this page are the
per-arrival lock (i) and the ceiling (iii)(b) paired with the floor
(i)(b). Any reader consuming a two-sided per-increment lock is
consuming something this page deliberately does not assert.

**Why (iv) is superseded.** The per-germ floor (i)(b) quantifies
over arrivals at a FIXED germ. Promoting it to a germ-VARYING
arrival sequence without further hypothesis is unsound: there is a
family of realizable expanding words whose germ points converge
2-adically to 1, so the bounded orbit 1 -> 4 -> 2 realizes unbounded
arrival depths at bounded values -- the floor is vacuous along the
sequence because the germ inventory grows. The corrected
sequence-level clause, with the bounded-inventory hypothesis made
explicit and its necessity witnessed by exactly that family, is
[[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]]. The general
authoring rule the repair teaches: per-germ facts hold at a fixed
germ; sequence-level sentences must carry an explicit inventory
bound.

**Scope.** This page DOES: give the exact per-arrival dictionary at
every rational germ; cap depth growth by odd-step count and segment
drift, unconditionally, with integer certificates; price both L94(v)
channels in density-overshoot terms with the exact 3x+1 vs 5x+1 sign
flip. It DOES NOT: prove any no-divergence statement; bound
tie-chain length or cold-re-entry count (those need position
information); claim any increment bound without saturation; touch
cycles. L94's per-step ledger refines (iii)(a) inside horizons
(per-step exact vs per-segment cap), and (i)(b) runs converse to
L65(ii') (which forces depth from discrepancy, not value from
depth).

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the deep-arrival lane's translation layer and its one exactly
priced exchange rate: the wedge price (iii)(d) is the 6-specific
budget — depleting on 3x+1, gaining on 5x+1 — that any mechanism
pressing the lane's open gap must pay, structure and pricing rather
than a brick]].

**Standing.** Proved (see [_proof.md](_proof.md)). Recorded by its author
(tier 0); both premises, L65 and L94, read tier 0 in the live ledger. This card
describes a fresh-context refutation review that pressed three attack legs
without refutation — a blind double-entry of the lock and transport datasets
(all 294 arrival events, 171 prefixes, 41 deep segments, with an all-pairs
segment battery beyond the committed set), an original rational-germ sweep of
21020 arrivals at denominators q > 1 (the first machine check of the ceiling
(iii)(b) off the integer germs), and a mutation battery plus a blind recompute
of the cousin records (record values 3, 9, 12, 16 and the richer-inventory
6-record sweep reproduce exactly). The review also realized the supersession
family behind (iv): words (100)^k (10)^k whose germ points satisfy
v_2(x_k - 1) = 2k + 1 -> infinity, confirming that the deferral of the
sequence-level clause to
[[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]] is forced, not
stylistic. Review precision notes are folded where they bite: the
transport-bound attainment in _proof.md is scoped to formal words, and the
evidence page states which of its checks are definitional and which constants
the dataset does not pin. The review's germ-sweep leg is preserved runnable as
[evidence/verify/main.py](evidence/verify/main.py), a reviewer leg without a
report or grade, so it confers no tier; no record of that review (subject
revision, reviewed paths, verdict, grade) is retained. No doors are filed: the
page's live questions are owned elsewhere — the entry-tracking gap is
[[research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking/_index|L65's
door]], and the sequence-level collapse is L155's terrain.

## Roadmap

- [x] Proved, recorded by its author (tier 0): the card describes a
  fresh-context refutation review that pressed three attack legs
  without refutation; the germ-sweep leg is preserved runnable as
  [evidence/verify/main.py](evidence/verify/main.py), a leg without a
  report or grade.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  dependencies L65 and L94 reading tier at least 1 at filing (both read
  tier 0 in the live ledger). The review described in Standing has none;
  the retained harness is a leg, not a report.
- [x] Machine evidence green: the lock at all 294 arrival events, exact
  transport on 171 prefixes and 41 deep segments, the wedge-price
  certificates, and the 5x+1 cousin contrast.
- [x] Clause (iv) is superseded by
  [[theory/wall/foundations/L155_bounded_inventory_collapse/_index|L155]];
  the review realized the supersession family, confirming the
  deferral is forced, not stylistic.

Nothing mathematical is open here; no doors are filed, and the page's live
questions are owned elsewhere (the entry-tracking gap is
[[research/wall/foundations/shadow_episode_structure_l65/doors/entry_tracking/_index|L65's
door]], the sequence-level collapse is L155's terrain). The one open item is
the verification record above.
