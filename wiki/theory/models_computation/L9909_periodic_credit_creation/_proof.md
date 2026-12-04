---
name: theory/models_computation/L9909_periodic_credit_creation/_proof
title: "Proof: Fixed period credit creates an unpaid native jump"
desc: "A compatible root edge creates arbitrarily much periodic valuation credit, defeating every positive fixed-period correction."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Proof: Fixed period credit creates an unpaid native jump

***

Fix K,c and N>K+200/c. Let rho modulo q^(N+1) be the unique source
cylinder for the word 9 8^N, where q=128. Choose s=rho+j q^(N+1),
0<=j<243, with no incoming digit. This is possible because q^(N+1) is
invertible modulo 243 and only two incoming residue classes are allowed.
The first source residue is 19 modulo 128, so s is positive. Its actual
inverse depth is zero. Its successor t has depth one, the same root s,
and no switch. Both endpoints and their full future prefix belong to this
single canonical positive integer path.

Every period ell<=K agreeing initially at s repeats its first 9 at
position ell, whereas the actual digit there is 8. The template 9 8^(K-1)
agrees for exactly K blocks. Thus F_K(s)=K. The image starts with N copies
of 8, so F_K(t)>=N. The height is nondecreasing, giving R(s)-R(t)<=200.
The common value g(s) cancels, and the raw rank drop satisfies

```text
R(s)+g(s)+cF_K(s)-R(t)-g(s)-cF_K(t)
    <=200+c(K-N)<0.
```

The source value is positive because R(s)=bitlen(s^100)>0 and g>=0.
The target value is larger still. Taking positive parts therefore retains
the strict increase. The exact evidence uses c=1, N=K+201 and
g(s)=100bitlen(s)^2 for K=1,...,6; the proof covers the quantified ranges.

The counterfamily concerns the stated positive fixed-period correction.
It does not exclude a root-dependent period range, a negative correction,
an invariant component guard, or all nonlinear reserves.


## Verification record

Author-recorded argument with exact finite checks under the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|shared evidence contract]]. No independent
examination, formal verification, or all-input clock floor is asserted.
