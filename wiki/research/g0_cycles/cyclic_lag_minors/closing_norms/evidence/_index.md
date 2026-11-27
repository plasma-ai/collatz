---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/evidence
desc: "Portable exact witnesses for seam bases, paired closing norms, pencils and native jets."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:15:31Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/evidence

[[research/g0_cycles/cyclic_lag_minors/closing_norms/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/main.py|main.py]]: ...

***

The entry point supports the
[[research/g0_cycles/cyclic_lag_minors/closing_norms/_index|closed-source sketch's held interfaces and finite failures]], including L2997--L2999.
It uses exact Python integers, rational arithmetic and SymPy from the
repository environment. Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/main.py
```

Default and `--quick` execute the same complete finite domain. Runtime is
several minutes with memory below four GiB. Each leg runs in a fresh
interpreter. Failure gives nonzero exit, also under `python -O`. Output is
disposable, and no cached success is read as a premise.

## Inputs and obligations

The original complete stress words and 31 controls are read by relative path
from `../../height_rotation/evidence/assets/sources.json`. Five complete
windows and paid rational intervals come from
`../../residue_circuit_selection/closed_source_images/evidence/assets/shift_saturation.json`.
These are shared exact inputs, not copies of a calculation's success log.

- `assets/range_word.json` is the exact 94-step rational word found by
  disjoint adjacent swaps of a mechanical word. The checker verifies its
  primitivity, range, depth and norm counterexample independently.
- `assets/selected_jets.json` retains the five source words and two selected
  integer coefficient vectors per source. The checker reconstructs the full
  affine cycle and both actual quotient identities, checks the requested
  native congruences, rejects zero remainders and computes exact resultants.
  It verifies the displayed dyadic bins, native-free gcds and degree-dependent
  literal clearing. The coefficients were found by finite coordinate search;
  that search is not an assumed complete lattice decision.
- `assets/held_out_choices.json` retains the seven source identifiers and the
  rank/residue rule selecting each tested held-out candidate. Their complete
  words come from the shared source asset and the range-word witness, with
  (1,1,3) specified directly for 19/5. Coefficients are regenerated
  from the native inverse of D. Short-source norms are exact. The four long
  tests establish only failure of the specified Hadamard upper bound; their
  full resultants are not computed and their floating spectra are not premises.
- `assets/offset_cycles.json` retains 245 actual offset cycles by forcing,
  minimum and complete word. The checker reconstructs their actual labels,
  primitivity and denominators, verifies the absence of the factor-overlap
  pattern on these inputs, then computes matched norms on the 109 distinct
  nonordinary unit words. It does not repeat or certify exhaustiveness of the
  bounded seed discovery search.

The small enumerations recompute 2941 coprime necklaces with
2<=K<=9, K<A<2K and D>0, and 1389 primitive noncoprime necklaces with
2<=K<=8, K<A<=2K and D>0. They check the eight aggregate-bound failures,
their seven strict component repairs and all eight divisibility repairs.
The one-run formulas are tested on all 2781 coprime pairs K<=80,t<=2K,D>0,
with direct resultant comparisons when K<=6. The 4225-point cubic box
means precisely -32<=u,v<=32.

The seam leg checks all five complete-window certificates, their full fixed
divisors, coefficient bounds and literal clearings, and 155 control/template
cases. The pencil leg computes coefficients on the stated small witnesses,
ramification example and five adjacent/local transfers, checks the factorial
cost of finite-value content, and preserves all 31 ordinary controls.
The jet leg checks 121 held-out and 68 initial full-basis ordinary cases on
the 17 coprime-total controls. The remaining 14 controls stay outside the
Eisenstein field interface; the universal matched and pencil legs cover them.

## Limits

All checks are author checks. They do not establish a verification tier,
an independent proof review, a uniform real-height estimate, a uniform
common-prime estimate, or L526. In particular, exact norm computation on a
selected rational source does not supply the ordinary-source selection law.
No Lean build, floating comparison, maximal-order index, omitted polynomial
factor, or uncharged homogenization is used.
