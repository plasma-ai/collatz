For this function we also have analogues of the other two functions above. We define the $5x+1$ function $T_5(n)$ (or $5x+1$ map), given by

$$
T_5(n)=\left\{\begin{array}{ll}
\dfrac{5n+1}{2} & \text{if } n\equiv 1\;(\bmod 2),\\[6pt]
\dfrac{n}{2} & \text{if } n\equiv 0\;(\bmod 2).
\end{array}\right.
\tag{1.5}
$$

It is defined on the set of all integers.

The second function, the accelerated $5x+1$ function $U_5(n)$, is defined on the domain of all odd integers, and removes all powers of $2$ at each step. It is given by

$$
U_5(n)=\frac{5n+1}{2^{ord_2(5n+1)}},
\tag{1.6}
$$

in which $ord_2(n)$ counts the number of powers of $2$ dividing $n$.

The long-term dynamics under iteration of the $5x+1$ map on the integers is conjecturally quite different from the $3x+1$ map. It is conjectured that a density one set of integers belong to divergent trajectories, ones with $|T^{(k)}(n)|\to\infty$. It is also conjectured that there are a finite number of periodic orbits, which include the orbits $\{1,3,8,4,2\}$ and $\{13,33,83,208,104,52,26\}$ on the positive integers and the orbit $\{-1,-2\}$ on the negative integers. An infinite number of trajectories eventually enter one of these orbits, but the set of all integers entering each of these orbits is believed to have density zero.

### 1.3. Stochastic models

This paper is concerned with probabilistic models for the behavior of the $3x+1$ function iterates, and for comparison, the $5x+1$ function iterates. The absence of rigorous analysis of the long-term behavior under iteration of these functions provides one motivation to formulate probabilistic models of the behavior of the $3x+1$ map and $5x+1$ map. These models can make predictions that can be compared to empirical data, which, by uncovering discrepancies, may lead to the discovery of new hidden regularities in their behavior under iterations. Note that both the $3x+1$ map and the $5x+1$ map have the positive integers and negative integers as invariant subsets; thus their dynamics can be studied separately on these domains. The original problems concern their dynamics restricted to the positive integers.

Here we survey what is known about iteration of these maps, in frameworks which have a probabilistic interpretation. A great deal is known about the initial behavior of the iteration of the $3x+1$ map and $5x+1$ map; such results are summarized in §2 and §7, respectively. Here some models for the $5x+1$ problem are new, developed in parallel with models in Lagarias and Weiss [23]. The major unsolved questions have to do with the behavior of long term aspects of the iterations. It is here that stochastic models have an important role to play. We present models for forward iteration of the map which are of random walk or Markov process type, and