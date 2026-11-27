---
name: theory/g2_divergence/L13005_canonical_native_endpoint_prices/evidence
title: "Evidence for L13005"
desc: "Regenerating exact checks for the declared scope of L13005."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# Evidence for L13005

[[theory/g2_divergence/L13005_canonical_native_endpoint_prices/_index|..]]

[[theory/g2_divergence/L13005_canonical_native_endpoint_prices/evidence/main.py|main.py]]: ...

***

`main.py` uses the explicit-exception checks in `util/native_checks.py` and
runs `util/canonical_insertion.py`. It checks63764 actual intervals from
sources1..300 in the declared bounded windows, including61307 with3-free
incoming endpoint, plus the complete counterexample and fixed-source insertion
test. Default and `--quick` are identical and usually take a few seconds.

The same arithmetic helper also supports the separately selected dead-root
and history-interface evidence under L13006 and L13007. Those owners run their
own clauses. No cache or prior success log is a premise. Generated JSON is
written only to ignored `output/`.
