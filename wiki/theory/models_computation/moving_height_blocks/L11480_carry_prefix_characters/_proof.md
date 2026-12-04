---
name: theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters/_proof
desc: |
  A fractional carry moment gives a finite-prefix character approximation; persistent primitive characters delimit its use.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:40:00Z
---

# theory/models_computation/moving_height_blocks/L11480_carry_prefix_characters/_proof

***

## Exact carry and prefix character

Fix h>1 and 1<=k<=h. Take the uniform forced-odd binary words of length h
with k ones. Their number is N=binom(h-1,k-1). If their one positions are
0=p_0<p_1<...<p_(k-1), set

    P=3^k, C_v=sum_(j=0)^(k-1) 3^(k-1-j)2^p_j,
    q_v=C_v/P=sum_(j=0)^(k-1) 2^p_j/3^(j+1).

For the unique source residue s_v in [0,2^h) with that 3x+1 parity word,
put r_v=T^h(s_v). The direct affine identity is 2^h r_v=P(s_v+q_v),
and 0<=r_v<P. Define mu=sum_v delta_(r_v) with multiplicities and

    mu_hat(a)=sum_v exp(2*pi*i*a*r_v/P).

For 1<=m<=h let q_(v,m) be the sum defining q_v restricted to one
positions below m. Let s_v^(m) be the unique prefix source modulo 2^m,
and u its prefix odd count. Its completion multiplicity is
binom(h-m,k-u), interpreted as zero when the count is impossible.
For integers 0<=d<=m and l define

    Phi_(h,k,m)(d,l)=sum_(forced-odd prefixes v of length m)
      [binom(h-m,k-u)/N]
      exp(2*pi*i*l*(s_v^(m)+q_(v,m))/2^d).

Because s_v is congruent to s_v^(m) modulo 2^m, the corresponding exact
character is mu_hat(l*2^(h-d))/N. Only its carry tail has been omitted.

## A fractional-moment tail bound

Put p=(k-1)/(h-1). For 0<alpha<=1 let

    r_alpha=2^alpha(1-p+p*3^(-alpha)).

We prove

    E(q_v-q_(v,m))^alpha
      <=[2^alpha/3^(2alpha)] sum_(j=m-1)^(h-2) r_alpha^j.    (5)

Let b_i be the proper parity bits at positions 1,...,h-1. Their joint
law is sampling a fixed number k-1 of ones without replacement. For any
i, the mean of a product of i factors from k-1 copies of 3^-alpha and
h-k copies of 1 is at most the i-th power of their arithmetic mean.
Here is an elementary proof of that symmetric-mean inequality. With sum
fixed, replace two coordinates a,b by their average. The elementary
symmetric polynomial changes only in the ab coefficient, and increases
by (a-b)^2/4 times the nonnegative lower-degree polynomial of the other
coordinates. Repeated averaging, or maximization on the compact simplex,
gives the equal-coordinate maximum. Degrees zero and one are immediate.

The carry summand at proper position i is
b_i 2^i/3^(2+sum_(j<i)b_j). By subadditivity of the alpha power and b_i<=1,

    E(q_v-q_(v,m))^alpha
      <=sum_(i=m)^(h-1) [2^(alpha*i)/3^(2alpha)]
           (1-p+p*3^-alpha)^(i-1),

which is (5). When r_alpha<1 the infinite geometric tail is also a bound.
Using |exp(2*pi*i*u)-exp(2*pi*i*v)|<=2*pi*|u-v|^alpha and pi<22/7 gives

    |mu_hat(l*2^(h-d))/N-Phi_(h,k,m)(d,l)|
      <=(44/7)|l/2^d|^alpha [2^alpha/3^(2alpha)]
           sum_(j=m-1)^(h-2) r_alpha^j.             (6)

This is the claimed finite-prefix approximation. For l=0 both sides
vanish. Two useful uniform specializations, for nonzero l, are

    p>=19/20:
      error <=(110/21)|l/2^d|(11/15)^(m-1),
    p>=3/4:
      error <88 sqrt(|l/2^d|)(483/500)^(m-1).

For the first take alpha=1 and r_alpha<=11/15. For the second take
alpha=1/2, so r_alpha<=lambda=(1+sqrt(3))/(2sqrt(2))<483/500,
sqrt(2)/3<33/70, and (44/7)(33/70)(500/17)<88. For every fixed
p0>log(2)/log(3), a sufficiently small alpha>0 has r_alpha(p0)<1, since
the derivative at zero is log(2)-p0 log(3)<0. This gives uniform prefix
approximation on each density region separated from that critical slope,
but no uniformity as the separation tends to zero.

## Persistent primitive characters

The same carry moment shows why this approximation is needed. Let
Z_i=3^(-sum_(j=1)^i b_j), n=h-1. Summation by parts gives

    q_v=2/3+(1/6)sum_(i=1)^(n-1)2^i Z_i-(1/6)2^n Z_n.

By the symmetric-mean inequality, E Z_i<=(1-2p/3)^i. For p>3/4,
summing the geometric series and dropping the negative final term gives
E q_v<=(2p-1)/(4p-3). Also p_j>=j gives q_v>=1-(2/3)^k. Therefore

    E|q_v-1|<=2(1-p)/(4p-3)+2(2/3)^k.              (7)

The affine identity and oddness of s_v imply

    mu_hat(2^h)/N=E exp(2*pi*i*q_v),
    mu_hat(2^(h-1))/N=E exp(pi*i*(q_v-1)).

For p>=19/20 and k>=17, (7), cos u>=1-|u|, pi<22/7 and
(2/3)^17<1/880 give

    Re(mu_hat(2^h)/N)>1/5,
    Re(mu_hat(2^(h-1))/N)>3/5.                     (8)

The elementary pi bound follows, for example, from
the positive integral of x^4(1-x)^4/(1+x^2) from 0 to 1, equal to 22/7-pi.
For h=20j,k=19j+1,j>=4, both frequencies in (8) are primitive modulo P,
while 100k<99h and 3^k>2^h. Thus deleting low ternary conductors cannot
give a uniformly vanishing Fourier supremum even on these original
count-level core classes. This is the complete fixed-count measure, not
the population after the later first-tail guards of L11479.

## Limits, controls, and endpoint guards

All prefixes refer to the one original residue s_v. Neither a reference
distribution on future endpoints nor a new rational lift is introduced.
For 3x-1 the residue measure is reflected by source complementation;
the real parts in (8) persist and (6) has the same absolute error. For
5x+1 the affine identity has powers of 5 and a corresponding carry;
that identity alone yields no convergence statement.

This theorem bounds characters, not discontinuous block observables.
Multiplication of carry error by P/2^h can change an endpoint's parity.
The exact native family and its guarded repair are retained in
[[research/moving_height_block_potential/source_carry_phase/prefix_guards|the integer endpoint test]].
Consequently (6) and (8) prove neither HIGH nor OH, and supply no bound
for the signed native continuation outside a paid frequency bank.
