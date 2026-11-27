---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence
title: "Exact finite evidence for pointwise coasting"
desc: "Checks fixed-source merger cylinders, repeated-word exclusions, exact formal return controls, original carries, full-depth certificates, source-bank hits, and finite palette failures."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T14:34:15Z
---

# Exact finite evidence for pointwise coasting

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/main.py
```

The same command with `python -O` retains every check. The default run is the
full check; expected runtime is under two minutes and memory below 1 GiB.
No external data is required. Integer sources, enumerated word rules,
coefficient sets, and finite domains are specified in the code. The driver
writes only disposable `output/finite_results.json`, or a supplied `--outdir`.

The checked properties are original-source carry and last-bit identities;
the exact local deposit balance for positive three, signed three, and positive
five; full envelopes on specified ordinary orbits that reach 1; source price
and finite restricted B identities; completion clocks on ordinary families and
cousin cycles; and full-future membership failures for specified finite
palettes. Full-future membership includes the infinite 1,2 output tail.
Least feasible output time is complete because only membership and
nondecreasing time constrain the next choice. A finite computational cap
raises an error; it is never reported as a mathematical obstruction.

The sparse tape check covers 131083 explicitly generated parity positions,
not an ordinary infinite realization. The completion formal control uses
three forced-bit prefixes followed by an explicit infinite 110 tail, whose
completion limits are rational. Neither is the full infinite L4541 tape.
All decisions use exact integers or rational arithmetic. Floating logarithms
and ratios appear only in diagnostic output.

The `util/ordinary_hits.py` module checks the finite full-depth formula
against complete eventual orbits for sources 1 through 256, the 47-step
nonexact reset from 507 into 253, both original-bit palette failures,
and the displayed seven fixed proper-prefix source banks. It reconstructs
the 91 selected certificates and their original carry equations, searches
all source choices for noncanonical certified hits, checks the 45-bit
zero-hit window with its 1038-pair carry palette, and verifies the five
Hensel examples with the local full-depth cutoff. It checks binary-prefix
payment for every source from 2 through 9999, native cousin payment
counterexamples, and the stated signed and quinary boundary identities.
The Hensel certificates do not need convergence. Complete output-future
membership claims elsewhere do require a detected cycle, with an unmet
cap causing failure rather than a no-hit conclusion.

Finite checks support the displayed examples and identify exact restricted
failures. The general statements in L9333--L9341 rest on their proofs and
explicit imported or conditional premises.
No finite run establishes divergence, arbitrary H2 coverage, an infinite
finite-palette supplier, a higher verification tier, or L528.

The paired-return checks in `util/return_blocks.py` retain the literal
entrance and two return words, verify their twelve-state coefficient
palette and disjoint rational cycles, the fixed 45-bit positive history,
and the inequalities used by the formal polynomial controller. They
generate 70007 positions of its forced-bit rule; the written band argument
and infinitely repeated forcing rule, not that finite prefix, prove its
infinite formal properties and nonordinary source restriction.

The `util/block_viability.py` check covers every source
$2\le z<2^{96}$ for the two-word language by exact residue-cylinder
refinement and literal continuation of isolated leaves. It fails on an
unresolved leaf. It also checks the repeated-word shadow divisibility and
the disjoint ordinary quinary cycles. The finite bound and restricted
language are essential; no all-integer viability conclusion is asserted.

The `util/pumped_bridges.py` check verifies all 5544 and 29601 pairs in
L9338's two exclusion boxes, their exact exponential thresholds, and the
elementary logarithmic window. L328's effective measure is an external
premise, not established by this computation. The written reduction proves
that these finite boxes suffice. Separate bounded control scans cover
positive three through $p=1000$ in both orders, signed three through
$p=200$, and positive five through $p=1000$, with exact tail exclusions
for each fixed $p$. No infinite cousin exclusion follows from the scans.

The `util/merger_cylinder.py` check verifies L9337's symbolic word maps
and complete legality residues, three literal members of its positive
and signed cylinders, the quinary nonintegrality obstruction, the
47-step reset from the fixed original pair 507 and 253, all nine later
rows and full depth bounds through their merger at 20, and the exact
nonzero row error for fixed-history lifts. The source histories are
retained as integer constants and literal words in these helpers; no
cached success file or private input is consumed. Every obligation uses
the shared Checker, including under optimized Python.


The `util/ordinary_repairs.py` checks retain four further finite interfaces.
`boundary_models.py` checks 597 post-bit pullbacks, 32 old reset lifts,
and the paired recurrence on 24 fixed 256-bit prescribed histories at each
of three biases on three maps. Source selection uses seed 41; the asserted
parities, integer carries, discrepancy steps and displayed counts are exact.
These are finite ordinary histories, not sampled infinite divergent orbits.

`paired_models.py` enumerates every identity-merger cylinder through twelve
additional input letters for the three maps, with exact rational masses and
literal ordinary lifts. It also checks the eleven-letter reset controls
and the complete output futures for the two stated samples of 1024
sources with changed histories, failing on an unmet cap.

`descent_resets.py` composes every triple in L9339's complete box and
separately checks the direct incidence formula. It verifies the cutoff
inequalities, all three integer roots, the sole positive legal word and
its subsequent merger, full output depths, and 96 restricted original
entrances. The signed and quinary boxes have all three counts at most 64
and are controls only. Its separate fixed-target reverse census covers
all input and output clocks at most 32, with exact counts 59885 and 31322
and no original-half pair. No infinite backward-tree conclusion is claimed.

`future_floor.py` checks the rational geometric majorants and decompositions
at J=29,100,1000,10000; rational series enclosures for the first eighteen
continued-fraction digits of log(2)/log(3); four lower-unit clock controls;
twelve ordinary cousin full-envelope controls; all nine post-bit D=0 cuts
of source 27; and the post-odd unit invariant on 23704 states per map.
The quantitative GT census and L328 are stated premises of the written
arguments, not theorems established by these finite checks. The scalar
clock controls supply no ordinary orbit or affine-incidence construction.


The `util/recurrence_tests.py` aggregate retains the fixed pair 270271/8445,
its full source carries, price, envelopes and first merger. Its scope checks
compare stable order loss with numerical descent on nineteen sources, check
nine Mersenne histories, and verify the negative lagged-completion residual.
It checks all 512 early-history lifts and 256 released-word lifts over their
entire eligible input windows and complete output futures. The 1225-slope
palette is tested on the ten literal sources specified in
[the recurrence account](../recurrence_supplier.md); all 171 events and 156
exact connecting edges are checked. Source-carry controls use both specified
integers on each of the three maps through 32 zero-tail positions.
The aggregate passes freshly computed values between helpers; no cached JSON
is an input. Every unfinished orbit is a failed check.

`util/binary_blocks.py` checks both seven-letter branch maps and their legal
residues on positive three, signed three, and positive five, and the six least
one- and two-block positive-three lifts. These finite exits do not prove
[GE_bin](../binary_exit.md), ordinary coasting exclusion, or an infinite paid
supplier. All added computations use integer or rational arithmetic and the
shared optimization-safe Checker.
