---
name: theory/g0_cycles/L936_uniform_green_branch_convergence/evidence
desc: |
  Literal finite entry for every odd start through 199999, exact
  telescoping tests, and the distinct-value positivity bound. These
  checks do not establish the uniform Green branch hypothesis.
tags: []
sources: []
created: 2026-10-21T12:58:24Z
updated: 2026-10-21T12:58:24Z
---

# theory/g0_cycles/L936_uniform_green_branch_convergence/evidence

[[theory/g0_cycles/L936_uniform_green_branch_convergence/_index|..]]

[[theory/g0_cycles/L936_uniform_green_branch_convergence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L936_uniform_green_branch_convergence/evidence/main.py
```

Default and quick modes agree. Every odd start in the stated finite
set is followed to one, with a repeated value or exhausted cap treated
as failure. Exact rational tests on literal prefixes check the
orientation of the source-flow telescope and the distinct-value
product bound. The telescope test uses a specified finite rational
test function, not an approximation to the full Green function.

These checks take seconds. The unbounded implication is the proof;
the uniform branch hypothesis is neither tested nor asserted here.
