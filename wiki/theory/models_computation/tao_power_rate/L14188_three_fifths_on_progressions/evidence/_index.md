---
name: theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence
desc: |
  Integer and rational checks for the six ternary residue classes,
  the thirteen intervals in the upper bound and the margin for
  seven successive binary matches. One small progression has no
  passing final count.
tags: []
sources: []
created: 2026-12-22T21:30:48Z
updated: 2026-12-22T21:42:35Z
---

# theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence

[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_index|..]]

[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/evidence/main.py
~~~

Allow one minute. The default run and `--quick` perform the same
checks with the repository tools and Python standard library.
The [entry point](main.py) runs `paper/checks/check_rates.py` in
a separate interpreter with assertions enabled and propagates
failure. That program uses integers and rational bounds to test
the ternary estimate at depth eleven. It rounds down through gap
length 64, checks the six unit residues modulo nine separately
and bounds the omitted mass.

The remaining checks use rational arithmetic for the logarithms,
exponential bounds, widths and slopes in the
[[theory/models_computation/tao_power_rate/L14188_three_fifths_on_progressions/_proof|proof of the progression count]].
They cover the thirteen intervals of (8), the margin in (9) and
the exponent at $\lfloor50m/27\rfloor$. Direct iteration of the
sixteen starts from 138 through 153 gives maximum $J_7=4$, below
the required five.

The calculations test finite inequalities in the argument and a
small example. The reduction to those inequalities, the Subspace
Theorem and the uniform asymptotic are outside their scope.
