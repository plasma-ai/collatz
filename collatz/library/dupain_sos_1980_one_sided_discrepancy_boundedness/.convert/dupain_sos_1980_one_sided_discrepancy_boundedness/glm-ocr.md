On the one-sided boundedness of discrepancy-function of the sequence $\{na\}$

by

Y. Dupain (Bordeaux) and Vera T. Sós (Budapest)

Let

$$\Delta_N([a, b); a] = \sum_{n=1}^{N} \chi_{[a,b]}(\{na\}) - (b-a)N$$

where $\{na\}$ is the fractional part of $na$, $0 \leqslant a < b < 1$ and $\chi_{[a,b]}$ is the characteristic function of $[a, b]$.

It was proved by Hecke [7] (part of sufficiency) and by Kesten [8] (the more difficult part of necessity), that $\Delta_N([a, b); a]$ is bounded in $N$ if and only if

$$b - a \in R(a) \doteq \{\beta : \beta = |ka|\text{ for some nonzero integer } k\}.$$

Very elegant proofs of this theorem in the framework of ergodic theory are due to Furstenberg, Keynes and Shapiro [5], Halász [6] and Petersen [14]. It is remarkable, that on the other side this theorem — and further properties of $\Delta_N$ — have consequences for ergodic theory. (See e.g. Herman [9], [10], Deligne [1].)

Here we consider the question of one-sided boundedness. Some previous results already show the phenomenon, that the irregularity of the sequence $\{na\}$ is not necessarily a two-sided irregularity: e.g. though

$$\sum_{n=1}^{N}\{na\} - \frac{1}{2}N = \Omega(\log N)$$

(Ostrowski [13]) it can be one-sidedly bounded (T. Sós [15]).

It was observed (T. Sós [16], [17], Monteferrante — unpublished) that analogously, though $\Delta_N([a, b); a]$ is unbounded when $b - a \notin R(a)$ yet it can be one-sidedly bounded. More detailed and specified results have been proved by Dupain [3], [4], e.g. the following ones:

1. Suppose the partial quotients $(a_n)$ of the irrational $a$ satisfy:

$$a_{2n-1} = 2 \quad \text{for } n \in N \quad \text{and} \quad \sum_{n=1}^{\infty} \frac{1}{a_{2n}} < \infty.$$

Then $\Delta_N([0, \frac{1}{2}); a)$ is bounded from below.

2. Suppose $a$ has unbounded partial quotients. Then there exist $\beta \notin R(a)$ for which $\Delta_N([0, \beta))$ is one-sidedly bounded.

3. For $a = (\sqrt{5}-1)/2$ and $\beta \notin R(a)$ $\Delta_N([0, \beta))$ cannot be bounded from above.

The following theorem gives a necessary and sufficient condition for the one-sided boundedness of $\Delta_N([0, \beta)); a)$ in the case when $a$ has bounded partial quotients. The “sufficient” part remains true for arbitrary irrational $a$ but not the “necessary” part. This result includes 1 and 3.

**THEOREM A.** Suppose the irrational $a$ has bounded partial quotients.

Then $\Delta_N([0, \beta)); a)$ is bounded from above if and only if for some nonnegative integers $k, n$ (with the usual notation (7)-(9))

(1) $$\beta \equiv \{ka\} - r \{q_{2n+1}a\} \bmod 1,$$

where

(2) $$0 \leqslant k < q_{2n+2},$$

(3) $$0 \leqslant r \leqslant 1 \text{ and } ra_{2v} \text{ is nonnegative integer for } v > n.$$

Analogously, $\Delta_N([0, \beta)); a)$ is bounded from below if and only if for some nonnegative integers $k, n$

(4) $$\beta \equiv \{ka\} + r \{-q_{2n}a\} \pmod{1}$$

where

(5) $$0 \leqslant k < q_{2n+1},$$

(6) $$0 \leqslant r \leqslant 1 \text{ and } ra_{2v} \text{ is nonnegative integer for } v \geqslant n.$$

**THEOREM B.** Let $a$ be an arbitrary irrational number and $\beta$ be a number given by (1)-(3), resp. (4)-(6). Then $\Delta_N([0, \beta)); a)$ is bounded from above, resp. from below.

**Corollaries.** Let $a$ be an irrational number, $(a_n)$ be the sequence of the partial quotients of $a$.

(1) i.e. for $r = p/q$, $(p, q) = 1, q|a_{2v}$ for $v > n.$

I. Suppose

$$a_{2n+1} \text{ even for } n = 0, 1, \ldots,$$

resp.

$$a_{2n} \text{ even for } n = 1, 2, \ldots.$$

Then

$$\Delta_N([0, \frac{1}{2}); a), \quad \text{resp.} \quad \Delta_N([0, \alpha/2); a) \quad \text{and} \quad \Delta_N([0, 1-\alpha/2); a)$$

is bounded from below, resp. from above. (See 1.)

II. Suppose

$$g.c.d. \left( a_{2n}, a_{2n+2}, \ldots, a_{2n+2k}, \ldots \right) = 1,$$

resp.

$$g.c.d. \left( a_{2n+1}, \ldots, a_{2n+2k+1}, \ldots \right) = 1 \text{ for } n = 1, 2, \ldots.$$

Then $\Delta_N([0, \beta); a)$ is bounded from above, resp. from below if and only if it is bounded; if and only if $\beta = \{ka\}$ with some integer $k$. (See 2.)

III. Suppose $a$ has bounded partial quotients. Then the set of all the $\beta$'s with one-sidedly bounded $\Delta_N([0, \beta); a)$ is a countable set. ($^3$)

Notations and some previous results. Let $a = [0, a_1, a_2, \ldots]$ be the continued fraction expansion of $a$. We shall use the notations and consequences:

(7) $$\frac{p_n}{q_n} = [0, a_1, \ldots, a_{n-1}], \quad q_{n+1} = a_nq_n + q_{n-1}, \quad p_{n+1} = a_np_n + p_{n-1},$$

$$\theta_n = q_n\alpha - p_n, \quad \theta_{n+1} = a_n\theta_n + \theta_{n-1},$$

(8) $$\lambda_n = |\theta_n| = (-1)^{n+1}\theta_n,$$

$$\sum_{v=0}^{\infty} a_{k+2v}\theta_{k+2v} = -\theta_{k-1}, \quad k = 1, \ldots (\theta_0 = -1),$$

(9) $$\sum_{v=0}^{\infty} a_{k+2v}q_{k+2v} = q_{k+2n+1} - q_{k-1}, \quad k = 1, \ldots (q_0 = 0).$$

It is well known that each positive integer $N$ can be uniquely represented in the form

(10) $$N = \sum_{k=1}^{m} d_kq_k,$$

where

(11) $$0 \leqslant d_1 \leqslant a_1 - 1, \quad 0 \leqslant d_k \leqslant a_k \text{ for } k \geqslant 2,$$

(12) $$d_k = 0 \text{ if } d_{k+1} = a_{k+1}.$$

(2) g.c.d. $(c_1, \ldots)$ denotes the greatest common divisor of $(c_1, \ldots).$

(3) However, it could be shown that for $a$ with unbounded partial quotients it can be a set of power of continuum.

It also is known (Descombes [2], Sós [18], Lesca [11], [12]) that each $\beta$ with $-\alpha \leqslant \beta < 1 - \alpha$ can be uniquely represented in the form

$$\beta = \sum_{k=1}^{\infty} b_k \theta_k,$$

where

(14) $$0 \leqslant b_1 \leqslant a_1 - 1, \quad 0 \leqslant b_k \leqslant a_k \text{ for } k \geqslant 2,$$

(15) $$b_k = 0 \text{ if } b_{k+1} = a_{k+1},$$

(16) $$b_{2k+1} \neq a_{2k+1} \text{ for infinitely many positive integer } k.$$

Conversely, every sequence which satisfies (14)-(16) by (13) determines a $\beta \in [-\alpha, 1 - \alpha)$. The following simple properties of the above expansions hold:

(17) $$N = \sum_{\nu} d_\nu q_\nu > N' = \sum_{\nu} d'_\nu q_\nu$$

iff for some $k$

$$b_\nu = b'_\nu \text{ if } \nu > k \text{ and } b_k > b'_k,$$

$$\left| \sum_{\nu=n}^{\infty} b_\nu \theta_\nu \right| < \lambda_{n-1}, \quad n = 1, \ldots (\lambda_0 = 1),$$

$$\left| \sum_{\nu=1}^{n} b_\nu q_\nu \right| < q_{n+1}, \quad n = 1, \ldots,$$

(20) $$b_k = 0 \text{ for } k > k_0(\beta) \text{ iff } \beta \equiv \{k\alpha\} \text{ mod } 1 \text{ with some nonnegative integer } k,$$

$$b_{2k} = a_{2k} \text{ for } k > k_0(\beta) \text{ iff } \beta \equiv \{-k\alpha\} \text{ mod } 1 \text{ with some positive integer } k.$$

From the above propositions it follows easily that $\beta$ satisfies (1), (2) and (3), resp. (4), (5) and (6) iff (using the representation (13)-(16))

$$\beta \equiv \sum_{\nu=1}^{\infty} b_\nu \theta_\nu \pmod{1},$$

where

(21) $$b_{2\nu+1} = 0 \text{ and } b_{2\nu} = ra_{2\nu} \text{ for } \nu > n(\beta),$$

resp.

(22) $$\begin{cases} b_{2\nu} = 0 & \text{and } b_{2\nu+1} = ra_{2\nu+1} \text{ for } \nu > n(\beta) \\ b_{2\nu} = a_{2\nu} & \text{for } \nu > n(\beta). \end{cases}$$

In the proofs of our theorems we shall consider instead of (3)-(6) (resp. (6)-(8)) the equivalent (21), resp. (22).

The expansion above turned out to be useful for different type of investigations in diophantine approximation. Our proof will be based on the observation that it is possible to handle the discrepancy-function $\Delta_N$ by this.

Let

$$\Delta_N(\beta) = \Delta_N([0, \beta); \alpha)$$

and also

$$\Delta_N(\beta) = \Delta_N([0, 1 + \beta); \alpha) \text{ for } -\alpha < \beta < 0.$$

We shall use with the notation of (10) and (13) the "explicit" formula for $\Delta_N(\beta)$ (see V. T. Sós [17]):

(23) $$\Delta_N(\beta) = \sum_{k=1}^{m} (-1)^{k+1} \min(b_k, d_k) - d_k \left(q_k \sum_{v=k+1}^{\infty} b_v \theta_v + \theta_k \sum_{v=1}^{k} b_v q_v\right) + \sum_{k=1}^{m} \delta_k,$$

where

(24) $$\delta_k = \begin{cases} 1 & \text{if } k \text{ odd, } |b_k > d_k \text{ and } \sum_{v=1}^{\infty} d_v q_v > \sum_{v=1}^{\infty} b_v q_v, \\ -1 & \text{if } k \text{ even, } b_k < d_k \text{ and } \sum_{v=1}^{\infty} d_v q_v \leqslant \sum_{v=1}^{\infty} b_v q_v, \\ 0 & \text{otherwise.} \end{cases}$$

We shall also use the following corollaries of (23):

(25) $$\delta_{2k+1} = 0 \text{ if } b_{2k+1} = 0, \quad \delta_{2k} = 0 \text{ if } d_{2k} = 0.$$

(26) Suppose for the expansions (10) and (13) that

$$\beta = \sum_{v=1}^{\infty} b_{2v} \theta_{2v}, \quad N = \sum_{v=0}^{n} d_{2v+1} q_{2v+1}.$$

Then

$$\Delta_N(\beta) = \sum_{k=0}^{n} d_{2k+1} \Delta_{2k+1}(\beta).$$

(4) When we write $\beta = \sum b_k \theta_k$, $N = \sum d_k q_k$ it means the expansions (10), (13) under the conditions (11)-(12), resp. (14)-(16).

Put

$$D_k = (-1)^{k+1} \min(b_k, d_k) - d_k \left( q_k \sum_{v>k} b_v \theta_v + \theta_k \sum_{v=1}^k b_v q_v \right),$$

(27)

$$B_k = (-1)^{k+1} \min(b_k, d_k) - b_k \left( q_k \sum_{v>k} d_v \theta_v + \theta_k \sum_{v=1}^k d_v q_v \right).$$

Then (by (18), (19) and (7)-(9)) $|D_k| \leq a_k$, $|B_k| \leq a_k$

(28)

$$|\Delta_q_k(\beta)| \leq 2.$$

Now we give the proof of the theorems for the case of boundedness from above. For the other one the proof runs analogously.

Proof of Theorem A is based on the following lemma.

**LEMMA 1. Let**

$$\beta = \sum_{v=1}^{\infty} b_v \theta_v, \quad \beta' = \sum_{v=1}^{\infty} b'_v \theta_v,$$

where

$$b_v = b'_v \quad \text{for } v > v_0.$$

Then $\Delta_N(\beta) - \Delta_N(\beta')$ is bounded, more exactly

$$|\Delta_N(\beta) - \Delta_N(\beta')| \leq \sum_{b_v \neq b'_v} 2(a_v + 2).$$

Proof. It is enough to prove that in case

$$b_v = b'_v \quad \text{if } v \neq n$$

we have

(29)

$$|\Delta_N(\beta) - \Delta_N(\beta')| \leq 2a_n + 4.$$

By (23)

$$\Delta_N(\beta) - \Delta_N(\beta') = \sum_{k=1}^{\infty} (D_k - D'_k) + \sum_{k=1}^{\infty} (\delta_k - \delta'_k)$$

$$= \sum_{k=1}^{\infty} (B_k - B'_k) + \sum_{k=1}^{\infty} (\delta_k - \delta'_k) = B_n - B'_n + \sum_{k=1}^{\infty} (\delta_k - \delta'_k).$$

By (24) it is easy to see that

$$\delta_v = \delta'_v \quad \text{if } v \neq n \quad \text{and} \quad v \neq l,$$

where $l$ is defined by

$$b_v = b'_v = d_v \quad \text{if} \quad n < v < l,$$

$$b_l = b'_l \neq d_l.$$

Thus by this and by (25) we have (29).

**LEMMA 2. Let $a$ be an irrational number with bounded partial quotients; $a_n \leq A$ and**

$$\beta = \sum_{v=1}^{\infty} b_v \theta_v$$

for which $b_{2k+1} \neq 0$ holds for infinitely many nonnegative integer $k$. Then $\Delta_N(\beta)$ is unbounded from above.

Proof. From the assumption and (16) it follows that at least one of the following two conditions

(a) $$b_{2k+1} = a_{2k+1}, \quad b_{2k+3} = 0,$$

(b) $$b_{2k+1} < a_{2k+1}$$

holds for infinitely many $k$.

Suppose (a). Then

$$\Delta_{a_{2k+1}a_{2k+1}(\beta)} = a_{2k+1} \left( 1 - \theta_{2k+1} \sum_{v=1}^{2k+1} b_v q_v - q_{2k+1} \sum_{v=2k+2}^{\infty} b_v \theta_v \right)$$

$$\geq a_{2k+1} \left( 1 - \lambda_{2k+2} q_{2k+2} - \lambda_{2k+4} q_{2k+1} \right)$$

$$= a_{2k+1} \left( \lambda_{2k+2} - \lambda_{2k+4} \right) q_{2k+1} \geq \frac{1}{4(A+1)}.$$

Secondly suppose (b). Then

$$\Delta_{b_{2k+1}a_{2k+1}(\beta)} = b_{2k+1} \left( 1 - \theta_{2k+1} \sum_{v=1}^{2k+1} b_v q_v - q_{2k+1} \sum_{v=2k+2}^{\infty} b_v \theta_v \right)$$

$$\geq b_{2k+1} \left( 1 - \lambda_{2k+1}(b_{2k+1}+1) q_{2k+1}-q_{2k+1}\lambda_{2k+2} \right)$$

$$\geq b_{2k+1}\lambda_{2k+1}q_{2k+1} \geq \frac{1}{(A+1)^2}.$$

Let $c = \frac{1}{4} \cdot \frac{1}{(A+1)^2}$ and $2k_1 + 1 < 2k_2 + 1 < \ldots$ be all the indices for which

$$\Delta_{b_{2k_1}a_{2k_1}(\beta)} > c$$

holds. Put

$$N = \sum_{i=1}^{n} b_{2k_i+1}q_{2k_i+1}.$$

By (23) and (24) we have

$$\Delta_N(\beta) \geq \sum_{i=1}^{n} \Delta_{b_{2k_i+1}a_{2k_i+1}(\beta)} > nc.$$

By Lemma 1 and Lemma 2 to finish the proof of the necessity of the conditions (1)-(3) ((21)) we may suppose that $b_{2k+1} = 0$ for $k = 0, 1, \ldots$

LEMMA 3. Let

$$\beta = \sum_{r=1}^{\infty} b_{2r} \theta_{2r}.$$

If with a positive constant $c$ we have

$$|\Delta_{q_{2k+1}(\beta)}| > c$$

for infinitely many $k$, then $\Delta_N(\beta)$ is unbounded from above.

Proof. When

$$\Delta_{q_{2k+1}(\beta)} > c$$

holds for infinitely many $k$, then by the same argument as in Lemma 2 it is obvious that $$\sup_{\beta} \Delta_N(\beta) = +\infty.$$

Now suppose that

$$\Delta_{q_{2k+1}(\beta)} < -c$$

holds and consequently

$$\Delta_{a_{2k+1}a_{2k+1}(\beta)} < -c$$

holds for infinitely many $k$; for $0 < k_1 < k_2 < \ldots$ let $K = \{k_1, k_2, \ldots\}$.

Put

$$N = \sum_{i=1}^{n} a_{2k_i+1} q_{2k_i+1} \quad (k_i \neq 0).$$

Then

$$\Delta_N(\beta) < -nc.$$

Now let

$$N' = \sum_{k \leq k_n} a_{2k+1} q_{2k+1} - 1.$$

Since

$$N + N' = q_{2k_n+2} - 1 = (a_1 - 1)q_1 + \sum_{k=1}^{n} a_{2k+1} q_{2k+1}$$

by (25), (26) and (28) we have

$$|\Delta_{q_{2k_n+2}-1}| = |\Delta_N(\beta) + \Delta_N'(\beta)| \leqslant |\Delta_{q_{2k_n+2}}| + 1 \leqslant 3.$$

Hence

$$\Delta_N'(\beta) \geq nc - 3.$$

LEMMA 4. Let $a$ be an irrational number with bounded partial quotients; $a_n \leqslant A$ and

$$\beta = \sum_{v=1}^{\infty} b_{2v} \theta_{2v}.$$

If

$$r = \lim_{n \to \infty} \frac{b_{2n}}{a_{2n}} \neq \lim_{n \to \infty} \frac{b_{2n}}{a_{2n}},$$

$\Delta_N(\beta)$ is unbounded from above.

Proof. Since by the assumption the range of $r_{2k} = b_{2k}/a_{2k}$ is finite, by Lemma 1 we may suppose, that

$$r = \lim_{n \to \infty} \frac{b_{2n}}{a_{2n}} = \min \frac{b_{2n}}{a_{2n}}.$$

(30) implies that for infinitely many $k$ we have with some $m = m(k) > k$

(31) $$r_{2k} > r, \quad r_{2v} = r \quad \text{for } k+1 \leqslant v \leqslant m, \quad r_{2m+2} > r.$$

By (23) we have, using $b_{2v} = r_{2v}a_{2v}$ and (31)

$$\Delta_{q_{2m+1}} = q_{2m+1} \sum_{v>m} b_{2v}\lambda_{2v} - \lambda_{2m+1} \sum_{v=1}^{n} b_{2v}q_{2v}$$

$$= r\lambda_{2m+1} + q_{2m+1} \sum_{v>m} (r_{2v}-r)a_{2v}\lambda_{2v} - \lambda_{2m+1} \sum_{v=1}^{n}(r_{2v}-r)a_{2v}\lambda_{2v}$$

and

$$\Delta_{q_{2k+1}} = q_{2k+1} \sum_{v>m} b_{2v}\lambda_{2v} - \lambda_{2k+1} \sum_{v=1}^{n}(r_{2v}-r)a_{2v}\lambda_{2v}$$

$$= r\lambda_{2k+1} + q_{2k+1} \sum_{v>m} (r_{2v}-r)a_{2v}\lambda_{2v}.$$

Thus

$$\Delta_{q_{2m+1}} - \Delta_{q_{2k+1}} = r(\lambda_{2m+1} - \lambda_{2k+1}) + (q_{2m+1} - q_{2k+1}) \sum_{v>m}(r_{2v}-r)a_{2v}\lambda_{2v} + (\lambda_{2k+1} - \lambda_{2m+1}) \sum_{v=1}^{n}(r_{2v}-r)a_{2v}\lambda_{2v} + (\lambda_{2k+1} - \lambda_{2m+1}) (r_{2k}-r)a_{2k}\lambda_{2k} - \lambda_{2k+1}.$$

Since

$$q_{2m+1} - q_{2k+1} \geqslant a_{2m}q_{2m}, \quad \lambda_{2k+1} - \lambda_{2m+1} \geqslant a_{2k+2}\lambda_{2k+2}$$

and

$$r_{2m+2} - r \geqslant \frac{1}{a_{2m+2}a_{2m}}, \quad r_{2k} - r > \frac{1}{a_{2k}a_{2m}},$$

we easily get

$$\Delta_{q_{2m+1}} - \Delta_{q_{2k+1}} \geqslant \frac{1}{4}\frac{1}{(A+1)^3} - \lambda_{2k+1}.$$

Hence, with $c = \frac{1}{8} \frac{1}{(A+1)^3}$

$$\max \left( |\Delta_{2m+1}(\beta)|, |\Delta_{q_{2k+1}(\beta)}| \right) > c \quad \text{if} \quad k > k_0.$$

Thus by Lemma 3 we get that under the condition (30)

$$\sup_N \Delta_N(\beta) = +\infty.$$

Now by the above lemma we know that when $\Delta_N(\beta)$ is bounded from above, then in the expansion

$$\beta = \sum_{k=1}^{\infty} b_k \theta_k$$

we have

$$b_{2k+1} = 0 \quad \text{for} \quad k > k_0$$

and

$$b_{2k} = ra_{2k} \quad \text{for} \quad k > k_0^*.$$

But this means that, with some $n_0$

$$\beta = \sum_{k=1}^{n_0-1} b_k \theta_k + r \sum_{2k>n_0} a_{2k} \theta_{2k}.$$

This proves the "necessity" part of Theorem A.

Proof of Theorem A will be finished, when we prove the "sufficient" part by the more general Theorem B.

Proof of Theorem B. The proof will follow by the following simple

**LEMMA 5.** Let with $0 \leqslant r \leqslant 1$

$$\beta = \sum_{v=1}^{\infty} b_{2v} \theta_{2v} \quad \text{and} \quad b_{2v} = ra_{2v} \quad \text{for} \quad v = 1, \ldots, N = \sum_{v=1}^{m} d_v q_v \quad \text{and} \quad N^+ = N - \sum_{v=1}^{m} d_{2v} q_{2v}.$$

Then

(32) $$\Delta_N^+(\beta) \geqslant \Delta_N(\beta).$$

Proof. By (23) and (25)

$$\Delta_N^+(\beta) - \Delta_N(\beta) = -\sum_k D_{2k}(N).$$

But

$$-D_{2k} = \min(b_{2k}, d_{2k}) - d_{2k}\left[ q_{2k} \sum_{v=k+1}^{\infty} b_{2v} \lambda_{2v} + \lambda_{2k} \sum_{v=1}^{k} b_{2v} q_{2v} \right]$$

$$= \min(r a_{2k}, d_{2k}) - r d_{2k}\left[ q_{2k} \lambda_{2k+1} + \lambda_{2k}(q_{2k+1}-1) \right]$$

$$\geqslant \min(r a_{2k}, d_{2k}) - r d_{2k} \geqslant 0$$

which proves (32).

Now let $N^+$ be the set of integers $N$, for which in their expansion (with respect to $\alpha$)

$$N = \sum_{v=1}^{m} d_v q_v, \quad d_{2v} = 0 \quad \text{for all } v.$$

To finish the proof of the theorem by Lemma 1 and Lemma 5 it is enough to prove that if

$$\beta = \sum b_{2v} \theta_{2v}, \quad b_{2v} = ra_{2v}, \quad v = 1, 2, \ldots$$

then

$$\sup_{N \in N^+} \Delta_N(\beta) < \infty.$$

Using (9) and (26) we get

$$\Delta_N(\beta) = \sum d_{2k+1} \Delta_{2k+1}(\beta)$$

$$= -\sum_{k=1}^{m} d_{2k+1}\left[ q_{2k+1} \sum_{v>k} b_{2v} \theta_{2v} + \theta_{2k+1} \sum_{v=1}^{k} b_{2v} q_{2v} \right]$$

$$= \sum d_{2k+1}[q_{2k+1} r \lambda_{2k+1} - \lambda_{2k+1} r(q_{2k+1}-1)]$$

$$= \sum d_{2k+1} \lambda_{2k+1} \leqslant 1.$$

Remark. It could be shown, that the conclusion in Lemma 3 remains true without the assumption $\alpha$ has bounded partial quotients.

Also the conclusion in Lemma 5 remains true with the weaker assumption $(a_{2n})$ is bounded. This means, that the conclusion of Theorem A remains true when we suppose only the boundedness of $(a_{2n})$ (for the boundedness of $\Delta_N(\beta)$ from above) resp. the boundedness of $a_{2n+1}$ (for the boundedness of $\Delta_N(\beta)$ from below).

References

[1] P. Deligne, Les difféomorphismes du cercle, Séminaire Bourbaki, no. 447, 1976.
[2] I. R. Descombes, Sur la répartition des sommets d'une ligne polygonale régulière nonfermée, Ann. Sci. École Norm. Sup. 75 (1956), pp. 284-355.

An exponential polynomial formed with the Legendre symbol

by

Hugh L. Montgomery (Ann Arbor, Mich.)

Dedicated to the memory of Paul Turán

We investigate the behavior of the sum

(1) $S(a) = S_p(a) = \sum_{n=1}^{p-1} \left(\frac{n}{p}\right) e(na)$,

which is a particular example of an exponential polynomial of the sort

(2) $S(a, \varepsilon) = \sum_{n=1}^{N} \varepsilon_n(na)$

with $\varepsilon_n = \pm 1$. Among such polynomials, $S(a)$ has the unusual property that

(3) $|S(a/p)| = \sqrt{p}$ $(1 \leqslant a \leqslant p - 1)$,

and $S(0) = 0$. It is difficult to exhibit a choice of $\varepsilon$ for which $|S(a, \varepsilon)| \leqslant C\sqrt{N}$ for all $a$. The example known was found by H. S. Shapiro [5] and W. Rudin [4]; a nice account of this and related problems was given by Littlewood [3], pp. 25–32. In view of (3), we ask whether the sum $S(a)$ also satisfies the bound $S(a) \leqslant \sqrt{p}$. Indeed, from Bernstein’s inequality it follows that if $K > \frac{\pi}{2} N$ then

$$\max_a |S(a, \varepsilon)| \leqslant \left(1 - \frac{\pi N}{2K}\right)^{-1} \max_a |S(a/K, \varepsilon)|;$$

thus the points $a/p$ are nearly dense enough for us to deduce from (3) that $S(a) \leqslant p^{1/2}$. Hence it is surprising that this estimate is false for all large primes $p$.

Theorem. For $p > 2$, $S(a) \ll p^{1/2}\log p$, and for all large $p$,

$$\max_a |S(a)| > \frac{2}{\pi} p^{1/2}\log p.$$
