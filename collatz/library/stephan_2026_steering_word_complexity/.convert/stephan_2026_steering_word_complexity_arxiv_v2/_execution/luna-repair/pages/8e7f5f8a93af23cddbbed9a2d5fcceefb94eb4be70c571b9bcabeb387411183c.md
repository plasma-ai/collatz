Lemma 2.8 is the estimate the kernel (K) will improve: from the exponential base $2^{-1}$ to an arbitrary base $\theta<1$. Two unconditional theorems already drop out of Stage 0.

**Theorem 2.9 (Aperiodicity).** *The steering word $T$ is not eventually periodic.*

*Proof.* If $t_{n+p}=t_n$ for all $n\geq N$ with $p\geq 1$, then at $a=\max(N,2)$ and $c=a+p$ there is a repetition of every length $k$. Taking $k=3^{c+1}$ contradicts the growth ceiling $2^{k+c+1}\leq 3^{c+1}$ of Proposition 2.5, since $3^{c+1}<2^{3^{c+1}}$. (Aperiodicity of this family is also a special case of [DN05, Lemma 1].) ∎

**Theorem 2.10 (Complexity floor).** *For all $k$,*

$$
41k \leq 24p_T(k)+72,\qquad\text{i.e.}\qquad p_T(k)\geq \frac{41}{24}k-3\approx 1.708k.
$$

*Proof.* By Proposition 2.5 and the certified estimate $3^{41}\leq 2^{65}$ (which encodes $\log_2 3\leq 65/41$), a repetition of length $k$ at $2\leq a<c$ forces $41k\leq 24c+24$. Hence the windows starting at $2,3,\ldots,C$ with $C=\lfloor(41k-25)/24\rfloor$ are pairwise distinct as factors, giving at least $C-1$ distinct length-$k$ factors; comparing with the total count $p_T(k)$ and simplifying yields the stated inequality. ∎

**Remark 2.11.** The constant intrinsic to the method is $1/\log_2(3/2)\approx 1.7095$; the rational slope $41/24\approx 1.7083$ formalized here is the certified rounding of it obtained from the integer certificate $3^{41}\leq 2^{65}$. In either form the bound lies strictly above the Morse–Hedlund floor $k+1$ valid for every aperiodic word [MH38]. A lower bound of exactly this shape, with the constant $1/\log_2(3/2)$, is due to Dubickas [Dub09] for the digit words of $\lceil(p/q)^n\rceil$; the present statement is its transfer to the nearest-integer steering word of the orbit of 1.

**The parity word.** The primary target is the five-letter word $T$, not its binary reduction $b$. Since $b$ is a letter-to-letter image of $T$ we have $p_T(k)\geq p_b(k)$, so Theorem 2.10 says nothing about $p_b$. What survives is a dichotomy.

**Proposition 2.12 (Parity dichotomy).** *A length-$k$ repetition of the parity word $b$ at positions $a,c$ either lifts to a repetition of $T$ (so Theorem 2.10 applies), or the two windows first disagree at some step $j<k$ at which the steering letters differ by a nonzero even amount.*

*Proof.* If the $T$-windows agree, we are in the first case. Otherwise let $j$ be the least index of disagreement; there $b_{a+j}=b_{c+j}$ forces $t_{c+j}-t_{a+j}$ even, and it is nonzero by choice of $j$. ∎

*Remark 2.13.* While the two orbit windows remain $T$-synchronized their $\varepsilon$-difference expands by exactly $3/2$ per step,

$$
\varepsilon_{c+j}-\varepsilon_{a+j}=(3/2)^j(\varepsilon_c-\varepsilon_a).
$$

Consequently a *maximal* desynchronization $|t_{c+j}-t_{a+j}|=4$ after $j$ synchronized steps certifies $|\varepsilon_c-\varepsilon_a|\geq (2/3)^{j+1}$, whereas a minimal one $|t_{c+j}-t_{a+j}|=$