---
name: theory/models_computation/pair_trace/L6012_noncontracting_join_transport/evidence
desc: "Exact guarded join transport, all-length small-endpoint maxima, and finite positive and negative map controls."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:20:19Z
---

# theory/models_computation/pair_trace/L6012_noncontracting_join_transport/evidence

[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|..]]

[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6012_noncontracting_join_transport/evidence/main.py
~~~

Both modes run the full integer/rational check, normally in under
one minute. The standard library and repository tools suffice;
the program writes no output files. Every failed obligation or
unfinished finite glide gives a nonzero exit, including under
optimized Python.

The retained fixture data are recomputed from positive starts.
The candidate pools through 767 finish, proving the two named
inverse maxima over all lengths. Source 54 tests the necessary
noncontracting-head qualification. Source 27 at time 59 tests the
boundary of the pre-contraction hypothesis, while 31 at time 24
is a genuine improving instance. The multiplier-five source-7
check ends at 20000; it is no assertion of divergence.

The general transport, prefix optimality, and eventual stabilization
are the written argument's obligations, not consequences of these
finite tests.
