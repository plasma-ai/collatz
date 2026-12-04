---
name: research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence
title: "Exact evidence for original source selectors"
desc: "Complete finite cofactor descent, rational and signed words, literal source prices and native edit controls."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for original source selectors

[[research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/original_source_selectors/evidence/main.py
```

The default is the full check; there is no reduced mode. Python integers
and fractions are exact. The only project dependency is the shared Checker
and evidence_parser interface from tools. Expected runtime is seconds to
a minute, depending on the host. A failed or exhausted obligation returns
nonzero, including under python -O.

The entry point checks the entire positive interval below 4456448 by
ascending first descent, the rational centre and all nine signed words,
original source guards and prices, complete full envelopes at stated
fixtures, the bounded and growing cofactor selectors, complete small
Mersenne source banks, and exact edit distances on native controls.
The cofactor interval is a required part of L4911's universal convergence
proof. The all-H conclusions and word-edit theorem also require their
written mathematical proofs; finite fixtures alone cannot establish them.

The [exact input record](assets/nine_inputs.json) contains the constants,
rational word and signed words. The checker derives them again from the
stated rational and integer inputs. [Implementation helpers](util/README.md)
contain the literal arithmetic and exhaustive finite descent, without
private paths or input from disposable output.

The entry point writes only ignored output/checks.json. This is a diagnostic
record and never a cached proof verdict. No check proves original-source
cofinality, unrestricted divergence transfer, an all-parameter bound for the
negative-cycle probes, or L528. All retained claims remain author-recorded.
