## Remarks on sums of reciprocals of fractional parts

#### Bence Borda

Graz University of Technology Steyrergasse 30, 8010 Graz, Austria Email: borda@math.tugraz.at

Keywords: Diophantine approximation, continued fraction, small fractional parts, Diophantine sum, metric number theory Mathematics Subject Classification (2020): 11J54, 11J71, 11J83

Abstract The Diophantine sums  $\sum_{n=1}^{N} \|n\alpha\|^{-1}$  and  $\sum_{n=1}^{N} n^{-1} \|n\alpha\|^{-1}$  appear in many different areas including the ergodic theory of circle rotations, lattice point counting and random walks, often in connection with Fourier analytic methods. Beresnevich, Haynes and Velani gave estimates for these and related sums in terms of the Diophantine approximation properties of  $\alpha$  that are sharp up to a constant factor. In the present paper, we remove the constant factor gap between the upper and the lower estimates, and thus find the precise asymptotics for a wide class of irrationals. Our methods apply to sums with the fractional part instead of the distance from the nearest integer function, and to sums involving shifts  $||n\alpha + \beta||$  as well. We also comment on a higher dimensional generalization of these sums.

#### 1 Introduction

The subject of this paper is the asymptotic behavior of the Diophantine sums

<span id="page-0-0"></span>
$$\sum_{n=1}^{N} \frac{1}{\|n\alpha\|} \quad \text{and} \quad \sum_{n=1}^{N} \frac{1}{n\|n\alpha\|}$$
 (1)

for various irrational  $\alpha$ , where  $\|\cdot\|$  denotes the distance from the nearest integer function. These sums appear in many different fields such as uniform distribution theory [21, 28], multiplicative Diophantine approximation [4, 13], lattice point counting in polygons [2, 9, 22, 23, 31], dynamical

systems [10, 15, 16, 17] and random walks [6, 7, 8, 33]. We refer to [3, 4] for a comprehensive survey. The behavior of the more general sum  $\sum_{n=1}^{N} n^{-p} ||n\alpha||^{-q}$  is highly sensitive to the value of the exponents  $p, q \ge 0$  [27]. Sharp estimates in the case p = q = 2 were given in [2], and in the case p = q > 1 in [11]. The case p > q leads to convergent series for certain irrationals [12]. For higher dimensional generalizations of the sums in (1), see [1, 19, 20, 29].

Hardy and Littlewood [22, 23, 24], Haber and Osgood [21], Kruse [27] and more recently Beresnevich, Haynes and Velani [4] gave estimates for the sums in (1) in terms of the Diophantine approximation properties of  $\alpha$  that are sharp up to a constant factor. The main goal of the present paper is to remove the constant factor gap between the upper and the lower estimates, thereby establishing the precise asymptotics.

Recall that an irrational  $\alpha$  is called badly approximable if  $\inf_{n\in\mathbb{N}} n||n\alpha|| > 0$ . The best known estimates for such an  $\alpha$  are [4]

$$N \log N \le \sum_{n=1}^{N} \frac{1}{\|n\alpha\|} \ll N \log N$$
 and  $\frac{1}{2} (\log N)^2 \le \sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} \le 33 (\log N)^2 + O(\log N).$ 

Our first result improves these.

<span id="page-0-1"></span><sup>&</sup>lt;sup>1</sup> For the sake of readability, with a slight abuse of notation in all error terms  $\log x := \log \max\{e, x\}$ .

<span id="page-1-2"></span>**Theorem 1.** Let  $\alpha$  be a badly approximable irrational. For any  $N \geq 1$ ,

$$\sum_{n=1}^{N} \frac{1}{\|n\alpha\|} = 2N \log N + O(N) \qquad and \qquad \sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} = (\log N)^2 + O(\log N)$$

with implied constants depending only on  $\alpha$ .

The only previously known precise asymptotic result (without a constant factor gap between the upper and the lower estimates) for the sums in (1) appeared in an obscure paper of Erdős from 1948 [18], in which he showed that

<span id="page-1-0"></span>
$$\sum_{\substack{n=1\\\|n\alpha\|>1/(2N)}}^{N} \frac{1}{\|n\alpha\|} \sim 2N \log N \quad \text{and} \quad \sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} \sim (\log N)^2 \quad \text{for a.e. } \alpha.$$
 (2)

This result seems to have escaped the attention of several later authors who subsequently proved weaker estimates in the metric setting. We learned about (2) from the recent historical survey [3], and it served as the starting point of our investigations. Our next result improves (2) by finding the precise order of the error term.

<span id="page-1-1"></span>**Theorem 2.** Let c > 0 be an arbitrary constant, and let  $\varphi$  be a positive nondecreasing function on  $(0,\infty)$ . If  $\sum_{k=1}^{\infty} 1/\varphi(k) < \infty$ , then for a.e.  $\alpha$ ,

$$\sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|n\alpha\|} = 2N \log N + O(N\varphi(\log N)^{1/2}),$$

$$\sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} = (\log N)^2 + O(\varphi(\log N) + \log N \log \log N)$$

with implied constants depending only on c,  $\varphi$  and  $\alpha$ . If  $\sum_{k=1}^{\infty} 1/\varphi(k) = \infty$ , then for a.e.  $\alpha$  the sets

$$\left\{ N \in \mathbb{N} : \sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|n\alpha\|} \ge 2N \log N + N\varphi(\log N)^{1/2} \right\},$$

$$\left\{ N \in \mathbb{N} : \sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} \ge (\log N)^2 + \varphi(\log N) \right\}$$

have upper asymptotic density 1.

Recall that the upper asymptotic density of a set  $A \subseteq \mathbb{N}$  is defined as  $\limsup_{N\to\infty} |A\cap[1,N]|/N$ . In particular, for a.e.  $\alpha$  we have

$$\sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|n\alpha\|} = 2N \log N + O(N(\log N)^{1/2} (\log \log N)^{1/2 + \varepsilon}),$$

$$\sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} = (\log N)^2 + O(\log N(\log \log N)^{1 + \varepsilon})$$

with any  $\varepsilon > 0$ , but these fail with  $\varepsilon = 0$ . Note that the cutoff  $||n\alpha|| \ge c/N$  in the first sum is necessary, as for a.e.  $\alpha$  we have  $||n\alpha|| < (n \log n \log \log n)^{-1}$  for infinitely many  $n \in \mathbb{N}$ .

Our main results, Theorems 3 and 4 on the sums in (1) with a general irrational  $\alpha$  are presented in Section 2. We discuss closely related sums involving fractional parts and shifts  $||n\alpha + \beta||$ , and comment on a higher dimensional generalization in Section 3.

## <span id="page-2-1"></span>2 Main estimates

For the rest of the paper,  $\alpha$  is an irrational number with continued fraction  $\alpha = [a_0; a_1, a_2, \ldots]$  and convergents  $p_k/q_k = [a_0; a_1, a_2, \ldots, a_k]$ . Set  $s_K = \sum_{k=1}^K a_k$ . We refer to [26] for a general introduction to continued fractions.

#### 2.1 General irrationals

In this section, we prove our main estimates for the sums in (1) with a general irrational  $\alpha$ .

<span id="page-2-0"></span>**Theorem 3.** Let c > 0 be an arbitrary constant. For any  $K \ge 0$  and  $q_K \le N < q_{K+1}$ ,

$$\sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|n\alpha\|} = 2N \log N + O\left( (a_{K+1}^{1/2} + \log s_{K+1}) N \right).$$

If in addition  $4(ca_{K+1})^{1/2}q_K \leq N$ , then

$$\sum_{\substack{n=1\\|n\alpha||\geq c/N}}^{N} \frac{1}{\|n\alpha\|} \ge 2N \log N + q_{K+1} - O((\log s_{K+1})N).$$

The implied constants depend only on c.

**Proof.** If  $N \leq 4c$ , then

$$0 \le \sum_{\substack{n=1\\ \|n\alpha\| > c/N}}^{N} \frac{1}{\|n\alpha\|} \le \frac{N^2}{c} \ll 1,$$

and the claims trivially follow. We may thus assume that N > 4c.

Summing the identity  $||n\alpha||^{-1} = \int_0^\infty t^{-2} \mathbb{1}_{\{||n\alpha|| \le t\}} dt$  over all  $1 \le n \le N$  such that  $||n\alpha|| \ge c/N$  yields

<span id="page-2-2"></span>
$$\sum_{\substack{n=1\\\|n\alpha\|>c/N}}^{N} \frac{1}{\|n\alpha\|} = \int_{c/N}^{\infty} \frac{1}{t^2} \left| \{1 \le n \le N : c/N \le \|n\alpha\| \le t\} \right| dt.$$
 (3)

Let  $R = \frac{1}{8}(s_K + N/q_K) + c$ , and note that  $c/N \le R/N \le 1/2$ . The latter inequality follows from the assumption c < N/4 and the general estimate  $s_K \le q_K$ , which can be easily seen e.g. by induction on K. We will estimate the integral in (3) on the intervals [c/N, R/N], [R/N, 1/2] and  $[1/2, \infty)$  separately.

The integral on  $[1/2, \infty)$  is negligible:

<span id="page-2-3"></span>
$$\int_{1/2}^{\infty} \frac{1}{t^2} |\{1 \le n \le N : c/N \le ||n\alpha|| \le t\}| \, \mathrm{d}t \le \int_{1/2}^{\infty} \frac{N}{t^2} \, \mathrm{d}t = 2N.$$
 (4)

Consider now the integral on [R/N, 1/2]. Let  $D_N(\alpha)$  denote the discrepancy of the point set  $\{n\alpha\}$ ,  $1 \le n \le N$ . That is,

$$D_N(\alpha) = \sup_{I \subseteq [0,1]} \left| \sum_{n=1}^N \mathbb{1}_I(\{n\alpha\}) - \lambda(I)N \right|,$$

where the supremum is over all intervals  $I \subseteq [0,1]$ , and  $\lambda$  is the Lebesgue measure. In particular,

$$|\{1 \le n \le N : c/N \le ||n\alpha|| \le t\}| = 2\left(t - \frac{c}{N}\right)N + O(D_N(\alpha)) \quad \text{uniformly in } t \in [R/N, 1/2].$$

<span id="page-3-1"></span>A classical discrepancy estimate [28, p. 126] states that  $D_N(\alpha) \leq 2(s_K + N/q_K) \ll R$ . Therefore

$$\int_{R/N}^{1/2} \frac{1}{t^2} \left| \left\{ 1 \le n \le N : c/N \le ||n\alpha|| \le t \right\} \right| dt = \int_{R/N}^{1/2} \frac{2Nt - 2c + O(D_N(\alpha))}{t^2} dt$$

$$= 2N \log N + O(N \log R).$$
(5)

Finally, consider the integral on [c/N, R/N]. We will show that

<span id="page-3-0"></span>
$$\int_{c/N}^{R/N} \frac{1}{t^2} \left| \{ 1 \le n \le N : \|n\alpha\| \le t \} \right| dt \ll (a_{K+1}^{1/2} + \log R) N.$$
 (6)

For any  $1 \le n < n' \le N$  we have  $1 \le n' - n < q_{K+1}$ , hence by the best rational approximation property of continued fraction convergents,  $||n'\alpha - n\alpha|| \ge ||q_K\alpha|| \ge 1/(2q_{K+1})$ . The pigeonhole principle thus shows that

$$|\{1 \le n \le N : ||n\alpha|| \le t\}| \le 4q_{K+1}t + 1,$$

therefore

<span id="page-3-2"></span>
$$\int_{c/N}^{R/N} \frac{1}{t^2} |\{1 \le n \le N : ||n\alpha|| \le t\}| \, \mathrm{d}t \ll q_{K+1} \log R. \tag{7}$$

The previous formula implies (6) whenever  $N \gg q_{K+1}$ .

It remains to prove (6) when, say,  $N < q_{K+1}/4$ . Let  $A = \{1 \le n \le N : q_K \mid n\}$  and  $B = \{1 \le n \le N : q_K \nmid n\}$ . Consider an element  $n = jq_K \in A$  with some integer  $1 \le j \le N/q_K$ , and observe that  $||jq_K\alpha|| \le t$  implies that  $j \le 2q_{K+1}t$ . In particular,

$$|\{n \in A : ||n\alpha|| \le t\}| \le \min\left\{\frac{N}{q_K}, 2q_{K+1}t\right\}.$$

If  $N \leq (q_K q_{K+1})^{1/2}$ , then

$$\int_{c/N}^{R/N} \frac{1}{t^2} \left| \{ n \in A : \|n\alpha\| \le t \} \right| \, \mathrm{d}t \le \int_{c/N}^{R/N} \frac{N/q_K}{t^2} \, \mathrm{d}t \le \frac{N^2}{cq_K} \ll a_{K+1}^{1/2} N.$$

If  $N > (q_K q_{K+1})^{1/2}$ , then again

$$\int_{c/N}^{R/N} \frac{1}{t^2} \left| \left\{ n \in A : \| n\alpha \| \le t \right\} \right| \, \mathrm{d}t \le \int_{c/N}^{cN/(q_K q_{K+1})} \frac{2q_{K+1}t}{t^2} \, \mathrm{d}t + \int_{cN/(q_K q_{K+1})}^{\infty} \frac{N/q_K}{t^2} \, \mathrm{d}t \\ \ll q_{K+1} \log \frac{N^2}{q_K q_{K+1}} + q_{K+1} \\ \ll a_{K+1}^{1/2} N.$$

Consider now  $B_j = \{n \in B : jq_K < n < (j+1)q_K\}$  with some integer  $0 \le j < \lceil N/q_K \rceil$ . Observe that  $|n\alpha - np_K/q_K| \le n/(q_Kq_{K+1}) < 1/q_K$ , and that  $np_K \pmod{q_K}$  attains nonzero residue classes. Therefore the set  $\{n\alpha\}$ ,  $n \in B_j$  coincides with  $\{\ell/q_K : 1 \le \ell \le q_K - 1\}$  (or a subset thereof in case  $j = \lceil N/q_K \rceil - 1$ ) up to an error of  $1/q_K$ .

Since  $\operatorname{sgn}(\alpha - p_K/q_K) = (-1)^K$ , for all  $n \in B_j$  with  $np_K \not\equiv (-1)^{K-1} \pmod{q_K}$ , we have  $||n\alpha|| \geq 1/q_K$ . The identity  $q_K p_{K-1} - q_{K-1} p_K = (-1)^K$  shows that the unique  $n \in B_j$  with  $np_K \equiv (-1)^{K-1} \pmod{q_K}$  is  $n = jq_K + q_{K-1}$ . The assumption  $N < q_{K+1}/4$  ensures that

$$\|(jq_K + q_{K-1})\alpha\| = \|q_{K-1}\alpha\| - j\|q_K\alpha\| \ge \frac{1}{2q_K} - \frac{N}{q_K} \cdot \frac{1}{q_{K+1}} > \frac{1}{4q_K}.$$

In particular,  $||n\alpha|| \ge 1/(4q_K)$  for all  $n \in B$ . Since  $\{n\alpha\}$ ,  $n \in B_j$  is well approximated by (a subset of)  $\{\ell/q_K : 1 \le \ell \le q_K - 1\}$ , we have

$$|\{n \in B_i : ||n\alpha|| \le t\}| \ll q_K t$$
 uniformly in  $1/(4q_K) \le t \le 1/2$ ,

and by summing over  $0 \le j < \lceil N/q_K \rceil$ ,

$$|\{n \in B : ||n\alpha|| \le t\}| \ll Nt$$
 uniformly in  $1/(4q_K) \le t \le 1/2$ .

Therefore

$$\int_{c/N}^{R/N} \frac{1}{t^2} \left| \{ n \in B : ||n\alpha|| \le t \} \right| \, \mathrm{d}t \ll \int_{1/(4a_K)}^{R/N} \frac{Nt}{t^2} \, \mathrm{d}t \ll N \log R.$$

Adding our estimates for  $n \in A$  and  $n \in B$  leads to (6). Formulas (3)–(6) yield

$$\sum_{\substack{n=1\\ \|n\alpha\|>c/N}}^{N} \frac{1}{\|n\alpha\|} = 2N\log N + O\left((a_{K+1}^{1/2} + \log R)N\right) = 2N\log N + O\left((a_{K+1}^{1/2} + \log s_{K+1})N\right),$$

as claimed.

Suppose now that  $4(ca_{K+1})^{1/2}q_K \leq N$ , and let us prove the lower bound. We may assume that  $a_{K+1}$  is large in terms of c. In particular, R/N > 8c/N, and formulas (3)–(5) yield

$$\sum_{\substack{n=1\\ |n\alpha||\geq c/N}}^{N} \frac{1}{\|n\alpha\|} \ge 2N\log N + \int_{c/N}^{8c/N} \frac{1}{t^2} \left| \{1 \le n \le N : c/N \le \|n\alpha\| \le t\} \right| dt - O(N\log R).$$

Let  $c/N \le t \le 8c/N$ . Observe that  $(q_K + q_{K+1})c/N \le j \le tq_{K+1}$  implies both  $c/N \le \|jq_K\alpha\| \le t$  and  $j \le N/q_K$ , the latter by the assumption  $4(ca_{K+1})^{1/2}q_K \le N$ . Therefore

$$|\{1 \le n \le N : c/N \le ||n\alpha|| \le t\}| \ge tq_{K+1} - (q_K + q_{K+1})c/N - 1,$$

and so

$$\int_{c/N}^{8c/N} \frac{1}{t^2} \left| \left\{ 1 \le n \le N : c/N \le \|n\alpha\| \le t \right\} \right| \, \mathrm{d}t \ge (\log 8) q_{K+1} - \frac{7}{8} (q_K + q_{K+1}) - \frac{N}{c} \ge q_{K+1} - O(N).$$

Hence

$$\sum_{\substack{n=1\\\|n\alpha\|\geq c/N}}^{N} \frac{1}{\|n\alpha\|} \ge 2N\log N + q_{K+1} - O(N\log R) = 2N\log N + q_{K+1} - O((\log s_{K+1})N),$$

as claimed.  $\Box$ 

<span id="page-4-0"></span>**Theorem 4.** For any  $K \geq 0$  and  $q_K \leq N < q_{K+1}$ ,

$$\sum_{n=1}^{N} \frac{1}{n \|n\alpha\|} = (\log N)^2 + \frac{\pi^2}{6} s_K + a_{K+1} \sum_{1 \le j \le N/q_K} \frac{1}{j^2} + O\left(\sum_{k=1}^{K+1} a_k^{1/2} \log a_k + (\log s_{K+1}) \log N\right)$$

with a universal implied constant.

**Proof.** We estimate the contribution of the terms with  $||n\alpha|| < 1/(2n)$  and  $||n\alpha|| \ge 1/(2n)$  separately.

Let  $0 \le k \le K$ , and consider the integers  $q_k \le n < q_{k+1}$ . If  $||n\alpha|| < 1/(2n)$ , then by Legendre's theorem [26, p. 30] we have  $q_k \mid n$ . A given multiple  $n = jq_k$  satisfies  $||jq_k\alpha|| < 1/(2jq_k)$  if and only if  $j < (2q_k||q_k\alpha||)^{-1/2}$ . Therefore

$$\sum_{\substack{q_k \le n < q_{k+1} \\ \|n\alpha\| < 1/(2n)}} \frac{1}{n \|n\alpha\|} = \sum_{1 \le j < (2q_k \|q_k\alpha\|)^{-1/2}} \frac{1}{jq_k \|jq_k\alpha\|},$$

consequently

<span id="page-5-0"></span>
$$\sum_{\substack{n=1\\\|n\alpha\|<1/(2n)}}^{N} \frac{1}{n\|n\alpha\|} = \sum_{k=0}^{K-1} \sum_{1 \le j < (2q_k\|q_k\alpha\|)^{-1/2}} \frac{1}{jq_k\|jq_k\alpha\|} + \sum_{1 \le j \le \min\{(2q_K\|q_K\alpha\|)^{-1/2}, N/q_K\}} \frac{1}{jq_K\|jq_K\alpha\|}$$

$$= \sum_{k=0}^{K-1} \frac{1}{q_k\|q_k\alpha\|} \left(\frac{\pi^2}{6} + O(a_{k+1}^{-1/2})\right) + \frac{1}{q_K\|q_K\alpha\|} \left(\sum_{1 \le j \le N/q_K} \frac{1}{j^2} + O(a_{K+1}^{-1/2})\right)$$

$$= \frac{\pi^2}{6} \sum_{k=1}^{K} a_k + a_{K+1} \sum_{1 \le j \le N/q_K} \frac{1}{j^2} + O\left(\sum_{k=1}^{K+1} a_k^{1/2}\right).$$
(8)

Letting

$$T_N = \sum_{\substack{n=1 \ \|n\alpha\| \ge 1/(2N)}}^N \frac{1}{\|n\alpha\|},$$

we have

$$\frac{1}{n\|n\alpha\|} \mathbb{1}_{\{\|n\alpha\| \ge 1/(2n)\}} = \frac{1}{n} \left( \sum_{\substack{\ell=1\\ \|\ell\alpha\| \ge 1/(2n)}}^{n} \frac{1}{\|\ell\alpha\|} - \sum_{\substack{\ell=1\\ \|\ell\alpha\| \ge 1/(2n)}}^{n-1} \frac{1}{\|\ell\alpha\|} \right)$$

$$= \frac{1}{n} \left( T_n - T_{n-1} - \sum_{\substack{\ell=1\\ 1/(2n) \le \|\ell\alpha\| < 1/(2(n-1))}}^{n-1} \frac{1}{\|\ell\alpha\|} \right)$$

$$= \frac{T_n - T_{n-1}}{n} + O\left( \sum_{\ell=1}^{n-1} \mathbb{1}_{\{1/(2n) \le \|\ell\alpha\| < 1/(2(n-1))\}} \right).$$

Summation by parts resp. switching the order of summation leads to

$$\sum_{\substack{n=1\\ \|n\alpha\|>1/(2n)}}^{N} \frac{1}{n\|n\alpha\|} = \sum_{n=1}^{N-1} \frac{T_n}{n(n+1)} + \frac{T_N}{N} + O\left(\sum_{\ell=1}^{N-1} \mathbb{1}_{\{1/(2N) \le \|\ell\alpha\| < 1/(2\ell)\}}\right).$$

As above, Legendre's theorem shows that  $\sum_{q_k \leq \ell < q_{k+1}} \mathbbm{1}_{\{\|\ell\alpha\| < 1/(2\ell)\}} \ll a_{k+1}^{1/2}$ , hence the error term in the previous formula is  $\sum_{\ell=1}^{N-1} \mathbbm{1}_{\{1/(2N) \leq \|\ell\alpha\| < 1/(2\ell)\}} \ll \sum_{k=1}^{K+1} a_k^{1/2}$ . An application of Theorem 3

with c = 1/2 gives

$$\sum_{n=1}^{N-1} \frac{T_n}{n(n+1)} = \sum_{n=1}^{N-1} \frac{2\log n}{n+1} + O\left(\sum_{k=0}^K \sum_{q_k \le n < q_{k+1}} \frac{a_{k+1}^{1/2}}{n} + \sum_{n=1}^{N-1} \frac{\log s_{K+1}}{n}\right)$$
$$= (\log N)^2 + O\left(\sum_{k=1}^{K+1} a_k^{1/2} \log a_k + (\log s_{K+1}) \log N\right),$$

and  $T_N/N \ll \log N + a_{K+1}^{1/2} + \log s_{K+1}$ . Therefore

$$\sum_{\substack{n=1\\\|n\alpha\|\geq 1/(2n)}}^{N} \frac{1}{n\|n\alpha\|} = (\log N)^2 + O\left(\sum_{k=1}^{K+1} a_k^{1/2} \log a_k + (\log s_{K+1}) \log N\right),$$

which together with (8) proves the claim.

#### 2.2 Corollaries

Theorems 3 and 4 establish the asymptotics of the sums in (1) for a large class of irrational  $\alpha$ . For instance, we immediately obtain

$$\sum_{\substack{n=1\\ \|n\alpha\| \geq c/N}}^{N} \frac{1}{\|n\alpha\|} \sim 2N \log N \quad \text{if } a_k = o(k^2),$$

$$\sum_{n=1}^{N} \frac{1}{n\|n\alpha\|} \sim (\log N)^2 \quad \text{if } s_k = o(k^2).$$

As a further example, consider Euler's number e = [2; 1, 2, 1, ..., 1, 2n, 1, ...]. The convergent denominators grow at the rate  $\log q_k = (k/3) \log k + O(k)$ , and  $s_K = K^2/9 + O(K)$ . Theorems 3 and 4 thus give

$$\sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|ne\|} = 2N \log N + O\left(\frac{N(\log N)^{1/2}}{(\log \log N)^{1/2}}\right),$$

$$\sum_{n=1}^{N} \frac{1}{n\|ne\|} = (\log N)^2 + \frac{\pi^2}{6} \cdot \frac{(\log N)^2}{(\log \log N)^2} + O\left(\frac{(\log N)^{3/2}}{(\log \log N)^{1/2}}\right).$$

We will need certain basic facts from the metric theory of continued fractions in order to deduce the a.e. asymptotics from Theorems 3 and 4. Khinchin and Lévy showed that  $\log q_k \sim \frac{\pi^2}{12\log 2}k$  for a.e.  $\alpha$ , whereas Borel and Bernstein proved that given a positive function  $\varphi$ , for a.e.  $\alpha$  we have  $a_k \geq \varphi(k)$  for infinitely many  $k \in \mathbb{N}$  if and only if  $\sum_{k=1}^{\infty} 1/\varphi(k) = \infty$ . A theorem of Diamond and Vaaler [14] on trimmed sums of partial quotients states that

<span id="page-6-0"></span>
$$\lim_{K \to \infty} \frac{\sum_{k=1}^{K} a_k - \max_{1 \le k \le K} a_k}{K \log K} = \frac{1}{\log 2} \quad \text{for a.e. } \alpha.$$
 (9)

We refer to the monograph [25] for the proof of all these results and for more context.

**Proof of Theorem 2.** Assume first that  $\sum_{k=1}^{\infty} 1/\varphi(k) < \infty$ . By the Khinchin–Lévy and Borel–Bernstein theorems mentioned above, we have  $a_{K+1} \leq \varphi(K/100) \leq \varphi(\log N)$  for all but finitely many K, and also  $\log s_{K+1} \ll \log K \ll \log \log N$ . Theorem 3 thus yields

$$\sum_{\substack{n=1\\ |n\alpha| > c/N}}^{N} \frac{1}{\|n\alpha\|} = 2N \log N + O(N\varphi(\log N)^{1/2} + N \log \log N).$$

Since  $\varphi$  is nondecreasing and  $\sum_{k=1}^{\infty} 1/\varphi(k) < \infty$ , we have  $k/\varphi(k) \to 0$ . In particular, the  $N \log \log N$  error term in the previous formula is negligible compared to  $N\varphi(\log N)^{1/2}$ , as claimed.

By the Diamond-Vaaler theorem (9),

$$s_{K+1} \ll \max_{1 \leq k \leq K+1} a_k + K \log K \ll \varphi(K/100) + K \log K \ll \varphi(\log N) + \log N \log \log N.$$

Theorem 4 thus yields

$$\sum_{n=1}^{N} \frac{1}{n \|n\alpha\|} = (\log N)^2 + O\left(\varphi(\log N) + \log N \log \log N\right),$$

as claimed.

Assume next that  $\sum_{k=1}^{\infty} 1/\varphi(k) = \infty$ . Fix a small  $\varepsilon > 0$ . The function  $\varphi^*(x) = 4\varepsilon^{-2}\varphi(100x) + x$  is also positive and nondecreasing, and satisfies  $\sum_{k=1}^{\infty} 1/\varphi^*(k) = \infty$ . By the Borel–Bernstein theorem, for a.e.  $\alpha$  we have  $a_{K+1} \geq \varphi^*(K) \geq K$  for infinitely many K. Theorem 3 gives that for infinitely many K and any  $4(ca_{K+1})^{1/2}q_K \leq N \leq \varepsilon^{-1}a_{K+1}^{1/2}q_K$ ,

$$\sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|n\alpha\|} \ge 2N \log N + q_{K+1} - O((\log s_{K+1})N)$$

$$\ge 2N \log N + \varepsilon a_{K+1}^{1/2} N - O(N \log \log N)$$

$$\ge 2N \log N + \frac{\varepsilon}{2} a_{K+1}^{1/2} N$$

$$\ge 2N \log N + N\varphi(\log N)^{1/2}.$$

In particular, the upper asymptotic density of the set

$$\left\{ N \in \mathbb{N} : \sum_{\substack{n=1\\ \|n\alpha\| \ge c/N}}^{N} \frac{1}{\|n\alpha\|} \ge 2N \log N + N\varphi(\log N)^{1/2} \right\}$$

is at least  $1-4c^{1/2}\varepsilon$ . Since  $\varepsilon>0$  was arbitrary, the upper asymptotic density is 1, as claimed.

Similarly, for a.e.  $\alpha$  we have  $a_{K+1} = \max_{1 \leq k \leq K+1} a_k \geq 2\varphi(100K) + K \log K \log \log K$  for infinitely many K. Theorem 4 gives that for infinitely many K and any  $q_K \leq N < q_{K+1}$ ,

$$\sum_{n=1}^{N} \frac{1}{n \|n\alpha\|} \ge (\log N)^2 + a_{K+1} - O(a_{K+1}^{1/2} \log a_{K+1} + \log N \log \log N)$$
$$\ge (\log N)^2 + \frac{1}{2} a_{K+1} \ge (\log N)^2 + \varphi(\log N).$$

In particular, the set

$$\left\{ N \in \mathbb{N} \, : \, \sum_{n=1}^{N} \frac{1}{n \|n\alpha\|} \ge (\log N)^2 + \varphi(\log N) \right\}$$

has upper asymptotic density 1, as claimed.

#### 2.3 Badly approximable irrationals

In the special case of a badly approximable  $\alpha$  Theorems 3 and 4 yield the value of the sums in (1) up to an error  $O(N \log \log N)$  resp.  $O(\log N \log \log N)$ . We now show how to modify the proof to remove the factor  $\log \log N$  from the error terms.

**Proof of Theorem 1.** We have  $||n\alpha|| \ge c/N$  for all  $1 \le n \le N$  with a suitably small constant 0 < c < 1/2 depending only on  $\alpha$ , hence

$$\sum_{n=1}^{N} \frac{1}{\|n\alpha\|} = \int_{c/N}^{\infty} \frac{1}{t^2} |\{1 \le n \le N : \|n\alpha\| \le t\}| \, \mathrm{d}t.$$

The contribution of the integral on  $[1/2, \infty)$  is negligible:

$$\int_{1/2}^{\infty} \frac{1}{t^2} |\{1 \le n \le N : ||n\alpha|| \le t\}| \, \mathrm{d}t \le \int_{1/2}^{\infty} \frac{N}{t^2} \, \mathrm{d}t = 2N.$$

To estimate the integral on [c/N, 1/2], we use the local discrepancy estimates [30, Theorem 2]

$$\max_{1 \le N < q_{K+1}} (|\{1 \le n \le N : \{n\alpha\} \le t\}| - tN) = \sum_{\substack{k=1 \ k \text{ even}}}^K \{q_k t\} (a_{k+1} (1 - \{q_k t\}) + \{q_{k+1} t\} - \{q_{k-1} t\}) + O(1),$$

$$\min_{1 \leq N < q_{K+1}} \left( \left| \left\{ 1 \leq n \leq N \, : \, \left\{ n\alpha \right\} \leq t \right\} \right| - tN \right) = -\sum_{\substack{k=1 \\ k \text{ odd}}}^K \left\{ q_k t \right\} \left( a_{k+1} (1 - \left\{ q_k t \right\}) + \left\{ q_{k+1} t \right\} - \left\{ q_{k-1} t \right\} \right) + O(1)$$

with universal implied constants, where  $\{\cdot\}$  is the fractional part function. In the special case of a badly approximable  $\alpha$  these estimates immediately show that for all  $1 \leq N < q_{K+1}$ ,

$$||\{1 \le n \le N : \{n\alpha\} \le t\}| - tN| \ll \sum_{k=1}^{K} \{q_k t\} + 1 \ll \sum_{\substack{k=1 \ q_k \le 1/t}}^{K} q_k t + \sum_{\substack{k=1 \ q_k > 1/t}}^{K} 1 + 1 \ll \log(tN) + 1.$$

In the last step we used the fact that  $\sum_{j=1}^k q_j \leq 3q_k$ , and that there are  $\ll \log(B/A) + 1$  convergent denominators  $q_k$  that fall in any given interval [A,B]. Since  $-\alpha$  is also badly approximable, we can similarly estimate the number of  $1 \leq n \leq N$  such that  $\{-n\alpha\} \leq t$ , that is,  $\{n\alpha\} \geq 1 - t$ . In particular,

<span id="page-8-0"></span>
$$|\{1 \le n \le N : ||n\alpha|| \le t\}| = 2tN + O(\log(tN) + 1)$$
 uniformly in  $0 < t \le 1/2$ . (10)

We mention that (10) can also be easily deduced from an explicit formula for the local discrepancy due to T. Sós [32]. Hence

$$\int_{c/N}^{1/2} \frac{1}{t^2} |\{1 \le n \le N : ||n\alpha|| \le t\}| dt = 2N \log N + O(N),$$

and the claim  $\sum_{n=1}^{N} 1/\|n\alpha\| = 2N \log N + O(N)$  follows. Summation by parts then yields  $\sum_{n=1}^{N} 1/(n\|n\alpha\|) = (\log N)^2 + O(\log N)$ , as claimed.

# <span id="page-9-0"></span>3 Related Diophantine sums

### 3.1 Sums with fractional parts

Theorems [1,](#page-1-2) [2,](#page-1-1) [3,](#page-2-0) [4](#page-4-0) have perfect analogues with the distance from the nearest integer function k · k replaced by the fractional part function {·}.

Theorem 5. Let c > 0 be an arbitrary constant. For any K ≥ 0 and q<sup>K</sup> ≤ N < qK+1,

$$\sum_{\substack{n=1\\\{n\alpha\}\geq c/N}}^{N} \frac{1}{\{n\alpha\}} = N\log N + O\left((\mathbb{1}_{\{K+1 \ odd\}} a_{K+1}^{1/2} + \log s_{K+1})N\right).$$

If in addition 4(caK+1) 1/2 q<sup>K</sup> ≤ N and K + 1 is odd, then

$$\sum_{\substack{n=1\\\{n\alpha\}\geq c/N}}^{N} \frac{1}{\{n\alpha\}} \ge N \log N + q_{K+1} - O((\log s_{K+1})N).$$

The implied constants depend only on c. Further, for any K ≥ 0 and q<sup>K</sup> ≤ N < qK+1,

$$\sum_{n=1}^{N} \frac{1}{n\{n\alpha\}} = \frac{1}{2} (\log N)^2 + \frac{\pi^2}{6} \sum_{\substack{k=1\\k \text{ odd}}}^{K} a_k + \mathbb{1}_{\{K+1 \text{ odd}\}} a_{K+1} \sum_{1 \le j \le N/q_K} \frac{1}{j^2} + O\left(\sum_{\substack{k=1\\k \text{ odd}}}^{K+1} a_k^{1/2} \log a_k + (\log s_{K+1}) \log N\right)$$

with a universal implied constant.

Proof. This is a straightforward modification of the proof of Theorems [3](#page-2-0) and [4.](#page-4-0) The parity conditions follow from the fact that p2k/q2<sup>k</sup> < α < p2k+1/q2k+1 for all k ≥ 0.

The same holds for the sums

$$\sum_{\substack{n=1\\1-\{n\alpha\}\geq c/N}}^{N} \frac{1}{1-\{n\alpha\}} \quad \text{and} \quad \sum_{n=1}^{N} \frac{1}{n(1-\{n\alpha\})}$$

with "odd" replaced by "even". Theorem [2](#page-1-1) also remains true with knαk replaced either by {nα}/2 or by (1 − {nα})/2. The proof is identical to that of Theorem [2;](#page-1-1) note that the Borel–Bernstein theorem holds without any monotonicity assumption on ϕ, so the parity conditions do not cause any difficulty.

A straightforward modification of the proof of Theorem [1](#page-1-2) similarly shows that for any badly approximable α,

$$\sum_{n=1}^{N} \frac{1}{\{n\alpha\}} = N \log N + O(N) \quad \text{and} \quad \sum_{n=1}^{N} \frac{1}{n\{n\alpha\}} = \frac{1}{2} (\log N)^2 + O(\log N),$$

and the same holds with {nα} replaced by 1 − {nα}.

#### 3.2 Shifted sums

Some of our methods apply to shifted Diophantine sums as well. Here we only focus on the case of a badly approximable  $\alpha$ , for which we find the precise asymptotics. All previously known results on shifted Diophantine sums have a constant factor gap between the upper and the lower estimates [4, 5].

**Theorem 6.** Let  $\alpha$  be a badly approximable irrational, and let  $\beta \in \mathbb{R}$ . For any  $N \geq 1$ ,

$$\sum_{\substack{n=1\\ n \neq n_0}}^{N} \frac{1}{\|n\alpha + \beta\|} = 2N \log N + O(N \log \log N)$$

with an implied constant depending only on  $\alpha$ , where  $n_0 = n_0(\alpha, \beta, N) \in [1, N]$  is an integer for which  $\min_{1 \le n \le N} \|n\alpha + \beta\| = \|n_0\alpha + \beta\|$ . If in addition  $\inf_{n \in \mathbb{N}} (n \log \log n) \|n\alpha + \beta\| > 0$ , then

$$\sum_{n=1}^{N} \frac{1}{\|n\alpha + \beta\|} = 2N \log N + O(N \log \log N), \qquad \sum_{n=1}^{N} \frac{1}{n\|n\alpha + \beta\|} = (\log N)^2 + O(\log N \log \log N)$$

with implied constants depending only on  $\alpha$  and  $\beta$ .

**Proof.** For any integers  $1 \le n < n' \le N$ , we have  $\|(n\alpha + \beta) - (n'\alpha + \beta)\| \ge 2c/N$  with a suitably small constant c > 0 depending only on  $\alpha$ . In particular, for all  $1 \le n \le N$ ,  $n \ne n_0$  we have  $\|n\alpha + \beta\| \ge c/N$ . One readily checks that formulas (3), (4), (5) and (7) in the proof of Theorem 3 remain true with an arbitrary shift  $\beta$ , hence

$$\sum_{\substack{n=1\\n\neq n_0}}^N \frac{1}{\|n\alpha + \beta\|} = 2N \log N + O(N \log \log N),$$

as claimed.

Under the additional assumption  $\inf_{n\in\mathbb{N}}(n\log\log n)\|n\alpha+\beta\|>0$  the contribution of the  $n=n_0$  term is  $O(N\log\log N)$ , thus  $\sum_{n=1}^N 1/\|n\alpha+\beta\|=2N\log N+O(N\log\log N)$ , as claimed. Summation by parts then yields  $\sum_{n=1}^N 1/(n\|n\alpha+\beta\|)=(\log N)^2+O(\log N\log\log N)$ , as claimed.  $\square$ 

Similarly, for any badly approximable  $\alpha$  and any  $\beta \in \mathbb{R}$ ,

$$\sum_{\substack{n=1\\n\neq n'}}^{N} \frac{1}{\{n\alpha+\beta\}} = N\log N + O(N\log\log N)$$

with an implied constant depending only on  $\alpha$ , where  $n'_0 = n'_0(\alpha, \beta, N) \in [1, N]$  is an integer for which  $\min_{1 \le n \le N} \{n\alpha + \beta\} = \{n'_0\alpha + \beta\}$ . If in addition  $\inf_{n \in \mathbb{N}} (n \log \log n) \{n\alpha + \beta\} > 0$ , then

$$\sum_{n=1}^{N} \frac{1}{\{n\alpha + \beta\}} = N \log N + O(N \log \log N), \qquad \sum_{n=1}^{N} \frac{1}{n\{n\alpha + \beta\}} = \frac{1}{2} (\log N)^2 + O(\log N \log \log N)$$

with implied constants depending only on  $\alpha$  and  $\beta$ . The same holds with  $\{n\alpha + \beta\}$  replaced by  $1 - \{n\alpha + \beta\}$ .

#### 3.3 A higher dimensional generalization

There are several natural higher dimensional generalizations of the sums in (1), which have been studied using Fourier analysis [1, 29], geometry of numbers [4] and lattices [19, 20]. In this setting, a vector  $\alpha \in \mathbb{R}^d$  is called badly approximable if  $\inf_{n \in \mathbb{Z}^d \setminus \{0\}} ||n||_{\infty}^d \cdot ||n_1\alpha_1 + \cdots + n_d\alpha_d|| > 0$ , where  $||n||_{\infty} = \max_{1 \le k \le d} |n_k|$ . Here we only comment on a result of Fregoli [19], who showed that for any badly approximable vector  $\alpha \in \mathbb{R}^d$ ,

$$N^d \log N \ll \sum_{n \in [-N,N]^d \setminus \{0\}} \frac{1}{\|n_1 \alpha_1 + \dots + n_d \alpha_d\|} \ll N^d \log N.$$

His main result in fact yields the precise asymptotics of the previous sum, in particular giving an alternative proof of Theorem 1 based on lattices.

**Theorem 7.** Let  $\alpha \in \mathbb{R}^d$  be a badly approximable vector. For any  $N \geq 1$ ,

$$\sum_{n \in [-N,N]^d \setminus \{0\}} \frac{1}{\|n_1 \alpha_1 + \dots + n_d \alpha_d\|} = d2^{d+1} N^d \log N + O(N^d),$$

$$\sum_{n \in [-N,N]^d \setminus \{0\}} \frac{1}{\|n\|_{\infty}^d \cdot \|n_1 \alpha_1 + \dots + n_d \alpha_d\|} = d^2 2^d (\log N)^2 + O(\log N)$$

with implied constants depending only on  $\alpha$ .

**Proof.** The main result [19, Proposition 1.3] states that

$$|\{n \in [-N, N]^d \setminus \{0\} : ||n_1\alpha_1 + \dots + n_d\alpha_d|| \le t\}| = 2^{d+1}tN^d + O\left(t^{d/(d+1)}N^{d^2/(d+1)}\right)$$

uniformly in  $0 < t \le 1/2$ . Using this instead of formula (10), the rest of the proof is identical to that of Theorem 1. Writing

$$\sum_{n \in [-N,N]^d \setminus \{0\}} \frac{1}{\|n\|_{\infty}^d \cdot \|n_1 \alpha_1 + \dots + n_d \alpha_d\|} = \sum_{\ell=1}^N \frac{1}{\ell^d} \sum_{\|n\|_{\infty} = \ell} \frac{1}{\|n_1 \alpha_1 + \dots + n_d \alpha_d\|},$$

the second claim follows from summation by parts.

# Acknowledgments

The author is supported by the Austrian Science Fund (FWF) project M 3260-N.

#### <span id="page-11-3"></span>References

- [1] J. Beck: Probabilistic Diophantine approximation, I. Kronecker sequences. Ann. of Math. 140 (1994), no. 2, 449–502.
- <span id="page-11-1"></span>[2] J. Beck: Probabilistic Diophantine Approximation. Randomness in Lattice Point Counting. Springer Monographs in Mathematics, Springer, Cham, 2014.
- <span id="page-11-2"></span><span id="page-11-0"></span>[3] J. Bell: Sums, series, and products in Diophantine approximation. arXiv:2302.05857.
- [4] V. Beresnevich, A. Haynes and S. Velani: Sums of reciprocals of fractional parts and multiplicative Diophantine approximation. Mem. Amer. Math. Soc. 263 (2020), no. 1276.
- <span id="page-11-4"></span>[5] V. Beresnevich and N. Leong: Sums of reciprocals and the three distance theorem. arXiv:1712.03758.

- <span id="page-12-12"></span><span id="page-12-11"></span>[6] I. Berkes and B. Borda: On the discrepancy of random subsequences of {nα}. Acta Arith. 191 (2019), 383–415.
- <span id="page-12-13"></span>[7] I. Berkes and B. Borda: Random walks on the circle and Diophantine approximation. To appear in J. Lond. Math. Soc. https://doi.org/10.1112/jlms.12749.
- <span id="page-12-3"></span>[8] I. Berkes and M. Weber: On the convergence of Pckf(nkx). Mem. Amer. Math. Soc. 201 (2009), no. 943.
- <span id="page-12-7"></span>[9] B. Borda: Lattice points in algebraic cross-polytopes and simplices. Discrete Comput. Geom. 60 (2018), 145–169.
- <span id="page-12-16"></span>[10] B. Borda: On the distribution of Sudler products and Birkhoff sums for the irrational rotation. [arXiv:2104.06716.](http://arxiv.org/abs/2104.06716)
- <span id="page-12-17"></span>[11] B. Borda: On the theorem of Davenport and generalized Dedekind sums. J. Number Theory 172 (2017), 1–20.
- <span id="page-12-2"></span>[12] F. Chamizo and B. Martin: The convergence of certain Diophantine series. J. Number Theory 229 (2021), 179–198.
- <span id="page-12-24"></span>[13] S. Chow and N. Technau: Littlewood and Duffin–Schaeffer-type problems in Diophantine approximation. To appear in Mem. Amer. Math. Soc. [arXiv:2010.09069.](http://arxiv.org/abs/2010.09069)
- [14] H. Diamond and J. Vaaler: Estimates for partial sums of continued fraction partial quotients. Pacific J. Math. 122 (1986), 73–82.
- <span id="page-12-8"></span>[15] D. Dolgopyat and B. Fayad: Deviations of ergodic sums for toral translations II. Boxes. Publ. Math. Inst. Hautes Etudes Sci. 132 (2020), 293–352. ´
- <span id="page-12-9"></span>[16] D. Dolgopyat and B. Fayad: Limit theorems for toral translations. Hyperbolic Dynamics, Fluctuations and Large Deviations 227–277. Proc. Sympos. Pure Math. 89. Amer. Math. Soc., Providence, RI, 2015.
- <span id="page-12-10"></span>[17] D. Dolgopyat and O. Sarig: Quenched and annealed temporal limit theorems for circle rotations. Ast´erisque 415 (2020), 57–83.
- <span id="page-12-22"></span><span id="page-12-18"></span>[18] P. Erd˝os: Some remarks on Diophantine approximations. J. Indian Math. Soc. 12 (1948), 67–74.
- <span id="page-12-19"></span>[19] R. Fregoli: Sums of reciprocals of fractional parts. Int. J. Number Theory 15 (2019), 789–797.
- [20] R. Fregoli: Sums of reciprocals of fractional parts II. With an Appendix by M. Bj¨orklund, R. Fregoli and A. Gorodnik. [arXiv:2304.02566.](http://arxiv.org/abs/2304.02566)
- <span id="page-12-4"></span><span id="page-12-0"></span>[21] S. Haber and C. Osgood: On the sum Phnαi −t and numerical integration. Pacific J. Math. 31 (1969), 383–394.
- [22] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: a series of cosecants. Bull. Calcutta Math. Soc. 20 (1930), 251–266.
- <span id="page-12-5"></span>[23] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled triangle. Proc. London Math. Soc. 20 (1921), 15–36.
- <span id="page-12-21"></span>[24] G. Hardy and J. Littlewood: Some problems of Diophantine approximation: the lattice points of a right-angled triangle. (Second memoir.) Abh. Math. Sem. Univ. Hamburg 1 (1922), 211–248.
- <span id="page-12-25"></span>[25] M. Iosifescu and C. Kraaikamp: Metrical Theory of Continued Fractions. Mathematics and its Applications, 547. Kluwer Academic Publishers, Dordrecht, 2002.
- <span id="page-12-23"></span><span id="page-12-15"></span>[26] A. Khinchin: Continued Fractions. University of Chicago Press, Chicago, Ill.-London, 1964.
- <span id="page-12-1"></span>[27] A. Kruse: Estimates of P<sup>N</sup> <sup>k</sup>=1 k −s hkxi −t . Acta Arith. 12 (1966/1967), 229–261.
- [28] L. Kuipers and H. Niederreiter: Uniform Distribution of Sequences. Pure and Applied Mathematics. Wiley-Interscience, New York-London-Sydney, 1974.
- <span id="page-12-26"></span><span id="page-12-20"></span>[29] T. Lˆe and J. Vaaler: Sums of products of fractional parts. Proc. Lond. Math. Soc. 111 (2015), 561–590.
- [30] L. Ro¸cadas and J. Schoißengeier: On the local discrepancy of (nα)-sequences. J. Number Theory 131 (2011), 1492–1497.
- <span id="page-12-27"></span><span id="page-12-6"></span>[31] M. Skriganov: On integer points in polygons. Ann. Inst. Fourier (Grenoble) 43 (1993), 313–323.
- [32] V. T. S´os: On the discrepancy of the sequence {nα}. Topics in number theory (Proc. Colloq., Debrecen, 1974), pp. 359–367. Colloq. Math. Soc. J´anos Bolyai, Vol. 13, North-Holland, Amsterdam, 1976.
- <span id="page-12-14"></span>[33] M. Weber: Discrepancy of randomly sampled sequences of reals. Math. Nachr. 271 (2004), 105–110.