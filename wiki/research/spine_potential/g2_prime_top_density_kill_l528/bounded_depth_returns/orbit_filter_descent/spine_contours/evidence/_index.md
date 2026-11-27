---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/evidence
title: "Exact evidence for original-source contours"
desc: "Literal words, whole sublevel closures, residual lattices and native controls with integer and Fraction arithmetic."
tags: []
sources: []
created: 2026-10-28T01:25:09Z
updated: 2026-10-28T01:28:41Z
---

# Exact evidence for original-source contours

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/evidence/main.py
```

The same command with `python -O` keeps every obligation active. Default and
`--quick` both run the complete local check. Normal runtime is a few seconds,
under 1 GiB, using the repository `tools` package and the Python standard
library. No scratch path, cached success, external service or saved verdict
is read. The expected exit is zero with seven checked groups; any failed
obligation raises or produces a nonzero result through `Checker.finish()`.

`assets/contour_witnesses.json` retains seven exact graph paths and their
ordinary sources, words, original clocks, proposed peak levels and expected
strict-cut counts. A finite minimax search produced the proposed paths; the
checker replays each actual edge and word, then independently reconstructs
the entire ordinary-point strict sublevel. It uses no priority queue or
word-length cutoff for this lower bound. The upper path plus closed lower
cut establishes each stated optimum. A resource ceiling in the traversal
fails explicitly; it never returns an uncertified lower bound.

`assets/partial_inverse_witnesses.json` retains four exact separated-odd-tail
sources and words, including the longer N7 variant. The checker replays all
ordinary parities and endpoints, strict original payment, both native
controls, and eventual convergence. These assets are witness inputs, not
cached success reports.

The other checked domains are the complete finite residual candidate sets
for $(q,M)=(3,1),(3,2),(3,4),(5,2)$; local spines at $1\leq n<2000$;
the derived inverse depth bounds for
$K\in\{1,2,3,5,17,181,1000\}$; guard parameters $s=0,1,2,3,7,100$;
the uniform contour fixtures $N=23,25,101$; deterministic height/pair
identity samples and native control cycles. Complete initial envelopes for
the named fixtures use the actual periodic tail, rather than a truncated
future maximum.

The main program is the evidence entry point for L8773–L8777. It corroborates
the reset construction, graph formulas, guarded source and closed contours.
The universal bounded-counter and H2-finiteness claims require their proof
pages; finite checks do not prove them. The two implementations of path
search and cut closure are author work, not an independent review. No claim
about a positive divergent example, complete guard coverage or L528 follows
from a successful run.
