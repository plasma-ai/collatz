and it follows that

$$
(4.3)\qquad \min_j 3^{-n}H_j < \log n\cdot 2^{1+\max(0,\Delta)-\theta_1n^\gamma}.
$$

We now consider the right hand side of (4.1). By elementary analysis we get

$$
3^{-n}|M| = |2^\Delta - 1| \geq \min(|\Delta|,1)2^{\max(0,\Delta)-1}.
$$

Note that we have $n > 1$ and $k = h+n > 2$. By definition, $|\Delta| < 1$ if $k > \theta n - 1$ and $k < \theta n + 1$, otherwise $|\Delta| \geq 1$. A result of A. Baker and N. Feldman (see Theorem 3.1 in [1]) implies the existence of an effectively computable constant $C_0 > 0$ such that

$$
|\Delta| > |k\log 2 - n\log 3| > \{\max(k,n)\}^{-C_0}\quad (k \geq 2,\ n \geq 1).
$$

Since $\theta n + 1 > n$,

$$
|\Delta| > \{\theta n + 1\}^{-C_0},
$$

and therefore

$$
(4.4)\qquad 3^{-n}|M| > \{\theta n + 1\}^{-C_0}2^{\max(0,\Delta)-1}.
$$

If $n$ is large enough, the right side of (4.3) is smaller than the right side of (4.4), which gives (4.1).

**REMARK 4.1.** We briefly sketch the extension of Theorem 1.1 to the $3x+d$ mapping, where $d$ is a positive integer prime to 2 and 3. Define $T_1$ according to (1.1), where the right hand side is replaced by $3x+d$. Now $k(x)$ is the multiplicity of 2 in the number $3x+d$. Define a Collatz cycle, descending and $\delta(\Gamma)$ as in Section 1. After an obvious modification of (2.1), in (2.2) replace $\varphi_{m-1}$ by $d\varphi_{m-1}$. Note that the definition of $\varphi_m$ is not affected $(m \geq 0)$. Hence multiply the right hand side of (2.5) with $d$. If (2.6) is multiplied with $d$, it follows that $F_i$ can be replaced by $dF_i$ in Lemma 2.1. Similarly to the proof of Lemma 2.2, if $\{k_i\}$ generates a Collatz cycle, then

$$
2^k = \prod_{i=1}^n(3+d/x_{i-1}) \leq (3+d)^n.
$$

Hence put $k \leq C_1n$ in Lemma 2.2, where $C_1 = \log_2(3+d)$. In Lemma 3.1 put $dH_j$ instead of $H_j$. Finally multiply the left hand side of (4.1) with $d$. The additional factor $d$ causes no harm for the conclusion that the inequality is true if $n$ is large enough and $\nu < 2\log n$.

**5. Upper value of $E$.** Let there be given an integer $\nu \geq 1$ and real numbers $r > 0$, $s > 0$. Let $\{x_j\}_{j \in \mathbb{Z}}$, $\{y_j\}_{j \in \mathbb{Z}}$ be $\nu$-periodic sequences of non-negative real numbers such that

$$
x_1+\cdots+x_\nu = r,\qquad y_1+\cdots+y_\nu = s.
$$