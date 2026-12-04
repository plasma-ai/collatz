---
name: research/models_computation/native_quotient/evidence
desc: Exact native payment certificates, rank and carry obstructions, binary-language inequalities, Haar algebra and rational calibration.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-10-28T22:13:47Z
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
runs every panel. `--part payments`, `cells`, `power`, `haar`, `rational`, `survivors`, `incoming`, `exits`, `closure`, `analytic` or `late_power`
selects the corresponding restricted domain, not a stronger conclusion.
No output file or success manifest is used as evidence.

The retained assets are mathematical inputs, separately replayed.
The guard parameters, source 603 and signed witness are exact literal
inputs in the relevant helpers, derived by affine composition and finite
inverse search; no discarded output file is read:

- `assets/calibrations.json` contains the two exact progression integers,
  both full endpoint words, odd counts, gates, guards and original clock
  expressions. They are the literal inputs of L10051 and their constructed
  finite word certificates. The checker recomputes the native words by
  modular powers and independently composes both affine expressions.
- `assets/positive_witnesses.json` contains four numerical payments,
  the native but rank-ineligible 485/484 pair, and the complete power
  donor word from 242 to 719. The checker recomputes native letters,
  equality, complete divisors, ranks and all physical clocks.

The additional `assets/late_power_words.json` holds the two exact
180-letter terminal words, their affine constant and seven ordinary
contrary CRT inputs. The checker recomposes the words, reconstructs each
native progression, tests the sharp half-guard and retains the original
rank and head clocks. No private input or discovery-search output is read.

The panels have these exact domains:

| panel | checked coverage | limitation |
| --- | --- | --- |
| payments | Endpoint words of lengths 902 and 13955; full and odd-half guard tests; fixed EOE source through 100000 bits for every d=-40,...,40; all four control cycles | No all-offset or complementary-original coverage follows from the finite panel; guard universality uses the written valuation proof. |
| cells | All 4096 source residues at length 12, neighbor offsets 1,...,24; diagonal tests for x,z=1,...,31, e=-3,...,3 through 40 steps; power tests A=3,...,12, d=-2,...,3 through 300 steps; complete lower-rank odd set for 27; carry construction d=1,...,64 | A native meeting still needs its full original price; a finite root list is not an infinite-source supplier. |
| power | Both seven-letter native residue maps; six-block codes at d=-48,...,48; exact positive rational root inequalities; source exponents 6,10,...,62 and donor exponents 1,...,256 through donor clock 10000 for the unequal-clock first test | The proof supplies universal inequalities; finite searches do not exclude all numerical or positive-integer survivors. |
| haar | Normalized updates for e=-16,...,16,c=-128,...,128; exact nine-bit holding distributions; zero-exponent controller c=-5000,...,5000; survival counts through 24 bits; sign conjugacy for e=-8,...,8,c=-100,...,100 | The universal almost-sure theorem is the written stopping-time proof, not sampling or finite enumeration. |
| rational | Complete shortest free-bit paths modulo 35; even first companion for sampled d=-1200,...,1200; full existing `window.py` certificates d=-80,...,80 | The first-letter obstruction is proved for all d in prose; the rational all-time certificates cover only the stated finite palette. |
| survivors | All signed switch words of lengths 1 through 8 at both signs; 1715 repeated-window identities; all 2^m ceiling cells for m<=18; all four additional native block maps over every residue modulo 8 or 2048, 64 positive lifts per branch and both continued-domain directions for u<3q | No infinite positive survivor is constructed or excluded; nearest-integer equivalence and repetition bounds use the written proof. |
| incoming | The three exact donor progressions on parameters 0,...,1023 and powers 2^k, k=1,...,32, and 3^k, k=1,...,20; 255 finite GE extensions for each entry family; exact stable ternary phases; 28151 one-even source-clock checks; all 540 stated general-entry tests through even budget six | Universal progression and late-guard assertions use their proved reductions; the finite entry census is limited to its even budget and source windows. |
| exits | Every odd original with rank below the ranks of 603,1371,1627,2139,2395; every donor followed to literal 1--2 closure; complete source prefix, full ranks and earliest eligible meeting | The all-donor/all-clock assertion is restricted to these fixed originals; the fiber and even-alias proof supplies completeness. |

The additional panels have the following finite scopes:

| panel | checked coverage | limitation |
| --- | --- | --- |
| closure | Canonical heads for1..10000; complete rank-below-28 odd fibers and their entire terminating trajectories; source27 entries11/26 and rank-drop57;78670 corrected offset/conjugacy cases; all2^k cells through16 for q=8,16,32; the full fourteen-block carry witness;160 steps of the full-domain q=2 control | No finite cell count excludes infinite survival. The rank certificate uses the fiber/even-alias proof for its all-donor-clock scope. |
| analytic | Exact rational approximants on the fixed originals107 and11090041; every Hankel size1..24 for each of three targets,1728 literal native blocks and92 additional approximants;96 steps of the q=2 control; all four full comparison cycles | Infinite pole limits and arbitrary-size determinant formulas use the written proofs. No eventual fixed-original estimate is checked. |
| late_power | Complete180-letter source and donor maps,13 native guarded j values including all seven CRT inputs, sharp first half-guard mismatch at180, exact entrance and original-price constants | The universal proper guard uses the exponent-valuation proof; there is no all-j or all-original coverage conclusion. |

Shared inherited data are read in place from
`wiki/research/models_computation/recursive_source_guards/evidence/assets/control_cycles.json`
and its `window_inputs.json`; the rational panel invokes that owner's
`util/window.py`. These are public-tree dependencies available in an
ordinary clone. No private workspace or discarded scratch is required.

The evidence supports author-recorded results L10050–L10053 and
L10055–L10058 and L10061–L10064, and the coordinate equivalences beside open L10054,
L10059 and L10060. Helpers `signed_survivors.py`, `survivor_targets.py`,
`priced_guards.py`, `entry_budget.py` and `complete_donors.py` implement the
incoming and survivor panels. Helpers `closure_checks.py`, `analytic_carry.py`
and `late_power.py` implement the additional rank, analytic and guarded
calibration checks. It does not confer independent verification or
settle Collatz or any of the three whole positive-integer survivor targets.
