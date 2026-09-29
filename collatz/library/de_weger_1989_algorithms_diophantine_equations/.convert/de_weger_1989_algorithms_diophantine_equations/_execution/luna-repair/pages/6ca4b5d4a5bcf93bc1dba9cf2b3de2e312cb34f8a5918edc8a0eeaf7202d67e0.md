$$
\Lambda=\frac{1}{i}\cdot\operatorname{Log}\left[\frac{\xi^{(i_0)}-\xi^{(j)}}{\xi^{(i_0)}-\xi^{(k)}}\cdot\frac{\beta^{(k)}}{\beta^{(j)}}\right],
$$

where, in general, for $z\in\mathbb{C}$, $\operatorname{Log}(z)$ denotes the principal value of the logarithm of $z$ (hence $-\pi<\operatorname{Im}\operatorname{Log}(z)\leq\pi$). By $\xi^{(k)}=\overline{\xi^{(j)}}$ we have $\Lambda\in\mathbb{R}$ and $|\Lambda|\leq\pi$.

The following lemma shows how small $|\Lambda|$ is.

LEMMA 8.2. Put

$$
C_3=\max_{i_1\ne i_2\ne i_3\ne i_1}\left|\frac{\xi^{(i_1)}-\xi^{(i_2)}}{\xi^{(i_1)}-\xi^{(i_3)}}\right|,
$$

$$
Y_2^*=\max\left(Y_1,\left|(2\cdot C_1\cdot C_3/C_2)^{1/n}\right|\right).
$$

If $|Y|>Y_2^*$ then

$$
|\Lambda|<\frac{1.39\cdot C_1\cdot C_3}{C_2}\cdot|Y|^{-n}.
$$

Proof. Consider first the real case. From $|Y|>Y_2^*$ and Lemma 8.1 it follows that the right hand side of (8.2) is absolutely less than $\frac{1}{2}$ and, consequently,

$$
\frac{\xi^{(i_0)}-\xi^{(j)}}{\xi^{(i_0)}-\xi^{(k)}}\cdot\frac{\beta^{(k)}}{\beta^{(j)}}>0.
$$

It follows that the left hand side of (8.2) is equal to $e^\Lambda-1$, and now (8.2) implies, in view of Lemma 8.1 and the definition of $C_3$,

$$
|e^\Lambda-1|<C_3\cdot\frac{C_1\cdot|Y|^{-(n-1)}}{C_2\cdot|Y|}=\frac{C_1\cdot C_3}{C_2}\cdot|Y|^{-n}.
$$

On the other hand, $|e^\Lambda-1|<\frac{1}{2}$ implies (cf. Lemma 2.2)

$$
|\Lambda|\leq2\cdot\log 2\cdot|e^\Lambda-1|\leq1.39\cdot|e^\Lambda-1|,
$$

which proves our claim in the real case.

In the complex case the left hand side of (8.2) is equal to $e^{i\Lambda}-1$, and, as in the real case, we derive