---
name: theory/g0_cycles/L2385_guarded_quadratic_cycle_correspondence/_proof
desc: "Guarded odd-total cycles over Z[sqrt(2)] are exactly the constant-half-height ordinary subclass. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2385_guarded_quadratic_cycle_correspondence/_proof

***

For z=a+b*pi with a,b integers and a odd, pi does not divide z. Direct
valuation in Z[pi] gives

```text
n=min(2*v_2(3a+1),1+2*v_2(b)),
n=2t:   (a,b) -> ((3a+1)/2^t,3b/2^t),
n=2t+1: (a,b) -> (3b/2^t,(3a+1)/2^(t+1)).
```

Use infinite valuation for a zero term. In particular n>=2 iff b is even.
From an ordinary source in the stated half-height class, orient each
half coordinate as S=x+pi*y. Its constant forcing mass is 1+pi. Then
Z=S/(1+pi)=(2y-x)+(x-y)*pi has odd rational coefficient and even pi
coefficient. The exact half-coordinate recurrence becomes the displayed
map. More explicitly, if g_j is the original half-window discrepancy,
then n_j=2*e_j+g_(j+1)-g_j. Equal consecutive heights give n_j=2*e_j.
A downward height change requires the paired exponent e_j-1>=1 and
gives n_j=2*e_j-1>=3; an upward change gives n_j=2*e_j+1>=3.
The output Z is a pi-unit, so these valuations are exact. Finally
g_r=-g_0 and the first half-window sum is A/2+g_0, giving sum n_j=A odd.

Conversely a positive r-cycle with total N has multiplier 3^r/pi^N<1,
by its positive forcing. Composing gives z=C/(pi^N-3^r), where C has
nonnegative integer coefficients and is positive. Since N is odd,
rationalizing with pi^N+3^r and the positive denominator 2^N-3^(2r)
shows that both coefficients a,b of every phase are strictly positive.
The guard makes b even. Put x=a+2b and y=a+b; these are positive odd
integers at least three.

At a step n=2t both x,y follow ordinary exponent-t steps. At n=2t+1,

```text
x_next=(3y+1)/2^t,
y_next=(3x+1)/2^(t+1).
```

The output phases are odd, so valuations are exact. The odd step swaps
the tracked strands. Odd total N gives an odd number of swaps over r
steps, joining the two strands into one 2r-step ordinary return. Every
half-window exponent imbalance is the alternating sum of an odd number
of signed unit contributions, with signs changing at each swap; it is
therefore +1 or -1 before division by two. This proves the stated height
condition. The two constructions are inverse.

If the ordinary return repeated h times, odd N would force h odd, and
h would divide r. The quadratic coordinate would then repeat with period
r/h, contradicting primitivity. Conversely a shorter quadratic period
would reconstruct a shorter ordinary return. This proves the primitive
period statement.

The unguarded positive cycle

```text
9+10*pi -> 15+7*pi -> 21+23*pi -> 69+32*pi -> 13+6*pi -> 9+10*pi
n = (3,1,1,8,3)
```

is verified by the exact formulas. Two phases have odd pi coefficient,
and its total 16 is even. On the minus-map the guarded fixed point
3+2*pi with n=3 reconstructs the genuine ordinary cycle (5,7).
Negation gives the negative 3x+1 analogue; replacing three by five gives
the natural multiplier-five formulas. No control is excluded.
