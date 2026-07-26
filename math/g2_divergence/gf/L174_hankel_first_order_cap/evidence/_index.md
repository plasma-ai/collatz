---
name: g2_divergence/gf/L174_hankel_first_order_cap/evidence
desc: |
  Machine evidence for L174: the exact Hankel-determinant probe
  battery — Kronecker rank collapse on periodic controls of all
  three maps, exact v_2 vs log_2|D| on the K1 control (5x+1 orbit
  of 7) and the 27-transient with bounded valuations and F_2
  coranks <= 3, the climb-window rank-<= 2 vanishing, and the
  sparsification-op mechanics. Exact integer determinants
  (fraction-free Bareiss); ~1 s; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T07:00:00Z
updated: 2026-07-24T06:56:22Z
---

# g2_divergence/gf/L174_hankel_first_order_cap/evidence

[[g2_divergence/gf/L174_hankel_first_order_cap/_index|..]]

[[g2_divergence/gf/L174_hankel_first_order_cap/evidence/main.py|main.py]]:
Runner (exit 0 = green, ~1 s) that executes the `util/probe.py` battery
and requires its ALL-PASS banner: Kronecker rank collapse on periodic
controls of all three maps, bounded v_2 against the quadratic H1
requirement on the K1 control and the 27-transient, F_2 parity-word
coranks <= 3, the climb-window rank-<= 2 vanishing, and the
sparsification-op mechanics -- all determinants exact integers by
fraction-free Bareiss.

***

`main.py` (~1 s, exit 0 = green) runs the probe battery in
`util/probe.py` and requires its `== sanity gates: ALL PASS ==`
banner. `util/` holds the exact-arithmetic machinery: `hankel.py`
(shifted Hankel determinants by fraction-free Bareiss with v_2
tracking, Kronecker rank profiles, F_2 parity-word certificates,
the sparsification op) and `orbits.py` (orbits, parity words,
densities, exact cycle detection for the three maps in both
norms). The battery checks the periodic-control rank collapse, the
K1-control and 27-transient valuation/corank tables (the shape's
refutation data: v_2 bounded with isolated spikes against a
quadratic requirement, including the honest single m = 19
local-gate crossing with zero persistence), the climb-window
vanishing on 27's climb, and the sparsification mechanics. Floats
appear in display columns only, marked [FLOAT].
