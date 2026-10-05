We turn to the computation of $A(kN+r)$ for $0 \leq r < k$. We first compute $A(kN)$ for any integer $N$. We have

$$
\begin{aligned}
A(kN) &= \sum_{0\leq n<kN} V_n = \sum_{0\leq r<k} \sum_{kn+r<kN} V_{kn+r} \\
&= \sum_{0\leq r<k} \sum_{0\leq n<N} V_{kn+r} = \sum_{0\leq r<k} \sum_{0\leq n<N} \Gamma_r V_n \\
&= \sum_{0\leq r<k} \Gamma_r \sum_{0\leq n<N} V_n = \left(\sum_{0\leq r<k} \Gamma_r\right)\left(\sum_{0\leq n<N} V_n\right) \\
&= \Gamma A(N).
\end{aligned}
$$

Now we note that, for every $r$ with $0 \leq r < k$, we have

$$
A(kN+r) = A(kN) + \sum_{0\leq l<r} V_{kN+l}.
$$

Then for $0 \leq r < k$ we have

$$
A(kN+r) = \Gamma A(N) + \left(\sum_{0\leq l<r} \Gamma_l\right)V_N. \tag{3.10}
$$

Let $x$ be a positive real number. We now define three sequences associated with $x$. Let the base-$k$ representation of $x$ be

$$
x = \varepsilon_0 + \sum_{r\geq 1} \varepsilon_r k^{-r},
$$

where $\varepsilon_0$ is a non-negative integer, $0 \leq \varepsilon_r < k$, for all $r \geq 1$, and the $\varepsilon_r$'s are not all eventually equal to $k - 1$. Let

$$
x_i := \lfloor k^i x\rfloor = \sum_{0\leq r\leq i} \varepsilon_r k^{i-r},
$$

and, finally, let

$$
T_i(x) := \Gamma^{-i} A(x_i).
$$

Since $x_i = kx_{i-1} + \varepsilon_i$, we have, by Eq. (3.10), that

$$
T_i(x) - T_{i-1}(x) = \Gamma^{-i}(A(x_i) - \Gamma A(x_{i-1})) = \Gamma^{-i}\left(\sum_{0\leq l<\varepsilon_i} \Gamma_l\right)V_{x_{i-1}}. \tag{3.11}
$$

Hence

$$
\|T_i(x) - T_{i-1}(x)\| \leq \|\Gamma^{-1}\|^i \left(\sup_{0\leq r\leq k-1}\left\|\sum_{0\leq l<r} \Gamma_l\right\|\right)\|V_{x_{i-1}}\|.
$$