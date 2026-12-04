---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts
title: "Exact contact-kernel lifts and native saturation evidence"
desc: "Exact defect indices, endpoint determinants, unchanged integer sources, primitive projection obstructions and aligned dyadic saturation."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# Exact contact-kernel lifts and native saturation evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/main.py|main.py]]: ...

***

This owner checks the finite constructions used by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|the native contact-kernel argument]].
It retains exact positive originals, full literal replays, complete contact
lattices and every dyadic division. No finite result establishes an
all-width coefficient bound or a positive residual estimate.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/main.py
```

Both normal and quick modes run the complete finite domain. Arithmetic is
exact integer and rational arithmetic with python-flint in the declared
repository environment. Approximate diagnostic logarithms do not decide any
check. The shared Checker remains active under python -O, and failed
obligations exit nonzero. A full run takes several minutes. Disposable
tables and division traces are written only under ignored output/.

## Exact inputs and reconstruction

The asset native_sources.json contains five original-source certificates,
their binary digits, the literal initial endpoint and the unchanged source
atom. Four originals are also retained by the sibling windows evidence;
its actual_sources.json and codewords.py define their exact words. The
fifth is a length-100 mixed-period word. Through position 28 it uses the
period-seven block with ones in positions 0,2,3, with position 28 flipped;
from position 29 onward its digit is the exclusive-or of membership in
residues 1,4 modulo eight and residues 2,5 modulo nine.

The arithmetic balanced.py decoder reconstructs each least original,
companion, valuation guard, burst path, R=n+1 and mass 4/R^2. Fresh
reconstruction must agree with every retained input field. The original is
fixed as w changes; there is no source replacement after a failed seed or a
degree overrun. Required code is confined to this owner and the declared
sibling arithmetic and windows evidence. Cached outputs are never inputs.

## Complete finite domain

- Six b(X)=1+X+X^3 defect lattices at widths 12,24,48,72,96,128,
  and sixteen multiple-defect panels. Exact index computations accompany
  attained integer-kernel prices.
- Sixteen unit-discrepancy projectors, including four on the unchanged
  mixed-period original; the complete-kernel projector identities, norm
  envelope and actual source prices are checked.
- The leading-Hankel first-failure identity wherever its determinant and
  required entries are available, on all binary words of length twelve and
  one hundred fixed signed words. Native endpoint determinants are checked
  at widths 1 through 12 on each of the five originals.
- Twenty nonroot projection panels at widths 3,4,6,8 on those five originals:
  nineteen constructed lattices and one recorded absent seed. Exact source
  images, detecting lower bounds, integral basis coordinates, lattice indices
  and the independently saturated kernel are checked.
- Twelve aligned two-filter panels at widths 4,6,8 on the mixed-period,
  random, thue_morse and runs originals: eleven complete constructions and
  one absent seed. Every invariant factor is checked against the common
  discrepancy power. Every saturation division is exact, stays in the
  contact kernel and preserves B^w divisibility of native source values.
  Final index one, total index accounting, the pass bound and nonpositive
  source-adjusted margins are required.
- The burst cycles 5 and 17,41 for 3x-1 and 13 and 17,27 for 5x+1,
  their quadratic energy formula, the infinite simple-ray formula, and
  eight stopped-chain energies with their exact infinite geometric tails.
  The bounded-mass binary obstruction's large integer comparison is also
  checked without enumerating the corresponding enormous words.

The displayed attained bases use deterministic exact lattice routines;
their small finite norms do not bound every native width. In particular,
the mixed-period width-six alignment has D=28>4w. The source-image lower
bound refutes a saturation-free presentation, whereas the general dyadic
height envelope remains too expensive for the desired consumer.

## Mathematical owners

[[theory/models_computation/sparse_transport/L8088_binary_hankel_defect_anisotropy/_index|L8088 proves the determinant-root counterfamily]].

[[theory/models_computation/sparse_transport/L8089_unit_discrepancy_kernel_lift/_index|L8089 proves the full integral lift from a unit discrepancy]].

[[theory/models_computation/sparse_transport/L8090_native_endpoint_hankel_trapping/_index|L8090 proves the conditional native consumer for D>=w]].

[[theory/models_computation/sparse_transport/L8091_aligned_projection_localization/_index|L8091 proves the native source-image bound and aligned localization]].

[[theory/models_computation/sparse_transport/L8092_simple_stopped_occupation/_index|L8092 proves sublinear occupation of finite simple stopped paths]].
