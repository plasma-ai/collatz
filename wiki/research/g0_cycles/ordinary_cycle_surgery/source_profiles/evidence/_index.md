---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence
desc: "Portable exact source-profile, donor, shadow, support-induction and finite-window checks with retained integer witnesses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:14:03Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py
```

The full check takes about ten seconds on one processor and stays below
one GiB in the measured run. It uses exact Python integers and fractions,
the standard library and the repository Checker harness. Every failed
obligation exits nonzero with optimized Python as well. There is no
reduced quick mode; the default performs the complete declared tests.

## Inputs and provenance

The six rational source words are read from the enclosing surgery
owner's evidence/assets/sources.json. Its helper_controls.json supplies
the four native sign/multiplier controls. Both paths resolve relative to
the script, independently of the current directory. The optional
--source-assets argument is only for an explicit relocation of the package.

Local assets/guarded_source.json retains the discovered primitive
K17,A27 word, its exact source phases, determinant, divisor and forcing.
The discovery search is unnecessary: the checker verifies these input
properties and exhausts all 252 donor choices itself.

Local assets/target_witnesses.json retains the selected minimal/maximal
join targets, larger-family targets and all 230 nontrivial-divisor source
targets in the K17,A27 cell. They are author constructions. The checker
reconstructs whole numerators, literal rows and complete declared domains,
then checks agreement with these exact words. They are useful witnesses,
not cached success output.

Local assets/expected_clauses.json gives the finite numerical conclusions
asserted by the research pages. Every value is compared against a fresh
complete computation. No PASS log, private path, per-file hash or external
service is an input. Reproducible products go only under ignored output/.

## Checked scope

- Every rotation pair and all shifts between crossing extrema, with all
  target recuts, constant clipping, all-rotation sorting and legal reflection
  on the six sources and four controls.
- Exact relaxed binary shadows, complete one/two donor exchanges, and
  native paths capped at 4096 rows or 2048 state bits. Reaching a cap is
  explicitly unresolved; it is not a nonreturn or divergence proof.
- Complete donor joins for S1, S2 and V7, including loss histograms and
  exact full-word witnesses. Separate direct enumeration checks the join on
  170 positive binary words of lengths two through eight and 1324 targets.
- Complete declared small binary necklace symmetry tests; dihedral,
  complement and numerator-moment calculations; the primitive 252-choice
  singleton and its doubled 184756-choice singleton; exact modular donor
  interpolation and its full root scan modulo 71.
- Both complete larger target families on the guard: 8953 ternary choices
  and 92378 positive compositions. Every one of the 1144 binary rotation
  classes at K17,A27 is checked. For its 230 sources with G>1 the search
  stops at the first nonidentity target; no full target census per source
  is claimed. G=1 admission is automatic.
- All 318 integer induction bases for the binary six-edit exclusion,
  the infinite-range comparisons, conservative support examples and exact
  boundary-flux identities on the retained target witnesses.
- Every rational local-rule kernel of widths one through four and every
  possible current-letter position, using exact elimination.

The helper stages pass fresh results in memory; importing them performs
no arithmetic search or file write. The main harness invokes every stage
and propagates failures. Exact finite checks support
[[theory/g0_cycles/L2944_guarded_binary_donor_supplier/_index|the guarded
refutation]] and calibrate the
[[theory/g0_cycles/L2941_binary_donor_block_consumer/_index|block consumer]].
The infinite conclusions of
[[theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity/_index|the support
bound]] and
[[theory/g0_cycles/L2943_one_preserving_local_affine_rigidity/_index|the local-rule
theorem]] require their written reductions; a finite run alone proves
neither. L2942's previously retained minimum certificates are not rederived
by this driver. All work remains at author standing.
