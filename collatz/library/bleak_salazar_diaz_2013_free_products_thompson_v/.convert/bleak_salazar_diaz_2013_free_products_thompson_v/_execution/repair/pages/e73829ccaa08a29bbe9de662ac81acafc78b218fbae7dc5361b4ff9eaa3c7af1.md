in which case we again obtain the top form of (**), even in the case where $s_n = 1$.

*2.(b) Suppose instead that $r$ ends in the form $c^{-k}a^{-fi}b^{-fj}c^ka^ib^j$ where $f>0$, $|i|+|j|\neq 0$, and $k\neq 0$.*

If $s_n<0$ we obtain

$$
w=\ldots c^{-k}a^{-fi}b^{-fj}c^ka^ib^j\cdot A_n\cdot c^{-k}a^{-i}b^{-j}c^ka^ib^j\cdot\ldots\cdot c^{-k}a^{-i}b^{-j}c^ka^ib^j.
$$

In the above there are $-s_n$ total occurrences of $c^{-k}a^{-i}b^{-j}c^ka^ib^j$ at the end of the expression.

If $a^ib^j\cdot A_n$ is trivial in $\langle a,b\rangle$, then the expression reduces to the resultant form

$$
w=\ldots c^{-k}a^{-(f+1)i}b^{-(f+1)j}c^ka^ib^j\cdot\ldots\cdot c^{-k}a^{-i}b^{-j}c^ka^ib^j
$$

which is in the lower form from (**), even when $s_n=-1$. If $a^ib^j\cdot A_n$ is not trivial in $\langle a,b\rangle$, then there is less reduction, and again we obtain an expression in the lower form from (**).

If $s_n>0$ we obtain

$$
w=\ldots c^{-k}a^{-fi}b^{-fj}c^k\mathbf{a^ib^j\cdot A_n\cdot a^{-i}b^{-j}}c^{-k}a^ib^jc^k\cdot\ldots\cdot a^{-i}b^{-j}c^{-k}a^ib^jc^k.
$$

In this expression there are $s_n$ copies of the subexpression $a^{-i}b^{-j}c^{-k}a^ib^jc^k$ at the end. The bold subexpression $a^ib^j\cdot A_n\cdot a^{-i}b^{-j}$ resolves to $A_n$, which is non-trivial, and there can be no further reductions, so that we have a form where no ‘$c$’ sub-expressions can cancel, and we obtain an expression in the upper form of (**).

Thus, in all cases, our expression for $w$ ends in one of the forms (**).

$\square$

The following follows from the previous two lemmas via a simple induction argument.

**Lemma 4.3.** Let $Z^2 * Z$ be presented as $\langle a,b,c\mid[a,b]\rangle$. If $t$ is an $(a,b,c)$-commutator, then $\langle a,b,t\rangle$ factors as $\langle a,b\rangle * \langle t\rangle \cong Z^2 * Z$.

### 4.2 $Z^2 * Z$ cannot embed in $V$

We now create an algorithm, whose net effect will be to show that $Z^2 * Z$ does not embed into $V$. We do this by taking a supposed embedding, and through a process of “improvements,” we show that our embedded group actually admits torsion elements.

Throughout the remainder of the paper, we will assume $G=\langle a,b,c\mid[a,b]\rangle\cong Z^2 * Z$, and that $\phi:G\to V$ is an embedding. Define $\alpha=a\phi$, $\beta=b\phi$, and $\gamma=c\phi$.

Each subsubsection which follows carries out an algebraic selection of a subgroup of $\phi(G)$ which must still be isomorphic to $Z^2 * Z$ for various reasons. The reader should imagine we have improved our initial selection of $\phi$ at such times, so that we always enter the next subsubsection with well defined versions of $\alpha$, $\beta$, and $\gamma$. In each case, the selection will be motivated by “improving” the dynamics of the interactions of $\alpha$, $\beta$, and $\gamma$. The reader will need to note how these dynamics are improving as we progress through the process.

#### 4.2.1 Improve $\langle\alpha,\beta,\gamma\rangle$ so it acts without non-trivial finite periodic orbits

Our first step is use Proposition 10.1 of [4] to pass to powers of $\alpha$, $\beta$, and $\gamma$ so that none of the resulting elements admit non-trivial finite orbits. In this subsubsection we will also develop some notation for various sets and quantities which will be important in the remainder.

By Lemma 2.8 we see that $\alpha$ and $\beta$ have various components of support, some of which may be common to both elements. Each of the remaining components of support of $\alpha$ or $\beta$ will be disjoint from the support of $\beta$ or $\alpha$, respectively. In particular, we can give name to these sets as follows. Let $\{A_i\}_{i=1}^r$ represent the components of support of $\alpha$ which are disjoint from