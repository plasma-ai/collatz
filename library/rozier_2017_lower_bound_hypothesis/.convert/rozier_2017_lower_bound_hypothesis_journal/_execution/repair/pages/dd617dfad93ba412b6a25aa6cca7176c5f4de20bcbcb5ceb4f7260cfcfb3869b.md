and

$$
\limsup_{n\to\infty} \frac{\log t(n)}{\log n}=2,
\tag{22}
$$

which is consistent with all the empirical data provided independently by Oliveira e Silva and Roosendaal. As reported in [7], the highest known value of the ratio $\sigma_\infty(n)/\log n$ is equal to $36.716\ldots$, due to the finding of a new record-holder $n \approx 7.21 \times 10^{21}$. The accuracy of (22) is also discussed in [7, 11], where all known integers $n$ such that $t(n) > n^2$ are given, starting with $n = 27$. At the time of writing, the verification process covers all integers $n$ up to $5.76 \times 10^{18}$, thanks to various optimization techniques like the use of search trees for the preselection of congruence classes [11].

## 4.2. Main result

According to the next theorem, the expected dynamic behaviour of $T$ under iteration, described as above, may be derived from LBH with some refinement to the second order.

**Theorem 4.1.** *Assume LBH. Then there hold the upper bounds*

$$
\sigma_\infty(n) \leq \gamma_H \log n + O(\log\log n)
\tag{23}
$$

*and*

$$
\log t(n) \leq 2 \log n + O(\log\log n)
\tag{24}
$$

*for integers $n \geq 2$, where*

$$
\gamma_H = (\log 2 - r_H \log 3)^{-1} = 41.677647655\ldots
\tag{25}
$$

*with $r_H = 0.609089\ldots$ defined as in Theorem 2.6.*

**Proof of (23).** Let $n \geq 2$. Assuming LBH, we have $\sigma_\infty(n) < \infty$, by Lemma 3.1. Set $j = \sigma_\infty(n)$, so that $T^{(j)}(n) = 1$.

Let $q$ be the number of odd terms among $n, T(n), \dots, T^{(j-1)}(n)$.

The case $q = 0$ is simply stated: $n = 2^j$ and $j = (\log 2)^{-1}\log n$.

Consider now the case $0 < r = q/j \leq r_H$. Since $n, T(n), \dots, T^{(j)}(n)$ are distinct, there holds formula (12) in Theorem 2.6, which in turn implies

$$
j \leq \frac{\log n + \frac{1}{6}\log j}{(1-\rho r)\log 2}
$$

with

$$
(1-\rho r)\log 2 \geq (1-\rho r_H)\log 2 = \gamma_H^{-1}.
$$

The case $r > r_H$ gives by assuming LBH

$$
j \leq \frac{\log n + C\log j}{(1-H(r))\log 2}
$$