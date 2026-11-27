---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence
desc: Exact full-kernel partners, evaluated-content quotients, weighted image minima, subfield collapse and original-prefix controls.
tags: []
sources: []
created: 2026-10-29T06:20:51Z
updated: 2026-10-29T10:08:48Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py
```

The default contact domain is T=63,255,1023, with the reduced two-window binary
test also at T=4095. It reconstructs full integer HNF kernels and checks every
retained pair component. The T=255 partner defect is recomputed on all58
basis directions, including windows0,2,8. The complete subfield matrices,
all transformed basis vectors, both scalar conventions F and2F, both norm
bounds, Schur witnesses, fully reduced projection and rounded partners, and
both prescribed clocks are checked. Prefix margins use the inherited exact
original-bank construction for both ternary offset signs and multiplier5.

`--quick` omits the T=1023 full matrix work and both projection runs, while
retaining the full T=255 partner failure. It also omits the k=5 paid-repair
tests and k=5,6 enlarged-box tests. The default is the full declared check.
Checks use the shared Checker harness and remain active under python-O.
Decimal logarithms are displays of exact integers, not certificates for an
asymptotic statement. The theoretical bounds have the separate written proofs.

`assets/basis_3.json` supplies the complete T=63 pair basis; its full-kernel
property is verified by a fresh HNF calculation. The T=255,1023 inputs are
read directly from the retained `full_lattice/evidence/assets/full_basis_4.json`
and `full_basis_5.json` in the inherited short-spaces research subtree. The
entrypoint checks equality of their integer row lattices with the newly
reconstructed full kernels. Those data are not accepted on a cached verdict.

`util/` contains the declared exact computations. `output/` is disposable and
ignored; it receives full projected and rounded pairs, complete denominators,
coset brackets, Schur details and finite summaries. No pre-existing product is
accepted as evidence; files checked there are regenerated in the same run.
The source signs, field arithmetic and prefix accounting are imported by
repository-relative path from the inherited short-spaces evidence. The sparse
control is separately constructed and explicitly marked as a non-trace source.

The paid-repair checks in `util/paid_tests.py` are called by the same default
entry point. They reconstruct the full two-sided lower-grade cuts, construct
actual clock roots and check all contacts. For multiplicities t=1,3,20 at
T=255,1023, they verify every integer-jet identity, H|g_U^t, the complete
primitive X relation, the full quotient norm with exact outward bounds,
complete quotient content and nonzero evaluated cross. The original-prefix
margins retain both signs and the negative multiplier-five control.

The additional checks compute all two-minors of the full evaluated image at
k=3,4,5, exact Gauss reduction of its ambient weighted rank-two plane, and
every continued-fraction quotient. They verify the clean-to-flipped middle
digit identity, same-source bad anchors, sparse multiplier lower bounds,
constant-sign and central-flip controls. The full coupled-cut congruence
lattices are checked at k=4,5; compressed binary fiber systems reach k=7.
The separate compatible-stage identities use k=3,4. The outward enlarged-box
certificate uses k=3,4,5,6, with negative k=3 values retained as diagnostics.
Small-modulus exhaustive checks test the stated Euclidean approximation rule.
The first three shortest retained rows at T=255,1023 have their three
residual crosses checked over Q and, with degree preservation, modulo eleven.
This certifies coprimality and selection of some separating pair, rather than
asserting that every specified pair separates.

The full run uses exact integers and rationals with python-flint, takes a few
minutes on the declared finite domain, and requires no external service or
unretained scratch input. Decimal logarithms only display computed integers;
every certificate and inequality is checked without floating-point decisions.

The evidence checks finite realizations and counterexamples. It does not prove
cofinal root escape, a dual-coset lower bound, a block height recurrence, or
acquisition from an arbitrary ordinary positive integer orbit.
