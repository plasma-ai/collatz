21. Let $f_w(n) = e_{2;w}(n)$. Show that

$$
\begin{aligned}
f_1(3n) &= 2f_1(n) - 2f_{11}(n) + f_{111}(n) - 2f_{1011}(n) \\
&\quad + f_{11011}(n) - 2f_{101011}(n) + f_{1101011}(n) - \cdots \\
&= 2f_1(n) - 2\sum_{i\geq 0} f_{(10)^i11}(n) + \sum_{i\geq 0} f_{11(01)^i1}(n).
\end{aligned}
$$

22. Define two sequences of polynomials $P_n(x)$ and $Q_n(x)$ as follows: $P_0(x) = Q_0(x) = 1$, and for $n \geq 1$,

$$
\begin{aligned}
P_{n+1}(x) &= P_n(x) + x^{2^n} Q_n(x), \\
Q_{n+1}(x) &= P_n(x) - x^{2^n} Q_n(x).
\end{aligned}
$$

Prove the following:

(a) $Q_n(x) = (-1)^n x^{2^{n-1}} P_n(-1/x)$ for $n \geq 0$.

(b) $P_{n+1}(x) = P_n(x^2) + xP_n(-x^2)$ for $n \geq 0$.

(c) $Q_{n+1}(x) = Q_n(x^2) + xQ_n(-x^2)$ for $n \geq 1$.

(d) $|P_n(e^{i\theta})|^2 + |Q_n(e^{i\theta})|^2 = 2^{n+1}$ for $n \geq 0$, $\theta$ real.

(e) $P_{m+n+1}(x) = P_m(x)P_n(x^{2^{m+1}}) + x^{2^m}Q_m(x)P_n(-x^{2^{m+1}})$ for $m,n \geq 0$.

(f) $Q_{m+n+1}(x) = P_m(x)Q_n(x^{2^{m+1}}) + x^{2^m}Q_m(x)Q_n(-x^{2^{m+1}})$ for $m \geq 0$, $n \geq 1$.

(g) $P_{n-1}(x)P_{2n-1}(-x) - P_{n-1}(-x)P_{2n-1}(x) = (-2)^n x^{2^n-1}P_{n-1}(-x^{2^n})$ for $n \geq 1$.

(h) $P_{n+2}(x) = (1 - x^{2^{n+1}})P_{n+1}(x) + 2x^{2^{n+1}}P_n(x)$ for $n \geq 0$.

(i) $Q_{n+2}(x) = (1 - x^{2^{n+1}})Q_{n+1}(x) + 2x^{2^n}Q_n(x)$ for $n \geq 0$.

(j) $P_n(x)P_n(1/x) + Q_n(x)Q_n(1/x) = 2^{n+1}$ for $n \geq 0$.

23. (Brillhart and Morton) Let $r_n = (-1)^{e_{2;11}(n)}$ be the Rudin–Shapiro sequence. Consider the sequence of partial sums defined by $p_n = \sum_{0\leq i\leq n} r_n$. Then in the sequence $(p_n)_{n\geq 0}$ prove that 0 occurs 0 times, 1 occurs once, 2 occurs twice, and in general $n$ occurs $n$ times.

24. Prove the existence of a bijection $f : \mathbb{N} \to \mathbb{Q}$ such that $f$ and $f^{-1}$ are both polynomial-time computable. (Note that $f$ is polynomial-time computable if there exists a constant $c$ such that $f(n)$ is computable using $O((\log n)^c)$ steps, and $f^{-1}$ is polynomial-time computable if there exists a constant $d$ such that $f^{-1}(p/q)$ is computable using $O((\log p + \log q)^d)$ steps.)

25. Let $k$ be an integer $\geq 2$. Show that

$$
\sum_{1\leq i\leq n} \lfloor\log_k i\rfloor = (n+1)\lfloor\log_k n\rfloor - k(k^{\lfloor\log_k n\rfloor} - 1)/(k - 1).
$$

26. Consider the Barbier infinite word

$$
\mathbf{B} = b_1b_2b_3\cdots = 1234567891011121314151617181920212223\cdots
$$

over the alphabet $\Sigma_{10}$ defined by concatenating the base-10 representation of the natural numbers together. Compute $b_{10^{1000}}$.

27. The Cantor ternary set $C$ is defined to be the set of all real numbers in $[0,1]$ that can be written using only the digits 0 and 2 in base 3. Show that $C + C = [0,2]$, where by $C + C$ we mean the set $\{c + c' : c,c' \in C\}$.