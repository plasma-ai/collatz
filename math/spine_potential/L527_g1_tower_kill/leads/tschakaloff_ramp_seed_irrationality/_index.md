---
name: spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality
desc: |
  H1 depth ramps make the tape an exact q-power ladder: the seed of
  w = prod_i 1^{2ai+b} 0^g collapses to -1-(2/3)^b(2^g-1)T_Q(z_2),
  and a self-contained candidate proof (specialized 2-adic Tschakaloff
  lemma, certificate 3^89 < 2^144) gives irrationality for the whole
  even-AP family plus eventual-tail shifts -- the first explicit
  DIV*-and-H1 family carrying TIF*'s conclusion; the collapse and the
  proof's algebra are parity-free in the increment, extending the
  covered family to every integer increment including the canonical
  L614 witness word, gated behind the same audit. Candidate only: the
  posed sub-problem is the non-author audit; novelty unresolved.
tags: []
sources: []
status: open
created: 2026-07-30T10:25:06Z
updated: 2026-07-30T10:38:42Z
---

# spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/audit|audit]]: Attempted falsifications of the candidate proof: regrouping index and
sign errors, hidden two-value independence, illicit Archimedean reuse,
2-adic cancellation, denominator clearing, height-bound coverage,
asymptotic coefficients, and edge cases -- none fatal. Author-chain
only; the fresh-context non-author audit is the entry's posed
sub-problem.

[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/derivation|derivation]]: The self-contained candidate proof: collapse of the AP-ramp seed to a
single Tschakaloff value, the specialized 2-adic Tschakaloff lemma
(integer linear forms, exact valuation vs Archimedean height, the
3^89 < 2^144 certificate), tail transport, and the DIV*-and-H1
membership of the family. Author-recorded; no non-author audit yet.

[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence/_index|evidence/]]: Four exit-determining legs behind the AP-ramp candidate proof:
the 4096-bit collapse/q-difference/tail-transport battery, the
64-case collapse grid with 28 exact integer-form valuations and
the beta=0 window mutation, the independently coded direct-I_n
seam check, and the AMV window instance check; main.py aggregates
(exit 0 = green). Assets preserve the fetched Zudilin and Vaananen
sources.

[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/literature|literature]]: What the candidate proof imports (Zudilin's finite polynomial algebra,
preserved in assets), why the imported paper's own theorem does not
cover the ramp value, the p-adic Tschakaloff literature located
(Vaananen survey, AMV Acta Arith. 127 window check), and the honest
standing: novelty unresolved.

***

**Status: open lead (tier 0 throughout; candidate proof, author-recorded —
not a claim of record).**

## The candidate theorem

For positive integers `a, b, g`, let `w_{a,b,g} = prod_{i>=0} 1^{2ai+b} 0^g`
(H1 depth ramp with even-AP run schedule) and let `nu(w)` be the 2-adic
seed. Then:

> **AP-ramp theorem (candidate).** For all `a, b, g >= 1`,
> `nu(w_{a,b,g})` is irrational — and so is the seed of every word that
> eventually agrees with a shift of `w_{a,b,g}`.

The full self-contained argument is [[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/derivation|the derivation]]:
the exact collapse `nu = -1 - (2/3)^b (2^g - 1) T_Q(z_2)` with
`Q = (3/2)^{2a}`, `z_2 = 2^{b+2a+g} 3^{-(b+2a)}` removes any two-value
independence demand; a specialized 2-adic Tschakaloff lemma (integer
linear forms from Zudilin's finite algebra, exact 2-adic valuation
against Archimedean height at window `beta = 3/5`, integer certificate
`3^89 < 2^144`) kills rationality of the one value; tail transport
extends to eventual shifts; and the family provably inhabits
DIV\*-and-H1 (positional criteria of L577, tier 0 read live). A
refutation-first author-chain audit found no fatal gap
([[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/audit|the audit]]);
it is not a fresh-context non-author review.

## The integer-increment extension (odd increments; the canonical word)

The collapse and the candidate proof's algebra are parity-free in the
increment. For ANY depth schedule and constant gap `g` the seed obeys
the universal display (one telescoping from the block cocycle
`C⁺ = 3^d C + 2^N(3^d − 2^d)`; verified 2-adically mod `2^{2400}` on
non-AP in-window schedules and mod `2^{3000}` on AP cases):

    −ν(w) = 1 + (2^g − 1) · Σ_{u≥0} 2^{g·u} · (2/3)^{O_{u+1}}   (in Z_2),

the Mersenne carry factoring out of the entire seed globally; and for
`d_i = c·i + b` with ANY integer `c ≥ 1` this collapses to the single
Tschakaloff value `ν = −1 − (2^g − 1)(2/3)^b·T_Q(2^{b+c+g}·3^{−(b+c)})`
with `Q = (3/2)^c` — the even-increment case `c = 2a` is the family
above, and `c = 1` covers the canonical supply-side witness word of
[[g1_tower/L614_supply_side_positional_saturation/_index|L614]] and
L601's evidence template, which the even-AP family excludes. A
refutation-charged re-walk of the whole derivation chain at general
`c` (collapse, denominator clearing, unique-minimum 2-adic valuation,
Archimedean height, rationality contradiction, tail transport, and the
L577 positional membership) finds no parity use: with `q₁ = 3^c`,
`q₂ = 2^c`, `e = v₂(q₂) = c > 0`, both asymptotic coefficients acquire
the same factor `c`, which cancels, leaving the identical integer
certificate `3^89 < 2^144`. Exact checks: twenty AP collapses at
`1 ≤ c ≤ 5` at 512-bit 2-adic precision (a deliberately wrong increment
changes every value) and twenty-four independently constructed
odd-increment integer forms, all integral with exactly the predicted 2-adic
valuations. Standing unchanged, stated loudly: the extension stands or
falls exactly with the base derivation — it does not discharge, and is
gated behind, this entry's posed fresh-context non-author audit; on
survival the covered family includes the canonical witness word, and
the candidate conclusion there would be the first proved-candidate
non-integrality (indeed irrationality) of that word's seed — per-word,
never the class (link 4's transfer gap is untouched). A companion
exchange display prices what any measure-strength version would buy:
a finite 2-adic irrationality measure `μ` on a fiber family forces the
sub-par deficit ceiling `δ₂(w, K) ≤ (1 − 1/μ)·K + O_c(1)` on the
fibers — the currency the deficit-weighted operator's high-deficit
sector consumes
([[spine_potential/L527_g1_tower_kill/routes/deficit_weighted_census/_index|deficit_weighted_census]]).

## The chain to the kill

1. HELD — [[g1_tower/L601_tape_infinitude_form/_index|L601]] (proved,
   tier 0 read live): L527 is equivalent to TIF\* — no DIV\*-and-H1
   word has an integer-realizable tape-finite seed. This link puts the
   tower kill entirely in tape coordinates, where seeds are 2-adic
   values of words and integrality is the enemy's whole demand.
2. GAP — the AP-ramp theorem as a corpus claim (owner: the L527 front,
   with the verify channel; the candidate proof, its author audit, and
   its machine legs live in this entry). What must exist: a claim of
   record minting `nu(w_{a,b,g}) notin Q` for all `a, b, g >= 1` with
   the eventual-tail extension. What it delivers: the first explicit,
   infinite, named DIV\*-and-H1 subfamily of TIF\*'s domain proved
   seed-irrational — strictly stronger than tape infinitude on the
   family, and the first inhabitant of
   [[g1_tower/L600_post_tape_universality/_index|L600]]'s survivor
   route (i) (statements consuming integer realization). First
   construction step: the fresh-context non-author audit of the
   derivation — the posed sub-problem of this entry.
3. HELD — [[g1_tower/L577_anchor_clearance_reduction/_index|L577]]
   (proved, tier 0 read live; scope: the anchor-only record criterion
   and clearance form). The derivation's §4 computes the anchor score
   `B_i = -2ai^2 + (8a-2b-2g)i + 3b` and clearance
   `Q_i -> infinity`, placing every ramp word inside DIV\*-and-H1 —
   the candidate theorem acts on the quarry, not on words outside the
   horn.
4. GAP — transfer from eventual-AP run schedules to arbitrary
   DIV\*-and-H1 words (owner: the L527 front; this is the whole
   remaining distance to the kill and it is honest to say no such
   transfer is in sight). What must exist: either a reduction of
   general H1 tapes to Tschakaloff-type integer-form families (the
   next attack: non-AP H1 schedules whose block regrouping still
   collapses to a one-value q-ladder), or a different mechanism
   entirely. Until then the theorem kills a slice, never L527.

The contiguous held prefix is link 1 alone (tier 0); the chain warrants
nothing about L527 — it navigates.

## Machine verification

`evidence/main.py` (exit 0 = green, under a minute) runs four legs: the
`a=1, b=2, g=1` collapse identity, q-difference relation, and tail
transports through 4096 bits with built-in mutation controls; the
`1 <= a, b, g <= 4` collapse grid (64 cases) plus 28 integer-form
constructions at actual ramp arguments whose residual valuations agree
exactly with the derivation's formula (7), and a `beta = 0` window
mutation that must lose the height race; an independently coded direct
`I_n` seam check (15 forms) and exact finite regrouping (4 triples);
and the AMV window instance check behind
[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/literature|the literature audit]].
Every leg's checks are content-coupled (falsifying an asserted identity
or valuation flips the leg nonzero at that check).

## Placement among the shelf's entries

- [[spine_potential/L527_g1_tower_kill/leads/qdifference_window_correction/_index|qdifference_window_correction]]
  priced the window this construction exploits — the 2-adic
  transposition of the optimized golden window puts (3,2) inside it
  (`L3 < 144/89 < phi`), and its recorded fence named the shut lane's
  two gaps, ladder-exactness and the absent +1 site. The ramp family
  supplies both by construction: H1 ramps make the ladder exact
  (collapse identity), and the +1 enters as the Mersenne weight
  `2^g - 1` and the q-difference inhomogeneity constant 1.
- [[spine_potential/L527_g1_tower_kill/leads/phi_conjugacy_dictionary/_index|phi_conjugacy_dictionary]]
  identifies `nu = Phi` (the published shift-conjugacy) verbatim; in
  those coordinates the candidate theorem is an explicit-family
  irrationality statement inside the open half of the Periodicity
  Conjecture, where no published partial result on any slice was
  found.
- [[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/_index|tape_infinitude_form]]
  carries the target statement TIF\* itself; this entry is its first
  explicit proved-candidate inhabitant family.

## Lens

The mechanism is sign-honest: the +1 enters at target selection
(terminating versus all-ones tails, `nu^- = -nu`), in the Mersenne
weight factor `2^g - 1` of the collapse, and as the q-difference
inhomogeneity constant 1. Ghost-immune — the conclusion quantifies over
integer realizations and consumes integer-valuedness. The twin
transports verbatim (`nu^- = -nu` is exact), and the conclusion sits at
rung T3 of the target-strength ladder: irrationality overshoots tape
infinitude legally, uniformly in the multiplier.

## What would sharpen this

The posed sub-problem: a fresh-context, non-author, refutation-charged
audit of [[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/derivation|the derivation]]
(the audit page records what the author chain already tried). On
survival, the mint and the promotion belong to the owning front. The
named next attack is the transfer gap (link 4): non-AP H1 schedules
whose regrouping still collapses to one Tschakaloff-type value.
Novelty is unresolved
([[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/literature|literature]]):
the located p-adic Tschakaloff primaries were not fetched and
hypothesis-checked, and the argument is written self-contained so that
validity does not rest on novelty.

## Owner's grade (the front that owns this ladder)

**ADOPTED — rank 1 of the 3.9 intake.** The first explicit, infinite,
named DIV\*-and-H1 family carrying TIF\*'s conclusion — the exact
object the integrality address
([[spine_potential/L527_g1_tower_kill/leads/integrality_sole_address/_index|integrality_sole_address]])
demands and the only candidate instrument on file that consumes
integer realization rather than positional data. The candidate proof
is self-contained with four exit-determining legs; the non-author
audit is commissioned at the fleet pool (the front's commissioning
answer of record), and the mint on survival is this front's, gated by
the fleet minting rule. Consumption condition: no G1 chain leans on
the family's irrationality until the audit survives; until then the
lead navigates (link 4's transfer gap — non-AP H1 schedules whose
regrouping still collapses to a one-value q-ladder — is the named
attack and is claim-sized spawn material if it resists two poses).
Composes with
[[spine_potential/L527_g1_tower_kill/leads/hop_cancellation_chain/_index|hop_cancellation_chain]]
(the deposit series is the same object in exit-scale coordinates) and
gains weight from the S-unit/radical and coset closures on the
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
door: with those currencies priced out, the integrality address
carries the surviving injection load.

## Re-price against the firing boundary, and the decision of record

The collision instrument's residual on the supply class is
entropy-indexed, not height-indexed
([[spine_potential/L527_g1_tower_kill/leads/collision_firing_boundary/_index|collision_firing_boundary]]),
so this ramp family's claim to inhabit the residual re-prices against
positive-entropy words. The ramp's own height/complexity profile is
unverified prose judgment on this page's terrain — nothing here computes
it against the entropy-indexed bar. And the canonical
`d_{i+1} = d_i + 1` ray IS the saturation word of
[[g1_tower/L614_supply_side_positional_saturation/_index|L614]], which
lies outside firing.

**Decision of record (owner).** The ramp's mint is HELD. Conditions to
lift, both required: the family mechanism reaching a second survived
independent cycle — which routes to kernel verification under the
standing concentration ruling — and the profile verified against the
entropy-indexed bar.
