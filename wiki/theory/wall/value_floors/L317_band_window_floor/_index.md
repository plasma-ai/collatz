---
name: theory/wall/value_floors/L317_band_window_floor
desc: |
  L317 (band window floor): every +1 INTO-1 chain of r odd steps in
  the band 2^E <= 2^B 3^r (r >= B+1 >= 2) has rho >= bar_3(r) +
  2^B(3^(r-B) - 2^(r-B)) -- above the blind bar by 3^r(2/3)^B - 2^r.
  Sharp at B = 1; one-sided (the 3n-1 diagonal is in-band at rho =
  bar exactly, failing by the full premium at every r >= B+1);
  per fixed B the in-band population is finite in r (B = 1..5,
  r >= B + 1: 1, 2, 5, 13, 28 chains). Proved; map: Syracuse form
  of C and its 3n-1 twin.
tags: []
sources: []
id: L317
statement: |
  Notation as in L316 (the shared tools package fixes the map
  definitions): full-extraction odd chains under
  v -> (3v + c)/2^{v_2(3v + c)}, c in {+1, -1}; a chain of r odd
  steps from odd v_0 >= 1 has letter sums E_j, E = E_r, chain
  quantity rho = sum_{j=0}^{r-1} 3^{r-1-j} 2^{E_j}, and satisfies
  the INTO-1 (v_r = 1) margin identity 2^E - 3^r v_0 = c rho;
  bar_3(k) = 3^k - 2^k. The band at width B is the profile set
  2^E <= 2^B 3^r.
  (i) LEMMA W2 (oriented positivity cap, +1 only): every +1 INTO-1
  chain with profile (r, E) satisfies 3^r (v_0 + 1) <= 2^E + 2^r,
  and Cell_+(r, E) nonempty forces 2^E >= 2 * 3^r - 2^r. On 3n-1
  both displays fail at every r >= 2: the diagonal chain from the
  pole v_0 = 1 (word 1^r, E = r, rho = bar_3(r)) violates them.
  (ii) BAND WINDOW FLOOR: for integers r >= B + 1 >= 2, every +1
  INTO-1 chain in the band 2^E <= 2^B 3^r satisfies
  rho >= bar_3(r) + 2^B (3^(r-B) - 2^(r-B)) = bar_3(r) +
  2^B bar_3(r - B), strictly above the blind bar by
  2^B bar_3(r - B) = 3^r (2/3)^B - 2^r.
  (iii) SHARP AT B = 1: the chain 1 -> 1 (r = 2, word (2, 2),
  2^E = 16 <= 2 * 3^2, rho = 7 = bar_3(2) + 2 bar_3(1)) attains the
  floor exactly.
  (iv) ONE-SIDED: on 3n-1 the diagonal chain from v_0 = 1 is
  in-band for every B >= 0 (2^r <= 2^B 3^r) with rho = bar_3(r)
  exactly -- below the floor by the full premium at every
  r >= B + 1. The sign content is the margin's orientation: at
  c = +1 the margin equals +rho > 0 and caps v_0 by the profile;
  at c = -1 it equals -rho < 0 and the pole v_0 = 1 carries
  infinite germ at zero cost.
  (v) FINITE POPULATION: per fixed B the set of +1 in-band INTO-1
  chains (over all r >= B + 1) is finite; the complete populations
  for B = 1..5 are 1, 2, 5, 13, 28 chains, with last populated
  r = 2, 4, 7, 9, 12 respectively. Beyond the populated (B, r)
  cells the floor holds vacuously: the premium's divergence in r
  at fixed B runs over finitely many inhabited cells, and the
  theorem exhibits no realized chains of unbounded premium --
  consumers must read it as a germ-read mechanism, not as a
  realized unbounded family.
status: proved
tier: 0
depends_on: [L316]
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:39:10Z
---

# theory/wall/value_floors/L317_band_window_floor

[[theory/wall/value_floors/_index|..]]

[[theory/wall/value_floors/L317_band_window_floor/_proof|_proof]]: Proof of L317 (band window floor): Lemma W2 from the INTO-1
margin identity plus the blind bar; the floor by composing W2's
in-band germ cap d <= B with L316's premium and its monotonicity;
the twin failure on the diagonal witness; the finite per-width
population by the band-exit argument at the root loop.

[[theory/wall/value_floors/L317_band_window_floor/evidence/_index|evidence/]]: Machine evidence for L317: Lemma W2 and its twin failure on
word-complete cells (446 members), the complete per-width
populations 1, 2, 5, 13, 28 with band-exit certificates, the
floor and caps on every in-band member, the B = 1 sharpness walk,
the diagonal full-premium violations, and the attainment-dodge
arithmetic. Quick ~1 s, full ~1 s; exit 0 = green.

***

**Significance.** The admitted value-reading object of the wall's
floors lane. Bounded-modulus value floors -- bounds of the shape
f(v_0 mod 2^s 3^u) -- cannot separate the signs, and the demand left
standing by their failure was a floor reading unbounded +1-shift
germ data. This page is that object: the composition of the entry
premium of
[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316]] with an
orientation cap (Lemma W2) that exists only on the +1 side. The
mechanism is unbounded-modulus by construction -- the germ
d = v_2(v_0 + 1) factors through no bounded residue data -- and the
sign split is exact: the twin fails the floor by the full premium at
every eligible r, on the same diagonal witness, at every band width.
At fixed (r, E) the residue bookkeeping rho == 2^E (mod 3^r)
localizes rho to one class with no above-bar floor; the band floor
is value content (v_0's size via W2, its germ via L316), not residue
content.

**Conventions.** Notation and map convention as on
[[theory/wall/value_floors/L316_entry_germ_margin_law/_index|L316]]:
full-extraction odd chains, both signs fixed by the shared tools
package. The band at width B is a constraint on the profile (r, E)
only; W2 converts it into the value cap v_0 + 1 <= 2^B, and the germ
cap d <= B follows since 2^d <= v_0 + 1. Cell_+(r, E) and
mu_+(r, E) as on L316.

**Scope.** A floor on INTO-1 chains, not a decrease certificate: divergent
orbits have no INTO-1 windows, so nothing here charges a divergence ledger
directly. The population clause (v) is the consumption fence -- the in-band
world is finite per width, so any argument spending "unboundedly many realized
in-band chains of growing premium" at fixed B overstates the population; what is
unbounded is the mechanism (the germ read applies at every scale), and
transporting it to windows of a divergent orbit is exactly the open program of
the
[[research/wall/value_floors/band_window_floor_l317/doors/anchored_transport/_index|anchored_transport]]
door. The floor dodges the bar-attainment world cleanly: bar-attaining +1 cells
need E >= r + 3^{r-1}, exponentially outside every band. Entry scale itself is
exhausted by L316's envelope -- the residual value-floor channel reads
arrival-depth sequences along windows, not single entries.

**Area frame.** [[theory/wall/_index|The wall chapter's demand that a
crossing consume a named +1 input is met here in the floors lane:
the one admitted value-reading object composes the sign-covariant
entry premium with the oriented positivity cap that exists only on
the +1 side — the twin fails by the full premium on its diagonal —
while the population fence keeps consumers honest about what is
realized versus what is mechanism]].

**Standing.** Proved (see [_proof.md](_proof.md)): W2 by the margin
identity plus the L316 bar, the floor by composing W2's germ cap
with L316(i)'s premium and its monotonicity in d, the twin failure
by the diagonal witness, the finite population by the band-exit
argument. Machine evidence green in quick and full modes: W2's cap
and nonemptiness bound on the 446 word-complete +1 INTO-1 members
with r <= 5, E <= 22, the complete populations 1, 2, 5, 13, 28 with
last populated r = 2, 4, 7, 9, 12 certified by exhaustion over
v_0 + 1 <= 2^B with per-orbit band-exit certificates (B = 1..5,
r <= 45) and the floor and caps checked on every in-band member, the
twin diagonal violation at B = 1..4, r = B + 1..12, the B = 1
sharpness walk, and the attainment-dodge arithmetic, all in exact
integers. The population counts of (v) are taken over r >= B + 1,
the floor's range, as the evidence enumerates them: at B = 1 the
in-band r = 1 chain 1 -> 1 lies outside that range. On 2026-10-07 the
statement's population clause (v) was corrected from "(over all r)" to
"(over all r >= B + 1)", the range `evidence/main.py` part B enumerates
(at B = 1 the in-band r = 1 chain would make the count 2), and its
sharpness clause (iii) from "E = 4 <= 2 * 3^2" to "2^E = 16 <= 2 * 3^2",
the band condition 2^E <= 2^B 3^r as the proof page writes it.

## Roadmap

- [x] Proved: Lemma W2, the band window floor, sharpness at B = 1,
  the one-sided twin failure, and the finite per-width populations,
  on [_proof.md](_proof.md); tier 0, author-recorded.
- [x] Machine evidence green in quick and full modes (complete
  populations 1, 2, 5, 13, 28 with band-exit certificates, the
  twin diagonal violations, exact integers).
- [ ] The transport to divergent orbits -- the accumulated entry premium over
  inter-anchor windows, the candidate dichotomy:
  [[research/wall/value_floors/band_window_floor_l317/doors/anchored_transport/_index|anchored_transport]]
  (the orientation-surrogate leg is discharged by
  [[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]; twin
  pole consumption, the anchor proxy, and the zero-premium split stay live).
- [ ] Per-width sharpness above B = 1:
  [[research/wall/value_floors/band_window_floor_l317/doors/sharpness_above_b1/_index|sharpness_above_b1]]
  (dormant; finite and decidable per width, unconsumed downstream).

**Next:**
1. Drive the anchored-transport dichotomy (premiums accumulate at a
   positive rate, or arrival depths dominate window lengths
   cofinally) through the door's three live obligations.

## Research

Approaches and exploratory work concerning L317 are collected in
[[research/wall/value_floors/band_window_floor_l317/_index|its research collection]].
