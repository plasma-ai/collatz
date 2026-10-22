---
name: theory/g2_divergence/L888_long_run_local_coalescence/evidence
desc: |
  Exact rational-shadow stopping bounds, complete short-word comparisons,
  and literal long-run tests of the two permitted smaller predecessors.
tags: []
sources: []
created: 2026-10-21T12:39:23Z
updated: 2026-10-21T12:39:23Z
---

# theory/g2_divergence/L888_long_run_local_coalescence/evidence

[[theory/g2_divergence/L888_long_run_local_coalescence/_index|..]]

[[theory/g2_divergence/L888_long_run_local_coalescence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L888_long_run_local_coalescence/evidence/main.py
```

Full and quick modes have the same deterministic finite coverage and
write no files. The implementation uses exact integers and fractions,
the standard library and `tools`. Expected runtime is under a minute.

For every `e=1,...,7`, the driver enumerates all shadow candidates
from the proof's interval (2), stopping only at `-1` or after `e+1`
even steps. An exceeded analytic bound raises an error. Their exact
maximum stopping times are respectively `3,8,13,17,22,26,30`.
These numbers are finite computations, not asserted optimal thresholds
for the claim.

For `e=1,...,3`, `d=1,...,10` and three explicit admissible odd cores
at each pair, a separate enumeration of every binary word finds all
same-horizon predecessors in `[1,n]`. Literal iteration checks every
accepted word. Where the computed shadow bound applies, the set agrees
with the stated neighbors. The control `21 -> 32 -> 16 -> 8` and
`6 -> 3 -> 5 -> 8` records why the depth restriction cannot simply
be deleted.

For `e=1,...,5`, depths `N_e,N_e+1` and six admissible odd cores
at each pair, the driver literally executes every integer candidate
in the proved carry interval and both explicit competitors. It also
compares the first `d` parities with each candidate's rational shadow.
This last enumeration depends on the proof for the reduction to its
finite candidate set. The independent all-word leg covers only its
specified short domain.

The uniform argument is in the owning proof. These checks make no
claim about divergent orbits, earlier prefixes, or arbitrary extra
elapsed time. They are author evidence and confer no independent tier.
