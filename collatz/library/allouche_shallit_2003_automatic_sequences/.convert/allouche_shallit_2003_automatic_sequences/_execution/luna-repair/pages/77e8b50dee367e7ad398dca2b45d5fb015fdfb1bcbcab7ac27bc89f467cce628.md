Deduce as a special case that

$$
\sum_{n\geq 1} \frac{R_n}{n} = \frac{\pi}{2}.
$$

28. Let $(R_n)_{n\geq 1}$ denote the regular paperfolding sequence. Define $g_n = \sum_{1\leq i\leq n} R_i$. Show that $g_n = e_{2;10}(n) + e_{2;01}(n)$. Conclude that $g_n = O(\log n)$.

29. Let $(R_n)_{n\geq 1}$ denote the regular paperfolding sequence. Find the expansion of $R_n$ in terms of pattern functions (see Section 3.3).

30. The generalized Arshon word of order $n$ is an infinite word over the $n$-letter alphabet $\Sigma_n = \{0,1,\ldots,n-1\}$ that is generated as follows: for a single letter $i\in\Sigma_n$ define

$$
\alpha_0(i) = (i,i+1,i+2,\ldots,n-2,n-1,0,1,\ldots,i-1)
$$

and

$$
\alpha_1(i) = \alpha_0(i)^R,
$$

where the entries are taken mod $n$. Given a string $w=c_0c_1c_2\cdots c_{r-1}$ we define

$$
\alpha(w) = \prod_{0\leq i<r}\alpha_{i\bmod 2}(c_i).
$$

(Note that $\alpha$ is not a morphism, in general.) Finally, define $\mathbf{a}_n = \alpha^\omega(0)$.

(a) Show that $\mathbf{a}_n$ is $n$-automatic.

(b) Show that $\mathbf{a}_n$ is pure morphic (i.e., the fixed point of a morphism without coding) if $n$ is even, but not pure morphic if $n$ is odd.

(c) Show that $\mathbf{a}_3$ avoids $\frac{7}{4}$ powers.

31. (Gunturk) Define the running sum map $RS(x_1,x_2,\ldots,x_r)$ to be $(x_1,x_1+x_2,\ldots,x_1+x_2+\cdots+x_r)$, and let $RS^t(x)$ be the map iterated $t$ times. Prove or disprove: the first $2^n$ symbols of the Thue–Morse sequence on $\pm 1$ achieve the minimum value of $|RS^n(x)|_\infty$, where $|x|_\infty$ is the $L^\infty$ norm of the vector $x$, defined by $\max_{1\leq i\leq r}|x_i|$.

32. Prove that Theorem 6.10.1 holds if we allow the coefficients of $p(X)$ to be rational numbers, provided $p(\mathbb{N})\subseteq\mathbb{N}$.

33. Let $x\geq 1$ be a real number, and for $n\geq 1$ define $x_n=[x^n]-x[x^{n-1}]$. Show that $(x_n)_{n\geq 1}$ is ultimately periodic if and only if $x$ is an integer.

34. Give a 4-uniform morphism $h$ and coding $\tau$ such that $\tau(h^\omega(0))$ generates the characteristic sequence for those numbers that are the sums of three squares.

35. Show that the following number-theoretic functions are not $k$-automatic for any $k\geq 2$:

(a) $(\sigma(n)\bmod v)_{n\geq 0}$ for integers $v\geq 3$, where $\sigma(n)$ denotes the sum of the divisors of $n$;

(b) $(\varphi(n)\bmod v)_{n\geq 0}$ for integers $v\geq 3$, where $\varphi(n)$ denotes the Euler $\varphi$-function;

(c) $(\mu(n)\bmod v)_{n\geq 0}$ for integers $v\geq 3$, where $\mu(n)$ denotes the Möbius function.