---
name: research/models_computation/weak_proper_interpretations/transfer_barriers/evidence
desc: "Exact finite interface checks; the infinite mathematical arguments retain author standing."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:27:12Z
---

# research/models_computation/weak_proper_interpretations/transfer_barriers/evidence

[[research/models_computation/weak_proper_interpretations/transfer_barriers/_index|..]]

[[research/models_computation/weak_proper_interpretations/transfer_barriers/evidence/main.py|main.py]]: ...

[[research/models_computation/weak_proper_interpretations/transfer_barriers/evidence/produce.py|produce.py]]: ...

***

## Coverage and command

Run `uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/transfer_barriers/evidence/main.py` from the
repository root. The same command with `python -O` keeps every obligation
active. The standard repository environment supplies the shared Checker;
the barrier tests additionally use NumPy. Arithmetic checks use exact integers,
rationals, or exact pairs representing a+b*sqrt(2). Displayed numerical
probabilities are observations; their tested inequalities use integer sums.
All random samples use fixed seeds. Run products go only to ignored `output/`.

The required legs are `barrier_checks.py`, `farkas_control.py`.
They test the finite domains and witnesses stated on the owning pages. These
checks do not verify a limit theorem, a whole Collatz claim, or a solver UNSAT
assertion. The mathematical witnesses and relevant arctic entries are
specified directly in the two legs. No source image or cached success
is an input. The residual pair and all three adversarial set counts are
pinned to the witnesses in the prose. Expected runtime is under one minute
on an ordinary workstation.

## Optional fixed-support discovery

`produce.py` reconstructs a fixed-support QF_LRA problem from L5985's
`necessary_formula.json`. With `--mode actual` it keeps all 87 comparisons,
the weak zero guard, the leading-state drop, the 7/12 one-digit cycle
filter and the applicable 4/9 self-sum condition. The auxiliary initial
sorting convention is omitted, which relaxes the necessary problem.
With `--mode reset` it instead imposes strict negative zero-cycle
potentials, a common fixed state, and odd tail comparisons through 63,
with necessary one-digit rate at least 1. Neither mode bounds weights
or initialization unless the explicit `--box` option is used.

The one-digit condition enumerates the max policies and requires every
reachable cycle to have the prescribed mean. Difference constraints
identify this with the region-and-potential form for that policy. This
is a necessary filter from L5980 and L5986, not a proof of universal
weakness. SAT candidates are replayed in exact rational arithmetic;
UNSAT and UNKNOWN are solver observations without an independently
checked certificate. UNKNOWN never means infeasible.

For example, from the repository root run
`uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/transfer_barriers/evidence/produce.py --mode actual --indices 0,6,337 --timeout 5000`.
The timeout is in milliseconds per profile. The repository Z3 dependency
is required. This optional search is not part of `main.py`; it writes
only to ignored `output/` or the explicitly supplied `--outdir`. Its
products are proposals, never evidence by themselves.
