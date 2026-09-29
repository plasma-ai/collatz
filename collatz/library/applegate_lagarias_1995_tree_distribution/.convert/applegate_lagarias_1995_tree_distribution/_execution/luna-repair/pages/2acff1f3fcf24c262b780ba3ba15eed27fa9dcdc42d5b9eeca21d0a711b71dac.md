that $p_m=0$ for all $m\geq L$. Now we can apply Chernoff’s theorem (as quoted in [Lagarias and Weiss 1992, p. 234]) with $N^{(i)}(l)$ draws to obtain the bound

$$
\begin{aligned}
\operatorname{Prob}\{N^{(i,j)}(l,l+1)\geq (1+\delta)E[p]N^{(i)}(l)\}
&\leq \exp(-\alpha N^{(i)}(l)),
\end{aligned}
\tag{4.3}
$$

where $\alpha=-g((1+\delta)E[p])$ with

$$
g(a):=\sup_{\theta\in\mathbb{R}}\left\{\theta a-\log\sum_{m=0}^{L}p_m e^{m\theta}\right\}.
$$

We check that $\alpha>0$. Certainly $g(a)\geq 0$, by taking $\theta=0$ above, and the strict convexity of

$$
\log\sum_{m=0}^{L}p_m e^{m\theta}
$$

allows one to check that for $a>E[p]$ the minimizer on the right side is not at $\theta=0$, hence $\alpha>0$.

Now combining (4.1), (4.2) and (4.3) we get

$$
\operatorname{Prob}\{N(k)>r^k\}\leq n^2k\exp(-\alpha(1+\delta)^k),
$$

valid for $k\geq k_0$. Decreasing $\alpha$ and $\delta$ towards 0 as necessary, we obtain the conclusion of part (i).

(ii) Suppose that $r<\rho$ is given. The assumption that the process is strictly branching guarantees that $N_i(t)\geq 2^t$ for all $t\geq 1$ and $1\leq i\leq n$. Now view a tree of depth $k$ as consisting of a rooted tree of depth $t$ that has $N(t)$ subtrees, each of depth $l:=k-t$, growing from each of its leaves. All of these subtrees grow independently, and each of them can have at most $r^k$ leaves, because the whole tree has $r^k$ leaves by hypothesis. Using the fact that $N_i(t)\geq 2^t$ for all $t\geq 1$, we obtain the bound

$$
\begin{aligned}
\operatorname{Prob}\{N_i(k)<r^k\}
&\leq \bigl(\operatorname{Prob}\{\text{depth-}l\text{ subtree has }<r^k\text{ leaves}\}\bigr)^{N_i(t)}\\
&\leq \left(\max_{1\leq j\leq n}\{\operatorname{Prob}\{N_j(l)<r^k\}\}\right)^{2^t}.
\end{aligned}
\tag{4.4}
$$

We choose $t=\alpha k$ for a small $\alpha$ and wish to bound the probability that a tree of depth $l=(1-\alpha)k$ has no more than $r^k$ leaves. Since $\mathbf{M}$ is positively regular and second moments exist, the Kesten–Stigum theorem [Kesten and Stigum 1966, Theorem 1] applies to give positive constants $u_i$ such that

$$
E[N_i(l)]=(u_i+o(1))\rho^l\quad\text{as }l\to\infty.
\tag{4.5}
$$

Furthermore, by the finite second moment assumption, there is a finite upper bound on the second moment of $N_i(l)/\rho^l$ valid for all $l\geq 1$ [Harris 1963, Theorem 9.2]. Hence by Chebyshev’s inequality there is a constant $\gamma<1$ such that

$$
\operatorname{Prob}\{N_i(l)<E[N_i(l)]\}\leq\gamma
$$

for all $l\geq 1$ and $1\leq i\leq n$. To apply this in (4.4), it suffices to arrange that $E[N_i(l)]>r^k$. Now (4.5) implies that there is a positive constant $c^*$ such that for $1\leq i\leq n$,

$$
E[N_i(l)]\geq c^*\rho^l
$$

for all $l\geq 1$. Write $r=\rho^{\bar c}$ with $0<\bar c<1$ and choose

$$
l=\bar c k-\log_2(c^*),
$$

the point being that with this choice we have

$$
E[N_j(l)]\geq c^*\rho^l\geq r^k
$$

for $1\leq j\leq n$, the last inequality depending on the fact that $\rho\geq 2$. Thus, for $1\leq j\leq n$, we get

$$
\operatorname{Prob}\{N_j(l)<r^k\}\leq\operatorname{Prob}\{N_j(l)<E[N_j(l)]\}\leq\gamma
$$

for all $l\geq 1$. Setting $\gamma=\exp(-\alpha^*)$, we get from (4.4) that

$$
\begin{aligned}
\operatorname{Prob}\{N(k)<r^k\}
&\leq \exp(-\alpha^*2^{k-l})\\
&=\exp(-\alpha^*c^*2^{(1-\bar c)k})\\
&\leq \exp(-\alpha(1+\delta)^k)
\end{aligned}
$$

with $\alpha>0$ and $\delta>0$. $\square$

## 5. APPLICATION TO $3x+1$ BRANCHING PROCESS MODELS

We consider now a “repeated branching process” model in which the model $\mathcal{B}[9]$ is grown to depth $k$, making $S(k)$ independent trials. The statistics that we are interested in are the minimum and