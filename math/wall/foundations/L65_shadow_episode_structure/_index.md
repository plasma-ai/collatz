---
name: wall/foundations/L65_shadow_episode_structure
desc: |
  L65 (shadow-episode structure): at an expanding golden-mean germ,
  entry at 2-adic depth d >= e + 1 forces >= floor((d-e)/e) full
  periods with exact affine values, an exact depth ledger, and exit
  growth > 6^{D(w)J} n; disjoint episodes obey the linear budget
  sum(d_i - 2e_i) <= e(k) <= (2/3)k + (log2 n_0)/3; the depth
  bridge forces unboundedly deep arrivals in regime I. The
  entry-tracking problem -- clause (iii) -- is the lane's named
  open gap. Proved (i)-(ii'); map: C.
tags: []
sources: []
id: L65
statement: |
  Charter map C on Z_2 (odd x -> 3x + 1, even x -> x/2; the shared
  tools package fixes the definition; v_2 is the 2-adic valuation,
  extended to rationals with odd denominator). A golden-mean word w
  (finite, nonempty, no factor 11, at least one odd symbol) with a
  odd and e >= 1 even symbols and period p = a + e has period map
  F_w = the composition of its p step maps in word order, an affine
  map F_w(x) = M x + c_w with M = 3^a/2^e and c_w in Z[1/2]; w is
  EXPANDING iff M > 1, and D(w) = log_6 M normalizes M = 6^{D(w)}.
  F_w has the unique fixed point x_w = c_w/(1 - M), a rational with
  odd denominator (2^e - 3^a is odd), hence a point of Z_2, and
  x_w < 0 when w is expanding; w is REALIZABLE if the C-itinerary
  of x_w is exactly w^inf. Let w be expanding and realizable. Then:
  (i) EPISODE THEOREM, exact: every positive integer n with entry
  depth d = v_2(n - x_w) >= e + 1 has C-itinerary beginning w^J for
  some J >= floor((d - e)/e); for every completed period j <= J,
  C^{pj}(n) = x_w + M^j (n - x_w) exactly, with depth ledger
  v_2(C^{pj}(n) - x_w) = d - je, and each period consumes exactly e
  halvings; the value after J periods is M^J n + (M^J - 1)|x_w| >
  6^{D(w)J} n -- a depth-d episode multiplies the value by more
  than 6^{D(w) floor((d-e)/e)}, exponential in the entry depth,
  with the +1's sign entering as the positive additive term.
  (ii) DEPTH BUDGET, linear with exact constants: along one
  positive integer orbit from n_0, for finitely many episodes
  (w_i, d_i) as in (i) with pairwise disjoint step ranges inside
  the first k C-steps, sum_i (d_i - 2 e(w_i)) <= e(k) <= (2/3) k +
  (log_2 n_0)/3, where e(k) counts even steps among the first k;
  both inequalities exact at every k (the second from 2^{e(k)} <=
  4^{a(k)} n_0, valid on positive orbits). For episodes at words of
  even-count e(w_i) <= E this caps the raw depth sum: sum_i d_i <=
  (2/3)k + (log_2 n_0)/3 + 2Em after m episodes.
  (ii') DEPTH BRIDGE: if two points of Z_2 have C-itineraries
  agreeing on their first p symbols, spelling a word with e even
  symbols, then their difference h satisfies v_2(h) >= e.
  Consequently, along any positive orbit whose itinerary-window
  discrepancy is unbounded above (regime I of the trichotomy of
  L44), the orbit is forced into ARRIVALS at unbounded 2-adic depth
  near expanding periodic points: windows w_i with D(w_i) ->
  infinity have a(w_i) -> infinity and e(w_i) >= a(w_i) - 1, are
  eventually expanding, and germ closure supplies a periodic point
  x_i whose word begins with w_i (period <= |w_i| + 5) with
  v_2(n_{t_i} - x_i) >= e(w_i) -> infinity. (Arrival, not
  necessarily episode: the closure word may extend w_i by up to 5
  symbols, so its episode threshold can sit up to ~6 above the
  guaranteed arrival depth.)
  (iii) NAMED OPEN GAP -- asserted by nothing on this page, stated
  as the exact missing piece: the ENTRY-TRACKING (recharge)
  problem. Prove that a positive integer orbit cannot infinitely
  often arrive at values n with v_2(n - x_{w_i}) = d_i ->
  infinity, where arrivals are produced by the orbit's own affine
  history (2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k), so entry at depth
  d is the diophantine tracking condition 3^{a(k)} n_0 + rho_k ===
  2^{e(k)} x_w (mod 2^{e(k)+d}). Binding falsifier constraint on
  any proof of (iii): parts (i)-(ii') are map-generic bookkeeping
  (verified exactly on 5x+1), and for 5x+1 the divergence threshold
  sits below the natural odd density, so expansion is typical there
  and a divergent 5x+1 orbit never needs atypically deep re-entry;
  an admissible (iii) proof must therefore consume the 6-specific
  overshoot room (forced odd-density overshoot > 1/20, certificate
  2^60 > 6^23) -- any argument transferring verbatim to 5x+1 proves
  too much and is rejected on sight. Per-class congruence forms of
  (iii) are already dead (L62's in-class families); see the
  entry_tracking door for the full constraint stack [map: C]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:30:00Z
updated: 2026-07-23T22:20:41Z
---

# wall/foundations/L65_shadow_episode_structure

[[wall/foundations/_index|..]]

[[wall/foundations/L65_shadow_episode_structure/_proof|_proof]]: Proof of L65
(shadow-episode structure): (i) by a parity-tracking induction (matched parities
preserve the difference up to the step multiplier, so depth >= e + 1 forces a
full period and drops the ledger by exactly e), iterated; (ii) by summing
per-episode halving consumption against the elementary chain
2^{e(k)} <= 4^{a(k)} n_0; (ii') by transporting a difference through matched
parities.

[[wall/foundations/L65_shadow_episode_structure/doors/_index|doors/]]: Doors of
L65: the open entry-tracking (recharge) door -- clause (iii), the deep-arrival
lane's live open problem, with its two-sided window and the binding constraint
stack any sound mechanism must clear.

[[wall/foundations/L65_shadow_episode_structure/evidence/_index|evidence/]]:
Machine evidence for L65: the overshoot certificate 2^60 > 6^23, the recomputed
word apparatus at the germs -1 and -5 (and 5x+1's -1), the exact episode
protocol over depth sweeps, the 27-orbit ascent pinned as the depth-5 episode,
the depth budget and its chain along test orbits, the depth bridge on all small
pairs, and the 5x+1 map-genericity control.

***

**Significance.** The regime-I decomposition of the deep-arrival lane: when a
positive orbit's window discrepancy is unbounded above -- the regime superlinear
divergence forces, per the trichotomy of L44 -- the bridge (ii') converts
word-level expansion into 2-adic arrival depth, and the episode theorem (i)
converts every sufficiently deep arrival into an exact, fully-billed ride:
forced periods, exact affine values, a per-period depth ledger, and exponential
exit growth. The budget (ii) then caps the total depth any orbit can spend,
linearly in time. What survives all of this exactness is (iii): nothing here (or
anywhere in the corpus) yet forbids an orbit from re-entering deep germ shadows
infinitely often. That entry-tracking problem is stated inside this claim as its
honest open clause, together with the binding constraint stack a sound mechanism
must clear -- the
[[wall/foundations/L65_shadow_episode_structure/doors/entry_tracking/_index|entry_tracking]]
door is the lane's live door, and the deep-arrival dictionary rows
[[wall/foundations/L110_deep_arrival_dictionary/_index|L110]] and
[[wall/foundations/L155_bounded_inventory_collapse/_index|L155]] (same area)
sharpen its admissibility conditions rather than duplicating it.

**Conventions.** The map is the charter map C on Z_2 throughout; step
counts are C-steps (never comparable with Syracuse block counts).
Golden-mean words, the discrepancy normalization M = 6^{D(w)}, and
realizability are as in the word apparatus of L44 (bare cite; the
definitions above are self-contained). Entry depth is always depth at
the germ point x_w, d = v_2(n - x_w), finite for every positive
integer n since x_w is a negative rational.

**Scope.** (i)-(ii') are proved, complete, and deliberately
map-generic: the identical episode identity holds for 5x+1 (verified
exactly in the evidence on its expanding word 100 with M = 5/4,
x_w = -1). The obstruction content of the lane therefore lives
entirely in (iii), and the map-genericity is a feature: it is what
makes the falsifier constraint in the statement binding. Even if
(iii) closes, only divergence is addressed -- cycles are untouched.
The budget (ii) is stated for the corrected difference form
sum(d_i - 2e_i); the raw depth sum obeys only the corollary form with
the additive 2Em term (a single deep episode at a word of large
even-count already exceeds e(k) in raw sum).

**Area frame.** [[wall/_index|The wall chapter frames this claim as
deep-arrival substrate carrying the chapter's falsifier discipline
inside a single statement: (i)-(ii') are deliberately map-generic
bookkeeping that can never cross alone, and the binding constraint
on clause (iii) — any proof transferring verbatim to 5x+1 proves
too much — is the operational falsifier applied to the lane's own
open gap, with the consumed +1 input named (the 6-specific
overshoot room)]].

**Standing.** Proved (see
[[wall/foundations/L65_shadow_episode_structure/_proof|_proof]]); (iii) open by
design, filed as the
[[wall/foundations/L65_shadow_episode_structure/doors/entry_tracking/_index|entry_tracking]]
door. Machine evidence green in quick and full modes: the episode protocol at
the germs -1 (word 10) and -5 (word 10100) across depth ranges with exact
values, ledgers, halving counts, and exit growth; the 27-orbit's famous ascent
31 -> 47 -> 71 -> 107 -> 161 pinned as exactly the depth-5 episode at -1; the
budget and its chain verified at every prefix of test orbits; the bridge on
sampled pairs; the overshoot certificate; and the 5x+1 control leg. Recorded by
its author; the tier records scrutiny within this tree only.

## Roadmap

- [x] (i)-(ii') proved: the episode theorem with its exact ledger and
  exponential exit growth, the linear depth budget, and the depth
  bridge forcing unboundedly deep arrivals in regime I; recorded by
  the author (tier 0).
- [x] Machine evidence green in quick and full modes, including the
  27-orbit ascent pinned as the depth-5 episode at -1 and the 5x+1
  map-genericity control.
- [x] Clause (iii) stated in-claim as the named open gap, with the
  binding falsifier constraint (an admissible proof must consume the
  6-specific overshoot room, certificate 2^60 > 6^23).
- [ ]
  [[wall/foundations/L65_shadow_episode_structure/doors/entry_tracking/_index|entry_tracking]]
  -- clause (iii), the deep-arrival lane's live open problem.

**Next:**

1. Press the entry_tracking door through its constraint stack: a
   non-tracking mechanism for the pair (3^{a(k)} mod 2^d, rho_k mod
   2^d) against the germ targets that consumes the 6-specific
   overshoot, reads arrival positions, and never degenerates to a
   per-class congruence form.
2. Independent fresh-context verification of (i)-(ii'), to lift the
   lane's foundation off author grade.
