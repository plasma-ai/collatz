---
name: theory/models_computation/source_elimination/L13122_nonminimal_joint_lift_bound
title: "Nonminimal joint lifts at the original price"
desc: "The complete two-wait lift coordinate is a ternary permutation; every payer for the prescribed source has first odd block at most4702."
tags: []
sources: []
id: "L13122"
statement: "For the positive ordinary N and n=(512*2^N-1129)/729 fixed by the binary-lift formula in the proof, put y=(16384*2^N-29567)/6561. Use native positive inverse maps E(x)=2x and O(x)=(2x-1)/3. For v>=1 let a_v be the least positive solution of 2^a*y=-1 modulo3^v and P_v=2*3^(v-1). Every admitted first wait is uniquely a=a_v+P_v*k, k>=0. Its state z_v(k)=2^v*(2^a*y+1)/3^v-1 satisfies v3(z_v(k)-z_v(j))=v3(k-j) for distinct k,j, and therefore permutes the residues modulo every3^w. For each fixed v,b,w>=1 the second block has exactly one k residue modulo3^w, and higher representatives strictly increase its endpoint. Every native E^a O^v E^b O^w ending at q<n obeys a<2N, v<=4702, 1<=b<w<N, and 0<=k<(2N-a_v)/P_v. No payer or all-source supplier is asserted."
status: "proved"
tier: 0
depends_on: ["L13113"]
created: "2026-10-30T11:19:32Z"
updated: 2026-10-30T11:28:32Z
---

# Nonminimal joint lifts at the original price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13122_nonminimal_joint_lift_bound/_proof|_proof]]: The exact lift isometry and a positive-integer price envelope give a complete first-block cutoff.

***

The [proof](_proof.md) and finite cutoff calculation are author-recorded,
tier0. This is a necessary restriction and exact guard decoder, not a
Collatz solution, independent verification or strictly weaker keystone.

**Dependency role.** [[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_index|The first-integer result supplies the prescribed ordinary input and the least fractional entry with its native source connection]].
The elementary permutation argument is derived here. The held one-block
nonpayment at this one entry is replayed by its own complete cutoff.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/joint_lifts|The research account states the moving-root obstruction, full clocks and remaining source-specific height problem]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/evidence/main.py --group joint
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/evidence/_index|The evidence owner defines the finite panels, exact input and unbounded proof bridges]].

## Roadmap

The stated decoder and necessary bound are complete at author standing.
An affordable ordinary root at the same source and arbitrary-original
transport remain open in the linked research sketch.
