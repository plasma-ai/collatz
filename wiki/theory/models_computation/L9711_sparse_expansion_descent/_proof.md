---
name: theory/models_computation/L9711_sparse_expansion_descent/_proof
title: "Proof of L9711"
desc: "Sparse expansion-run descent."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:30:00Z
---

# Proof of L9711

***

Set $A=12$, $P=A^7 123$, $Q=A^8 123=AP$ and

$$
a=\frac{129140163}{134217728},\quad b=\frac pq=\frac{1162261467}{1073741824},
\quad c=\frac{410819791}{5077565},\quad C=\frac{4375307684}{5077565}.
$$

The types are $(17,27)$ and $(19,30)$. In $u=x-c$ coordinates,
P sends $u$ to $au$ and Q sends it to $bu+d$, where
$d=F_Q(c)-c>0$. Direct arithmetic gives $0<a<1<b$ and $ab>1$.
Pure Q has no positive fixed point; pure P fixes the noninteger c.
Thus an ordinary source uses both. Every mixed positive cycle has all
cuts above c: below c both maps increase, and neither crosses back
from above c. Consequently all centered cuts are positive.

## Every source production

At a B=123 input z the largest production is $(9z+5)/2$ and its
ending cut is $y=(27z+23)/64$. Thus this peak is
$T(y)=(32y-4)/3$. The preceding A cuts increase; the other B
productions are smaller. More explicitly, expanding every affine
production of P and Q gives a slope at most that of $T(F_P(x))$
or $T(F_Q(x))$, respectively, and a nonnegative difference at c.
One production attains each bound. This finite coefficient check is
reconstructed in `sparse.py` in the linked evidence.
If U is the largest centered macro cut, then
$M=C+(32/3)U$; U follows Q and precedes P.

## Arbitrary grouping and split

For $h\geq2$, $1\leq i<h$, write $r=h-i$ and

$$
K_j=\frac{p^j-q^j}{p-q},\quad
\tau=\frac{q^iK_r}{K_h},\quad
\lambda=1+\frac{1-a}{a}\tau,\quad \mu=a\lambda,
\quad H(x)=\lambda(x-c)+c.
$$

Here $0<\tau<1$, so $a<\mu<1$. Leave P unchanged and replace
$Q^h$ by $S=Q^iPQ^{r-1}A$. Since $Q=AP$, S and $Q^h$
have the same type $(19h,30h)$. P commutes with H.

Put $D_j=d(b^j-1)/(b-1)$. Appending P to S gives $Q^iPQ^r$.
The translations of $Q^hP$ and $Q^iPQ^r$ in centered coordinates
are $aD_h$ and $ab^rD_i+D_r$. Since
$D_h=b^rD_i+D_r$ and $D_r/D_h=\tau$, their ratio is $\lambda$.
Equal slopes and cancellation of the appended P give
$F_SH=HF_{Q^h}$. Every allowed cyclic grouping therefore closes.

## Complete height for every run length

At an input $u_0>0$, let $U_0=b^hu_0+D_h$ be the source endpoint.
The two Q-run endpoints in the extended target $Q^iPQ^r$ from H are

$$
z_1=b^i\lambda u_0+D_i,\qquad z_2=\mu U_0.
$$

Their difference is

$$
z_2-z_1=\lambda b^i(ab^r-1)u_0+(ab^r-1)D_i+D_r>0,
$$

because $r\geq1$ and $ab>1$. Q increases positive centered cuts;
P decreases them without crossing zero. The source envelope applies
to every target P/Q macro in the extension and hence to its actual
prefix S. Every production is at most $C+(32/3)\mu U_0$.
A neutral P starting at u has maximum $C+(32/3)\mu u$.
The neutral P immediately after U attains the common global bound, so

$$
M'=C+\mu(M-C)<M.
$$

## Integral recovery

For coprime p,q, the elementary Euclidean identity
$\gcd(K_h,K_r)=K_{\gcd(h,r)}$ follows by subtracting
$p^{h-r}K_r$ from $K_h$ and using $\gcd(K_j,pq)=1$.
Thus the coefficients of

$$
H(x)=x+\frac{q^iK_r(5077565x-410819791)}{3^{17}K_h}
$$

have denominator dividing $3^{17}J$, where
$J=K_h/K_{\gcd(h,i)}$. At one ordinary source cut, target closure
also makes the target denominator divide $D=2^E-3^n$.
Since $\gcd(D,6)=1$, the stated $\gcd(D,J)=1$ makes that cut
integral. It is positive because $H(x)>c>0$.

Starting from this integral closed cut, a later cut has denominator
dividing a power of two by the forward equations and a power of three
by solving the rest of the cycle backwards. It is therefore integral.
Each equation $3y_j+1=2^{e_j}y_{j+1}$ forces $y_j$ odd; the next
label is odd as well, so the valuation is exactly $e_j$. All phases
are positive because all target letters preserve positivity.
For a nonterminal ordinary source every label exceeds one and
$2^E=\prod_j(3+1/x_j)<4^n$. The unchanged type excludes a terminal
target. This proves all obligations simultaneously under the gate.

The rational fixture $Q^2P^{12}Q^2P^5Q^8P^{19}$ has type
$(840,1332)$ and $\gcd(D,13\cdot17\cdot73)=13\cdot17\cdot73$
but $\gcd(D,K_2)=1$. Its source is locally integral at those old
gate primes, whereas the older cut maps introduce them. The new
map is denominator-faithful and strictly decreases every complete maximum.
The fixture demonstrates a repair of those gates on a different language;
it does not establish ordinary source existence or universal parsing.


[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|Executable evidence]] reconstructs the finite exact calculations used here.
