---
name: theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/evidence
desc: "Complete reachable transition graphs for heights one through twenty, with exact closure and cycle checks and a forcing-59 control."
tags: []
sources: []
created: 2026-10-25T02:03:51Z
updated: 2026-10-25T02:03:51Z
---

# theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/evidence

[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|..]]

[[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/evidence/main.py
```

The entry point reconstructs the complete reachable graphs in the proof for
$1\le H\le20$, using only exact integers. It checks the seed sets, every
transition, closure of the explored sets, their stated counts, and the absence
of a directed cycle containing a sign-reversing edge. Exceeding the explicit
one-million-vertex resource ceiling fails the computation; it never certifies
an unexplored tail. All declared graphs close below that ceiling.

The reduction from an arbitrary source word to these graphs is in the proof.
The finite calculation is complete at these heights and makes no statement
about larger heights or changing magnitudes. A forcing-59 cycle tests the
literal-forcing restriction. Small synthetic graph controls test the return-path
detector, and an intentionally insufficient exploration ceiling tests failure
on an unfinished search.

No witness file, cached output, private path or external package is needed
beyond the repository's `tools.Checker` and parser. The driver is effective
under optimized Python. Runtime is a few seconds on an ordinary workstation;
the largest graph has 469,889 vertices.
