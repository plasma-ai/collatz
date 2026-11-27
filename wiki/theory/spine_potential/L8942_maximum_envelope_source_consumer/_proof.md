---
name: theory/spine_potential/L8942_maximum_envelope_source_consumer/_proof
desc: "Pointwise finiteness, least-envelope construction, window domination, and the complete fixed-source consumer."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8942_maximum_envelope_source_consumer/_proof

***

Use the exact positive shortcut map and renewal coefficients of
[[theory/spine_potential/L8933_exact_size_renewal_kernel/_index|L8933]].
Write s=1/4, S=R^N, q(m)=L_N(m), and ell_j(m)=L_(Nj)(m). Define

```text
(M_N f)(y) = sup_(m:S(m)=y) q(m)f(m),   sup(empty)=0,
h_(N,J)(y) = max_(0<=j<=J) (M_N^j v)(y),
H_N(y) = sup_(J>=0) h_(N,J)(y).
```

Because all multipliers are positive, M_N commutes with pointwise
suprema. Multiplicativity along the same original integer gives

```text
(M_N^j v)(y) = sup_(m:S^j(m)=y) v(m)ell_j(m),
h_(N,0)=v,   h_(N,J+1)=max(v,M_N h_(N,J)).                (1)
```

These are finite-horizon identities before taking a monotone limit.
Positive affine carry gives ell_j(m)<=(y/m)^s for every actual path
from m to y. Also a(m)=2^v_3(m+1)<=m+1, so v(m)m^(-s)<=1. Therefore

```text
0 < v(y) <= H_N(y) <= y^s < infinity.                   (2)
```

No cycle classification or termination assertion is used in (2). Shifting
j by one in (1) gives M_N H_N<=H_N. If h>=v and M_N h<=h, induction
gives h>=h_(N,J) at every finite J, hence h>=H_N. Thus H_N is the least
majorant with the individual-edge inequalities in the statement. In
particular, a summable member of this class exists if and only if H_N is
summable. A linear supersolution Qh<=h, Q=P^N, lies in this class because
each nonnegative summand of Qh is at most h at its endpoint.

## The full sampled future

Assume sum_y H_N(y)<infinity. Fix an original positive integer m. If its
sampled endpoints S^j(m) are all distinct, then for every finite J,

```text
v(m) sum_(j=0)^J ell_j(m)
  <= sum_(j=0)^J H_N(S^j(m)) <= sum_y H_N(y).             (3)
```

Monotone convergence pays the complete sampled series. If an endpoint
repeats, the actual ordinary orbit is eventually periodic. An ordinary
positive cycle contains an odd step; its affine return is x=rho*x+B
with B>0, hence 0<rho<1. The sampled map on that finite cycle eventually
repeats too, and one sampled period has coefficient a positive power of
rho. Its entire tail is geometric. The finite prefix and the full cycle
tail therefore have finite total mass. Equation (3) is not asserted as
a uniform bound for repeated endpoints, and no cycle term is discarded.

In either case ell_j(m) tends to zero. Some positive sampled prefix has
ordinary coefficient below one. This holds for every positive m, so
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|the qualified coefficient-stopping bridge]]
gives L529, retaining its L6000 premise. The argument proves no aggregate
ordinary-time Green bound or polynomial ordinary stopping bound.

## Domination by the window cost

Set sigma(m)=sigma_N(m), allowing infinity, and define the occupation
profile of the windows by the extended nonnegative sum

```text
A_N(y)=sum_(m>=1) v(m)
          sum_(0<=j<sigma(m), S^j(m)=y) ell_j(m).
```

We prove H_N<=A_N without first assuming that any window closes. Consider
one finite path contribution v(m)ell_J(m) ending at y. Start at m and
split this finite path whenever a complete sigma-window fits before its
endpoint. A complete window from z to z' satisfies
v(z)ell_sigma(z)(z)<=v(z'). After finitely many such splits, the remaining
length r is strictly less than sigma(z) for some actual intermediate
source z; this includes the case sigma(z)=infinity and the case r=0.
Multiplicativity gives

```text
v(m)ell_J(m) <= v(z)ell_r(z),  S^r(z)=y,  r<sigma(z).
```

The right side is a term of A_N(y). Taking the supremum over finite J and
m proves H_N(y)<=A_N(y). Nonnegative rearrangement now gives

```text
sum_y H_N(y) <= sum_y A_N(y) = Gamma_N.                  (4)
```

This also supplies a finite-horizon proof of the window consumer. An
infinite final window is retained in A_N, not assumed absent. The two
possible original-source outcomes in (3) then pay the entire sampled
future whenever Gamma_N is finite.

## Controls and integrality

For the native minus map, R(10)=10 and its coefficient is 9/8. Its
maximum envelope at 10 contains v(10)(9/8)^(Nj/4) for every j and is
infinite. Positive carry, used in (2), fails there. For native five,
positive carry still makes the corresponding maximum envelope pointwise
finite, but the homogeneous quarter-moment and large-source tail factors
are greater than one. Pointwise finiteness gives no summable norm for
that map either.

Every maximum is over actual integer paths with a fixed original source
and its fixed price v(m). Neither a complete-residue mean nor a changing
representative appears. The claim is author-recorded, tier 0; its global
summability hypothesis is open.
