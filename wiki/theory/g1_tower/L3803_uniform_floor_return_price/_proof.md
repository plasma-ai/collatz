---
name: theory/g1_tower/L3803_uniform_floor_return_price/_proof
desc: An effective return-price bound is uniform in the number of positive floor edges and retains its total-clock dependence.
tags: []
sources: []
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T12:50:00Z
---

# theory/g1_tower/L3803_uniform_floor_return_price/_proof

***

## Exact telescoping and the two-logarithm bound

Define N_j=sum_(i<j)K_i, S_j=sum_(i<j)D_i and
U_j=2^N_j m_j/3^S_j. The positive edge equation gives

```text
U_(i+1)-U_i = 2^N_i C_i/3^S_(i+1) > 0,
delta_i = C_i/(2^K_i m_(i+1)) = (U_(i+1)-U_i)/U_(i+1).
```

For any subarc j<k, telescoping therefore gives

```text
1-U_j/U_k = sum_(j<=i<k) (U_(i+1)/U_k) delta_i
           <= sum_(j<=i<k) 2^(-theta K_i)/m_(i+1).       (1)
```

At a return U_0=b and U_r=2^N b/3^S, so the left side is
Lambda=1-3^S/2^N in (0,1). In particular x=N-aS>0.
The exact premise consumed from L328 is
`abs(a-p/q)>1/(360 q^14.3)` for integers p and q>=1. It gives
x>1/(360 S^13.3). For 0<x<=1,

```text
1-2^(-x) = integral_0^x ln(2) 2^(-t) dt >= x ln(2)/2.
```

For x>1, Lambda>1/2, which also exceeds the claimed lower bound.
Thus Lambda>ln(2)/(720 S^13.3). Comparing this with (1) and bounding
the sum by r times its largest summand yields the asserted edge.
Since r<=N/h and S<N/a, that comparison also gives

```text
theta kappa < 14.3 log2 N-log2 h+c_star,
c_star=log2(720/ln(2))-13.3 log2(a).
```

Keep this exact constant or the safe upper value 1.19. Rational logarithm
enclosures in the evidence certify 1.18<c_star<1.19; 1.18 is not a valid
upward rounding. No decimal approximation is used as a theorem premise.

## Simple cycles and the remaining obligation

For distinct terminal positive integer banks, their reciprocal sum is at
most H_r. Apply (1) to obtain Lambda<=2^(-theta kappa)H_r and then the
second bound. Any cycle through b can be reduced to a nonempty simple cycle
through b by retaining a first return to b and erasing interior repeated-bank
subcycles. Each retained edge is unchanged and its minimum clock cannot
decrease. Therefore boundedness of minimum clocks on all cycles through b
is equivalent to boundedness on the simple cycles through b.

The resulting estimate still depends on S. It does not bound kappa uniformly
over all lengths and does not prove PC_h(b). The held fixed-length result
L3802 additionally implies that any failure of PC_h(b) has unbounded lengths;
that contextual observation is not needed for the inequalities proved here.

## Integrality and controls

Positivity makes U increasing; integrality gives terminal banks at least one
and the harmonic bound for distinct banks. Rational banks with small positive
values need a denominator charge, so the harmonic estimate cannot be copied
to them. This return estimate is a necessary condition, not a ternary-specific
cycle exclusion. It does not exclude bounded-clock controls for the signed
or multiplier-five maps. The upstream closing coefficient
`.99-.6 log2(3)>0`, which reverses for multiplier five, remains separate.

The retained cycles have (r,N,S,min D,min K) equal to
(7,1539,971,99,183), (94,24727,15601,5,235), and
(91,24727,15601,4,241). All are simple and satisfy the strict floor.
In particular the seven-edge control is admitted for every h<=99.
Their finite existence is not an unbounded family through a fixed bank.


**Verification scope.** Author-recorded proof. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|shared exact finite evidence]] checks the stated controls; it does not confer an independent tier.
