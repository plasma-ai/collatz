---
name: theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_proof
desc: "Proof of L6001: Finiteness of the coefficient stopping time for every positive integer is equivalent to absence of divergent positive orbits."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_proof

***

Write x_t=T^t(m), s_t=A_t log 3-t log 2 and

```text
e_t=sum_(j<t,x_j odd) log(1+1/(3*x_j)),
log(x_t/m)=s_t+e_t.
```

An unbounded positive orbit has no repeated value, since repetition
forces eventual periodicity. It therefore visits each finite set only
finitely often and tends to infinity. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the reciprocal sum of each finite distinct prefix]]
uniformly at M=1, so the nondecreasing e_t has a finite limit. Hence
divergence implies s_t tends to infinity.

The walk s_t then has a global minimum at a finite time u. Two distinct
times cannot have equal values: equality would make a nonzero power of
two equal to a power of three. Consequently s_(u+j)-s_u>0 for every
j>=1. The actual positive integer x_u has chi(x_u)=infinity.

Conversely, suppose chi(m)=infinity. All its nonempty coefficient
prefixes exceed one, and its orbit stays at least m by the positive
affine carry. If bounded, it eventually enters a positive cycle. For
one period of length p with a odd inputs,

```text
1=(3^a/2^p)*product_(odd cycle inputs x)(1+1/(3*x)).
```

There is at least one odd input; otherwise repeated halvings could not
return a positive state. Thus 3^a/2^p<1. Repeating the cycle eventually
drives the coefficient of the whole prefix below one, contradicting
chi(m)=infinity. The orbit is unbounded, hence divergent as above.

## Controls and integrality

The extracted suffix starts at one ordinary positive integer on the
original orbit. Neither a varying family of word realizers nor a
measure-zero exceptional set supplies that integer. For 3x-1, start 5
follows 5,7,10 with coefficient 9/8 per period and all prefixes expanding;
it has infinite chi but is bounded. The cycle-product sign is therefore
load-bearing. The proof of L6000 used here does not extend to multiplier
five. Neither side of the stated equivalence is established outright.
The proof supplies the bridge, not a proof of the no-divergence target.
