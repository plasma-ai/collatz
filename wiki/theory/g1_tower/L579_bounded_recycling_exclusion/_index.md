---
name: theory/g1_tower/L579_bounded_recycling_exclusion
desc: |
  L579 (the bounded-recycling exclusion): no divergent positive
  T-orbit has an infinite anchor tail with gaps <= G and mantissas
  <= M, for any G, M — fence-free and elementary (THEOREM U +
  lifting-the-exponent at 3 + pigeonhole on hop types), with a
  hypothesis-free windowed form at an explicit depth d*(G, M). The
  first unconditional fragment of L428's named missing object. Map: T.
tags: []
sources: []
id: L579
statement: |
  THE BOUNDED-RECYCLING EXCLUSION (anchor-stream demand law, first
  fragment). Setting: plus lane of the shortcut map T in L379's
  anchor coordinates, carried verbatim — anchors are maximal-odd-run
  starts, x_r + 1 = 2^d·m with depth d = v_2(x_r + 1) >= 1 and odd
  mantissa m; consecutive anchors hop by THEOREM U (L379,
  quantifier-free per hop): m'·2^{d'+g} = 3^d·m + (2^g − 1) with gap
  g = v_2(3^d·m − 1) >= 1. The TYPE of a hop is the triple
  (m', m, 2^g − 1). L3 = log2 3; certificates 3/2 < L3 < 8/5 are
  2^3 < 3^2 and 3^5 < 2^8. (i) RECURRENCE SPARSITY FOR HOP TYPES
  (self-contained arithmetic; no orbit input). Fix positive integers
  mu, mu', c. Any two DISTINCT solutions (a_1, b_1) != (a_2, b_2) in
  positive integers of 2^a·mu = 3^b·mu' + c have a_1 != a_2,
  b_1 != b_2, (a_2 − a_1)(b_2 − b_1) > 0, and |a_2 − a_1| ·
  3^{v_3(mu) + 1} >= 2·3^{min(b_1, b_2)}. Proof mechanism: subtract
  the two instances, 2^{a_1}·mu·(2^{Δa} − 1) = 3^{b_1}·mu'·(3^{Δb} −
  1) with v_3(3^{Δb} − 1) = 0, take v_3, and apply
  lifting-the-exponent (v_3(2^t − 1) = 0 for odd t, = 1 + v_3(t/2)
  for even t); equivalent order form: ord(2 mod 3^k) = 2·3^{k−1}.
  The carry sign is irrelevant to the valuation step, so (i)
  transports verbatim to the twin lane (c negated), same constants.
  (ii) DEPTH PINCH ON A HOP (one line from THEOREM U): every hop has
  2^{d'+g}·m' >= 3^d + 1; and if 2^g <= 3^d then
  2^{d'+g}·m' < 3^d·(m + 1). Hence on a hop with g <= G and
  m, m' <= M: d' > L3·d − G − log2 M and d' < L3·d + log2(M+1) − 1;
  in particular with C := G + log2 M, d > C/(L3 − 1) forces d' > d.
  (iii) THE WINDOWED EXCLUSION (every positive T-orbit — no
  divergence, no distinct-values, no height hypothesis). Let
  G, M >= 1 be integers, S = {odd positive integers <= M},
  P = |S|^2·G, D_0 = (G + log2 M)/(L3 − 1). Suppose some P + 1
  consecutive anchor hops n = N, …, N+P all have g_n <= G and
  m_n, m_{n+1} <= M, with d_N > max(D_0, G). Then 2·3^{d_N − 1} <=
  M·(L3^{P+1}·(d_N + 2·log2(M+1)) + G). Consequently, with d*(G, M)
  the least D >= 1 violating this display (explicit, and certified
  computable with L3 < 8/5), NO SUCH WINDOW EXISTS WITH
  d_N > d*(G, M). Computed values (with the 8/5 upper certificate):
  d*(1, 9) <= 17, d*(2, 9) <= 28, d*(3, 27) <= 261. Asymptotics,
  INVENTORY-SCOPED: with P = ceil(M/2)^2·G and α = log_3(log_2 3)
  (≈ 0.4192, certified brackets from 3/2 < L3 < 8/5),
  d*(G, M) = α·P + o(P) as P → ∞ at fixed M; the THRESHOLD of
  (iii)/(v) is max(D_0, G, d*), and the d* term dominates it only on
  inventories where α·ceil(M/2)^2 > 1/(L3 − 1) — e.g. M >= 5 fixed,
  G → ∞. NO inventory-free asymptotic holds for the threshold: at
  M = 1 the threshold is D_0 = G/(L3 − 1) + O(1) ≈ 1.71·G,
  approximately 4× the α·P slope (exact counterinventory: B = 1,
  G → ∞). (iv) TAIL EXCLUSION (divergent
  orbits). No divergent positive T-orbit has an infinite anchor tail
  on which g_n <= G and m_n <= M. (Divergence gives values -> ∞,
  consumed: L29(i); then x_{r_n} + 1 = 2^{d_n}·m_n <= 2^{d_n}·M
  forces d_n -> ∞, and any far-enough window of P + 1 tail hops
  contradicts (iii).) (v) THE BANK-CHURN LAW (demand-side reading,
  the door's currency). On a divergent positive T-orbit, every
  infinite anchor tail has limsup max(g_n, m_n) = ∞; quantitatively,
  any stretch of more than ceil(B/2)^2·G consecutive hops with gaps
  <= G whose FIRST depth exceeds max(D_0(G,B), G, d*(G,B)) contains
  a mantissa > B — equivalently, a gap-bounded stretch of length
  > ceil(B/2)^2·G with mantissas <= B forces its first depth
  <= max(D_0(G,B), G, d*(G,B)) (the exact, effective threshold; its
  inventory-scoped asymptotic is (iii)'s). Inverting on inventories
  where the d* term dominates (per (iii)'s asymptotic — e.g. M >= 5
  fixed, G → ∞): from d*(G, B) = α·⌈B/2⌉²·G + o(P), a stretch of
  length > ⌈B/2⌉²·G with first depth d and bank <= B forces
  ⌈B/2⌉ >= sqrt(d/(α·G))·(1 + o(1)), i.e.
  B >= 2·sqrt(d/(α·G))·(1 + o(1)) − 1 — exactly B >= 2·⌈B/2⌉ − 1,
  never B >= 2·⌈B/2⌉: at fixed odd B the lost unit is NOT an o(1)
  relative error, and no uniform variable-B asymptotic is proved
  here, so no constant-2 lower bound on B itself is carried; the
  ⌈B/2⌉ display is the claim, and the o(1) is (iii)'s
  inventory-scoped o(P) error, carried, never dropped (the
  first-depth reading; nothing here bounds the depth a shorter
  stretch can REACH, which grows geometrically by (ii)).
  (vi) THE BANK TELESCOPE, EXACT (one line from THEOREM U per hop).
  Over any N consecutive hops, log2 m_N − log2 m_0 =
  Σ_{n<N}(L3·d_n − d_{n+1} − g_n) + Σ_{n<N} eps_n, with
  eps_n = log2 f_n, f_n = 1 + (2^{g_n} − 1)/(3^{d_n}·m_n) THEOREM
  U's telescope factor, 0 < eps_n < log2(1 + 1/x_{r_{n+1}}) (L379's
  f-bracket). On any orbit with pairwise-distinct values (e.g.
  divergent, L29(i)) the error is LOGARITHMIC IN THE COUNT,
  unconditionally: Σ_{n<N} eps_n < log2(N + 1) — the N distinct
  positive anchor values are majorized by the N smallest positive
  integers, and Σ_{k<=N} log2(1 + 1/k) = log2(N+1) exactly.
  READING: the mantissa bank is funded, up to a log-in-count error,
  exactly by the accumulated depth-growth deficit against the
  critical ratio L3 — a bank spike of size S at hop N certifies
  accumulated deficit >= S − log2(N+1) − log2 m_0. ON DIVERGENT
  ORBITS the error is an orbit CONSTANT and the certificate is
  N-FREE: FLOOR (consumed: L683 — on a divergent positive T-orbit
  the reciprocal sum over its odd points converges, Σ 1/x_p < ∞;
  anchor values are odd orbit points) gives
  Σ_n eps_n <= (Σ_n u_n)/ln 2 < ∞ with
  u_n = (2^{g_n} − 1)/(3^{d_n}·m_n), via
  eps_n = log2(1 + u_n) <= u_n/ln 2 and u_n < 1/x_{r_{n+1}} (L379's
  f-bracket) — so a bank spike of size S at ANY hop certifies
  accumulated deficit >= S − C − log2 m_0, with C = Σ_n eps_n the
  orbit's telescope constant (orbit-dependent; no effective bound
  claimed). NOT claimed (loud): no divergence of the deficit is
  asserted anywhere — on general tails the log2(N+1) display is the
  claim; on divergent orbits the N-free constant-C certificate is
  the claim; nothing more. SCOPE, STATED LOUD. (iii) is windowed and
  hypothesis-free; (iv)/(v)/(vi) consume divergence exactly where
  named (L29(i); (vi)'s divergent-orbit constant additionally
  consumes L683's FLOOR) and nothing else. The exclusion is on
  CONSECUTIVE-anchor stretches: sparse recurrences of bounded hop
  data separated by unbounded excursions are NOT excluded here —
  that is L427(b)'s open territory. Nothing here touches H1's
  surviving face (unbounded bank or unbounded gaps): this claim
  prices exactly the bounded-(g, m) corner and is a demand-law
  FRAGMENT, not the rate law, and not a kill of anything L527 needs
  on its own. Everything is effective — sole exception: (vi)'s
  divergent-orbit telescope constant C, orbit-dependent, no
  effective bound claimed — and no height fence anywhere (the
  contrast with L426/L427's kappa = 57 horizon and q_217 is part of
  the point). [map: T]
status: proved
tier: 1
depends_on: [L379, L29, L683]
created: 2026-07-29T14:55:00Z
updated: 2026-10-07T20:21:36Z
---

# theory/g1_tower/L579_bounded_recycling_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L579_bounded_recycling_exclusion/_proof|_proof]]: Proof of L579: the LTE recurrence-sparsity lemma for hop types,
the depth pinch and strict depth growth through bounded windows,
the pigeonhole collision giving the explicit threshold d*(G, M),
the tail exclusion via L29(i), the bank-churn reading, and the
exact bank telescope with its log-in-count error bound.

[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/_index|evidence/]]: Exact-integer verification of the exclusion's every leg: THEOREM U
on 28,343 hops over a battery including the 2^N − 1/−3/−5
saturation skeletons to N = 200, the LTE facts, the sparsity grid
(139 types, 7 recurrent pairs, all green), in-vivo type
recurrences, the depth-pinch certificates, the stretch scan against
d*(G, M), and the bank telescope, with mutation controls.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the recycling
program this claim opens unconditionally]].

**Dependency roles.** [[theory/spine_potential/L683_garcia_tal_floor/_index|L683's
FLOOR]] is consumed for (vi)'s divergent-orbit telescope constant: on a
divergent positive `T`-orbit the reciprocal sum over odd orbit points
converges, and anchor values are odd orbit points. The resulting constant
is orbit-dependent; no effective bound is claimed.

## Significance

The first unconditional, fence-free theorem on the shared break ledger's
named missing object: [[theory/g1_tower/L428_shared_break_ledger/_index|L428]] asks
what bounds the rate at which a divergent orbit's anchor stream may self-tune
into deeper cosets, and this claim answers on the bounded-(g, m) corner —
self-tuning while recycling a bounded mantissa set at bounded gaps is
impossible past an explicit depth. Its nearest neighbors are open and fenced:
[[theory/g1_tower/L426_sqrt_recycling_cost/_index|L426]] and
[[theory/g1_tower/L427_recycling_funnel/_index|L427]] pose the recycling program
below the kappa = 57 horizon with the L376/L377/L381 machinery, and
[[theory/g1_tower/L381_u2_collar/_index|L381]] COROLLARY R prices fixed RATIOS by
Baker–Davenport floors below q_217 — different object (ratio vs. type),
different mechanism (CF floors vs. lifting-the-exponent), fenced vs. not.
Composed with the cofactor law
([[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/_index|L428's
lead]]): a frozen mantissa costs gap >= log2(m+1) per hop, and any bounded
mantissa set at bounded gaps dies outright past d*. On the located surviving
face of the tower demand — the density-adequate g ≡ 1 regime, where
consecutive mantissas are coprime — this claim forces the bank to churn, in
the currency the rank-1 door's bar is written in.

## How to verify

[_proof.md](_proof.md) assembles (i)–(vi) from [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379's THEOREM U]] and [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i), with
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's FLOOR]] consumed
for (vi)'s divergent-orbit constant alone — no Baker input, no L328, no
measure, no height fence. `evidence/main.py`
checks every leg in exact integers: THEOREM U re-derived on 28,343 hops from
raw orbits over a battery of 1,524 seeds including the 2^N − 1, 2^N − 3,
2^N − 5 saturation skeletons to N = 200; the lifting-the-exponent facts to
t = 2000 and the order law to b = 7; the sparsity bound on every solution
pair of every type in the grid odd mu, mu' <= 33, g <= 6, a <= 64, b <= 40
(139 inhabited types, 7 recurrent, all pairs green) and on every in-vivo
same-type recurrence (4,359 types, exactly one distinct recurrence, bound
satisfied); the depth-pinch certificates on every hop; the certified d*
uppers pinned to the displayed 17/28/261; the stretch scan (longest
bounded-(g, m) stretch found: 3/3/9 hops at (G, M) = (1,9)/(2,9)/(3,27), all
at start depth 1, against pigeonhole lengths 26/51/589 — illustrative: no
battery stretch reaches the pigeonhole length, so the scan cannot fail on
this battery and the exclusion is proved, not tested); and the
bank-telescope identity in exact integers. Mutation controls fire, each
exit-determining (a control that does not fire fails the run): reversed
THEOREM-U carry, LTE without the +1, the sparsity bound one power of 3
stronger, and the cofactor law's carry mutated to 2^g + 1, with the named
firing witness seed 23's first hop, (m, m', g) = (3, 3, 4), gcd 3 not
dividing 2^4 + 1 = 17. The first three controls' checks and the d* pin are a
newer leg than the rest of the program: earlier revisions recorded those
three flags in the results without a check, with the N3 control alone
determining the exit, and reported d* without comparing it to the display.

## Current standing

Proved at tier 1. The whole statement as of 2026-09-18T03:50:30Z survived an
independent fresh-context refutation-charge review (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed** — no clause of the
frozen statement refuted, no load-bearing step unsupported; seventeen
attacks, nine findings, none a counterexample or an unproved load-bearing
step), graded by a separately spawned fresh-context grader (Claude Fable
5.1); the record — report, grade, the reviewer's five runnable attack
scripts, the author run's results file and the read-set ruling — is
retained under
[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency rows read. The grade was
**WITHHELD** at its writing on report part (e) alone — the consumed
premises L379 (THEOREM U, the f-bracket) and L29(i) then read tier 0 in
the live ledger — with nothing false found, the verdict warranted by the
grader's own re-derivation of the (iii) chain and the (i) sparsity, and an
explicit conversion condition: once L379 and L29 read tier at least 1 with
no stale mark and the subject files (the `statement:` field, `_proof.md`,
`evidence/_index.md`, `evidence/main.py`) are unchanged from the text of
2026-09-18T03:50:30Z, part (e) is satisfied and the same report warrants
PASS, the tier-1 acceptance under the law. That condition is met at this
landing and governs (`docs/verification.md`: a grade written conditional on
a premise's tier is governed by its condition).
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]] stands at
tier 1 on its filed record
(`evidence/verify/refutation_review/`, from 2026-09-18T05:42:56Z);
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] stands at
tier 1 on the regrade of its filed record
(`evidence/verify/refutation_review/`), promoted in this landing
once L328 and L376 stood at tier 1 (both from 2026-09-18T05:42:56Z), in the
order L328, L376, L379;
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] read tier 2 at
the landing of 2026-09-18 and reads tier 0 in the ledger, kernel-checked and
author-recorded for want of a graded record of its own, which leaves the
acceptance in force because the grade's condition names only L379 and L29;
none carries a stale mark; and the four subject paths are unchanged from
their text of 2026-09-18T03:50:30Z (on 2026-10-02, `_proof.md` differs from
it only by the separator line added below its heading). The order is L29,
L379, then L579, recorded here and on the record's filing page; this card
cites the grade and asserts no tier of its own. The reviewer's frozen
extraction also carried, inside the subject file `evidence/_index.md`, the
link-row sentence recounting the pre-repair pass (refuted-as-stated on the
literal ~0.42 asymptotics; sparsity, depth pinch, window exclusion,
bounded-tail exclusion and the exact telescope survived) and, in its
statement header and standing rows, this claim's then tier 0; the reviewer
disclosed both, and a second, separately spawned fresh-context grader
(Claude Fable 5.1) ruled the exposure **IMMATERIAL** on the record's filing
page — nothing in the report could only have come from that text, its
strongest attack and Findings 1, 2 and 4 fell on clauses the
sentence called survived and Finding 3 on clause (v), which it did not list,
and the acceptance stands on the record.

The reviewed text is the current text: the `statement:` field,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` are byte-identical
to their text of 2026-09-18T03:50:30Z (on 2026-10-02, `_proof.md` differs
from it only by the separator line added below its heading); this filing
changed only this card's `tier:` line, its `updated:` stamp and its body,
and added the record under `evidence/verify/`. The review's wording repairs
are not made, since each would move the bytes off the reviewed subject;
they are recorded for a later revision, which is a new subject: (vi)'s
scope sentence should say "tails with pairwise-distinct values" where it
says "general tails" (Finding 1; the trivial cycle 1 -> 2 -> 1 violates the
log2(N+1) display from N = 8 on, the least such N as the grade records
against the report's true but not sharp N >= 9, and the display excludes
it by its hypothesis); the proof should state that violation of (iii)'s
display is monotone in D, which makes the least violating D a threshold (Finding 2;
true by the one-line recursion f(D+1) = 3·f(D) + M·L3^{P+1}·(2D +
4·log2(M+1) − 1) + 2MG, re-derived by reviewer and grader); (v)'s "stretch
... with mantissas <= B" should say that every anchor mantissa the stretch
touches is bounded (Finding 3); (vi)'s strict inequality needs N >= 1
(Finding 6); the bank spike S is read in log2 units (Finding 8). Inherited
qualifications: the consumed content of L379 and L29 is elementary and
was re-derived from the map definition in the report and again by the
grader, so the bar was the ledger standing, not mathematical doubt;
L683's FLOOR is consumed exactly as its statement reads, for (vi)'s
divergent-orbit constant only; the exact thresholds are d*(1, 9) = 17,
d*(2, 9) = 27 and d*(3, 27) = 256, so the displayed 8/5 uppers 17/28/261
are correct and the last two are not sharp (Finding 4); the author
evidence covers the ingredients, not the (iii) composition, as its index
says (Finding 5).

History, kept for the record and not the warrant. This row read tier 1
through 2026-09-18T00:26:09Z on passes that left no retained record, was
lowered to tier 0 on 2026-09-18T01:58:31Z for that reason, and read tier 0
through 2026-09-18T05:42:56Z. What else is retained under
[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/_index|evidence/verify/]]
is the keeper harness, with its run sheet, of the batch pass that
adjudicated the pre-repair statement refuted-as-stated; its green output
still prints the refutation witness against that earlier statement's
literal ~0.42 asymptotics, so it is a leg against a superseded text, not a
record of this one. The later pass this card describes left no retained
record: the batch post-repair verification (L600, L601, L599, L428, then
L578, L579, L580), an isolated fresh-context pass reading only bytes at the
pin of 2026-07-30T19:37:09Z, filed this row refutation-failed — the N3
control, results path, and ceiling unit are repaired; the finite and
asymptotic scopes survived the attack. Its report survives only in git
history (the pass's tracked `REPORT.md` as of 2026-07-30T20:39:31Z,
removed with the other runtime records on 2026-09-05); its only grade was
the author's own, which the tier law does not count; and the later
countersign of the booking (its report only in the git history of
2026-07-31) returned countersign-defect on the booking ceremony alone, and
was expressly not a tier move. No record the tier law counts upheld the
tier 1 this row read through 2026-09-18T00:26:09Z; the tier recorded on
this card rests on the record above alone. The statement field changed after that pin
only as of 2026-09-18T03:50:30Z, where the α display was corrected from ≈
0.4195 to ≈ 0.4192; the reviewed text is that revision's.

Earlier standing, kept for the record: author-recorded; the assembly was
independently re-derived and its evidence freshly re-run under a same-chain
adversarial audit. The batch independent verification pass adjudicated the
pre-repair package
refuted-as-stated on evidence and consequence surfaces — an inverted
(decorative) N3 plus-carry mutation control, a committed keeper snapshot
whose embedded output path broke the promised byte-match, and (v)'s
constant-2 inversion (B >= 2·⌈B/2⌉ − 1 exactly, never B >= 2·⌈B/2⌉) — while
clauses (i)–(vi) survived that pass's structurally disjoint attack route.
All three surfaces are repaired on this card: the control fires with a
named witness and is exit-determining, the snapshot reproduces
byte-identically under the documented command, and the (v) display carries
the exact additive unit. Tier stayed 0 until the repaired package survived
a fresh pass — the review of 2026-09-18T03:50:30Z recorded above.

**Novelty flag (live until the primary-source literature pass).** Equations
2^a·mu − 3^b·mu' = c are classical (Pillai; Herschfeld; Stroeker–Tijdeman),
and the LTE sparsity of same-type solutions is elementary arithmetic; the
corpus grep found no row stating either the sparsity display or the orbit
assembly, and the assembly onto the anchor stream via pigeonhole on hop types
appears to be this corpus's. The pending primary-source literature pass
carries the Pillai-equation check alongside the standing flags on
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s card.

## Roadmap

- [x] (i)–(vi) proved and machine-checked fence-free; the fragment is cited
  on L428's repaired card and on the rank-1 door's fragment ledger.
- [x] (vi)'s FLOOR sharpening filed: with L683 (read tier 2 at filing; it
  reads tier 0 in the ledger for want of a graded record) the telescope
  error on divergent orbits is an orbit constant (Σ eps_n <= (Σ u_n)/ln 2 < ∞), so
  deficit certificates are N-free there; the log-in-count display remains
  the general-tail claim.
- [x] The batch pass's evidence/consequence repairs: N3 control polarity
  (fires, exit-determining, witness named), keeper snapshot byte-match
  restored, (v)'s exact B >= 2·⌈B/2⌉ − 1 unit carried.
- [x] Independent fresh-context verification of the repaired package:
  refutation-failed under the post-repair batch verification's isolated
  blind pass at the pin of 2026-07-30T19:37:09Z (the pre-repair
  package's batch pass had returned refuted-as-stated on the surfaces
  above; clauses (i)–(vi) survived its disjoint route); neither its
  report nor a grade the tier law counts is retained here, so it
  confers no tier.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` —
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, seventeen attacks and verdict refutation-failed, the
  five runnable attack scripts, the grade by a grader distinct from author
  and reviewer, WITHHELD on part (e) alone with a conversion condition met
  at this landing (L29 and L379 at tier 1 on filed records, the subject
  files unchanged), in the order L29, L379, L579, and the second grader's
  ruling that the read-set exposure was immaterial. The retained keeper
  harness there adjudicated the pre-repair statement and is a leg, not a
  report.
- [ ] The review's wording repairs for a later revision (Findings 1, 2, 3,
  6 and 8: the (vi) scope sentence's hypothesis, the proof's
  monotone-violation line, (v)'s "all anchor mantissas the stretch
  touches", N >= 1 in (vi), the log2 reading of the bank spike); each edit
  moves the bytes off the reviewed subject, and Standing must then say so.
- [ ] The sparse-recurrence extension toward L427(b): between
  non-consecutive recurrences depth can reset, so the window's
  monotone-depth control is lost; LTE sparsity gives type-recurrence
  separations, but the a-side bound needs a new growth control —
  claim-sized, for a separate claim. The qualitative rung is landed:
  [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](b) (tier
  read live; ineffective) gives return-hop distance → ∞ per fixed
  (M, K); the open extension is the effective moving-threshold version.
- [ ] Pillai-literature novelty check.

**Next:**

1. Extend the exclusion from consecutive stretches toward sparse
   recurrences (the named growth-control obstruction), against
   [[theory/g1_tower/L427_recycling_funnel/_index|L427]](b)'s open territory —
   from L580(b)'s qualitative rung toward the moving-threshold form.

## Research

Approaches and exploratory work concerning L579 are collected in
[[research/g1_tower/bounded_recycling_exclusion_l579/_index|its research collection]].
