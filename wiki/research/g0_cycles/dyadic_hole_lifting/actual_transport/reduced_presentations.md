---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/reduced_presentations
desc: "Pair/pair projection, terminal spacing and the precise boundary of the reduced endpoint cases."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:32:59Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/reduced_presentations

***

Use [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the actual normalization and endpoint conventions]].
These elementary implications have author standing. They preserve reductions
of the original presentations; they do not replace the complete supplier by
a larger module of forms.

## Crossing pair against crossing pair

Write the pairs as x_c-x_a and x_d-x_b, with a,b initial and c<=d terminal.
Let the literal word w from c to d have length r, exponent sum f and map
T_w(x)=Px+C_w, where P=3^r/2^f. Complete closing-coefficient cancellation
with actual signed units u,u' says u=u'P. Consequently s=s'+f>=f+1,
where s and s' are their actual binary contents: both raw pair numerators
are even. Thus x_a and x_c agree modulo 2^(f+1).

An odd-output exponent word of sum f is fixed by its initial residue
modulo 2^(f+1). Hence the actual source starting at a follows w as well,
including the final oddness bit. The normalized residual is exactly

    Z=u(x_c-x_a)-u'(x_d-x_b)
     =u'(x_b-x_(a+r)).

Its scalar is a unit. A distinct close Z gives a strict ORIGINAL pair
(b,a+r), even when that pair is outside the original four-label support.
The initial interval has length O(log K), so this forced forward path
does not reach the closing edge eventually. The empty-word case is included.

## One-sided terminal comparisons

Every terminal state has form Q*v_i*x0+a_i, with a_i,v_i in Z[1/6].
After cancellation of the Q*x0 coefficient of two normalized terminal-only
forms, their residual Z belongs to Z[1/6]. Actual normalization also gives
Z in (2/D)Z. Because D is prime to six, the intersection is 2Z.
Thus their gap is zero or has absolute value at least two.

This includes pair reductions, all-equal fallbacks and any retained inactive
presentation labels. It does not imply the corresponding claim for
initial-only forms: those retain a coefficient of x0 and are the separate
LOW problem.

## Cases not silently identified with pairs

A genuine L presentation (two initial vertices and one terminal vertex)
has a nonzero Q^2*x0 coefficient: its initial weights differ, so its raw
terminal coefficient is a nonzero multiple of Q. A genuine H presentation
(one initial and two terminal vertices) also has such a coefficient: the
two terminal multipliers differ, since a nonempty literal word cannot have
3^r=2^f. Actual primitive division and normalization do not erase these
nonzero coefficients. Neither can cancel completely against a pair or a
one-sided form. The terminal/initial height separation also prevents an
all-equal-height presentation from being genuinely crossing eventually.

Crossing pair against terminal-only form is the PT case of
[[theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_index|L8606]],
which gives a probability implication under explicit TAIL, not a general
deterministic original-pair projection.
[[theory/g0_cycles/L8608_uniform_single_state_tails/_index|L8608 supplies TAIL at author scope]].
[[theory/g0_cycles/L8607_mixed_barycenter_exclusion/_index|L8607 excludes genuine mixed H/L cancellation]]
including the late-terminal case by full coefficient ratios and disjoint
norm ranges. Genuine L/L is handled separately by
[[theory/g0_cycles/L8603_actual_lower_barycenter_projection/_index|L8603]].
