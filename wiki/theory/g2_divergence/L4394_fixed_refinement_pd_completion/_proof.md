---
name: theory/g2_divergence/L4394_fixed_refinement_pd_completion/_proof
title: "Proof: Fixed-refinement completion on original pd returns"
desc: "A limiting pd phase interval supplies local integral three-unit jumps at every finite order; their transport combination has exact nonzero evaluation and fully charged critical cost."
tags: []
sources: []
created: 2026-10-27T14:10:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof: Fixed-refinement completion on original pd returns

***

## A limiting phase interval on actual pd starts

All times belong to one fixed positive integer orbit. Use the notation of
the statement, and put

```text
c_t=E_t/3^O(t), Q_t=log_3(1+c_t), rho=log_3 2,
theta_t=frac(log_3 w_t), R_t=z_t/w_t=1+(z_0-1)/(1+c_t).
```

By [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358's exact normalization]],
whose divergent case L4358's refutation as stated leaves standing,
divergence gives w_t tending to infinity, R_t decreasing to some
R in [1,z_0], and

```text
theta_(t+1)=theta_t-rho+b_t mod 1,
b_t=Q_(t+1)-Q_t>=0, b_t -> 0.
```

In particular R=1 is allowed. No finite sum of deposits is assumed.
For each fixed horizon, late orbit segments approach the irrational
rotation by -rho uniformly over their starting phase. Finitely many
iterates of an irrational rotation form an arbitrarily fine circle net,
uniformly over its initial phase. Choosing the approximation error smaller
than an arc margin shows that every ordinary-time phase arc is visited
cofinally. Equidistribution is unnecessary.

Let E be the intersection of the closed tail closures of theta_t along
the original pd starts. This set is closed. The deposit-free dichotomy in
[[theory/g2_divergence/L4385_bounded_gap_pd_preconditioning/_index|L4385's pd extraction]]
implies that E has interior:

- If pd depths are unbounded, H2 gives arbitrarily late consecutive pd
  blocks of arbitrary length. The finite-net argument inside these
  blocks gives E equal to the circle.
- If pd depths are bounded by D, consecutive pd gaps are at most
  G=floor((5+3D)/2). Approach any ordinary phase theta by late ordinary
  times. On a subsequence, the next pd start has a fixed offset
  j in {0,...,G}. Its limiting phase is theta-j rho, so the finitely
  many closed sets E+j rho cover the circle. If they all had empty
  interior, successively taking a smaller open interval disjoint from
  each would contradict that cover. Therefore E has interior.

Choose once an open interval (a,b) with closure in (1,3), whose
logarithmic phases lie in the interior of E. Every nonempty open
subinterval has arbitrarily late actual pd occurrences. Neither its
width nor an occurrence rate is asserted.

## Integral interpolation at a fixed refinement

Choose one integer h>=0 with H=3^h R and H(b-a)>108. For y in H(a,b)
and s>=0 define

```text
K_s=ceil(s rho), b_s(y)=ceil(s rho-log_3(y/H)),
U_s(y)=floor(3^b_s(y)y/2^s),
V_s(y)=3^(K_s-b_s(y))U_s(y).
```

Away from the clock boundary, b_s equals K_s or K_s-1. If
H_s=3^K_s/2^s, then V_s(y) is floor(H_s y) below H_s y=3H,
and 3 floor(H_s y/3) above it. Each K increment is zero or one.

We prove that for every finite M and 0<=s<=M, at most four phase
columns, with integer coefficients of sum zero and l1 norm at most
12, give the vector 3e_s on rows 0,...,M.

Partition H(a,b) by the clock boundaries of rows s and s-1, omitting
the latter when s=0. There are at most two points, so some open
component J has length greater than 36. The relevant clock counts are
constant on J. Select a row-s integer boundary

```text
y=j 2^s/3^b_s,       j odd and 3 not dividing j.
```

The spacing scale 2^s/3^b_s is less than three. Integers coprime to
six have successive gaps at most four, so J contains at least three
such candidates. For r<=s-2, the inequality 2rho>1 implies
b_r(y)<=b_s(y)-1. The row-r floor argument then has negative
3-adic valuation, and is not an integer. For r>s its 2-adic valuation
is negative. Only row s-1 can have an additional integer jump, and
only when b_(s-1)=b_s.

Clock jumps of every row must also be excluded. If H is irrational,
all clock locations H 2^r/3^(K_r-1) are irrational, while the chosen
integer boundary is rational. If H is rational, a collision forces
r=s-v_2(H). Thus at most one clock point, even among all rows, can
coincide with a candidate. Avoid that point. This argument does not
clear any power of three from the denominator of R.

The resulting jump vector is either c_s e_s or
c_(s-1)e_(s-1)+c_s e_s, where c_r=3^(K_r-b_r) is one or three.
In the second case choose a row-(s-1) boundary with odd, 3-free
numerator in the same J, again excluding its possible clock collision.
Here b_(s-2)<b_(s-1), so this jump is exactly c_(s-1)e_(s-1).
Subtract the two jumps and multiply by 3/c_s. This uses one or two
signed differences, each multiplied by at most three. The coefficient
sum is zero, the norm is at most 12 and the result is 3e_s.

For the chosen finite M, take left and right neighborhoods containing
no other boundary of these rows. Their columns realize the jumps.
The neighborhoods depend on M. No pair of neighborhoods is asserted
to agree at all infinitely many other rows.

## Returning the columns to the same integer orbit

For fixed h,M and a phase x away from the finitely many clock and
floor boundaries, actual pd phases approaching x eventually satisfy

```text
k_(t+s)-k_t=b_s(Hx),
floor(z_(t+s)/3^(ell_(t+s)-h))=U_s(Hx),  0<=s<=M.
```

Indeed, the finite-horizon perturbation tends to zero and R_t tends
to R. The floors and clock counts are locally constant at these
interior phases. All levels exist at sufficiently late times because
ell_t tends to infinity. Choose distinct actual pd starts in the
finitely many interpolation neighborhoods after any prescribed onset.
They have exactly the required finite integer rows.

The clock K_s dominates every actual modified count, since

```text
k_(t+s)-k_t
  =ceil(s rho-theta_t-(Q_(t+s)-Q_t)) <= K_s.
```

Thus the integral alignment of
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 applies with this common dominating clock]].
The same construction can be embedded in the full intervening pd mask
by zero coefficients. If the alignment convention takes the exact
maximum Omega_s instead, then N_s is rescaled by 3^(Omega_s-K_s),
and delta_s by 3^(Omega_(s+1)-K_(s+1)). The resulting rows remain
integral; zero preceding innovations and an odd next innovation are
preserved. At s=0 both clocks vanish, so N_0 and the complete initial
pair are unchanged.

We have therefore obtained actual pd-supported vectors eta_s with
sum zero, norm at most 12 and aligned values 3e_s on rows 0,...,M.
The individual eta_s for s>0 have zero initial evaluation. They are
not separately treated as nonzero certificates.

## Transport and the complete pair

Take M=m+1 and set

```text
gamma_0=sum_(s=0)^m 3^K_s 2^(m-s) eta_s.
```

Then N_s=3^(K_s+1)2^(m-s) for s<=m and N_(m+1)=0. Consequently
delta_s=2N_(s+1)-3^(K_(s+1)-K_s)N_s vanishes for s<m, whereas
delta_m=-3^(K_(m+1)+1) is odd. In particular N_0=3*2^m is nonzero.
Since 3^K_s<=3*2^s,

```text
||gamma_0||_1 <= 12 sum_(s=0)^m 3^K_s 2^(m-s)
               <= 36(m+1)2^m.
```

Its support has at most 4(m+1) starts. This estimate is independent
of their absolute times and gaps.

Use [[theory/g2_divergence/L4392_normalized_repeat_completion/_index|L4392 to select later actual normalized repeats]]
j<T beyond this support, at the same m,h, and add eta=e_T-e_j.
Its aligned values vanish through m+1 and its complete source is

```text
C=3^(h+k_T)-2^(T-j)3^(h+k_j),
```

which is nonzero odd. At endpoint T every old source contribution is
even. Hence gamma=gamma_0+eta has odd source A, the same aligned
values, norm at most 36(m+1)2^m+2, and at most two additional starts.

For clarity, the complete pair uses the literal residues
r_t=z_t mod 3^(ell_t-h):

```text
A=sum_t gamma_t 2^(T-t)3^(h+k_t),
B=sum_t gamma_t 2^(T-t)(E_t-2^t r_t)/3^(ell_t-h),
A z_0+B=2^T N_0=3*2^(T+m).
```

Every displayed coefficient is integral by original prefix division.
Also Q_t/t tends to zero because its increments do, so k_t/t tends
to rho. Take all starts with h+k_t>=1. Then 3 divides A. Since A
is odd and the evaluation has odd part three, the entire gcd(A,B)
is exactly three. Thus the primitive pair is

```text
(a,b)=(A/3, 2^(T+m)-z_0 A/3),
a odd, gcd(a,b)=1, a z_0+b=2^(T+m).
```

The added companion alone is the seed's zero line; its sum with
gamma_0 has the stated nonzero value on the same indices.

The complete column weight is less than 4*3^h: its normalized value
is w_t/3^(ell_t-h)<3^(h+1), and the residue term is less than one,
as in L4358. Therefore

```text
|a|+|b| <= (4*3^h/3)2^T[36(m+1)2^m+2],
sigma >= -log_2((4*3^h/3)[36(m+1)+2^(1-m)]).
```

This proves only a critical cost, with guaranteed surplus minus
O(log m). It does not prove unbounded surplus. The initial values
also give the necessary coefficient inequality
3*2^m < 3^(h+1)z_0 ||gamma||_1. A contradictory height gain would
have to use additional structure of the assumed H2 integer orbit.

## Controls and integrality

The proof's phase interpolation alone is not map-specific exclusion:
the finite changed-base-five phase test also has full parity rank.
Signed positive cycles do not supply divergence, vanishing error and
the pd phase interval. The full-digit seed-four source filter gives
only a primitive constant of precision zero. These controls are
recomputed by the common evidence entry point.

On the literal completed seed x_0=27, a preceding q=3 selector plus
the normalized repeats at pd starts 27 and 46 has gcd exactly three.
Its primitive pair (307913195313,132115918886564) evaluates to
2^47 at z_0=28. The repeat codes agree but their original words are
110 and 001. This checks content and nonvanishing without identifying
normalized repetition with original-word repetition.

Ordinary integrality enters in the actual-pd occurrence bridge, the
canonical residue division, and the final complete pair. Formal
phase samples or independently refreshed finite seeds cannot replace
those premises. The fixed-seed consumer still bounds every nonzero
primitive surplus by log_2 z_0; no contradiction has been obtained.
