---
name: theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/evidence
desc: "Exact CRT witness inputs and prefix replays refute the stated height cutoff while certifying original descents."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/evidence

[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_index|..]]

[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/evidence/main.py|main.py]]: ...

***

From the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/evidence/main.py
~~~

The inputs in assets/witnesses.json are exact CRT parameters,
integer sources, and proposed first-event values. They were
selected by the two congruences in the refutation. The driver
reconstructs every parameter and checks every prefix, rather
than trusting the proposed times. Both modes run all five
cases, normally in seconds, without output files.

The only dependencies are the standard library, the repository
tools package, and the retained L6016 trajectory helper. All
checks remain active under optimization. The computation proves
the displayed finite counterexamples and descents; it does not
prove divergence, tightness at all inverse counts, or a failure
of all-start JOIN.
