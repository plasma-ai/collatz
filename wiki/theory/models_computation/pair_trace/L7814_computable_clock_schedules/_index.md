---
name: theory/models_computation/pair_trace/L7814_computable_clock_schedules
desc: "Existence of finite or computable valid odd-clock or record-clock schedules is equivalent to no divergence."
tags: []
sources: []
id: L7814
statement: |
  Fix either the odd count or the original-source record count in L7808.
  For harmonic clocks q_y(j)=A_y/(A_y+j), the following are equivalent,
  using L6000: L529; existence of a finite positive schedule A_y whose
  Bellman inequality holds at every noncyclic positive input; and existence
  of such a schedule with positive integer values computed by a total program.
  Under L529, simulating each source to its first repeated value computes
  its maximum H(y), and A_y=1+H(y) is valid.
  For the prescribed schedule A_y=2^y, a global Bellman inequality would
  imply that every endpoint x on a distinct noncyclic prefix from y satisfies
  x+1<(3/2)^(2^(4*y^2*exp(8*K/3)+4)), K=8/(1-2^(-1/40)).
  The prescribed schedule itself is not proved valid.
status: proved
tier: 0
depends_on: [L7808, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:03:58Z
---

# theory/models_computation/pair_trace/L7814_computable_clock_schedules

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7814_computable_clock_schedules/_proof|_proof]]: Proof of L7814 at author standing, with the stated hypotheses and limitations.

***

The [proof](_proof.md) establishes the stated result at author standing. No independent review or formal verification is claimed.

The existence of a computable height bound is not an extra obstruction
under L529. A particular elementary schedule, specified growth rate,
or least aggregate schedule does not follow from this equivalence.

**Dependency roles.** [[theory/models_computation/pair_trace/L7808_odd_record_clock_transfer/_index|L7808 proves coercivity, transfer and the sufficient sourcewise threshold]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds completion on every distinct prefix]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite inputs and source-tail enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The executable checks do not establish a global Bellman inequality or an
asymptotic no-divergence statement.

## Roadmap

The stated result is proved at tier 0. No further obligation is claimed for this statement.
The [[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining no-divergence input]].
