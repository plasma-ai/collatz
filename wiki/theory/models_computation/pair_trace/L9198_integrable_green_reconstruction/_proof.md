---
name: theory/models_computation/pair_trace/L9198_integrable_green_reconstruction/_proof
desc: "Positive carry eliminates every integrable inverse-harmonic remainder and gives exact Green reconstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9198_integrable_green_reconstruction/_proof

***

Use the statement's positive odd map and clocks. Write
cost(V)=sum_x V(x)/x^2. Finite cost implies pointwise finiteness, since
every integer has positive original weight. If PV<=V, all inverse sums
at every point are finite. With f=V-PV>=0, iteration gives

```text
V=sum_(j=0 to N-1)P^j f+P^N V.                         (1)
```

Every inverse word is an actual guarded positive integer path. Its unique
forward endpoint gives, by Tonelli,

```text
cost(P^n f)=sum_y f(y)c_n(y)^2/S^n(y)^2
           =sum_y f(y)L_n(y)^(-2).                    (2)
```

In particular Green domination follows from (1). To prove equality,
P^N V is nonincreasing in N. Let h be its pointwise limit. For every
fixed endpoint x, the terms defining P(P^N V)(x) are dominated by those
of PV(x), a finite sum. Dominated convergence on this countable inverse
fiber gives Ph=h. Also h<=V, so cost(h) is finite.

There is no nonzero integrable P-harmonic remainder. Indeed exact
one-step transport gives

```text
cost(Ph)=sum_z h(z)c_1(z)^2/S(z)^2
        =sum_z h(z)/(z+1/3)^2.
```

Subtracting this finite quantity from cost(h), the equality Ph=h yields

```text
sum_z h(z)[z^(-2)-(z+1/3)^(-2)]=0.
```

Each coefficient is strictly positive. Hence h=0. Letting N tend to
infinity in (1) proves V=sum_n P^n f; Tonelli in (2) proves the cost
identity. A summand with f(y)=0 is interpreted as sum_n 0, even when
T_2(y) is infinite.

Conversely, if f>=0 and sum_y sum_n f(y)L_n(y)^(-2)<infinity, the
Green account V=sum_n P^n f has exactly that cost by (2). It is finite
at each integer. Positivity permits P to pass through the series, and
PV=V-f. Any other nonnegative integrable account with the same defect
satisfies the already proved reconstruction, so it equals V. The proof
does not require a no-divergence premise or a cycle classification.

## History allocations and the defect being priced

For a birth reward r(y)>0 and a nonincreasing realized-prefix allocation
b_n(y)>=0 with b_0(y)=1, define

```text
V_b(x)=sum_(y,n:S^n y=x)c_n(y)^2 r(y)b_n(y).
```

If this account has finite cost, its incoming decrements are dominated
by PV_b, whose cost is at most cost(V_b). Thus the exact defect is
well-defined and equals

```text
f_b(x)=r(x)-sum_(y,n>=1:S^n y=x)
                 c_n(y)^2 r(y)[b_(n-1)(y)-b_n(y)].
```

If f_b>=0, the theorem gives

```text
sum_y r(y)sum_n b_n(y)L_n(y)^(-2)=sum_y f_b(y)T_2(y).   (3)
```

The reward on the right is f_b, not r. Green minimality for a specified
defect does not rule out useful choices of the allocation that produces
that defect.

For an explicit logical control, consider the separate diagonal positive
operator P_0 V(y)=t_y V(y), t_y=1-(y+1)^(-2). This is not a Collatz
model. Original reward r=1 gives the undiscounted account (y+1)^2,
whose inverse-square cost is infinite. Choosing b_0=1 and b_n=0 for
n>=1 gives V_b=1, finite cost and defect (y+1)^(-2)>0. Its Green
account for that new defect is exactly 1. The example distinguishes
fixed-defect minimality from a prohibition on changing the defect.

## Scope

Strict positivity of the carry enters the identity for cost(Ph). For
3x-1 it becomes sum_z h(z)/(z-1/3)^2, and the displayed strict-loss
argument does not apply. The theorem is an exact description of a
successful integrable account; it does not construct one with a
prescribed positive defect. All standing is author-recorded.
