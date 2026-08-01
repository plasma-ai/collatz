---
name: g2_divergence/div/L651_ks_ledger_power_saving
desc: |
  L651 (KS-ledger power saving): on every divergent positive T-orbit
  the level-resolved run ledger is absolutely bounded --
  sum_{j>=2} j R_j 2^{-j} < 343000000 -- with every fixed polynomial
  moment finite. Run injection by maximality (L329), distinct values
  (L325(a)), and the per-window census N_j <= 8(j+1)2^{(139/140)j}
  over L683's dossier -- the conservative source-scope exponent, the
  pool9 ruling of record; the constant is recomputed at that
  exponent. Only the ledger: no L528 consequence, no divergent orbit
  asserted. Fresh whole-row verification owed before any promotion.
  Map: T / Syracuse odd points.
tags: []
sources: []
id: L651
statement: |
  Let T(x)=(3x+1)/2 for odd x and x/2 for even x.  On every divergent
  positive T-orbit let R_j be the number of maximal runs of odd orbit values
  in B_j=[2^j,2^{j+1}), in the L329/L343 convention.  Then
  sum_{j>=2} j R_j 2^{-j} < 343000000.  More generally, for every fixed
  integer m>=0, sum_j j^m R_j 2^{-j}<infinity.  The claim is only this
  level-resolved run ledger; it does not imply L528 or assert that a
  divergent orbit exists.
status: proved
tier: 0
depends_on:
  - L325
  - L329
  - L683
created: 2026-08-01T01:59:00Z
updated: 2026-08-01T01:59:00Z
---

# g2_divergence/div/L651_ks_ledger_power_saving

[[g2_divergence/div/_index|..]]

[[g2_divergence/div/L651_ks_ledger_power_saving/_proof|_proof]]: Candidate proof of L651: run injection by maximality
(R_j <= V_j <= N_j), distinct values via L325(a), the per-window
census N_j <= 8(j+1)2^{(139/140)j} for j >= 29, the block-capacity
head 405/2, and the exact rational tail
8 sum_{j>=29} j(j+1)(277/278)^j in closed form -- total below
343000000; polynomial moments by the same series. Carries the
conservative source-scope ruling of record as part of the proof's
standing.

[[g2_divergence/div/L651_ks_ledger_power_saving/evidence/_index|evidence/]]: Machine evidence for L651: the proof's arithmetic legs verified
in exact integer/Fraction arithmetic -- the exponent certificate
278^140 <= 2*277^140 (so 2^{-1/140} <= 277/278), the head 405/2,
the tail 8 sum_{j>=29} j(j+1)(277/278)^j via the exact closed form
with a boundary-identity cross-check, the total below 343000000,
and a digit pin of the total. Stdlib only; exit 0 = green.

***

**Tier 0; author-recorded.** Candidate row awaiting independent
fresh-context adversarial verification. The counting rows are consumed
at their live ledger tiers --
[[g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] (tier 1,
the run convention and maximality),
[[g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](a)
(tier 1, distinct values) -- and the per-window census is consumed from
the
[[spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]
lead on [[spine_potential/L528_g2_prime_top_density_kill/_index|L528]]'s
ladder at that lead's own tier-0, author-recorded standing, riding
[[spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 2).

**Source-scope ruling of record (pool9 pooled verification, lot a).**
The lead's sharp-vs-conservative exponent question is ruled
CONSERVATIVE: the sharpened 138/139 route is an internally correct
integer certificate that no frozen, auditable source statement
transfers to the source theorem, so the census is consumed here only at
the source-custody-safe exponent 139/140 and the displayed constant is
recomputed at that exponent -- the tail majorant 277/278 re-certifies
at q = 140 (278^140 <= 2*277^140, so 2^{-1/140} <= 277/278), the same
closed-form tail stands, and the constant 343000000 is retained by
recomputation, never silently. The pinned sharp-route proof is
refuted-as-stated by that pass; the conservative restatement in the
proof page is the candidate proof of record, tier 0, awaiting fresh
whole-row adversarial verification (the OPEN ITEM docket below).

**Significance.** This is
[[g2_divergence/L565_ks_mass_closing_composite/_index|L565]]'s stated
conclusion -- the level-resolved KS run ledger -- obtained
unconditionally on every divergent positive orbit with none of L565's
five financing clauses: run injection is free from maximality, and the
census power saving buys exactly the factor j (and every polynomial
factor) that the five-clause program was assembled to finance. The
retirement of L565's schema as a route to its own conclusion is a
consequence surface riding THIS row's proof chain: the pool9 pass
refuted the pinned sharp-route chain as stated, so the retirement is
not of record until the conservative restatement survives a fresh
audit (the grading note is carried on L565's page); the window
classification remains usable only for a separately named non-ledger
payoff.

**What this claim does NOT assert.** No divergent orbit is asserted to
exist, and no face is killed: the claim is a forced law on every
divergent positive orbit, vacuously true if none exists. It does not
imply [[spine_potential/L528_g2_prime_top_density_kill/_index|L528]] or
advance it at the ledger level; the c = 2 flagship, H2, and the CARRY
face are untouched. Plus lane only: the census rides L683's plus-lane
dossier, and no twin counterpart is filed.

## Roadmap

- [x] Minted from the KS-LEDGER section of the
  [[spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]
  lead, which posed the row as a filing question for the owning front.
  Tier 0; machine gate green (the proof's arithmetic legs in exact
  integer/Fraction arithmetic).
- [x] The discharge note on
  [[g2_divergence/L565_ks_mass_closing_composite/_index|L565]]'s page
  carries the pool9 grading: the retirement rides this row's chain and
  re-arms only when the conservative restatement survives a fresh
  audit; L565 is neither refuted nor stale.
- [x] The sharp-vs-conservative exponent ruling landed (pool9, lot a):
  conservative 139/140 selected; the pinned sharp-route proof
  refuted-as-stated; the constant recomputed and restated in place at
  the conservative exponent -- never silently retained.
- [ ] Fresh whole-row adversarial verification of the conservative
  chain -- the OPEN ITEM docket below; no promotion before that pass.

## OPEN ITEM -- verification docket (drain)

**One-steward lot (about $100-150).** Shape and estimate only;
commissioning barred under the wind-down order 2E4E09B6; the item is
named intake for a relaunch. What to verify, in dependency order:
(1) the
[[spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index|ledger_census_power_saving]]
lead's conservative census leg -- the per-window bound
N_j <= 8(j+1)2^{(139/140)j} over L683's dossier from the source's
printed certificates only (the ruled route; the sharp 138/139 integer
certificate stays a lead-internal fact, never the census input) --
together with fail-loud repairs of that lead's evidence gates (the
pool9 pass found ledger_census.py printing a red boolean and exiting 0,
and ks_ledger_discharge.py floating where its page says Fraction);
then (2) this row's conservative restatement whole -- run injection,
head, the q = 140 tail-majorant certificate, the all-m moment clause --
with a red leg for the census-input consumption and the all-m clause
that the present five-check gate does not carry. Promotion of this row
is decided only by that pass.
