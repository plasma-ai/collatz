$\{g(a,t)=0\}$ is Borel measurable. Let $(a,t)\in\mathbb{R}^{2}\times[0,1]$ be such that $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])\cap A=\emptyset$. Since $A$ is compact, for each $\eta\in[0.5,1]\cup[-1,-0.5]$ we see that $a+\eta v_t\notin A$ and therefore there exists positive number $r(\eta)>0$ such that $B(a+\eta v_t,r(\eta))\cap A=\emptyset$. We know that the segment $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])$ is compact, therefore there exist positive number $r>0$ such that $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])^r\cap A=\emptyset$, where $([a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t])^r$ is the $r$-neighbourhood of $[a+0.5v_t,a+v_t]\cup[a-0.5v_t,a-v_t]$. Then it is easy to see that there exist two positive numbers $r(a),r(t)$ such that for each $(a',t')\in\mathbb{R}^{2}\times[0,1]$ with $|a'-a|<r(a)$ and $|t'-t|<r(t)$ we have

$$
([a+0.5v_{t'},a+v_{t'}]\cup[a-0.5v_{t'},a-v_{t'}])\cap A=\emptyset.
$$

This shows that $\{g_A(a,t)=0\}$ is in fact an open set and therefore $g_A$ is measurable.

Now let $A=(A_3\times A_2)\cup(A_3\times A_2+(0,\pm1))\cup(A_3\times A_2+(\pm1,0))\cup(A_3\times A_2+(\pm1,\pm1))$ (there are in total 9 translated copies of $A_3\times A_2$) and $\alpha=\log 2/\log 3$. In what follows we omit the subscript $A$ in $g_A$.

Suppose the uniform sparseness condition does not hold. We shall restrict to the special case when $u\in[1,3)$ and the general case follows similarly. We see that there is a positive number $\rho$, a sequence $\{l_k\}_{k\geq 1}$ of lines with slope $\{u_k\}_{k\geq 1}\subset[1,3)$, a sequence $\{a_k\}_{k\geq 1}\subset A_3\times A_2$ of points with $a_k\in l_k,k\geq 1$ and sequences of integers $N_k,n_k$ with $N_k\to\infty$ such that

$$
\frac{1}{N_k}\#W(l_k,a_k)\cap[n_k+1,n_k+N_k]\geq\rho>0.
$$

For convenience, we have written $W(l_k,a_k)$ for $W(l_k\cap A,a_k)$. Since we are always considering the intersection, it is possible to drop the $\cap A$ without causing confusions. Denote $t_k=\log u_k/\log 3\in[0,1)$. Now we define a dynamical system $(U,S,\mu)$ according to this initial choice of $a_k,l_k$. First we set $U=[0,1]^2\times[0,1]$. Let $a=(x,y)\in A_3\times A_2$ and $\theta\in[0,1)$

$$
S(a,\theta)=(T((x,y),\theta),R_\alpha(\theta)),
$$

$$
T((x,y),\theta)=
\begin{cases}
(x,2y\mod 1), & \text{if }\theta+\alpha\leq 1\\
(3x\mod 1,2y\mod 1), & \text{if }\theta+\alpha>1.
\end{cases}
$$

We notice that for any $a\in A$ and any $t\in[0,1]$ the orbit of $(a,t)$ always lies in $(A_3\times A_2)\times[0,1]$. Having defined the dynamics we now construct a measure. Denote $x_k=(a_k,t_k)$. For each $k$ we construct the following measure in $\mathcal{P}(U)$.

$$
\mu_k=\frac{1}{N_k}\sum_{i=n_k+1}^{n_k+N_k}\delta_{S^i(x_k)}.
$$

Then by taking a sub-sequence if necessary we assume that

$$
\mu_k\longrightarrow\mu
$$

weakly in $\mathcal{P}(U)$. This measure $\mu$ is not necessarily $S$-invariant because it might give positive measure on the discontinuities of $S$. If we identify $[0,1]^2$ with $\mathbb{R}^2/\mathbb{Z}^2=\mathbb{T}^2$ then $S$ is discontinuous precisely at points $(a',t')$ with $t'=1-\alpha$. This is where we are about to choose a different multiplication map for the $[0,1]^2$ component. However it is easy to see that the projection of $\mu$ onto the $[0,1]$ component is precisely the Lebesgue measure because $\alpha\notin\mathbb{Q}$ and $R_\alpha$ is uniquely ergodic. Thus $S$ is $\mu$-a.e. continuous and therefore $\mu$ is $S$-invariant (see Theorem 3.3, statement