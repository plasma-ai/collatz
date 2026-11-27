---
name: research/g0_cycles/coupled_height_excursions/height_strip/evidence
desc: "Exact strip witnesses, sign-twin refutations, rational controls and a bounded ordinary boundary-pair test."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-27T00:50:57Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/evidence/main.py
```

The default check uses exact integers and fractions. It checks
L2124's three full paths and acyclic graphs, L2125's complete proper
flip set, the forcing-47 strip target and all half words, the
forcing-59 obstruction, the L1081 counterfeit, 48 instances of the
symbolic L1077 family, and both L1079 rational controls. It also
checks sign consistency, scalar-preservation and empty-cell
counterexamples, the zero-cut arc identity on the retained control
set, the L2126 example and conductor formula, and the ordinary
165-to-167 contraction counterexample.

The boundary arithmetic checks L2127's exact window, sharp bound
and defect identities for every positive word pair in
2<=t<=6, 3^t<2^a<4^t, 0<=h<=a-t. There are 272698 word pairs,
681 with integral S and 12 positive ordinary boundary pairs;
the window enumeration uses its complete positivity interval.
It also replays the disjoint paths from 19 and 27 and the exact
five-step inverse/forward continuation witnesses.

L2128's maximum recurrence and integrality criterion are checked on
the named rational controls and ordinary changed-forcing sources.
The checks include the complete 23-template padded comparison box
in the selector analysis, all six crossing choices of the forcing-103427
repair, all sixteen W915 boundary choices, and the complete eight-word
forcing-47 boundary class at every source cut. The interior forcing-47
target refutes L2129 at its stated general-forcing scope.
The local crossing formula is checked for 1<=H<=9, odd
1<=y<=501, and every positive odd u with 3u+1<2^H: 41666 cases.
The named signed and multiplier-5 cycles are replayed at their
primitive periods. Three near-source ordinary-S/nonordinary-U
controls at forcing 11,67,413 are also recomputed.

The deterministic boundary scan checks 2<=t<=80, odd starts in
[3,40001], and the two smallest a with 3^t<2^a, restricted to
a<2t. Exact matching gives 342 closed-sum pairs. The test verifies
no orientation reversal on this finite domain only. It neither
enumerates all ordinary sources nor proves L2126. No quick mode
reduces the coverage. Expected runtime is under a minute on a
typical workstation; the evidence uses Python's standard library
and the repository's Checker and evidence_parser.

`assets/witnesses.json` contains exact mathematical inputs selected
by finite searches and direct constructions. The checks recompute
their orbits and obligations; search output is not trusted as a
certificate. No private files, cached success, floating arithmetic
or external paper is needed. Failures raise a nonzero exit even
under Python optimization. This is author evidence, not independent
verification or a proof of any open supplier.

The asset selector_witnesses.json retains the boundary paths and
selector repairs. The shared control_words.json is read relative to
the helper from the enclosing coupled-excursion evidence assets.
Large exploratory scans are unnecessary to reproduce any retained
counterexample or the finite counts stated here.
