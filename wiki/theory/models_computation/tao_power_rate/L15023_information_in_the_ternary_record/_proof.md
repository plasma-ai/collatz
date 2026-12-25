---
name: theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_proof
desc: |
  Bound the information cost on each ergodic component.
  Weighted inverse blocks give the reverse inequality.
  The chain rule compares the finite and infinite records.
tags: []
sources: []
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_proof

***

For [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
write $\mu[v]$ for a word probability. Let $I_b=-\log_2\mu[X^b]$.
By the stationary information theorem on finite alphabets
(Gray, *Entropy and Information Theory*, Theorem 3.1.1, also
derived in the [[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_proof|joint block proof]]),
$I_b/b\to h_\nu$ in mean when one first samples the component.
For unbounded gaps, truncate each gap at $M$. A positive integer
of finite mean has finite entropy by comparison with a geometric
law, so $H(X_1)<\infty$. The decrease of $I_b$ is nonnegative
and its mean divided by $b$ is at most $H(X_1\mid X_1^{(M)})$
by the chain rule. This tends to zero, and the expected decrease
of the component rates has the same bound. Also $K_b/b\to p_\nu$
in mean by the ergodic theorem. Hence $H(X^b)/b\to\int h_\nu\,d\tau$
and
$$
              b^{-1}\mathbb E(I_b-\theta K_b)_+\to R .
$$

Condition on the component. Each $n$-block has entropy at least
$nh_\nu$ by subadditivity. Its record has entropy at most
$\log_2(mn+1)+n\theta p_\nu$ (use $m=1$ for bits). Subtraction,
positive part and integration give the lower conditional rate $R$.

For the reverse bound divide into blocks of $b$ symbols with
possibly a shorter final block. Reveal the counts $e,k$ of
$E,O$ on each. The cost per block is $O_\mu(\log(2b))$ by
the geometric entropy bound. At fixed counts there are finitely
many words $v$ of the required length and the weights
$\min(1,3^k\mu[v])$ sum to at most $3^k$. No two encodings
coincide. By L14301 with $k\le mb$, the products of these
weights sum on a fixed record and count list to at most
$2^{o_b(d)}$ for total encoded length $d$. The counts fix
all cuts. Since $d\ge n$ and $\mathbb E d=O(n)$, the expected
logarithmic upper error is $o_b(n)$. Compare the conditional
law to the normalized products by nonnegative relative entropy.
By stationarity, the resulting upper rate is at most
$$
     O_\mu((\log(2b))/b)+b^{-1}\mathbb E(I_b-\theta K_b)_+.
$$
The last short block costs $O_{\mu,b}(1)$ bits. Let $b\to\infty$
and subtract from the input rate to obtain the record rate.

Separate the all-zero component at a cost of at most one bit,
then take a two-sided stationary extension. Given $X^i$,
the root determines and is determined by the root $Z_i$ of
the remaining letters, by subtracting the prefix and dividing
by its affine factor. Likewise $D_n$ gives exactly the count
$K_n-K_i$ and this many initial trits of $Z_i$. The chain rule
given the full root and stationarity therefore give rate
$H(X_1\mid X_0,X_{-1},\ldots,Z)$ by averaging conditional
entropies over past lengths. These decrease to the limit since
$H(X_1)<\infty$.

Given the record instead, the term at $i+1$ for $i\ge l$
is at most
$$
 H(X_1\mid X_0,\ldots,X_{1-l},Z\bmod 3^l)
       +l\theta\Pr(K_{n-i}<l).
$$
Indeed supplying the first $l$ trits costs at most $l\theta$
when the revealed count is too small and zero otherwise.
The mean of the error vanishes for fixed $l$ since $K_j\to\infty$
almost surely. Let $l\to\infty$. Conversely $Z$ and $K_n$ give
$D_n$ at an extra cost at most $\log_2(mn+1)$ given $Z$.
This proves equality of rates.
