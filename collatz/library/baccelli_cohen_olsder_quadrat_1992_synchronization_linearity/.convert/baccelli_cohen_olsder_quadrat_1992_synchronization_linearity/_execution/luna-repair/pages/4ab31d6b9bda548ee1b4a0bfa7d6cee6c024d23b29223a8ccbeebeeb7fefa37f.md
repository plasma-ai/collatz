(i) $H$ is realizable;

(ii) $H$ is rational;

(iii) $H$ is periodic.

**Proof** The implication (i) $\Rightarrow$ (ii) is straightforward. The converse (ii) $\Rightarrow$ (i) follows, at least for the SISO case, from Theorem 4.105 with $\mathcal{B} = \mathcal{C} = \mathcal{U} = \mathbb{B} = \{\varepsilon, e\}$ and $\mathcal{V} = \{\gamma, \delta\}$. We then observe that $\mathcal{U}^* = \mathcal{U}$ hence $\mathcal{U}^* \otimes \mathcal{V} = \{\varepsilon, \gamma, \delta, \gamma \oplus \delta\}$. It remains to split up matrix $A_x$, which appears in the $(\mathcal{B}, \mathcal{C})$-representation (4.106) (with entries in $\mathcal{U}^* \otimes \mathcal{V}$), into $\gamma A_1 \oplus \delta A_2$, which offers no difficulty. The MIMO case is handled as indicated previously.

We now outline the proof of the equivalence (ii) $\Leftrightarrow$ (iii). Since the definitions of periodicity and rationality refer to the entries of $H$ individually, it suffices to deal with the SISO case. The implication (iii) $\Rightarrow$ (ii) is obvious: if $h$ can be written as in (5.66), then clearly $h \in \mathcal{T}^*$. Conversely, if $h$ is rational, since $\mathcal{M}_{\mathrm{in}}^{\mathrm{ax}}[\gamma, \delta]$ is a commutative dioid, we can use Theorem 4.110 (applied to the dioid closure of $\mathcal{T}$) to see that $h$ can be written as

$$
\begin{aligned}
h &= \bigoplus_{i\in I}\gamma^{\alpha_i}\delta^{\beta_i}\left(\bigoplus_{j\in J_i}\gamma^{r_j}\delta^{s_j}\right)^* \\
&= \bigoplus_{i\in I}\gamma^{\alpha_i}\delta^{\beta_i}\bigotimes_{j\in J_i}(\gamma^{r_j}\delta^{s_j})^*,
\end{aligned}
\tag{5.67}
$$

where $I$ and the $J_i$ are finite sets, $\alpha_i$, $\beta_i$, $r_j$, $s_j$ are nonnegative integers, and (5.67) follows from (4.109). The proof is then completed by showing that (5.67) is amenable to the form (5.66) where $m$ is essentially the monomial $\gamma^{r_j}\delta^{s_j}$ with maximal ‘slope’ $s_j/r_j$. Indeed, the term $(\gamma^{r_j}\delta^{s_j})^*$ tends to asymptotically dominate all other similar terms in sums and products. When the monomial with maximal slope is nonunique, the precise rules for obtaining the monomial $m$ used in (5.66) will be given in the proof of Theorem 6.32 in the next chapter. The precise derivation of this last part of the proof, which is rather technical, will be skipped here. The reader is referred to [44] for a more detailed outline and to [62] for a full treatment. $\blacksquare$

In the above proof, instead of attempting to prove the implication (ii) $\Rightarrow$ (iii), we might have proved the implication (i) $\Rightarrow$ (iii) using Theorem 4.109 and Formula (4.110). This would have provided some insight into how the monomial $m_{ij}$ appearing in the representation (5.66) of each $H_{ij}$ (in the form of $m_{ij}^*$) is related to the weights of circuits of $\mathcal{G}(A)$, where $A = \gamma A_1 \oplus \delta A_2$ appears in (5.65). The graph $\mathcal{G}(A)$ is drawn as explained in §4.7.3 (see Figure 4.8). Then, for an input-output pair $(u_j, y_i)$, we consider all (oriented) paths connecting these transitions and all circuits which have at least one node in common with those paths. These are the circuits of interest to determine the maximal ratio $s_{ij}/r_{ij}$. If there is no such circuit, this means that the polynomial $q$ of (5.66) is $\varepsilon$ and thus $m_{ij}$ is irrelevant. As a consequence, if matrix $A$ is strongly connected (which in particular precludes any direct path from the input to the output,