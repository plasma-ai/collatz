---
name: theory/g1_tower/L380_theorem_nd/atlas
desc: |
  The (v,m) price atlas of L380: the seven mechanisms that kill
  deep-top start sectors, with their constants and per-mechanism
  warrant; the two decisive exhaustive computations; the erratum and
  record-of-record history; and the survivor face every mechanism
  leaves alive.
tags: []
sources: []
created: 2026-07-23T22:10:00Z
updated: 2026-10-07T22:39:02Z
---

# theory/g1_tower/L380_theorem_nd/atlas

[[theory/g1_tower/L380_theorem_nd/_index|..]]

***

## 1. The atlas

A deep-top start sector is a cell (v, m): start value x + 1 = 2^v m,
v >= 2, m odd. The atlas prices every cell against a deep-top
mantissa return, by at least seven mechanisms with disjoint
warrants. Per-mechanism warrant is stated inline: PROVED-HERE legs
are re-derived on this claim (_proof.md or the evidence); RECORDED
legs carry the earlier record's derivation with their integer
certificates re-run and their measure inputs cited to
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] and
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]].

1. **Tight-stratum exact pricing + census** (RECORDED; census
   re-derived in reduced form by the evidence). Spike pinch through
   the tight recurrence; launcher price 3^{d_0} m_0 < 741 D, linear
   in D; a census of 2,907,515 words found ZERO plus deep-top
   mantissa returns, twin only the (2, 1) chain — independently
   replicated by two more enumerations in the source lane.
2. **Across-break pricing** (RECORDED, on on-branch inputs): three
   independent dissolutions of the break obstruction for pricing,
   through the unified hop identity — the identity itself is
   [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s primary
   object and is cited, not re-minted. The layer-2 break-price law
   THEOREM PN: E_0 > (log2 3 - 3/2) A_2 > A_2/12 across breaks
   (bracket certified in the evidence), and the break-mass floor
   E_0 > 0.0849 D.
3. **THEOREM DL+, the unconfined linear-in-value price** (RECORDED;
   fence certificates re-run). Every plus deep-top TIGHT mantissa
   return with D <= 10^100 satisfies 1/(57 D) < Delta < 4 K/(x+1)
   with K = 14431/10^4 = 1.4431, hence D > (x+1)/(228 K)
   = 10^4 (x+1)/3290268 (~ (x+1)/329; 228 * 14431 = 3290268).
   Its measure floor is the fenced PW measure of
   [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]
   (kappa = 57 below the fence). **Both qualifiers are essential
   and carried everywhere: tight-only, and through the D <= 10^100
   fence.** Corollary fence-death of large sectors: every sector
   with x + 1 >= 2^341 is dead through the fence (integer
   certificate 10^4 * 2^341 > 3290268 * 10^100, sharp — 2^340
   fails); the twin analog dies at 2^342 (constant 4935402,
   sharp at 2^341). Equivalently: dead strips v + log2 m >= 341
   (plus) / 342 (twin), no per-sector computation.
4. **Sector exchange-rate form** (RECORDED; sums and bracket
   re-run): 24 A_2 > 41 dH + 65 dv + taxes — the 3^41 < 2^65
   certificate as the literal price matrix; the A3
   tight-eligibility law confines tight arrivals at depth ladder
   step r_d to ONE residue class mod 2^{r_d + 1}, with cumulative
   eligibility density 2^-247 through depth 96 (the partial sums
   4 + 6 + 9 + 14 + 22 + 36 + 59 + 97: through depth 21 the figure
   is 2^-55 — see sec 5 on the E1 erratum); dead families S1-S7.
5. **Decisive exhaustive computations** (PROVED-HERE for the box
   walk, RECORDED for the other two): the B(64, 22) box —
   132,120,576 deep-top states (2 <= v <= 64, m odd < 2^22) —
   walked exhaustively under the anchor hop map with zero in-box
   cycles (re-run by `evidence/main.py --full`; the default run
   walks B(40, 18), --quick B(28, 14)); a 248,050,195-start
   depth-14 plus census, empty; a
   ~310k-word forge with plus empty and twin exactly the 17-cycle
   germ.
6. **Steering/counting** (RECORDED): the mod-8 / mod-32 forced
   partition and the fair-bit law (deep continuation is exactly one
   fair bit per hop); together they make the deep top a
   measure-zero steering target.
7. **The 3-adic sheet** (PROVED-HERE): no tight mantissa return
   with 3 | m. From the tight hop identity
   m' 2^{d' + 1} = 3^d m + 1: a mantissa return m' = m with 3 | m
   forces 3 | 1. More generally the hop identity mod 3 confines
   tight returns to the two nonzero residue sheets.

## 2. The survivor face

Every mechanism leaves the same face alive: the eps-funded,
aperiodic arrival-mantissa integrality residual — realizations
whose arrival mantissas thread the one eligible residue class at
every depth rung while paying the eps premium. It is priced from
seven directions (the atlas), bounded in rate (THEOREM ND), and,
on tight returns, priced linearly in value (DL+ below the fence),
but not killed. General-cycle closure on the deep top routes
through it — the
[doors/integrality_residual](../../../research/g1_tower/theorem_nd_l380/doors/integrality_residual/_index.md)
door.

## 3. The lens receipt

The +1 enters exactly as eps positivity. Every plus-lane kill in
the atlas carries its sign receipt at the (2, 1) cell — the +1/-1
flip realized at one state: the twin side of the same cell is the
5-cycle (_proof.md sec 8), and the plus side is the strict
inequality 3^d m + 1 > 2^{d+1} m that makes the plus all-tight
inventory empty.

## 4. Realized gap-regime pairs

The backward-CRT construction (the hop telescope solved mod 3^D)
realizes anchor pairs at prescribed deep-anchor / tight-repay /
long-descent words: 33 realized pairs with Dd in {4, ..., 8} in the
source lane — the first realized pairs in the verifier's gap regime
— and later independent verification realized the regime out to
Dd = 12. All satisfy THEOREM ND. Tightest witness: x_0 = 48314527,
anchors s = 0 (depth 5) and q = 19 (depth 1), Dd = 4, O = 15,
E_0 = 0, E_1 = 3, N_2 = 1, A_2 = 8 — exactly LEMMA ND-A's floor
ceil((5*5 - 2)/3) = 8 — with rate margin 861*8 - 285*15 = 2613.
The evidence walks this witness step by step and re-verifies its
full ledger. A violation at this (Dd, A_2) would have needed
E_1 >= 13 with an eps bill above 42 bits (inequality (I) of
_proof.md sec 6) against a supply < 70/3 — the kill visible in vivo.

## 5. Erratum and record-of-record history (standing facts)

- **E1 (display label).** In the source lane's exchange-rate files
  the cumulative eligibility density 2^-247 was labeled "through
  depth 21"; the sum 247 = 4+6+9+14+22+36+59+97 runs through depth
  96, and through depth 21 the correct figure is 55. A display bug
  only — the underlying ladder and every kill stand; repaired
  before any promotion. The evidence re-checks both partial sums.
- **Record-of-record (twin scope).** One source record's
  "twin unconditional" line is superseded by its own derivation
  file (twin proved per-pair Dd <= 2 only), matching the ND
  write-up's twin scope exactly; the derivation is the artifact of
  record. The twin corner stands as
  [doors/twin_dd3_corner](../../../research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner/_index.md).
- **P_up certificate exponent.** The ND-B majorant certificate was
  first frozen as P_up^72 < 2^105, which is too weak for the LP's
  35/3 consumption; the strong form P_up^72 < 2^35 (sharp: > 2^34)
  is true, was repaired in-lane before the mint, and is what
  _proof.md sec 4 consumes. Re-run in the evidence.
- **Crossing-derivation count, honest.** The source page's "three
  independent derivations of the crossing lemma" double-counted:
  two of the three were one argument written twice; the honest
  count is two in-directory routes, three lane-wide. The margin
  identities of the three independent LP assemblies (46/15,
  1378/285, 56498/285 at the worst corner, under different
  substitution ends) all stand — the first two are re-derived
  exactly in the evidence.
