---
name: research/g2_divergence/positive_density_constant/entropy_route/s06_continuous_reference
desc: |
  A reference law for the unobserved quotient at its own scale removes the
  conductor-rounding cost from the entropy budget and sharpens the certified
  tail to J_h <= 6 2^96 h^-7 and E(m) <= 2^96 m^-6.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s06_continuous_reference

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 6: A continuous reference for the quotient entropy.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

The conductor-rounding cost in the adaptive entropy row can be removed by
choosing the reference distribution of its quotient at the actual scale of that
quotient. This refinement is separate from the frozen $2^{97}m^{-6}$
certificate.

The real CDF subsolution already proved has density

$$
g(y)=\begin{cases}
 6/25,&0\le y\le1,\\
 54150/(150y+325)^2,&y>1.
 \end{cases}
$$

It is a positive nonincreasing probability density. Let $M$ have this density.
Since $Y_r\le Y_\infty$ under the natural coupling and the CDF of $Y_\infty$
dominates the CDF of $M$, the random variable $Y_r$ is stochastically dominated
by $M$.

**Lemma 6.1 (Reference entropy and modulus).** The function $-\log g$ is
increasing and globally Lipschitz with constant $12/19$, and

$$
\mathbb E[-\log g(M)]=\log(25/6)+38/25.
$$

*Proof.* Below one the function is constant; above one its derivative is
$300/(150y+325)\le12/19$. The mass above one is $19/25$. Under that conditional
law, $t=(150y+325)/475$ has density $t^{-2}$ on $[1,\infty)$, whose logarithmic
mean is one. Therefore the entropy is $-\log(6/25)+2(19/25)$. $\square$

**Proposition 6.2 (Scale-dependent quotient reference).** Fix integers $s\ge0$
and $r\ge1$ with $2^r\ge3^s$. For the total valuation $L_r$, set

$$
N(L_r)=\max\{0,\lfloor L_r\log_3 2\rfloor-s\},\qquad
 a(L_r)=2^{L_r}/3^{N(L_r)}.
$$

The full adaptive digit-deficit budget is at most

$$
C_s(r)=\frac12\log(40r)+\log(25/6)+\frac{38}{25}
                         +\frac{12}{19\,3^s}.
\tag{17}
$$

*Proof.* Write $L=L_r$, $N=N(L)$, $a=a(L)$, $Z=Y_r\bmod3^N$, and
$Q=\lfloor aY_r\rfloor$. The numerator of the word is recovered from $(L,Z,Q)$,
so the same decoding identity as before gives

$$
H(Z\mid L)\ge\mathbb E[L]\log2-H(L)-H(Q\mid L).
$$

For each fixed $L$ use the discrete probability reference

$$
p_L(q)=\int_{q/a}^{(q+1)/a}g(y)\,dy,\qquad q\ge0.
$$

For the realized $Q$, monotonicity gives $p_L(Q)\ge a^{-1}g(Y_r+1/a)$. The
conditional Gibbs inequality therefore yields

$$
H(Q\mid L)\le\mathbb E[\log a-\log g(Y_r+1/a)].
$$

All conditional distributions are finite for fixed $L$; their averaged
cross-entropy is finite by the following bounds. The hypothesis $2^r\ge3^s$ and
$L\ge r$ give $a\ge3^s$, including the case $N=0$. Moreover, the identity
$N\log3+\log a=L\log2$ is exact. Consequently

$$
\mathbb E[N]\log3-H(Z\mid L)
 \le H(L)+\mathbb E[-\log g(Y_r+1/a)]
 \le H(L)+\log(25/6)+38/25+\frac{12}{19\,3^s},
$$

where the last step uses Lemma 6.1 and stochastic domination. This is the full
sum of the nonnegative digit deficits; discarding any unwanted digits only
decreases it. Finally $\operatorname{Var}(L_r)=2r$, and the uniform-jitter
entropy bound gives $H(L_r)\le\frac12\log(40r)$. $\square$

The prefix product and ternary entropy envelope therefore imply the same
harmonic inequality, with the improved budget:

$$
J_h\le
 \frac{C_s(r)/a_0+
       \sum_{\ell=r+1}^{h}\mathbb P\{N(L_r)<\ell\}}
      {\sum_{u=1}^{h-r}1/J_u},\qquad
 a_0=\frac43\log2.
\tag{18}
$$

As usual a zero information denominator is handled by monotonicity. The
missing-conductor event now obeys $N(L_r)<\ell\Rightarrow L_r<(\ell+s)\log_2 3$.

For the finite certificate take $r=\lfloor ah/1000\rfloor$, $793\le a\le900$,
and put $c=\lceil\log_2h\rceil$. Since $r\le9h/10$, the elementary rational
bounds $\log25<3219/1000$, $\log2<7/10$, and $a_0>9/10$ give

$$
\frac{C_s(r)}{a_0}
 \le\frac{(350c+4739)19\,3^s+12000}{900\,19\,3^s}.
\tag{19}
$$

If $z=400r-317(h+s)>0$, the previous Chernoff and geometric-series calculation
gives

$$
\sum_{\ell=r+1}^{h}\mathbb P\{N(L_r)<\ell\}
 \le2^{-b}\min\left(h-r,1+\frac{80000r}{317z}\right),\qquad
 b=\min\left(128,\left\lfloor\frac{z^2}{112000r}\right\rfloor\right).
\tag{20}
$$

The separate checker `certify_continuous_reference_entropy.py` tests
$s=0,\ldots,8$, enforcing $2^r\ge3^s$, and also retains the old row as a
fallback. It uses the same guarded seventeen-digit bootstrap and the same
integer reciprocal grid. All $1\,729\,349$ accepted candidate-row computations
use exact integer arithmetic. The maximum seventh-power coefficient is less than
$0.677(6\cdot2^{96})$. The coefficient-independent infinite induction beyond
$2^{30}$ is unchanged. Thus this separate certificate proves

$$
J_h\le6\cdot2^{96}h^{-7},\qquad
 E(m)\le2^{96}m^{-6}.
\tag{21}
$$

Its full finite profile can also be integrated directly, using upward rounding,
instead of replacing it by the global power envelope.
