---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence
desc: "Exact rerunnable checks of inverse endpoint coding, local unit counterexamples, weighted full cells, pinned controls and declared finite ranges."
tags: []
sources: []
created: 2026-10-27T18:17:12Z
updated: 2026-10-27T18:17:12Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/main.py
```

The complete default reconstructs the retained inputs with integer or
rational arithmetic. It checks all word/map instances at $(n,K)=(3,5)$,
$(4,7)$,$(6,10)$,$(8,14)$ for $(m,d)=(3,1),(3,-1),(5,1)$ and
positive translates 0,1,3; four explicit filtered ordinary unit pairs;
the complete $(17,27,1)$ half cell; the four changed-forcing weighted
full/half cells and their unit counterparts; a nonempty fixed-word
control; ten pinned cycle controls and certified shorter-coprime ranges;
ordinary versus coprime leastness for the five primary controls; six
least denominators; and the rational size witness.

The default also reruns exactly the bounded collection and period-400
forcing-seven search described on the [control page](../quotient_controls.md).
`--quick` omits only those last two searches and says so. Neither mode
infers a universal identity from an empty unit census. All checks remain
active under `python -O`; failures raise or return nonzero. The compact
`assets/inputs.json` contains mathematical parameters and exact witnesses,
not success logs. The programs do not read discarded scratch files or
cached pass summaries. No generated output is needed by the argument.

The universal quotient and coding arguments are in L2846 and L2847;
finite checks do not replace their proofs. This is author evidence, not
independent review or formal verification. The ordinary unit target
supplier remains open.
