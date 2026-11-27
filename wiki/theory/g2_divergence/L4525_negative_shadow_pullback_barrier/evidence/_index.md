---
name: theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence
title: "Exact negative shadows and profile-change witnesses"
desc: "A complete 21-candidate rational replay, integral profile-change families, a failed tenth delay and signed/quinary controls."
tags: []
sources: []
created: 2026-10-27T09:25:00Z
updated: 2026-10-27T09:30:17Z
---

# Exact negative shadows and profile-change witnesses

[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|..]]

[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4525_negative_shadow_pullback_barrier/evidence/main.py
~~~

The deterministic entry point uses exact integers and rational
arithmetic, takes a few seconds, writes no files and requires no
external inputs. Every mathematical failure remains active under
`python -O` and returns a nonzero exit.

For
[[theory/g2_divergence/L4525_negative_shadow_pullback_barrier/_index|L4525]],
it checks the symbolic coefficients and the constants reducing the
unbounded inverse-word problem to the finite box
$0\le s\le3$, $0\le r\le22$, $v\in\{1,3,5\}$.
Exactly 21 reduced shadows survive. Each is iterated until its first
hit of $5$ or a repeated state. The complete repeated cycles are
checked against the signed fixed point $1$ and the eleven-state
cycle with minimum $17$. The three shadows that hit $5$ have
their unique possible dyadic slopes and incompatible constants
recomputed. A replay cap is an error, never an exclusion. An
additional finite calibration checks actual inverse branches at
five original positive sources; this calibration is not the
all-length proof.

For
[[theory/g2_divergence/L4526_profile_change_source_pullbacks/_index|L4526]],
the entry point checks the uniform height inequality, then replays
five original integers in each of the nine binary cylinders. It
computes B from literal iterates, verifies the source formula,
depths and three-step join, and checks the $k=10$ counterexample.
A further original integer has 35 prescribed D23 returns after the
initial prefix, testing 34 companion transitions at the successful
ninth delay. These finite futures do not establish the entire-tail
premise.

The controls check that B fixes $5,7,10$ for $3x-1$ and has
leading coefficient $-563/32$ on the quinary two/three phases.
The signed cycles used in the negative-shadow proof are independently
replayed as explicit rational and integer orbits within this entry point.
