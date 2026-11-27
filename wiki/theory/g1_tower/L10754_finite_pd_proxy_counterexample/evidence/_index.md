---
name: theory/g1_tower/L10754_finite_pd_proxy_counterexample/evidence
desc: Exact orbit, finite score, complete-lattice and orthogonal-metric checks of both counterexamples.
tags: []
sources: []
created: 2026-10-28T19:25:00Z
updated: 2026-10-28T19:36:05Z
---

# theory/g1_tower/L10754_finite_pd_proxy_counterexample/evidence

[[theory/g1_tower/L10754_finite_pd_proxy_counterexample/_index|..]]

[[theory/g1_tower/L10754_finite_pd_proxy_counterexample/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L10754_finite_pd_proxy_counterexample/evidence/main.py
```

The driver reconstructs the actual orbit of seed 63728127, the whole
source prefixes, finite score comparisons, exact Gram matrices, full
image indices and orthogonal successive-minimum bases at n=5 and 6.
All comparisons use integers and fractions, with obligations active
under `python -O`. No scratch data or external library is needed beyond
the repository tools. Expected runtime is below one second.

The optional output is written under ignored `output/` and is not
evidence by itself. The two finite witnesses do not test infinite H1
or refute a criterion that also requires normality.
