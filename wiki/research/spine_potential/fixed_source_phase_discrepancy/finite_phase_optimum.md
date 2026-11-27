---
name: research/spine_potential/fixed_source_phase_discrepancy/finite_phase_optimum
desc: "Exact finite phase certificates, fixed-source energy failure, selected cuts, and reflection scope."
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/finite_phase_optimum

***

The [[theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum/_index|finite phase optimum]]
solves the unrestricted finite certificate problem. These tests retain its
asymptotic limitation and the original interval boundary.

## Finite constructions


The checker compares rational `R_u`, verifies every block identity after
exponentiation, and checks a dual vector attaining the same value. The log
column is diagnostic, not used for an inequality.

| m | H | smallest separating K | maximizing u | Pi, approximately |
| --- | ---: | ---: | ---: | ---: |
| 27 | 22 | 6 | 0 | 0 |
| 27 | 55 | 7 | 44 | 0.850455 |
| 27 | 100 | 7 | 44 | 0.850455 |
| 31 | 22 | 7 | 4 | 0.012423 |
| 31 | 55 | 7 | 36 | 1.098315 |
| 31 | 100 | 7 | 36 | 1.098315 |
| 63728127 | 100 | 14 | 40 | 4.814746 |
| 63728127 | 375 | 15 | 40 | 4.814746 |
| 63728127 | 800 | 15 | 40 | 4.814746 |
| 2^22-1 | 21 | 19 | 20 | 5.064780 |
| 2^55-1 | 54 | 52 | 52 | 17.113894 |

Longer horizons beyond an actual dip add no live block. This observed
stabilization is not evidence about a hypothetical infinite survivor.
The moving all-odd tests retain a growing source payment as required.

## Fixed-source normalized energy

Consider the same fixed `m=27,H=55` at every conductor `Q=2^K`, `K>=7`.
Keep the coefficients c_i from L7770 unchanged. Distinct residue
indicators are disjoint, so the normalized counting norm is exactly

```text
||G_Q||_(2,Q)^2=Q^(-1) sum_i c_i^2.
```

It tends to zero as Q increases, while

```text
G_Q(27)=Pi_27(55)
       =log(205891132094649/87960930222080)>0.
```

Thus a source evaluation estimate
`G_Q(27)<=C_27*||G_Q||_(2,Q)` with a constant independent of conductor
is false even on these actual feasible correctors at one fixed positive
source and one fixed horizon. Allowing a constant depending on this fixed
H does not fix the conductor problem. This is not a moving-source example.
Doubling Q halves the squared norm exactly; the checker prints three
diagnostic norms at Q=128,2048,32768.

**Repair 1.** Restore the point-evaluation factor or retain the actual
source atom in a weighted norm. A complete-period point evaluation costs
sqrt(Q), and an atom of fixed positive weight prevents the norm vanishing.
This repairs the false inequality, but supplies no small source payment.

**Repair 2.** Retain the complete signed characters and ordered inventories,
as in L7770. This gives the exact optimal source payment Pi. It is the
best repair within the unrestricted L7766 problem, by L7770's lower
bound. Neither repair proves an upper bound on Pi as H grows.

The false statement is this conductor-uniform norm-to-evaluation step.
It is not a theorem against every weighted energy, every Fourier method,
or the original fixed-interval supplier. In particular, an additional
arithmetic estimate on the actual excursion remains outside its scope.

## Original selected boundary

Let `p_H` be the full fair coefficient survival probability from time
zero. Let F_j(p) be the conditional full-horizon survival probability
given a length-j word, zero if that prefix is dead, and set
`Delta_j=F_(j+1)(p1)-F_(j+1)(p0)>=0`. Along an actual source,

```text
F_(j+1)-F_j=(epsilon_j-1/2)*Delta_j.
```

This is a deterministic identity obtained from the two fair branch values;
it does not treat the actual source as a fair random trajectory.
Since `I_N` is a complete residue system modulo `N=2^k`, summing cancels
the terms j<k and gives

```text
C_N(H)-N*p_H
=sum_(j=k)^(H-1) sum_(m in I_N) (epsilon_j(m)-1/2)*Delta_j(m).
```

For L7500's actual selected sources R_H and their actual cuts q_m,

```text
mu0=sum_(m in R_H) F_(q_m)(m),
C_N(H)-mu0
=sum_(m in R_H) sum_(j=q_m)^(H-1) (epsilon_j(m)-1/2)*Delta_j(m).
```

The full count equals the selected terminal count here because a
coefficient-surviving positive +1 orbit cannot have descended below its
source. Consequently conversion from the full Fourier telescope must keep

```text
C_N(H)-mu0=(N*p_H-mu0)+(C_N(H)-N*p_H).
```

Replacing the original selected mu0 by N*p_H without this correction
is false. The consumer still requires the original selected mass.

The exact first tests give:

| H | C_N | N*p_H | original mu0 | N*p_H-mu0 |
| --- | ---: | --- | --- | --- |
| 22 | 2 | 46611/131072 | 5199/8192 | -36573/131072 |
| 55 | 2 | 44038035226351/2^50 | 3035157975289/2^46 | -4524492378273/2^50 |
| 65 | 0 | 1530343662856563/2^56 | 3296824010700539/2^57 | -236136684987413/2^57 |
| 100 | 0 | 302560669500543257546172187/2^96 | 9782098292993210131552993/2^91 | -10466475875239466663523589/2^96 |

At H=22 the cuts are `q_27=10,q_31=8`; at the other displayed horizons
they are `q_27=11,q_31=8`. Every per-source terminal and every initial
conditional mass is checked, not only the aggregate. No conductor or
physical-survival correction from L7500 is claimed to disappear.

## Reflection and positivity

For the **unselected full** Fourier identity,
`D_(-I)(a)=conj(D_I(a))`. The survivor-word transform Z_H is unchanged.
Thus the magnitudes `|D_I|,|Z_H|` and the zero mode `N*p_H` are identical
for I and -I. The negative 3x+1 cycles

```text
-5 -> -7 -> -10 -> -5,                  multiplier 9/8,
-17 -> ... -> -17 (11 steps, 7 odd),    multiplier 2187/2048
```

have every nonempty prefix expanding, and lie in -I_4 and -I_16. Checking
one exact period and its prefixes proves infinite survival. The finite
checks additionally compare positive and reflected counts at
H=22,55,100,800.

**Proved limited statement.** A phase-uniform upper bound on the Fourier
contraction, valid for both orientations and justified only by these
magnitude data, must be at least `1-N*p_H` on those data. It therefore
cannot tend to zero with p_H. A proof using only reflection-invariant
hypotheses must retain this obstruction.

**False unrestricted reflection inference.** A right-hand side written
only in terms of magnitudes does not automatically make an inequality
proved on positive intervals valid on negative intervals. The hypotheses
and the proof can still use positivity. For an explicit example,

```text
sigma(5)=2, sigma(6)=1, sigma(7)=7, sigma(8)=1.
```

Hence on I_4, `C_4(H)-4*p_H<=0` for every H>=7. The upper bound zero
has no phase dependence at all. It fails on -I_4 at sufficiently large H.
There is no contradiction because its proof used those positive sources.
This refutes the proposed automatic transport of *any* magnitude-only
right-hand side. It does not rescue a reflection-uniform norm argument.

Also, the selected reference mu0 depends on actual source cuts and is not
automatically reflection-invariant. Do not state the limited theorem with
the original selected mu0 without examining all those hypotheses.


## Further finite test and standing

A scan over m<=200000 and u<=800, stopped at the first coefficient dip,
examines 289876 live aligned states and finds no repeated odd core of x_u+1
on a single source's displayed path. Such a repeated core with an increasing
binary valuation and excessive coefficient gain would obstruct the structured
bank. Its absence in this finite set proves no general collision theorem.

The norm obstruction, corrected identities and reflection scope are
author-recorded. The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|replay]]
retains all exact inputs and the exploratory scan. The actual open link is
an asymptotic fixed-source excursion estimate or another arithmetic supplier.
The [[research/spine_potential/fixed_source_phase_discrepancy/fractional_green|fractional Green construction]]
keeps positive source atoms in its norm and has a different explicit tail gap.
