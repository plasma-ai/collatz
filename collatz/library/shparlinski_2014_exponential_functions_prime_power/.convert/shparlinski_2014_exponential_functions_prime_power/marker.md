<span id="page-0-0"></span>

Contents lists available at [ScienceDirect](http://www.ScienceDirect.com/)

# Journal of Number Theory

# Distribution of exponential functions modulo a prime power

Igor E. Shparlinski

*Department of Pure Mathematics, University of New South Wales, Sydney, NSW 2052, Australia*

# a r t i c l e i n f o a b s t r a c t

### *Article history:*

Received 11 December 2013 Received in revised form 12 April 2014

Accepted 12 April 2014 Available online 5 June 2014 Communicated by David Goss

## *MSC:*

11A07

11B50 11K45

*Keywords:*

Exponential function

Prime power

For a fixed integer *g* ≥ 2, we consider the distribution of powers *g<sup>n</sup>* in the residue ring modulo a large power of a fixed prime. We also give an application of this result to the exponential pseudorandom number generator modulo such prime powers.

© 2014 Elsevier Inc. All rights reserved.

# 1. Introduction

Let *u, v, M, N* be integers and let

$$\mathcal{I} = [u+1, u+M] \quad \text{and} \quad \mathcal{J} = [v+1, v+N]$$
 (1)

be two intervals. Then for integers *a* and *q* ≥ 2 with gcd(*q, ag*) = 1 we denote by *<sup>T</sup>a,q*(I*,*<sup>J</sup> ) the number of integers *<sup>m</sup>* ∈ I such that *ag<sup>m</sup>* <sup>≡</sup> *<sup>n</sup>* (mod *<sup>q</sup>*) for some *<sup>n</sup>* ∈ J .

*E-mail address:* [igor.shparlinski@unsw.edu.au.](mailto:igor.shparlinski@unsw.edu.au)

<span id="page-1-0"></span>Here we are interested in the case where  $q = p^{\alpha}$  for a fixed prime p and a sufficiently large positive integer  $\alpha$ .

Let  $\tau$  be the multiplicative order of g modulo  $q = p^{\alpha}$ .

The result of Korobov [7, Theorem 3] implies that for  $M \leq \tau$  and N < q we have

$$T_{a,q}(\mathcal{I},\mathcal{J}) = \frac{MN}{q} + O(q^{1/2+o(1)}), \tag{2}$$

which is nontrivial provided that  $\min\{M,N\} > q^{1/2+\varepsilon}$  for some fixed  $\varepsilon > 0$ . In fact (2) gives an asymptotic formula for  $T_{a,q}(\mathcal{I},\mathcal{J})$  if  $MN \geq q^{3/2+\varepsilon}$ .

We recall that it is well known that the multiplicative order  $\tau$  of g modulo  $q = p^{\alpha}$  satisfies

$$q > \tau \ge c(p, g)q$$

where the constant c(p, q) > 0 depends only on p and g; see also (6) below.

For smaller values of M, Korobov [7, Theorem 5] shows that for  $M \leq \tau^{2/3}$  and N < q we have

$$T_{a,q}(\mathcal{I},\mathcal{J}) = \frac{MN}{q} + O(M^{1-\gamma/\rho^2} \log q), \tag{3}$$

where  $\rho$  is defined by  $M^{\rho} = q$ ,

$$\gamma = \frac{1}{3 \cdot 10^6},\tag{4}$$

and the implied constant depends only on g and p. It is clear that the bound (3) is nontrivial starting with very small values of M, namely, for  $M \ge \exp(c(\log q)^{2/3}(\log\log q)^{1/3})$  for some absolute constant c > 0.

Here we obtain nontrivial upper bounds on  $T_{a,q}(\mathcal{I},\mathcal{J})$  that are nontrivial in a very wide range of values of M and N.

Our results can be viewed as a modulo  $p^{\alpha}$  version of the estimates of [1,2] on  $T_{a,q}(\mathcal{I},\mathcal{J})$  when q=p is a large prime. However our approach is very different and is based on some results of Korobov [7] and exploiting the additional flexibility in the choice of parameters which is provided by the structure of the modulus  $q=p^{\alpha}$ .

We then apply these estimates to derive analogues of some results of [6] on the exponential pseudorandom number generator modulo a prime power. More precisely, given an initial value  $u_0 \in \{1, ..., \tau\}$  we consider the sequence  $\{u_n\}$  generated recursively by

$$u_n \equiv g^{u_{n-1}} \pmod{q}, \quad 1 \le u_n \le q - 1, \ n = 1, 2, \dots$$
 (5)

Then, for an integer parameter  $k \geq 1$ , we consider the sequence of integers  $\xi_n^{(k)} \in \{0,\ldots,2^k-1\}$  formed by the k least significant bits of  $u_n, n=0,1,\ldots$ . This construction is called the *exponential pseudorandom number generator*. In the case when the modulus q = p is a large prime number it has found numerous cryptographic applications, see [3–5, 8–10] and references therein. There is however no reason to expect that this generator is less useful for moduli that are large powers of small primes. Here, as in [6] we relate the periodic structure of the sequences  $\{u_n\}$  and  $\xi_n^{(k)}$ .

<span id="page-2-0"></span>

We always assume that g and p are fixed, while  $\alpha$  is sufficiently large. In particular, all implied constants in the symbols 'O', ' $\ll$ ' and ' $\gg$ ' may depend on g and p and the real positive parameter  $\varepsilon$ . We recall that the notations U = O(V),  $U \ll V$  and  $V \gg U$  are all equivalent to the assertion that the inequality  $|U| \le c|V|$  holds for some constant c > 0.

### 2. Distribution of residues

We note that for the applications of Section 3 we need to consider a slightly more general quantity  $T_{a,b,q}(\mathcal{I},\mathcal{J})$  which is defined exactly as  $T_{a,q}(\mathcal{I},\mathcal{J})$  except that now  $m \in b \cdot \mathcal{J} = \{bj: j \in \mathcal{J}\}$ . In particular,  $T_{a,q}(\mathcal{I},\mathcal{J}) = T_{a,1,q}(\mathcal{I},\mathcal{J})$ .

As we have mentioned, the bound (2) is nontrivial provided we have  $\min\{M, N\} > q^{1/2+\varepsilon}$  for some fixed  $\varepsilon > 0$ . We can also assume that  $\min\{M, N\} \le q^{1-\delta}$  for some fixed  $\delta > 0$  as otherwise no nontrivial bound on  $T_{a,b,q}(\mathcal{I},\mathcal{J})$  is possible.

So we can now assume that, say,  $MN < q^{3/2}$ .

**Theorem 1.** Let p be a fixed prime and let  $g \ge 2$  be a fixed integer with gcd(p,g) = 1. For  $q = p^{\alpha}$  with a sufficiently large  $\alpha$  and any intervals  $\mathcal{I}$  and  $\mathcal{J}$  of the form (1) with  $MN < q^{3/2}$ , uniformly over integers a and b with gcd(ab, q) = 1, we have

$$T_{a,b,q}(\mathcal{I},\mathcal{J}) \le (MN)^{1/3+o(1)}$$

as  $MN \to \infty$ .

**Proof.** Since gcd(p, g) = 1 for any integer  $\beta \ge 1$  the multiplicative order of g modulo  $p^{\beta}$ , which we denote by  $t_{\beta}$ , is correctly defined. In particular, we have  $\tau = t_{\alpha}$ .

It is well known (and very easy to show) that if

$$t_1 = \dots = t_{\nu} < t_{\nu+1},$$

then  $t_{\beta} = t_1 p^{\beta - \nu}$  for  $\beta = \nu, \nu + 1, \dots$ , see [7, Section 1]. In particular

$$p^{\beta} \gg t_{\beta} \gg p^{\beta}. \tag{6}$$

Let  $s = p^{\beta}$  with some positive integer  $\beta \leq \alpha$ , such that

$$t_{\beta} \ge M$$
 and  $s \ge N$ . (7)

Obviously

$$T_{a,b,q}(\mathcal{I},\mathcal{J}) \leq T_{a,b,s}(\mathcal{I},\mathcal{J}).$$

A brief examination of the proof of [7, [Theorem 3\]](#page-7-0) reveals that [\(2\)](#page-1-0) can be extended to *Ta,b,q*(I*,*J ) without any changes in the proof (provided that gcd(*b, p*) = 1). In particular, we derive

$$T_{a,b,q}(\mathcal{I},\mathcal{J}) \leq \frac{MN}{s} + O(s^{1/2+o(1)}).$$

It is easy to see from [\(6\)](#page-2-0) that if the conditions [\(7\)](#page-2-0) are not satisfied then

$$T_{a,b,q}(\mathcal{I},\mathcal{J}) \le \min\{M,N\} \ll \frac{MN}{s}.$$

Hence, for any *s* | *q* we have

$$T_{a,b,q}(\mathcal{I},\mathcal{J}) \ll \frac{MN}{s} + s^{1/2 + o(1)}.$$
 (8)

We now choose *s* = *p<sup>β</sup>* so that

$$s \le \lfloor (MN)^{2/3} \rfloor \le ps.$$

It remains to note that since *MN < q*<sup>3</sup>*/*<sup>2</sup> we have *<sup>s</sup>* <sup>≤</sup> *<sup>q</sup>* so (8) applies to this *<sup>s</sup>* and the result follows. ✷

[Theorem 1](#page-2-0) gives <sup>a</sup> nontrivial bound if *<sup>N</sup>*<sup>1</sup>*/*2+*<sup>ε</sup>* <sup>≤</sup> *<sup>M</sup>* <sup>≤</sup> *<sup>N</sup>*2+*<sup>ε</sup>* for some fixed *<sup>ε</sup> <sup>&</sup>gt;* 0. Outside of this range we use [\(3\)](#page-1-0) to get a nontrivial estimate for the values of *N* that can be much larger than *M*, namely as large as exp(*c*(log *M*)<sup>3</sup>*/* log log *M*) for some absolute constant *c >* 0.

Theorem 2. *Let p be a fixed prime and let g* ≥ 2 *be a fixed integer with* gcd(*p, g*) = 1*. For <sup>q</sup>* <sup>=</sup> *<sup>p</sup><sup>α</sup> with <sup>a</sup> sufficiently large <sup>α</sup> and any intervals* <sup>I</sup> *and* <sup>J</sup> *of the form* [\(1\)](#page-0-0) *with M, N* ≤ *q, uniformly over integer a with* gcd(*a, q*) = 1*, we have*

$$T_{a,q}(\mathcal{I},\mathcal{J}) \ll M^{1-\gamma/4\eta^2} \log N,$$

*where η is defined by M<sup>η</sup>* = *N and γ is given by* [\(4\)](#page-1-0)*.*

Proof. We can certainly assume that *<sup>N</sup>* <sup>≥</sup> *<sup>M</sup>*<sup>1</sup>*/*<sup>2</sup> as otherwise the bound is trivial.

As in the proof of [Theorem 1,](#page-2-0) using [\(3\)](#page-1-0) instead of [\(2\),](#page-1-0) under the condition [\(7\),](#page-2-0) we derive

$$T_{a,q}(\mathcal{I},\mathcal{J}) \le \frac{MN}{s} + O(M^{1-\gamma/\vartheta^2} \log s),$$

<span id="page-4-0"></span>where  $\vartheta$  is defined by  $M^{\vartheta} = s$ . Again we note that in the form

$$T_{a,q}(\mathcal{I},\mathcal{J}) \ll \frac{MN}{s} + O(M^{1-\gamma/\vartheta^2} \log s),$$

it holds for any s without any need to satisfy (7). We now choose  $s \mid q$  to satisfy

$$s \leq M^{\gamma} < ps$$
.

Hence  $\vartheta \leq 2\eta$ , so we have

$$T_{a,q}(\mathcal{I},\mathcal{J}) \ll M^{1-\gamma} + M^{1-\gamma/4\eta^2} \log N,$$

and the result follows.  $\square$ 

## 3. Distribution of values of the exponential pseudorandom number generator

Clearly, the sequence  $\{u_n\}$ , as any other sequence generated iterations of a function on a finite set, becomes eventually periodic with some cycle length T. That is, there is some integer  $\ell \geq 0$  such that

$$u_n = u_{n+T}, \quad n = \ell, \ell + 1, \dots$$
 (9)

Furthermore, the sequence  $u_0, \ldots, u_{\ell+t-1}$  of length  $L = \ell + T$ , where  $T \ge 1$  and then  $\ell \ge 0$  are chosen to be the smallest possible integers to satisfy (9), is called the *trajectory* of  $\{u_n\}$  and consists of the *tail*  $u_0, \ldots, u_{\ell-1}$  and the *cycle*  $u_\ell, \ldots, u_{\ell+T-1}$ .

of  $\{u_n\}$  and consists of the  $tail\ u_0,\ldots,u_{\ell-1}$  and the  $cycle\ u_\ell,\ldots,u_{\ell+T-1}$ . Certainly (9) implies that for any  $k=1,2,\ldots$ , we have  $\xi_n^{(k)}=\xi_{n+T}^{(k)}$  for  $n=\ell,\ell+1,\ldots$ . So the sequence  $\{u_n\}$  "induces" a periodic structure in the sequence  $\xi_n^{(k)}$ , which also has a tail and a cycle.

We now obtain a lower bound on the number  $\nu_k(N)$  of distinct values which appear among the elements  $\xi_n^{(k)}$ ,  $n = 0, \dots, N-1$  for  $N \leq L$ .

First we notice that since every value of  $\xi_n^{(k)}$  may correspond to at most  $q/2^k$  distinct residues modulo q, we have

$$\nu_k(N) \ge N2^k/q. \tag{10}$$

Furthermore, if  $L \ge N = q^{1+o(1)}$  the bound (10) is asymptotically optimal as we obviously have  $\nu_k(N) \le 2^k$ . However for smaller values of N we obtain a stronger bound.

**Theorem 3.** Let  $p \geq 3$  be a fixed prime and let  $g \geq 2$  be a fixed integer with gcd(p,g) = 1. For  $g = p^{\alpha}$  and any k, for all  $N \leq L$ , we have

$$\nu_k(N) \ge N^{1/2} q^{o(1)} \begin{cases} 2^k q^{-1/2 + o(1)}, & \text{if } k \le r/4, \\ 2^{k/3} q^{-1/3}, & \text{if } k > r/4, \end{cases}$$

where r is the bit length of q.

**Proof.** Since r is the bit length of q, we have

$$2^r > q \ge 2^{r-1}$$
.

Consider the pairs  $(\xi_n^{(k)}, \xi_{n+1}^{(k)})$ , n = 0, ..., N-1. Then at least one pair  $(\lambda, \mu)$  appears at least  $N/\nu_k^2(N)$  times among these pairs. Furthermore, when  $(\xi_n^{(k)}, \xi_{n+1}^{(k)}) = (\lambda, \mu)$  then

$$u_n = 2^k x + \lambda$$
 and  $u_{n+1} = 2^k y + \mu$ 

for some integers  $x, y \in [0, 2^{r-k} - 1]$ .

Hence, defining  $\alpha \in [1, q - 1]$  by the congruence  $\alpha 2^k \equiv 1 \pmod{q}$ , we see that  $u_n$  belongs to  $2^k \cdot \mathcal{I}$  and the residue of  $\alpha g^{u_n}$  modulo q belongs to  $\mathcal{I}$  for some intervals of  $\mathcal{I}$  and  $\mathcal{I}$ , of length  $2^{r-k}$  each.

If  $k \leq (r-3)/4$  we apply the bound (2), with

$$M = N = 2^{r-k},$$

getting

$$N/\nu_k^2(N) \le \frac{2^{2(r-k)}}{q} + O(q^{1/2+o(1)}) \ll 2^{r-2k} + 2^{r/2+o(1)} \le q^{1+o(1)}2^{-2k}.$$

Therefore in this case

$$\nu_k(N) \ge 2^k N^{1/2} q^{-1/2 + o(1)}. (11)$$

If k > (r-3)/4 then it is easy to verify that  $2^{2(r-k)} < q^{3/2}$ . So by Theorem 1, we obtain

$$N/\nu_k^2(N) \le (q/2^k)^{2/3 + o(1)},$$

which implies

$$\nu_k(N) \ge 2^{k/3} N^{1/2} q^{-1/3 + o(1)}. \tag{12}$$

Clearly for k = r/4 + O(1) the bounds (11) and (12) coincide so the cut-off value (r-3)/4 can be changed to r/4, and the result follows.  $\Box$ 

We now give an upper bound on the frequency  $V_k(\omega)$  of a given k-bit string  $\omega$  that appears in the full trajectory  $\xi_n^{(k)}$ ,  $n=0,\ldots,L-1$ .

More precisely, let  $\Omega_k(U)$  be the set of k-bit strings  $\omega$  for which  $V_k(\omega) \geq U$ .

Theorem 4. *Let p* ≥ 3 *be a fixed prime and let g* ≥ 2 *be a fixed integer with* gcd(*p, g*) = 1*. For q* = *p<sup>α</sup> we have*

$$\#\Omega_k(U) \ge U^{-1}q^{o(1)} \begin{cases} 2^{-k}q, & \text{if } k \le r/4, \\ 2^{k/3}q^{2/3}, & \text{if } k > r/4, \end{cases}$$

*where r is the bit length of q.*

Proof. Consider the pairs

$$(\xi_n^{(k)}, \xi_{n+1}^{(k)}), \quad \xi_n^{(k)} \in \Omega_k(U), \ n = 0, \dots, L - 1.$$
 (13)

Clearly, there are

$$W = \sum_{\omega \in \Omega_k(U)} V_k(\omega) \ge \#\Omega_k(U)U$$

such pairs.

Since *ξ* (*k*) *<sup>n</sup>*+1 can take at most 2*<sup>k</sup>* possible values, we see that at least one pair (*ω, σ*) of two *k*-bit strings occurs at least *W/*2*<sup>k</sup>* times among the pairs (13). Now, following the same argument as used in the proof of [Theorem 3,](#page-4-0) we see that [Theorem 1](#page-2-0) implies

$$W/2^k \le \frac{2^{2(r-k)}}{q} + O(q^{1/2+o(1)})q^{1+o(1)}2^{-2k}$$

if *k* ≤ (*r* − 3)*/*4, and

$$W/2^k \le (q/2^k)^{2/3 + o(1)}$$

if *k >* (*r* − 3)*/*4, and the desired result follows. ✷

Examining the value of *U* for which the bound of Theorem 4 implies #*Ωk*(*U*) *<* 1, we derive

Corollary 5. *Let p* ≥ 3 *be a fixed prime and let g* ≥ 2 *be a fixed integer with* gcd(*p, g*) = 1*. For q* = *p<sup>α</sup> we have*

$$V_k(\omega) \le q^{o(1)} \begin{cases} 2^{-k}q, & \text{if } k \le r/4, \\ 2^{k/3}q^{2/3}, & \text{if } k > r/4, \end{cases}$$

*where r is the bit length of q.*

# <span id="page-7-0"></span>References

- [1] J. Bourgain, M.Z. Garaev, S.V. Konyagin, I.E. Shparlinski, On [congruences](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib42474B53s1) with products of variables from short intervals and [applications,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib42474B53s1) Proc. Steklov Inst. Math. 280 (2013) 67–96.
- [2] J. Cilleruelo, M.Z. Garaev, [Concentration](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib43696C6C476172s1) of points on two and three dimensional modular hyperbolas and [applications,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib43696C6C476172s1) Geom. Funct. Anal. 21 (2011) 892–904.
- [3] R.R. Farashahi, B. [Schoenmakers,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib465353s1) A. Sidorenko, Efficient pseudorandom generators based on the DDH assumption, in: Lecture Notes in Comput. Sci., vol. 4450, [Springer-Verlag,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib465353s1) Berlin, 2007, [pp. 426–441.](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib465353s1)
- [4] R. Gennaro, An improved [pseudo-random](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib47656Es1) generator based on discrete logarithm problem, J. Cryptology 18 (2006) [91–110.](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib47656Es1)
- [5] O. Goldreich, V. Rosen, On the security of modular [exponentiation](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib476F6C64526F73s1) with application to the construction of [pseudorandom](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib476F6C64526F73s1) generators, J. Cryptology 16 (2003) 71–93.
- [6] J. Kaszián, P. Moree, I.E. Shparlinski, Periodic structure of the exponential [pseudorandom](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4B4D53s1) number generator, in: Applied Algebra and Number Theory: Essays in Honour of Harald [Niederreiter,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4B4D53s1) Cambridge Univ. Press, [Cambridge,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4B4D53s1) 2014, in press.
- [7] N.M. Korobov, On the [distribution](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4B6F72s1) of digits in periodic fractions, Mat. Sb. 89 (1972) 654–670 [\(in Russian\).](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4B6F72s1)
- [8] J.C. Lagarias, [Pseudorandom](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4C6167s1) number generators in cryptography and number theory, in: Proc. Sympos. Appl. Math., vol. 42, Amer. Math. Soc., Providence, RI, 1990, [pp. 115–143.](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib4C6167s1)
- [9] S. Patel, G.S. [Sundaram,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib50615375s1) An efficient discrete log pseudo random generator, in: Lecture Notes in Comput. Sci., vol. 1462, [Springer-Verlag,](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib50615375s1) Berlin, 1999, pp. 35–44.
- [10] H. Shi, S. Jiang, Z. Qin, More efficient DDH [pseudorandom](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib534A51s1) generators, Des. Codes Cryptogr. 55 [\(2010\)](http://refhub.elsevier.com/S0022-314X(14)00149-8/bib534A51s1) 45–64.