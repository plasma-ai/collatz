---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence
desc: "Exact finite graphs, repaired native witness, unit rounding counterexamples, adjacent-strip first tests and model-domain checks."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/main.py
```

The entry point uses Python integers, `Fraction`, exact radical comparisons
and the repository `Checker`. Its helpers and assets live in the ancestor
`forcing_rectification/evidence/`, shared with the related constructions.
`assets/correlated_rounding.json` records the declared finite domains and the
exact repaired witness; source words are read from `fixtures.json`,
`joint_sources.json` and `complete_bounds.json`. No private path, previous
output or cached success is an input. Typical runtime is under two minutes
and memory is below 2 GiB.

The full check replays the baseline graph, its divisor-constrained variant,
and the signed/common sweeps on all declared native fixtures. Both modes
reconstruct the scaled-source inhabited counterexample and its accepted
target independently of the discovery output. They also check exact source
closure, primitive ranks, legal heights, all cyclic target equations,
source charge and seam, canonical bounds, and every binary column through
the upper zero boundary.

| Native forcing | Baseline states/targets | Divisor-constrained states/targets |
| --- | --- | --- |
| 59 | 6/0 | 5/0 |
| 2741 | 4043/0 | 354/0 |
| 5063 | 177/9 | 181/5 |
| 2617 | 674/81 | 674/81 |
| 4371895 | 3190/1 | 2970/0 |

These ten graphs are exhausted. At $125$ and $251$ each variant processes
$2000$ states and is incomplete, generating $11346$ and $9369$ states
respectively. These four traversals do not establish absence.

| Native forcing | Signed sweep states/targets | Common sweep states/targets |
| --- | --- | --- |
| 59 | 6/0 | 6/0 |
| 2741 | 4619/0 | 6211/0 |
| 5063 | 177/9 | 292/10 |
| 2617 | 674/81 | 1034/127 |
| 4371895 | 3420/1 | 5312/2 |
| 83066005 | 3342/0 | 5324/2 |

These twelve graphs are exhausted. At $125$, signed/common sweeps process
$2000$ states and generate $12086/82310$; at $251$ they generate
$9596/43440$. These four traversals are incomplete, with no target found.
`--quick` omits exactly these eight guarded mirror traversals, including
the baseline variants; it retains every complete counterexample, repaired
witness and mandatory control.

The scaled counterexample separately checks all $12870$ positive target
words, exactly nine native hits, and the exhausted $3163$-state baseline
graph. Target-free graph exhaustion is a statement about that generator,
not about the inhabited cell. Whole-cell emptiness is checked separately
for $59/2741$ by all $6/12870$ words, and for $125/251$ by all possible
odd minima below the exact bounds $6220/7985$.

Unit tests reconstruct the eight nearest integer rows at $(29,23,37)/5$,
all $1620$ rows of the canonical box $(12,9,15)$, and the exact three
incompatible edge matrices at $(46,37,58)/5$. The adjacent-edge classification
is first-tested for $1\le n\le256$, $1\le\alpha\le10$; its infinite
proof is algebraic and does not rest on that finite test. The out-of-scope
trivial-cycle control and all named negative, minus and five-map cycles
are replayed exactly.

Additional checks cover signed threshold collapse, the explicit nonintegral
fixed branch at forcing $59$, exact rotation/repetition identities and the
$125/251$ ordinary-$U$ crossing controls, and the $t=403$ integer minimum
bound with complete finite descent. They do not
certify a probabilistic model, an infinite tail, ordinary unit source
reachability or non-reversal. All evidence is author-recorded, not an
independent mathematical review.
