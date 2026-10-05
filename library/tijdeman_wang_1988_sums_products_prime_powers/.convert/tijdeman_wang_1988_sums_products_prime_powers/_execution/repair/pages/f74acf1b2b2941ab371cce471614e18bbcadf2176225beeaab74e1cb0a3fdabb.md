If $z > 11$, then, from (1.11) and Lemma 1, we obtain for non-exceptional pairs $(z, w)$,

$$
z(\log 2 - 0.1) < \log |2^z - 3^w| < \log z + 4.3.
$$

Hence $z \leq 11$, which yields a contradiction. For each exceptional pair $(z, w)$ the number $2^z - 3^w + 1$ has some prime factor greater than 3. Thus there are no solutions in this case with $z > 11$.

If $2 \leq z \leq 11$, then $0 \leq w < 0.631z < 6.95$, hence $1 \leq x \leq 4$. By checking these ranges for $x, y, z, w$ we find the solutions: $(1, 0, 2, 1)$, $(1, 1, 3, 1)$, $(1, 1, 5, 3)$, $(3, 0, 4, 2)$, $(3, 1, 5, 2)$, $(4, 1, 7, 4)$, $(4, 3, 9, 4)$.

*Case 2.* $0 \leq y \leq 3$ and $2 \leq z < (\log 2)^{-1}\log w + 2$.

By (1.3), we have

$$
3^w < 2^z < 2^{(\log 2)^{-1}\log w+2},
$$

hence $w = 1$ and therefore $z = 1$, which is impossible.

*Case 3.* $1 \leq w \leq 3$ and $1 \leq x < (\log 2)^{-1}\log w + 2$.

Hence $1 \leq x \leq 3$. Obviously $z \geq x$. It follows from (1.3) that

$$
|2^{z-x} - 3^y| \leq |3^w - 1|/2 \leq 13.
$$

If $z - x > 9$, then we obtain from Lemma 1 for non-exceptional pairs $(z - x, y)$ that $(z - 3)(\log 2 - 0.1) \leq \log 13$. This implies $z \leq 7$ which yields a contradiction. It is easy to check that $|2^{z-x} - 3^y| \geq 13$ for each exceptional pair $(z - x, y)$. Thus each solution of (1.3) in Case 3 satisfies $z - x \leq 9$, hence $z \leq 12$. If $2 \leq z \leq 12$, then, by (1.3), $0 \leq y \leq 7$. We find that all solutions in this case are contained in the list: $(1, 0, 2, 1)$, $(1, 1, 3, 1)$, $(1, 1, 5, 3)$, $(1, 5, 9, 3)$, $(3, 0, 4, 2)$, $(3, 1, 5, 2)$.

*Case 4.* $1 \leq w \leq 3$ and $2 \leq z < (\log 2)^{-1}\log w + 2$.

Hence $1 \leq z \leq 3$, $1 \leq x \leq 3$, $0 \leq y \leq 1$. These ranges are covered in Case 1.

We conclude that (1.3) has exactly eight non-trivial solutions $(x, y, z, w) \in \mathbb{N}_0^4$, namely

$$
(1.12)\quad
\begin{aligned}
& (1, 0, 2, 1), (1, 1, 3, 1), (1, 1, 5, 3), (1, 5, 9, 3) \\
& (3, 0, 4, 2), (3, 1, 5, 2), (4, 1, 7, 4), (4, 3, 9, 4).
\end{aligned}
$$

The argument for solutions with some negative values is similar to that in the proof of Theorem 1. Using (1.12) we obtain only one additional non-trivial solution in $\mathbb{Z}^4$, namely $(3, -1, 1, -1)$. $\square$

**2. The number of representations of the form $2^\alpha 3^\beta + 2^\gamma + 3^\delta$.** In this section we tacitly assume that the numbers $\alpha, \beta, \gamma, \delta$ in a representation $2^\alpha3^\beta + 2^\gamma + 3^\delta$ are integers.