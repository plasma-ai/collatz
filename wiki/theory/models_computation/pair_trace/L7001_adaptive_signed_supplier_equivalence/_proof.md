---
name: theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_proof
desc: "Pathwise telescoping at unequal cuts exposes the remaining selected parity sum and proves its exact strength."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_proof

***

Fix N,t,H and put A_t={m in I_N:tau_m>t}. The cut q_m is defined for
m in A_t. A first descent after t is also a return below x_t(m),
so the cut cannot lie strictly after that first descent. In particular
a descent during revelation is a killed cut, with zero reference mass.
No fresh interval or threshold is introduced at a cut.

For each m in A_t define

```text
Y_u(m)=1_(tau_m>u)*p_(H-u)(x_u(m),m),     t<=u<=H,
delta_u(m)=1_(tau_m>u)*(1_(x_u(m) odd)-1/2)*D_(u,H)(m).
```

The killed branch recurrence gives Y_(u+1)(m)-Y_u(m)=delta_u(m).
If the actual step descends, its branch value is zero. If it descended
earlier, both Y values and delta are zero even if the integer later
returns above m. Thus killing is by first descent, not endpoint height
alone. Monotonicity of p in height gives 0<=D<=1.

Telescope separately before and after the cut of each start:

```text
mu_A - sum_(m in A_t) p_(H-t)(x_t(m),m)
  =sum_(u=t)^(H-1) sum_(m in A_t,u<q_m) delta_u(m),      (1)

S_N(H)-mu_A
  =sum_(u=t)^(H-1) sum_(m in A_t,q_m<=u) delta_u(m).     (2)
```

Here Y_(q_m)=0 at killed cuts and Y_H=1_(tau_m>H).
These formulas account for every original start exactly once. For a
cut-class form set

```text
B_j={m in A_t:j_m=j, tau_m>t+j}.
mu_A=sum_(j=0)^J sum_(m in B_j) p_(L-j)(x_(t+j)(m),m).  (3)
```

The classes B_j are selected subsets, not full time rows. Their sum
need not equal a synchronous reference at any common time.

One can make the boundary terms explicit. Put
G_u=sum_(m in A_t,q_m<=u)Y_u(m) and
B(u+1)=sum_(m in A_t,q_m=u+1)Y_(u+1)(m). Then

```text
G_(u+1)-G_u = sum_(m in A_t,q_m<=u)delta_u(m)+B(u+1).
```

All live entries at each new cut are in B(u+1); killed entries are
zero. Also G_t plus the sum of these entry terms is mu_A, while
G_H=S_N(H). This is another derivation of (2), with the selection
boundary displayed rather than suppressed.

## Exact strength of the supplier

Assume the proposed bound holds. Fix t=h_N.
[[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_index|L7000 proves mu_A tends to zero]]
as H grows, uniformly over the allowed cuts. Equations (2) and the bound
give

```text
0<=S_N(H)<=mu_A+kappa_N*sqrt(mu_A) -> 0.
```

Since S_N(H) is an integer, it is eventually zero. Every m>=3 belongs
to one of the intervals I_N, and 2 descends immediately. Strong
induction on m proves convergence to 1.

Conversely, under convergence, let T_N be the largest first-descent
time of a start in I_N. If S_N(H)>0 then H<T_N, so only finitely many
pairs H>t>=h_N have positive S_N(H). For such a pair every start
surviving H is retained at its cut, and its actual suffix is one fair
reference word of probability 2^(-(H-q_m)). Thus mu_A>0. Take the
finite maximum of

```text
max(0,(S_N(H)-mu_A)/sqrt(mu_A))
```

over these pairs, or zero if there are none. It is a valid kappa_N.
At every other pair, S_N(H)=0 and the defect is nonpositive. This
proves the equivalence without supplying the bound unconditionally.

## Why fair stopping does not cancel (2)

For a fair rational path, the killed process
1_(survival through u)*p_(H-u)(X_u,m) is a martingale by its defining
recurrence. Averaging its value at a bounded first-return cut preserves
the initial p_(H-t)(x_t,m): a fair stopped leaf at depth j has its
prefix probability 2^(-j).

The actual cut chooses one prefix for each original integer, each
with physical weight 1/N. It does not sample the fair stopping tree
with those prefix probabilities. Formula (1) is exactly the difference
between these two expectations. After the cut, the actual parity
increments in (2) still need an arithmetic estimate; the cut mask does
not make them conditionally fair under the original-start measure.

This failure already has a small exact witness. At N=16,t=6,H=22,
the only live starts are 27 and 31. Their cuts are respectively j=4
at height 182 and j=2 at height 91. Direct rational branch counting
gives

```text
mu_initial=6841/16384,
mu_A=5199/8192,
mu_A-mu_initial=3557/16384,
S_16(22)-mu_A=11185/8192>0.
```

Fair stopping preserves the first value, not the second. This refutes
automatic zero-mean cancellation for the selected actual paths; it
does not refute the existence of a sufficiently large kappa_N.

All sums above use counts. With original weights 1/N, write
s_N=S_N/N, a_A=mu_A/N and d_A=(S_N-mu_A)/N. Then the count estimate
is equivalent to d_A<=(kappa_N/sqrt(N))*sqrt(a_A). The constant must
be rescaled; no normalization by the retained population is permitted.
