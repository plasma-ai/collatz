---
name: theory/g0_cycles/L7928_local_binary_edge_completion/_refutation
desc: "Separately feasible literal unit edges around one cyclic root need not admit a simultaneous cyclic binary rounding."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# theory/g0_cycles/L7928_local_binary_edge_completion/_refutation

***

Let $\alpha=(2,1,2)$ and $q=(1,0,1)$, giving the positive physical
word $v=(1,2,2)$ and cyclic root $R=(46,37,58)/5$.
The binary choices are $(9,10)$, $(7,8)$ and $(11,12)$.
Direct substitution in the three literal unit edge equations gives

$$
A_0=\begin{pmatrix}1&0\\0&1\end{pmatrix},\quad
A_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
A_2=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
$$

Each matrix is nonempty. But $A_1$ requires the phase-two choice to be
$11$, whereas $A_2$ requires it to be $12$. There is no simultaneous
cyclic assignment. The feasible edges are $9\to7$, $10\to8$,
$7\to11$ and $12\to10$ with the prescribed phase exponents; their
existence cannot be combined across incompatible endpoints.
