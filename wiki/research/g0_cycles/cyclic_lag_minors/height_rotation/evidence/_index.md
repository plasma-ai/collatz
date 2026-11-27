---
name: research/g0_cycles/cyclic_lag_minors/height_rotation/evidence
desc: "Exact finite reductions, retained cyclic words and native controls for closed heights and rotation selection."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:39:12Z
---

# research/g0_cycles/cyclic_lag_minors/height_rotation/evidence

[[research/g0_cycles/cyclic_lag_minors/height_rotation/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/main.py
```

The driver uses `tools.Checker`; all mathematical checks raise
explicit exceptions and remain active under `python -O`. The
`--quick` option has identical coverage. A full run takes about
fifteen seconds on the reference environment, in one process and
within4GiB. It uses exact integers and fractions, SymPy for finite
unit groups and integer lattices, and python-flint for resultants.
Floating values are descriptive only. Outputs under `output/` are
ignored and are never read as a premise.

## Retained inputs and coverage

`assets/sources.json` holds the complete fixed long words, all three
306-state stress words, the two retained depth-one profiles, native
signed and multiplier-five examples, all eighteen actual short
interleavings and the offset5077565 control. `profiles.json` holds
the five selected-form test sources; `forms.json` specifies the
selected coefficients and requested valuations. `two_blocks.json`
holds both real-charge counterexample words. The lift-1279 and
interval-code witnesses are regenerated from their exact recipes.

The eight modules cover the following declared domains:

- `height_certificates`: the five exact affine forms, both short H0
  crossings on the long words, and29native/clearing cases. Every
  forward/backward context, modulus, coefficient and real endpoint
  bound is recomputed.
- `finite_rotation`: all record totals1<=K<262144, the complete
  six-total remainder for every positive depth-one word with up to
  three components, the infinite-range integer constants, small
  descents, actual shortcut coding, boundary identities and clearing.
  Meet-in-the-middle lists retain all residue matches; exponentK
  is kept. This computation is the finite leg of L2979's proof.
- `local_lifts`:25464interval/block checks; eleven declared positive
  source tests;31native/rational/cleared control entries; every unit
  rotation on six fixed stress words;30local compatibility cases;
  the three closed shadow constructions and their shifted witnesses;
  and the exact constants of L2978. The all-unit tests include384
  units at period485 and24336at period24727.
- `layers`: the exact multilevel indicator identity on seven fixed
  sources, with all layer components, full depth costs and actual
  cyclic boundary counts.
- `norm_examples`: exact clustered and simplified full-norm
  counterexamples, the paid selected pair at(244,160), and all
  three noncoprime positive-component norms and clearing degrees.
- `unit_image`: full factorization, primitive roots, verified
  logarithm columns, integer Hermite normal form and charged field
  generators at65/41. Invalid proposed generators are explicitly
  excluded by their norm and residue.
- `blocks`: both declared41-row windows with their actual endpoint
  seams, all degree41charges, and native ordinary signed/offset
  block controls. No apparent norm with a discarded seam is used.
- `lattice`: the full even/parity endpoint lattice, the exact
  positive nonballot gap-two collision, and numerator carry identities.

## Mathematical scope

The written proofs supply the universal height, discrepancy,
interval-coding, local consistency and lattice implications. A
finite passing test never supplies a uniform source selector.
The global minimum bound in L2978 and L2979 remains an explicit
hypothesis, with any invocation of L2921 inheriting its standing
and source qualification. No source paper or external preprint
is made a premise by this evidence run.

All cycle quantities come from the same actual closed word. Native
multiplier five uses primes2,5. Positive3x-1 and negative3x+1 retain
their signs and remain outside a positive-height hypothesis when
appropriate. Literal clearing changes forcing and pays every degree.
The counterexamples are rational structural witnesses, not ordinary
Collatz countercycles. This is author evidence, not independent review.
