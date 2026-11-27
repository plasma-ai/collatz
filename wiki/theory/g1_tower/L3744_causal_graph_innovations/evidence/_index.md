---
name: theory/g1_tower/L3744_causal_graph_innovations/evidence
desc: Exact direct inverses, complete convolutions and rational Euler systems check the finite block identities, terminal failure and periodic controls.
tags: []
sources: []
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3744_causal_graph_innovations/evidence

[[theory/g1_tower/L3744_causal_graph_innovations/_index|..]]

[[theory/g1_tower/L3744_causal_graph_innovations/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3744_causal_graph_innovations/evidence/main.py`.
Default and `--quick` agree. The checker uses the installed SymPy and
shared tools packages, writes nothing, and checks only the stated
finite instances. Its fixed inputs are explicit in `main.py`. Allow
a few seconds on one core and a 2 GiB memory ceiling.

Direct matrix inverses check the block update and terminal completion
for sources 3 and 9, the signed source 5, quinary source 13 and the
depth-16 source 9785245695. A fourth-root character also tests conjugate
transpose handling. Full convolution verifies every output row.
The separate tridiagonal Euler solve checks p=3,4,8,16,32,64 in the
terminal family. Exact graph polynomials retain the periodic signed
and quinary controls. These checks do not stand in for the compactness
or integer-Hardy argument in the [proof](../_proof.md).
