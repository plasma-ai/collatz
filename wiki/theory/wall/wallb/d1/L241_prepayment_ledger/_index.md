---
name: theory/wall/wallb/d1/L241_prepayment_ledger
desc: |
  L241 (the prepayment ledger, OLA-4): at q = 3 the mixed-scale
  R_A1 collapses to R_M = log2 x + (5/8) v_2(x+1) at every
  present-dominated checkpoint — an identity, not an estimate;
  between checkpoints the exposure is exactly (5/8) Delta v,
  self-budgeted at rate 2/3 (3 Delta v <= 2N). Descent certified
  below the ladder 4/7 < delta*_3 < delta*_41 < 1/log2(3); the
  positive-hop dichotomy sorts funded hops into tail-loud or
  ladder mode. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L241
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x; L3 = log2 3; every
  committed sign decision is an integer power comparison (the
  shared tools package fixes the map definitions). Write
  P(x) = 3 v_2(x+1) and D3(x) = max_{k>=0} (3 v_2(T^k(x)+1) - 2k);
  the max is attained (stopping certificate 3^3 < 2^5, evaluators
  fail loud at their cap, never returning a cap artifact). x is
  PRESENT-DOMINATED (pd) iff D3(x) = P(x), else FUTURE-DOMINATED
  (fd). R_A1(x) = log2 x + (5/24) D3(x) is the door-1 candidate
  (its admission record is L194's terrain). Then:
  (W2i) PER-STEP RECURRENCE: D3(x) = max(P(x), D3(Tx) - 2) for
  every positive integer x.
  (OL0) PD-RECURRENCE: (a) every attainment index k* of D3(x)
  (i.e. D3(x) = 3 v_2(x_{k*}+1) - 2k*) has x_{k*} pd; (b) pd times
  recur beyond every index on every orbit; (c) between consecutive
  pd times the orbit is fd and D3 rises exactly +2 per step.
  (OL1) CHECKPOINT DEPTH BUDGET, unconditional: for pd points x_s
  and x_{s+N} (any N >= 1), 3 (v_2(x_{s+N}+1) - v_2(x_s+1)) <= 2N.
  Equality (a SATURATED span) forces D3(x_j) = D3(x_{j+1}) - 2 at
  every step, in particular the boundary tie P(x_s) = D3(x_{s+1}) - 2.
  Saturation is integrally realized: witness 61 -> 92 -> 46 -> 23
  (consecutive pd pair, N = 3, Delta v = +2, 3 Delta v = 2N exactly,
  boundary tie).
  (OL2) RESPONSE IDENTITY: on any orbit window [x_0, x_N] with O
  odd steps, x_N 2^N prod_{odd j}(3 x_j) = x_0 3^O
  prod_{odd j}(3 x_j + 1) as an integer identity; equivalently
  Delta log2 x = O L3 - N + eta~ with
  eta~ = sum_{odd j} log2(1 + 1/(3 x_j)), and
  0 < eta~ <= O log2((3B+1)/(3B)) on windows whose odd points are
  >= B. At pd endpoints Delta D3 = 3 Delta v (Delta v the
  checkpoint v_2(.+1) change), so
  24 Delta R_A1 = 24 Delta log2 x + 15 Delta v; and R_A1 = R_M :=
  log2 x + (5/8) v_2(x+1) AT EVERY pd TIME — the mixed-scale
  functional COLLAPSES to the single-scale R_M on its own
  checkpoint sequence, an identity, not an estimate. The fd
  exposure between checkpoints is EXACTLY (5/8) Delta v,
  self-budgeted by OL1 at rate 2/3 per T-step (absorbed exposure
  <= (5/12) x elapsed steps), with no external budget lemma
  consumed.
  (OL3) DESCENT CRITERION + FORCED LEDGER, off-base: for a
  pd-endpoint window whose odd points are all >= 3 (O odd of N
  total, Delta v the checkpoint depth change):
  (i) CERTIFIED DESCENT: 10^{24O} 2^{15 Delta v} < 3^{24O} 2^{24N}
  implies Delta R_A1 < 0; (ii) FORCED LEDGER INEQUALITY:
  Delta R_A1 >= 0 implies 10^{24O} 2^{15 Delta v} >= 3^{24O} 2^{24N}
  (real form: 8 O log2(10/3) + 5 Delta v >= 8N); (iii) with OL1,
  Delta R_A1 >= 0 implies 24 O log2(10/3) >= 14N; (iv) Delta v <= 0
  leg: Delta R_A1 >= 0 and Delta v <= 0 imply odd density
  O/N >= delta*_3 := 1/log2(10/3); on windows with odd points
  >= 41, the same with delta*_41 := 1/log2(124/41).
  CONSTANT LADDER, integer-certified:
  4/7 < delta*_3 < delta*_41 < 1/L3, the first by
  10^4 < 3^4 2^7 = 10368 (the same quarter-bit wedge certificate
  as L142's printed clause (ii)), the middle by 372 < 410, the
  last by 123 < 124. Read against L142's clauses (i)-(iii): L142
  forces odd density > 4/7 on every value-non-descending off-base
  span, while OL3(iv) certifies R_A1-descent on Delta v <= 0
  pd-windows up to density delta*_B > 4/7 — the ledger term buys
  descent through the whole band [4/7, delta*_B) where raw value
  may climb.
  (OL4) TAIL-LOUD ESCALATION: if the climb from
  x_0 = 2^t (2w+1) - 1 is tail-loud (S3 >= 3t), then every
  S3-witness (k*, v*) has k* >= t + 1 and 3 v* >= 5t + 2, i.e.
  v* >= t + (2/3) k*: the dominant future entry's depth escalates
  at ratio >= 5/3 + 2/(3t) per tail-loud stage.
  (OL7) POSITIVE-HOP DICHOTOMY: call a step j tail-loud when x_j
  is odd and D3(x_{j+1}) - 2 >= P(x_j). Every consecutive-pd hop
  with positive LEDGER RESPONSE (Delta R_A1 > 0 — response, not
  value increase) whose points are all >= 41 satisfies exactly one
  of: (H1) it contains a tail-loud odd step; (H2) LADDER MODE: it
  has O <= 1 odd steps and Delta v >= +1 (a strictly-pd start
  funding a strictly deeper arrival; realized, first witness
  121 -> 182 -> 91, which is value-DECREASING). Some floor is
  NECESSARY: the hop 3 -> 5 is positive with no tail-loud step and
  Delta v = -1 (the proof's certificate closes from odd points
  >= 13).
  WHAT IS NOT CLAIMED: (1) no unconditional delta-validity —
  pd-windows with odd density >= delta*_B and rising checkpoint
  depth are the unresolved face; (2) the checkpoint-depth tower
  (persistent ledger funding) is NOT killed: the C-step budget
  line holds with definite slack on the engineered tail-loud
  prefix, and the tower lives in the named gap L65(iii)
  (arrival-depth tracking at the expanding germ) — this claim
  names the exact constants any closure must read (delta*_B, the
  5/3-escalation, the 2/3 checkpoint budget) and does not close
  the gap; (3) everything at q = 3. Every quantitative leg above
  is machine-checked in exact integer arithmetic by this claim's
  evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T21:09:12Z
---

# theory/wall/wallb/d1/L241_prepayment_ledger

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L241_prepayment_ledger/_proof|_proof]]: Proof of L241 (the prepayment ledger): the recurrence by case
split on the defining max; OL0 by attainment algebra; OL1 by
iterating the recurrence between pd endpoints; OL2 by taking
the product of the per-step relations; OL3 by bracketing the
response with the off-base eta bound; OL4 by two-line
escalation algebra; OL7 by excluding interior odd steps and
paying every no-tail-loud shape except the ladder.

[[theory/wall/wallb/d1/L241_prepayment_ledger/evidence/_index|evidence/]]: Machine evidence for L241: the certificate ladder, the W2(i)
recurrence sweep, OL0-OL4 and OL7 on fresh orbit scans with the
saturation and ladder witnesses, exact-power response verdicts
in every path. Quick ~2 s, full ~7 s, exit 0 = green.

***

**Significance.** The amortization theory of the door-1 candidate.
R_A1 reads unboundedly many 2-adic scales through D3 — that is what
carried it past the increment-vector-constancy kills — but a
mixed-scale functional is hard to price. This claim removes the
difficulty at the candidate's own checkpoints: at every
present-dominated time the future max collapses to the present term,
so R_A1 equals the single-scale R_M = log2 x + (5/8) v_2(x+1) there
exactly, and everything the intermediate fd stretches contribute is
the single number (5/8) Delta v. The collapse turns the open
approach-positivity face of the candidate's admission record (L194's
terrain) into ledger arithmetic: OL1 self-budgets the depth changes at
rate 2/3 per step with no external budget lemma, OL3 converts
non-descent into an exact density-plus-depth inequality with certified
descent below the ladder 4/7 < delta*_3 < delta*_41 < 1/L3, and OL4
with OL7 names the only two funding channels a persistently
non-descending orbit can draw on. The cascade-or-descend theorem
[[theory/wall/wallb/d1/L242_cascade_or_descend/_index|L242]] is this ledger
read as a forced dichotomy on integral orbits.

**Conventions.** T is the 2-branch map (the shared tools package fixes
the definitions); step counts are T-steps throughout and are never
comparable across maps. Checkpoints are pd times; Delta v across a
window always means the change in v_2(x+1) between its pd endpoints.
"Positive hop" in OL7 means positive ledger response Delta R_A1 > 0,
never value increase — the first ladder witness 121 -> 182 -> 91
decreases in value while responding positively, so conflating the two
readings inverts the dichotomy's content. D3 evaluation is by the
backward recurrence or by forward scan under the certified stopping
rule (3^3 < 2^5 makes the tail terms decay); an evaluator that reaches
its cap fails loud rather than returning a capped value. S3 in OL4 is
L194's post-climb tail sup along the climb from x_0 = 2^t (2w+1) - 1,
S3 = max_{k>=t} (3 v_2(x_k+1) - 2k), and an S3-witness (k*, v*) is an
index k* attaining it with v* = v_2(x_{k*}+1).

**Scope.** q = 3, integral T-orbits, committed domain of the door-1
program. The off-base hypothesis (odd points >= 3) in OL3 and the
>= 41 floor in OL7 are load-bearing and part of the statement: the
base block is the trivial cycle's own arithmetic, and the hop 3 -> 5
breaks both OL7 horns below the floor. R_A1's definition and its
admission through the door program's bar are L194's terrain (a sibling
door-1 claim), consumed here as a definition only; the constant-ladder
reading consumes exactly the printed clauses (i)-(iii) of L142. The
frozen statement's machine leg is restated here by content — the
ledger identity and every certificate above are re-established by this
claim folder's own evidence — with the anchor re-homed from its
original evidence home, content unchanged.

**Area frame.** [[theory/wall/_index|The wall chapter's demand that a surviving
candidate name what it still owes, discharged as ledger arithmetic: the
admitted mixed-scale candidate is priced exactly at its own checkpoints,
descent is certified below the constant ladder, and the two funding
channels a persistently non-descending orbit can draw are named — with
the tower and the density band left as the doors any closure must
consume]].

**Standing.** Proved (see [_proof.md](_proof.md)); every displayed
constant and inequality is exercised by the evidence in exact integer
arithmetic (the certificates 3^3 < 2^5, 10^4 < 3^4 2^7, 372 < 410,
123 < 124, 124^24 < 41^24 2^39; the recurrence, OL0-OL4 and OL7 on
fresh scans; the saturation and ladder witnesses; the 3 -> 5 necessity
hop). The dichotomy OL7 was not part of the first written form of this
theory: the original bridge from funded windows to tail-loud climbs
rested on a false intermediate ("every funding window's odd steps are
tail-loud"), refuted by machine check with the ladder witness
121 -> 182 -> 91 before circulation; the two-channel dichotomy that
replaced it is the mathematically correct sorting and is instructive —
ladder-mode hops fund depth through a strictly-pd start, not through
tail-loud approach, so any tower-closure argument must handle both
channels (the repair record lives with
[[theory/wall/wallb/d1/L242_cascade_or_descend/_index|L242]], whose horn (3)
consumed the bridge). The unresolved faces are doors: the
checkpoint-depth tower (the L65(iii) named gap) and the density band
above delta*_B. On 2026-10-07 the statement's OL7 floor clause was
corrected from "the >= 41 hypothesis is NECESSARY" to "some floor is
NECESSARY", with the certificate closing from odd points >= 13: the
3 -> 5 hop shows only that some floor is needed, and the payment
inequality (3B + 1)^24 < B^24 2^39 holds from B = 12 (see _proof.md,
"Why the floors are where they are"). On 2026-10-07 the statement's
locator for the tower's named gap was corrected from e2_8(iii), a label
no page of this tree defines, to L65(iii), the entry-tracking gap of
[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]]
(clause (iii): unboundedly deep arrivals v_2(n - x_w) at an expanding
germ, here x_w = -1). On 2026-10-07 the proof's attainment bound was
corrected from v_2(x_k+1) <= k L3 + log2(x+1) to
v_2(x_k+1) <= k (L3 - 1) + log2(x+1), the form that
2^k (x_k + 1) <= 3^k (x + 1) gives and the decay bound
3 log2(x+1) - k(5 - 3 L3) needs.

**Downstream consumption exposure (from a batch fresh-context verification).**
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/pd_predecessor_closure/_index|pd_predecessor_closure]]
lead on L528's ladder declares W2i -- this row's per-step recurrence
`D3(x) = max(P(x), D3(Tx) - 2)` -- consumed in its closure chain. This
row stands at tier 0 (author-recorded), so that declared consumption
fails the evidence contract's dependency gate at the consumer; the
audit filed the redundancy reading beside the failure: W2i re-derives
in one line by splitting D3's defining maximum at `k = 0`, so a
self-contained consumer can delete the citation. Nothing moves at this
row; its own verification debt is unchanged.

## Roadmap

- [x] Proved as stated: the checkpoint collapse identity, OL0-OL4
  and OL7, the certified constant ladder
  4/7 < delta*_3 < delta*_41 < 1/L3, and every witness (saturation,
  ladder mode, the 3 -> 5 necessity hop) machine-checked in exact
  integer arithmetic (quick ~2 s, full ~7 s, exit 0).
- [x] Tier 0, author-recorded; the false intermediate of the first
  written form is disclosed with its machine refutation, and the
  two-channel dichotomy OL7 that replaced it is what stands (repair
  record with L242).
- [ ] The checkpoint-depth tower is not killed —
  [[research/wall/wallb/d1/prepayment_ledger_l241/doors/checkpoint_depth_tower/_index|checkpoint_depth_tower]]
  — the L65(iii) named gap, with this row's constants as the reading any
  closure must beat.
- [ ] No delta-validity in the band at and above delta*_B —
  [[research/wall/wallb/d1/prepayment_ledger_l241/doors/unresolved_density_band/_index|unresolved_density_band]].

**Next:**
1. Attack the tower through L65(iii): read the germ(-1)
   arrival-depth sequence itself, beating delta*_B, the 5/3
   escalation, and the 2/3 checkpoint budget; handle BOTH OL7
   channels (tail-loud and ladder mode) — the repair record shows a
   one-channel bridge fails.
2. Sharpen delta*_B upward (larger floors B, the same one-comparison
   certificate machinery) — narrows the band but cannot close it;
   worth doing only in service of move 1.
3. Read the band against the corridor-band terrain of the BS-4
   corridor bar — the same face on the candidate's window calculus,
   priced by sibling door-1 rows.

## Research

Approaches and exploratory work concerning L241 are collected in
[[research/wall/wallb/d1/prepayment_ledger_l241/_index|its research collection]].
