**Fact 1.** There exist infinitely many $r$-tuples $\mathbf{k} \in V_+^\perp$ such that

$$
\mathcal{Z}_0(\mathbf{k}) := \{l \in \mathcal{Z}_0 : \exists l' \in \mathcal{Z}_0, \mathbf{k}_{l'} - \mathbf{k}_l = \mathbf{k}\}
\tag{8.11}
$$

is a piecewise syndetic set.

Recall that $\mathcal{Z}_0$ is piecewise syndetic. Let $B$ be a bound for $\mathcal{Z}_0$ and $e \geq 0$ be an integer. We set

$$
\mathcal{K}_e := \{\mathbf{k}_{l'} - \mathbf{k}_l : (l, l') \in \mathcal{Z}_0^2, l' - l \in [e, e + B - 1]\}.
$$

Since $\mathbf{k}_l, \mathbf{k}_{l'} \in V_+^\perp$ and $\mathbf{k}_l \leq \mathbf{k}_{l'}$, $\mathcal{K}_e \subset V_+^\perp$. Furthermore, it follows from Property (ii) of Definition 7.4 that $\mathcal{K}_e$ is finite. Consider the set

$$
\mathcal{Z}_e := \{l \in \mathcal{Z}_0 : \exists l' \in \mathcal{Z}_0, l' - l \in [e, e + B - 1]\}.
$$

By Property (iii) of Lemma 6.2, $\mathcal{Z}_e$ is piecewise syndetic. Since

$$
\mathcal{Z}_e \subset \bigcup_{\mathbf{k} \in \mathcal{K}_e} \mathcal{Z}_0(\mathbf{k}),
$$

it follows from Property (ii) of Lemma 6.2 that at least one of the sets $\mathcal{Z}_0(\mathbf{k})$, $\mathbf{k} \in \mathcal{K}_e$, is piecewise syndetic. When $e' \gg e$, then $\mathcal{K}_{e'} \cap \mathcal{K}_e = \emptyset$. Thus, letting $e$ run through $\mathbb{N}$, we obtain that there exist infinitely many $\mathbf{k} \in V_+^\perp$ such that $\mathcal{Z}_0(\mathbf{k})$ is piecewise syndetic. This proves Fact 1.

Recall that we let $\mathcal{A}$ denote the subring of $\overline{\mathbb{Q}}(\mathbf{z})$ made of rational functions with no poles in the set $\{T_{\mathbf{k}_l}\boldsymbol{\alpha} : l \in \mathbb{N}\}$ (cf. Section 8.1). Given $\mathbf{k} \in V_+^\perp$, we define an action from the (additive) monoid $V_+^\perp$ to $\mathcal{A}[\mathbf{Y}]$ by:

$$
\sigma_{\mathbf{k}} :
\begin{cases}
\mathcal{A}[\mathbf{Y}] &\longrightarrow \mathcal{A}[\mathbf{Y}] \\
P(\mathbf{Y}, \mathbf{z}) &\longmapsto P(\mathbf{Y}\mathbf{R}_{\mathbf{k}}(\mathbf{z}), T_{\mathbf{k}}\mathbf{z}).
\end{cases}
$$

Note that the map $\sigma_{\mathbf{k}}$ is well-defined. Indeed, we already observed that the coordinates of $\mathbf{R}_{\mathbf{k}}(\mathbf{z})$ belong to the ring $\mathcal{A}$ for all $\mathbf{k} \in \mathbb{N}^r$. Furthermore, it follows from (7.11) that, for any $\mathbf{k}, \mathbf{k}' \in V_+^\perp$,

$$
\sigma_{\mathbf{k}+\mathbf{k}'} = \sigma_{\mathbf{k}} \circ \sigma_{\mathbf{k}'}.
\tag{8.12}
$$

We also let

$$
\mathcal{K} := \{\mathbf{k} \in V_+^\perp : \mathcal{Z}_0(\mathbf{k}) \text{ is piecewise syndetic}\}.
$$

Note that if $\mathbf{k} \in \mathcal{K}$, then the set $\mathcal{Z}_0(\mathbf{k})$ is nonempty and thus the definition of $\mathcal{Z}_0(\mathbf{k})$ implies the existence of $l, l' \in \mathcal{Z}_0$ such that $\mathbf{k} = \mathbf{k}_{l'} - \mathbf{k}_l$.

**Fact 2.** For all $\mathbf{k} \in \mathcal{K}$, $\sigma_{\mathbf{k}}(\mathcal{I}_{\mathcal{Z}_0}) \subset \mathcal{I}_{\mathcal{Z}_0}$.

Let $P \in \mathcal{I}_{\mathcal{Z}_0}$, $\mathbf{k} \in \mathcal{K}$, and $l \in \mathcal{Z}_0(\mathbf{k})$. Let $l' \in \mathcal{Z}_0$ be such that $\mathbf{k}_{l'} = \mathbf{k} + \mathbf{k}_l$. Then, we have

$$
\begin{aligned}
\sigma_{\mathbf{k}}(P)(\mathbf{R}_{\mathbf{k}_l}(\boldsymbol{\alpha}), T_{\mathbf{k}_l}(\boldsymbol{\alpha}))
&= P(\mathbf{R}_{\mathbf{k}_l}(\boldsymbol{\alpha})\mathbf{R}_{\mathbf{k}}(T_{\mathbf{k}_l}\boldsymbol{\alpha}), T_{\mathbf{k}}T_{\mathbf{k}_l}\boldsymbol{\alpha}) \\
&= P(\mathbf{R}_{\mathbf{k}_l+\mathbf{k}}(\boldsymbol{\alpha}), T_{\mathbf{k}+\mathbf{k}_l}\boldsymbol{\alpha}) \\
&= P(\mathbf{R}_{\mathbf{k}_{l'}}(\boldsymbol{\alpha}), T_{\mathbf{k}_{l'}}\boldsymbol{\alpha}) \\
&= 0.
\end{aligned}
$$

Thus, $\sigma_{\mathbf{k}}(P)$ belongs to the ideal $\mathcal{I}_{\mathcal{Z}_0(\mathbf{k})}$. Since $\mathcal{Z}_0(\mathbf{k})$ is piecewise syndetic, the minimality of $\mathcal{Z}_0$ implies that $\mathcal{I}_{\mathcal{Z}_0(\mathbf{k})} = \mathcal{I}_{\mathcal{Z}_0}$, which proves Fact 2.

**Fact 3.** Let $P \in \mathcal{I}_{\mathcal{Z}_0}$ be such that $P = \sigma_{\mathbf{k}}(Q)$ for some $Q \in \mathcal{A}[\mathbf{Y}]$ and $\mathbf{k} \in \mathcal{K}$. Then $Q \in \mathcal{I}_{\mathcal{Z}_0}$.