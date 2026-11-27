---
name: theory/g1_tower/L3584_signed_binary_energy_transport/_proof
desc: The window-count subtraction bound, finite high-price envelope, and exact signed stretch inequality.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g1_tower/L3584_signed_binary_energy_transport/_proof

***

The argument is elementary and author-recorded. Put E_s(0)=0. For z>0,
E_s(z) counts all occurrences of the word consisting of s+1 ones in the
finite binary expansion of z. Leading zero padding does not change it.

## The binary subtraction estimate

For z>=1, decrement turns trailing zeros into ones and shortens one
existing one-run by one. Therefore E_s(z-1)>=E_s(z)-1.

For z>=b>=1 put ell=bit_length(b). Split z above its ell low bits.
Subtracting b changes the upper quotient either not at all or by a
single decrement. In the original z, at most ell all-one windows start
below the cut. All other windows lie in the upper quotient, whose energy
decreases by at most one. Counting the nonnegative remaining lower windows
after subtraction gives

```text
E_s(z-b) >= E_s(z)-bit_length(b)-1.                    (1)
```

If the upper quotient is zero, a borrow cannot occur since z>=b. This
covers that endpoint without assigning a binary expansion to a negative
integer.

For positive odd u and k>=0, the upper part u-1 is even. Thus its bottom
zero separates its one-runs from the k low ones in 2^k u-1, giving

```text
E_s(2^k u-1) = (k-s)_+ + E_s(u-1).                   (2)
```

Finally E_s(z)<=log2(z+1): for z>0 of bit length ell, s>=1 gives
E_s(z)<=ell-1<=log2(z+1), and z=0 is immediate.

## High-price finiteness and the bridge

Write alpha=log2(3). For a positive odd M,

```text
E_s(3^a M-1)-lambda*a <= log2(M)-(lambda-alpha)a.
```

Since lambda=p+beta>alpha, the right side tends to minus infinity.
The maximum is finite and is attained among finitely many exponents.
This proves nothing about Phi_p when p<alpha.

Put k=G+d. At every integer a>=0 apply (1) to
z=2^k 3^a m-1 and b=3^a A. The exact assumed identity gives
z-b=3^(a+o)B0-1>=0. Formula (2) and
bit_length(3^a A)<=alpha*a+log2(A)+1 imply

```text
E_s(3^(a+o)B0-1)-p(a+o)
 >= (k-s)_+ + E_s(3^a m-1)-(p+alpha)a
       -log2(A)-po-2
 >= (k-s)_+ + E_s(3^a m-1)-lambda*a
       -log2(A)-po-2.
```

Taking the supremum on the right and bounding every left term by
Phi_p(B0) gives the first assertion. The source supremum may be infinite;
no subtraction of infinities has been used. Since d>=s and G>=0,
(k-s)_+=G+d-s.

## The signed residual

When Phi_p(B0) and Phi_p(B1) are finite, the definition of B1 gives

```text
Phi_p(B1)-pd = sup_(b>=d) [E_s(3^b m-1)-pb].          (3)
```

Hence R is the displayed signed tail spread. Subtract the first assertion
from Phi_p(B1)=pd+Phi_lambda(m)+R, obtaining

```text
Phi_p(B1)-Phi_p(B0)
 <= -(1-p)d-G+log2(A)+po+s+2+R
 <= -(1-p)d+(alpha-1+p)o+s+2+R.
```

The last inequality is precisely the assumed toll estimate. In particular
the price increase beta, the exponent shift d, and the whole stretch cost
have all been retained. No sign or upper bound for R is asserted.
