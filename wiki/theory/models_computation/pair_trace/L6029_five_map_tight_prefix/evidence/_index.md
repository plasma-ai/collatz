---
name: theory/models_computation/pair_trace/L6029_five_map_tight_prefix/evidence
desc: "Exact 20000-step five-map control and complete smaller-source cycle pool."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6029_five_map_tight_prefix/evidence

[[theory/models_computation/pair_trace/L6029_five_map_tight_prefix/_index|..]]

[[theory/models_computation/pair_trace/L6029_five_map_tight_prefix/evidence/main.py|main.py]]: ...

***

Run the complete deterministic check from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6029_five_map_tight_prefix/evidence/main.py
```

Both default and quick mode run the full stated finite check. It uses
Python integers and exact fractions, normally finishes within seconds,
and writes no output files. Failure is nonzero even under Python `-O`.
The shared local implementation is in the guarded-head research
owner's `evidence/util/` directory; no private paths or source
transcriptions are executable inputs.

Every step through 20000 is recomputed using integers: no repeats,
strict noncontraction, monotone completion, shifted-completion
increments, avoidance of the completed smaller-source pool, terminal
odd/digit counts and the exact rational completion bracket. The
proof's finite source reduction and positive-cycle attenuation extend
this to every incoming head at the checked endpoints. Unboundedness
and the infinite completion bound are not computed or asserted.

These are author checks. They confer no independent tier; infinite
quantifiers and all-length reductions use the written argument.
