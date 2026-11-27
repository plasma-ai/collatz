---
name: theory/models_computation/L9559_cofinal_escape_fast_consumer/_proof
desc: "Logarithmic first-exit bounds at unbounded cutoffs force infinitely often exponential growth on every divergent orbit, with a matched conditional FAST consumer."
tags: []
sources: []
created: 2026-10-28T13:15:00Z
updated: 2026-10-28T13:15:00Z
---

# theory/models_computation/L9559_cofinal_escape_fast_consumer/_proof

***

Take a fixed positive integer start $x$. If its orbit is unbounded,
it never repeats, since repetition would trap its future in a finite cycle.
It therefore tends to infinity: only finitely many distinct positive integers
lie below any fixed bound.

For each cutoff $Y>x$, let $n_x(Y)$ be its first exit time. By definition,

$$n_x(Y)\le H(Y).$$

Choose unbounded cutoffs $Y_j$ satisfying the stated logarithmic bound.
The exit times tend to infinity because a finite prefix has finite maximum.
At each chosen exit,

$$n_x(Y_j)\le C\log_2Y_j\le C\log_2x_{n_x(Y_j)},$$

so $x_{n_x(Y_j)}\ge2^{n_x(Y_j)/C}$. This is the required infinitely
often rate. Under the matched source-floor hypothesis,
[[theory/models_computation/L9551_distinct_residue_fast/_index|L9551]]
excludes that rate for the same divergent orbit. Thus no unbounded orbit
exists. Neither cofinal logarithmic escape nor the source floor is proved here.

The argument retains one fixed positive integer start. It permits selecting
cutoffs, but never substitutes a new source or a CRT lift at each length.
The first-passage implication holds for other deterministic positive integer
maps as well; their corresponding growth exclusions need their own hypotheses.
Native $3x-1$ and $5x+1$ cycles are not divergent and remain present.
No strict-weakness or incomparability assertion about the exit hypothesis and
Collatz boundedness follows from this implication.
