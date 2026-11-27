---
name: theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum/_proof
desc: "Exact lower bound, nonnegative phase interpolation, and the complete finite dual."
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# theory/models_computation/pair_trace/L7770_exact_finite_phase_optimum/_proof

***

Put

```text
U={0} union {u+4: u=0,4,8,...; u+4<=H; u+4<sigma},
R_u=lambda_u/(u+1),
M_m(H)=max_(u in U) R_u,     Pi_m(H)=log M_m(H).
```

Assume the states `x_u`, `u in U`, are pairwise distinct. This is automatic
for an infinite survivor under the qualified bridge, and is checked on
each finite example below. Then the **minimum over the real functions
permitted by L7766** is exactly `Pi_m(H)`, attained with `A=gamma=0`.

The lower-bound parameter gamma is minimized at zero for every such
finite problem.

### Lower bound, with both endpoints

Let `L(x)` be the binary length of the odd part of `x+1` and
`D_m=1+bit_length(m+1)`. Since x_(u+1)+1<=2(x_u+1), binary length grows by at most one
per step. Thus L(x_u)<=bit_length(m+1)+u, which gives

```text
L(x_u)<=D_m*(u+1).
```

Telescope the live four-step inequalities to an actual aligned endpoint:

```text
s_u+G(x_u)-G(m)<=(1-gamma) log(u+1).
```

Using `G(x_u)>=-A-gamma log L(x_u)` and
`P=G(m)+A+gamma log D_m` gives

```text
P >= s_u-log(u+1)+gamma log(D_m*(u+1)/L(x_u))
  >= s_u-log(u+1).
```

Taking the maximum proves `P>=Pi_m(H)`. The source `u=0` is included,
so `Pi_m(H)>=0`. The proof applies to every structured L7769 certificate
as well, but gives only a lower bound on that smaller class's optimum.

### Attainment

Define on the displayed states

```text
G(x_u)=Pi_m(H)-s_u+log(u+1)=log(M_m(H)/R_u),
```

and set `G=0` at all other positive integers. It is well-defined under
the distinctness hypothesis and nonnegative everywhere. Each live block
has exact equality

```text
Delta_4 s_u + G(x_(u+4))-G(x_u)=log((u+5)/(u+1)).
```

Its complete source payment is `G(m)=Pi_m(H)`. No terminal is dropped.
The minimum is attained, not just an infimum.

This arbitrary function need not belong to L7769's polynomial bank.
L7766 explicitly allows it. Do not promote this equality to an optimum
formula for L7769 without a separate representation theorem.

### Logical strength and the finite-stopping converse

The all-source unrestricted small-cost assertion is equivalent to L529
under the qualified bridge and consumer. More locally, finite sigma
already gives bounded unrestricted costs, even without knowing what the
orbit does after that dip:

- If the finite set of live aligned states is distinct, the preceding
  construction stabilizes once the horizon passes sigma.
- If it repeats a state, the deterministic orbit is eventually periodic.
  Every positive cycle has coefficient multiplier less than one, by its
  positive affine carry. On that orbit
  `G*(x)=sup_(n>=0) log lambda_(4n)(x)` is finite and nonnegative.
  The restarted-coefficient identity gives
  `G*(x)>=log lambda_4(x)+G*(T^4 x)`. Setting it to zero off the orbit
  gives an admissible corrector with bounded cost and gamma zero.

The converse small-cost implication is L7766. This does not prove a
converse for FACT, AREA or the structured L7769 bank.

The strict threshold condition is not the same as `Pi=o(log H)`.
The latter is a sufficient strengthening, not the same numerical condition.

## Finite Fourier realization and the ordered dual

The minimizing function has a genuine finite phase realization, with
its exact source cost paid.

List the live aligned states as `z_i=x_(4i)`, `0<=i<=n`. Choose `K` so
their residues modulo `Q=2^K` are distinct. For a residue r, set

```text
E_r(x)=1_(x=r mod Q)
      =Q^(-1) sum_(a=0)^(Q-1) exp(2*pi*i*a*(x-r)/Q).
```

Take `c_i=Pi_m(H)-s_(4i)+log(4i+1)>=0` and

```text
G_Q(x)=sum_(i=0)^n c_i E_(z_i mod Q)(x).
```

This periodic function is globally nonnegative, has exactly the required
values on the actual states, and attains the same optimum. The characters
are never bounded separately: their complete sum is the residue indicator.
Reality, positivity, and source evaluation are proved before taking any
norm. In terms of the original source, every terminal phase can be written
using the exact affine identity

```text
exp(2*pi*i*a*x_u/Q)
=exp(2*pi*i*a*(3^o_u*m+B_u)/(2^u Q)).
```

Thus all phases and endpoints come from the same ordinary m. There is no
choice of a new CRT realizer at a later horizon. The sparse indicator form
evaluates the construction without enumerating its Q Fourier coefficients.

### Complete dual in this enlarged bank

Allow arbitrary nonnegative coefficients on these residue indicators and
pay the actual source value. A nonnegative block multiplier vector y has
the signed inventory

```text
nu_y=delta_(z_0)+sum_(j=0)^(n-1) y_j*(delta_(z_(j+1))-delta_(z_j)).
```

The residue indicators separate every support point. Dual feasibility
therefore requires exactly

```text
1-y_0>=0,
y_(j-1)-y_j>=0 (1<=j<n),
y_(n-1)>=0,
```

or `1>=y_0>=...>=y_(n-1)>=0`. Such a y is a convex combination of
prefix indicators and the zero vector. Writing
`t_i=s_(4i)-log(4i+1)`, its advantage is
`sum_j y_j*(t_(j+1)-t_j)`, so its maximum is exactly `max_i t_i=Pi`.
The prefix ending at a maximizing endpoint attains it.

This closes the arbitrary signed-inventory issue **for the saturated
finite residue bank**. It does not contradict L7767: its old bank did not
contain these separating nonnegative functions, and its dual weights were
not forced to decrease. It does not prove that the original L7769 bank
forces these inequalities.

The earlier signed witness `4 delta_1079-3 delta_47` is already excluded
by `E_15` modulo 16: its inventory is exactly -3. The finite complete bank
handles every signed inventory on that finite trajectory, not just this
one witness.


The dependencies are the [[theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_index|paid-cost consumer]]
and [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|coefficient-stopping bridge]],
at their author-recorded standing. The argument is author-recorded, not
independently reviewed. It does not assume a finite bound on the growth of
Pi along a hypothetical infinite survivor.
