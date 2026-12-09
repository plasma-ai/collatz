---
name: theory/models_computation/L5117_literal_unpaid_packets/_proof
title: "Proof of L5117"
desc: "Exact source cylinders and binary power lifting install arbitrary finite unpaid tails below every prefix."
tags: []
sources: []
created: 2026-10-26T13:05:14Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L5117

## Literal returns and their source cylinders

Write O(x)=(3x+1)/2 and E(x)=x/2. For a positive integer that
follows the indicated parities, OOE sends n to (9n+5)/8. Also

    O^h(x)=3^h(x+1)/2^h-1.

Consequently w_h=OOE O^h E has affine expression

    F_h(n)=(3^(h+2)n+C_h)/2^(h+4),
    C_h=13*3^h-2^(h+3).                            (1)

For a finite concatenation a write

    F_a(n)=(3^H n+C)/2^t,                          (2)

where H counts odd steps and t counts all shortcut steps. The empty
word has H=t=C=0. Appending w_h replaces this data by

    H'=H+h+2, t'=t+h+4,
    C'=3^(h+2)C+C_h*2^t.                          (3)

A shortcut parity word of length t specifies a unique residue modulo
2^t. This follows inductively: after j specified steps the numerator
has odd coefficient 3^k, so the parity at the next step specifies
exactly one of the two lifts modulo 2^(j+1). (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Requiring the endpoint
in (2) to be 3 modulo 8 therefore gives the unique residue

    r_a=((3*2^t-C)*(3^H)^(-1)) mod 2^(t+3).        (4)

Every nonempty word here starts OOE, forcing its source to be
3 modulo 8. Formula (4) gives the same condition for the empty
word. Thus r_a is positive. With M_a=2^(t+3), the least source
that also satisfies n!=2 modulo 3 is

    R_a=r_a if r_a!=2 mod3, otherwise r_a+M_a.    (5)

Indeed M_a is a unit modulo 3, so the displayed extra representative
passes that restriction when r_a fails it. This proves existence
and leastness in the definition of R_a.

The cylinders are nested when returns are appended. At any intermediate
return boundary the next word begins OOE, forcing the boundary state
to be 3 modulo 8; the original source's modulo-three condition does
not change. In particular R_a is nondecreasing along extensions.

All values in an admissible prefix are ordinary positive integers.
Within OOE the two odd steps increase the value, and its last value
(9n+5)/8 is greater than n. The subsequent O^h E segment has slope
3^h/2^(h+1)>1 for h>=3 and positive offset; each preceding odd
step increases its input. Thus every value of a concatenation is
at least its original source.

## The elementary binary lifting fact

Suppose g is an odd integer with v2(g-1)=4. Then for every j>=0,

    v2(g^(2^j)-1)=4+j.                            (6)

For j=0 this is the hypothesis. Squaring increases the valuation by
one because g^(2^j)=1 modulo 16 and hence g^(2^j)+1 has valuation
one. It follows that modulo 2^K, K>=4, g has order 2^(K-4).
That is also the size of the subgroup of units congruent to 1
modulo 16. Therefore g generates that whole subgroup.

In particular, any target in that subgroup has a unique exponent
modulo 2^(K-4). One may construct its least nonnegative exponent
one bit at a time, choosing ell or ell+2^j to satisfy the next
binary congruence. This argument uses only finite integer residues.

## Quantitative construction at the empty prefix

For h>=3 with h=3 modulo 36, put

    N_h=(85*2^(h+3)-13)/9,
    m_h=(85*3^h-1)/2.                              (7)

Since h=3 modulo 18, the first numerator is divisible by 27;
thus N_h is an integer and N_h=0 modulo 3. Also N_h=3 modulo 8.
Its first OOE segment gives

    (9N_h+5)/8=85*2^h-1.

The following odd run therefore has exactly h steps. Its next even
step gives m_h, which is 3 modulo 8 because h=3 modulo 4 gives
85*3^h=7 modulo 16. Hence this is the literal word w_h, with
the required endpoint and unit conditions. Moreover

    0<N_h<2^(h+7),

since 85<9*16. Equations (4)--(5) imply R_(h)=N_h.

Now fix a desired tail u, let t be its shortcut length, and let r_u
be (4). We require m_h=r_u modulo 2^(t+3). Writing h=3+36ell,
this is

    (3^36)^ell = (2r_u+1)/(85*27) mod 2^(t+4).    (8)

Both numerator and denominator on the right are 7 modulo 16,
since r_u=3 modulo 8. The quotient is thus 1 modulo 16. Also
v2(3^36-1)=4: 3^4=1+80 and the further exponent 9 is odd.
The preceding lifting fact supplies 0<=ell<2^t. Consequently

    h=3+36ell<36*2^t.                             (9)

The same integer N_h now realizes w_h followed by u. Every cylinder
for (h,u'), with u' a prefix of u, contains N_h and is contained
in the cylinder for (h). Since N_h was least in the latter,

    R_(h,u')=R_(h)=N_h.                            (10)

This also covers the empty tail, where ell=0 is sufficient.

## Localization below an arbitrary prefix

Fix a finite prefix v with data (H,t,C) in (2), and put

    D=3^(H+2), B=13*2^t+9C, Q=4D.                (11)

The integer B is positive and is a unit modulo 3. Choose h0>=3
such that L0=2^(t+h0+3)>B. By coprimality there is a unique
integer J0 in {1,...,16D-1} satisfying

    J0*L0=B mod D, J0*3^h0=7 mod16.              (12)

The solution is odd and nonzero modulo D. Therefore

    N0=(J0*L0-B)/D

is a positive integer smaller than 16L0. Composing (1) with (2)
shows that its endpoint after (v,h0) is (J0*3^h0-1)/2, hence
3 modulo 8. Thus N0 is precisely its least binary residue.
If N0=2 modulo 3, set J=J0+16D; otherwise set J=J0. This is
exactly the adjustment (5), since adding 16D to J0 adds one full
binary modulus 16L0 to the source.

For h=h0+Qell, ell>=0, define

    N_h=(J*2^(t+h+3)-B)/D.                         (13)

The congruences

    2^Q=1 mod 3D, 3^Q=1 mod16                     (14)

show that the same J0 encodes the least binary residue, and that
the same choice between J0 and J0+16D enforces the source's unit
condition. For the first congruence, 3D=3^(H+3) and Q is twice
its unit-group order 2*3^(H+2); alternatively it follows by cubing
4=1+3 repeatedly. The second follows from 4 dividing Q.
Positivity follows from the choice of h0, and the same bound
J0<16D proves leastness. Direct affine composition gives

    R_(v,h)=N_h,
    F_(v,h)(N_h)=(J*3^h-1)/2.                    (15)

The fact that v2(Q)=2 gives v2(3^Q-1)=4, by the same elementary
squaring calculation as (6). Given a finite tail u of shortcut
length t_u, its required endpoint residue is r_u modulo 2^(t_u+3).
Choose ell by solving

    (3^Q)^ell = (2r_u+1)/(J*3^h0)
                   mod 2^(t_u+4).                (16)

The right side is 1 modulo 16 by (12), so (6) supplies a finite
nonnegative exponent. Equations (15)--(16) put the same positive
integer N_h in every cylinder (v,h,u') for a prefix u' of u.
Nestedness and leastness now give R_(v,h,u')=R_(v,h), as required.

## Scope and integrality

The lifting argument selects a finite ordinary exponent for each
prescribed finite tail. The formulas then construct one ordinary
positive source which realizes that entire tail. Sources may differ
for different tails; taking a binary limit of the selected exponents
does not construct a positive source with an infinite unpaid packet.

An analogous least-source statistic stabilizes on the source of an
actual positive control cycle once its binary modulus exceeds that
source. Thus source monotonicity alone cannot exclude such cycles.
The theorem is an obstruction to a uniform payment for the displayed
3n+1 language, not a termination criterion and not an assertion that
the control cycles have that restricted language.
