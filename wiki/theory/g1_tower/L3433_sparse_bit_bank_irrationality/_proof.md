---
name: theory/g1_tower/L3433_sparse_bit_bank_irrationality/_proof
desc: |
  General Gaussian cancellation, exact finite-change transport, and a
  quadratic precision gain at support gaps of ratio at least 21/8.
tags: []
sources: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:40:00Z
---

# theory/g1_tower/L3433_sparse_bit_bank_irrationality/_proof

***

Write h=2/3, q=h^4, z=2^10/3^9, and alpha=log2 3. Set
B_j=sum_(i=1..j)b_i. The exact clocks give

    T_j=2j^2+8j+B_j,   S_(j+1)-5=2j^2+7j+B_j.

Thus the normalized bank is

    f_b=-3^5 rho=sum_(j>=0)c_j h^B_j,
    c_j=q^(j(j-1)/2)z^j=2^(2j^2+8j)/3^(2j^2+7j).

Both its dyadic series and its positive real series converge. These are
different evaluations; no identification between their values is used.

## Variable affine windows

For integers m>=n+1 and n>=1, let G_(n,j)(q) be the Gaussian polynomial
defined in the proof of
[[theory/g1_tower/L3432_affine_depth_bank_irrationality/_proof|L3432]]. Put

    Q_(m,n)(x)=sum_(j=0..n)(-1)^j q^((m-1)j)G_(n,j)(q)x^j,
    P_(m,n)(x)=[Q_(m,n)(x)f_q(x)]_(degree<m).

The same finite product identity gives, for k>=n,

    [x^k](Q_(m,n)f_q)
       =q^(k(k-1)/2) product_(a=m..m+n-1)(1-q^(a-k)).

Consequently coefficients m,...,m+n-1 vanish. The first error term
after evaluation at z has index m+n. Its dyadic valuation, and that
of the entire nonzero remainder, is

    E=2m^2+4mn+8m+6n.

Indeed the kth remainder term has valuation

    4[k(k-1)/2-nk+nm+n(n-1)/2]+10k,

whose difference at consecutive k>=m+n is 4(k-n)+10>0.

The integer

    J=2(m^2+n^2-m+n)+5(m-1)

clears all denominators in both evaluations:

    a*=3^J P_(m,n)(z),   b*=3^J Q_(m,n)(z).

To check J, the contribution to coefficient k of P from column j has
q-degree at most j(m+n-1-j)+(k-j)(k-j-1)/2. The total exponent of
3 in its evaluated denominator is maximized uniquely at k=m-1,j=n,
including the unique highest monomial of the Gaussian polynomial. Its
value is J. This also shows v3(a*)=0. For Q the unique maximum is j=n,
with denominator exponent 4mn+5n. If t=m-n, therefore

    v3(b*)=J-4mn-5n=2t(t-1)+5(t-1)=:v.

Both a* and b* are odd. In particular
v2(b*f_0-a*)=E, where f_0=f_q(z) in Q_2.

There is a uniform real bound for these evaluations. Since q,z<1/4,
nq^n<=q and m>=n+1,

    C_Q=(1+q^(m-1)z)^n <= 1/(1-qz)<4/3,
    |Q_(m,n)(z)|<=C_Q,
    |P_(m,n)(z)|<=C_Q f_0(real),   f_0(real)<=1/(1-z)<4/3.

Here the first inequality follows by bounding the binomial expansion
by the geometric series with ratio nq^(m-1)z. Thus
C_Q f_0(real)<2. This bound is independent of m,n.

## Exact transport across finitely many changed bits

Let p be a support element, let k be the number of support elements at
most p, and truncate the bits after p. Its normalized bank is

    f_trunc=h^k f_0+r,
    r=sum_(0<=j<p)(h^B_j-h^k)c_j.

This is exact: all terms at j>=p have B_j=k. Moreover

    0<=r<=(1-h^k) f_0(real),
    v3(r)=-[2p(p-1)+5(p-1)+k]=:-R.

For the valuation, the last term j=p-1 has h-exponent B_j=k-1
and exact denominator exponent R. Every earlier term has a smaller
denominator exponent; its coefficient numerator is nonzero modulo 3.
There is no cancellation at the largest denominator.

If p' is the next support element, f_b-f_trunc begins with
c_(p')h^k(h-1). Hence

    v2(f_b-f_trunc)=T^0_(p')+k,   T^0_j=2j^2+8j.

Every later term has strictly larger valuation. With

    lambda=max(k,R-v),
    A=3^lambda(h^k a*+b*r),   B=3^lambda b*,

both A and B are integers and

    B f_b-A
       =3^lambda h^k(b*f_0-a*)+3^lambda b*(f_b-f_trunc).

If E differs from T^0_(p'), the error is nonzero with exact valuation
min(E,T^0_(p'))+k. The ordinary size satisfies

    max(|A|,|B|)<2*3^(J+lambda),

by the uniform bounds and the displayed bound on r. No primitive-content
lower bound is needed. The value of lambda is a valid clearing exponent;
when p=t, ternary cancellation can make the least clearing exponent
smaller. It must not be used as a necessary height cost.

## Sparse support supplies a quadratic gain

Choose consecutive support elements p,p' with p'/p>=21/8, and put

    n=floor(7p/8),   m=p+n.

For sufficiently large p these meet m>=n+1,n>=1. Now t=p, R=v+k,
so lambda=k is valid. Since k<=p,

    E=(435/32)p^2+O(p),
    J=(274/32)p^2+O(p),
    T^0_(p') >= (441/32)p^2+21p.

Thus T^0_(p')>E for all sufficiently large chosen p, and the error
has exact finite valuation E+k. Also

    E+k-alpha(J+k)
      =[(435-274 alpha)/32]p^2+O(p) -> +infinity,

because 2^435>3^274. This strict integer inequality gives the positive
quadratic coefficient. The linear term absorbs all k<=p and the floor
in n.

If the dyadic f_b were one rational a/b with integers a,b and b>0,
the nonzero integer aB-bA would have valuation E+k+v2(b), while

    |aB-bA| < 2(|a|+b)3^(J+k).

The preceding quadratic gain makes this smaller than
2^(E+k+v2(b)) along the infinitely many chosen pairs, a contradiction.
Therefore f_b and rho are irrational.

## Scope and controls

All transport uses the same original normalized bank. Finite positive
realizers are never substituted for it. Finite support also gives
irrationality, directly from the exact rational affine transport and
L3432. No converse support-gap statement is proved.

Constant-depth cyclic controls do not satisfy the slope-four hypothesis.
For multiplier 5, the required comparison becomes 2^435>5^274, which
is false. The argument makes no conclusion about that control map.
The exact seed-seven fixture Delta(s)=9(s-7)/4096 is unaffected.
