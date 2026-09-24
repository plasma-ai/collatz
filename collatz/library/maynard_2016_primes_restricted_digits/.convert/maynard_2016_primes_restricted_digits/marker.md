#### PRIMES WITH RESTRICTED DIGITS

#### JAMES MAYNARD

ABSTRACT. Let  $a_0 \in \{0, ..., 9\}$ . We show there are infinitely many prime numbers which do not have the digit  $a_0$  in their decimal expansion.

The proof is an application of the Hardy-Littlewood circle method to a binary problem, and rests on obtaining suitable 'Type I' and 'Type II' arithmetic information for use in Harman's sieve to control the minor arcs. This is obtained by decorrelating Diophantine conditions which dictate when the Fourier transform of the primes is large from digital conditions which dictate when the Fourier transform of numbers with restricted digits is large. These estimates rely on a combination of the geometry of numbers, the large sieve and moment estimates obtained by comparison with a Markov process.

#### 1. Introduction

Let  $a_0 \in \{0, \dots, 9\}$  and let

$$\mathcal{A}_1 = \left\{ \sum_{0 \le i \le k} n_i 10^i : n_i \in \{0, \dots, 9\} \setminus \{a_0\}, \ k \ge 0 \right\}$$

be the set of numbers which have no digit equal to  $a_0$  in their decimal expansion. The number of elements of  $\mathcal{A}_1$  which are less than x is  $O(x^{1-c})$ , where  $c = \log (10/9)/\log 10 \approx 0.046 > 0$ . In particular,  $\mathcal{A}_1$  is a sparse subset of the natural numbers. A set being sparse in this way presents several analytic difficulties if one tries to answer arithmetic questions such as whether the set contains infinitely many primes. Typically we can only show that sparse sets contain infinitely many primes when the set in question possesses some additional multiplicative structure.

The set  $\mathcal{A}_1$  has unusually nice structure in that its Fourier transform has a convenient explicit analytic description, and is often unusually small in size. There has been much previous work [1, 2, 4, 5, 6, 11, 13] studying  $\mathcal{A}_1$  and related sets by exploiting this Fourier structure. In particular the work of Dartyge and Mauduit [7, 8] shows the existence of infinitely many integers in  $\mathcal{A}_1$  with at most 2 prime factors, this result relying on the fact that  $\mathcal{A}_1$  is well-distributed in arithmetic progressions [7, 12, 16]. We also mention the related work of Mauduit and Rivat [17] who showed the sum of digits of primes is well-distributed, and the work of Bourgain [3] which showed the existence of primes in the sparse set created by prescribing a positive proportion of the binary digits.

We show that there are infinitely many primes in  $A_1$ . Our proof is based on a combination of the circle method, Harman's sieve, the method of bilinear sums, the large sieve, the geometry of numbers and a comparison with a Markov process. In particular, we make key use of the Fourier structure of  $A_1$ , in the same spirit as

1

the aforementioned works. Somewhat surprisingly, the Fourier structure allows us to successfully apply the circle method to a binary problem.

<span id="page-1-0"></span>Theorem 1.1. Let X ≥ 4 and A = { P 0≤i≤k ni10<sup>i</sup> < X : n<sup>i</sup> ∈ {0, . . . , 9}\{a0}, k ≥ 0} be the set of numbers less than X with no digit in their decimal expansion equal to a0. Then we have

$$\#\{p \in \mathcal{A}\} \simeq \frac{\#\mathcal{A}}{\log X} \simeq \frac{X^{\log 9/\log 10}}{\log X}.$$

Here, and throughout the paper, f ≍ g means that there are absolute constants c1, c<sup>2</sup> > 0 such that c1f < g < c2f.

Thus there are infinitely many primes with no digit a<sup>0</sup> when written in base 10. Since #A/Xlog 9/ log 10 oscillates as X → ∞, we cannot expect an asymptotic formula of the form (c + o(1))Xlog 9/ log 10/ log X. Nonetheless, we expect that

<span id="page-1-2"></span>
$$\#\{p \in \mathcal{A}\} = (\kappa_{\mathcal{A}} + o(1)) \frac{\#\mathcal{A}}{\log X},$$

where

(1.1) 
$$\kappa_{\mathcal{A}} = \begin{cases} \frac{10(\phi(10)-1)}{9\phi(10)}, & \text{if } (10, a_0) = 1, \\ \frac{10}{9}, & \text{otherwise.} \end{cases}$$

Indeed, there are (φ(10)κA/10 + o(1))#A elements of A which are coprime to 10, and (1+o(1))X/ log X primes less than X which are coprime to 10, and (φ(10)/10+ o(1))X integers less than X coprime to 10. Thus if the properties 'being in A' and 'being prime' where independent for integers n < X coprime to 10, we would expect (κ<sup>A</sup> +o(1))#A/ log X primes in A. Theorem [1.1](#page-1-0) shows this heuristic guess is within a constant factor of the truth, and we would be able to establish such an asymptotic formula if we had stronger 'Type II' information.

One can consider the same problem in bases other than 10, and with more than one excluded digit. The set of numbers less than X missing s digits in base q has ≍ X<sup>c</sup> elements, where c = log(q − s)/ log q. For fixed s, the density becomes larger as q increases, and so the problem becomes easier. Our methods are not powerful enough to show the existence of infinitely many primes with two digits not appearing in their decimal expansion, but they can show that there are infinitely many primes with s digits excluded in base q provided q is large enough in terms of s. Moreover, if the set of excluded digits possesses some additional structure this can apply to very thin sets formed in this way.

<span id="page-1-1"></span>Theorem 1.2. Let q be sufficiently large, and let X ≥ q.

For any choice of B ⊆ {0, . . . , q − 1} with #B = s ≤ q <sup>23</sup>/80, let

$$\mathcal{A}' = \left\{ \sum_{0 \le i \le k} n_i q^i < X : n_i \in \{0, \dots, q-1\} \backslash \mathcal{B}, \ k \ge 0 \right\}$$

be the set of integers less than X with no digit in base q in the set B. Then we have

$$\#\{p \in \mathcal{A}'\} \simeq \frac{X^{\log(q-s)/\log q}}{\log X}.$$

In the special case when B = {0, . . . , s − 1} or B = {q − s, . . . , q − 1}, this holds in the wider range 0 ≤ s ≤ q − q 57/80 .

The final case of Theorem [1.2](#page-1-1) when B = {0, . . . , s − 1} and s ≈ q − q <sup>57</sup>/<sup>80</sup> shows the existence many primes in a set of integers A′ with #A′ ≈ X57/<sup>80</sup> = X0.7125, a rather thin set. The exponent here can be improved slightly with more effort.

The estimates in Theorem [1.2](#page-1-1) can be improved to asymptotic formulae if we restrict s slightly further. For general B with s = #B ≤ q <sup>1</sup>/4−<sup>δ</sup> and any q sufficiently large in terms of δ > 0 we obtain

$$\#\{p \in \mathcal{A}'\} = (\kappa_{\mathcal{B}} + o(1)) \frac{\#\mathcal{A}}{\log X},$$

where, if B contains exactly t elements coprime to q, we have

$$\kappa_{\mathcal{B}} = \frac{q(\phi(q) - t)}{\phi(q)(q - s)}.$$

In the case of just one excluded digit, we can obtain this asymptotic formula for q ≥ 12. In the case of B = {0, . . . , s − 1}, we obtain the above asymptotic formula provided s ≤ q − q 3/4+δ .

We expect several of the techniques introduced in this paper might be useful more generally in other digit-related questions about arithmetic sequences. Our general approach to counting primes in A and our analysis of the minor arc contribution might also be of independent interest, with potential application to other questions on primes involving sets whose Fourier transform is unrelated to Diophantine properties of the argument.

# 2. Outline

<span id="page-2-0"></span>Our argument is fundamentally based on an application of the circle method. Clearly for the purposes of Theorem [1.1](#page-1-0) we can restrict X to a power of 10 for convenience. The number of primes in A is the number of solutions of the binary equation p − a = 0 over primes p and integers a ∈ A, and so is given by

$$\#\{p \in \mathcal{A}\} = \frac{1}{X} \sum_{0 \le a < X} S_{\mathcal{A}}\left(\frac{a}{X}\right) S_{\mathbb{P}}\left(\frac{-a}{X}\right),$$

where

$$S_{\mathcal{A}}(\theta) = \sum_{a \in \mathcal{A}} e(a\theta),$$
  
$$S_{\mathbb{P}}(\theta) = \sum_{p < X} e(p\theta).$$

We then separate the contribution from the a in the 'major arcs' which give our expected main term for #{p ∈ A}, and the a in the 'minor arcs' which we bound for an error term.

The reader might be (justifiably) somewhat surprised by this, since it is well known that the circle method typically cannot be applied to binary problems. Indeed, one cannot generally hope for bounds better than 'square-root cancellation'

$$S_{\mathbb{P}}(\theta) \ll X^{1/2},$$
  
 $S_{\mathcal{A}}(\theta) \ll \#\mathcal{A}^{1/2},$ 

for 'generic'  $\theta \in [0,1]$ . Thus if one cannot exploit cancellation amongst the different terms in the minor arcs, we would expect that the  $\gg X$  different 'generic' a in the sum above would contribute an error term which we can only bound as  $O(X^{1/2} \# \mathcal{A}^{1/2})$ , and this would dominate the expected main term.

It turns out that the Fourier transform  $S_{\mathcal{A}}(\theta)$  has some somewhat remarkable features which cause it to typically have *better* than square-root cancellation. (A closely related phenomenon is present and crucial in the work of Mauduit and Rivat [17] and Bourgain [3].) Indeed, we establish the  $\ell^1$  bound

(2.1) 
$$\sum_{0 \le a \le X} \left| S_{\mathcal{A}} \left( \frac{a}{X} \right) \right| \ll \# \mathcal{A} X^{0.36}.$$

which shows that for 'generic' a we have  $S_{\mathcal{A}}(a/X) \ll \#\mathcal{A}/X^{0.64} \ll X^{0.32}$ . This gives us a (small) amount of room for a possible successful application of the circle method, since now we might hope the 'generic' a would contribute a total  $O(X^{0.82})$  if the bound  $S_{\mathbb{P}}(a/X) \ll X^{1/2+\epsilon}$  held for all a in the minor arcs, and this  $O(X^{0.82})$  error term is now smaller than the expected main term of size  $\#\mathcal{A}^{1+o(1)}$ .

We actually get good asymptotic control over all moments (including fractional ones) of  $S_{\mathcal{A}}(a/X)$  rather than just the first. By making a suitable approximation to  $S_{\mathcal{A}}(\theta)$ , we can re-interpret moments of this approximation as the average probability of restricted paths in a Markov process, and obtain asymptotic estimates via a finite eigenvalue computation.

By combining an  $\ell^2$  bound for  $S_{\mathbb{P}}(a/X)$  with an  $\ell^{1.526}$  bound for  $S_{\mathcal{A}}(a/X)$ , we are able to show that it is indeed the case that 'generic' a < X make a negligible contribution, and that we may restrict ourselves to  $a \in \mathcal{E}$ , some set of size  $O(X^{0.36})$ .

We expect that  $S_{\mathbb{P}}(\theta)$  is large only when  $\theta$  is close to a rational with small denominator, and  $S_{\mathcal{A}}(\theta)$  is large when  $\theta$  has a decimal expansion containing many 0's or 9's. Thus we expect the product to be large only when both of these conditions hold, which is essentially when  $\theta$  is well approximated by a rational whose denominator is a small power of 10.

By obtaining suitable estimates for  $\mathcal{A}$  in arithmetic progressions via the large sieve, one can verify that amongst all a in the major arcs  $\mathcal{M}$  where a/X is well-approximated by a rational of small denominator we obtain our expected main term, and this comes from when a/X is well-approximated by a rational with denominator 10.

Thus we are left to show when  $a \in \mathcal{E}$  and a/X is not close to a rational with small denominator, the product  $S_{\mathcal{A}}(a/X)S_{\mathbb{P}}(-a/X)$  is small on average. By using an expansion of the indicator function of the primes as a sum of bilinear terms (similar to Vaughan's identity), we are led to bound expressions such as

<span id="page-3-0"></span>(2.2) 
$$\sum_{a_1,a_2 \in \mathcal{E} \setminus \mathcal{M}} \left| S_{\mathcal{A}} \left( \frac{a_1}{X} \right) S_{\mathcal{A}} \left( \frac{a_1}{X} \right) \right| \sum_{n_1,n_2 \leq N} \min \left( \frac{X}{N}, \left\| \frac{a_1 n_1 - a_2 n_2}{X} \right\|^{-1} \right),$$

which is a weighted and averaged form of the typical expressions one encounters when obtaining a  $\ell^{\infty}$  bound for exponential sums over primes. Here  $\|\cdot\|$  is the distance to the nearest integer.

The double sum over  $n_1, n_2$  in (2.2) is of size  $O(N^2)$  for 'typical' pairs  $(a_1, a_2)$ , and if it is noticeably larger than this then  $a_1$  and  $a_2$  must share some Diophantine structure. We find that the pair  $(a_1, a_2)$  must lie close to the projection from  $\mathbb{Z}^3$  to  $\mathbb{Z}^2$  of some low height plane or low height line if this quantity is large, where the arithmetic height of the line or plane is bounded in terms of the size of the double sum. (For example, the diagonal terms  $a_1 = a_2$  give a large contribution and lie on a low height line, and  $a_1, a_2$  which are both small give a large contribution and lie in a low height plane.)

This restricts the number and nature of pairs  $(a_1, a_2)$  which can give a large contribution. Since we expect the size of  $S_A(a_1/X)S_A(a_2/X)$  to be determined by digital rather than Diophantine conditions on  $a_1, a_2$ , we expect to have a smaller total contribution when restricted to these sets. By using the explicit description of such pairs  $(a_1, a_2)$  we succeed in obtaining such a superior bound on the sum over these pairs. It is vital here that we are restricted to  $a_1, a_2$  lying in the small set  $\mathcal{E}$  (for points on a line) and outside of the set  $\mathcal{M}$  of major arcs (for points in a lattice).

This ultimately allows us to get suitable bounds for (2.2) provided  $N \in [X^{0.36}, X^{0.425}]$ . If this 'Type II range' were larger, we would be able to express the indicator function of the primes as a combination of such bilinear expressions and easily controlled terms. We would then obtain an asymptotic estimate for  $\#\{p \in \mathcal{A}\}$ . Unfortunately our range is not large enough to do this. Instead we work with a minorant for the indicator function of the primes throughout our argument, which is chosen such that it is essentially a combination of bilinear expressions which do fall into this range. It is this feature which means we obtain a lower bound rather than an asymptotic estimate for the number of primes in  $\mathcal{A}$ .

Such a minorant is constructed via Harman's sieve, and, since it is essentially a combination of Type II terms and easily handled terms, we can obtain an asymptotic formula for elements of  $\mathcal{A}$  weighed by it. This gives a lower bound

$$\#\{p \in \mathcal{A}\} \ge (c + o(1)) \frac{\#\mathcal{A}}{\log X}$$

for some constant c. We use numerical integration to verify that we (just) have c > 0, and so we obtain our asymptotic lower bound for  $\#\{p \in A\}$ . The upper bound is a simple sieve estimate.

**Remark.** For the method used to prove Theorem 1.1, strong assumptions such as the Generalized Riemann Hypothesis appear to be only of limited benefit. In particular, even under GRH one only gets pointwise bounds of the strength  $S_{\mathbb{P}}(\theta) \ll X^{3/4+o(1)}$  for 'generic'  $\theta$ , which is not strong enough to give a non-trivial minor arc bound on its own. The assumption of GRH and the above pointwise bound is sufficient to deal with the entire minor arc contribution in the regime where we obtain asymptotic formulae (i.e. when the base is sufficiently large).

#### 3. NOTATION

We use the asymptotic notation  $\ll, \gg$ ,  $O(\cdot)$ ,  $o(\cdot)$  throughout, denoting a dependence of the implied constant on a parameter t by a subscript. As mentioned earlier,

we use  $f \asymp g$  to denote that both  $f \ll g$  and  $g \ll f$  hold. Throughout the paper  $\epsilon$  will denote a single fixed positive constant which is sufficiently small;  $\epsilon = 10^{-100}$  would probably suffice. In particular, any implied constants may depend on  $\epsilon$ . We will assume that X is always a suitably large integral power of 10 throughout. We will exclusively use the letter p to denote a prime number, without always making this restriction explicit.

We will use the nonstandard notation that  $n \sim X$  to mean that n lies in the interval (X/10, X] throughout the paper.

Several variables will be assumed to be non-negative integers, without directly specifying this. Thus sums such as  $\sum_{n < X}$  will be assumed to be over integers n with  $0 \le n < X$ , for example. The usage should be clear from the context.

It will be convenient to normalize the Fourier transform of A, and to be able to view it at different scales. With this in mind, we define

<span id="page-5-0"></span>(3.1) 
$$F_Y(\theta) = Y^{-\log 9/\log 10} \Big| \sum_{n \leq Y} \mathbf{1}_{\mathcal{A}_1}(n) e(n\theta) \Big|.$$

Whenever we encounter the function  $F_Y$  we assume that Y is a positive integral power of 10. (Or that they are powers of q in Section 16.) We use  $\|\cdot\|$  to denote the distance to the nearest integer, and  $\|\cdot\|_2$  to denote the standard Euclidean norm. We use  $\mathbf{1}_{\mathcal{A}_1}$  for the indicator function of the set  $\mathcal{A}_1$  of integers with restricted digits. Here  $e(x) = e^{2\pi i x}$  is the complex exponential function.

We need to make use of various numerical estimates throughout the paper, some of which succeed only by a small margin. We have endeavored to avoid too many explicit calculations and we encourage the reader to not pay too much attention to the numerical constants appearing on a first reading.

### 4. Structure of the paper

In Section 6, we use a sieve decomposition to reduce the proof of Theorem 1.1 to the proof of Proposition 6.1 and Proposition 6.2, which are asymptotic estimates for particular types of terms arising from sieve decompositions. These propositions are established in Section 7.

In Section 7, we use sieve theory to reduce the proof of Proposition 6.1 and Proposition 6.2 to the proof of Proposition 7.1 and Proposition 7.2, which are our 'Type I' and 'Type II' estimates. These will be established in Section 8 and Section 9 respectively.

In Section 8 we use a large sieve argument to reduce the proof of our Type I estimate Proposition 7.1 to that of Lemma 8.1 and Lemma 8.2, which are Fourier  $\ell^{\infty}$  and  $\ell^{1}$  bounds. These will be established in Section 10.

In Section 9 we use the circle method and geometric decompositions to reduce the proof of our Type II estimate Proposition 7.2 to that of Proposition 9.1, Proposition 9.2 and Proposition 9.3, which are our estimates for the 'major arcs', the 'generic minor arcs' and the 'exceptional minor arcs'. These will be established in Sections 11, 12 and 13 respectively.

In Section [10](#page-32-0) we establish various Fourier estimates. In particular we establish Lemma [8.1](#page-24-1) and Lemma [8.2,](#page-25-0) as well as several auxiliary lemmas which will be used in later sections.

In Section [11](#page-45-0) use results on primes in arithmetic progressions to establish our major arc estimate Proposition [9.1,](#page-27-0) making use of the estimates of Section [10.](#page-32-0)

In Section [12](#page-47-0) we use Fourier moment bounds from Section [10](#page-32-0) to establish our generic minor arc estimate Proposition [9.2.](#page-27-1)

In Section [13](#page-49-0) we use the geometry of numbers to reduce the proof of the exceptional minor arc estimate Proposition [9.3](#page-27-2) to the proof of Proposition [13.3](#page-52-0) and Proposition [13.4,](#page-52-1) which are estimates from frequencies constrained to lie in low height lattices or low height lines. These will be established in Section [14](#page-54-0) and Section [15.](#page-62-0)

In Section [14](#page-54-0) we establish our estimate for low height lattices Proposition [13.3,](#page-52-0) using the estimates of Section [10.](#page-32-0)

In Section [15](#page-62-0) we establish our estimate for low height lines Proposition [13.4](#page-52-1) , using the geometric counting estimates and the results of Section [10.](#page-32-0) This completes the proof of Theorem [1.1.](#page-1-0)

In Section [16,](#page-67-0) we sketch the modifications in the argument required to establish Theorem [1.2.](#page-1-1)

In particular, the dependency graph between the main statements in the proof of Theorem [1.1](#page-1-0) is as follows:

# 5. Basic estimates

We will make frequent use of some well-known facts in analytic number theory without extra comment. In particular, we make use of the Prime Number Theorem in short intervals and arithmetic progressions with error term (see [\[10,](#page-69-13) Chapter 22], for example). This states that for any A > 0 we have

<span id="page-6-0"></span>(5.1) 
$$\sum_{\substack{Y \le n \le Y + \Delta Y \\ n \equiv a \pmod{q}}} \Lambda(n) = \frac{\Delta Y}{\phi(q)} + O_A\left(\frac{Y}{(\log Y)^A}\right)$$

provided  $\Delta \ge (\log Y)^{-A}$  and  $q \le (\log Y)^A$  and  $\gcd(a, q) = 1$ .

We recall the following sieve estimate (see, for example, [18, Theorem 7.11]): For  $u > 1 + 1/(\log Y)^{1/2}$ 

(5.2) 
$$\#\{n < Y : p|n \Rightarrow p \ge Y^{1/u}\} = (\omega(u) + o_u(1)) \frac{uY}{\log Y},$$

where  $\omega(u)$  is the Buchstab function defined by the delay-differential equation

<span id="page-7-1"></span>
$$\omega(u) = 1/u, \qquad 1 \le u \le 2,$$
  
$$\omega'(u) = \omega(u-1) - \omega(u), \qquad u > 2.$$

We recall some results from the geometry of numbers and Minkowski's theory of successive minima (see, for example, [9, Page 110]). A *lattice* in  $\mathbb{R}^k$  is a discrete subgroup of the additive group  $\mathbb{R}^k$ . For any lattice  $\Lambda$  there is a Minkowski-reduced basis  $\{\mathbf{v}_1, \ldots, \mathbf{v}_r\}$  of linearly independent vectors in  $\mathbb{R}^k$  such that

$$\Lambda = \mathbf{v}_1 \mathbb{Z} + \cdots + \mathbf{v}_r \mathbb{Z},$$

and for any  $x_1, \ldots, x_r \in \mathbb{R}$  we have

$$||x_1\mathbf{v}_1 + \dots + x_r\mathbf{v}_r||_2 \asymp \sum_{i=1}^r ||x_i\mathbf{v}_i||_2,$$

and with  $\|\mathbf{v}_1\|_2 \cdots \|\mathbf{v}_r\|_2 \approx \det(\Lambda)$ , where these implied constants depend only on the ambient dimension k. Here  $\det(\Lambda)$  is the r-dimensional volume of the fundamental parallelepiped, given by

$$\left\{ \sum_{i=1}^{r} x_i \mathbf{v}_i : x_1, \dots, x_r \in [0, 1] \right\}.$$

<span id="page-7-0"></span>We say r is the rank of the lattice. We see the properties of the Minkowski-reduced basis above indicate that each generating vector  $\mathbf{v}_i$  has a positive proportion of its length in a direction orthogonal to all the other basis vectors.

### 6. Sieve Decomposition and proof of Theorem 1.1

First, we prove Theorem 1.1 assuming two key propositions, given below. This reduces the problem to establishing Proposition 6.1 and Proposition 6.2 which we do over the remaining sections.

As remarked in Section 2, it suffices to consider X as a power of 10. If  $X = 10^k$  we will think of all elements of  $\mathcal{A}$  as having k digits, none of which is equal to  $a_0$ . This is equivalent to slightly changing the definition of  $\mathcal{A}$  in the case when  $a_0 = 0$  (since it restricts  $\mathcal{A}$  to (X/10, X]), but by considering  $X, X/10, X/100, \ldots$  we see that we can easily recover Theorem 1.1 for the original set  $\mathcal{A}$  from this situation.

We will make a decomposition of  $\#\{p \in A\}$  into various terms following Harman's sieve (see [15] for more details). Each of these terms can then be asymptotically estimated by Proposition 6.1 or Proposition 6.2 (given below), or can be trivially bounded below by 0. To keep track of the terms in this decomposition we apply the same decomposition to the set

$$\mathcal{B} = \{ 0 \le n < X \}$$

by considering a weighted sequence  $w_n$ .

Let  $w_n$  be weights supported on non-negative integers n < X given by

<span id="page-8-3"></span>(6.1) 
$$w_n = \mathbf{1}_{\mathcal{A}}(n) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} = \mathbf{1}_{\mathcal{A}}(n) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \ge - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X}.$$

(We recall that  $\mathbf{1}_{\mathcal{A}}$  is the indicator function of  $\mathcal{A}$ , and  $\kappa_{\mathcal{A}}$  is the constant given by (1.1).) For a set  $\mathcal{C}$  we define

<span id="page-8-4"></span>
$$C_d = \{c : cd \in \mathcal{C}\},\$$
  
$$S(\mathcal{C}, z) = \#\{c \in \mathcal{C} : p|c \Rightarrow p > z\}.$$

Given an integer d > 0 and a real number z > 0, let

(6.2) 
$$S_d(z) = \sum_{\substack{n < X/d \\ p \mid n \Rightarrow p > z}} w_{nd} = S(\mathcal{A}_d, z) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} S(\mathcal{B}_d, z).$$

We expect that  $S_d(z)$  is typically small for a wide range of d and z. The following two propositions show that this is the case for certain d, z.

<span id="page-8-0"></span>**Proposition 6.1** (Sieve asymptotic terms). Fix an integer  $\ell \geq 0$ . Let  $\theta_1 = 9/25 + 2\epsilon$  and  $\theta_2 = 17/40 - 2\epsilon$ . Let  $\mathcal{L}$  be a set of O(1) affine linear functions  $L : \mathbb{R}^{\ell} \to \mathbb{R}$ . Then we have

$$\sum_{\substack{X^{\theta_2-\theta_1} \le p_1 \le \dots \le p_\ell \\ p_1 \dots p_\ell \le X^{1-\theta_1}}}^* S_{p_1 \dots p_\ell}(X^{\theta_2-\theta_1}) = o_{\mathcal{L}}\left(\frac{\#\mathcal{A}}{\log X}\right),$$

where  $\sum^*$  indicates the summation is restricted by the conditions

$$L\left(\frac{\log p_1}{\log X}, \dots, \frac{\log p_\ell}{\log X}\right) \ge 0$$

for all  $L \in \mathcal{L}$ .

Proposition 6.1 includes the case  $\ell = 0$ , where we interpret the statement as

(6.3) 
$$S_1(X^{\theta_2 - \theta_1}) = o\left(\frac{\#\mathcal{A}}{\log X}\right).$$

<span id="page-8-1"></span>**Proposition 6.2** (Type II terms). Fix an integer  $\ell \geq 1$ . Let  $\theta_1, \theta_2, \mathcal{L}$  be as in Proposition 6.1, and let  $\mathcal{I} \subseteq \{1, \ldots, \ell\}$  and  $j \in \{1, \ldots, \ell\}$ . Then we have

<span id="page-8-2"></span>
$$\sum_{\substack{X^{\theta_2-\theta_1} \leq p_1 \leq \dots \leq p_\ell \\ X^{\theta_1} \leq \prod_{i \in \mathcal{I}} p_i \leq X^{\theta_2} \\ p_1 \dots p_\ell \leq X/p_i}}^* S_{p_1 \dots p_\ell}(p_j) = o_{\mathcal{L}}\left(\frac{\#\mathcal{A}}{\log X}\right),$$

and

$$\sum_{\substack{X^{\theta_2-\theta_1} \leq p_1 \leq \cdots \leq p_\ell \\ X^{1-\theta_2} \leq \prod_{i \in \mathcal{I}} p_j \leq X^{1-\theta_1} \\ p_1 \cdots p_\ell \leq X/p_j}}^* S_{p_1 \cdots p_\ell}(p_j) = o_{\mathcal{L}}\left(\frac{\#\mathcal{A}}{\log X}\right),$$

where  $\sum^*$  indicates the same restriction of summation to  $L \geq 0$  for all  $L \in \mathcal{L}$  as in Proposition 6.1.

We note that by inclusion-exclusion the same result holds if some of the inequalities L ≥ 0 are replaced by the strict inequality L > 0.

Proof of Theorem [1.1](#page-1-0) assuming Proposition [6.1](#page-8-0) and Proposition [6.2.](#page-8-1) Let θ<sup>1</sup> = 9/25+ 2ǫ and θ<sup>2</sup> = 17/40 − 2ǫ as in Proposition [6.1.](#page-8-0)

We first consider the upper bound for Theorem [1.1,](#page-1-0) which is essentially a standard sieve upper bound. Since θ<sup>2</sup> − θ<sup>1</sup> < 1/2, we have

$$\#\{p \in \mathcal{A}\} = S(\mathcal{A}, X^{1/2}) + O(X^{1/2}) \le S(\mathcal{A}, X^{\theta_2 - \theta_1}) + O(X^{1/2}).$$

Thus, using [\(6.3\)](#page-8-2) and the fact [\(5.2\)](#page-7-1) that there are O(X/ log X) integers in [0, X] with no prime factors smaller than Xθ2−θ<sup>1</sup> , we have

$$\#\{p \in \mathcal{A}\} \leq S(\mathcal{A}, X^{\theta_2 - \theta_1}) + O(X^{1/2})$$

$$= \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{X} S(\mathcal{B}, X^{\theta_2 - \theta_1}) + S_1(X^{\theta_2 - \theta_1}) + O(X^{1/2})$$

$$= \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{X} \#\{n < X : p | n \Rightarrow p > X^{\theta_2 - \theta_1}\} + o\left(\frac{\#\mathcal{A}}{\log X}\right)$$

$$\ll \frac{\#\mathcal{A}}{\log X}.$$

Thus it suffices to establish the lower bound.

To simplify notation, we let z<sup>1</sup> ≤ z<sup>2</sup> ≤ z<sup>3</sup> ≤ z<sup>4</sup> ≤ z<sup>5</sup> ≤ z<sup>6</sup> be given by

$$\begin{align} z_1 &= X^{\theta_2 - \theta_1}, & z_2 &= X^{\theta_1}, & z_3 &= X^{\theta_2}, \ &z_4 &= X^{1/2}, & z_5 &= X^{1-\theta_2}, & z_6 &= X^{1-\theta_1}. \end{array}$$

We have

$$\#\{p \in \mathcal{A}\} = \#\{p \in \mathcal{A} : p > X^{1/2}\} + O(X^{1/2}) = S_1(z_4) + (1 + o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X}.$$

.

Thus we wish to bound S1(z4) from below. By Buchstab's identity (i.e. inclusionexclusion on the least prime factor) we have

$$S_1(z_4) = S_1(z_1) - \sum_{z_1$$

The term S1(z1) is o(#A/ log X) by [\(6.3\)](#page-8-2) from Proposition [6.1.](#page-8-0) We split the sum over p into ranges (z<sup>i</sup> , zi+1], and see that all the terms with p ∈ (z2, z3] are also negligible by Proposition [6.2.](#page-8-1) This gives

$$S_1(z_4) = -\sum_{z_1$$

We wish to replace Sp(p) by Sp(min(p,(X/p) 1/2 )). We note that these are the same when p ≤ X<sup>1</sup>/<sup>3</sup> , but if p > X<sup>1</sup>/<sup>3</sup> then there are additional terms in Sp((X/p) 1/2 ) from primes in the interval ((X/p) 1/2 , p]. For δ = 1/(log X) 1/2 , by the prime number theorem and Proposition 6.1, we have

$$0 \leq \sum_{p < X^{1/2}} \left( S(\mathcal{A}_{p}, \min(p, (X/p)^{1/2})) - S(\mathcal{A}_{p}, p) \right)$$

$$\leq \sum_{p < X^{1/2-\delta}} \sum_{\substack{(X/p)^{1/2} < q \leq p \\ qp \in \mathcal{A}}} 1 + \sum_{\substack{X^{1/2-\delta} \leq p \leq X^{1/2} \\ Qp \in \mathcal{A}}} S(\mathcal{A}_{p}, z_{1})$$

$$\ll \sum_{\substack{a \in \mathcal{A} \\ a < X^{1-\delta}}} 1 + \frac{\#\mathcal{A}}{\log X} \sum_{X^{1/2-\delta} \leq p < X^{1/2}} \frac{1}{p}$$

$$= o\left(\frac{\#\mathcal{A}}{\log X}\right).$$

$$(6.4)$$

<span id="page-10-2"></span>Here, and throughout this section, q is restricted to being a prime number. Similarly, we get corresponding bounds for  $S(\mathcal{B}_p, \min(p, (X/p)^{1/2}))$ , and so we can replace  $S_p(p)$  with  $S_p(\min(p, (X/p)^{1/2}))$  at the cost of a small error.

Using this, and applying Buchstab's identity again, we have

$$S_{1}(z_{4}) = -\sum_{z_{1} 
$$= -\sum_{z_{1} 
$$+ \sum_{\substack{z_{3}$$$$$$

The first two terms above are asymptotically negligible by Proposition 6.1, and so this simplifies to

<span id="page-10-0"></span>(6.5) 
$$S_1(z_4) = \sum_{\substack{z_1 < q \le p \le z_2 \\ q \le (X/p)^{1/2}}} S_{pq}(q) + \sum_{\substack{z_3 < p \le z_4 \\ z_1 \le q \le (X/p)^{1/2}}} S_{pq}(q) + o\left(\frac{\#\mathcal{A}}{\log X}\right).$$

We perform further decompositions to the remaining terms in (6.5). We first concentrate on the first term on the right hand. Splitting the ranges of pq into intervals, and recalling those with a pq in the interval  $[z_2, z_3]$  or  $[z_5, z_6]$  make a negligible contribution by Proposition 6.2, we obtain

$$\sum_{\substack{z_1 < q \le p \le z_2 \\ q \le (X/p)^{1/2}}} S_{pq}(q) = \sum_{\substack{z_1 < q \le p \le z_2 \\ q \le (X/p)^{1/2}}} S_{pq}(q) + \sum_{\substack{z_1 < q \le p \le z_2 \\ q \le (X/p)^{1/2}}} S_{pq}(q)$$

$$+ \sum_{\substack{z_1 < q \le p \le z_2 \\ z_1 \le pq < z_2}} S_{pq}(q) + o\left(\frac{\#\mathcal{A}}{\log X}\right).$$
(6.6)

<span id="page-10-1"></span>Here we have dropped the condition  $q \leq (X/p)^{1/2}$  in the final sum, since this is implied by  $q \leq p$  and  $pq \leq z_2$ . On recalling the definition (6.1) of  $w_n$ , we can lower bound the first term of (6.6) by dropping the non-negative contribution from the

set  $\mathcal{A}$  via  $w_n \geq -\kappa_{\mathcal{A}} \# \mathcal{A}/X$ . By partial summation, and using the estimate (5.2), this gives

$$\sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ q \leq (X/p)^{1/2} \\ z_{6} < pq}} S_{pq}(q) \geq \frac{-\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ q \leq (X/p)^{1/2} \\ z_{6} < pq}} S(\mathcal{B}_{pq}, q)$$

$$\geq \frac{-\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ q \leq (X/p)^{1/2} \\ z_{6} < pq}} \sum_{\substack{n < X/pq \\ P^{-}(n) > q}} 1$$

$$\geq -(\kappa_{\mathcal{A}} + o(1)) \# \mathcal{A} \sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ q \leq (X/p)^{1/2} \\ z_{6} < pq}} \frac{\omega\left(\frac{\log X/pq}{\log q}\right)}{pq \log q} + o\left(\frac{\# \mathcal{A}}{\log X}\right)$$

$$\geq -(1 + o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} \int_{\substack{\theta_{2} - \theta_{1} < v < u < \theta_{1} \\ v < (1 - u)/2 \\ 1 - \theta_{1} < u + v}} \omega\left(\frac{1 - u - v}{v}\right) \frac{du dv}{uv^{2}}.$$
(6.7)

<span id="page-11-2"></span>Here  $\omega(u)$  is Buchstab's function, and  $P^{-}(n)$  denotes the least prime factor of n.

We perform further decompositions to the second term of (6.6), first splitting according to the size of  $q^2p$  compared with  $z_6$ .

<span id="page-11-0"></span>(6.8) 
$$\sum_{\substack{z_1 < q \le p \le z_2 \\ q \le (X/p)^{1/2} \\ z_3 \le pq < z_5}} S_{pq}(q) = \sum_{\substack{z_1 < q \le p \le z_2 \\ z_3 \le pq < z_5 \\ q^2 p < z_6}} S_{pq}(q) + \sum_{\substack{z_1 < q \le p \le z_2 \\ z_3 \le pq < z_5 \\ z_6 \le q^2 p \le X}} S_{pq}(q).$$

For the second term of (6.8) when  $q^2p$  is large, we first separate the contribution from products of three primes. By an essentially identical argument to when we replaced  $S_p(p)$  by  $S_p(\min(p, (X/p)^{1/2}))$  in (6.4), we may replace  $S_{pq}(q)$  by  $S_{pq}(\min(q, (X/pq)^{1/2}))$  at the cost of a negligible error term (since  $pq < z_6$ ). By Buchstab's identity we have (with r restricted to being prime)

$$\sum_{\substack{z_1 < q \le p \le z_2 \\ z_3 \le pq < z_5 \\ z_6 \le q^2 p \le X}} S_{pq}(\min(q, (X/pq)^{1/2})) = \sum_{\substack{z_1 < q \le p \le z_2 \\ z_3 \le pq < z_5 \\ z_6 \le q^2 p \le X}} S_{pq}((X/pq)^{1/2}) + \sum_{\substack{z_1 < q \le p \le z_2 \\ z_3 \le pq < z_5 \\ z_6 \le q^2 p \le X}} S_{pqr}(r).$$

The first term above is counting products of exactly three primes, and for these terms we drop the contribution from  $\mathcal{A}$  for a lower bound. By partial summation and the prime number theorem, this gives

<span id="page-11-1"></span>
$$(6.9) \sum_{\substack{z_1 < q \le p \le z_2 \\ z_3 \le pq < z_5 \\ z_6 \le q^2 p \le X}} S_{pq}((X/pq)^{1/2}) \ge -(1+o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} \iint_{\substack{\theta_2 - \theta_1 < v < u < \theta_1 \\ \theta_2 < u + v < 1 - \theta_2 \\ 1 - \theta_1 < 2v + u < 1}} \frac{dudv}{uv(1-u-v)}.$$

For the terms not coming from products of 3 primes, we split our summation according to the size of qr, noting that this is negligible if  $qr \in [z_2, z_3]$  by Proposition

6.2. For the terms with  $qr \notin [z_2, z_3]$  we just take the trivial lower bound. Thus

$$\sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ z_{3} \leq pq < z_{5} \\ z_{6} \leq q^{2}p \leq X \\ q < r \leq (X/pq)^{1/2}}} S_{pqr}(r) = \sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ z_{3} \leq pq < z_{5} \\ z_{6} \leq q^{2}p \leq X \\ q < r \leq (X/pq)^{1/2}}} S_{pqr}(r) + \sum_{\substack{z_{1} < q \leq p \leq z_{2} \\ z_{3} \leq pq < z_{5} \\ z_{6} \leq q^{2}p \leq X \\ q < r \leq (X/pq)^{1/2}}} S_{pqr}(r)$$

$$+ o\left(\frac{\#A}{\log X}\right)$$

$$+ o\left(\frac{\#A}{\log X}\right)$$

$$\geq -(1 + o(1))\frac{\kappa_{A}\#A}{\log X} \iiint_{(u,v,w) \in \mathcal{R}_{1}} \omega\left(\frac{1 - u - v - w}{w}\right)\frac{dudvdw}{uvw^{2}}$$

$$(6.11)$$

$$- (1 + o(1))\frac{\kappa_{A}\#A}{\log X} \iiint_{(u,v,w) \in \mathcal{R}_{2}} \omega\left(\frac{1 - u - v - w}{w}\right)\frac{dudvdw}{uvw^{2}},$$

<span id="page-12-1"></span><span id="page-12-0"></span>where  $\mathcal{R}_1$  and  $\mathcal{R}_2$  are given by

$$\mathcal{R}_{1} = \left\{ (u, v, w) : \theta_{2} - \theta_{1} < v < u < \theta_{1}, \, \theta_{2} < u + v < 1 - \theta_{2}, \, 1 - \theta_{1} < u + 2v < 1, \\ v < w < (1 - u - v)/2, \, v + w < \theta_{1} \right\},$$

$$\mathcal{R}_{2} = \left\{ (u, v, w) : \theta_{2} - \theta_{1} < v < u < \theta_{1}, \, \theta_{2} < u + v < 1 - \theta_{2}, \, 1 - \theta_{1} < u + 2v < 1, \\ v < w < (1 - u - v)/2, \, v + w > \theta_{2} \right\}.$$

Together (6.9), (6.10) and (6.11) give a suitable lower bound for the terms in (6.8) with  $q^2p \geq z_6$ .

When  $q^2p < z_6$  we can apply two further Buchstab iterations, since then we can evaluate terms  $S_{pqr}(z_1)$  with  $r \leq q \leq p$  using Proposition 6.1 as  $pqr \leq pq^2 < z_6$ . As before, we may replace  $S_{pq}(q)$  by  $S_{pq}(\min(q, (X/pq)^{1/2}))$  and  $S_{pqr}(r)$  with  $S_{pqr}(\min(r, (X/pqr)^{1/2}))$  at the cost of negligible error terms (since  $pqr < z_6$ ). This gives

$$\begin{split} \sum_{\substack{z_1 < q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5}} S_{pq}(q) &= \sum_{\substack{z_1 < q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5}} S_{pq}(\min(q, (X/pq)^{1/2})) + o\Big(\frac{\#\mathcal{A}}{\log X}\Big) \\ &= \sum_{\substack{z_1 < q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5}} S_{pq}(z_1) - \sum_{\substack{z_1 < r \le q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5 \\ r \le (X/pq)^{1/2}}} S_{pqr}(r) + o\Big(\frac{\#\mathcal{A}}{\log X}\Big) \\ &= o\Big(\frac{\#\mathcal{A}}{\log X}\Big) - \sum_{\substack{z_1 < r \le q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5 \\ r \le (X/pq)^{1/2}}} S_{pqr}(\min(r, (X/pqr)^{1/2})) \end{split}$$

$$= o\left(\frac{\#\mathcal{A}}{\log X}\right) - \sum_{\substack{z_1 < r \le q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5 \\ r \le (X/pq)^{1/2}}} S_{pqr}(z_1) + \sum_{\substack{z_1 < s \le r \le q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5 \\ r^2pq, s^2rpq \le X}} S_{pqrs}(s)$$

$$= o\left(\frac{\#\mathcal{A}}{\log X}\right) + \sum_{\substack{z_1 < s \le r \le q \le p \le z_2 \\ q^2p < z_6 \\ z_3 \le pq < z_5 \\ r^2pq, s^2pq \le X}} S_{pqrs}(s),$$

where r, s are restricted to primes in the sums above. Finally we see that any part of the final sum with a product of two of p, q, r, s in  $[z_2, z_3]$  can be discarded by Proposition 6.2. Trivially lower bounding the remaining terms as we did before yields

$$\sum_{\substack{z_1 < s \leq r \leq q \leq p \leq z_2 \\ q^2 p < z_6 \\ z_3 \leq pq < z_5 \\ r^2 pq, s^2 pqr \leq X}} S_{pqrs}(s)$$

$$6.12) \qquad \geq -(1 + o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} \iiint_{(u,v,w,t) \in \mathcal{R}_3} \omega\left(\frac{1 - u - v - w - t}{t}\right) \frac{dudvdwdt}{uvwt^2},$$

<span id="page-13-0"></span>where  $\mathcal{R}_3$  is given by

$$\mathcal{R}_{3} = \left\{ (u, v, w, t) : \theta_{2} - \theta_{1} < t < w < v < u < \theta_{1}, \ u + 2v < 1 - \theta_{1}, u + v + 2w < 1, \\ u + v + w + 2t < 1, \ \theta_{2} < u + v < 1 - \theta_{2}, \\ \{u + v, u + w, u + t, v + w, v + t, w + t\} \cap [\theta_{1}, \theta_{2}] = \emptyset \right\}.$$

This completes our decomposition of the terms from (6.8), coming from the second term of (6.6). We note that we could have imposed various further restrictions such as  $u + v + w \notin [\theta_1, \theta_2]$  in  $\mathcal{R}_3$ , but for ease of calculation we do not include these.

We perform decompositions to the third term of (6.6) in a similar way to how we dealt with the second term. We have  $q^2p < (qp)^{3/2} < z_2^{3/2} < z_6$  so, as above, we can apply two Buchstab iterations and use Proposition 6.1 to evaluate the terms  $S_{pqr}(z_1)$  since we have  $pqr \leq pq^2 < z_6$ . Furthermore, we notice that terms with any of pqr, pqs, prs, or qrs in  $[z_2, z_3] \cup [z_5, z_6]$  are negligible by Proposition 6.2. This gives

$$\sum_{\substack{z_1 < q \le p \le z_2 \\ z_1 \le pq < z_2}} S_{pq}(q) = \sum_{\substack{z_1 < q \le p \le z_2 \\ z_1 \le pq < z_2}} S_{pq}(z_1) - \sum_{\substack{z_1 < r \le q \le p \le z_2 \\ z_1 \le pq < z_2}} S_{pqr}(r)$$

$$= o\left(\frac{\#\mathcal{A}}{\log X}\right) - \sum_{\substack{z_1 < r \le q \le p \le z_2 \\ z_1 \le pq < z_2}} S_{pqr}(z_1) + \sum_{\substack{z_1 < s < r < q < p < z_2 \\ z_1 < pq < z_2}} S_{pqrs}(s)$$

$$= \sum_{\substack{z_1 < s < r < q < p < z_2 \\ z_1 < pq < z_2}} S_{pqrs}(s) + o\left(\frac{\#\mathcal{A}}{\log X}\right)$$

$$= \sum_{\substack{z_1 < s < r < q < p < z_2 \\ prq,pqs,prs,qrs \notin [z_2,z_3] \\ pqrs \notin [z_2,z_3] \cup [z_5,z_6]}} S_{pqrs}(s) + o\left(\frac{\#\mathcal{A}}{\log X}\right)$$

<span id="page-14-0"></span>
$$(6.13) \geq -(1+o(1))\frac{\kappa_{\mathcal{A}}\#\mathcal{A}}{\log X} \iiint_{(u,v,w,t)\in\mathcal{R}_4} \omega\Big(\frac{1-u-v-w-t}{t}\Big) \frac{dudvdwdt}{uvwt^2},$$

where

$$\mathcal{R}_4 = \Big\{ (u, v, w, t) : \theta_2 - \theta_1 < t < w < v < u < \theta_1, \ u + v < \theta_1,$$

$$u + v + w + t \notin [\theta_1, \theta_2] \cup [1 - \theta_2, 1 - \theta_1],$$

$$\{ u + v + w, u + v + t, u + w + t, v + w + t \} \cap [\theta_1, \theta_2] = \emptyset \Big\}.$$

We note that for  $\mathcal{R}_4$  we have dropped different constraints to those we dropped in  $\mathcal{R}_3$ .

Together (6.7), (6.9), (6.10), (6.11), (6.12) and (6.13) give our lower bound for all the terms occurring in (6.6), and so gives a lower bound for first term from (6.5) which covers all terms with  $p \leq z_2$ .

We are left to consider the second term from (6.5), which is the remaining terms with  $p \in (z_3, z_4]$ . We treat these in a similar manner to those with  $p \leq z_2$ . We first split the sum according to the size of qp. Terms with  $qp \in [z_5, z_6]$  are negligible by Proposition 6.2, so we are left to consider  $qp \in (z_3, z_5)$  or  $qp > z_6$ . We then split the terms with  $qp \in (z_3, z_5)$  according to the size of  $q^2p$  compared with  $z_6$ . This gives

$$\sum_{\substack{z_3$$

where

<span id="page-14-1"></span>
$$S_{1} = \sum_{\substack{z_{3} 
$$(6.14) \qquad \geq -(1+o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} \iint_{\substack{\theta_{2} < u < 1/2 \\ \theta_{2} - \theta_{1} < v < (1-u)/2 \\ 1 - \theta_{1} < u + v}} \omega\left(\frac{1-u-v}{v}\right) \frac{dudv}{uv^{2}},$$

$$S_{2} = \sum_{\substack{z_{3} 
$$\geq -(1+o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} \iint_{\substack{\theta_{2} < u < 1/2 \\ \theta_{2} - \theta_{1} < v < (1-u)/2}} \omega\left(\frac{1-u-v}{v}\right) \frac{dudv}{uv^{2}},$$

$$(6.15) \qquad \geq -(1+o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} \iint_{\substack{\theta_{2} < u < 1/2 \\ \theta_{2} - \theta_{1} < v < (1-u)/2}} \omega\left(\frac{1-u-v}{v}\right) \frac{dudv}{uv^{2}},$$$$$$

<span id="page-14-2"></span>and where

$$S_3 = \sum_{\substack{z_3$$

We apply two further Buchstab iterations to  $S_3$  (we can handle the intermediate terms using Proposition 6.1 as before since  $q^2p < z_6$ ). As before, we may replace  $S_{pq}(q)$  by  $S_{pq}(\min(q,(X/pq)^{1/2}))$  and  $S_{pqr}(r)$  by  $S_{pqr}(\min(r,(X/pqr)^{1/2}))$  at the cost of a negligible error term (since  $pqr < z_6$ ). This gives

$$\begin{split} S_{3} &= \sum_{\substack{z_{3}$$

<span id="page-15-0"></span>where

$$\mathcal{R}_{5} = \left\{ (u, v, w, t) : \theta_{2} - \theta_{1} < t < w < v, \ \theta_{2} < u < 1/2, \ u + 2v < 1 - \theta_{1}, \\ u + v + 2w < 1, \ u + v + w + 2t < 1, \ \theta_{2} < u + v < 1 - \theta_{2}, \\ \{u + v, u + w, u + t, v + w, v + t, w + t\} \notin [\theta_{1}, \theta_{2}] \right\}.$$

Together (6.14), (6.15), (6.16) give our lower bound for the second term from (6.5), which is all the terms with  $p \in [z_3, z_4]$ . This completes our lower bound for  $S_1(z_4)$ .

Let  $I_1, \ldots, I_9$  denote the integrals in (6.7), (6.9), (6.10), (6.11), (6.12), (6.13), (6.14), (6.15) and (6.16) respectively. Putting everything together, we obtain

$$\#\{p \in \mathcal{A}\} = (1 + o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} + S_1(z_4)$$
$$\geq (1 + o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\log X} (1 - I_1 - I_2 - I_3 - I_4 - I_5 - I_6 - I_7 - I_8 - I_9).$$

In particular, we have

<span id="page-15-1"></span>(6.17) 
$$\#\{p \in \mathcal{A}\} \ge (1 + o(1)) \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{1000 \log X}$$

provided that I<sup>1</sup> +· · ·+I<sup>9</sup> ≤ 0.999. Numerical integration[1](#page-16-1) then gives the following bounds on I1, . . . , I<sup>9</sup> in the case when θ<sup>1</sup> and θ<sup>2</sup> in the definition of I1, . . . , I<sup>9</sup> are replaced by 9/25 and 17/40 respectively.

| I1               | I2         |
|------------------|------------|
| ≤ 0.02895,       | ≤ 0.35718, |
| I3               | I4         |
| ≤ 0.01402,       | ≤ 0.04238, |
| I5               | I6         |
| ≤ 0.05547,       | ≤ 0.06622, |
| I7               | I8         |
| ≤ 0.21879,       | ≤ 0.20339, |
| I9<br>≤ 0.00924. |            |

Thus in this case we have I<sup>1</sup> + · · · + I<sup>9</sup> < 0.996, and so by continuity we have I<sup>1</sup> +· · ·+I<sup>9</sup> < 0.996 +O(ǫ) when θ<sup>1</sup> = 9/25 + 2ǫ and θ<sup>2</sup> = 17/40−2ǫ. Thus, taking ǫ suitably small, we see that [\(6.17\)](#page-15-1) holds, and so we have completed the proof of Theorem [1.1](#page-1-0) for X sufficiently large. If X ≥ 4 is bounded by a constant, then Theorem [1.1](#page-1-0) follows (after potentially adjusting the implied constants) on noting that either 2 or 3 is a prime in A and so Theorem [1.1](#page-1-0) also holds for bounded X ≥ 4.

We note that there are various ways in which one can improve the numerical estimates, but we have restricted ourselves to the above decomposition in the interests of clarity. Judiciously employing further Buchstab decompositions would give small numerical improvements, for example.

<span id="page-16-0"></span>Thus it suffices to establish Propositions [6.1](#page-8-0) and [6.2.](#page-8-1)

# 7. Sieve Asymptotics

In this section we prove Proposition [6.1](#page-8-0) and Proposition [6.2](#page-8-1) assuming Proposition [7.1](#page-17-0) and Proposition [7.2,](#page-17-1) given below. This reduces the problem to proving standard 'Type I' and 'Type II' estimates. These propositions will then be proven in Sections [8](#page-24-0) and [9.](#page-26-0)

Before we state the propositions, we set up some extra notation. Let

$$Q_{\ell}(\eta) = \{(x_1, \dots, x_{\ell}) \in \mathbb{R}^{\ell} : \eta \le x_1 \le \dots \le x_{\ell}, x_1 + \dots + x_{\ell} = 1\}.$$

By a closed convex polytope in R <sup>ℓ</sup> we mean a region R defined by a finite number of non-strict affine linear inequalities in the coordinates (equivalently, this is the convex hull of a finite set of points in R ℓ ). Given a closed convex polytope R ⊆ Qℓ(η), we let

$$\mathbf{1}_{\mathcal{R}}(a) = \begin{cases} 1, & \text{if } a = p_1 \cdots p_\ell \text{ for some } p_1, \dots, p_\ell \text{ with } \left(\frac{\log p_1}{\log a}, \dots, \frac{\log p_\ell}{\log a}\right) \in \mathcal{R}, \\ 0, & \text{otherwise.} \end{cases}$$

We caution that 1<sup>R</sup> counts numbers with a particular type of prime factorization, and should not be confused with 1A, the indicator function of the set A. We recall B = {n ∈ Z : 0 ≤ n < X}.

Our two key propositions that we will use are given below.

<span id="page-16-1"></span><sup>1</sup>A Mathematica <sup>R</sup> file detailing this computation is included with this article on <arxiv.org>.

<span id="page-17-0"></span>**Proposition 7.1** (Type I estimate). Let A>0 and  $Q\leq X^{50/77}(\log X)^{-2A-2}$ . Then we have

$$\sum_{\substack{q < Q \\ (q,10) = 1}} \left| \# \{ a \in \mathcal{A} : q | a, (a,10) = 1 \} - \kappa \frac{\# \mathcal{A}}{q} \right| \ll_A \frac{\# \mathcal{A}}{(\log X)^A},$$

where

$$\kappa = \begin{cases} \frac{\phi(10)}{9}, & \text{if } (a_0, 10) \neq 1, \\ \frac{\phi(10) - 1}{9}, & \text{if } (a_0, 10) = 1. \end{cases}$$

<span id="page-17-1"></span>**Proposition 7.2** (Type II estimate). Let  $\eta > 0$ , and let  $\ell \leq 2\eta^{-1}$ . Let  $\mathcal{R} \subseteq \mathcal{Q}_{\ell}(\eta)$  be a closed convex polytope in  $\mathbb{R}^{\ell}$  which has the property that

$$\mathbf{e} \in \mathcal{R} \Rightarrow \sum_{i \in \mathcal{I}} e_i \in \left[ \frac{9}{25} + \epsilon, \frac{17}{40} - \epsilon \right]$$

for some set  $\mathcal{I} \subseteq \{1, \ldots, \ell\}$ . Then we have

$$\sum_{a \in \mathcal{A}} \mathbf{1}_{\mathcal{R}}(a) = \kappa_{\mathcal{A}} \frac{\# \mathcal{A}}{\# \mathcal{B}} \sum_{n < X} \mathbf{1}_{\mathcal{R}}(n) + O_{\mathcal{R}, \eta} \Big( \frac{\# \mathcal{A}}{\log X \log \log X} \Big),$$

where

$$\kappa_{\mathcal{A}} = \begin{cases} \frac{10(\phi(10)-1)}{9\phi(10)}, & \text{if } (10, a_0) = 1, \\ \frac{10}{9}, & \text{otherwise.} \end{cases}$$

Proposition 6.2 follows quickly from Proposition 7.2, but it will be convenient to establish a slightly more general version where the primes can be as small as  $X^{\eta}$ .

<span id="page-17-2"></span>**Lemma 7.3** (Type II terms, alternative formulation). Fix an integer  $\ell \geq 1$  and a quantity  $\eta > 0$ . Let  $\theta_1 = 9/25 + 2\epsilon$ ,  $\theta_2 = 17/40 - 2\epsilon$ , and  $\mathcal{L}$  be as in Proposition 6.2, and let  $\mathcal{I} \subseteq \{1, \ldots, \ell\}$  and  $j \in \{1, \ldots, \ell\}$ . Then we have

$$\sum_{\substack{X^{\eta} \leq p_1 \leq \dots \leq p_{\ell} \\ X^{\theta_1} \leq \prod_{i \in \mathcal{I}} p_i \leq X^{\theta_2} \\ p_1 \dots p_{\ell} \leq X/p_j}} S_{p_1 \dots p_{\ell}}(p_j) = o_{\mathcal{L}, \eta} \left(\frac{\# \mathcal{A}}{\log X}\right),$$

and

$$\sum_{\substack{X^{\eta} \leq p_1 \leq \dots \leq p_\ell \\ X^{1-\theta_2} \leq \prod_{i \in \mathcal{I}} p_j \leq X^{1-\theta_1} \\ p_1 \dots p_\ell \leq X/p_j}}^* S_{p_1 \dots p_\ell}(p_j) = o_{\mathcal{L}, \eta} \left(\frac{\#\mathcal{A}}{\log X}\right),$$

where  $\sum^*$  indicates the same restriction of summation to  $L \geq 0$  for all  $L \in \mathcal{L}$  as in Proposition 6.2.

As before, we note that by inclusion-exclusion the same result holds if some of the constraints  $L \geq 0$  are replaced with L > 0. We see Proposition 6.2 follows immediately from Lemma 7.3 on choosing  $\eta = \theta_2 - \theta_1$ .

Proof of Lemma 7.3 assuming Proposition 7.2. We just deal with the case when  $\prod_{i\in\mathcal{I}} p_i \in [X^{\theta_1}, X^{\theta_2}]$ ; the other case is entirely analogous with  $\theta_1$  and  $\theta_2$  simply replaced with  $1-\theta_2$  and  $1-\theta_1$  throughout. (Notice that if  $\mathbf{e} \in \mathcal{R} \subseteq \mathcal{Q}_{\ell}(\eta)$  satisfies

 $\sum_{i \in \mathcal{I}} e_i \in [23/40 + \epsilon, 16/25 - \epsilon]$ , then  $\sum_{i \notin \mathcal{I}} e_i \in [9/25 + \epsilon, 17/40 - \epsilon]$ . Thus the interval  $[9/25 + \epsilon, 17/40 - \epsilon]$  in Proposition 7.2 can be replaced by the interval  $[23/40 + \epsilon, 16/25 - \epsilon]$ , and so Proposition 7.2 applies similarly in both cases.)

Recall the definition (6.2) of  $S_d(z)$ . We see that  $S_{p_1\cdots p_\ell}(p_j)$  is a sum of  $w_n$  only involving integers n with at most  $1/\eta$  prime factors, since all prime factors are of size at least  $X^\eta$ . The terms with exactly r prime factors (for some  $r \leq 1/\eta$ ) are a sum of  $w_{p_1\cdots p_r}$  over  $p_1,\ldots,p_r$  with the summation only restricted by a bounded number of linear inequalities on  $\log p_1/\log X,\ldots,\log p_r/\log X$ . (These are the previous restrictions on  $p_1,\ldots,p_\ell$ , and the restriction  $p_j \leq p_{\ell+1} \leq \cdots \leq p_r$ ). We may write the condition  $X^\eta \leq p_1$  and the restriction on the size of  $\prod_{i\in\mathcal{I}} p_i$  and  $\prod_{i=1}^\ell p_i$  as linear conditions only involving  $\log p_1/\log X,\ldots,\log p_\ell/\log X$  with coefficients having constants depending only on  $\eta$ . Thus, after increasing  $\mathcal L$  to include these conditions, it suffices to show that

<span id="page-18-0"></span>(7.1) 
$$\sum_{\substack{p_1 \le \dots \le p_\ell \\ p_i < p_{\ell+1} < \dots < p_r}}^* w_{p_1 \dots p_r} = o_{\mathcal{L}, \eta} \left( \frac{\# \mathcal{A}}{\log X} \right),$$

where  $\sum^*$  indicates that the summation is restricted by the conditions

<span id="page-18-1"></span>(7.2) 
$$L\left(\frac{\log p_1}{\log X}, \dots, \frac{\log p_\ell}{\log X}\right) \ge 0$$

for all  $L \in \mathcal{L}$ .

Let  $\delta = 1/\log \log X$ . We first trivially discard the contribution from  $n = p_1 \cdots p_r < X^{1-\delta}$ . Each n appears  $O_{\eta}(1)$  times in (7.1), so recalling the definition (6.1) of  $w_n$  and dropping the other constraints, the total contribution from such terms is

<span id="page-18-4"></span>(7.3) 
$$\ll_{\eta} \sum_{\substack{n \in \mathcal{A} \\ n < X^{1-\delta}}} 1 + \frac{\#\mathcal{A}}{\#\mathcal{B}} \sum_{n < X^{1-\delta}} 1 \ll \#\mathcal{A}^{1-\delta} + \frac{\#\mathcal{A}}{X^{\delta}} = o_{\eta} \left(\frac{\#\mathcal{A}}{\log X}\right).$$

Thus it is sufficient to show

<span id="page-18-3"></span>(7.4) 
$$\sum_{\substack{p_1 \le \dots \le p_\ell \\ p_j \le p_{\ell+1} \le \dots \le p_r \\ p_1 \dots p_r \ge X^{1-\delta}}}^* w_{p_1 \dots p_r} = o_{\mathcal{L}, \eta} \left( \frac{\# \mathcal{A}}{\log X} \right).$$

Since we have the constraint  $p_1 \cdots p_\ell \leq X/p_j \leq X^{1-\eta}$ , the result follows immediately if  $r = \ell$  (if  $\eta < \delta$  the result is trivial). Thus we may assume that  $r > \ell$ , so none of the constraints involve all the  $p_i$ . We now wish to replace  $\log p_i/\log X$  with  $\log p_i/\log n$  in the conditions (7.2). For  $n \in [X^{1-\delta}, X]$ , we have

<span id="page-18-2"></span>
$$\frac{\log p_i}{\log X} \leq \frac{\log p_i}{\log n} \leq (1+2\delta) \frac{\log p_i}{\log X},$$

and so if exactly one of  $L\left(\frac{\log p_1}{\log X}, \dots, \frac{\log p_\ell}{\log X}\right)$  and  $L\left(\frac{\log p_1}{\log n}, \dots, \frac{\log p_\ell}{\log n}\right)$  is non-negative, we must have

(7.5) 
$$\left| L\left(\frac{\log p_1}{\log n}, \dots, \frac{\log p_\ell}{\log n}\right) \right| \ll_{\mathcal{L}} \delta.$$

To bound the contribution of such terms, let  $\gamma > 0$  be a parameter and

$$G(\gamma, L) := \sum_{\substack{n^{\eta} \leq p_1, \dots, p_r \\ -\gamma \leq L(\frac{\log p_1}{\log n}, \dots, \frac{\log p_\ell}{\log n}) \leq \gamma \\ n^{\theta_1} \leq \prod_{i \in \mathcal{I}} n_i \leq n^{\theta_2 + \epsilon}}} \left( 1_{\mathcal{A}}(p_1 \cdots p_r) + \frac{\#\mathcal{A}}{\#\mathcal{B}} 1_{\mathcal{B}}(p_1 \cdots p_r) \right).$$

(Here the summation is over all choices of primes  $p_1, \ldots, p_r$ , and for any such choice  $n = p_1 \cdots p_r$ . We do not restrict to  $n \geq X^{1-\delta}$  in the summation.) We wish to show that if  $\gamma = o_{L,\eta}(1)$  then  $G(\gamma, L) = o_{L,\eta}(\#\mathcal{A}/\log X)$ , and we will do this by first thinking of  $\gamma$  fixed but very small.

We split the sum into at most  $r! = O_{\eta}(1)$  subsums where the variables are ordered (we potentially double-count the contribution from  $p_i = p_{i'}$  for an upper bound). Thus, after relabelling the  $p_i$ , we see that

$$G(\gamma, L) \ll \sup_{\substack{i_1, \dots, i_\ell \in \{1, \dots, r\} \\ \text{distinct}}} \sum_{\substack{n^{\eta} \leq p_1 \leq \dots \leq p_r \\ -\gamma \leq L(\frac{\log p_{i_1}}{\log n}, \dots, \frac{\log p_{i_\ell}}{\log n}) \leq \gamma \\ n^{\theta_1} \leq \prod_{i \in \mathcal{T}'} p_i \leq n^{\theta_2 + \epsilon}}} \left( 1_{\mathcal{A}}(p_1 \dots p_r) + \frac{\# \mathcal{A}}{\# \mathcal{B}} 1_{\mathcal{B}}(p_1 \dots p_r) \right)$$

for some set  $\mathcal{I}' \subseteq \{1, \ldots, r\}$ . Let  $\mathcal{R} = \mathcal{R}(\gamma, L, \eta) \subseteq \mathcal{Q}_r(\eta)$  be given by

$$\mathcal{R} = \left\{ (x_1, \dots, x_r) \in \mathcal{Q}_r(\eta) : -\gamma \le L(x_{i_1}, \dots, x_{i_\ell}) \le \gamma, \sum_{i \in \mathcal{I}'} x_i \in [\theta_1, \theta_2 + \epsilon] \right\}.$$

Then  $\mathcal{R}$  satisfies the conditions of Proposition 7.2, so

Then 
$$\mathcal{K}$$
 satisfies the conditions of Troposition 7.2, so 
$$\sum_{\substack{n^{\eta} \leq p_1 \leq \cdots \leq p_r \\ -\gamma \leq L(\frac{\log p_{i_1}}{\log n}, \dots, \frac{\log p_{i_{\ell}}}{\log n}) \leq \gamma \\ n^{\theta_1} \leq \prod_{i \in \mathcal{I}'} p_i \leq n^{\theta_2 + \epsilon}} 1_{\mathcal{A}}(p_1 \cdots p_r) = \sum_{n \in \mathcal{A}} \mathbf{1}_{\mathcal{R}}(n)$$

$$= \frac{\#\mathcal{A}}{\#\mathcal{B}} \sum_{n < X} \mathbf{1}_{\mathcal{R}}(n) + o_{\mathcal{R}} \Big( \frac{\#\mathcal{A}}{\log X \log \log X} \Big).$$

Thus

$$G(\gamma, L) \ll \frac{\#\mathcal{A}}{\#\mathcal{B}} \sup_{\substack{i_1, \dots, i_\ell \in \{1, \dots, r\} \text{distinct} \\ \text{distinct}}} \sum_{n < X} \mathbf{1}_{\mathcal{R}}(n) + O_{L, \eta, \gamma} \Big( \frac{\#\mathcal{A}}{\log X \log \log X} \Big).$$

By the Prime Number Theorem and partial summation, we have

$$\sum_{n < X} \mathbf{1}_{\mathcal{R}}(n) = \frac{X}{\log X} \int \cdots \int_{(e_1, \dots, e_r) \in \mathcal{R}} \frac{de_1 \dots de_{r-1}}{\prod_{i=1}^r e_i} + O_{\mathcal{R}}\left(\frac{X}{(\log X)^2}\right).$$

Since all components of elements of  $\mathcal{R}$  are at least  $\eta$ , the integral is bounded by  $\eta^{-r}$  times the (r-1)-dimensional volume of  $\mathcal{R}$ . Since L involves at most  $\ell \leq r-1$  coordinates and  $\mathcal{R} \subseteq [\eta, 1]^r$ , this volume is  $O_{L,\eta}(\gamma)$ . Thus

$$G(\gamma, L) = O_{L,\eta} \left( \frac{\gamma \# \mathcal{A}}{\log X} \right) + O_{L,\eta,\gamma} \left( \frac{\# \mathcal{A}}{\log X \log \log X} \right).$$

If  $\gamma \to 0$  as  $X \to \infty$  suitably slowly, we see that this shows that  $G(\gamma, L) = o_{L,\eta}(\#\mathcal{A}/\log X)$ . But from the definition of G, we see that  $G(\gamma, L)$  is non-decreasing in  $\gamma$ , so in fact we deduce that for any  $\gamma = o_{L,\eta}(1)$  we have  $G(\gamma, L) = o_{L,\eta}(\#\mathcal{A}/\log X)$ .

We see from (7.5) that the error introduced to (7.4) by replacing  $\log p_i/\log X$  with  $\log p_i/\log n$  in the conditions (7.2) is  $O(\sum_{L\in\mathcal{L}}G(\gamma,L))$  for some  $\gamma\ll_{\mathcal{L}}\delta=o_{\mathcal{L}}(1)$ . By the above discussion, this is  $o_{\mathcal{L},\eta}(\#\mathcal{A}/\log X)$ , which is negligible.

After making this change, we may reintroduce the terms with  $n < X^{1-\delta}$  at the cost of a negligible error by using the bound (7.3) again. Thus

$$\sum_{\substack{p_1 \leq \cdots \leq p_\ell \\ p_j \leq p_{\ell+1} \leq \cdots \leq p_r \\ p_1 \cdots p_n > X^{1-\delta}}}^* w_{p_1 \cdots p_r} = \sum_{\substack{p_1 \leq \cdots \leq p_\ell \\ p_j \leq p_{\ell+1} \leq \cdots \leq p_r \\ p_j \leq p_{\ell+1} \leq \cdots \leq p_r}}^{**} w_{p_1 \cdots p_r} + o_{\mathcal{L}, \eta} \left(\frac{\# \mathcal{A}}{\log X}\right),$$

where  $\sum^{**}$  indicates the sum is constrained to

$$L\left(\frac{\log p_1}{\log n}, \dots, \frac{\log p_\ell}{\log n}\right) \ge 0$$

for all  $L \in \mathcal{L}$ . Moreover, since we had the constraint  $\prod_{i \in \mathcal{I}} p_i \in [X^{\theta_1}, X^{\theta_2}]$  in (7.2), this second sum includes the constraint  $\prod_{i \in \mathcal{I}} p_i \in [n^{\theta_1}, n^{\theta_2}]$ . We now split the summation into  $O_{\eta}(1)$  subsums where the  $p_i$  are totally ordered. After relabelling the coordinates, Proposition 7.2 applies to each of these sums, since the linear constraints  $L \geq 0$  for  $L \in \mathcal{L}$  define a closed convex polytope (depending only on  $\mathcal{L}$ ), and the ordering of the variables ensures that this lies within  $Q_r(\eta)$  (recall that the constraint  $X^{\eta} \leq p_1$  becomes  $n^{\eta} \leq p_1$ , so all primes are at least  $n^{\eta}$ ). The constraint  $\prod_{i \in \mathcal{I}} p_i \in [n^{\theta_1}, n^{\theta_2}]$  corresponds to the sum of a subset of the coordinates of all points in the polytope lying in  $[\theta_1, \theta_2]$ . Proposition 7.2 shows that the contribution from each such sum is  $o_{\mathcal{L},\eta}(\#\mathcal{A}/\log X)$ . Since there are  $O_{\eta}(1)$  such sums, the total contribution is  $o_{\mathcal{L},\eta}(\#\mathcal{A}/\log X)$ , giving the result.

Our aim for the remainder of this section is to establish Proposition 6.1 using Proposition 7.1 and Proposition 7.2. We first establish an auxiliary lemma.

<span id="page-20-0"></span>**Lemma 7.4** (Fundamental Lemma). For  $\delta > 0$  we have

$$\sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} \left| S(\mathcal{A}_d, X^{\delta}) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} S(\mathcal{B}_d, X^{\delta}) \right| \ll \frac{\exp(-\delta^{-2/3})}{\log X} \# \mathcal{A} + \frac{\# \mathcal{A}}{(\log X)^{100}}.$$

The implied constant is independent of  $\delta$ .

Proof of Lemma 7.4 assuming Proposition 7.1. If  $\delta > \epsilon^4$  then since  $S(\mathcal{C}, X^t)$  is non-negative and decreasing in t for any set  $\mathcal{C}$ , we have

$$-\kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{\#\mathcal{B}} S(\mathcal{B}_{d}, X^{\epsilon^{4}}) \leq S(\mathcal{A}_{d}, X^{\delta}) - \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{\#\mathcal{B}} S(\mathcal{B}_{d}, X^{\delta})$$

$$\leq \left(S(\mathcal{A}_{d}, X^{\epsilon^{4}}) - \frac{\kappa_{\mathcal{A}} \#\mathcal{A}}{\#\mathcal{B}} S(\mathcal{B}_{d}, X^{\epsilon^{4}})\right) + \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{\#\mathcal{B}} S(\mathcal{B}_{d}, X^{\epsilon^{4}}).$$

Since  $S(\mathcal{B}_d, X^{\epsilon^4}) \ll X/(d \log X)$  for  $d < X^{1-\epsilon}$  by (5.2), this gives

$$\left| S(\mathcal{A}_d, X^{\delta}) - \kappa_{\mathcal{A}} \frac{\# \mathcal{A}}{\# \mathcal{B}} S(\mathcal{B}_d, X^{\delta}) \right| = \left| S(\mathcal{A}_d, X^{\epsilon^4}) - \kappa_{\mathcal{A}} \frac{\# \mathcal{A}}{\# \mathcal{B}} S(\mathcal{B}_d, X^{\epsilon^4}) \right| + O\left(\frac{\# \mathcal{A}}{d \log X}\right).$$

By the rough number estimate (5.2) again, we see that the sum of 1/d over d < X with all prime factors bigger that  $X^{\delta}$  is  $O_{\delta}(1)$ . Thus the result for  $\delta > \epsilon^4$  follows from the result for  $\delta = \epsilon^4$ , so we may assume without loss of generality that  $\delta \leq \epsilon^4$ .

Let

$$\mathcal{A}' = \{ a \in \mathcal{A} : (a, 10) = 1 \}.$$

Then  $\#\mathcal{A}' = \kappa \#\mathcal{A}$ , where  $\kappa$  is the constant given in Proposition 7.1. Let  $R_d(e)$  be defined by

$$\#\{a \in \mathcal{A}'_d : e|a\} = \frac{\kappa \# \mathcal{A}}{de} + R_d(e).$$

We put q = de and see from Proposition 7.1 that for any A > 0 the error terms  $R_d(e)$  satisfy

(7.6) 
$$\sum_{\substack{d < X^{50/77 - \epsilon} \\ p|d \Rightarrow p > X^{\delta}}} \sum_{\substack{e < X^{\epsilon/2} \\ (e,10) = 1 \\ p|e \Rightarrow p \le X^{\delta}}} R_d(e) \ll \sum_{\substack{q < X^{50/77 - \epsilon/2} \\ (q,10) = 1}} \left| \# \mathcal{A}'_q - \frac{\kappa \# \mathcal{A}}{q} \right|$$

$$\ll_A \frac{\# \mathcal{A}}{(\log X)^A}.$$

<span id="page-21-0"></span>By the fundamental lemma of sieve methods (see, for example, [14, Theorem 6.9]) we have

$$S(\mathcal{A}'_d, X^{\delta}) = \left(1 - O\left(\exp\left(\frac{-\epsilon}{2\delta}\right)\right)\right) \frac{\kappa \# \mathcal{A}}{d} \prod_{\substack{p \leq X^{\delta} \\ p \nmid 10}} \left(1 - \frac{1}{p}\right) + O\left(\sum_{\substack{e < X^{\epsilon/2} \\ (e, 10) = 1 \\ p \mid e \Rightarrow n \leq X^{\delta}}} R_d(e)\right).$$

Summing over d and using the bound (7.6), we obtain

$$\begin{split} \sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} \left| S(\mathcal{A}'_d, X^{\delta}) - \frac{\kappa \# \mathcal{A}}{d} \prod_{\substack{p \le X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \right| \\ \ll \exp\left( -\frac{\epsilon}{2\delta} \right) \prod_{\substack{p \le X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \# \mathcal{A} \sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} \frac{1}{d} + \frac{\# \mathcal{A}}{(\log X)^{100}}. \end{split}$$

The product in the final bound is  $O(\delta^{-1}(\log X)^{-1})$ , and the inner sum over d is seen to be  $O(\delta^{-1})$  by an Euler product upper bound. Finally, since we are assuming that  $\delta \leq \epsilon^4$ , we have that  $\delta^{-2} \exp(-\epsilon/(2\delta)) \ll \exp(-\delta^{-2/3})$ . Thus (7.7)

<span id="page-21-1"></span>
$$\sum_{\substack{d < X^{50/777 - \epsilon} \\ v | d \Rightarrow v > X^{\delta}}} \left| S(\mathcal{A}'_d, X^{\delta}) - \frac{\kappa \# \mathcal{A}}{d} \prod_{\substack{p \le X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \right| \ll \frac{\exp(-\delta^{-2/3}) \# \mathcal{A}}{\log X} + \frac{\# \mathcal{A}}{(\log X)^{100}}.$$

An identical argument works for the set  $\mathcal{B}' = \{n < X : (n, 10) = 1\}$  instead of  $\mathcal{A}'$ . This gives

<span id="page-21-2"></span>
$$(7.8) \sum_{\substack{d < X^{50/77-\epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} \left| S(\mathcal{B}'_d, X^{\delta}) - \frac{\#\mathcal{B}'}{d} \prod_{\substack{p \le X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \right| \ll \frac{\exp(-\delta^{-2/3}) \#\mathcal{B}'}{\log X} + \frac{\#\mathcal{B}'}{(\log X)^{100}}.$$

We see that for (d, 10) = 1 we have  $S(\mathcal{A}'_d, X^{\delta}) = S(\mathcal{A}_d, X^{\delta})$ , that  $S(\mathcal{B}'_d, X^{\delta}) = S(\mathcal{B}_d, X^{\delta})$ , and that  $\#\mathcal{B}' = \phi(10)\#\mathcal{B}/10$ . Thus, by the triangle inequality

$$\begin{split} \sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} & \left| S(\mathcal{A}_d, X^{\delta}) - \frac{10\kappa\#\mathcal{A}}{\phi(10)\#\mathcal{B}} S(\mathcal{B}_d, X^{\delta}) \right| \\ & \leq \sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} & \left| S(\mathcal{A}_d', X^{\delta}) - \frac{\kappa\#\mathcal{A}}{d} \prod_{\substack{p \leq X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \right| \\ & + \frac{10\kappa\#\mathcal{A}}{\phi(10)\#\mathcal{B}} \sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} & \left| S(\mathcal{B}_d', X^{\delta}) - \frac{\#\mathcal{B}'}{d} \prod_{\substack{p \leq X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \right| \\ & + \sum_{\substack{d < X^{50/77 - \epsilon} \\ p \mid d \Rightarrow p > X^{\delta}}} & \left| \frac{\kappa\#\mathcal{A}}{d} \prod_{\substack{p \leq X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) - \frac{10\kappa\#\mathcal{A}\#\mathcal{B}'}{\phi(10)d\#\mathcal{B}} \prod_{\substack{p \leq X^{\delta} \\ p \nmid 10}} \left( 1 - \frac{1}{p} \right) \right|. \end{split}$$

We bound the first summation by (7.7), the second summation by (7.8), and note that since  $\#\mathcal{B}' = \phi(10)\#\mathcal{B}/10$ , the third summation is zero. Since  $\kappa_{\mathcal{A}} = 10\kappa/\phi(10)$ , this gives

$$\sum_{\substack{d < X^{50/77-\epsilon} \\ p|d \Rightarrow p > X^{\delta}}} \left| S(\mathcal{A}_d, X^{\delta}) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} S(\mathcal{B}_d, X^{\delta}) \right| \ll \frac{\exp(-\delta^{-2/3})}{\log X} \# \mathcal{A} + \frac{\# \mathcal{A}}{(\log X)^{100}}. \quad \Box$$

Using Lemma 7.4 we can now prove Proposition 6.1.

Proof of Proposition 6.1 assuming Lemma 7.3 and Lemma 7.4. Recall that  $\theta_1 = 9/25 + 2\epsilon$ ,  $\theta_2 = 17/40 - 2\epsilon$ . Let  $\theta := \theta_2 - \theta_1$ , and let  $\delta \geq 1/\log\log X$  be a small quantity which we will eventually choose to tend to 0 in a suitable manner. In particular,  $\delta$  will be small compared with  $\epsilon$ .

We first consider the contribution from  $p_1 \cdots p_{\ell} < X^{\theta_1}$ . Given a set  $\mathcal{C}$  and an integer d, we let

$$T_{m}(\mathcal{C};d) = \sum_{\substack{X^{\delta} < p'_{m} \leq \cdots \leq p'_{1} \leq X^{\theta} \\ dp'_{1} \cdots p'_{m} \leq X^{\theta}1}} S(\mathcal{C}_{p'_{1} \cdots p'_{m}}, X^{\delta}),$$

$$U_{m}(\mathcal{C};d) = \sum_{\substack{X^{\delta} < p'_{m} \leq \cdots \leq p'_{1} \leq X^{\theta} \\ dp'_{1} \cdots p'_{m} \leq X^{\theta}1}} S(\mathcal{C}_{p'_{1} \cdots p'_{m}}, p'_{m}),$$

$$V_{m}(\mathcal{C};d) = \sum_{\substack{X^{\delta} < p'_{m} \leq \cdots \leq p'_{1} \leq X^{\theta} \\ X^{\theta}1 < dp'_{1} \cdots p'_{m} \leq X^{\theta}1}} S(\mathcal{C}_{p'_{1} \cdots p'_{m}}, p'_{m}).$$

Buchstab's identity shows that

$$U_m(\mathcal{C};d) = T_m(\mathcal{C};d) - U_{m+1}(\mathcal{C};d) - V_{m+1}(\mathcal{C};d).$$

We define  $T_0(\mathcal{C};d) = S(\mathcal{C};X^{\delta})$  and  $V_0(\mathcal{C};d) = 0$ . This gives for  $d \leq X^{\theta_1}$ 

$$S(\mathcal{C}, X^{\theta}) = T_0(\mathcal{C}; d) - V_1(\mathcal{C}; d) - U_1(\mathcal{C}; d) = \sum_{m \ge 0} (-1)^m (T_m(\mathcal{C}; d) + V_m(\mathcal{C}; d)).$$

We apply the above decomposition to  $\mathcal{A}_d$ . This gives an expression with  $O(\delta^{-1})$  terms since trivially  $T_m(\mathcal{A}_d; d) = U_m(\mathcal{A}_d; d) = V_m(\mathcal{A}_d; d) = 0$  if  $m > 1/\delta$ . Applying the same decomposition to  $\mathcal{B}_d$ , taking the weighted difference, and summing over  $d = p_1 \cdots p_\ell$  we obtain

$$\sum_{p_{1},\dots,p_{\ell}}' S(\mathcal{A}_{d}, X^{\theta}) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{p_{1},\dots,p_{\ell}}' S(\mathcal{B}_{d}, X^{\theta})$$

$$\ll \sum_{0 \leq m \ll 1/\delta} \sum_{p_{1},\dots,p_{\ell}}' \left| T_{m}(\mathcal{A}_{d}; d) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} T_{m}(\mathcal{B}_{d}; d) \right|$$

$$+ \sum_{0 \leq m \ll 1/\delta} \left| \sum_{p_{1},\dots,p_{\ell}}' \left( V_{m}(\mathcal{A}_{d}; d) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} V_{m}(\mathcal{B}_{d}; d) \right) \right|.$$

$$(7.9)$$

<span id="page-23-0"></span>Here  $\sum'$  indicates we are summing over all choices of  $p_1, \ldots, p_\ell$  which appear in the summation in Proposition 6.1 with the additional condition that  $d = p_1 \cdots p_\ell < X^{\theta_1}$ .

We note that  $p_1, \ldots, p_\ell \geq X^{\theta}$ , so d has O(1) prime factors and any integer e can be represented O(1) times as  $dp'_1 \cdots p'_m$  for some primes  $p'_m \leq \cdots \leq p'_1$  and some choice of  $p_1, \ldots, p_\ell$  defining d. Thus, expanding the definition of  $T_m$ , if  $\delta \leq \epsilon$  we have

$$\sum_{0 \leq m \ll 1/\delta} \sum_{p_1, \dots, p_{\ell}} \left| T_m(\mathcal{A}_d; d) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} T_m(\mathcal{B}_d; d) \right| \\
\ll \sum_{\substack{e < X^{\theta_1} \\ p \mid e \Rightarrow p > X^{\delta}}} \left| S(\mathcal{A}_e, X^{\delta}) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} S(\mathcal{B}_e, X^{\delta}) \right| \\
\ll \frac{\delta^{-1} \exp(-\delta^{-2/3}) \# \mathcal{A}}{\log X}.$$
(7.10)

<span id="page-23-1"></span>Here we applied by Lemma 7.4 in the last line, using  $\delta \geq 1/\log \log X$ .

We now consider the  $V_m$  terms. We expand the definition of  $V_m$  as a sum. We note that  $p'_m \leq X^\theta = X^{\theta_2 - \theta_1}$ , so the summation is constrained by  $X^{\theta_1} \leq dp'_1 \cdots p'_m \leq X^{\theta_2}$ , which is our Type II constraint. We see that all terms have  $dp'_1 \cdots p'_m \leq X/p'_m$ , so we can insert this condition without changing the sum. We recall  $p_1, \ldots, p_\ell$  are constrained only by some linear conditions on  $\log p_1/\log X, \ldots, \log p_\ell/\log X$ . Thus we see that the sum is of the form considered in Lemma 7.3 with  $\eta = \delta$ , since all the conditions in the summation can be written as linear constraints on  $\log p_i/\log X$  for  $1 \leq i \leq \ell$  and  $\log p'_i/\log X$  for  $1 \leq j \leq m$ . Thus, by Lemma 7.3, we have

<span id="page-23-2"></span>(7.11) 
$$\sum_{m \ll \delta^{-1}} \left| \sum_{p_1, \dots, p_\ell}' \left( V_m(\mathcal{A}_d; d) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} V_m(\mathcal{B}_d; d) \right) \right| = o_{\delta, \mathcal{L}} \left( \frac{\# \mathcal{A}}{\log X} \right).$$

Putting together (7.9), (7.10) and (7.11), we obtain

$$\sum_{p_1,\ldots,p_{\ell}}' S(\mathcal{A}_d, X^{\theta}) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{\# \mathcal{B}} \sum_{p_1,\ldots,p_{\ell}}' S(\mathcal{B}_d, X^{\theta}) \ll \left( \exp(-\delta^{-1/2}) + o_{\delta,\mathcal{L}}(1) \right) \frac{\# \mathcal{A}}{\log X}.$$

Letting  $\delta \to 0$  sufficiently slowly then gives the result for  $d < X^{\theta_1}$ .

The contribution from d with  $X^{\theta_2} < d < X^{1-\theta_2}$  can be handled by an identical argument, where instead of restricting to  $dp'_1 \cdots p'_m \leq X^{\theta_1}$  and  $X^{\theta_1} < dp'_1 \cdots p'_m \leq X^{\theta_1}p'_m$  in  $T_m$ ,  $U_m$  and  $V_m$ , we instead restrict to  $dp'_1 \cdots p'_m \leq X^{1-\theta_2}$  and  $X^{1-\theta_2} < dp'_1 \cdots p'_m \leq X^{1-\theta_2}p'_m$  respectively. The terms corresponding to  $V_m$  involve  $a \in \mathcal{A}_{dp'_1 \cdots p'_m}$  with  $X^{1-\theta_2} < dp'_1 \cdots p'_m \leq X^{1-\theta_1} \leq X/p'_m$ , so can be handled by the second part of Lemma 7.3 instead of the first part. Since  $50/77 > 1 - 17/40 + 2\epsilon = 1 - \theta_2$ , the terms corresponding to  $T_m$  can still be handled by Lemma 7.4.

Finally, the contribution from d with  $X^{\theta_1} \leq d \leq X^{\theta_2}$  or  $X^{1-\theta_2} \leq d \leq X^{1-\theta_1}$  can be bounded almost immediately by Lemma 7.3. One Buchstab iteration gives

$$S_d(X^{\theta}) = S_d(X^{\delta}) - \sum_{X^{\delta}$$

We put  $d=p_1\cdots p_\ell$  and sum over  $p_1,\ldots,p_\ell$  satisfying the constraints imposed by  $\mathcal L$  and such that  $d\in[X^{1-\theta_2},X^{1-\theta_1}]$ . The first term makes a negligible total contribution by Lemma 7.4 since  $d\leq X^{1-\theta_1}< X^{50/77-\epsilon}$ . The second term makes negligible total contribution by Lemma 7.3 (noting that  $dp\leq X^{1-\theta_1+\theta}\leq X^{1-\theta}\leq X/p$ ). This gives the result when  $d\in[X^{1-\theta_2},X^{1-\theta_1}]$ . The argument for  $d\in[X^{\theta_1},X^{\theta_2}]$  is completely analogous.

Together these cover the whole range  $p_1 \cdots p_\ell \leq X^{1-\theta_1}$ , giving the result.

<span id="page-24-0"></span>Thus, since Lemma 7.3 and Lemma 7.4 follow from Proposition 7.1 and Proposition 7.2, it suffices to establish Proposition 7.1 and Proposition 7.2.

#### 8. Type I estimate

In this section we establish our 'Type I' estimate Proposition 7.1, assuming the more technical Lemmas 8.1 and 8.2, which we will establish later in Section 10. We recall that Proposition 7.1 describes the number of elements of  $\mathcal A$  in arithmetic progressions to modulus up to  $X^{50/77-\epsilon} \approx X^{0.65}$  on average.

Our Type I estimate is based on suitable bounds on the Fourier Transform

$$S_{\mathcal{A}}(\theta) = \sum_{a \in \mathcal{A}} e(a\theta)$$

of the set  $\mathcal{A}$ . We recall our definition of the function  $F_Y$  from (3.1), which is a normalized version of  $S_{\mathcal{A}}$ . In particular,  $|S_{\mathcal{A}}(\theta)| = \#\mathcal{A} \cdot F_X(\theta)$ . The two key lemmas which we use in this section are the following.

<span id="page-24-1"></span>Lemma 8.1 (Large sieve estimate). We have

$$\sum_{q \le Q} \sum_{\substack{0 < a < q \\ (a,q) = 1}} F_Y\left(\frac{a}{q}\right) \ll Q^{54/77} + \frac{Q^2}{Y^{50/77}}.$$

<span id="page-25-0"></span>**Lemma 8.2** ( $\ell^{\infty}$  bound). Let  $q < Y^{1/3}$  be of the form  $q = q_1q_2$  with  $(q_1, 10) = 1$  and  $q_1 > 1$ , and let  $|\eta| < Y^{-2/3}/2$ . Then for any integer a coprime with q we have

$$F_Y\left(\frac{a}{q} + \eta\right) \ll \exp\left(-c\frac{\log Y}{\log q}\right)$$

for some absolute constant c > 0.

Proof of Proposition 7.1 assuming Lemma 8.1 and Lemma 8.2. By Möbius inversion and using additive characters, we have for (q, 10) = 1

$$#\mathcal{A}'_{q} = \#\{a \in \mathcal{A} : q|a, (a, 10) = 1\}$$

$$= \sum_{\substack{a \in \mathcal{A} \\ q|a}} \sum_{d|(10,a)} \mu(d)$$

$$= \sum_{\substack{d|10}} \mu(d) \sum_{a \in \mathcal{A}} \left(\frac{1}{dq} \sum_{0 \le b < dq} e\left(\frac{ab}{dq}\right)\right)$$

$$= \sum_{\substack{d|10}} \frac{\mu(d)}{dq} \sum_{0 < b < dq} S_{\mathcal{A}}\left(\frac{b}{dq}\right).$$

We write b/dq = b'/dq' with (b', q') = 1, and separate the terms with q' = 1. We then let b'/dq' = b''/d'q' with (b'', d'q') = 1. For (q, 10) = 1 we see that this representation is unique for all b, d under consideration. Thus

$$#\mathcal{A}'_{q} = \sum_{d|10} \frac{\mu(d)}{dq} \sum_{0 \le b' < d} S_{\mathcal{A}} \left( \frac{b'}{d} \right) + O\left( \sum_{\substack{d|10 \ q'|q}} \sum_{\substack{0 \le b' < dq' \ q' > 1}} \frac{1}{q} \left| S_{\mathcal{A}} \left( \frac{b'}{dq'} \right) \right| \right)$$

$$= \frac{1}{q} #\{ a \in \mathcal{A} : (a, 10) = 1 \} + O\left( \frac{\#\mathcal{A}}{q} \sum_{\substack{d'|10 \ q'|q}} \sum_{\substack{0 \le b'' < d'q' \ q' > 1}} F_{\mathcal{X}} \left( \frac{b''}{d'q'} \right) \right).$$

We note that  $\#\{a \in \mathcal{A} : (a, 10) = 1\} = \kappa \# \mathcal{A}$ . Summing over q < Q with (q, 10) = 1 and letting q = q'q'', we obtain

$$\sum_{\substack{q < Q \\ (q,10) = 1}} \left| \# \mathcal{A}'_{q} - \frac{\kappa \# \mathcal{A}}{q} \right| \ll \sum_{\substack{q < Q \\ (q,10) = 1}} \frac{\# \mathcal{A}}{q} \sum_{\substack{d' \mid 10 \\ q' > 1}} \sum_{\substack{0 \le b'' < dq' \\ q' > 1}} F_{X} \left( \frac{b''}{d'q'} \right) \\
\ll \sum_{\substack{1 < q' < Q \\ (q',10) = 1}} \frac{\# \mathcal{A}}{q'} \sum_{\substack{d' \mid 10 \\ (b'',d'q') = 1}} \sum_{\substack{0 \le b'' < d'q' \\ (b'',d'q') = 1}} F_{X} \left( \frac{b''}{d'q'} \right) \sum_{\substack{q'' < Q/q' \\ q'' < 10}} \frac{1}{q''} \\
\ll \# \mathcal{A}(\log X)^{2} \sup_{\substack{Q_{1} \le Q \\ d' \mid 10}} \frac{1}{Q_{1}} \sum_{\substack{q' \sim Q_{1} \\ (q',10) = 1}} \sum_{\substack{0 \le b'' < d'q' \\ (q',10) = 1}} F_{X} \left( \frac{b''}{d'q'} \right). \tag{8.1}$$

<span id="page-25-1"></span>Here we recall our notation that  $q' \sim Q_1$  means  $q' \in (Q_1/10, Q_1]$ . By Lemma 8.1 we have for any d|10

$$\frac{1}{Q_1} \sum_{q \sim Q_1} \sum_{\substack{0 \le a < dq \\ (a,dq) = 1}} F_X\left(\frac{a}{dq}\right) \ll \frac{1}{Q_1^{23/77}} + \frac{Q_1}{X^{50/77}},$$

which gives the required bound if  $Q_1 > (\log X)^{4A+8}$  on recalling that  $Q_1 \leq Q \leq X^{50/77}(\log X)^{-2A-2}$ . In the case  $Q_1 \leq (\log X)^{4A+8}$  we instead use Lemma 8.2, which gives

$$\frac{1}{Q_1} \sum_{\substack{q \sim Q_1 \\ (q,10)=1 \\ q>1}} \sum_{\substack{a \le dq \\ (a,dq)=1}} F_X\left(\frac{a}{dq}\right) \ll Q_1 \sup_{\substack{(a,q)=1 \\ 1 < q \le Q_1 \\ (q,10)=1 \\ d|10}} F_X\left(\frac{a}{dq}\right) \ll_A \frac{Q_1}{(\log X)^{100(A+1)}}.$$

Thus we see that the bound (8.1) is  $O_A(\#\mathcal{A}/(\log X)^A)$  in either case, as required.

<span id="page-26-0"></span>We are left to establish Proposition 7.2 and Lemma 8.1 and Lemma 8.2.

#### 9. Type II estimate

In this section we reduce our 'Type II' estimate to various major arc and minor arc estimates. In particular, we will reduce the proof of Proposition 7.2 to the proof of Propositions 9.1, 9.2 and 9.3. We first recall the statement of Propositon 7.2 which allows us to count integers in  $\mathcal{A}$  with a specific type of prime factorization provided such numbers always have a 'conveniently sized' factor.

**Proposition** (Type II estimate Proposition 7.2 restated). Let  $\eta > 0$ , and let  $\ell \leq 2\eta^{-1}$ . Let  $\mathcal{R} \subseteq \mathcal{Q}_{\ell}(\eta)$  be a closed convex polytope in  $\mathbb{R}^{\ell}$  which has the property that

$$\mathbf{e} \in \mathcal{R} \Rightarrow \sum_{i \in \mathcal{I}} e_i \in \left[ \frac{9}{25} + \epsilon, \frac{17}{40} - \epsilon \right]$$

for some set  $\mathcal{I} \subseteq \{1, \dots, \ell\}$ . Then we have

$$\sum_{a \in \mathcal{A}} \mathbf{1}_{\mathcal{R}}(a) = \kappa_{\mathcal{A}} \frac{\# \mathcal{A}}{\# \mathcal{B}} \sum_{n < X} \mathbf{1}_{\mathcal{R}}(n) + O_{\mathcal{R}, \eta} \Big( \frac{\# \mathcal{A}}{\log X \log \log X} \Big),$$

where

<span id="page-26-1"></span>
$$\kappa_{\mathcal{A}} = \begin{cases} \frac{10(\phi(10) - 1)}{9\phi(10)}, & \text{if } (10, a_0) = 1, \\ \frac{10}{9}, & \text{otherwise.} \end{cases}$$

To avoid technical issues due to the fact that  $\sum_{n < Y} \mathbf{1}_{\mathcal{A}}(n)$  can fluctuate with Y, we will replace our counts  $\mathbf{1}_{\mathcal{R}}(n)$  with a weight  $\Lambda_{\mathcal{R}}$ , where for a set  $\mathcal{R} \subseteq [\eta, 1]^{\ell}$  we define

(9.1) 
$$\Lambda_{\mathcal{R}}(n) = \sum_{\substack{p_1, \dots, p_\ell \\ p_1 \dots p_\ell = n \\ (\frac{\log p_i}{\log X}, \dots, \frac{\log p_\ell}{\log X}) \in \mathcal{R}}} \prod_{i=1}^{\ell} \log p_i.$$

We note that in  $\Lambda_{\mathcal{R}}$  the conditions are on  $\log p_i/\log X$ , whereas in  $\mathbf{1}_{\mathcal{R}}$  the conditions are on  $\log p_i/\log n$ . If every  $\mathbf{e} \in \mathcal{R}$  has  $e_1 \leq \cdots \leq e_\ell$  then at most one term occurs in the summation, so  $\Lambda_{\mathcal{R}}$  simplifies to

$$\Lambda_{\mathcal{R}}(n) = \begin{cases} \prod_{i=1}^{\ell} \log p_i, & \text{if } n = p_1 \cdots p_{\ell} \text{ and } \left(\frac{\log p_1}{\log X}, \dots, \frac{\log p_{\ell}}{\log X}\right) \in \mathcal{R}, \\ 0, & \text{otherwise.} \end{cases}$$

We prove Proposition 7.2 by an application of the Hardy-Littlewood circle method, whereby we study the functions

$$S_{\mathcal{A}}(\theta) = \sum_{a \in \mathcal{A}} e(a\theta), \qquad S_{\mathcal{R}}(\theta) = \sum_{n < X} \Lambda_{\mathcal{R}}(n)e(n\theta).$$

Proposition 7.2 then relies on the following three components.

<span id="page-27-0"></span>**Proposition 9.1** (Major arcs). Fix  $\eta > 0$  and let  $\ell \in \mathbb{Z}$  satisfy  $1 \le \ell \le 2/\eta$ . Let  $\delta = (\log \log X)^{-1}$ , and let  $\mathcal{R}_X = \mathcal{R}_X(a_1, \dots, a_{\ell-1})$  be given by

$$\mathcal{R}_X = \Big\{ \mathbf{e} \in \mathbb{R}^{\ell} : e_i \in (a_i, a_i + \delta] \text{ for } 1 \le i \le \ell - 1, \sum_{i=1}^{\ell} e_i \le 1, e_{\ell} \ge \max \Big( \frac{\eta}{4}, 1 - \sum_{i=1}^{\ell - 1} a_i - \ell \delta \Big) \Big\},$$

for some  $a_1, \ldots, a_{\ell-1} \in \mathbb{R}$  satisfying  $\min_i a_i \geq \eta/2$  and  $\sum_{i=1}^{\ell-1} a_i < 1 - \eta/2$ .

Let  $\mathcal{M} = \mathcal{M}(C)$  be given by

$$\mathcal{M} = \Big\{ 0 \leq a < X : \ \Big| \frac{a}{X} - \frac{b}{q} \Big| \leq \frac{(\log X)^C}{X} \ \text{for some integers b, q with } q \leq (\log X)^C \Big\}.$$

Then

$$\frac{1}{X} \sum_{\substack{0 \le a < X \\ a \in M}} S_{\mathcal{A}} \left(\frac{a}{X}\right) S_{\mathcal{R}_X} \left(\frac{-a}{X}\right) = \kappa_{\mathcal{A}} \frac{\# \mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{R}_X}(n) + O_{C,\eta} \left(\frac{\# \mathcal{A}}{(\log X)^C}\right).$$

Here  $\kappa_A$  is the constant given in Proposition 7.2. The implied constant depends on C and  $\eta$ , but not on  $\mathcal{R}_X$  or  $a_1 \ldots, a_{\ell-1}$ .

<span id="page-27-1"></span>**Proposition 9.2** (Generic minor arcs). Fix  $\eta > 0$  and let  $\ell \in \mathbb{Z}$  satisfy  $1 \le \ell \le 2/\eta$ . Let  $\mathcal{R} \subseteq \mathbb{R}^{\ell}$  be a closed convex polytope. Let  $\mathcal{M} = \mathcal{M}(C)$  be as in Proposition 9.1.

Then there is some exceptional set  $\mathcal{E} \subseteq [0, X]$  with

$$\#\mathcal{E} \le X^{23/40},$$

such that

$$\frac{1}{X} \sum_{\substack{a < X \\ a \notin \mathcal{E}}} \left| S_{\mathcal{A}} \left( \frac{a}{X} \right) S_{\mathcal{R}} \left( \frac{-a}{X} \right) \right| \ll_{\eta} \frac{\# \mathcal{A}}{X^{\epsilon}}.$$

The implied constant depends on  $\eta$ , but not on  $\mathcal{R}$ .

<span id="page-27-2"></span>**Proposition 9.3** (Exceptional minor arcs). Let A > 0. Let  $\eta$ ,  $\ell$ ,  $\mathcal{R}_X = \mathcal{R}_X(a_1, \ldots, a_{\ell-1})$  and  $\mathcal{M} = \mathcal{M}(C)$  be as given in Proposition 9.1. Let  $a_1, \ldots, a_{\ell-1}$  in the definition of  $\mathcal{R}_X$  satisfy  $\sum_{i \in \mathcal{I}} a_i \in [9/25 + \epsilon/2, 17/40 - \epsilon/2] \cup [23/40 + \epsilon/2, 16/25 - \epsilon/2]$  for some  $\mathcal{I} \subseteq \{1, \ldots, \ell-1\}$ , and let  $C = C(A, \eta)$  in the definition of  $\mathcal{M}$  be sufficiently large in terms of A and g. Let  $\mathcal{E} \subseteq [0, X]$  be any set such that  $\#\mathcal{E} \leq X^{23/40}$ . Then we have

$$\frac{1}{X} \sum_{\substack{a \in \mathcal{E} \\ a \notin M}} S_{\mathcal{A}} \left( \frac{a}{X} \right) S_{\mathcal{R}_X} \left( \frac{-a}{X} \right) \ll_{\eta, A} \frac{\# \mathcal{A}}{(\log X)^A}.$$

The implied constant depends on  $\eta$  and A, but not on  $\mathcal{R}_X$  or  $a_1, \ldots, a_{\ell-1}$ .

We expect the contribution from the major arcs  $\mathcal{M}$  to give the main contribution. Proposition 9.1 shows that we can get an asymptotic formula from frequencies in  $\mathcal{M}$ . Proposition 9.2 shows that most frequencies contribute negligibly, and that

any significant contribution must come from some small exceptional set  $\mathcal{E}$ . (In view of Proposition 9.1, we must have  $\mathcal{E}$  contains elements of  $\mathcal{M}$  and so  $\mathcal{E}$  is non-empty). We would expect that we can take  $\mathcal{E} = \mathcal{M}$ , but cannot quite show this. However, Proposition 9.3 shows that  $\mathcal{E} \setminus \mathcal{M}$  contributes negligibly to our sum, which is sufficient for our purposes.

Proof of Proposition 7.2 assuming Propositions 9.1, 9.2 and 9.3 and Lemma 7.4. Let  $\delta = (\log \log X)^{-1}$ . Clearly we may assume that  $\delta$  is sufficiently small in terms of  $\eta$ , since otherwise the result is trivial. We note that  $\ell \geq 2$ , since the sum of coordinates of points in  $\mathcal{R}$  is 1 but a non-trivial subset of them lies in [9/25, 17/40]. Given reals  $a_1, \ldots, a_{\ell-1} \geq 0$  and  $\gamma > 0$  and a set  $\mathcal{S} \in \mathbb{R}^{\ell}$ , let

$$\mathcal{C}(\mathbf{a};\gamma) := \left(a_1, a_1 + \gamma\right] \times \dots \times \left(a_{\ell-1}, a_{\ell-1} + \gamma\right],$$

$$\mathcal{C}^+(\mathbf{a};\gamma) := \left\{\mathbf{e} \in [\eta/4, 1]^{\ell} : (e_1, \dots, e_{\ell-1}) \in \mathcal{C}(\mathbf{a};\gamma), \sum_{i=1}^{\ell} e_i \leq 1, e_{\ell} \geq 1 - \sum_{i=1}^{\ell-1} a_i - \ell\delta\right\},$$

$$\tilde{\mathbf{1}}_{\mathcal{S}}(n) := \begin{cases} 1, & n = p_1 \cdots p_{\ell} \text{ for some } p_1, \dots, p_{\ell} \text{ with } \left(\frac{\log p_1}{\log X}, \dots, \frac{\log p_{\ell}}{\log X}\right) \in \mathcal{S}, \\ 0, & \text{otherwise.} \end{cases}$$

We see that  $\mathbf{1}_{\mathcal{S}}$  and  $\tilde{\mathbf{1}}_{\mathcal{S}}$  differ in that the denominators of the fractions are  $\log n$  and  $\log X$  respectively.

We cover  $[\eta,1]^{\ell-1}$  by  $O(\delta^{-(\ell-1)})$  disjoint hypercubes  $\mathcal{C}(\mathbf{a},\delta)$  of side length  $\delta$  (for example, we can take all  $\mathbf{a} \in \{0,\delta,2\delta,\ldots,\lceil\delta^{-1}\rceil\delta\}^{\ell-1}$ ). Let  $\overline{\mathcal{R}} \subseteq [\eta,1]^{\ell-1}$  denote the projection of  $\mathcal{R}$  onto the first  $\ell-1$  coordinates (which is also a closed convex polytope). We see that if  $n \in [X^{1-\delta^2},X]$  then  $\log n$  and  $\log X$  differ by a factor of at most  $1-\delta^2$ . In particular, if  $\log p_j/\log X \in [a_j,a_j+\delta]$  then certainly  $\log p_j/\log n \in [a_j,a_j+2\delta]$ . This means that if  $\mathcal{C}(\mathbf{a};2\delta)\subseteq \overline{\mathcal{R}}$  and  $\log p_j/\log X \in [a_j,a_j+\delta]$  for all  $j \leq \ell-1$ , then  $\mathbf{1}_{\mathcal{R}}(p_1\cdots p_\ell)=1$  for all  $p_\ell\in [X^{1-\delta^2}/p_1\cdots p_{\ell-1},X/p_1\cdots p_{\ell-1}]$ . Thus for  $n\in [X^{1-\delta^2},X]$ 

<span id="page-28-0"></span>
$$\mathbf{1}_{\mathcal{R}}(n)\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) = \begin{cases} 0, & \text{if } \overline{\mathcal{R}} \cap \mathcal{C}(\mathbf{a};2\delta) = \emptyset, \\ \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n), & \text{if } \mathcal{C}(\mathbf{a};2\delta) \subseteq \overline{\mathcal{R}}, \\ O(\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)), & \text{otherwise.} \end{cases}$$

If  $C(\mathbf{a}; 2\delta) \cap \overline{\mathcal{R}} \neq \emptyset$  but  $C(\mathbf{a}; 2\delta) \not\subseteq \overline{\mathcal{R}}$  then  $C(\mathbf{a}; 2\delta)$  intersects the boundary  $\partial \overline{\mathcal{R}}$  of  $\overline{\mathcal{R}}$ .

Since  $\mathbf{1}_{\mathcal{R}}(n)$  is supported on n with  $\ell$  prime factors all at least  $n^{\eta}$ , if  $n = p_1 \cdots p_{\ell} \ge X^{1-\delta^2}$  and  $\mathbf{1}_{\mathcal{R}}(n) = 1$  then there is an  $\mathbf{a}$  with  $a_i \ge \eta/2$  such that  $\tilde{\mathbf{1}}_{\mathcal{C}(\mathbf{a};\delta)}(p_1 \cdots p_{\ell-1}) = 1$ . Moreover, since  $n \ge X^{1-\delta^2}$  we have  $p_{\ell} \ge X^{1-\delta^2}/p_1 \cdots p_{\ell-1} \ge X^{1-\sum_{i=1}^{\ell-1} a_i - \ell \delta}$ , so in fact  $\tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a};\delta)}(n) = 1$ . Since the cubes are disjoint, this happens for exactly one choice of  $\mathbf{a}$ . Therefore we have for any  $n \in [X^{1-\delta^2}, X]$ 

$$\mathbf{1}_{\mathcal{R}}(n) = \sum_{\mathbf{a}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) \mathbf{1}_{\mathcal{R}}(n).$$

Using this with (9.2) to split the summation over hypercubes C, we find

$$\begin{split} & \Big| \sum_{\substack{m \in \mathcal{A} \\ X^{1-\delta^2} < m < X}} \mathbf{1}_{\mathcal{R}}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{X^{1-\delta^2} < n < X} \mathbf{1}_{\mathcal{R}}(n) \Big| \\ & \leq \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \subseteq \overline{\mathcal{R}}}} \Big| \sum_{\substack{m \in \mathcal{A} \\ X^{1-\delta^2} < m < X}} \tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a}; \delta)}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{X^{1-\delta^2} < n < X} \tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a}; \delta)}(n) \Big| \\ & + \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \cap \partial \overline{\mathcal{R}} \neq \emptyset}} O\Big( \sum_{\substack{m \in \mathcal{A} \\ X^{1-\delta^2} < m < X}} \tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a}; \delta)}(m) + \sum_{X^{1-\delta^2} < n < X} \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a}; \delta)}(n) \Big). \end{split}$$

Re-inserting terms with  $m \leq X^{1-\delta^2}$  and  $n \leq X^{1-\delta^2}$ , we obtain

$$\left| \sum_{m \in \mathcal{A}} \mathbf{1}_{\mathcal{R}}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \mathbf{1}_{\mathcal{R}}(n) \right| \leq \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \subseteq \overline{\mathcal{R}}}} \left| \sum_{m \in \mathcal{A}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(n) \right|$$

$$+ \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \cap \partial \overline{\mathcal{R}} \neq \emptyset}} O\left(\sum_{m \in \mathcal{A}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(m) + \sum_{n < X} \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(n)\right)$$

$$+ O\left(\sum_{\substack{m \in \mathcal{A} \\ m \leq X^{1-\delta^{2}}}} 1\right) + O\left(\frac{\# \mathcal{A}}{X} \sum_{n \leq X^{1-\delta^{2}}} 1\right).$$

<span id="page-29-0"></span>The final two terms above satisfy

<span id="page-29-2"></span>(9.4) 
$$\sum_{\substack{m \in \mathcal{A} \\ m \le X^{1-\delta^2}}} 1 + \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{X} \sum_{n \le X^{1-\delta^2}} 1 \ll \#\mathcal{A}^{1-\delta^2} + \frac{\#\mathcal{A}}{X^{\delta^2}} \ll \frac{\delta \#\mathcal{A}}{\log X}.$$

We now consider the contribution to (9.3) from  $C(\mathbf{a}; 2\delta) \cap \partial \overline{\mathcal{R}} \neq \emptyset$ . Since  $\mathcal{R} \subseteq [\eta, 1]^{\ell}$ , we must have  $a_i \geq \eta/2$  and since the coordinates of points in  $\mathcal{R}$  sum to 1 we also have  $\sum_{i=1}^{\ell-1} a_i \leq 1 - \eta/2$ . Since  $\tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a};\delta)}(n)$  and  $\Lambda_{\mathcal{C}^+(\mathbf{a};\delta)}(n)$  have the same support, which is restricted to integers with no factor less than  $X^{\eta/4}$ , we have  $\tilde{\mathbf{1}}_{\mathcal{C}^+(\mathbf{a};\delta)}(n) \ll_{\eta} (\log X)^{-\ell} \Lambda_{\mathcal{C}^+(\mathbf{a};\delta)}(n)$ . Thus we have

<span id="page-29-1"></span>
$$\sum_{m \in \mathcal{A}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) + \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)$$

$$\ll_{\eta} \frac{1}{(\log X)^{\ell}} \left( \sum_{m \in \mathcal{A}} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) + \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) \right)$$

$$\leq \frac{1}{(\log X)^{\ell}} \left| \sum_{m \in \mathcal{A}} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) \right|$$

$$+ \frac{2}{(\log X)^{\ell}} \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n).$$

$$(9.5)$$

Here we used the triangle inequality in the final line. By the prime number theorem, for any choice of  $\mathbf{a} \in [0,2]^{\ell-1}$  we have

$$\begin{split} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(n) &\leq \sum_{\substack{p_{1}, \dots, p_{\ell-1} \\ p_{i} \in (X^{a_{i}}, X^{a_{i} + \delta}]}} \left( \prod_{i=1}^{\ell-1} \log p_{i} \right) \sum_{\substack{p_{\ell} < X/p_{1} \dots p_{\ell-1} \\ p_{i} \in (X^{a_{i}}, X^{a_{i} + \delta}]}} \log p_{\ell} \\ &\ll X \sum_{\substack{p_{1}, \dots, p_{\ell-1} \\ p_{i} \in (X^{a_{i}}, X^{a_{i} + \delta}]}} \prod_{i=1}^{\ell-1} \frac{\log p_{i}}{p_{i}} \\ &\ll \delta^{\ell-1} X(\log X)^{\ell-1}. \end{split}$$

Since  $\mathcal{R}$  is a closed convex polytope, so is  $\overline{\mathcal{R}} \subseteq \mathbb{R}^{\ell-1}$ . Therefore there are  $O_{\mathcal{R}}(\delta^{-(\ell-2)})$  hypercubes  $\mathcal{C}(\mathbf{a}; 2\delta)$  which intersect  $\partial \overline{\mathcal{R}}$ . Thus the contribution to (9.3) from the final term of (9.5) is

$$\ll \frac{\#\mathcal{A}}{X(\log X)^{\ell}} \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \cap \partial \overline{\mathcal{R}} \neq \emptyset}} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(n) \ll \frac{\delta^{\ell - 1} \#\mathcal{A}}{\log X} \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \cap \partial \overline{\mathcal{R}} \neq \emptyset}} 1$$

$$\ll_{\mathcal{R}} \frac{\delta \#\mathcal{A}}{\log X}.$$

<span id="page-30-2"></span>We now consider the terms with  $C(\mathbf{a}; 2\delta) \subseteq \overline{\mathcal{R}}$ . Since  $\mathcal{R} \subseteq \mathcal{Q}_{\ell}(\eta)$ , if  $\mathbf{e} \in \mathcal{R}$  then  $e_1 \leq \cdots \leq e_{\ell}$ , so if  $\mathbf{e}' \in \overline{\mathcal{R}}$  then  $e_1' \leq \cdots \leq e_{\ell-1}'$ . Therefore, since  $C(\mathbf{a}; 2\delta) \subseteq \overline{\mathcal{R}}$ ,

<span id="page-30-0"></span>
$$(9.7) a_i + \delta < a_{i+1} \text{ for } i \in \{1, \dots, \ell - 2\}.$$

Since  $\sum_{i=1}^{\ell} e_i = 1$  and  $e_{\ell-1} \leq e_{\ell}$  for  $\mathbf{e} \in \mathcal{R}$ , if  $\mathbf{e}' \in \overline{\mathcal{R}}$  then  $e'_{\ell-1} \leq 1 - \sum_{i=1}^{\ell-1} e'_i$ . Therefore, since  $(a_1 + 2\delta, \dots, a_{\ell-1} + 2\delta) \in \mathcal{C}(\mathbf{a}; 2\delta) \subseteq \overline{\mathcal{R}}$ , we have

<span id="page-30-1"></span>
$$(9.8) a_{\ell-1} + 2\delta \le 1 - \sum_{i=1}^{\ell-1} a_i - (2\ell - 2)\delta \le 1 - \sum_{i=1}^{\ell-1} a_i - \ell\delta.$$

Together (9.7) and (9.8) imply that at most one term occurs in the summation in  $\Lambda_{\mathcal{C}^+(\mathbf{a};\delta)}$ . Thus for such  $\mathcal{C}(\mathbf{a};2\delta)$ , since the coordinates are localized, we have

$$\tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) = \frac{(1 + O_{\eta}(\delta))\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)}{(1 - \sum_{i=1}^{\ell-1} a_i)(\prod_{i=1}^{\ell-1} a_i)(\log X)^{\ell}}$$

$$= \frac{\Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)}{(1 - \sum_{i=1}^{\ell-1} a_i)(\prod_{i=1}^{\ell-1} a_i)(\log X)^{\ell}} + O_{\eta}(\delta \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n)).$$

Thus

<span id="page-30-3"></span>
$$\sum_{\substack{\mathbf{a} \\ C(\mathbf{a};2\delta) \subseteq \overline{\mathcal{R}}}} \left| \sum_{m \in \mathcal{A}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) \right| \\
\ll_{\eta} \frac{1}{(\log X)^{\ell}} \sum_{\substack{\mathbf{a} \\ C(\mathbf{a};2\delta) \subseteq \overline{\mathcal{R}}}} \left| \sum_{m \in \mathcal{A}} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) - \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) \right| \\
+ \delta \sum_{\substack{\mathbf{a} \\ C(\mathbf{a};2\delta) \subseteq \overline{\mathcal{R}}}} \left( \sum_{m \in \mathcal{A}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) + \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) \right).$$

Since any  $n = p_1 \cdots p_\ell$  contributing to the second term above is counted at most once and has all prime factors at least  $X^{\eta/4}$ , we have

$$\delta \sum_{\substack{\mathbf{a} \\ \mathcal{C}(\mathbf{a}; 2\delta) \subseteq \overline{\mathcal{R}}}} \left( \sum_{m \in \mathcal{A}} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(m) + \frac{\kappa_{\mathcal{A}} \# \mathcal{A}}{X} \sum_{n < X} \tilde{\mathbf{1}}_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(n) \right) \ll \delta S(\mathcal{A}, X^{\eta/4}) + \delta \frac{\# \mathcal{A}}{X} S(\mathcal{B}, X^{\eta/4})$$

$$(9.11)$$

$$\ll_{\eta} \frac{\delta \# \mathcal{A}}{\log X}.$$

<span id="page-31-0"></span>Here we used Lemma 7.4 and (5.2) in the final line. Combining (9.4), (9.5), (9.6), (9.10) and (9.11), we find (9.3) is bounded by

$$\ll_{\eta} \frac{1}{(\log X)^{\ell}} \sum_{\substack{\mathbf{a} \\ C(\mathbf{a}: 2\delta) \cap \overline{\mathcal{R}} \neq \emptyset}} \left| \sum_{m \in \mathcal{A}} \Lambda_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(m) - \kappa_{\mathcal{A}} \frac{\# \mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a}; \delta)}(n) \right| + \frac{\delta \# \mathcal{A}}{\log X}.$$

Thus to establish Proposition 7.2 it is sufficient to show that for any A > 0, we have

<span id="page-31-1"></span>(9.12) 
$$\sum_{m \in A} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) = \frac{\#\mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) + O_{A,\eta}\left(\frac{\#\mathcal{A}}{(\log X)^{A}}\right),$$

uniformly for every hypercube  $C(\mathbf{a}; \delta)$  of side length  $\delta$  with  $C(\mathbf{a}; 2\delta) \cap \overline{\mathcal{R}} \neq \emptyset$ .

Since  $\sum_{i\in\mathcal{I}}e_i\in[9/25+\epsilon,17/40-\epsilon]$  if  $\mathbf{e}\in\mathcal{R}$ , by taking  $\mathcal{J}=\mathcal{I}$  or  $\mathcal{J}=\{1,\ldots,\ell\}\setminus\mathcal{I}$ , we must have that  $\sum_{i\in\mathcal{J}}a_j\in[9/25+\epsilon/2,17/40-\epsilon/2]\cup[23/40+\epsilon/2,16/25-\epsilon/2]$  for some  $\mathcal{J}\subseteq\{1,\ldots,\ell-1\}$  for any  $\mathbf{a}$  such that  $\mathcal{C}(\mathbf{a};2\delta)\cap\mathcal{R}\neq\emptyset$ . Since  $\mathcal{R}\subseteq[\eta,1]^\ell$ , we have  $\min_i a_i\geq \eta/2$  and  $\sum_{i=1}^{\ell-1}a_i<1-\eta/2$  if  $\mathcal{C}(\mathbf{a};2\delta)\cap\mathcal{R}\neq\emptyset$ . Thus all hypercubes under consideration satisfy the assumptions on  $\mathcal{R}_X$  of Propositions 9.1-9.3.

By Fourier expansion we have

$$\sum_{m \in \mathcal{A}} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) = \frac{1}{X} \sum_{0 \le b \le X} S_{\mathcal{A}}\left(\frac{b}{X}\right) S_{\mathcal{C}^{+}(\mathbf{a};\delta)}\left(\frac{-b}{X}\right).$$

We split the summation over b into the sets  $\mathcal{M}$ ,  $[0, X) \setminus (\mathcal{E} \cup \mathcal{M})$  and  $\mathcal{E} \setminus \mathcal{M}$ , where  $\mathcal{M}$  is as given by Proposition 9.1, and  $\mathcal{E}$  is the set who existence is asserted by Proposition 9.2. We then apply Propositions 9.1, 9.2 and 9.3 respectively to each set in turn. Let  $H_{\mathcal{C}^+}(\theta) = S_{\mathcal{A}}(\theta)S_{\mathcal{C}^+(\mathbf{a};\delta)}(-\theta)$ . For C in the definition of  $\mathcal{M}$  sufficiently large in terms of A and  $\eta$ , this gives

$$\sum_{m \in \mathcal{A}} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(m) = \frac{1}{X} \sum_{b \in \mathcal{M}} H_{\mathcal{C}^{+}}\left(\frac{b}{X}\right) + \frac{1}{X} \sum_{b \notin \mathcal{E} \cup \mathcal{M}} H_{\mathcal{C}^{+}}\left(\frac{b}{X}\right) + \frac{1}{X} \sum_{\substack{b \in \mathcal{E} \\ b \notin \mathcal{M}}} H_{\mathcal{C}^{+}}\left(\frac{b}{X}\right)$$
$$= \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{C}^{+}(\mathbf{a};\delta)}(n) + O_{A,\eta}\left(\frac{\#\mathcal{A}}{(\log X)^{A}}\right).$$

This gives (9.12), and hence completes the proof of Proposition 7.2.

Since Lemma 7.4 follows from Proposition 7.1, which in turn follows from Lemmas 8.1 and 8.2, we are left to establish Lemma 8.1, Lemma 8.2, Proposition 9.1, Proposition 9.2 and Proposition 9.3.

#### 10. Fourier Estimates

<span id="page-32-0"></span>In this section we collect various distributional bounds on the Fourier transform

$$S_{\mathcal{A}}(\theta) = \sum_{a \in \mathcal{A}} e(a\theta),$$

which will underpin our later analysis. In particular, we establish Lemma 8.1 and Lemma 8.2, as well as several other related estimates. Specifically, Lemma 8.1 is a special case of Lemma 10.5, and Lemma 8.2 is the same as Lemma 10.1.

We recall our normalized version of  $S_{\mathcal{A}}(\theta)$  from (3.1)

<span id="page-32-4"></span>
$$F_Y(\theta) = Y^{-\log 9/\log 10} \Big| \sum_{n < Y} \mathbf{1}_{\mathcal{A}_1}(n) e(n\theta) \Big|.$$

We recall that we assume Y is an integral power of ten whenever we encounter  $F_Y$  to avoid some unimportant technicalities. In particular,

$$(10.1) F_Y(\theta) < 1$$

for all  $\theta$  and Y. The key property of  $F_Y$  which we exploit is that it has an exceptionally nice product form. If  $Y = 10^k$ , then letting  $n = \sum_{i=0}^{k-1} n_i 10^i$  have decimal digits  $n_{k-1}, \ldots, n_0$ , we find

$$F_Y(\theta) = \frac{1}{9^k} \Big| \sum_{n_0, \dots, n_{k-1} \in \{0, \dots, 9\} \setminus \{a_0\}} e\left(\sum_{i=0}^{k-1} n_i 10^i \theta\right) \Big|$$

$$= \prod_{i=0}^{k-1} \frac{1}{9} \Big| \sum_{n_i \in \{0, \dots, 9\} \setminus \{a_0\}} e(n_i 10^i \theta) \Big|$$

$$= \prod_{i=1}^k \frac{1}{9} \Big| \frac{e(10^i \theta) - 1}{e(10^{i-1} \theta) - 1} - e(a_0 10^{i-1} \theta) \Big|.$$
(10.2)

<span id="page-32-2"></span>We note that  $F_Y$  is periodic modulo 1, and that the above product formula gives the identity

(10.3) 
$$F_{UV}(\theta) = F_U(\theta)F_V(U\theta).$$

(We recall that we assume that U and V are both powers of 10 in such a statement.)

<span id="page-32-1"></span>**Lemma 10.1** ( $\ell^{\infty}$  bound, Lemma 8.2 restated). Let  $q < Y^{1/3}$  be of the form  $q = q_1q_2$  with  $(q_1, 10) = 1$  and  $q_1 > 1$ , and let  $|\eta| < Y^{-2/3}/2$ . Then for any integer a coprime with q we have

<span id="page-32-3"></span>
$$F_Y\left(\frac{a}{q} + \eta\right) \ll \exp\left(-c\frac{\log Y}{\log q}\right)$$

for some absolute constant c > 0.

*Proof.* From the bounds coming from truncated Taylor expansions, we have that

$$|e(n\theta) + e((n+1)\theta)|^2 = 2 + 2\cos(2\pi\|\theta\|) \le 4 - 4\pi^2\|\theta\|^2 + 4\pi^4\|\theta\|^4/3$$
  
$$< 4 - 4\|\theta\|^2 < 4\exp(-\|\theta\|^2).$$

We recall that  $\|\cdot\|$  denotes the distance to the nearest integer. This implies that

$$\left| \sum_{n_i \in \{0, \dots, 9\} \setminus \{a_0\}} e(n_i \theta) \right| \le 7 + 2 \exp(-\|\theta\|^2 / 2) \le 9 \exp\left(-\frac{\|\theta\|^2}{20}\right).$$

For the final inequality we used the convexity of  $\exp(-x^2)$ . We substitute this bound into our expression (10.2) for  $F_Y$ , which gives for  $Y = 10^k$ 

$$F_Y(t) = \prod_{i=0}^{k-1} \frac{1}{9} \Big| \sum_{n_i \in \{0, \dots, 9\} \setminus \{a_0\}} e(n_i 10^i t) \Big|$$
  
$$\leq \exp\left(-\frac{1}{20} \sum_{i=0}^{k-1} ||10^i t||^2\right).$$

If  $t = a/q_1q_2$  with  $q_1 > 1$ ,  $(q_1, 10) = 1$  and  $(a, q_1) = 1$ , then  $||10^it|| \ge 1/q_1q_2$  for all i. Similarly, if  $t = a/q_1q_2 + \eta$  with  $a, q_1, q_2$  as above, with  $|\eta| < Y^{-2/3}/2$  and with  $q = q_1q_2 < Y^{1/3}$  then for  $i \le k/3$  we have  $||10^it|| \ge 1/q - 10^i|\eta| \ge 1/2q$ . However, if  $||10^it|| < 1/20$  then  $||10^{i+1}t|| = 10||10^it||$ . Thus, for any interval  $\mathcal{I} \subseteq [0, k/3]$  of length  $\log q/\log 10$ , there must be some integer  $i \in \mathcal{I}$  such that  $||10^i(a/q + \eta)|| > 1/200$ . This implies that

$$\sum_{i=0}^{k} \left\| 10^{i} \left( \frac{a}{q} + \eta \right) \right\|^{2} \ge \frac{1}{10^{5}} \left\lfloor \frac{\log Y}{3 \log q} \right\rfloor.$$

Substituting this into the bound for F, and recalling we assume  $q < Y^{1/3}$  gives the result.

<span id="page-33-0"></span>**Lemma 10.2** (Markov moment bound). Let J be a positive integer. Let  $\lambda_{t,J}$  be the largest eigenvalue of the  $10^J \times 10^J$  matrix  $M_t$ , given by

$$(M_t)_{i,j} = \begin{cases} G(a_1, \dots, a_{J+1})^t, & \text{if } i - 1 = \sum_{\ell=1}^J a_{\ell+1} 10^{\ell-1}, \ j - 1 = \sum_{\ell=1}^J a_{\ell} 10^{\ell-1} \\ & \text{for some } a_1, \dots, a_{J+1} \in \{0, \dots 9\}, \\ 0, & \text{otherwise,} \end{cases}$$

where

$$G(t_0, \dots, t_J) = \sup_{|\gamma| \le 10^{-J-1}} \frac{1}{9} \left| \frac{e(\sum_{j=0}^J t_j 10^{-j} + 10\gamma) - 1}{e(\sum_{j=0}^J t_j 10^{-j-1} + \gamma) - 1} - e(\sum_{j=0}^J \frac{a_0 t_j}{10^{j+1}} + a_0 \gamma) \right|.$$

Then we have that

$$\sum_{0 \leq a < 10^k} F_{10^k} \Big(\frac{a}{10^k}\Big)^t \ll_{J,t} \lambda_{t,J}^k.$$

*Proof.* We recall the product formula (10.3) with  $Y = 10^k$ 

$$F_Y(\theta) = \prod_{i=1}^k \frac{1}{9} \left| \frac{e(10^i \theta) - 1}{e(10^{i-1} \theta) - 1} - e(a_0 10^{i-1} \theta) \right|,$$

where we interpret the term in parentheses as 9 if  $||10^{i-1}\theta|| = 0$ . Writing  $\theta = \sum_{i=1}^{k} t_i 10^{-i}$  for  $t_i \in \{0, \dots, 9\}$ , we see that the  $(k-j)^{th}$  term in the product depends only on  $t_{k-j}, \dots, t_k$ . Moreover, the value of the term is mainly dependent on the first few of these digits by continuity. Thus we may approximate the absolute

value of  $F_Y(\theta)$  by a product where the  $j^{th}$  term depends only on  $t_j, \ldots, t_{j+J}$  for some constant J. Explicitly, we have

$$F_Y\left(\sum_{i=1}^k \frac{t_i}{10^i}\right) \le \prod_{i=1}^k \sup_{|\gamma| \le 10^{-J-1}} \frac{1}{9} \left| \frac{e(\sum_{j=0}^J \frac{t_{i+j}}{10^j} + 10\gamma) - 1}{e(\sum_{j=0}^J \frac{t_{i+j}}{10^{j+1}} + \gamma) - 1} - e\left(a_0 \sum_{j=0}^J \frac{t_{i+j}}{10^{j+1}} + a_0\gamma\right) \right|$$

$$= \prod_{i=1}^k G(t_i, \dots, t_{i+J}),$$

where we put  $t_i = 0$  for j > k.

With this formulation we can interpret the above bound in terms of the probability of a walk on  $\{0, \ldots, 9, \infty\}^k$ . Let  $t \in \mathbb{R}$  be given. Consider an order-J Markov chain  $X_1, X_2, \ldots$  where for  $a, a_1, \ldots, a_n \in \{0, \ldots, 9\}$  we have for n > J

$$\mathbb{P}(X_n = a | X_{n-i} = a_i \text{ for } 1 \le i \le J) = cG(a, a_1, a_2, \dots, a_J)^t$$

for some suitably small constant c (so that the probability that  $X_n \in \{0, ..., 9\}$  is less than 1). To make this a genuine Markov chain we choose the probability that  $X_n = \infty$  given  $X_{n-1}, ..., X_{n-J}$  to be such that the probabilities add up to 1, and if  $X_n = \infty$  then we have that  $X_{n+1} = \infty$  with probability 1.

Then we have that

$$F_Y \left( \sum_{i=1}^k \frac{a_i}{10^{i-1}} \right)^t \le c^{-k} \mathbb{P}(X_i = a_{k+J+1-i} \text{ for } J < i \le k+J | X_1 = \dots = X_J = 0).$$

The sum (over all paths in  $\{0,\ldots,9\}^k$ ) of the probabilities of paths is a linear combination of the entries in the  $k^{th}$  power of the transition matrix restricted to  $\{0,\ldots,9\}$ . Thus such a moment estimate is a linear combination of the  $k^{th}$  power of the eigenvalues of this matrix. This allows us to estimate any moment of  $F_Y(a/Y)$  over  $a \in [0,Y)$  uniformly for all k by performing a finite eigenvalue calculation. In particular, this gives us a (arbitrarily good as J increases) numerical approximation to the distribution function of  $F_Y$ .

Explicitly, let  $M_t$  be the  $10^J \times 10^J$  matrix given by

$$(M_t)_{i,j} = \begin{cases} G(a_1, \dots, a_{J+1})^t, & \text{if } i - 1 = \sum_{\ell=1}^J a_{\ell+1} 10^{\ell-1}, \ j - 1 = \sum_{\ell=1}^J a_{\ell} 10^{\ell-1} \\ & \text{for some } a_1, \dots, a_{J+1} \in \{0, \dots, 9\}, \\ 0, & \text{otherwise,} \end{cases}$$

and let  $\lambda_{t,J}$  be the absolute value of the largest eigenvalue of  $M_t$ . Since  $G(t_1,\ldots,t_{J+1})>0$  for all  $t_1,\ldots,t_{J+1}$ , we have that  $M_t$  is irreducible, and so each eigenspace corresponding to an eigenvalue of modulus  $\lambda_{t,J}$  has dimension 1 by the Perron-Frobenius Theorem. Let  $(M_t)_{i,j}=m_{i,j}$ . By expanding out the  $k^{th}$  power, we have

$$(M_t^k)_{i,j} = \sum_{i_1,\dots,i_{k-1} \in \{0,\dots,10^J - 1\}} m_{i,i_1} m_{i_1,i_2} \cdots m_{i_{k-1},j}.$$

We recall that  $m_{i,j} = 0$  unless there is  $a_1, \ldots, a_{J+1} \in \{0, \ldots, 9\}$  such that

$$i-1 = a_2 + 10a_3 + \dots + 10^{J-1}a_{J+1},$$
  
 $i-1 = a_1 + 10a_2 + \dots + 10^{J-1}a_J.$ 

Thus the product  $m_{i,i_1}m_{i_1,i_2}\cdots m_{i_{k-1},j}$  is non-zero only if there are  $a_1,\ldots,a_{k+J}\in\{0,\ldots,9\}$  such that

$$j - 1 = a_1 + 10a_2 + \dots + 10^{J-1}a_J,$$

$$i_{k-1} - 1 = a_2 + 10a_3 + \dots + 10^{J-1}a_{J+1},$$

$$\vdots$$

$$i_1 - 1 = a_k + 10a_{k+1} + \dots + 10^{J-1}a_{J+k-1},$$

$$i - 1 = a_{k+1} + 10a_{k+2} + \dots + 10^{J-1}a_{J+k}.$$

If this is the case then we have

$$m_{i,i_1}m_{i_1,i_2}\cdots m_{i_{k-1},j} = \prod_{i=1}^k G(a_i,a_{i+1},\ldots,a_{i+J})^t.$$

Thus, fixing i=1 so that  $a_{k+1}=\cdots=a_{J+k}=0$ , and summing over j, we have that

$$\sum_{j=0}^{10^{J}-1} (M_t^k)_{1,j} = \sum_{\substack{i_1,\dots,i_{k-1},j \in \{0,\dots,10^{J}-1\}\\ a_1,\dots,a_k \in \{0,\dots,9\}\\ a_{k+1}=\dots=a_{k+J}=0}} G(a_1,\dots,a_{J+1})^t \cdots G(a_k,\dots,a_{k+J})^t$$

$$\geq \sum_{a=0}^{10^k-1} F_Y \left(\frac{a}{10^k}\right)^t.$$

On the other hand, by the eigenvalue expansion of  $M_t$ , we have

$$\sum_{j=0}^{10^J - 1} (M_t^k)_{1,j} \ll_{t,J} \lambda_{t,J}^k.$$

This gives the result.

<span id="page-35-0"></span>**Lemma 10.3** ( $\ell^1$  bound). We have for any  $k \in \mathbb{N}$ 

$$\sum_{\mathbf{t} \in \{0,\dots,9\}^k} \prod_{i=1}^k G(t_i,\dots,t_{i+4}) \ll 10^{27k/77}.$$

In particular, we have for  $Y_1 \simeq Y_2 \simeq Y_3$ 

$$\sup_{\beta \in \mathbb{R}} \sum_{a < Y_1} F_{Y_2} \left( \beta + \frac{a}{Y_3} \right) \ll Y_1^{27/77},$$

and

$$\int_0^1 F_Y(t)dt \ll \frac{1}{Y^{50/77}}.$$

Here  $27/77 \approx 0.35$  is slightly larger than 1/3, and  $50/77 \approx 0.65$ .

*Proof.* This follows from Lemma 10.2 and a numerical bound on  $\lambda_{1,4}$ . Specifically, by Lemma 10.2 taking J=4 we find

<span id="page-36-2"></span>(10.4) 
$$\sum_{\mathbf{t} \in \{0,\dots,9\}^k} \prod_{i=1}^{k-4} G(t_i,\dots,t_{i+J}) \le \sum_j (M_1^{k-4})_{1,j} \ll \lambda_{1,4}^k.$$

A numerical calculation<sup>2</sup> reveals that

$$\lambda_{1.4} < 2.24190 < 10^{27/77}$$

for all choices of  $a_0 \in \{0, ..., 9\}$ . Thus, letting  $Y = 10^k$  we have  $\lambda_{1,4}^k < Y^{27/77}$ , which gives the first result.

For the second bound, let  $U_1 = \max(1, Y_3/Y_2)$ . Since  $Y_3 \times Y_2$ , we have  $U_1 \ll 1$ . Any  $a < Y_1$  can be written as  $a = a_1 + U_1 a_2 + Y_3 a_3$  for some  $0 \le a_1 < U_1 \ll 1$ ,  $0 \le a_2 < Y_3/U_1 = \min(Y_3, Y_2)$  and  $0 \le a_3 < Y_1/Y_3 \ll 1$ . Since there are O(1) choices of  $a_1, a_3$  and these can be absorbed into the supremum over  $\beta$ , we see that it suffices to show

<span id="page-36-3"></span>
$$\sup_{\beta \in \mathbb{R}} \sum_{a_2 < \min(Y_2, Y_3)} F_{Y_2} \left( \beta + \frac{a_2}{Y_2} \right) \ll Y_2^{27/77}.$$

Since  $F_{Y_2} \ge 0$  we can extend the summation to  $a_2 < Y_2$ . Thus without loss of generality we may assume that  $Y_1 = Y_2 = Y_3 = Y = 10^k$ . We see that

(10.6) 
$$F_Y\left(\sum_{i=1}^k \frac{t_i}{10^i} + \eta\right) \le \prod_{i=1}^{k-4} \left(G(t_i, \dots, t_{i+4}) + O(10^{i-1}\eta)\right)$$
$$= (1 + O_J(Y\eta)) \prod_{i=1}^{k-4} G(t_i, \dots, t_{i+4}).$$

<span id="page-36-1"></span>Here we used the fact that  $G(t_i, \ldots, t_{i+4})$  is bounded away from 0 for all  $t_1, \ldots, t_k \in \{0, \ldots, 9\}$  since it is the maximal absolute value of a trigonometric polynomial over an interval. Since F is periodic modulo 1 we see that

$$\sup_{\beta \in \mathbb{R}} \sum_{\mathbf{t} \in \{0, \dots, 9\}^k} F_Y \left( \sum_{i=1}^k \frac{t_i}{10^i} + \beta \right) = \sup_{\eta \in [0, Y^{-1}]} \sum_{\mathbf{t} \in \{0, \dots, 9\}^k} F_Y \left( \sum_{i=1}^k \frac{t_i}{10^i} + \eta \right),$$

and so the second bound of the lemma follows from (10.6), (10.4) and (10.5) on letting  $a = \sum_{i=1}^{k} t_i/10^i$ . For the final bound we integrate (10.6) over  $\eta \in [0, Y^{-1}]$  and sum over  $t_1, \ldots, t_k \in \{0, \ldots, 9\}$ , giving

$$\int_{0}^{1} F_{Y}(t)dt = \sum_{a=0}^{Y-1} \int_{0}^{1/Y} F_{Y}(a/Y + \eta)d\eta$$

$$\ll \frac{1}{Y} \sum_{\mathbf{t} \in \{0, \dots, 9\}^{k}} \prod_{i=1}^{k-4} G(t_{i}, \dots, t_{i+4})$$

$$\ll \frac{1}{Y^{50/77}}.$$

<span id="page-36-0"></span> $<sup>^2</sup>$ A Mathematica® file detailing this computation is included with this article on arxiv.org.

<span id="page-37-3"></span>Lemma 10.4  $(235/154^{th} \text{ moment bound})$ . We have that

$$\#\left\{0 \le a < Y : F_Y\left(\frac{a}{Y}\right) \sim \frac{1}{B}\right\} \ll B^{235/154} Y^{59/433}.$$

Here  $235/154 \approx 1.5$  and  $59/433 \approx 0.14$ . We recall that  $n \sim X$  means that X/10 < n < X.

*Proof.* This follows from Lemma 10.2 and a numerical bound for  $\lambda_{235/154,4}$ . Explicitly, we take J=4 and  $Y=10^k$ . By Lemma 10.2 we have

$$\#\left\{0 \le a < Y : F_Y\left(\frac{a}{Y}\right) \sim \frac{1}{B}\right\} \le B^{235/154} \sum_{0 \le a < Y} F_Y\left(\frac{a}{Y}\right)^{235/154}$$
$$\ll B^{235/154} \lambda_{235/154,4}^k.$$

A numerical calculation<sup>3</sup> reveals that

$$\lambda_{235/154.4} < 1.36854 < 10^{59/433}$$

for all choices of  $a_0 \in \{0, ..., 9\}$ . Substituting this in the bound above gives the result.

<span id="page-37-0"></span>Lemma 10.5 (Large sieve estimates). We have

$$\sup_{\beta \in \mathbb{R}} \sum_{a \le q} \sup_{|\eta| < \delta} F_Y \left( \frac{a}{q} + \beta + \eta \right) \ll \left( 1 + \delta q \right) \left( q^{27/77} + \frac{q}{Y^{50/77}} \right),$$

$$\sup_{\beta \in \mathbb{R}} \sum_{q \le Q} \sum_{\substack{0 < a < q \\ (a, b) = 1}} \sup_{|\eta| < \delta} F_Y \left( \frac{a}{q} + \beta + \eta \right) \ll \left( 1 + \delta Q^2 \right) \left( Q^{54/77} + \frac{Q^2}{Y^{50/77}} \right),$$

and for any integer d, we have

$$\sup_{\beta \in \mathbb{R}} \sum_{\substack{q \le Q \\ d \mid q \ (a,q) = 1}} \sup_{0 < a < q} F_Y\left(\frac{a}{q} + \beta + \eta\right) \ll \left(1 + \frac{\delta Q^2}{d}\right) \left(\left(\frac{Q^2}{d}\right)^{27/77} + \frac{Q^2}{dY^{50/77}}\right).$$

*Proof.* For each  $a \leq q$ , let  $|\eta_a|$  maximize  $F_U(a/q + \eta)$  over  $|\eta| < \delta$ . Since the fractions a/q are all separated from one another by at least 1/q, we have for any t

<span id="page-37-2"></span>
$$\#\left\{a \le q : \eta_a + \frac{a}{q} \in \left[t - \frac{1}{2q}, t + \frac{1}{2q}\right]\right\} \ll 1 + q\delta.$$

Thus, considering  $t = b/q - \beta$ , we see that

(10.7) 
$$\sum_{a \le q} \sup_{|\eta| < \delta} F_U\left(\frac{a}{q} + \beta + \eta\right) \ll (1 + q\delta) \sum_{b \le q} \sup_{|\eta| \le 1/2q} F_U\left(\frac{b}{q} + \eta\right).$$

We have that

$$F_U(t) = F_U(s) + \int_s^t F_U'(v)dv.$$

Thus integrating over  $s \in [t - \gamma, t + \gamma]$  for some  $\gamma > 0$ , we have

$$F_U(t) \ll \frac{1}{\gamma} \int_{t-\gamma}^{t+\gamma} F_U(s) ds + \int_{t-\gamma}^{t+\gamma} |F'_U(s)| ds.$$

<span id="page-37-1"></span> $<sup>^3\</sup>mathrm{A}$  Mathematica® file detailing this computation is included with this article on <code>arxiv.org</code>.

This implies that

$$\sup_{|\eta| \le \gamma} F_U(t+\eta) \ll \frac{1}{\gamma} \int_{t-2\gamma}^{t+2\gamma} F_U(s) ds + \int_{t-2\gamma}^{t+2\gamma} |F_U'(s)| ds.$$

Taking  $\gamma = 1/2q$ , we obtain

$$\sum_{b \leq q} \sup_{|\eta| \leq 1/2q} F_U\left(\frac{b}{q} + \eta\right) \ll \sum_{b \leq q} \left(Q \int_{b/q - 1/q}^{b/q + 1/q} F_U(s) ds + \int_{b/q - 1/q}^{b/q + 1/q} |F'_U(s)| ds\right) \\
\ll q \int_0^1 F_U(t) dt + \int_0^1 |F'_U(t)| dt.$$

<span id="page-38-2"></span>Writing  $U = 10^u$  and  $n = \sum_{i=0}^{u-1} n_i 10^i$ , we see that

$$|F'_U(t)| = \frac{2\pi}{9^u} \Big| \sum_{n < 10^u} n \mathbf{1}_{\mathcal{A}}(n) e(nt) \Big|.$$

Writing  $n = \sum_{j=0}^{u-1} n_j 10^{j-1}$  and using the triangle inequality, we have

$$|F'_{U}(t)| \leq \frac{2\pi}{9^{u}} \sum_{j=0}^{u-1} 10^{j} \Big| \sum_{0 \leq n_{j} < 10} n_{j} \mathbf{1}_{\mathcal{A}}(n_{j}) e(n_{j} 10^{j} t) \Big| \prod_{0 \leq i \leq u-1} \Big| \sum_{0 \leq n_{i} < 10} \mathbf{1}_{\mathcal{A}}(n_{i}) e(n_{i} 10^{i} t) \Big|$$

$$\ll \frac{10^{u}}{9^{u}} \sup_{j \leq u} \prod_{0 \leq i \leq u-1} \Big| \sum_{0 \leq n_{i} < 10} \mathbf{1}_{\mathcal{A}}(n_{i}) e(n_{i} 10^{i} t) \Big|.$$

We recall the function G from Lemma 10.2. Since  $G(t_1, \ldots, t_{1+J})$  is bounded away from 0, we see that for  $\eta \ll U^{-1}$ 

$$\left| F_U' \left( \sum_{i=1}^u \frac{t_i}{10^i} + \eta \right) \right| \ll U \prod_{i=1}^u \left( G(t_i, \dots, t_{i+J}) + O(10^i \eta) \right)$$
$$\ll (U + O(U^2 \eta)) \prod_{i=1}^u G(t_i, \dots, t_{i+J}).$$

Thus, integrating over  $\eta \in [0, U^{-1}]$ , taking J = 4, and using Lemma 10.3, we obtain

<span id="page-38-1"></span>(10.9) 
$$\int_0^1 |F_U'(t)| dt \ll \sum_{\mathbf{t} \in \{0,\dots,9\}^u} \prod_{i=1}^u G(t_i,\dots,t_{i+4}) \ll U^{27/77}.$$

By Lemma 10.3 we have

(10.10) 
$$\int_0^1 F_U(t)dt \ll \frac{1}{U^{50/77}}$$

Combining (10.10), (10.9), (10.8) and (10.7), we obtain

<span id="page-38-0"></span>
$$\sum_{a < q} \sup_{|\eta| < \delta} F_U\left(\frac{a}{q} + \beta + \eta\right) \ll \left(1 + \delta q\right) \left(U^{27/77} + \frac{q}{U^{50/77}}\right).$$

Combining this with the trivial bound

$$F_Y(t) \leq F_U(t)$$

for  $U \leq Y$ , and choosing U maximally subject to  $U \leq q$  and  $U \leq Y$  gives the first result of the lemma.

The other bounds follow from entirely analogous arguments. In particular we note that for (a, q) = 1, q < Q, the numbers a/q are separated from one another by 1/Q<sup>2</sup> , and those with d|q are separated from each other by d/Q<sup>2</sup> , so we have the equivalent of [\(10.7\)](#page-37-2) with δq replaced by δQ<sup>2</sup> or δQ2/d and |η| ≤ 1/2q replaced by |η| ≤ 1/2Q<sup>2</sup> or |η| ≤ d/2Q<sup>2</sup> .

<span id="page-39-0"></span>Lemma 10.6 (Hybrid Bounds). Let E ≥ 1. Then we have

$$\sum_{\substack{a \le q \\ (\eta + a/q)Y \in \mathbb{Z}}} F_Y \left(\frac{a}{q} + \eta\right) \ll (qE)^{27/77} + \frac{qE}{Y^{50/77}},$$

$$\sum_{\substack{q < Q \\ d \mid q}} \sum_{\substack{a \le q \\ (a,q)=1}} \sum_{\substack{|\eta| \le E/Y \\ (\eta + a/q)Y \in \mathbb{Z}}} F_Y \left(\frac{a}{q} + \eta\right) \ll \left(\frac{Q^2E}{d}\right)^{27/77} + \frac{Q^2E}{dY^{50/77}}.$$

In the above lemma, we emphasize that a, q, d are all integers, bu the summation over η is over real numbers which are well-spaced from the condition Y (η+a/q) ∈ Z.

Proof. We first note that the summand a/q + η runs through fractions b/Y with |b| ≤ E + Y since we have the condition (η + a/q)Y ∈ Z. Each fraction b/Y is represented O(1 + min(qE/Y, q)) times, since if a1/q + η<sup>1</sup> = a2/q + η<sup>2</sup> then a<sup>2</sup> = a<sup>1</sup> + O(qE/Y ) and η<sup>2</sup> is determined by a1, a2, η1. There are O(1 + E/Y ) choices of b giving the same fraction (mod 1), and since F<sup>Y</sup> is periodic (mod 1) these all give the same value of F<sup>Y</sup> (b/Y ). Thus we may consider only b < Y with each fraction b/Y occurring O((1 + E/Y ) min(qE/Y, q)) times. Thus we see that if 10qE ≥ Y then

$$\sum_{a \le q} \sum_{\substack{|\eta| \le E/Y \\ (\eta + a/q)Y \in \mathbb{Z}}} F_Y\left(\frac{a}{q} + \eta\right) \ll \min\left(\frac{qE}{Y}, q\right) \left(1 + \frac{E}{Y}\right) \sum_{0 \le b < Y} F_Y\left(\frac{b}{Y}\right)$$
$$\ll \frac{qE}{Y} \sum_{0 \le b < Y} F_Y\left(\frac{b}{Y}\right).$$

In this case the result now follows from Lemma [10.3.](#page-35-0) Thus we may assume qE < Y /10.

Using the product formula [\(10.3\)](#page-32-3), we have for Y ≥ UV powers of 10

$$F_Y(\theta) = F_U(\theta)F_V(U\theta)F_{Y/UV}(UV\theta).$$

We also have the trivial bound F<sup>V</sup> (Uθ) ≤ 1 of [\(10.1\)](#page-32-4). For UV ≤ Y and |η| < E/Y these give

$$F_Y\left(\frac{a}{q} + \eta\right) \le F_{Y/UV}\left(\frac{UVa}{q} + UV\eta\right) \sup_{|\gamma| \le E/Y} F_U\left(\frac{a}{q} + \gamma\right).$$

We choose V and then U to be the largest powers of 10 such that V ≤ Y /qE and U ≤ Y /V E. Note that this choice gives U, V ≥ 1 since qE < Y /10 and q, E ≥ 1. Thus

$$\sum_{\substack{a \leq q \\ (\eta + a/q)Y \in \mathbb{Z}}} F_Y\left(\frac{a}{q} + \eta\right) \leq \sum_{\substack{a \leq q \\ |\gamma| \leq E/Y}} F_U\left(\frac{a}{q} + \gamma\right) \sum_{\substack{|\eta| \leq E/Y \\ (\eta + a/q)Y \in \mathbb{Z}}} F_{Y/UV}\left(\frac{UVa}{q} + UV\eta\right)$$

$$\leq \Sigma_1 \Sigma_2,$$

where

$$\Sigma_{1} = \sum_{a \leq q} \sup_{|\gamma| \leq E/Y} F_{U}\left(\frac{a}{q} + \gamma\right),$$

$$\Sigma_{2} = \sup_{\beta \in \mathbb{R}} \sum_{\substack{|\eta| \leq E/Y\\Y(\eta + \beta) \in \mathbb{Z}}} F_{Y/UV}\left(UV\beta + UV\eta\right)$$

$$\leq \sup_{\beta' \in \mathbb{R}} \sum_{a \leq 2E} F_{Y/UV}\left(\beta' + \frac{UVa}{Y}\right).$$

Since we chose U and V maximally, we have  $V \ge Y/10qE$ , so  $q/100 \le U \le 10q$ . Since qE < Y/10, we may extend the supremum in  $\Sigma_1$  to  $\gamma \le 1/10q$  for an upper bound. Thus, by Lemma 10.5 we have

$$\Sigma_1 \ll q^{27/77}$$
.

Similarly, since  $Y/UV \approx E$ , by Lemma 10.3 we have

$$\Sigma_2 \ll E^{27/77}$$
.

Putting this together gives the first result.

The second bound follows from an entirely analogous argument. We first split the argument depending on whether  $Q^2E/d \geq Y/10$  or not, and use the final bound of Lemma 10.5 instead of the first bound to handle  $\Sigma_2$ .

The argument giving the first bound of Lemma 10.6 is essentially sharp if the  $\ell^1$  bounds used in the proof are sharp and if q is a divisor of a power of 10 or if  $QE \geq Y$ . When  $QE \leq Y^{1-\epsilon}$  and q is not a divisor of a power of 10, however, we trivially bounded a factor  $F_V(U(a/q+\eta))$  by 1 in the proof, which we expect not to be tight. Lemma 10.7 below allows us to obtain superior bounds (in certain ranges) provided the denominators do not have large powers of 2 or 5 dividing them.

<span id="page-40-0"></span>**Lemma 10.7** (Alternative Hybrid Bound). Let  $D, E, Y, Q_1 \ge 1$  be integral powers of 10 with  $DE \ll Y$ . Let  $q_1 \sim Q_1$  with  $(q_1, 10) = 1$  and let  $d \sim D$  satisfy  $d|10^u$  for some  $u \ge 0$ . Let

$$S = S(d,q_1,Q_2,E,Y) = \sum_{\substack{q_2 \sim Q_2 \\ (q_2,10) = 1}} \sum_{\substack{a < dq_1q_2 \\ (a,dq_1q_2) = 1}} \sum_{\substack{|\eta| \leq E/Y \\ (\eta+a/q_1q_2d)Y \in \mathbb{Z}}} F_Y \Big(\frac{a}{dq_1q_2} + \eta\Big).$$

Then we have

$$S \ll (DE)^{27/77} (Q_1 Q_2^2)^{1/21} + \frac{E^{5/6} D^{3/2} Q_1 Q_2^2}{V^{10/21}}.$$

In particular, if q = dq' with (q', 10) = 1 and  $d|10^u$  for some integer  $u \ge 0$ , then we have

$$\sum_{\substack{a < q \\ (a,q)=1}} \sum_{\substack{|\eta| \le E/Y \\ (\eta+a/q)Y \in \mathbb{Z}}} F_Y\left(\frac{a}{q} + \eta\right) \ll (dE)^{27/77} q^{1/21} + \frac{E^{5/6} d^{3/2} q}{Y^{10/21}}.$$

For example, if (q, 10) = 1 and qE is a sufficiently small power of Y, then we improve the first bound  $(qE)^{27/77}$  of Lemma 10.6 in the q-aspect to  $E^{27/77}q^{1/21}$ . This improvement is important for our later estimates.

*Proof.* Choose  $E' \times E$  and  $D' \times D$  with  $E', D' \geq 1$  integral powers of 10 such that  $E'D' \leq Y$ . Let V be the largest integral power of 10 such that  $V^2 \leq Y/D'E'$ . Since  $D'E' \leq Y$  we have that  $V \geq 1$ . Let  $d = d_1d_2d_3$  where  $d_3 = (d, D')$  and  $d_2d_3 = (d, VD')$ .

By the periodicity of F modulo one, the fact  $(q_1q_2, d) = 1$ , and the Chinese remainder theorem, we have

$$\sum_{\substack{a < dq_1q_2 \\ (a,dq_1q_2) = 1}} \sum_{\substack{|\eta| \le E/Y \\ (\eta + a/q_1q_2d)Y \in \mathbb{Z}}} F_Y \left(\frac{a}{dq_1q_2} + \eta\right)$$

(10.11)

$$= \sum_{\substack{a' < q_1 q_2 \\ (a', q_1 q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1 b_2 + d_1 d_2 b_3, d) = 1}} \sum_{\substack{b_3 < d_3 \\ (a', q_1 q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1 b_2 + d_1 d_2 b_3, d) = 1}} \sum_{\substack{q < E/Y}} F_Y \left( \frac{a'}{q_1 q_2} + \frac{b_1}{d_1 d_2 d_3} + \frac{b_2}{d_2 d_3} + \frac{b_3}{d_3} + \eta \right),$$

where the dash on  $\sum'$  indicates that  $\eta$  is summed over all reals satisfying

$$\left(\eta + \frac{a'}{q_1 q_2} + \frac{b_1}{d_1 d_2 d_3} + \frac{b_2}{d_2 d_3} + \frac{b_3}{d_3}\right) Y \in \mathbb{Z}.$$

By (10.3), we have  $F_{E'D'V^2}(t) = F_{D'}(t)F_{V^2}(D't)F_{E'}(D'V^2t)$ . Since  $D'E'V^2 \leq Y$ , we have  $F_Y(t) \leq F_{D'E'V^2}(t)$ . Thus, since F is periodic modulo 1 and  $d_3|D'$  and  $d_2d_3|VD'$ , we have

$$F_Y \left( \frac{a'}{q_1 q_2} + \frac{b_1}{d_1 d_2 d_3} + \frac{b_2}{d_2 d_3} + \frac{b_3}{d_3} + \eta \right)$$

$$\leq F_{E'} \left( \beta_1 + D' V^2 \eta \right) \sup_{|\gamma| \leq E/Y} F_{D'} \left( \beta_2 + \frac{b_3}{d_3} + \gamma \right) F_{V^2} \left( D' \beta_2 + D' \gamma \right),$$

where

$$\beta_1 = D'V^2 \left( \frac{a'}{q_1 q_2} + \frac{b_1}{d_1 d_2 d_3} \right), \qquad \beta_2 = \frac{a'}{q_1 q_2} + \frac{b_1}{d_1 d_2 d_3} + \frac{b_2}{d_2 d_3}.$$

Moreover, by (10.3) and Cauchy-Schwarz, we have

$$F_{V^2}(\theta) = F_V(\theta)F_V(V\theta) \le F_V(\theta)^2 + F_V(V\theta)^2.$$

Since  $d_2d_3|D'V$ , this gives

$$F_{V^2}\Big(D'\beta_2 + D'\gamma\Big) \le F_V\Big(D'\beta_2 + D'\gamma\Big)^2 + F_V\Big(\beta_3 + D'V\gamma\Big)^2.$$

where

$$\beta_3 = \frac{D'Va'}{q_1q_2} + \frac{b_1(D'V/d_2d_3)}{d_1}.$$

These give

$$\begin{split} & \sum_{\substack{a' < q_1q_2 \\ (a',q_1q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1b_2 + d_1d_2b_3, d) = 1}} \sum_{\substack{b_3 < d_3 \\ b_2 < d_2}} \sum_{\substack{b_3 < d_3 \\ b_3 < d_3 \\ (a',q_1q_2) = 1}} F_Y \Big( \frac{a'}{q_1q_2} + \frac{b_1}{d_1d_2d_3} + \frac{b_2}{d_2d_3} + \frac{b_3}{d_3} + \eta \Big) \\ & \ll \sum_1 \sum_{\substack{a' < q_1q_2 \\ (a',q_1q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1b_2 + d_1d_2b_3, d) = 1}} \sum_{\substack{b_3 < d_2 \\ b_3 < d_3 \\ (a',q_1q_2) = 1}} \sup_{\substack{b_1 < d_1 \\ (b_1 + d_1b_2 + d_1d_2b_3, d) = 1}} F_{D'} \Big( \beta_2 + \frac{b_3}{d_3} + \gamma \Big) F_V \Big( D'\beta_2 + D'\gamma \Big)^2 \\ & + \sum_1 \sum_{\substack{a' < q_1q_2 \\ (a',q_1q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1b_2 + d_1d_2b_3, d) = 1}} \sup_{\substack{p_1 < d_1 \\ p_2 < p_2 \\ (b_1 + d_1b_2 + d_1d_2b_3, d) = 1}} F_{D'} \Big( \beta_2 + \frac{b_3}{d_3} + \gamma \Big) F_V \Big( \beta_3 + D'V\gamma \Big)^2, \end{split}$$

where

$$\Sigma_1 = \sup_{\beta \in \mathbb{R}} \sum_{\substack{|\eta| \le E/Y \\ Y(\eta + \beta) \in \mathbb{Z}}} F_{E'} \Big( D'V^2\beta + D'V^2\eta \Big) \le \sup_{\beta' \in \mathbb{R}} \sum_{a \le 2E} F_{E'} \Big( \beta' + \frac{D'V^2a}{Y} \Big).$$

Since  $(d_1d_2d_3, D') = d_3$  and  $(q_1q_2, d) = 1$ , as a',  $b_1$  and  $b_2$  go through all residue classes (mod  $q_1q_2$ ), (mod  $d_1$ ) and (mod  $d_2$ ) respectively subject to  $(a', q_1q_2) = (b_1+d_1b_2, d_1d_2) = 1$ , we see that  $D'\beta_2$  goes through all values of  $c/q_1q_2d_1d_2$  (mod 1) for  $0 < c < q_1q_2d_1d_2$  with  $(c, q_1q_2d_1d_2) = 1$ , and each value is attained exactly once. Similarly, since  $(d_1d_2d_3, D'V) = d_2d_3$ , we see that  $\beta_3$  goes through every value of  $c/q_1q_2d_1$  (mod 1) with  $0 < c < q_1q_2d_1$  and  $(c, q_1q_2d_1) = 1$  exactly once as a goes through the values (mod  $q_1q_2$ ) and  $b_1$  goes through the values (mod  $d_1$ ) with  $(a, q_1q_2) = (b_1, d_1) = 1$ .

Thus we have

$$\sum_{\substack{a' < q_1 q_2 \\ (a', q_1 q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1 b_2 + d_1 d_2 b_3, d) = 1}} \sum_{\substack{\gamma | \leq E/Y}} \sup_{F_{D'}} \left(\beta_2 + \frac{b_3}{d_3} + \gamma\right) F_V \left(D'\beta_2 + D'\gamma\right)^2 \ll \Sigma_2 \Sigma_3,$$

$$\sum_{\substack{a' < q_1 q_2 \\ (a', q_1 q_2) = 1}} \sum_{\substack{b_1 < d_1 \\ (b_1 + d_1 b_2 + d_1 d_2 b_3, d) = 1}} \sum_{\substack{\beta_3 < d_3 \\ (\gamma | q_1 q_2) = 1}} \sup_{\substack{b_1 < d_1 \\ (b_1 + d_1 b_2 + d_1 d_2 b_3, d) = 1}} \sup_{\substack{\gamma | \gamma | \leq E/Y}} F_{D'} \left(\beta_2 + \frac{b_3}{d_3} + \gamma\right) F_V \left(\beta_3 + D'V\gamma\right)^2 \ll \Sigma_4 \Sigma_5,$$

where

$$\Sigma_{2} = \sup_{\beta \in \mathbb{R}} \sum_{b_{3} < d_{3}} \sup_{|\gamma| \leq E/Y} F_{D'} \left( \frac{b_{3}}{d_{3}} + \beta + \gamma \right),$$

$$\Sigma_{3} = \sum_{\substack{a_{1} < d_{1}d_{2}q_{1}q_{2} \\ (a_{1},d_{1}d_{2}q_{1}q_{2}) = 1}} \sup_{|\gamma| \leq E/Y} F_{V} \left( \frac{a_{1}}{d_{1}d_{2}q_{1}q_{2}} + D'\gamma \right)^{2},$$

$$\Sigma_{4} = \sup_{\beta \in \mathbb{R}} \sum_{b' < d_{2}d_{3}} \sup_{|\gamma| \leq E/Y} F_{D'} \left( \frac{b'}{d_{2}d_{3}} + \beta + \gamma \right),$$

$$\Sigma_{5} = \sum_{\substack{a_{2} < d_{1}q_{1}q_{2} \\ (a_{2},d_{1}q_{1}q_{2}) = 1}} \sup_{|\gamma| \leq E/Y} F_{V} \left( \frac{a_{2}}{d_{1}q_{1}q_{2}} + D'V\gamma \right)^{2}.$$

We note that only  $\Sigma_3$  and  $\Sigma_5$  depend on  $q_2$ . Thus, summing over  $q_2 \sim Q_2$  with  $(q_2, 10) = 1$  we obtain

<span id="page-43-3"></span>
$$(10.12) \sum_{\substack{q_2 \sim Q_2 \\ (q_2, 10) = 1}} \sum_{\substack{a < dq_1 q_2 \\ (a, dq_1 q_2) = 1}} \sum_{\substack{|\eta| \le E/Y \\ (\eta + a/dq_1 q_2)Y \in \mathbb{Z}}} F_Y \left(\frac{a}{q_1 q_2 d} + \eta\right) \le \Sigma_1 (\Sigma_2 \Sigma_3' + \Sigma_4 \Sigma_5'),$$

where  $\Sigma_1$ ,  $\Sigma_2$  and  $\Sigma_4$  are as above and  $\Sigma_3'$  and  $\Sigma_5'$  are given by

$$\Sigma_3' = \sum_{\substack{q_2 \sim Q_2 \\ (q_2, 10) = 1}} \sum_{\substack{a_1 < d_1 d_2 q_1 q_2 \\ (q_2, 10) = 1}} \sup_{\substack{(a_1, d_1 d_2 q_1 q_2) = 1}} F_V \left( \frac{a_1}{d_1 d_2 q_1 q_2} + D' \gamma \right)^2,$$

<span id="page-43-0"></span>
$$\Sigma_5' = \sum_{\substack{q_2 \sim Q_2 \\ (q_2,10) = 1}} \sum_{\substack{a_2 < d_1 q_1 q_2 \\ (a_2,d_1 q_1 q_2) = 1}} \sup_{|\gamma| \le E/Y} F_V \left( \frac{a_2}{d_1 q_1 q_2} + D'V\gamma \right)^2.$$

Since  $Y/D'V^2 \simeq E \simeq E'$ , by Lemma 10.3 we have

(10.13) 
$$\Sigma_1 \ll E^{27/77}$$
.

We have  $d_2d_3 \leq d \leq D$  and  $DE \ll Y$ , so  $E/Y \ll 1/d_2d_3$ . Thus, by Lemma 10.5, we have

<span id="page-43-1"></span>(10.14) 
$$\Sigma_2 \ll d_3^{27/77},$$

<span id="page-43-2"></span>
$$(10.15) \Sigma_4 \ll (d_2 d_3)^{27/77}.$$

We are left to bound  $\Sigma_3'$  and  $\Sigma_5'$ , which are very similar. Let

$$\Sigma' = \Sigma'(q_1, d_1, d_2) = \sum_{\substack{q_2 \sim Q_2 \\ (q_2, 10) = 1}} \sum_{\substack{a_1 < d_1 d_2 q_1 q_2 \\ (a_1, d_1 d_2 q_1 q_2) = 1}} \sup_{|\gamma| \le D' EV/Y} F_V \left(\frac{a_1}{d_1 d_2 q_1 q_2} + \gamma\right)^2.$$

We note that  $\Sigma'(q_1, d_1, d_2)$  is the same as  $\Sigma'_3$  except we have increased the range of the supremum, and so we have  $\Sigma'_3 \leq \Sigma'(q_1, d_1, d_2)$ . Moreover, we see that  $\Sigma'_5$  is a special case of  $\Sigma'$  with  $d_2 = 1$ , so  $\Sigma'_5 = \Sigma'(q_1, d_1, 1)$ . Thus it will suffice to get suitable bounds on  $\Sigma'$ .

Since  $F_R(\theta) \geq F_V(\theta)$  for  $R \leq V$ , we may replace  $F_V$  with  $F_R$  where  $R = 10^r$  is the largest power of 10 less than  $\min(V, d_1d_2Q_1Q_2^2)$ . Since  $R \leq V$  and  $D'EV/Y \ll 1/V$ , we see all quantities  $\gamma$  occurring in the supremum are of size at most O(1/R). Given any choice of reals  $\eta_{a,q_2} \ll 1/R$  for  $a \leq d_1d_2q_1q_2$  and  $q_2 \sim Q_2$  with  $(a, d_1d_2q_1q_2) = 1$ ,

the numbers  $a/d_1d_2q_1q_2 + \eta_{a,q_2}$  can be arranged into  $O(d_1d_2Q_1Q_2^2/R)$  sets such that all numbers in any set are separated by  $\gg 1/R$ . (Recall that r is chosen such that  $R \leq d_1d_2Q_1Q_2^2$ .) Thus, as in the proof of Lemma 10.5 (specifically the argument leading up to (10.8)), we find that

$$\Sigma' \leq \sum_{\substack{q_2 \sim Q_2 \\ (q_2, 10) = 1}} \sum_{\substack{a < d_1 d_2 q_1 q_2 \\ (a, d_1 d_2 q_1 q_2) = 1}} \sup_{|\eta| \ll 1/R} F_R \left(\frac{a}{d_1 d_2 q_1 q_2} + \eta\right)^2$$

$$\ll d_1 d_2 Q_1 Q_2^2 \int_0^1 F_R(t)^2 dt + \frac{d_1 d_2 Q_1 Q_2^2}{R} \int_0^1 |F_R'(t)| F_R(t) dt.$$

By Parseval we have

$$\int_0^1 F_R(t)^2 dt = \frac{1}{9^{2r}} \sum_{\substack{a \in \mathcal{A} \\ a \le R}} 1 = \frac{1}{9^r},$$

and

$$\int_0^1 F_R'(t)^2 dt = \frac{1}{9^{2r}} \sum_{\substack{a \in \mathcal{A}_1 \\ a < R}} 4\pi^2 a^2 \ll \frac{10^{2r}}{9^r}.$$

Using Cauchy-Schwarz and the above bounds, we obtain

$$\int_0^1 |F_R'(t)| F_R(t) dt \ll \left( \int_0^1 F_R'(t)^2 dt \right)^{1/2} \left( \int_0^1 F_R(t)^2 dt \right) \ll \frac{R}{9^r}.$$

Putting this together gives

$$\Sigma' \ll \frac{d_1 d_2 Q_1 Q_2^2}{9^r}.$$

We recall that  $R = 10^r \sim \min(V, d_1 d_2 Q_1 Q_2^2)$  and  $V \simeq (Y/DE)^{1/2}$ , and note that  $20/21 < \log 9/\log 10$ . This gives

<span id="page-44-0"></span>(10.16) 
$$\Sigma' \ll (d_1 d_2 Q_1 Q_2^2)^{1/21} + d_1 d_2 Q_1 Q_2^2 \left(\frac{Y}{DE}\right)^{-10/21}.$$

This gives a bound for  $\Sigma_3'$  since  $\Sigma_3' \leq \Sigma'$ , and we obtain an analogous bound for  $\Sigma_5'$  with  $d_2$  replaced by 1. Combining (10.16) with our earlier bounds (10.13), (10.14) and (10.15) and substituting these into (10.12) gives

$$\sum_{\substack{q_2 \sim Q_2 \\ (q_2,10)=1}} \sum_{\substack{a < dq_1q_2 \\ (a,dq_1q_2)=1}} \sum_{\substack{|\eta| \le E/Y \\ (\eta+a/dq_1q_2)Y \in \mathbb{Z}}} F_Y \left( \frac{a}{q_1q_2d} + \frac{b}{d} + \eta \right) \\
\ll E^{27/77} \left( D^{27/77} (Q_1Q_2^2)^{1/21} + Q_1Q_2^2 D \left( \frac{Y}{DF} \right)^{-10/21} \right).$$

Simplifying the exponents by noting 1+10/21 < 3/2 and 27/77+10/21 < 5/6 then gives the result.

The second statement of the lemma is simply the case when  $Q_2 = 1$  and  $q = dq_1$ .  $\square$ 

We see that Lemma 8.1 follows immediately from Lemma 10.5, and Lemma 8.2 is the same as Lemma 10.1. Thus we are left to establish Proposition 9.1, Proposition 9.2 and Proposition 9.3, which we do over the next few sections.

### 11. Major arcs

<span id="page-45-0"></span>In this section we establish Proposition 9.1 using the prime number theorem in arithmetic progressions and short intervals, making use of Lemma 10.1.

Proof of Proposition 9.1. We split  $\mathcal{M}$  up as three disjoint sets

$$\mathcal{M} = \mathcal{M}_1 \cup \mathcal{M}_2 \cup \mathcal{M}_3$$

where

$$\mathcal{M}_{1} = \left\{ a \in \mathcal{M} : \left| \frac{a}{X} - \frac{b}{q} \right| \le \frac{(\log X)^{C}}{X} \text{ for some } b, q \le (\log X)^{C}, q \nmid X \right\},$$

$$\mathcal{M}_{2} = \left\{ a \in \mathcal{M} : \frac{a}{X} = \frac{b}{q} + \nu \text{ for some } b, q \le (\log X)^{C}, q \mid X, 0 < |\nu| \le \frac{(\log X)^{C}}{X} \right\},$$

$$\mathcal{M}_{3} = \left\{ a \in \mathcal{M} : \frac{a}{X} = \frac{b}{q} \text{ for some } b, q \le (\log X)^{C}, q \mid X \right\}.$$

By Lemma 10.1 and recalling X is a power of 10, we have

<span id="page-45-3"></span>
$$\sup_{a \in \mathcal{M}_1} \left| S_{\mathcal{A}} \left( \frac{a}{X} \right) \right| = \# \mathcal{A} \sup_{a \in \mathcal{M}_1} F_X \left( \frac{a}{X} \right) \ll \# \mathcal{A} \exp(-\sqrt{\log X}).$$

Using the trivial bound  $S_{\mathcal{R}_X}(\theta) \ll X(\log X)^{\ell}$ , where  $\ell \leq 2/\eta$  and noting  $\#\mathcal{M}_1 \ll (\log X)^{3C}$ , we obtain

(11.1) 
$$\frac{1}{X} \sum_{a \in \mathcal{M}_{+}} S_{\mathcal{A}}\left(\frac{a}{X}\right) S_{\mathcal{R}_{X}}\left(\frac{-a}{X}\right) \ll_{C,\eta} \frac{\#\mathcal{A}}{(\log X)^{C}}.$$

This gives the result for  $\mathcal{M}_1$ .

We now consider  $\mathcal{M}_2$ . Recalling the definition of  $\mathcal{R}_X$ , we have that for n < X

<span id="page-45-1"></span>(11.2) 
$$\Lambda_{\mathcal{R}_X}(n) = \sum_{\substack{n = p_1 \cdots p_\ell \\ p_j \in (X^{a_j}, X^{a_j + \delta}] \text{ for } j < \ell \\ p_\ell \ge X^{\eta/4}, X^{1 - \sum_i a_i - \ell \delta}} \prod_{i=1}^{\ell} \log p_i = \sum_{\substack{n = mp \\ p \ge X^{\eta/4} \\ p \ge X^{1 - \sum_i a_i - \ell \delta}}} \Lambda_{\mathcal{C}}(m) \log p,$$

where  $C = (a_1, a_1 + \delta] \times \cdots \times (a_{\ell-1}, a_{\ell-1} + \delta]$  is the projection of  $\mathcal{R}_X$  onto the first  $\ell - 1$  coordinates. We note the crude bound

<span id="page-45-2"></span>(11.3) 
$$\sum_{m \le X} \frac{\Lambda_{\mathcal{C}}(m)}{m} \le \left(\sum_{n \le X} \frac{\log p}{p}\right)^{\ell-1} \ll (\log X)^{\ell-1}.$$

Let  $\Delta = \lceil \log X \rceil^{-10C-10\ell}$ . We note that if  $a \in \mathcal{M}_2$  then a/X = b/q + c/X for some integers  $b,q,|c| \leq (\log X)^C$  (c is an integer since q|X for the set  $\mathcal{M}_2$ ). We separate the sum  $S_{\mathcal{R}_X}(a/X)$  by putting the prime variable p occurring in (11.2) in short intervals of length  $\Delta x/m$  and in arithmetic progressions (mod q). We note that  $\Lambda_{\mathcal{C}}$  is supported on  $m \leq X^{\sum_i a_i + (\ell-1)\delta} < X^{1-\eta/3}$ , so we can drop the constraints  $p \geq X^{\eta/4}, X^{1-\sum_i a_i - \ell \delta}$  at the cost of some terms with  $mp < X^{1-\eta/12} + X^{1-\delta}$ . Thus

we have

$$\begin{split} \sup_{a \in \mathcal{M}_2} S_{\mathcal{R}_X} \left( \frac{a}{X} \right) &= \sup_{a \in \mathcal{M}_2} \sum_{m < X^{1-\eta/3}} \Lambda_{\mathcal{C}}(m) \sum_{p < X/m} (\log p) e \left( \frac{amp}{X} \right) \\ &+ O_{\ell} \left( \sum_{pm < X^{1-\eta/12} + X^{1-\delta}} (\log X)^{\ell} \right) \\ &= O_{C,\eta} \left( \frac{X}{(\log X)^{4C}} \right) + \sup_{\substack{1 \le b \le q \\ q \le (\log X)^C \\ 0 < |c| \le (\log X)^C}} \sum_{m < X^{1-\eta/3}} \Lambda_{\mathcal{C}}(m) \sum_{r=0}^{q-1} \sum_{0 \le j < \Delta^{-1}} \sum_{0 \le |c| \le (\log X)^C} (\log p) e \left( mp \left( \frac{b}{q} + \frac{c}{X} \right) \right). \end{split}$$

If  $mp = j\Delta X + O(\Delta X)$  and  $p \equiv r \pmod{q}$  we have

$$e\left(mp\left(\frac{b}{q} + \frac{c}{X}\right)\right) = e\left(\frac{brm}{q}\right)e(jc\Delta) + O(\Delta(\log X)^C).$$

By the prime number theorem in short intervals and arithmetic progressions (5.1), for  $m < X^{1-\eta/3}$  and (r,q) = 1 we have

$$\sum_{\substack{p \in [j\Delta X/m, (j+1)\Delta X/m) \\ n \equiv r \pmod{q}}} \log p = \frac{\Delta X}{m\phi(q)} + O_{C,\eta}\left(\frac{\Delta^2 X}{m\phi(q)}\right)$$

Thus

$$\sup_{a \in \mathcal{M}_2} S_{\mathcal{R}_X} \left( \frac{a}{X} \right) = \Delta X \sup_{\substack{b \le q \\ q \le (\log X)^C \\ c \le (\log X)^C}} \sum_{\substack{m < X^{1-\eta/3} \\ m \neq (q)}} \frac{\Lambda_{\mathcal{C}}(m)}{m \phi(q)} \sum_{\substack{1 \le r < q \\ (r,q) = 1}} e\left( \frac{brm}{q} \right) \sum_{1 \le j < \Delta^{-1}} e(j\Delta c)$$

$$+ O_{C,\eta} \left( \frac{X}{(\log X)^{4C}} \right).$$

Finally, since  $c \in \mathbb{Z}$  and  $c \neq 0$  and  $\Delta^{-1} \in \mathbb{Z}$ , we have

$$\sum_{1 \le j < \Delta^{-1}} e(j\Delta c) = -e(c) = -1 = O(1).$$

Using (11.3), this gives

$$\sup_{a \in \mathcal{M}_2} S_{\mathcal{R}_X} \left( \frac{a}{X} \right) \ll \Delta X (\log X)^C \sum_{m < X^{1-\eta/3}} \frac{\Lambda_{\mathcal{C}}(m)}{m} + O_{C,\eta} \left( \frac{X}{(\log X)^{4C}} \right)$$

$$(11.4) \qquad \ll_{C,\eta} \frac{X}{(\log X)^{4C}}.$$

<span id="page-46-0"></span>Note that in the above argument for us to be able to save an arbitrary power of log it was important that we are counting elements with weight  $\Lambda_{\mathcal{R}_X}(n)$  rather than  $\mathbf{1}_{\mathcal{R}_X}(n)$ , and that  $X\nu\in\mathbb{Z}$  for  $a\in\mathcal{M}_2$ .

Using the trivial bounds  $S_{\mathcal{A}}(\theta) \leq \#\mathcal{A}$  and  $\#\mathcal{M}_2 \ll (\log X)^{3C}$  along with (11.4), we obtain

(11.5) 
$$\frac{1}{X} \sum_{a \in \mathcal{M}_2} S_{\mathcal{A}} \left( \frac{a}{X} \right) S_{\mathcal{R}_X} \left( \frac{-a}{X} \right) \ll_{C,\eta} \frac{\# \mathcal{A}}{(\log X)^C}.$$

Finally, we consider  $\mathcal{M}_3$ . By the prime number theorem in arithmetic progressions as above, we have for (r,q)=1 and  $q \leq (\log X)^C$  that

<span id="page-47-1"></span>
$$\sum_{\substack{n < X \\ n \equiv r \pmod{q}}} \Lambda_{\mathcal{R}_X}(n) = \frac{X}{\phi(q)} \sum_{m < X^{1-\eta/3}} \frac{\Lambda_{\mathcal{C}}(m)}{m} + O_{\eta,C}\left(\frac{X}{(\log X)^{4C}}\right)$$
$$= \frac{1}{\phi(q)} \sum_{n \le X} \Lambda_{\mathcal{R}_X}(n) + O_{\eta,C}\left(\frac{X}{(\log X)^{4C}}\right).$$

Thus, for (a,q)=1

$$\begin{split} S_{\mathcal{R}_X} \left( \frac{a}{q} \right) &= \sum_{0 \leq r < q} e \left( \frac{ar}{q} \right) \sum_{\substack{n < X \\ n \equiv r \pmod{q}}} \Lambda_{\mathcal{R}_X}(n) \\ &= \frac{1}{\phi(q)} \Big( \sum_{n < X} \Lambda_{\mathcal{R}_X}(n) \Big) \Big( \sum_{\substack{0 \leq r < q \\ (r,q) = 1}} e \left( \frac{ar}{q} \right) \Big) + O_{\eta,C} \Big( \frac{X}{(\log X)^{4C}} \Big) \\ &= \frac{\mu(q)}{\phi(q)} \sum_{n < X} \Lambda_{\mathcal{R}_X}(n) + O_{\eta,C} \Big( \frac{X}{(\log X)^{4C}} \Big). \end{split}$$

Since  $\mu(q)=0$  for  $q|10^k=X$  unless  $q\in\{1,2,5,10\}$ , using the trivial bounds  $\#\mathcal{M}_3\ll(\log X)^{2C}$  and  $|S_{\mathcal{A}}(a/X)|\leq\#\mathcal{A}$ , we obtain

$$\frac{1}{X} \sum_{a \in \mathcal{M}_3} S_{\mathcal{A}} \left(\frac{a}{X}\right) S_{\mathcal{R}_X} \left(\frac{-a}{X}\right) = \frac{1}{X} \sum_{0 \le b < 10} S_{\mathcal{A}} \left(\frac{b}{10}\right) S_{\mathcal{R}_X} \left(\frac{-b}{10}\right) + O_{C,\eta} \left(\frac{\#\mathcal{A}}{(\log X)^C}\right)$$

$$= \frac{10}{X} \sum_{m \in \mathcal{A}} \sum_{\substack{n < X \\ n \equiv m \pmod{10}}} \Lambda_{\mathcal{R}_X}(n) + O_{C,\eta} \left(\frac{\#\mathcal{A}}{(\log X)^C}\right)$$

$$= \frac{10}{\phi(10)} \left(\frac{1}{X} \sum_{n < X} \Lambda_{\mathcal{R}_X}(n)\right) \#\{m \in \mathcal{A} : (m, 10) = 1\} + O_{C,\eta} \left(\frac{\#\mathcal{A}}{(\log X)^C}\right)$$

$$= \kappa_{\mathcal{A}} \frac{\#\mathcal{A}}{X} \sum_{n < X} \Lambda_{\mathcal{R}_X}(n) + O_{C,\eta} \left(\frac{\#\mathcal{A}}{(\log X)^C}\right).$$
(11.6)

<span id="page-47-2"></span>Thus (11.1), (11.5) and (11.6) gives the result.

**Remark.** We have only needed to use the prime number theorem in arithmetic progressions when the modulus is a small divisor of X, and so has no large prime factors. This means that our implied constants can be taken to be effectively computable since for such moduli we do not need to appeal to Siegel's theorem.

#### 12. Generic minor arcs

<span id="page-47-0"></span>In this section we establish Proposition 9.2 and obtain some bounds on the exceptional set  $\mathcal{E}$  by using the distributional estimates of Lemma 10.4.

<span id="page-48-0"></span>**Lemma 12.1** ( $\ell^2$  bound for primes). We have that

$$\#\Big\{0 \leq a < X: \left|S_{\mathcal{R}}\Big(\frac{a}{X}\Big)\right| \sim \frac{X}{C}\Big\} \ll C^2(\log X)^{O_{\eta}(1)}.$$

*Proof.* This follows from the  $\ell^2$  bound coming from Parseval's identity.

$$\#\left\{0 \le a < X : \left|S_{\mathcal{R}}\left(\frac{a}{X}\right)\right| \ge \frac{X}{10C}\right\} \ll \frac{C^2}{X^2} \sum_{a < X} \left|S_{\mathcal{R}}\left(\frac{a}{X}\right)\right|^2$$
$$= \frac{C^2}{X} \sum_{n < X} \Lambda_{\mathcal{R}}(n)^2$$
$$\ll C^2(\log X)^{O_{\eta}(1)}.$$

<span id="page-48-1"></span>Lemma 12.2 (Generic frequency bounds). Let

$$\mathcal{E} = \left\{ 0 \le a < X : F_X\left(\frac{a}{X}\right) \ge \frac{1}{X^{23/80}} \right\}.$$

Then

$$\#\mathcal{E} \ll X^{23/40-\epsilon},$$

$$\sum_{a \in \mathcal{E}} F_X\left(\frac{a}{X}\right) \ll X^{23/80-\epsilon},$$

and

$$\frac{1}{X} \sum_{\substack{a < X \\ a \notin \mathcal{E}}} \left| F_X \left( \frac{a}{X} \right) S_{\mathcal{R}} \left( \frac{-a}{X} \right) \right| \ll_{\eta} \frac{1}{X^{\epsilon}}.$$

*Proof.* The first bound on the size of  $\mathcal{E}$  follows from using Lemma 10.4 with  $B=X^{23/80}$  and verifying that  $(23\times235)/(80\times154)+59/433<23/40$ . For the second bound we see from Lemma 10.4 that

$$\sum_{a \in \mathcal{E}} F_X\left(\frac{a}{X}\right) \ll \sum_{\substack{j \ge 0 \\ 2^j \le X^{23/80}}} \#\left\{0 \le a < X : F_X\left(\frac{a}{X}\right) \sim 2^{-j}\right\}$$

$$\ll \sum_{\substack{j \ge 0 \\ 2^j \le X^{23/80}}} 2^{(235/154-1)j} X^{59/433}$$

$$\ll X^{59/433+23\times235/(80\times154)-23/80}.$$

and so the calculation above gives the result.

It remains to bound the sum over  $a \notin \mathcal{E}$ . We divide the sum into  $O(\log X)^2$  subsums where we restrict to those a such that  $F_X(a/X) \sim 1/B$  and  $|S_{\mathcal{R}}(a/X)| \sim X/C$  for some  $B \geq X^{23/80}$  and  $C \leq X^2$  (terms with  $C > X^2$  makes a contribution O(1/X)).

This gives

$$\frac{1}{X} \sum_{\substack{a < X \\ a \notin \mathcal{E}}} \left| F_X \left( \frac{a}{X} \right) S_{\mathcal{R}} \left( \frac{-a}{X} \right) \right| \\
\ll \sup_{\substack{X^{23/80} \le B \\ 1 \le C \le X^2}} \frac{(\log X)^2}{X} \sum_{\substack{a < X \\ F_X(a/X) \sim 1/B \\ S_{\mathcal{R}}(-a/X) \simeq X/C}} \left| F_X \left( \frac{a}{X} \right) S_{\mathcal{R}} \left( \frac{-a}{X} \right) \right| + \frac{1}{X^2}.$$

We concentrate on the inner sum. Using Lemmas 10.4 and 12.1 we see that the sum contributes

$$\ll \frac{X}{BC} \# \left\{ a : F_X \left( \frac{a}{X} \right) \sim \frac{1}{B}, \left| S_{\mathcal{R}} \left( \frac{-a}{X} \right) \right| \sim \frac{X}{C} \right\} \\
\ll \frac{X (\log X)^{O_{\eta}(1)}}{BC} \min \left( C^2, B^{235/154} X^{59/433} \right) \\
\ll_{\eta} X^{1+\epsilon} \frac{X^{59/866}}{B^{73/308}}.$$

Here we used the bound  $\min(x,y) \leq x^{1/2}y^{1/2}$  in the last line. In particular, we see this is  $O_{\eta}(X^{1-2\epsilon})$  if  $B \geq X^{23/80}$  on verifying that  $23/80 \times 73/308 > 59/866$ . Substituting this into our bound above gives the result.

#### 13. Exceptional minor arcs

<span id="page-49-0"></span>In this section we reduce Proposition 9.3 to the task of establishing Proposition 13.3 and Proposition 13.4, given below. We do this by making use of the bilinear structure of  $\Lambda_{\mathcal{R}_X}(n)$  which is supported on integers of the form  $n_1n_2$  with  $n_1$  of convenient size, and then showing that if these resulting bilinear expressions are large then the Fourier frequencies must lie in a smaller additively structured set. Propositions 13.3 and 13.4 then show that we have superior Fourier distributional estimates inside such sets. Thus we conclude that the bilinear sums are always small. To make the bilinear bound explicit, we establish the following lemma, from which Proposition 9.3 follows quickly.

<span id="page-49-1"></span>**Lemma 13.1** (Bilinear sum bound). Let  $N, M, Q \ge 1$  and E satisfy  $X^{9/25} \le N \le X^{17/40}$ ,  $Q \le X^{1/2}$ ,  $NM \le 1000X$  and  $E \le 100X^{1/2}/Q$ , and either  $E \ge 1/X$  or E = 0. Let  $\mathcal{F} = \mathcal{F}(Q, E)$  be given by

$$\mathcal{F} = \left\{ a < X : \frac{a}{X} = \frac{b}{q} + \nu \text{ for some } (b, q) = 1 \text{ with } q \sim Q, \ \nu \sim E/X \right\}.$$

Then for any complex 1-bounded complex sequences  $\alpha_n, \beta_m, \gamma_a$  we have

$$\sum_{a \in \mathcal{F} \cap \mathcal{E}} \sum_{\substack{n \sim N \\ m \sim M}} F_X \left(\frac{a}{X}\right) \alpha_n \beta_m \gamma_a e\left(\frac{-anm}{X}\right) \ll \frac{X(\log X)^{O(1)}}{(Q+E)^{\epsilon/10}}.$$

Proof of Proposition 9.3 assuming Lemma 13.1. By symmetry, we may assume that  $\mathcal{I} = \{1, \ldots, \ell_1\}$  for some  $\ell_1 < \ell$ . By Dirichlet's theorem on Diophantine approximation, any  $a \in [0, X)$  has a representation

$$\frac{a}{X} = \frac{b}{q} + \nu$$

for some integers (b,q)=1 with  $q\leq X^{1/2}$  and some real  $|\nu|\leq 1/X^{1/2}q$ . Thus we can divide [0,X) into  $O(\log X)^2$  sets  $\mathcal{F}(Q,E)$  as defined by Lemma 13.1 for different parameters Q, E satisfying  $1\leq Q\leq X^{1/2}$  and E=0 or  $1/X\leq E\leq 100X^{1/2}/Q$ . Moreover, if  $a\notin\mathcal{M}$  then  $a\in\mathcal{F}=\mathcal{F}(Q,E)$  for some Q, E, with  $Q+E\geq (\log X)^C$ . Thus, provided C is sufficiently large compared with A and  $\eta$ , we see it is sufficient to show that

(13.1) 
$$\frac{1}{X} \Big| \sum_{a \in \mathcal{F} \cap \mathcal{E}} S_{\mathcal{A}} \left( \frac{a}{X} \right) S_{\mathcal{R}_X} \left( \frac{-a}{X} \right) \Big| \ll \frac{\# \mathcal{A}}{(Q+E)^{\epsilon/20}}.$$

From the definition (9.1) of  $\Lambda_{\mathcal{R}_X}$  and shape of  $\mathcal{R}_X$  given by Proposition 9.3, we have that for n < X

<span id="page-50-0"></span>
$$\Lambda_{\mathcal{R}_X}(n) = \sum_{\substack{n_1 n_2 p = n \\ X^{\eta/4}, X^{1-\sum_i a_i - \ell \delta} \le p}} \Lambda_{\mathcal{R}_1}(n_1) \Lambda_{\mathcal{R}_2}(n_2) \log p,$$

where  $\mathcal{R}_1$  is the projection of  $\mathcal{R}_X$  onto the first  $\ell_1$  coordinates, and  $\mathcal{R}_2$  is the projection onto the subsequent  $\ell - \ell_1 - 1$  coordinates.

Since  $n_1$ ,  $n_2$ , p and X are integers,  $|\log((X - 1/2)/n_1n_2p)| \gg 1/X$ . Thus, by Perron's formula (see, for example, [10, Chapter 17]), we have for  $n_1, n_2, p < X$ 

$$\frac{1}{(2\pi i)^2} \int_{1/\log X - iX^4}^{1/\log X + iX^4} \left(\frac{X - 1/2}{n_1 n_2 p}\right)^s \frac{ds}{s} = \begin{cases} 1 + O(X^{-2}), & \text{if } n_1 n_2 p < X, \\ O(X^{-2}), & \text{otherwise.} \end{cases}$$

We will use this to remove the constraint  $n=n_1n_2p < X$  in  $S_{\mathcal{R}_X}(-a/X)$ . We first put  $n_1, n_2, p$  into one of  $O(\log X)^3$  intervals of the form (Y/10, Y], and then apply the above estimate. The  $O(X^{-2})$  error term trivially makes a negligible contribution to (13.1). Thus, we see that for C sufficiently large, it suffices to show uniformly over all s with  $\Re(s)=1/\log X$  and all choices of  $N_1, N_2, P$  with  $N_1N_2P \leq 1000X$  and  $P \geq X^{1-\sum_{i=1}^{\ell-1} a_i - \ell \delta}$  that

$$\frac{1}{X} \sum_{\substack{a \in \mathcal{F} \cap \mathcal{E} \\ n_1 \sim N_1 \\ n_2 \sim N_2 \\ p \sim P}} S_{\mathcal{A}} \left(\frac{a}{X}\right) \sum_{\substack{n_1 \sim N_1 \\ n_2 \sim N_2 \\ p \sim P}} \frac{\Lambda_{\mathcal{R}_1}(n_1) \Lambda_{\mathcal{R}_2}(n_2) c_p}{n_1^s n_2^s p^s} e\left(\frac{-anmp}{X}\right) \ll \frac{\#\mathcal{A}}{(Q+E)^{\epsilon/15}},$$

where  $c_p = \log p$  if  $p \geq X^{\eta/4}, X^{1-\sum_i a_i - \ell \delta}$  and 0 otherwise. (The integral over s and the choices of  $N_1, N_2, P$  contribute a factor of  $O(\log X)^4$ , which is acceptable for establishing (13.1) if C is sufficiently large.)

Since  $\Lambda_{\mathcal{R}_1}(n_1)$  is supported on  $n_1 \in [X^{\sum_{i=1}^{\ell_1} a_i}, X^{\sum_{i=1}^{\ell_1} a_i + \ell \delta}]$  and  $\Lambda_{\mathcal{R}_2}(n_2)$  is supported on  $n_2 \geq X^{\sum_{\ell=1}^{\ell-1} a_i}$ , we only need to consider  $N_1 N_2 P \geq X^{1-\ell \delta}$  and  $N_1 \in [X^{\sum_{i=1}^{\ell_1} a_i}, X^{\sum_{i=1}^{\ell_1} a_i + \epsilon/\delta}]$ . But, by assumption,

$$\sum_{i=1}^{\ell_1} a_i \in \left[\frac{9}{25} + \frac{\epsilon}{2}, \frac{17}{40} - \frac{\epsilon}{2}\right] \cup \left[\frac{23}{40} + \frac{\epsilon}{2}, \frac{16}{25} - \frac{\epsilon}{2}\right],$$

so either  $N_1$  or  $N_2P$  lie in  $[X^{9/25}, X^{17/40}]$ . Since  $\Lambda_{\mathcal{R}_1}(n_1), \Lambda_{\mathcal{R}_2}(n_2), \log p \ll_{\ell} (\log X)^{\ell-1}$ ,

<span id="page-51-0"></span>(13.2) 
$$\frac{1}{X} \sum_{a \in \mathcal{F} \cap \mathcal{E}} S_{\mathcal{A}} \left( \frac{a}{X} \right) \sum_{n \sim N} \alpha_n \sum_{m \sim M} \beta_m e \left( \frac{-anm}{X} \right) \ll \frac{\# \mathcal{A}}{(Q + E)^{\epsilon/12}}$$

uniformly over all choices of  $N \in [X^{9/25}, X^{17/40}]$  and  $M \le 1000X/N$  and uniformly over all 1-bounded complex sequences  $\alpha_n, \beta_m$ . (Setting  $\alpha_n = \Lambda_{\mathcal{R}_1}(n)/(\log X)^\ell$  and  $\beta_m = \sum_{pn_2=m, p \sim P, n_2 \sim N_2} \Lambda_{\mathcal{R}_2}(n_2) c_p/(\log X)^\ell$  gives the bound when  $\sum_{i=1}^{\ell_1} a_i \in [9/25 + \epsilon/2, 17/40 - \epsilon/2]$ ; the other case is analogous with  $\alpha_n$  and  $\beta_m$  swapped.)

Finally, let  $\gamma_a$  be the 1-bounded sequence satisfying  $S_A(a/X) = \#A\gamma_a F_X(a/X)$ . After substituting this expression for  $S_A$ , we see that (13.2) follows immediately from Lemma 13.1 for C sufficiently large in terms of  $\eta$ , thus giving the result.  $\square$ 

Thus it remains to establish Lemma 13.1. The key estimate constraining Fourier frequencies to additively structured sets is the following lemma.

<span id="page-51-1"></span>**Lemma 13.2** (Geometry of numbers). Let  $K_0$  be a sufficiently large constant, let  $\mathbf{t} \in \mathbb{R}^3$  with  $\|\mathbf{t}\|_2 = 1$  and let  $N > 1 > \delta > 0$ . Let

$$\mathcal{R} = \{ \mathbf{v} \in \mathbb{R}^3 : \|\mathbf{v}\|_2 \le N, \, |\mathbf{v} \cdot \mathbf{t}| \le \delta \}$$

satisfy  $\#\mathcal{R} \cap \mathbb{Z}^3 \geq \delta K N^2$  for some  $K > K_0$ . Then there exists a lattice  $\Lambda \subset \mathbb{Z}^3$  of rank at most 2 such that

$$\#\{\mathbf{v}\in\Lambda\cap\mathcal{R}\}\geq \frac{\delta KN^2}{2}.$$

If a cuboid  $\mathcal{R} \subseteq \mathbb{R}^3$  of volume V lies in a the region  $|z| \leq \epsilon$ , then it can easily contain rather more than V lattice points from the plane z=0. Lemma 13.2 says that such a situation is essentially the only way a cuboid can contain many lattice points; if any cuboid has substantially more than V lattice points in  $\mathcal{R} \cap \mathbb{Z}^3$ , then these lattice points must come from some lower dimensional linear subspace. The region  $\mathcal{R}$  which we are interested in is a slightly thickened disc through the origin in the plane orthogonal to  $\mathbf{t}$ .

Proof of Lemma 13.2. Let  $\phi : \mathbb{R}^3 \to \mathbb{R}^3$  be the linear map which is a dilation by a factor  $N/\delta$  in the **t**-direction (i.e.  $\phi(\mathbf{v}) = \mathbf{v} + \mathbf{t}(N/\delta - 1)(\mathbf{v} \cdot \mathbf{t})$ .) Let  $\Lambda_1 = \phi(\mathbb{Z}^3) \subset \mathbb{R}^3$  be the lattice which is the image of  $\mathbb{Z}^3$  under  $\phi$ . Since the determinant of a lattice is the volume of the fundamental parallelepiped, we see that  $\det(\Lambda_1) = N/\delta$ .

Let  $\{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$  be a Minkowski-reduced basis of  $\Lambda_1$ . We recall that this means that any  $\mathbf{v} \in \Lambda_1$  can be written uniquely as  $n_1\mathbf{v}_1 + n_2\mathbf{v}_2 + n_3\mathbf{v}_3$  for some  $n_1, n_2, n_3 \in \mathbb{Z}$ , and for any  $n_1, n_2, n_3 \in \mathbb{Z}$  we have

$$||n_1\mathbf{v}_1 + n_2\mathbf{v}_2 + n_3\mathbf{v}_3||_2 \approx \sum_{i=1}^3 ||n_i\mathbf{v}_i||_2,$$

and that  $\|\mathbf{v}_1\|_2 \|\mathbf{v}_2\|_2 \|\mathbf{v}_3\|_2 \approx \det(\Lambda_1) = N/\delta$ . Without loss of generality let  $\|\mathbf{v}_1\|_2 \leq \|\mathbf{v}_2\|_2 \leq \|\mathbf{v}_3\|_2$ .

We now notice that any element of  $\mathcal{R} \cap \mathbb{Z}^3$  is mapped injectively by  $\phi$  to an element of  $\{\mathbf{x} \in \Lambda_1 : \|\mathbf{x}\|_2 \leq 2N\}$ . Thus for a sufficiently large constant C, we have

$$\left\{ \mathbf{n} \in \mathbb{Z}^3 : \sum_{i=1}^3 n_i \mathbf{v}_i \in \phi(\mathcal{R}) \right\} \subseteq \left\{ \mathbf{n} \in \mathbb{Z}^3 : \left\| \sum_{i=1}^3 n_i \mathbf{v}_i \right\|_2 \le 2N \right\}$$
$$\subseteq \left\{ \mathbf{n} \in \mathbb{Z}^3 : |n_i| \le C \frac{N}{\|\mathbf{v}_i\|_2} \right\}.$$

If  $\|\mathbf{v}_3\|_2 > CN$ , then there are no  $\mathbf{n} \in \mathbb{Z}^3$  counted above with  $n_3 \neq 0$ . If instead  $\|\mathbf{v}_3\|_2 \leq CN$  then since  $\|\mathbf{v}_1\|_2 \leq \|\mathbf{v}_2\|_2 \leq \|\mathbf{v}_3\|_2$ , the number of  $\mathbf{n}$  is

$$\ll \frac{C^3 N^3}{\prod_{i=1}^3 \|\mathbf{v}_i\|_2} \ll \frac{N^3}{\det(\Lambda_1)} \ll \delta N^2.$$

Thus in either case there are  $O(\delta N^2)$  points with  $n_3 \neq 0$ . However, by assumption of the lemma we have that K is sufficiently large and

$$\delta KN^2 \le \#\{\mathbf{x} \in \mathbb{Z}^3 \cap \mathcal{R}\} = \#\{\mathbf{x} \in \Lambda_1 : \mathbf{x} \in \phi(\mathcal{R})\}.$$

This means that most of the contribution must come from terms with  $n_3 = 0$ . Indeed, we have

$$\#\{(n_1, n_2) \in \mathbb{Z}^2 : n_1 \mathbf{v}_1 + n_2 \mathbf{v}_2 \in \phi(\mathcal{R})\} = \#\{\mathbf{x} \in \Lambda_1 : \phi(x) \in \mathcal{R}\} - O(\delta N^2)$$
  
  $\geq \delta K N^2 - O(\delta N^2).$ 

We may choose  $K_0$  such that if  $K \ge K_0$  then the right hand side is at least  $\delta K N^2/2$ . Thus, we see if  $\Lambda$  is the lattice  $\phi^{-1}(\mathbf{v}_1)\mathbb{Z} + \phi^{-1}(\mathbf{v}_2)\mathbb{Z}$  then  $\Lambda \subseteq \mathbb{Z}^3$  and

$$\#\{\mathbf{v}\in\Lambda\cap\mathcal{R}\}\geq\delta KN^2/2.$$

We establish Lemma 13.1 assuming two key propositions, Proposition 13.3 and Proposition 13.4, given below. These propositions will be proven over the next two sections

<span id="page-52-0"></span>**Proposition 13.3** (Bound for angles generating lattices). Let  $X, K, N, Q \ge 1$  and  $\delta > 0$ ,  $E \ge 0$  satisfy  $X^{17/40} \le NK$ ,  $\delta \ge N/X$ ,  $E \le 100X^{1/2}/Q$  and  $Q \le X^{1/2}$ . Let  $\mathcal{B}_1 = \mathcal{B}_1(N, K, \delta) \subseteq [0, X)^2$  be the set of pairs  $(a_1, a_2) \in \mathbb{Z}^2$  such that there is a lattice  $\Lambda \subseteq \mathbb{Z}^3$  of rank 2 such that

$$\#\{\mathbf{n} \in \Lambda : |n_1a_1 + n_2a_2 + n_3X| \le \delta X, \|\mathbf{n}\|_2 \le N\} \ge \delta K N^2,$$

and not all of these points lie on a line through the origin. Let  $\mathcal{F} = \mathcal{F}(Q, E)$  be given by

$$\mathcal{F} = \left\{ a < X : \frac{a}{X} = \frac{b}{q} + \nu \text{ for some } (b,q) = 1 \text{ with } q \sim Q, |\nu| \sim E/X \right\}.$$

Then we have

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{(\log X)^5}{(Q+E)^{\epsilon/4}} \frac{X}{NK}.$$

<span id="page-52-1"></span>**Proposition 13.4** (Bound for angles generating lines). Let  $N \geq X^{9/25}$ ,  $\delta \geq N/X$  and  $K \geq 1$ . Let  $\mathcal{B}_2 = \mathcal{B}_2(N, K, \delta) \subseteq [0, X)^2$  be the set of pairs  $(a_1, a_2) \in \mathbb{Z}^2$  such that there exists a line L through the origin such that

$$\#\{\mathbf{n} \in L \cap \mathbb{Z}^3 : |n_1a_1 + n_2a_2 + n_3X| \le \delta X, \|\mathbf{n}\|_2 \le N\} \ge \delta N^2 K.$$

Given  $B \leq X^{23/80}$ , let  $\mathcal{E}' = \mathcal{E}'(B)$  be given by

$$\mathcal{E}' = \left\{ a < X : F_X\left(\frac{a}{X}\right) \sim \frac{1}{B} \right\}.$$

Then we have

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_2(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}'}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{X^{1-\epsilon}}{NK}.$$

Proof of Lemma 13.1 assuming Propositions 13.3 and 13.4. We split  $\mathcal{E}$  into  $O(\log X)$  subsets of the form

$$\mathcal{E}' = \mathcal{E}'(B) = \left\{ a \in [0, X) : F_X\left(\frac{a}{X}\right) \sim \frac{1}{B} \right\}$$

for some  $B \in [1, X^{23/80}]$ . By Cauchy-Schwarz, we have

$$\sum_{a \in \mathcal{F} \cap \mathcal{E}'} \sum_{\substack{n \sim N \\ m \geq M}} F_X\left(\frac{a}{X}\right) \alpha_n \beta_m \gamma_a e\left(\frac{-anm}{X}\right) \ll \Sigma_1^{1/2} \Sigma_2^{1/2},$$

where

$$\begin{split} &\Sigma_1 = \sum_{m \ll X/N} |\beta_m|^2 \ll \frac{X}{N}, \\ &\Sigma_2 = \sum_{m \ll X/N} \Big| \sum_{a \in \mathcal{F} \cap \mathcal{E}'} \sum_{n \sim N} \alpha_n \gamma_a F_X \Big(\frac{a}{X}\Big) e\Big(\frac{-anm}{X}\Big)\Big|^2 \\ &= \sum_{a_1, a_2 \in \mathcal{F} \cap \mathcal{E}'} F_X \Big(\frac{a_1}{X}\Big) F_X \Big(\frac{a_2}{X}\Big) \sum_{n_1, n_2 \sim N} \alpha_{n_1} \overline{\alpha_{n_2}} \gamma_{a_1} \overline{\gamma_{a_2}} \sum_{m \ll X/N} e\Big(\frac{m(a_1 n_1 - a_2 n_2)}{X}\Big) \\ &\ll \sum_{a_1, a_2 \in \mathcal{F} \cap \mathcal{E}'} F_X \Big(\frac{a_1}{X}\Big) F_X \Big(\frac{a_2}{X}\Big) \sum_{n_1, n_2 \sim N} \min\Big(\frac{X}{N}, \Big\|\frac{a_1 n_1 - a_2 n_2}{X}\Big\|^{-1}\Big). \end{split}$$

Thus it suffices to show

$$\sum_{a_1, a_2 \in \mathcal{F} \cap \mathcal{E}'} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \sum_{n_1, n_2 \le N} \min\left(\frac{X}{N}, \left\|\frac{a_1 n_1 - a_2 n_2}{X}\right\|^{-1}\right) \ll \frac{NX(\log X)^{O(1)}}{(Q + E)^{\epsilon/5}},$$

provided  $X^{9/25} \le N \le X^{17/40}, Q \le X^{1/2}$  and  $E \le 100X^{1/2}/Q$ .

Let  $\mathcal{G}(K)$  denote the set of pairs  $(a_1, a_2) \in \mathcal{F} \cap \mathcal{E}'$  such that

$$\sum_{n_1, n_2 \le N} \min\left(\frac{X}{N}, \left\| \frac{n_1 a_1 - n_2 a_2}{X} \right\|^{-1} \right) \sim N^2 K.$$

We consider  $1 \le K \le X/N$  taking values which are integral powers of 10, and split the contribution of our sum according to these sets. We see it is therefore sufficient to show that for each K

$$\sum_{\substack{(a_1, a_2) \in \mathcal{G}(K) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}'}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{X(\log X)^{O(1)}}{(Q+E)^{\epsilon/5} NK}.$$

Let  $\mathcal{G}(K,\delta)$  denote the set of pairs  $(a_1,a_2) \in \mathcal{F} \cap \mathcal{E}'$  such that

$$\#\left\{\mathbf{n} \in \mathbb{Z}^3 : \left| \frac{n_1 a_1 - n_2 a_2 - n_3 X}{X} \right| \le \delta, \|\mathbf{n}\|_2 \le 10N \right\} \ge \delta N^2 K.$$

By considering  $\delta=2^{-j}$  and using the pigeonhole principle, we see that if

$$\sum_{n_1, n_2 \le N} \min\left(\frac{X}{N}, \left\| \frac{n_1 a_1 - n_2 a_2}{X} \right\|^{-1} \right) \sim N^2 K,$$

then there is some  $\delta \geq N/X$  and some  $K/\log X \ll K' \leq K$  such that

$$(a_1, a_2) \in \mathcal{G}(K', \delta).$$

Thus is suffices to show for all K',  $\delta$  that

(13.3) 
$$\sum_{\substack{(a_1, a_2) \in \mathcal{G}(K', \delta) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}'}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{X(\log X)^{O(1)}}{(Q+E)^{\epsilon/5} N K'}.$$

From Lemma 12.2, we have the bound

<span id="page-54-1"></span>
$$\sum_{\substack{(a_1,a_2)\in\mathcal{G}(K',\delta)\\a_1,a_2\in\mathcal{F}\cap\mathcal{E'}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \left(\sum_{a_1\in\mathcal{E'}} F_X\left(\frac{a_1}{X}\right)\right)^2 \ll X^{23/40-2\epsilon},$$

which gives (13.3) in the case when  $NK' \ll X^{17/40+\epsilon}$ . Thus we may assume that  $NK' \gg X^{17/40+\epsilon}$ . By assumption, we also have that  $N \leq X^{17/40}$ , so we only consider  $K' \gg X^{\epsilon}$ . In particular, we may use Lemma 13.2 to conclude that either there is a rank 2 lattice  $\Lambda \subset \mathbb{Z}^3$  such that

$$\#\{\mathbf{n} \in \Lambda : \|\mathbf{n}\|_2 \le 10N, |n_1a_1 + n_2a_2 + n_3X| \le \delta X\} \ge \delta K'N^2/2,$$

and not all of these points lie on a line through the origin, or there is a line  $L\subseteq\mathbb{Z}^3$  such that

$$\#\{\mathbf{n} \in L : \|\mathbf{n}\|_2 \le 10N, |n_1a_1 + n_2a_2 + n_3X| \le \delta X\} \ge \delta K'N^2/2.$$

In either case (13.3) follows from Proposition 13.3 or Proposition 13.4 (taking 'N' and 'K' in the propositions to be 10N and  $K'/1000 \ge 1$  in our notation here).  $\square$ 

<span id="page-54-0"></span>Thus it remains to establish Proposition 13.3 and Proposition 13.4.

#### 14. Lattice Estimates

In this section we establish Proposition 13.3, which controls the contribution from pairs of angles which cause a large contribution to the bilinear sums considered in Section 13 to come from a lattice. A low height lattice  $\Lambda$  makes a significant contribution only if  $(a_1, a_2, X)$  is approximately orthogonal to the plane of the lattice, and so only if  $(a_1, a_2, X)$  lies close to the line through the origin orthogonal to this lattice. We note that we only make small use of the fact that these angles lie in a small set, but it is vital that the angles lie outside the major arcs.

<span id="page-54-2"></span>**Lemma 14.1** (Lattice generating angles have simultaneous approximation). Let  $\delta > 0$  and  $X, N, K \geq 1$  be such that  $\delta \geq N/X$ . Let  $\mathcal{B}_1 = \mathcal{B}_1(N, K, \delta) \subseteq [0, X)^2$  be the set of pairs  $(a_1, a_2) \in \mathbb{Z}^2$  such that there is a lattice  $\Lambda \subseteq \mathbb{Z}^3$  of rank 2 such that

$$\#\{\mathbf{n} \in \Lambda : |n_1a_1 + n_2a_2 + n_3X| \le \delta X, \|\mathbf{n}\|_2 \le N\} \ge \delta K N^2,$$

and moreover the points counted above do not all lie on a line through the origin.

Then all pairs  $(a_1, a_2) \in \mathcal{B}_1$  have the simultaneous rational approximations

$$\frac{a_1}{X} = \frac{b_1}{q} + O\left(\frac{1}{NKq}\right),$$

$$\frac{a_2}{X} = \frac{b_2}{q} + O\left(\frac{1}{NKq}\right),$$

for some integer  $q \ll X/NK$ .

We see Lemma 14.1 restricts the pair  $(a_1, a_2)$  to lie in a set of size  $O(X/NK)^3$ , which is noticeably smaller than  $X^2$  for the range of NK under consideration. This allows us to obtain superior bounds for the sum over  $a_1, a_2$ , by exploiting the estimates of Lemma 10.6 which show F is not abnormally large on such a set.

*Proof.* Clearly we may assume that NK is sufficiently large, since otherwise the result is trivial. By assumption of the lemma, for any pair  $(a_1, a_2) \in \mathcal{B}_1$  there is a rank 2 lattice  $\Lambda = \Lambda_{a_1, a_2}$  such that  $\#(\Lambda \cap \mathcal{H}) \geq \delta K N^2$  where

$$\mathcal{H} = \{ \mathbf{x} \in \mathbb{R}^3 : |x_1 a_1 + x_2 a_2 + x_3 X| \le \delta X, \|\mathbf{x}\|_2 \le N \}.$$

Moreover, not all the points in  $\Lambda \cap \mathcal{H}$  lie in a line through the origin. Let  $\mathbf{a} = (a_1, a_2, X)$ , and let  $\phi : \mathbb{R}^3 \to \mathbb{R}^3$  be a dilation by a factor  $N/\delta$  in the **a**-direction, and let  $\Lambda' = \phi(\Lambda)$ . Then we see that

$$\phi(\Lambda \cap \mathcal{H}) \subseteq \{\mathbf{x} \in \Lambda' : \|\mathbf{x}\|_2 \le 2N\}.$$

Moreover, not all the points on the right hand hand side lie in a line through the origin, since  $\phi^{-1}$  preserves lines through the origin. Let  $\Lambda'$  have a Minkowski-reduced basis  $\{\mathbf{v}_1, \mathbf{v}_2\}$ , and let  $V_1 = \|\mathbf{v}_1\|_2$  and  $V_2 = \|\mathbf{v}_2\|_2$ . Since  $\|m_1\mathbf{v}_1 + m_2\mathbf{v}_2\|_2 \approx |m_1|V_1 + |m_2|V_2$ , for a suitably large constant C we have

$$\{\mathbf{x} \in \Lambda' : \|\mathbf{x}\|_2 \le 2N\} \subseteq \left\{ m_1 \mathbf{v}_1 + m_2 \mathbf{v}_2 : |m_1| \le \frac{CN}{V_1}, |m_2| \le \frac{CN}{V_2} \right\}.$$

Since not all of the points in the final set lie in a line through the origin, we see that  $V_1, V_2 \leq CN$ . Thus

$$\delta KN^2 \le \#(\Lambda \cap \mathcal{H}) = \#(\Lambda' \cap \phi(\mathcal{H})) \ll \frac{N^2}{V_1 V_2}.$$

In particular,  $V_1V_2 \ll 1/\delta K$ .

Let  $\mathbf{w}_1 = \phi^{-1}(\mathbf{v}_1)$  and  $\mathbf{w}_2 = \phi^{-1}(\mathbf{v}_2)$ , so  $\mathbf{w}_1$  and  $\mathbf{w}_2$  are linearly independent vectors in  $\Lambda \subseteq \mathbb{Z}^3$ . Since  $\phi$  can only increase the length of vectors,  $\|\mathbf{w}_1\|_2 \leq V_1$  and  $\|\mathbf{w}_2\|_2 \leq V_2$ . Let  $\epsilon_1 = |\mathbf{w}_1 \cdot \mathbf{a}|$  and  $\epsilon_2 = |\mathbf{w}_2 \cdot \mathbf{a}|$ . Trivially we have  $|\mathbf{v}_1 \cdot \mathbf{a}| \ll V_1 X$  and  $|\mathbf{v}_2 \cdot \mathbf{a}| \ll V_2 X$ , and so recalling that  $\phi$  is a dilation by a factor  $N/\delta$  in the **a**-direction, we see that  $\epsilon_1 \ll \delta X V_1/N$  and  $\epsilon_2 \ll \delta X V_2/N$ .

Putting this together, we see that for any pair  $(a_1, a_2) \in \mathcal{B}_1$  there are linearly independent vectors  $\mathbf{w}_1, \mathbf{w}_2 \in \mathbb{Z}^3$  and quantities  $V_1, V_2$  such that

$$V_1 V_2 \ll \frac{1}{\delta K}, \qquad \|\mathbf{w}_1\|_2 \le V_1, \qquad \|\mathbf{w}_2\|_2 \le V_2,$$

$$|\mathbf{a} \cdot \mathbf{w}_1| \ll \frac{\delta X V_1}{N}, \qquad |\mathbf{a} \cdot \mathbf{w}_2| \ll \frac{\delta X V_2}{N}.$$

This puts considerable constraints on the possibilities for  $(a_1, a_2)$ , since it must lie in an infinite cylinder with axis parallel to  $\mathbf{w}_1 \times \mathbf{w}_2$  with short radius, for some low height vectors  $\mathbf{w}_1, \mathbf{w}_2$ . (Here  $\times$  is the standard cross product on  $\mathbb{R}^3$ .) Explicitly, let  $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$  be an orthonormal basis of  $\mathbb{R}^3$  with  $\mathbf{e}_1$  orthogonal to  $\mathbf{w}_1$  and  $\mathbf{w}_2$ , and with  $\mathbf{e}_2$  orthogonal to  $w_2$ . Then we see that  $\mathbf{e}_1 \propto \mathbf{w}_1 \times \mathbf{w}_2$ ,  $\mathbf{e}_2 \propto \mathbf{w}_2 \times \mathbf{e}_1$  and  $\mathbf{e}_3 \propto \mathbf{w}_2$ . In particular, we have that  $|\mathbf{e}_3 \cdot \mathbf{w}_2| = ||\mathbf{w}_2||_2$ , and

$$|\mathbf{e}_2 \cdot \mathbf{w}_1| = \frac{|\mathbf{w}_1 \cdot (\mathbf{w}_2 \times (\mathbf{w}_1 \times \mathbf{w}_2))|}{\|\mathbf{w}_2\|_2 \|\mathbf{w}_1 \times \mathbf{w}_2\|_2} = \frac{\|\mathbf{w}_1 \times \mathbf{w}_2\|_2}{\|\mathbf{w}_2\|_2}.$$

(Here we used the identity  $\mathbf{a} \cdot (\mathbf{b} \times \mathbf{c}) = \mathbf{c} \cdot (\mathbf{a} \times \mathbf{b})$ .) Thus, if  $\mathbf{x} = x_1 \mathbf{e}_1 + x_2 \mathbf{e}_2 + x_3 \mathbf{e}_3$  has  $|\mathbf{x} \cdot \mathbf{w}_1| \ll \delta X V_1 / N$  and  $|\mathbf{x} \cdot \mathbf{w}_2| \ll \delta X V_2 / N$ , then

$$\frac{\delta X V_2}{N} \gg |\mathbf{x} \cdot \mathbf{w}_2| = |x_3| \|\mathbf{w}_2\|_2,$$

$$\frac{\delta X V_1}{N} \gg |\mathbf{x} \cdot \mathbf{w}_1| = \frac{|x_2| \|\mathbf{w}_1 \times \mathbf{w}_2\|_2}{\|\mathbf{w}_2\|_2} + O(|x_3| \|\mathbf{w}_1\|_2).$$

Since  $\|\mathbf{w}_1\|_2 \ll V_1$ ,  $\|\mathbf{w}_2\|_2 \ll V_2$  and  $\|\mathbf{w}_1 \times \mathbf{w}_2\|_2 \leq \|\mathbf{w}_1\|_2 \|\mathbf{w}_2\|_2$ , this implies that

$$|x_3| \ll \frac{\delta X V_2}{N \|\mathbf{w}_2\|_2} \ll \frac{\delta X V_1 V_2}{N \|\mathbf{w}_1 \times \mathbf{w}_2\|_2},$$

$$|x_2| \ll \frac{\delta X V_1 V_2}{N \|\mathbf{w}_1 \times \mathbf{w}_2\|_2} + \frac{|x_3| \|\mathbf{w}_1\|_2 \|\mathbf{w}_2\|_2}{\|\mathbf{w}_1 \times \mathbf{w}_2\|_2} \ll \frac{\delta X V_1 V_2}{N \|\mathbf{w}_1 \times \mathbf{w}_2\|_2}$$

Thus, since  $V_1V_2 \ll 1/\delta K$ , we see that any vector  $\mathbf{x}$  with  $|\mathbf{x} \cdot \mathbf{w}_1| \ll \delta X V_1/N$  and  $|\mathbf{x} \cdot \mathbf{w}_2| \ll \delta X V_2/N$  satisfies

$$\mathbf{x} = \lambda(\mathbf{w}_1 \times \mathbf{w}_2) + O\left(\frac{X}{NK\|\mathbf{w}_1 \times \mathbf{w}_2\|_2}\right)$$

for some  $\lambda \in \mathbb{R}$ . We note that the error term is o(X) since  $\mathbf{w}_1, \mathbf{w}_2$  are linearly independent integer vectors and NK is assumed sufficiently large. Let the components of  $\mathbf{w}_1 \times \mathbf{w}_2$  be  $c_1, c_2, c_3$  (with respect to the standard basis of  $\mathbb{R}^3$ ). Since  $\mathbf{w}_1, \mathbf{w}_2 \in \mathbb{Z}^3$ , we have  $c_1, c_2, c_3 \in \mathbb{Z}$ . Thus if  $\mathbf{a}$  is of the above form we must have  $\mathbf{a} = \lambda(\mathbf{w}_1 \times \mathbf{w}_2) + o(X)$  for some  $\lambda$ . Since  $\|\mathbf{a}\|_2 \geq X$  and  $a_1, a_2 \leq a_3 = X$ , we must have that  $|c_1|, |c_2| \ll |c_3|$ . In particular,  $|c_3| \approx \|\mathbf{w}_1 \times \mathbf{w}_2\|_2$ . Dividing through by  $X = \lambda c_3 + O(X/NK|c_3|)$  then gives

(14.1) 
$$\left\| \begin{pmatrix} a_1/X \\ a_2/X \end{pmatrix} - \begin{pmatrix} c_1/c_3 \\ c_2/c_3 \end{pmatrix} \right\|_2 \ll \frac{1}{NK|c_3|}.$$

Finally, we note that since  $\delta \geq N/X$  and  $V_1V_2 \ll 1/\delta K$  we have

<span id="page-56-0"></span>
$$c_1, c_2, c_3 \le \|\mathbf{w}_1 \times \mathbf{w}_2\|_2 \le \|\mathbf{w}_1\|_2 \|\mathbf{w}_2\|_2 \le V_1 V_2 \ll \frac{1}{\delta K} \ll \frac{X}{NK}$$

Thus, we see that for any pair  $(a_1, a_2) \in \mathcal{B}_1$  there must be integers  $c_1, c_2, c_3 \ll X/NK$  such that (14.1) holds. This gives the result.

<span id="page-56-1"></span>**Lemma 14.2** (Size of rational approximations). Let  $\mathcal{B}_1(N, K, \delta)$  and  $\mathcal{F} = \mathcal{F}(Q, E)$  be as in Proposition 13.3. If  $\mathcal{B}_1(N, K, \delta) \cap \mathcal{F}^2 \neq \emptyset$  then

$$Q + E \ll \left(\frac{X}{NK}\right)^2$$
.

*Proof.* By Lemma 14.1, if  $(a_1, a_2) \in \mathcal{B}_1(N, K, \delta)$  then

$$\frac{a_1}{X} = \frac{b_1}{q} + \nu_1, 
\frac{a_2}{X} = \frac{b_2}{q} + \nu_2,$$

for some  $q \ll X/NK$  and  $|\nu_1|, |\nu_2| \ll 1/NKq$ . By clearing common factors we may assume that  $(b_1, b_2, q) = 1$ .

If  $NK > X^{2/3}$  (and X is sufficiently large) then we see that  $b_1/q$  and  $b_2/q$  are the best rational approximations to  $a_1/X$  and  $a_2/X$  with denominator  $O(X^{1/3})$ , since the error in the approximation is  $O(1/(qX^{2/3}))$ . Thus if we also have  $a_1, a_2 \in \mathcal{F}(Q, E)$  then we must have  $q \gg Q$  and  $|\nu_1|, |\nu_2| \sim E/X$ . In particular, we must have  $Q + E \ll X/NK$ . If instead  $NK \leq X^{2/3}$  then since  $Q + E \ll X^{1/2}$  we have  $Q + E \ll (X/NK)^2$ . Thus in either case we have that there are no such pairs  $(a_1, a_2)$  in both  $\mathcal{B}_1(N, K, \delta)$  and in  $\mathcal{F} \times \mathcal{F}$  unless  $Q + E \ll (X/NK)^2$ .  $\square$ 

<span id="page-57-0"></span>**Lemma 14.3.** Let  $NK \geq X^{17/40}$ , and let  $\mathcal{B}_1(N, K, \delta)$ ,  $\mathcal{F} = \mathcal{F}(Q, E)$  and  $\mathcal{E}$  be as in Proposition 13.3. Then we have

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_0 \sim D_0 \\ d_1 \sim D_1}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_0 \sim D_0 \\ d_1 \sim D_1}} \min(S_1 S_2, S_1 S_3),$$

where  $V = \{2^u 5^v : u, v \in \mathbb{Z}_{\geq 0}\}$ , the supremum is over all choices of  $Q_1, G_1, G_2, D_0, D_1, E_0 \geq 1$  which are powers of 10 and satisfy  $Q_1G_1G_2D_0D_1E_0 \ll X/NK$  and  $G_1 \ll G_2$ , and  $S_1, S_2, S_3$  are given by

$$\begin{split} S_1 &= \sup_{\substack{q' \sim Q_1 \\ (q',10) = 1}} \sum_{\substack{g'_1 \sim G_1 \\ (g'_1,10) = 1}} \sum_{\substack{b'_2 < d_0 d_1 q' g'_1 \\ (g'_1,10) = 1}} \sum_{\substack{b'_2 < d_0 d_1 q' g'_1 \\ (b'_2,d_0 d_1 q' g'_1) = 1}} \sum_{\substack{X (b'_2/d_0 d_1 q' g'_1 + \nu_2) \in \mathbb{Z}}} F_X \Big( \frac{b'_2}{d_0 d_1 q' g'_1} + \nu_2 \Big), \\ S_2 &= \sum_{\substack{q' \sim Q_1 \\ (q',10) = 1}} \sum_{\substack{g_2 \sim G_2 \\ (b'_1,d_0 q' g_2) = 1}} \sum_{\substack{X (b'_1/d_0 q' g_2 + \nu_1) \in \mathbb{Z}}} F_X \Big( \frac{b'_1}{d_0 q' g_2} + \nu_1 \Big), \\ S_3 &= \sum_{a_1 \in \mathcal{E}} F_X \Big( \frac{a_1}{X} \Big) N(a_1,d_0), \\ N(a,d) &= \# \Big\{ q \sim Q_1 : \exists b,g \ s.t. \ \Big| \frac{a}{X} - \frac{b}{ada} \Big| \leq \frac{E_0}{X}, \ (b,dqg) = 1, \ g \sim G_2 \Big\}. \end{split}$$

*Proof.* By Lemma 14.1 we are considering pairs  $(a_1, a_2) \in \mathcal{B}_1(N, K, \delta)$  such that

$$\frac{a_1}{X} = \frac{b_1}{q} + \nu_1, 
\frac{a_2}{X} = \frac{b_2}{q} + \nu_2,$$

for some  $q \ll X/NK$  and  $|\nu_1|, |\nu_2| \ll 1/NKq$ .

By clearing common factors we may assume that  $(b_1, b_2, q) = 1$ . We let  $g_1 = (b_1, q)$  and  $g_2 = (b_2, q)$ . By symmetry we may assume that  $g_1 \leq g_2$ . We let  $d_1$  be the part of  $g_1$  not coprime to 10 (i.e.  $d_1|10^u$  for some integer u, and  $g_1 = g'_1d_1$  for some

 $(g_1',10)=1$ ). Similarly we let  $d_0$  be the part of  $q/g_1g_2$  which is not coprime to 10. To ease notation we let  $b_1'=b_1/g_1$ ,  $b_2'=b_2/g_2$ ,  $q'=q/g_1g_2d_0$  and  $g_1'=g_1/d_1$ . Thus  $q=g_1'g_2d_0d_1q'$ ,  $b_1=b_1'd_1g_1'$  and  $b_2=b_2'g_2$  with  $(b_1',d_0q'g_2)=(b_2',d_0d_1q'g_1')=1$  and  $(q',10)=(g_1',10)=1$ .

We split the contribution of pairs  $(a_1,a_2) \in \mathcal{B}_1$  into  $O(\log X)^5$  subsets. We consider terms where we have the restrictions  $q' \sim Q_1, \ g'_1 \sim G_1, \ g_2 \sim G_2, \ d_0 \sim D_0$  and  $d_1 \sim D_1$  for some  $Q_1, G_1, G_2, D_0, D_1 \geq 1$  all integer powers of 10 with  $Q_0 := Q_1G_1G_2D_0D_1 \ll X/NK$ . Since  $g_1 = g'_1d_1 \leq g_2$  we have  $G_1D_1 \ll G_2$ . We relax the restriction  $|\nu_1|, |\nu_2| \ll 1/NKq$  to  $|\nu_1|, |\nu_2| \leq E_0/X$  for a suitable power of 10  $E_0 \approx X/NKQ_0$  with  $E_0 \geq 1$ . We see there are  $O(\log X)^5$  sets with such restrictions which cover all possible  $(b_1, b_2, q, \nu_1, \nu_2)$  and hence all  $(a_1, a_2) \in \mathcal{B}_1$ . For simplicity, the reader might like to consider the special case  $G_1 = G_2 = D_0 = D_1 = 1$  on a first reading.

To ease notation we let  $\mathcal{V} = \{2^u 5^v : u, v \in \mathbb{Z}_{\geq 0}\}$ , and note that we have  $d_0, d_1 \in \mathcal{V}$ . By summing over all possibilities of  $q', g'_1, g_2, d_0, d_1, b'_1, b'_2$ , we see that

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_1 \sim D_1}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_1 \sim D_1}} S_0,$$

where the supremum is over all choices of  $Q_1, G_1, G_2, D_0, D_1, E_0 \ge 1$  which are powers of 10 and satisfy  $Q_1G_1G_2D_0D_1E_0 \ll X/NK$  and  $G_1D_1 \ll G_2$  and  $S_0$  is given by

$$S_0 = \sum_{\substack{q' \sim Q_1 \\ g_1' \sim G_1 \\ g_2 \sim G_2}}^{\prime} \sum_{\substack{b_1' < d_0 q' g_2 \\ g_2 \sim G_2}}^{\prime} \sum_{\substack{|\nu_1| \leq E_0/X \\ |\nu_2| \leq E_0/X}}^{\prime} F_X \left( \frac{b_1'}{d_0 q' g_2} + \nu_1 \right) F_X \left( \frac{b_2'}{d_0 d_1 q' g_1'} + \nu_2 \right).$$

In  $S_0$ , we have used  $\sum'$  to indicate that the summation is further constrained by the conditions

$$(q', 10) = (g'_1, 10) = (b'_1, d_0 q' g_2) = (b'_2, d_0 d_1 q' g'_1) = 1,$$
  
 $X(b'_1/d_0 q' g_2 + \nu_1) \in \mathbb{Z}, \qquad X(b'_2/d_0 d_1 q' g'_1 + \nu_2) \in \mathbb{Z},$ 

which we suppressed for notational simplicity. We see that  $g'_1, g_2, b'_1, b'_2, \nu_1, \nu_2$  each occur in only one of the two  $F_X$  terms, and so given  $d_0, d_1, q'$  the remaining summation in  $S_0$  factors into a product of two sums. Taking a supremum over all choices of q' in the first of these then gives

<span id="page-58-0"></span>
$$(14.2) \sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{F}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_1 \sim D_1}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_0 \sim D_0 \\ d_1 \sim D_1}} S_1 S_2,$$

where

<span id="page-59-0"></span>
$$(14.3) S_1 = \sup_{\substack{q' \sim Q_1 \\ (q',10)=1}} \sum_{\substack{g'_1 \sim G_1 \\ (g'_1,10)=1}} \sum_{\substack{b'_2 < d_0 d_1 q' g'_1 \\ (b'_2,d_0 d_1 q' g'_1)=1}} \sum_{\substack{\chi > 1 \\ \chi > 2}} F_X \left( \frac{b'_2}{d_0 d_1 q' g'_1} + \nu_2 \right),$$

$$(14.4) \ S_2 = \sum_{\substack{q' \sim Q_1 \\ (q',10) = 1}} \sum_{\substack{g_2 \sim G_2 \\ (b_1',d_0q'g_2) = 1}} \sum_{\substack{|\nu_1| \leq E_0/X \\ (b_1'/d_0q'g_2 + \nu_1) \in \mathbb{Z}}} F_X \left( \frac{b_1'}{d_0q'g_2} + \nu_1 \right).$$

The bound (14.2) will be useful when  $Q_0$  is small, but when  $Q_0$  is large it is wasteful to sum over all these possibilities since we have not made use of the fact that  $a_1, a_2 \in \mathcal{E}$ , a small set. To obtain an alternative bound we first sum over all  $a_1 \in \mathcal{E}$ , then all possibilities of  $q, b_2, \nu_2$ . This shows that

<span id="page-59-1"></span>(14.5) 
$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_1 \sim D_0}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_1 \sim D_0 \\ d_2 \sim D_0}} S_0',$$

where the supremum has the same constraints as before, and  $S'_0$  is given by

$$S_0' = \sum_{a_1 \in \mathcal{E}}' \sum_{q' \sim Q_1}' \sum_{g' \sim G_1}' \sum_{b' < d_0 d_1 q' g'_1}' \sum_{|\nu_2| \le E_0/X}' F_X \left(\frac{a_1}{X}\right) F_X \left(\frac{b'_2}{d_0 d_1 q' g'_1} + \nu_2\right).$$

Here the summation in  $S'_0$  is constrained by

<span id="page-59-2"></span>
$$\begin{split} &(q',10)=(g_1',10)=(b_2',d_0d_1q'g_1')=1,\\ &X(b_2'/d_0d_1q'g_1'+\nu_2)\in\mathbb{Z},\\ &\exists\,b_1',g_2\text{ s.t. }\left|\frac{a_1}{X}-\frac{b_1'}{q'd_0g_2}\right|\leq\frac{E_0}{X},\,(b_1',d_0q'g_2)=1,\,g_2\sim G_2. \end{split}$$

Again, taking a supremum over q' and factorizing the summation, we find that

$$(14.6) S_0' \ll S_1 S_3.$$

where  $S_1$  is as given by (14.3) above, and  $S_3$  is given by

(14.7) 
$$S_3 = \sum_{a_1 \in \mathcal{E}} F_X \left(\frac{a_1}{X}\right) N(a_1, d_0),$$

where

$$N(a_1, d_0) = \# \left\{ q' \sim Q_1 : \exists b_1', g_2 \text{ s.t. } \left| \frac{a_1}{X} - \frac{b_1'}{a'd_0g_2} \right| \le \frac{E_0}{X}, (b_1', d_0q'g_2) = 1, g_2 \sim G_2 \right\}$$

Putting together (14.2), (14.5), (14.6) we obtain

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_0 \sim D_0 \\ d_1 \sim D_1}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_0 \sim D_0 \\ d_1 \sim D_1}} \min(S_1 S_2, S_1 S_3),$$

as required.  $\Box$ 

<span id="page-59-3"></span>**Lemma 14.4.** Let  $NK \geq X^{17/40}$  and let  $S_1, S_2, S_3$  be as in Lemma 14.3. Let  $Q_1, G_1, G_2, D_0, D_1, E_0 \geq 1$  be powers of 10 which satisfy  $Q_1G_1G_2D_0D_1E_0 \ll X/NK$  and  $G_1 \ll G_2$ . Then we have

$$\min(S_1 S_2, S_1 S_3) \ll Q_0^{1-\epsilon} E_0^{1-\epsilon},$$

where  $Q_0 = Q_1 G_1 G_2 D_0 D_1$ .

*Proof.* We first bound  $S_1, S_2, S_3$  individually using Lemma 12.2, Lemma 10.6 and Lemma 10.7. We will then combine these bounds to give the desired result.

We first consider the quantity  $N(a_1, d_0)$  occurring in  $S_3$ . If q and q' are both counted by N(a, d) then there exists b, g and b', g' such that (b, qdg) = (b', q'dg') = 1 and

$$\frac{a}{X} = \frac{b}{qdg} + O\left(\frac{1}{NKQ_0}\right) = \frac{b'}{q'dg'} + O\left(\frac{1}{NKQ_0}\right).$$

Here we used the fact that  $E_0/X \ll 1/NKQ_0$ . The variables we consider satisfy  $q, q' \sim Q_1 \ll Q_0/G_1G_2D_0D_1$  and  $g, g' \sim G_2$  and  $d \sim D_0$ . Thus

$$bq'g' - b'qg \ll \frac{Q_0}{D_0 D_1^2 G_1^2 NK} \ll \frac{Q_0}{D_0 D_1 NK}.$$

Let  $h \ll Q_0/D_0D_1NK$  be such that bq'g'-b'qg=h. There are  $O(1+Q_0/D_0D_1NK)$  such choices of h. Given q, g, b, h with (qg, b)=1, we then see

$$q'g' \equiv hb^{-1} \pmod{qg},$$
  
 $b' \equiv h(qg)^{-1} \pmod{b}.$ 

Since  $q'g' \times qg$  and  $b' \times b$ , there are O(1) choices of b' and q'g'. Thus there are  $O(Q_0^{\epsilon})$  such choices of q', g', b' by the divisor bound. Thus we find that

<span id="page-60-3"></span>
$$N(a_1, d_0) \ll Q_0^{\epsilon} + \frac{Q_0^{1+\epsilon}}{D_0 D_1 N K}.$$

Combining this with Lemma 12.2 gives the bound

$$(14.8) S_3 \ll X^{23/80} + \frac{Q_0 X^{23/80}}{D_0 D_1 N K}.$$

We recall  $Q_0 = Q_1 G_1 G_2 D_0 D_1$  is the approximate size of q and that  $G_1 \ll G_2$ ,  $E_0 Q_0 \ll X/NK \ll X$ . By Lemma 10.6 we have

<span id="page-60-2"></span>
$$(14.9) S_1 \ll (E_0 D_0 D_1 Q_1 G_1^2)^{27/77} + \frac{E_0 D_0 D_1 Q_1 G_1^2}{X^{50/77}}$$

$$\ll Q_0^{27/77} E_0^{27/77},$$

$$S_2 \ll (E_0 D_0 Q_1^2 G_2^2)^{27/77} + \frac{Q_1^2 G_2^2 E_0 D_0}{X^{50/77}}$$

$$\ll \left(\frac{Q_0^2 E_0}{D_0 D_1^2 G_1^2}\right)^{27/77} + \frac{Q_0^2 E_0}{X^{50/77} D_0 D_1 G_1}.$$

<span id="page-60-1"></span>Alternatively, we may bound  $S_1$  using Lemma 10.7, which gives

<span id="page-60-0"></span>
$$S_{1} \ll (D_{0}D_{1}E_{0})^{27/77}(Q_{1}G_{1}^{2})^{1/21} + \frac{Q_{1}G_{1}^{2}(D_{0}D_{1})^{3/2}E_{0}^{5/6}}{X^{10/21}}$$

$$\ll Q_{0}^{1/21}(D_{0}D_{1}E_{0})^{27/77} + \frac{Q_{0}G_{1}(D_{0}D_{1})^{1/2}E_{0}^{5/6}}{G_{2}X^{10/21}}.$$
(14.11)

If the first term in (14.11) dominates, then since  $E_0 \ll X/NKQ_0$ , the bounds (14.11) and (14.10) give

$$\begin{split} S_1 S_2 \ll E_0^{54/77} Q_0^{54/77+1/21} + \frac{Q_0^{2+1/21} E_0^2}{X^{50/77}} \\ \ll Q_0^{1-\epsilon} E_0^{1-\epsilon} \Big(1 + \frac{1}{X^{50/77}} \Big(\frac{X}{NK}\Big)^{1+1/21+\epsilon}\Big). \end{split}$$

This shows  $S_1S_2 \ll Q_0^{1-\epsilon}E_0^{1-\epsilon}$  in this case by recalling that  $NK \gg X^{17/40}$  and verifying that  $22/21 \times 23/40 < 50/77$ .

If instead the second term in (14.11) dominates, then by (14.9) and (14.11) (using  $G_1 \ll G_2$  and replacing  $E_0^{5/6}$  with  $E_0$  to simplify the expression), we have

(14.12) 
$$S_1 \ll \min\left((Q_0 E_0)^{27/77}, \frac{Q_0 E_0 (D_0 D_1)^{1/2}}{X^{10/21}}\right).$$

Combining this with (14.10), we obtain

<span id="page-61-0"></span>
$$\begin{split} S_1 S_2 &\ll \Big(\frac{E_0 Q_0^2}{G_1^2 D_0 D_1^2}\Big)^{27/77} \Big( (E_0 Q_0)^{27/77} \Big)^{1/3} \Big(\frac{Q_0 E_0 (D_0 D_1)^{1/2}}{X^{10/21}} \Big)^{2/3} \\ &\quad + \frac{Q_0^2 E_0}{X^{50/77} D_0 D_1 G_1} \frac{Q_0 E_0 (D_0 D_1)^{1/2}}{X^{10/21}} \\ &\ll \frac{Q_0^{3/2} E_0^{6/5}}{X^{3/10}} + \frac{Q_0^3 E_0^2}{X^{9/8}}. \end{split}$$

Here we have simplified the exponents appearing for an upper bound. We recall that  $Q_0E_0\ll X/NK$  and (by assumption of the lemma)  $NK\gg X^{17/40}$ . These give

<span id="page-61-1"></span>
$$\frac{Q_0^{3/2} E_0^{6/5}}{X^{3/10}} \ll \frac{Q_0 E_0}{X^{3/10}} (X^{23/40})^{1/2} \ll \frac{Q_0 E_0}{X^{1/80}}.$$

Thus this term is  $O(Q_0^{1-\epsilon}E_0^{1-\epsilon})$ , and so

(14.13) 
$$S_1 S_2 \ll Q_0^{1-\epsilon} E_0^{1-\epsilon} + \frac{Q_0^3 E_0^2}{V_0^{1/4}}$$

Similarly, we find that combining (14.12) and (14.8) gives

$$\begin{split} S_1 S_3 \ll X^{23/80} (Q_0 E_0)^{27/77} + \frac{Q_0 E_0 (D_0 D_1)^{1/2}}{X^{10/21}} \frac{X^{23/80} Q_0}{D_0 D_1 N K} \\ \ll X^{23/80} (Q_0 E_0)^{27/77} + \frac{Q_0^2 E_0}{X^{3/16} N K}. \end{split}$$

Here we used 10/21 - 23/80 > 3/16. Since  $Q_0 E_0 \ll X/NK$  and  $NK \gg X^{17/40} \gg X^{13/32+\epsilon}$ , we see that

<span id="page-61-2"></span>
$$\frac{Q_0^2 E_0}{X^{3/16} NK} \ll Q_0 \frac{X^{13/16}}{(NK)^2} \ll Q_0^{1-\epsilon} \ll Q_0^{1-\epsilon} E_0^{1-\epsilon}.$$

Thus we have

(14.14) 
$$S_1 S_3 \ll Q_0^{1-\epsilon} E_0^{1-\epsilon} + X^{23/80} (Q_0 E_0)^{27/77}.$$

Combining (14.13) and (14.14), we obtain

$$\min(S_1 S_2, S_1 S_3) \ll Q_0^{1-\epsilon} E_0^{1-\epsilon} + \min\left(X^{23/80} (Q_0 E_0)^{27/77}, \frac{Q_0^3 E_0^2}{X^{9/8}}\right).$$

We find that

$$\min\left(X^{23/80}(Q_0E_0)^{27/77}, \frac{Q_0^3E_0^2}{X^{9/8}}\right) \ll \left(X^{23/80}(Q_0E_0)^{27/77}\right)^{77/100} \left(\frac{Q_0^3E_0^2}{X^{9/8}}\right)^{23/100}$$

$$= \frac{Q_0^{96/100}E_0^{73/100}}{X^{(90-77)\times23/8000}}$$

$$\ll Q_0^{1-\epsilon}E_0^{1-\epsilon}.$$

Thus we have  $\min(S_1S_2, S_3S_2) \ll Q_0^{1-\epsilon}E_0^{1-\epsilon}$  in all cases, as desired.

Having established the technical Lemma 14.3 and Lemma 14.4, we are now in a position to prove Proposition 13.3.

Proof of Proposition 13.3. We wish to show that

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{(\log X)^5}{(Q+E)^{\epsilon/4}} \frac{X}{NK}$$

in the region  $X^{17/40} \leq NK$ . Since  $\mathcal{B}_1(N,K,\delta) \cap \mathcal{F}^2 = \emptyset$  unless  $Q + E \ll (X/NK)^2$  by Lemma 14.2, we may assume that  $Q + E \ll (X/NK)^2$ .

By Lemma 14.3 and Lemma 14.4 we have

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_1 \sim D_1}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_0 \sim D_0 \\ d_1 \sim D_1}} \min(S_1 S_2, S_1 S_3)$$

$$\ll (\log X)^5 \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0 \\ d_0 \sim D_0 \\ d_1 \sim D_1}} \sum_{\substack{d_0, d_1 \in \mathcal{V} \\ d_0 \sim D_0 \\ d_1 \sim D_1}} Q_0^{1-\epsilon} E_0^{1-\epsilon}.$$

There are  $O(Q_0^{\epsilon/2})$  elements  $d_0, d_1 \in \mathcal{V}$  with  $d_0, d_1 \ll Q_0$ . Thus, recalling that  $Q_0 E_0 \ll X/NK$ , we have

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \sup_{\substack{Q_1, G_1, G_2 \\ D_0, D_1, E_0}} (\log X)^5 Q_0^{1-\epsilon/2} E_0^{1-\epsilon}$$

$$\ll (\log X)^5 \left(\frac{X}{NK}\right)^{1-\epsilon/2}.$$

We recall that  $Q + E \ll (X/NK)^2$ , and so this gives

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_1(N, K, \delta) \\ a_1, a_2 \in \mathcal{F} \cap \mathcal{E}}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{(\log X)^5 X}{(Q+E)^{\epsilon/4} N K},$$

<span id="page-62-0"></span>as required.

# 15. Line Estimates

In this section we establish Proposition 13.4, which controls the contribution from pairs of angles which cause a large contribution to the bilinear sums considered in Section 13 to come from a line. If a line L makes a large contribution, then

 $(a_1, a_2, X)$  must lie close to the low height plane orthogonal to this line. We note that we do not make use of the fact that these angles lie outside the major arcs, but it is vital that the angles are restricted to the small set  $\mathcal{E}$ .

<span id="page-63-2"></span>**Lemma 15.1** (Line angles lie in low height plane). Let  $0 < \delta < 1$  and K, N, X > 1 be reals with  $\delta \ge N/X$  and  $NK \ge X^{17/40}$ . Let  $\mathcal{B}_2 = \mathcal{B}_2(N, K, \delta)$  be the set of integer pairs  $(a_1, a_2) \in [0, X)^2$  such that there is a line L through the origin such that

$$\#\{\mathbf{n} \in L \cap \mathbb{Z}^3 : |n_1 a_1 + n_2 a_2 + n_3 X| \le \delta X, \|\mathbf{n}\|_2 \le N\} \gg \delta N^2 K.$$

Then all pairs  $(a_1, a_2) \in \mathcal{B}_2$  satisfy

$$v_1 a_1 + v_2 a_2 + v_3 X + v_4 = 0$$

for some integers  $v_1, v_2, v_3, v_4 \ll X/N^2K$  not all zero.

*Proof.* Let  $\mathbf{v} = (v_1, v_2, v_3)$  be a non-zero element of  $\mathbb{Z}^3 \cap L$  of smallest norm, and let  $V = \|\mathbf{v}\|_2$  and  $\epsilon_1 = |v_1a_1 + v_2a_2 + v_3X|$ . Then all of  $\mathbb{Z}^3 \cap L$  is generated by  $\mathbf{v}$ , and so

$$\#\{\mathbf{n} \in L \cap \mathbb{Z}^3 : |n_1 a_1 + n_2 a_2 + n_3 X| \le \delta X, \|\mathbf{n}\|_2 \le N\} \ll \min\left(\frac{N}{V}, \frac{\delta X}{\epsilon_1}\right).$$

By assumption, this is also  $\gg \delta N^2 K$ , and so we obtain

$$V \ll \frac{1}{NK\delta} \ll \frac{X}{N^2K}, \qquad \epsilon_1 \ll \frac{X}{N^2K}.$$

Letting  $v_4 = -(v_1a_1 + v_2a_2 + v_3X) \in \{\pm \epsilon_1\}$  gives the result.

<span id="page-63-1"></span>**Lemma 15.2** (Sparse sets restricted to low height planes). Let  $C \subseteq [0, X)$  be a set of integers. Then we have for any  $V \ge 1$ 

$$\#\Big\{(a_1, a_2) \in \mathcal{C}^2 : \exists (v_1, v_2, v_3, v_4) \in [-V, V]^4 \setminus \{\mathbf{0}\} \text{ s.t. } v_1 a_1 + v_2 a_2 + v_3 X + v_4 = 0\Big\}$$

$$\ll X^{o(1)} \Big(\#\mathcal{C}^{5/4} V^2 + \frac{\#\mathcal{C}^{3/2} V^3}{X^{1/2}}\Big).$$

*Proof.* Trivially there are  $O(\#\mathcal{C}^2)$  choices of  $a_1, a_2 \in \mathcal{C}$ , which gives the required bound if  $V > \#\mathcal{C}^{3/8}$ . In particular, we may assume that  $V < \#\mathcal{C} \leq X$ . There are  $O(\#\mathcal{C})$  points with  $a_1 = 0$  or  $a_2 = 0$ , so we may assume that  $a_1, a_2 \neq 0$ .

We first claim that there are

<span id="page-63-0"></span>(15.1) 
$$O(\#CV^2X^{o(1)})$$

choices of  $v_1, v_2, v_3, v_4, a_1$ , and  $a_2$  satisfying  $v_1a_1 + v_2a_2 + v_3X + v_4 = 0$  with at least one of  $v_1, v_2, v_3, v_4$  equal to 0 and at least one of  $v_1, v_2, v_3, v_4$  non-zero. For example, if  $v_1 = 0$  then there are  $O(\#\mathcal{C}V^2)$  choices of  $a_1, v_3, v_4$ , which then determines  $v_2a_2$ . Since there are no non-zero solutions to  $v_3X + v_4 = 0$ , this is non-zero and so there are  $O(X^\epsilon)$  choices of  $v_2, a_2$ . The other cases are entirely analogous. Thus it suffices to consider pairs  $(a_1, a_2)$  such that  $v_1a_1 + v_2a_2 + v_3X + v_4 = 0$  for some  $v_1, v_2, v_3, v_4$  all non-zero. We let  $\mathcal{C}_2$  denote the set of such pairs.

Given  $a \in \mathbb{Z}$ , let  $M_a$  be the smallest value of  $(c_1^2 + c_2^2)^{1/2}$  over all non-zero integers  $c_1, c_2$  such that  $c_1 \equiv c_2 X \pmod{a}$ . We divide  $\mathcal{C}$  into  $O(\log X)^2$  subsets localizing the size of a < X and  $M_a < X$  by considering the sets

$$C(A, M) = \{ a \in C : a \sim A, M_a \sim M \}.$$

There are  $O(M^2)$  choices of  $c_1, c_2$  with  $(c_1^2 + c_2^2)^{1/2} \leq M$ , and given any such choice with M < X there are  $X^{o(1)}$  choices of  $a|c_1 - c_2X$  from the divisor bound (noting that this must be non-zero). Thus we have that

$$\#\mathcal{C}(A, M) \le X^{o(1)} \min(\#\mathcal{C}, M^2).$$

By Cauchy-Schwarz we have

$$\sum_{(a_1, a_2) \in \mathcal{C}_2} 1 \ll X^{o(1)} \# \mathcal{C}^{1/2} \sup_{A, M} \left( \sum_{a_1 \in \mathcal{C}} \left( \sum_{\substack{a_2 \in \mathcal{C}(A, M) \\ (a_1, a_2) \in \mathcal{C}_2}} 1 \right)^2 \right)^{1/2} \\
\leq X^{o(1)} \# \mathcal{C}^{1/2} \sup_{A, M} N_2^{1/2},$$
(15.2)

<span id="page-64-1"></span>where

$$N_2 = \# \Big\{ (a_2, a_2', a_1) \in \mathcal{C}(A, M)^2 \times \mathcal{C} : a_1 = \frac{v_2 a_2}{v_1 X} + \frac{v_3}{v_1} + \frac{v_4}{v_1 X} = \frac{v_2' a_2'}{v_1' X} + \frac{v_3'}{v_1'} + \frac{v_4'}{v_1' X},$$
 for some integers  $0 < |v_1|, |v_1'|, |v_2|, |v_2'|, |v_3|, |v_3'|, |v_4|, |v_4'| \le V, \ a_1 a_2 a_2' \ne 0 \Big\}.$ 

We wish to bound  $N_2$ . Given  $v_1, v_1'$ , let  $d = \gcd(v_1, v_1')$  and  $v_1 = d\tilde{v}_1$ ,  $v_1' = d\tilde{v}_1'$  so  $\gcd(\tilde{v}_1, \tilde{v}_1') = 1$ . We split the count  $N_2$  by considering  $\max(\tilde{v}_1, \tilde{v}_1') \sim V_1$  for different choices of  $V_1$ . Since V < X, there are  $O(\log X)$  choices of  $V_1$  we need to consider. This gives

<span id="page-64-0"></span>(15.3) 
$$N_2 \ll (\log X) \sup_{V_1} N_3(V_1),$$

where

$$\begin{split} N_3(V_1) &= \# \Big\{ (a_2, a_2', a_1, d, \tilde{v}_1, \tilde{v}_1', v_2, v_3, v_4, v_2', v_3', v_4') : \ 0 < d \leq V/V_1, a_1 \in \mathcal{C} \backslash \{0\}, \\ a_1 d\tilde{v}_1 \tilde{v}_1' &= \Big( \frac{v_2 a_2}{X} + v_3 + \frac{v_4}{X} \Big) \tilde{v}_1' = \Big( \frac{v_2' a_2'}{X} + v_3' + \frac{v_4'}{X} \Big) \tilde{v}_1, \ a_2, a_2' \in \mathcal{C}(A, M) \backslash \{0\}, \\ 0 &< |\tilde{v}_1|, |\tilde{v}_1'|, |v_2|, |v_2'|, |v_3|, |v_3'|, |v_4|, |v_4'| \leq V, \ \max(|\tilde{v}_1|, |\tilde{v}_1'|) \sim V_1, \ \gcd(\tilde{v}_1, \tilde{v}_1') = 1 \Big\}. \end{split}$$

We wish to show that  $N_3(V_1) \ll X^{o(1)}(\#\mathcal{C}^{3/2}V^4 + \#\mathcal{C}^2V^6/X)$  for any choice of  $0 < V_1 < V$ . By symmetry we may assume  $|\tilde{v}_1| \ge |\tilde{v}_1'|$ , so  $|\tilde{v}_1| \sim V_1$ . Let  $b_1 = \tilde{v}_1'v_2$ ,  $b_2 = -\tilde{v}_1v_2'$ ,  $b_3 = \tilde{v}_1'v_3 - \tilde{v}_1v_3'$  and  $b_4 = \tilde{v}_1'v_4 - \tilde{v}_1v_4'$ . We see that any solution counted by  $N_3(V_1)$  must give a solution to

$$b_1 a_2 + b_2 a_2' + b_3 X + b_4 = 0$$

with  $0 \le |b_1|, |b_2|, |b_3|, |b_4| \le 2V_1V$  and  $b_1, b_2 \ne 0$ .

There are  $O(V_1^3V^3)$  choices of  $b_2, b_3, b_4$  and  $O(\#\mathcal{C})$  choices of  $a_2'$ . Given such a choice of  $b_2, b_3, b_4, a_2'$ , there are  $O(X^{o(1)})$  choices of  $b_1$  and  $a_2$  by the divisor bound, since  $b_1a_2 = -b_2a_2' - b_3X - b_4$  and  $b_1a_2$  is non-zero. Given  $b_1, b_2$  there are  $O(X^{o(1)})$  choices of  $\tilde{v}_1, \tilde{v}_1', v_2, v_2'$  by the divisor bound (recall  $b_1, b_2 \neq 0$ ). Given  $\tilde{v}_1, \tilde{v}_1'$  and  $b_3$  we see that

$$v_3 \equiv b_3 \tilde{v}_1'^{-1} \pmod{\tilde{v}_1}.$$

Thus there are  $O(V/V_1)$  choices of  $v_3$  (here we use the fact that  $\gcd(\tilde{v}_1, \tilde{v}'_1) = 1$ ). Given  $v_1, \tilde{v}_1, b_3$  and such a choice of  $v_3$  there is just one choice of  $v'_3$ . Similarly, there are  $O(V/V_1)$  choices of  $v_4, v'_4$  given  $\tilde{v}_1, \tilde{v}'_1$  and  $b_4$ . Given  $\tilde{v}_1, v_2, v_3, v_4, a_2$ , there are  $O(X^{o(1)})$  choices of  $d, a_1$  since  $da_1\tilde{v}_1X = v_2a_2 + v_3X + v_4$  and  $da_1\tilde{v}_1X \neq 0$ . Putting this all together, we have

$$(15.4) N_3(V_1) \ll X^{o(1)} \# \mathcal{C}V_1 V^5.$$

This bound will be good for us if  $V_1$  is small, but we need a different argument if  $V_1$  is large.

We note that

<span id="page-65-0"></span>
$$b_3 = -\frac{b_1 a_2 + b_2 a_2' + b_4}{X} \ll \frac{VV_1 A}{X}.$$

We make a choice of  $a_2, a'_2, b_1$ , for which there are  $\ll VV_1X^{o(1)}\min(M^4, \#\mathcal{C}^2)$  possibilities counted by  $N_3(V_1)$ . We see that  $b_3, b_4$  satisfy

$$b_3X + b_4 \equiv b_1a_2 \pmod{a_2'}$$
.

Let  $b_{3,0}, b_{4,0}$  be a solution to this congruence with  $b_{3,0}^2 + b_{4,0}^2$  minimal. We may assume that  $b_{3,0} \ll VV_1A/X$  and  $b_{4,0} \ll VV_1$  since otherwise there are no possible  $b_3, b_4$ . All pairs  $b_3, b_4$  satisfying the congruence are then of the form  $(b_3, b_4) = (b_{3,0} + b_3', b_{4,0} + b_4')$  for some integers  $b_3', b_4'$  satisfying  $b_3'X + b_4' \equiv 0 \pmod{a_2'}$  and  $b_3' \ll VV_1A/X$ ,  $b_4' \ll VV_1$ . This forces  $b_3'\mathbf{e}_1 + b_4'\mathbf{e}_2$  to lie in a lattice  $\Lambda \subset \mathbb{Z}^2$  of determinant  $a_2'$ , where  $\mathbf{e}_1, \mathbf{e}_2$  are the standard basis vector of  $\mathbb{Z}^2$ . Let  $\phi : \mathbb{R}^2 \to \mathbb{R}^2$  be the linear map which is a dilation by a factor X/A in the  $\mathbf{e}_1$  direction, and  $\Lambda' = \phi(\Lambda)$ , a lattice in  $\mathbb{R}^2$  of determinant  $a_2X/A \asymp X$ .

Let  $\Lambda'$  have a Minkowski-reduced basis  $\{\mathbf{v}_1, \mathbf{v}_2\}$ . We recall this means that  $\|\mathbf{v}_1\|_2 \cdot \|\mathbf{v}_2\|_2 \approx \det(\Lambda) = a_2' X/A \approx X$  and  $\|n_1\mathbf{v}_1 + n_2\mathbf{v}_2\|_2 \approx \|n_1\mathbf{v}_1\|_2 + \|n_2\mathbf{v}_2\|_2$ . From the definition of  $M_a$ , we see that the smallest non-zero vector in  $\Lambda$  has length at least M/10, and so since  $\phi$  can only increase the length of vectors we have  $\|\mathbf{v}_1\|_2, \|\mathbf{v}_2\|_2 \geq M/10$ .

The set of vectors  $b_3' \mathbf{e}_1 + b_4' \mathbf{e}_2$  in  $\Lambda$  inside the bounded region  $|b_3'| \ll VV_1 A/X$ ,  $|b_4'| \ll VV_1$  can be injected by  $\phi$  into the set  $\{\mathbf{x} \in \Lambda' : \|\mathbf{x}\|_2 \le CVV_1\}$  for some suitably large constant C. Thus, provided C is sufficiently large so that we also have  $\|n_1\mathbf{v}_1 + n_2\mathbf{v}_2\|_2 \ge \max_i \|n_i\mathbf{v}_i\|_2/C$ , we see that the number of pairs  $(b_3', b_4')$  is bounded by

$$\#\{\mathbf{x} \in \Lambda' : \|\mathbf{x}\|_{2} \leq CVV_{1}\} = \#\Big\{(n_{1}, n_{2}) \in \mathbb{Z}^{2} : \|n_{1}\mathbf{v}_{1} + n_{2}\mathbf{v}_{2}\|_{2} \leq CVV_{1}\} \\
\leq \#\Big\{(n_{1}, n_{2}) \in \mathbb{Z}^{2} : |n_{1}| \leq C^{2} \frac{VV_{1}}{\|\mathbf{v}_{1}\|_{2}}, |n_{2}| \leq C^{2} \frac{VV_{1}}{\|\mathbf{v}_{2}\|_{2}}\Big\} \\
\ll \Big(1 + \frac{VV_{1}}{\|\mathbf{v}_{1}\|_{2}}\Big)\Big(1 + \frac{VV_{1}}{\|\mathbf{v}_{2}\|_{2}}\Big) \\
\ll 1 + \frac{VV_{1}}{M} + \frac{V^{2}V_{1}^{2}}{\det(\Lambda')} \\
\ll 1 + \frac{VV_{1}}{M} + \frac{V^{2}V_{1}^{2}}{X}.$$

Here we used the fact that  $\|\mathbf{v}_1\|_2$ ,  $\|\mathbf{v}_2\|_2 \gg M$  and  $\|\mathbf{v}_1\|_2 \cdot \|\mathbf{v}_2\|_2 \approx \det(\Lambda')$  in the penultimate line, and  $\det(\Lambda') \approx X$  in the final line.

Given any choice of  $a_2, a'_2, b_1, b_3, b_4$ , we see that  $b_2$  is then determined uniquely by  $b_1a_2 + b_2a'_2 = b_3X + b_4$ , since we have already chosen all the other terms. As before, given  $a_2, a'_2, b_1, b_2, b_3, b_4$  there are  $O(X^{o(1)}V^2/V_1^2)$  choices of  $\tilde{v}_1, \tilde{v}'_1, v_2, v_3, v_4, v'_2, v'_3, v'_4, d, a_1$ . Putting this all together, we obtain the bound

<span id="page-66-0"></span>
$$N_3(V_1) \ll X^{o(1)} \frac{V^3}{V_1} \min(M^4, \#\mathcal{C}^2) \left(1 + \frac{VV_1}{M} + \frac{V^2 V_1^2}{X}\right).$$

Since  $\min(M^4, \#\mathcal{C}^2) \leq \min(M \#\mathcal{C}^{3/2}, \#\mathcal{C}^2)$  this gives

(15.5) 
$$N_3(V_1) \ll \left(\#\mathcal{C}^2 \frac{V^3}{V_1} + \#\mathcal{C}^{3/2} V^4 + \frac{\#\mathcal{C}^2 V^6}{X}\right) X^{o(1)}.$$

Combining (15.4) and (15.5), we obtain

$$N_3(V_1) \ll X^{o(1)} \min\left(\#\mathcal{C}V_1V^5, \#\mathcal{C}^2\frac{V^3}{V_1} + \#\mathcal{C}^{3/2}V^4 + \frac{\#\mathcal{C}^2V^6}{X}\right)$$

$$\ll X^{o(1)}\left(\left(\#\mathcal{C}V_1V^5\right)^{1/2}\left(\#\mathcal{C}^2\frac{V^3}{V_1}\right)^{1/2} + \#\mathcal{C}^{3/2}V^4 + \frac{\#\mathcal{C}^2V^6}{X}\right)$$

$$\ll X^{o(1)}\left(\#\mathcal{C}^{3/2}V^4 + \frac{\#\mathcal{C}^2V^6}{X}\right).$$
(15.6)

<span id="page-66-1"></span>We substitute (15.3) and (15.6) into (15.2), and obtain

$$\sum_{(a_1,a_2)\in\mathcal{C}_2} 1 \ll X^{o(1)} \Big( \#\mathcal{C}^{5/4} V^2 + \frac{\#\mathcal{C}^{3/2} V^3}{X^{1/2}} \Big).$$

We recall from (15.1) that terms with  $v_1v_2v_3v_4a_1a_2 = 0$  contribute a total  $O(\#\mathcal{C}V^2X^{o(1)})$ , which is negligible compared with the  $\#\mathcal{C}^{5/4}V^2$  term above. Thus we obtain the result.

We see that Lemma 15.2 improves on the trivial bound  $O(X^{o(1)}\min(V^3\#\mathcal{C},\#\mathcal{C}^2))$  if  $V^{8/3+\epsilon} \ll \#\mathcal{C} \ll V^{4-\epsilon} + X^{1-\epsilon}$ .

Proof of Proposition 13.4. We wish to show that

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_2(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}'}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \frac{X^{1-\epsilon}}{NK}$$

in the region  $N \gg X^{9/25}$ . We recall that

$$\mathcal{E}' = \left\{ a < X : F_X\left(\frac{a}{X}\right) \sim \frac{1}{B} \right\} \subseteq \mathcal{E}$$

for some  $B \ll X^{23/80}$ . Trivially, we have that

<span id="page-66-2"></span>
$$\sum_{a_1, a_2 \in \mathcal{E}'} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \le \frac{(\#\mathcal{E}')^2}{B^2}.$$

By Lemma 10.4, we have

$$\#\mathcal{E}' \ll B^{235/154} X^{59/433}.$$

This gives

$$\sum_{a_1, a_2 \in \mathcal{E}'} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll B^{81/77} X^{118/433} \ll B X^{23/80 - \epsilon}$$

on verifying that  $4/77 \times 23/80 + 118/433 < 23/80$ . This gives the required bound if  $NK \ll X^{57/80}/B$ .

Alternatively, if  $NK \gg X^{57/80}/B$ , we use Lemmas 15.1 and 15.2 to bound  $\#(\mathcal{B}_2 \cap (\mathcal{E}')^2)$ , and obtain

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_2(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}'}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \le \frac{\#(\mathcal{B}_2(N, K, \delta) \cap (\mathcal{E}')^2)}{B^2}$$

$$\le \frac{1}{B^2} \#\left\{a_1, a_2 \in \mathcal{E}' : \exists \mathbf{v} \in \mathbb{Z}^4 \setminus \{\mathbf{0}\} \text{ s.t. } \|\mathbf{v}\|_2 \ll \frac{X}{N^2 K}, \mathbf{v} \cdot \mathbf{a} = 0\right\}$$

$$(15.8) \qquad \ll \frac{X^{o(1)}}{B^2} \left((\#\mathcal{E}')^{5/4} \left(\frac{X}{N^2 K}\right)^2 + \frac{(\#\mathcal{E}')^{3/2}}{X^{1/2}} \left(\frac{X}{N^2 K}\right)^3\right).$$

<span id="page-67-1"></span>Here we have written **a** for the vector  $(a_1, a_2, X, 1) \in \mathbb{Z}^4$ .

Since  $NK \gg X^{57/80}/B$ , we have  $X/NK \ll X^{23/80}B$ . Combining this bound with (15.7), we obtain a bounds for  $(\#\mathcal{E}')^{5/4}B^{-2}X/NK$  and  $(\#\mathcal{E}')^{3/2}B^{-2}X^{-1/2}(X/NK)^2$  of the form  $X^aB^b$  for some b>0. Since we are only considering  $B\ll X^{23/80}$ , these expressions are maximized when  $B\asymp X^{23/80}$ . When  $B\asymp X^{23/80}$  we have  $\#\mathcal{E}'\ll X^{23/40}$  and  $X/NK\ll X^{23/40}$ . Thus we obtain the bounds

$$\frac{(\#\mathcal{E}')^{5/4}}{B^2} \frac{X}{NK} \ll X^{115/160} = X^{23/32},$$
$$\frac{(\#\mathcal{E}')^{3/2}}{B^2 X^{1/2}} \left(\frac{X}{NK}\right)^2 \ll X^{75/80} = X^{15/16}.$$

Substituting these bounds into (15.8) gives

$$\sum_{\substack{(a_1, a_2) \in \mathcal{B}_2(N, K, \delta) \\ a_1, a_2 \in \mathcal{E}'}} F_X\left(\frac{a_1}{X}\right) F_X\left(\frac{a_2}{X}\right) \ll \left(\frac{X^{23/32}}{N^2} + \frac{X^{15/16}}{N^3}\right) \frac{X^{1+o(1)}}{NK}.$$

We can then verify that  $2 \times 9/25 > 23/32$  and that  $3 \times 9/25 > 15/16$ , so for  $N \gg X^{9/25}$  this is  $O(X^{1-\epsilon}/NK)$ , as required.

### 16. Modifications for Theorem 1.2

<span id="page-67-0"></span>Theorem 1.2 follows from essentially the same overall approach as in Theorem 1.1. We only provide a brief sketch the proof, leaving the complete details to the interested reader. When q is large, there is negligible benefit from using the  $235/154^{th}$  moment, so we just use  $\ell^1$  bounds. For  $Y = q^k$  a power of q, we let

$$F_Y(\theta) = Y^{-\log(q+s)/\log q} \Big| \sum_{n < Y} \mathbf{1}_{\mathcal{A}}(n) e(n\theta) \Big| = \prod_{i=0}^{k-1} \frac{1}{q-s} \Big| \sum_{\substack{n_i < q \\ n_i \notin \mathcal{B}}} e(n_i q^i \theta) \Big|.$$

The inner sum is  $\leq \min(q - s, s + 2/\|q^i\theta\|)$ . Thus, similarly to Lemma 10.3, we find

$$\sum_{t < Y} F_Y\left(\frac{t}{Y}\right) \ll \frac{1}{(q-s)^k} \prod_{i=0}^{k-1} \left| \sum_{t_i < q} \min\left(q-s, \frac{q}{t_i} + \frac{q}{q-t_i} + s\right)\right| 
= O\left(\frac{q \log q + qs}{q-s}\right)^k.$$
(16.1)

<span id="page-68-0"></span>In particular, for q large enough in terms of  $\epsilon$  and  $s \leq q^{23/80}$ , this is  $O(Y^{23/80+\epsilon})$ . We can use this bound in place of Lemma 10.3 and Lemma 10.4 throughout the argument with the same (or stronger) consequences. This gives the first part of Theorem 1.2.

For the second part of Theorem 1.2, we see that in the special case  $\mathcal{B} = \{0, \dots, s-1\}$  we have

$$\left| \sum_{\substack{n_i < q \\ n_i \notin \mathcal{B}}} e(n_i \theta) \right| = \left| \frac{e((q-s)\theta) - 1}{e(\theta) - 1} \right| \le \min\left(q - s, \frac{2}{\|\theta\|}\right).$$

Using this bound, get a corresponding improvement on (16.1), which gives

(16.2) 
$$\sum_{t < Y} F_Y\left(\frac{t}{Y}\right) \ll \frac{1}{(q-s)^k} \prod_{i=0}^{k-1} \sum_{t_i < q} \min\left(q-s, \frac{q}{t_i} + \frac{q}{q-t_i}\right)$$
$$= O\left(\frac{q \log q + q - s}{q - s}\right)^k.$$

<span id="page-68-1"></span>If  $s \le q - q^{57/80}$  and q is sufficiently large in terms of  $\epsilon$ , this gives a bound  $Y^{23/80+\epsilon}$ . As before, using this bound in place of Lemma 10.3 and Lemma 10.4 throughout gives the result.

For the results mentioned after Theorem 1.2, we find that in the further restricted ranges  $s \leq q^{1/4-\delta}$  (or  $s \leq q-q^{3/4+\delta}$  if  $\mathcal{B}=\{0,\ldots,s-1\}$ ), the bound (16.1) (or (16.2)) give an  $\ell^1$  bound of  $Y^{1/4-\delta/2}$ . Following this through the argument, we obtain a wider Type II range and can estimate bilinear sums provided  $N \in [X^{5/16}, X^{1/2}]$  instead of  $[X^{9/25}, X^{17/40}]$ . By symmetry, we can then also estimate terms in  $N \in [X^{1/2}, X^{11/16}]$ . This allows us to obtain asymptotic estimates for all the terms in the right hand side of the identity

$$S(\mathcal{A}, X^{1/2}) = S(\mathcal{A}, X^{3/8 - 2\epsilon}) - \sum_{X^{3/8 - 2\epsilon} \le p < X^{1/2}} S(\mathcal{A}_p, p),$$

by the equivalents of Proposition 6.1 and Proposition 6.2 adapted to this larger Type II range.

#### 17. Acknowledgments

We thank Ben Green for introducing the author to this problem, Xuancheng Shao for useful discussions and Fabian Karwatowski for some important corrections. We also thank the anonymous referee for many helpful suggestions and corrections. The author is supported by a Clay Research Fellowship and a Fellowship by Examination of Magdalen College, Oxford. Part of this work was performed whilst the author was visiting Stanford university, whose hospitality is gratefully acknowledged.

## References

- <span id="page-69-0"></span>[1] William D. Banks, Alessandro Conflitti, and Igor E. Shparlinski. Character sums over integers with restricted g-ary digits. Illinois J. Math., 46(3):819–836, 2002.
- <span id="page-69-1"></span>[2] William D. Banks and Igor E. Shparlinski. Arithmetic properties of numbers with restricted digits. Acta Arith., 112(4):313–332, 2004.
- <span id="page-69-12"></span><span id="page-69-2"></span>[3] Jean Bourgain. Prescribing the binary digits of primes, II. Israel J. Math., 206(1):165–182, 2015.
- <span id="page-69-3"></span>[4] Sylvain Col. Diviseurs des nombres ellips´ephiques. Period. Math. Hungar., 58(1):1–23, 2009.
- <span id="page-69-4"></span>[5] Jean Coquet. On the uniform distribution modulo one of some subsequences of polynomial sequences. J. Number Theory, 10(3):291–296, 1978.
- <span id="page-69-7"></span>[6] Jean Coquet. On the uniform distribution modulo one of subsequences of polynomial sequences. II. J. Number Theory, 12(2):244–250, 1980.
- <span id="page-69-8"></span>[7] C´ecile Dartyge and Christian Mauduit. Nombres presque premiers dont l'´ecriture en base r ne comporte pas certains chiffres. J. Number Theory, 81(2):270–291, 2000.
- [8] C´ecile Dartyge and Christian Mauduit. Ensembles de densit´e nulle contenant des entiers poss´edant au plus deux facteurs premiers. J. Number Theory, 91(2):230–255, 2001.
- <span id="page-69-15"></span>[9] Harold Davenport. Indefinite quadratic forms in many variables. II. Proc. London Math. Soc. (3), 8:109–126, 1958.
- <span id="page-69-13"></span>[10] Harold Davenport. Multiplicative number theory, volume 74 of Graduate Texts in Mathematics. Springer-Verlag, New York, third edition, 2000. Revised and with a preface by Hugh L. Montgomery.
- <span id="page-69-5"></span>[11] Michael Drmota and Christian Mauduit. Weyl sums over integers with affine digit restrictions. J. Number Theory, 130(11):2404–2427, 2010.
- <span id="page-69-9"></span>[12] Paul Erd˝os, Christian Mauduit, and Andr´as S´ark¨ozy. On arithmetic properties of integers with missing digits. I. Distribution in residue classes. J. Number Theory, 70(2):99–120, 1998.
- <span id="page-69-6"></span>[13] Paul Erd˝os, Christian Mauduit, and Andr´as S´ark¨ozy. On arithmetic properties of integers with missing digits. II. Prime factors. Discrete Math., 200(1-3):149–164, 1999. Paul Erd˝os memorial collection.
- <span id="page-69-17"></span>[14] John Friedlander and Henryk Iwaniec. Opera de cribro, volume 57 of American Mathematical Society Colloquium Publications. American Mathematical Society, Providence, RI, 2010.
- <span id="page-69-16"></span>[15] Glyn Harman. Prime-detecting sieves, volume 33 of London Mathematical Society Monographs Series. Princeton University Press, Princeton, NJ, 2007.
- <span id="page-69-10"></span>[16] Sergei Konyagin. Arithmetic properties of integers with missing digits: distribution in residue classes. Period. Math. Hungar., 42(1-2):145–162, 2001.
- <span id="page-69-11"></span>[17] Christian Mauduit and Jo¨el Rivat. Sur un probl`eme de Gelfond: la somme des chiffres des nombres premiers. Ann. of Math. (2), 171(3):1591–1646, 2010.
- <span id="page-69-14"></span>[18] Hugh L. Montgomery and Robert C. Vaughan. Multiplicative number theory. I. Classical theory, volume 97 of Cambridge Studies in Advanced Mathematics. Cambridge University Press, Cambridge, 2007.

Magdalen College, Oxford, England, OX1 4AU

E-mail address: james.alexander.maynard@gmail.com