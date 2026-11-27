---
name: theory/g2_divergence/L4532_stable_height_minimum/evidence
title: "Stable-height and three-divisible source evidence"
desc: "Exact rational thresholds, complete affine source identities, positive witnesses and signed/quinary controls."
tags: []
sources: []
created: 2026-10-27T12:35:00Z
updated: 2026-10-27T13:02:44Z
---

# Stable-height and three-divisible source evidence

[[theory/g2_divergence/L4532_stable_height_minimum/_index|..]]

[[theory/g2_divergence/L4532_stable_height_minimum/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4532_stable_height_minimum/evidence/main.py
~~~

The entry point recomputes the whole-cylinder coefficients and exact
exponent thresholds for L4532, the original modular guard and affine
identity for L4533, positive literal fixtures, finite controls for the
stable-minimum lemma and the signed/quinary failures. It reads no
cached success or scratch data. The written proofs establish the
infinite statements; finite witnesses are not divergent examples.

Two supplementary first tests preserve the limits of the attempted repairs.
The driver derives all twelve one-state rational return maps sending
$1^d0$ to $1^j01^{d-j}$ for depths two and three. It checks them at
the original three-divisible source and verifies that only the six stated
predecessor or forward maps also accept depth four. It also completes
the exact guard-free inverse-word searches for smaller odd part at
delays ten through thirteen, using at most the original $2k+5$ odd
steps and an optimistic lower bound rather than a length cutoff.
Only delay ten has a paid word, $111$, in those four searches.
These tests classify neither all delays nor guarded individual sources.
Their scope and algebra are recorded in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/weighted_source_order|weighted-source sketch]].
