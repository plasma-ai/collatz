---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/width
desc: |
  An exact four-state assignment divisor and full prefix cancellation
  give a negative sufficient coefficient-volume price estimate.
tags: []
sources: []
created: 2026-10-28T16:36:45Z
updated: 2026-10-28T16:36:45Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/width

**Standing.** The divisor and sufficient bound below have an
author-recorded argument. They do not bound the optimum image price
from below. The coefficient minimum may have zero evaluated image.

For q=2/3 and tau(j)=s_2(j) modulo two set

\[
e_k^0=k(k+1)/2-\sum_{j<k}\tau(j),\qquad e_k^1=k^2-e_k^0.
\]

Both sequences start at zero and are increasing and convex. Let
f,b belong to {0,1}, N=h+r and 0<=r<h. For integral polynomials
A=sum a_j z^j, B=sum b_j z^j of degree at most N impose

\[
\begin{aligned}
b_n-\tfrac12\sum_{j<n}a_j q^{e_{n-j}^f}&=0 &&(0\le n<h),\\
b_n+\tfrac12\sum_{j\ge n}a_j q^{e_{j-n}^b}&=0 &&(N-h<n\le N).
\end{aligned}
\]

These are the four normal contact states. Clear each equation by
2*3^E, where E=e_n^f on the forward side and E=e_(N-n)^b on the
backward side, and divide the row's integer gcd. That gcd has no factor
three: the extreme A coefficient is a power of two, except for the
trivial forward constant equation, whose primitive coefficient is one.
Call the integer matrix C, the sum of row exponents SigmaE and the
gcd of its full-row-rank minors Delta(C).

## The exact assignment bound

The maximum total exponent a nonzero determinant term can remove
from its row powers of three is

\[
A_h^{f,b}=\sum_{k=h-1,h-3,\ldots>0}(e_k^f+e_k^b).
\]

Here is a direct assignment argument. In either half, an A entry
assigns a lower endpoint j to a distinct upper endpoint n with weight
e_(n-j); unused rows may use their B column. For overlapping intervals,
uncrossing to the outer and inner intervals does not decrease a convex
sum. For disjoint intervals the outer interval alone has at least their
sum, by monotonicity and superadditivity; the unused row can use B.
With a fixed number of nested intervals, taking the largest row indices
and smallest column indices maximizes the sum. Pairing them oppositely
gives lengths h-1,h-3,... down to the last positive length. The forward
and backward optima use disjoint end A columns. Their unused B columns
are also disjoint for N>=h. Thus the bound is attained as an assignment
in the full matrix. Cancellation between determinant terms can only
increase the resulting divisibility.

Write sigma_m=sum_(j<m)(-1)^tau(j). Then sigma_m=0 for even m
and sigma_m=(-1)^tau((m-1)/2) for odd m. Since 2e_k^0=k^2+sigma_k,

\[
A_h^{f,b}=
\begin{cases}
h(h^2-1)/6,&h\text{ odd},\\
h(h^2-1)/6+(1-f-b)\sigma_{h/2},&h\text{ even}.
\end{cases}
\]

It follows that 3^(SigmaE-A_h) divides Delta(C). This is a guaranteed
divisor, not the full divisor.

Assume C has full row rank. The primitive integer kernel has rank
2r+2 and covolume sqrt(det(CC^t))/Delta(C). One way to see the latter
identity is to take primitive exterior products of a rational row
space and its orthogonal complement: their integral Pluecker
coordinates have equal Euclidean norm; the unnormalized row product
has content Delta(C). Each row of C has norm at most
2*sqrt(N+2)*3^E. Hadamard's inequality gives

\[
\operatorname{covol}(\ker_{\mathbb Z} C)
 \le 3^{A_h}\bigl(2\sqrt{N+2}\bigr)^{2h}.
\]

The first minimum bound gives a nonzero integer coefficient vector
whose norm is at most the appropriate covolume root times a
dimension-dependent factor polynomial in the dimension. Consequently,
when r/h tends to a positive constant,

\[
\log_2\|(A,B)\|_1
 \le (\log_2 3)\frac{h^3}{12r}+o(h^2).
\]

This is not yet a nonzero image vector. Full rank in the matching
state follows from L3324's positive definite central Toeplitz block;
the statement in the other states remains conditional on full row
rank. Complementary singular orders are not removed by this estimate.

The evidence tests all 276 assignments with h=2,...,24,
r in (0,floor(h/3),h-1), and all four states. It separately computes
small full-minor gcds. At h=6,r=1 the guaranteed three-exponent is
20, while the four exact exponents are 22,21,21,20.

## The full-prefix dividend

At a matching anchor i=4^t with t>=1 and h<=i, use d=d_i=i+7, S=S_i and T=T_i
from the complete prefix recurrence. Then
S=i^2/2+6i and T=S+i+d-6. Evaluate at z=2^d/3^(d-1) and clear
the degree denominator:

\[
\widehat A=3^{(d-1)N}A(z),\quad
\widehat B=3^{(d-1)N}B(z),\quad
U=3^S\widehat A,\quad V=E_i\widehat A+2^{T-d}\widehat B.
\]

For the matching state this pair has guaranteed common divisor 3^G,
where G=(d-1)h-e_h^0<=S. Indeed the finite backward source is
(1/2)sum_(k=0)^(i-1) q^e_k z^(-k). Its contact cancels all
coefficients above degree N-h in B+A Y_b. A surviving term from A
has three-order

\[
(d-1)(N-j+k)-e_k.
\]

For fixed j this increases with k on 0<=k<i. The least surviving
k is max(0,j-N+h), and the corresponding order is at least
(d-1)h-e_h. Terms from B have order at least (d-1)h, and U has
order at least S. This proves the claimed divisor without identifying
it with the actual content.

Since z<1 and both E_i/3^S and 2^(T-d)/3^S are uniformly bounded
on this tape, after dividing by 3^G the ordinary norm satisfies

\[
\log_2(|U|+|V|)
 \le(\log_2 3)\bigl[S+(d-1)r+e_h\bigr]
       +\log_2\|(A,B)\|_1+O(1).
\]

Future contact supplies order at least T+d(h-1)-1 before any even
content division. The displayed dividend is odd, so hides no binary
loss. Dividing further even content reduces both the logarithmic norm
and residual order by the same amount. The exact first tests check
every kernel basis row at (i,h,r)=(4,4,1),(16,6,1),(16,8,2), with
G=32,114,144.

## What the estimate does and does not prove

Put x=h/i in (0,1], t=r/h in (0,1) and L=log_2 3. The sufficient
margin lower estimate, divided by i^2, is

\[
F(x,t)=\tfrac12+x-L\left(\tfrac12+\tfrac{x^2}2+tx+
                                  \tfrac{x^2}{12t}\right).
\]

Even crediting the entire e_h penalty for free gives only

\[
F_0(x,t)=\tfrac12+x-L\left(\tfrac12+tx+\tfrac{x^2}{12t}\right)
 <-\tfrac14+x-\tfrac{\sqrt3}{2}x^{3/2}\le-\tfrac{17}{324}.
\]

The strict inequality uses L>3/2 and
tx+x^2/(12t)>=x^(3/2)/sqrt(3). The final expression has its maximum
at x=16/27. Sublinear width with h comparable to i worsens the
coefficient term; h=o(i) leaves the negative prefix balance.

A negative sufficient lower estimate does not imply negative actual
margins. It says this generic bound cannot certify payment. The
[additional complete-content and weighted tests](image_content.md)
therefore remain relevant repairs. A positive coefficient estimate
would still require an escaping nonroot image, a separate obligation.
