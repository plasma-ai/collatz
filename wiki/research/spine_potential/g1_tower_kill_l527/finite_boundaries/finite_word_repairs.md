---
name: research/spine_potential/g1_tower_kill_l527/finite_boundaries/finite_word_repairs
desc: "Exact dual certificates, both prefix-imbalance orientations, and complete-reset counterfamilies."
tags: []
sources: []
created: 2026-10-26T16:41:23Z
updated: 2026-10-26T16:41:23Z
---

# research/spine_potential/g1_tower_kill_l527/finite_boundaries/finite_word_repairs

***

[[theory/g1_tower/L3169_finite_binary_pattern_drift/_index|The additive finite-pattern theorem]] motivates the following nonlinear and reset-batched repairs. All families are actual finite integer trajectories.

The discovery LP used nonnegative pattern weights and free low/high endpoint
weights. Exact rational duals, separately replayed on the actual integers,
force p>=1 at (r,s)=(1,2),(2,3),(3,4),(4,4). At (4,8) the finite dual gives
p>=13543/13861. For example n=75 ->113 alone is the width-one certificate.
Other floating optima are exploratory only; only exact reconstructed duals
are retained as certificates. The argument above, not the finite LP, gives
the all-width conclusion.

## Nonlinear prefix imbalance and complete-reset repairs

For theta>0 define the nonnegative, nonlocal finite-word statistic


```text
W_theta(n)=max_(0<=k<=bit_length(n))
    [number of ones in the lowest k bits
         -theta*(number of zeros in those k bits)].  (B5)
```

Taking a maximum retains the order of the high
digits, rather than just their pattern counts. It too has unbounded
positive drift at actual deep integers. Fix d>=max(s,4), let L be even,


```text
m=(2^L-1)/3,          n=2^d m-1.
```

Then v2(n+1)=d and


```text
Tn=2^(d-1)(2^L-1)-1.
```

Before the step the high word is alternating, up to bounded end changes.
After it there are d-1 low ones, one zero, and L-1 further ones. Hence


```text
W_theta(Tn)-W_theta(n)
   >= [1-max(0,(1-theta)/2)]L-O_(theta,d)(1),          (B6)
```

which tends to infinity. Bounded endpoint corrections and a multiple of
log n cannot repair that jump, since log(Tn/n) stays bounded.

Reversing the sign does not repair it either. Choose a period p>2theta+2,
let q=2^p-1, B=q-2, and take L through multiples of p. Put
m=B(2^L-1)/q and n=2^d m-1. The periodic bulk of m has one zero per period,
whereas 3B mod q=q-6 has two zeros per period. Low subtractions and the
integer part change only bounded ends. Both prefix walks have positive
bulk drift, and therefore


```text
W_theta(Tn)-W_theta(n)=-(1+theta)L/p+O_(theta,d,p)(1). (B7)
```

Thus the negative of W_theta, including a compensating logarithmic height
term, also has arbitrarily large positive deep-step jumps. The first test
uses p=8 and theta=1/2,1,2, with L=40,80,160,320.

Batching a complete odd run and its even gap does not fix the positive
orientation. For any fixed d>=s set P=2*3^(d-1), take L through multiples of
P, and put


```text
m=(2^L-1)/3^d,          n=2^d m-1.
```

These are positive odd banks. The actual orbit has exactly d odd steps,
then one even step, and arrives at 2^(L-1)-1. The P-period of 1/3^d has
equally many zeros and ones, because 2^(P/2)=-1 modulo 3^d. Reading it in
reverse has the same property. Thus


```text
W_1(n)<=d+P,       W_1(T^(d+1)n)=L-1.                (B8)
```

The step count of the batch is fixed while the potential increase is
unbounded. At d=6 and L=3888 the exact values are 19 and 3887. These are
finite actual trajectories, not an infinite H1 counterexample.
