---
name: theory/models_computation/L11863_sparse_positive_filter_measure_barrier/_proof
desc: "Under fair bits or the no-000 Parry law, changing positive filters with bounded support have almost surely bounded paid floors; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11863_sparse_positive_filter_measure_barrier/_proof

***

**Standing.** Author-recorded.

Put r=9/8 and kappa=3/log2(r). For a constant-output certificate of
length m+1 put F_c=8^(m+1)/c(r)-1.

Under fair bits, and under the no-000 Parry law, the
positive-cone floors using at most J nonzero coefficients are almost
surely bounded, for every fixed J. Positions and coefficient heights
may vary arbitrarily.

Fix m and put Q_(i,j)=e_(i+j+1)-e_(i+j) for 0<=i<m. Constant
output is the equation Qc=0. First remove the coefficient freedom.
A nonnegative integer
kernel vector c on J positions contains a minimal nonnegative kernel
support T. The kernel on T has dimension one: otherwise perturb a
strictly positive vector along an independent kernel direction until a
coordinate first becomes zero, contradicting minimality. Cofactors of
independent rows give a primitive nonnegative integer ray v. Every
entry of Q is in {-1,0,1}, so expansion of each determinant bounds
its absolute value by (|T|-1)!. Thus every coefficient of v is at
most H_J=max(1,(J-1)!). Since each original positive integer
coefficient is >=1,

    v(r)<=H_J c(r),  F_v+1 >= (F_c+1)/H_J.

Unbounded J-tap floors would therefore imply unbounded floors with the
fixed height bound H_J. This bound concerns primitive rays; arbitrary
integer multiples need not satisfy it.

If F_v>=0, then v(r)<=8^(m+1), so deg(v)<=kappa(m+1). There are only
O_J(m^J) such polynomials of height <=H_J. For a specified polynomial,
conditional on e_0,...,e_d, its constant-output equations determine at
most one continuation e_(d+1),...,e_(d+m), because the last coefficient
is nonzero. The probability is <=2^(-m) for fair bits and
<=C*lambda^(-m) for the no-000 Parry law, as follows. In the three-state
presentation recording the final zero-run length, the Perron root lambda
satisfies lambda^3=lambda^2+lambda+1.
A positive right eigenvector h gives transition weights
h_next/(lambda*h_current). A prescribed allowed continuation of length m
has probability at most (max h/min h)*lambda^(-m), by telescoping.
Both polynomially weighted sums converge. Almost surely no
such polynomial has a nonnegative floor at sufficiently large m; the
finitely many remaining lengths have bounded floor, since c(r)>=1.
Intersect over J.

This is not an all-integer barrier: a prescribed integer tape could lie
in the exceptional set, and the general positive-cone repair allows
unbounded support. The planted law of L11862 is different from these two laws.
Increasing support is outside the obstruction's hypotheses.
