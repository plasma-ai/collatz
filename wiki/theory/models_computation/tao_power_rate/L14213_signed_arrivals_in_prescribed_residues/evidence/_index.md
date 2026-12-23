---
name: theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence
desc: |
  Integer checks of the final gaps, signed inverse words,
  first visits and compatible classes at both signs.
tags: []
sources: []
created: 2026-12-22T23:13:05Z
updated: 2026-12-22T23:15:57Z
---

# theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence

[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|..]]

[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/main.py --quick
~~~

Allow a few seconds in the repository environment. Both modes
use exact integer arithmetic with no input files.

For [[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_proof|the lift in (11) and (16)]]
take $c=\pm1,\pm5,\pm(10^{30}+1)$ and
$z=1,5,7,11,13,17$. Quick mode takes $c=\pm5$ and $z=1,5$.
For each pair check all four final predecessors among the
twelve exponents of Section 1. Check their size and iterate
forward to the first visit from above.

Of the $2^{10}$ reverse words, 338 satisfy (4) at all ten
steps, tested by raising to the power 128. At each predecessor
$a$, choose the least odd $w\ge2^{16}$ with
$cw\equiv a\bmod 3^{14}$. Invert every retained word separately
at $w$ and $a$. Integrality must agree. On the integral pairs
check the ordinary strict heights, the signed heights above
$a$, the affine difference at every step, all available bits
and four trits. Check the interval margins for both normalizations,
the first arrival by forward iteration and distinctness of
sources for each fixed $(c,z)$. Full mode has 2,629 integral
lifts in 48,672 trials. Quick mode has 287 in 5,408.

For $L=1,7,25,35$ compare the full image modulo $L$ in (16)
with (5) and the reduced source class. This includes $c=-5$,
$L=25$ with $C_0=R=5$. At $z=5,g=19$ the reverse word
$0010000000$ gives $a=873815$, $x=298262400$, $k=1$.
As a control, reversing $01$ from $w=1$ passes the multiplier
test but returns to one and fails the ordinary strict test.

These finite checks test the change of terminal and the
congruences. They do not reach the large-scale hypotheses
of the counting theorem, test simultaneous merger probabilities
or verify the uniform row estimates and sums.
