---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence
title: Exact source-price transport evidence
desc: |
  Portable exact checks of original cosets, transport, rational-power windows, finite envelopes and native controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact source-price transport evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/evidence/main.py
```

Expected runtime is about one minute in the prepared repository environment.
Dependencies are the Python standard library and the pinned python-flint
package. Arithmetic uses unbounded integers and `Fraction`; HNF and LLL use
exact integer matrices. No network, source PDF or Lean build is required.
The entry point has no reduced quick mode and exits nonzero on a failed
obligation, including under `python -O`.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/finite_witnesses|The exact input domains and indispensable witnesses]]
state all ranges. The checks cover L10263--L10267's finite identities and
fixed-window conclusions; they do not prove the universal handwritten
arguments or give independent verification tiers.

The helpers implement literal original prefixes, both first-return cases,
complete coefficient kernels, exact prices and full output content. The
rational program exhausts every nonsingular triple on each declared window
and records its actual last active index. The certificate replay separately
checks retained sparse and full rows, odd content, first failure, dual
inequalities and the ordinary de Bruijn source. Lattice reduction supplies
upper integer prices, not integer optima. The free-scalar envelope is an
exact optimum only for the listed fixed primitive directions and finite
windows.

`assets/envelopes.json` contains exact sparse optimizers and duals;
`assets/window_rows.json` contains complete literal integer witnesses;
`assets/debruijn.json` contains the positive ordinary finite-word control.
They are accepted exact inputs, replayed rather than trusted as success logs.
Generated tables go only to ignored `output/` and are never warrants.

No finite result excludes an infinite positive orbit. The only all-length
claims are the proofs with their stated hypotheses and author standing.

`assets/README.md` and `util/README.md` describe the files in those
folders.
