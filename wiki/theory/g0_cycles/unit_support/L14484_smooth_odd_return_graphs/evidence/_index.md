---
name: theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/evidence
desc: |
  Enumerate smooth endpoints for both signs. Compare
  the denominator screen with a direct test through 23.
tags: []
sources: []
created: 2026-12-23T04:45:56Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/evidence

[[theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/_index|..]]

[[theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/evidence/main.py|main.py]]: ...

***

Run from the repository root with a C++17 compiler available as
`c++`. Allow several minutes on one core.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/evidence/main.py
~~~

Adding `--quick` compares both graphs through prime $23$ against
a second pass without screening, in seconds. This smaller test
does not establish the counts at $67$.

Python generates the $262144$ radicands of the [proof](../_proof.md)
and checks a response for each, in order. The C++ helper returns
the midpoint and an upper bound for the binary logarithm of the
smooth part of the preceding denominator. A saturated residue
returns a sentinel larger than the discard threshold. A midpoint
search reaching $2^{48}$ fails the run.

For $D\mid67\#$ we have $a_0<2^{42}$. All complete quotient
numerators $a_0+m_j$ and denominators are at most $2a_0$.
The recurrence
$$
 d_{j+1}=d_{j-1}+a_j(m_j-m_{j+1})
$$
follows by subtracting the two identities for $D-m_j^2$ and
$D-m_{j+1}^2$. Unsigned arithmetic gives the exact residue modulo
$2^{64}$ even when the difference is negative. The result lies in
$[1,2a_0]$. In each modular convergent update the two factors
and the addend are below $2^{32}$. The sum of nineteen bounds
of at most $2^{50}$ also fits.

On the $6143$ retained radicands Python recomputes the fundamental
solution with arbitrary precision, checking the period against
twice the midpoint. It tests every required power, follows the
edges and verifies the counts, maxima and cycle lists. Restricting
the negative graph further to prime $61$ gives $279$ edges and
the same maximum. The reduction from every possible transition
to this finite test is a paper argument.
