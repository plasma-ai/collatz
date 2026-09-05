---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/evidence
desc: |
  Exact controls for the mechanism-reach ceiling: the product
  ceiling via the integer certificate 9 < 16; the
  best-admissible-case table (propagation first holds at K=3, so
  K_0 >= 3); exact K_0 for twelve admissible rate pairs against the
  O(h^-2 + h^-1 log(1/gamma)) price; edge crossing and sharpness
  exact per pair; and the Morse-Hedlund lower-edge input with the
  periodic witness as failing control. Exact arithmetic only. Reach
  bounds only; no non-firing claim, no kill.
tags: []
sources: []
status: open
created: 2026-07-31T00:28:30Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/evidence/firing_window.py|firing_window.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/evidence/rate_ceiling.py|rate_ceiling.py]]: ...

***

Run from this directory:

```sh
python3 main.py
```

`main.py` accumulates leg failures and returns nonzero on any of them, so the
exit code covers every leg; the terminal line reports the computed
`best_case_K0` rather than a fixed banner. `rate_ceiling.py` and
`firing_window.py` carry the two theorems' full derivation-side tables.
