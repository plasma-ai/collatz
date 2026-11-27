---
name: theory/models_computation/pair_trace/L6005_height_model_constant_obstruction
desc: "The height-conditioned square-root survival bound fails for every constant at most 17/2."
tags: []
sources: []
id: L6005
statement: |
  With S_N and mu_N defined in L6004, S_16(55)=2 and
   mu_16(6,49)<=29357014177405/562949953421312=:u.
   One has 2>u and (2-u)^2>(17/2)^2*u. Hence
   S_16(55)>mu_16(6,49)+kappa*sqrt(mu_16(6,49))
   for every 0<=kappa<=17/2. This does not exclude larger constants.
status: proved
tier: 0
depends_on: [L6004]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T06:07:30Z
---

# theory/models_computation/pair_trace/L6005_height_model_constant_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/_proof|_proof]]: Proof of L6005: The height-conditioned square-root survival bound fails for every constant at most 17/2.

[[theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/evidence/_index|evidence/]]: An exact word-count upper bound refutes every height-model constant at most seventeen halves.

***

**Dependency role.** [[theory/models_computation/pair_trace/L6004_signed_survival_transport/_index|L6004 supplies the precise height-conditioned supplier being tested]].
The failure uses the actual starts 27 and 31 in I_16. It does not
refute the per-interval existence of a larger finite constant, which
remains equivalent to convergence.

## Verification

Author-recorded; no independent tier is asserted. Read [the complete argument](_proof.md). From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6005_height_model_constant_obstruction/evidence/main.py`.

## Roadmap

The stated result is proved at author standing. [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|The survival-transport sketch]] states the remaining all-horizon obligations.
