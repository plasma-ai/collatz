If $x$ is even, then we write $x = \mu(y)c$ and repeat the previous argument. We have now shown that every subword of length $2n+1$ of $\mathbf{t}$ appears in every subword of length $2R(n+1)$ of $\mathbf{t}$, and so the inequality $R(2n+1) \leq 2R(n+1)$ follows.

Next, we argue that $R(2n) \geq 2R(n+1)-1$ for $n \geq 2$. Call a subword $u$ of $\mathbf{t}$ an $n$-minimax block if $u$ contains all subwords of length $n$ of $\mathbf{t}$, but no proper subword of $u$ does. It follows that $|u| = R(n)$. Now let $g$ be an $(n+1)$-minimax block of length $R(n+1)$, and write $g = g'axb$, where $|x| = n-1$ and $a, b \in \{0, 1\}$. Then $axb$ is not a subword of $g'ax$, for otherwise $g$ would not be minimax. We claim the subword $\mu(g'ax)$ omits the subword $v := \bar{a}\mu(x)b$. Now $v$ is clearly odd, and since $|v| \geq 4$, it cannot also be even. If $v$ appears in $\mu(g'ax)$, then since $\mu(g'ax)$ is even, it must be that $\mu(g'ax)$ contains $a v \bar{b} = a\bar{a}\mu(x)b\bar{b} = \mu(axb)$. Hence $g'ax$ contains $axb$, a contradiction. It follows that $R(2n) > 2(R(n+1)-1)$, and so $R(2n) \geq 2R(n+1)-1$. Now $R(2n+1) > R(2n)$ by Theorem 10.9.2(a), and so $R(2n+1) \geq R(2n)+1 \geq 2R(n+1)$.

We have now shown

$$
\begin{aligned}
R(2n) &= 2R(n+1)-1,\\
R(2n+1) &= 2R(n+1)
\end{aligned}
$$

for $n \geq 2$. In view of the equalities $R(1) = 3$, $R(2) = 9$, $R(3) = 11$, the proofs of which are left to the reader, the desired result now follows by an easy induction.

Uniformly recurrent infinite words have many interesting properties, and can be defined in several equivalent ways. Suppose $T$ is a set of infinite words. We say $T$ is *closed under the shift* if, for all $\mathbf{x} \in T$ and all $k \geq 0$, we have $\mathcal{S}^k(\mathbf{x}) \in T$. An infinite word $\mathbf{x}$ is said to be *minimal* if the only closed subsets of $\text{Cl}(\text{Orb}(\mathbf{x}))$ that are closed under the shift are $\emptyset$ and $\text{Cl}(\text{Orb}(\mathbf{x}))$ itself. We show in a moment that an infinite word is minimal if and only if it is uniformly recurrent.

Suppose $\mathbf{x} = a_0a_1a_2 \cdots$ is recurrent, and $w$ is an arbitrary subword of $\mathbf{x}$ beginning at positions $i_1 < i_2 < \cdots$. We define $\gamma_{\mathbf{x}}(w) = \sup_{n\geq 0}(i_{n+1}-i_n)$, where $i_0 := -1$. Thus, $\gamma_{\mathbf{x}}(w)$ measures the maximum distance between successive occurrences of $w$ in $\mathbf{x}$. We define $\gamma_{\mathbf{x}}(n) = \max_{w\in\text{Sub}_{\mathbf{x}}(n)}\gamma_{\mathbf{x}}(w)$. If $\gamma_{\mathbf{x}}(n) < \infty$ for all $n$, then we say $\mathbf{x}$ has the *bounded gap property*.

We now show that a sequence is uniformly recurrent if and only if it is minimal, if and only if it has the *bounded gap property*.

**Theorem 10.9.4** *Let $\mathbf{x} = a_0a_1a_2 \cdots$ be an infinite sequence over a finite alphabet. Then the following properties are equivalent.*

*(a) The sequence $\mathbf{x}$ is minimal.*

*(b) For every sequence $\mathbf{y}$, if $\mathbf{y} \in \text{Cl}(\text{Orb}(\mathbf{x}))$, then $\mathbf{x} \in \text{Cl}(\text{Orb}(\mathbf{y}))$.*