**Theorem 4.1.8 (Myhill–Nerode)** *The following three statements are equivalent:*

*(a) $L$ is a regular language;*

*(b) There exists a right-invariant equivalence relation $E$ of finite index such that $L$ is the union of some of $E$'s equivalence classes;*

*(c) The Myhill–Nerode equivalence relation $R_L$ is of finite index.*

*Proof.* (a) $\Longrightarrow$ (b): Let $L$ be accepted by a DFA $M$, where $M = (Q, \Sigma, \delta, q_0, F)$. Let $E$ be the equivalence relation defined by $x E y$ if and only if $\delta(q_0, x) = \delta(q_0, y)$. Then $E$ is right-invariant, since

$$\delta(q_0, xz) = \delta(\delta(q_0, x), z) = \delta(\delta(q_0, y), z) = \delta(q_0, yz)$$

for all $z \in \Sigma^*$. The relation $E$ is of finite index, since it is bounded above by $\operatorname{Card} Q$. Also, we have $L = \bigcup_{\delta(q_0,x)\in F} [x]$, where $[x]$ is the equivalence class containing $x$.

(b) $\Longrightarrow$ (c): We show that $E$ is a refinement of $R_L$; that is, each equivalence class of $E$ is contained in some equivalence class of $R_L$. Thus the index of $R_L$ is less than or equal to the index of $E$, and hence $R_L$ is finite.

Let $x E y$. Since $E$ is right-invariant, we have $xz E yz$. Since $L$ is the union of some of $E$'s equivalence classes, we have $xz \in L$ if and only if $yz \in L$. Hence $x R_L y$. Hence each equivalence class of $E$ is contained in an equivalence class of $R_L$.

(c) $\Longrightarrow$ (a): We build a DFA $M = (Q, \Sigma, \delta, q_0, F)$ accepting $L$. Let $Q$ be the finite set of equivalence classes of $R_L$, and define $\delta([x], a) = [xa]$ for $x \in \Sigma^*$, $a \in \Sigma$. Let $q_0 = [\epsilon]$ and $F = \{[x] : x \in L\}$. Since $R_L$ is right-invariant, the definition is consistent, and it is easy to see that $M$ accepts $L$. $\blacksquare$

**Corollary 4.1.9** *The DFA with the minimum number of states accepting a regular language $L$ is given by $M$ in the last paragraph of the previous proof, and is unique up to renaming of the states.*

*Proof.* Left to the reader as Exercise 4. $\blacksquare$

We finish this section with a technical lemma that will prove useful in Chapter 11. We say a DFA $M$ is *minimal* if it has the smallest number of states among all DFAs $M'$ with $L(M') = L(M)$.

**Lemma 4.1.10** *Let $L$ be a regular language, and $A = (Q, \Sigma, \delta, q_0, F)$ a minimal DFA accepting $L$. Define $A_q = \{x \in \Sigma^* : \delta(q_0, x) = q\}$. Then each $A_q$ can be expressed as a finite boolean combination of sets of the form $L/\{w\}$ for $w \in \Sigma^*$. Moreover, $L = \bigcup_{q \in F} A_q$.*

*Proof.* Since $A$ is minimal, for each pair of distinct states $(q, q')$ there exists a string $w = w_{qq'}$ such that $\delta(q, w) \in F$ and $\delta(q', w) \notin F$, or $\delta(q, w) \notin F$ and $\delta(q', w) \in F$.