---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence
title: Exact evidence for unweighted exit images
desc: |
  Reconstructs eight finite arithmetic probes, five exact input rows, paid lifts, root conductors and literal terminal phases.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:25:00Z
---

# Exact evidence for unweighted exit images

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/main.py|main.py]]: ...

***

**Standing.** Finite author checks supporting
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted-image arguments]]. They do not
independently verify a universal theorem or establish a divergent integer
orbit, cofinal useful-height rate, or target solution.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/main.py
```

The same command with `python -O` retains every obligation. The entry point
uses the shared Checker, scans every local helper for removable assertions,
runs all eight deterministic probes sequentially, propagates failure and
checks their declared coverage and representative witnesses. The helpers use
explicit failure guards. There is no reduced check. Dependencies are the
repository Python environment and the standard library; no lattice-reduction
package or live source page is required. A run takes seconds on a typical
workstation. All disposable output is written under `output/`.

| Probe | Exact domain and checked clauses |
|---|---|
| finite_optima | 2,563 first-output identities, 10,260 prefix compositions, 36 explicit ECCE rows through K=99, and five retained coefficient vectors with exact fixed-precision optima |
| ecce_images | 2,142 full actual-source pullbacks, complete content and first failures, plus nine paid primitive-direction lifts |
| formal_controls | Exact 11-phase rational cover, 139 parameter choices, 40 stages and 2,984 letters; all listed pd/minimum comparisons, a 180-letter integer realizer, and the separate 275-letter deficient-prefix control |
| first_return | 12,360 general identities and price floors, 2,500 K=1 image rows, 5,660 original-source scalar lifts, 87 double-zero rows, and signed/quinary identity controls |
| second_zero | 300 ECCE price comparisons, 861 full pullbacks of the specified delayed row and 35,000 complete double-zero aggregate checks |
| long_delay | 126 long-E rows through delay eight, 56 source lifts, 829 signed/quinary identities and the explicit source-38 circuit repair |
| delayed_image | 693 arbitrary-exit image checks through delay seven, 154 paid original-source lifts, and the exit-6 conductor plateau versus exit-8 growth |
| terminal_phase | Nine actual source/anchor panels, including five empty direct panels; 6,771 nonzero balanced pairs and 5,144 eligible original-price lifts; all literal clearing and terminal paths, full gcds and precision filters |

`assets/precision_rows.json` contains the five exact coefficient witnesses
found by integer lattice reduction. Their coefficients are the inputs;
all stored claimed arithmetic is recomputed and checked. These witnesses
replace replaying the discovery search. Every other exact input is a
specified finite loop or literal source in `util/`, reconstructed on every
run. Regenerated JSON includes original coefficients, full prefixes,
contents and literal terminal paths; cached output is not evidence.

All number-theoretic decisions use integers or fractions. The entropy
illustrations alone use floating-point logarithms and square roots; no
proof or exact enclosure is inferred from those values. The formal tapes'
infinite properties require the written arguments, and their finite integer
realizers do not establish infinite integer realization. The fixed-precision
optimizer is exact in its stated class, not over all prices and precisions.
The terminal-pair panels are overlapping algebra checks, not independent
samples. No finite row is claimed divergent.
