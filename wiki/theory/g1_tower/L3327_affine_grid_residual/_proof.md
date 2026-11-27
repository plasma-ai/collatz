---
name: theory/g1_tower/L3327_affine_grid_residual/_proof
desc: |
  Unique antidiagonal terms survive both the determinant and the least cofactor.
tags: []
sources: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:20:00Z
---

# theory/g1_tower/L3327_affine_grid_residual/_proof

***

The X-coefficient matrix of D is the all-ones matrix, of rank one.
Multilinearity shows that D=A X+B. At X=S its (a,b) entry is
S-S_(a+Lb), whose first omitted term has exact valuation
t_(a+Lb); every subsequent term has larger valuation.

For j>=0,

    t_(j+1)-t_j=1+d_(j+1)=8+j+tau(j+1).

Increasing j by a column spacing L changes this increment by at
least L-1>0. Summing increments therefore proves strict Monge
inequalities for the cost array t_(a+Lb). An exchange of any
ascending pair of matched columns decreases total cost strictly.
The antidiagonal is the unique least assignment. Its leading
coefficient is a dyadic unit, so it cannot cancel. Hence

    v2(D(S))=sum_(a=0..n-1)t_(a+L(n-1-a))=R.

Differentiate the determinant in X and then evaluate at S. The
derivative is the signed sum of all cofactors. Every cofactor again
has a unique least antidiagonal assignment. The cofactor omitting
the last row and last column is the unique least one: for any other
omission the sorted surviving row or column list is coordinatewise
larger, and at least one coordinate increases strictly. Since t is
strictly increasing, its assignment cost strictly increases.
It follows that

    v2(A)=sum_(a=0..n-2)t_(a+L(n-2-a))=C.

In fact R-C>7 for n>=2. In the first n-1 terms of R the indices
are those of C plus L; the last term is t_(n-1)>=t_1>7.
All added differences are positive. Since S is odd and R>C,
the identity D(S)=A S+B gives v2(B)=C.

All coefficient denominators are odd powers of three. Clearing
them changes no binary valuation. Dividing the full integer gcd
therefore removes exactly C powers of two, including whatever odd
content is present. Write the primitive polynomial as P=a X+b.
Then a,b are odd and coprime, and v2(P(S))=R-C.

The first nonconstant term of S is 2^7/3^6 and later terms have
larger valuation, so v2(S-1)=7. As R-C>7,

    v2(a+b)=v2(P(S)-a(S-1))=7.

Thus P(1-128M)=-128a M+(a+b) has binary content exactly 2^7.
No odd prime divides both coefficients, because any such prime
would divide a and b. This proves the complete content statement
and the primitive value order R-C-7 at rho.

The nonzero leading terms prove actual nonvanishing at the compatible
dyadic bank. They do not prove that the bank is an ordinary integer,
or bound the ordinary coefficient norm. The sign reversal transports
rho to -rho and preserves these valuations; no cyclic root is removed.
