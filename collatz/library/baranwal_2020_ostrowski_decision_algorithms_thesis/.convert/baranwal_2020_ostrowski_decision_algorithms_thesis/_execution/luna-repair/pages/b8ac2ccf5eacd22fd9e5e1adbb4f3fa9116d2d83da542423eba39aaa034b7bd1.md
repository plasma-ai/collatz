parameters: a name for the numeration system, the *preperiod*, and the *period* of the continued fraction of $\alpha$. The **Walnut** version equipped with this implementation supports a new command `ost`. To create a numeration system based on some quadratic irrational $\alpha$, one can simply use the `ost` command with the desired parameters. An example is given below.

**Example 3.1.** To generate the Fibonacci numeration system, we have $\alpha = 1/\phi^2 = [0; 2, \bar{1}]$. So the preperiod is [0 2] and the period is [1]. Hence, we use the following command, which generates the required representation and addition automata.

`ost fib [0 2] [1];`

Now one can use this numeration system in predicates like usual:

`eval test "?msd_fib <predicate>";`

| Variable | Initialized value | Description |
|---|---|---|
| $q_0$ | $((0, 0), 0, 0)$ | Denotes a state of the NFA. |
| $Q$ | $\{q_0\}$ | Denotes the set of all states of the NFA. |
| $F$ | $\{\}$ | Denotes the set of final states of the NFA. |
| queue | $\{\}$ | BFS queue used to explore new states. |
| $\delta$ | $\{\}$ | Transition function for the NFA. |
| $\eta$ | Specified by Figure 2.3 | Transition function for the 4-input adder. |
| $d$ | $[d_1, \ldots, d_m, d_{m+1}, \ldots, d_{m+n}]$ | Continued fraction expansion of $\alpha$. |

Table 3.1: Global variables for the adder generation algorithm.

## 3.2 Generation Algorithm

To generate the 3-input adder for a given set of parameters: the preperiod and the period, we start simultaneously in all states in the 4-input automaton (see Figure 2.3) and traverse through the states that are reachable in a breadth-first fashion. This creates an NFA $M = (Q, \Sigma, \delta, q_0 \in Q, F \subseteq Q)$, which we later determinize and minimize to produce the final adder.

Let $\alpha$ be a quadratic irrational number, and let the continued fraction of $\alpha$ have preperiod $[d_1, \ldots, d_m]$ and period $[d_{m+1}, \ldots, d_{m+n}]$. A node (state) in the NFA is defined as a