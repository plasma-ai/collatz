---
name: theory/spine_potential/L8935_finite_potential_source_consumer/_proof
desc: "Proof of L8935: A non-strict finite-depth comparison pays every fixed source future, including all cycle tails."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:32:25Z
---

# theory/spine_potential/L8935_finite_potential_source_consumer/_proof

***

Use [[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933's exact transfer coefficients]]
and assume D^16 v_E<=v_E. This hypothesis is the
[[theory/spine_potential/L8936_nonstrict_exterior_comparison/_index|refuted exterior comparison]];
the implication below is conditional and its hypothesis is false. The source
is summable: the divisor expansion gives

```text
A(M)=sum_(m=1)^M a(m)
    = M+sum_(j>=1)2^(j-1)floor((M+1)/3^j) <= 2M+1,
```

so dyadic summation with exponent alpha=5/4 yields ||v||_1<infinity.

Order the state space as E,C. The core never exits, so

```text
P = [ D  0 ],   C0=[0       a0],  a0=2^(-s), b0=(3/2)^s,
    [ B C0 ]      [b0      0 ],
Q=P^16=[D^16 0; B16 C16],    C16=(9/16)I.
```

Here the notation C0 denotes the two-by-two matrix, not a scalar. For
each source m>=3 reaching a core endpoint y<=2 at its sixteenth renewal,
positive affine carry gives L_16(m)<= (y/m)^s <=(2/3)^s.
Consequently ||B16 h||_1<=(2/3)^s||h||_1 for h>=0 on E. Define

```text
u_E=v_E,
u_C=(I-C16)^(-1)(v_C+B16 v_E)=(16/7)(v_C+B16 v_E).
```

This is strictly positive, u>=v, and

```text
||u||_1 <= ||v_E||_1+(16/7)(||v_C||_1+(2/3)^s||v_E||_1)<infinity.
```

The exterior hypothesis and the core identity Qu_C=u_C-v_C prove
Qu<=u. Positivity then yields Q^j u<=u for every finite j. In particular,
for the same original positive integer m at every horizon,

```text
u(m)L_(16j)(m) <= u(R^(16j)m).                           (1)
```

If the sampled orbit has no repeated endpoint, summing (1) at every
finite H gives

```text
v(m)sum_(j=0)^H L_(16j)(m)
 <= sum_(j=0)^H u(R^(16j)m) <= ||u||_1.                 (2)
```

Monotone convergence proves finiteness of the complete sampled series.
If a sampled endpoint repeats, the actual T-orbit is eventually periodic.
For any positive T-cycle its affine return is x=rho*x+B with B>0:
there must be an odd step, since positive halvings alone cannot return.
Thus 0<rho<1. Sampling on this finite cycle gives a geometric coefficient
tail, again with finite sum. All repeated cycle terms are included; no
classification of positive cycles is assumed.

In either case the sampled coefficients tend to zero. Since their
ordinary sampling times strictly increase, some actual positive-time
coefficient prefix is below one. The implication to L529 consumes
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001's author-recorded coefficient-stopping bridge]],
including its dependence on L6000. No independent verification or
improvement of that premise is supplied here.

Equation (2) is a bound for each original source separately. Summing its
right side over infinitely many m would be invalid; this proof does not
establish sum_j ||P^(16j)v||_1<infinity, the ordinary Green norm, or a
polynomial bound for the ordinary stopping time.

A stronger conditional variant retains an aggregate sampled bound. If
D^16v_E<=q v_E for a fixed 0<=q<1, positivity gives
Z_E=sum_(j>=0)D^(16j)v_E<=v_E/(1-q). The full Green sum
Z=sum_(j>=0)Q^j v then has

```text
Z_C=(I-C16)^(-1)(v_C+B16 Z_E),
||Z||_1 <= ||v_E||_1/(1-q)
           +(16/7)(||v_C||_1+(2/3)^s||v_E||_1/(1-q)).
```

These formulas follow first for nonnegative finite partial sums, then by
monotone convergence and the convergent core matrix series. At q=1/2
the first term is 2||v_E||_1. Even this stronger sampled estimate does
not by itself bound the unbounded within-renewal costs G, and no strict
comparison is proved here.

For the native minus map the exterior state 10 is R-fixed with coefficient
9/8. Its positive self-contribution violates the required non-strict
comparison. The plus sign is also essential to rho<1 on positive cycles.
For native multiplier five the same v loses the basic homogeneous
quarter-moment and large-source contraction; the two-state core used
here is not an invariant native five core. These controls prevent a
mean-contraction argument from replacing the actual positive atoms.
