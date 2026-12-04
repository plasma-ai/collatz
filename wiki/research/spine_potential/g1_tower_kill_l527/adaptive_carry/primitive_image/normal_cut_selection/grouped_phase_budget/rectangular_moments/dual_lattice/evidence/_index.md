---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence
desc: "Rational certificates for eighteen dual minima, seventy-two complete original-source forms and the replacement-route controls."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/produce.py|produce.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository root.
It returns nonzero on any failed obligation. `--quick` omits the two
largest contact cases and the longer calibrations; it does not certify
the full domain. Assertions used as obligations are explicit Checker
calls and remain active under `python -O`.

## Retained inputs and reconstruction

The gzip JSON files under `assets/` contain exact rational mathematical
witnesses. Compression is only a storage encoding. Each file identifies
the word family, $N,D,H$, source residue, minimizing pin, and complete
primal images with costs, gcds and valuations. Endpoint and actual-root
files retain their polynomial coefficients. Formal contact files specify
the least-quadratic lift and retain its images; the checker reconstructs
all polynomial coefficients from the original moment and contact matrices.
The two `dual_seed` files supply rational primal and dual LP certificates
and root lifts for the actual-integer cases.

The checker regenerates every word prefix and every carry. For each
contact LP certificate it verifies $A^tu=0$, $\|u\|_1=1$, dual
feasibility and equality of the objective values. It invokes neither
simplex nor lattice reduction. The dual-lattice certificate is a
unimodular integer coordinate basis and a finite rational ellipse.

Specifically, with $K=I-A(A^tA)^{-1}A^t$ and $V=(1,\beta)$,
$\gamma_2(p,q)^2=(p,q)V^tKV(p,q)^t$ satisfies
$\gamma_2/\sqrt{D+1}\le\Gamma\le\gamma_2$. Thus every possible
improving pin lies in $\gamma_2^2\le(D+1)J^2$. The checker reconstructs
this positive quadratic form and completes the square to enumerate
every primitive lattice direction in that ellipse. Retained feasible
unit vectors give a support-function lower bound at least $J$ on each.
All nonprimitive lattice vectors are larger by homogeneity. At endpoints
the ellipse is $(p+q\alpha)^2+(p+q\beta)^2\le2J^2$ and the exact
max norm is evaluated directly, including minimizer ties.

Every primitive form is reconstructed after the complete prefix. The
checker verifies all contacts, both image coordinates, weighted l1 cost,
least coefficient denominator clearing, full image gcd, primitive
coefficient gcd, parity and ternary guards, and exact valuation both at
the representative and on the prescribed word. Actual seeds require the
valuation bit to remain inside their 160 retained actual letters.
The two positive rational roots are counted, not filtered away.

## Domain and optional discovery

The full check covers 12 endpoints, four formal contact minima and two
actual root-price minima: 18 minima and 72 forms. The rational-root
exception, integer/rational pins, contact-cost counterexample, original
seed-seven root, three sign/multiplier cycles, recurrence invariant,
backward digit identity, joint-prime boundary bounds and twelve charged
Hankel rows are also reconstructed. Ten growing-depth scalar forms give
the geometric calibration. None of these finite results proves a
cofinal H1 estimate.

`produce.py tm 80 50`, for example, reruns rational simplex and exact
dual-lattice discovery and writes only under ignored `output/`.
All pivots and comparisons are rational; a repeated basis switches to
Bland selection, and a finite safety cutoff fails rather than asserting
an optimum. The verifier accepts mathematical certificates, not a
termination flag or cached success record. Discovery for the larger
cases can take several minutes. `main.py` is the evidence entry point.

**Standing.** These are author checks, not an independent adversarial
review. The written proofs establish the universal finite-dimensional
claims; the finite controls establish only their stated instances.

`assets/README.md` and `util/README.md` describe the files in those
folders.
