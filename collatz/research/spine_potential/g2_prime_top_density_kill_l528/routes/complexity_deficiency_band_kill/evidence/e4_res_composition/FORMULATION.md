---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/FORMULATION
title: Recovered-(RES)-sawtooth composition leg
desc: |
  Formulation of the composition leg: the recovered (RES) sawtooth is
  regenerated independently with exact thresholds to 200,000 symbols
  against the expected SHA-256 of the computed word, a suffix automaton
  measures its exact factor complexity at three horizons, and a
  symbol-flip mutation must change the route-facing vector; the
  log-bounded-rho hypothesis itself is tested by composition_proof.md,
  whose failure is exit-determining for the composition.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# Recovered-(RES)-sawtooth composition leg

***

The recovered `(RES)` sawtooth is regenerated independently with exact
`Fraction` thresholds to 200,000 parity symbols. The expected SHA-256 of
the computed word (a digest of the regenerated symbols, not of any file) is

`72335028b811c9c83c433a4537eba11a19c28c1b46e3dc98f1670b5f1b64aa5e`.

For horizons 50,000, 100,000, and 200,000, a suffix automaton computes
the exact number `p_h(q)` of distinct binary factors for every
`1 <= q <= 8192`. The route-facing lengths `q = 8, 16, 24, 32` and
powers of two through 8192 are separately displayed.

A SHA mismatch, a regeneration mismatch, or a suffix-automaton identity
failure is exit-determining. The mutation control flips symbol 12,345
and requires that the exact route-facing complexity vector at horizon
50,000 change.

Finite measurements cannot prove subexponential complexity.
Independently of those measurements, `composition_proof.md` tests the
other required hypothesis: eventual `rho_j <= c log2(j+2) + K`. Its
failure is an exact theorem about the infinite generator and is
exit-determining for the proposed composition.

Re-run (writes `output/` beside itself; exit 0 = green):

```sh
python3 lane_a_probe.py
```
