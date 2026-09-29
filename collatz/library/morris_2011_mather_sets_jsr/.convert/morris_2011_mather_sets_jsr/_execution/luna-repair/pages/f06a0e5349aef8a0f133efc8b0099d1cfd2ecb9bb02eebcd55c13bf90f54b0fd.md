In [43] we proved uniqueness of the Barabanov norm for certain sets of matrices constructed specifically for that purpose. Using Proposition 7.2 we are able to give the following more natural family of examples:

**Theorem 7.4.** *For each $\alpha>0$ define $\mathsf{A}_{\alpha}=\{A_{1},\alpha A_{2}\}$ where*

$$
A_{1}:=\left(\begin{array}{cc}
1&1\\
0&1
\end{array}\right),\qquad
A_{2}:=\left(\begin{array}{cc}
1&0\\
1&1
\end{array}\right).
$$

*Then for each $\alpha\in(0,1]$ the pair $\mathsf{A}_{\alpha}$ has a unique Barabanov norm.*

*Proof.* By computing the eigenspaces of each matrix one may establish that each of the pairs $\mathsf{A}_{\alpha}$ is irreducible, and hence in particular has at least one Barabanov norm. It was shown in [25, Theorem 2.3] that for each $\alpha\in(0,1]$ there exists a unique minimal set $X_{\mathfrak{r}(\alpha)}\subset\Sigma_{2}$ such that if $x\in\Sigma_{2}$ is recurrent and strongly extremal for $\mathsf{A}_{\alpha}$, then $x\in X_{\mathfrak{r}(\alpha)}$. Since $Z_{\mathsf{A}_{\alpha}}$ is closed and $\sigma$-invariant, it contains at least one minimal set. If $Y\subseteq Z_{\mathsf{A}_{\alpha}}$ is minimal and $x\in Y$ then $x$ is recurrent by minimality and strongly extremal by Theorem 2.3, and it follows that $x\in X_{\mathfrak{r}(\alpha)}$. In particular $Y\cap X_{\mathfrak{r}(\alpha)}\neq\emptyset$ and therefore $Y=X_{\mathfrak{r}(\alpha)}$ by minimality. We conclude that $Z_{\mathsf{A}_{\alpha}}$ contains a unique minimal set, and by Proposition 7.2 it follows that $\mathsf{A}_{\alpha}$ has the unbounded agreements property.

To prove the proposition it remains only to show that the joint spectral radius of the set $\wedge^{2}\mathsf{A}_{\alpha}:=\{\wedge^{2}A_{1},\wedge^{2}(\alpha A_{2})\}$ is strictly less than $\varrho(\mathsf{A}_{\alpha})^{2}$. However, since the matrices $A_{1},A_{2}$ are two-dimensional, $\wedge^{2}\mathsf{A}_{\alpha}$ simply consists of the two one-dimensional matrices with entries respectively equal to $1=\det A_{1}$ and $\alpha=\det(\alpha A_{2})$. It follows that $\varrho(\wedge^{2}\mathsf{A}_{\alpha})=1$. On the other hand by [25, Lemma 3.4] we have $\varrho(\mathsf{A}_{\alpha})>1$ for each $\alpha\in(0,1]$. We conclude that the conditions of Theorem 7.1 are met, and for each $\alpha\in(0,1]$ the pair $\mathsf{A}_{\alpha}$ admits a unique Barabanov norm. $\square$

*Remark.* It was shown in [7, 25] that for certain choices of $\alpha\in(0,1]$ the pair $\mathsf{A}_{\alpha}$ does not have the finiteness property. The above proposition therefore implies the existence of a pair of matrices which admits a unique Barabanov norm but does not have the finiteness property. This result was previously claimed without proof in the article [43].

## Appendix A. Subadditive ergodic optimisation

Throughout this section, we let $T\colon X\to X$ be a continuous transformation of a compact metric space. We denote by $\mathcal{M}$ the set of all Borel probability measures on $X$. We equip this set with the weak-* topology, which is the smallest topology such that $\mu\mapsto\int g\,d\mu$ is a continuous map from $\mathcal{M}$ to $\mathbb{R}$ for every $g\in C(X)$. Under the weak-* topology $\mathcal{M}$ is a compact metrisable space (see e.g. [4, 45]). We let $\mathcal{M}_{T}\subseteq\mathcal{M}$ denote the set of all measures which are invariant with respect to $T$, and we define $\mathcal{E}_{T}\subseteq\mathcal{M}_{T}$ to be the set of all invariant measures with respect to which $T$ is ergodic.

*Ergodic optimisation* is concerned with the following general problem: given a continuous function $f\colon X\to\mathbb{R}$, what can we say about the maximum ergodic average $\beta(f):=\max_{\mu\in\mathcal{M}_{T}}\int f\,d\mu$, the set of measures which attain this average, and the set of points $x\in X$ for which $\lim_{n\to\infty}\frac{1}{n}\sum_{i=0}^{n-1}f(T^{i}x)=\beta(f)$? An overview of this research area may be found in [28]; some articles in this area of particular note include [10, 12, 15, 64]. In this appendix we are concerned with the more general