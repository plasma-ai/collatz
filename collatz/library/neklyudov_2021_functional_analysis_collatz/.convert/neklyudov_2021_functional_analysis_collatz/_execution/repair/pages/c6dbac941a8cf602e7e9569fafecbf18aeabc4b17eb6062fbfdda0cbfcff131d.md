The operators $\mathcal{F}$ and $\mathcal{T}$ are adjoint to each other in Hardy space $H^2(D)$, where $D$ is an open unit disk (Lemma 4.3). We will mainly concentrate on the connections between between dynamical properties of operator $\mathcal{T}$ and Collatz conjecture. The main result is an upper bound on number of cycles of Collatz map $T$ by index of operator $Id-\mathcal{T}$ (Theorem 4.4). In spite of duality between operators $\mathcal{F}$ and $\mathcal{T}$ they seems to relate to Collatz conjecture in a non-equivalent way. The reason is that in the natural set-up for the criterion proved by Berg, Meinardus [3](Theorem 5) operator $\mathcal{F}$ must be considered on the larger space of holomorphic functions $A(D)$ (with topology of uniform convergence on compact subsets) since non-trivial fixed points of $\mathcal{F}$ do not belong to Hardy space $H^2(D)$.

Let $T:\mathbb{Z}\to\mathbb{Z}$ be the Collatz map (reduced) defined by

$$
T(n):=\left\{\begin{array}{rcl}
\frac{3n+1}{2}&,&n\in 2\mathbb{Z}+1\\
\frac{n}{2}&,&n\in 2\mathbb{Z}
\end{array}\right.
$$

and $H^2_{ber}(D)$ be a Bergman space on the open unit disk $D$. Define linear operator $\mathcal{T}:H^2_{ber}(D)\to H^2_{ber}(D)$ as follows

$$
\mathcal{T}f(z)=(Sf)(\sqrt{z})+\sqrt{z}(Af)(z^{\frac{3}{2}})
$$

where

$$
Sf(z):=\frac{f(z)+f(-z)}{2},\quad Af(z):=\frac{f(z)-f(-z)}{2}
$$

are symmetric and antisymmetric parts of $f$.

Consequently, we could deduce that

$$
\mathcal{T}(z^n):=z^{T(n)},\quad n\in\mathbb{Z}.
$$

It is easy to see that each cycle of the map $T$ corresponds to fixed point of the map $\mathcal{T}$ of polynomial form:

**Lemma 1.1.** *If $(n_1,n_2,\ldots,n_k)$ is a cycle of map $T$ then*

$$
\sum_{i=1}^{k}z^{n_i} \tag{1.1}
$$

*is a fixed point of operator $\mathcal{T}$. Furthermore, if $p$ is a fixed point $\mathcal{T}$ and $p$ is a polynomial then $p$ is of the form (1.1) up to kernel of $\mathcal{T}$ (see (2.1) below for the kernel of $\mathcal{T}$).*

*Proof.* It is trivial and omitted. \hfill$\square$

There are several natural questions which appears in connection with Lemma 1.1 and definition of operator $\mathcal{T}$. For instance, can we relate possible diverging trajectories corresponding to the map $T$ to fixed points of operator $\mathcal{T}$? Do there exists any other fixed points which does not correspond to cycles or diverging trajectories? Can we relate dynamic properties of operator $\mathcal{T}$ with dynamical properties of map $T$?

In this paper we give certain partial results to the questions above. We construct explicitly fixed point (actually countable number of them) of operator $\mathcal{T}$ corresponding to (hypothetical) diverging trajectory of the map $T$ (Lemma 2.4). We construct other fixed points of operator $\mathcal{T}$ independent of cycles or diverging trajectories (Theorem 2.3). The criteria to differ these classes of fixed points is an open problem. From the dynamical systems point of view we show that if map $T$ doesn’t have nontrivial cycles then operator $\mathcal{T}$ is hypercyclic on certain natural Banach space (Theorem 2.2). The question if $\mathcal{T}$ is chaotic (i.e. the set of periodic points is dense) is open.