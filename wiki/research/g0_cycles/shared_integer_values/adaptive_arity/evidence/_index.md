---
name: research/g0_cycles/shared_integer_values/adaptive_arity/evidence
desc: >-
  Complete exact replay of the all-rank four-value obstruction and small
  arities, its adaptive repairs, prefix zeros and literal integer controls.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/shared_integer_values/adaptive_arity/evidence

[[research/g0_cycles/shared_integer_values/adaptive_arity/_index|..]]

[[research/g0_cycles/shared_integer_values/adaptive_arity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/main.py
```

The default run checks the complete finite claim L2185. It reconstructs
every shared row from `assets/word.json`, checks the full all-rank balanced
four-value and signed arity-at-most-three absences, and checks the six-value
repair. Integer interval keys and exact composite residues cover all
possible smooth parts; the proof of coverage is on L2185's proof page.
The small brute-force comparisons check the same algorithms independently
of their candidate partition, within this author's evidence.

The executable also checks L2187's large-denominator prefix inequalities,
the rational and ordinary-integer-prefix zeros, the offset correction in
L2186, every required literal control, the complete affine-one tests
-40<=c<=40, and the bounded first tests described on the research page.
L2186 and L2187 have general proofs; finite evidence is not their warrant.

The full run takes several minutes, using less than 4 GiB and one thread.
All guards remain active under `python -O`. Failure returns nonzero;
success is reported by the shared Checker harness. No cached output,
private scratch file or external download is read. `--quick` omits both
large all-rank absence certificates and prints that reduced scope;
it cannot certify L2185. No outputs need to be retained to rerun a check.

`assets/README.md` and `util/README.md` describe the files in those
folders.
