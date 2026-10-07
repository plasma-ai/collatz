---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve
desc: |
  Open route: factorization-free small-order elimination via the
  proved identity gcd(Delta, cleared(g^d-1)) =
  gcd(Delta, 2^d-1, 3^d-1). Corner scan: every prime of the corner
  modulus has ord_p(g) > 100000, the radical-mass ledger certified
  far below the A-74 budget. The two-branch transfer dichotomy is
  false (the third branch is inhabited); the Mann/Conway-Jones/
  Dvornicich-Zannier classification is the repair skeleton. Posed:
  rebuild the R_d harness, repair the branch, extend the scan.
tags: []
sources: []
status: open
created: 2026-07-31T05:20:35Z
updated: 2026-10-07T20:42:08Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/_index|evidence/]]: Evidence for the small-order strata sieve: the succinct-identity
scan (script, proof rationale in the docstring, d <= 20000 corner
output) and the known-prime anchor computation.

***

**Status: open.** Tier-0 throughout; tiers below are read live from
`wiki/lemmas.md`. The factorization-free residue of the
Mann/Dvornicich-Zannier small-order machinery, transported to the
full modulus Delta = 2^A - 3^K where no factorization and no Galois
action is available: per-stratum gcd certificates that eliminate every
small multiplicative order at once, no divisor named.

**Verification standing (independent verifier, refuted-as-stated on one
artifact surface; mathematical core survived whole).** An isolated
verifier's fresh-context attack left the arbitrary-prime-power
identity, the composition law, the exact 1-through-20,000 corner
elimination, the all-prime joint-order inference, and the known-prime
anchor all standing. The refutation surface is the evidence contract
alone: the scan script's success predicate omits the corner
conclusion — an exact A+1, d = 6 mutation prints the counterexample
G_6 = 7 and still exits zero. QUARANTINE: the scan script is not the
checker for the corner conclusion until its exit gate reads that leg.
Repair shape (named by the verifier): the one-line exit gate; a change
of standing after repair needs independent re-verification. No tier
moves on this page from that survival alone.

## The proved-form succinct identity

Fix a cell (K, A), Delta = 2^A - 3^K, and the cell generator g with
g^K = 2 and g^A = 3 (mod Delta). Choose x, M > 0 with Kx - AM = 1 and
set G_d = gcd(Delta, cleared(g^d - 1)) = gcd(Delta, 2^(xd) - 3^(Md)).
Exact cross-power elimination gives

    G_d = gcd(Delta, 2^d - 1, 3^d - 1) = gcd(Delta, H_d),
    H_d = gcd(2^d - 1, 3^d - 1).

Proof shape (two lines, encoded in the evidence script's docstring):
modulo any common divisor q of Delta and cleared(g^d - 1), g^d = 1
forces 2^d = g^(Kd) = 1 and 3^d = g^(Ad) = 1; conversely those two
congruences force g^d = 1. The identity matches every direct gcd at
the toy cells (5,8), (8,13), (13,21), (41,65), (306,485) and the
negative twin (7,11) for d <= 30, and yields two exact consequences:

1. **Composition is an identity, not an observation:** the divisor
   characterization (p | G_d iff p | Delta, ord_p(2) | d, and
   ord_p(3) | d) proves gcd(G_m, G_n) = G_gcd(m,n) for ALL m, n.
2. **The sieve is succinct:** G_d is computed modulo the O(d)-bit
   H_d by modular exponentiation — the naive corner computation
   (operands beyond 10^20 bits, over 15 decimal exabytes) is not
   needed. The scale wall on the naive form is real; the identity is
   its repair.

## The corner elimination (what is already established)

The exhaustive corner scan (evidence/succinct_identity/) finds
G_d = 1 for every 1 <= d <= 20000 at the corner cell (11,925
nontrivial H_d values, maximum 328 bits). The extended scan
(evidence/bcz_gcd_mass_ledger/) carries the elimination fivefold
further: G_d = 1 for every 1 <= d <= 100000 (60,645 nontrivial H_d,
maximum 605 bits; the d <= 20000 prefix digest reproduced
byte-identical; full range in 359 s). An independent aggregate audit
(evidence/bcz_gcd_mass_ledger/aggregate_audit.py) forms the exact
balanced product of all H_d through 100000 — 2,084,082 bits — and
finds gcd(Delta, product) = 1 in one decision, with a
planted-conductor control returning the whole product; this
independently implies every G_d = 1. The radical-mass ledger is
certified exactly: 2,084,081 <= sum_{d<=100000} log2 H_d < 2,084,082
bits, below 6.5e-15 of the A - 74 budget — the small-order mass at
the corner is negligible, and every generator-order stratum through
100000 is empty at the full corner modulus. Consequence, tier-0:
every prime divisor of the corner modulus has ord_p(g) > 100000,
factorization-free, no divisor named. Prime-power multiplicity is not
bounded by the radical ledger, and BCZ-type bounds certify nothing
beyond the computed range (the gcd family is used as finite exact
computation only, never as an effective theorem). The regime above
the scan is inhabited: the known corner divisor p = 17,218,217 has
full generator order ord_p(g) = p - 1 = 17,218,216 = 2^3 * 53 * 40609
(evidence/succinct_identity/known_prime_anchor.py). The gap
100000 < d < 17,218,216 is unscanned.

## The false dichotomy (what died, and where it routes)

The transported transfer skeleton claimed a two-branch dichotomy per
stratum: the stratum's relation polynomial R_d is zero, or its
resultant with Phi_d is nonzero (a divisor certificate). The third
branch — R_d != 0 with Phi_d | R_d, making the resultant zero with no
certificate — is INHABITED on live exact-order strata: 25 words at
(8,13), d = 6, p = 7; 6,307 at (41,65), d = 18, p = 19; 135 at
(41,65), d = 28, p = 29; smallest witness ks = (1,7), es = (1,4),
R_6 = (T-1)(T^3+1), ord_7(g) = 6. Every one of the 6,467 exceptions
carries residual support 4 and exact half-turn symmetry
(c_{i+d/2} = c_i), hence the explicit factor 1 + T^(d/2): the
degenerate branch routes precisely to the antipodal/two-term-reducible
strata — the reach of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/opposite_symbol_reciprocity_ladder/_index|opposite-symbol
route]] and the boundary of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/character_one_bit_ceiling/_index|one-bit
ceiling]].

The trichotomy's necessity is independently confirmed by exact
resultant arithmetic (evidence/resultant_trichotomy_check/, re-run
from this location): on the toy systems Phi_d(T) = 0, d in
{6, 18, 28}, the nondegenerate controls obey the resultant law exactly
(Res(Phi_d, R) = 7, 37, 8149, and for every prime p <= 97, p | Res if
and only if the reductions share a common factor over F_p, checked by
exact polynomial gcd), while the recorded witness R_6 = (T-1)(T^3+1)
is nonzero with resultant zero because Phi_6 | R_6 — the same planted
branch exists at d = 18 and 28. The two-branch transfer is therefore
false on the live stratum as a matter of resultant arithmetic, not of
word data: the third branch is forced, and no resultant-type
exceptional integer bypasses the classification-plus-realizability
handoff posed below.

## The published trichotomy skeleton (Mann / Conway-Jones / Dvornicich-Zannier)

The vanishing-sums-of-roots-of-unity classification — Mann's theorem,
Conway-Jones, and the Dvornicich-Zannier refinements — is the recorded
published skeleton for sub-problem (a)'s repair: the degenerate branch
(Phi_d | R_d != 0) is exactly a vanishing sum of d-th roots of unity,
and the classification decomposes every such sum into signed prime
polygons. Three independent survey angles converged on this transport
without sight of each other. The probe evidence
(evidence/mann_cj_dz_trichotomy_transport/, re-run from this location)
exhausts all 106,854 residual supports on the inhabited exceptional
strata at d in {6, 18, 28} and finds every exact rational relation
space equal to the span of its contained signed prime polygons — zero
exceptions — with the rank certificate over Q exact (Hadamard bound
216 < 1000003). The sign enters the classification as the half-turn
-zeta^i = zeta^(i+d/2), matching the recorded half-turn symmetry of
the inhabited branch; the classifier alone does not exclude the twin,
recorded honestly. Two layers remain untested and gate any further
spend: the word-realizability layer (which polygon combinations are
realized by admissible closure words) and the characteristic-0 lift —
both sit behind the word-level R_d harness rebuild named in the posed
sub-problem.

## Posed sub-problem

(a) Rebuild the route's word-level R_d harness first (the recorded
probe directive: the harness is the prerequisite for any
word-realizability statement), then repair the transfer skeleton with
the third branch explicit: a per-stratum trichotomy (zero polynomial /
nonzero resultant / cyclotomic-degenerate) upgraded to the
Mann/Conway-Jones/Dvornicich-Zannier classification above — a
citation-backed theorem shape for the small-order half of the m >= 3
closure demand — with the degenerate class handed to the
two-term-reducible instruments — the composition with the symbol law
is the natural closer, and the half-turn symmetry witness says the
handoff is exact at the toys. (b) Extend the corner elimination past
d = 100000 with the succinct identity (each d costs O(d)-bit
arithmetic; the anchor p = 17,218,217 bounds where the first
inhabited order can live). Success on (a)+(b) makes the small-order
half of the m >= 3 closure-congruence pose unconditional at the
corner without ever factoring Delta.

## Lens, twin, fences

Divisibility face; the gcd mechanism is sign-blind (the negative twin
(7,11) passes every identity check identically — recorded), so the
sieve carries no kill content alone: the sign is spent by the
consumers on the surviving huge-order strata (the size relation and
the corner residue demand, per the corner ground's fixed bar). The
route consumes no equidistribution, no expected-count conclusion
(counting-saturation wall respected), and names no divisor
(fixed-conductor fence respected: the sieve's whole point is that
gcd certificates never name a factor). L5/L118/L167 respected: the
instrument is exact divisibility arithmetic, no real relaxation, no
local-profile inference.

## The bilinear +/- gcd identity and the determinant strip

For exponent pairs (c, e), c, e >= 1, with cell determinant
D = Kc - Ae != 0, the survey record states (candidate rung, two-line
proof from the cell relation by cross-power elimination):
gcd(Delta, |2^c - 3^e|) = gcd(Delta, H_(|D|)) and
gcd(Delta, 2^c + 3^e) = gcd(Delta, H_(2|D|)) / gcd(Delta, H_(|D|)),
with H_d the route's succinct gcd certificate family (the G_d objects
above; the exact form is what the probe below checks). Probe record
(evidence/bilinear_gcd_strip/, re-run from this location): the
survey's box bounds were not recorded, so the probe tests the stated
reconstruction 1 <= c <= min(A, 44), 1 <= e <= min(K, 80), D != 0, at
the five toy cells plus the (7,11) twin — 5,814 pairs, both sign forms
(11,628 equalities), zero mismatches — with a planted corrupted-H
control (H replaced by Delta H) flipping the verdict. Corollary at
zero new compute from the recorded corner scan (G_d = 1 for all
d <= 20000): no relation g^D = 1 with 0 < |D| <= 2 x 10^4 (minus form)
and no g^D = -1 with 0 < |D| <= 10^4 (plus form, which reads H_(2|D|))
holds mod any divisor > 1 of the corner Delta — the
two-term-reducible strata with reduction vector in that determinant
strip are empty, in the handoff shape sub-problem (a)'s trichotomy
repair consumes. Reach cap carried honestly: the minimal witness-pair
determinant at the corner is ~ K ~ 2^67, so the strip covers
small-determinant strata only. The probe regenerates the common strip
|D| <= 10^4 from the committed d <= 20000 scan output; the identity
stays a candidate rung, its proof the survey's two-line sketch.
