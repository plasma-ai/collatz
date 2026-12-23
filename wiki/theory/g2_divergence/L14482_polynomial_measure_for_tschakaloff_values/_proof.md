---
name: theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_proof
desc: |
  Shift the Hankel determinant and translate at the series
  value. A unique minimum in each coefficient gives its
  valuation. Dividing by monic factors and balancing the
  height against the tangent to a cubic gives the bound.
tags: []
sources: []
created: 2026-12-23T04:44:48Z
updated: 2026-12-23T04:44:48Z
---

# theory/g2_divergence/L14482_polynomial_measure_for_tschakaloff_values/_proof

***

Use the [card's notation](_index.md). We give the one-point
argument in full, following Rochev (2011), §§3 and 4 for
the determinant method. Only the parity application uses
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30(ii)]].

We first suppose $v_p(\alpha)\ge0$. Section 6 removes this
condition by dropping a fixed number of terms.

## 1. Consecutive orders

Write $c(j)=j(j+1)/2$. Form
$$
 v_l(z,X,Y)=z^{c(l)}X+Y\sum_{s=0}^l z^{c(l)-c(s)}\alpha^s,
 \qquad V_{N,n}=\det(v_{N+i+j})_{0\le i,j<n}
$$
for $N\ge0$, with $V_{N,0}=1$. The recurrence is
$v_l=z^l v_{l-1}+\alpha^l Y$ for $l\ge1$. The degree in $z$
is $d_{N,n}=\sum_{i<n}c(N+2i)$ with leading coefficient
$(X+Y)^n$. Indeed only the identity permutation maximizes
$\sum_i i\sigma(i)$ and the other terms in the degree sum
are independent of the permutation.

At $z=q$ and any rational pair $(X,Y)\ne(0,0)$ at least one
of $V_{N,n},V_{N,n+1}$ is nonzero. To see this, denote the
specialized values by $H_{N,n}$. Condensation gives
$$
 H_{N,n+1}H_{N+2,n-1}=H_{N,n}H_{N+2,n}-H_{N+1,n}^2.
$$
This is the two-corner determinant identity, obtained by
eliminating the middle square when invertible and then by
polynomial identity. Two zeros at consecutive orders would
give zeros at consecutive shifts for order $n$. Take the
least such order $m$ and shifts $R,R+1$. Then
$H_{R+1,m-1}\ne0$, trivially for $m=1$ and otherwise by
condensation at order $m-1$ and minimality.

The two singular matrices have a common null vector ending
in one. Their shared $m-1$ rows determine it uniquely by
the displayed nonzero minor in the first $m-1$ columns.
Its recurrence of order $m-1$ extends the initial $m-1$
values at shift $R$ to a sequence $w_l$ agreeing with
$v_{R+l}$ for $0\le l<2m$. For $m=1$ take $w=0$.
If $P$ is the monic recurrence polynomial in the forward
shift, then
$$
 w_{l+1}-q^{R+l+1}w_l-\alpha^{R+l+1}Y
$$
is killed by $P(T)q^{m-1}P(T/q)(T-\alpha)$ in that shift.
Its first $2m-1$ values vanish, hence it vanishes identically.
Thus $v$ has a recurrent tail and $A(t)=\sum_{l\ge0}v_lt^l$
is rational.

But
$$
 A(t)-qtA(qt)=X+Y/(1-\alpha t).
$$
For $Y\ne0$, $A$ must have a finite pole. Among its poles
in an algebraic closure, a largest in $p$-adic absolute
value survives on the left, as does a smallest divided
by $q$. These are distinct since $|q|_p>1$ and zero is
regular. The right side has only one. For $Y=0$ a rational
series has coefficients bounded exponentially in $p$-adic
size by its recurrence, whereas $q^{c(l)}X$ grows faster.

## 2. Valuation of every Taylor coefficient

Take any monic $\Delta\in\mathbb Z[z]$ dividing $V_{N,n}$
over $\mathbb Q[X,Y]$. Set $D'=d_{N,n}-\deg\Delta$,
write $q=A/B_0$ and $\alpha=a_0/b_0$ in lowest terms with
positive denominators, and put
$$
 W(X,Y)=b_0^{n(N+2n-2)}B_0^{D'}
           V_{N,n}(q,X,Y)/\Delta(q).
$$
For $n\ge1$ this belongs to $\mathbb Z[X,Y]$. The first
power clears the entry denominators in each determinant
term. Division by the monic polynomial preserves integrality
of the quotient and the remaining power clears evaluation.
Since $p\nmid b_0$ and $v_p(\Delta(q))=-M\deg\Delta$ by
the leading term, the normalizing factor has valuation
$M d_{N,n}$.

Write $w=v_p(\alpha)$. For $m=n-k$, $0\le k\le n$, we claim
$$
\begin{aligned}
 v_p([Z^k] W(-\theta+Z,1))
 &=M d_{N,m}\\
 &\quad+\sum_{j=0}^{m-1}\left(M(j+1)(N+m)+w(N+m+j)\right).
 \tag{1}
\end{aligned}
$$
Indeed the entries before normalization are
$$
 q^{c(l)}Z+\rho_l,\qquad
 \rho_l=-\sum_{s\ge1}q^{-ls-c(s)}\alpha^{l+s},
 \qquad l=N+i+j.
$$
Choose $k$ rows for the first term. In each resulting
determinant transform column $j$ by
$\prod_{t=1}^j(1-\alpha q^{-t}\mathcal B)$ using the
backward column shift $\mathcal B$ on the original columns.
The transformation is triangular with diagonal one.
In a chosen row the valuation is $f_1(i,j)=-M c(l)$
because every shift has coefficient of positive valuation
and the earlier entries have larger valuation.

On the remaining rows the multiplier of term $s$ is
$\prod_{t=1}^j(1-q^{s-t})$. It kills $s\le j$. For $s>j$
the valuation of the resulting summand is
$$
 M((N+i)s+c(s)+c(j))+w(l+s).
$$
This increases strictly, so the entry has valuation
$f_0(i,j)=M(j+1)(l+1)+w(l+j+1)$.

In minimizing the sum of entry valuations, a chosen row
must come after every unchosen one. Otherwise exchange
their roles and their assigned columns together. The
$f_1$ cost decreases as its row increases, and the $f_0$
cost decreases as its row decreases. For the same reason
the chosen rows get the last $k$ columns. Within that
square the mixed term $-Mij$ forces increasing assignments,
and in the other square $Mij$ forces decreasing assignments.
There is a unique least term, so no cancellation changes
its valuation. Adding $M d_{N,n}$ cancels the chosen costs
for $m\le i<n$, giving (1).

For $N=\tau n+O(1)$, summing powers in (1) gives
$Mn^3F(m/n)+O(n^2)$ uniformly in $k$. In fact $d_{N,m}$
contributes $mN^2/2+Nm^2+2m^3/3+O(n^2)$ and the other
$M$ term contributes $(N+m)m^2/2+O(n^2)$ before multiplication
by $M$.

## 3. The factor at zero

On the sequence $v_l$, use the backward index shift
$\mathcal B$ and let $v_{b,l}$ denote the result of applying
$\prod_{r=0}^{b-1}(1-\alpha z^r\mathcal B)$ at $l\ge b$.
Its order at zero is at least $bl-b^2$. This is trivial
for $b=0$ or $l=b$. Otherwise the factor with $r=0$
kills the inhomogeneous term, and commuting the other
factors past $z^l$ reduces each $r$ by one. Thus
$$
 v_{b,l}=z^l v_{b-1,l-1}-\alpha z^{l-1}v_{b-1,l-2}.
$$
The induction bound on the two orders is $bl-b^2+b$ and
$bl-b^2$ respectively.

Put $S=N+n-1$, $b_i=\min(i,\lfloor S/2\rfloor)$.
Apply this transformation in row $i$ with $b=b_i$.
It has diagonal one. Rearrangement pairs increasing $b_i$
with decreasing column indices, so $z^{e_0}$ divides $V$
where
$$
 e_0=\sum_{i<n}(Sb_i-b_i^2).
$$
For $N=\tau n+O(1)$ and $0\le\tau\le1$, dividing by $n^3$
gives the integral of $(1+\tau)b-b^2$ for
$b=\min(x,(1+\tau)/2)$ on $0\le x\le1$, up to $O(1/n)$.
The integral is $(1+\tau)^2/4-(1+\tau)^3/24$.

## 4. Cyclotomic factors

Fix $\ell\ge1$, a primitive $\ell$th root $\zeta$ and
$A_\ell=(-1)^{\ell-1}$. Put $U=1-A_\ell\mathcal B^\ell$,
$V=1-\alpha^\ell\mathcal B^\ell$ in this section.
At $z=\zeta$, $U^a V^b$ kills the $t$th derivative of
$v_l$ when $a\ge2t+1$, $b\ge t+1$, $l\ge(a+b)\ell$.

Indeed iterate the recurrence to obtain
$$
 v_l=P_\ell(l)v_{l-\ell}+
 Y\sum_{r=0}^{\ell-1}P_r(l)\alpha^{l-r},
 \qquad P_r(l)=z^{rl-r(r-1)/2}.
$$
Here $P_\ell(l)$ at $\zeta$ is $A_\ell$, and each $s$th
derivative of $P_r(l)$ there is polynomial of degree at
most $s$ in $l$ on each residue modulo $\ell$. Differentiate
$t$ times and move the undifferentiated $P_\ell$ term
to the left, giving $U$ on the derivative. In the remaining
$U^{a-1}V^b$, $V^b$ kills the differentiated sum. This
proves the base case. Each other term pairs a derivative of
$P_\ell$ of order $s\ge1$ with one of $v_{l-\ell}$ of
order $t-s$. Use the product identity for $D=\mathcal B^\ell$
$$
 (1-cD)(fg)=f(1-cD)g+c(f-Df)Dg.
$$
At most $s$ factors can difference the polynomial without
killing it. At least $a-1-s\ge2(t-s)+1$ and
$b-s\ge t-s+1$ factors remain on the other sequence.
Induction applies because every factor spent on the
polynomial moves that sequence back by just $\ell$.
This proves the assertion even if the two operators coincide.

For $b=2,3$ let $L_b(i)$ count integers $j\ge0$ with
$(3j+b)\ell\le i$. In row $i$ use $U^{\max(0,2r-1)}V^r$
with $r=L_2(i)$, and in column $j$ use $U^{2s}V^s$
with $s=L_3(j)$. Both triangular operations fit their
indices. At entry $(i,j)$ the combined exponents kill
every derivative of order below $r+s$. Thus the cyclotomic
polynomial $\Phi_\ell$ occurs to power at least
$e_\ell=\sum_{i<n}(L_2(i)+L_3(i))$ in the determinant.
These factors are pairwise coprime and coprime to $z$.
Take $\Delta=z^{e_0}\prod_{\ell\ge1}\Phi_\ell^{e_\ell}$.

Write $S_2=\sum_{r\ge1}r^{-2}$. By Möbius inversion,
$$
 \sum_{\ell\le x}\varphi(\ell)
 =\sum_{d\le x}\mu(d)\sum_{j\le x/d}j
 =x^2/(2S_2)+O(x\log(2x))
 \quad(x\ge1).
$$
Here $\sum\mu(d)/d^2=1/S_2$ by absolute convergence,
and extending the main sum costs $O(x)$. For each $i$
sum this estimate at $x=i/(3j+b)\ge1$. Extending the
quadratic sum to all $j\ge0$ costs $O(i)$ and the errors
sum to $O(i\log^2(2n))$. Summing over $i<n$ now gives
$$
 \sum_{\ell\ge1}\varphi(\ell)e_\ell
 =(Z_2+Z_3)n^3+O(n^2\log^2(2n)).
$$
Together with Section 3 this gives
$D'=(B/\lambda)n^3+o(n^3)$.

## 5. Height and choice of order

Take $H=\max(|a|,r)$, $R=\max(|q|,1+1/n)$ using ordinary
absolute values. On $|z|=R$ the defining sums and degree
bound give
$$
 |V_{N,n}(z,-a,r)|\le H^n R^{d_{N,n}}\exp(O(n^2)).
$$
Indeed $\alpha$ is fixed, each entry has $O(n)$ terms with
exponents of $\alpha$ of size $O(n)$, and $n!$ is absorbed.
In the product for $\Phi_\ell(z)$ over divisors $d$ of $\ell$,
each normalized factor $|1-z^{-d}|$ is between $1/(n+1)$
and $2$. Therefore
$$
 |\Delta(z)|\ge R^{\deg\Delta}
 \exp\left(-\log(2n+2)\sum_{\ell\le n}e_\ell\,d(\ell)\right),
$$
where $d(\ell)$ counts divisors. Since
$e_\ell=O(n^2/\ell)$ and
$\sum_{\ell\le n}d(\ell)/\ell\le(\sum_{j\le n}1/j)^2$,
the cost in the exponent is $O(n^2\log^3(2n))$.
The polynomial quotient obeys its boundary bound at $q$
by the maximum modulus principle. Now $B_0R\le H(q)(1+1/n)$
and $D'=O(n^3)$, so
$$
 |W(-a,r)|\le H^n H(q)^{D'}\exp(o(n^3)).
$$

Let $C=E-B>0$, $s=\log_p H$. Choose
$n_0=\lfloor\sqrt{s/(MC)}\rfloor$, $N=\lfloor\tau n_0\rfloor$.
Keep this same shift for both orders and take
$n\in\{n_0,n_0+1\}$ giving a nonzero integer by Section 1.
Then $s=MCn^2+O(n)$ and the height gives
$v_p(W(-a,r))\le M(E+o(1))n^3$.

If $v_p(r\theta-a)\ge(F'(u)/C+\varepsilon)s$, expand by
homogeneity using (1). The term indexed by $k$ has factors
$r^{n-k}(r\theta-a)^k$ times the coefficient in (1).
For $v=1-k/n$ its valuation divided by $Mn^3$ is at least
$$
 F(v)+(1-v)(F'(u)+\varepsilon C)-o(1).
$$
The continuous main term exceeds $E$ uniformly on $[0,1]$.
Its difference from $E$ is
$$
 (v-u)^2\left(\tfrac76(v+2u)+\tfrac32\tau\right)
 +(1-v)\varepsilon C,
$$
whose two nonnegative terms cannot vanish together. This
contradicts the upper bound for large $H$. No reduction
of the pair was needed. Multiples of an exact rational
representation would violate the estimate, proving
irrationality.

## 6. General arguments, numerical bound and the parity word

An invertible rational affine change preserves the bound
with arbitrary $\varepsilon>0$. Indeed if $\xi=A'+B'\theta$,
$B'\ne0$, clearing fixed denominators in $r\xi-a$ and
adjusting the sign changes the valuation by a constant
and the height by bounded factors in both directions.
Apply the estimate with $\varepsilon/2$ before this change.
For arbitrary $\alpha$ choose $l\ge0$ with
$v_p(\alpha q^{-l})\ge0$. The tail beginning at $l$ is
$\alpha^l q^{-c(l)}$ times the series with argument
$\alpha q^{-l}$. Its discarded prefix is rational and
the parameters $B,E$ do not change. This proves the
general assertion.

Here $Z_3=1/54$. Convexity bounds the numerator tail for
$Z_2$ below by the integral from ten plus half the term
at ten, by the trapezoidal rule. The denominator sum has
tail after ten at most the integral from $10+1/2$, by
the midpoint rule. Thus
$$
 Z_2\ge
 \frac{\sum_{j=0}^9(3j+2)^{-2}+1/96+1/2048}
 {6(\sum_{j=1}^{10}j^{-2}+2/21)}
 >34489/10^6.
$$
With $\tau=1/25$, $u=819/1000$ one gets
$F'(u)=4893487/2000000$, $E=1124673569/10^9$ and
$B=(196348/421875-Z_2)\log_2 3$ at the stated $\lambda$.
Since $3^{306}<2^{485}$,
$$
 E-B>1824522281039/4131000000000,\qquad
 \frac{F'(u)}{E-B}<
 \frac{10107497398500}{1824522281039}<5.53981.
$$

For a word starting immediately with the runs, let $y_j$
be the start of run $j$ plus one. L30(ii) gives a unique
source. The branch formulas give
$$
 y_j=(2/3)^{D+hj}\big(2^G y_{j+1}-(2^G-1)\big).
$$
The coefficient of the final $y$ tends to zero in
$\mathbb Q_2$ on iteration. Hence the start is
$-1-(2^G-1)(2/3)^D\theta$ with $q=(3/2)^h$ and
$\alpha=2^G(2/3)^D$. An initial word adds another
invertible rational affine change by reversing the
branches. Choose $\varepsilon$ inside the strict margin
above and apply the affine invariance.
This proves the stated estimate. L30(ii) turns the
valuation into prefix agreement for odd denominators,
and only finitely many small-height rationals need be
discarded since none agrees forever.
