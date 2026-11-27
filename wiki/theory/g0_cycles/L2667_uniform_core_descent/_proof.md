---
name: theory/g0_cycles/L2667_uniform_core_descent/_proof
desc: "Uniform runs of three, four or five ones with at least four following twos admit a full-mode integer descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2667_uniform_core_descent/_proof

***

Use [[theory/g0_cycles/L2666_centered_segment_admission/_index|L2666's centered admission law]]
with c=1. The centered defect of a free letter 2 is zero. For the three
core replacements its common ratio is respectively 175/81, 121/81 and
121/81; these identities follow by substituting the displayed words in
rho_3. Their denominators are powers of three, hence prime to D.

For full source support use polynomial defects

```text
F_R(Y)=(4-Y)*rho_R(Y)-(2^sum(R)-Y^len(R)),
F_2=0,
F_(1^r 2^4)=2Y^4*(Y^r-2^r)/(Y-2).
```

They obey the concatenation law with Y replacing 3. Every nonzero root
of the core denominator has modulus two, whereas a source root has
modulus 2^(A/K)>2. Also 4-Y is a unit since A<2K. Thus the cyclic
cocycle proves rho_v=Gamma*rho_e in the full algebra, without inverting
rho_e. This is the full forcing identity V=Gamma W. Applying the
inverse of Y-3 proves H=Gamma C for the actual source cofactor.

Here is a finite exact coefficient certificate for the rank inequality.
Write u=x-b at a core start. Every source state has u>0: the centered
binary rows have nonnegative additive terms, some positive, and cyclic
slope 3^K/2^A<1. For any word define coefficient pairs by

```text
(a_0,d_0)=(lambda,0),
(a_next,d_next)=(3*a/2^e,(3*d+4-2^e)/2^e).
```

The corresponding state is b+a*u+d*b. Source pairs start with lambda=1;
target pairs start with the displayed ratio. Include both target endpoints
and also lambda times the source endpoint pair. For each target pair in
that order the following source index has a_source>=a_target and
d_source>d_target:

| r | Dominating source indices |
| --- | --- |
| 3 | 2, 3, 1, 2, 3, 1, 2, 3, 3 |
| 4 | 1, 2, 3, 4, 2, 3, 1, 2, 3, 3 |
| 5 | 1, 2, 3, 4, 4, 5, 1, 2, 3, 4, 4 |

These are rational inequalities from the displayed recurrence, replayed
by `segment_checks.py`. They imply strict domination for u>0 and b>0.
Every free target two decreases its state toward b, so no free tail
exceeds the larger of its initial state and b, both below the source
maximum. The target word is nonconstant, and its period is at most K.
This proves strict original rank. The
[[research/g0_cycles/trace_integrality/segment_filters/segment_grammars|mixed-core and background constructions]]
retain the distinct scalar and full-support obligations for those other
grammars; their finite successes are not consumed here.
