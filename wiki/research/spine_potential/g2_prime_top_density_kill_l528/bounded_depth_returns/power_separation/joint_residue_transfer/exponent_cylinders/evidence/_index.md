---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/evidence
title: "Exact exponent-cylinder evidence"
desc: "Replays both initial depths and literal endpoints, two fixed powers, seven periodic guards, two nonpower logarithms and separate native map controls."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-28T01:30:16Z
---

# Exact exponent-cylinder evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/evidence/main.py|main.py]]: ...

***

This is finite author evidence for
[[theory/g2_divergence/L4772_switched_run_target_height/_index|the switched-target formula]] and
[[theory/g2_divergence/L4773_power_exponent_cylinders/_index|the exponent-cylinder transfer]]. It supplies no asymptotic
estimate, independent tier, general HG or unrestricted-H2 bridge.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_cylinders/evidence/main.py
```

The same entry point works under `python -O`. Outputs go only to the
ignored `output/` directory and are regenerated; saved output is not an input.
The full replay normally takes seconds and uses exact integers throughout
the mathematical checks. Its declared coverage is:

* Every odd residue modulo 2^k for 3<=k<=11, at bases three and five,
  checked against exhaustive power tables including subgroup rejection.
* All 6971 nonempty words over {2,3} of departure time at most 42,
  including both initial depths, each of their two terminal guards,
  least-exponent CRT nesting and the switched-centre identity.
* First-crossing frontier minima through threshold 39, separately for
  departure-valid and accepted words; no fitted growth rate is asserted.
* Every actual accepted cut of Z_40806 and Z_1778076, with original
  exponents 122420 and 5334230, respectively. Modular replay computes
  residues of those fixed ordinary powers without constructing every high bit.
* Seven periodic fixtures reconstructed with the existing literal past and
  first-boundary guards: periods 23,223,233 and their distinct slopes.
* The two retained nonpower inputs `weak_fake.json` and `strong_fake.json`
  under `terminal_bank/evidence/assets/`, by their source integrality,
  three-valuations and logarithms modulo 2^32,2^64,2^128,2^256.
  This entry point does not replay their full long futures. The
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/evidence/_index|periodic-target checker]]
  separately replays their first 64 accepted blocks.
* Distinct native map controls: the positive 3x-1 cycle corresponding to
  z=4, tested at four durations, and the literal 5x+1 prefix 332223 from
  z=14743768 to 214550063188. The quinary ordinary power family
  z=3*5^N+1 is checked for 1<=N<=512, with exit blocks labeled separately.
* Both analytic inverse branches on the 32 even inputs 0 through 62,
  modulo 2^50, including all pairwise contraction valuations.

The named stalled witness N=1215047510 has departure word 2223322223222,
time 42, and the same least exponent from time 29. The prefix
through time 39 has a further literal depth-two endpoint. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/evidence/_index|complete fixed-source continuation]]
checks that time 42 is also accepted and the next block exits at time 45. The checker
pins this input along with the domain counts; it never substitutes separate
least sources at different cuts of one actual-root certificate.
