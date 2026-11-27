---
name: research/minimum_source_descent/evidence
desc: "Exact reproducible head, compiler, switching and native-incidence checks, with explicit finite scope."
tags: []
sources: []
created: 2026-10-29T12:42:19Z
updated: 2026-10-29T12:42:19Z
---

# research/minimum_source_descent/evidence

[[research/minimum_source_descent/_index|..]]

[[research/minimum_source_descent/evidence/main.py|main.py]]: ...

***

The entry point checks the finite evidence for
[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_index|L12172]],
[[theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_index|L12173]]
and [[theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_index|L12174]],
and rebuilds the [[research/minimum_source_descent/finite_tests|declared finite diagnostics]].
Run from the repository root:

```sh
uv run --no-sync python wiki/research/minimum_source_descent/evidence/main.py
```

The full run takes a few minutes on a single CPU and uses well below 1 GiB
on the tested inputs. It also runs with `python -O`: failed mathematical
obligations raise explicit exceptions, and the shared Checker returns a
nonzero exit for any failed leg. No bare assertions carry a check. Optional
`--quick` retains the zero-surplus checks, Q=4 compiler, exact head witnesses,
native controls, first switching depth, the fixed non-merging chain witness,
and paid reservoir controls. It omits Q=6, the second switching depth, the
full chain census and the broader finite incidence diagnostics. The mode is
visible in the generated output filename and its checked legs.

## Checked clauses and inputs

`main.py` constructs the complete binary word sets and uses `util/` for:

- Exact carries, deposits, positive source cylinders and literal trajectories.
- The native 3x-1 potential on integers 2 through 100000; all 4427 positive
  length-14 zero-surplus certificates; complete inverse comparisons on all
  63 tails of lengths one through six.
- The finite normal-form compiler at Q=4 and Q=6; all added native word-cell
  certificates, named residue witnesses, and complete inverse comparisons on
  1296 and 11664 small native cells.
- Both exact guarded head identities of L12174, least integer witnesses,
  prefix-clock conditions, and its bounded zero-surplus absence. The complete
  inverse search is separately checked against direct head enumeration on
  45 native cells.
- Native carries and known cycles for shortcut 3x-1 and 5x+1. The maps use
  their own constants and head prices.
- The fixed A/AB affine table, its ABB carry obstruction, all-slope
  lookahead searches through depth three on {A,AB,ABB}, and 3360 literal
  transitions of contracting {A,AB} lookahead-one families.
- The exact signed pure-scaling first-exit census and 120 declared nested
  tapes; literal signed-state paths and the fixed 29/32 counterexample to
  universal formal extinction.
- Four paid reservoir certificates, including a head into a contracting
  lookahead tie after BB, with complete source words and original prices.
- The K=9 and K=12 bounded head catalogues, the four fixed-word native
  incidence tests, finite first arrivals over 64 and 512 words, the q<=10
  normal-form family probe, and three source-zero reservoir models on the
  declared 62-word input corpus.

The input file `assets/tail_words.json` contains the full finite words whose
generation and use are specified on the finite-tests page. All other inputs
are explicit small words, exact integers and finite ranges in the entry
point. Required witnesses and counts are recomputed; no saved output is
read as a certificate. The program writes only small summaries under ignored
`output/`. The large lists of derived word-cell witnesses need not be stored:
the entry point regenerates and literally checks them on every full run.

Arithmetic is Python arbitrary-precision integers and Fraction. Only the
bounded vectorized pure-scaling census uses NumPy int64. Its inputs have
length14, successor length at most24, deposits at most3^23, and bounded
products well inside int64. The scalar decoder and literal paths provide
separate checks of its returned classes. The standard repository environment
supplies Python, NumPy and the shared Checker; no downloaded data or machine
paths are required.

## Logical limits and verification

This is author evidence. Algorithmic cross-checks do not establish an
independent review tier. Counts are pinned for their declared ranges, so
missing words, changed residues or incomplete execution fail the entry point.
Named complete witnesses additionally detect shifts that aggregate counts
could miss. Literal parity, positivity and full-clock checks are performed
before a certificate is accepted.

The all-length reductions for the two head classifications are the proofs
on their claim pages. The general inverse search is finite because the odd
budget and the best remaining odd clock impose an exact even-count bound;
its reduction is also written in L12174's proof. The symbolic macro solver
checks all finite carry assignments; it only omits rechecking unchanged
edges during descent and rechecks all edges when fixing a slope and at each
leaf. A null is scoped to its stated compiler and budget.

None of these finite tests proves existence of an infinite ordinary source,
an all-q zero-cell barrier, minimum-specific confinement, E_min9 or H1
DOMAIN. Those obligations remain in the owning research sketch.
