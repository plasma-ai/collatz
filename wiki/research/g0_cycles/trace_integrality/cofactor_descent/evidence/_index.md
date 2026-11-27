---
name: research/g0_cycles/trace_integrality/cofactor_descent/evidence
desc: "Reproducible exact geometry, boundary, changed-forcing and ordinary finite-trajectory checks."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:46:03Z
---

# research/g0_cycles/trace_integrality/cofactor_descent/evidence

[[research/g0_cycles/trace_integrality/cofactor_descent/_index|..]]

[[research/g0_cycles/trace_integrality/cofactor_descent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_descent/evidence/main.py
```

Allow two minutes and one GiB in the prepared Python environment. There
is no network, external checkout, private input, compiler or quick mode.
The entry point runs every helper sequentially, propagates failures
through the shared Checker, and writes only ignored `output/`. Explicit
exceptions preserve all mathematical checks under optimized Python.

`assets/far_sources.json` retains 529 exact integer cycle seeds with
forcing, minimum, maximum, period and low-state count q. The helper
reconstructs every cycle and checks these input fields. These are finite
test inputs, not a claimed exhaustive class or a certificate of leastness.
The three near changed-forcing cycles are read from the existing corpus
path `wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/assets/least_sources.json`.
Only their literal rows and stated cofactor data are needed here; their
global leastness is not a premise of the halving obstruction.

The six helpers cover:

- `geometry.py`: all 310269 declared two-run seams; the formal order
  test at every K<=10000, A=ceil(K log_2 3), p<=40; every tested Farey
  rank interval; all 529 far inputs; and all 27626 positive words with
  coprime 2<=K<=9 and K<A<2K in the gap correspondence.
- `boundary.py`: every legal one- and two-gap deletion and legal
  one-gap exchange for the stated controls, using the full residual
  modulus and reconstructing literal rows of admitted targets.
- `unbounded.py`: the explicit family at K=7,11,17,23,41,113,307,
  including exact exponents, closure, spread and full-D unit carries.
- `halving.py`: every smaller return in the declared correction class
  for the signed, multiplier and changed-forcing inputs; original rank
  and the noncanonical fixed-point scale control are checked.
- `shadows.py`: three actual ordinary integer trajectories eliminating
  all corrections of size at most three; every source row and each
  candidate's first failure are recomputed.
- `half_complete.py`: the complete periodic half-lattice classes of
  the three retained controls, with 44,846,2601 initial candidates;
  bounded correction graphs at caps 3,7,31,127,511,2047.

Dependencies between helpers are rebuilt within the same invocation.
Generated JSON is disposable output, never a retained PASS certificate.
The finite 44-seed exhaustion is a load-bearing input to L2658's written
graph and shadow reduction; the other finite tests check their stated
domains. Infinite conclusions require the recorded proofs, and no
independent verification or ordinary periodic counterexample is claimed.
