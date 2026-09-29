**Theorem 4.4.** Let $M=(a_0,a_1,\cdots,a_m)$.

(1) For general $M$, there exists a prime tuple $M_0$, and finite elementary tuples $(N_i:1\leq i\leq n)$ such that

$$M=M_0\triangleleft N_1\triangleleft N_2\cdots\triangleleft N_n,\tag{4.2}$$

where the inserting operations are executed from left to right. This expression is called a prime decomposition of $M$.

(2) $\kappa(M)=\kappa(M_0)$.

In general, the decomposition (4.2) is not unique, and neither is the prime tuple $M_0$. The character of $M$ is determined by any one of the prime tuples $M_0$, which are hence called the prime tuples of $M$. A tuple (resp. pattern) $M$ is called of type-$k$, if $\kappa(M)=(j,0)$, for some $j=1,\cdots,k-1$. According to Corollary 4.3 (1), there are only finite prime patterns of type-$k$. In particular, $\mathscr{E}$ is a prime pattern of type-$k$. Intuitively, all the patterns of type-$k$ can be constructed by inserting finite elementary patterns one by one to an initial prime pattern of type-$k$.

Come back to partial quotients $(a_n)$. Combining previous results, we get

**Theorem 4.5.** $\sup D_n<\infty$ (resp. $\inf D_n>-\infty$) if and only if there exists even (resp. odd) $m\geq -1$ such that $(a_0,a_1,\cdots,a_m)$ is of type-$k$ and $k\mid a_{m+2n}$ for all $n\geq 1$.

**Example 4.6.** In this example, we will explicitly calculate all the elementary patterns, prime patterns and prime patterns of type-$k$ when $k=2$.

**Proposition 4.7.** When $k=2$,

(1) A tuple $M$ is elementary if and only if its pattern is one of the following 7 $\gamma$ patterns (comma ‘,’s in pattern are omitted for simplicity): (00), (111), (0101), (1010), (011011), (110110), (101101).

(2) A tuple $M$ is prime if and only if its pattern is one of the following 16 patterns: $\mathscr{E},(0),(1),(11),(10),(01), (101), (110), (011), (010), (0110), (1101), (1011), (01101), (11011), (10110)$.

*Proof.* We will separate the proof into several steps. For the tuple $M=(a_0,\cdots,a_m)$, we set $M^h=(a_0,\cdots,a_h)$, for $-1\leq h\leq m$. Our first step is to build the relation between $\kappa(M^h)$ and $\kappa(M^{h+1})$. Using (4.1), the relation is shown by the following two tables: for $-1\leq h\leq m-1$,

(1) when $\pi(a_{h+1})=1$,

| $\kappa(M^h)$ | $\kappa(M^{h+1})$ |
|---|---|
| $(11)$ | $(10)$ |
| $(10)$ | $(01)$ |
| $(01)$ | $(11)$ |

(2) when $\pi(a_{h+1})=0$,

| $\kappa(M^h)$ | $\kappa(M^{h+1})$ |
|---|---|
| $(11)$ | $(11)$ |
| $(10)$ | $(01)$ |
| $(01)$ | $(10)$ |

Next we describe this relation algebraically. Digitize patterns first by defining a bijection $\Phi:\{(11),(10),(01)\}\to\mathbb{Z}/3,$

$$\Phi((11))=0,\quad \Phi((10))=1,\quad \Phi((01))=2.$$