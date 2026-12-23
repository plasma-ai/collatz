---
name: theory/g2_divergence/L14483_linear_ramp_prefix_bound/evidence
desc: |
  Verify the small shortcut starts and all 555 consecutive
  pairs of determinant orders in the finite height range
  by exact integer and fraction arithmetic.
tags: []
sources: []
created: 2026-12-23T04:47:42Z
updated: 2026-12-23T04:56:43Z
---

# theory/g2_divergence/L14483_linear_ramp_prefix_bound/evidence

[[theory/g2_divergence/L14483_linear_ramp_prefix_bound/_index|..]]

[[theory/g2_divergence/L14483_linear_ramp_prefix_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14483_linear_ramp_prefix_bound/evidence/main.py
~~~

Both modes run the full calculation in about a second
with the standard library and repository harness. Add
`--quick` for the quick invocation.

The first test checks the bound on $1\le x\le1360$.
It iterates the shortcut map until a parity differs or
the matched power of two exceeds $(x+1)^7$. The second
part checks the integer comparison for $\log_2 3$, then
solves the rational inequalities of the [proof](../_proof.md)
at every order from $5$ through $560$. It intersects each
adjacent pair, tests the absence of gaps and checks the
first and last endpoints. All arithmetic is exact.
The determinant identities and the argument above the
finite cutoff are proved on paper.
