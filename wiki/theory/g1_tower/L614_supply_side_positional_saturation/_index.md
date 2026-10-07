---
name: theory/g1_tower/L614_supply_side_positional_saturation
desc: |
  L614 (supply-side positional saturation): an explicit anchor word with
  DIV* and H1 whose bank rises at EVERY hop for EVERY mantissa, so no
  instrument reading only positional data plus DIV*, H1 and the displayed
  L577/L578/L598/L600/L610/L612/L613 statements can force a low bank
  landing. Closes route (i) of L600's trichotomy for bank-level
  conclusions, leaving the seed-bitlength route as the only survivor.
  A no-go; bounds nothing, kills a proof class. Map: T.
tags: []
sources: []
id: L614
statement: |
  SUPPLY-SIDE POSITIONAL SATURATION. Setting: L577's anchor vocabulary
  verbatim (positive shortcut-T orbit, T(x) = (3x+1)/2 at odd x and x/2 at
  even x; anchors are maximal-odd-run starts, x_r + 1 = 2^d m with m odd,
  d = v_2(x_r + 1) >= 1; consecutive anchors hop by THEOREM U (L379, tier 1,
  fenced) m'·2^{d'+g} = 3^d·m + (2^g − 1) with g = v_2(3^d m − 1) >= 1
  simultaneously the gap length, L577(D)); the positional predicates
  DIV*(w) and H1(w) of L601; LEMMA A of L600.

  THE WORD. Fix d_0 >= 4 and put d_{i+1} = d_i + 1, g_i = 1, and

      w = 1^{d_0} 0 1^{d_1} 0 1^{d_2} 0 ...

  (VARIANT, the deep ray: d_0 >= 18 and d_{i+1} = ceil(3 d_i / 2) — this is
  the ceil(3d/2) ray of L34, re-read as anchor depths rather than as L34's
  abstract ghost sizes; every clause below holds for it verbatim. Taking
  d_0 >= 99 in either form puts the whole word inside NBT-Q's deep regime.)

  (a) PD AND CLEARANCE. With r_0 = 0, r_{i+1} = r_i + d_i + 1 and the
  L577 score B_{r_i} = 3d_i − 2r_i, one has
  B_{r_{i+1}} − B_{r_i} = 3d_{i+1} − 5d_i − 2 < 0, so the anchor scores
  strictly decrease; hence by L577(A) EVERY anchor is pd and the next anchor
  is the next pd anchor. The clearance is exactly

      Q_i = 3 d_{i+1} − 2,

  by L577(B)'s closed form (the suffix max sits at the first later anchor
  because the scores decrease), and again by L578(b)'s accounting identity
  Q_r = 3D − 2·tau on the canonical next-pd window, which here has
  (tau, O, E) = (1, 0, 1) and D = d_{i+1} — the window is the single even
  step of the gap. Both routes are recorded because they are independent.

  (b) H1 HOLDS, IN TENDING FORM. Q_i -> infinity, so by L577(E) — an IFF —
  H1(w) holds; the minimum pd depth in block i is ceil(Q_i/5) -> infinity,
  and the depth-zero gap point is not pd because Q_i > 0. The pd demand
  5 d_i >= Q_i holds throughout (equivalently L578(a) at a pd anchor), and
  L578(e)'s telescope is exact: B_{r_i} − B_{r_{i+1}} = 5 d_i − Q_i.

  (c) DIV* HOLDS. In L601's coordinates P_N = 3^{O_N}/2^N and
  S_N = sum_{k<N} w_k 2^k 3^{−O_{k+1}} >= 0. Within a block each odd step
  multiplies P by 3/2 and the single even step is the block's endpoint, so
  P attains its per-block minimum at an endpoint; and at endpoints
  P_{N_i} = prod_{j<i} 3^{d_j}/2^{d_j+1} with every factor > 1 (d_j >= 2)
  and the factors tending to infinity. Hence P_N(1 + S_N) -> infinity,
  which is DIV*(w).

  (d) THE BANK RISES AT EVERY HOP, FOR EVERY MANTISSA. At every hop

      2^{d_{i+1} + g_i} < 3^{d_i},

  with the exact certificate 3^4 = 81 > 64 = 2^6 and the induction
  3^{d+1} = 3·3^d > 3·2^{d+2} > 2^{d+3} (for the variant ray, the exact
  certificate 9^18 = 150094635296999121 > 144115188075855872 = 8^19 and
  multiplication by 9 > 8 give 3^d > 2^{ceil(3d/2)+1} for every d >= 18;
  the surrogate 9^d > 8^{d+1} is used because the raw predicate is NOT
  monotone below 18 — it holds at d = 12 and fails at d = 17). Therefore by
  L600 LEMMA A ("2^{d'+g} < 3^d => m' > m unconditionally in m") every
  realization of w, for EVERY odd source mantissa, satisfies m_{i+1} > m_i
  at every hop. No hypothesis on the mantissa is used.

  (e) REALIZATIONS ABOVE EVERY FLOOR. For every W >= 1 and every bank floor
  M there is a positive integer whose orbit realizes the first W blocks of w
  with m_0 > M; by (d) all W+1 of its banks then exceed M. This is L600
  THEOREM 2 (items 1 and 3) applied to the prefix; the source-side form,
  which additionally displays the class explicitly, is
  m_0 ≡ (2^{A_W} − C_W)·3^{−D_W} (mod 2^{A_W+1}) with A_0 = D_0 = C_0 = 0,
  A_{i+1} = A_i + d_{i+1} + 1, D_{i+1} = D_i + d_i,
  C_{i+1} = 3^{d_i} C_i + 2^{A_i} (composed THEOREM U at g = 1; terminal
  oddness pins the class, and L30(ii)'s level-k parity congruence makes the
  whole class share the prefix, since d_0 + A_W + 1 = sum_{i<=W} d_i + W + 1
  is exactly the raw prefix length through the terminal odd-run exit).

  COROLLARY 1 (THE SUPPLY-SIDE NO-GO). No instrument whose only inputs are
  positional anchor-stream data together with DIV*, H1, and the DISPLAYED
  statements of L577, L578, L598 (NBT, NBT-F, NBT-Q), L600, L610, L612 and
  L613 can force even one low bank landing — hence none can force low-bank
  recurrence, and none can lower-bound low-landing frequency. Reason: w
  satisfies every one of those inputs, and by (d)+(e) its realizations have
  no bank at or below any prescribed floor. Scoped exactly as L613(e) scopes
  its own ceiling: this is a statement about compositions consuming the
  ENUMERATED displays, never "no argument can ever".

  COROLLARY 2 (COLLAPSE OF L600'S TRICHOTOMY, BANK-LEVEL CONCLUSIONS).
  L600's COROLLARY requires any proof of the surviving target to consume
  (i) the infinite tail — divergence, or H1's eventually-always quantifier;
  (ii) the seed's own bitlength (the per-orbit ineffective variant); or
  (iii) archimedean data comparing x_N to the seed, which L326 pre-kills.
  The word w HAS the full infinite-tail data — DIV* and H1 both hold — and
  still admits no low bank. So for bank-level conclusions route (i) is
  INSUFFICIENT BY ITSELF; with (iii) pre-killed, route (ii) is the only
  surviving branch, unless an additive global currency outside the named
  display set is introduced. Equivalently, in L601's terms: a surviving
  supply-side instrument must consume the integrality of nu(w).

  SCOPE, STATED LOUD. (1) This bounds nothing and asserts nothing about the
  target's truth: if L527 holds there are no divergent H1 orbits and the
  target is vacuously true. w is precisely a candidate counterexample WORD;
  whether its 2-adic seed nu(w) is a non-negative rational integer is TIF*
  (L601), which is open, and nothing here bears on it. (2) Every eventual
  statement is the eventually-always TENDING form, never merely-unbounded.
  (3) Every quantifier is read past the first anchor (L577's initial-segment
  fence); the source anchor here is odd, so r_0 = 0 is an anchor and no
  initial even segment arises. (4) NBT-Q is NOT consumed — the witness makes
  its antecedent empty, since a non-increasing run needs m_{n+1} <= m_n and
  no hop here has one — so L598's candidate-proof rung and defective evidence
  warrant are not inherited. Likewise no L610 numerical bound and no L591
  face is consumed: L610's low-bank displays are satisfied vacuously, never
  used as premises. The only imports are L577, L578, L600, L601 and, fenced
  to the hop identity, L379; L30(ii) for the prefix congruence; L34 for the
  variant ray's provenance. (5) No novelty is claimed: L600 and L601 already
  identify the governing obstruction class and its integrality address, the
  variant ray is L34's, and the underlying strategy — exhibiting a 2-adic
  word satisfying every necessary condition — is the classical Z_2 shift
  obstruction the Bernstein-Lagarias conjugacy already carries. The
  fleet-wide prior-art sweep remains owed. [map: T]
status: proved
tier: 0
depends_on: [L577, L578, L600, L601, L379, L30, L34]
created: 2026-07-30T11:04:09Z
updated: 2026-10-07T19:16:04Z
---

# theory/g1_tower/L614_supply_side_positional_saturation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L614_supply_side_positional_saturation/_proof|_proof]]: Proof of L614: the score decrement and both clearance routes (a),
the H1 iff and pd demand (b), DIV* via block-boundary minima (c),
the exact bank-rise certificates and L600 LEMMA A (d), the source
class from the composed hop equations with L30(ii)'s bijection and
L600 THEOREM 2 (e), and the two no-go corollaries at L613(e)'s
scope.

[[theory/g1_tower/L614_supply_side_positional_saturation/evidence/_index|evidence/]]: Exact checks for the positional saturation word: a raw-replay spine
(the source mantissa built from the composed g = 1 hop equations, T
itself iterated, every corpus quantity — anchors, depths, scores, pd,
the clearance from two routes, the telescope, DIV* in Fraction
arithmetic, the bank direction — recovered from the raw parity word)
on five word/floor cases over both rays, the clause-(d) certificates
with their exact thresholds, and six negative controls that must fire.

[[theory/g1_tower/L614_supply_side_positional_saturation/verification_record|verification_record]]: A reviewer-filed, not graded verdict on this card: refuted-as-stated —
COROLLARY 1 and 2 make an invalid 2-adic finite-prefix-to-integer
transfer, the final author gate reads stale cached summaries (three
false-leaf mutations stay PASS), and the L600/L601
consumptions fail the dependency contract. Clauses (a)-(e) survived
whole. No tier move; reviewer-filed standing only. The refuted
corollaries are card content; any statement repair belongs to the
author, never to this record.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the
supply-side bank program this no-go re-points]].

## Significance

The supply-side answer to the rank-1 door's injection (b) for the display
currency, and the collapse of the door's obstruction menu to one branch. The
door's fence offered a disjunction — consume the infinite tail, or be
per-orbit ineffective in the seed's bitlength — and every supply-side posing
on this lane has cleared the post-tape class by the first disjunct ("the
infinite tail is consumed ONLY through L29(i)", L610 §4). COROLLARY 2 closes
that disjunct: an explicit word carries the complete positional content of
L527's horn — DIV\* and H1, by L601 the whole of it — while L600 LEMMA A
forces every realization's bank to rise at every hop, for every mantissa,
with realizations above every floor. Consuming the infinite tail is
therefore necessary but not sufficient for bank-level conclusions; the
surviving address is seed-bitlength non-uniformity — in L601's vocabulary,
the integrality of `ν(w)` — or a currency outside the display set entirely.
A no-go: it bounds nothing, kills a proof class, and leaves L527 exactly as
open as it found it. The census no-go (L613(e)) walled multiplicity-bound
currencies; this walls the display currency wholesale.

## How to verify

[_proof.md](_proof.md) carries the six proofs: the score decrement and both
clearance routes (a), the H1 iff and pd demand (b), DIV\* via block-boundary
minima (c), the exact bank-rise certificates with L600 LEMMA A (d), the
source class from the composed hop equations with L30(ii)'s bijection and
L600 THEOREM 2 (e), and the two corollaries at L613(e)'s scope. Consumed
rows: [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (A)/(B)/(D)/(E) with its initial-segment fence, [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]]
(a)/(b)/(c)/(e)/(f), [[theory/g1_tower/L600_post_tape_universality/_index|L600]] (LEMMA A, THEOREM 2, COROLLARY), [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (DIV\*, H1
positionality, TIF\*), [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1, fenced — the hop identity only),
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]](ii) (tier 1), [[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] (tier 1 — provenance of the variant ray). L326 enters
only through L600's COROLLARY route (iii). NBT-Q, L610's numerical bounds,
and every L591 face are satisfied displays, never premises (scope clause 4).

From the repository root:

```sh
python3 wiki/theory/g1_tower/L614_supply_side_positional_saturation/evidence/main.py
```

`evidence/main.py` exits 0: exact-integer certification with a raw-replay
spine — the source mantissa built from the composed hop equations, `T`
itself iterated, every corpus quantity (anchors, depths, scores, pd, Q from
two routes, the telescope, DIV\* in Fraction arithmetic, the bank direction)
recovered from the raw parity word; five word/floor cases on both rays
(`d_0 = 4` linear through `d_0 = 128` variant, floors to `10^50`), the
clause-(d) certificates with their exact thresholds (least `d = 4` linear;
the variant's raw predicate holds at 12, fails at 17, stable from 18), and
six negative controls that must fire (wrong residue breaks the word, a
shallow ray breaks LEMMA A's criterion, an increasing-score ray breaks
every-anchor-pd, L578(b)'s certificate flips exactly where it must).

## What this does NOT establish

Nothing about the target's truth: if L527 holds there are no divergent H1
orbits and the surviving target is vacuously true. `w` is a candidate
counterexample *word*; whether its 2-adic seed `ν(w)` is an integer is
TIF\* (L601), open, and untouched. COROLLARY 1 is scoped to compositions
consuming the enumerated displays — never "no argument can ever". The
backward-tree grade is NOT cleared wholesale: the recorded BX death
mechanism of L34's ghost (L96: "S\* fails BX1") cannot transfer — every
finite-prefix realization anchor is a genuine positive integer with the
preimages BX1 demands — but whether some other BX-grade argument reaches
this witness is open (the lead below).

## Current standing

Proved, tier 0 — author-recorded; one within-chain adversarial walk and two
independent within-chain implementations of the checks (raw-replay spine and
inverse-cylinder spine); an UNGRADED fresh-context verdict filed by an
independent reviewer stands at
[[theory/g1_tower/L614_supply_side_positional_saturation/verification_record|verification_record]]
— refuted-as-stated on the corollary 2-adic-transfer, evidence-gating, and
dependency-contract surfaces, clauses (a)-(e) surviving whole — no graded
independent pass, and the corollaries' statement repair falls to the
owner. No novelty is claimed: L600/L601 already
name the obstruction class and its integrality address, the variant ray is
L34's verbatim, the finite-prefix realization fact is L600 THEOREM 2's, and
the strategy — a 2-adic word satisfying every necessary condition, so that
only integrality is missing — is the classical Z_2 shift obstruction the
Bernstein–Lagarias conjugacy already carries. The prior-art
sweep (Steiner / Simons–de Weger) remains owed. The statement's gloss
"L379, tier 1" records the standing L379 held until it was lowered on
2026-09-17; L379 has since returned to tier 1 on the record filed under its
`evidence/verify/refutation_review/`.

## Known consumers

- `wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/` — the
  height/bank-LEVEL column (injection (b)): COROLLARY 1 walls the
  display-only supply side, COROLLARY 2 names the single surviving address.
- `wiki/research/spine_potential/g1_tower_kill_l527/leads/single_sided_supply_channel/`
  §5 item 1 — the share-floor frequency question this answers negatively
  for the enumerated display currency.
- `wiki/theory/g1_tower/L600_post_tape_universality/` — COROLLARY 2 sharpens
  L600's own trichotomy; LEMMA A and THEOREM 2 are the load-bearing
  imports.
- `wiki/theory/g1_tower/L601_tape_infinitude_form/` — the residual address; note
  that L601's own evidence template `d_i = i+2` is this word one step too
  shallow (its `d_0 = 3` hop fails the bank-rise criterion; from `d_0 = 4`
  everything holds).
- `wiki/theory/g2_divergence/b2/L34_ghost_ray_divergence/` — provenance of the
  variant ray; its doors page records the ghost shape dying class-wide at
  the backward-tree grade (mechanism dismissed for this witness, grade
  open).
- `wiki/theory/g1_tower/L613_pair_uniform_census_rate/` — (e) of that row is the
  scoping model COROLLARY 1 copies.
- [[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
  and
  [[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]
  — COROLLARY 2's named surviving branch (instruments consuming the
  integrality of `ν(w)`) is inhabited: the ramp lead carries a tier-0
  candidate proof, not filed as a claim, that the linear ray's seed is
  irrational (its integer-increment extension, refutation-failed on the
  lead's blind re-review of 2026-10-02; the lead's retained evidence
  legs check even increments only), and
  the surplus demand law is the route-(ii) instrument form. TIF\* stays
  open on this card. COROLLARY 1's supply-side no-go survives in its
  finite-prefix reading.

## Roadmap

- [x] Statement, proof, and runnable evidence filed; the door's height
  column, the supply-channel lead, and the forest-pincer entry point here.
- [ ] The open lead: whether a backward-tree-grade argument reaches this
  witness — the recorded BX mechanism (no preimages) is dismissed, the
  grade is not. The natural next probe against COROLLARY 1's scope.
- [ ] Independent fresh-context adversarial verification (this row
  composes at tier 0 until then).

**Next:**

1. The BX-grade probe on the witness (lead, not resolved here).
2. Independent fresh-context verification.
