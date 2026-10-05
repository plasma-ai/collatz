By our earlier observation (10.1), we must have $b_{i+m} = b_{j+m}$. Hence

$$
b_{i+1} \cdots b_{i+m} = b_{j+1} \cdots b_{j+m}.
$$

Again by (10.1), we have $b_{i+m+1} = b_{j+m+1}$, and continuing in this fashion, we get that $b_{i+\ell} = b_{j+\ell}$ for all $\ell \geq 0$. It follows that $\mathbf{w}$ is ultimately periodic, and its period length is $j-i \leq k$.

(e) $\Longrightarrow$ (a): If $\mathbf{w}$ is an ultimately periodic word, say $\mathbf{w} = xy^\omega$ with $x \in \Sigma^*$, $y \in \Sigma^+$, then $p_{\mathbf{w}}(n) \leq |x| + |y|$ for all $n \geq 0$. This follows because any subword begins at a position inside $x$ or a position inside a repetition of $y$, and there are at most $|x| + |y|$ such distinct positions. $\blacksquare$

Subword complexity is related to the concept of (topological) entropy. Let $\mathbf{w}$ be an infinite word over the finite alphabet $\Delta$. The *entropy* $h(\mathbf{w})$ of $\mathbf{w}$ is defined as follows:

$$
h(\mathbf{w}) := \lim_{n \to \infty} \frac{\log_{|\Delta|} p_{\mathbf{w}}(n)}{n}. \tag{10.2}
$$

To see that this definition makes sense, we first need to see that this limit exists. First, a definition: we say a sequence $(A(n))_{n \geq 0}$ is *subadditive* if for all $m, n \geq 0$ we have $A(m + n) \leq A(m) + A(n)$.

**Lemma 10.2.7** *Let $(A(n))_{n \geq 0}$ be a sequence such that $A(n) \geq 0$ for all $n \geq 0$, and $A$ is subadditive. Then $\lim_{n \to \infty} \frac{1}{n} A(n)$ exists and equals $\inf_{n \geq 1} \frac{1}{n} A(n)$.*

*Proof.* Define $t = \inf_{n \geq 1} \frac{A(n)}{n}$. Note that $t$ exists and is non-negative. Fix $b \geq 1$; then for all $N$ there exist $n, r$ such that $N = bn + r$ with $0 \leq r < b$. Now

$$
A(N) = A(bn + r) \leq A(bn) + A(r) \leq nA(b) + A(r).
$$

Hence

$$
\frac{A(N)}{N} \leq \frac{nA(b)}{bn + r} + \frac{A(r)}{bn + r}.
$$

Then

$$
\limsup_{N \to \infty} \frac{A(N)}{N} \leq \frac{A(b)}{b}.
$$

But this is true for every $b$, so

$$
\limsup_{N \to \infty} \frac{A(N)}{N} \leq t.
$$

But clearly

$$
t \leq \liminf_{N \to \infty} \frac{A(N)}{N},
$$