$$2k^{1/2} \left\{ \frac{2}{3} L(1 - \theta^2) + \frac{1}{3} L(1 - \theta^3) - L(1 - \theta) - \frac{1}{6} L(1 - \theta^6) \right\}^{1/2},$$

with  $\theta = 2 \cos 4\pi/9$ . However, the theorem cannot be applied to (P13) because the terms of the series there do not have positive coefficients. This makes it possible for cancellation to occur between the terms, and the identity shows that this does in fact occur to a rather surprising extent.

#### References

- [1] G. E. Andrews, *The theory of partitions*, Addison-Wesley, 1976.
- [2] W. N. Bailey, *On the simplification of some identities of the Rogers-Ramanujan type*, Proc. London Math. Soc. (3) 1 (1951), pp. 217-221.
- [3] L. Lewin, *Polylogarithms and associated functions*, North-Holland, 1981.
- [4] — *The dilogarithm in algebraic fields*, J. Austral. Math. Soc. Series A, 33 (1982), pp. 302-330.
- [5] B. Richmond and G. Szekeres, *Some formulae related to dilogarithms, the zeta function and the Rogers-Ramanujan identities*, *ibid.* 31 (1981), pp. 362-373.
- [6] L. J. Slater, *Further identities of the Rogers-Ramanujan type*, Proc. London Math. Soc. (2) 54 (1951), pp. 147-167.
- [7] G. Szekeres, *Some asymptotic formulae in the theory of partitions II*, Quart. J. Math. (2) 4 (1953), pp. 96-111.
- [8] G. N. Watson, *A note on Spence's logarithmic transcendant*, Quart. J. Math. Oxford Ser. 8 (1937), pp. 39-42.

SCHOOL OF MATHEMATICS  
UNIVERSITY OF NEW SOUTH WALES  
Kensington, New South Wales, 2033  
Australia

Received on 19. 2. 1982  
and in revised form on 24. 6. 1982 (1293)

## A generalization of Hasse's generalization of the Syracuse algorithm

by

K. R. MATTHEWS and A. M. WATTS (Brisbane, Australia)

**1. Introduction.** In 1978, H. Möller [6] discussed an algorithm due to Hasse: Let  $m$  and  $d$  be relatively prime positive integers,  $d \geq 2$ ;  $R_d$  is a complete set of residues  $\text{mod } d$ , not including a representative of the multiples of  $d$ ;  $N_d = \{n \in \mathbb{Z} \mid d \nmid n\}$ . Then  $H: N_d \rightarrow N_d$  is defined by

$$(1.1) \quad H(x) = \frac{mx - r}{d^x},$$

where  $mx - r = d^x M$ ,  $a \geq 1$ ,  $d \nmid M$ ,  $r \in R_d$ . (It is assumed that  $r \in R_d \neq m \nmid r$ , to ensure  $H$  is well-defined.)

Möller conjectured that the sequence of iterates  $(H^k(n))_{k \geq 0}$  is periodic for all  $n \in N_d$  if and only if  $m < d^{d(d-1)}$  and that the set of pure periods is finite for each choice of  $m$ ,  $d$  and  $R_d$ . (See Terras [7], [8], Everett [3], Crandall [2] for the special case  $d = 2$ ,  $R_d = \{-1\}$ ,  $m = 3$  known as the Syracuse algorithm, and Heppner [4] for the general case.)

Closely related to  $H$  is the mapping  $T: Z \rightarrow Z$  defined by

$$(1.2) \quad T(x) = \begin{cases} (mx - r)/d & \text{if } d \nmid x, \text{ where } mx \equiv r \pmod{d}, r \in R_d, \\ x/d & \text{if } d \nmid x. \end{cases}$$

In fact  $H^k(n) = T^{\sigma_k}(n)$ , where (using Möller's notation)

$$H^k(n) = \frac{m H^{k-1}(n) - r_{k-1}}{d^{\sigma_k}} \quad \text{and} \quad \sigma_k = \sum_{i=0}^k \alpha_i.$$

In the present paper a more symmetric mapping which generalizes  $T$  is studied. Let  $d, m_1, \dots, m_d$  be positive integers,  $d \geq 2$ ,  $\gcd(m_i, d) = 1$  for  $i = 1, \dots, d$ ;  $R_d = \{x_1, \dots, x_d\}$  is a complete set of residues  $\text{mod } d$ ;  $r_i \in R_d$  is defined for  $i = 1, \dots, d$  by  $m_i x_i \equiv r_i \pmod{d}$ . Then  $T: Z \rightarrow Z$  is given by

$$(1.3) \quad T(x) = \frac{m_i x - r_i}{d} \quad \text{if } x \equiv x_i \pmod{d}.$$

(This definition can be restated in terms of the integer part symbol:

$$(1.4) \quad T(x) = \left[ \frac{m_i x}{d} \right] + \beta_i \quad \text{if} \quad x \equiv x_i \pmod{d},$$

where  $\beta_i = (\bar{r}_i - r_i)/d$  and  $\bar{r}_i$  is the least non-negative residue of  $r_i \pmod{d}$ .)

Thus if  $m_1 = \dots = m_{d-1} = m$ ,  $m_d = 1$ ,  $x_d = 0$ , (1.3) reduces to (1.2).

We are interested in the behaviour of the sequence of iterates  $(T^K(n))_{K \geq 0}$ ,  $n \in \mathbb{Z}$ . We remark that non-periodicity, unboundedness and  $\lim_{K \rightarrow \infty} |T^K(n)| = \infty$  are all equivalent here.

Numerical evidence supports the following conjectures, the first three corresponding to Möller's conjectures:

CONJECTURES. (i) If  $m_1 \dots m_d < d^2$  the sequence  $(T^K(n))_{K \geq 0}$  is periodic for all  $n \in \mathbb{Z}$ .

(ii) If  $m_1 \dots m_d > d^2$ , the sequence  $(T^K(n))_{K \geq 0}$  is unbounded for almost all  $n$ .

(iii) For each choice of  $d$ ,  $m_1, \dots, m_d$ ,  $R_d$ , the number of pure periods is finite.

(iv) If the sequence  $(T^K(n))_{K \geq 0}$  is unbounded, it is uniformly distributed  $\pmod{d^a}$  for each  $a \geq 1$ , i.e.

$$(1.5) \quad \lim_{N \rightarrow \infty} \frac{1}{N} \text{card}\{K \leq N \mid T^K(n) \equiv j \pmod{d^a}\} = \frac{1}{d^a} \quad \text{for} \\ j = 0, \dots, d^a - 1.$$

Conjecture (iv) has the following easily-proved consequences for Möller's algorithm: If the sequence  $(H^k(n))_{k \geq 0}$  is unbounded then

$$(1.6) \quad (a) \quad \lim_{k \rightarrow \infty} \frac{\sigma_k}{k} = \frac{d}{d-1},$$

$$(1.7) \quad (b) \quad \lim_{N \rightarrow \infty} \frac{1}{N} \text{card}\{k \leq N \mid H^k(n) \equiv s \pmod{d^{a+1}}\} = \frac{1}{(d-1)d^a} \\ \text{if } a \geq 0, d \nmid s,$$

$$(1.8) \quad (c) \quad \lim_{N \rightarrow \infty} \frac{1}{N} \text{card}\{k \leq N \mid a_k = j\} = \frac{d-1}{d^j} \quad \text{if } j \geq 1.$$

Our main result (Theorem 1) is that conjecture (iv) (with  $a = 1$ ) implies conjecture (i).

In Section 3 we elaborate on the remark that definition (1.3) extends to that of a mapping  $T: \mathbb{Z}_d \rightarrow \mathbb{Z}_d$  of the  $d$ -adic completion of  $\mathbb{Z}$ . (Here  $x \equiv x_i \pmod{d}$  means  $(x - x_i)/d \in \mathbb{Z}_d$ .) We prove that  $T$  is measure-pre-

serving and strongly-mixing with respect to Haar measure on  $\mathbb{Z}_d$ . (See Billingsley [1] and Kuipers-Niederreiter [5] for background to these terms.) The ergodic theorem, applied to the congruence class  $\{x \in \mathbb{Z}_d \mid x \equiv x_i \pmod{d^a}\}$ , then shows that conjecture (iv) holds for almost all  $d$ -adic integers  $n$  (Theorem 3).

**2. Asymptotic results.** For each  $n \in \mathbb{Z}$ ,  $n \equiv x_i \pmod{d}$ , we let  $m(n) = m_i$ ,  $r(n) = r_i$ ,  $x(n) = x_i$ , where  $m_i x_i \equiv r_i \pmod{d}$ ,  $r_i \in R_d$ . Then definition (1.3) becomes

$$(2.1) \quad T(x) = \frac{m(x)x - r(x)}{d} \quad \text{if} \quad x \in \mathbb{Z}.$$

We also let  $m_K(n) = m(T^K(n))$ ,  $r_K(n) = r(T^K(n))$ ,  $x_K(n) = x(T^K(n))$ ,  $K \geq 0$ . Then the following results are easy exercises in induction:

LEMMA 1. If  $K \geq 1$ , we have

$$(2.2) \quad (a) \quad T^K(n) = \frac{m_0(n) \dots m_{K-1}(n)}{d^K} \left( n - \sum_{i=0}^{K-1} \frac{r_i(n) d^i}{m_0(n) \dots m_i(n)} \right);$$

(b) if  $T^i(n) \neq 0$  for all  $i \geq 0$ , then

$$(2.3) \quad T^K(n) = \frac{m_0(n) \dots m_{K-1}(n)}{d^K} n \prod_{i=0}^{K-1} \left( 1 - \frac{r_i(n)}{m_i(n) T^i(n)} \right).$$

Remark. With Möller, we point out that  $T^K(n) \in \mathbb{Z}$  implies the following interesting  $d$ -adically convergent expansion of  $n$ :

$$(2.4) \quad n = \sum_{i=0}^{\infty} \frac{r_i(n) d^i}{m_0(n) \dots m_i(n)}.$$

LEMMA 2. Suppose the sequence  $(T^K(n))_{K \geq 0}$  is unbounded. Then (a)  $T^K(n)$  has the same sign for all large  $K$ ,

$$(2.5) \quad (b) \quad \lim_{K \rightarrow \infty} \frac{1}{K} \sum_{i=0}^{K-1} \log m_i(n) \geq \log d,$$

$$(2.6) \quad (c) \quad |T^K(n)|^{1/K} \sim (m_0(n) \dots m_{K-1}(n))^{1/K} d \quad \text{as } K \rightarrow \infty.$$

Proof. Assume that  $(T^K(n))_{K \geq 0}$  is unbounded. Then  $\lim_{K \rightarrow \infty} |T^K(n)| = \infty$  and hence  $T^K(n) \neq 0$  if  $K \geq K_0$ . Replacing  $n$  by  $T^{K_0}(n)$  we can assume that  $T^K(n) \neq 0$  for all  $K \geq 0$ ; then (2.3) applies. As  $1 - \frac{r_i(n)}{m_i(n) T^i(n)} > 0$  if  $i \geq i_0$  it follows that  $T^i(n)$  and  $T^{i_0}(n)$  have the same sign if  $i > i_0$ , giving (a).

Next, without loss of generality, we can assume that  $T^K(n)$  has constant sign for  $K \geq 0$ . Then, because the integers  $T^K(n)$  are distinct, from (2.3) we have

$$\begin{aligned} 1 \leq |T^K(n)| &\leq \frac{m_0(n) \dots m_{K-1}(n)}{d^K} |n| \prod_{i=0}^{K-1} \left(1 + \frac{|r_i(n)|}{m_i(n)^i |T^i(n)|}\right) \\ &\leq \frac{m_0(n) \dots m_{K-1}(n)}{d^K} |n| \prod_{i=0}^{K-1} \left(1 + \frac{R}{i+1}\right), \end{aligned}$$

where  $|r| \leq R$  if  $r \in R_d$ .

Hence, taking logarithms,

$$0 \leq \sum_{i=0}^{K-1} \log m_i(n) - K \log d + \log |n| + \sum_{i=0}^{K-1} \frac{R}{i+1}$$

and

$$(2.7) \quad \log d \leq \frac{1}{K} \sum_{i=0}^{K-1} \log m_i(n) + O\left(\frac{\log K}{K}\right) \quad \text{as } K \rightarrow \infty.$$

Then (b) follows.

The proof also shows that

$$(2.8) \quad \log |T^K(n)| = \sum_{i=0}^{K-1} \log m_i(n) - K \log d + O(\log K) \quad \text{as } K \rightarrow \infty,$$

and this gives (c).

As a corollary to Lemma 2 we have

THEOREM 1. Suppose that the sequence  $(T^K(n))_{K \geq 0}$  is unbounded and is uniformly distributed mod  $d$ . Then

- (a)  $m_1 \dots m_d > d^d$ ,
- (b)  $\lim_{K \rightarrow \infty} |T^K(n)|^{1/K} = \frac{(m_1 \dots m_d)^{1/d}}{d}$ .

Proof. With  $\sum'$  denoting summation restricted by the condition  $T^i(n) \equiv x_j \pmod{d}$ , we have

$$(2.9) \quad \frac{1}{K} \sum_{i=0}^{K-1} \log m_i(n) = \frac{1}{K} \sum_{j=1}^d \sum_{i=0}^{K-1} \log m_i(n) = \sum_{j=1}^d \log m_j \frac{1}{K} \sum_{i=0}^{K-1} 1 \\ \rightarrow \frac{1}{d} \sum_{j=1}^d \log m_j \quad \text{as } K \rightarrow \infty,$$

Then by Lemma 1, if the sequence  $(T^K(n))_{K \geq 0}$  is also unbounded, we have

$$\frac{1}{d} \sum_{j=1}^d \log m_j \geq \log d,$$

and hence  $m_1 \dots m_d \geq d^d$  and consequently  $m_1 \dots m_d > d^d$ , thus proving (a).

(b) follows from (2.9) and (2.6) (c).

THEOREM 2. Let  $t_i(n) = \frac{r_i(n)}{m_0(n) \dots m_i(n)}$ . Then if the series  $\sum_{i=0}^{\infty} t_i(n) d^i$  converges in the usual sense to a real number  $s$ , we have

$$\lim_{K \rightarrow \infty} |T^K(n)| = \infty \quad \text{if } s \neq n.$$

Proof. From (2.2) we have

$$T^K(n) = \frac{m_0(n) \dots m_{K-1}(n)}{d^K} \left(n - \sum_{i=0}^{K-1} t_i(n) d^i\right).$$

Now if  $\sum_{i=0}^{\infty} t_i(n) d^i$  converges to  $s$ , we have  $\lim_{i \rightarrow \infty} t_i(n) d^i = 0$ . Hence

$$\lim_{i \rightarrow \infty} \frac{d^i}{m_0(n) \dots m_i(n)} = 0$$

if  $r_i(n) \neq 0$  for infinitely many  $i$ , as  $r_i(n) \in Z$ . However  $r_i(n) = 0$  for  $i \geq i_0$  implies  $n = \sum_{i=0}^{i_0-1} t_i(n) d^i$  by (2.4) and hence  $n = s$ .

Remarks. 1. If  $n > 0$  and  $r \in R_d \Rightarrow r \leq 0$ , the condition  $s \neq n$  is satisfied trivially.

2. It is tempting to conjecture that the converse of Theorem 2 holds, i.e.

- (a) If  $\sum_{i=0}^{\infty} t_i(n) d^i$  is divergent, then  $(T^K(n))_{K \geq 0}$  is periodic.
- (b) If  $\sum_{i=0}^{\infty} t_i(n) d^i = n$  then  $(T^K(n))_{K \geq 0}$  is periodic.

(If inequality (2.5) of Lemma 2 could be strengthened to " $>$ ", then (a) would follow by the  $i$ th root test for convergence.)

3. The converse of Theorem 2 holds if the sequence  $(T^K(n))_{K \geq 0}$  is uniformly distributed mod  $d$ . For, as observed in the proof of Theorem 1, we have

$$\lim_{K \rightarrow \infty} \frac{1}{K} \sum_{i=0}^{K-1} \log m_i(n) = \frac{1}{d} \sum_{j=1}^d \log m_j > \log d.$$

Hence the series  $\sum_{i=0}^{\infty} t_i(n) d^i$  is absolutely convergent to  $s$ , say. To prove that  $n \neq s$ , we first note that it suffices to assume that  $T^K(n) \neq 0$  for all  $K \geq 0$ . Equations (2.2) and (2.3) then give

$$(2.10) \quad n - \sum_{i=0}^{K-1} t_i(n) d^i = n \prod_{i=0}^{K-1} \left(1 - \frac{r_i(n)}{m_i(n) T^i(n)}\right).$$

However the infinite product  $\prod_{i=0}^{\infty} \left(1 - \frac{r_i(n)}{m_i(n) T^i(n)}\right)$  is absolutely convergent, as by Theorem 1(b), the series  $\sum_{i=0}^{\infty} 1/T^i(n)$  is absolutely convergent. Hence  $n - s \neq 0$ .

**3. Measure-theoretic results.** From now on we regard  $T$  as a mapping  $T: Z_d \rightarrow Z_d$  of the ring of  $d$ -adic integers. With the Haar measure on  $Z_d$  normalised so that  $\mu(Z_d) = 1$ , the congruence class  $B(y, d^a) = \{x \in Z_d \mid x \equiv y \pmod{d^a}\}$  has measure  $1/d^a$ .

**LEMMA 3.**  $T$  is measure-preserving. (i.e.  $T^{-1}(A)$  is measurable for each measurable subset  $A$  of  $Z_d$  and  $\mu(T^{-1}(A)) = \mu(A)$ .)

Proof. It suffices to verify the result for a congruence class. Then it is easily verified that

$$T^{-1}(B(y, d^a)) = \bigcup_{i=1}^d B\left(\frac{r_i + dy}{m_i}, d^{a+1}\right),$$

a disjoint union of  $d$  congruence classes, each of measure  $1/d^{a+1}$ .

**LEMMA 4.** With  $x_i(n)$  defined as in Section 2, and  $x_{i_0}, \dots, x_{i_{K-1}} \in R_d$ , we define

$$(3.1) \quad \Delta_{x_{i_0}, \dots, x_{i_{K-1}}} = \{n \in Z_d \mid x_0(n) = x_{i_0}, \dots, x_{K-1}(n) = x_{i_{K-1}}\}.$$

Then

$$(3.2) \quad \Delta_{x_{i_0}, \dots, x_{i_{K-1}}} = B\left(\frac{r_{i_0}}{m_{i_0}} + \dots + \frac{r_{i_{K-1}} d^{K-1}}{m_{i_0} \dots m_{i_{K-1}}}, d^K\right).$$

Proof. From (2.2), as  $T^K(n) \in Z_d$ , we have for  $n \in Z_d$ ,

$$(3.3) \quad n \equiv \sum_{i=0}^{K-1} t_i(n) d^i \pmod{d^K}, \quad \text{where} \quad t_i(n) = \frac{r_i(n)}{m_0(n) \dots m_i(n)}.$$

Then if  $n \in \Delta_{x_{i_0}, \dots, x_{i_{K-1}}}$ , we have

$$x_0(n) = x_{i_0}, \dots, x_{K-1}(n) = x_{i_{K-1}}$$

and hence

$$m_0(n) = m_{i_0}, \dots, m_{K-1}(n) = m_{i_{K-1}} \text{ and } r_0(n) = r_{i_0}, \dots, r_{K-1}(n) = r_{i_{K-1}}.$$

Hence from (3.3)

$$n \in B\left(\frac{r_{i_0}}{m_{i_0}} + \dots + \frac{r_{i_{K-1}} d^{K-1}}{m_{i_0} \dots m_{i_{K-1}}}, d^K\right).$$

The converse is also straightforward.

**LEMMA 5.** Let  $A$  and  $B$  be congruence classes in  $Z_d$ ,  $A = B(a, d^a)$ ,  $B = B(b, d^b)$ . Then, if  $K \geq \beta$  we have

$$(3.4) \quad (i) \quad T^{-K}(A) \cap B = \bigcup \Delta_{x_0(b), \dots, x_{\beta-1}(b), c_\beta, \dots, c_{K-1}, x_0(a), \dots, x_{a-1}(a)},$$

where  $c_\beta, \dots, c_{K-1} \in R_d$ , a disjoint union of  $d^{K-\beta}$  congruence classes  $(\text{mod } d^{K+a})$ ,

$$(3.5) \quad (ii) \quad \mu(T^{-K}(A) \cap B) = \mu(A) \mu(B).$$

Proof. From (2.2), with  $n$  replaced by  $T^K(n)$ , we have

$$(3.6) \quad T^K(n) \equiv m_0(n) \dots m_{K-1}(n) \sum_{i=0}^{a-1} t_{K+i}(n) d^i \pmod{d^a}.$$

Also

$$(3.7) \quad a \equiv \sum_{i=0}^{a-1} t_i(a) d^i \pmod{d^a},$$

$$(3.8) \quad b \equiv \sum_{i=0}^{\beta-1} t_i(b) d^i \pmod{d^\beta},$$

$$(3.9) \quad n \equiv \sum_{i=0}^{\beta-1} t_i(n) d^i \pmod{d^\beta}.$$

Then  $n \in T^{-K}(A) \cap B \Rightarrow T^K(n) \in A$  and  $n \in B$ 

 $\Rightarrow$  r.h.s. of (3.6) and (3.7) are congruent  $(\text{mod } d^a)$ 

and r.h.s. of (3.8) and (3.9) are congruent  $(\text{mod } d^\beta)$ ,

$$\begin{aligned} \Rightarrow x_K(n) &= x_0(a), \dots, x_{K+a-1}(n) = x_{a-1}(a); \\ x_0(n) &= x_0(b), \dots, x_{\beta-1}(n) = x_{\beta-1}(b). \end{aligned}$$

Hence if  $K \geq \beta$  we have  $n \in A_{x_0(b), \dots, x_{\beta-1}(b), c_\beta, \dots, c_{K-1}, x_0(a), \dots, x_{a-1}(a)}$  where  $c_\beta = x_\beta(n), \dots, c_{K-1} = x_{K-1}(n)$ . The converse implication is also straightforward.

(ii) follows as

$$\mu(T^{-K}(A) \cap B) = d^{K-\beta} \frac{1}{d^{K+a}} = \frac{1}{d^{a+\beta}} = \mu(A)\mu(B).$$

COROLLARY 1. If  $A$  and  $B$  are measurable subsets of  $Z_a$  then

$$(3.10) \quad \lim_{K \rightarrow \infty} \mu(T^{-K}(A) \cap B) = \mu(A)\mu(B).$$

Proof. The result holds trivially from (ii) Lemma 5 if  $A$  and  $B$  are congruence classes. Then standard arguments about approximating measurable sets give the general result. (See Billingsley [1], p. 12.)

THEOREM 3. For  $j = 0, \dots, d^a - 1$ , we have

$$(3.11) \quad \lim_{N \rightarrow \infty} \frac{1}{N} \text{card}\{K \leq N \mid T^K(n) \equiv j \pmod{d^a}\} = \frac{1}{d^a}$$

for almost all  $n \in Z_a$ .

Proof. By Corollary 1,  $T$  is strongly-mixing and hence ergodic (i.e.  $T^{-1}(A) = A \Rightarrow \mu(A) = 0$  or 1). Hence the ergodic theorem applied to  $Z_A$ , the characteristic function of  $A = B(j, d^a)$ , gives

$$\lim_{N \rightarrow \infty} \frac{1}{N} \sum_{K=0}^N \chi_A(T^K(n)) = \mu(A)$$

for almost all  $n \in Z_a$ , and this is just (3.11) restated.

**Acknowledgement.** We wish to thank Dr. R. F. C. Walters for suggesting the generalized definitions (1.3) and (1.4). We are also indebted to Dr. P. Robinson and R. N. Buttsworth for some useful comments.

#### References

- [1] P. Billingsley, *Ergodic theory and information*, Wiley, New York 1965.
- [2] R. E. Crandall, *On the "3w+1" problem*, Math. Comp. 32 (1978), pp. 1281–1292.
- [3] C. J. Everett, *Iteration of the number-theoretic functions  $f(2n) = n$ ,  $f(2n+1) = 3n+2$* , Advances in Math. 25 (1977), pp. 42–45.
- [4] E. Heppner, *Eine Bemerkung zum Hasse-Syracuse-Algorithmus*, Archiv der Math. 31 (1978), pp. 317–320.

- [5] L. Kuipers and H. Niederreiter, *Uniform distribution of sequences*, Wiley, New York 1974.
- [6] H. Möller, *Über Hasses Verallgemeinerung des Syracuse – Algorithmus (Kakutanis Problem)*, Acta Arith. 34 (1978), pp. 219–226.
- [7] R. Terras, *A stopping time problem on the positive integers*, *ibid.* 30 (1976), pp. 241–252.
- [8] — *On the existence of a density*, *ibid.* 35 (1979), pp. 101–102.

Received on 2. 3. 1982  
and in revised form on 16. 7. 1982 (1294)