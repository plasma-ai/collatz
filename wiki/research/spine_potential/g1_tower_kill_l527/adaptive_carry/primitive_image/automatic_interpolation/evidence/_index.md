---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/evidence
desc: Exact finite formulas, projected content, original-seed valuations and controls for the automatic-interpolation argument.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:55:56Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/evidence/main.py|main.py]]: ...

***

## Scope and command

From the repository root, run:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/automatic_interpolation/evidence/main.py
~~~

The default is the full finite domain; there is no quick mode. Dependencies
are the repository's standard Python environment and python-flint. Expected
runtime is minutes on an ordinary workstation. Exact integers and rational
arithmetic certify valuations, gcds, signs, coefficients and rank. The
Sigma log ratios alone use floating arithmetic for exploration; no bound
or theorem depends on their being rigorous enclosures.

Required inputs are generated from the stated formulas and fixed parameter
lists in main.py and util/. Complete paired coefficients of the 48
coupled/off-diagonal forms are regenerated in hexadecimal under ignored
output/, then checked by a different original-prefix construction.
No private path, cached success or frozen output is consumed.

## Coverage

- Arithmetic ramps: $h=1,2,3$, $1\le N\le8$, and five specified
  denominator instances; 716 qualifying zero-deposit rows on the five
  specified integer orbits.
- AP and period-two scalar forms: anchors $4,8,12$, orders $4,8,12,16$;
  period-two type-II forms: those anchors, orders $1,2,4,8$.
- Automatic grouped forms: anchors $12,20,40$, block sizes $2,4$,
  orders $2,4,8,12$. AP transplantation: those anchors, increments $1,2$,
  orders $2,4,8,16$.
- Skew theta identities: 24 exact modular cases. Full original-prefix
  tests: six independently evaluated finite realizers. Cofactor polynomial
  gcds: every cofactor at orders $3$ through $8$, signed and ordinary.
- Dyadic splitting: 6400 exact coefficients, including nonaligned tails.
  Moving-anchor component proportionality: 16 exact cases.
  Finite closure templates: 40 matrices modulo the checked prime 1000003.
- Growing coupled forms: $(B,N)=(2,1),(2,2),(4,1),(4,2)$, separate and
  aggregate systems, at each required anchor. Off-diagonal forms:
  $N=1,2,4,6$, $L=2N,3N$, at each required anchor. These are 48 forms.
- Every one of the 48 forms is checked against direct shortcut-$x$
  composition for exact valuation, and independently composed $y=x+1$
  for primitive height and content. Original roots are negative in this
  sample. Both signed/multiplier control cycles are checked exactly.
- Sigma calibration: 5289 windows of the five specified finite orbits,
  all-anchor and pd-only selections, $k=1,2,4,8,16,32$.

## Limits

The evidence does not establish an infinite H1 orbit, all-order normality,
a universal upper bound from negative samples, value irrationality from
functional independence, or a lower supplier for the complete carry image.
L3198's infinite conclusion is proved in its prose argument. The
reciprocal-sum input is retained with its separate focused reading.
