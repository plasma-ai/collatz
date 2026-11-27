---
name: research/g0_cycles/trace_integrality/segment_filters/local_filter_limits
desc: "Exact bounded local failures and two-type block equations motivate the balanced-window construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/local_filter_limits

***

## First repair: extend the local filter and then change the operation

The bounded local test allows all tails in {2,3,4}, all full-D unit denominators
rather than only 2 and 3, and a positive literal output on every permitted
window. `evidence/util/three_tail_local.py` enumerates a full row basis, tests every dependent
window and every adjacent-letter constraint, and retains any filter for
which five is not inverted. It finds no absorbing filter in the following
complete degree/height ranges:

* Degrees 2 through 11 with normalized heights {0,1}.
* Degrees 4 through 8 with normalized heights {0,1,2}.

The tail-{2,3} control recovers `2 Gamma_2` at degree five. Allowing other
unit denominator primes therefore does not repair these bounded local
families. This is not a failure of all rational operators on the cyclic
source algebra.

A two-type construction solves two block equations for a common affine
boundary map. Put `P_t=11 2^t`, so

```text
R_t=rho(P_t)=4^(t+1)+3^t,
D_t=4^(t+1)-9*3^t.
```

Choose two literal target blocks Q_a,Q_b of the corresponding classes and
solve

```text
rho(Q_t)=lambda R_t+delta D_t,  t=a,b.
```

Then the scalar target boundary is `z=lambda*x+delta*b`. The full polynomial
version of the same two equations has determinant

```text
2(Y+2)4^(a+1)Y^a (4^(b-a)-Y^(b-a))/(4-Y).
```

All its roots are zero or have modulus 2 or 4. Thus the determinant is a
unit in `Q[Y]/(Y^K-2^A)` whenever `K<A<2K`. This restores full singular-mode
support for the two-type block identity; scalar agreement at Y=3 alone
would not suffice.

`evidence/util/two_tail_maps.py` enumerates all target block pairs for tail types
{2,3}, {2,4}, {2,5}, {2,6}, respectively 350, 1,260, 4,620 and 17,160 pairs.
It solves the exact affine laws and tests symbolic maximum inequalities.
The initial test over all `u=x-b>=0` finds a 6-smooth denominator only for
{2,3}. The actual ordinary integer source supplies a stronger lower bound.

At a first one, two preceding twos imply `x-1=18k` with k a positive integer.
The next first-one integer has

```text
k_next=3^(t-2)(81k+5)/4^(t+1).
```

It is odd, so `v_2(81k+5)=2(t+1)>=6`. Consequently k is 11 modulo 64;
k=11 gives valuation seven and is impossible. Thus `k>=75` and `x-1>=1350`.
This uses ordinary integer rows, not a rational word or a changed-forcing
normalization. Under this bound, the {2,4} test finds

```text
lambda=847/576, delta=215/576,
1122   -> 1221,
112222 -> 221122.
```

The same full polynomial law also holds for

```text
11222 -> 21212.
```

Writing the common functions explicitly,

```text
Gamma(Y)=(Y^7+2048)/(64Y^2(Y+2)),
Delta(Y)=(Y^6+2Y^5+4Y^4+16Y^3-128Y-512)/(64Y^2(Y+2)),
rho_Qt(Y)=Gamma(Y)rho_Pt(Y)+Delta(Y)(2^(2t+2)-Y^(t+2))
```

for t=2,3,4. The cyclic cocycle cancels the Delta term, giving the complete
identities `V=Gamma W` and `H=Gamma C`. At Y=3 the boundary is
`z=(847x+215b)/576`, so ordinary integrality is automatic at all prime
powers. The polynomial identities are checked symbolically in
`evidence/util/virtual_binomial.py`.

The virtual positive-filter rank theorem proves the global rank statement
without needing this ordinary lower bound.
