---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence
desc: "Exact literal witnesses, native chart failures, ten complete phase-graph boxes and finite bridge checks."
tags: []
sources: []
created: 2026-10-29T11:16:16Z
updated: 2026-10-29T11:19:00Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/main.py

The driver uses Python integers and fractions, local helpers and the
shared repository Checker. It is intended to finish in a few minutes
on one CPU. Default coverage is all nine named obligations below.
The optional --quick mode omits graph and bridge enumeration, reporting
that reduced scope. Checks remain active under Python optimization;
failures propagate to a nonzero exit. Disposable products go only to
ignored output/.

## Checked scope

- The literal $H_{121/256}$ extension through $a=40$, its exact
  counterexamples, the small ordinary-start exclusion, and the
  contracting-block minimum counterexample.
- The complete anchor-slope classification and residual intersection;
  both slope-37 identities and commutation.
- L12422's four identities, composed samples through $r=20$, and the
  exact positive variable-count word $R_2R_1^{13}$. The all-count
  grammar and minimum selector are proved in the
  [[theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier/_proof|written proof]],
  not by those samples.
- The exact native orbits in assets/chart_failures.json, including
  the two deciding above-33 failures and the transient native-five dip.
- Every chart on the five exact inputs in assets/chart_families.json,
  with the stated finite caps, and the full affine identity for each
  accepted eventual cycle. This file retains source words, complete
  chart outcomes and one exact accepted witness where available.
  The remaining accepted witnesses are deterministically regenerated.
- Every closed affine path retained in assets/panels.json, including
  literal edges, equality of both clocks, primitive period doubling,
  recurrent dips and native-thirteen period tripling.
- All compositions in the repeated-clock panels stated on
  [run_extensions](../run_extensions.md).
- The complete suffix bridge test with $1\le a_0,c\le6$.
- Every vertex and edge in the ten finite actual-source graph boxes
  declared in assets/panels.json, with exact cyclic-component and
  recurrent-dip counts.

The mathematical inputs were obtained by exact source-word, affine-state
and native-orbit enumeration. They are checked from their words and
formulas; a stored successful result is never accepted in place of
recomputation. Graph witnesses are checked directly even in quick mode;
absence claims require the full enumeration.

The optional exploratory helper util/chart_repair.py reproduces the
stopping search for the two above-33 failures and writes only to output/.
Its 2000-step cap leaves some trajectories unresolved; the default
driver instead rechecks the exact retained counterexample orbits.
The other search helpers retain their finite input domains in code.

These checks establish their stated exact witnesses and finite scopes
at author-recorded standing. They do not produce an ordinary
nontrivial source, universal source-conditioned selection, fixed-support
payment, original primitive-rank descent, or an independent tier.
