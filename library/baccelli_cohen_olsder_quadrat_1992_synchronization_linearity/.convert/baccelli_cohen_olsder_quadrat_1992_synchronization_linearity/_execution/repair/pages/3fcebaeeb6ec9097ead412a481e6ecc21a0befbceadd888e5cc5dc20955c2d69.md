operation $\oplus$ has the neutral element $\varepsilon$ whereas $\wedge$ has the neutral element $\top$. The following convention, in accordance with (5.7) and (5.8), is made:

$$
\top \otimes \varepsilon = \varepsilon \,, \qquad \top \odot \varepsilon = \top \,.
$$

In analogy with conventional system theory, system (9.27)–(9.30) is called a *descriptor system*. It is assumed that the vectors $x(k)$, $y(k)$, $v(k)$ and $w(k)$ are respectively $n$-, $m$-, $p$-, and $q$-dimensional. The matrices $A_l$, $B_l$, $C_l$ and $D_l$, $l = 1, \ldots, 4$, have appropriate dimensions. The elements of the matrices with an odd index are either finite or $\varepsilon$ and the elements of the matrices with an even index are either finite or $\top$.

Equations (9.29) and (9.30) are implicit equations in $v(k)$ and $w(k)$, respectively. It is assumed that the precedence graph $\mathcal{G}(E)$, where $E$ is the matrix

$$
E = \begin{pmatrix} C_3 & D_3 \\ C_4 & D_4 \end{pmatrix},
$$

contains neither circuits nor loops. For later reference this condition is called Condition C1:

**Condition C1** The graph $\mathcal{G}(E)$ contains neither circuits nor loops.

Because of this condition, a finite number of repeated substitutions of the whole right-hand side of (9.29) and (9.30) into these same equations leads to, respectively,

$$
\begin{aligned}
v(k) &= C_3^* \otimes (A_3 \otimes x(k) \oplus B_3 \otimes y(k) \oplus D_3 \otimes w(k)) \,,\\
w(k) &= D_4^* \odot (A_4 \odot x(k) \wedge B_4 \odot y(k) \wedge C_4 \odot v(k)) \,,
\end{aligned}
$$

where

$$
C_3^* = e \oplus C_3 \oplus C_3^2 \oplus \cdots \,, \qquad D_4^* = e \wedge D_4 \wedge D_4^2 \wedge \cdots \,.
$$

In these equations, the matrix product (which is used in the power computation of matrices) must be understood as being $\otimes$, respectively $\odot$, when used in conjunction with $\oplus$, respectively $\wedge$. Similarly, the symbol $e$ denotes the identity matrix in $\mathbb{R}_{\max}$, respectively $\mathbb{R}_{\min}$. Condition C1 is sufficient, but not necessary, for $C_3^*$ and $D_4^*$ to exist in the expressions above.

Now the equations in $v(k)$ and $w(k)$ can be solved in a suitable order, and the solutions can be expressed in terms of $x(k)$ and $y(k)$. These solutions are written symbolically as

$$
v(k) = f_1(x(k), y(k)) \,, \qquad w(k) = f_2(x(k), y(k)) \,.
$$

If these equations are substituted into (9.27) and (9.28), then the new expressions for $x(k+1)$ and $y(k+1)$ will show a finite nesting of max- and min-operations.

For later reference, Equations (9.27)–(9.30), defining a mapping from $\mathbb{R}^{n+m+p+q}$ to itself, will symbolically be denoted $\mathcal{M}$. Similarly, the mapping of the corresponding nested equations is denoted $\overline{\mathcal{M}}$ ($\overline{\mathcal{M}}$ maps $\mathbb{R}^{n+m}$ to itself). Hence,

$$
\begin{aligned}
(x(k+1)\ y(k+1)\ v(k)\ w(k))' &= \mathcal{M}\left((x(k)\ y(k)\ v(k)\ w(k))'\right),\\
(x(k+1)\ y(k+1))' &= \overline{\mathcal{M}}\left((x(k)\ y(k))'\right).
\end{aligned}
\tag{9.31}
$$