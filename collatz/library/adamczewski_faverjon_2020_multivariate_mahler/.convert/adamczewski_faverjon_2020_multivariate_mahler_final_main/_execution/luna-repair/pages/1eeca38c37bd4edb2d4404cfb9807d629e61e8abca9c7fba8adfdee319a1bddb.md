where $A(\mathbf{z}) \in \mathrm{GL}_m(\overline{\mathbb{Q}}(\mathbf{z}))$. A multivariate convergent power series $f(\mathbf{z}) \in \overline{\mathbb{Q}}\{\mathbf{z}\}$ is said to be a *Mahler function* if it is a coordinate of a vector representing a solution to a linear Mahler system.

**Definition 3.2.** A point $\boldsymbol{\alpha} \in (\overline{\mathbb{Q}}^\star)^n$ is said to be *regular* with respect to the Mahler system $(3.1)$ if the matrix $A(\mathbf{z})$ is well-defined and invertible at $T^k\boldsymbol{\alpha}$ for all nonnegative integers $k$.

**Warning.** Independently of the choice of the Mahler system $(3.1)$, there are some unavoidable restrictions that one has to impose on the matrix transformation $T$ and on the algebraic point $\boldsymbol{\alpha}$. When these conditions are fulfilled, the pair $(T,\boldsymbol{\alpha})$ is said to be *admissible*. We postpone the definition of an admissible pair to Section 5, but let us just already say that, in this respect, our results are as general as possible. With this formalism, all our results are concerned with values at some algebraic point $\boldsymbol{\alpha}$ of some Mahler functions $f_1(\mathbf{z}), \ldots, f_m(\mathbf{z})$ related by a system of the form $(3.1)$ under the assumption that:

(a) the pair $(T,\boldsymbol{\alpha})$ is admissible,

(b) $\boldsymbol{\alpha}$ is regular with respect to $(3.1)$.

As discussed in [1], these conditions are typical in Mahler’s method.

3.2. **The lifting theorem.** As a first contribution, we prove the following result. Let us recall that a field extension $\mathbb{L}$ of a field $\mathbb{K}$ is said to be *regular*[^3] if $\mathbb{K}$ is algebraically closed in $\mathbb{L}$ and $\mathbb{L}$ is separable over $\mathbb{K}$. If $\boldsymbol{\alpha} \in \overline{\mathbb{Q}}^n$, we let $\overline{\mathbb{Q}}(\mathbf{z})_{\boldsymbol{\alpha}}$ denote the algebraic closure of $\overline{\mathbb{Q}}(\mathbf{z})$ in $\overline{\mathbb{Q}}\{\mathbf{z}-\boldsymbol{\alpha}\}$.

**Theorem 3.3** (Lifting). *Let $f_1(\mathbf{z}), \ldots, f_m(\mathbf{z}) \in \overline{\mathbb{Q}}\{\mathbf{z}\}$ be related by a system of functional equations of the form $(3.1)$. Let us assume that $\boldsymbol{\alpha} \in (\overline{\mathbb{Q}}^\star)^n$ is a regular point with respect to $(3.1)$ and that the pair $(T,\boldsymbol{\alpha})$ is admissible. Then for every homogeneous polynomial $P \in \overline{\mathbb{Q}}[X_1,\ldots,X_m]$ such that*

$$
P(f_1(\boldsymbol{\alpha}),\ldots,f_m(\boldsymbol{\alpha}))=0,
$$

*there exists a homogeneous polynomial $Q \in \overline{\mathbb{Q}}(\mathbf{z})_{\boldsymbol{\alpha}}[X_1,\ldots,X_m]$ such that*

$$
Q(\mathbf{z},f_1(\mathbf{z}),\ldots,f_m(\mathbf{z}))=0 \quad \text{and} \quad Q(\boldsymbol{\alpha},X_1,\ldots,X_m)=P(X_1,\ldots,X_m).
$$

*Furthermore, if $\overline{\mathbb{Q}}(\mathbf{z})(f_1(\mathbf{z}),\ldots,f_m(\mathbf{z}))$ is a regular extension of $\overline{\mathbb{Q}}(\mathbf{z})$, then there exists such a polynomial $Q$ in $\overline{\mathbb{Q}}[\mathbf{z},X_1,\ldots,X_m]$.*

Theorem 3.3 is the first result in this area that applies to *all* linear Mahler systems in several variables, that is, without any restriction on the matrix $A(\mathbf{z})$.

*Remark 3.4.* Theorems 3.3 also applies to inhomogeneous polynomial relations, for we can always turn an inhomogeneous relation into a homogeneous one by adding the constant function $f_0 \equiv 1$ to the system and replacing the matrix $A(\mathbf{z})$ by

$$
\left(\begin{array}{c|c}
1 & 0 \\
\hline
0 & A(\mathbf{z})
\end{array}\right).
$$

[^3]: The reader will take care that we use two totally different notions of regularity in this paper.