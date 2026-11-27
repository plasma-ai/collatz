---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence
desc: "Portable exact checks of full value fibers, binary coset minima, odd-dual certificates and fixed-source controls."
tags: []
sources: []
created: 2026-10-29T21:15:00Z
updated: 2026-10-29T21:24:30Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence/main.py|main.py]]: ...

***

This is author-produced finite evidence for the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/full_fibers|complete value-fiber argument]],
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/odd_dual|binary-coset argument]] and
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/finite_tests|finite comparisons]]. It confers no independent verification tier.

## Command and arithmetic

From the repository root, with the repository Python environment:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/reset_fibers/value_classes/evidence/main.py
```

The full run takes about one minute on the measured machine. The optional
`--quick` retains the same complete finite domain. It runs eight helpers
sequentially and then verifies retained witness coefficients against rebuilt
full kernels. Dependencies are Python's standard library, python-flint and
the repository `tools.Checker` harness. Inputs and imports resolve relative
to their source files. Disposable tables and logs go only to ignored
`evidence/output/`; no cached success output is consumed as evidence.

All mathematical decisions use integers and rational arithmetic. Floating
logarithms are diagnostics only. Integral kernels use complete tracked
unimodular HNF transformations; full modular indices are additionally checked
by Gram determinants. LLL selects bases, never certifies optimality. Exact
CVP enumerates the closed sphere of a known nearest-plane witness, using
rational Gram-Schmidt lengths and integer-square-root branch bounds. It fails
on an exhausted node or interval cap. Every claimed finite minimum completes
that search; the retained primal searches use at most 2579 nodes.

The helpers import `boundary_constructor.py` from the enclosing reset-fiber
evidence owner, and its retained scalar-source and complete-kernel dependencies.
They keep every coefficient equation and use no odd saturation of the contact
lattice. Failed obligations return nonzero even under `python -O`.

## Exact domain

- `full_value.py` reconstructs K and its full actual-root kernel at
  (C,d,s,N)=(63,5,4,29),(28,5,4,29),(63,7,6,54). It checks exact values
  q delta for q=1,2,3,4,8, intrinsic real projection, complete phase,
  modular l1 certificates, lifts and primitive image content.
- `dyadic_sections.py` uses those three inputs. Coefficient sections use
  h=0,8,16,32,64,128; original-image sections use h=0,16,32,64,128,256.
  It checks full contact, exact value, rational rounding error and every
  content factor against the real minima. No finite equality with a
  supremum is inferred from logarithmic displays.
- `value_controls.py` reconstructs the three signed-map cycle kernels and
  the source-seven determinant. Formal unit-reset centers at 64 and 96 bits
  use h=0,16,32,64,128,256,512 and compare each unchanged polynomial with
  the formal 1024-bit source, keeping the common-precision restriction.
- `boundary_window.py` reconstructs complete old/new degree kernels at the
  preceding three inputs and (C,d,s,N)=(28,7,6,62). It checks each exact
  dyadic layer through two levels beyond its binary lifetime, and derives
  finite odd-part cutoffs by exact squared inequalities. It does not claim
  to solve every surviving exact-value CVP.
- `binary_cosets.py` solves every full binary layer in the C63 five-level
  window and C28 four-level window. All odd value multiples are included.
  Every optimum has exact rational sphere coverage, complete contact,
  exact binary value, original polynomial, content and norm checks.
- `prefix_classes.py` checks full-head and modular-row equality under all
  shifts 2^128,2^256,2^512 on those two actual inputs. It also reconstructs
  the eight formal unit-reset/half-clock inputs d=3..6, s=d-1,
  N=floor(m/2), compares their 512-bit ordinary centers, distinct compatible
  ordinary centers and formal 1024-bit extensions, and checks nearest-plane
  witnesses. These eight witnesses are not claimed optimal.
- `odd_dual.py` solves the entire intrinsic odd dual at the last layer of
  both actual windows and at the first layer of the two formal inputs
  d=4,s=3,N=15. The full even-dual lattice has checked index two. All
  rational scaling denominators are paid. It also checks the fixed-source
  evaluation dual, exact Gram-determinant bound and dimension inequalities.
- `coset_controls.py` reconstructs the full cycle and source-seven controls,
  verifies the fixed Euclidean allowance 400 counterexample directly from
  retained coefficients and an odd-dual certificate, and tests the primitive
  rank-one examples H=1,7,1024,2^40 with phase order two and unbounded price.

The dispatcher pins each mathematical input set and both complete windows'
exact squared minima. It checks the four named full-value l1 intervals from
retained coefficients, not from regenerated success counters.

## Retained inputs and logical scope

`assets/value_witnesses.json` contains four complete integral lifts and
rational covectors for the four l1 intervals in the finite-test page. They
were produced by complete-HNF and nearest-plane constructions. The checker
reconstructs the entire kernel, verifies each original image and value,
checks integral pairing on every actual-root basis row, and recomputes
the modular or real lower bound. The high-cut real covector excludes every
nonzero value from radius 5424804, not only the sampled multiples.

`assets/binary_witnesses.json` contains the first- and last-layer C63
vectors and one exact odd-dual vector, produced by the complete searches.
Its role is a separate witness check of budget 400 and the primitive-image
price distinction. Its exact input tuple is checked, and each consumed
membership, value, norm and half-integral pairing is recomputed. The named
odd-multiple-seven polynomial is also checked in full. No input hash is
used as a mathematical acceptance condition.

The general unrestricted supremum, finite-window inclusion, transference
and projected-dual identities rest on their written proofs. Finite evidence
does not extend a source prefix, optimize an unspecified metric, certify
an infinite H1 orbit, or supply a cofinal source-specific odd-dual lower
bound. L527 remains open.
