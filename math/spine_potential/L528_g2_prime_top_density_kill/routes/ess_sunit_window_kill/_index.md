---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill
desc: |
  Open route (lead; candidate proof, audit owed): the windowed coset
  minimum at consecutive S-unit ladder rungs is exactly a
  bounded-coefficient 5-monomial S-unit equation, and the ESS
  uniform-count import (L611) bounds all small-representative events
  over the entire ladder at once — minima forced to infinity in
  full-conductor form. A 43-rung exact leg reproduces the tracking.
  The statement-shape audit is ruled at the door (full-conductor
  consumption fires; reach capped at the guarded fragment); the
  open docket is audit items 1-3 and 5.
tags: []
sources: []
status: open
created: 2026-07-30T20:10:00Z
updated: 2026-07-31T02:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/_index|evidence/]]: The route's exact probe: walks the Stern-Brocot spine of log2(3)
to K <= 200,000 and prints, at each consecutive rung pair, the
windowed coset minimum's bit size against the conductor's over
the bit-length + 16 offset window. Exit 0; 43 rungs; minima track
bits(D) - O(log window) past rung 4.

***

**Status: open lead (tier 0, candidate proof with audit owed). This
is the strongest survey return on the center-gate question to date:
a published-theorem mechanism for the repulsion direction, in
full-conductor form, with the audit chain posed below.**

## The reformulation (exact identity, elementary)

Fix consecutive ladder rungs D′ = |2^{A′} − 3^{K′}|,
D = |2^A − 3^K|, ε′ = sgn(2^{A′} − 3^{K′}), ε = sgn(2^A − 3^K). For
sign σ ∈ {±1}, index b ≥ 0, offset t ≥ 0, put

    y = [σ 3^b 2^t (D′)^{−1}]_D ∈ (0, D),    s = (y D′ − σ 3^b 2^t)/D ∈ Z.

Substituting the S-unit forms of D′, D and clearing:

    (ε′y)·2^{A′} − (ε′y)·3^{K′} − σ·3^b 2^t − (εs)·2^A + (εs)·3^K = 0.   (E)

Five monomials in the rank-2 group Γ = ⟨2,3⟩ ≤ Q^*, integer
coefficients (±y, ∓y, −σ, ∓s, ±s). **The window IS the coefficient
bound**: for y ≤ B and 3^b 2^t ≤ 2^c·B·D — the joint (b,t) window of
width Θ(log D), exactly the door's O(log D) offsets — |s| ≤ B + 2^c.
Beyond the window |s| grows by a factor 2 per offset and no
finiteness holds, which is exactly right:
[[g2_divergence/L561_coset_segment_dichotomy/_index|L561]](d) (tier 1) has
the full-period minimum constant at the 3^n kernel family. The
bounded-coefficient regime and the door's window are the same cut —
the design-level reason to trust this normal form.

## The candidate theorem (audit owed)

By [[g1_tower/L611_ess_uniform_count_import_row/_index|L611]] (tier 0
import row; ESS Ann. Math. 155 (2002) Thm 1.1): normalizing (E) by
its fifth term gives a 4-term unit equation whose solution tuples
range over a group of rank ≤ 6 (the rank-2 display previously here
undercounted the tuple group; the deep audit's rank accounting is in
`evidence/` — qualitative full-conductor finiteness SURVIVES, the
count enlarges only), so each fixed coefficient vector admits at most
A(4,6) = exp(24^{12}·7) nondegenerate solutions, uniformly in the
coefficients. Coefficient
vectors with |y| ≤ B, |s| ≤ B + 2^c number ≤ 32·B·(B + 2^c); the
variable tuple determines (t, b, A′, K′, A, K), hence rung and
offset. Therefore: for every B ≥ 1, c ≥ 0, the nondegenerate
small-representative events over the ENTIRE ladder number at most
32·B·(B + 2^c)·exp(24^{12}·7) — the windowed coset minimum over the
O(log D) window tends to infinity along the rung family. Degenerate
events: every 2-element vanishing subsum of (E) closes by explicit
valuation inequalities (v2/v3 per pair) — and the closure is stronger
than valuation-per-pair: all ten pair branches close SYMBOLICALLY,
with the {2,3} branch closing by identity rather than inequality, and
the event-to-solution map is injective (exhaustive exact enumeration,
8,798,208 tuples: 19 proper degeneracies, all at the (8,5)/(11,7)
rungs in exactly the predicted pair/complement forms, zero from
(19,12) onward) — confining degeneracy to an explicit finite ladder
prefix (the growth input is L328's tier-1 ladder growth, cited never
re-proved).

## Machine evidence

The evidence leg (above) reproduces the truth-shape at 43 rungs to
302,000-bit conductors: minima track bits(D) − log2(window), zero
anomalous small values past rung 4; the first-4-rung exceptions are
nondegenerate 5-term identities (e.g. 2^5 − 3^3 + 2^3 − 2^8 + 3^5 = 0),
matching the predicted finite exceptional set.

## Walls and lens

Completion pair R×Z_2 with the Z_3 side entering at the coset
conductor dock; transfer identity carried by
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]] (the
reduction whose missing bound this is). Sign-site: the carry floor —
the +1's accumulated ledger sets which offsets are "low"; the
equation (E) itself is sign-blind and Div-vacuous on the twin (CT
cell empty). Adaptivity (L260/L261): survives via totality — the
count is over ALL events at once, no word profile is chosen. Ghost
(L34): breaks at the integer-equation step — (E) has no ghost
analogue. Conclusion type: all-but-finite, never a.e. Effectivity:
the nondegenerate count is absolute but ineffective in location
(ESS lineage) — CDT 2025 names "effective multivariable S-unit
equation" as the field's open problem; at L528 the H2 bound pins B
along the pd subsequence, so ineffectivity-of-location is priced,
not fatal (audit item 5).

## Audit chain (the posed sub-problem; a child attacks these in order)

1. Probe extension: b > 0 indices, least-chain-head dedup, per-sign
   splits (the evidence leg's loop generalizes directly); any
   recurring small value at large rungs kills the route and is
   itself a new 5-term S-unit identity worth filing.
2. The degenerate-tree lemma written as a claim-grade statement with
   an exhaustive machine leg over all 2-subsets at exact arithmetic.
3. The kill-battery pose: convergent-realizer (the family carries no
   word conditions — the battery attacks only via realized small
   events, which the count admits finitely), creature (consumes
   value/height data, never word statistics), twin (sign-blind,
   vacuity stated).
4. THE DECISIVE STATEMENT-SHAPE AUDIT — RULED by the owning front;
   the ruling of record lives on
   [[g2_divergence/L568_coset_minimum_reduction/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
   and is never cited without its correction. The door's pinned
   window family is consumed in FULL-CONDUCTOR form — L568
   quantifies at D_k = |2^{A_k} − 3^{K_k}| whole, and "per-prime"
   names only the ⟨2⟩-side-vs-⟨3⟩-side convention, never
   per-prime-power minima — so the mechanism fires and this route's
   per-prime kill condition does not. Honest reach: a full-conductor
   O(log D)-offset elementwise bound reaches only the guarded
   fragment, never the pinned-window minimum, so the route's ESS
   consequence, degenerate tree, and inventory clauses remain
   unproved — items 1–3 and 5 are the open child docket.
5. The effectivity audit: confirm the H2-pins-B argument at the pd
   subsequence consumes divergence exactly once, cited.

## Kill conditions

An infinite degenerate family (a subtorus translate meeting the
ladder events infinitely often), or a door-side ruling that only
per-prime windows serve the reduction's inventory — the latter is
RESOLVED NOT FIRED (audit item 4 above): the door ruling finds
full-conductor consumption, with the elementwise-vs-pinned-object
correction welded to it.

## Map (held links labeled with live tiers; gaps named with owners)

1. [[spine_potential/L315_reaching_one_iff_kills/_index|L315]] (tier 2) — the
   decomposition frame: the kill reduces to the face split.
2. [[g2_divergence/L568_coset_minimum_reduction/_index|L568]]
   (tier 0) + [[g1_tower/L611_ess_uniform_count_import_row/_index|L611]]
   (tier 0) — the reduction naming the windowed minimum, and the
   count import that prices it. Gap (owner: this front): the
   reformulation lemma (E) minted claim-grade with its degenerate
   tree.
3. Gap (owner: this front): the composed theorem — ESS count ⇒
   windowed minima → ∞ in the door's exact statement shape
   (full-conductor form; audit item 4 decides the shape).
4. [[spine_potential/L683_garcia_tal_floor/_index|L683]] +
   [[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e)
   (tier 1) — the consumption path from the door object to the
   face kill, already wired on the reduction's pages.
