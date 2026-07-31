---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/certificate_admission_price
desc: |
  The one-prime certificate that closes the (7, 5) census is
  cell-specific, and its availability has an exact price: a prime
  ell | D_r admits a certifying phase iff the largest cyclic gap of
  the pin support mod ell exceeds the realized window W, so
  ell > |S|*W suffices and ell <= W forbids. Measured witnesses:
  the Delta > 0 cells (7, 5) and (9, 5) share the conductor D_5 and
  so share P, G, ord_P(G) and the index exactly, yet at their own
  realized windows (7, 5) misses and (9, 5) hits with 330,805
  in-window triples; at the Delta > 0 cell (9, 6) NO phase certifies
  at all. Fixed-divisor orbit/order data therefore cannot force the
  miss.
tags: []
sources: []
status: open
created: 2026-07-31T05:38:35Z
updated: 2026-07-31T05:39:34Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/certificate_admission_price

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/certificate_admission_price/evidence/_index|evidence/]]: main.py: exact, deterministic engine for the admission-price lead --
rebuilds the (7, 5)/(8, 5) censuses with the 2x2 window table at P,
the (9, 6) and (9, 5) Delta > 0 legs (the latter tracked mod P and
mod the full conductor at once), audits the gap-sweep identity by
brute force, and runs the twin control; four planted controls flip
its verdicts (--control), --quick for the short pass.

***

**Standing: author-recorded, tier 0.** A durable observation on the
route's own posed sub-problem, carried by an exact finite computation
(`evidence/`) and one elementary counting identity. It asserts no tier
and touches no ledger row.

**Ranking.** Fence-inventory context on closed terrain: this
obstruction is what killed the moving-modulus geometric-sumset
OR-route (the conductor_discrepancy_orbit route's decision section),
and its surviving-demand sentence — a certificate must consume the
phase or the full conductor — feeds the corner door's fence
inventory. The live pose material it points at is the companion
[[spine_potential/L526_no_nontrivial_t_cycles/leads/linear_form_kernel/_index|linear_form_kernel]]
lead, not this page.

## Where it points

The route's posed sub-problem asks, at the fixed prime
P = 44,835,377,399, *what densities/orders force a miss*. The answer
this lead records is: **none of them do**, and the reason is
measurable rather than heuristic.

**The counting identity.** For a support S in Z/ell with cyclic gaps
d_1, ..., d_N and a window of length W, the number of translates
t + {1, ..., W} disjoint from S is exactly

  SUM_i max(0, d_i - W).

(In a gap from a to the next point b the avoiding starts are exactly
a, ..., b - W - 1; every avoiding start lies in exactly one gap.)

**The admission price.** Consequently a prime ell | D_r admits a
certifying phase at all **iff** max_i d_i > W. Since max_i d_i >= ell/|S|
by pigeonhole:

- ell > |S| * W  ==>  a certifying phase exists (not necessarily the
  cell's own);
- ell <= W       ==>  none exists, at any phase.

Neither direction mentions the multiplicative order of G, the index of
its subgroup, the exponent shapes, or the collision structure. Those
data are translation-invariant and the verdict is not, so no function of
them can force the miss; the admission price is the part of the question
that does have an answer.

## What it rests on

Measured, exactly, over the standard-word ladder (all figures from
`evidence/`, exact integer arithmetic, no equidistribution used
anywhere):

| cell | D_j sign | prime ell above W | \|S\| | W | max gap | certifying phases | verdict at the real phase |
| --- | :-: | ---: | ---: | ---: | ---: | ---: | --- |
| (7, 5) | + | 44,835,377,399 | 31,939 | 203,490 | 15,529,759 | 38,793,475,555 | MISS |
| (7, 5) | + | 44,835,377,399 | 31,939 | 10,374,665 | 15,529,759 | 28,565,707 | HIT (6 triples) |
| (8, 5) | − | 44,835,377,399 | 53,338 | 203,490 | 8,518,013 | 35,162,173,453 | MISS |
| (8, 5) | − | 44,835,377,399 | 53,338 | 10,374,665 | 8,518,013 | **0** | HIT (15 triples) |
| (9, 6) | **+** | 657,030,219,467 | 586,526 | 497,157,067 | 16,390,447 | **0** | HIT (453 triples) |
| (9, 5) | **+** | 44,835,377,399 | — | 497,157,067 | — | — | **HIT (330,805 triples, least residue 2,212)** |

Two consequences the table settles.

1. **The one-prime certificate is cell-specific, not structural.**
   Cells (7, 5), (8, 5) and (9, 5) all share the conductor D_5 exactly,
   hence the same prime P, the same G mod P, the same
   ord_P(G) = 22,417,688,699 and the same index 2 — and at their own
   realized windows the verdict is MISS at (7, 5) and HIT at the other
   two, with explicit in-window triples (least residues 1,716,739 and
   2,212). **(7, 5) and (9, 5) are both Delta > 0 cells**, so the pair
   settles the question at the route's own sign-site: no function of
   (P, G, ord_P(G), index) can force the miss. At (9, 5) the hits are
   330,805 of 29,900,930 multisets, each checked for site legality, with
   explicit pairwise-nonadjacent realizing sites for the least witness —
   and the same sweep tracks the full conductor: **0 of all 29,900,930
   multisets land in [1, W_9] modulo D_5** (least positive pin mod D_5:
   14,809,323,195), so the total miss holds at (9, 5) while its
   localisation to the single prime P fails.
2. **At the Delta > 0 cell (9, 6) the certificate is impossible, not
   merely absent** — the strongest form the failure takes. D_9 = 2^24727 − 3^15601 > 0, so this is a genuine
   sign-site cell; its conductor D_6 = 11·467·11,979,433·657,030,219,467
   has one prime above W_9 = 497,157,067, and there the maximum gap is
   16,390,447 < W_9 — no phase whatsoever certifies. The total miss
   modulo the full conductor D_6 still holds (0 in-window of 620,620
   realized triples): what fails is the localisation to a single prime.

Along the ladder the price rises while the supply stands still. At a
fixed conductor D_r the realized window W = q_j q_{j+1} grows without
bound in j, while every prime divisor of D_r is at most D_r's largest
prime factor; by the criterion's forbidding direction (ell <= W), **the
one-prime certificate mechanism at conductor D_r dies outright for every
cell with q_j q_{j+1} above that largest prime factor** — at r = 5 the
horizon is P = 44,835,377,399 itself. Below the horizon the price
ell > |S| * W already goes unpaid at the measured cells: at (8, 5) the
price is 53,338 x 10,374,665 ~ 5.5e11 against P ~ 4.5e10, and at (9, 6)
it is 586,526 x 497,157,067 ~ 2.9e14 against ell ~ 6.6e11. (The
signed-state count itself grows along the ladder — 57 at (7, 5), 563 at (9, 5),
where the z-states number 299, not the diagonal law's 46 — so |S| and the
price grow polynomially fast in the cell data; no superpolynomial claim
is made.) The
[[spine_potential/L526_no_nontrivial_t_cycles/routes/mixed_exponent_prime_frontier/_index|mixed-exponent
prime frontier]] records that no published theorem forces D_r's largest
prime factor to keep pace; this lead supplies the exact size it would
have to reach, cell by cell.

## Fences and sign

Consumed jointly, never Archimedean-only: every verdict above is a
window compared against a congruence support, never a window size alone
(L5). Nothing here forces a miss at either sign — the content is that a
miss is *not* forced — and the 3x−1 twin stays inhabited at pin 17 at all
eleven divisors of D_5 above 203,490, recorded beside every row (L118).
Every statement is stamped with its cell; no all-j claim is made and no
well-founded W is asserted (L167). No S-unit finiteness on a moving
quotient is invoked. No equidistribution: the identity is exact counting
and the price is pigeonhole.

## What would upgrade it

- A theorem forcing, at every Delta > 0 cell, a prime divisor of D_r
  above |S| · q_j q_{j+1}. That would restore the one-prime mechanism
  as a mechanism; the frontier lead says no published result does it.
- A forcing criterion that consumes the phase. The obstruction only
  rules out translation-invariant summaries, and rho is not free: in the
  normalized form rho = 3^{K−1} H(G) is itself an orbit sum over the same
  G. The route's companion lead on the linear-form presentation records
  the concrete shape such a criterion would take.
- Extending the table past j = 9. (9, 5) and (9, 6) are the largest
  cells reached here; j = 10 and beyond need a census method faster than
  the six-ordering greedy and the memory-light triple sweep used in
  `evidence/`, since the multiset count grows like the cube of the
  signed-state count.

## Evidence

`evidence/main.py` — exact, deterministic, standard library only, about
20 s (`--quick` about 2 s). It rebuilds the (7, 5) and (8, 5) censuses
and prints the 2×2 in-window table at P with witnesses; runs the (9, 6)
Delta > 0 leg by the six-ordering greedy realizability test
(cross-validated against the (7, 5) value 32,444); runs the (9, 5)
Delta > 0 leg at the same prime P by a memory-light sweep over all
29,900,930 multisets tracked modulo P and modulo the full conductor D_5
at once (0 in-window mod D_5; the in-window hits at P re-checked for site
legality, the least given explicit nonadjacent realizing sites);
audits the counting identity against a brute force on every nonempty
subset of Z/m for m <= 13 at every W <= m; and checks the twin control. Controls that must flip it:
`--control wrong-criterion` (negated max-gap predicate),
`--control altered-witness` (a real (8, 5) in-window witness dropped),
`--control same-prime` (a real (9, 5) in-window witness dropped),
`--control twin` (the L118 inhabitedness detector). Each exits 0 only on
`status: control-detected`; the clean run exits 0 only on `status: pass`.
