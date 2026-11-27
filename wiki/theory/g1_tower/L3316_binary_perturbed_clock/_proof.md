---
name: theory/g1_tower/L3316_binary_perturbed_clock/_proof
desc: Six cancellations survive variable gaps, and discrete ratio minima supply cofinal positivity with a complete original-bank price.
created: 2026-10-28T01:34:13Z
updated: 2026-10-28T01:34:13Z
---

# theory/g1_tower/L3316_binary_perturbed_clock/_proof

Write xi=2/3, alpha=log_2(3/2), and lambda=1+alpha. All real
evaluations below are distinguished from the dyadic evaluation f_2(xi).

## Literal source and real bounds

The support gaps satisfy s_j=j+6+eta_j and
0<=s_(j+1)-s_j<=2. Since s_(j+1)>=j+7,

$$
 g_j\geq\lfloor\alpha s_{j+1}\rfloor-3\geq1.
$$

Thus G_0=0 and 1+sum_(i<j)c_i=2^G_j hold as ordinary integer
identities. With t_j=c_j xi^p_j,

$$
 0<t_j<2^{\alpha s_{j+1}-3(j+1)}
 \leq\frac{6561}{2048}\left(\frac3{16}\right)^j,
 \qquad \Phi_R(\xi)<\frac{6561}{1664},\quad f_R(\xi)<\frac9{26}.
 \tag{1}
$$

Here p_j=j(j+13)/2+O(j), g_j=alpha j+O(1), and
log_2(c_j)=alpha p_j+O(j), with uniform constants. The coefficient
root test gives real radius xi. The dyadic series converges as well,
since v_2(c_j xi^p_j)=G_j+p_j tends to infinity.

The formal reset depths are d_0=6 and d_j=s_j for j>=1, with
even blocks g_j. For start times tau_j, the scores 3d_j-2tau_j
decrease and tend to minus infinity: successive depth differences
are at most two, whereas the elapsed time is d_j+g_j. Even-block
times are eventually dominated by the next odd start, since
3d_(j+1)-2g_j=(3-2alpha)j+O(1)>0. At an odd time with remaining
depth r, present domination forces

$$
 5r\geq3d_{j+1}-2g_j=(3-2\alpha)j+O(1).
$$

Hence the depths at all sufficiently late present-dominated times
tend to infinity. This proves formal H1; it asserts no integer
realization.

## Cofinal local minima

Put rho_j=2^g_j xi^s_j. The floor errors give

$$
 \frac1{16}<\rho_j<\frac9{16}.                 \tag{2}
$$

An adjacent ratio is 2^m xi^delta, where m is an integer and
delta=s_j-s_(j-1) belongs to {0,1,2}. Any such ratio below one
is at most 8/9; any such ratio above one is at least 4/3. Equality
to one requires delta=m=0, by unique factorization of two and three.
There are infinitely many nonunit adjacent ratios because s_j tends
to infinity. Boundedness (2), with these fixed jump sizes, prevents
the nonunit ratios from being eventually all above one or all below
one. Therefore there are cofinally descents followed, after zero or
more equalities, by an ascent. The landing index of the last descent
before each such ascent satisfies

$$
 \rho_j<\rho_{j-1},\qquad \rho_{j+1}\geq\rho_j. \tag{3}
$$

This proves that J is infinite. No density or distribution assertion
about the floor errors has been used.

## The variable-gap cancellation

Fix j>=24. Write P=p_j, s=s_j, t=s_(j-1), u=s_(j+1),
and (a,b,c,d)=(c_(j-2),c_(j-1),c_j,c_(j+1)). Define

$$
 \widetilde B=b^2-acZ^{s-t}-bcZ^s+adZ^{s+u-t}
                     +c^2Z^{2s}-bdZ^{s+u}.       \tag{4}
$$

All exponents are nonnegative. The following pairs of contributions
cancel in tilde B Phi; coincident degrees cause no difficulty because
each displayed pair sums to zero.

| Degree | Contributions |
|---|---|
| P | b^2 c-bc b |
| P+s-t | -ac c+c^2 a |
| P+u-t | ad b-bd a |
| P+s | -bc c+c^2 b |
| P+u | b^2 d-bd b |
| P+s+u-t | -ac d+ad c |

The maximum denominator exponent E=s+max(s,u) is at most 2s+2.
All products involving source indices at most j-3 have degree at
most p_(j-3)+E<=P-s+8. Of the remaining products involving
indices j-2 through j+1, every uncanceled low term has degree at
most max(P-s,P-t,P+u-2t)<=P-s+6. Every other uncanceled term
has degree at least

$$
 \min(P+2s,P+s+u,P+s+2u-t)=P+2s.
$$

Products involving indices at least j+2 also have degree at least
p_(j+2)>=P+2s. With D=P-s+8 and N=P+2s, this proves contact
at least N. Also E<=D for j>=24, so both source degrees are at
most D.

Let q=min(2G_(j-1),G_(j-2)+G_j). Every coefficient in (4) is
divisible by 2^q. Thus B=2^(-q) tilde B and A=[B Phi]_(<=D)
are integral. This is coefficient division, before evaluation or
dyadic precision is computed.

## Positivity at the selected cuts

Let r=t_j/t_(j-1), r'=t_(j+1)/t_j and
kappa=t_(j-2)t_j/t_(j-1)^2. Direct evaluation of (4) gives

$$
 \frac{2^qB(\xi)}{b^2}
 =F(r,r',\kappa)
 =1-\kappa-r+\kappa r'+r^2-rr'
 =(1-\kappa)(1-r')+(r'-r)(1-r).                 \tag{5}
$$

Replace r,r',kappa by rho_j,rho_(j+1),rho_j/rho_(j-1).
For j in J, (2)-(3) make the resulting expression at least
(1-8/9)(1-9/16)=7/144.

For j>=24 all g_(j-2),...,g_(j+1) are at least 13. Put
epsilon=2^(-13). Since

$$
 \frac{r}{\rho_j}=
 \frac{1-2^{-g_j}}{1-2^{-g_{j-1}}},
 \qquad
 \frac{\kappa}{\rho_j/\rho_{j-1}}=
 \frac{(1-2^{-g_{j-2}})(1-2^{-g_j})}
 {(1-2^{-g_{j-1}})^2},
$$

the errors in r,r' are less than epsilon, and the error in kappa
is less than 2epsilon. Along the intervening segment r,r'<3/5
and kappa<1, so the three partial derivatives of F have absolute
values at most 2,1,1 respectively. The total error is less than
5epsilon<7/288. Consequently

$$
 F>7/288,\qquad B(\xi)>0,\qquad
 \|B\|_\xi<200B(\xi).                         \tag{6}
$$

For the last estimate, the six absolute weighted terms in (4),
divided by b^2, sum to at most
1+kappa+r+kappa r'+r^2+rr'<4. Combining with F>7/288 gives
4(288/7)<200.

Since N-E>=P-2 and the preceding support is P-s<P-2, the real
remainder is at most

$$
 |(B\Phi-A)_R(\xi)|
 \leq\|B\|_\xi\sum_{i\geq j}t_i
 <200B(\xi)\frac{6561}{1664}\left(\frac3{16}\right)^j
 <B(\xi).
$$

The last inequality holds already for j>=4. As Phi_R(xi)>=c_0>=1,
this proves A(xi)>0 on J.

## Price and actual remaining tails

Write G_i=alpha p_i-3i+epsilon_i, with -1<epsilon_i<=0.
Since g_(j-1)-g_(j-2)>-2, it is at least -1. Thus

$$
 2\alpha p_{j-1}-6(j-1)-3<q
 \leq2\alpha p_{j-1}-6(j-1).                    \tag{7}
$$

For the six symbolic terms in (4), their two source indices i,l
satisfy p_i+p_l=2p_(j-1)+e and i+l=2j-2+m, where e is the
term's exponent and m is respectively 0,0,1,1,2,2. Also
s_(i+1)+s_(l+1)<=2s+4. Using c_i<2^G_(i+1), (7) gives

$$
 \|B\|_\xi
 <6\,2^{2\alpha s+4\alpha-3}<2^{2\alpha s+2}.
$$

Since truncation cannot increase the positive weighted convolution
majorant, ||A||_xi<=||B||_xi Phi_R(xi). The complete original
coefficient price at clearing degree D+6 therefore satisfies

$$
 C=3^{D+6}(\|B\|_\xi+\xi^6\|A\|_\xi)
 <3^{D+6}2^{2\alpha s+3}.                       \tag{8}
$$

For a symbolic term with exponent e and label m, its coefficient
after division by 2^q has valuation greater than alpha e-3m-2.
The first source indices whose shifted degrees are at least N are
respectively j+2,j+2,j+1,j+1,j,j. In each case the index k obeys
k+m=j+2 and e+p_k>=N. Hence every such first tail term has
dyadic order greater than

$$
 \lambda N-3j-9.
$$

Later terms in the same shifted source have increasing order,
because p_k and G_k increase. Coincident terms only increase
valuation. Including f's shift six, the integer value uY+v,
where u=3^(D+6)B(xi) and v=2^6 3^D A(xi), has guaranteed
order V>lambda N-3j-3 whenever f_2(xi)=-Y. Combining with (8),

$$
 \begin{split}
 V-\log_2 C
 &>\lambda(N-D-6)-2\alpha s-3j-6\\
 &=(3+\alpha)s-3j-14\lambda-6\\
 &\geq\alpha j-2-8\alpha.                       \tag{9}
 \end{split}
$$

Every selected form has positive integer coordinates u,v. At one
fixed positive integer Y its value is a positive integer, divisible
by 2^V and at most YC. The right side of (9) tends to infinity
on the cofinal set J, contradicting 2^V<=YC. The price includes
the full shift, and no evaluated content or positive root was dropped.

The argument uses the specified clock and 0<=s_(j+1)-s_j<=2.
Neither condition follows from arbitrary H1. Replacing three by five
changes (2)'s upper bound to 25/16, which does not support (5)'s
positive lower bound. The negative-sign form also lacks the positive
integer value used in the last paragraph.
