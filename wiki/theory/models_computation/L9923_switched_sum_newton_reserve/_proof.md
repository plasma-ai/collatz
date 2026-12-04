---
name: theory/models_computation/L9923_switched_sum_newton_reserve/_proof
title: "Proof: A switched sum reserve and its one-switch floor"
desc: "An actual-history sum norm contracts with switch financing and has an all-height zero/one-switch floor, while its global floor remains open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Proof: A switched sum reserve and its one-switch floor

***

Use the actual Newton recurrence and notation of L9919. The triangle
inequality gives, for V_B=(|A_B|+2^B)/q^B,

```text
V_(B+1)<=[h|A_B|+(2q+1)2^B]/q^(B+2)
        <=rho V_B,    rho=max(h,2q+1)/q^2.
```

The native pairs have h<q, so rho=(2q+1)/q^2<1. At p,q=3,2 it
is 5/4, explicitly failing the infinite-path control. With

```text
Gamma_B=k^5(q/4)^r_B V_B,
a=(2q+1)/(4q),    N_sum=J_a(Gamma_B),
```

every native edge satisfies Gamma_next<=a Gamma. The three values
of a are 257/512,17/32,4097/8192. Totality of J and its clipping
criterion give naturalness and strict payment exactly at sources with
Gamma>1. Call this open full-domain floor NF.

The zero/one-switch floor is a whole-domain theorem. More generally,
assume coprime q,p with q>=8 divisible by 4 and q<p<2q-1. With
no switches, q^B divides k, so k>=q^B and Gamma>1. With one switch
at j and sign sigma, write k=q^j b. Exact iteration gives

```text
q^(B-j) divides p^(j+1)b+sigma,
q^B <= p^(j+1)k+q^j <= (p+1)k^3.
```

The right integer is positive; q^j<=k and p<q^2 justify the last
inequality. Consequently Gamma>=q k^2 2^B/[4(p+1)]>k^2 2^B/8.
For k>=2,B>=1 this exceeds 1. For k=1 the only first edge in the
stated parameter range is p=q+1 and (1,1) to (1,0), whose target
has no outgoing arc edge. Thus there is no nonterminal exception.

This proof retains literal divisibility of the same source at every
switch. Fixed-switch estimates do not supply uniformity: repeated
segment bounds grow as a geometric sum in log_q p>1. L9919's
sharper max envelope proves larger finite switch ranges but also
leaves the unbounded count open.

The sharper reserve compares to this one without a false equivalence.
Since |A|+2^B<=(1+1/D)M,

```text
G/Gamma >= (7/4)^r/(1+1/D)>1,    r>=1
```

for the three native D values. At r=0 both floors are already proved.
Therefore global NF would imply global MF. No converse or logical
comparison with bare language exclusion is asserted.


## Verification record

Author-recorded argument. The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|exact evidence]]
checks only its stated finite inputs and arithmetic reductions. No independent
review or formal verification is asserted.
