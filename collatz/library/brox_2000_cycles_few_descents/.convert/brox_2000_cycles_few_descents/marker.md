## **Collatz cycles with few descents**

by

## T. Brox (Stuttgart)

**1. Introduction.** Let *T* : Z *→* Z be the function defined by *T*(*x*) = *x/*2 if *x* is even, *T*(*x*) = (3*x*+ 1)*/*2 if *x* is odd. *T* is known as the 3*x*+ 1 *function* (see [4], [7]). We are interested in the cycles of *T*, referred to as 3*x*+ 1 *cycles* (see [3]–[5]). The well known Finite Cycle Conjecture asserts that *T* has only finitely many cycles. In this note we generalize a theorem due to R. Steiner (see [4], [6]).

In order to state the result in a concise form, we consider instead of *T* a slightly different function *T*<sup>1</sup> defined by the unique decomposition

(1.1) 
$$2^{k(x)}T_1(x) = 3x + 1 \quad (x \text{ odd}),$$

where *k*(*x*) *≥* 1 is the multiplicity of the prime factor 2 in the number 3*x*+1. Note that *T*<sup>1</sup> is only defined for odd integers. For each odd argument the iteration *T k*(*x*) (*x*) is equal to *T*1(*x*). An odd integer *x* is called *descending* if *k*(*x*) *≥* 2.

In what follows, a cycle of *T*<sup>1</sup> is called a *Collatz cycle*. By definition, we can represent a Collatz cycle by a tuple *Γ* = (*x*1*, . . . , xn*) consisting of distinct odd integers (*n ≥* 1). By *|Γ|* we denote the number of elements in *Γ*, i.e. the period of the Collatz cycle. Each Collatz cycle consists of the odd elements in a 3*x* + 1 cycle, and conversely. If *k* denotes the sum of *k*(*x*) over all elements of a Collatz cycle, then *k* is the period of the corresponding 3*x* + 1 cycle. Let *δ*(*Γ*) be the number of descending elements in a Collatz cycle *Γ*.

Theorem 1.1. *The number of Collatz cycles satisfying δ*(*Γ*) *<* 2 log *|Γ| is finite.*

We will prove Theorem 1.1 in the following sections. In Section 4 we briefly discuss the extension of Theorem 1.1 to 3*x* + *d* mapping (see [2]). The theorem of R. Steiner states that the fixed point 1 is the only positive

<sup>2000</sup> *Mathematics Subject Classification*: 11D61, 11Z05.

Collatz cycle with *δ*(*Γ*) = 1. It is easy to deduce the following corollary of Theorem 1.1, using Lemma 2.2 in Section 2.

Corollary 1.2. *For each fixed ν ≥* 1 *the number of Collatz cycles with δ*(*Γ*) *≤ ν is finite.*

**2. A divisibility problem.** In this section we express the existence problem of a Collatz cycle by an appropriate periodic sequence (see Sections 2, 5 of [3]). Given an odd integer *x*0, consider the iteration *x<sup>m</sup>* = *T*1(*xm−*1). Let *k<sup>m</sup>* = *k*(*xm−*1). Because of (1.1), we get

$$(2.1) 2^{k_m} x_m = 3x_{m-1} + 1 (m \ge 1),$$

where it is required that *x*1*, x*2*, . . .* are odd. Proceeding iteratively, we immediately obtain

(2.2) 
$$2^{k_1 + \dots + k_m} x_m = 3^m x_0 + \varphi_{m-1}(k_1, \dots, k_{m-1}).$$

Here *ϕ*<sup>0</sup> = 1 and

(2.3) 
$$\varphi_m(u_1, \dots, u_m) = \sum_{l=0}^m 3^{m-l} 2^{u_1 + \dots + u_l} \quad ((u_1, \dots, u_m) \in \mathbb{R}^m),$$

where *u*<sup>1</sup> +*. . .*+*u<sup>l</sup>* is zero if *l* = 0. For further references see Section 2 of [3].

Assume now (*x*0*, . . . , xn−*1) is a Collatz cycle. By construction, *k<sup>i</sup> ≥* 1 for 1 *≤ i ≤ n*. Since *x<sup>n</sup>* = *x*0, (2.2) implies

$$Mx_0 = \varphi_{n-1}(k_1, \dots, k_{n-1}),$$

where

$$(2.4) M = 2^k - 3^n, k = k_1 + \dots + k_n.$$

Consider (*x*0*, . . . , xn−*1) and (*k*1*, . . . , kn*) as *n*-periodic sequences *{xi}i∈*Z, *{ki}i∈*Z. Since we can take each *x<sup>i</sup>* as start value, we obtain

(2.5) 
$$Mx_i = \varphi_{n-1}(k_{i+1}, \dots, k_{i+n-1}) \quad (i \in \mathbb{Z}).$$

Hence *M* divides the right hand side of (2.5) for each *i*. Since the Collatz cycle consists of distinct elements, *n* is the smallest period of *{ki}*, by (2.5).

Conversely, let *{ki}i∈*<sup>Z</sup> be any periodic sequence of positive integers. Let *n* be the smallest period of *{ki}*. Define *M* and *k* by (2.4). Let

$$F_i = \varphi_{n-1}(k_{i+1}, \dots, k_{i+n-1}) \quad (i \in \mathbb{Z}).$$

Note that *F<sup>i</sup>* does not depend on *k<sup>i</sup>* . Plainly *{Fi}* is *n*-periodic. Because of (2.3) and periodicity, we get by a simple computation

(2.6) 
$$2^{k_i} F_i = 3F_{i-1} + M \quad (i \in \mathbb{Z}).$$

Since each *k<sup>i</sup>* is positive, we conclude from (2.3) and (2.4) that

$$(2.7) gcd(2 \cdot 3, F_i) = 1 (i \in \mathbb{Z}),$$

$$(2.8) \qquad \gcd(2 \cdot 3, M) = 1.$$

Because of (2.6) and (2.7), *k<sup>i</sup>* and *F<sup>i</sup>* are uniquely determined by *Fi−*1. If *F<sup>l</sup>* = *Fm*, then *|m − l|* is a period of *{ki}*. Hence *F*1*, . . . , F<sup>n</sup>* are distinct. We are now ready to prove the following lemmas (see also Section 5 of [3]).

Lemma 2.1. *Let M* = 2*<sup>k</sup> −* 3 *<sup>n</sup>. Then either M* - *F<sup>i</sup>* (1 *≤ i ≤ n*) *or M | F<sup>i</sup>* (1*≤i≤n*)*. The latter case corresponds to a Collatz cycle* (*x*1*, . . . , xn*), *where x<sup>i</sup>* = *Fi/M.*

P r o o f. Assume that *M | F<sup>i</sup>* for one *i*. Then (2.6)–(2.8) imply that for all *i*, *M | F<sup>i</sup>* and *x<sup>i</sup>* = *Fi/M* is odd. Dividing (2.6) by *M*, we arrive at *x<sup>i</sup>* = *T*1(*xi−*1), since each *x<sup>i</sup>* is odd. Plainly *x*1*, . . . , x<sup>n</sup>* are distinct.

Lemma 2.2. *If {ki} generates a Collatz cycle*, *then k* = *k*1+*. . .*+*k<sup>n</sup> ≤* 2*n. In particular* , *for each n ≥* 1, *the number of Collatz cycles with |Γ|* = *n is finite.*

P r o o f. If *{ki}* generates a Collatz cycle, then *x<sup>i</sup>* = *Fi/M*, by Lemma 2.1. If we multiply (2.6) from *i* = 1 to *i* = *n*, a simple reduction yields

$$2^k = \prod_{i=1}^n (3 + 1/x_{i-1}) \le 4^n,$$

since *|*1*/x<sup>i</sup> | ≤* 1. Hence *k ≤* 2*n*.

Remark 2.3. By Lemma 2.1, since *k<sup>i</sup>* = 1 (*i ∈* Z) has period 1, there exists at most one Collatz cycle with *δ*(*Γ*) = 0, and this Collatz cycle has to be a fixed point. In fact, *−*1 = 1*/*(2 *−* 3) is a non-descending fixed point.

**3. Algebraic reformulation.** In order to prove Theorem 1.1, we reformulate the divisibility problem in a more convenient form. As before let *{ki}i∈*<sup>Z</sup> be a periodic sequence of positive integers. Let *n* be the smallest period of *{ki}*. Define

$$\widetilde{\varphi}_n(u_1,\ldots,u_n) = 2^{u_1} \varphi_{n-1}(u_2,\ldots,u_n) - 2\varphi_{n-1}(u_1,\ldots,u_{n-1})$$

$$((u_1,\ldots,u_n) \in \mathbb{R}^n).$$

Because of (2.3), we obtain

(3.1) 
$$\widetilde{\varphi}_n(u_1, \dots, u_n) = 2 \sum_{l=0}^{n-1} 3^{n-(l+1)} 2^{u_1 + \dots + u_l} \{ 2^{u_{l+1} - 1} - 1 \}.$$

For each *i ∈* Z define

$$\widetilde{F}_i = \widetilde{\varphi}_n(k_{i+1}, \dots, k_{i+n}).$$

Then (2.6) implies

(3.2) 
$$\widetilde{F}_i = 2^{k_{i+1}} F_{i+1} - 2F_i = F_i + M \quad (i \in \mathbb{Z}).$$

Let *ν* be the number of indices *i* such that 1 *≤ i ≤ n* and *k<sup>i</sup> ≥* 2. We assume *ν ≥* 1. Define strictly ascending numbers *τ* (1)*, . . . , τ* (*ν*) by 1 *≤ τ* (*j*) *≤ n* and *kτ*(*j*) *≥* 2. Put *τ* (0) = *τ* (*ν*) *− n*. For 1 *≤ j ≤ ν* let

$$h_j = k_{\tau(j)} - 1, \quad n_j = \tau(j) - \tau(j-1).$$

Consider (*h*1*, . . . , hν*), (*n*1*, . . . , nν*) as *ν*-periodic sequences *{hi}i∈*Z, *{ni}i∈*Z. By construction, the two sequences consist of positive integers, and *ν* is the smallest common period. Also by construction,

$$(3.3) n = n_1 + \ldots + n_{\nu}, k = h + n,$$

where

$$(3.4) h = h_1 + \ldots + h_{\nu}.$$

Given (*t*0*, . . . , tν−*1) *∈* R *ν* and (*u*1*, . . . , uν−*1) *∈* R *ν−*1 , put

$$(3.5) \quad \psi_{2\nu-1}(t_0, u_1, t_1, u_2, \dots, t_{\nu-1})$$

$$= \sum_{l=0}^{\nu-1} 2^{t_0+u_1+\dots+t_{l-1}+u_l} \{2^{t_l}-1\} 3^{u_{l+1}+\dots+u_{\nu-1}},$$

where the sum in the 2-exponent (3-exponent) is zero if *l* = 0 (*l* = *ν −* 1). For each *j ∈* Z define

(3.6) 
$$H_j = \psi_{2\nu-1}(h_j, n_{j+1}, h_{j+1}, n_{j+2}, \dots, h_{j+\nu-1}).$$

Thus *H<sup>j</sup>* does not depend on *n<sup>j</sup>* . Note that *H<sup>j</sup> >* 0 for each *j ∈* Z. Note also that *{Hj}* is *ν*-periodic. We assert

$$\widetilde{F}_{\tau(j)} = 2^{n_{j+1}} H_{j+1} \quad (j \in \mathbb{Z}).$$

By shift, it is enough to verify (3.7) for *j* = 0. Also by shift, we can assume that *τ* (0) = 0. Then *τ* (*j*) equals *n*<sup>1</sup> + *. . .* + *n<sup>j</sup>* (1 *≤ j ≤ ν*). In (3.1) only those terms can survive which are placed at *l* + 1 = *τ* (*j*). Hence

$$\widetilde{F}_{\tau(0)} = 2\sum_{j=1}^{\nu} 3^{n-\tau(j)} 2^{h_1 + \dots + h_{j-1} + \tau(j) - 1} \{2^{h_j} - 1\}.$$

In the last formula we take the 2-exponent *n*<sup>1</sup> *−* 1 outside the sum. After some rearrangement, the remaining sum is easily identified as *H*1.

Conversely, let *{hj}j∈*Z, *{nj}j∈*<sup>Z</sup> be any periodic sequences consisting of positive integers. Let *ν* be the smallest common period of both sequences. Define *h*, *k*, *n* by (3.3) and (3.4). Let *H<sup>j</sup>* be given by (3.6). Up to shift, *{ki}* is uniquely determined by both sequences, i.e. by *{h*0*, n*1*, h*1*, n*2*, . . .}*. Also *n* is the smallest period of *{ki}*. Because of (2.8), (3.2) and (3.7), we can reformulate Lemma 2.1.

Lemma 3.1. *Let M* = 2*<sup>k</sup> −* 3 *<sup>n</sup>. Then either M* - *H<sup>j</sup>* (1 *≤ j ≤ ν*) *or M | H<sup>j</sup>* (1 *≤ j ≤ ν*)*. The latter case corresponds to a Collatz cycle with |Γ|* = *n and δ*(*Γ*) = *ν.*

**4. Minimum of the** *H***-sequence.** In this section we prove Theorem 1.1 assuming the truth of Lemma 5.1, which will be stated and proved in Section 5. Consider a pair *{hj}j∈*Z, *{nj}j∈*<sup>Z</sup> of periodic sequences consisting of positive integers. Define *ν*, *h*, *k*, *n* as described in the preceding section. By Lemma 3.1, since each *H<sup>j</sup> >* 0, the two sequences cannot generate a Collatz cycle if

(4.1) 
$$\min_{0 \le j \le \nu - 1} H_j < |M| = |2^k - 3^n|.$$

To prove Theorem 1.1, it is enough, by Lemma 2.2 and Remark 2.3, to show (4.1) holds for all sufficiently large *n*, assuming that *ν <* 2 log *n*.

First we consider the left hand side of (4.1). Let *θ* = log<sup>2</sup> 3 and *θ*<sup>1</sup> = *θ−*1. Note that *θ*<sup>1</sup> *>* 0. In order to estimate *H<sup>j</sup>* , we replace the bracket inside (3.5) by 2*<sup>h</sup>j*+*<sup>l</sup>* . Because of periodicity, an easy rearrangement yields

$$3^{-n}H_j < \sum_{l=0}^{\nu-1} 2^{-n_j + S_{j,l}} \quad (j \in \mathbb{Z}),$$

where

$$S_{j,l} = \sum_{i=0}^{l} (h_{j+i} - \theta_1 n_{j+i}) \quad (l \ge 0).$$

As a functional of both sequences define

$$E = \min_{0 \le j \le \nu - 1} \{ -n_j + \max_{0 \le l \le \nu - 1} S_{j,l} \}.$$

By an elementary estimation,

$$\min_{j} 3^{-n} H_j < \nu 2^E.$$

We claim that

$$(4.2) E \le \max(0, \Delta) - A_{\nu} n,$$

where

$$A_{\nu} = \theta_1/(\theta^{\nu} - 1), \quad \Delta = h - \theta_1 n = k - \theta n.$$

But (4.2) is a consequence of Lemma 5.1 below, applied with *x<sup>j</sup>* = *θ*1*n<sup>j</sup>* , *y<sup>j</sup>* = *h<sup>j</sup>* , *α* = 1*/θ*1. Hence we obtain

$$\min_{j} 3^{-n} H_{j} < \nu 2^{\max(0,\Delta) - A_{\nu} n}.$$

Let *γ* = 1 *−* 2 log *θ* = 0*.*0788 *. . .* If we assume that *ν <* 2 log *n*, then

$$(\theta^{\nu} - 1)^{-1} n > \theta^{-\nu} n = n^{1-\nu \log \theta / \log n} > n^{\gamma},$$

and it follows that

(4.3) 
$$\min_{j} 3^{-n} H_{j} < \log n \cdot 2^{1 + \max(0, \Delta) - \theta_{1} n^{\gamma}}.$$

We now consider the right hand side of (4.1). By elementary analysis we get

$$3^{-n}|M| = |2^{\Delta} - 1| \ge \min(|\Delta|, 1)2^{\max(0, \Delta) - 1}.$$

Note that we have *n ≥* 1 and *k* = *h* + *n ≥* 2. By definition, *|∆| <* 1 if *k > θn −* 1 and *k < θn* + 1, otherwise *|∆| ≥* 1. A result of A. Baker and N. Feldman (see Theorem 3.1 in [1]) implies the existence of an effectively computable constant *C*<sup>0</sup> *>* 0 such that

$$|\Delta| > |k \log 2 - n \log 3| > {\max(k, n)}^{-C_0} \quad (k \ge 2, n \ge 1).$$

Since *θn* + 1 *> n*,

$$|\Delta| > \{\theta n + 1\}^{-C_0},$$

and therefore

(4.4) 
$$3^{-n}|M| > \{\theta n + 1\}^{-C_0} 2^{\max(0,\Delta)-1}.$$

If *n* is large enough, the right side of (4.3) is smaller than the right side of (4.4), which gives (4.1).

Remark 4.1. We briefly sketch the extension of Theorem 1.1 to the 3*x*+*d* mapping, where *d* is a positive integer prime to 2 and 3. Define *T*<sup>1</sup> according to (1.1), where the right hand side is replaced by 3*x* + *d*. Now *k*(*x*) is the multiplicity of 2 in the number 3*x*+*d*. Define a Collatz cycle, descending and *δ*(*Γ*) as in Section 1. After an obvious modification of (2.1), in (2.2) replace *ϕm−*<sup>1</sup> by *dϕm−*1. Note that the definition of *ϕ<sup>m</sup>* is not affected (*m ≥* 0). Hence multiply the right hand side of (2.5) with *d*. If (2.6) is multiplied with *d*, it follows that *F<sup>i</sup>* can be replaced by *dF<sup>i</sup>* in Lemma 2.1. Similarly to the proof of Lemma 2.2, if *{ki}* generates a Collatz cycle, then

$$2^k = \prod_{i=1}^n (3 + d/x_{i-1}) \le (3+d)^n.$$

Hence put *k ≤ C*1*n* in Lemma 2.2, where *C*<sup>1</sup> = log<sup>2</sup> (3+*d*). In Lemma 3.1 put *dH<sup>j</sup>* instead of *H<sup>j</sup>* . Finally multiply the left hand side of (4.1) with *d*. The additional factor *d* causes no harm for the conclusion that the inequality is true if *n* is large enough and *ν <* 2 log *n*.

**5. Upper value of** *E***.** Let there be given an integer *ν ≥* 1 and real numbers *r >* 0, *s >* 0. Let *{xj}j∈*Z, *{yj}j∈*<sup>Z</sup> be *ν*-periodic sequences of non-negative real numbers such that

$$x_1 + \ldots + x_{\nu} = r, \quad y_1 + \ldots + y_{\nu} = s.$$

For each *j ∈* Z and *l ≥* 0 define

$$S_{j,l} = \sum_{i=0}^{l} (y_{j+i} - x_{j+i}).$$

Lemma 5.1. *For any real α >* 0,

$$\min_{0 \le j \le \nu - 1} \{ -\alpha x_j + \max_{0 \le l \le \nu - 1} S_{j,l} \} \le \max(0, s - r) - r/(\beta^{\nu} - 1),$$

*where β* = 1 + 1*/α.*

P r o o f. (a) *Reduction to the case r* = *s*. If *r 6*= *s*, put *y*e*<sup>j</sup>* = *ryj/s*. Then *s*e = *r* and

$$S_{j,l} = \sum_{i=0}^{l} (y_{j+i} - \widetilde{y}_{j+i}) + \sum_{i=0}^{l} (\widetilde{y}_{j+i} - x_{j+i}) = \frac{s-r}{s} \sum_{i=0}^{l} y_{j+i} + \widetilde{S}_{j,l}.$$

Hence

$$\max_{0 \le l \le \nu - 1} S_{j,l} \le \max(0, s - r) + \max_{0 \le l \le \nu - 1} \widetilde{S}_{j,l}.$$

Thus we have to prove the assertion for the case *r* = *s*.

(b) *Elimination of {yj}*. We suppose *r* = *s*. Then *{S*0*,l}l≥*<sup>0</sup> is *ν*-periodic. By a simple shift, we can assume

$$S_{0,\nu-1} = \max_{l \ge 0} S_{0,l} = 0.$$

If 1 *≤ j ≤ ν −* 1, then

$$\max_{0 \le l \le \nu - 1} S_{j,l} = \sum_{i=j}^{\nu - 1} (y_i - x_i) = \sum_{i=0}^{j-1} (x_i - y_i) \le \sum_{i=0}^{j-1} x_i.$$

Note that the last inequality is sharp if *y<sup>j</sup>* = 0 (0 *≤ j ≤ ν −*2) and *yν−*<sup>1</sup> = *r*. Now we have to estimate the minimum of

$$(5.1) \quad -\alpha x_0, -\alpha x_1 + x_0, -\alpha x_2 + x_0 + x_1, \dots, -\alpha x_{\nu-1} + x_0 + \dots + x_{\nu-2}.$$

(c) *Linear optimization*. Consider *x* = (*x*0*, . . . , xν−*1) as a vector in R *ν* . Define linear functionals *L*0*, . . . , Lν−*<sup>1</sup> according to (5.1). Let *f*(*x*) be the minimum of *L*0*x, . . . , Lν−*1*x*. Let *B* be the affine subspace *x*0+*. . .*+*xν−*<sup>1</sup> = *r*. We assert

(5.2) 
$$\sup_{x \in B} f(x) = -r/(\beta^{\nu} - 1).$$

In order to prove (5.2), consider the vector

$$b = r(\beta - 1)(\beta^{\nu} - 1)^{-1}(\beta^{0}, \beta^{1}, \dots, \beta^{\nu - 1}).$$

Plainly *b ∈ B*. An easy computation shows

$$(5.3) L_0 b = L_1 b = \dots = L_{\nu-1} b.$$

Next, *f*(*b*) equals the right hand side of (5.2). Let *U* be the linear subspace where the sum of coordinates equals zero. If *x ∈ B*, then *x* = *b* + *u* (*u ∈ U*). By (5.3),

$$f(x) = f(b) + \min_{j} L_{j}u = f(b) + f(u) \quad (x \in B).$$

We have to show *f*(*u*) *≤* 0. Assume the contrary, that is, each number *L*0*u, . . . , Lν−*1*u* is positive. Since *L*0*u >* 0, we get *u*<sup>0</sup> *<* 0. Since *u*<sup>0</sup> *<* 0 and *L*1*u >* 0, we get *u*<sup>1</sup> *<* 0. Repeating the argument, each *u<sup>j</sup>* is negative, which contradicts *u ∈ U*.

**Acknowledgements.** We thank the referee for useful hints and improvements.

## **References**

- [1] A. B a k e r, *Transcendental Number Theory*, Cambridge Univ. Press, 1975.
- [2] E. G. B el a g a and M. Mi g n o t t e, *Embedding the* 3*x* + 1 *conjecture in a* 3*x* + *d context*, Experiment. Math. 7 (1998), 145–152.
- [3] L. H al b ei s e n and N. H u n g e r b ¨u hl e r, *Optimal bounds for the length of rational Collatz cycles*, Acta Arith. 78 (1997), 227–239.
- [4] J. C. L a g a ri a s, *The* 3*x* + 1 *problem and its generalizations*, Amer. Math. Monthly 92 (1985), 3–23.
- [5] —, *The set of rational cycles for the* 3*x* + 1 *problem*, Acta Arith. 56 (1990), 33–53.
- [6] R. P. S t ei n e r, *A theorem on the Syracuse Problem*, in: Proc. 7th Manitoba Conf. on Numerical Mathematics, 1977, Winnipeg, 1978, 553–559.
- [7] G. J. Wi r s c hi n g, *The Dynamical System Generated by the* 3*n*+1 *Function*, Lecture Notes in Math. 1681, Springer, Berlin, 1998.

Helblingstr. 21

D-70565 Stuttgart, Germany

E-mail: thomas.brox@daimlerchrysler.com

*Received on 12.2.1999 and in revised form on 15.9.1999* (3554)