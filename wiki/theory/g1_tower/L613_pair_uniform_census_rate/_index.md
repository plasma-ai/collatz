---
name: theory/g1_tower/L613_pair_uniform_census_rate
desc: |
  L613 (the pair-uniform census and its rate ceiling): ESS
  coefficient-uniformity makes the L612 count orbit- and bank-free
  (at most B_W depths per ordered mantissa pair after W hops; no
  divergence hypothesis), upgrading to a square-root bank-record law
  uniform in window position; SHARP: the Eulerian word saturates the
  pigeonhole — no multiplicity bound forces a faster rate.
  Conditional on the repaired L580(b)/L611/L612 carriers. Prices the
  rank-1 door's supply-lane census currency. Map: T.
tags: []
sources: []
id: L613
statement: |
  THE PAIR-UNIFORM CENSUS AND ITS RATE CEILING. Setting: L379's positive
  shortcut-`T` anchor coordinates (anchors `x = 2^d m - 1`, depth
  `d = v_2(x+1) >= 1`, odd mantissa `m`; consecutive anchors hop by
  THEOREM U) and L580(b)'s `W`-hop endpoint-only bridge identity. Put
  `B_W = exp((6(2W+1))^(3(2W+1)) * (2W+2))` as on L612; `B_1 = exp(4*18^9)`.

  Every count below is stated as an explicit conditional on three cited
  carriers, read live at their rows (standing the ledger's to state),
  never a silent citation: L580(b)'s endpoint-only bridge identity (cited, never
  re-proved here), L611's coefficient-uniform ESS count with its `B_W`
  specialization (as repaired on that row), and L612's fixed-group
  normalization, rank, nondegeneracy transfer, and visit-once assembly
  (as repaired on that row). Conditional on those carriers and nothing
  stronger:

  (a) THE ORBIT-FREE WORD COUNT (no divergence, no orbit hypothesis, no
  bank bound). For every `W >= 1` and EVERY ordered pair `(a,b)` of odd
  positive integers, the number of words
  `z = (d_0,...,d_W, g_0,...,g_{W-1})` in `Z_{>=1}^{2W+1}` SATISFYING
  L580(b)'s bridge identity with `m_0 = a`, `m_W = b` is at most `B_W`.
  Dynamical form: for all odd `a,b >= 1` and all `W >= 1`,

      # {d >= 1 : the W-th anchor successor of 2^d a - 1 has mantissa b}
          <= B_W,

  since distinct `d` give distinct words. In particular, at most
  `exp(4*18^9)` anchor depths at any fixed mantissa hop to any fixed
  mantissa. Summing over the odd `b <= M` gives the VERTICAL-FAMILY form:
  for every odd `a >= 1` and all `M, W >= 1`,

      # {d >= 1 : the W-th anchor successor of 2^d a - 1
                    has mantissa <= M}   <=   ceil(M/2) * B_W,

  i.e. within the vertical family `{2^d a - 1 : d >= 1}` only finitely many
  members land in any fixed bank after `W` hops, with a bound independent
  of `a`.

  (b) THE PAIR-UNIFORM ORBIT CENSUS. On a divergent positive `T`-orbit,
  indexing anchors in all-anchor order with mantissas `m_k`, for every
  `W >= 1` and every ordered pair `(a,b)` of odd positive integers,

      # {k : m_k = a and m_{k+W} = b}  <=  B_W.

  Divergence is consumed at EXACTLY ONE point — L29(i)'s pairwise
  distinctness, which makes occurrences inject into words. L612(a) is (b)
  summed over the `ceil(M/2)^2` pairs with `a,b <= M`; the bank restriction
  there is a summation device, not a hypothesis of the mechanism.

  (c) MANTISSA DIVERSITY, UNIFORM IN WINDOW POSITION. For every `W >= 1`,
  every `N >= 1` and every starting index `t`, the number `D` of distinct
  mantissas among the `N+W` consecutive anchors `m_t, ..., m_{t+N+W-1}`
  satisfies

      N  <=  D^2 * B_W,      hence   D >= sqrt(N / B_1).

  (d) THE WINDOW BANK-RECORD LAW. The mantissas are distinct odd positive
  integers, so every window of `N+1` consecutive anchors contains an anchor
  with

      m  >=  2*ceil(sqrt(N / B_1)) - 1,

  uniformly in the window's starting index; effective, gap-free, and with
  no hypothesis beyond divergence. It is informative only for `N >= B_1`.

  (e) THE RATE CEILING (a sharpness no-go, not a positive result). The
  square root in (c)/(d) is exactly what a multiplicity bound can give. For
  all integers `D,B >= 1` there is a word of length `D^2 B + 1` over an
  alphabet of `D` symbols in which every one of the `D^2` ordered pairs
  occurs exactly `B` times (an Eulerian circuit in the complete directed
  multigraph on `D` vertices, loops included, each edge of multiplicity
  `B`: every vertex has in-degree = out-degree = `D B` and the graph is
  connected). Hence NO argument whose only input is "each ordered mantissa
  pair recurs at most `B_1` times" can force a bank record growing faster
  than `2*sqrt(N/B_1)`. The onset/rarity half of the ceiling is scoped to
  the FINITE EXTREMAL OBJECT: the finite word may be rotated freely, so
  within it the pair-multiplicity hypothesis pins no ordinal position, and
  its symbol multiplicities are near-equal — the circuit's shared
  first-and-last symbol occurs `D B + 1` times and every other symbol
  exactly `D B` times; exact equality is impossible for `D > 1`, the
  length `D^2 B + 1` being `1 mod D` — so within it the hypothesis
  forces no symbol to be rare. No infinite-sequence onset or
  rarity no-go is asserted: no infinite word over `D` symbols obeys a
  finite global cap on every ordered pair (some pair type recurs
  infinitely often), so the rotated finite word is not a model of an
  infinite-sequence premise, and the infinite-sequence versions are not
  claimed here.

  (f) THE PRICE, STATED LOUD. `log B_1 = 4*18^9 = 793437161472`, so
  `log_2 B_1 = 1.144688e12`. Display (d) forces a mantissa exceeding `M`
  exactly when `ceil(sqrt(N/B_1)) >= floor((M+1)/2) + 1`, equivalently
  `N/B_1 > floor((M+1)/2)^2`, i.e.
  `log_2 N > log_2 B_1 + 2*log_2 floor((M+1)/2)`: for odd `M` this is
  the threshold `N/B_1 > ((M+1)/2)^2` (the equality point is
  unattainable, `B_1` being irrational), while for even `M = 2h` the
  exact condition is `N/B_1 > h^2` — strictly below `((M+1)/2)^2`, which
  is sufficient but not necessary there. Across the whole inventory
  `M in {3, 31, 10^3, 10^6, 10^12}` all five thresholds agree to
  six significant figures. This currency charges one astronomical entry fee
  and then scales in the bank almost for free.

  SCOPE, STATED LOUD. Counts and rates only: no height, no location, no
  onset, no moving bank, no pd-substream transfer, no recurrence forcing.
  (e) is a statement about what THIS currency cannot buy and must never be
  read as a limitation on any other. [map: T]
status: proved
tier: 0
depends_on: [L29, L379, L580, L611, L612]
created: 2026-07-30T08:07:16Z
updated: 2026-10-07T19:56:52Z
---

# theory/g1_tower/L613_pair_uniform_census_rate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L613_pair_uniform_census_rate/_proof|_proof]]: Coefficient-uniformity deletes the bank hypothesis and L580's
nondegeneracy argument deletes the orbit hypothesis, leaving an
unconditional word count; divergence re-enters at exactly one step; the
bounded-multiplicity pigeonhole gives the diversity and bank-record
rates; an Eulerian circuit saturates the pigeonhole and caps the rate.

[[theory/g1_tower/L613_pair_uniform_census_rate/evidence/_index|evidence/]]: Exact checks for the pair-uniform census and its rate ceiling: the ESS
tuple ignores the endpoint mantissas, the orbit-free word count with its
realized dynamical counts, nondegeneracy over identity-satisfying words,
the refutation control showing the bridge identity is load-bearing, the
diversity pigeonhole on real windows, the record inequality, and the
Eulerian extremal word that saturates the pigeonhole.

***

**Dependency roles.** The setting uses
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s positive
shortcut-`T` anchor coordinates.

## Significance

L612 counts low-bank pairs on divergent orbits. This row observes that the
count was about neither low banks nor divergence.

Coefficient-uniformity — the single feature of ESS that
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] was imported
for — makes the per-pair bound `B_W` independent of the mantissas, and
L580's nondegeneracy argument needs only that the word satisfies the
identity, never that it came from an orbit. So (a) is an unconditional
arithmetic statement about the anchor map: **at most `exp(4*18^9)` depths
at a given mantissa land on a given mantissa after `W` hops.** Divergence
re-enters only in (b), at one step, to make occurrences inject into words.

Reading (b) as a bounded-multiplicity law on the mantissa sequence turns
the census from demand-side currency into a **supply-side rate**: (d) lower
bounds how large the bank must get, uniformly in window position, with an
explicit constant.

Positioning against the nearest standing rows, stated so the row cannot
read as a rediscovery:

- [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](a) gives
  `limsup_r m_r = infinity` with no rate and no effectivity, and its
  per-pair finiteness is qualitative.
- [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](v) already
  carries a square-root bank law of the same `2*ceil(.) - 1` shape, and
  its windowed exclusion (iii) already uses the same `ceil(M/2)^2`
  inventory pigeonhole. L579(v) is in different variables — it bounds the
  bank below through `ceil(B/2) >= sqrt(d/(alpha G))(1+o(1))`, i.e.
  `B >= 2*sqrt(d/(alpha G))(1+o(1)) - 1`, in terms of the stretch's FIRST
  DEPTH `d`, only on inventories where its `d*` term dominates, requires
  the stretch to be gap-bounded by `G`, and carries an inventory-scoped
  `o(1)`. (c)/(d) here are in WINDOW LENGTH, are
  gap-free, are uniform in the starting index, and carry no `o(1)`.
  Neither implies the other; the shared square root and the shared
  `|S|^2` pigeonhole are noted as lineage, not as novelty.
- [[theory/g1_tower/L598_nonincreasing_bank_trio/_index|L598]]'s supply fact (the
  bank rises infinitely often) is qualitative in the same variables; (d)
  is the explicit window-record rate on the same supply side.

## The rate ceiling and what it means for the rank-1 door

(e) is the useful half for
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|the
rank-1 door]]. The door's surviving supply channel is single-sided and the
named missing object is a FREQUENCY law
([[research/spine_potential/g1_tower_kill_l527/leads/single_sided_supply_channel/_index|the
single-sided supply-channel lead]] §5.1). This row measures exactly how
much frequency the census can supply, and the answer is: a square-root
bank-record rate and nothing more, because the multiplicity bound is
combinatorially saturated by (e)'s extremal word. Three consequences, all
negative and all worth having:

1. Any door-side composition needing the bank record to grow faster than
   `sqrt(N)`, or needing an effective onset index, cannot be financed by
   this census — not because a derivation is missing but because the input
   does not contain it.
2. The census bounds the number of low landings in a window from ABOVE
   (L612(b)), which is the wrong direction for §5.1's accumulation: that
   composition wants many expensive low landings and the census says there
   are few. Recorded as a fact about the currency, not as a verdict on
   §5.1, which remains open in other currencies.
3. The single-sided channel is untouched by (a)/(b): the per-pair bound is
   uniform in `(a,b)`, but a low landing from a high source ranges over
   infinitely many source mantissas, so summation gives nothing. This is
   the precise reason the census cannot see the surviving channel, and it
   is a property of the summation, not of the bound.

## Obstruction-class clearance

(a) is unconditional arithmetic and makes no orbit claim, so the
obstruction class does not apply to it. (b)–(d) are orbit statements: their
window displays are not finite-window positional laws, because the constant
`B_1` is a whole-orbit count consuming the infinite tail through [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i) and
no bounded window of tape determines it. So
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] does not fence them,
on exactly the grounds L612 records. Nothing here is a positional bar, a
coset cost, a cylinder-equidistribution claim, or a corridor allowance.

## Import and dependency disclosures

L611 supplies the ESS theorem and its coefficient-uniformity; [[theory/g1_tower/L612_low_low_hop_census/_index|L612]] supplies
the normalization, the fixed rank-`2W+1` group, the nondegeneracy transfer
and the visit-once assembly. Both edges, with L580(b)'s bridge identity,
are explicit conditionals of the statement, never silent citations: all
three carriers are read live at their rows — their standing the ledger's
to state — and consumed as repaired there; nothing here stands higher
than its carriers. L580's import scope stays
as its card states it — qualitative, ineffective finiteness — and no count
clause is taken from it; the bridge identity alone is the cited
mathematics. Where L591's card is used as a discipline model
upstream, its refuted-as-stated adjudication rides that citation.

## Novelty embargo

No novelty is claimed. Bounded-multiplicity pigeonholes and Eulerian
saturation are classical, the `|S|^2` inventory pigeonhole is already
L579's, and the fleet-wide Steiner/Simons–de Weger prior-art sweep remains
owed. The statement records only the corpus-side composition and its proved
scope.

## How to verify

From the repository root:

```sh
python3 wiki/theory/g1_tower/L613_pair_uniform_census_rate/evidence/main.py \
  --root "$PWD"
```

## Current standing

Proved as repaired, tier 0 — the statement above is the repaired
statement; the refuted verdict attaches to the pre-repair statement only.
The batch dependency-ordered verification pass of record (frozen on
2026-07-30) adjudicated the pinned card refuted-as-stated, graded and
accepted in the commissioning chain, not by the author, on four
surfaces, each repaired per the quoted shape. (1) Clause (f)'s
even-`M` threshold, quoted: "The
record display in (d) exceeds M exactly when 2⌈√(N/B_1)⌉−1 > 2h,
equivalently √(N/B_1) > h", so the printed threshold "is exact for odd M
(up to the immaterial unattainable equality) but only sufficient for
even M; 'only once' and 'i.e. as soon as' are false" — clause (f) and
the proof now state the exact `N/B_1 > floor((M+1)/2)^2` condition.
(2) The Eulerian scope, quoted: "rotation of the finite word is not
itself a model of the infinite-sequence premise and does not prove the
stated onset and rarity conclusions" — (e)'s onset/rarity half is now
scoped to the finite extremal object, at exactly the strength the pass
left standing; the proof's `W = 1` specialization also carries the
pass's named missing move, quoted: "apply the W=1 bound to the first
N+1 anchors inside the stated N+W window". (3) The evidence notes,
quoted: "Fresh output contains fourteen, not thirteen, PASS rows, and
the driver is not wholly exact: its price leg uses binary floating
math.log(2) and math.log2" — the note now says fourteen and names the
float-priced display, the decimal statement carried by the
rational-enclosure keeper leg; and the decorative
`Cp_vertical_family_low_landings_are_few` check, which "still passes
when every sampled depth is declared a low landing", now gates the
realized count itself, so an all-depths-low input fails. (4) The
L580(b)/L611/L612 edges are restated as explicit conditionals of the
statement. The pass's surviving list, quoted: "Conditional on repaired,
passing L580(b), L611, and L612 carriers, the orbit-free pair count,
vertical-family bound, orbit census, diversity inequality,
window-record law, finite Eulerian sharpness construction, and
square-root ceiling survived the strongest attacks. The no-go's stated
restriction to pair-multiplicity currency also survived; no ceiling on
richer mechanisms was claimed." The pass's keeper harness is adopted
under `evidence/verify/` (structurally disjoint: FKM Lyndon
concatenation, valuation left-inverse rank, algebraic anchor
generation, rational log-2 enclosure, fresh-symbol infinite extensions;
six named failing inputs). The row stays proved, tier 0, as repaired;
the batch post-repair pass over L591 and L610–L613 ran (L611's card
records it, with this row in its list, and its verdict on L611), and
this card has described its verdict on this row as refuted-as-stated on
card surfaces with the mathematics surviving, but no record of that
verdict is retained on this card or under `evidence/`, so it confers
nothing here and a post-repair re-verification of this row remains
open (sentence corrected 2026-10-07). The author's own statement-fidelity
pass: every quantifier, hypothesis, and constant in the repaired
statement traced to its proof or evidence line; no orphan claims.

## Roadmap

- [x] Orbit-freeness and bank-freeness of the count, the place where
  divergence actually enters, the diversity pigeonhole, the record law,
  the sharpness construction, and the price display.
- [x] Statement repair per the batch verification verdict (by the owner):
  the exact even-`M` threshold in (f); (e)'s onset/rarity half scoped to
  the finite extremal object; the evidence notes corrected (fourteen
  checks, float-priced display named) and the vertical-family check
  given a genuine gate; the three carrier edges restated as explicit
  conditionals; the pass's keeper harness adopted under
  evidence/verify/.
- [ ] The batch post-repair re-verification of the repaired row,
  jointly with L611/L612.
- [ ] The frequency law for single-sided low landings, which this row
  shows the census cannot supply; the whole display currency is closed by
  [[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]] — the
  surviving address is the integrality of the word's 2-adic seed.

**Next:**

1. The re-verification pass on the repaired row (batched with the
   batch's repaired rows: L610, L611, L612, and L591's repaired
   clauses) — this row is worthless if L611 or L612 fails.
2. Take (e) to the door as a currency price, and look for the frequency law
   in a currency that is not a multiplicity bound.
