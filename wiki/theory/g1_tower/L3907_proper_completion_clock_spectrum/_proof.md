---
name: theory/g1_tower/L3907_proper_completion_clock_spectrum/_proof
desc: Proof of the exact statement and its scope for ordinary positive sources.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:16:18Z
---

# theory/g1_tower/L3907_proper_completion_clock_spectrum/_proof

***

Use T(x)=(3x+1)/2 at odd x and x/2 at even x. A divergent
ordinary trajectory has no repeated state, since a
repetition would make its future periodic. It therefore tends to
infinity. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies a uniform reciprocal bound on its finite distinct prefixes]].
Taking increasing prefixes gives sum_t 1/x_t<infinity. The exact
product

```text
x_t/(n*A_t)=product_(j<t, x_j odd) (1+1/(3*x_j))
```

has a finite positive limit because its logarithm is bounded by
sum_j 1/(3*x_j). Consequently A_t tends to infinity and x_t/A_t
has a finite positive limit. The shifted affine identity gives

```text
Phi(n)=n+1+sum_(j>=0, x_j even) 2^j/3^s_j >= n+1.
```

The series has nonnegative terms, and its partial sum is exactly
(x_t+1)/A_t. The difference between the shifted and unshifted limits
is 1/A_t, which tends to zero. In particular Phi has finite sublevels
on the ordinary divergent sources.

If u joins n at clocks L,t, both tails are divergent. The factors
after the merger are identical, so comparison of the two limits
proves Phi(u)=2^(L-t)*3^(s_t-S)*Phi(n). The bound Phi(u)>=u+1
then gives the stated finite interval when lambda<=C.

For fixed u, the ratio Phi(u)/Phi(n)>0 fixes lambda. If two phase
pairs give the same lambda, an integer power of two equals an
integer power of three. Unique factorization forces both exponent
differences to be zero. Thus each of the finitely many possible
sources contributes only one phase pair.

Define a primitive head as the prefix of a source u ending at its
first contact with the original path {x_t:t>=0}. After a contact,
determinism forces the entire common suffix. Since the original path
never repeats, first contact has one original clock and one donor
clock. Each eligible source therefore contributes only one primitive
head. An empty head is allowed if u itself is an original state.
For a nonempty primitive head at t>=1, its final donor parity differs
from the final original parity: each branch of T is injective, so
equal parities would already give the preceding contact. This is
only a necessary local criterion in finite-prefix experiments; those
experiments need not certify absence of a future cyclic return.

Ordinary integrality is essential to the finite interval. Formal
infinite words, rational shadows, and changing positive realizers
do not satisfy its premise. Signed cycles have no positive proper
completion of this kind (the native signed fixed point has shifted
value zero). The reciprocal bound used here is for multiplier three;
its counting proof does not extend to multiplier five. Neither
control is excluded.
