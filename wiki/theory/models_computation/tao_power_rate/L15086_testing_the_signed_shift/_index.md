---
name: theory/models_computation/tao_power_rate/L15086_testing_the_signed_shift
desc: |
  At least two thirds of unit roots have a limiting
  mean shift of magnitude at least one eighth. At
  some positive integer roots the shift exceeds one.
tags: []
sources: []
id: L15086
statement: |
  Under the signed input of L15075 put h=pq F_1/F_0
  as in L15085. For Haar probability on units, abs(h)
  is at least 1/8 on mass at least 2/3 and at least
  3/8 on mass at least 1/6. Positive integer units
  attain h<-919/1000 and h>1008/1000. In either tree
  at root one the first visit correction below holds.
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15076, L15077, L15085]
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15086_testing_the_signed_shift

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15086_testing_the_signed_shift/_proof|_proof]]: Use all forced doublings modulo nine. Evaluate the
conditional means of the shift on two cylinders of
depth eight by exact integer recurrences.

***

**The shift has both signs on open sets of unit roots.**

## Statement

Use the signed input in L15075 and
[[theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs/_index|L15085]]
with $p=1/4$, $q=3/4$ and $h=pq F_1/F_0$. For unit
Haar probability $\mu$,
$$
 \mu\{|h|\ge1/8\}\ge2/3,\qquad
 \mu\{|h|\ge3/8\}\ge1/6 .
$$
There are positive integer units with $h<-919/1000$
and others with $h>1008/1000$. Among first visits
at root one in either tree, with central count $j$
at depth $H$ in the shortcut tree, the odd leaf
probability is
$$
 j/H + (9/14-h(1))/H+O(H^{-3/2}\ln H).
$$
Take a slightly smaller central window than in L15085.
At a prescribed total the ordinary clock fixes the
same layer at cost $H+j$.

## Standing

[[../library/bobcik_2026_uniform_exact_depth_limits/limits|Bobčík]]
proves the doubling identity on the first unit class,
the bound of one half in measure for the threshold
$1/8$, both signs at integer roots and the exact change
to the unconditioned mean on first visits to one. His
class averages give the calculation used here.

## How to verify

See `ph_bias_signs` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`
and `_signed_cylinders` in `paper/checks/elementary_checks.py`.
The finite computation compares integers.

## Roadmap

The mean on a class can force a witness in the class
without selecting its least positive representative.
The sign of $h(1)$ is not determined.
