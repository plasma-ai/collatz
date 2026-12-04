---
name: research/spine_potential/reachable_pair_potential/source_banks/green_accounts
desc: "Exact Green reconstruction and a pointwise strict account isolate the unpaid integer-sampled cost from rate-free excursion decay."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/reachable_pair_potential/source_banks/green_accounts

***

The target is L529 for the fixed initial squared measure. Write
S(y)=(3y+1)/2^a on positive odd integers, c_n=3^n/2^A_n,
L_n=S^n(y)/c_n, and

```text
(PV)(x)=sum_(z:Sz=x)c_1(z)^2 V(z),
cost(V)=sum_(x positive odd)V(x)/x^2,
T_2(y)=sum_(n>=0)L_n(y)^(-2).
```

Every inverse term retains its actual positive source and full valuation
guard. No Haar average replaces the original integer weights.

## Reconstruction and the remaining construction problem

[[theory/models_computation/pair_trace/L9198_integrable_green_reconstruction/_index|L9198 proves exact reconstruction]]:
if V>=PV>=0 and cost(V)<infinity, then, for f=V-PV,

```text
V=sum_(n>=0)P^n f,
cost(V)=sum_y f(y)T_2(y).
```

The proof eliminates the residual integrable harmonic term by the
strict cost identity cost(Ph)=sum_y h(y)/(y+1/3)^2. It uses no
finite-completion theorem. Conversely any f>=0 with finite displayed
cost gives the unique nonnegative integrable account with that defect.

For the [[research/spine_potential/reachable_pair_potential/source_banks/history_accounts|source-history allocation]],
the resulting defect f_b is the original reward r minus incoming
weighted decrements. When it is nonnegative and the cost is finite,

```text
sum_y r(y)sum_n b_n(y)L_n(y)^(-2)=sum_y f_b(y)T_2(y).
```

This is minimality at fixed defect, not an impossibility theorem for
choosing allocations. For a scope counterexample, take the auxiliary
diagonal operator P_0 V(y)=t_y V(y), t_y=1-(y+1)^(-2). Reward r=1
has Green account (y+1)^2 with infinite inverse-square cost. The
allocation b_0=1, b_n=0 for n>=1 instead gives V=1 and positive
defect (y+1)^(-2), with finite cost. This operator is not a Collatz
counterexample; it distinguishes a fixed reward from a fixed defect.

At [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's retained finite-completion scope]],
even weak surplus suffices if V is positive everywhere: along a
hypothetical divergent source,

```text
V(S^n y)/(S^n y)^2 >= V(y)/L_n(y)^2.
```

The endpoints are distinct and the right side tends to a positive
number, contradicting integrable cost. This does not repair the tested
power accounts, whose defects are negative. **[GAP HISTORY PAYMENT]**
is to construct finite original cost and adequate positivity together.
Strict defect remains a sufficient construction condition in
[[theory/models_computation/pair_trace/L9195_integrable_adjoint_certificate/_index|L9195's rate-free criterion]].

Stopped occupation and full lifetime must also be distinguished. At
y=1, occupation stopped at the first hit of 1 is zero, whereas
T_2(1)=16/7. Their finiteness comparison treats the geometric cycle
tail separately; literal pointwise domination by the stopped sum fails.

## An explicit pointwise account and its unpaid total cost

For 1<p<2 put beta=2-p and

```text
(Q_p W)(x)=sum_(a>=1,2^a x=1 mod3)(3/2^a)^p W((2^a x-1)/3),
W_p=sum_(n>=0)Q_p^n 1,
V_beta(x)=x^beta W_p(x).
```

[[theory/models_computation/pair_trace/L9199_matched_power_green_account/_index|L9199 proves W_p is finite at every positive odd endpoint]]
by unique first hits and geometric repeats at any positive cycle.
Writing z=(2^a x-1)/3 and c=3/2^a, its exact defect is

```text
V_beta-PV_beta
 =x^beta+sum_a c^p[x^beta-(x-2^(-a))^beta]W_p(z)>0,
cost(V_beta)=sum_(n>=0)H_(p,n),
H_(p,n)=sum_(y positive odd)L_n(y)^(-p).
```

**[GAP UNIFORM]** is finiteness of this total time sum. No such
bound is proved or refuted for the actual map. Summability implies
rate-free decay; a converse for Collatz is not supplied. Even
per-source summability does not generally imply aggregate summability:
the auxiliary array y^(-p)t_y^n has finite time sum at every y and
aggregate tending to zero, but infinite total time sum for 1<p<2.

Haar integration on Z_3 gives integral Q_p^n 1=Z_p^n, where
Z_p=3^(p-1)/(2^p-1). These are the same inverse densities that enter
the matched-power trace, but their Haar integral is a different
functional from the positive-integer sampling above. Haar mean
contraction alone does not pay this cost.

## Separate rate-free continuation

The actual [[theory/models_computation/pair_trace/L9186_matched_power_trace_limits/_index|L9186 signed-excursion condition]]
remains an independent, unrefuted supplier. With q=3^k, actual law
nu_(p,k), positive representative a_r and
K_(p,q)(a)=sum_(j>=0)(a+2qj)^(-p), put G_k=H_(p,k)/Z_p^k.
Its exact increment is

```text
G_(k+1)-G_k
 =(q/Z_p)sum_r nu_(p,k)(r)
     [K_(p,q)(a_r+1/3)-Z_p K_(p,q)(a_r)].
```

**[GAP WEIGHTED EXCURSION]** is a history-dependent inequality on
this actual reachable expectation that controls its accumulated sum
enough for Z_p^k G_k->0. A scalar auxiliary-law failure is not a
counterexample for this law. The retained finite first tests do not
prove the missing infinite-time estimate. Neither time summability nor
bounded G is imposed. The latter, at the specified matched power,
would also settle the separate cycle obligation by
[[theory/models_computation/pair_trace/L9191_exponential_trace_cycle_bound/_index|L9191]].

## Controls and evidence

For 3x-1, c*z=x+2^(-a) reverses the carry comparison, and the
cycle 5->7->5 has L_(2r)(5)=5(8/9)^r tending to zero. For
5x+1, the cycle 1->3->1 has clock 25/32 and the synchronous
squared diagonal is 3/2. Its infinite Haar Green mean is not a
statement about positive-integer cost or divergence. The growing ray
U(y)=2y+1 has L_n=y+1-2^(-n), so strict loss alone remains
noncoercive. The original 19/56 overlap and persistent n,3n+1 pair
are retained by the [[research/spine_potential/reachable_pair_potential/source_banks/evidence/_index|exact shared checks]].
All results here have author standing; L529 remains open.
