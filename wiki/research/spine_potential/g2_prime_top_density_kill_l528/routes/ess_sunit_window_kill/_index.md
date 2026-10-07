---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill
desc: |
  Open route (conditional mechanism): a separately bounded-coefficient
  five-monomial S-unit equation has only finitely many events over the
  whole consecutive-rung ladder.  The complete degeneracy tree closes
  at author grade and an extended exact probe supports it.  A
  conductor-growth candidate supplies the repaired coefficient bound.
  Scope bar: the mechanism reaches initial-anchor windows only — at
  translated anchors its conclusion is false — and the orbit
  inventory remains open.
tags: []
sources: []
status: open
created: 2026-07-30T20:10:00Z
updated: 2026-10-07T20:55:52Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/conductor_monotonicity_lemma|conductor_monotonicity_lemma]]: Candidate lemma (tier 0, route-resident, computer-assisted): the
conductors D_j = |2^A_j - 3^K_j| strictly increase along the
chronological Stern-Brocot spine of log2(3); consequently the route's
window hypotheses imply the repaired uniform coefficient bound
|s| < B(1+2^c), replacing the refuted B+2^c.  Finite half: 649 rungs
by exact rational-interval certificates; infinite tail: L328 plus an
exact base inequality and ratio induction.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/degenerate_tree_lemma|degenerate_tree_lemma]]: Candidate lemma (tier 0, route-resident): for the route's 5-monomial
equation (E) under uniform bounds y <= B, |s| <= S, every s = 0 or
ESS-degenerate solution lies in the explicit prefix K <= g(B,S); all
ten vanishing pairs close via pair + complementary triple jointly;
beyond the prefix the normalized equation is a nondegenerate 4-variable
unit equation in one fixed rank-six subgroup, so L611's A(4,6) applies,
giving at most 8BS·A(4,6) nondegenerate events.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/evidence/_index|evidence/]]: The route's multi-probe evidence: the preserved baseline b=0 leg, the
signed indexed extension, the exact ten-branch degeneracy leg, the
conductor-growth certificate with its independent crosscheck, the
scale-relative powered kill test, and the anchor-barrier probe — each
runnable separately and through one aggregator.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/kill_battery_and_effectivity|kill_battery_and_effectivity]]: Route audit detail (tier 0): the three-clause kill battery for item 3
(convergent-realizer, creature/covariance, twin — two verdicts
conditional on the inventory, stated as such) and the item-5
effectivity audit (walled: no cited row maps H2's pd events to
initial-anchor (E)-events; the FLOOR path consumes divergence at two
proof sites; the reopening brick is the orbit-level inventory
theorem).

***

**Status: open lead (tier 0).**  The bounded-coefficient degeneracy
lemma and conductor-growth repair are candidate proofs awaiting
independent audit.  The composed repulsion theorem is conditional on
the L568 inventory/anchor/lift bridge; it is not a proof of an
orbit-selected windowed minimum bound, and it is a statement about
initial-anchor windows only (see the anchor barrier below).

## The reformulation (exact identity, elementary)

Fix consecutive ladder rungs D′ = |2^{A′} − 3^{K′}|,
D = |2^A − 3^K|, ε′ = sgn(2^{A′} − 3^{K′}), ε = sgn(2^A − 3^K). For
sign σ ∈ {±1}, index b ≥ 0, offset t ≥ 0, put

    y = [σ 3^b 2^t (D′)^{−1}]_D ∈ (0, D),    s = (y D′ − σ 3^b 2^t)/D ∈ Z.

Substituting the S-unit forms of D′, D and clearing:

    (ε′y)·2^{A′} − (ε′y)·3^{K′} − σ·3^b 2^t − (εs)·2^A + (εs)·3^K = 0.   (E)

Five monomials have bases in ⟨2,3⟩. After normalization the
unknown four-tuple lies in a fixed subgroup of (Q^*)^4 of rank six.
Write S for a separately established bound on |s|. For 1 ≤ y ≤ B and
0 < |s| ≤ S there are at most 8BS normalized coefficient vectors
(and hence the coarse 32BS bound is safe). The window
3^b 2^t ≤ 2^c·B·D does NOT by itself imply |s| ≤ B + 2^c — that
tempting bound is false: B=2, c=2, (A′,K′)=(5,3), (A,K)=(8,5), σ=1,
b=1, t=5, y=1 gives D′=5, D=13, 96≤104, and s=−7 although
B+2^c=6. The companion
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/conductor_monotonicity_lemma|conductor-growth candidate]]
proves D′<D on every chronological route rung by L328, 649 exact
rational-interval branch certificates through K≥2^200, and an analytic
tail. On that candidate the repaired bound is S=B(1+2^c); the narrower
window 3^b2^t≤2^cD would recover S=B+2^c but consumes the same D′≤D —
the honest triangle bound is |s| ≤ yD′/D + 2^cB, so no window shape
escapes the conductor-growth dependency. Beyond a fixed coefficient
window no finiteness follows, which is exactly right:
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561]](d) (tier 0;
as of 2026-09-18 it read tier 1) has the full-period minimum constant at
the 3^n kernel family. The repaired coefficient cut aligns this normal
form with the door's window at author grade, pending independent audit.

## The candidate theorem (audit owed)

By [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] (tier 1
import row; ESS Ann. Math. 155 (2002) Thm 1.1), division by the fifth
term gives a 4-variable unit equation in a fixed subgroup of
(Q^*)^4 of rank six. Hence each fixed coefficient vector admits at
most A(4,6) = exp(24^{12}·7) nondegenerate solutions. The tuple
(2^{A′}3^{−K}, 3^{K′−K}, 2^t3^{b−K}, 2^A3^{−K}) recovers
(A′,K′,t,b,A,K) by valuations. With any proved uniform coefficient
bound S, there are at most 8BS normalized coefficient vectors, so the
nondegenerate event count is at most 8BS·exp(24^{12}·7) (and the
coarser 32BS multiple remains valid). Every degenerate solution has a
vanishing pair among the five terms; all ten pairs close only after the
pair and its complementary triple are used jointly (the pair M1+M3 is
realizable at every rung and closes only through its triple — see the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/degenerate_tree_lemma|degenerate-tree lemma]]).
The resulting explicit prefix is K≤max{7,2G(max{B,S})}, where
G(C)=max{q≥1: 3^{10q}<(1440C)^{10}q^{143}}, consuming L328 (tier 1).
Together with the conductor-monotonicity candidate and
S=B(1+2^c), this gives the arithmetic finite-event consequence at
author grade, hence the abstract full initial-anchor joint-window
minimum tends to infinity along the spine. Transfer to L528 remains
conditional on the L568 inventory/anchor/lift hypotheses, and the
anchor barrier below bars any repair through translated windows.

## The anchor barrier (scope bar; the route's own reach stated exactly)

The finiteness conclusion above is a statement about **initial-anchor**
windows (offsets 3^b 2^t ≤ 2^c·B·D) and about nothing else.  Two exact
facts, one structural and one exhibited, fix this bar:

- **The mechanism cannot consume translated windows at all.**  At a
  translated window t ∈ [t_0, t_0 + O(log D)] with t_0 unbounded — the
  shape the L568 door warns a real inventory may deliver — the
  coefficient satisfies |s| ≈ 3^b 2^{t_0}/D → ∞, so the admissible
  coefficient set is infinite and the per-vector ESS count yields no
  finite total.  No bookkeeping rearrangement repairs this; the
  coefficient set is genuinely infinite.
- **The conclusion itself fails there.**  Since 2^t mod D is periodic,
  an event with representative y is reachable by some translated window
  iff σyD′ ∈ ⟨2,3⟩ mod D.  The unbounded-anchor minimum representative
  is 1, 1, 1, 1, 13, ≤13 at K = 3, 5, 7, 12, 17, 29 (exact subgroup
  enumeration through K = 17; at K = 29 a baby-step giant-step discrete
  log exhibits 13·D′ ≡ 2^{1741951129} mod D, self-verified by direct
  exponentiation) while bits(D) grows from 3 to 41 — the minimum does
  not grow with the conductor.  The structural reason is exact out to
  76-bit conductors: ⟨2⟩ has index at most 112 in (Z/D)^* at every
  spine rung with K ≤ 53 while φ(D) reaches 3.67·10^{22}, so the
  translated-window-reachable subgroup covers at least 1/112 of all
  units at every tested scale.  Evidence: the anchor-barrier probe.

Consequently audit item 5's inventory must deliver windows anchored
within O(log D) of t = 0; an inventory landing at unbounded anchors
cannot be repaired into this route, and a door-side reading that pins
the window family at a translated anchor would kill the route outright.
This bar is the route's own scope statement; the door's window clauses
are decided on the door page.

## Machine evidence

The extended exact probe exhausts b=0 and 1≤b≤32 through K≤200000
(69,974,960 signed points) and the full joint (b,t) window by complete
rung through K=4961 at a declared 120,000,000-point boundary
(118,842,706 points; 188,817,666 over all three sweeps, with overlap
retained in that total). It retains all 8,113 raw representatives below
2^64 as 315 least-chain heads with every member and each sign separate.
The only repeated values occur at K≤12; there are zero recurrence
alerts at conductor bit length at least 128. Two scope facts bind that
census: every conductor through K=41 has at most 59 bits, so 314 of the
315 heads sit below the 2^64 threshold by construction (only the single
K=53 head, where equidistribution expects 2.5 events, is informative),
and the ≥128-bit recurrence test therefore ran on an empty set — the
census is finite bookkeeping with essentially no detection power past
rung 8, never an asymptotic theorem. The probe also skips the one rung
pair with D′=1 (declared in the leg), so the degeneracy lemma's s=0
branch is untested by it — that branch is exercised on witnesses by the
degeneracy leg's grid. The scale-relative powered kill test supplies
the power the census lacks: over all 88 (rung × sign) cells of the b=0
sweep to K≤200000 — including the D′=1 pair — every windowed minimum
sits within 16.5 bits (the Bonferroni alarm level) of the
equidistribution prediction, worst excess 5.89 bits; an anomaly of the
shape the route's kill condition names would have tripped it.
The separate degeneracy leg generates all ten pairs, checks every
consecutive spine pair through K≤200000 with the conductor bound in
exact tenth powers, checks rank six and A(4,6), and exhausts two exact
grids at the repaired S=B(1+2^c); only the two branches that admit
events in the prefix (M1+M4, M2+M5) are exercised on witnesses — the
other eight closures are proof-only in the lemma. The known
nondegenerate identity 2^5 − 3^3 + 2^3 − 2^8 + 3^5 = 0 reappears
exactly. The conductor-growth leg certifies 14 early transitions (all
K≤359) by direct integers, 634 further transitions by an L328
bit-length criterion to the first 201-bit denominator — thirty of them
redundantly cross-checked against exact integers on the overlap — and
all later transitions analytically; a disjoint exact logarithm
enclosure reproduces the 648-transition digest. Each leg's mutation
audit separates fixture tamper detection from code content teeth (the
teeth that bite the constants' derivations from the L328 citation
pin); no leg counts a tamper detection as a content tooth.

## Walls and lens

Completion pair R×Z_2 with the Z_3 side entering at the coset
conductor dock; transfer identity carried by
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] (the
reduction whose missing bound this is). Sign-site: the carry floor —
the +1's accumulated ledger sets which offsets are "low"; the
equation (E) itself is sign-blind and Div-vacuous on the twin (CT
cell empty). The sign price is structural: c-cancellation holds
(dividing by the fifth term leaves coefficient ratios y/s, and a
common affine scale cancels), so (E) can never supply the sign by
itself — every sign-consumption in a completed proof must come from
the item-5 inventory. Adaptivity (L260/L261): survives via totality —
the count is over ALL events at once, no word profile is chosen. Ghost
(L34): the intended break is the exact integer-inventory step, but
that bridge remains an explicit hypothesis. Conclusion type:
all-but-finite, never a.e. Effectivity:
the nondegenerate count is absolute but ineffective in location
(ESS lineage). Ineffectivity would be harmless after a theorem maps
cofinally many H2 pd events into a uniform-B initial-anchor family, but
L683 + L325(e) do not supply that inventory; audit item 5 is walled on
this bridge.

## Audit chain (the posed sub-problem; a child attacks these in order)

1. Probe extension FILED AT TIER 0: b = 0 and 1 ≤ b ≤ 32 are
   exhausted through K ≤ 200000; the full joint window is exhausted
   by complete rung to a declared 120,000,000 signed-point boundary,
   with least-chain-head dedup, retained members, and per-sign splits.
   The census's scope facts (threshold tautology past rung 8; the
   declared D′=1 skip) are stated in Machine evidence; the powered
   kill test carries the detection power. This is finite evidence,
   not an asymptotic theorem.
2. Degenerate-tree candidate FILED AT TIER 0: the claim-grade statement
   closes all ten pairs plus s=0, with the rank-six normalization,
   injection, explicit L328 prefix, and exact grid census; the
   companion conductor-growth candidate repairs the window with
   S=B(1+2^c), giving the abstract all-but-finite initial-anchor
   joint-window theorem. Mutation audits separate tamper detection
   from content teeth. Independent adversarial audit is owed.
3. Kill battery POSED AT TIER 0: the abstract family carries no finite
   word condition, so convergent realizers are compatible with its
   all-but-finite conclusion; its inputs are exact D,D′,y,s value data,
   not word statistics; normalization is affine-scale/sign blind, and
   the twin divergence cell is vacuous. The positive-ray inventory is
   the still-open sign/creature discriminator. L260/L261 are priced by
   totality, L321 by the intended all-orbit conclusion, and the L34
   ghost answer is conditional at the inventory site.
4. THE DECISIVE STATEMENT-SHAPE AUDIT: whether the door's pinned
   window family is consumed in full-conductor form (mechanism
   fires) or irreducibly per-prime (mechanism silent; the factoring
   wall). This is a read of L568's window clauses owned by the G2′
   program — the door page is not this route's to edit. The ruling of
   record lives on
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|the door page]]
   (read: full-conductor consumption fires; "per-prime" names only the
   ⟨2⟩-side-vs-⟨3⟩-side convention), so the per-prime kill condition
   does not fire. The ruling settles the modulus, not the object: the
   door records that a full-conductor, O(log D)-offset elementwise lower
   bound — what this route's bounded-coefficient cutoff delivers — is
   not yet a bound on its pinned-window minimum and reaches only the
   guarded fragment. The anchor question above is the door read that
   remains decisive for this route.
5. Effectivity audit WALLED: L683 + L325(e) prove finite fixed-width
   tame sets on a fixed divergent positive orbit, but no cited row maps
   H2's cofinal bounded-depth pd events injectively into initial-anchor
   (E)-events with uniform B,c.  The cited FLOOR path also invokes
   divergence at L683 and again in L325(e)'s distinct-value step; the
   “once” reading applies only to the conditional direct ESS
   pigeonhole after an inventory is granted. Reopening requires that
   orbit-level inventory with sign, index, lift, anchor, and 2/3-side
   carry — and, by the anchor barrier above, it must land at the
   initial anchor.

**The anchor read (ruling of record).** L568's
reduction pins no anchor: its conditional clause is anchor-generic —
the supposed inventory theorem itself "carries the integer lift and
window anchor across every rung" — and the only pinned window data on
the claim (the 18-cell anchored table: b = 0, doubling, [0, 200000))
sits at the initial anchor. No door-side reading pins the family at a
translated anchor, so the translated-anchor kill condition does not
fire and the route stays conditional-open. The barrier binds forward
as a sharpened obligation instead: any inventory theorem serving the
reopening above must deliver its windows anchored within O(log D) of
t = 0 — a translated-anchor inventory is unusable here regardless of
its other strengths.

## Kill conditions

An infinite degenerate family (a subtorus translate meeting the
ladder events infinitely often), or a door-side ruling that only
per-prime windows serve the reduction's inventory. A door-side reading
that pins the window family at a translated (unbounded) anchor kills
the route the same way, per the anchor barrier.

## Map (held links labeled with live tiers; gaps named with owners)

1. [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] (tier 2) — the
   decomposition frame: the kill reduces to the face split.
2. [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]
   (tier 0) + [[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]]
   (tier 1) — the reduction naming the windowed minimum, and the
   count import that prices it. The reformulation lemma (E) with its
   degenerate tree is drafted mint-ready on the
   [[research/spine_potential/g2_prime_top_density_kill_l528/routes/ess_sunit_window_kill/degenerate_tree_lemma|degenerate-tree lemma]]
   page (tier 0; a standalone claim requires a coordinated ID allocation).
3. Gap (owner: this program): the composed theorem — ESS count ⇒
   windowed minima → ∞ in the door's exact statement shape
   (full-conductor form; audit item 4 decides the shape, and the
   anchor barrier bars translated-anchor shapes).
4. [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0) +
   [[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e)
   (tier 1) — the consumption path from the door object to the
   face kill, already wired on the reduction's pages; the H2-to-window
   inventory itself is item 5's wall.
