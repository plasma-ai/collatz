for $k = 1, 2, \ldots, 100$. This rules out in particular the whole set $A_1$ without further computation. The case $l \in A_2$ can either be handled with a similar argument or by direct verification.

**Fourth step:** From the first three steps we infer that

$$
\frac{M_{l,n(l)}}{2^l - 3^{n(l)}} < m
$$

for all $l \in \{1,\ldots,p_{18}-1\}$. By the monotonicity Lemma 7 we finally conclude that in fact

$$
\frac{M_{l,n}}{2^l - 3^n} < m
$$

for all $l \in \{1,\ldots,p_{18}-1\}$ and all $n \leq n(l)$. This proves the claim.

Notice that we would have used the value $m = 2.9\,10^{14}$ in order to prove the same result by Eliahou’s criterion.

## 5. FINAL REMARKS

All estimates on the length of Collatz cycles given so far are valid for rational Collatz cycles although they have been stated originally for integer Collatz cycles. But since we have seen that the minimum of rational cycles grows at least linearly in terms of their length (compare Remark 1), such an approach *cannot* be successful to prove (A). The only chance to achieve further progress in that question would hence involve number theoretical arguments, e.g. of the following kind:

If $\rho_l$ denotes the right-shift permutation acting on $S_l$, i.e.

$$
\rho_l: (s_1,\ldots,s_l) \mapsto (s_l,s_1,\ldots,s_2),
$$

then we obtain from (4) the following formulas which describe the effect of $\rho_l$ on $\varphi$:

$$
\begin{aligned}
\varphi(\rho_l(s0)) &= \varphi(0s) = 2\varphi(s0)\\
\varphi(\rho_l(s1)) &= \varphi(1s) = \frac{1}{3}(2\varphi(s1) + 3^{n(s1)} - 2^{l(s1)})
\end{aligned}
\tag{13}
$$

Then we have the following lemma.

**Lemma 9.** *Let $s \in S_l$, $s \ne (0,\ldots,0)$, $\bar{s}1 \in \sigma(s)$ and $2^{l(s)} - 3^{n(s)} > 0$. Then*

$$
\gcd(\varphi(\bar{s}1),\varphi(\rho_l(\bar{s}1))) = \gcd(\varphi(\bar{s}1),2^{l(s)} - 3^{n(s)})
\tag{14}
$$

*and in particular*

$$
\gcd(\varphi(t) : t \in \sigma(s)) = \gcd(\varphi(s),2^{l(s)} - 3^{n(s)}).
\tag{15}
$$

**Proof**

Let $x = \varphi(\bar{s}1)$, $l = l(s)$, $n = n(s)$. Then we have from (13) $\varphi(\rho_l(\bar{s}1)) = \frac{1}{3}(2x + 3^n - 2^l)$ and hence

$$
\begin{aligned}
\gcd(x,\frac{1}{3}(2x + 3^n - 2^l)) &= \gcd(x,2x + 3^n - 2^l) =\\
&= \gcd(x,3^n - 2^l)
\end{aligned}
$$