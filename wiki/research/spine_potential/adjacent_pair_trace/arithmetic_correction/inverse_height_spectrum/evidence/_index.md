---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence
desc: Exact recomputation of Bellman layers, finite source minima, inverse spectra, full conductor lifts and positive approximation witnesses.
tags: []
sources: []
created: 2026-10-26T10:05:00Z
updated: 2026-10-26T23:33:09Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/branch_selection.py|branch_selection.py]]: ...

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/main.py
```

The default run checks all declared finite ranges. It normally finishes
within a minute using one thread and the Python standard library plus
the repository's Checker harness. All decisive calculations use integers
or exact fractions. It writes only disposable JSON under ignored
`output/`; it never reads cached success. No external files are needed.

The finite obligations are:

- Complete Bellman shortest-length layers through odd count 13, with
  actual positive sources reconstructed for their minima. Independent
  complete word enumeration through length 13 checks all 651 reachable
  states of odd count at most six.
- Ordinary-source minima through odd count 41 using the proved finite
  source cutoff; comparison against the newly computed Bellman values,
  the two named failed drift bounds, binary-source stabilization and the
  negative periodic physical-height control.
- All-count coefficient optimality of every prefix of 27 before time
  59, using all possible cheaper sources 1,...,29, each checked through
  its first repetition and with increasing repeat costs accounted for.
- Full conductor lifts with K in {0,1,2,4,8,16}, complete gain-word
  searches through K=7 at the endpoint-2 examples, and complete bounded
  spectra for (y,C)=(2,1),(2,2),(5,1),(23,1).
- Explicit positive ternary approximation words for K=1,...,6 and
  p in {2,5,10,20,40,80}, and the 3x-1 and 5x+1 cycle controls.

`--quick` reduces only the Bellman maximum from 13 to 8 and explicitly
reports that omission. The other finite ranges remain unchanged. The
normal and optimized Python modes retain every obligation because failed
checks use explicit exceptions or Checker, never bare assertions.

These are author checks of the formulas and finite witnesses for
[[theory/spine_potential/L1542_positive_source_height_envelope/_index|L1542's height identity]],
[[theory/spine_potential/L1543_finite_positive_inverse_spectrum/_index|L1543's inverse-spectrum conventions]],
and
[[theory/spine_potential/L1544_inverse_conductor_obstructions/_index|L1544's conductor and approximation formulas]].
Their written proofs supply the infinite statements. No finite run
establishes escape, properness, a general improving word, cycle exclusion,
or convergence.

## Inverse branch selection

The separate full entry point is:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/branch_selection.py
```

It uses the standard library and the repository Checker, normally finishes in
seconds, and retains its full range with `--quick`. It recomputes the entire
forward orbits of sources 1 through 8989 into the cycle 1,2 and checks the
all-length maxima at 5, 31, 511, 767, 769, 2247, 3371 and 8989. The source
cutoff follows from positive carry and the fact that every tested maximum is
at least one. It checks both greedy-policy failures even with unrestricted
continuation inside their chosen branches.

Eight exact instances of
[[theory/spine_potential/L1552_no_fixed_modulus_inverse_selector/_index|the fixed-modulus construction]]
retain the complete ordinary words, both binary and ternary congruences and
the odd-predecessor cap. Fifteen one-run joins cover p=8,12,...,64. The
adaptive inverse-budget test finds the 447-to-767 gain and exhausts only
depth 28 at endpoint 31, with its exact budget payments and reported lack
of pruning. Literal 3x-1 and 5x+1 controls pass. The formulas and inputs
are in the entry point; disposable JSON goes to `output/branch_selection.json`.

The all-modulus proof, the odd-run bound and the complete no-divergence
consumer remain written arguments. No finite run proves an adaptive supplier,
maximizing-head uniqueness, absence of deeper branches, or a pillar result.
