---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence
title: Exact modular-contact witnesses and scope controls
desc: Exact replay of modular sources, thirty paid linear images, complete kernel transport, integer-target minima and root and precision controls.
tags: []
sources: []
created: 2026-10-27T13:47:48Z
updated: 2026-10-27T17:01:19Z
---

# Exact modular-contact witnesses and scope controls

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py
```

The standard-library arithmetic checker reconstructs all ten sources in
`assets/witnesses.json`, their word coefficients, numerator truncations,
signed bank images, full contents, full norms, finite rational residuals
and sign bounds. The original finite search used integer lattice reduction
and a real optimization proposal; replay requires neither. Certified
orders are lower bounds, not finite valuations of zero.

The eight inputs in `assets/image_lifts.json` specify correction images.
The checker reconstructs literal lifts by bounded rational-base digits
and finite Bezout corrections, then checks their finite rational prefix
orders, full image contents, literal costs, sign guards and the explicit
bound of L3516. It also checks the odd congruence in L3515, including
a modulus divisible by the multiplier, and the raw deep-block product
deficit. No lattice solver is used in this replay. The image proposals
make no shortest-vector or closest-vector optimality claim.

Additional exact checks cover two unit-division counterexamples, the
dependent past classes of an actual orbit, a nonprincipal congruence
source and the cubic attaining the factorial content loss. The original
integer banks of the plus-three, minus-three and plus-five controls and
the root of $\Delta(s)=9(s-7)/4096$ remain present.

The thirty inputs in `assets/dirichlet_images.json` retain collision
pairs, their whole-gcd reduction and complete literal sources. The
checker rebuilds each defining coefficient series, evaluated image,
full content, prescribed coefficient, numerator and cost. It also
checks the explicit constant in L3521 and every stated integer root.
The ten series include two offset signs, multiplier five, rational
and quadratic controls, and the specified complete H1 test words.
Their finite successes do not prove the infinite theorem: its
pigeonhole and lift proof is on L3521's claim page.

`assets/kernel_windows.json` retains seventeen full source witnesses,
including nine complete pd-window endpoints. The four comparisons in
`assets/transport_inputs.json` retain the old, restricted and reduced
integer vectors, so replay checks their actual congruences and strict
norm comparisons without a lattice solver. Binary basis updates are
also checked directly. Three inputs in `assets/guard_examples.json`
separate a failed sufficient literal sign bound from a successful
evaluated image guard, including all lift costs.

The remaining assets retain eighteen exact integer-target examples
and parameters for 270 small minima checks, twenty-four quadratic
resultant controls, nine rational integer-guard lifts and four literal
root-division examples. Their replay checks the odd congruence,
moderate-size hypotheses, resultant divisibility, source identity,
quotient norm and loss of contact. These are finite checks of the
general algebra in L3517--L3523, not a search optimality certificate.

All required integer inputs are in `assets/`. Discovery used lattice
reduction for some proposals; replay uses only exact standard-library
arithmetic and the repository checker. It reads no scratch files or
cached success records and requires no network. Runtime is normally
a few seconds; explicit failures remain nonzero under `python -O`.
Neither finite evidence nor the cofinal cost theorem proves
H1-specific root separation, cofinal calibration exclusion or L527.
