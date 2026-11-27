---
name: theory/g0_cycles/nonlinear_supported_generation/L9126_bounded_packet_nonreturn
desc: "An infinite bounded positive literal packet path has strictly increasing dyadic denominators and never returns."
tags: []
sources: []
id: L9126
statement: "For the positive native offset-499 integer cycle with exponent word 1111312123, there is an infinite nonrepeating rational path in [10000,20000), beginning at 20001/2, whose every step is an exact positive one-letter phase packet from that same fixed source, with coefficient denominators coprime to its full conductor 6487 and with complete values below the source maximum 37895. Reduced dyadic denominators strictly increase. Thus boundedness, literal packet acceptance, positive scalar resets and source-conductor coefficient payment do not force return. Moreover the exact native odd-integer successor graph restricted to the 5000 odd integers in that interval contains no cycle. These are native/rational controls, not an ordinary unit-offset countercycle."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9126_bounded_packet_nonreturn

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9126_bounded_packet_nonreturn/_proof|_proof]]: Exact packet formulas trap real values while a dyadic valuation prevents every return.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives formulas on the whole invariant interval and a complete finite check of its integer section. No independent verification or ordinary countercycle is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/selection_failures|return and literal-selection failures]] explain the consequence: a real invariant interval needs an additional ordinary integer or denominator argument before it can supply a cycle. Coarse excursions also need a periodic nontriviality certificate.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/evidence/_index|evidence scope]] separates the infinite denominator argument from its finite regression and the exhaustive 5000-vertex integer graph.

## Roadmap

The stated counterexample and finite graph have no mathematical gap. An invariant ordinary integer section or another source-forced cyclic selector remains open.
