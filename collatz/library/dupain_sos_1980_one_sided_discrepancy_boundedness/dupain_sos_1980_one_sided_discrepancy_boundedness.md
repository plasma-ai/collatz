**On the one-sided boundedness of discrepancy-function of the sequence  $\{n\alpha\}$** 

by

Y. DUPAIN (Bordeaux) and VERA T. SÓS (Budapest)

Let

$$\Delta_N([a, b); a) = \sum_{n=1}^N \chi_{[a,b)}(\{na\}) - (b-a)N$$

where  $\{n\alpha\}$  is the fractional part of  $n\alpha$ ,  $0 \leq a < b < 1$  and  $\chi_{[a,b)}$  is the characteristic function of  $[a, b)$ .

It was proved by Hecke [7] (part of sufficiency) and by Kesten [8] (the more difficult part of necessity), that  $\Delta_N([a, b); a)$  is bounded in  $N$  if and only if

$$b - a \in R(a) \doteq \{\beta: \beta = \{k\alpha\} \text{ for some nonzero integer } k\}.$$

Very elegant proofs of this theorem in the framework of ergodic theory are due to Furstenberg, Keynes and Shapiro [5], Halász [6] and Petersen [14]. It is remarkable, that on the other side this theorem — and further properties of  $\Delta_N$  — have consequences for ergodic theory. (See e.g. Herman [9], [10], Deligne [1].)

Here we consider the question of one-sided boundedness. Some previous results already show the phenomenon, that the irregularity of the sequence  $\{n\alpha\}$  is not necessarily a two-sided irregularity: e.g. though

$$\sum_{n=1}^N \{n\alpha\} - \frac{1}{2}N = \Omega(\log N)$$

(Ostrowski [13]) it can be one-sidedly bounded (T. Sós [15]).

It was observed (T. Sós [16], [17], Monteferrante — unpublished) that analogously, though  $\Delta_N([a, b); a)$  is unbounded when  $b - a \notin R(a)$  yet it can be one-sidedly bounded. More detailed and specified results have been proved by Dupain [3], [4], e.g. the following ones:

I. Suppose the partial quotients  $(a_n)$  of the irrational  $a$  satisfy:

$$a_{2n-1} = 2 \quad \text{for } n \in N \quad \text{and} \quad \sum_{n=1}^{\infty} \frac{1}{a_{2n}} < \infty.$$

Then  $\Delta_N([0, \frac{1}{2}]; a)$  is bounded from below.

2. Suppose  $a$  has unbounded partial quotients. Then there exist  $\beta \notin R(a)$  for which  $\Delta_N([0, \beta))$  is one-sidedly bounded.

3. For  $a = (\sqrt{5}-1)/2$  and  $\beta \notin R(a)$   $\Delta_N([0, \beta))$  cannot be bounded from above.

The following theorem gives a necessary and sufficient condition for the one-sided boundedness of  $\Delta_N([0, \beta); a)$  in the case when  $a$  has bounded partial quotients. The “sufficient” part remains true for arbitrary irrational  $a$  but not the “necessary” part. This result includes 1 and 3.

**THEOREM A.** Suppose the irrational  $a$  has bounded partial quotients.

Then  $\Delta_N([0, \beta); a)$  is bounded from above if and only if for some nonnegative integers  $k, n$  (with the usual notation (7)–(9))

(1)  $\beta \equiv \{ka\} - r\{q_{2n+1}a\} \pmod{1},$ 

where

(2)  $0 \leq k < q_{2n+2},$ 

(3)  $0 \leq r \leq 1$  and  $ra_{2r}$  is nonnegative integer for  $r > n$ . (1)

Analogously,  $\Delta_N([0, \beta); a)$  is bounded from below if and only if for some nonnegative integers  $k, n$ 

(4)  $\beta \equiv \{ka\} + r\{-q_{2n}a\} \quad (\{-q_0a\} =: 1)$ 

where

(5)  $0 \leq k < q_{2n+1},$ 

(6)  $0 \leq r \leq 1$  and  $ra_{2r+1}$  is nonnegative integer for  $r \geq n$ .

**THEOREM B.** Let  $a$  be an arbitrary irrational number and  $\beta$  be a number given by (1)–(3), resp. (4)–(6). Then  $\Delta_N([0, \beta); a)$  is bounded from above, resp. from below.

**Corollaries.** Let  $a$  be an irrational number,  $(a_n)$  be the sequence of the partial quotients of  $a$ .

I. Suppose

$$a_{2n+1} \text{ even for } n = 0, 1, \dots,$$

resp.

$$a_{2n} \text{ even for } n = 1, 2, \dots$$

Then

$$\Delta_N([0, \frac{1}{2}]; a), \quad \text{resp.} \quad \Delta_N([0, a/2); a) \quad \text{and} \quad \Delta_N([0, 1-a/2); a)$$

is bounded from below, resp. from above. (See 1.)

II. Suppose

$$\text{g.c.d. } (a_{2n}, a_{2n+2}, \dots, a_{2n+2k}, \dots) = 1, \quad (2)$$

resp.

$$\text{g.c.d. } (a_{2n+1}, \dots, a_{2n+2k+1}, \dots) = 1 \quad \text{for } n = 1, 2, \dots$$

Then  $\Delta_N([0, \beta); a)$  is bounded from above, resp. from below if and only if it is bounded; if and only if  $\beta = \{ka\}$  with some integer  $k$ . (See 2.)

III. Suppose  $a$  has bounded partial quotients. Then the set of all the  $\beta$ 's with one-sidedly bounded  $\Delta_N([0, \beta); a)$  is a countable set. (3)

**Notations and some previous results.** Let  $a = [0, a_1, a_2, \dots]$  be the continued fraction expansion of  $a$ . We shall use the notations and consequences:

(7)  $\frac{p_n}{q_n} = [0, a_1, \dots, a_{n-1}], \quad q_{n+1} = a_n q_n + q_{n-1}, \quad p_{n+1} = a_n p_n + p_{n-1},$ 

$$\theta_n = q_n a - p_n, \quad \theta_{n+1} = a_n \theta_n + \theta_{n-1},$$

(8)  $\lambda_n = |\theta_n| = (-1)^{n+1} \theta_n,$ 

$$\sum_{v=0}^{\infty} a_{k+2v} \theta_{k+2v} = -\theta_{k-1}, \quad k = 1, \dots \quad (\theta_0 = -1),$$

(9)

$$\sum_{v=0}^n a_{k+2v} q_{k+2v} = q_{k+2n+1} - q_{k-1}, \quad k = 1, \dots \quad (q_0 = 0).$$

It is well known that each positive integer  $N$  can be uniquely represented in the form

(10)  $N = \sum_{k=1}^m d_k q_k,$ 

where

(11)  $0 \leq d_1 \leq a_1 - 1, \quad 0 \leq d_k \leq a_k \quad \text{for } k \geq 2,$ 

(12)  $d_k = 0 \quad \text{if } d_{k+1} = a_{k+1}.$ 

(1) i.e. for  $r = p/q$ ,  $(p, q) = 1$ ,  $q|a_{2r}$  for  $r > n$ .

(2) g.c.d.  $(c_1, \dots)$  denotes the greatest common divisor of  $(c_1, \dots)$ .

(3) However, it could be shown that for  $a$  with unbounded partial quotients it can be a set of power of continuum.

It also is known (Descombes [2], Sós [18], Lesca [11], [12]) that each  $\beta$  with  $-\alpha \leq \beta < 1 - \alpha$  can be uniquely represented in the form

$$(13) \quad \beta = \sum_{k=1}^{\infty} b_k \theta_k,$$

where

$$(14) \quad 0 \leq b_1 \leq a_1 - 1, \quad 0 \leq b_k \leq a_k \quad \text{for } k \geq 2,$$

$$(15) \quad b_k = 0 \quad \text{if } b_{k+1} = a_{k+1},$$

$$(16) \quad b_{2k+1} \neq a_{2k+1} \quad \text{for infinitely many positive integer } k.$$

Conversely, every sequence which satisfies (14)–(16) by (13) determines a  $\beta \in [-\alpha, 1 - \alpha)$ . The following simple properties of the above expansions hold:

$$(17) \quad N = \sum_v d_v q_v > N' = \sum_v d'_v q_v,$$

iff for some  $k$ 

$$(18) \quad b_v = b'_v \quad \text{if } v > k \quad \text{and} \quad b_k > b'_k,$$

$$\left| \sum_{v=n}^{\infty} b_v \theta_v \right| < \lambda_{n-1}, \quad n = 1, \dots \quad (\lambda_0 = 1),$$

$$(19) \quad \left| \sum_{v=1}^n b_v q_v \right| < q_{n+1}, \quad n = 1, \dots,$$

$$(20) \quad b_k = 0 \quad \text{for } k > k_0(\beta) \text{ iff } \beta \equiv \{k\alpha\} \text{ mod } 1 \text{ with some nonnegative integer } k,$$

$$b_{2k} = a_{2k} \quad \text{for } k > k_0(\beta) \text{ iff } \beta \equiv \{-k\alpha\} \text{ mod } 1 \text{ with some positive integer } k.$$

From the above propositions it follows easily that  $\beta$  satisfies (1), (5 and (3), resp. (4), (5) and (6) iff (using the representation (13)–(16))

$$\beta \equiv \sum_{v=1}^{\infty} b_v \theta_v \pmod{1},$$

where

$$(21) \quad b_{2v+1} = 0 \quad \text{and} \quad b_{2v} = r a_{2v} \quad \text{for } v > n(\beta),$$

resp.

$$(22) \quad \begin{cases} b_{2v} = 0 & \text{and } b_{2v+1} = r a_{2v+1} \quad \text{for } v > n(\beta) \\ b_{2v} = a_{2v} & \text{for } v > n(\beta). \end{cases}$$

In the proofs of our theorems we shall consider instead of (3)–(6) (resp. (6)–(8)) the equivalent (21), resp. (22).

The expansion above turned out to be useful for different type of investigations in diophantine approximation. Our proof will be based on the observation that it is possible to handle the discrepancy-function  $\Delta_N$  by this.

Let

$$\Delta_N(\beta) = \Delta_N([0, \beta); \alpha)$$

and also

$$\Delta_N(\beta) = \Delta_N([0, 1 + \beta); \alpha) \quad \text{for } -\alpha < \beta < 0.$$

We shall use with the notation of (10) and (13) the “explicit” formula for  $\Delta_N(\beta)$  (see V. T. Sós [17]):

$$(23) \quad \Delta_N(\beta) = \sum_{k=1}^m (-1)^{k+1} \min(b_k, d_k) - d_k \left( q_k \sum_{v=k+1}^{\infty} b_v \theta_v + \theta_k \sum_{v=1}^k b_v q_v \right) + \sum_{k=1}^m \delta_k,$$

where

$$(24) \quad \delta_k = \begin{cases} 1 & \text{if } k \text{ odd, } |b_k| > d_k \text{ and } \sum_{v=1}^{k-1} d_v q_v > \sum_{v=1}^{k-1} b_v q_v, \\ -1 & \text{if } k \text{ even, } b_k < d_k \text{ and } \sum_{v=1}^{k-1} d_v q_v \leq \sum_{v=1}^{k-1} b_v q_v, \\ 0 & \text{otherwise.} \end{cases}$$

We shall also use the following corollaries of (23):

$$(25) \quad \delta_{2k+1} = 0 \quad \text{if } b_{2k+1} = 0, \quad \delta_{2k} = 0 \quad \text{if } d_{2k} = 0.$$

(26) Suppose for the expansions (10) and (13) that

$$\beta = \sum_{v=1}^{\infty} b_v \theta_v, \quad N = \sum_{v=0}^n d_{2v+1} q_{2v+1}. \quad (4)$$

Then

$$\Delta_N(\beta) = \sum_{k=0}^n d_{2k+1} \Delta_{q_{2k+1}}(\beta).$$

(4) When we write  $\beta = \sum b_k \theta_k$ ,  $N = \sum d_k q_k$  it means the expansions (10), (13), under the conditions (11)–(12), resp. (14)–(16).

Put

$$(27) \quad D_k = (-1)^{k+1} \min(b_k, d_k) - d_k \left( q_k \sum_{\nu > k} b_\nu \theta_\nu + \theta_k \sum_{\nu=1}^k b_\nu q_\nu \right),$$

$$B_k = (-1)^{k+1} \min(b_k, d_k) - b_k \left( q_k \sum_{\nu > k} d_\nu \theta_\nu + \theta_k \sum_{\nu=1}^k d_\nu q_\nu \right).$$

Then (by (18), (19) and (7)–(9))  $|D_k| \leq a_k, |B_k| \leq a_k$ 

$$(28) \quad |\Delta_{q_k}(\beta)| \leq 2.$$

Now we give the proof of the theorems for the case of boundedness from above. For the other one the proof runs analogously.

Proof of Theorem A is based on the following lemmata.

LEMMA 1. Let

$$\beta = \sum_{\nu=1}^{\infty} b_\nu \theta_\nu, \quad \beta' = \sum_{\nu=1}^{\infty} b'_\nu \theta_\nu,$$

where

$$b_\nu = b'_\nu \quad \text{for } \nu > \nu_0.$$

Then  $\Delta_N(\beta) - \Delta_N(\beta')$  is bounded, more exactly

$$|\Delta_N(\beta) - \Delta_N(\beta')| \leq \sum_{b_\nu \neq b'_\nu} 2(a_\nu + 2).$$

Proof. It is enough to prove that in case

$$b_\nu = b'_\nu \quad \text{if } \nu \neq n$$

we have

$$(29) \quad |\Delta_N(\beta) - \Delta_N(\beta')| \leq 2a_n + 4.$$

By (23)

$$\begin{aligned} \Delta_N(\beta) - \Delta_N(\beta') &= \sum_{k=1}^{\infty} (D_k - D'_k) + \sum_{k=1}^{\infty} (\delta_k - \delta'_k) \\ &= \sum_{k=1}^{\infty} (B_k - B'_k) + \sum_{k=1}^{\infty} (\delta_k - \delta'_k) = B_n - B'_n + \sum_{k=1}^{\infty} (\delta_k - \delta'_k). \end{aligned}$$

By (24) it is easy to see that

$$\delta_\nu = \delta'_\nu \quad \text{if } \nu \neq n \quad \text{and} \quad \nu \neq l,$$

where  $l$  is defined by

$$\begin{aligned} b_\nu = b'_\nu = d_\nu \quad \text{if } n < \nu < l, \\ b_l = b'_l \neq d_l. \end{aligned}$$

LEMMA 2. Let  $a$  be an irrational number with bounded partial quotients;  $a_n \leq A$  and

$$\beta = \sum_{\nu=1}^{\infty} b_\nu \theta_\nu$$

for which  $b_{2k+1} \neq 0$  holds for infinitely many nonnegative integer  $k$ . Then  $\Delta_N(\beta)$  is unbounded from above.

Proof. From the assumption and (16) it follows that at least one of the following two conditions

$$(a) \quad b_{2k+1} = a_{2k+1}, \quad b_{2k+3} = 0,$$

$$(b) \quad b_{2k+1} < a_{2k+1}$$

holds for infinitely many  $k$ .

Suppose (a). Then

$$\begin{aligned} \Delta_{a_{2k+1} q_{2k+1}}(\beta) &= a_{2k+1} \left( 1 - \theta_{2k+1} \sum_{\nu=1}^{2k+1} b_\nu q_\nu - q_{2k+1} \sum_{\nu=2k+2}^{\infty} b_\nu \theta_\nu \right) \\ &\geq a_{2k+1} (1 - \lambda_{2k+2} q_{2k+2} - \lambda_{2k+4} q_{2k+1}) \\ &= a_{2k+1} (\lambda_{2k+2} - \lambda_{2k+4}) q_{2k+1} \geq \frac{1}{4(A+1)}. \end{aligned}$$

Secondly suppose (b). Then

$$\begin{aligned} \Delta_{b_{2k+1} q_{2k+1}}(\beta) &= b_{2k+1} \left( 1 - \theta_{2k+1} \sum_{\nu=1}^{2k+1} b_\nu q_\nu - q_{2k+1} \sum_{\nu=2k+2}^{\infty} b_\nu \theta_\nu \right) \\ &\geq b_{2k+1} (1 - \lambda_{2k+1} (b_{2k+1} + 1) q_{2k+1} - q_{2k+1} \lambda_{2k+2}) \\ &\geq b_{2k+1} \lambda_{2k+1} q_{2k} \geq \frac{1}{(A+1)^2}. \end{aligned}$$

Let  $e = \frac{1}{4} \cdot \frac{1}{(A+1)^2}$  and  $2k_1 + 1 < 2k_2 + 1 < \dots$  be all the indices for which

$$\Delta_{b_{2k_1+1} q_{2k_1+1}}(\beta) > c$$

holds. Put

$$N = \sum_{i=1}^n b_{2k_i+1} q_{2k_i+1}.$$

By (23) and (24) we have

$$\Delta_N(\beta) \geq \sum_{i=1}^n \Delta_{b_{2k_i+1} q_{2k_i+1}}(\beta) > nc.$$

By Lemma 1 and Lemma 2 to finish the proof of the necessity of the conditions (1)–(3) ((21)) we may suppose that  $b_{2k+1} = 0$  for  $k = 0, 1, \dots$ 

LEMMA 3. Let

$$\beta = \sum_{r=1}^{\infty} b_{2r} \theta_{2r}.$$

If with a positive constant  $c$  we have

$$|\Delta_{a_{2k+1}}(\beta)| > c$$

for infinitely many  $k$ , then  $\Delta_N(\beta)$  is unbounded from above.

Proof. When

$$\Delta_{a_{2k+1}}(\beta) > c$$

holds for infinitely many  $k$ , then by the same argument as in Lemma 2 it is obvious that  $\sup_N \Delta_N(\beta) = +\infty$ .

Now suppose that

$$\Delta_{a_{2k+1}}(\beta) < -c$$

holds and consequently

$$\Delta_{a_{2k+1}a_{2k+1}}(\beta) < -c$$

holds for infinitely many  $k$ ; for  $0 < k_1 < k_2 < \dots$  let  $K = \{k_1, k_2, \dots\}$ . Put

$$N = \sum_{i=1}^n a_{2k_i+1} q_{2k_i+1} \quad (k_i \neq 0).$$

Then

$$\Delta_N(\beta) < -nc.$$

Now let

$$N' = \sum_{\substack{k \leq k_n \\ k \notin K}} a_{2k+1} q_{2k+1} - 1.$$

Since

$$N + N' = q_{2k_n+2} - 1 = (a_1 - 1) q_1 + \sum_{k=1}^n a_{2k+1} q_{2k+1}$$

by (25), (26) and (28) we have

$$|\Delta_{a_{2k_n+2}}(\beta) - 1| = |\Delta_N(\beta) + \Delta_{N'}(\beta)| \leq |\Delta_{a_{2k_n+2}}(\beta)| + 1 \leq 3.$$

Hence

$$\Delta_{N'}(\beta) \geq nc - 3.$$

LEMMA 4. Let  $a$  be an irrational number with bounded partial quotients;  $a_n \leq A$  and

$$\beta = \sum_{r=1}^{\infty} b_{2r} \theta_{2r}.$$

If

$$(30) \quad r = \lim_{n \rightarrow \infty} \frac{b_{2n}}{a_{2n}} \neq \lim_{n \rightarrow \infty} \frac{b_{2n}}{a_{2n}},$$

 $\Delta_N(\beta)$  is unbounded from above.

Proof. Since by the assumption the range of  $r_{2k} = b_{2k}/a_{2k}$  is finite, by Lemma 1 we may suppose, that

$$r = \lim_{n \rightarrow \infty} \frac{b_{2n}}{a_{2n}} = \min \frac{b_{2n}}{a_{2n}}.$$

(30) implies that for infinitely many  $k$  we have with some  $m = m(k) > k$ 

$$(31) \quad r_{2k} > r, \quad r_{2r} = r \quad \text{for } k+1 \leq r \leq m, \quad r_{2m+2} > r.$$

By (23) we have, using  $b_{2r} = r_{2r} a_{2r}$  and (31)

$$\begin{aligned} \Delta_{a_{2m+1}} &= q_{2m+1} \sum_{r>m} b_{2r} \lambda_{2r} - \lambda_{2m+1} \sum_{r=1}^m b_{2r} q_{2r} \\ &= r \lambda_{2m+1} + q_{2m+1} \sum_{r>m} (r_{2r} - r) a_{2r} \lambda_{2r} - \lambda_{2m+1} \sum_{r=1}^k (r_{2r} - r) a_{2r} \lambda_{2r} \end{aligned}$$

and

$$\begin{aligned} \Delta_{a_{2k+1}} &= q_{2k+1} \sum_{r>m} b_{2r} \lambda_{2r} - \lambda_{2k+1} \sum_{r=1}^k (r_{2r} - r) a_{2r} \lambda_{2r} \\ &= r \lambda_{2k+1} + q_{2k+1} \sum_{r>m} (r_{2r} - r) a_{2r} \lambda_{2r} - \lambda_{2k+1} \sum_{r=1}^k (r_{2r} - r) a_{2r} \lambda_{2r}. \end{aligned}$$

Thus

$$\begin{aligned} \Delta_{a_{2m+1}} - \Delta_{a_{2k+1}} &= r(\lambda_{2m+1} - \lambda_{2k+1}) + (q_{2m+1} - q_{2k+1}) \sum_{r>m} (r_{2r} - r) a_{2r} \lambda_{2r} + \\ &\quad + (\lambda_{2k+1} - \lambda_{2m+1}) \sum_{r=1}^k (r_{2r} - r) a_{2r} q_{2r} \\ &\geq (q_{2m+1} - q_{2k+1})(r_{2m+2} - r) a_{2m+2} \lambda_{2m+2} + \\ &\quad + (\lambda_{2k+1} - \lambda_{2m+1})(r_{2k} - r) a_{2k} \lambda_{2k} - \lambda_{2k+1}. \end{aligned}$$

Since

$$q_{2m+1} - q_{2k+1} \geq a_{2m} q_{2m}, \quad \lambda_{2k+1} - \lambda_{2m+1} \geq a_{2k+2} \lambda_{2k+2}$$

and

$$r_{2m+2} - r \geq \frac{1}{a_{2m+2} a_{2m}}, \quad r_{2k} - r > \frac{1}{a_{2k} a_{2m}},$$

we easily get

$$\Delta_{a_{2m+1}} - \Delta_{a_{2k+1}} \geq \frac{1}{4} \frac{1}{(A+1)^3} - \lambda_{2k+1}.$$

Hence, with  $o = \frac{1}{8} \frac{1}{(A+1)^3}$ 

$$\max(|A_{a_{2m+1}}(\beta)|, |A_{a_{2k+1}}(\beta)|) > o \quad \text{if} \quad k > k_0.$$

Thus by Lemma 3 we get that under the condition (30)

$$\sup_N \Delta_N(\beta) = +\infty.$$

Now by the above lemmata we know that when  $\Delta_N(\beta)$  is bounded from above, then in the expansion

$$\beta = \sum_{k=1}^{\infty} b_k \theta_k$$

we have

$$b_{2k+1} = 0 \quad \text{for} \quad k > k_0$$

and

$$b_{2k} = r a_{2k} \quad \text{for} \quad k > k_0^*.$$

But this means that, with some  $n_0$ 

$$\beta = \sum_{k=1}^{n_0-1} b_k \theta_k + r \sum_{2k > n_0} a_{2k} \theta_{2k}.$$

This proves the “necessity” part of Theorem A.

Proof of Theorem A will be finished, when we prove the “sufficient” part by the more general Theorem B.

Proof of Theorem B. The proof will follow by the following simple

LEMMA 5. Let with  $0 \leq r \leq 1$ 

$$\beta = \sum_{r=1}^{\infty} b_r \theta_r \quad \text{and} \quad b_r = r a_r \quad \text{for} \quad r = 1, \dots,$$

$$N = \sum_{r=1}^m d_r q_r \quad \text{and} \quad N^+ = N - \sum_r d_r q_{2r}.$$

Then

$$\Delta_{N^+}(\beta) \geq \Delta_N(\beta). \quad (32)$$

Proof. By (23) and (25)

$$\Delta_{N^+}(\beta) - \Delta_N(\beta) = - \sum_k D_{2k}(N).$$

But

$$\begin{aligned} -D_{2k} &= \min(b_{2k}, d_{2k}) - d_{2k} \left[ q_{2k} \sum_{r=k+1}^{\infty} b_{2r} \lambda_{2r} + \lambda_{2k} \sum_{r=1}^k b_{2r} q_{2r} \right] \\ &= \min(r a_{2k}, d_{2k}) - r d_{2k} [q_{2k} \lambda_{2k+1} + \lambda_{2k} (q_{2k+1} - 1)] \\ &\geq \min(r a_{2k}, d_{2k}) - r d_{2k} \geq 0 \end{aligned}$$

which proves (32).

Now let  $N^+$  be the set of integers  $N$ , for which in their expansion (with respect to  $a$ )

$$N = \sum_{r=1}^m d_r q_r, \quad d_{2r} = 0 \quad \text{for all } r.$$

To finish the proof of the theorem by Lemma 1 and Lemma 5 it is enough to prove that if

$$\beta = \sum b_{2r} \theta_{2r}, \quad b_{2r} = r a_{2r}, \quad r = 1, 2, \dots$$

then

$$\sup_{N \in N^+} \Delta_N(\beta) < \infty.$$

Using (9) and (26) we get

$$\begin{aligned} \Delta_N(\beta) &= \sum d_{2k+1} \Delta_{2k+1}(\beta) \\ &= - \sum_{k=1}^m d_{2k+1} \left[ q_{2k+1} \sum_{r > k} b_{2r} \theta_{2r} + \theta_{2k+1} \sum_{r=1}^k b_{2r} q_{2r} \right] \\ &= \sum d_{2k+1} [q_{2k+1} r \lambda_{2k+1} - \lambda_{2k+1} r (q_{2k+1} - 1)] \\ &= \sum d_{2k+1} \lambda_{2k+1} \leq 1. \end{aligned}$$

Remark. It could be shown, that the conclusion in Lemma 3 remains true without the assumption  $a$  has bounded partial quotients.

Also the conclusion in Lemma 5 remains true with the weaker assumption  $(a_{2n})$  is bounded. This means, that the conclusion of Theorem A remains true when we suppose only the boundedness of  $(a_{2n})$  (for the boundedness of  $\Delta_N(\beta)$  from above) resp. the boundedness of  $a_{2n+1}$  (for the boundedness of  $\Delta_N(\beta)$  from below).

References

[1] P. Deligne, *Les difféomorphismes du cercle*, Séminaire Bourbaki, no. 447, 1976.  
 [2] I. R. Descombes, *Sur la répartition des sommes d'une ligne polygonale régulière nonfermée*, Ann. Sci. École Norm. Sup. 75 (1956), pp. 284–355.

- [3] Y. Dupain, *Intervalles à restes majorés pour la suite (na)*, Acta Math. Acad. Sci. Hungar. 29 (1977), pp. 289–303.
- [4] — *Intervalles à restes majores pour la suite (na)*, Bull. Soc. Math. France (to appear).
- [5] H. Furstenberg, H. Keynes, L. Shapiro, *Prime flows in topological dynamics*, Israel J. Math. 14 (1973), pp. 26–38.
- [6] G. Halász, *Remarks on the remainder in Birkhoff's ergodic theorem*, Acta Math. Acad. Sci. Hungar. 27 (1976), pp. 389–396.
- [7] E. Hecke, *Über analytische Functionen und die Verteilung von Zahlen mod Eins*, Abh. Math. Sem. Hamburg 1 (1922), pp. 54–76.
- [8] H. Kesten, *On a conjecture of Erdős and Sziss related to uniform distribution mod 1*, Acta Arith. 12 (1966), pp. 193–212.
- [9] M. R. Herman, *Conjugasion  $C^\infty$  des difféomorphismes du cercle dont le nombre de rotation satisfait à une condition arithmétique*, C. R. Acad. Sci., Paris, 282 (1976), pp. A503–A506.
- [10] — *Sur la conjugasion différentiable des difféomorphismes du cercle à des rotations*, Thèses, Orsay, CNRS, No. A.O. 12.451.
- [11] J. Lesca, *Sur la repartition modulo 1 des suites*, Seminaire Delange–Pisot–Poiton (1966–67), f.1, n.2.
- [12] — *Sur la repartition modulo 1 de la suite na*, Acta Arith. 20 (1972), pp. 345–352.
- [13] A. Ostrowski, *Bemerkungen zur Theorie der diophantischen Approximationen*, Abh. Math. Sem. Hamburg 1 (1922), pp. 77–98.
- [14] K. Petersen, *On a series of cosecants related to a problem in ergodic theory*, Comp. Math. 26 (3) (1973), pp. 313–317.
- [15] V. T. Sés, *On the theory of diophantine approximation I*, Acta Math. Acad. Sci. Hungar. 8 (1957), pp. 461–472.
- [16] — *On the distribution of the sequence  $\{na\}$* , Tagungsbericht Math. Inst., Oberwolfach, 28 (1972).
- [17] — *On the discrepancy of the sequence  $\{na\}$* , Coll. Math. Soc. J. Bolyai, Vol. 18, pp. 359–367, 1976.
- [18] — *On the theory of diophantine approximation II*, Acta Math. Acad. Sci. Hungar. 9 (1958), pp. 229–241.

U.E.R. DE MATHÉMATIQUES ET INFORMATIQUE  
UNIVERSITÉ DE BORDEAUX I  
Telence, France  
EÖTVÖS LORÁND UNIVERSITY  
DEPARTMENT OF ANALYSIS I  
Budapest, Hungary

Received on 15. 2. 1978(1044)An exponential polynomial formed with the Legendre symbolbyHUGH L. MONTGOMERY (Ann Arbor, Mich.)Dedicated to the memory of Paul TuránWe investigate the behavior of the sum
$$(1) \quad S(\alpha) = S_p(\alpha) = \sum_{n=1}^{p-1} \left(\frac{n}{p}\right) e(n\alpha),$$

which is a particular example of an exponential polynomial of the sort
$$(2) \quad S(\alpha, \varepsilon) = \sum_{n=1}^N \varepsilon_n(n\alpha)$$

with  $\varepsilon_n = \pm 1$ . Among such polynomials,  $S(\alpha)$  has the unusual property that
$$(3) \quad |S(\alpha/p)| = \sqrt{p} \quad (1 \leq \alpha \leq p-1),$$

and  $S(0) = 0$ . It is difficult to exhibit a choice of  $\varepsilon$  for which  $|S(\alpha, \varepsilon)| \leq C\sqrt{N}$  for all  $\alpha$ . The example known was found by H. S. Shapiro [5] and W. Rudin [4]; a nice account of this and related problems was given by Littlewood [3], pp. 25–32. In view of (3), we ask whether the sum  $S(\alpha)$  also satisfies the bound  $S(\alpha) \leq \sqrt{p}$ . Indeed, from Bernstein's inequality it follows that if  $K > \frac{\pi}{2} N$  then

$$\max_a |S(\alpha, \varepsilon)| \leq \left(1 - \frac{\pi N}{2K}\right)^{-1} \max_a |S(\alpha/K, \varepsilon)|;$$

thus the points  $\alpha/p$  are nearly dense enough for us to deduce from (3) that  $S(\alpha) \leq p^{1/2}$ . Hence it is surprising that this estimate is false for all large primes  $p$ .

THEOREM. For  $p > 2$ ,  $S(\alpha) \leq p^{1/2} \log p$ , and for all large  $p$ ,

$$(4) \quad \max_a |S(\alpha)| > \frac{2}{\pi} p^{1/2} \log \log p.$$