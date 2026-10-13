**On the one-sided boundedness of discrepancy-function of the sequence $\{n\alpha\}$**

by

Y. DUPAIN (Bordeaux) and VERA T. SÓS (Budapest)

Let

$$
\Delta_N([a,b);\alpha)=\sum_{n=1}^N\chi_{[a,b)}(\{n\alpha\})-(b-a)N
$$

where $\{n\alpha\}$ is the fractional part of $n\alpha$, $0\leq a<b<1$ and $\chi_{[a,b)}$ is the characteristic function of $[a,b)$.

It was proved by Hecke [7] (part of sufficiency) and by Kesten [8] (the more difficult part of necessity), that $\Delta_N([a,b);\alpha)$ is bounded in $N$ if and only if

$$
b-a\in R(\alpha)\doteq\{\beta:\ \beta=\{k\alpha\}\text{ for some nonzero integer }k\}.
$$

Very elegant proofs of this theorem in the framework of ergodic theory are due to Furstenberg, Keynes and Shapiro [5], Halász [6] and Petersen [14]. It is remarkable, that on the other side this theorem — and further properties of $\Delta_N$ — have consequences for ergodic theory. (See e.g. Herman [9], [10], Deligne [1].)

Here we consider the question of one-sided boundedness. Some previous results already show the phenomenon, that the irregularity of the sequence $\{n\alpha\}$ is not necessarily a two-sided irregularity: e.g. though

$$
\sum_{n=1}^N\{n\alpha\}-\frac{1}{2}N=\Omega(\log N)
$$

(Ostrowski [13]) it can be one-sidedly bounded (T. Sós [15]).

It was observed (T. Sós [16], [17], Monteferrante — unpublished) that analogously, though $\Delta_N([a,b);\alpha)$ is unbounded when $b-a\notin R(\alpha)$ yet it can be one-sidedly bounded. More detailed and specified results have been proved by Dupain [3], [4], e.g. the following ones:

1. Suppose the partial quotients $(a_n)$ of the irrational $\alpha$ satisfy:

$$a_{2n-1} = 2 \quad \text{for } n \in N \quad \text{and} \quad \sum_{n=1}^{\infty} \frac{1}{a_{2n}} < \infty.$$

Then $\Delta_N([0, \frac{1}{2}); \alpha)$ is bounded from below.

2. Suppose $\alpha$ has unbounded partial quotients. Then there exist $\beta \notin R(\alpha)$ for which $\Delta_N([0, \beta))$ is one-sidedly bounded.

3. For $\alpha = (\sqrt{5}-1)/2$ and $\beta \notin R(\alpha)$ $\Delta_N([0, \beta))$ cannot be bounded from above.

The following theorem gives a necessary and sufficient condition for the one-sided boundedness of $\Delta_N([0, \beta); \alpha)$ in the case when $\alpha$ has bounded partial quotients. The “sufficient” part remains true for arbitrary irrational $\alpha$ but not the “necessary” part. This result includes 1 and 3.

**THEOREM A.** Suppose the irrational $\alpha$ has bounded partial quotients.

Then $\Delta_N([0, \beta); \alpha)$ is bounded from above if and only if for some nonnegative integers $k, n$ (with the usual notation (7)–(9))

(1) $\beta \equiv \{k\alpha\} - r\{q_{2n+1}\alpha\} \bmod 1,$

where

(2) $0 \leq k < q_{2n+2},$

(3) $0 \leq r \leq 1$ and $ra_{2\nu}$ is nonnegative integer for $\nu > n$. ${}^{(1)}$

Analogously, $\Delta_N([0, \beta); \alpha)$ is bounded from below if and only if for some nonnegative integers $k, n$

(4) $\beta \equiv \{k\alpha\} + r\{-q_{2n}\alpha\} \quad (\{-q_0\alpha\} =: 1)$

where

(5) $0 \leq k < q_{2n+1},$

(6) $0 \leq r \leq 1$ and $ra_{2\nu+1}$ is nonnegative integer for $\nu \geq n$.

**THEOREM B.** Let $\alpha$ be an arbitrary irrational number and $\beta$ be a number given by (1)–(3), resp. (4)–(6). Then $\Delta_N([0, \beta); \alpha)$ is bounded from above, resp. from below.

**Corollaries.** Let $\alpha$ be an irrational number, $(a_n)$ be the sequence of the partial quotients of $\alpha$.

(1) i.e. for $r = p/q$, $(p, q) = 1$, $q|a_{2\nu}$ for $\nu > n$.

I. Suppose

$$
a_{2n+1}\ \text{even for } n=0,1,\ldots,
$$

resp.

$$
a_{2n}\ \text{even for } n=1,2,\ldots
$$

Then

$$
\Delta_N([0,\tfrac12);\alpha),\quad \text{resp.}\quad
\Delta_N([0,\alpha/2);\alpha)\quad\text{and}\quad
\Delta_N([0,1-\alpha/2);\alpha)
$$

is bounded from below, resp. from above. (See 1.)

II. Suppose

$$
\text{g.c.d. }(a_{2n},a_{2n+2},\ldots,a_{2n+2k},\ldots)=1,\quad {}^{(2)}
$$

resp.

$$
\text{g.c.d. }(a_{2n+1},\ldots,a_{2n+2k+1},\ldots)=1
\quad\text{for }n=1,2,\ldots
$$

Then $\Delta_N([0,\beta);\alpha)$ is bounded from above, resp. from below if and only if it is bounded; if and only if $\beta=\{k\alpha\}$ with some integer $k$. (See 2.)

III. Suppose $\alpha$ has bounded partial quotients. Then the set of all the $\beta$'s with one-sidedly bounded $\Delta_N([0,\beta);\alpha)$ is a countable set. $^{(3)}$

**Notations and some previous results.** Let $\alpha=[0,a_1,a_2,\ldots]$ be the continued fraction expansion of $\alpha$. We shall use the notations and consequences:

$$
\begin{aligned}
\frac{p_n}{q_n}&=[0,a_1,\ldots,a_{n-1}],\quad
q_{n+1}=a_nq_n+q_{n-1},\quad
p_{n+1}=a_np_n+p_{n-1},\\
\theta_n&=q_n\alpha-p_n,\quad
\theta_{n+1}=a_n\theta_n+\theta_{n-1},
\end{aligned}
\tag{7}
$$

$$
\begin{aligned}
\lambda_n&=|\theta_n|=(-1)^{n+1}\theta_n,\\
\sum_{\nu=0}^{\infty}a_{k+2\nu}\theta_{k+2\nu}
&=-\theta_{k-1},\quad k=1,\ldots\quad(\theta_0=-1),
\end{aligned}
\tag{8}
$$

$$
\sum_{\nu=0}^{n}a_{k+2\nu}q_{k+2\nu}
=q_{k+2n+1}-q_{k-1},\quad k=1,\ldots\quad(q_0=0).
\tag{9}
$$

It is well known that each positive integer $N$ can be uniquely rep-
resented in the form

$$
N=\sum_{k=1}^{m}d_kq_k,
\tag{10}
$$

where

$$
0\leq d_1\leq a_1-1,\quad 0\leq d_k\leq a_k
\quad\text{for }k\geq2,
\tag{11}
$$

$$
d_k=0\quad\text{if }d_{k+1}=a_{k+1}.
\tag{12}
$$

$^{(2)}$ g.c.d. $(c_1,\ldots)$ denotes the greatest common divisor of $(c_1,\ldots)$.

$^{(3)}$ However, it could be shown that for $\alpha$ with unbounded partial quotients it can be a set of power of continuum.

It also is known (Descombes [2], Sós [18], Lesca [11], [12]) that each $\beta$ with $-\alpha \leq \beta < 1-\alpha$ can be uniquely represented in the form

$$
\tag{13}
\beta=\sum_{k=1}^{\infty}b_k\theta_k,
$$

where

$$
\tag{14}
0\leq b_1\leq a_1-1,\qquad 0\leq b_k\leq a_k\quad\text{for }k\geq2,
$$

$$
\tag{15}
b_k=0\quad\text{if}\quad b_{k+1}=a_{k+1},
$$

$$
\tag{16}
b_{2k+1}\ne a_{2k+1}\quad\text{for infinitely many positive integer }k.
$$

Conversely, every sequence which satisfies (14)–(16) by (13) determines a $\beta\in[-\alpha,1-\alpha)$. The following simple properties of the above expansions hold:

$$
\tag{17}
N=\sum_\nu d_\nu q_\nu>N'=\sum_\nu d'_\nu q_\nu
$$

iff for some $k$

$$
b_\nu=b'_\nu\quad\text{if }\nu>k\quad\text{and}\quad b_k>b'_k,
$$

$$
\tag{18}
\left|\sum_{\nu=n}^{\infty}b_\nu\theta_\nu\right|<\lambda_{n-1},\qquad n=1,\ldots\quad(\lambda_0=1),
$$

$$
\tag{19}
\left|\sum_{\nu=1}^{n}b_\nu q_\nu\right|<q_{n+1},\qquad n=1,\ldots,
$$

$$
\tag{20}
\begin{aligned}
b_k&=0\quad\text{for }k>k_0(\beta)\quad\text{iff}\quad
\beta\equiv\{k\alpha\}\bmod 1\quad\text{with some nonnegative integer }k,\\
b_{2k}&=a_{2k}\quad\text{for }k>k_0(\beta)\quad\text{iff}\quad
\beta\equiv\{-k\alpha\}\bmod 1\quad\text{with some positive integer }k.
\end{aligned}
$$

From the above propositions it follows easily that $\beta$ satisfies (1), (2) and (3), resp. (4), (5) and (6) iff (using the representation (13)–(16))

$$
\beta\equiv\sum_{\nu=1}^{\infty}b_\nu\theta_\nu\pmod 1,
$$

where

$$
\tag{21}
b_{2\nu+1}=0\quad\text{and}\quad b_{2\nu}=r a_{2\nu}\quad\text{for }\nu>n(\beta),
$$

resp.

$$
\tag{22}
\left\{
\begin{aligned}
b_{2\nu}&=0\quad\text{and}\quad b_{2\nu+1}=r a_{2\nu+1}\quad\text{for }\nu>n(\beta)\quad\text{or}\\
b_{2\nu}&=a_{2\nu}\quad\text{for }\nu>n(\beta).
\end{aligned}
\right.
$$

In the proofs of our theorems we shall consider instead of (3)–(6) (resp. (6)–(8)) the equivalent (21), resp. (22).

The expansion above turned out to be useful for different type of investigations in diophantine approximation. Our proof will be based on the observation that it is possible to handle the discrepancy-function $\Delta_N$ by this.

Let

$$
\Delta_N(\beta)=\Delta_N([0,\beta);\alpha)
$$

and also

$$
\Delta_N(\beta)=\Delta_N([0,1+\beta);\alpha)\quad\text{for }-\alpha<\beta<0.
$$

We shall use with the notation of (10) and (13) the “explicit” formula for $\Delta_N(\beta)$ (see V. T. Sós [17]):

$$
\tag{23}
\begin{aligned}
\Delta_N(\beta)
={}&\sum_{k=1}^{m}(-1)^{k+1}\min(b_k,d_k)
-d_k\left(q_k\sum_{\nu=k+1}^{\infty}b_\nu\theta_\nu
+\theta_k\sum_{\nu=1}^{k}b_\nu q_\nu\right)
+\sum_{k=1}^{m}\delta_k,
\end{aligned}
$$

where

$$
\tag{24}
\delta_k=
\begin{cases}
1 & \text{if }k\text{ odd},\ |b_k|>d_k\text{ and }
\displaystyle\sum_{\nu=1}^{k-1}d_\nu q_\nu>
\displaystyle\sum_{\nu=1}^{k-1}b_\nu q_\nu,\\[6pt]
-1 & \text{if }k\text{ even},\ b_k<d_k\text{ and }
\displaystyle\sum_{\nu=1}^{k-1}d_\nu q_\nu\leq
\displaystyle\sum_{\nu=1}^{k-1}b_\nu q_\nu,\\[6pt]
0 & \text{otherwise.}
\end{cases}
$$

We shall also use the following corollaries of (23):

$$
\tag{25}
\delta_{2k+1}=0\quad\text{if }b_{2k+1}=0,\qquad
\delta_{2k}=0\quad\text{if }d_{2k}=0.
$$

$$
\tag{26}
\text{Suppose for the expansions (10) and (13) that}
$$

$$
\beta=\sum_{\nu=1}^{\infty}b_{2\nu}\theta_{2\nu},\qquad
N=\sum_{\nu=0}^{n}d_{2\nu+1}q_{2\nu+1}.^{(4)}
$$

Then

$$
\Delta_N(\beta)=\sum_{k=0}^{n}d_{2k+1}\Delta_{q_{2k+1}}(\beta).
$$

(4) When we write $\beta=\sum b_k\theta_k,\ N=\sum d_kq_k$ it means the expansions (10), (13), under the conditions (11)–(12), resp. (14)–(16).

Put

$$
\begin{aligned}
D_k&=(-1)^{k+1}\min(b_k,d_k)-d_k\left(q_k\sum_{\nu>k}b_\nu\theta_\nu+\theta_k\sum_{\nu=1}^{k}b_\nu q_\nu\right),\\
B_k&=(-1)^{k+1}\min(b_k,d_k)-b_k\left(q_k\sum_{\nu>k}d_\nu\theta_\nu+\theta_k\sum_{\nu=1}^{k}d_\nu q_\nu\right).
\end{aligned}\tag{27}
$$

Then (by (18), (19) and (7)–(9)) $|D_k|\leq a_k, |B_k|\leq a_k$

$$|\Delta_{q_k}(\beta)|\leq 2.\tag{28}$$

Now we give the proof of the theorems for the case of boundedness from above. For the other one the proof runs analogously.

Proof of Theorem A is based on the following lemmata.

LEMMA 1. Let

$$
\beta=\sum_{\nu=1}^{\infty}b_\nu\theta_\nu,\qquad
\beta'=\sum_{\nu=1}^{\infty}b'_\nu\theta_\nu,
$$

where

$$b_\nu=b'_\nu\quad\text{for }\nu>\nu_0.$$

Then $\Delta_N(\beta)-\Delta_N(\beta')$ is bounded, more exactly

$$|\Delta_N(\beta)-\Delta_N(\beta')|\leq\sum_{b_\nu\neq b'_\nu}2(a_\nu+2).$$

Proof. It is enough to prove that in case

$$b_\nu=b'_\nu\quad\text{if }\nu\neq n$$

we have

$$|\Delta_N(\beta)-\Delta_N(\beta')|\leq 2a_n+4.\tag{29}$$

By (23)

$$
\begin{aligned}
\Delta_N(\beta)-\Delta_N(\beta')
&=\sum_{k=1}^{\infty}(D_k-D'_k)+\sum_{k=1}^{\infty}(\delta_k-\delta'_k)\\
&=\sum_{k=1}^{\infty}(B_k-B'_k)+\sum_{k=1}^{\infty}(\delta_k-\delta'_k)
=B_n-B'_n+\sum_{k=1}^{\infty}(\delta_k-\delta'_k).
\end{aligned}
$$

By (24) it is easy to see that

$$\delta_\nu=\delta'_\nu\quad\text{if }\nu\neq n\quad\text{and}\quad\nu\neq l,$$

where $l$ is defined by

$$
\begin{aligned}
b_\nu=b'_\nu=d_\nu\quad&\text{if }n<\nu<l,\\
b_l=b'_l\neq d_l.&
\end{aligned}
$$

Thus by this and by (25) we have (29).

LEMMA 2. Let $\alpha$ be an irrational number with bounded partial quotients; $a_n\leq A$ and

$$\beta=\sum_{\nu=1}^{\infty}b_\nu\theta_\nu$$

for which $b_{2k+1}\neq0$ holds for infinitely many nonnegative integer $k$. Then $\Delta_N(\beta)$ is unbounded from above.

Proof. From the assumption and (16) it follows that at least one of the following two conditions

(a) $b_{2k+1}=a_{2k+1},\quad b_{2k+3}=0,$

(b) $b_{2k+1}<a_{2k+1}$

holds for infinitely many $k$.

Suppose (a). Then

$$
\begin{aligned}
\Delta_{a_{2k+1}q_{2k+1}}(\beta)
&=a_{2k+1}\left(1-\theta_{2k+1}\sum_{\nu=1}^{2k+1}b_\nu q_\nu-q_{2k+1}\sum_{\nu=2k+2}^{\infty}b_\nu\theta_\nu\right)\\
&\geq a_{2k+1}\left(1-\lambda_{2k+2}q_{2k+2}-\lambda_{2k+4}q_{2k+1}\right)\\
&=a_{2k+1}(\lambda_{2k+2}-\lambda_{2k+4})q_{2k+1}
\geq\frac{1}{4(A+1)}.
\end{aligned}
$$

Secondly suppose (b). Then

$$
\begin{aligned}
\Delta_{b_{2k+1}q_{2k+1}}(\beta)
&=b_{2k+1}\left(1-\theta_{2k+1}\sum_{\nu=1}^{2k+1}b_\nu q_\nu-q_{2k+1}\sum_{\nu=2k+2}^{\infty}b_\nu\theta_\nu\right)\\
&\geq b_{2k+1}\left(1-\lambda_{2k+1}(b_{2k+1}+1)q_{2k+1}-q_{2k+1}\lambda_{2k+2}\right)\\
&\geq b_{2k+1}\lambda_{2k+1}q_{2k}\geq\frac{1}{(A+1)^2}.
\end{aligned}
$$

Let $c=\frac{1}{4}\cdot\frac{1}{(A+1)^2}$ and $2k_1+1<2k_2+1<\cdots$ be all the indices for which

$$\Delta_{b_{2k_i+1}q_{2k_i+1}}(\beta)>c$$

holds. Put

$$N=\sum_{i=1}^{n}b_{2k_i+1}q_{2k_i+1}.$$

By (23) and (24) we have

$$\Delta_N(\beta)\geq\sum_{i=1}^{n}\Delta_{b_{2k_i+1}q_{2k_i+1}}(\beta)>nc.$$

By Lemma 1 and Lemma 2 to finish the proof of the necessity of the conditions (1)–(3) ((21)) we may suppose that $b_{2k+1}=0$ for $k=0,1,\dots$

LEMMA 3. Let

$$
\beta=\sum_{\nu=1}^{\infty}b_{2\nu}\theta_{2\nu}.
$$

If with a positive constant $c$ we have

$$
|\Delta_{q_{2k+1}}(\beta)|>c
$$

for infinitely many $k$, then $\Delta_N(\beta)$ is unbounded from above.

Proof. When

$$
\Delta_{q_{2k+1}}(\beta)>c
$$

holds for infinitely many $k$, then by the same argument as in Lemma 2 it is obvious that $\sup_N\Delta_N(\beta)=+\infty$.

Now suppose that

$$
\Delta_{q_{2k+1}}(\beta)<-c
$$

holds and consequently

$$
\Delta_{a_{2k+1}q_{2k+1}}(\beta)<-c
$$

holds for infinitely many $k$; for $0<k_1<k_2<\dots$ let $K=\{k_1,k_2,\dots\}$. Put

$$
N=\sum_{i=1}^n a_{2k_i+1}q_{2k_i+1}\quad(k_i\ne0).
$$

Then

$$
\Delta_N(\beta)<-nc.
$$

Now let

$$
N'=\sum_{\substack{k\leq k_n\\ k\notin K}}a_{2k+1}q_{2k+1}-1.
$$

Since

$$
N+N'=q_{2k_n+2}-1=(a_1-1)q_1+\sum_{k=1}^{n}a_{2k+1}q_{2k+1}
$$

by (25), (26) and (28) we have

$$
|\Delta_{q_{2k_n+2}-1}|=|\Delta_N(\beta)+\Delta_{N'}(\beta)|\leq|\Delta_{q_{2k_n+2}}|+1\leq3.
$$

Hence

$$
\Delta_{N'}(\beta)\geq nc-3.
$$

LEMMA 4. Let $\alpha$ be an irrational number with bounded partial quotients; $a_n\leq A$ and

$$
\beta=\sum_{\nu=1}^{\infty}b_{2\nu}\theta_{2\nu}.
$$

If

$$
(30)\quad r=\varliminf_{n\to\infty}\frac{b_{2n}}{a_{2n}}\ne\lim_{n\to\infty}\frac{b_{2n}}{a_{2n}},
$$

$\Delta_N(\beta)$ is unbounded from above.

Proof. Since by the assumption the range of $r_{2k}=b_{2k}/a_{2k}$ is finite, by Lemma 1 we may suppose, that

$$
r=\varliminf_{n\to\infty}\frac{b_{2n}}{a_{2n}}=\min\frac{b_{2n}}{a_{2n}}.
$$

(30) implies that for infinitely many $k$ we have with some $m=m(k)>k$

$$
(31)\quad r_{2k}>r,\quad r_{2\nu}=r\quad\text{for}\quad k+1\leq\nu\leq m,\quad r_{2m+2}>r.
$$

By (23) we have, using $b_{2\nu}=r_{2\nu}a_{2\nu}$ and (31)

$$
\begin{aligned}
\Delta_{q_{2m+1}}&=q_{2m+1}\sum_{\nu>m}b_{2\nu}\lambda_{2\nu}-\lambda_{2m+1}\sum_{\nu=1}^{m}b_{2\nu}q_{2\nu}\\
&=r\lambda_{2m+1}+q_{2m+1}\sum_{\nu>m}(r_{2\nu}-r)a_{2\nu}\lambda_{2\nu}-\lambda_{2m+1}\sum_{\nu=1}^{k}(r_{2\nu}-r)a_{2\nu}\lambda_{2\nu}
\end{aligned}
$$

and

$$
\begin{aligned}
\Delta_{q_{2k+1}}&=q_{2k+1}\sum_{\nu>m}b_{2\nu}\lambda_{2\nu}-\lambda_{2k+1}\sum_{\nu=1}^{k}(r_{2\nu}-r)a_{2\nu}\lambda_{2\nu}\\
&=r\lambda_{2k+1}+q_{2k+1}\sum_{\nu>m}(r_{2\nu}-r)a_{2\nu}\lambda_{2\nu}-\lambda_{2k+1}\sum_{\nu=1}^{k}(r_{2\nu}-r)a_{2\nu}\lambda_{2\nu}.
\end{aligned}
$$

Thus

$$
\begin{aligned}
\Delta_{q_{2m+1}}-\Delta_{q_{2k+1}}&=r(\lambda_{2m+1}-\lambda_{2k+1})+(q_{2m+1}-q_{2k+1})\sum_{\nu>m}(r_{2\nu}-r)a_{2\nu}\lambda_{2\nu}\\
&\quad+(\lambda_{2k+1}-\lambda_{2m+1})\sum_{\nu=1}^{k}(r_{2\nu}-r)a_{2\nu}q_{2\nu}\\
&\geq(q_{2m+1}-q_{2k+1})(r_{2m+2}-r)a_{2m+2}\lambda_{2m+2}\\
&\quad+(\lambda_{2k+1}-\lambda_{2m+1})(r_{2k}-r)a_{2k}\lambda_{2k}-\lambda_{2k+1}.
\end{aligned}
$$

Since

$$
q_{2m+1}-q_{2k+1}\geq a_{2m}q_{2m},\qquad \lambda_{2k+1}-\lambda_{2m+1}\geq a_{2k+2}\lambda_{2k+2}
$$

and

$$
r_{2m+2}-r\geq\frac{1}{a_{2m+2}a_{2m}},\qquad r_{2k}-r>\frac{1}{a_{2k}a_{2m}},
$$

we easily get

$$
\Delta_{q_{2m+1}}-\Delta_{q_{2k+1}}\geq\frac{1}{4}\frac{1}{(A+1)^3}-\lambda_{2k+1}.
$$

Hence, with $c=\frac{1}{8}\frac{1}{(A+1)^3}$

$$\max(|\Delta_{q_{2m+1}}(\beta)|,|\Delta_{q_{2k+1}}(\beta)|)>c\quad\text{if}\quad k>k_0.$$

Thus by Lemma 3 we get that under the condition (30)

$$\sup_N\Delta_N(\beta)=+\infty.$$

Now by the above lemmata we know that when $\Delta_N(\beta)$ is bounded from above, then in the expansion

$$\beta=\sum_{k=1}^{\infty}b_k\theta_k$$

we have

$$b_{2k+1}=0\quad\text{for}\quad k>k_0$$

and

$$b_{2k}=ra_{2k}\quad\text{for}\quad k>k_0^*.$$

But this means that, with some $n_0$

$$\beta=\sum_{k=1}^{n_0-1}b_k\theta_k+r\sum_{2k>n_0}a_{2k}\theta_{2k}.$$

This proves the “necessity” part of Theorem A.

Proof of Theorem A will be finished, when we prove the “sufficient” part by the more general Theorem B.

Proof of Theorem B. The proof will follow by the following simple

LEMMA 5. Let with $0\leq r\leq 1$

$$\beta=\sum_{\nu=1}^{\infty}b_{2\nu}\theta_{2\nu}\quad\text{and}\quad b_{2\nu}=ra_{2\nu}\quad\text{for }\nu=1,\ldots,$$

$$N=\sum_{\nu=1}^{m}d_\nu q_\nu\quad\text{and}\quad N^+=N-\sum_\nu d_{2\nu}q_{2\nu}.$$

Then

$$\Delta_{N^+}(\beta)\geq\Delta_N(\beta).\tag{32}$$

Proof. By (23) and (25)

$$\Delta_{N^+}(\beta)-\Delta_N(\beta)=-\sum_kD_{2k}(N).$$

But

$$\begin{aligned}
-D_{2k}&=\min(b_{2k},d_{2k})-d_{2k}\left[q_{2k}\sum_{\nu=k+1}^{\infty}b_{2\nu}\lambda_{2\nu}+\lambda_{2k}\sum_{\nu=1}^{k}b_{2\nu}q_{2\nu}\right]\\
&=\min(ra_{2k},d_{2k})-rd_{2k}\left[q_{2k}\lambda_{2k+1}+\lambda_{2k}(q_{2k+1}-1)\right]\\
&\geq\min(ra_{2k},d_{2k})-rd_{2k}\geq0
\end{aligned}$$

which proves (32).

Now let $N^+$ be the set of integers $N$, for which in their expansion (with respect to $\alpha$)

$$N=\sum_{\nu=1}^{m}d_\nu q_\nu,\quad d_{2\nu}=0\quad\text{for all }\nu.$$

To finish the proof of the theorem by Lemma 1 and Lemma 5 it is enough to prove that if

$$\beta=\sum b_{2\nu}\theta_{2\nu},\quad b_{2\nu}=ra_{2\nu},\quad \nu=1,2,\ldots$$

then

$$\sup_{N\in N^+}\Delta_N(\beta)<\infty.$$

Using (9) and (26) we get

$$\begin{aligned}
\Delta_N(\beta)&=\sum d_{2k+1}\Delta_{2k+1}(\beta)\\
&=-\sum_{k=1}^{m}d_{2k+1}\left[q_{2k+1}\sum_{\nu>k}b_{2\nu}\theta_{2\nu}+\theta_{2k+1}\sum_{\nu=1}^{k}b_{2\nu}q_{2\nu}\right]\\
&=\sum d_{2k+1}\left[q_{2k+1}r\lambda_{2k+1}-\lambda_{2k+1}r(q_{2k+1}-1)\right]\\
&=\sum d_{2k+1}\lambda_{2k+1}\leq1.
\end{aligned}$$

Remark. It could be shown, that the conclusion in Lemma 3 remains true without the assumption $\alpha$ has bounded partial quotients.

Also the conclusion in Lemma 5 remains true with the weaker assump-  
tion $(a_{2n})$ is bounded. This means, that the conclusion of Theorem A remains true when we suppose only the boundedness of $(a_{2n})$ (for the boundedness of $\Delta_N(\beta)$ from above) resp. the boundedness of $a_{2n+1}$ (for the boundedness of $\Delta_N(\beta)$ from below).

References

[1] P. Deligne, *Les difféomorphismes du cercle*, Séminaire Bourbaki, no. 447,  
1976.

[2] I. R. Descombes, *Sur la répartition des sommets d'une ligne polygonale régu-  
lière nonfermée*, Ann. Sci. École Norm. Sup. 75 (1956), pp. 284–355.

[3] Y. Dupain, *Intervalles à restes majorés pour la suite $(n\alpha)$*, Acta Math. Acad. Sci. Hungar. 29 (1977), pp. 289–303.

[4] — *Intervalles à restes majores pour la suite $(n\alpha)$*, Bull. Soc. Math. France (to appear).

[5] H. Furstenberg, H. Keynes, L. Shapiro, *Prime flows in topological dynamics*, Israel J. Math. 14 (1973), pp. 26–38.

[6] G. Halász, *Remarks on the remainder in Birkhoff's ergodic theorem*, Acta Math. Acad. Sci. Hungar. 27 (1976), pp. 389–396.

[7] E. Hecke, *Über analytische Functionen und die Verteilung von Zahlen mod Eins*, Abh. Math. Sem. Hamburg 1 (1922), pp. 54–76.

[8] H. Kesten, *On a conjecture of Erdős and Szüsz related to uniform distribution mod 1*, Acta Arith. 12 (1966), pp. 193–212.

[9] M. R. Herman, *Conjugaison $C^\infty$ des difféomorphismes du cercle dont le nombre de rotation satisfait à une condition arithmétique*, C. R. Acad. Sci., Paris, 282 (1976), pp. A503–A506.

[10] — *Sur la conjugaison différentiable des difféomorphismes du cercle à des rotations*, Thèses, Orsay, CNRS, No. A.O. 12. 451.

[11] J. Lesca, *Sur la repartition modulo 1 des suites*, Seminaire Delange–Pisot–Poiton (1966–67), f.1, n.2.

[12] — *Sur la repartition modulo 1 de la suite $n\alpha$*, Acta Arith. 20 (1972), pp. 345–352.

[13] A. Ostrowski, *Bemerkungen zur Theorie der diophantischen Approximationen*, Abh. Math. Sem. Hamburg 1 (1922), pp. 77–98.

[14] K. Petersen, *On a series of cosecants related to a problem in ergodic theory*, Comp. Math. 26 (3) (1973), pp. 313–317.

[15] V. T. Sós, *On the theory of diophantine approximation I*, Acta Math. Acad. Sci. Hungar. 8 (1957), pp. 461–472.

[16] — *On the distribution of the sequence $\{n\alpha\}$*, Tagungsbericht Math. Inst., Oberwolfach, 28 (1972).

[17] — *On the discrepancy of the sequence $\{n\alpha\}$*, Coll. Math. Soc. J. Bolyai, Vol. 13, pp. 359–367, 1976.

[18] — *On the theory of diophantine approximation II*, Acta Math. Acad. Sci. Hungar. 9 (1958), pp. 229–241.

U.E.R. DE MATHÉMATIQUES ET INFORMATIQUE  
UNIVERSITÉ DE BORDEAUX I  
Talence, France

EÖTVÖS LORÁND UNIVERSITY  
DEPARTMENT OF ANALYSIS I  
Budapest, Hungary

*Received on 15. 2. 1978* (1044)
