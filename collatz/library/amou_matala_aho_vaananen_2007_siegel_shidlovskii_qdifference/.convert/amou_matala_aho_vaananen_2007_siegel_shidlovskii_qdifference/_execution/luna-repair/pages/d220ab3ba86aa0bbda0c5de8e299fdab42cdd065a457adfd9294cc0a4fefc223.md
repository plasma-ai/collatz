for some

$$
(8.8)\qquad 0\le l\le \delta mn+c_{17}.
$$

Thus we obtain

**LEMMA 8.1.** *Let $a(\alpha q^k)\neq 0$ for all $k=0,1,\ldots$, and let the functions $1$, $f_1(z),\ldots,f_m(z)$ be linearly independent over $\mathbb{K}(z)$. Then for any $\varrho>0$ there exists an integer $T$ satisfying*

$$
(8.9)\qquad \varrho n\le T\le(\varrho+\delta m)n+c_{17},
$$

$$
(8.10)\qquad \Delta_T(\alpha)\neq 0,
$$

*if $\alpha\neq 0$ and $n\ge c_{16}$.*

We shall also need the following consequence of the recurrences (8.3) and Lemma 7.1.

**LEMMA 8.2.** *Let $\alpha\in\mathbb{K}^*$. For all $w$ we have*

$$
(8.11)\qquad \|B_k(\alpha)\|_w\le 2^{\delta(w)O(n)}\|\bar{\zeta}_3\|_w^{O(n)}\|q\|_w^{*kmn+tk^2/2}H(q)^{\epsilon(w)\eta n^2},
$$

$$
\begin{aligned}
(8.12)\qquad &\max(\|A_{ki}(\alpha)\|_w)\\
&\le 2^{\delta(w)O(n)}\|\bar{\zeta}_4\|_w^{O(n)}\|q\|_w^{*kmn+m^2n^2/2+sk^2/2}H(q)^{\epsilon(w)\eta n^2}.
\end{aligned}
$$

*Further, if $v\neq v_0$ and $n\ge c_{19}$, then*

$$
(8.13)\qquad \|L_{ki}(\alpha)\|_v\le 2^{O(n)}\|q\|_v^{k\sigma+sk^2/2}.
$$

*The constants in $O(n)$ here (and in the next section) depend only on the system (5.1), $\alpha$ and $\varrho$.*

**9. Proof of Theorem 5.1.** We shall use Theorem 6.1 and Lemmas 8.1 and 8.2 in our proof. From Lemmas 8.1 and 8.2 it follows that, for any constant $\varrho>0$, we may apply Theorem 6.1, where

$$
(9.1)\qquad [\varrho_1,\varrho_2]=[\varrho,\varrho+\delta m]
$$

(taking $n$ large enough, $\varrho+\delta m+(c_{17}-m)/n$ approaches $\varrho+\delta m$) and

$$
P_w(T)=2^{\delta(w)O(n)}\|\bar{\zeta}_5\|_w^{O(n)}\|q\|_w^{*Tmn+sT^2/2+m^2n^2/2+\epsilon(w)\eta n^2},
$$

$$
R_w(T)=2^{O(n)}\|q\|_v^{T\sigma+sT^2/2}.
$$

Therefore, by writing $T=\tau n$, we have

$$
\begin{aligned}
A(\tau)&=s\tau^2/2+m\tau+K,\qquad K=m^2/2+((m+1-\delta)^3-m^3)/(6\delta),\\
B(\tau)&=s\tau^2/2+L\tau,\qquad L=m+1-\delta.
\end{aligned}
$$

The minimum value of $A(\tau)/B(\tau)$, $\tau>0$, is reached at $\tau_0$ satisfying

$$
(9.2)\qquad \frac{s}{2}(1-\delta)\tau_0^2-sK\tau_0-KL=0.
$$