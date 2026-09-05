---
name: theory/g2_divergence/gf/L174_hankel_first_order_cap/evidence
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
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/gf/L174_hankel_first_order_cap/evidence

[[theory/g2_divergence/gf/L174_hankel_first_order_cap/_index|..]]

[[theory/g2_divergence/gf/L174_hankel_first_order_cap/evidence/main.py|main.py]]: ...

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
