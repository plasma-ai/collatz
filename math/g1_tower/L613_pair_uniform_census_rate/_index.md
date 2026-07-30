---
name: g1_tower/L613_pair_uniform_census_rate
desc: |
  L613 (the pair-uniform census and its rate ceiling): ESS
  coefficient-uniformity makes the L612 count orbit-free and bank-free —
  for every ordered mantissa pair, at most B_W depths land on it after W
  hops, with no divergence hypothesis at all — which upgrades to an
  explicit square-root bank-record law uniform in window position, and
  which is SHARP: no multiplicity bound can force a faster rate. Prices
  the census currency for the rank-1 door's supply lane. Map: T.
tags: []
sources: []
id: L613
statement: |
  THE PAIR-UNIFORM CENSUS AND ITS RATE CEILING. Setting: L379's positive
  shortcut-`T` anchor coordinates (anchors `x = 2^d m - 1`, depth
  `d = v_2(x+1) >= 1`, odd mantissa `m`; consecutive anchors hop by
  THEOREM U) and L580(b)'s `W`-hop endpoint-only bridge identity. Put
  `B_W = exp((6(2W+1))^(3(2W+1)) * (2W+2))` as on L612; `B_1 = exp(4*18^9)`.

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
  than `2*sqrt(N/B_1)`; and since the extremal word may be rotated freely,
  none can produce an onset index or force any mantissa to be rare.

  (f) THE PRICE, STATED LOUD. `log B_1 = 4*18^9 = 793437161472`, so
  `log_2 B_1 = 1.144688e12`. Display (d) forces a mantissa exceeding `M`
  only once `log_2 N >= log_2 B_1 + 2*log_2((M+1)/2)`. Across the whole
  inventory `M in {3, 31, 10^3, 10^6, 10^12}` all five thresholds agree to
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
updated: 2026-07-30T11:04:09Z
---

# g1_tower/L613_pair_uniform_census_rate

[[g1_tower/_index|..]]

[[g1_tower/L613_pair_uniform_census_rate/_proof|_proof]]: Coefficient-uniformity deletes the bank hypothesis and L580's
nondegeneracy argument deletes the orbit hypothesis, leaving an
unconditional word count; divergence re-enters at exactly one step; the
bounded-multiplicity pigeonhole gives the diversity and bank-record
rates; an Eulerian circuit saturates the pigeonhole and caps the rate.

[[g1_tower/L613_pair_uniform_census_rate/evidence/_index|evidence/]]: Exact checks for the pair-uniform census and its rate ceiling: the ESS
tuple ignores the endpoint mantissas, the orbit-free word count with its
realized dynamical counts, nondegeneracy over identity-satisfying words,
the refutation control showing the bridge identity is load-bearing, the
diversity pigeonhole on real windows, the record inequality, and the
Eulerian extremal word that saturates the pigeonhole.

***

## Significance

L612 counts low-bank pairs on divergent orbits. This row observes that the
count was about neither low banks nor divergence.

Coefficient-uniformity — the single feature of ESS that
[[g1_tower/L611_ess_uniform_count_import_row/_index|L611]] was imported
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

- [[g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](a) gives
  `limsup_r m_r = infinity` with no rate and no effectivity, and its
  per-pair finiteness is qualitative.
- [[g1_tower/L579_bounded_recycling_exclusion/_index|L579]](v) already
  carries a square-root bank law with the same constant 2, and its
  windowed exclusion (iii) already uses the same `ceil(M/2)^2` inventory
  pigeonhole. L579(v) is in different variables — it bounds the bank below
  by `2*sqrt(d/(alpha G))(1+o(1))` in terms of the stretch's FIRST DEPTH
  `d`, requires the stretch to be gap-bounded by `G`, and carries an
  inventory-scoped `o(1)`. (c)/(d) here are in WINDOW LENGTH, are
  gap-free, are uniform in the starting index, and carry no `o(1)`.
  Neither implies the other; the shared square root and the shared
  `|S|^2` pigeonhole are noted as lineage, not as novelty.
- [[g1_tower/L598_nonincreasing_bank_trio/_index|L598]]'s supply fact (the
  bank rises infinitely often) is qualitative in the same variables; (d)
  is the explicit window-record rate on the same supply side.

## The rate ceiling and what it means for the rank-1 door

(e) is the useful half for
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|the
rank-1 door]]. The door's surviving supply channel is single-sided and the
named missing object is a FREQUENCY law
([[spine_potential/L527_g1_tower_kill/leads/single_sided_supply_channel/_index|the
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
`B_1` is a whole-orbit count consuming the infinite tail through L29(i) and
no bounded window of tape determines it. So
[[g1_tower/L600_post_tape_universality/_index|L600]] does not fence them,
on exactly the grounds L612 records. Nothing here is a positional bar, a
coset cost, a cylinder-equidistribution claim, or a corridor allowance.

## Import and dependency disclosures

L611 supplies the ESS theorem and its coefficient-uniformity; L612 supplies
the normalization, the fixed rank-`2W+1` group, the nondegeneracy transfer
and the visit-once assembly. Both are tier 0 and both await independent
fresh-context audit; nothing here stands higher. L580's import scope stays
as its card states it — qualitative, ineffective finiteness — and no count
clause is taken from it. Where L591's card is used as a discipline model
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
python3 math/g1_tower/L613_pair_uniform_census_rate/evidence/main.py \
  --root "$PWD"
```

## Current standing

Proved, tier 0 — author-recorded, standing on two tier-0 rows that are
themselves at candidate-proof rung. The finite seams are checked; the
imported theorem is consumed as published.

## Roadmap

- [x] Orbit-freeness and bank-freeness of the count, the place where
  divergence actually enters, the diversity pigeonhole, the record law,
  the sharpness construction, and the price display.
- [ ] Independent fresh-context verification, jointly with L611/L612.
- [ ] The frequency law for single-sided low landings, which this row
  shows the census cannot supply; the whole display currency is closed by
  [[g1_tower/L614_supply_side_positional_saturation/_index|L614]] — the
  surviving address is the integrality of the word's 2-adic seed.

**Next:**

1. Audit jointly with L611/L612 — this row is worthless if either fails.
2. Take (e) to the door as a currency price, and look for the frequency law
   in a currency that is not a multiplicity bound.
