---
name: theory/models_computation/annular_gluing/L5730_signed_shell_envelope
title: "A signed reverse-shell envelope for original source cells"
desc: "The literal signed reverse shell and actual anchor profile give a sound forward interval guard on unchanged source cells."
tags: []
sources: []
id: L5730
statement: "Suppose a literal integer P16 failure has first critical support s,z and g<=G, with the L5724 shell and core conditions. Enumerate all literal strict reverse-ballot suffixes from z through the first cumulative valuation at least 11, and construct E_z from their signed weights and the actual anchor profile as in the proof. Then mu_t-mu_0<=E_z(K_t-H(m)) for t<=s. On an exact forward cell 2^A n_t=P m+C with least occupied source l, set d_max=floor(log2((P+C/l)^16))-15A+1. Every source whose first critical support has not yet occurred satisfies R(n_t)/R(m)<=(P+C/l)^10 2^(E_z(d_max)-19t). A bound below one excludes that cell."
status: proved
tier: 0
depends_on: [L5720, L5724]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# A signed reverse-shell envelope for original source cells

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_proof|_proof]]: The literal signed reverse shell and actual anchor profile give a sound forward interval guard on unchanged source cells.

[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

The negative weights immediately before the critical anchor are retained. This supplies an interval pruning rule for exact binary source cells, conditional on the same fixed integer anchor and gain cap.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720 supplies the exact forward residue cells]];
[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|L5724 supplies the source shell and strict reverse records]].
The two concrete exhaustive uses are
[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_index|L5731's finite certificates]].

**Standing.** Author-recorded proof, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5730_signed_shell_envelope/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
