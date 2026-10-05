*Proof.* Let $M = (Q, \Sigma, \delta, q_0, F)$ be a DFA accepting $L$. Let $T = (Q', \Sigma, \delta', q'_0, \Delta, \lambda)$ be a finite-state transducer, with output alphabet $\Delta$, and $\lambda : Q \times \Sigma \to \Delta^*$ the output function. We want to show that $T(L)$ is regular.

We do this by constructing an NFA-$\epsilon$ for $T(L)$. Define $M'' = (Q'', \Delta, \delta'', q''_0, F'')$ as follows:

$$
\begin{aligned}
Q'' &= Q \times Q' \times (\Sigma \cup \{\epsilon\}) \times \{0,1,\ldots,k\},\\
&\text{where } k = \max_{a\in\Sigma,\ q\in Q'} |\lambda(q,a)|,\\
q''_0 &= [q_0,q'_0,\epsilon,0],\\
\delta''([q,q',\epsilon,0],\epsilon) &= \{[q,q',b,0] : b\in\Sigma\},\\
\delta''([q,q',a,i-1],y_i) &= \{[q,q',a,i]\} \quad \text{for } 1\leq i\leq j\\
&\text{if } \lambda(q',a)=y_1y_2\cdots y_j,\\
\delta''([q,q',a,j],\epsilon) &= \{[\delta(q,a),\delta'(q',a),\epsilon,0]\}\\
&\text{if } \lambda(q',a)=y_1y_2\cdots y_j,\\
F'' &= \{[q,q',\epsilon,0] : q\in F\}.
\end{aligned}
$$

The idea behind this construction is as follows: if $w \in T(L)$, then there is a word $x \in L$ such that $w = T(x)$. Let $x = x_1x_2\cdots x_r$, with $x_i \in \Sigma$, and let $w_i \in \Delta^*$ be the output of $T$ on $x_i$, so that $w = w_1w_2\cdots w_r$. On input $w_i$, $M''$ simulates $M$ on the (guessed) word $x$; this is done in the first component of states of $M''$. $M''$ also simulates the computation of $T$ on $x$; this is done in the second component of states of $M''$. The third component is used to keep track of what letters of $x$ have been guessed; it is initially $\epsilon$. When a letter $a$ is guessed, it changes to $a$. The fourth component keeps track of how many letters of $w_i$ have been seen so far; it is initially $0$, and is incremented each time the next letter of $w_i$ is seen. Eventually the fourth component becomes $|w_i|$; at this point, there is an $\epsilon$-transition that resets the third component to $\epsilon$ and the fourth component to $0$, advancing the states in the first and second components at the same time.

The formal proof is a bit messy. Here is just a sketch: we claim that $T(L) = L(M'')$. First, let us prove that $T(L) \subseteq L(M'')$. If $w \in T(L)$, then there exists an $x \in L$ such that $w = T(x)$. Let $k_i = |w_i|$. Now on input $x$, $M$ successively enters states $p_0 = q_0$, $p_1,\ldots,p_r$, and $p_r \in F$. Also, $T$ enters states $p'_0 = q'_0$, $p'_1,\ldots,p'_r$ and emits outputs $w_1,w_2,\ldots,w_r$, where $w_i = \lambda(p'_{i-1},x_i)$. Then, on input $w$, $M''$ enters states

$$
\begin{aligned}
q''_0 ={}& [p_0,p'_0,\epsilon,0], [p_0,p'_0,x_1,0], \ldots, [p_0,p'_0,x_1,k_1],\\
&[p_1,p'_1,\epsilon,0], [p_1,p'_1,x_2,0], \ldots, [p_1,p'_1,x_2,k_2],\\
&\vdots\\
&[p_{r-1},p'_{r-1},\epsilon,0], [p_{r-1},p'_{r-1},x_r,0], \ldots, [p_{r-1},p'_{r-1},x_r,k_r],\\
&[p_r,p'_r,\epsilon,0],
\end{aligned}
$$

and this last state is an accepting state.