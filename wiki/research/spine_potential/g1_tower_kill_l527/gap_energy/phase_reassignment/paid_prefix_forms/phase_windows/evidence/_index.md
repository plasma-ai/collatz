---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence
desc: Re-runnable exact fixtures, full norm and cut controls, saturated stair kernels, evaluated lifts and paid phase-window certificates.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:45:26Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evidence/main.py

The entry point uses the repository Checker and executes every helper under
Python optimization, so its checks do not rely on bare assertions. It needs
the project's installed Python environment and python-flint. There are no
downloads or new package installations. Exact rational and integer operations
carry the conclusions; logarithms only display prices. Output is regenerated
under the ignored output directory.

## Inputs and replay

The retained [fixture asset](assets/fixtures.json) contains six exact finite
paths: the original deep and CRT fixtures, h=16 positive stairs of fourteen
and sixteen rows, an eight-row negative-toll stair, and an eight-row
multiplier-five stair. The helper fixture_checks.py reconstructs them from
the existing public original_fixtures and rows_for_depths constructors and
compares every field. The other checks use those rows as exact inputs and
verify the affine relations independently at each prefix.

The complete original source, source charts, toll support indices and signs,
binary clocks, multiplier phases, endpoint factors and both residuals remain
in the generated replay. Nothing reads a cached PASS field.

## Full deterministic domain

| Group | Exact coverage |
| --- | --- |
| Fixture regeneration | All six retained paths, from their existing public constructors |
| Ledger and signed-cut checks | Every retained prefix; seed 21819; all matching signed cuts with 2<=K<=8, 0<=ell<=K-2, 0<=N<2^(K+1), and all corrections of absolute value less than 2^ell; 25,106 matching cases |
| Boundary failures | P=1 split repair; 64 harmonic length-one intervals; Q=P=0 at z=8/9; exact algebraic 6/5 ratio certificate at its displayed sample points |
| Complete mixed circuit | Positive fourteen-row stair, negative eight-row stair, five-map eight-row stair; selected 3^53 versus 2^84 or 5^53 versus 2^123; all three vertices and the original-column lift; two-view cancellation at L=12 |
| Formal phase-root witness | n=m=5,r=2,h=2,q=3, invertible four-value map solved for (1,-1),(1,-1), with exact Q,P and W |
| Fixed finite source-height witness | Retained Q and P for (n,r,m,h,q,sign)=(48,32,48,16,3,+1); replay only 82 original rows, a nonzero adjacent determinant, and both exact gains greater than 754; no HNF or LLL call |
| Generic positive-cone control | rho=-1 at v in {8,16,64,256} |
| Lower-phase run envelopes and exact circuit minima | All nineteen deep and two CRT run envelopes; complete two-triple norm scans on deep prefixes 1,2,6,12,19, both CRT prefixes and the final positive fourteen-row, negative eight-row and five-map eight-row stairs; every phase 0<=a<=P |
| Lower-phase control envelopes | Every prefix of the fourteen-row positive and eight-row negative and five-map stairs, s=8; same finite phase domain |
| Signed mixed-power diagnostic | Both signs of the 3^53 versus 2^84 split; 1<=b<400 with three nearest binary exponents; exact seed 21819 replay |
| Coefficient kernels | 51 ordinary and 51 column-normalized cases specified in finite_prices; fourteen medium cases and six q/sign controls |
| Evaluated image and exact positive optimizer | (n,r,m)=(8,5,8),(12,8,12),(16,10,16),(24,16,24),(32,21,32), h=16,q=3,+; (12,8,12) with q=3,- and q=5,+; brute-force cross-check of every odd rho modulo 2^v for 1<=v<=7 |
| Joint adjacent phases | (12,8,12),(24,16,24), q=3,+; (12,8,12), q=3,- and q=5,+; all h=16, including reuse of the one-phase optimizer |
| Unweighted full windows | (8,5,8),(12,8,12),(24,16,24),(32,21,32),(48,32,48), q=3,+; (12,8,12), q=3,- and q=5,+ |
| Weighted full windows | (12,8,12),(24,16,24),(32,21,32),(48,32,48), q=3,+; (12,8,12), q=3,- and q=5,+; both single common-gcd and per-phase full-gcd metrics |
| Ratio variations | n=24, r in {12,18,20,22}, m in {24,36}; (48,36,48); q=3,+, with weighted per-phase refunds |

All stair tests in the table use h=16 unless a counterexample explicitly
specifies h=2. Every counterexample is also explained symbolically in the
owning pages; a finite test does not prove an infinite counterexample family.

## What is checked

The helpers retain exact unimodular HNF identities, integer kernel membership,
restored compulsory factors, evaluated polynomial lifts, full coefficient
gcds, endpoint and finite residual valuations, original-bank connectors and
ordinary absolute-value comparisons. The window checker constructs W,
checks its order and degree, verifies the determinant/nonvanishing identity
at every tested phase, and verifies full-rank Gram determinants. Integer
volume and selected-pair gain certificates are checked without logarithmic
rounding. Delta(u)=9(u-7)/4096 retains its exact value zero at u=7.

The mathematical proofs establish the conditional sparse-selection bound,
the signed-cut lemma and threshold repair, and the formal window theorem.
These finite checks do not establish Pi_q, asymptotic optimality of an LLL
vector, a uniformly cheap nonzero window, the H1 source supplier, or L527.

## Reduced mode and generated output

Add --quick for fixture, ledger, mixed-circuit and explicit failure checks,
plus the single refunded weighted window (8,5,8). It omits all optimization
grids, lower-phase scans, their large-degree extensions and the larger window
controls, and reports this omission. Default mode runs all nineteen groups.

Helpers live under util; only main.py is an evidence entry point. The exact
domain and constructors are sufficient to regenerate all output, including
large polynomial witnesses, integer lattice transformations and certificates.
Generated JSON is diagnostic output rather than committed proof standing.

The exception is the necessary exact input witness
[stair_pair_754.json](assets/stair_pair_754.json). It stores the two rational
polynomials, not a cached verdict. Its direct replay is included in both full
and reduced modes and establishes the finite 82-row source-height bound
without relying on a lattice reducer to choose the same vector.
