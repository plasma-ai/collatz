---
name: research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence
desc: |
  Five stdlib drivers for the positional height-complexity fence;
  every verdict an integer or Fraction comparison, floats
  display-only. fhi_main.py/fhi_dictionary.py: the fence lemmas and
  two-sided dictionary over every window and factor; main.py:
  positional height three ways, exclusion corollaries at exact least
  K, the L614 boundary; vacuity_probe.py: the H1 ceiling and
  slope-floor plateau above kappa; slope_floor_probe.py: the 19/10
  floor. Mutation controls fire; exit 0 = green per driver.
tags: []
sources: []
created: 2026-07-30T20:28:07Z
updated: 2026-09-17T09:33:17Z
---

# research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/fhi_dictionary.py|fhi_dictionary.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/fhi_main.py|fhi_main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/requirements.lock|requirements.lock]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/slope_floor_probe.py|slope_floor_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/vacuity_probe.py|vacuity_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/evidence/verify/_index|verify/]]: Independent verification leg adopted from the post-repair verifier
(its second subject, freeze 7840f2ce): the exact keeper computation behind
the page's repaired EXTREMAL approach clause — exact LP vertices, a
17,583-state suffix automaton agreeing with the closed factor
formula at K = 64..1024, the exact i = 58 counterexample to
"approached from below," and the proved nonnegative increment
putting every i >= 58 ratio above 19/10. Named red input
--drop-hereditary.

***

Run from this directory:

```sh
python3 main.py              # the fence, its two branches, and the L614 boundary
python3 vacuity_probe.py     # the measured H1 slope plateau on the single-zero shape
python3 slope_floor_probe.py # the proved 19/10 floor: extremal, closed form, DP, probes
python3 fhi_main.py          # LEMMA 1'/2', COROLLARY R', the least-good-q rows (exhaustive from q=1, K <= 7)
python3 fhi_dictionary.py    # THEOREM D' both bounds, five shape-pinning controls
```

The `fhi_*` drivers print `CHECKS=10 FAILURES=0` and `CHECKS=11 FAILURES=0`.

Expected tails:

```text
checks=76 mutations=6 failures=0
ALL LEGS GREEN
```

```text
checks=27 mutations=2 failures=0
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
