each arc in $\mathcal{G}^j$ corresponds an arc in $\Gamma^j$ and a place on this arc. The initial marking and the holding times of each of these places are zero. The firing times of transition $q_i^j$ are i.i.d. random variables with exponential distribution function of parameter $\lambda_i^j$.

We now construct a stochastic event graph $\Gamma^\dagger$ which is defined from $\Gamma$ and $\Gamma^j$, $j = 1, \ldots, n$, as follows: for all $j$, $1 \leq j \leq n$, we ‘replace’ transition $q_j$ in $\Gamma$ by the event graph $\Gamma^j$; all the places of $\Gamma$ are kept in $\Gamma^\dagger$ together with their initial marking; we take $\pi^\dagger(q_1^j)$ equal to the set $\pi(q_j)$ and $\sigma^\dagger(q_{n^j}^j)$ equal to $\sigma(q_j)$, for all $j = 1, \ldots, n$; finally, we add a new feedback arc from transition $q_{n^j}^j$ to transition $q_1^j$, for all $j$; the place on this arc is assigned one token in its initial marking and zero holding and lag times. This transformation is depicted in Figure 8.1. If the number of firings

Figure 8.1: Transformation of an event graph with PERT-exponential firing times

[[figure: three schematic event graphs labeled $\Gamma$, $\Gamma^j$, and $\Gamma^\dagger$]]

of transition $q_1^j$ initiated (respectively completed) by time $t$ in $\Gamma^\dagger$ is denoted $x_{j,1}^\dagger(t)$ (respectively $y_{j,1}^\dagger(t)$), then an immediate coupling argument shows that

$$
x_j(t) =_{\mathrm{st}} x_{j,1}^\dagger(t), \quad y_j(t) =_{\mathrm{st}} y_{j,1}^\dagger(t), \quad \forall t \geq 0, \quad \forall 1 \leq j \leq n,
$$

where the symbol $=_{\mathrm{st}}$ denotes equivalence in law.

Let $\mu^\dagger$ denote the initial marking of $\Gamma^\dagger$. Applying Theorem 8.12 to $\Gamma^\dagger$ implies that for all $t \geq 0$, and all $1 \leq j \leq n$, $x_{j,1}^\dagger(t)$ and $y_{j,1}^\dagger(t)$ are stochastically increasing and concave in the initial marking $\mu^\dagger \in \mathbb{N}^{|\mathcal{Q}^\dagger|}$. Consequently, $x_j(t)$ and $y_j(t)$ are stochastically increasing and concave in the initial marking $\mu \in \mathbb{N}^{|\mathcal{Q}|}$, $t \geq 0$, $1 \leq j \leq n$. ■

**Remark 8.19** It is easy to see that PERT-exponential distribution functions include Erlang distribution functions as a special case. Therefore one can approximate step functions with PERT-exponential distributions. Theorem 8.18 can be shown to hold when some of the firing times are deterministic, by using some adequate limiting argu-
ment. In the particular case when all firing times are deterministic and integer-valued, one can also prove the concavity of the counters by an immediate induction argument based on Formula (8.8). ■

## 8.2.5 Properties of Cycle Times

Throughout this subsection we suppose that the sequences of holding and firing times satisfy the joint stationary and ergodic assumptions of §7.3 and are integrable. We also