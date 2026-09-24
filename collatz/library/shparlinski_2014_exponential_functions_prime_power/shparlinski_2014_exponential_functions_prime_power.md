Contents lists available at [ScienceDirect](#)

## Journal of Number Theory

[www.elsevier.com/locate/jnt](http://www.elsevier.com/locate/jnt)

# Distribution of exponential functions modulo a prime power

Igor E. Shparlinski

*Department of Pure Mathematics, University of New South Wales, Sydney, NSW 2052, Australia*

---

### A R T I C L E    I N F O

---

#### *Article history:*

Received 11 December 2013

Received in revised form 12 April 2014

Accepted 12 April 2014

Available online 5 June 2014

Communicated by David Goss

---

#### *MSC:*

11A07

11B50

11K45

---

#### *Keywords:*

Exponential function

Prime power

---

### A B S T R A C T

For a fixed integer  $g \geq 2$ , we consider the distribution of powers  $g^n$  in the residue ring modulo a large power of a fixed prime. We also give an application of this result to the exponential pseudorandom number generator modulo such prime powers.

© 2014 Elsevier Inc. All rights reserved.

---

## 1. Introduction

Let  $u, v, M, N$  be integers and let

$$\mathcal{I} = [u + 1, u + M] \quad \text{and} \quad \mathcal{J} = [v + 1, v + N] \tag{1}$$

be two intervals. Then for integers  $a$  and  $q \geq 2$  with  $\gcd(q, ag) = 1$  we denote by  $T_{a,q}(\mathcal{I}, \mathcal{J})$  the number of integers  $m \in \mathcal{I}$  such that  $ag^m \equiv n \pmod{q}$  for some  $n \in \mathcal{J}$ .

---

*E-mail address:* [igor.shparlinski@unsw.edu.au](mailto:igor.shparlinski@unsw.edu.au).

Here we are interested in the case where  $q = p^\alpha$  for a fixed prime  $p$  and a sufficiently large positive integer  $\alpha$ .

Let  $\tau$  be the multiplicative order of  $g$  modulo  $q = p^\alpha$ .

The result of Korobov [7, Theorem 3] implies that for  $M \leq \tau$  and  $N < q$  we have

$$T_{a,q}(\mathcal{I}, \mathcal{J}) = \frac{MN}{q} + O(q^{1/2+o(1)}), \quad (2)$$

which is nontrivial provided that  $\min\{M, N\} > q^{1/2+\varepsilon}$  for some fixed  $\varepsilon > 0$ . In fact (2) gives an asymptotic formula for  $T_{a,q}(\mathcal{I}, \mathcal{J})$  if  $MN \geq q^{3/2+\varepsilon}$ .

We recall that it is well known that the multiplicative order  $\tau$  of  $g$  modulo  $q = p^\alpha$  satisfies

$$q > \tau \geq c(p, g)q,$$

where the constant  $c(p, g) > 0$  depends only on  $p$  and  $g$ ; see also (6) below.

For smaller values of  $M$ , Korobov [7, Theorem 5] shows that for  $M \leq \tau^{2/3}$  and  $N < q$  we have

$$T_{a,q}(\mathcal{I}, \mathcal{J}) = \frac{MN}{q} + O(M^{1-\gamma/\rho^2} \log q), \quad (3)$$

where  $\rho$  is defined by  $M^\rho = q$ ,

$$\gamma = \frac{1}{3 \cdot 10^6}, \quad (4)$$

and the implied constant depends only on  $g$  and  $p$ . It is clear that the bound (3) is nontrivial starting with very small values of  $M$ , namely, for  $M \geq \exp(c(\log q)^{2/3}(\log \log q)^{1/3})$  for some absolute constant  $c > 0$ .

Here we obtain nontrivial upper bounds on  $T_{a,q}(\mathcal{I}, \mathcal{J})$  that are nontrivial in a very wide range of values of  $M$  and  $N$ .

Our results can be viewed as a modulo  $p^\alpha$  version of the estimates of [1,2] on  $T_{a,q}(\mathcal{I}, \mathcal{J})$  when  $q = p$  is a large prime. However our approach is very different and is based on some results of Korobov [7] and exploiting the additional flexibility in the choice of parameters which is provided by the structure of the modulus  $q = p^\alpha$ .

We then apply these estimates to derive analogues of some results of [6] on the exponential pseudorandom number generator modulo a prime power. More precisely, given an initial value  $u_0 \in \{1, \dots, \tau\}$  we consider the sequence  $\{u_n\}$  generated recursively by

$$u_n \equiv g^{u_{n-1}} \pmod{q}, \quad 1 \leq u_n \leq q - 1, \quad n = 1, 2, \dots \quad (5)$$

Then, for an integer parameter  $k \geq 1$ , we consider the sequence of integers  $\xi_n^{(k)} \in \{0, \dots, 2^k - 1\}$  formed by the  $k$  least significant bits of  $u_n$ ,  $n = 0, 1, \dots$ . This construction is called the *exponential pseudorandom number generator*. In the case when the modulus

 $q = p$  is a large prime number it has found numerous cryptographic applications, see [3–5, 8–10] and references therein. There is however no reason to expect that this generator is less useful for moduli than large powers of small primes. Here, as in [6] we relate the periodic structure of the sequences  $\{u_n\}$  and  $\xi_n^{(k)}$ .

We always assume that  $g$  and  $p$  are fixed, while  $\alpha$  is sufficiently large. In particular, all implied constants in the symbols ‘ $O$ ’, ‘ $\ll$ ’ and ‘ $\gg$ ’ may depend on  $g$  and  $p$  and the real positive parameter  $\varepsilon$ . We recall that the notations  $U = O(V)$ ,  $U \ll V$  and  $V \gg U$  are all equivalent to the assertion that the inequality  $|U| \leq c|V|$  holds for some constant  $c > 0$ .

## 2. Distribution of residues

We note that for the applications of Section 3 we need to consider a slightly more general quantity  $T_{a,b,q}(\mathcal{I}, \mathcal{J})$  which is defined exactly as  $T_{a,q}(\mathcal{I}, \mathcal{J})$  except that now  $m \in b \cdot \mathcal{J} = \{bj : j \in \mathcal{J}\}$ . In particular,  $T_{a,q}(\mathcal{I}, \mathcal{J}) = T_{a,1,q}(\mathcal{I}, \mathcal{J})$ .

As we have mentioned, the bound (2) is nontrivial provided we have  $\min\{M, N\} > q^{1/2+\varepsilon}$  for some fixed  $\varepsilon > 0$ . We can also assume that  $\min\{M, N\} \leq q^{1-\delta}$  for some fixed  $\delta > 0$  as otherwise no nontrivial bound on  $T_{a,b,q}(\mathcal{I}, \mathcal{J})$  is possible.

So we can now assume that, say,  $MN < q^{3/2}$ .

**Theorem 1.** *Let  $p$  be a fixed prime and let  $g \geq 2$  be a fixed integer with  $\gcd(p, g) = 1$ . For  $q = p^\alpha$  with a sufficiently large  $\alpha$  and any intervals  $\mathcal{I}$  and  $\mathcal{J}$  of the form (1) with  $MN < q^{3/2}$ , uniformly over integers  $a$  and  $b$  with  $\gcd(ab, q) = 1$ , we have*

$$T_{a,b,q}(\mathcal{I}, \mathcal{J}) \leq (MN)^{1/3+o(1)}$$

as  $MN \rightarrow \infty$ .

**Proof.** Since  $\gcd(p, g) = 1$  for any integer  $\beta \geq 1$  the multiplicative order of  $g$  modulo  $p^\beta$ , which we denote by  $t_\beta$ , is correctly defined. In particular, we have  $\tau = t_\alpha$ .

It is well known (and very easy to show) that if

$$t_1 = \dots = t_\nu < t_{\nu+1},$$

then  $t_\beta = t_1 p^{\beta-\nu}$  for  $\beta = \nu, \nu+1, \dots$ , see [7, Section 1]. In particular

$$p^\beta \gg t_\beta \gg p^\beta. \tag{6}$$

Let  $s = p^\beta$  with some positive integer  $\beta \leq \alpha$ , such that

$$t_\beta \geq M \quad \text{and} \quad s \geq N. \tag{7}$$

Obviously

$$T_{a,b,q}(\mathcal{I}, \mathcal{J}) \leq T_{a,b,s}(\mathcal{I}, \mathcal{J}).$$

A brief examination of the proof of [7, Theorem 3] reveals that (2) can be extended to  $T_{a,b,q}(\mathcal{I}, \mathcal{J})$  without any changes in the proof (provided that  $\gcd(b, p) = 1$ ). In particular, we derive

$$T_{a,b,q}(\mathcal{I}, \mathcal{J}) \leq \frac{MN}{s} + O(s^{1/2+o(1)}).$$

It is easy to see from (6) that if the conditions (7) are not satisfied then

$$T_{a,b,q}(\mathcal{I}, \mathcal{J}) \leq \min\{M, N\} \ll \frac{MN}{s}.$$

Hence, for any  $s \mid q$  we have

$$T_{a,b,q}(\mathcal{I}, \mathcal{J}) \ll \frac{MN}{s} + s^{1/2+o(1)}. \tag{8}$$

We now choose  $s = p^\beta$  so that

$$s \leq \lfloor (MN)^{2/3} \rfloor \leq ps.$$

It remains to note that since  $MN < q^{3/2}$  we have  $s \leq q$  so (8) applies to this  $s$  and the result follows.  $\square$ 

**Theorem 1** gives a nontrivial bound if  $N^{1/2+\varepsilon} \leq M \leq N^{2+\varepsilon}$  for some fixed  $\varepsilon > 0$ . Outside of this range we use (3) to get a nontrivial estimate for the values of  $N$  that can be much larger than  $M$ , namely as large as  $\exp(c(\log M)^3/\log \log M)$  for some absolute constant  $c > 0$ .

**Theorem 2.** Let  $p$  be a fixed prime and let  $g \geq 2$  be a fixed integer with  $\gcd(p, g) = 1$ . For  $q = p^\alpha$  with a sufficiently large  $\alpha$  and any intervals  $\mathcal{I}$  and  $\mathcal{J}$  of the form (1) with  $M, N \leq q$ , uniformly over integer  $a$  with  $\gcd(a, q) = 1$ , we have

$$T_{a,q}(\mathcal{I}, \mathcal{J}) \ll M^{1-\gamma/4\eta^2} \log N,$$

where  $\eta$  is defined by  $M^\eta = N$  and  $\gamma$  is given by (4).

**Proof.** We can certainly assume that  $N \geq M^{1/2}$  as otherwise the bound is trivial.

As in the proof of Theorem 1, using (3) instead of (2), under the condition (7), we derive

$$T_{a,q}(\mathcal{I}, \mathcal{J}) \leq \frac{MN}{s} + O(M^{1-\gamma/\vartheta^2} \log s),$$

where  $\vartheta$  is defined by  $M^\vartheta = s$ . Again we note that in the form

$$T_{a,q}(\mathcal{I}, \mathcal{J}) \ll \frac{MN}{s} + O(M^{1-\gamma/\vartheta^2} \log s),$$

it holds for any  $s$  without any need to satisfy (7). We now choose  $s \mid q$  to satisfy

$$s \leq M^\gamma < ps.$$

Hence  $\vartheta \leq 2\eta$ , so we have

$$T_{a,q}(\mathcal{I}, \mathcal{J}) \ll M^{1-\gamma} + M^{1-\gamma/4\eta^2} \log N,$$

and the result follows.  $\square$ 

### 3. Distribution of values of the exponential pseudorandom number generator

Clearly, the sequence  $\{u_n\}$ , as any other sequence generated iterations of a function on a finite set, becomes eventually periodic with some *cycle length*  $T$ . That is, there is some integer  $\ell \geq 0$  such that

$$u_n = u_{n+T}, \quad n = \ell, \ell + 1, \dots \tag{9}$$

Furthermore, the sequence  $u_0, \dots, u_{\ell+t-1}$  of length  $L = \ell + T$ , where  $T \geq 1$  and then  $\ell \geq 0$  are chosen to be the smallest possible integers to satisfy (9), is called the *trajectory* of  $\{u_n\}$  and consists of the *tail*  $u_0, \dots, u_{\ell-1}$  and the *cycle*  $u_\ell, \dots, u_{\ell+T-1}$ .

Certainly (9) implies that for any  $k = 1, 2, \dots$ , we have  $\xi_n^{(k)} = \xi_{n+T}^{(k)}$  for  $n = \ell, \ell + 1, \dots$ . So the sequence  $\{u_n\}$  “induces” a periodic structure in the sequence  $\xi_n^{(k)}$ , which also has a tail and a cycle.

We now obtain a lower bound on the number  $\nu_k(N)$  of distinct values which appear among the elements  $\xi_n^{(k)}$ ,  $n = 0, \dots, N - 1$  for  $N \leq L$ .

First we notice that since every value of  $\xi_n^{(k)}$  may correspond to at most  $q/2^k$  distinct residues modulo  $q$ , we have

$$\nu_k(N) \geq N2^k/q. \tag{10}$$

Furthermore, if  $L \geq N = q^{1+o(1)}$  the bound (10) is asymptotically optimal as we obviously have  $\nu_k(N) \leq 2^k$ . However for smaller values of  $N$  we obtain a stronger bound.

**Theorem 3.** *Let  $p \geq 3$  be a fixed prime and let  $g \geq 2$  be a fixed integer with  $\gcd(p, g) = 1$ . For  $q = p^\alpha$  and any  $k$ , for all  $N \leq L$ , we have*

$$\nu_k(N) \geq N^{1/2} q^{o(1)} \begin{cases} 2^k q^{-1/2+o(1)}, & \text{if } k \leq r/4, \\ 2^{k/3} q^{-1/3}, & \text{if } k > r/4, \end{cases}$$

**Proof.** Since  $r$  is the bit length of  $q$ , we have

$$2^r > q \geq 2^{r-1}.$$

Consider the pairs  $(\xi_n^{(k)}, \xi_{n+1}^{(k)})$ ,  $n = 0, \dots, N-1$ . Then at least one pair  $(\lambda, \mu)$  appears at least  $N/\nu_k^2(N)$  times among these pairs. Furthermore, when  $(\xi_n^{(k)}, \xi_{n+1}^{(k)}) = (\lambda, \mu)$  then

$$u_n = 2^k x + \lambda \quad \text{and} \quad u_{n+1} = 2^k y + \mu$$

for some integers  $x, y \in [0, 2^{r-k} - 1]$ .

Hence, defining  $\alpha \in [1, q-1]$  by the congruence  $\alpha 2^k \equiv 1 \pmod{q}$ , we see that  $u_n$  belongs to  $2^k \cdot \mathcal{I}$  and the residue of  $\alpha q^{u_n}$  modulo  $q$  belongs to  $\mathcal{J}$  for some intervals of  $\mathcal{I}$  and  $\mathcal{J}$ , of length  $2^{r-k}$  each.

If  $k \leq (r-3)/4$  we apply the bound (2), with

$$M = N = 2^{r-k},$$

getting

$$N/\nu_k^2(N) \leq \frac{2^{2(r-k)}}{q} + O(q^{1/2+o(1)}) \ll 2^{r-2k} + 2^{r/2+o(1)} \leq q^{1+o(1)} 2^{-2k}.$$

Therefore in this case

$$\nu_k(N) \geq 2^k N^{1/2} q^{-1/2+o(1)}. \tag{11}$$

If  $k > (r-3)/4$  then it is easy to verify that  $2^{2(r-k)} < q^{3/2}$ . So by [Theorem 1](#), we obtain

$$N/\nu_k^2(N) \leq (q/2^k)^{2/3+o(1)},$$

which implies

$$\nu_k(N) \geq 2^{k/3} N^{1/2} q^{-1/3+o(1)}. \tag{12}$$

Clearly for  $k = r/4 + O(1)$  the bounds (11) and (12) coincide so the cut-off value  $(r-3)/4$  can be changed to  $r/4$ , and the result follows.  $\square$ 

We now give an upper bound on the frequency  $V_k(\omega)$  of a given  $k$ -bit string  $\omega$  that appears in the full trajectory  $\xi_n^{(k)}$ ,  $n = 0, \dots, L-1$ .

**Theorem 4.** Let  $p \geq 3$  be a fixed prime and let  $g \geq 2$  be a fixed integer with  $\gcd(p, g) = 1$ . For  $q = p^\alpha$  we have

$$\#\Omega_k(U) \geq U^{-1}q^{o(1)} \begin{cases} 2^{-k}q, & \text{if } k \leq r/4, \\ 2^{k/3}q^{2/3}, & \text{if } k > r/4, \end{cases}$$

where  $r$  is the bit length of  $q$ .

**Proof.** Consider the pairs

$$(\xi_n^{(k)}, \xi_{n+1}^{(k)}), \quad \xi_n^{(k)} \in \Omega_k(U), \quad n = 0, \dots, L-1. \quad (13)$$

Clearly, there are

$$W = \sum_{\omega \in \Omega_k(U)} V_k(\omega) \geq \#\Omega_k(U)U$$

such pairs.

Since  $\xi_{n+1}^{(k)}$  can take at most  $2^k$  possible values, we see that at least one pair  $(\omega, \sigma)$  of two  $k$ -bit strings occurs at least  $W/2^k$  times among the pairs (13). Now, following the same argument as used in the proof of Theorem 3, we see that Theorem 1 implies

$$W/2^k \leq \frac{2^{2(r-k)}}{q} + O(q^{1/2+o(1)})q^{1+o(1)}2^{-2k}$$

if  $k \leq (r-3)/4$ , and

$$W/2^k \leq (q/2^k)^{2/3+o(1)}$$

if  $k > (r-3)/4$ , and the desired result follows.  $\square$ 

Examining the value of  $U$  for which the bound of Theorem 4 implies  $\#\Omega_k(U) < 1$ , we derive

**Corollary 5.** Let  $p \geq 3$  be a fixed prime and let  $g \geq 2$  be a fixed integer with  $\gcd(p, g) = 1$ . For  $q = p^\alpha$  we have

$$V_k(\omega) \leq q^{o(1)} \begin{cases} 2^{-k}q, & \text{if } k \leq r/4, \\ 2^{k/3}q^{2/3}, & \text{if } k > r/4, \end{cases}$$

## References

- [1] J. Bourgain, M.Z. Garaev, S.V. Konyagin, I.E. Shparlinski, On congruences with products of variables from short intervals and applications, *Proc. Steklov Inst. Math.* 280 (2013) 67–96.
- [2] J. Cilleruelo, M.Z. Garaev, Concentration of points on two and three dimensional modular hyperbolas and applications, *Geom. Funct. Anal.* 21 (2011) 892–904.
- [3] R.R. Farashahi, B. Schoenmakers, A. Sidorenko, Efficient pseudorandom generators based on the DDH assumption, in: *Lecture Notes in Comput. Sci.*, vol. 4450, Springer-Verlag, Berlin, 2007, pp. 426–441.
- [4] R. Gennaro, An improved pseudo-random generator based on discrete logarithm problem, *J. Cryptology* 18 (2006) 91–110.
- [5] O. Goldreich, V. Rosen, On the security of modular exponentiation with application to the construction of pseudorandom generators, *J. Cryptology* 16 (2003) 71–93.
- [6] J. Kaszián, P. Moree, I.E. Shparlinski, Periodic structure of the exponential pseudorandom number generator, in: *Applied Algebra and Number Theory: Essays in Honour of Harald Niederreiter*, Cambridge Univ. Press, Cambridge, 2014, in press.
- [7] N.M. Korobov, On the distribution of digits in periodic fractions, *Mat. Sb.* 89 (1972) 654–670 (in Russian).
- [8] J.C. Lagarias, Pseudorandom number generators in cryptography and number theory, in: *Proc. Sympos. Appl. Math.*, vol. 42, Amer. Math. Soc., Providence, RI, 1990, pp. 115–143.
- [9] S. Patel, G.S. Sundaram, An efficient discrete log pseudo random generator, in: *Lecture Notes in Comput. Sci.*, vol. 1462, Springer-Verlag, Berlin, 1999, pp. 35–44.
- [10] H. Shi, S. Jiang, Z. Qin, More efficient DDH pseudorandom generators, *Des. Codes Cryptogr.* 55 (2010) 45–64.