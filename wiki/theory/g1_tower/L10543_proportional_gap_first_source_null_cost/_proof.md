---
name: theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_proof
desc: "Two-adic remainder divisibility and all twenty ordinary embeddings bound an A-null input."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_proof

***

All logarithms are base two. Use the actual safely scaled sources of
[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693]]
and the input coordinates and weights of
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695]].
Fix a=3 or5, eta=+1 or-1, h>=12, m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1, c=18/5, theta=1/6 and alpha=log2(a).
Let F=Q(t), t^20=2, O=Z[t], q=t^26/a, z0=t^295/a^11,
z1=t^275/a^10 and N=sum_delta O(A_delta,B0_delta,B1_delta).
The symbols A and B here include the safe scale S_delta of L3693.
The uniform height is X_delta=alpha E_delta+O(h), with
Xmin=alpha(1+c^2/2)h^2+O(h); A's constant term gives the matching
lower bound, since its nonconstant terms are uniformly exponentially
smaller for |delta|<=D+1. This is the same elementary-symmetric estimate
in L3699's proof; no residual-index or power-gcd estimate is used here.

For clarity the exact least dyadic value needed below is, for k=m+h+1,

    20v2(R_s,delta)=20v2(S_delta)+26[binom(k,2)-2hk]+b_s(k-2h),
    b_0=295, b_1=275, R_s,delta=A_delta Theta(z_s)-B_s,delta.

Each root factor is a unit: it is 1-(z_s/z_u)q^j, j>=1, whose second
term has positive dyadic value because v2(q)=13/10 and
v2(z_s/z_u) is 0 or plus/minus1. Subsequent tail terms have larger value.
Define n_h=floor(min_(delta,s) v2(R_s,delta)). It follows exactly that
n_h=(13/10)tau h^2+O(h), tau=8597/900.
For every integral source class with A=0, both B coordinates are in
2^n_h O. This assertion retains the complete physical source image N.

## Exact A-only input elimination is too costly

For raw H_delta of degree 2h, k=m+h+1, the safely scaled source
remainder R_s,delta=A_delta Theta(z_s)-B_s,delta is the sum of

    q^binomial(k+r,2) z_s^(k+r) H_delta(q^[-(k+r)]/z_s), r>=0,

times the safe scale. Its dyadic least term is unique. The least value
over delta has leading coefficient
(13/10)(kappa0-theta^2), kappa0=(c^2+2c-1)/2, for both sources;
their differing linear terms cost O(h).

Ordinarily, factor the leading degree-2h power out of H_delta at each
tail point. Remaining factors are (1-(z_s/z_u)q^j), j>=1, with uniformly
bounded absolute product. The tail ratio is eventually uniformly below
one half. Hence for all embeddings and all macroscopic delta,

    log2 |sigma(R_s,delta)|
      <=X_delta-(alpha-13/10)(kappa0-theta^2)h^2+O(h).

This upper bound needs no uniform version of the fixed-central-triple
asymptotic frame.

If A(y)=0 and the full source is nonzero, some integral B_s(y)
equals -sum y_delta R_s,delta and is nonzero. Its rational norm is a
nonzero integer divisible by the power of two given by twenty times
its dyadic valuation. Bound its conjugates with the display and
|sigma(y_delta)|<=40||y_delta||_infinity. Taking norms gives

    log2 ||Wy||_infinity
      >=alpha[kappa0-theta^2-(1+c^2/2)]h^2+O(h+log h)
       =alpha(c-3/2-theta^2)h^2+O(h+log h)
       =(373/180)alpha h^2+O(h+log h).

This proves the stated lower bound; at a=3 its coefficient is about 3.284, well above 8/15.
Every A-only null input at the useful scale is already in the full source
kernel. A rank-40 collection of such eliminators cannot be the missing
separation mechanism. This does not refute Q55, whose short vectors
may all have nonzero A source.


## Controls and remaining scope

The proof holds for a=3 and5 and either offset sign. It bounds integral
inputs with A=0 and a nonzero B source; a vector in the full source kernel
is explicitly excluded. It does not bound the short quotient vectors with
A nonzero. Bounded-depth 3x-1 and5x+1 cycles are not part of this family.
No fixed positive-integer bank has been excluded.
