---
name: research/g0_cycles/shared_integer_values/residual_shadows/evidence
desc: >-
  Exact source constructors, full resultants, modular prime-power witnesses and finite carry checks for residual shadows.
tags: []
sources: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# research/g0_cycles/shared_integer_values/residual_shadows/evidence

[[research/g0_cycles/shared_integer_values/residual_shadows/_index|..]]

[[research/g0_cycles/shared_integer_values/residual_shadows/evidence/main.py|main.py]]: ...

[[research/g0_cycles/shared_integer_values/residual_shadows/evidence/produce.py|produce.py]]: ...

***

This is author evidence for
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|the residual-divisor argument]]
and L2512-L2518. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/residual_shadows/evidence/main.py
```

Allow several minutes. The default run includes every retained
decisive witness, the twenty full-resultant parameter records and
the six near-critical zero-block sources. The option `--quick`
omits only those two finite grids. In particular, the quick run
still checks the 255-state complete certificates, both large modular
witnesses, the logarithm family, physical controls, ramification
and the carry map. A successful run exits zero; explicit checks
remain active under optimized Python. Failures exit nonzero.

The implementation uses exact Python integers and fractions and
python-flint polynomials. It imports the existing balanced closure
arithmetic from the sibling `paired_anchors/` and `balanced_returns/`
evidence homes. Physical control words are read from
`cyclic_norms/evidence/assets/witnesses.json`, with their actual
multiplier and forcing. All paths resolve from this tree; no local
workspace, saved success record, external service or held PDF is used.
The principal checker writes no output files.

## Inputs and coverage

`assets/finite_inputs.json` retains the exact parameters for all twenty
lane records, six zero-block sources and two higher-base logarithm
tests. Its expected ratios and minimum floors are verified by fresh
integer computation. The short prime-power witness parameters and
49-state word are explicit constants in `util/checks.py`, alongside
checks of primitivity, actual normalization and source closure.
The constructor in `util/arithmetic.py` builds the words rather than
trusting cached source numerators.

For lengths 6375 and 31875, the checker certifies the stated
lower bounds on C_2 by exact polynomial gcd degrees modulo five.
It checks the entire entry congruence modulo 625 or 3125 and the
exact true content g=H(3). It does not compute either full C_2.
Integer block identities establish the exact common factor of both
states, and a gcd modulo 101 proves that this factor is maximal.
The explanatory bridge from nullity to full determinant divisibility
is in [[research/g0_cycles/shared_integer_values/residual_shadows/coupled_carries|the proof]].

The carry check builds all 831 allowed states of the 51-step map,
checks every transition and attraction path, and compares the
255-state least closed carry with its legal odometer at every vertex.
The zero-block check covers all 510 binary lists of block lengths
one through eight and directly checks the normalization-sensitive
fourteen-state splice witness.

## Optional construction replay

The constructors below reproduce the finite searches reported in
the mathematical pages. They check their stated complete domain and
expected counts and write disposable records only under `output/`
or the supplied `--outdir`. Allow several minutes per mode.

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/residual_shadows/evidence/produce.py --mode two_state
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/residual_shadows/evidence/produce.py --mode zero_roots
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/residual_shadows/evidence/produce.py --mode zero_splice
```

The two-state search tests all solved two-mark entries through t=4
and the separate restricted inherited-position lift. The zero-root
search tests every permitted cut of the admitted primitive necklaces
through length thirteen. The splice search takes block length at
most ten; a length-k block's first k-1 positive labels have total
between k-1 and 2k+1 inclusive. It determines closing labels from
exact derivative cancellation and admits only positive labels with
3^K<2^E and 2^E*3^K<=10^K, then checks actual source heights and
every permitted cut. Raw constructions are not deduplicated cycles.

These searches preserve how the next constructions were tested.
They are not substitutes for the general proofs, do not establish
universal absence or a strict supplier, and confer no independent
verification tier.
