and division occur. These are nonlinear operations within the min-max algebra! For the example, the eigenvector thus becomes

$$
\frac{1}{5}\left(216\quad 214\quad 212\quad 213\quad 215\quad 213\right)^{\prime}.
$$

It can be verified by means of substitution that the quantities thus obtained are indeed the eigenvalue and eigenvector. No general proof exists of the fact that this method indeed yields the correct answers, however. If the same method is used for systems in the max-plus algebra only, it is known that it does not always give the correct results. In situations where it does not, a slightly more complicated algorithm exists which does give the correct results (see [28]).

**Procedure 2** Consider (9.27)–(9.30) with sizes $n = 2$, $m = 0$, $p = 0$, $q = 1$. The matrices concerned are given by

$$
A_1 = \begin{pmatrix} 2 & \varepsilon \\ 2 & 3 \end{pmatrix}, \quad D_1 = \begin{pmatrix} e \\ e \end{pmatrix}, \quad A_4 = \begin{pmatrix} 5 & 3 \end{pmatrix}, \quad D_4 = (\top).
$$

If the exponential approach of §9.2 is applied to the definition of the eigenvalue given in Definition 9.24, we obtain

$$
z^{\lambda+x_1} = z^{2+x_1} + z^{w_1}, \tag{9.40}
$$

$$
z^{\lambda+x_2} = z^{2+x_1} + z^{3+x_2} + z^{w_1}, \tag{9.41}
$$

$$
z^{-w_1} = z^{-5-x_1} + z^{-3-x_2}. \tag{9.42}
$$

The quantities $z^{x_1}$ and $z^{x_2}$ can be solved from (9.40) and (9.41), and expressed in $z^{w_1}$. These solutions can be substituted into (9.42), which yields

$$
z^{-w_1} = z^{-w_1}z^{-5}(z^\lambda-z^2) + z^{-w_1}z^3\frac{z^\lambda-z^3}{z^2(z^\lambda-z^2)^{-1}+1}.
$$

Dividing this expression by $z^{-w_1}$ and after some rearranging, we obtain

$$
z^{2\lambda+3} + z^{2\lambda-5} + z^{-1} + z^8 = z^0 + z^2 + 2z^{\lambda-3} + z^{\lambda+6} + z^{\lambda+5}. \tag{9.43}
$$

The essence of this arrangement is that all the exponential terms have been moved to that side of the equality symbol in such a way that only positive coefficients remain. Equation (9.43) must be valid as $z \to \infty$. Hence $\lambda$ must satisfy

$$
\max(2\lambda+3, 2\lambda-5, -1, 8) = \max(0, 2, \lambda-3, \lambda+6, \lambda+5).
$$

This equation is most easily solved graphically. The result is $\lambda = 3$ and thus the eigenvalue has been found.

This method is only suitable when $n$, $m$, $p$ and $q$ are small. Essential is that an explicit equation in $z^\lambda$ must be obtained.

**Procedure 3** This procedure, which always works for systems which satisfy the conditions of Theorem 9.25, will be described by means of an algorithm. For an efficient