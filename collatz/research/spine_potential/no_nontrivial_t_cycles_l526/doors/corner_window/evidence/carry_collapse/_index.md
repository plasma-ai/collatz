---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/carry_collapse
desc: |
  The carry_collapse page's engines (stdlib, exact): main.py — the
  collapse identity on 40 genuine closed words, the decoders,
  rotation linearity, window pricing, and kill-test regression, with
  four controls; resolution_addendum.py — carry injectivity to length
  18, the coupling unit, the certified corner brackets, and the
  degree-2 probe, with five controls. Both print status=pass.
  profile.json / profile_B.json — the two 184-block window-live
  corner profiles (witness data).
tags: []
sources: []
created: 2026-07-31T06:42:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/carry_collapse

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/carry_collapse/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/carry_collapse/profile.json|profile.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/carry_collapse/profile_B.json|profile_B.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/carry_collapse/resolution_addendum.py|resolution_addendum.py]]: ...

***

Run from this directory:

```sh
python3 main.py                 # status=pass
python3 resolution_addendum.py  # status=pass
```

Controls (each exits 0 with `status=control-detected`, flipping a named
verdict): `main.py --control {shift-endpoint,swap-endpoints,twin-sign,
alter-period}`; `resolution_addendum.py --control {drop-k-in-decoder,
fake-collision,h-slack,c-star-plus,unit-wrong}`.
