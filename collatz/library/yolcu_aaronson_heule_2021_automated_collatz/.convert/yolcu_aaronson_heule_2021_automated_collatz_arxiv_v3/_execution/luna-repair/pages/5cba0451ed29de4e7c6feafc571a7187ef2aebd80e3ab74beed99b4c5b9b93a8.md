Table 1: Smallest proofs found for termination of subsystems of $\mathcal{T}$ in under 30 seconds. The columns show the matrix dimension $D$ and the maximum number $V$ of distinct coefficients that appear in the matrices, along with the median time to find an entire termination proof across 25 repetitions for the fixed $D$ and $V$.

| Rule removed | Natural |  |  | Arctic |  |  |
|---|---:|---:|---:|---:|---:|---:|
|  | $D$ | $V$ | Time | $D$ | $V$ | Time |
| $\mathtt{f}\triangleright\to\triangleright$ | 3 | 4 | 1.42s | 3 | 5 | 15.95s |
| $\mathtt{t}\triangleright\to\mathtt{2}\triangleright$ | 1 | 2 | 0.27s | 1 | 3 | 0.28s |
| $\mathtt{f0}\to\mathtt{0f}$ | 4 | 2 | 0.92s | 3 | 4 | 2.46s |
| $\mathtt{f1}\to\mathtt{0t}$ | 1 | 3 | 0.50s | 1 | 4 | 0.51s |
| $\mathtt{f2}\to\mathtt{1f}$ | 1 | 2 | 0.38s | 1 | 3 | 0.39s |
| $\mathtt{t0}\to\mathtt{1t}$ | 4 | 3 | 1.20s | 3 | 4 | 0.87s |
| $\mathtt{t1}\to\mathtt{2f}$ | 5 | 2 | 0.89s | 4 | 3 | 0.84s |
| $\mathtt{t2}\to\mathtt{2t}$ | 4 | 4 | 10.00s | 2 | 5 | 0.62s |
| $\triangleleft\mathtt{0}\to\triangleleft\mathtt{t}$ | 2 | 2 | 0.40s | 2 | 3 | 0.42s |
| $\triangleleft\mathtt{1}\to\triangleleft\mathtt{ff}$ | 3 | 3 | 0.53s | 3 | 4 | 0.57s |
| $\triangleleft\mathtt{2}\to\triangleleft\mathtt{ft}$ | 4 | 4 | 7.51s | 4 | 3 | 4.04s |

function $T$ with the same overall dynamics as $C$. Taking this idea further by performing as many divisions by $2$ as possible leads to the so-called Syracuse function $\mathrm{Syr}\colon 2\mathbb{N}+1\to2\mathbb{N}+1$, defined as

$$\mathrm{Syr}(n)=\frac{3n+1}{2^k},\quad\text{where }k=\max\{k\in\mathbb{N}^{+}\mid 2^k\text{ divides }3n+1\}.$$

The Syracuse function maps each odd number to the next odd number in its Collatz trajectory. In this sense, it has the same overall dynamics as the Collatz functions $C$ or $T$ we have previously defined, i.e., $\mathrm{Syr}$ is convergent if and only if $C$ or $T$ is convergent. The function $T$ takes fewer steps than $C$ to reach $1$ and can be thought of as an accelerated Collatz function, making the Syracuse function a further accelerated version. Reducing the number of steps towards convergence is of interest mainly because the existence of various kinds of termination proofs is dependent on the derivational complexity[^10] of the rewriting system staying below certain thresholds [HL89]. For instance, given a rewriting system, if its termination can be proved in a single-step via natural matrix interpretations then its derivational complexity is at most exponential [EWZ08]. Similarly, a single-step termination proof via arctic matrix interpretations implies a linear derivational complexity [KW09]. Thus, it can be preferable to work with an alternative rewriting system with smaller derivational complexity that still simulates the dynamics of the Collatz function.

Expressing the Syracuse function as a generalized Collatz function would require infinitely many cases to account for all of the possible appearances of $2^k$ as the denominator with different values of $k$. As a result, we are unable to simulate it with a finite rewriting system. Nevertheless, we may compromise and accelerate the Collatz function by a smaller amount.

[^10]: Derivational complexity is defined as the maximal length of rewrite sequences in the system as a function of the length of the initial string in the sequence.