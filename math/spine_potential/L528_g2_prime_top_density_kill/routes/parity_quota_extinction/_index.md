---
name: spine_potential/L528_g2_prime_top_density_kill/routes/parity_quota_extinction
desc: >
  The quota-tilted extinction route on the all-odd/parity coordinate:
  exact per-state extinction of the plus-lane all-odd subtree, the
  fuel functional v_2(b+1) with its conductor-side EXACT-channel
  closure, the fuel-stratified spectral pose, and reload-frequency
  pricing as the single named open gap.
status: open
created: 2026-07-31T00:44:42Z
updated: 2026-07-31T00:45:57Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/parity_quota_extinction

[[spine_potential/L528_g2_prime_top_density_kill/routes/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/parity_quota_extinction/evidence/_index|evidence/]]: main.py re-verifies the fuel-functional coordinate laws exactly (fuel table, kappa table, composed fixed-point exhibit, cone cap; exit 0); util/ carries the quota-extinction census probe, its results, and the abstraction-rail obstruction record.

***

Lead entry (author-recorded; no tier asserted). A route toward L528's
corner-face all-odd program: E′-forcing — the parity target fires
infinitely often on every all-odd/low-lift class word — via quota-tilted
extinction of the all-odd subtree of the exact (v,w) automaton. The
coordinate laws live on [[spine_potential/L528_g2_prime_top_density_kill/leads/parity_transfer_law/_index|parity_transfer_law]] (the exact
one-bit transfer, 160-row carrier),
[[spine_potential/L528_g2_prime_top_density_kill/leads/shift_coordinate_constant2_kill/_index|shift_coordinate_constant2_kill]] (the 2-adic renewal
coordinate; no all-odd tail is eventually constant depth 2), and
[[spine_potential/L528_g2_prime_top_density_kill/leads/all_odd_archimedean_budget/_index|all_odd_archimedean_budget]] (supercriticality demands
depth-2 letter density above p\* = (2 − log₂3)/(log₂3 − 1) ≈ 0.70951,
against an all-odd measured ceiling near 0.50) — cited, never
re-derived. E′-universality CONTAINS the class kill (the cheapest
certificate form, not a weaker statement), per the composition recorded
on [[spine_potential/L528_g2_prime_top_density_kill/leads/band_to_digit_transfer/_index|band_to_digit_transfer]].

## The extinction machine (exact, machine-verified)

Quota-tilted BFS census of the all-odd subtree of the exact (v,w)
automaton, credit +2905 per depth-2 letter and −7095 per depth-1 letter
at the criticality pin: 5,073 start states (Bernoulli-NT, uniform,
orbit-like, adversarial 12-step-lookahead, rail-capital preloads) ×
slacks {6, 20, 40} = 15,219 exact censuses — every plus-lane tree
extinct (max depth 307, zero censored, cap never hit); the twin b = 1
ray alive past depth 400 as the control. Evidence:
`evidence/util/probe.py`, `evidence/util/results.json`;
`evidence/main.py` re-verifies the coordinate laws below.

The dodger floor is demolished: the 0.3886 even-density plateau is
choice-budget arithmetic (a coin model reproduces 0.3886/0.4333/0.5891
to the digit), and lookahead-20 under true NT credit reaches
even-density 0.052 — no floor resolved — yet still no all-odd tail:
E′ fired infinitely often on every dodger word tested.

## The fuel functional (the coordinate the machine runs on)

The rail-distance integer c = b + 1 and its fuel φ = v₂(b+1) carry the
machine's structure exactly (candidate proofs, machine legs green in
`evidence/main.py` and `evidence/util/weld_probe2.py`):

- **Hop recursion.** 2^e c′ = 3^d c + j·3^{D′} + κ(d, e) with
  κ(d, e) = 2^e + 1 − 3^d; the (d, d′) = (2,2) cell is the unique
  homogeneous cell (κ(2,3) = 0, the Catalan pair 9 − 8 = 1) — why depth
  2 is the rail depth.
- **Fuel table (incoming depth 2).** The (v,w) letter is a function of
  φ alone: φ = 1 → v = 1; φ = 2 → v = 2; φ = 3 → v ≥ 4 (forced parity
  fire); φ ≥ 4 → v = 3 with the ride child at φ − 3. d2-EXACT rides
  spend exactly 3 fuel per hop; ride length is max(0, ⌈φ/3⌉ − 1).
- **Cone cap.** Canonical positivity 0 < b < 3^{D} gives
  φ ≤ log₂(3^{D} + 1): every d2-rail ride is ≤ 0.5283·D + O(1). The
  infinite-fuel point of the plus lane is b = −1 — not a positive
  canonical state; the twin's is b = +1 — canonical, realized, riding
  forever. The sign asymmetry of the coordinate, whole: 0 is in the
  range of b − 1 on Z_{>0} and not in the range of b + 1.
- **No cumulative 3-adic ledger.** v₃(c) reads the current depth-2 run
  only and resets to 0 at every depth-1 letter (κ(d,2) ≡ 2 mod 3): any
  accumulated debt must be carried 2-adically (fuel) or archimedeanly
  (the budget margin).

## The EXACT channel closed at every periodic pattern (conductor-side carrier)

For a periodic depth pattern π with digit sum Δ and exponent sum E, the
strict-EXACT ray is the single 2-adic class of the composed fixed point
z\*_π = −κ_π/(3^Δ − 2^E): a NEGATIVE rational whose denominator is the
full composite conductor |3^Δ − 2^E| — the
[[g2_divergence/L568_coset_minimum_reduction/_index|L568]] window
program's conductor family arriving from the parity side with no window
imported. Riding π strict-EXACT for t hops from a positive integer
forces 2-adic agreement with z\*_π to depth (E/L)t − O(1), and agreement
to depth m divides a POSITIVE integer (the sign spend: A₀ > 0 > z\*_π),
so t ≤ (L/E)(log₂ A₀ + log₂|3^Δ − 2^E|) + O(1) — every supercritical
periodic EXACT ride caps linearly in the conductor exponent. On the
twin the same display vanishes exactly at the realized b = 1 ray
(v₂(0) = ∞): the cap degenerates precisely where L260(T2) (tier 2,
`math/lemmas.md`) puts the twin's supercritical realizers. Exhibit:
π = (2,2,2,1), z\* = −7256/139, 139 = 3⁷ − 2¹¹, compliant valuation
census (`evidence/main.py`). The per-pattern compliance census is the
cheap decider: a pattern whose census empties has its strict channel
dead outright. Ride length identifies with L568's zero-run dictionary
currency at the composite conductor: the bridge gives the coupling its
conductor-side carrier for the EXACT channel. Honest scope: this is the
σ = 0 skeleton; the full pattern-sustaining sets need the mixed-radix
window symmetry posed on the shift-coordinate page, and closing every
periodic pattern says nothing about the aperiodic bulk (L260/L261).

## The spectral pose (gap c) and the reload re-pose (gap b)

The bare mod-2^K transfer operator's plus-lane JSR ≥ 1 refutation
(`evidence/util/abstraction_rail_obstruction.md`) lives entirely in the
saturated class φ ≥ K (b ≡ −1 mod 2^K). Posed repair: the
fuel-stratified, quota-tilted bulk operator L_K^bulk on states with
τ = min(φ, K) < K, saturation surrendered as absorbing-alive and priced
by the cone cap's exit law (non-spectral, reads the conductor exponent
— tail data, not a fixed window; the three-shell channel consumed is
integrality). Registered predictions: bulk growth rate < 1 on BOTH
lanes, stabilizing in K — the sign lives in the saturation exit law
(plus-saturation self-empties by the cap; twin-saturation contains the
realized ray). If the bulk statement lands, all-odd quota survival
forces syndetic RELOAD: deep 2-adic agreement of c with the rigid
conductor-phase stream −j·9^{-1}·3^{D} (mod 2^k). Repeated reloads
compose into pattern-sustaining conditions (killed above for periodic
patterns); the aperiodic residue is a reload schedule of growing
complexity. **The single named open gap: reload-frequency pricing** —
an upper bound on the syndetic rate of deep phase-agreement events
along adaptive quota words. The 160-row carrier's 3-bits-per-hop
iteration cost is the reload budget's supply side; the exchange rate
against the density budget's 0.18 slack is where the pricing must land.

## Posed sub-problems

1. The mixed-radix window symmetry at full composite conductors — the
   shift-coordinate page's staged pose; delivers the periodic-exclusion
   leg wholesale.
2. The bulk-extinction spectral statement (L_K^bulk growth < 1, uniform
   in K) — probe-first: power-iterate S_K for K = 8..16 with saturated
   classes excised on both lanes; a plus-lane rate ≥ 1 with a recovered
   non-saturated cycle kills the pose.
3. Reload-frequency pricing (the open mathematics; the word-complexity
   tail channel is the licensed input).

## Fences and lens

Completion pair R × Z₂ with Z₃ at the conductor dock. Sign-site: the
+1 enters at A = 3^d b + 1; in c-coordinates the plus rail is the zero
set of b + 1 (no positive-integer root) and the twin rail the zero set
of b − 1 (root realized); the spend is machine-witnessed (deleting the
+1 moves the fixed points across 0). Conclusion type divergence-class:
the twin lane holds no countermodel; the ghost (L34, tier 1) dies at
the integer-seed consumption (no carry recurrence, no c, no phase); the
almost-all/all gap is earned, if anywhere, at the bulk-extinction
statement — a finite zero-count per (K, n₀), no measure,
L545(d)-compliant (no equidistribution input). Heavy census tails
(depth 83/307) mean amortized-only — no uniform run bound exists. Dead
shapes recorded against re-walking: involution-amortization for finite
run frequency (order growth — periodicity tool, load-bearing only at
the periodic leg); bare max-plus/Karp on any residue quotient (the rail
certifies survival); charging iteration cost per-word against the
margin (circular through the band_to_digit interface identity); any
cumulative 3-adic ledger (v₃ resets); strict channels of patterns with
empty compliance census.
