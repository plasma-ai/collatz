$3x+1$ map.

This stochastic model can be used to exactly describe the density of $\lambda$-stopping times, as follows. Let $\mathbb{P}[E]$ denote the probability of an event $E$.

**Theorem 3.1** (*$\lambda$-Stopping Time Density Formula*) *For the $3x+1$ function $T(n)$ the natural density $\mathbb{D}(S_\lambda(k))$ for integers having $\lambda$-stopping time at most $k$ is given exactly by the formula*

$$
\mathbb{D}(S_\lambda(k))=\mathbb{P}[V_\lambda(\omega)\leq k],
\tag{3.2}
$$

*in which $V_\lambda$ is the $\lambda$-stopping time random variable in the $3x+1$ multiplicative random product (MRP) model.*

**Proof.** In 1985 Rawsthorne [32, Theorem 1] proved a weaker version of this result, with $\mathbb{D}(S_\lambda(k))$ replaced by the lower asymptotic density $\underline{\mathbb{D}}(S_\lambda(k))$. The result, using natural density, is a special case of Borovkov and Pfeifer [10, Theorem 3]. $\blacksquare$

It is natural to apply the $3x+1$ MPR model with an initial condition added, which is a proxy for the expected behavior of the total stopping time. To do this we must allow variable $\lambda$ (as a function of $n$), in a range of parameters where there is no rigorous proof that the model behavior agrees with that of iteration of the map $T(n)$, namely for $\lambda=\alpha\log n$ with various $\alpha>1$. What is missing is a result saying that it accurately matches the behavior of iteration of the $3x+1$ map.

The behavior of the resulting probabilistic model is rigorously analyzable, as we discuss in the next subsection, cf. Theorem 3.2 below.

### 3.2. Additive Random Walk Model and Total Stopping Times

The $3x+1$ iteration takes $x_0=n$ and $x_k=T^{(k)}(n)$. In studying the iteration, it is often more convenient to use a logarithmic scale and set $y_k=\log x_k$ (natural logarithm) so that

$$
y_k=\log x_k:=\log T^{(k)}(n).
$$

Then we have

$$
y_{k+1}=
\begin{cases}
y_k+\log\frac{3}{2}+e_k & \text{if } x\equiv 1\pmod 2,\\
y_k+\log\frac{1}{2} & \text{if } x\equiv 0\pmod 2,
\end{cases}
\tag{3.3}
$$

with

$$
e_k:=\log\left(1+\frac{1}{3x_k}\right).
\tag{3.4}
$$

Here $e_k$ is small as long as $|x_k|$ is large.

Theorem 2.1 implies that if an integer is drawn at random from $[1,2^k]$ then its $k$-truncated parity sequence will be uniformly distributed in $\{0,1\}^k$. In consequence, equations (3.3) and (3.4) show that the quantities $\log T^{(k)}(n)$ (natural logarithm) can be modeled by a random