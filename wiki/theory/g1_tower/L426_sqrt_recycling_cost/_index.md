---
name: theory/g1_tower/L426_sqrt_recycling_cost
desc: |
  L426 asks for a lower bound on the length of a mantissa return
  on the shortcut map. Under the odd-count fence the proposed
  E-form gives N > 0.22*sqrt(X_f). Counting the first even
  departures separately sharpens the SQ threshold.
tags: []
sources: []
id: L426
statement: |
  Use the positive shortcut map T. Take a window of N >= 1 steps
  with odd endpoints A, B and every value >= X_f >= 1. For odd x
  write d = v_2(x+1), m = (x+1)/2^d. Let O count odd departures,
  E = N - O and u = m_B/m_A. Let q_217 be the convergent denominator
  of log2(3) with q_0 = 1. For O < q_217, u = 1 implies the SQ leg
  O > sqrt((X_f + 1) - 1.443)/11.4165 (requiring a refinement of
  L377's SQ estimate) and the PW leg O*E > (X_f + 1)*ln2/57
  (57 is integer-optimal in L376's uniform rational approximation
  bound). In the E-form,
  N = O + E >= 2*sqrt(O*E) > 2*sqrt(ln2/57)*sqrt(X_f + 1).
  Equality in AM-GM holds exactly when O = E.
  Thus N > 0.22*sqrt(X_f). Write C = ceil(O log2(3)),
  gamma = C - O log2(3) and s = N + d_B - d_A - C >= 0.
  If X_f + 1 >= (C - 1)/(gamma ln2), the exact drift forces
  E > C + s - 1, contradicting L377's ceiling. At floor 2^88
  the refined SQ estimate excludes every O <= 2536477993502,
  including L377's census range through 10^12. [map: T]
status: open
depends_on: [L376, L377]
created: 2026-07-23T23:30:00Z
updated: 2026-12-16T02:15:24Z
---

# theory/g1_tower/L426_sqrt_recycling_cost

[[theory/g1_tower/_index|..]]

***

## Significance

The proposed bound combines
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376's product estimate]]
with the
[[theory/g1_tower/L377_u1_residual_collapse/_index|depth and drift identities of L377]].
It would give L427 a length bound for windows with equal endpoint
mantissas. It says nothing about a changing ratio of mantissas.

## How to verify

Use the strict product inequality in L376's proof before dropping
the additive one. Check the equality case of AM-GM on the window
1 -> 2 -> 1. For the covering argument retain the exact drift
from L377, including its integer slack. Check the floor and the
rounding of the SQ threshold separately using the
[refined estimate](../../../research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join/_index.md).

## Current standing

Open. The proposed constant 0.22 uses the E-form. L377's displayed
SQ polynomial gives the cutoff 1,540,939,600,246 at floor 2^88.
The literal decimal bound needs the refinement in the research
argument. The zero census through 10^12 is unaffected.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this row
inside the return-side collapse: the u = 1 channel's
square-root-of-height price, composed from the L376/L377 legs and
consumed by the recycling funnel as its u = 1 input]].

## Roadmap

- [x] L376 gives the product estimate and L377 gives the exact
  drift, the even-step ceiling and the original SQ inequality.
- [x] Independently check the
  [[research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join/_index|E-form join, covering split and refined SQ argument]]
  as one statement with the stated fences.

## Research

Approaches and exploratory work concerning L426 are collected in
[[research/g1_tower/sqrt_recycling_cost_l426/_index|its research collection]].
