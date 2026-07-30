---
name: g1_tower/L428_shared_break_ledger/routes/coset_minimum_duality
desc: |
  One purchase, both horns: THEOREM U's g ≡ 1 face is L561(e) with
  orbit slots (two-sign form), so the G1 demand stream and the
  coset-minimum estate sample ONE object rep_M(u·s^{−j}) with shared
  extremal realizers; one mint — bad-set law, proper-segment floor,
  cross-block rigidity — is the single remaining new-mathematics
  slot for both. Serves g1. Posed: the duality lemma, the import
  row, then the exact bad-set go/no-go.
tags: []
sources: []
status: open
created: 2026-07-29T20:35:00Z
updated: 2026-07-29T20:35:00Z
---

# g1_tower/L428_shared_break_ledger/routes/coset_minimum_duality

[[g1_tower/L428_shared_break_ledger/routes/_index|..]]

***

The duality lemma is minted as L596 — see
math/g1_tower/L596_coset_minimum_duality_lemma/.

**Status: open route (tier-0 throughout; a reformulation entry per the
contract — every implication direction below is stated with its bridge
priced, and an unproved bridge is a standing obligation, never an
assumption). Serves gap g1 of
[[spine_potential/L527_g1_tower_kill/routes/clearance_rate_path/_index|the
map of record]] as its arithmetic leg.**

## The duality (exact; the mint-seed)

THEOREM U at gap 1 reads `m'·2^{d'+1} = 3^d·m + 1`
([[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1);
[[g2_divergence/L561_coset_segment_dichotomy/_index|L561]](e) (tier 1) reads
`2^e·M_n(k) = 1 + 3^n·t`. These are the SAME integer identity with slots
renamed, `(e, n, M, t) ↔ (d'+1, d, m', m)`: the current mantissa is a
representative of the address `(−, −d)` mod `2^{d'+1}`, and the next
mantissa is a representative of `2^{−(d'+1)}` at conductor `3^d` (when
`m' < 3^d` it IS the least representative — the one-way floor of
[[g1_tower/L428_shared_break_ledger/leads/least_representative_floors/_index|the
least-representative lead]], its iff-form false with recorded equality
cases carried verbatim). Two-sign completeness on the real stream: the
plus-side event `m ≡ +3^{−d} (mod 2^g)` is exactly the gap, the
minus-side event `m ≡ −3^{−d} (mod 2^{d'+1})` exactly the `g ≡ 1` depth
demand — deep demands and deep gaps are the two signs of one address
family, so the two cells of L579's surviving face are one object.
Shared-realizer exhibit (the weave made an integer):
`2^13·59 = 3^6·663 + 1` is simultaneously the kernel-side
proper-segment minimum event `M_6(4) = 59`, the G1-side windowed
least-representative event `R2(6,1,12) = 663`, and a realized THEOREM U
hop `(6, 663, 1, 12, 59)`; a second instance at scale is
`2^28·1768513 = 3^16·11028287 + 1` with `M_16(9) = 1768513`.

## What does NOT transport (the walls that shape the mint)

Raw direction "proved coset-minimum floor ⟹ demand rate law" DIES at
conductor transport: the S-unit floors live at `|2^A − 3^K|`, the G1
demands at prime powers, and
[[g2_divergence/L557_any_defect_pointwise_identity/_index|L557]](c) (tier 1) walls the
family crossing — the two-prime coset minimum operates within one
conductor, never across families. Raw converse dies on disjoint
quantifier domains (orbit-conditional windows vs all-window conductor
arithmetic). The surviving object is a common core ranging over the
conductor CLASS — three faces, never transported across them: `2^K`
with `s = 3` (this front), `3^n` with `s = 8` (the kernel stratum,
[[g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] f = 1), and
the S-unit rungs with `s = 2`
([[g2_divergence/L568_coset_minimum_reduction/_index|L568]]).

## The mint (candidate statement shape, slots explicit)

For the sampling map `ρ_{M,s,u}(j) = rep_M(u·s^{−j})` over the class
above, with `Bad_M(H) = {j : ρ(j) <= 2^H}`:

1. **Bad-set law** (slots `c_0, p`): `|Bad_M(H)| <= c_0·H^p`, every
   member the s-dlog of an S-unit-headed constant of height `<= H` —
   heads: the pole at `dlog(D_prev)` (S-unit face), the torsion
   realizer `j ≡ −1 mod ord` with constant value 4 (`3^n` face, forced
   by `ord(8) = P_n`), the Pillai/duality points (this face).
2. **Proper-segment floor** (slots `C, κ` from the linear-forms import
   row): `ρ(j) >= M·exp(−C·(1 + log h_u)(1 + log h)^κ)` at integer
   address height h — degenerate exactly at sampler torsion
   (`log h ~ log ord`), where the heads of clause 1 realize the failure:
   the published floor's degeneracy locus and the booked poles coincide,
   so the floor is sharp in kind.
3. **Cross-block rigidity** (the single new-mathematics clause, split
   per walk class): the walk's address stays outside `Bad_M(V)`
   eventually always on the sampled window class — steps are dlogs of
   S-unit ladder constants (S-unit face; AP in CF-stable blocks) or the
   orbit's own depth word priced through L579(vi)'s telescope (this
   face). Per-block this is decidable congruence arithmetic; the
   cross-block content is that dlogs of distinct S-unit constants do
   not resonate with the walk's period lattice. No statement in the
   effective + cross-constant + adaptive-scale intersection surfaced in
   the scout's fetched sweep — a sweep fact only, NOT a novelty claim:
   S-unit-scope novelty language rides the standing embargo until the
   BLOCKING primary-source pass lands (L580/R2 scope); below the ladder
   exponents' own scale the rigidity is exact congruence arithmetic
   already (address(2^a − 3^c) = (−, c) at every scale `<= a`,
   correction exactly at scale a), so the clause's genuine content is
   the beyond-scale tail — values of 2-adic logs of S-unit ratios.

Bridge ladder, in order, each priced: the duality lemma above
(claim-sized; harness = the realized hops and the two-sign stream
checks); the linear-forms import row (shared gate with
[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/_index|the
trichotomy route]]; nothing here is usable before it); conductor-class
scoping (statement design, binding — no clause moves a floor across
families); then the two consumers' own residuals — the burst gap and
the kill composition on this side (the composition must consume
overshoot/ratchet structure, never raw magnitude: on the escape
schedule the paid cost sits at `≈ 0.195·Q` against a budget line that
grows with Q), and the fixed-window dichotomy and incidence checks on
the S-unit side. Honesty: the mint shrinks g1 to burst-gap plus
composition — it does not close it; and no finite census of shared
realizers evidences clause 3 (falsification value only).

## First probe (go/no-go, script-sized)

Compute `Bad_M(H)` exactly at `M = 3^6..3^16` and at the S-unit rung of
period 1705 (pole at offset 370), then run the three witness-window
sanity schedules and the eight certified rung pairs against the
computed sets: any incidence kills the fixed-V form where it stands and
localizes the failure; clean sheets fix clause 3's exact avoidance
statement before any funded work.

## Lens

Completion pairs: R heights against Z_2 dlog addresses on the `2^K`
face (THEOREM U; the run law's sign-site) and against Z_3 addresses on
the `3^n` face (L561(e)'s duality); the S-unit face carried by L568's
zero-run dictionary and two-prime coset minimum. The `+1` enters
everywhere the object exists: the sampled value is the least
representative of the `+1`'s carry class, clause 2's nonvanishing
hypothesis is carry positivity, and clause 1's heads are the `+1`'s
ladder errors. Ghost input: conductor arithmetic with height slots —
the L34 ghost carries none of it; the inhabited-pole discipline binds
(the bounded-storage creature is the inhabited pole of its own rung, so
per-block solvability alone can never carry the law — the discriminator
is the `+1` leaving every conductor unabsorbed beyond the unit rungs).

## Grade (the owning front)

**ADOPTED onto L428's ladder as a reformulation entry** (the page's own
contract language), after a challenge pass of record: the duality
identity (THEOREM U at `g = 1` against L561(e), the same integer
identity under the stated slot renaming), both shared-realizer exhibits
(`2^13·59 = 3^6·663 + 1`; `2^28·1768513 = 3^16·11028287 + 1`), and
two-sign completeness were each machine-walked and hold. The
novelty-language embargo repair in clause 3 above landed at adoption
(the standing S-unit embargo, not a new rule). The mint gate stands:
the duality lemma is claim-sized and mint-queued behind the linear-forms
import row, whose named pre-mint seams carry a no-defect pre-audit of
record. Bridge-pricing honesty on this page (the mint shrinks g1 to
burst-gap + composition and closes nothing) is load-bearing — keep it
loud. The go/no-go probe (`Bad_M(H)` at `M = 3^6..3^16`) is script-sized
and rides the financing crew's seed, not a solo dip on this front's own
seats.
