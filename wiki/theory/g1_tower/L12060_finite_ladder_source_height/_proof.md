---
name: theory/g1_tower/L12060_finite_ladder_source_height/_proof
desc: "Author proof of a finite arithmetic ladder of odd-run lengths forces an explicit lower bound on its starting integer, independently of every later run."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12060_finite_ladder_source_height/_proof

***

Let u=2/3, sigma_l=sum_(h<=l) r_h and c_l=2^(l+sigma_l)/3^sigma_l.
If X+1=2^r_0 m_0 and m_l is the odd bank at the start of run l, direct composition gives

    2^(J+sigma_J)m_J
      =3^sigma_(J-1)(X+1)
       +sum_(l<J)2^(l+sigma_l)3^(sigma_(J-1)-sigma_l).

Since J+sigma_J tends to infinity, division by 3^sigma_(J-1) gives
Psi=sum_(l>=0)c_l=-(X+1) in Q_2. Each ordinary positive orbit has infinitely
many even steps: an infinite consecutive odd run would require its positive
integer x+1 to have arbitrarily large binary valuation.

## Integer approximant and its full price

Put q=u^kappa, z=2u^(d+kappa), and define

    P(T)=product_(j=m+1..m+n)(1-q^(-j)T),
    beta_k=2^(Cn)[T^k]P(T) z^(-k)q^(-k(k-1)/2),  0<=k<=n.

The term using the largest k root indices uniquely minimizes the binary
valuation of beta_k. The term using the smallest k indices uniquely
minimizes its ternary valuation. Explicitly,

    v2(beta_k)=C(n-k),
    v3(beta_k)=k[d+kappa(m+k+1)].

All terms are integers, since their binary exponent is at least C(n-k).
The end coefficients have absolute values 2^(Cn) and 3^(n A0), hence
gcd(beta_0,...,beta_n)=1. Every term in beta_k has absolute value at most
2^[C(n-k)]3^(A0 k). Consequently

    sum_k |beta_k| <= (2^C+3^A0)^n <= 2^n 3^(n A0).

Here A0>=5, so 2^C<=3^A0.

Let S_t=sum_(l<=t)c_l, B=sum beta_k and A=sum beta_k S_(k+m).
The minimum ternary valuation among beta_k c_l with l<=k+m is
-sigma_m+kappa*k(k+1)/2. Its global minimum occurs uniquely at k=0,l=m.
Thus A has exact denominator D=3^sigma_m; no later ternary denominator
has been silently charged or discarded. Also B is odd, since beta_n is
odd and every other beta_k is even. The full gcd g=gcd(DA,DB) is odd.

On the finite ladder, all partial sums used in A are bounded by the
positive real sum of the infinite exact ladder. That sum is less than 1:
c_0<=8/27 and c_(l+1)/c_l<=32/81, so it is at most 24/49.
It follows that

    max(|DA|,|DB|) <= 3^sigma_m sum |beta_k|
                      <= 2^n 3^(sigma_m+n A0) = 2^H_up.

Dividing the one full gcd can only improve this height.

## Nonzero remainder certified by the finite piece

For L in the required finite range, direct substitution gives

    sum_k beta_k c_(k+L)
      =2^(Cn)c_L product_(j=m+1..m+n)(1-q^(L-j)).

It vanishes for L=m+1,...,m+n. At L0=m+n+1 every product factor
is a 2-adic unit, so the first nonzero term has exact valuation

    V=Cn+L0+(L0+1)d+kappa*L0(L0+1)/2.

No unspecified continuation cancels it. For k<n, the first term after
L0 has index k+L0+1 within the prescribed piece and valuation larger
than V by C+kappa(k+1)(k+2)/2. For k=n, the last known term, at index
n+L0, already has valuation V+kappa*n(n+1)/2. Every subsequent c_l has
strictly increasing binary valuation, even when every future r_l is zero.
Therefore all terms remaining after the leading convolution have valuation
strictly greater than V.

The exact identity

    B Psi-A=sum_(L>m+n)sum_k beta_k c_(k+L)

has nonzero right side of valuation V. After multiplying by D and
dividing by g, its left side is a nonzero ordinary integer of valuation V.
Its absolute value is at most 2^H_up(X+2)<=2^(H_up+1)(X+1).
The integer norm inequality proves log2(X+1)>=V-H_up-1.

## Explicit quadratic lower bound

Use a<8/5, which is the exact inequality 3^5<2^8, and write
m=3n/5-theta with 0<=theta<1. In V-H_up with a replaced by 8/5,
the coefficient of kappa is

    -3m^2/10+2mn/5-n^2/10+7m/10+9n/10+1
       >= 4n^2/125+32n/25.

The coefficient of d is at least n/25+2/5, and the remaining term
m+n+1 is at least 8n/5. This gives the stated rational lower bound.

## Scope and controls

If the piece starts at a later anchor with X+1=2^d m_i, the paid left
side is d+log2 m_i. It is not the logarithm of an earlier original bank.
An application to L527 still needs a theorem forcing sufficiently long
pieces relative to this starting height, or a paid way to combine pieces.
The argument uses a nonzero integer norm after substituting one positive X;
formal 2-adic realizers do not supply that inequality. Its real positive
sum estimate and its numerical ternary balance are explicit. No signed
or multiplier-five conclusion is obtained by replacing 3 without redoing
those steps.
