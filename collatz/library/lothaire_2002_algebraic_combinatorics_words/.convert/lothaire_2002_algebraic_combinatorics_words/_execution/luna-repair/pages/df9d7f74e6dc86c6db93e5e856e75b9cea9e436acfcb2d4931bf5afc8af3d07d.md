By Proposition 2.1.10, one has $\rho \leq 1$, and $\rho < 1$ if $\alpha$ is irrational. Observe that for all $n \geq 0$

$$
h_n \leq \alpha n + \rho \leq h_n + 1 \qquad (2.1.13)
$$

since otherwise there is an integer $n$ such that $h_n + 1 < \alpha n + \rho$, and setting $\sigma = h_n + 1 - \alpha n$, one has $\sigma < \rho$ and $\alpha n + \sigma = h_n + 1 > h_n$, in contradiction with the definition of $\rho$.

If $s$ is aperiodic, then $\alpha$ is irrational by Proposition 2.1.11, and $\alpha n + \rho$ is an integer for at most one $n$. By (2.1.13), either $h_n = \lfloor \alpha n + \rho \rfloor$ for all $n$, and then $s = s_{\alpha,\rho}$, or $h_n = \lceil \alpha n + \rho \rceil$ for all but one $n_0$, and $h_{n_0} + 1 = \alpha n_0 + \rho$. In this case, one has $h_n = \lceil \alpha n + \rho - 1 \rceil$ for all $n$ and $s = s'_{\alpha,\rho-1}$.

If $s = u^\omega$ is purely periodic with period $|u| = p$, then $\alpha = q/p$ with $q = h(u) = h_p$. Again $h_n = \lfloor \alpha n + \rho \rfloor$ if $\alpha n + \rho$ is never an integer (this depends on $\rho$).

If $h_n = \alpha n + \rho$ for some $n$, we claim that $h_n = \lfloor \alpha n + \rho \rfloor$ for all $n$. Assume the contrary. Then by (2.1.13), $1 + h_m = \alpha m + \rho$, for some $m$ and we may assume $n < m < n + p$. Consider the words $y = s(n + 1) \cdots s(m)$ and $z = s(m + 1) \cdots s(n + p)$. Then $\pi(y) = (h_m - h_n)/(m - n) = \alpha - 1/|y|$ and $\pi(z) = (h_{n+p} - h_m)/(n + p - m) = \alpha + 1/|z|$, whence $|\pi(y) - \pi(z)| = 1/|y| + 1/|z|$, in contradiction with Proposition 2.1.7. Similarly, if $1 + h_n = \alpha n + \rho$ for some $n$, then $h_n = \lceil \alpha n + \rho \rceil$ for all $n$. ■

*Proof* of theorem 2.1.13. We know already by Theorem 2.1.5 that (i) and (ii) are equivalent. Assume that $s$ is irrational mechanical. Then $s$ is balanced aperiodic by Lemma 2.1.14. Conversely, if $s$ is balanced and aperiodic, then by the Lemma 2.1.15 $s$ is irrational mechanical. ■

EXAMPLE 2.1.16. To show that a balanced infinite word is not always mechanical when the slope is rational (so the converse is false in Lemma 2.1.14), consider the infinite balanced word $01^\omega$. It is not a mechanical word. Indeed, it has slope 1, and all mechanical words $s_{1,\rho}$ are equal to $1^\omega$.

Let us consider mechanical words with rational slope in some more detail. For a rational number $\alpha = p/q$ with $0 \leq \alpha \leq 1$ and $p,q$ relatively prime, the infinite words $s_{\alpha,0}$ and $s'_{\alpha,0}$ are purely periodic. Define finite words

$$
t_{p,q} = a_0 \cdots a_{q-1}, \qquad t'_{p,q} = a'_0 \cdots a'_{q-1}
$$

by

$$
a_i = \left\lfloor (i + 1)\frac{p}{q} \right\rfloor - \left\lfloor i\frac{p}{q} \right\rfloor, \qquad a'_i = \left\lceil (i + 1)\frac{p}{q} \right\rceil - \left\lceil i\frac{p}{q} \right\rceil
$$

Clearly, $t_{p,q}$ and $t'_{p,q}$ have height $p$. They are primitive words because $(p,q) = 1$. In particular, $t_{0,1} = 0$ and $t_{1,1} = 1$. These words are called *Christoffel words*. In any case, $s_{p/q,0} = t_{p,q}^\omega$ and $s'_{p/q,0} = t'_{p,q}^\omega$. Moreover, if $0 < p/q < 1$, the word $t_{p,q}$ starts with 0 and ends with 1 (and $t'_{p,q}$ starts with 1 and ends with 0). There is a word $z_{p,q}$ such that

$$
t_{p,q} = 0z_{p,q}1,\qquad t'_{p,q} = 1z_{p,q}0 \qquad (2.1.14)
$$