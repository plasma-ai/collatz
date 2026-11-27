---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence
desc: "Exact native phases, finite censuses, signed carries and retained positive-filter certificates, including full endpoints, source-root exceptions and quadratic-delay witnesses."
tags: []
sources: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T10:25:51Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/_index|..]]

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/evidence/main.py`.
Add `-O` after `python` to check that optimization does not remove any
obligation. All arithmetic is integer or rational. Dependencies are the
repository's `tools.Checker` and `evidence_parser`, SymPy, Python's standard
library and the local `util/` modules. No optimization or lattice solver
is used by the retained check. No scratch files, network or cached
outputs are read. The default run is single-threaded, below 4 GiB, and
is expected to complete within a few minutes.

Default coverage:

- The least positive source and all guards of the 4374-macro resonance;
  its paid ternary phase, zero-run divisibility and signed floor comparison.
- Twelve compressed placements, certified by rational logarithm bounds.
- Every joint past/future phase pair through precision four and the exact
  growing-phase representative identity on those words.
- All positive sources below 2^60 with full no-000 tape of length at least
  23; all excess-five no-000 sources below 2^40; the late phase cover.
- The fixed five-difference repair witness, signed Pascal identities,
  positive higher and net carry witnesses, all determining words through
  column ten, and the 224-cell rectangle of one positive integer source.
- A 512-digit Thue-Morse source and one actual rational real progression,
  with the exact finite error bound below 0.062470.
- The complete all-positive-source lifetime census below 2^60, with no
  no-000 pruning, and the stated 3x-1 and 5x+1 control cycles.

Additional coverage for the filter and carry arguments:

- All 510 binary periods of lengths one through eight for the formal band;
  the centered-digit witness at source 132458812569720 and the zero
  filtered entrance at source 5568.
- Thirty exact four-point arc obstructions, including delayed first
  nonintegral coefficients, and nine separated square-block plants.
- Thirteen visible high-carry scales m=3,8,...,63. The complete 2600-source
  no-000 census contains 744275 visible nonzero contributions. Its initial
  height truncation failure is checked at source 6481985825410616,
  height 17, horizon 19, high residue 1.
- The finite-row Pascal comparison through time 512 and its first exact
  rounding-coherence failure at time 54, column 3.
- All available repeated words for 82 filters on five fixed positive
  sources, including the exact affine root branch and terminal endpoints.
- Forty retained positive integer rays and sixteen retained signed rays
  on four explicit 160-symbol words; kernel equations, primitive rays,
  coefficient bounds and every original-source price are recomputed.
- Removal of the factor 8x-9 at the same endpoint, and source 56 with
  filter (x-1)^2, inadmissible forcing -1 and its exact exceptional root.
- The quadratic-delay family a=3,5,9,17,33,65,71, its staircase and
  triangular separator at every phase boundary, optimal monomial and
  alternate-scale filters. One complete positive cylinder is replayed
  for each word; the last has 8094 binary digits.
- Six complementary block pairs on one 504-symbol positive cylinder,
  twenty-four exact affine matrices and forty primitive cofactor bounds.

`assets/filter_rays.json` contains mathematical inputs: the four complete
words and the integer coefficient vectors. The positive rays were found by
an optimization search and reconstructed over the rationals; the signed
rays were found by rational nullspace calculation and lattice reduction.
The retained checker trusts neither discovery procedure: it directly
recomputes each kernel equation, complete endpoint, integer divisibility,
rank and stated price from the inputs. The primitive rays are witnesses of
feasibility, not assertions of optimality. The quadratic-delay optimum has
its separate exact separator proof in L11861.

`--quick` omits both source censuses at 2^60 and the visible-carry census,
and replaces the all-positive height cutoff by 2^40; other checks remain. Every failed obligation
produces nonzero exit, including under `python -O`.

These finite checks support the explicit witnesses and finite statements.
The infinite and almost-sure statements in L11858-L11866 have analytic
proofs on their cards; the finite checks are not extrapolations of them.
The evidence proves no all-height logarithmic bound, infinite native exclusion,
almost-sure statement about integer tapes, independent verification tier,
or complete boundedness theorem. L11857's bounded-correction evidence has
its own entry point beside its analytic proof. The resonance owner's
existing evidence checks the complete alternative native output; the
present phase check adds only the stated original-source arithmetic.
