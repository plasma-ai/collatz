---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/transport_limits
desc: "Exact failures of phase erasure, short-order conductor coverage and canonical binary parsing."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T10:43:46Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/transport_limits

***

The [[theory/models_computation/L9648_full_conductor_phase_transport/_index|full-conductor transport theorem]]
is an identity with a useful restricted unit-jump case. A general
nonvanishing input is still missing. These failures delimit particular
repairs; they are not prohibitions on all source-dependent constructions.

## Do not erase the phase or cancel a nonunit

Primitive words need not have coprime length and weight. For
(1,1,3,1,2,2), K=6,A=10,D=295; the phase tau=176 is not one.
The phase-polynomial construction gives rho_0=1249 and jumps 216,81.
Erasing Y changes the evaluated source numerator. A second retained
example of type (20,32) has multiplier d'=5 sharing a factor with D;
the companion d''=1631 restores the exact equivalence. Both complete
words are retained as inputs to the [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|exact replay]].

## Short-order prime factors do not cover the conductor

For coprime K,A, define omega as in L9648. At each full prime power
p^e dividing D, call it short if the order of omega modulo p^e is less
than K. Let S be the product of those full prime powers. Consider

    w=(2,2,1,1,2,2,1,2,1,1,2,2,1,2,1,2,2).

Here K=17,A=27, D=5077565=5*71*14303. The respective orders are
4,35,7151, so S=5. The actual closed-source numerator is 720692765,
with gcd(D,rho_0)=5; its minimum rotation numerator is 407611115>3D.
Thus every short-order fold vanishes while the full source is nonintegral.
It has seven nonzero level jumps. This refutes coverage by the selected
factors on all positive thin sources. It does not refute a theorem using
additional ordinary-source constraints or the omitted conductor factors.

## A canonical parent parser is not universal

Start with the expanding parent U=(1) and contracting parent V=(2).
Their concatenation UV expands. The canonical reduction pairing every U
with the following V therefore cannot reduce adjacent U occurrences.
The positive primitive binary source

    w=(2,2,2,2,1,1,1,2,2,2,2,1,2,1,1,2,1)

has type (17,27), original D=5077565 and minimum numerator 429358643.
It already fails that pairing at the first level. Christoffel words can
reduce under the rule, but that does not establish arbitrary binary-word
coverage. Larger alphabets, exceptional subwords, or a source-dependent
grammar lie outside this counterexample's conclusion.

## Exact missing input

A jump identity, a positive coefficient count or success on a selected
prime factor is not the literal nonzero original-D image. The full-phase
construction has removed the accidental loss of conductor information;
it has not removed the integer-closure solution. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/native_flows|native-flow repair]] therefore retains whole native paths
and tests additional height statistics, with its own explicit failures.
