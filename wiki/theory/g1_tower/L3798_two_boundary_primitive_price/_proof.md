---
name: theory/g1_tower/L3798_two_boundary_primitive_price/_proof
desc: Exact two-boundary primitive prices retain terminal ternary content and both denominator heights.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:10:47Z
---

# theory/g1_tower/L3798_two_boundary_primitive_price/_proof

***

## Conventions

Write the complete normalized path as

```text
2^K_i m_(i+1) = 3^D_i m_i + C_i,
N_j = sum_(i<j) K_i,  S_j = sum_(i<j) D_i,
U_j = 2^N_j m_j / 3^S_j = M + sum_(i<j) t_i,
t_i = 2^N_i C_i / 3^S_(i+1).
```

All banks and tolls are positive integers prime to six. The source M is
one fixed ordinary integer on an infinite path. The pointwise floor is
`log2 C_i <= .951 K_i`, and the real envelope has one fixed constant c.
All identities below are finite. Any use of an infinite path keeps this one-source quantifier.

For reduced rational q0,qj with A=M+q0>0 and B=m_j+qj>0, put

```text
b=den(q0), d=den(qj), L=lcm(b,d),
alpha=b*A, beta=d*B, U=L*A, V=L*B,
R=2^N V-3^S U != 0, g=gcd(3^S U,R),
P=3^S U/g, Q=R/g,
H(u/v)=max(|u|,v),
W=(M+1)H(q0)H(qj)out(Q), J=log2 W,
delta'=|B-3^S A/2^N|.
```

Here N=N_j, S=S_j, a=log2(3), and E_j=log2(U_j/M).
Every gcd is the full integer gcd; `out` removes only 2 and 3.
The desired, but unproved, cofinal supplier is

```text
W <= 2^((1-delta)N_j) for some fixed delta>0.          (C)
```

Every mention of a cheap cofinal center below refers to (C); it is not
an existence conclusion of these formulas.

## The one-sided bound survives, with a sharper constant

The one-sided estimate can be sharpened by one bit: for q0=u/b,

```text
alpha=M b+u <= (M+1)H(q0).                             (H)
```

With qj=0, the same valuation cases therefore give

```text
J >= min{N, aS, N+log2(delta')+log2(b/3^v3(b))}.       (S)
```

The positive-toll side implications retain their scope:

```text
A >= U_(j+1)  => delta' >= C_j/3^D_j;
A <= U_(j-1)  => delta' >= C_(j-1)/2^K_(j-1).
```

For one fixed source M, assume E_j=o(N_j) and
K_(j-1),D_j=o(N_j). Then aS_j>=N_j-E_j-log2 M, and the
positive tolls are at least one. The displayed side bounds therefore
exclude (C) outside the adjacent-prefix interval. Any remaining cheap
one-sided center must be extremely close to U_j.
The word **one-sided** must not be read as excluding a center merely
because it is below U_j: a center in `(U_(j-1),U_j)` is not covered by
the second side implication. Likewise an approximation below the real
limit need not be outside that interval. The proved exclusions concern
the actual inequalities displayed above.

Standing: proved at author level. This retains the ternary-positive
monotonicity step; it is not a conclusion against all rational centers.

## A concrete counterexample to the verbatim two-sided extension

The conjectured replacement

```text
J >= min{N-1,aS,N-1+log2(delta')}
```

after merely adding H(qj) to the price is false. Take

```text
M=1, m=13, N=9, S=8,
2^9*13 = 3^8 + 95,
q0=0, qj=1/2.
```

The toll obeys `95^1000 <= 2^(951*9)`. Every bank and the toll is
prime to six. Clearing the endpoint denominator gives

```text
U=2, V=27, R=702, g=54, P=243, Q=13,
W=2*1*2*13=52,
delta'=351/512.
```

All three proposed lower bounds for W exceed 52; the smallest is
`2^8*(351/512)=351/2`. The gain survives the complete gcd and all
center charges. It cannot be dismissed as an unprimitive example.

This generalized edge comes from a complete actual integer word.
Starting at 255, take eight odd shortcut steps, five even steps, one
odd step, then two even steps; the terminal state is 77. The raw bank
identity is `2^9*39=3^9+285`. Removing the terminal ternary bank factor
three gives the displayed normalized edge. The normalization is named
explicitly; the raw endpoint is not falsely called prime to three.
Equivalently, qj=3/2 on the raw endpoint gives the same primitive pair
and the larger, still sub-threshold, full price 78. This is a finite
control, not an H1 orbit and not a refutation of L3784 or L3797.

Standing: false with exact counterexample. The offending step is
replacing `v3(L(m+qj))` by `v3(L)`. In this witness the former is three
and the latter is zero.

## A corrected two-ended sandwich, with all common denominators paid

Put `c0=gcd(b,d)`, `b'=b/c0`, `d'=d/c0`. In this section c0 is a
denominator gcd, not the path-envelope constant. Then

```text
U=d'*alpha, V=b'*beta,
gcd(U,V)=gcd(alpha,beta),
out(g)=gcd(out(alpha),out(beta)).                       (G)
```

For example, a prime dividing d' divides neither b' nor beta; therefore
it contributes no common content. The analogous fact holds for b'.
At every other prime the common valuation is the one in alpha,beta.
This proves (G), including prime powers. Charging out(g) against out(U)
alone loses a denominator factor which (G) recovers.

There are three cases.

1. If `v2(U)>=N+v2(V)`, then `U>=2^N`. The denominator height bound
   `U<=(M+1)H(q0)H(qj)` gives `W>=2^N` directly.

2. If `v2(U)<N+v2(V)` and `v3(V)>=S+v3(U)`, then
   `3^(S+v3(d')+v3(alpha)-v3(b')) <= beta <= (m+1)H(qj)`.
   Since `H(q0)>=b>=3^v3(b')`,

   ```text
   W >= 3^S (M+1)/(m+1).                              (T)
   ```

3. In the remaining main case, the valuations are exact:
   `v2(R)=v2(U)` and `v3(R)=v3(V)`. Use (G), (H), and
   `|R|=L 2^N delta'` to obtain

   ```text
   W >= 2^N delta' * b H(qj) * (d'/2^v2(d'))
                   * 3^(v3(alpha)-v3(b')-v3(beta)).     (B)
   ```

For completeness, before (H) is applied the right side is

```text
2^N delta' * L * (M+1)H(q0)H(qj)/alpha
          * 2^(-v2(d'))
          * 3^(v3(alpha)-v3(b')-v3(beta)).
```

Substituting `(M+1)H(q0)>=alpha` and `L=b d'` proves (B).
There is no omitted relative scalar or outside denominator.

Since `3^v3(beta)<=beta<=(m+1)H(qj)` and
`b/3^v3(b')>=1`, a less precise universal consequence is

```text
J >= min{N,
         aS+log2(M+1)-log2(m+1),
         N+log2(delta')-log2(m+1)}.                    (B0)
```

All these statements hold for positive integer M,m, positive A,B and
nonzero R. They need no complete-word premise or prime-to-six
assumption. Those hypotheses are used elsewhere in the consumer.

On a path satisfying E_j=o(N_j), the middle term in (B0) is at least
`N-E_j-1`. Thus (C) eventually forces

```text
delta'/(m_j+1) <= 2^(-delta N_j).                      (R)
```

This is a relative two-boundary approximation, not the absolute
near-integrality condition obtained for qj=0. The endpoint shift can
buy ternary content, so the source-center alternatives must retain the
two-sided case as a distinct open case. Neither (B) nor (R) forces a
cheap center to exist.

Standing: proved at author level. The counterexample search covered
36,302 nonzero positive evaluations with M in {1,5}, m in {1,5,7,13},
N,S in {1,...,5}, and both rational center numerators in [-3,3] and
denominators in {1,2,3}. It covered 4,932 binary-saturated, 2,546
ternary-saturated and 28,824 main cases. The corrected inequalities
passed; 33 evaluations refuted the naive extension. The written
argument, not the finite census, proves the universal result.

## Endpoint lattices: the missing denominator price and a uniqueness repair

Take a prefix source center A=U_e. Then
`b=3^S_e`, `alpha=2^N_e m_e`. Write qj=u/d in lowest terms, assume
3 does not divide d, and let

```text
s=v2(d), w=v3(m_j d+u), delta0=3^S_j U_e/2^N_j-m_j.
```

When `N_e+s<N_j` and `w<S_j-S_e`, (B) becomes

```text
W >= 2^N_j * Theta,
Theta = H(u/d) |u-delta0*d| / (2^s 3^w).              (L)
```

For e=0, M=1, these same valuation conditions give the exact equality
`W=2^(N_j+1)*Theta`. A small-height congruence vector is therefore
not enough: its real error, height, binary denominator part, ternary
precision and full residual must be assessed together.

This resolves the half-price heuristic. Finding u,d of
size about `3^(w/2)` with `3^w | m_j d+u` can indeed buy ternary
content at half that exponent in H(qj), but for a typical such vector
`|u-delta0*d|` has the other half. The statement about typical size is
only motivation; there is no asserted distribution law. Exceptional
short real errors are precisely the live possibility.

There is an exact replacement for that heuristic. Fix m,delta0,w,s.
For two distinct reduced rationals u_i/d_i with
`2^s | d_i`, `3^w | m d_i+u_i`, put
`H_i=max(|u_i|,d_i)` and `E_i=|u_i-delta0*d_i|`. Their determinant is
a nonzero multiple of `2^s 3^w`. Hence

```text
1 <= (H_1/H_2)Theta_2 + (H_2/H_1)Theta_1,
Theta_i=H_i E_i/(2^s 3^w).                            (D)
```

If the two heights lie in the same dyadic shell and each Theta_i<1/4,
the right side is less than one (the coarser estimate
`2(Theta_1+Theta_2)<1` suffices). Thus there is at most one such
reduced rational in that shell. This holds with a real delta0; no
irrationality assumption is made. A zero-error rational can occupy the
one direction, so it must still be excluded in the supplier. For a
prefix center its zero-error denominator is exactly
`2^(N_j-N_e)` after reducing the odd composed tail toll, in agreement
with the existing boundary-height obstruction.

Standing: (L) and (D) are proved. A separate exact first test checked
9,003 lattice vectors of height at most 48 at six ternary precisions,
four binary denominator valuations, three banks and three real target
slopes; 48 parameter cells had a useful shell, always with at most one
reduced rational. This is not a cofinal existence or exclusion theorem.



**Verification scope.** Author-recorded argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|shared finite evidence]] replays the exact controls; no independent tier is inferred.
