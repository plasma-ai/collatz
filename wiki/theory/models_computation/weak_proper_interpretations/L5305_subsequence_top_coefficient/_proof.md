---
name: theory/models_computation/weak_proper_interpretations/L5305_subsequence_top_coefficient/_proof
desc: "Leading contextual inequalities and a telescoping beta integral bound the top pure-t coefficient."
tags: []
sources: []
created: 2026-10-26T16:30:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5305_subsequence_top_coefficient/_proof

***

Let P(w)=c_empty+sum_{1<=|p|<=d} c_p N_p(w), where N_p counts scattered
subsequences equal to p and all coefficients are real. Suppose P is weak
on every canonical context of the eleven YAH rules. Then

    c_(t^d) <= 0.

This does not by itself exclude an inhomogeneous degree-d interpretation:
the degree on the particular pump t^n may be smaller than d. This is a
degeneration which the exact cubic and quartic identities handle in their
respective finite degrees. The separate
[[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|all-degree tensor argument]]
handles it in every degree; it is not a premise of this proof.

## Leading contextual inequalities

For d>=2 put c=c_(t^d), a_x=c_(x t^(d-1)), and b_x=c_(t^(d-1) x).
Apply the indicated rules in t-repeated contexts and compare the leading
coefficient of the resulting nonnegative polynomial in k:

    f1 t^k -> 0 t^(k+1)       : a_f+a_1-a_0-c >= 0;
    t0 t^k -> 1 t^(k+1)       : a_0-a_1 >= 0;
    2 t^k -> f t^(k+1)        : a_2-a_f-c >= 0;
    t^k t -> t^k 2           : c-b_2 >= 0.

The common positive factorial is suppressed. Their sum is

    a_2-b_2-c >= 0.                         (1)

Now use the carry t2->2t in prefix t^(a k) and suffix t^(b k), for
nonnegative integers a,b. Write q_j=c_(t^j 2 t^(d-1-j)). The coefficient
of k^(d-2) in the difference is

    Q(a,b)=sum_{j=0}^{d-2} (q_(j+1)-q_j)
                          a^j b^(d-2-j)/(j! (d-2-j)!).

All lower-degree terms of P contribute degree at most d-3, because the
carry has identical one-letter counts on both sides. Hence Q(a,b)>=0.
Homogeneity extends this to nonnegative rational a,b, and continuity to
nonnegative real a,b. Integrating along a+b=1 gives

    integral_0^1 Q(x,1-x) dx
       = (q_(d-1)-q_0)/(d-1)! = (b_2-a_2)/(d-1)! >= 0,

using the elementary beta integral. Together with (1) this gives c<=0.
For d=1 the same four constant inequalities suffice, since a_2=b_2.

## Scope

The argument excludes a positive coefficient at the total degree d on the
pure-t pump. If the potential has only degree-d terms and a constant,
P(t^k)=c_empty+c_(t^d) binomial(k,d), so properness fails. For an
inhomogeneous potential, the highest nonzero pure-t degree can be below d,
while mixed degree-d terms still contribute to the contextual inequalities.
No deletion of those mixed terms is justified by this argument.

[[theory/models_computation/weak_proper_interpretations/L5304_quartic_subsequence_properness_obstruction/_index|The degree-four exact identities]] additionally control every
possible lower nonzero pure-t coefficient in their stated finite degree.
