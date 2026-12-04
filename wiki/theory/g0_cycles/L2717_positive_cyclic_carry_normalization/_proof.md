---
name: theory/g0_cycles/L2717_positive_cyclic_carry_normalization/_proof
desc: "Positive cyclic integer carries terminate at the greatest bounded-forcing fixed vector in the seed residue class."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# theory/g0_cycles/L2717_positive_cyclic_carry_normalization/_proof

***

A carry reduces G_i to its representative in {1,...,2^alpha_i} and
adds 3z to the next coefficient. The defining equations remain exact.
The altered coordinate is

```text
R'_(i+1)=(3R_i+f*(G_i-2^alpha_i*z))/2^alpha_i > 0.
```

The same calculation proves positivity when t=1, using the old R_i in
the displayed expression and combining both coefficient updates. Every
coefficient remains positive. The positive integer potential sum(R_i)
decreases by f*z>=f at each update. Therefore there are finitely many
updates, and any maximal legal update sequence ends with the stated bounds.

For order independence, fix the initial residue r_j=R_j modulo f. Let
C_j(x) be the least positive integer y congruent to r_j modulo f with
2^alpha_(j-1)*y>3x. This is a nondecreasing function of x. A positive
initial G means R_j>=C_j(R_(j-1)) for every j. Each update replaces one
coordinate by C_j of its predecessor. The supersolution inequalities
persist: the changed predecessor of the next inequality only decreases.

Any fixed vector T below the initial R stays below every updated vector,
by monotonicity of C. The terminal vector is itself fixed and below the
initial R, hence is the greatest such fixed vector. This characterization
also proves order independence. The argument includes a one-coordinate
map C_0(R_0), where decreasing its input preserves the supersolution.

Unrolling the periodic equations gives D*R_0=f*sum_i c_i*G_i. The
right side is positive, so D>0. Substituting the terminal coefficient
bounds gives the displayed entrance bound. These calculations preserve
all cyclic phases; they do not edit a return endpoint independently.

On an ordinary paired source the periodic minimum and maximum loops
give possible positive seeds. That application and its full U seams are
explained in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/normalization|normalization analysis]].
The claim itself is an integer lattice theorem and does not assume such
a source. It does not infer a literal target from positive coefficients.
