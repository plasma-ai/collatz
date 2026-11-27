---
name: theory/models_computation/pair_trace/L6004_signed_survival_transport/_proof
desc: "Proof of L6004: An exact signed comparison with rational branch survival identifies a quantitative supplier equivalent to convergence."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L6004_signed_survival_transport/_proof

***

The reference p averages two rational affine branches and vanishes
below the original threshold. It is nondecreasing in its starting height.
Thus its odd-branch advantage D lies in [0,1]. For a fixed terminal H put

```text
F_u=sum_(m in I_N,tau_m>u) p_(H-u)(x_u(m),m).
```

At each alive start, subtract the average of the two branches from the
actual branch. A descending even branch has zero contribution because
p vanishes below m. An odd positive +1 branch cannot descend. Therefore

```text
F_(u+1)-F_u=sum_(m in I_N,tau_m>u)(1_(x_u odd)-1/2)*D_(u,H)(m).
```

Telescoping, using F_t=mu_N(t,H-t) and F_H=S_N(H), proves the identity.

For fixed x>=m>=3 put q=3+1/m<4 and alpha=log(2)/log(q)>1/2.
Every reference branch surviving L steps, with a odd choices, satisfies
m<=x*q^a/2^L: its intermediate heights are at least m, so an odd
relative multiplier is at most q/2. For any theta>1, binomial summation
bounds its fraction by

```text
p_L(x,m) <= theta^(log(x/m)/log(q)) *
           ((1+theta)/2 * theta^(-alpha))^L.
```

The last base is less than one for theta>1 sufficiently near one;
its logarithmic derivative at one is 1/2-alpha<0. Thus p_L(x,m)
tends to zero. Fix t=h_N and sum over finitely many actual starts:
mu_N(h_N,L) tends to zero. The proposed J bound and the identity then
force the nonnegative integer S_N(h_N+L) to be zero eventually.
Every m>=3 belongs to one I_N, and 2 descends directly; strong induction
on the start proves convergence to 1.

Conversely, if every start converges, the maximum first-descent time
on I_N is finite. Only finitely many pairs (t,L) with t>=h_N,L>=1
have S_N(t+L)>0. At each such pair the actual surviving branch is
one reference branch, so mu_N(t,L)>0. Taking the finite maximum of
max(0,(S_N(t+L)-mu_N(t,L))/sqrt(mu_N(t,L))) provides kappa_N.
All remaining pairs have zero left side in the count inequality.

## Original weights and controls

Every sum keeps the original starts and thresholds. Counts may all be
divided by N to retain weight 1/N; the square-root constant is then
divided by sqrt(N), not chosen from a renormalized survivor population.
The reference is not the actual continuation law: for the length-six
prefix of 27, (r,P,B,D)=(27,243,287,64). Its false even branch from
107 is 107/2, above 27, but the genuine even residue lift is 91,
outside I_16. The actual lift of 27 is odd.

For 3x-1 the same telescoping identity holds with its own branch map.
A positive cycle through 5 survives forever while the fixed-height fair
reference decays, so no finite constant supplies extinction there.
For multiplier five the negative-drift reference argument fails because
its q exceeds four. Its positive cycles independently forbid the claimed
universal convergence conclusion. An identity shared with controls is
not a proof of the quantitative estimate.

A single kappa for every N would imply the displayed family of bounds.
No converse from convergence to such a universal constant is proved.
Conditioning on a fixed number j of actual future bits simply changes
mu_N(t,L), for L>j, into mu_N(t+j,L-j); it does not prove cancellation.
