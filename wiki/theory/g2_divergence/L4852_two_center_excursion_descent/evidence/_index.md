---
name: theory/g2_divergence/L4852_two_center_excursion_descent/evidence
title: Exact graph and ordinary-source checks
desc: |
  Reconstruct eight affine transitions, four original-source formulas,
  64 positive finite pairs and signed/quinary failures.
tags: []
sources: []
created: 2026-10-27T07:29:46Z
updated: 2026-10-27T07:29:46Z
---

# Exact graph and ordinary-source checks

[[theory/g2_divergence/L4852_two_center_excursion_descent/_index|..]]

[[theory/g2_divergence/L4852_two_center_excursion_descent/evidence/main.py|main.py]]: ...

***

Run `main.py` as documented on the claim card. Full and quick modes perform
the same exact check, normally in a few seconds. Only Python integer and
rational arithmetic and the repository's Checker are required.

The fixed words, three affine states, four acquisition formulas and test grid
are explicit inputs in the program. It reconstructs the transition states and
compares coefficients, then chooses positive finite input lifts and replays
both literal orbits. The grid uses even-loop lengths 0,1,7,53, odd-loop lengths
0,1,11,47 and all four acquisition cases, for exactly 64 ordinary pairs. Each pair also contains a second even-loop
length g+1 and odd-loop length r+2, retaining one ordinary source for the
unequal gaps.
Changing a bridge digit, an acquisition coefficient or a parity edge can fail
these checks. The signed and quinary comparisons test the unchanged operation.

No success cache, external source, local workspace path or search output is
consumed. Finite consistency checks establish no infinite integer realization;
the proof carries the conditional conclusion and its dependence on L4553.
