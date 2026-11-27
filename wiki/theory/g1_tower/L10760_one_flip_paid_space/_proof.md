---
name: theory/g1_tower/L10760_one_flip_paid_space/_proof
desc: Exact prefix counts and successive minima give a positive conditional margin without discarding the integer bank root.
tags: []
sources: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:20:00Z
---

# theory/g1_tower/L10760_one_flip_paid_space/_proof

***

## Full prefix and integral image

For the chart Y=(a-2)x+eta, odd and even shortcut steps are
Y->aY/2 and Y->(Y+eta)/2. A block B(d,g)=O^d E O E^g has
odd count d+1, length d+g+2 and integral intercept
eta 2^d[a+4(2^g-1)]. If a prefix has odd count m, length s and
intercept A_s, its image satisfies 2^sY_s=a^mY+A_s.
The exact prefix preceding stage k is

    T=4^k-1, d=k+8,
    m=((6k+46)4^k+197)/9-k^2-17k,
    s=m+(7*4^k+26)/3-7k.                              (1)

These are obtained from the initial (m,s)=(27,38), adding
2(j+9)(4^j-1) odd steps and 7(4^j-1) even steps for j<k.
Put u=a^(d+1), z=2^(d+4)/u, w=2z^2,
Sigma=(2a+40)+(3a+52)z and Xi=(4-a)z-16.
The source of either pair of gaps is eta*z*(Sigma+Xi*epsilon)/32.
Summing a stage therefore gives
eta*z*[Sigma*(1-w^T)/(1-w)+Xi*G(w)]/32.

For QG-R=0 mod X^T the full original-bank form is

    L(Y)=(a^mY+A_s)Q(w)(1-w)
          +eta 2^s z[ Sigma Q(w)+Xi(1-w)R(w)]/32.      (2)

Multiplication by 32u^(2n+2) makes both coefficients integral.
On the complete compatible source the cleared value has valuation
at least E_0=s+T(2d+9)+d+4. Contact gives the X^T factor; every
later source term has at least this valuation. No prefix term is omitted.

For a=3 or5, eta=+1 or-1 and these depths and gaps, the normalized
block multiplier and absolute intercept are at most1/2. Thus
2^s<=a^m and |A_s|<=a^m. Also z<1/4, w<1/8, |Sigma|<67 and
|Xi|<17. The coefficient norm after clearing (2) is at most

    128 a^m u^(2n+2)(||Q||_1+||R||_1).               (3)

These safe inequalities include the initial prefix. If q is the
Q coefficient vector, convolution gives
||Q||_1+||R||_1<=(n+1)^(3/2)||q||_2.

## Geometry and the missing root input

By [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758]], the contact matrix A has
rank rho=T-n and its saturated kernel K has rank kappa=2b+2.
Its exact covolume is sqrt(det(AA^t))/d_rho(A), with the complete
maximal-minor gcd, hence at most (n+1)^(rho/2). Minkowski's second
theorem, the unit ball containing a cube of volume(2/sqrt(kappa))^kappa,
and every nonzero integer vector having length at least1 give

    log2 lambda_j <=
      [(rho/2)log2(n+1)+(kappa/2)log2 kappa]/(kappa-j+1). (4)

Choose j independent integer vectors of lengths at most lambda_j.
Equations (2)-(4) give each nonzero primitive form the lower margin

    E_0-[m+(2n+2)(d+1)]log2 a-7
       -(3/2)log2(n+1)-log2 lambda_j.                 (5)

A zero coefficient form is not an irrationality witness. Dividing
a nonzero form by its COMPLETE coefficient gcd g changes guaranteed
valuation minus log norm by log2(g)-v2(g), the log of its odd part.
It cannot worsen (5). No formal divisor is identified with g.

For b=2k+21 and j=kappa-20 the numerator in (4) is
(1/2)kT+o(kT), with denominator21. The leading coefficient in
(5) before the lattice term is c_a=(8-5log2 a)/3. The exact
inequality 3^200<2^317 proves c_3>1/40, so c_3-1/42>1/840.
The leading five-map coefficient is negative, since 5^5>2^8.

[[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759 bounds the common residual F by degree20]].
If F(w)!=0, two selected pairs have nonzero cross at w. The
linear map from (Q(w),R(w)) to the two coefficients in (2) has
nonzero determinant: its factors include a^m, eta, z, Xi and
(1-w)^2. Thus the two forms cannot both vanish at any one bank.
For a fixed rational bank, multiplying its denominator gives a
nonzero integer for at least one form. Bound (5) tends to infinity,
contradicting the integer's real absolute-value upper bound. This
proves the conditional irrationality assertion, not its root premise.

The same proof tolerates at most20 exact root repairs if their total
degree cost is o(T) and total logarithmic relation cost is o(kT).
L10759 bounds the coefficient norm after each division. An increase
of e-1 in grade additionally costs 2(e-1)(d+1)log2 a in (3).
The stated costs are o(kT), leaving the positive leading margin.

These are coefficient-independent forms on one original bank. Their
integer values are always Q-dependent; no second rational auxiliary
bank or independent pair of integer values is assumed. Both offset
signs transport the algebra. The finite cyclic controls retain the
admissible root Delta(s)=9(s-7)/4096 at s7,M1,Y8. Constant-depth
character stages do not supply the missing arbitrary-H1 construction.
