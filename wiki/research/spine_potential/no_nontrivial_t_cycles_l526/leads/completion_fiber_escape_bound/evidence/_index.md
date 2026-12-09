---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/evidence
desc: |
  escape_probe.py: the exact battery (--max-modulus 2000 --max-s 64
  --fiber-max-modulus 2000) -- the (29,1,1) refutation of the literal
  estimate, zero failures of the corrected block form on 42,666,624
  rows, and true fixed-weight fiber ratios at (8,4), (12,6), (16,8),
  (18,9). scale_audit.py: the corner arithmetic for the large-modulus
  regime bound (b >= 1,938,807,116). scale_audit.md: the audit prose.
  Integer-only; both scripts exit 0 from this location.
tags: []
sources: []
created: 2026-08-01T01:47:30Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/evidence/escape_probe.py|escape_probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/evidence/scale_audit|scale_audit]]: Audit prose for the corrected escape estimate's reach, not the truth
of a uniform fiber theorem: for L = 2^b - 1 with b >= 18 the
guaranteed exponent is too weak whenever s <= 32 b(b-1), so the
Fourier triangle argument fails below a modulus bit-length computed
exactly by scale_audit.py at the corner's cube dimension — a
large-modulus regime absent from the survey sketch's pricing, which
a fixed-k decomposition alone would not remove.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/evidence/scale_audit.py|scale_audit.py]]: ...

***

- `escape_probe.py` — refutation + corrected-form battery + fiber ratios.
- `scale_audit.py`, `scale_audit.md` — the large-modulus regime arithmetic.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
