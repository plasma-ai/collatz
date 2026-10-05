where all roots of $p_0(z)$ belong to $\{0\} \cup \mathcal{U}_k$. Equivalently, the $k$-denominator $\mathfrak{d}(z)$ of $f(z)$ has all its roots in $\{0\} \cup \mathcal{U}_k$.

(II) They show that any such series has the required decomposition.

We now give alternative arguments for both of these steps using our results. In particular, for $K = \overline{\mathbb{Q}}$, step I is immediate from Theorem 7.1 and our argument for step II is somewhat shorter. We also recover [16, Proposition 2 and Corollary 3] (Corollary 3 follows as in the proof of Proposition 7.9).

*10.1. Step (I)*

For $K = \overline{\mathbb{Q}}$, Theorem 7.1 immediately establishes Step (I). We now show how to extend the relevant part of Theorem 7.1 to arbitrary fields of characteristic 0.

Let $K$ be a field of characteristic 0 and let $f(z) = \sum_{n=0}^{\infty} a_n z^n \in K[[z]]$ be $k$-regular. Let $\mathfrak{d}(z)$ denote the Mahler denominator of $f(z)$ over $K$. We also know that the $k$-kernel of $f(z)$ generates a finite-dimensional $K$-vector space. In particular, there is some fixed $M > 0$ such that for every $j \in \{0, 1, \ldots, k^M - 1\}$, we have

$$
a_{k^M n+j} = \sum_{e<M} \sum_{i=0}^{k^e-1} c_{j,i,e} a_{k^e n+i} \quad \text{for } n \geq 0.
$$

For some $s \geq 0$, the power series $f(z), f(z^k), \ldots, f(z^{k^s})$ satisfy a Mahler system of the form (3.2) with some invertible matrix $A(z)$ with entries in $K(z)$. Let $R$ be a finitely generated $\mathbb{Z}$-algebra that contains:

(1) $a_0, \ldots, a_{k^M-1}$;

(2) the roots of $\mathfrak{d}(z)$ and the reciprocals of non-zero roots of $\mathfrak{d}(z)$;

(3) the structure constants $c_{i,j,e}$.

(4) the non-zero coefficients and their inverses of each polynomial appearing in either the numerator or denominator of an entry of $A(z)$.

Then by construction, $f(z) \in R[[z]]$. If $\mathfrak{p}$ is a prime ideal of $R$ and $g(z) \in R[[z]]$, then we let $g_{|\mathfrak{p}}(z)$ denote the power series in $R/\mathfrak{p}[[z]]$ obtained by reducing the coefficients of $g(z)$ modulo $\mathfrak{p}$. Then by construction, $f_{|\mathfrak{p}}(z)$ is a regular power series in $(R_{\mathfrak{p}}/\mathfrak{p}_{\mathfrak{p}})[[z]]$.

**Lemma 10.2.** *Let $\lambda \in R$ be a non-zero root of $\mathfrak{d}(z)$. Then $\lambda$ is a root of unity.*

*Proof.* Suppose that $\lambda$ is not a root of unity. Then, since the coefficients of $A(z)$ have only finitely many poles, there is some $n$ such that $\lambda^{k^n}$ is a regular point with respect to this Mahler system. We now take a $k$-Mahler equation

$$
q_0(z) f(z) = \sum_{i=1}^{L} q_i(z) f(z^{k^i}), \qquad q_0(z), q_1(z), \ldots, q_L(z) \in K[z]. \tag{10.1}
$$