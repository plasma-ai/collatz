---
name: theory/g2_divergence/L4387_finite_shadow_scope/_proof
title: "Proof: Finite shadow cylinders and horizon-dependent events"
desc: "Finite floor cylinders preserve specified rows but do not supply original orbit admissibility; event labels depend on the horizon."
tags: []
sources: []
created: 2026-10-27T11:13:00Z
updated: 2026-10-27T11:13:00Z
---

# Proof: Finite shadow cylinders and horizon-dependent events

***

## Conventions

Use the positive shortcut map x odd ->(3x+1)/2, x even ->x/2, and z=x+1.
The prefix identity is 2^t z_t=3^O(t)z_0+E_t. Put P_t=3^O(t),
c_t=E_t/P_t, ell_t=floor(log_3((P_t+E_t)/2^t)), k_t=O(t)-ell_t.
At a common refinement h>=0 use J_t=ell_t-h in [0,O(t)],
M_t=3^J_t, r_t=z_t mod M_t, u_t=(z_t-r_t)/M_t.
Original pd means a suffix maximum of 3v_2(z_t)-2t over the whole future.
For finite horizon N put xi_N=z_0+c_N and f_t=(P_t/2^t)(c_N-c_t).
For selected starts align v_i(s)=3^(Omega_s-k_(t_i+s)+k_(t_i))u_(t_i+s),
where Omega_s is the maximum modified count on the stated start set.
The innovation row is delta_s=2v(s+1)-3^(Omega_(s+1)-Omega_s)v(s).
For a selected vector N_s=gamma.v(s), T=max starts,
A=sum gamma_i 3^(h+k_(t_i))2^(T-t_i), B=2^T N_0-z_0 A.
Full primitive division always uses gcd(A,B); zero evaluation is never
assigned a finite precision or consumed.

## Argument

For a finite horizon N>=j set

```text
xi_N=z_0+c_N,
f_j=(P_j/2^j)(c_N-c_j)>=0.
```

Substitution into the full prefix identity proves exactly

```text
z_j+f_j=xi_N P_j/2^j,
uhat_j=floor(3^(h+k_j) xi_N/2^j),
uhat_j-u_j=floor((r_j+f_j)/M_j).
```

Thus an upward event is exactly r_j+f_j>=M_j. This uses no
infinite-tail hypothesis.

Let W contain every position used by a specified finite construction.
If interior source circuits are used, W must include those interior
positions, not just the selected pd starts and their shifts. On an
event-free W all quotients are floors of the same xi_N. The specified
finite rows, source circuits, already supplied support mask, integer
kernels and images are determined by these quotients and the clock.
For fixed z_0, the entire constant and content are also determined:

```text
B=2^T N_0-A z_0,
gcd(A,B)=gcd(A,2^T N_0).
```

The finite floor cylinder

```text
I_W=intersection_j [uhat_j 2^j/3^(h+k_j),
                     (uhat_j+1)2^j/3^(h+k_j))
```

has positive length: its largest left endpoint is at most xi_N and
its smallest right endpoint is strictly larger. Every xi' in that
interval gives the same finite floors for the fixed clock. This is the finite-data conclusion. Primitive height also requires
the fixed seed; it is not a function of a freely varying seed omitted
from the inputs.

The cylinder assertion does **not** prove that its other parameters
are consistent shadows of the same seed and horizon, or that the original
whole-future pd labels follow from those finite floors. The exact decoder
reconstructs one trajectory from z_0. If its entire finite prefix is
included in the data, the same finite code necessarily passes the same
finite decoder tests; this is not a claimed failure of identical finite
codes. However xi_N is then fixed by that prefix, so arbitrary xi' in
I_W is not a second admissible horizon parameter. For example x_0=5,
N=2 and W={0} give xi_N=20/3 and I_W=[6,7). The parameter 13/2
has the same floor but cannot equal the actual xi_N of that seed and
horizon. An infinite admissible extension with divergence and H2 also
has not been supplied by a finite cylinder. Fixing a support mask
preserves equations using its labels; it does not verify their full
future for a comparison history.

Separately, [[theory/g2_divergence/L4362_adaptive_inverse_admissibility/_index|L4362 supplies a floor code that fails finite admissibility]]: the code u=(2,3,4,...), e=(1,1,0,...) from
z_0=2 fails at step two, where ell_2=-1. This illustrates the extra
decoder requirement; it is not a countermodel satisfying all the actual
orbit hypotheses.

Consequently the claim that event-free data have 'no integrality
beyond floors' cannot be used to discard original admissibility.
A finite row matrix can lose information while its allowable occurrence
on a fixed actual orbit still depends on that information.

### The no-supplier calculation is the universal consumer

The universal integer consumer starts with integral N_0 of exact valuation m,
sets B=2^T N_0-A z_0, removes g=gcd(A,B), and obtains

```text
2^(T+m-v_2(g)) <= |(A/g)z_0+B/g|
                 <= z_0(|A/g|+|B/g|).
```

This is correct. The odd part of g divides N_0 because it divides
2^T N_0. But the proof uses neither floors, a clock, event-freeness
nor a Collatz recurrence. It holds for every such integer pair,
including event-containing data. It is the original consumer, not a
new obstruction specific to the shadow family.

The sufficient l1 estimate likewise meets an elementary bound on
**all** actual windows, regardless of events:

```text
2^m <= |N_0| <= ||gamma||_1 max_i u_(t_i)
                < 3^(h+1) z_0 ||gamma||_1.
```

Hence ||gamma||_1 3^h/2^m >1/(3z_0). Events do not remove this
bound. A proof from H2 forcing its failure would be a contradiction
proof of the target. A universal consequence of integer evaluation
does not prohibit that logical strategy on one class of windows while
leaving it available on another.

Thus the numerical ceiling does not imply a restriction to eventful banks. The integer consumer does not prove that a useful contradiction route must contain events.
There is no purported integer counterexample to the consumer here.
A property implying an impossible supplier cannot hold on integer
data; this does not show that H2 cannot imply it through the decoder.

Event extraction is an optional route, not a necessary first link justified by this consumer. The exact finite shadow identity remains usable.

## Horizon dependence

This is an exact counterexample to treating the finite-horizon event
label as an invariant of the original certificate datum.

Take x_0=5, z_0=6, W={0}, h=0. The actual quotient is always 6.
At N=2, f_0=2/3 and the shadow quotient is 6: no event.
At N=3, f_0=2 and the shadow quotient is 8: an event.
The original quotient, clock and complete original pair have not changed.

The same issue occurs on the retained useful-class fixture:
x_0=1980976057694848447, starts 374--383, shifts 0--5, h=6.
It is event-free at its minimal horizon N=388. The first enlarged
horizon with an event is N=557, at j=388. All original rows, support,
source coefficients, kernels, images and full gcds are unchanged.

For any fixed bank put

```text
b_W=min_j (u_j+1)2^j/3^(h+k_j).
```

For N>=max W the bank is event-free exactly when xi_N<b_W,
by multiplying r_j+f_j<M_j by 2^j/P_j. Since c_N increases,
the label can change only from clean to unclean as N grows. A proposed
extraction must therefore specify its horizon rule. If c_N tends to
infinity, every fixed bank eventually becomes unclean; this by itself
supplies no certificate information. If a limiting finite shadow is
intended, its existence and its boundary case must be stated separately.

This corrects the negative-cycle discussion too. Starting at x=-5,
z=-4, the three-step finite tail is 4/9. For M>4 its shadow
quotient remains -1, equal to the actual quotient. The infinite tail
is 4, whose shadow is zero and hence is an event. A boundary equality
need never occur at a finite horizon. At the negative fixed point
x=-1, z=f=0, so there is no event even at the infinite horizon.
