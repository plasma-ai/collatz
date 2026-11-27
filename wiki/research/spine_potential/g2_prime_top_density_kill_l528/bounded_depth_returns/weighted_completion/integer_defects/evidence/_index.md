---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence
title: "Exact evidence for integer-defect boundaries"
desc: "Direct literal replay of the fixed sourceful carry, all local repairs, the triple construction, finite source bounds and scope controls."
tags: []
sources: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:34:56Z
---

# Exact evidence for integer-defect boundaries

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py

The default and --quick run the same short finite suite, normally a few
seconds. Dependencies are the repository's shared Checker and Python's
standard library. Required input is `assets/first_carry.json`, containing
the fixed 48-bit word, original sources and gamma. It derives from the
target-107, n=24 two-ended source described on the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/witness|witness page]]; the displayed coefficient vector is
checked directly, without replaying its lattice search.

The checker reconstructs the source by CRT, replays all literal shortcut
branches, builds complete original affine pairs, divides by their entire
gcd, and checks the zero-to-nonzero transition and exact primitive
precision and height. It also checks every one of the 26 local
digit-change repairs and the stated minimum within that family; the
four three-bit transition words at lifts 0,1,7; the mass-371 source-null
word; both local conductor thresholds; the exact finite source bounds
and block budgets; the P=3,Q=2 Boolean control; full-digit seed four;
signed cycles; and the cylinder, ceiling and positive-shadow examples.

All decision arithmetic is integral or rational. The code uses explicit
Checker failures and remains effective under python -O. It writes only
optional reproducible output under `output/`. These finite checks
neither prove an infinite orbit exists nor certify the all-order
propagation, rational-root, mass or counting arguments. Those are
written proofs in L9439--L9443. No optimality over general corrections,
no unbounded surplus and no proof of L528 is asserted.
