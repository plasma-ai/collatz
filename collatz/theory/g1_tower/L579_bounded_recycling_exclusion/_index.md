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
tier: 0
depends_on: [L379, L29, L683]
created: 2026-07-29T14:55:00Z
updated: 2026-09-05T00:54:50Z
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

[_proof.md](_proof.md) assembles (i)–(vi) from [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379's THEOREM U]] and [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i) alone —
no Baker input, no L328, no measure, no height fence. `evidence/main.py`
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

Proved, author-recorded (tier 0): no report, grade or verification record
of an independent review of the repaired statement is retained in this
repository, so no tier above 0 is warranted. What is retained under
[[theory/g1_tower/L579_bounded_recycling_exclusion/evidence/verify/_index|evidence/verify/]]
is the keeper harness, with its run sheet, of the batch pass that
adjudicated the pre-repair statement refuted-as-stated; its green output
still prints the refutation witness against that earlier statement's
literal ~0.42 asymptotics, so it is a leg against a superseded text, not a
record of this one. This card describes the later pass, none of it with a
retained record: the batch post-repair verification (L600, L601, L599,
L428, then L578, L579, L580), an isolated fresh-context pass reading only
bytes at pin `751891a6a4575e086cbe9e7ea2bed24015b5cf2f`, filed this row
refutation-failed — the N3 control, results path, and ceiling unit are
repaired; the finite and asymptotic scopes survived the attack. Its report
survives only in git history (the pass's tracked `REPORT.md` at 33874eeba,
removed with the other runtime records at c38df5acb); its only grade was
the author's own, which the tier law does not count; and the later
countersign of the booking (its report only in git history at 33c41b925)
returned countersign-defect on the booking ceremony alone, and was
expressly not a tier move. No record the tier law counts upholds the
tier 1 this row read through a9fa24a6a. The statement field is unchanged
since that pin. The consumed premises L379 (THEOREM U) and L29 read tier
0 in the live ledger and L683 reads tier 2; the pass's dependency check
read all three at tier 1, so even that check would not pass today.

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
the exact additive unit. Tier stays 0 until the repaired package survives a
fresh pass.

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
- [x] (vi)'s FLOOR sharpening filed: with L683 (read live, tier 2) the
  telescope error on divergent orbits is an orbit constant
  (Σ eps_n <= (Σ u_n)/ln 2 < ∞), so deficit certificates are N-free there;
  the log-in-count display remains the general-tail claim.
- [x] The batch pass's evidence/consequence repairs: N3 control polarity
  (fires, exit-determining, witness named), keeper snapshot byte-match
  restored, (v)'s exact B >= 2·⌈B/2⌉ − 1 unit carried.
- [x] Independent fresh-context verification of the repaired package:
  refutation-failed under the post-repair batch verification's isolated
  blind pass at pin `751891a6` (the pre-repair package's batch pass had
  returned refuted-as-stated on the surfaces above; clauses (i)–(vi)
  survived its disjoint route); neither its report nor a grade the tier
  law counts is retained here, so it confers no tier.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review of the repaired statement
  naming its subject revision, paths and verdict, graded by a separate
  grader, with the premises L379 and L29 reading tier at least 1 at filing
  (both read tier 0 in the live ledger; L683 reads tier 2). The retained
  keeper harness there adjudicated the pre-repair statement and is a leg,
  not a report.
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
