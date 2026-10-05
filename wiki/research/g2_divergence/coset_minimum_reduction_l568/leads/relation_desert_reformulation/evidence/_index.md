---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/evidence
desc: |
  Evidence legs for the desert refutation: the exact period-15/16
  relation-lattice sweep (probe_relation_desert.py, sympy, under a
  second), the stdlib independent verifier (independent_verify.py),
  and the audit record reproducing the four short-relation witness
  keys and all eleven carve-out mismatch keys (audit.json).
tags: []
sources: []
created: 2026-07-31T06:35:17Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/evidence/audit.json|audit.json]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/evidence/independent_verify.py|independent_verify.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/evidence/probe_relation_desert.py|probe_relation_desert.py]]: ...

***

The desert-refutation legs: the exact period-15/16 relation-lattice
sweep, a stdlib independent verifier that shares no code with it,
and the audit record reproducing the four short-relation witness
keys and all eleven carve-out mismatch keys. Rerun both scripts to
regenerate the audit figures; the JSON is the recorded reference,
not evidence by itself.

`probe_relation_desert.py` imports `sympy` (`discrete_log`, `factorint`,
`isprime` and `primitive_root`), which is not in the repository's
dependency groups; `independent_verify.py` is standard library only
and reads the probe's output. From this evidence directory:

```sh
mkdir -p output
uv run --no-sync --with sympy python probe_relation_desert.py \
  --output output/result.json --progress output/progress.json
uv run --no-sync python independent_verify.py \
  --input output/result.json --output output/audit.json
```
