---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence
title: Exact evidence for terminal banks and countermodels
desc: A deterministic integer checker reconstructs true-power histories, verifies two retained non-power witnesses, and checks the control maps.
tags: []
sources: []
created: 2026-10-26T06:13:25Z
updated: 2026-10-26T06:13:25Z
---

# Exact evidence for terminal banks and countermodels

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/main.py|main.py]]: ...

***

**Standing and coverage.** These are author checks, not independent review.
The entry point supports
[[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_index|L4050's exact identities]]
and the finite-witness part of
[[theory/g2_divergence/L4051_rational_boundary_countermodels/_index|L4051]].
The all-length denominator theorem and asymptotic counting theorem rest on
their written proofs, not on a finite test range.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/main.py
```

The full check takes about a minute, depending on the machine. It uses Python
integers, exact fractions, the repository's Checker, and the standard library;
there are no network, Lean, or private-path dependencies. Inputs resolve beside
the script. No quick mode reduces coverage. Failures return a nonzero status,
including with Python optimization enabled.

The eight checked groups are:

- All 8190 formal words of lengths one through twelve, switched at the last
  anchor, satisfy the exact target interval, denominator alternatives, and
  3-adic valuation.
- The full true-power history at a=40806 has word 3232, time fourteen,
  194030 seed bits, every signed switch, and the positive terminal identities.
- The full history at a=1778076 has word 2232232, time 23, 8454553 seed bits,
  and the corresponding exact identities at the same fixed parameter.
- The two periodic-past fixtures (n,C)=(58,68),(59,76) for period 23 have
  actual depths and the first-boundary threshold data given in the repair note.
- The depth-two 3x-1 cycle keeps its vanished linearizer; the 5x+1 fixture
  z0=14743768 obeys the lattice bank; U=2^64+1 fails the uniform rational bound.
- The true power U=3^122420 satisfies the uniform rational bound with B=12.
- The exact stronger-threshold countermodel is reconstructed from
  `assets/strong_fake.json`, including its entire accepted future word.
- The displayed-threshold countermodel is reconstructed from
  `assets/weak_fake.json` in the same way.

The two JSON inputs retain U and Z in hexadecimal, the accepted depth words,
scales, and comparison metadata. They were selected by deterministic finite
cylinder lifting with random seed 20261026, prescribing terminal depth two
and taking the first multiple-of-seven cylinder representative in the power
size window that passed the exact checks. The first has scale a=40806 and
future 4a; the second has scale a=1006 and future equal to its seed bit length.
Discovery need not be repeated: the witnesses themselves are retained and
all their mathematical properties are recomputed. The metadata does not
replace any calculation.

The two-dimensional lattice argument in the L4051 proof bridges finitely many
exact shortest-vector checks to the bound against every rational other than
U. Each reduced basis is checked for its determinant, congruences, order of
norms, and reduction inequality. The negative control U=2^64+1 prevents an
always-accepting certificate. A modified word, inconsistent integer, lost
lattice condition, or failed basis bound causes a failed check.

Real endpoints are positive on the true-power and positive-control histories.
The countermodels are ordinary positive integers but fail U=3^k, as checked
by inequality and by v_3(U). They are not counterexamples to the original
boundary family. The checker retains no large history table during their
long walks and writes no success cache used as evidence.
