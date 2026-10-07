---
name: research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality
desc: |
  One object for both horns: THEOREM U's g ≡ 1 face is L561(e) with
  orbit slots (two-sign form), so the G1 demand stream and the
  coset-minimum chapter sample ONE object rep_M(u·s^{−j}) with shared
  extremal realizers; one mint — bad-set law, proper-segment floor,
  cross-block rigidity — is the single remaining new-mathematics
  slot for both. Serves g1. Posed: the duality lemma, the import
  row, then the exact bad-set go/no-go.
tags: []
sources: []
status: open
created: 2026-07-29T20:35:00Z
updated: 2026-10-07T20:38:48Z
---

# research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/evidence/_index|evidence/]]: The First-probe driver: exact canonical bad-set profiles at
M = 3^6..3^16 and at the period-1705 S-unit rung, the head checks
(torsion realizer 4 at j = period-1; pole 1 at offset 370), the exact
3^n-face counting law, the polynomial break, and the honest UNDEFINED
on the incidence subtest (four contract slots missing on the route).

***

The duality lemma is minted as
[[theory/g1_tower/L596_coset_minimum_duality_lemma/_index|L596]] (tier 0).

**Status: open route (tier-0 throughout; a reformulation entry — every
implication direction below is stated with what its bridge requires,
and an unproved bridge is a standing obligation, never an
assumption). Serves gap g1 of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|the
map of record]] as its arithmetic leg.**

## The duality (exact; the mint-seed)

THEOREM U at gap 1 reads `m'·2^{d'+1} = 3^d·m + 1`
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1);
[[theory/g2_divergence/L561_coset_segment_dichotomy/_index|L561]](e) (tier 0;
as of 2026-09-18 it read tier 1) reads `2^e·M_n(k) = 1 + 3^n·t`. These are
the SAME integer identity with slots renamed,
`(e, n, M, t) ↔ (d'+1, d, m', m)`: the current mantissa is a
representative of the address `(−, −d)` mod `2^{d'+1}`, and the next
mantissa is a representative of `2^{−(d'+1)}` at conductor `3^d`:
exactly `m' = r + q·3^d` with `r` the least positive representative and
`q ≥ 0`, so `m' = r` iff `m' < 3^d` — the floor of
[[research/g1_tower/shared_break_ledger_l428/leads/least_representative_floors/_index|the
least-representative lead]], whose converse is tautologically true in this
form. Two-sign completeness on the real stream, both next-modulus
exclusions printed (a bare congruence means valuation at least the
displayed level): the plus-side event `m ≡ +3^{−d} (mod 2^g)` together
with `m ≢ +3^{−d} (mod 2^{g+1})` is exactly the gap `g`, and at a gap-1
hop the minus-side event `m ≡ −3^{−d} (mod 2^{d'+1})` together with
`m ≢ −3^{−d} (mod 2^{d'+2})` is exactly the `g ≡ 1` depth demand at
target depth `d'` — deep demands and deep gaps are the two signs of one
address family, so the two cells of L579's surviving face are one object.
Shared-realizer exhibit (the weave made an integer):
`2^13·59 = 3^6·663 + 1` is simultaneously the kernel-side
proper-segment minimum event `M_6(4) = 59`, the G1-side windowed
least-representative event `R2(6,1,12) = 663`, and a realized THEOREM U
hop `(6, 663, 1, 12, 59)`; a second instance at scale is
`2^28·1768513 = 3^16·11028287 + 1` with `M_16(9) = 1768513` the minimum
of `M_16` on the segment `7 ≤ j ≤ 9` only (not over `0 ≤ j ≤ 9`, where
`M_16(6) = 1497515` is smaller).

## What does NOT transport (the walls that shape the mint)

Raw direction "proved coset-minimum floor ⟹ demand rate law" DIES at
conductor transport: the S-unit floors live at `|2^A − 3^K|`, the G1
demands at prime powers, and
[[theory/g2_divergence/L557_any_defect_pointwise_identity/_index|L557]](c) (tier 0;
as of 2026-09-18 it read tier 1) walls the family crossing — the
two-prime coset minimum operates within one conductor, never across
families. Raw converse dies on disjoint quantifier domains
(orbit-conditional windows vs all-window conductor arithmetic). The
surviving object is a common core ranging over the conductor CLASS —
three faces, never transported across them: `2^K` with `s = 3` (this
claim's face), `3^n` with `s = 8` (the kernel stratum,
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] f = 1), and
the S-unit rungs with `s = 2`
([[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]).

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
   the fetched literature sweep — a sweep fact only, NOT a novelty claim:
   S-unit-scope novelty language rides the standing embargo until the
   BLOCKING primary-source pass lands (L580/R2 scope); below the ladder
   exponents' own scale the rigidity is exact congruence arithmetic
   already (address(2^a − 3^c) = (−, c) at every scale `<= a`,
   correction exactly at scale a), so the clause's genuine content is
   the beyond-scale tail — values of 2-adic logs of S-unit ratios.

Bridge ladder, in order, each priced: the duality lemma above
(claim-sized; harness = the realized hops and the two-sign stream
checks); the linear-forms import row (shared gate with
[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|the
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

## Published perimeter (the divergent-side sweep record)

A four-clause sweep (whole-ladder scope; object-not-id; the standing
coordinate substitutions; both clocks) of the sampled object and the
duality against the published literature, sources fetched and hashed,
both parts of Lagarias's annotated bibliography (arXiv:math/0309224,
arXiv:math/0608208) grepped in full text:

- The sampled coset-minimum stream itself (least representatives of
  `±3^{-j}` cosets mod `2^K`, `j` varying; windowed minima): not found
  as theorem, conjecture, or computation. Its full-period, diagonal,
  and per-point shadows are published in five separate literatures —
  the full-period digit structure (López–Stoll 2012, Integers 12 #A28;
  Rowland 2010; the Stoneham/Korobov normality line), the diagonal
  samples (OEIS A002380 with the Pillai 1936 lineage; the kernel-face
  mirror A283754), the per-point floor (Bugeaud–Laurent 1996 / Yu via
  de Weger's Lemma 2.6 — clause 2's own import, degenerate at sampler
  torsion exactly as priced above), full-period equidistribution
  pressure (the Korobov/Konyagin–Shparlinski class; the tract's
  machinery covers `2^K` with `g = 3` of maximal order `2^{K-2}` —
  transport note), and two-base digit repulsion (Senge–Straus; Stewart
  1980). OEIS value searches for the three natural `2^K`-face streams
  return no matches; Coons–Winning 2015 print, of the bare
  bi-periodicity observation, that it is "one of the few existing
  structural results concerning the modular distribution of the powers
  of a primitive root."
- The two-sign form is partially published in digit coordinates only:
  López–Stoll Theorem 3(4) prints the complementary-halves law
  `x_{i+ℓ_k/2} + x_i = 1` for the binary period of `1/3^k` (the ± pair
  as digit negation, forced by `2^{ℓ_k/2} ≡ −1 mod 3^k`). As coset
  events of one orbit stream: not found.
- The proper-segment coset-minimum floor: not found in windowed form
  anywhere swept; the only published floors are the per-point cap and
  Stewart's doubly-logarithmic repulsion.
- The duality identification itself (the G1 demand stream as the
  sampled coset-minimum stream with shared extremal realizers): not
  found. Closest relatives: Colussi 2011 (with Hew 2016, Stérin 2020)
  identify trajectory words with concatenations of contiguous extracts
  of the binary repetends of `1/3^h` — the identification half, with no
  minima, no signs, no slots; Tao 2019's Syracuse random variables give
  the moving-coset distribution mod `3^n`, measure-only.
- Adaptive/self-tuning/moving-target phrasing is absent from both
  bibliography parts (zero occurrences of the phrase family).
- The S-unit reverse citation graph closes the perimeter's remaining
  flank: across 1,684 citing-work records of the Evertse 1984 /
  Evertse–Schlickewei–Schmidt 2002 finiteness constellation (three
  independent indexes — OpenAlex, Semantic Scholar, zbMATH Open; Google
  Scholar and MathSciNet unreachable, recorded), the only
  dlog/coset-adjacent citers are full-period or short-interval
  multiplicative-congruence items of the Shparlinski class — none
  samples along an orbit, none prices least representatives, none is
  3x+1-adjacent. No divergent-side S-unit statement exists that could
  transport onto the duality's orbit-conditional windows.

Boundary condition this perimeter supplies to clause 1: López–Stoll's
full-period window census (every length-m factor of the period of
`±1/3^k` occurs, absolute frequency deviation `≤ 2`, plus the parity
dictionary `x_i = (2^i mod 3^k) mod 2`) is the full-period half of the
bad-set law — so the mint's unpublished residue is exactly the
j-sampled, conductor-moving window and nothing else. The first probe
below therefore gains a rider: compute the López–Stoll offset census at
matched scales beside `Bad_M(H)` and compare the j-sampled bad set
against the full-period near-uniform density restricted to the sampled
offsets — agreement calibrates clause 3's no-resonance statement
against a published constant-2 census; deviation localizes the one
remaining piece of new mathematics. Nearest secondary spur: Nathanson
heights (a published minimum-over-a-multiplicative-orbit functional;
Nathanson, Huicochea) merit one spot-check for segment-minimum
techniques at prime-power conductors before further clause-1 work.

## First probe (go/no-go, script-sized)

Compute `Bad_M(H)` exactly at `M = 3^6..3^16` and at the S-unit rung of
period 1705 (pole at offset 370), then run the three witness-window
sanity schedules and the eight certified rung pairs against the
computed sets: any incidence kills the fixed-V form where it stands and
localizes the failure; clean sheets fix clause 3's exact avoidance
statement before further development.

**Probe verdict: NO-GO on clause 1, class-wide.** The probe ran
([[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/evidence/_index|evidence]]).
`Bad_M(H)` was computed exactly at `M = 3^6 … 3^16` and at the S-unit rung
of period 1705, one byte per offset recording `ceil(log_2 rho(j))`, which
determines every `Bad_M(H)` at integer `H`. The two expected heads
reproduce: the torsion realizer with constant value 4 sits uniquely at
`j = P_n − 1` on every 3-power face, and the pole with value 1 sits
uniquely at offset 370 modulo 7153 (certified directly by
`2^370 ≡ 13 mod 7153`). Clause 1's bad-set law is nevertheless **false,
and false in kind rather than in calibration.**

On the `3^n` face the sampled set is exactly computable. LTE gives
`ord_{3^n}(8) = 2·3^{n−2}`, so `⟨8⟩` is the index-3 subgroup of
`(Z/3^n)^*`, which is exactly `{r : r ≡ ±1 mod 9}`; hence `2^{−1}⟨8⟩` is
exactly `{r : r ≡ 4, 5 mod 9}`, independent of `n`. Therefore, for every
`n >= 2` and every `H` with `2^H < 3^n`,

    |Bad_{3^n}(H)| = floor((2^H+5)/9) + floor((2^H+4)/9),

exactly — verified against the computed profiles at all 198 in-range rows,
and independently by direct residue counting. The cardinality is `Θ(2^H)`,
so no slots `c_0, p` make `|Bad_M(H)| <= c_0 H^p` true uniformly over the
conductor class: at `c_0 = 10^6, p = 10` it already fails at `H = 87`, and
any slots fail the same way.

The same failure holds on the S-unit face the route singles out, for the
same structural reason. `rho_{M,s,u}(j) = rep_M(u s^{−j})` is a bijection
from `[0, ord_M(s))` onto the coset `u⟨s⟩ ⊆ (Z/M)^*`, so `|Bad_M(H)|`
counts integers up to `2^H` lying in a union of residue classes; it can be
polynomial in `H` only if that coset is vanishingly sparse in the initial
segment. On this class the index is small — 3 on the `3^n` face, and 4 at
the 7153 rung (`7153 = 23·311`, `phi = 6820 = 4·1705`) — and the computed
S-unit table shows `|Bad(H)|/2^H` settling on `0.241` by `H = 12`, the
index-4 density. Clause 1 conflates "the least representatives are
arithmetically structured heads" (true: the minimum is a genuine pole with
S-unit meaning) with "few addresses have small representatives" (false:
`Θ(2^H)` of them do, at every conductor of the class). **Re-slotting
`c_0, p` cannot repair clause 1; the counting mechanism has to be
replaced, or the height normalization changed.**

**Clause 3's incidence subtest did not run, and could not.** The
First-probe contract as written omits four slots the predicate needs: the
threshold `H` (or the fixed `V`), a coset-address sequence for each of the
three named schedules, the queried offset/window and conductor face for
each of the eight certified rung pairs, and the quantifier saying whether
avoidance is pointwise, windowed, or eventual. The eight rung pairs were
reconstructed and are all unimodular, and the three schedules were
located, but with those slots empty there is no incidence predicate to
test. This is an interface defect on the route, **not** a counterexample
to a later fully quantified fixed-`V` avoidance statement — that statement
remains untested, and testing it needs the contract completed first.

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

## Standing

**A reformulation entry on L428's ladder, author-recorded.** The
duality identity (THEOREM U at `g = 1` against L561(e), the same
integer identity under the stated slot renaming), both shared-realizer
exhibits (`2^13·59 = 3^6·663 + 1`; `2^28·1768513 = 3^16·11028287 + 1`),
and two-sign completeness were each machine-walked and hold. On
2026-10-07 the duality section was brought to L596's repaired statement:
the floor form `m' = r + q·3^d` with its genuine iff in place of "its
iff-form false", both next-modulus exclusions in the two-sign sentences,
and the segment `7 ≤ j ≤ 9` for the large exhibit. Clause 3
withholds S-unit-scope novelty language until the primary-source pass
lands. The duality lemma is minted as L596; the linear-forms import
row is L591. The mint shrinks g1 to burst-gap + composition and closes
nothing — that qualification is load-bearing. The go/no-go probe
(`Bad_M(H)` at `M = 3^6..3^16`) has run; its NO-GO verdict on clause 1
is recorded above.
