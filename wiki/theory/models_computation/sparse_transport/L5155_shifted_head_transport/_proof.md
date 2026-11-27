---
name: theory/models_computation/sparse_transport/L5155_shifted_head_transport/_proof
title: "Proof of shifted-head transport"
desc: "A fixed legal inverse word, its neighboring-burst merger, and its complete positive pushforward."
tags: []
sources: []
created: 2026-10-26T16:40:00Z
updated: 2026-10-31T20:58:55Z
---

# Proof of shifted-head transport

***

Write O(n)=(3n+1)/2 and E(n)=n/2; a word is literal only when
each letter has the indicated parity. Let t=2^r v and x=(r,v) in D.
The word

\[
W=OOOOEOOOEEOEOOOOOOEOEE
\]

has length 22, fifteen odd letters, and affine expression

\[
F_W(y)=\frac{3^{15}y+26438939}{2^{22}}.
\tag{1}
\]

Set A=4194304, M=4782969, K=339257 and c=10211081=M+16K.
When At=c mod M, put y=(At-c)/M. Since r>=2, t>=4, A<M
and c>M, one has 0<y<t-1. It is an odd integer, and (1) gives
F_W(y)=3t-1.

For completeness, integrality of a fixed inverse word with q odd letters
depends only on its endpoint modulo 3^q. Inverse E is doubling;
inverse O is (2n-1)/3, legal exactly when n=2 mod 3, and then it is
positive and odd. Induction through the inverse word proves the claim.
The congruence At=c mod M makes 3t-1 constant modulo 3^15.
At r=19,v=1 its inverse is y=459759, with the successive values

\[
459759,689639,1034459,1551689,2327534,1163767,
1745651,2618477,3927716,1963858,981929,1472894,
736447,1104671,1657007,2485511,3728267,5592401,
8388602,4194301,6291452,3145726,1572863.
\]

Their parities verify W. Thus W is literal on the whole stated domain.
It contains five complete odd bursts, ends at 3t-1, and
pi(3t-1)=(r+1,v)=b. A complete odd burst is one Q step: for odd n
with n+1=2^k 3^e u and gcd(u,6)=1, the identity O(n)+1=3(n+1)/2
shows that its k odd letters end at 3^(k+e)u-1, and the halvings
that follow reach oddpart(3^(k+e)u-1), whose address is Q(pi(n)) by
the definition of Q. Hence Q^5 pi(y)=b.

The exact address follows from

\[
y+1=\frac{16(2^{r+18}v-K)}{3^{14}}.
\tag{2}
\]

The parenthesized integer is odd, so its excess ternary valuation s is
nonnegative and pi(y)=P(x) as stated. Also
3^(4+s)P(x)_v=(2^(r+18)v-K)/3^10=3 mod 4,
so P(x) lies in D. No upper bound on s has been imposed. The burst fiber
pi^(-1)(j,u)={2^i 3^(j-i)u-1: 1<=i<=j} has least member H(j,u), so
formula (2) gives

\[
H(Px)+1\le y+1=\frac{A}{M}t-\frac{16K}{M}<\frac{A}{M}t.
\tag{3}
\]

Conversely, a target (h,u) with h>=4 determines
Z=K+3^(h+10)u=2^(r+18)v. Taking its binary valuation recovers r
and v uniquely. The conditions in the statement are necessary and
sufficient; Z=K mod 3 ensures that the recovered v is a ternary unit.

The neighboring-state merger, also built in the proof of
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]],
follows from the definitions. Put z=3^r v. Since x is in D, z=3 mod 4,
so m=(z-1)/2 is an odd integer, and m>1 because z>=9. By the definition
of Q, Qx=pi(oddpart(z-1))=pi(m), which is not o=(1,1), and
Qb=pi(oddpart(3z-1)). Write O(m)=(3m+1)/2=(3z-1)/4, so
oddpart(3z-1)=oddpart(O(m)). If z=7 mod 8, then 4 divides m+1=(z+1)/2,
so O(m) is odd and O(m)+1=3(m+1)/2 gives O(m) the address of m. Hence
Qb=Qx, and h_b=delta_b-delta_x satisfies (I-L)h_b=delta_b-delta_x. If
z=3 mod 8, then m+1=2*3^e u with gcd(u,6)=1, so Qx=(1+e,u) and
Q^2x=pi(oddpart(3^(1+e)u-1))=pi(oddpart(O(m)))=Qb; then
h_b=delta_b-delta_x-L delta_x satisfies (I-L)h_b=delta_b-delta_x.
Since L is an ell1 contraction, ||h_b||_1<=3 in both cases.
Set

\[
U_p=\sum_{i=0}^4L^i\delta_p,\qquad k_x=-U_{Px}-h_b.
\tag{4}
\]

The five-burst identity gives (I-L)k_x=delta_x-delta_Px and
||k_x||_1<=8. Summing g(x)k_x is absolutely convergent in ell1.
Applying sum_(t<N)L^t telescopes the correction to (I-L^N)K_g.
Since L is an ell1 contraction and ||h||_2<=||h||_1, the stated
uniform occupation bound follows. It retains all incoming mass and all
later collisions.

For v=1 the domain is r=19 mod 2*3^13. The order calculation uses
v3(4^(3^k)-1)=k+1, proved by expanding (1+3^a u)^3.
On the subprogression r=19 mod 2*3^14 the tail is exactly zero and
P(r,1)=(4,(2^(r+18)-K)/3^14). Consequently a(r,1)/a(P(r,1))
tends to infinity. The transport theorem does not imply domination by
the natural source envelope at its image.

All arguments above are author-recorded. They use literal positive
integer inverse paths, not a rational or density quotient.
