and the eigenvalues of $M$ are $(\cos(\pi x) \pm (-\sin^2(\pi x) + \exp(-2i\pi x))^{1/2})\exp(i\pi x/2)$. Note for (b) that if $x \not\equiv \frac{1}{2} \pmod{1}$, then $|\lambda_1(x)| \ne |\lambda_2(x)|$.

Part (c) is a consequence of the relation

$$
|\gamma|^2 = \frac{1 + (1 + 4T^4)^{1/2} + \sqrt{2}(1 - 2T^2 + (1 + 4T^4)^{1/2})^{1/2}}{1 + T^2},
$$

where $T := \tan(\pi x)$. $\blacksquare$

### 17.3 Distribution Results for the Rudin–Shapiro Sequence

We now apply the connection between the Rudin–Shapiro sequence and the quantity $u(n, N)$ defined at the beginning of Section 17.2 to prove distribution results for the complete Rudin–Shapiro sequence.

**Theorem 17.3.1** *Let $(u_n)_{n\geq 0}$ be the complete Rudin–Shapiro sequence. Let $x$ be a real number that is not an integer. Then there exists $\alpha = \alpha(x) \in (0, 1)$ such that $\sum_{n<N} \exp(2i\pi xu(n)) = O(N^\alpha)$. In particular, the sequence $(xu(n))_{n\geq 0}$ is uniformly distributed modulo 1 for all irrational numbers $x$.*

*Proof.* In order to prove the uniform distribution property, it suffices, using Weyl’s theorem (Theorem 2.5.6), to prove that for all integers $h \ne 0$ we have $\lim_{N\to\infty} \frac{1}{N} \sum_{n<N} e^{2\pi i hxu(n)} = 0$. Hence it suffices to prove the $O(N^\alpha)$ estimate of the theorem. This is done in two steps: first, we assume that $N$ is a power of 2, and second, we deduce the result for any $N$.

We first prove that, for $x \not\equiv \frac{1}{2} \pmod{1}$, we have $R(N, x) = \sum_{0 \leq n < 2^N} \exp(2i\pi xu(n)) \sim c(x)(\gamma(x)e^{i\pi x})^N$, where $c(x)$ is a nonzero constant depending only on $x$, and $\gamma = \gamma(x)$ was defined in Corollary 17.2.3.

Define for $j = 1, 2$ the numbers $y_j$ by $y_j := \lambda_j \exp(i\pi x/2)$, where $\lambda_1$ and $\lambda_2$ were defined in Corollary 17.2.3. Let $E := \exp(2i\pi x) - 1$. Using Theorem 17.2.2 and Corollary 17.2.3, we have

$$
R(N, x) - E R(N - 2, x) = y_1^{N-1}(y_1 - E) + y_2^{N-1}(y_2 - E).
$$

Hence

$$
\begin{aligned}
\sum_{0 \leq k < \lfloor N/2 \rfloor} E^k\left(R(N - 2k, x) - E R(N - 2k - 2, x)\right)
&= (y_1 - E)\left(\sum_{0 \leq k < \lfloor N/2 \rfloor} y_1^{N - 2k - 1} E^k\right) \\
&\quad + (y_2 - E)\left(\sum_{0 \leq k < \lfloor N/2 \rfloor} y_2^{N - 2k - 1} E^k\right).
\end{aligned}
$$