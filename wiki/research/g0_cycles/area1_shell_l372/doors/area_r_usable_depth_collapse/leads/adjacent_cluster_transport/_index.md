---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport
desc: |
  Lead (candidate, tier 0): the mixed rung's coalescence is not special
  to 2+1 — a letter-valid defect cluster on CONSECUTIVE heights
  coalesces to one carry monomial before the Wronskian. After
  adversarial verification, re-scoped to the surviving area-3
  three-consecutive-unit width (all 32 coefficient cases nonzero,
  certificates green at j = 7,8, envelopes exact at j = 7..13, uniform
  for j >= 14 via L328); arbitrary width is unproved, not refuted.
  Needs a claim id before filing in theory.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-30T13:12:38Z
updated: 2026-10-08T01:55:27Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/evidence/_index|evidence/]]: Evidence for the adjacent-cluster transport lead -- new_adjacent_cluster.py derives the cluster coalescence identity and runs the per-site exact certificate at j = 7,8; new_cluster_envelope.py closes j = 7..13 by widened T/H envelopes; both print their transcripts and no log is retained.

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/verification_record|verification_record]]: Non-author adversarial disposition for this lead's re-scoped page
(frozen on 2026-07-31) — refuted-as-stated on page
surfaces and one strict dependency failure (a spliced wider-witness
row, residual present-tense arbitrary-width transport prose, the
ungraded mixed_rung delegation), with the expressly width-three
(k = 2) computation surviving whole; repair shapes recorded, NOT
executed here. No tier is asserted.

***

**Standing: RE-SCOPED after independent adversarial verification (tier 0).**
That independent verification returned **refuted-as-stated** on the
arbitrary-width candidate proof: it silently retains the three-move
identities q − B = r + 3 and V ≤ E_r + 2, and exact wider letter-valid
clusters satisfying every stated hypothesis violate both — at j = 8,
r = 315, a four-seam cluster (c' = 143, V = 499, B = 346) with
A − V = 1038 and Cond+ lands in case (10) with
3^{q−B} = 3^{319} > 3^{318} = 3^{r+3}, breaking the delta ≤ 3
step; at j = 8, r = 317, a nine-seam cluster with budget 401 < 5·665/4
and Cond+ has first H term 3^{326} > 3^{q'+Q+10} (3^{10} = 59049 >
15601 = q^+), breaking the width-independent H envelope. The exhibited
wider clusters are not divisibility hits — the general conclusion is
unproved, not refuted. The **three-consecutive-unit instantiation
survived independent reconstruction whole** (all 32 coefficient cells,
all 1,960 fixed-cut interior coalescence identities, both j = 7, 8
certificate populations, all seven finite envelopes). The statement
below is re-scoped to that surviving width; a width-dependent
hypothesis controlling k from c' is the named missing lemma for any
wider claim. Needs a claim id before any shell-level filing in theory.

The non-author audit of the re-scoped page
([[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport/verification_record|verification_record]])
returned refuted-as-stated on three surfaces, with the width-three
k = 2 computation surviving whole. Two are repaired in the text: the
four-seam witness row above, corrected on 2026-10-07, carries the record's
direct full-carry evaluation at the j = 8, r = 315 coordinates, and every
transport claim on this page and in the docstring of
`evidence/new_adjacent_cluster.py` is restricted to k = 2, with only the
coalescence identity kept at
arbitrary width. The third stands: the proof delegates its transport
sections to the
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/mixed_rung|mixed_rung]]
carrier, a tier-0 candidate whose repaired text has had no non-author
audit (the door's bar item 7), so that carrier must be inlined or
independently verified before any tier motion here. The repaired text
of this page has had no further audit.

## The observation

The mixed 2+1 rung's decisive step — adjacent defect terms coalesce into one
carry monomial *before* the Wronskian is applied — is not special to a 2+1 pair.
For a defect cluster supported on **consecutive** heights E_r … E_{r+k}, the
k+1 increments share a common 2-power and a common 3-power, so

    rho(w') - rho(s_j) = eta * c * 2^V * 3^B,
    B = q_j - r - k - 1,   c an explicit integer in the cluster's
                           sign pattern and local letters.

At width three (k = 2) the T/H transport of the mixed rung then applies
**verbatim**; wider k breaks its constants (see the Standing block). The
coefficient 13 is used in exactly two places — the budget c|D_{j-1}| < 3^{q_{j-1}} and the two
nonvanishing witnesses (c odd, 3 nmid c, both automatic after stripping 2s and
3s from c).

## Statement (candidate, re-scoped to width three: k = 2)

Let w' be a letter-valid perturbation of a rotation of s_j whose height defect is
supported on consecutive positions r..r+k with **k = 2** (three consecutive
unit seams — the width whose constants the proof actually carries; wider k
is open, walled by the exact witnesses in the Standing block), with
coalesced coefficient c != 0
stripped to c' odd and prime to 3, and let V, B be as above. If

    |c'| * |D_{j-1}| < 3^{q_{j-1}}     and     A - V >= 1,

then D_j does not divide rho(w') at every convergent level where L372's
Cond+(j) holds. Since L372(S) gives |D_{j-1}| < (4/5) 3^{q_{j-1}}/q_j, the
budget is implied by **|c'| < (5/4) q_j**.

Proof: the mixed rung's sections 2-3 with 13 replaced by |c'|. Only two constants
move, both in the H frame and both absorbed by Cond+: stripping 2s can only
RAISE V, so the T bound (which uses V's lower bound) is unchanged; the H case
(10) uses V's upper bound, and V <= E_r + 2 widens its second term to
3^{r+4+2 log_3 2} < 3^{r+6}, while q - B = r + delta with delta <= 3 gives the
first term <= 3^{r+3} and case (9) <= 3^{q'+4}. Every H term is then
< 3^{q'+Q+10}, and Cond+ leaves margin q - Q - (q'+Q+10) >= 1.2 Q + 2 > 0.

## Instantiation: the area-3 three-consecutive-unit stratum

This is the **adjacent-support part** of the door's remaining three-distinct-unit
component (one of the two items on the door's area-3 remaining list).

- Coefficient table computed exactly over all **32** cases (8 sign patterns x 4
  local letter patterns (e_r, e_{r+1}) in {1,2}^2): every c is **nonzero**;
  max |c| = 74, stripping to |c'| <= 47 (the attained values are 1, 5, 7, 11,
  13, 17, 19, 23, 29, 31, 37, 47). Budget: 47 * (4/5)/306 = 0.123 < 1, so the
  budget holds at every j >= 7.
- The coalescence identity holds **literally** at all 1,960 letter-valid interior
  adjacent unit triples over j = 3..8, checked against direct perturbed-word rho:
  zero mismatches.
- The exact per-site T/H certificate closes every **fixed-cut interior** site
  at j = 7 (558 sites) and j = 8 (1,224 sites): zero failures. (The natural
  cyclic inventories are 566 and 1,230 — the fixed-cut counts are what the
  program enumerates.) All failures sit at j in {3,4,6} — the
  same finite base the mixed rung leaves to exact tables; j = 5 also closes by
  frame.
- Envelope closure verified exactly at **j = 7..13** with the widened constants
  (47|D_{j-1}| < 3^{q'}, T envelope, widened H envelope 2*3^{q'+10} q^+ < |D_j|,
  Cond+): all true. For j >= 14 Cond+ is L372's L328 closure, so the argument is
  uniform.

Evidence: `evidence/new_adjacent_cluster.py` (table + literal identity +
per-site certificate; per-site legs run at j = 3..8 — j >= 9 per-site is
open, envelope-only) and `evidence/new_cluster_envelope.py` (per-level
envelope closure at j = 7..13); both print their transcripts and no log is
retained.

## What this does NOT do

It does not touch the **non-adjacent** three-unit support, where no coalescence
occurs and the object remains a genuine 3-monomial S-unit sum. That is the
sharpened area-3 frontier and is the honest next pose. It asserts no tier, and
it does not touch L526.

## Why it is worth filing

It converts the mixed rung from a one-family result into a **reusable transport
lemma with an explicit coefficient budget**, and it says something the door does
not currently record: at area 3 the difficulty is not the number of defects but
whether their support is connected. At width three (k = 2) the adjacent
cluster dies by the budget alone at every j >= 7; any wider width needs the
missing width-dependent lemma named in the Standing block.
