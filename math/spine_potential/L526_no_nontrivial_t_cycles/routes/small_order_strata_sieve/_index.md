---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve
desc: |
  Open route: factorization-free small-order elimination at the full
  modulus via the proved identity gcd(Delta, cleared(g^d-1)) =
  gcd(Delta, 2^d-1, 3^d-1), O(d)-bit per order. Corner scan: G_d = 1
  for all d <= 20000, so every prime of the corner modulus has
  ord_p(g) > 20000. The two-branch transfer dichotomy is false: the
  third branch (Phi_d | R_d != 0) is inhabited, half-turn symmetric,
  routing to the two-term-reducible strata. Posed: repair the branch;
  extend the scan.
tags: []
sources: []
status: open
created: 2026-07-31T05:20:35Z
updated: 2026-07-31T06:39:55Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve

[[spine_potential/L526_no_nontrivial_t_cycles/routes/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/_index|evidence/]]: Evidence for the small-order strata sieve: the succinct-identity
scan (script, proof rationale in the docstring, d <= 20000 corner
output) and the known-prime anchor computation.

***

**Status: open.** Tier-0 throughout; tiers below are read live from
`math/lemmas.md`. The factorization-free residue of the
Mann/Dvornicich-Zannier small-order machinery, transported to the
full modulus Delta = 2^A - 3^K where no factorization and no Galois
action is available: per-stratum gcd certificates that eliminate every
small multiplicative order at once, no divisor named.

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

## The corner elimination (what is already bought)

The exhaustive corner scan (evidence/succinct_identity/) finds
G_d = 1 for every 1 <= d <= 20000 at the corner cell (11,925
nontrivial H_d values, maximum 328 bits). Consequence, tier-0: every
prime divisor of the corner modulus has ord_p(g) > 20000 — every
small-order stratum of the closure congruence's demand is empty at
the corner, factorization-free, no divisor named. The regime above
the scan is inhabited: the known corner divisor p = 17,218,217 has
full generator order ord_p(g) = p - 1 = 17,218,216 = 2^3 * 53 * 40609
(evidence/succinct_identity/known_prime_anchor.py). The gap
20000 < d < 17,218,216 is unscanned.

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
[[spine_potential/L526_no_nontrivial_t_cycles/routes/opposite_symbol_reciprocity_ladder/_index|opposite-symbol
route]] and the boundary of the
[[spine_potential/L526_no_nontrivial_t_cycles/leads/character_one_bit_ceiling/_index|one-bit
ceiling]].

## Posed sub-problem

(a) Repair the transfer skeleton with the third branch explicit: a
per-stratum trichotomy (zero polynomial / nonzero resultant /
cyclotomic-degenerate), with the degenerate class handed to the
two-term-reducible instruments — the composition with the symbol law
is the natural closer, and the half-turn symmetry witness says the
handoff is exact at the toys. (b) Extend the corner elimination past
d = 20000 with the succinct identity (each d costs O(d)-bit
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
above; exact-form fidelity is part of the transcription probe below).
Recorded verification protocol: exhaustive (c, e) boxes at five cells
including the (7,11) twin — 5,814 instances, zero mismatches, both sign
forms, plus a corrupted-H control flipping the verdict. Corollary at
zero new compute from the recorded corner scan (G_d = 1 for all
d <= 20000): no relation g^D = +-1 with 0 < |D| <= 10^4 (minus form;
2 x 10^4 plus form) holds mod any divisor > 1 of the corner Delta — the
two-term-reducible strata with reduction vector in that determinant
strip are empty, in the handoff shape sub-problem (a)'s trichotomy
repair consumes. Reach cap carried honestly: the minimal witness-pair
determinant at the corner is ~ K ~ 2^67, so the strip covers
small-determinant strata only. First probe: transcribe the identity and
its planted-control script (~40 lines, exact arithmetic) into
`evidence/` beside the succinct-identity scripts and regenerate the
strip corollary from the recorded scan output.
