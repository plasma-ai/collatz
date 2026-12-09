---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b
desc: |
  Stage-(b) legs: the pre-registered formulations, the 72-rule
  digit schema (RULE_SCHEMA.md), the literal and typed rewrite
  smokes, the 223-rule compact typed system with the binary quota
  tape, the static controller audit, the encoding-lemma /
  bridge-scope / malformed-factoring notes, the integer-exact
  quota-gap certificate, and the fresh stage-(a) rerun wrapper; each
  leg writes its verdict JSON to the output path it is given.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-12-09T06:58:27Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/COUNTER_COMPRESSION_FORMULATION|COUNTER_COMPRESSION_FORMULATION]]: Pre-registration for the binary capital tape — 91 carry/borrow rules
implementing +581 and conditional -1419 with acceptance iff capital
>= 1419, and the exhaustive test plan.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/DEEPENING_FORMULATION|DEEPENING_FORMULATION]]: Pre-registration for the literal token-rewrite engine — the
rule-generation recipe, the two-token left-side bound, and the pass
criteria.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/DOOR_BRIDGE_FORMULATION|DOOR_BRIDGE_FORMULATION]]: Pre-registration for the bridge-scope analysis — the quota-sign
question, the exact integer comparison to certify, and the scope
boundaries of the soundness implication.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/DOOR_BRIDGE_SCOPE|DOOR_BRIDGE_SCOPE]]: Why certificate soundness does not need the malformed-string
converse, and the conditional one-way bridge — all-string
termination plus the filed M2/E-prime interfaces force the corner
parity event; the quota gap is certified by 3^3419 < 2^5419.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/ENCODING_LEMMA_AUDIT|ENCODING_LEMMA_AUDIT]]: The prefix invariant and unique-carry lemma proved for the schema,
the barrier comparison (nonregularity, twin, ghost), and the
remaining obligations isolated.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/FORMULATION|FORMULATION]]: Stage-(b) pre-registered formulation — the mixed-base carrier, the
local +1 deposit, and the smoke-test acceptance criteria.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/MALFORMED_AUDIT_FORMULATION|MALFORMED_AUDIT_FORMULATION]]: Pre-registration for the static controller-factorization audit over
all 223 compact rules.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/MALFORMED_FACTORING_CANDIDATE|MALFORMED_FACTORING_CANDIDATE]]: The arbitrary-string factorization argument (candidate) — controller
uniqueness and delimiter preservation reduce malformed strings to
audited intervals; interval isolation is named the unaudited weakest
step.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/RULE_SCHEMA|RULE_SCHEMA]]: The 72 mixed-base digit-transition rules (3r+a = qy+r', q in {4,8})
with the carry-state bound and parity head, drafted before execution.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/TYPED_DEEPENING_FORMULATION|TYPED_DEEPENING_FORMULATION]]: Pre-registration for the full typed round-to-round handoff smoke —
odd handoff, even parity-fire, and underflow-block acceptance
criteria.

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/binary_counter_rules.json|binary_counter_rules.json]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/binary_counter_smoke.py|binary_counter_smoke.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/bridge_arithmetic_check.py|bridge_arithmetic_check.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/compact_typed_rules.json|compact_typed_rules.json]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/compact_typed_srs_smoke.py|compact_typed_srs_smoke.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/full_typed_srs_smoke.py|full_typed_srs_smoke.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/literal_srs_smoke.py|literal_srs_smoke.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/run_fresh_stage_a.py|run_fresh_stage_a.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/schema_smoke.py|schema_smoke.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/static_rule_audit.py|static_rule_audit.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/evidence/stage_b/verify/_index|verify/]]: The independent keeper harnesses retained from the stage-(b) verification cycle: two disjoint exact-arithmetic verifiers (independent_encoding_lemma.py for the encoding-lemma leg, independent_quota_bridge.py for the quota-gap certificate and door-bridge legs); no float enters a verdict.

***

Every leg pairs a pre-registered FORMULATION with the verdict JSON its
smoke script writes to the `--output` path given on the command line
(use a path under `output/`; `bridge_arithmetic_check.py` writes
`output/bridge_arithmetic_verdict.json` by default); the two large
generated rule families regenerate from the smoke scripts, and the
compact 223-rule family is the committed artifact. Each committed rule
JSON carries `count` for its own `rules` array, and the result JSON
`run_fresh_stage_a.py` writes carries `transition_jsonl_sha256`, the
digest of the transition rows that run regenerates.
`run_fresh_stage_a.py` writes its rows, result, audit and log under
the parent `evidence/output/`; no verdict, result or audit JSON is
committed, and a rerun reproduces every member of the result and audit
records but `elapsed_seconds`.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
