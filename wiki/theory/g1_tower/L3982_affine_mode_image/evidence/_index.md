---
name: theory/g1_tower/L3982_affine_mode_image/evidence
desc: Rebuild the complete finite subject with exact primitive coefficients, literal values and explicit controls.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3982_affine_mode_image/evidence

[[theory/g1_tower/L3982_affine_mode_image/_index|..]]

[[theory/g1_tower/L3982_affine_mode_image/evidence/main.py|main.py]]: ...

***

These author checks support
[[theory/g1_tower/L3982_affine_mode_image/_index|the stated mathematical result]].
They do not establish an infinite theorem by sampling or confer an
independent verification tier.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3982_affine_mode_image/evidence/main.py
```

The same command accepts `--quick`; replacing `python` with `python -O`
retains every obligation. Exact Python integers and python-flint
rationals use the repository environment. The default normally takes
a few minutes; its finite scope is detailed below. Every check uses the
shared Checker and exits nonzero on failure, including under optimization.
Full coefficient transcripts are disposable `output/result.json` products,
never inputs or cached success certificates.

The default rebuilds mode and whole-summand affine determinants at
N=2,4,6,8,12,16. It constructs four-input images from starts 1,2,3,4
at N=4,8,12,16, and aligned-precision images at N=8,12. Every LLL
basis and selected vector is checked against its exact integer lift,
followed by full primitive division and independent literal evaluation.
No shortest-vector assertion is made. The two-input saturation check
reconstructs Q times each congruence-lattice basis vector from the two
original primitive inputs, explicitly paying the six-free index Q.

Twelve independent literal-word tests use zero, one, period-three and
square-popcount defect sequences at (N,a)=(3,1),(4,2),(6,3).
Eight controls use source integers 7,5,1,-1 at precision 256,1024;
they reject exact-zero directions as nonzero certificates. These are
countermodels to an index-only inference, not TM realizers.
`--quick` keeps single forms at N=2,4 and the image at N=4, retaining
all twelve pair-balanced tests and all eight integer controls.

The reusable complete-source engine is owned by L3981 and calls the
existing L3980 determinant/source helpers. The literal-letter replay
uses a separate recurrence. Sign reflection, multiplier-five cycles
and the actual seed-seven zero are tested without extending the TM
coefficient formulas to those other multipliers.

`util/README.md` describes the files in `util/`.
