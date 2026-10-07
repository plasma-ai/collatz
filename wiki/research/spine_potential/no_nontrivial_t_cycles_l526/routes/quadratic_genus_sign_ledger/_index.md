---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/quadratic_genus_sign_ledger
desc: |
  Open route: at corner parity (K even, A odd) the conductor is
  represented as Delta = 2x^2 - y^2 with an explicit smooth square root
  of 2 modulo Delta, the divisibility Delta | rho becomes one ideal
  congruence in Z[sqrt 2], and Delta == 7 (mod 8) forces an
  odd-multiplicity sign-split prime -- the one surveyed corner
  instrument that breaks on the twin at its first line. The
  statistical half is dead by its own null-census criterion; the
  ledger-statement half stays open. Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-29T21:11:00Z
updated: 2026-10-07T21:13:07Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/quadratic_genus_sign_ledger

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

***

**Status: open.**

A researched approach to sign-consuming arithmetic at the corner cell.
Tier-0 throughout; tiers read live from `wiki/lemmas.md`. On 2026-10-07
the twin clause was corrected from "its sign-split primes occur to EVEN
multiplicity" to even total multiplicity, since the twin's `(6, 9)`
conductor `217 = 7 * 31` carries two such primes at multiplicity one.

## Mechanism

At corner parity -- `K` even, `A` odd, the parity of the corner cell --
the conductor factors through the real quadratic order:
`Delta = 2^A - 3^K = 2 (2^{(A-1)/2})^2 - (3^{K/2})^2 = 2x^2 - y^2`, which
supplies an EXPLICIT smooth square root of 2 modulo `Delta` (namely
`y/x`, both factors smooth by construction). In `Z[sqrt 2]`, with
`beta = x sqrt 2 - y` of norm `-Delta`, the cycle divisibility
`Delta | rho` collapses to ONE ideal congruence modulo `(beta)` -- a
single quadratic-ring statement in place of the rational congruence
system. On the sign ledger: `Delta == 7 (mod 8)` at corner parity, and
the mod-8 class forces at least one prime `p == 7 (mod 8)` dividing
`Delta` to ODD multiplicity -- a sign-split prime the plus side cannot
avoid.

## Why sign enters at the first line

The mod-8 class of the conductor flips with the sign of `2^A - 3^K`: the
twin's conductor has `|Delta'| == 1 (mod 8)`, so its sign-split primes
occur to EVEN total multiplicity and the class forces none of them to
odd multiplicity (at the twin's `(K, A) = (4, 5)` cell
`|Delta'| = 49 = 7^2`; at `(6, 9)` `|Delta'| = 217 = 7 * 31`, two such
primes each to multiplicity one, so the twin can carry them, unforced).
The forcing every congruence instrument of this route starts from is
therefore structurally unavailable on the twin's side -- this is the
only surveyed corner candidate whose twin answer is a break at the
first line rather than an argued exclusion.

## Reconciliation against the sparse-comb mechanism

The repaired sieve
[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|L573]] (tier 0:
its sparse-comb nonintegrality theorem -- the conductor-prime mechanism
at `p = 17218217` via primitive roots -- stands, while its interval
enclosure is stated only for the exceptional progressions) works one
PRIME of the conductor at a time through multiplicative order. This
route's congruence lives in the quadratic order above the WHOLE
conductor at once, and its sign constraint (odd-multiplicity split
primes) is invisible to any one-prime mechanism -- different modulus
family, no overlap with the narrowed interval clause. The recorded
anticorrelation fence on the corner ground (residue coverage cost grows
as the words excluded shrink) bears on the consumption experiment below:
any per-residue certificate this route yields must have its cost checked
against that fence before it claims to clear the bar.

## Posed sub-problem

Two halves, in order. (1) The ledger statement: at corner parity,
`Delta == 7 (mod 8)` and some `p == 7 (mod 8)` divides `Delta` to odd
multiplicity, with the explicit `sqrt 2` and the one-congruence collapse
-- statement plus evidence leg (a small-cell grid over the cells of
corner parity, plus corner spot-checks); minting is the owning
program's decision.
(2) The consumption experiment -- the route's former deciding half.
**This half is dead by its own criterion.** The criterion was "a null
result at every small cell kills the consumption half early", and the
null is now on record at scale: the exhaustive necklace-level censuses
(ten cells through (29,46), 1,103,068,603,890 words, zero hits,
Poisson-clean -- recorded on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|order_carrier_omission_path]])
leave no survivor counts to separate -- every accessible plus-side count
is zero, and the census is Poisson-clean (necklace-corrected expectation
about 0.89), so no statistical lever exists, consistent with
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]] (tier 0): uniform
exclusion must consume integrality, orbit-realizability or the positional
structure of `rho`. No character twist changes a zero census.
Reopen condition: an exact (non-statistical) consumption inequality in
the quadratic order -- which is half (1)'s ledger statement, still open
and unaffected.

## Lens

Sign-site: exact and structural -- the mod-8 class of `Delta` is the +1's
entry (it is the sign of `2^A - 3^K` read mod 8 at corner parity), and
the odd/even multiplicity split is its ledger. Decider shape: the route
proposes congruence exclusion on the `Delta > 0` side only; nothing it
builds quantifies over the twin's ground.
