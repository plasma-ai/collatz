---
name: theory/g1_tower/L598_nonincreasing_bank_trio
desc: |
  L598 (the non-increasing-bank trio, three objects at three rungs):
  NBT — no divergent orbit's bank can stop rising (proved, effective,
  elementary + L328); NBT-F — frozen hops land logarithmically
  shallow, 2^(10 d') < 1080^10 * d^133 per hop (proved); NBT-Q — deep
  non-increasing runs are bank-length-priced, N <= 2*m_0 + 1 at
  depths >= 99 below the physical ceiling (candidate proof awaiting
  adversarial audit — the rung is part of the statement). Map: T.
tags: []
sources: []
id: L598
statement: |
  THE NON-INCREASING-BANK TRIO (three objects at three rungs; the rungs
  are part of the statement). Setting: L577's anchor vocabulary verbatim
  — positive shortcut-T orbit, anchors are maximal-odd-run starts,
  x_r + 1 = 2^d·m with m odd, d = v_2(x_r + 1) >= 1; consecutive anchors
  hop by THEOREM U (L379, tier 1, fenced):
  m'·2^{d'+g} = 3^d·m + (2^g − 1), g = v_2(3^d·m − 1) >= 1, d' >= 1
  (L577(D)). A hop is FROZEN iff m' = m, STRICT iff m' < m; a
  NON-INCREASING RUN of length N is N consecutive hops with
  m_{n+1} <= m_n throughout. L3 = log2 3.
  NBT — THE TAIL EXCLUSION (proved statement): no divergent positive
  T-orbit has an infinite anchor tail on which m_{n+1} <= m_n.
  Equivalently: on every divergent positive T-orbit the bank strictly
  rises infinitely often.
  NBT-F — THE PER-HOP FROZEN DEPTH CRASH (proved statement, per hop):
  every frozen anchor hop on any positive T-orbit satisfies the exact
  integer inequality 2^{10·d'} < 1080^{10}·d^{133}, i.e.
  d' < log2(1080) + 13.3·log2(d) — frozen hops land logarithmically
  shallow, regardless of source depth. No divergence, no tail: this is
  steps (2)–(4) of NBT read per-hop. Non-vacuity: at d = 800 the least
  forbidden landing is d' = 139. Essential hypothesis: the bound FAILS
  on non-frozen hops (330 violations on the census corpus —
  near-critical hops land at d' ≈ 1.585·d, far above logarithmic), so
  the frozen constraint carries the whole content. Frozen hops are
  S-unit-rare: exactly three solutions
  (m, d, g, d') = (1,1,1,1), (1,2,3,1), (3,3,4,1) on the domain
  m <= 2000, g <= 64, d <= 400 (three independent enumeration methods
  agree), all with d' = 1.
  NBT-Q — THE DEEP-RUN LENGTH BOUND (CANDIDATE PROOF awaiting
  adversarial audit — the rung is part of the statement). Define
  E(D) := min{ s >= 1 : 1080^{10}·s^{133} > 2^{10·D} } (exact integers;
  nondecreasing). Facts: E(D) > D iff D >= 99, and the iterates from 99
  escalate: E(99) = 103, E²(99) = 127, E³(99) = 444,
  E⁴(99) = 6,627,434,399 (exact). Theorem: in any non-increasing run
  (anchors n = 0..N): (1) (bank units; no depth hypothesis) strict hops
  number at most (m_0 − m_N)/2 <= (m_0 − 1)/2 — odd integers drop by at
  least 2; (2) (the crash as a source constraint) every frozen hop has
  d_n >= E(d_{n+1}) (NBT-F, by minimality of E); (3) (deep runs are
  short) if every depth d_0..d_N >= 99, a maximal block of k consecutive
  frozen hops forces block-start depth >= E^k(99) (backward induction; E
  nondecreasing), so with T := max{k >= 0 : E^k(99) <= D_max},
  N <= (m_0 − 1)/2 + ((m_0 + 1)/2)·T (blocks are separated by strict
  hops, so at most (m_0 + 1)/2 blocks); (4) (physical corollary) if
  D_max < E⁴(99) = 6,627,434,399 — every anchor of every orbit value
  below 2^{6.6·10^9} — then T <= 3 and N <= 2·m_0 + 1. Reading: deep
  non-increasing stretches are bank-length-priced — a stretch at depths
  >= 99 longer than 2·m_0 + 1 forces a bank rise inside it. The >= 99
  hypothesis is necessary in kind: the trivial cycle's hop (1,1,1,1) is
  frozen at depth 1 forever, so no depth-free bound on frozen blocks
  exists. Corpus reality: the deep regime is EMPTY on convergent data
  (no run of length >= 2 has all depths >= 99; max min-depth 4; longest
  run 19, at seed 2^107 − 1, shallow) — consistent with frozen rarity,
  and the constraint lives exactly where H1's tension lives. [map: T]
status: proved
tier: 0
depends_on: [L328, L379, L29, L577]
created: 2026-07-30T02:32:00Z
updated: 2026-10-07T20:29:29Z
---

# theory/g1_tower/L598_nonincreasing_bank_trio

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L598_nonincreasing_bank_trio/_proof|_proof]]: Proof of L598's NBT: the six-step argument — eventually-constant
tail, the frozen-hop law with the frozen gap floor, the linear form
small to a degree governed by the landing depth, L328 at (A_n, d_n),
the D0 = 99 crossover with persistence certificate, and bounded
values against divergence (L29(i)) plus anchor infinitude (L577's
run law).

[[theory/g1_tower/L598_nonincreasing_bank_trio/evidence/_index|evidence/]]: Machine controls for the non-increasing-bank lead: the tail
exclusion's control (frozen-solution enumeration, the D0 = 99
crossover with persistence certificate, corpus scan with zero
crash-bound violations, longest-run census) and the quantitative
form's control (exact E-iterates, the strict-hop law, the deep-regime
emptiness check, both essential-hypothesis mutations) — exact
integers throughout, no floats in any verdict.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the
supply-side bank program these claims price]].

## Significance

The first effective supply-side fragment in the bank currency of the
rank-1 door's open height/bank-LEVEL column: NBT gives the qualitative
supply fact (the bank rises infinitely often on every divergent orbit — no
H1 hypothesis), NBT-F the per-hop mechanism (frozen hops land
logarithmically shallow), and NBT-Q its effective deep-regime quantitative
form (bank-linear length pricing). Supply-side LENGTH pricing; the
FREQUENCY (density) law stays the door's named missing object, and L527
does not move. No gap hypothesis anywhere (contrast F-1's bounded-gap
regime on [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]]).

## Positioning (checked live against the ledger)

- **[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](a)
  subsumes NBT's STATEMENT** (F-2 on the door's ledger): its
  bounded-mantissa tail exclusion is gap-free, and a non-increasing tail
  is bounded by its first term; per fixed `M` its isolation consequence
  even kills finite runs past an ineffective prefix. The marginal content
  here is EFFECTIVITY and shape: elementary + L328 (tier 1) where L580 is
  Evertse-lineage ineffective; explicit `D0 = 99`, explicit value cap, no
  prefix; per-hop (NBT-F) and per-run (NBT-Q) displays L580 has nothing like.
  The same elementary+effective vs. ineffective trade the corpus records
  between L579 and L580, now on the non-increasing stratum.
- **L579(iv)/(v)** need bounded gaps; these claims have no gap hypothesis
  (the crash reads the landing depth only; `g` is free). Conversely L579
  prices strict-drop stretches the crash says nothing about.
  Complementary, not subsumed.
- **L579(ii)'s depth pinch** is linear in `d`; NBT-F is logarithmic on
  the frozen stratum. Not subsumed.
- **Surviving complement, named exactly:** runs with any anchor below
  depth 99 (unbounded length as far as these claims know — F-1 prices
  them only at bounded gaps); the strict-drop budget itself; every
  configuration where the bank RISES.

## Fence ruling (the door's N1/N2, ruled by a non-author of record)

The door carries N1 (pairwise-Diophantine instruments cannot be the rate
law) and N2 (the per-hop bank price of a landing depth is an identity —
deep sources are free). **Ruling: neither fence bars these claims, and
both fences stay in force as stated.** Grounds: (a) both killing
mechanisms require mantissa freedom — N1's height-nonuniformity killer
chooses `m' ≈ m·3^d/2^h`, N2's escape finances a deep landing through the
mantissa/source channel — and the frozen constraint `m' = m` provably
removes that freedom: NBT-F's linear form `A − d·L3` contains no mantissa
at all (`m` cancels into `k`). (b) Neither claim asserts what the fences
forbid: NBT-F is a structural exclusion claiming no payment (not a "bank
price"), NBT-Q is a cross-hop run-length bound, and neither claims
rate-law standing. (c) The essential-hypothesis mutation re-confirms N2's
content off the frozen stratum: non-frozen hops violate the crash bound
330 times on the corpus — deep landings are financeable exactly where N2
says they are.

## How to verify

[_proof.md](_proof.md) carries NBT's six-step argument whole; NBT-F is
steps (2)–(4) read per-hop; NBT-Q's items (1)–(4) carry their arguments
in the statement (bank units, minimality of `E`, backward induction,
exact iterates). Consumed rows:
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1 — the
measure at `(A_n, d_n)`),
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] THEOREM U (tier 1,
fenced), [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i) (tier read live — divergence dichotomy), and
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s run law
(anchors are infinite) with (D) (tier 1, repaired). No gap hypothesis
anywhere; no L580 consumption (the positioning above is comparative
only). `evidence/main.py` composes the two controls — the tail
exclusion's control and the quantitative form's control — in exact
integers with both essential-hypothesis mutations.

## Current standing

Proved, tier 0 — one card, three parts at their stated rungs. NBT has one
same-chain fresh-context pass plus an independent re-derivation of steps
(2)–(4); NBT-Q has one non-author same-chain pass (the audit of record:
full re-derivation plus a fresh digest-verified control run,
byte-identical results). An outside fresh-context adversarial pass,
charged to refute and reading only bytes at the pin of 2026-07-30,
re-derived all three rungs on structurally disjoint routes
(landing-depth-first frozen enumeration; exact 133rd-root Newton descent
for `E`; abstract strict/frozen ledgers for the run combinatorics) and
refuted none of them — including the strict `E⁴(99)` ceiling boundary and
the N1/N2 fence ruling; its two findings were evidence-coverage defects,
repaired here: the census stream walk fails loudly when the step cap
truncates any anchor stream (previously a truncated census was silently
certified), and the exact iterate clause `E⁴(99) = 6,627,434,399` is
gated, not just printed (previously a wrong iterate left the control
green). NBT-Q's rung stays candidate-proof as the statement labels it.
Tier stays 0 throughout on this row's own gates (NBT-Q's candidate-proof
rung; no fresh pass on the repaired card since the coverage repairs of
the cycle pinned on 2026-07-30 landed); the consumed L577 row is read
live at tier 1 (the batch dependency-ordered verify pass ran and booked
it). The statement's gloss "L379, tier 1" records the standing L379 held
until it was lowered on 2026-09-17; L379 has since returned to tier 1 on
the record filed under its `evidence/verify/refutation_review/`. Nothing
here promotes.

## Roadmap

- [x] Statement, proof, and runnable evidence filed; the source lead on
  L579's ladder points here; a fragment-candidate pointer rides the
  door's height column.
- [x] Outside fresh-context adversarial pass (run at the pin above; NBT,
  NBT-F, and NBT-Q's block argument survived on disjoint routes; both
  evidence-coverage defects repaired — fail-loud step cap, gated exact
  iterates).
- [ ] NBT-Q's rung lift (the candidate-proof label is part of the
  statement; lifting it is a statement change riding the batch
  dependency-ordered verify pass with the consumed spine rows).

**Next:**

1. The batch dependency-ordered verify pass over the consumed spine rows.
2. NBT-Q's rung lift on the statement, once that pass lands.
