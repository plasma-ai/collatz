---
name: theory/models_computation/L14479_mahler_three_halves_count/evidence
desc: |
  Check the eight-state language and all 36,864 ordered
  coordinates of the third norm inequality. Bound the
  logarithms by rational series with explicit remainders.
tags: []
sources: []
created: 2026-12-23T04:47:07Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14479_mahler_three_halves_count/evidence

[[theory/models_computation/L14479_mahler_three_halves_count/_index|..]]

[[theory/models_computation/L14479_mahler_three_halves_count/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14479_mahler_three_halves_count/evidence/main.py
~~~

Both modes take about a second. The optional `--quick` flag
runs the same checks. The program uses integers and fractions
with the standard library and the repository checker.

The [vector](assets/vector.txt) gives the nonnegative integer
entries of the length-eight, depth-two witness from the
working notes on the fourfold count. Each row is written as
nine decimal integers in residue order. Section 2 of the
[proof](../_proof.md) specifies the pair order and the
extension to ordered coordinates. Only its inequalities
matter, independently of how the vector was found.

The program checks all 28 bit extensions of the fourteen
suffixes against the eight states. It computes the support
at length two directly and checks both conditions of (2)
for every state tuple and residue, including zeros.
For each logarithm of $x\ge1$ it sets $t=(x-1)/(x+1)$,
sums $2t^j/j$ for odd $1\le j\le39$ and bounds the
remainder by $2t^{41}/(41(1-t^2))$ from the geometric
series. These bounds give the strict comparison in Section 3.

The all-length induction, the modular projection and the
ineffective threshold remain mathematical arguments.
