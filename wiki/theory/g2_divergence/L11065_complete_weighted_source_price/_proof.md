---
name: theory/g2_divergence/L11065_complete_weighted_source_price/_proof
desc: "Complete author proof with full content, source and scope qualifications."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# theory/g2_divergence/L11065_complete_weighted_source_price/_proof

***

This proves [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|the stated conditional result]].

Write $F(X)=\sum_{j\geq0}e_jX^j$. The real solution of the recurrence is

$$
y_n=\xi r^n-\frac Ma\sum_{j\geq0}e_{n+j}x^j.
$$

All real series below converge absolutely. Substitution and reindexing give

$$
S_{h+1}=\xi r^{h+1}B(x)
-\frac Ma\sum_{k\geq h+1}E_kx^{k-h-1}
=\xi r^{h+1}B(x)-\frac Ma\sum_{k\geq\ell}E_kx^{k-h-1}.
$$

Put $\beta^+=\sum_{\beta_i>0}\beta_i$ and
$\beta^-=-\sum_{\beta_i<0}\beta_i$. Each $E_k$ lies in
$[-\beta^-,\beta^+]$, so the subtracted term lies in
$cx^K[-\beta^-,\beta^+]$. Its midpoint is $cx^KB(1)/2$ and its
radius is $cx^K\|B\|_1/2$. This proves both real bounds, including
$Q=(\|B\|_1+|B(1)|)/2$. No independence of future digits is used.

The integral recurrence for the same state pairing is
$bS_{n+1}=aS_n+ME_n$. Contact therefore gives
$b^KS_\ell=a^KS_{h+1}$. Since $a$ is odd and $S_\ell$ is an
ordinary integer, $b^K\mid S_{h+1}$. This is precisely the integral
pairing supplied by [[theory/g2_divergence/L4796_original_state_pairing/_index|L4796]].
Dividing the real bounds by $b^K$, and using
$r^{h+1}B(x)/b^K=aq/b^\ell$, gives the claimed prices. A multiple of
$b^K$ with absolute value less than $b^K$ is zero.

The following counterexample charges the omitted tail. On
$2y_{n+1}=3y_n+e_n$, $y_0=1$, take $h=5$, $\ell=11$, $K=5$ and

$$
B=-2-X+X^2+X^3-X^4+3X^5,
\qquad A=-2-X-X^2-2X^3-X^4+5X^5.
$$

Direct multiplication gives $E_6=\cdots=E_{10}=0$, $E_{11}\ne0$,
$q=-420$, $3^5A(2/3)=-788$, and
$J=3^5(A(2/3)+3y_0B(2/3))=-2048=2^6S_6$, so $S_6=-32$.
The principal order-six Hankel determinant is $5$, and $A_5=5$; both
are units modulo three. The first thirteen actual digits are $1011000110100$; hence

$$
\frac{286720}{177147}\leq\xi\leq\frac{2588672}{1594323}.
$$

At the upper endpoint $315\xi/512<1$, whereas at the lower endpoint
$315\xi/512+5/243>1$. Here $Q=5$, and $|S_6|=2^5$.
Thus the omitted tail is mathematically necessary. The original full-price
criterion is not refuted.

The proof uses one positive ordinary source in the real constant $\xi$
and the integral future endpoint. Replacing its digits by a formal tail,
or changing its source to obtain a smaller constant, does not give the
conclusion for that source.
