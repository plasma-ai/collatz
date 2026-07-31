---
name: spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence
desc: |
  Exact evidence for the positional height-complexity fence. main.py (no
  arguments, exit 0 = green): three independent computations of the
  positional height H_w agree (cylinder carry, P(1+S), seed-1 trajectory);
  LEMMA 1's exact integer ceiling on five structured and pseudorandom
  words, attained with ratio 1 by the all-ones word; inequality (2.1)
  against real integer T-orbits at six seeds; COROLLARY 3's firing at
  exact least K for five family members at three seed scales, against
  exact integer surrogates for (A*lambda, C_B), with the realizer-aware
  and positional firing depths compared; COROLLARY 4's firing at exact
  least K on Sturmian complexity; L614's word failing (F) with its
  exponential-height signature measured; DIV* status measured for every
  test word (the Fibonacci word is NOT DIV*, the slope-1/sqrt(2) word
  IS); and the H1-superlinearity probe with its prefix-truncation
  artifact diagnosed. vacuity_probe.py: the H1 ceiling c < 5/3 on
  single-zero-gap geometric words (exact, with a c=2 control whose anchor
  scores rise), H1 and DIV* verified at every swept rate, the measured
  LINEAR complexity of those DIV*+H1 words, the slope sweep to the H1
  ceiling showing the floor plateau at 1.9141 > kappa = 1.7095, and the
  refutation of this pass's own conjectured p(K) >= L(K) lower bound.
  slope_floor_probe.py: the 19/10 floor — extremal pd/H1 exactness,
  closed form == direct enumeration, worst-phase ascent to 19/10, the
  mass-floor DP, and the open-boundary probes; 22 checks, 5 mutations
  fired, exit 0. Thirteen firing mutations across the three drivers.
  Stdlib only; every verdict an integer or Fraction comparison.
  123 checks, 0 failures.
tags: []
sources: []
created: 2026-07-30T20:28:07Z
updated: 2026-07-30T21:30:09Z
---

# spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence

[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/requirements.lock|requirements.lock]]: ...

[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py|slope_floor_probe.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/vacuity_probe.py|vacuity_probe.py]]: ...

***

Run from this directory:

```sh
python3 main.py              # the fence, its two branches, and the L614 boundary
python3 vacuity_probe.py     # the measured H1 slope plateau on the single-zero shape
python3 slope_floor_probe.py # the proved 19/10 floor: extremal, closed form, DP, probes
```

Expected tails:

```text
checks=76 mutations=6 failures=0
ALL LEGS GREEN
```

```text
checks=25 mutations=2 failures=0
ALL LEGS GREEN
```

```text
checks=22 mutations=5 failures=0
ALL LEGS GREEN
```

Every number quoted on the lead page is printed by this driver. The two
`cited, not proved here` markers are deliberate and load-bearing to read: the
Sturmian value `p(K) = K+1` is classical and is checked only for consistency on
a prefix (a prefix count is a lower bound on `p(K)`), and L614's `p(K) ≥ K²/72`
is quoted from its own filed page rather than re-derived.
