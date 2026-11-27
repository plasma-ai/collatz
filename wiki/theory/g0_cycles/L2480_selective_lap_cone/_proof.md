---
name: theory/g0_cycles/L2480_selective_lap_cone/_proof
desc: >-
  Literal affine coordinates, a unique dyadic slope, and the selective
  full-lap interval prove the conditional cone certificate.
tags: []
sources: []
created: 2026-10-27T09:00:21Z
updated: 2026-10-27T09:00:21Z
---

# theory/g0_cycles/L2480_selective_lap_cone/_proof

## Prefix coordinates and nonvanishing

For a prefix of r actual occurrences, put S_0=0,
S_j=sum_(h<j)e_h and S=S_(r-1). Starting with B_0=0, use

```text
B_(j+1) = 3 B_j + 2^S_j,
u_j = 3^j 2^(S-S_j),       v_j = B_j 2^(S-S_j),
2^S y_j = u_j y_0 + v_j.
```

Induction on the literal rows proves the last identity. The same recurrence
applies across repeated laps; the occurrences still share one initial
positive value. Associate to a subset I the point
P(I)=(sum_I u_j,sum_I v_j). Distinct subsets have distinct first
coordinates: in a nonzero ternary difference c, the last nonzero index
has the unique smallest dyadic valuation among the terms c_j u_j,
since every e_j>=1. Its sum cannot vanish.

If P(J)-P(I)=(U,V) has U>0,V>=0, then
x=sum_J y_j-sum_I y_j=(U y_0+V)/2^S>0. This strictness uses
positivity of the same anchor in every summand. Arbitrary integer
coefficient vectors need not have nonzero slope; the distinctness assertion
is for subsets and their ternary differences.

## The closed operator

Composing all K literal rows gives Q y_0=P y_0+N, where
N=B_K is a positive integer. Therefore D=Q-P>0 and N=D y_0.
Put rho=P/Q. An occurrence with unscaled coordinates (a,b), meaning
y_j=a y_0+b, has at its next actual lap the coordinates

```text
(a,b) -> (rho a, b+(1-rho)y_0 a).
```

One may obtain this either by composing the full-lap affine map before
the prefix or by using y_(j+K)=y_j. The latter equality is equality of
the same closed source value, not an independently chosen matching.

In denominator 2^(S+E), an unmoved occurrence (u,v) contributes
(Q u,Q v), and a moved one contributes (P u,Q v+N u).
Adding the signed contributions proves

```text
U_mix = Q U_0 - D U_L,
V_mix = Q V_0 + N U_L.
```

The no-collision condition preserves occurrence coefficients in
{-1,0,1}; the affine identities themselves also hold with integer
coefficients and collisions. Because D,N>0, the two cone inequalities
are exactly

```text
-Q V_0/N <= U_L < Q U_0/D.
```

The right endpoint minus the left is Q(U_0 y_0+V_0)/(D y_0),
which equals 2^S x/((1-rho)y_0). At x=0 the endpoints coincide and the strict
right endpoint leaves no permitted point. Positive width does not imply
that a permitted signed subset slope lies in the interval.

## The arithmetic consumer

The common reduced denominator q of a unit rational cycle divides D,
which is coprime to six. A difference x in M Z_(6) has
v_2(x)>=a and v_3(x)>=b. Thus 0<x<M implies
core(x)<=x/M<1. For integer shared values, x is a positive integer
multiple of M, impossible in (0,M). More generally every nonzero
integer has core at least one. This is where ordinary integrality enters.

A chain of H subset points spanning numerical width W has H-1 positive
successive gaps. If H-1>W, one such gap is below one and the consumer
applies with M=1. Alternatively, if W<M<H for a smooth integer M,
two chain members have the same residue modulo M (q is invertible),
and their gap lies in (0,M). These are conditional consequences, not
lower bounds on chain height. At integer values every chain satisfies
H<=W+1. At rational values it satisfies H<=q W+1; repeated laps
cannot give exponential chain growth at a fixed rational source.

## Controls and verification

For a multiplier m and offset c, replace 3^j by m^j and the forcing
coordinate by c v_j. Negative c reverses its ordering; positive c
rescales numerical gaps even when it leaves the cone order unchanged.
The conditional consumer is valid on these controls too and does not
supply a multiplier-three or unit-specific existence argument.

The proof is author-recorded. The
[[research/g0_cycles/shared_integer_values/cyclic_transport/evidence/_index|exact replay]]
checks every displayed certificate, literal integer controls, and the finite
dominance algorithms; it is not an independent proof audit.
