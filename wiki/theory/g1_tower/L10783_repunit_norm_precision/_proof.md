---
name: theory/g1_tower/L10783_repunit_norm_precision/_proof
desc: |
  Polynomial norm powers preserve too little three-adic precision to reach a new large-depth repunit clock.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10783_repunit_norm_precision/_proof

***

**Dependency roles.** [[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778 specifies the signed clock and preferred repunit interface]]; [[theory/g1_tower/L10779_repunit_coefficient_height/_index|L10779 supplies the elementary clock and coefficient upper bounds used before its logarithm theorem]].

## Exact norm identity

Put x=2^e, epsilon=(-1)^(e+1), s2=s*epsilon, v>=1 and

    F = 2v*x^2-s*x+s2.

Let gamma and delta be the roots of Z^2-sZ+2v*s2, and define the integer
Lucas sequence L_0=2, L_1=s and

    L_j=s*L_(j-1)-2v*s2*L_(j-2).

For each positive integer j,

    R_j=(2v)^j*x^(2j)-L_j*x^j+s2^j

is divisible by F. Taking the product of (2v*x)^j-gamma^j and
(2v*x)^j-delta^j and dividing by (2v)^j proves polynomial divisibility
over the rationals. The polynomial F is primitive (its constant is a
unit), so Gauss's lemma makes the quotient integral. This construction changes the
exponent to e'=je and the leading coefficient to v'=2^(j-1)v^j.

The required middle coefficient and constant have not disappeared.
To be a new unit-toll repunit quadratic with sign s', it must also satisfy

    L_j=s',              s2^j=s'*(-1)^(je+1).                 (N0)

Every L_j is odd. Within this direct norm identity, replacing x^j by
2^b*x^j for an integer binary shift cannot fix a nonunit middle
coefficient: the unit constant forces the scalar normalization to be
a sign, and matching the middle coefficient would require
abs(L_j)=2^b, hence b=0 and abs(L_j)=1. This observation concerns direct
matching of the norm polynomial, not all arithmetic constructions.

## the exact three-adic precision gain is logarithmic

Assume 3 does not divide v and n=v3(F)>=2. Then, for every j>=1,

    v3(R_j)=n+2*v3(j).                                      (N1)

Here is a proof including the possibly ramified quadratic case. Put
y=2v*x and f(Z)=Z^2-sZ+2v*s2. Then f(y)=2vF. Reduction modulo three,
using x=(-1)^e and s2=-s*x modulo three, gives v=s*x modulo three.
Thus 3 divides f'(y)=2y-s. The discriminant is

    D=(2y-s)^2-8vF,

so v3(D)>=2. In a splitting field of f over the three-adics, with the
valuation normalized by v3(3)=1, the formula for its roots gives
v3(y-gamma)>=1 and v3(y-delta)>=1. Both roots and y are units.

For a unit a with v3(a-1)>=1, the binomial theorem gives
v3(a^j-1)=v3(a-1)+v3(j). If j is prime to three the linear term is
uniquely smallest; for cubing it has valuation 1+v3(a-1), strictly
below the other two terms. Factoring j into a power of three and a
coprime factor proves the assertion, also for these extension-field
valuations. Apply it to y/gamma and y/delta. Their two valuations add
to v3(f(y))=n; the factor (2v)^j is a unit. This proves (N1).

For an admitted original three-map candidate at
d>=max(512,2h), the held clock/size bounds give

    u<e/64,       v<2^(e+u+1),       e>256.

Consequently n<=log_3(F)<(3e+u+3)*c, where c=log_3(2). A new
preferred-factor candidate at exponent e'=je and any positive floor
h' must have

    n_required=d'u'-k' > 2je*c-1-log_3(je),
    k'=1+v3(je).

Indeed its signed clock implies 3^(d'u')>2^(2je): on the positive
side use 2^(h'u')2^(2je)<=(3^d'+1)^u' and
(3^d'+1)/2^h'<3^d'; on the negative side this is immediate.
The difference between this lower bound and the upper bound from
(N1) is greater than

    (2j-193/64)e*c-3c-1-log_3(e)-3log_3(j)
      >= (j-225/128)e-3j-1 > 0                         (e>=32,j>=2).

For the displayed sufficient estimate, use 1/2<c<1,
log_3(e)<=e/4 for integer e>=16, and log_3(j)<=j-1. The last expression
is already 3/4 at e=32,j=2 and increases with either variable.
The logarithmic bound follows from 3^16>=16^4 and
3*16^4>17^4, with increasing successive ratios.

**Scope.** Even if (N0) happened to match,
this direct norm update from an admitted large-depth three-map input
could not supply the required divisibility at any new preferred-factor
clock when j>=2. This is stronger than observing a few failed unit
matches and weaker than excluding every coupled update.
