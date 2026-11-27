---
name: research/g0_cycles/trace_integrality/admission_correlations/evidence
desc: "Exact small-cycle enumeration, selected-coordinate witnesses, field ratios and finite binomial checks."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:13:17Z
---

# research/g0_cycles/trace_integrality/admission_correlations/evidence

[[research/g0_cycles/trace_integrality/admission_correlations/_index|..]]

[[research/g0_cycles/trace_integrality/admission_correlations/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/admission_correlations/evidence/main.py
```

Allow ten seconds and one GiB in the prepared Python environment, including
SymPy. There is no network, private input or quick mode. All inputs and
expected words, norms and residues are explicit in `main.py`. The shared
Checker preserves every obligation under optimized Python and returns a
nonzero exit on failure. Only ignored `output/correlations.json` is written.

The checker enumerates every positive primitive 3x-1 cycle through odd
period seven and every positive primitive 5x+1 cycle through period three,
using the total-exponent bounds on the owning page. It checks literal
rows, all four nonfixed descending pairs, the residue 21 versus zero
at the selected root modulo 139, exact field ratios and norms, and the
binomial family at n=1,...,12 for both multipliers.

Negative ordinary controls follow by exact negation of the minus cycles.
Leastness of the three changed-forcing controls comes from L2650; its
large graph enumeration is outside this checker. Norm valuations do not
check separate nonunit modes. This finite experiment supplies neither a
universal binomial supplier nor a no-correlation barrier.
