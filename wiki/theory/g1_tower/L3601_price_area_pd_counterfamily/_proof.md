---
name: theory/g1_tower/L3601_price_area_pd_counterfamily/_proof
desc: Uniform pole-profile reduction, an actual pd realization, and the positive area drift.
tags: []
sources: []
created: 2026-10-26T20:41:31Z
updated: 2026-10-26T20:41:31Z
---

# theory/g1_tower/L3601_price_area_pd_counterfamily/_proof

***

Write alpha=log2(3). The source premise is the fixed-dimensional form (B10)
in [[theory/g1_tower/L3580_priced_resonance_resource/_proof|L3580's proof]],
deduced there from Evertse (1984), Theorem 2. It is used with three
coordinates only. All constants below may be ineffective.

## Complete weighted profiles of a fixed rational pole

Fix odd C>0 with 3 not dividing C, an integer h>=0, a threshold s>=0,
and geometric weights w_r=q^(r-1), where 0<q<=1/2. Restrict L to values
for which M_L=(2^L-C)/3^h is a positive odd integer. For every fixed
p>=p0>0, the entire envelope can eventually be computed from finitely
many exponents h+b, with the following explicit finite set independent
of L.

Let t_b=bit_length(C*3^b). Form a multiset J_b from the one-run lengths of
the two integers

```text
3^b-1,                   2^t_b-1-C*3^b.
```

For any finite multiset of lengths J, let E_q(J) mean the sum of
q^(r-1)*(ell_r-s)_+ after sorting the lengths in decreasing order. Put

```text
f_b=-t_b-s+q*E_q(J_b),
B=floor((q*bit_length(C)+1+2q)/((1-2q)*(3/2)+p0))+1.
```

Then, for all sufficiently large admissible L,

```text
Psi_p(M_L)=L+max_(0<=b<=B)[f_b-p*(h+b)].               (1)
```

Here the assertion is simultaneous for any specified finite set of prices
p>=p0; only kappa and lambda are needed below. The finite formula is not
a numerical cutoff for a generic bank.

To prove it, let a one-run of 3^a M_L-1 start at bit l and end at bit K-1.
Its maximality and the zero bit below it give a positive odd offset c with
bit_length(c)=l and v2(3^a M_L+c)=K. Apply (B10) to

```text
3^a*2^L,                  -C*3^a,                  c*3^h.
```

Except when c*3^h=C*3^a, every nonempty subsum is nonzero. The outside
product is at most C*c; the ordinary maximum is at most 3^a*2^L for
an offset belonging to a run; and the maximum dyadic norm is one.
Consequently every nonresonant run has length at most

```text
epsilon*(L+alpha*a)+C_epsilon.                        (2)
```

The exceptional offset exists only when a=h+b, b>=0. It can produce
only the single run ending at bit L-1, of length L-t_b when positive.
The sum of all geometric weights is 1/(1-q), so (2) bounds the weighted
contribution of all other runs by
(epsilon/(1-q))*(L+alpha*a)+C'_epsilon. This bound is uniform in a.

For a<h there is no exceptional run and the energy is o(L). For
a=h+b with b>=L/(4*alpha), separate off the exceptional run, if present.
The resulting priced upper bound is

```text
(L-alpha*b-log2 C)_+
  +(epsilon/(1-q))*(L+alpha*(h+b))-p*(h+b)+C'_epsilon.
```

Choosing epsilon sufficiently small makes this less than the b=0
candidate by a fixed positive multiple of L throughout that range.
For b beyond L/alpha the negative price term also dominates the error.
This excludes the whole infinite exponent tail, not just a finite sample.

In the remaining range b<L/(4*alpha), the exceptional run is longer
than every other run when L is large. The exact binary decomposition is

```text
3^b*(2^L-C)-1=(3^b-1)*2^L+(2^L-1-C*3^b).
```

The upper part is even, and bit t_b-1 in the lower complement is zero.
Thus the long run is separate and carries weight one. The remaining
runs are exactly J_b, carrying weights q,q^2,... . The energy is L+f_b.
Moreover the total length of those remaining runs is at most
alpha*b+1+t_b. Comparing the priced value with the lower bound
L-bit_length(C)-s-p*h at b=0 gives

```text
score(b)-score(0)
 <= q*log2(C)+1+2q-[(1-2q)*alpha+p]*b.
```

Since alpha>3/2 and p>=p0, every improving b lies below B. This proves
(1), including the borderline case q=1/2, where p0 still gives a positive
denominator. The finiteness proof, not an effective source constant,
justifies the reduction to B.

## A bound on the distant tail of a positive sparse seed

For x_0=u*3^j+1, with fixed u in {1,2}, put y_t=x_t+1 and let O_t
count the odd steps before t. The exact nonnegative y-coordinate carry
A_t satisfies

```text
2^t*y_t=u*3^(O_t+j)+2*3^O_t+A_t,
0<=A_t<=2^t*(3/2)^O_t.
```

When A_t>0 the three coordinates are positive and nondegenerate. Their
common dyadic factor is at most two, because the second coordinate has
valuation one. Divide by that factor before applying (B10); it changes
the valuation bound by at most one. Only A_t contributes an outside
factor. If A_t=0, use the two positive smooth coordinates instead; this
only improves the same upper bound. In both cases the ordinary height
is at most alpha*(j+t)+O(1). Thus

```text
a_t=v2(y_t)
 <= (alpha-1)*O_t+epsilon*alpha*(j+t)+C_epsilon,
3*a_t-2t
 <= [3*(alpha-1)+3*epsilon*alpha-2]*t
      +3*epsilon*alpha*j+C'_epsilon.
```

For arbitrarily small fixed epsilon>0 the coefficient of t is negative.
The two-coordinate estimate also covers time zero. Hence

```text
D3(u*3^j+1)=sup_(t>=0)(3*a_t-2t)=o(j),   u=1,2.       (3)
```

This uses a fixed number of positive source coordinates. It requires
neither termination of these integer orbits nor a bound uniform in a
growing number of source terms.

## The integer family and its actual pd anchors

Set h=384, r=256, d=d0=128, G=1, k=129, and

```text
C=496643313521830940365805488549844284417,
C0=2^129*C+3^384,
bit_length(C)=129,          bit_length(C0)=609,
rho=(2^129)^(-1) modulo 3^128.
```

Choose arbitrarily large L in the congruence class

```text
2^L = C+3^384*rho modulo 3^512.                       (4)
```

Such L form an infinite arithmetic progression. Indeed 2 has order
2*3^(v-1) modulo 3^v, by the elementary lifting identity
v3(2^(2u)-1)=1+v3(u). The right side of (4) is a unit congruent to one
modulo 3, since C=1 modulo 3, so the progression consists of even L.
Define

```text
m_L=(2^L-C)/3^384,
B0=2^129*m_L-1=(2^(L+129)-C0)/3^384,
n_L=2^128*(B0/3^128)-1,
B1=3^128*m_L=(2^L-C)/3^256.
```

All displayed banks and n_L are positive integers when L is large, and
all banks are odd. Congruence (4) gives 3^128 dividing B0. The orbit of
n_L has a maximal odd run of exactly 128 steps, one even step, and a
second maximal odd run of exactly 128 steps. Their exit banks are B0,B1.

It remains to check actual present domination rather than merely the
prescribed parity prefix. The exit after the second run is

```text
B1-1=xi+2^L/3^256,       xi=-1-C/3^256.
```

The choice of C has v2(3^256-C)=129. Thus xi is even and its next state
has depth 128. Exact rational arithmetic verifies that its orbit reaches
the positive integer 236756963057428 when its denominator becomes one,
and reaches 1 after 555 total steps, using 350 odd steps. Its depths are
at most 128. The maximum of 3*a_t-2t is 382, attained at the next anchor
t=1, and the maximum over t>=129 in this finite shadow is -258.
The executable evidence supplies these finite calculations. A perturbation
whose dyadic valuation is L-t preserves the parities and depths for large
L. Thus the positive orbit reaches 1+3^94*2^(L-555) at that time.

Since L-555 is odd, the familiar cycle calculation

```text
1+3^u*2^v -> 2+3^(u+1)*2^(v-1) -> 1+3^(u+1)*2^(v-2)
```

applies while v>=2. Until L-1 steps after the second exit, the remaining
depths are at most one. At that point the actual state is
1+2*3^(L/2-184). By (3), the largest future score, measured relative to
that exit, is o(L)-2(L-1), which is negative for large L. This establishes
the finite shadow's score maxima for the complete actual integer orbit.

The first three anchor times are 0,129,258, with absolute scores
384,126,-132.
Scores decrease by five during each odd run; the intervening even state
has score -256. After the second exit all scores are below 126 when L
is large, and after the third anchor none exceeds -132, by the preceding
argument. All three are therefore actual pd anchors, with no intervening
anchors. Both exit clearances are 3*128-2=382. Original present
domination also implies pd_c for every 0<c<=3/2, since
c*(a_u-a_t)<=u-t follows from 3*(a_u-a_t)<=2*(u-t).

## Evaluation and the exact scope of the failure

Take s=12, q=1/2, p0=kappa=1/100, lambda=161/100. Formula (1) uses
B=30651 for C0 and B=6651 for C. The retained finite calculation finds
b=0 as the maximum at both prices for both constants; its fringe energy
is zero. Consequently, for every sufficiently large L satisfying (4),

```text
Psi_p(B0)=L-492-384p,
Psi_p(B1)=L-141-256p,                   p in {kappa,lambda}.
```

Their difference is 351+128p. Thus

```text
V(B1)-V(B0)=351+128*(2*kappa-lambda)=3687/25.
```

The interval has length 129, and s+2=14<3687/25. This disproves the
stated uniform interval law even with eta=0, with complete finite
low-price values and actual original pd anchors.

The starting integers vary with L. These are finite intervals, not H1
orbits. The result does not refute a different constant depending on s,
an additional initial-bank charge, or an asymptotic estimate restricted
to one fixed positive integer H1 orbit. It also does not establish a
barrier for every possible functional of the price profiles.

Positivity is used in (3); a negative toll may cancel source coordinates.
For multiplier five the corresponding coefficient 3*(log2(5)-1)-2 is
positive, so that proof supplies no analogous tail bound. All construction
and transport steps above concern positive integers; the rational xi is
only a finite shadow used to certify their prefix.
