---
name: research/spine_potential/late_source_green/excursion_bounds
desc: "Correct directions of the polynomial excursion implications, their first-excursion and least-ancestor reformulations, and their unproved converses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/excursion_bounds

***

Write EXC(gamma) for a uniform bound T^t(n)+1<=C(n+1)^gamma
for every positive n and time t. The
[[theory/spine_potential/L8951_packet_excursion_implications/_index|packet implications]]
are exactly

```text
EXC(55/2) => PACKET => EXC(180) => L529.
```

This is not an equivalence at a specified exponent. In particular proving
PACKET is not shown to prove EXC(55/2). Quantitative consequences are
not impossibility theorems about finding a transfer proof.

The [[theory/spine_potential/L8952_finite_norm_excursion_consumer/_index|fixed-norm consumers]]
give EXC(36/5) from either the original late Green norm or SQPACK.
A bounded N-renewal sampled maximum gives EXC(8(log_2 3)^N), with
every final incomplete block included. An arbitrary positive source
weight gives its explicit weight-dependent bound, not automatically a
uniform polynomial exponent.

## First-excursion reformulation

Let rho(n)=inf{t>=1:T^t(n)<=n}, with infinity allowed. The statement
T^t(n)+1<=C(n+1)^gamma for all 0<=t<=rho(n) (all t if rho=infinity)
is equivalent to EXC(gamma), for gamma>0 and the same constant C.
Necessity is immediate. For sufficiency use strong induction on n:
if T^rho(n)(n)<n, apply the induction hypothesis after rho; if it
equals n, that segment repeats. If rho is infinite, the stated estimate
already controls the full future. Equality at return is not strict descent.

A prefix with at most R odd runs satisfies max(x_t+1)<=(n+1)^((log_2 3)^R).
Indeed an odd run has length r=v_2(x+1) and endpoint plus one
(3/2)^r(x+1)<=(x+1)^(log_2 3), and even runs only decrease the state.
This proves the two-run test elementarily. The number of runs in a late
excursion is not bounded here, so it does not give EXC at a fixed exponent.
No unproved Diophantine approximation theorem is being used as a premise.

## Least ancestors

Let a(y)=min{m>=1:T^t(m)=y for some t>=0}; time zero makes the set nonempty.
Direct substitution shows EXC(gamma) with C is equivalent to

```text
a(y)+1 >= ((y+1)/C)^(1/gamma) for every y>=1.
```

If 3 divides y, its only predecessor is 2y, also divisible by 3;
hence a(y)=y. The open lower bound concerns all other endpoints.
Ancestor counts above y do not supply ancestors below it. The packet
sandwich supplies a sufficient exponent 2/55 and a necessary exponent
1/180 for such a lower bound, with constants; it does not prove a
1/30 equivalence after dropping the variable carry and source price.

The [[research/spine_potential/late_source_green/half_descent/_index|half-descent construction]]
retains the quantitative consequences while testing a different transfer.
Its positive source moments do not discharge its late-head norm.
