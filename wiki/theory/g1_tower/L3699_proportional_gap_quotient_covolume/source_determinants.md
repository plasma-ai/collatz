---
name: theory/g1_tower/L3699_proportional_gap_quotient_covolume/source_determinants
desc: Exact finite source determinants, left extensions and local unit identities.
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# theory/g1_tower/L3699_proportional_gap_quotient_covolume/source_determinants

***

## General finite source determinant

Work in F=Q(t), t^20=2. Keep a=3 or 5, q=t^26/a,
z0=t^295/a^11, z1=t^275/a^10 and beta=z1/z0=a/2.
The algebraic identities below also hold with generic nonzero q,z0,z1 when
their displayed denominators and determinants do not vanish.

Take integers M_s>=m_s, s=0,1, put N=sum_s(M_s-m_s), and require
min(m0,m1)>=N+2. Define

```
H(v)=product_(s=0,1; K=m_s+1..M_s)(v-q^-K/z_s),
T(sum f_i v^i)(z)=sum f_i q^[-i(i+1)/2] z^i.
```

The three-source row of a polynomial P is

```
F(P)=(T(P)(1), [T(P)(z)Theta(z0 z)]_(<=m0)(1),
                   [T(P)(z)Theta(z1 z)]_(<=m1)(1)).
```

Only finite truncations occur in F. Let J(H;m0,m1) be the determinant
with rows F(H), F(vH), F(v^2H), in that order. Set

```
u_s=q^-m_s/z_s,
w_s=q^[-(M_s+1)]/z_s,
E_-(v)=(v-u0)(v-u1), E_+(v)=(v-w0)(v-w1).
```

Then

```
J(H;m0,m1)
 = J(1;m0,m1) q^[-N(N+5)/2]
     product_(s=0,1; K=m_s+1..M_s)
       (q^-K/z_s-u0)(q^-K/z_s-u1),                    (DET)

J(1;m0,m1)
 = q^[binom(m0-1,2)+binom(m1-1,2)-4]
     z0^(m0-1) z1^(m1-1)
     (q^(m0-1)z0-q^(m1-1)z1).                        (BASE)
```

Proof of the recurrence, including its boundary conditions. Put V=H E_-.
Its two root strings run from m_s through M_s. Therefore

```
V(qv)=q^(N+2) H(v) E_+(v).
```

The transform of V-qv V(qv) is (1-z)T(V). Evaluation at 1 annihilates
its first source. Its degree-m_s truncated product with Theta(z_s z),
evaluated at 1, is the degree-m_s coefficient of T(V)Theta(z_s z).
Because m_s>=N+2=deg V, the coefficient identity from L3663 applies;
V(u_s)=0 makes this coefficient zero. Thus

```
F(H [E_- -q^(N+3) vE_+])=0.                          (NULL)
```

Let P(v)=vE_+(v)-q^[-(N+3)]E_-(v), a monic cubic. Reduction modulo P
is valid for the three polynomials (v-w_s), v(v-w_s), v^2(v-w_s),
since only the one cubic relation (NULL) is used. Multiplication by
v-w_s on the basis 1,v,v^2 has determinant

```
-P(w_s)=q^[-(N+3)]E_-(w_s).
```

Adding the next root in either source string therefore multiplies J
by this factor. Starting from H=1 and adding all N roots proves (DET),
because sum_(j=0..N-1)(j+3)=N(N+5)/2. At H=1 the three transform
coefficients are 1,q^-1,q^-3. Subtracting consecutive truncated sums
leaves their last two terms, giving (BASE). This is an identity of
finite field elements, not an identification of real and dyadic theta
values.

There is also a useful left-extension identity. Add the root u_s to H
and lower m_s by one, retaining the displayed degree condition. The
extra cutoff coefficient is zero because u_s is a root. The same
multiplier determinant gives

```
J(H(v-u_s); m_s-1,m_(1-s))/J(H;m0,m1)
     = -u_s (u_s-w0)(u_s-w1).                        (LEFT)
```

This formula is useful for analyzing a common string of colliding roots;
the residual-module proof uses it to remove a formal collision.

## Consecutive asymmetric windows

For the raw rows f_delta=(A_delta,B0_delta,B1_delta) of L3693, put
M=m+h and consider delta=d,d+1,d+2. Their common root product has
cutoffs m0=m-d and m1=m+d+2, and endpoints M0=M1=M. Its degree is
2h-2. Define

```
u=q^[-(m-d)]/z0,
v1=q^[-(m+d+1)]/z1,
v2=q^[-(m+d+2)]/z1.
```

The three remaining quadratic factors are

```
(v-v1)(v-v2), (v-u)(v-v2), (v-qu)(v-u).
```

Their coefficient determinant, in increasing powers of v, is
-(v1-u)(v2-u)(v2-qu). Consequently

```
det(f_d,f_(d+1),f_(d+2))
 = -J(H_common;m-d,m+d+2) (v1-u)(v2-u)(v2-qu).        (ADJ)
```

Multiply by S_d S_(d+1) S_(d+2) for the safe rows. Thus every adjacent
source determinant is a monomial times O(h) explicit binomials with
exponents O(h), uniformly for m=O(h) and |d|<=h-2. No theta coefficient
or unfactored large determinant remains in this formula.

The exact evidence compares thirty finite identities, including unequal
cutoffs and endpoints, for a=3 and 5. Three factor-by-factor norm evaluations
are also compared with the direct degree-twenty field norm.

## The 7-primary loss is only linear

For a=3 or 5, q,z0,z1 and every safe scalar are units at all primes
above 7. The order Z[t] is maximal and unramified there, since the
discriminant has only 2 and 5 as prime factors. We claim

```
v7 |Norm det(S_d f_d,S_(d+1)f_(d+1),S_(d+2)f_(d+2))|=O(h)     (SEVEN)
```

on the displayed macroscopic sequence, and uniformly in its allowed
adjacent triples. The constants can depend on a, which remains fixed.

Here is a direct valuation argument; no assertion that every individual
mixed factor has O(log h) valuation is needed. In a fixed completion above
7, let ell be the residue order of q. Since q is not a root of unity,
ordinary unramified odd-prime LTE gives

```
v(q^k-1)=0 if ell does not divide k,
v(q^k-1)=v(q^ell-1)+v7(k/ell) otherwise.
```

Consider a nonzero binomial sequence F_n=1-c q^n over a consecutive
interval of O(h) integers, with |n|=O(h) and fixed monomial c (the
needed c are 1,beta,beta^-1, with harmless fixed index shifts). Choose
n* where v(F_n) is largest. For every other n,

```
v(F_n) <= v(F_n-q^(n-n*)F_n*) = v(1-q^(n-n*)).
```

The sum of the right side is O(h), by the factorial valuation bound.
The one maximum is also O(h): clearing the 2a denominators of F_n*
gives a nonzero algebraic integer of norm at most exp(O(h)). The pure
sequence omits n=0; all actual factors in (DET)/(ADJ) are nonzero.
Each binomial factor of (ADJ), after extracting 2a-unit monomials, is
one of a bounded number of these sequences or isolated factors.
Summing over the fixed set of primes above 7 proves (SEVEN).

Let I be the full source determinant ideal, and J any proposed ideal
generated by a subset of source minors that includes an adjacent triple.
At 7, the exponent of [I:J] is at most that of the displayed nonzero
adjacent determinant. Thus the omitted 7-primary index is exp(O(h)),
regardless of whether equality after inverting 7 has been proved. This
closes the subquadratic 7-cost part of the gluing question. It supplies
neither equality at the other primes nor ordinary gluing coefficients.

First-test values for the first adjacent triple, at a=3, are
v7(Norm Delta)=28,46,114,178,226,296,616 for
h=6,12,24,36,48,60,120. These illustrate (SEVEN); the argument above,
not the table, proves it.

## Local Bezout inverses can avoid 7 at a=3

Write F_n=1-beta q^n and finite Laurent sums
A_n=(q^n-1)/(q-1), B_n=(q^(2n)-1)/(q^2-1). Direct expansion gives

```
J1_n=(1+beta q A_n)F_n-beta A_n F_(n+1)=1-beta,
J2_n=(1+beta q^n+beta^2 q^2 B_n)F_n-beta^2 B_n F_(n+2)=1-beta^2.
```

Let E2_n be L3696's combination equal to 1-t^12, and
S12=sum_(j=0..4)t^(12j); then S12 E2_n=-7. At a=3,

```
-2 J1_n=1,
-12 J2_n+2 S12 E2_n=1.                              (UNITS)
```

Thus both (F_n,F_(n+1)) and (F_n,F_(n+2)) are the unit ideal in
O[1/(2a)] at a=3, with O(|n|+1) logarithmic coefficient height. The
2a denominators still must be paid in integer lifts.

For a=5, the adjacent ideal is also a unit ideal: with L3696's
E1_n=1-t^6 and S6=sum_(j=0..9)t^(6j),
-10 J1_n+2 S6 E1_n=1. The next-nearest assertion is false for a=5:
modulo 7, the map t->3 has t^20=2, beta=6 and q=6. Both F_1 and F_3
vanish. This is a literal residue-field obstruction to a unit identity.

These local facts do not turn the endpoint minor ideal into the full
ideal. The existing h36 index49 counterexample still applies. In
particular, locating the global defect solely in a shared divisor of
these local pairs is unjustified.


These are auxiliary lemmas for
[[theory/g1_tower/L3699_proportional_gap_quotient_covolume/_index|L3699's covolume theorem]].
The local identities supplement
[[theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_index|L3696's scalar-seven identities]];
they do not prove an ordinary inverse-coefficient bound.
