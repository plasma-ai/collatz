---
name: theory/models_computation/recursive_capture/L5857_separated_run_no_gain/_proof
desc: "Exact argument and scope for L5857."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T04:44:00Z
---

# theory/models_computation/recursive_capture/L5857_separated_run_no_gain/_proof

***

After deleting initial o letters fixing zero, a nonzero zero-head offset
has odd numerator and exact denominator 2^b. Hence E(0)=F(0)>0 forces
b_E=b_F. Comparing the coefficients of (3/2)^s in B_s(0)=D_s(0) gives

\[
 J(0)=3^{d-t}2^{t-2}=3^v2^{d-v-2},\qquad v=d-t.
\]

The numerator of a dyadic rational cannot have a negative power of 3,
so v>=0. This positive zero-head offset has exact binary denominator
b_J=v+2-d. The first non-o letter of reduced J is u or p. Its positive
offset contributes at least 3^{a_J-1} to the final numerator: an initial
u contributes exactly that power, while an initial p contributes 3^{a_J}.
Every later non-o offset makes a further positive contribution. Since the
exact numerator is 3^v, necessarily a_J<=v+1. Consequently

\[
 a_D-a_B=a_J+t+a_F-(1+a_E)=a_J-v-1\leq0.
\]

For equality, the first letter is u and there are no later non-o letters;
thus J=u o^v. Its binary count v+2 forces d=0. Then E,F have equal
counts and equal offsets, and
[[theory/models_computation/L5843_affine_count_decoder/_index|uniqueness of the fixed-count decoder]]
gives E=F. The replacement merely moves a cut in one odd run.

The outer deficit is a_B-a_D>=0, so
[[theory/models_computation/recursive_capture/L5853_all_run_head_compiler/_index|the complete monomial finishing obstruction]]
rules out strict payment by that architecture. A test over
d=-16,...,12 and v=0,...,128 also exhibits the nontrivial loss
J=uopoopopoppp, J(0)=3^11/2^19 and a_J-v-1=-6.
For E=upppppppu, F=uupouuoopop and t=-17, the offsets agree for every
s>=17 while six ternary factors are lost. Exact replays include
s=17,18,32,128. The inequality proves the all-parameter failure;
the finite test is a witness and implementation check.

Coupled changes involving the actual cofactor, a different companion or
later common-future meetings do not meet these hypotheses and remain open.
