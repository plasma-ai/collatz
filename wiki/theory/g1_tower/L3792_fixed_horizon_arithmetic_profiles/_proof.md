---
name: theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_proof
desc: Fixed-dimensional minimal-component proof of the finite return and access profiles, with every prefix and coefficient paid.
tags: []
sources: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T19:45:00Z
---

# theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_proof

***

**External input and verification.** Author-recorded application of
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's published Theorem 2]],
Compositio Mathematica 53 (1984), printed page 228, displays (13)-(14).
The precise rational specializations used below are stated and derived here.
The nonvanishing condition includes the whole sum: a zero-sum tuple is
never a direct input. The statement was checked against the printed page;
the induction through (22)-(23) was read, but the underlying Subspace
Theorem is an external published premise. No independent review, effective
constant or bound uniform in coordinate count is asserted.

All logarithms are base two. Fix h>=1 and 0<epsilon<1. The edges are

```text
2^K n = 3^D m + C,  D,K>=h,
m,n,C positive integers prime to 6.
```

Their weight is

```text
e = (1-epsilon)K-log C+epsilon log m-epsilon log n.
```

Define R_r(m) as max(0, the supremum of the weight of all paths of at most
r edges from m to 1). Define I_r(m) as minus the supremum of the weight
of all paths of at most r edges from 1 to m. These include every integer
intermediate bank and all exponents and coefficients, not a search box.
Here r is a positive integer. Paths of length zero are allowed only when both endpoints are one. A harmless constant can make I_r nonnegative.

For every fixed r, both functions are finite. Neither satisfies

```text
e(m,n) <= A+Phi(m)-Phi(n)                            (P)
```

on every edge for any finite A. The same failures hold after bounded
corrections, or after charging any fixed amount per edge within the
optimizations. The proof below gives the stronger asymptotic profiles.

## Fixed-dimensional tools

For nonzero integers x_1,...,x_q with no nonempty zero subsum,
Evertse Theorem 2 over Q, S={infinity,2,3}, T={2}, gives

```text
product out(x_j) * |sum x_j|_2
   >= c_delta,q * max_j |x_j|_2 * max_j |x_j|^(-delta).     (E2)
```

Here out removes all factors 2 and 3 from the absolute value. The constant
depends on delta and q; no uniformity in q is used below. All dimensions
in each application are bounded in terms of the fixed r and s.

A useful consequence for a minimal zero-sum component Z of signed
nonzero integers is

```text
sum_(x in Z) log out(x)
   >= b_max(Z)-b_min(Z)-delta log H(Z)-c_delta,q.           (B)
```

Omit a coordinate with largest binary valuation and apply (E2) to the
others. The omitted coordinate is their negative sum. Minimality makes
every nonempty subsum of the others nonzero. Multiplying back its outside
part, which is at least one, only strengthens the asserted lower bound.
If all binary valuations agree, the span is zero and the bound is harmless.

A second consequence, using T=S, is

```text
sum_(x in Z) log out(x)
   >= log H(Z)-b_min(Z)-a*p_min(Z)
      -delta log H(Z)-c_delta,q,  a=log 3.                 (H)
```

To see this, omit any coordinate. At either finite prime the least
valuation in a zero-sum tuple is attained at least twice, so omission
does not change the maximum p-adic norm. The maximum ordinary size of
the remaining coordinates is at least H(Z)/(q-1). The product of the
S-norms of the omitted coordinate is its outside part. These facts in
Theorem 2 give (H), absorbing log(q-1) into the constant.

Every zero-sum signed tuple can be partitioned into minimal zero-sum
components. Constants can be chosen uniformly over the finitely many
component sizes bounded by r+s+2. Common content is retained throughout:
neither (B) nor (H) assumes a primitive tuple.
In particular a component with q coordinates and full gcd g has raw
outside product out(g)^q times its primitive outside product. No outside
factor from this identity is deleted in either inequality. The minimal
partition argument covers every vanishing-component pattern, rather than
selecting particular two-, four-, or six-coordinate patterns.

For a path of ell<=r edges from m to 1,

```text
2^N = 3^E m + sum_(i=1..ell) tau_i,
tau_i=2^beta_i 3^alpha_i C_i.
```

The tau_i are positive, 0=beta_1<...<beta_ell<N, and alpha_i>=0.
Applying (E2) to these positive summands, including 3^E m, gives

```text
N-log m-sum log C_i <= delta N+c_delta,r.
```

Also N>log m. Thus, for delta<epsilon,

```text
sum e <= (1+delta)log m+c_delta,r.                       (1)
```

This proves R_r finite, uniformly in all other path parameters.

For a path from 1 to m, the analogous positive identity is
2^N m=3^E+sum tau_i. Its maximum term is at most 2^N m, giving

```text
sum e <= -(epsilon-delta)(N+log m)+c_delta,r.             (2)
```

This bounds the access supremum above. A direct positive entry 1->m
exists, so I_r is finite. Equation (2) also bounds I_r below by a fixed
constant on all banks.

## Return family: every extra lookahead edge is needed

Fix s>=1. Put a0=3^h and define

```text
f_0(z)=1,
f_j(z)=z f_(j-1)(z)-a0^(j-1)
      =z^j-sum_(i=0..j-1) a0^i z^(j-1-i).
```

Since f_j(a0+1)=a0^j, choose an unbounded arithmetic progression of k
such that

```text
2^k = a0+1 mod 3^(hs+1),   k>=h.
```

Such a progression exists: 2 generates the units modulo powers of 3.
An elementary proof uses that the order of 2 modulo 3^v is 2*3^(v-1),
obtained from the base order modulo three and cubing 1+3^u w with 3 not dividing w.

Set z=2^k and

```text
M_j=f_j(z)/a0^j,  0<=j<=s.
```

Every M_j is an integer, positive for large k, odd, and 1 modulo 3.
Indeed f_j(z)=a0^j modulo 3^(hs+1), and its numerator is odd for j>=1.
The exact legal edges are

```text
2^k M_(j-1)=3^h M_j+1,   j=s,s-1,...,1.
```

Moreover log M_j=jk-j log a0+o(1).

Claim:

```text
R_r(M_s)/k -> min(r,s)                                  (3)
```

for every fixed r,s, along this one progression.

The lower bound for r<s comes from merging the first s-r+1 canonical
edges and keeping the other r-1. Merging u edges produces the whole
coefficient

```text
C_merge=sum_(j=0..u-1) a0^(u-1-j) z^j,
log C_merge=(u-1)k+o(1).
```

The resulting r-edge return has weight rk-epsilon*s*log a0+o(1).
For r>=s use the full canonical return, whose weight is
sk-epsilon*s*log a0+o(1).
The merged coefficient is odd because only its first term is odd, and
is prime to three because only its last term is nonzero modulo three.
Its exponents are uk and uh, so the compressed edge is legal.

For the upper bound take ANY return of ell<=r edges and expand M_s:

```text
a0^s 2^N
  + 3^E sum_(j=0..s-1) a0^j z^(s-1-j)
  - 3^E z^s
  - a0^s sum_(i=1..ell) tau_i = 0.                       (4)
```

There are ell+1 negative terms, hence at most J<=ell+1<=r+1 minimal
zero-sum components. The s+1 polynomial terms have binary valuations
0,k,...,sk. The terminal term has valuation N, and every toll has
valuation below N. The component containing the terminal term MUST
contain a polynomial term: terminal plus a subset of the negative tolls
cannot sum to zero, since all tolls together are strictly less than 2^N.

Give each component its interval of binary valuations. These intervals
cover every grid point 0,k,...,sk and N. If N>sk, the terminal component
also covers the whole tail from sk to N. There are at most J-1 gaps in
their union, every gap lies inside [0,sk], and each has length at most k.
Consequently

```text
sum component spans >= max(N,sk)-(J-1)k >= N-rk.          (5)
```

For large k, f_s(z)>=z^s/2. Positivity of the actual return gives
3^E M_s<2^N, so every coordinate of (4) has size at most
2*a0^s*2^N. All coordinates other than the tolls are S-integers with
outside part one. Summing (B) over the components therefore gives, for
each eta>0 after choosing its fixed-dimensional delta small enough,

```text
sum log C_i >= N-rk-eta N-O_(eta,h,r,s)(1).               (6)
```

Choose eta<epsilon. The path weight is at most

```text
rk-(epsilon-eta)N+epsilon log M_s+O(1)
   <= rk+eta log M_s+O(1)
   <= (r+eta s)k+O(1).                                 (7)
```

Let k tend to infinity and then eta tend to zero. This proves the
upper bound r in (3). For r>=s, (1) with arbitrarily small delta proves
the other upper bound s. No exchange of the k limit with a growing
dimension occurs.

Put s=r+1 and take the first canonical edge M_(r+1)->M_r. Its weight
divided by k tends to one, while both R_r(M_(r+1))/k and R_r(M_r)/k
tend to r. Hence

```text
[e+R_r(M_r)-R_r(M_(r+1))]/k -> 1.                      (8)
```

This contradicts (P) for every fixed A.

## Repair tested: use cheapest finite access from source one instead

This construction avoids prescribing a uniformly bounded return and
uses the original source in the definition of the potential. It also fails.

Fix s. Set b=2^h. For h=1 put a*=1,c=1; for h>=2 put a*=3,c=b-3.
In either case c>0, gcd(c,6)=1, and a*+c=b. Choose d tending to infinity
in a progression with

```text
3^d = a* mod 2^(hs+1),  d>=h.
```

Put P=2^max(1,hs-1). For h=1 take d=0 mod P; for h>=2 take
d=1 mod P. These periods follow by repeated squaring from the order
of 3 modulo powers of 2. Put w=3^d and start U_0=1:

```text
b U_j = w U_(j-1)+c.
```

The congruence implies U_j=1 modulo 2^(h(s-j)+1), so every U_j is an
odd positive integer. Reduction modulo 3 gives U_j=c/b not zero, so
all banks are prime to 6. The polynomial identity and height are

```text
b^s U_s = w^s+c sum_(j=0..s-1)b^j w^(s-1-j),
log U_s=s*d*log 3-sh+o(1).
```

Claim:

```text
I_r(U_s)/(d*log 3) -> max(s-r,0)+epsilon*s.              (9)
```

Compression of s-r+1 successive canonical edges gives the upper bound
when r<s: its merged toll has logarithm (s-r)d log 3+O(1).
For r>=s retain all canonical edges.
The merged toll is c times a sum of terms w^(u-1-j)b^j. Its first
term proves oddness and its last proves that it is prime to three;
the compressed exponents ud and uh remain at least h.

For the reverse bound take ANY access of ell<=r edges to U_s, with
2^N U_s=3^E+sum tau_i, and write

```text
2^N [w^s+c sum_(j=0..s-1)b^j w^(s-1-j)]
   -b^s 3^E-b^s sum_(i=1..ell)tau_i=0.                 (10)
```

There are ell+1 negative terms. Every minimal zero component contains
a positive polynomial term. The polynomial terms have ternary valuations
0,d,...,sd. Their binary valuations lie in [N,N+hs].

For component q let P_q be the greatest ternary valuation of its
polynomial terms, p_q its least ternary valuation among all its
coordinates, and B_q its least binary valuation. Every component has
H_q>=2^N 3^P_q and B_q<=N+hs. The component containing the source
term b^s3^E has B_q<=hs. Thus

```text
sum_q (N-B_q) >= N-Jhs.
```

If component q contains v_q polynomial terms, their ternary span is at
least (v_q-1)d. Since sum v_q=s+1 and J<=r+1,

```text
sum_q (P_q-p_q) >= (s+1-J)d >= (s-r)d.
```

All coordinate sizes are at most b^s2^N U_s. Summing (H) yields

```text
sum log C_i
  >= N+(s-r)d log 3
      -eta(N+log U_s)-O_(eta,h,r,s)(1).                (11)
```

The fixed outside factors c on the polynomial terms contribute only
s log c to the constant. For eta<epsilon the access weight is therefore

```text
<= -(s-r)d log 3-(epsilon-eta)(N+log U_s)+O(1)
<= -(s-r)d log 3-(epsilon-eta)log U_s+O(1).
```

Taking the supremum and then d to infinity and eta to zero proves the
lower bound in (9). When r>=s, equation (2), with arbitrarily small delta,
supplies the lower bound epsilon*s instead.

Finally take s=r+1 and the last canonical edge U_r->U_(r+1).
Its weight divided by d log 3 tends to -epsilon. Equation (9) gives

```text
[e+I_r(U_(r+1))-I_r(U_r)]/(d log 3) -> 1.              (12)
```

This again contradicts (P). The incoming and outgoing optimizations
therefore both need unbounded horizon if used to construct a potential.

## At most r versus exactly r

The definitions and proofs above concern at-most-r paths. For comparison,
choose the fixed legal loop 1->1 with D=h, K=k_h, C=2^k_h-3^h.
Pad a short access at its beginning, and a short return at its end,
with this loop. The same endpoint is preserved and the total weight
changes by at most r times the absolute value of its fixed loop weight.
Thus the exactly-r and at-most-r suprema differ by a bounded amount.
The zero floor on R_r also changes it by a uniformly bounded amount:
the direct closing edge always has weight greater than
-epsilon*(h log 3+1), since C<2^K and the least K with 2^K>3^h m satisfies K<h log 3+log m+1.
Consequently the asymptotic profiles and failures transfer to exactly-r
optimization as well, by this explicit padding argument. The incoming
potential here is NEGATIVE maximal entry weight, unlike notation that
uses I_r for the positive supremum and then subtracts it from a constant.

## Scope and remaining repair

The arithmetic progressions contain ordinary positive integer banks,
and all coefficients and joining heights are paid. The return family
changes its source as k changes; the access family starts at the one
source 1 but is only a collection of finite generalized paths. Neither
is an infinite actual Collatz orbit.

Prepending the paid entry 1->M_s to the return family gives a cycle of
weight

```text
-epsilon*s*k+s*log(3^h)-epsilon*k_h+o(1),
```

where k_h is least with 2^k_h>3^h. For fixed s this tends to minus
infinity. The positive unbounded Bellman defects are not unbounded
cycle means. For the access family followed by a paid return, fixed
s also leaves a fixed-support source-one cycle, whose weight is bounded
above by Evertse; its path's epsilon*log U_s charge is retained.

The results do not exclude a bank-dependent unbounded horizon, an
arithmetic potential defined by other data, or an actual-word supplier.
For a fixed candidate slope A, the formal full-horizon return function
sup_r sup_paths(sum e-A*length) satisfies the Bellman inequality if it is
finite. Its finiteness is still the uniform cycle-loss problem, not a
consequence of any of the fixed-r estimates above.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence/_index|portable controls]]
check the integer constructions and positive identities. Their bounded
one-edge searches do not establish the unrestricted suprema.
The two complementary profiles are proved in [cross_profiles.md](cross_profiles.md).
