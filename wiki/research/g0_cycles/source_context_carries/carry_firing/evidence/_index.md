---
name: research/g0_cycles/source_context_carries/carry_firing/evidence
desc: "Portable exact replay of stable carries, prescribed firing paths, and complete declared rotation spans."
tags: []
sources: []
created: 2026-10-30T07:50:00Z
updated: 2026-10-30T08:02:20Z
---

# research/g0_cycles/source_context_carries/carry_firing/evidence

[[research/g0_cycles/source_context_carries/carry_firing/_index|..]]

[[research/g0_cycles/source_context_carries/carry_firing/evidence/main.py|main.py]]: ...

***

From the repository environment run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/carry_firing/evidence/main.py
```

The default and quick flag run the same complete declared domains.
Runtime is a few minutes. Dependencies are the standard library,
the repository `tools` harness, SymPy and Z3 from the locked environment.
Every stage is recomputed before its consumers run. All paths resolve from
the evidence files; generated JSON and stage logs go to ignored `output/`.
Rejecting checks remain active under optimized Python, and an exception,
failed expected result, or unresolved required solver decision fails the run.
No cached success is accepted.

The exact inputs are:

- `assets/words.json`: the long native test words, retained also by the
  [source-context evidence](../../evidence/_index.md).
- `assets/profiles.json`: five prescribed source/height/multiplier records.
  Literal targets, native forcing, load classes, lift and firing scripts
  are recomputed rather than taken from saved output.
- `assets/full_span_target.json`: the admitted seventeen-letter full-span
  witness. The run checks its literal word, native target and the span's
  full rank independently of any saved solver verdict.

The helpers recompute the seven stable-carry domains, their progression
obstructions and $180$ residual affine pairs; the complete declared small
integer-neighbour domains; five prescribed lifted realizations; three
target-free firing orders over all declared loads; every unit state at
the paid loads; $1995$ real pair-envelope spans; and $105$ consecutive
triple spans. Separate author implementations compare the small span
enumerations and replay literal rows and crossing bounds.

The final stable-span stage checks the original, one-rotation and
two-rotation repairs to both forty-letter spans at their complete type
height bounds, plus the five-rotation repairs through height three.
Those eight required decisions must all be UNSAT. The full-height
five-rotation cases remain unresolved and are not silently included in
the claimed domain. The helper `util/stable_span.py` exposes that wider
search separately, and records UNKNOWN without converting it into a
mathematical conclusion.

The [finite-experiment page](../finite_experiments.md) states each outcome
and its scope. L13114--L13116 have separate uniform author proofs; these
computations do not establish ordinary profile selection, cycle exclusion,
or an independent verification tier.
