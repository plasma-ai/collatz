---
name: theory/g0_cycles/L2331_finite_joint_valuation_order/evidence
desc: "Complete seed-orbit closures, exact order comparisons, and the height-modulus census through height 38."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2331_finite_joint_valuation_order/evidence

[[theory/g0_cycles/L2331_finite_joint_valuation_order/_index|..]]

[[theory/g0_cycles/L2331_finite_joint_valuation_order/evidence/main.py|main.py]]: ...

***

The default `main.py` re-executes every asserted finite domain of L2331.
It uses Python integers for every odd denominator through 100000 prime to
three and for height moduli through height 24. The C source in
`assets/seed_orbit.c` handles heights 25 through 38 and denominator
616318177, sequentially. It is source input to the compiler, not a saved
certificate of success. Required external capability: a C compiler supporting
unsigned 128-bit integers. Python imports only the repository's evidence harness
and its standard library.

The complete denominator domain has 33332 elements. Every seed orbit must
join a visited vertex; caps and overflow fail without a result. The C bitmap
marks only low vertices. Higher vertices are followed and can occur repeatedly;
printed step counts and valuation histograms are **occurrence counts**, never
cardinalities of the full seed union. Maxima and complete closure remain valid.

The default run can take one to two hours, depending on the host, and the largest
bitmap uses about 3 GiB. Its compile products go under ignored `output/`.
The `--quick` mode checks the 6666 denominators through 20000, Python height
moduli through 18, scaling pairs, and exact local controls; it omits every
compiled height/denominator check. Both modes fail under the same explicit
guards even with Python optimization enabled.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2331_finite_joint_valuation_order/evidence/main.py
```

The complete finite domains were executed by the author using the retained
closure implementation. The large C helper is preserved unchanged; the
consolidated entry point additionally checks the multiplicative-order
comparisons. A partial replay does not certify an omitted height, and cached
success output is not used as an input or a substitute for execution.

The owning proof supplies the ordinary-source reduction. This computation
proves no bound at an untested denominator or height. All results are
author-recorded; replay is not an independent verification tier.
