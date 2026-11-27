---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/secant_content
title: "Local secants and the odd fork cofactor"
desc: "Exact local-word identities give a restricted moving-fork limit and a non-ternary cofactor divisor; original-pd counterexamples keep the complementary regime open."
tags: []
sources: []
created: 2026-10-27T00:06:09Z
updated: 2026-10-27T00:06:09Z
---

# Local secants and the odd fork cofactor

***

This is an author-recorded calculation for the raw contact family of
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/balanced_forks|balanced forks]].
It supplies necessary arithmetic information and scoped failures, not a
height bound for every moving family. The adaptive coefficient cost,
raw coefficient cost and full primitive height are distinct quantities.

## Local word and real direction

Let alpha_t=3^O(t)/2^t, C_t=z_0+c_t, so z_t=alpha_t C_t. For
actual endpoints u<v write

```text
q z_v=p z_u+E,   q=2^(v-u),  p=3^(O(v)-O(u)),
M=q-p,  Delta=z_u-z_v!=0,
h=(alpha_u-alpha_v)/Delta,  eta=C_u h-1.
```

The local deposit obeys 0<=E<3^(v-u). Indeed the sum of all possible
deposit terms is at most sum_(j<ell) 2^j 3^(ell-1-j)
=3^ell-2^ell. Exact algebra gives

```text
eta=E/(q Delta)=[z_v/Delta](C_v-C_u)/C_v,
z_u-E/M=q Delta/M,
gcd(M,E)=gcd(M,Delta).                                (1)
```

The gcd identity uses gcd(M,q)=1. The rational number E/M is the
fixed point of the local affine word; it is not an asserted legal cycle.
Since p and q are distinct integers, z_u>2*3^(v-u) implies

```text
|C_u h-1| <= 2*3^(v-u)/z_u.                          (2)
```

For the contact fork with pair starts a<b<c and depth d, use endpoints
u=a+d, v=b+d, w=c+d. At first failure its source/value ratio is

```text
S_failure/N_failure=(3h_uv-h_vw)/2=Q,
real_ratio=1/(|Q|+|1-z_0 Q|).                         (3)
```

This follows by separating the even-z and odd-z pair contributions.
Under finite deposits, a cofinal family satisfying
3^(b-a)/z_(a+d)->0 and 3^(c-b)/z_(b+d)->0 has both secants tending
to 1/(z_0+c_infinity), by (2). Its real ratio tends to
R=(z_0+c_infinity)/(1+c_infinity), and limsup surplus<=log_2 R.
This includes fixed spans but does not include every growing span.

Another sufficient condition is that the two endpoint differences
are each bounded below by a fixed positive fraction of the larger
endpoint. Use the exact identity

```text
h_uv=1/C_u+z_v(C_v-C_u)/(C_u C_v(z_u-z_v)).
```

Thus a different limiting direction needs real differences small on
the relevant deposit scale. A large 2-adic contact by itself does not
supply such a real near-collision.

## Signs, budget and finite pd counterexamples

From C_u h=M z_u/(q Delta) and E>=0:

- If p>q, then z_v>z_u and 0<C_u h<=1.
- If p<q and z_u>z_v, then C_u h>=1, with equality only when E=0.
- If p<q and z_v>z_u, then C_u h<0 and eta<-1.

For chronologically disjoint intervals with |eta_j|>=e>0, (1) yields

```text
e sum_j |z_(u_j)-z_(v_j)|/z_(v_j)
 <= sum_j (C_(v_j)-C_(u_j))/C_(v_j)
 <= log(C_infinity/C_(u_1)).                         (4)
```

The last inequality follows from (y-x)/y<=log(y/x) and telescoping.
With finite deposits it tends to zero in the tail. Sparse very close
returns remain possible; (4) gives no contact rate.

Uniform finite pd repairs fail on completed positive shortcut orbits:

| Seed | Original adjacent-pair starts | d | Endpoint values | eta |
| --- | --- | --- | --- | --- |
| 259 | 1,60 | 0 | 390,326 | 6157740976713542759/18446744073709551616 > 1/4 |
| 387 | 0,27 | 1 | 582,594 | -760959261/268435456 < -1 |
| 1851 | 4,58 | 0 | 3126,3078 | 552574769837975343/144115188075855872 > 3 |

For seed 387 the endpoints are at times 1 and 28 and
p=129140163<q=134217728, yet the value increases. All listed original
starts and their successors are globally pd, checked against the
completed tail. These examples refute uniform finite sign or magnitude
bounds, not eventual assertions conditional on divergence.

## The part of the cofactor coprime to three

Write Delta_1=z_u-z_v=2^r U_0, Delta_2=z_v-z_w=2^s V_0,
s>=r+2, D=gcd(U_0,3V_0)>0, U=U_0/D, V=3V_0/D. Then U,V are
signed odd coprime integers and the primitive fork vector is

```text
(2^(s-r-1)V, -2^(s-r-1)V, -U, U).
```

Let the two local words have q_i=2^(gap_i), p_i=3^(odd_count_i),
deposits E_i and M_i=q_i-p_i. At first failure, with latest shifted
endpoint w+2, the full source coefficient and value obey

```text
A=3^O(u) A_loc,
A_loc=3[2^(s-r)V q_2 M_1-U p_1 M_2],
odd(N)=|D U V|.                                      (5)
```

For the source formula, the local multipliers at
(u+1,v+1,v+2,w+2) are 3/2, (3/2)p_1/q_1,
(3/4)p_1/q_1 and (3/4)p_1p_2/(q_1q_2). For the value use
N=Delta_1(3Delta_2/2)/gcd(Delta_1,3Delta_2/2).
The latest coefficient U is odd, so A and the full gcd are odd.

For n!=0 let n_* denote |n| with all powers of three removed.
The full odd content is gcd(A,odd(N)), giving exactly

```text
kappa_*=(|D U V|/gcd(D U V,A_loc))_*,
[U_*/gcd(U_*,M_1)] [V_*/gcd(V_*,M_2)] divides kappa_*. (6)
```

Modulo U_* the bracket in A_loc is a unit times M_1; modulo V_*
it is a unit times M_2. Since U_*,V_* are coprime, their two
uncancelled factors multiply. Including D cannot reduce the remaining
prime multiplicity. The denominator gcds also divide E_1,E_2 by (1).
An earlier prefix changes only the ternary factor in (6). No cofinal
lower bound on the displayed divisor is asserted.

## A contact-family counterexample to a real lower bound

Seed 1851 has original pd cuts (4,58,59,81), d=0, contacts
(r,s)=(4,10), and coefficients (96,-96,-1,1). The initial values
(3126,3078,4617,9) give zero. At shift one the values
(4689,4617,2309,5) give N=4608=2^9*9. The full gcd is nine and
the primitive pair is

```text
(9063265152766426446590577,
 -14309286984352661229287500156).
```

Its precision is 91, height 14318350249505427655734090733 and
kappa=1. The ratio is exactly
2475880078570760549798248448/14318350249505427655734090733<1.
Here both local gcds in (1) are one, and U=1,V=3. Large secant anomaly
and contact do not by themselves select a favorable real direction.

## What is not a barrier theorem

Pigeonholing among t values gives a logarithmic contact lower bound,
not an upper bound on all contacts. The ordinary increasing integers
e_j=2+2^(j^2), j>=2, have v_2(e_j-e_k)=j^2 for k>j. Even the
exponentially bounded sequence e_j=2+2^j indexed at times 2j has
linear contact j. Neither sequence is asserted to be a Collatz orbit.
Finite actual seeds x_0=2^K-1 give contact K-1 between times zero
and one, with K varying. Distinct states bound the maximum of a
prefix, not each pointwise state by its time.

The elementary integer consumer and the cofactor identity do not
refute a conditional supplier whose purpose is a contradiction.
Likewise a triangle bound on coefficients before full content is not
a universal lower bound on primitive height. A fixed-order tail limit
cannot be silently exchanged with growing order. Haar parity tapes
are fair Bernoulli by the parity-cylinder bijection; positive
multiplicative drift is Haar-null, and no typicality argument here
selects or excludes one fixed positive seed.

The open input is a correlation between actual original-pd geometry,
local cycle-center reduction, real secant direction and full contact
content in the complementary regime. Neither occurrence nor (6)
supplies it. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|exact evidence]]
retains the finite witnesses and checks these identities without
asserting any divergent realization.
