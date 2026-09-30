(3) Operation of insertion: for tuples $M=(a_0,\cdots,a_m)$, $N=(b_0,\cdots,b_n)$, and $-1\leq j\leq m$, define

$$
M\triangleleft_j N=(a_0,a_1,\cdots,a_j,b_0,b_1,\cdots,b_n,a_{j+1},\cdots,a_m),
$$

i.e. the tuple induced by inserting $N$ into $M$ after $a_j$ (or before $a_0$ if $j=-1$). The subscript $j$ in $\triangleleft_j$ may be omitted if we do not care where the tuple is inserted.

(4) If $M=M_0\triangleleft N$, $N$ is called a sub-tuple of $M$ and proper if $N\neq M$. When $N$ is a sub-tuple of $M$, we also say $M$ contains $N$.

(5) A non-empty tuple $N$ is called elementary if $N$ is null, in the sense that $\kappa(M)=\kappa(M\triangleleft_jN)$ for each tuple $M$ and for each $-1\leq j\leq m$, and minimal in the sense that $N$ does not contain a proper null sub-tuple.

(6) A tuple containing no elementary tuples is called prime.

In particular, $\kappa(\mathscr{E})=(1,0)$. It is easy to see that $\kappa(M)$ depends only on the pattern $\pi(M)$. Hence as far as we are concerned, $M$ is not different from $\pi(M)$.

**Lemma 4.2.** Let $M=(a_0,\cdots,a_m)$. If $m\geq(k^2-1)!-1$, then $M$ contains at least one elementary tuples with length $\leq(k^2-1)!-1$.

*Proof.* Note that since consecutive $q_n^M$ are coprime, $\kappa(M)\neq(0,0)$. Put

$$
P_k=\{(N_1,N_2):N_1,N_2\in\{0,1,\cdots,k-1\}\text{ and }(N_1,N_2)\neq(0,0)\}.
$$

Then $\#P_k=k^2-1$. Denote $P_k=\{p_1,\cdots,p_{k^2-1}\}$. Set

$$
Q_k=\{(p_{\sigma(1)},p_{\sigma(2)},\cdots,p_{\sigma(k^2-1)}):\sigma\in S_{k^2-1}\},
$$

where $S_n$ is the collection of permutations on $\{1,2,\cdots,n\}$. Then $\#Q_k=(k^2-1)!$.

For $a\in\mathbb{N}$, $p=(N_1,N_2)\in P_k$, define $T_a:P_k\to P_k$, $T_a((N_1,N_2))=(N_2,\pi(aN_2+N_1))$. It is easy to check $T_a$ is a bijection. Hence for $q=(p_{\sigma(1)},p_{\sigma(2)},\cdots,p_{\sigma(k^2-1)})\in Q_k$,

$$
T_a(q):=(T_a(p_{\sigma(1)}),T_a(p_{\sigma(2)}),\cdots,T_a(p_{\sigma(k^2-1)}))\in Q_k.
$$

For $M=(a_0,\cdots,a_m)$ with $m\geq(k^2-1)!-1$, fix any $q\in Q_k$ and consider the collection

$$
C_k:=\left(q,T_{a_0}(q),T_{a_1}\circ T_{a_0}(q),\cdots,T_{a_m}\circ T_{a_{m-1}}\circ\cdots\circ T_{a_0}(q)\right).
$$

Since $\#C_k=m+2\geq(k^2-1)!+1$, there exist $m_1>m_2\geq0$, such that

$$
T_{a_{m_1}}\circ\cdots\circ T_{a_0}(q)=T_{a_{m_2}}\circ\cdots\circ T_{a_0}(q).
$$

Then it is easy to see $(a_{m_2+1},a_{m_2+2}\cdots,a_{m_1})$ is elementary. $\square$

**Corollary 4.3.**

(1) There are only finite elementary or prime patterns.

(2) For any $l\geq0$, there exists $n\geq1$, such that $(\overbrace{l,\cdots,l}^{n})$ is elementary.

*Proof.* By Lemma 4.2, every pattern with length $\geq(k^2-1)!$ has a proper sub-tuple that is elementary. Hence, all the elementary or prime patterns have length $\leq(k^2-1)!-1$, which implies (1). For (2), we take $M=(\overbrace{l,\cdots,l}^{N})$ for some $\overline{N}\geq(k^2-1)!-1$. Then $M$ contains an elementary tuple. Note that all the sub-tuple of $M$ is in the form $(\overbrace{l,\cdots,l}^{n})$. That concludes (2). $\square$

We now present a decomposition theorem.