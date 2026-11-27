---
name: research/models_computation/weak_proper_interpretations/evidence
desc: "Exact paths and carry-boundary checks, with optional subsequence and real matrix discovery tools."
tags: []
sources: []
created: 2026-10-26T16:48:23Z
updated: 2026-10-26T19:30:38Z
---

# research/models_computation/weak_proper_interpretations/evidence

[[research/models_computation/weak_proper_interpretations/_index|..]]

[[research/models_computation/weak_proper_interpretations/evidence/main.py|main.py]]: ...

[[research/models_computation/weak_proper_interpretations/evidence/produce.py|produce.py]]: ...

[[research/models_computation/weak_proper_interpretations/evidence/produce_norm.py|produce_norm.py]]: ...

***

`main.py` checks the exact integer paths used by the format obstructions,
the bounded 3x-1 and 5x+1 control cycles, the three-carry arithmetic relation
through 10000, and its noncommuting matrix boundary convention through 128.
It uses the repository `Checker`, integer arithmetic, and a few seconds.
The general arithmetic invariant is proved in the matrix construction note;
these finite tests supply neither an invariant cone nor global weakness.

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/evidence/main.py
```

The L5317 and L5318 claim evidence owns the rational norm witness and
homogeneous interpolation counterexample, respectively. It is not duplicated
here.

`produce_norm.py` is an optional exact nonlinear-real discovery problem,
using Z3: ten variables and 26 constraints, or 27 constraints when the
41-to-167 endpoint is included. It prints a proposed model or solver status;
it is not an evidence entry point. A timeout means unknown, and a proposed
finite model would still need exact validation and all-context weakness.

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/evidence/produce_norm.py --timeout-ms 15000
```

`produce.py` generates necessary finite and leading-context inequalities,
then runs a numerical dual linear program. It writes only a proposed input
or numerical solver status. It is not an evidence entry point and proves
nothing by exit status. `util/reconstruct.py INPUT OUTPUT` reconstructs a
proposed support over exact rationals into a separate output; it still does
not independently validate the row semantics. The retained quartic claim
owns the complete exact consumer for its accepted certificate.

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/evidence/produce.py 5 2 --target-degree 4 --timeout 90
```

The default destination is the ignored `output/proposed_duals.json` beside
the script. An explicit output argument may name disposable working storage.
Dependencies are NumPy and SciPy for discovery, SymPy for exact support
reconstruction, and the standard library. Native solver threading should be
limited by the caller. Larger degrees or context bounds require explicit
resource limits. A timeout or infeasible numerical status is not a proof of
an infinite mathematical claim.
