---
name: research/models_computation/native_quotient/evidence
desc: Exact whole-word payment certificates, native numerical cells, binary-language inequalities, Haar algebra and rational calibration.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T17:30:31Z
---

# research/models_computation/native_quotient/evidence

[[research/models_computation/native_quotient/_index|..]]

[[research/models_computation/native_quotient/evidence/main.py|main.py]]: ...

***

Run the full deterministic evidence from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py
```

The implementation uses Python exact integers and `Fraction`, the
repository `Checker` and standard library only. All predicates remain
active with `-O`; a failed obligation raises an error and exits nonzero.
Expected runtime is a few minutes with memory below 1 GiB. The default
runs every panel. `--part payments`, `cells`, `power`, `haar` or `rational`
selects the corresponding restricted domain, not a stronger conclusion.
No output file or success manifest is used as evidence.

The two retained assets are mathematical inputs, independently replayed:

- `assets/calibrations.json` contains the two exact progression integers,
  both full endpoint words, odd counts, gates, guards and original clock
  expressions. They are the literal inputs of L10051 and their constructed
  finite word certificates. The checker recomputes the native words by
  modular powers and independently composes both affine expressions.
- `assets/positive_witnesses.json` contains four numerical payments,
  the native but rank-ineligible 485/484 pair, and the complete power
  donor word from 242 to 719. The checker recomputes native letters,
  equality, complete divisors, ranks and all physical clocks.

The panels have these exact domains:

| panel | checked coverage | limitation |
| --- | --- | --- |
| payments | Endpoint words of lengths 902 and 13955; full and odd-half guard tests; fixed EOE source through 100000 bits for every d=-40,...,40; all four control cycles | No all-offset or complementary-original coverage follows from the finite panel; guard universality uses the written valuation proof. |
| cells | All 4096 source residues at length 12, neighbor offsets 1,...,24; diagonal tests for x,z=1,...,31, e=-3,...,3 through 40 steps; power tests A=3,...,12, d=-2,...,3 through 300 steps; complete lower-rank odd set for 27; carry construction d=1,...,64 | A native meeting still needs its full original price; a finite root list is not an infinite-source supplier. |
| power | Both seven-letter native residue maps; six-block codes at d=-48,...,48; exact positive rational root inequalities; source exponents 6,10,...,62 and donor exponents 1,...,256 through donor clock 10000 for the unequal-clock first test | The proof supplies universal inequalities; finite searches do not exclude all numerical or positive-integer survivors. |
| haar | Normalized updates for e=-16,...,16,c=-128,...,128; exact nine-bit holding distributions; zero-exponent controller c=-5000,...,5000; survival counts through 24 bits; sign conjugacy for e=-8,...,8,c=-100,...,100 | The universal almost-sure theorem is the written stopping-time proof, not sampling or finite enumeration. |
| rational | Complete shortest free-bit paths modulo 35; even first companion for sampled d=-1200,...,1200; full existing `window.py` certificates d=-80,...,80 | The first-letter obstruction is proved for all d in prose; the rational all-time certificates cover only the stated finite palette. |

Shared inherited data are read in place from
`wiki/research/models_computation/recursive_source_guards/evidence/assets/control_cycles.json`
and its `window_inputs.json`; the rational panel invokes that owner's
`util/window.py`. These are public-tree dependencies available in an
ordinary clone. No private workspace or discarded scratch is required.

The evidence supports author-recorded results L10050–L10053 and the
proved coordinate equivalence beside open L10054. It does not confer
independent verification or settle Collatz or GE_bin.
