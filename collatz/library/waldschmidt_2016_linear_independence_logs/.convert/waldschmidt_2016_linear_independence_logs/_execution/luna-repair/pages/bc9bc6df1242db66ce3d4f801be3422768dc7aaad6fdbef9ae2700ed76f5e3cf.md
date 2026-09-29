**Theorem 1.5 (Gel’fond’s ineffective estimate).** — *For every $m$-tuple $(a_1,\ldots,a_m)$ of positive multiplicatively independent rational integers, and for every $\delta > 0$, there exists a positive constant $C_2 = C_2(a_1,\ldots,a_m,\delta)$ such that, if $b_1,\ldots,b_m$ are rational integers, not all of which are zero, and if we set $B = \max\{|b_1|,\ldots,|b_m|,2\}$, then*

$$
\left|a_1^{b_1}\cdots a_m^{b_m}-1\right| \geq C_2\exp\{-\delta B\}.
$$

For the proof of Theorem 1.5, the main tool is a result of Diophantine approximation, which we shall take for granted; Gel’fond used a result of his own, which was a refinement of earlier results due to Thue, Siegel and Dyson; here, for simplicity, we shall use the stronger result due to Roth (see [S], [L] or [B]):

**Theorem 1.6 (Thue-Siegel-Roth).** — *Let $\alpha$ be an algebraic number and let $\epsilon$ be a positive real number. There exists a number $C_0 = C_0(\alpha,\epsilon) > 0$ such that for any rational number $p/q$ with $q > 0$ and $p/q \neq \alpha$.*

$$
\left|\alpha-\frac{p}{q}\right| > C_0q^{-2-\epsilon}.
$$

*Proof of Theorem 1.5.*

We shall use Theorem 1.6 with $\epsilon = 1$:

$$
\left|\alpha-\frac{p}{q}\right| > C_0(\alpha,1)/q^3.
$$

Let $\delta > 0$. Assume $C_2$ does not exist: for each real number $C > 0$ there exists $b = (b_1,\ldots,b_m) \in \mathbb{Z}^m$ with

$$
0 < \left|a_1^{b_1}\cdots a_m^{b_m}-1\right| \leq C\exp\{-\delta B\}
$$

(where, as usual, $B = \max\{2, |b_1|,\ldots,|b_m|\}$). Hence the set $E_1$ of $b \in \mathbb{Z}^m$ for which

$$
0 < \left|a_1^{b_1}\cdots a_m^{b_m}-1\right| \leq \exp\{-\delta B\}
$$

is infinite. Let $N$ be a positive integer satisfying $N > (6m/\delta) \log A$, with $A = \max\{a_i\}$. Since the set $(\mathbb{Z}/N\mathbb{Z})^m$ is finite, there is an infinite subset $E_2$ of $E_1$ having all elements in the same class modulo $N$; this means that there exists $r \in \mathbb{N}^m$ with $0 \leq r_i < N$, $(1 \leq i \leq m)$ such that, for all $b \in E_2$,

$$
b_i \equiv r_i \quad \bmod N \quad (1 \leq i \leq m).
$$

Let $E_3$ be the set of $b \in E_2$ with $B \geq N$; once more this is an infinite set. For each $b \in E_3$, there is a $x \in \mathbb{Z}^m$ such that

$$
b_i = r_i + Nx_i \quad (1 \leq i \leq m).
$$

We have $|x_i| < 1 + B/N < 2B/N$, $(1 \leq i \leq m)$. Let us define two rational numbers $s = a_1^{r_1}\cdots a_m^{r_m}$ and $t = a_1^{x_1}\cdots a_m^{x_m}$. Notice that $s$ does not depend on $b \in E_3$, while $t$ depends on $b \in E_3$. From the construction of $E_3$ we deduce

$$
0 < |st^N - 1| \leq e^{-\delta B}.
$$

We now use the estimate $|x - 1| \leq |x^N - 1|$ which is valid for all $x > 0$ (the number $1 + x + \cdots + x^{N-1}$ is at least 1):

$$
0 < |s^{1/N}t - 1| \leq e^{-\delta B}.
$$

This shows that the rational number $t$ is close to the algebraic number $\alpha = s^{-1/N}$ which is the real $N$-th root of $1/s$:

$$
0 < |t - \alpha| \leq \alpha e^{-\delta B}.
$$

Since the denominator of $t$ is at most $A^{2mB/N}$, Theorem 1.6 yields:

$$
|t - \alpha| \geq C_0(\alpha,1)A^{-6mB/N}.
$$