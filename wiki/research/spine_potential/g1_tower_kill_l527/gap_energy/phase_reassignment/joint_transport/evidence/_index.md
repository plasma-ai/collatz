---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence
desc: Exact integer and rational checks for local phase prices, coupled signed witnesses, common-phase reduction and fixed-source counterfamilies.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:36:57Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/produce.py|produce.py]]: ...

***

This is author evidence for
[[theory/g1_tower/L3835_bank_elimination_price/_index|L3835's local price]],
[[theory/g1_tower/L3836_same_sign_split_budget/_index|L3836's split budget]],
[[theory/g1_tower/L3837_signed_terminal_gluing/_index|L3837's gluing formula]],
[[theory/g1_tower/L3838_joint_common_phase_price/_index|L3838's common-phase reduction]],
[[theory/g1_tower/L3839_coupled_phase_transport/_index|L3839's exact transfer and finite witness]],
[[theory/g1_tower/L3840_high_phase_norm_family/_index|L3840's high-height family]],
and [[theory/g1_tower/L3841_intermediate_coefficient_price/_index|L3841's composition price]].
The proofs, including the dependence on a fixed-dimensional published
arithmetic theorem, remain on their claim pages. Passing this program
confers no independent tier and proves no asymptotic upper constant.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/main.py
```

The default is the full deterministic check, normally under five minutes.
It also passes under `python -O`; all obligations raise on failure and
are aggregated by the shared Checker. Dependencies are the repository
Python environment, the standard library, and the existing public-tree
fixture generators in `phase_reassignment/evidence/arithmetic.py` and
the complete-block capacity evidence they load. Inputs resolve relative
to the files. No external service, private file, installation or cached
success is required. Disposable products go only to ignored `output/`.

## Checked domains and arithmetic

`util/residue_prices.py` checks 188160 forward residue cases per
multiplier, 36194 nonliteral bank comparisons for three and 36854 for
five, with 1832 literal cases kept separate. All 42 selected deep/CRT
comparisons reconstruct their original rows. It checks the entire
bank-elimination identity, including the common gcd; the split tests
check 2334 cases for three and 2289 for five. The fifteen finite integral
shared-height examples use K=4,6,8,10,12 for both toll signs at three
and positive toll at five. It also replays the seed-10741 counterexample,
the potential counterfamilies and the actual seed-seven affine banks.

`util/coupled.py` checks 11656 exact gluing identities for three and
11657 for five; 2114 and 2257 meet the strict terminal inequality
hypotheses. It compares nearest admissible candidates with 318780
finite progression points in its declared small coefficient box. This
is a finite check of the proved reduction, not a proof by enumeration.
The 32 optimized negative-three and positive-five cycle rows retain
every actual letter and the lattice y=1 modulo three for five.

`util/common_phase.py` performs 48000 exact general comparison checks:
for three, 22482 dominant and 1518 balanced; for five, 23317 dominant
and 683 balanced. A further 3888 cases per multiplier check the signed
difference specialization. Eleven fixed-source high-height examples and
fifteen cascade-price examples regenerate every integer from their small
parameters. The common phase, relative phase and endpoint factors are
never conflated. Integer powers, valuations and rational products decide
identities and inequalities. Floating logarithms format results only.

`util/replay.py` regenerates both original fixtures and their complete
terminal blocks. It reads 78 exact parameter records in the four JSON
assets and reconstructs both transfer coefficients, all original column
contributions, the full gcd, endpoint, nondegeneracy and H/W. It proves
the positive deep completed-block brackets by rational comparison.
It also checks the common-phase comparison on every witness, the eight
ordered staircase paths in `assets/ordered_staircases.json`, the gluing
endpoint-phase counterexample, and six fixed-cycle support calibrations.

## Witness provenance and optional discovery

The assets retain exact mathematical choices from deterministic finite
searches: fixture, original direction, captured divisor G, terminal phase
r and sign, source phase h and signed progression coefficient w. They
contain no cached norms or success flags. Replaying the existence and
reported norm bracket of a witness does not certify a global optimum.
The original complete rows are regenerated from the existing deep and CRT
fixtures rather than copied from search output.

`produce.py` optionally reruns a discovery domain and writes proposals
to `output/`; it is not the evidence entry point. Modes are `fixtures`,
`early`, `completed`, `completed_early`, and `beam` (with optional
`--signed`). The first four use terminal phases {1,N-b,floor(N/2)}
and both signs; the early-direction modes also use
max(1,pmin-floor(b/log2(3))) and its successor. The deep uncompleted
late-direction mode tests G=out(z), out(z)/26827 and 26827; CRT also
tests G=1. Other listed modes use full capture. Each selected source
phase uses the exact coefficient reduction and the infinite-phase bound;
no search over all r or all endpoint divisors is implied. In particular,
a tail upper bound above the attained finite value remains an upper bound.
The floating expression selecting the extra r values is a discovery
heuristic, not a mathematical decision in the replayed certificate.

The beam selects candidates using floating scores. Its accepted step
sequences are checked from scratch with exact arithmetic. The main check
does not rerun the beam or infer uniformity from its sample. No value of
an ineffective arithmetic constant is tested or supplied.
