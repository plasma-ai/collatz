---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse
desc: |
  The carry_collapse page's engines (stdlib, exact): main.py — the
  collapse identity on 40 genuine q-shortcut closed words (6,568
  contiguous cyclic factors, 3,258,446 ordered factor pairs), both
  parity-cylinder decoders, rotation linearity, the terminal run law
  and block-regrouped product identity as collapse consequences, the
  n0 = 46 window pricing with the r = 1/2/3 cylinder exhibit, the
  interior-factor price, and the kill-test regression over the door's
  four recorded dead ends, with four controls (one verdict-flipping
  re-run on a planted orbit); resolution_addendum.py — carry
  injectivity exhaustive to length 18 with the decoder round-trip,
  the exact coupling unit -3^{-K} S mod Delta at three cells with the
  cell relation, the certified corner brackets (Theta, Delta >
  2^{A-74}, c* maximality, the count margin), and the bounded
  degree-2 probe, with five verdict-flipping controls. Both print
  status=pass. profile.json / profile_B.json — the 2.13 attack
  record's two 184-block counting-admissible window-live corner
  profiles (witness data; standalone checker is a named debt on the
  full_modulus lead).
tags: []
sources: []
created: 2026-07-31T06:42:00Z
updated: 2026-07-31T06:39:31Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/main.py|main.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/profile.json|profile.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/profile_B.json|profile_B.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/resolution_addendum.py|resolution_addendum.py]]: ...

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
