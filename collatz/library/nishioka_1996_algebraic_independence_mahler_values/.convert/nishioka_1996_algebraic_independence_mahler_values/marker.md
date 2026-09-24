## **ALGEBRAIC INDEPENDENCE OF MAHLER FUNCTIONS AND THEIR VALUES**

## KUMIKO NlSHIOKA

(Received September 21, 1994, revised March 9, 1995)

**Abstract.** General theorems are proved on the algebraic independence of Mahler functions in several variables and their values at algebraic points.

**1. Introduction and results.** Using Nesterenko's results, we have a satisfactory result (Nishioka [9]) on the algebraic independence of the values of Mahler functions of one variable. However we have been unable to get such a result in the case of several variables (see Tόpfer [11]). Here we study the algebraic independence of the following Mahler functions and their values by Mahler's method.

Let *Ω = (ωij)* be an *n* x *n* matrix with nonnegative integer entries. If z = (z<sup>l</sup> <sup>5</sup> ..., z ) is a point of C", we define a transformation *Ω*: *C<sup>n</sup>* -> *C<sup>n</sup>* by

$$\Omega z = \left( \prod_{j=1}^{n} z_j^{\omega_{1j}}, \ldots, \prod_{j=1}^{n} z_j^{\omega_{nj}} \right)$$

Let *K* be an algebraic number field,/^z),... ,/<sup>m</sup> (z) power series of *n* variables z<sup>l</sup> <sup>5</sup> ..., *z<sup>n</sup>* with coefficients in *K,* convergent in an «-polydisc *U* around the origin. We assume that *f (z\ .*.. ,/<sup>m</sup> (z) satisfy a functional equation of the form

(1) 
$$\begin{pmatrix} f_1(z) \\ \vdots \\ f_m(z) \end{pmatrix} = A \begin{pmatrix} f_1(\Omega z) \\ \vdots \\ f_m(\Omega z) \end{pmatrix} + \begin{pmatrix} b_1(z) \\ \vdots \\ b_m(z) \end{pmatrix}$$

where *A* is an *m* x *m* matrix with entries in A^and *b^z)* are rational functions of *zl9* ..., *z<sup>n</sup>* with coefficients in *K.* Furthermore we suppose that the matrix *Ω* and an algebraic point = (α<sup>l</sup> <sup>5</sup> ..., α<sup>n</sup> ), where α<sup>f</sup> are nonzero algebraic numbers, have the following four properties.

( I ) *Ω* is non-singular and none of its eigenvalues is a root of unity.

Let *p* be the maximum of the absolute values of the eigenvalues of *Ω.* Then *p* is an eigenvalue of *Ω* (Gantmacher [1]) and *p>* 1.

(II) Every entry of the matrix *Ω k* is *O(p<sup>k</sup> )* as *k* tends to infinity.

If every eigenvalue of *Ω* of the absolute value *p* is a simple root of the minimal polynomial of *Ω,* then the property (II) is fulfilled.

(III) If we put 
$$\Omega^k \alpha = (\alpha_1^{(k)}, \ldots, \alpha_n^{(k)})$$
, then

<sup>1991</sup> *Mathematics Subject Classification.* Primary 11J81.

$$\log |\alpha_i^{(k)}| \le -c\rho^k$$
,  $1 \le i \le n$ ,

for all sufficiently large k, where c is a positive constant.

(IV) If f(z) is any nonzero power series of n variables with complex coefficients which converges in some neighborhood of the origin, then there are infinitely many natural numbers k such that  $f(\Omega^k \alpha) \neq 0$ .

Masser [7] gives a property which is equivalent to (IV).

The power series  $f_1(z), \ldots, f_r(z)$  are said to be linearly independent over K modulo  $K(z_1, \ldots, z_n)$   $(K[z_1, \ldots, z_n])$  if  $c_1 f_1(z) + \cdots + c_r f_r(z) \notin K(z_1, \ldots, z_n)$   $(K[z_1, \ldots, z_n])$  for any  $c_1, \ldots, c_r \in K$  which are not all zero.

Theorem 1. Suppose  $\alpha \in U$ . If  $f_1(z), \ldots, f_r(z)$   $(r \le m)$  are linearly independent over K modulo the rational function field  $K(z_1, \ldots, z_n)$ , then  $f_1(\alpha), \ldots, f_r(\alpha)$  are algebraically independent.

COROLLARY. If  $\alpha \in U$ , then

trans.deg<sub>K</sub>
$$K(f_1(\alpha), \ldots, f_m(\alpha))$$
 = trans.deg<sub>K(z)</sub> $K(z)(f_1(z), \ldots, f_m(z))$ .

Theorem 2. Suppose that all  $b_i(z)$  in the functional equation (1) are polynomials. If  $f_1(z), \ldots, f_r(z)$   $(r \le m)$  are linearly independent over K modulo the polynomial ring  $K[z_1, \ldots, z_n]$ , then  $f_1(\alpha), \ldots, f_r(\alpha)$  are algebraically independent for  $\alpha \in U$ .

Kubota [2] and Loxton-van der Poorten [3] study the case where the matrix A is diagonal. We note that they need the further assumption that  $\Omega^k \alpha$   $(k \ge 0)$  are not poles of  $b_i(z)$ .

In Section 2, we shall study the algebraic independence of the functions  $f_1(z), \ldots, f_m(z)$ , and in Section 3, the algebraic independence of the values  $f_1(\alpha), \ldots, f_m(\alpha)$ . Finally in Section 4, we shall give some examples.

ACKNOWLEDGEMENT. The author would like to express her gratitude to the referees for their suggestions.

2. Algebraic independence of Mahler functions. Let C be a field of characteristic 0, L the rational function field  $C(z_1, \ldots, z_n)$  and M the quotient field of the formal power series ring  $C[[z_1, \ldots, z_n]]$ . Let  $\Omega$  be an  $n \times n$  matrix with nonnegative integer entries which is nonsingular and has no roots of unity as eigenvalues. We define an endomorphism  $\tau: M \to M$  by

$$f^{\tau}(z) = f(\Omega z) \qquad (f \in M)$$

where  $\Omega z$  is defined as in Section 1.

The following lemma, which is more general than Lemma 1 in Loxton-van der Poorten [4], can be proved in the same way.

LEMMA 1. If  $g \in M$  satisfies

$$g^{\tau} = cg + d$$
,  $c, d \in C$ ,

then  $g \in C$ .

PROOF. From the theory of nonnegative matrices (cf. Gantmacher [1]), the matrix  $\Omega$  has a positive eigenvalue  $\rho(>1)$  such that no eigenvalue of  $\Omega$  has modulus exceeding  $\rho$ , and to this dominant eigenvalue there corresponds a nonnegative eigenvector u such that  $\Omega u = \rho u$ . By renumbering the variables, if necessary, we may take  $u = {}^{t}(u_1, \ldots, u_m, 0, \ldots, 0)$  with  $u_1, \ldots, u_m > 0$ . This forces  $\Omega$  to have the partitioned form

$$\Omega = \begin{pmatrix} A & B \\ 0 & D \end{pmatrix},$$

where A is  $m \times m$  and D is  $(n-m) \times (n-m)$  and A and D are nonsingular and have no roots of unity as eigenvalues.

We prove the lemma by induction on n. The lemma is immediate in the case n = 1. We put

$$\{R = \langle \mu, u \rangle \mid \mu \in \mathbb{N}^n\} = \{R_0, R_1, \ldots\}, \quad 0 = R_0 < R_1 < \cdots,$$

where  $\langle \mu, u \rangle = \mu_1 u_1 + \cdots + \mu_n u_n$  for  $\mu = (\mu_1, \dots, \mu_n)$ ,  $u = (u_1, \dots, u_n)$ . If  $f(z) \in C[[z_1, \dots, z_n]]$ , we can decompose it as follows:

$$f(z) = \sum_{R} f_{R}(z)$$
, with  $f_{R}(z) = \sum_{\langle \mu, \mu \rangle = R} f_{\mu} z^{\mu}$ ,

where R runs through the sequence  $\{R_k\}_{k\geq 0}$  and each  $f_R(z)$  is a polynomial in  $z'=(z_1,\ldots,z_m)$  of which the coefficients are power series of  $z''=(z_{m+1},\ldots,z_n)$ . Note that, if we write  $z_i=y_is^{\mu_j}$  for  $1\leq j\leq n$ , then

$$f_R(z) = f_R(y) s^R$$
,  $f_R(\Omega z) = f_R(\Omega y) s^{\rho R}$ .

We suppose  $g(z) \neq 0$  and

$$g(z) = p(z)/q(z)$$
,  $p(z), q(z) \in C[[z_1, \ldots, z_n]]$ .

Letting  $p(z) = \sum_{R} p_{R}(z)$ ,  $q(z) = \sum_{R} q_{R}(z)$ , we have

$$\begin{split} (*) \qquad & \left(\sum_{R} p_{R}(\Omega y) s^{\rho R}\right) \left(\sum_{R} q_{R}(y) s^{R}\right) \\ & = c \left(\sum_{R} p_{R}(y) s^{R}\right) \left(\sum_{R} q_{R}(\Omega y) s^{\rho R}\right) + d \left(\sum_{R} q_{R}(y) s^{R}\right) \left(\sum_{R} q_{R}(\Omega y) s^{\rho R}\right). \end{split}$$

Take the least  $R_i$  and  $R_j$  such that  $p_{R_i}(y) \neq 0$  and  $q_{R_j}(y) \neq 0$ , respectively. We observe that  $R_i = R_j$ . For if  $R_i > R_j$ , then the term with least degree in s on the left hand side above is  $p_{R_i}(\Omega y) q_{R_i}(y) s^{\rho R_i + R_j}$  and that of the right hand side above is

*dqRj(y)qRj(Ωy)sRj+pRj ,* a contradiction. In the case *Rt<Rj,* we can also deduce a contradiction. Hence *R<sup>t</sup> = Rj* and comparing the coefficients of the terms of lowest degree in *s* of both sides, we have

$$p_{R_i}(\Omega y) q_{R_i}(y) = c p_{R_i}(y) q_{R_i}(\Omega y) + d q_{R_i}(y) q_{R_i}(\Omega y)$$

We shall show below that this implies*pRi(y)lqRiiy)εC.* We omit the subscript *R<sup>t</sup> .* We can write *p(y)* and *q(y)* as polynomials in *y' = (y<sup>u</sup>* ..., *y<sup>m</sup> ),* say,

$$p(y) = \sum_{\mu} p_{\mu}(y'')y'^{\mu}$$
,  $q(y) = \sum_{\mu} q_{\mu}(y'')y'^{\mu}$ ,

where the coefficients are power series in *y" = (y<sup>m</sup> + ι, -* , *y<sup>n</sup> ).* Then

$$p(\Omega^{k}y) = \sum_{\mu} p_{\mu}(D^{k}y'')y''^{\mu(BD^{k-1} + ABD^{k-2} + \dots + A^{k-1}B)}y'^{\mu A^{k}},$$

$$q(\Omega^{k}y) = \sum_{\mu} q_{\mu}(D^{k}y'')y''^{\mu(BD^{k-1} + ABD^{k-2} + \dots + A^{k-1}B)}y'^{\mu A^{k}}$$

We define the rank of a term *ay'<sup>μ</sup> ,* with α^Ό, to be *μ.* Ranks are ordered lexico graphically. For /c = 0, 1, 2,..., let *μkA k* and *vkA* be the exponents of the terms of lowest rank in the polynomials *p(Ω<sup>k</sup> y)* and *q(Ω<sup>k</sup> y),* respectively. The ranks *μ<sup>k</sup>* and *v<sup>k</sup>* are uniquely determined since *A* is nonsingular. Because *v<sup>k</sup>* has only finitely many possibilities, there are a vector v and an infinite set *A* of nonnegative integers such that *v<sup>k</sup> = v* for any *keA.* Since *μ<sup>k</sup>* also has only finitely many possibilities, there are nonnegative integers *h,keA* such that *h<k* and *μ<sup>h</sup> = μ<sup>k</sup> ( = μ).* Since

$$\frac{p(\Omega^h y)}{q(\Omega^h y)} = c^h \frac{p(y)}{q(y)} + (c^{h-1} + c^{h-2} + \dots + 1) d,$$

$$\frac{p(\Omega^{k}y)}{q(\Omega^{k}y)} = c^{k} \frac{p(y)}{q(y)} + (c^{k-1} + c^{k-2} + \dots + 1) d,$$

we have

$$\frac{p(\Omega^k y)}{q(\Omega^k y)} = c^{k-h} \frac{p(\Omega^h y)}{q(\Omega^h y)} + d'$$

Therefore

$$p(\Omega^k y)q(\Omega^h y) = c^{k-h}p(\Omega^h y)q(\Omega^k y) + d'q(\Omega^k y)q(\Omega^h y) \ .$$

The terms of lowest rank of *p(Ω<sup>k</sup> y)q(Ω<sup>h</sup> y), p(Ω<sup>h</sup> y)q(Ω<sup>k</sup> y)* and *q{Ω<sup>k</sup> y)q{Ω<sup>h</sup> y)* are *μkA k + vhA h , μhA h + vkA k* and *vkA k + vhA h ,* respectively. Hence two of these are equal and so *μ = v.* Comparing the coefficients of the terms of lowest rank on the left and right hand sides, we get

$$p_{\mu}(D^{k}y^{\prime\prime})q_{\mu}(D^{h}y^{\prime\prime}) = c^{k-h}p_{\mu}(D^{h}y^{\prime\prime})q_{\mu}(D^{k}y^{\prime\prime}) + d^{\prime}q_{\mu}(D^{k}y^{\prime\prime})q_{\mu}(D^{h}y^{\prime\prime}) \; .$$

By the induction hypothesis,  $p_{\mu}(D^hy'') = aq_{\mu}(D^hy'')$  for some  $a \in C^{\times}$ , and therefore  $p_{\mu}(y'') = aq_{\mu}(y'')$ . If we put r(y) = p(y) - aq(y), then r(y) has no term of rank  $\mu = v$  and

$$\begin{split} r(\Omega y) q(y) &= p(\Omega y) q(y) - a q(\Omega y) q(y) \\ &= c p(y) q(\Omega y) + d q(y) q(\Omega y) - a q(\Omega y) q(y) \\ &= c r(y) q(\Omega y) + (ca + d - a) q(y) q(\Omega y) \;. \end{split}$$

If  $r(y) \neq 0$ , we can apply the above construction to r(y) in place of p(y) and reach a contradiction. Thus r(y) = 0 and  $p_{R_i}(y) = aq_{R_i}(y)$ , where a = ca + d. Next we shall prove that  $p_{R_j}(y) = aq_{R_j}(y)$  for any  $j \geq i$  by induction on j. We may assume  $c \neq 0$ . We compare the coefficients of  $s^{\rho R_i + R_j}$  on both sides of (\*). If  $\rho R_i + R_j = \rho R_{i'} + R_{j'}$  for some  $(i', j') \neq (i, j)$ ,  $(i', j' \geq i)$ , we can easily see that i', j' < j. By the induction hypothesis, we get

$$p_{R_{i'}}(y) = aq_{R_{i'}}(y)$$
,  $p_{R_{i'}}(y) = aq_{R_{i'}}(y)$ .

Hence

$$aq_{R_i}(\Omega y)q_{R_i}(y) = p_{R_i}(\Omega y)q_{R_i}(y) = cp_{R_i}(y)q_{R_i}(\Omega y) + dq_{R_i}(y)q_{R_i}(\Omega y)$$
.

Dividing both sides by  $q_{R_i}(\Omega y)$ , we get

$$aq_{R_i}(y) = cp_{R_i}(y) + dq_{R_i}(y)$$
.

Since a-d=ca and  $c \neq 0$ , we have  $p_{R_j}(y)=aq_{R_j}(y)$ . Hence the assertion is proved and we get g(z)=p(z)/q(z)=a.

THEOREM 3. Suppose that  $f_{ij} \in M$  (i = 1, ..., k, j = 1, ..., n(i)) satisfy the functional equation

$$\begin{pmatrix} f_{i1}^{\tau} \\ \vdots \\ \vdots \\ f_{in(i)}^{\tau} \end{pmatrix} = \begin{pmatrix} a_{i} & & & & & \\ a_{21}^{(i)} & a_{i} & & & \\ \vdots & & \ddots & & \\ a_{n(i)1}^{(i)} & \cdots & a_{n(i)n(i)-1}^{(i)} & a_{i} \end{pmatrix} \quad \begin{pmatrix} f_{i1} \\ \vdots \\ \vdots \\ f_{in(i)} \end{pmatrix} + \begin{pmatrix} b_{i1} \\ \vdots \\ \vdots \\ b_{in(i)} \end{pmatrix},$$

where  $a_i$ ,  $a_{st}^{(i)} \in C$ ,  $a_i \neq 0$ ,  $a_{ss-1}^{(i)} \neq 0$  and  $b_{ij} \in L$ . If  $f_{ij}$  (i = 1, ..., k, j = 1, ..., n(i)) are algebraically dependent over L, then there exist a nonempty subset  $\{i_1, ..., i_r\}$  of  $\{1, ..., k\}$  and nonzero elements  $c_1, ..., c_r$  of C such that

$$a_{i_1} = \cdots = a_{i_r}$$
,  $g = c_1 f_{i_1 1} + \cdots + c_r f_{i_r 1} \in L$ .

Here g satisfies  $g^{\tau} = a_{i_1}g + c_1b_{i_11} + \cdots + c_rb_{i_r1}$ .

PROOF. We prove the theorem by induction on  $\sum_{i=1}^{k} n(i)$ . We assume that  $\sum_{i=1}^{k} n(i) \ge 1$  and that  $f_{ij}$   $(i=1,\ldots,k,j=1,\ldots,n(i))$  are algebraically dependent over L.

By the induction hypothesis we may assume *f u (ί=* 1,..., *k, j =* 1,..., *n(i))* except *fknik)* are algebraically independent over *L.* Let *Xij(i=l,...,k,j=l,..., n(i))* be indeterminates and define an endomorphism *T* of the polynomial ring M[X] by

$$Ta = a^{t} \qquad (a \in M),$$

$$\begin{pmatrix} TX_{i1} \\ \vdots \\ \vdots \\ TX_{in(i)} \end{pmatrix} = \begin{pmatrix} a_{i} & & & & & \\ a_{21}^{(i)} & a_{i} & & & \\ \vdots & & \ddots & & \\ a_{n(i)1}^{(i)} & \cdots & a_{n(i)n(i)-1}^{(i)} & a_{i} \end{pmatrix} \quad \begin{pmatrix} X_{i1} \\ \vdots \\ \vdots \\ X_{in(i)} \end{pmatrix} + \begin{pmatrix} b_{i1} \\ \vdots \\ \vdots \\ b_{in(i)} \end{pmatrix}.$$

There exists a nonconstant polynomial *FeL[X]* such that F(/) = 0. We may assume *F* to be irreducible. Put

$$F = \sum_{I} b_{I} X^{I} \qquad (b_{I} \in L)$$

Then

$$TF(f) = \sum_{I} b_{I}^{\tau} (f^{\tau})^{I} = \left(\sum_{I} b_{I} f^{I}\right)^{\tau} = 0$$
.

As a polynomial of *Xkn{k), F* divides *TF.* Since *F* is irreducible in *L[X\ F* divides *TF* in *L[X~].* Comparing the total degrees of *F* and *TF,* we have

$$TF = aF$$
 for some  $a \in L$ .

The nonzero monomials of *F* can be ordered lexicographically with

$$X_{11} < X_{12} < \cdots < X_{1n(i)} < X_{21} < \cdots < X_{kn(k)}$$

We may assume that the coefficient of the largest term of *F* is 1. Comparing the coefficients of the largest terms of *TF* and *aF,* we get *aeC.* Let *P* be a polynomial with the least total degree among the nonconstant elements of L[X] such that

$$TF = aF + c$$
 for some  $a, c \in C$ .

Suppose that

$$(2) TP = aP + c, a, c \in C.$$

We denote by *Dtj* the derivation *d/dX^.* Then we have

$$a_i T D_{in(i)} P = D_{in(i)} T P = D_{in(i)} (aP + c) = a D_{in(i)} P$$
.

Since

total deg 
$$D_{in(i)}P < \text{total deg } P$$

*Din{i)P* must belong to *L.* By Lemma 1 we obtain

$$D_{in(i)}P = c_{in(i)} \in C$$
.

Then  $Q = P - \sum_{i=1}^{k} c_{in(i)} X_{in(i)}$  is a polynomial of  $X_{ij}$  (i = 1, ..., k, j = 1, ..., n(i) - 1) with coefficients in L. Since

$$\begin{split} D_{i\,n(i)-1}TQ &= a_i T D_{i\,n(i)-1} Q = a_i T D_{i\,n(i)-1} P \;, \\ D_{i\,n(i)-1}TQ &= D_{i\,n(i)-1} \bigg( a P + c - \sum_{r=1}^k \, c_{rn(r)} \bigg( \sum_{s=1}^{n(r)} \, a_{n(r)s}^{(r)} X_{rs} + b_{rn(r)} \bigg) \bigg) \\ &= a D_{i\,n(i)-1} P - c_{i\,n(i)} a_{n(i)\,n(i)-1}^{(i)} \end{split}$$

and

total deg 
$$D_{in(i)-1}P < \text{total deg } P$$
,

 $D_{in(i)-1}P$  must belong to L. By Lemma 1,

$$D_{in(i)-1}P = c_{in(i)-1} \in C$$
.

Continuing this, we obtain

$$P = \sum_{i,j} c_{ij} X_{ij} + b \qquad (c_{ij} \in C, b \in L).$$

By the equality (2),

(3) 
$$TP = \sum_{i,j} c_{ij} (a_i X_{ij} + a_{jj-1}^{(i)} X_{ij-1} + \dots + a_{j1}^{(i)} X_{i1} + b_{ij}) + b^{\mathsf{T}}$$
$$= a \left( \sum_{i,j} c_{ij} X_{ij} + b \right) + c.$$

Let  $\{i_1, \ldots, i_r\}$  be the set of i for which there exists nonzero  $c_{ij}$  for some j and define

$$J_h = \max\{j \mid c_{i_h, j} \neq 0\}, \qquad 1 \leq h \leq r.$$

Comparing the coefficient of  $X_{i_hJ_h}$  on the left hand side with the right hand side in (3), we have  $c_{i_hJ_h}a_{i_h}=ac_{i_hJ_h}$  and therefore  $a_{i_1}=\cdots=a_{i_r}=a$ . Assume  $J_h>1$  for some h. Comparing the coefficient of  $X_{i_hJ_{h-1}}$  in (3), we have

$$c_{i_h J_h} a_{J_h J_h - 1}^{(i_h)} + c_{i_h J_h - 1} a_{i_h} = a c_{i_h J_h - 1} \ .$$

This contradicts the assumption  $a_{J_hJ_{h-1}}^{(i_h)}\neq 0$ . Therefore  $J_h=1$  for every h and

$$P = \sum_{h=1}^{r} c_{i_h 1} X_{i_h 1} + b , \qquad c_{i_h 1} \neq 0 , \quad b \in L .$$

By the equality (3),

$$TP = \sum_{h=1}^{r} c_{i_h 1} (a_{i_h} X_{i_h 1} + b_{i_h 1}) + b^{\tau} = a \left( \sum_{h=1}^{r} c_{i_h 1} X_{i_h 1} + b \right) + c$$

and therefore

$$\sum_{h=1}^{r} c_{i_h 1} b_{i_h 1} + b^{\tau} = ab + c.$$

By this we obtain

$$\left(\sum_{h=1}^{r} c_{i_h 1} f_{i_h 1} + b\right)^{\tau} = \sum_{h=1}^{r} c_{i_h 1} (a f_{i_h 1} + b_{i_h 1}) + b^{\tau} = a \left(\sum_{h=1}^{r} c_{i_h 1} f_{i_h 1} + b\right) + c.$$

By Lemma 1,  $\sum_{h=1}^{r} c_{i_h 1} f_{i_h 1} + b$  must belong to C. This completes the proof.

THEOREM 4. Let  $f_1(z), \ldots, f_m(z) \in M$  satisfy the functional equation (1), where A is an  $m \times m$  matrix with entries in C and  $b_i(z) \in L$ . If  $f_1, \ldots, f_m$  are algebraically dependent over L, then there exist  $c_1, \ldots, c_m \in C$ , not all zero, such that

$$\sum_{i=1}^{m} c_i f_i \in L.$$

PROOF. When det A = 0, the assertion is trivial. Thus we assume det  $A \neq 0$ . Let  $B = P^{-1}A^{-1}P$  be the Jordan canonical form of the matrix  $A^{-1}$ , where B and P are  $m \times m$  matrices with entries in the algebraic closure  $\overline{C}$  of C. Then we have

$$P^{-1}\begin{pmatrix} f_1^{\mathsf{t}} \\ \vdots \\ f_m^{\mathsf{t}} \end{pmatrix} = P^{-1} \begin{pmatrix} A^{-1} \begin{pmatrix} f_1 \\ \vdots \\ f_m \end{pmatrix} - A^{-1} \begin{pmatrix} b_1 \\ \vdots \\ b_m \end{pmatrix} \right) = BP^{-1} \begin{pmatrix} f_1 \\ \vdots \\ f_m \end{pmatrix} - P^{-1}A^{-1} \begin{pmatrix} b_1 \\ \vdots \\ b_m \end{pmatrix}.$$

By applying Theorem 3 to the matrix B, there exists a nonzero vector  $(c_1, \ldots, c_m) \in \overline{C}^m$  such that

$$g(z) = (c_1, \ldots, c_m)P^{-1} \begin{pmatrix} f_1 \\ \vdots \\ f_m \end{pmatrix} \in \overline{C}(z_1, \ldots, z_n).$$

Putting  $(d_1, ..., d_m) = (c_1, ..., c_m)P^{-1}$ , we get

$$g = d_1 f_1 + \cdots + d_m f_m ,$$

where  $d_1, \ldots, d_m$  are not all zero. We can put

$$g = p/q$$
,  $p \in \overline{C}[z_1, \ldots, z_n]$ ,  $q \in C[z_1, \ldots, z_n]$ .

Let  $f \in C[[z_1, \ldots, z_n]]$  be a common denominator of  $f_1, \ldots, f_m$ . There exist elements  $\beta_1, \ldots, \beta_s$  of  $\overline{C}$  which are linearly independent over C such that  $d_1, \ldots, d_m$  and the

coefficients of *p* are linear combinations of *β<sup>u</sup>* ..., *β<sup>s</sup>* over C Comparing the coefficients of *βi* in the equality

$$fqf_1d_1+\cdots+fqf_md_m=fp$$

we complete the proof.

LEMMA 2. *If A, BeC[z<sup>u</sup>* ..., z ] *are coprime, then so are A and B .*

PROOF. We may assume C to be algebraically closed. Assume that an irreducible polynomial *P* divides both *A* and *B .* Let x = (x l J ...,x J be a generic point of the algebraic variety defined by *P* over C. Since *A\x) = B (x)* = 0, we know that *Ωx* is a zero of both *A* and *B.* By the fact that

trans.deg<sub>C</sub> 
$$C(\Omega x)$$
 = trans.deg<sub>C</sub>  $C(x)$  =  $n-1$ ,

*Ωx* is a generic point of the algebraic variety defined by an irreducible polynomial *Q* over *C.* Hence *Q* divides both *A* and *B,* a contradiction.

THEOREM 5. *Let f l 9* . . . ,/ <sup>m</sup> e M *satisfy the assumptions of Theorem* 4 *and bi (z)eClz<sup>1</sup> ,* ... ,zj/(9r *every i. Iff* ... ,/<sup>m</sup>  *are algebraically dependent over* L, *then there exist cl9 ...,c<sup>m</sup> eC, not all zero, such that*

$$\sum_{i=1}^m c_i f_i \in C[z_1, \ldots, z_n].$$

PROOF. When det^ = 0, the assertion is trivial. We thus assume det^/O. In the same way as in the proof of Theorem 4, we get *g e C(zl9*..., z<sup>n</sup> ), where *g* satisfies a functional equation

$$g^{\tau} = ag + b$$
,  $a \in \overline{C}$ ,  $b \in \overline{C}[z_1, \ldots, z_n]$ .

Put *g = A/B,* where *A,BeC[z<sup>u</sup>* ..., z J are coprime. Then by Lemma 2, ,4 and J5 are coprime and

$$BA^{\tau} = aAB^{\tau} + bBB^{\tau} .$$

Therefore *B* divides *B* and *B* divides *B .* Hence *B /BeC.* By Lemma 1, *B* must belong to C and so *geC[z<sup>x</sup> ,*..., zj . We can complete the proof in the same way as in the proof of Theorem 4.

**3. Algebraic independence of the values of Mahler functions.** The following lemma was proved by Loxton and van der Poorten (cf. [9]). We restate it here for the reader's convenience.

LEMMA 3. *Suppose that Ω, oc satisfy the properties* (I)-(IV) *and*

$$\psi(z;x) = \sum_{i=1}^{q} \sum_{j=1}^{d_i} \theta_i^x x^{j-1} g_{ij}(z) ,$$

where  $\theta_i$  are distinct nonzero complex numbers and  $g_{ij}(z) \in C[[z_1, \ldots, z_n]]$  are regular at the origin. If  $\psi(\Omega^k \alpha, k) = 0$  for all sufficiently large k, then  $g_{ij}(z) = 0$  for every i, j.

PROOF. We prove this by induction on  $\sum_{i=1}^{q} d_i$ . If  $\sum_{i=1}^{q} d_i = 1$ , the lemma is true by the property (IV). Let  $\sum_{i=1}^{q} d_i > 1$  and  $g(z) = g_{qd_q}(z) \neq 0$ . We may assume  $\theta_q = 1$ . Consider

$$\xi(z;x) = g(\Omega z)\psi(z;x) - g(z)\psi(\Omega z;x+1) = \sum_{i=1}^{q-1} \sum_{j=1}^{d_i} \theta_i^x x^{j-1} h_{ij}(z) + \sum_{j=1}^{d_q-1} x^{j-1} h_j(x) ,$$

where

$$h_j(z) = g(\Omega z)g_{qj}(z) - g(z)\sum_{s=j}^{d_q} {s-1 \choose j-1}g_{qs}(\Omega z)$$
  $(j=1,\ldots,d_q-1)$ 

and

$$h_{ij}(z) = g(\Omega z)g_{ij}(z) - \theta_i g(z) \sum_{s=j}^{d_i} {s-1 \choose j-1} g_{is}(\Omega z)$$
  $(j=1,\ldots,q-1,j=1,\ldots,d_i)$ .

Now,  $\xi(\Omega^k \alpha; k) = 0$  for all sufficiently large k, so by the induction hypothesis,  $h_j(z)$  and  $h_{ij}(z)$  are all identically zero. Since

$$h_{d_{q}-1}(z) = g(\Omega z)g_{qd_{q}-1}(z) - g(z)(g_{qd_{q}-1}(\Omega z) + (d_{q}-1)g_{qd_{q}}(\Omega z)) = 0,$$

we have

$$\frac{g_{qd_q-1}(z)}{g(z)} = \frac{g_{qd_q-1}(\Omega z)}{g(\Omega z)} + d_q - 1.$$

By Lemma 1,  $g_{qd_q-1}(z)/g(z) \in C$ , and so  $d_q-1=0$ . By the assumption  $\sum_{i=1}^q d_i > 1$ , we know that  $q \ge 2$  and

$$h_{1d_1}\!(z)\!=\!g(\Omega z)g_{1d_1}\!(z)\!-\!\theta_1g(z)g_{1d_1}\!(\Omega z)\!=\!0\ .$$

Thus  $g_{1d_1}(z)/g(z) \in \mathbb{C}$  by Lemma 1. Since  $\theta_1 \neq 1$ , we have  $g_{1d_1}(z) = 0$ . By the induction hypothesis,  $g_{ij}(z)$  are all identically zero.

Theorem 6. Suppose that  $f_1(z), \ldots, f_m(z) \in K[[z_1, \ldots, z_n]]$  satisfy the functional equation (1),  $\Omega$ ,  $\alpha$  satisfy the properties (I)–(IV) and for all  $k \ge 0$ ,  $\Omega^k \alpha \in U$  and  $b_i(z)$  are defined at  $\Omega^k \alpha$ . If  $f_1(z), \ldots, f_m(z)$  are algebraically independent over  $K(z_1, \ldots, z_n)$ , then  $f_1(\alpha), \ldots, f_m(\alpha)$  are algebraically independent.

We note that  $f_1(z), \ldots, f_m(z)$  are algebraically independent over  $K(z_1, \ldots, z_n)$  if and only if they are algebraically independent over  $C(z_1, \ldots, z_n)$ .

**PROOF.** We may assume that  $\alpha_1, \ldots, \alpha_n$  and the eigenvalues of A are all contained in K. Since  $f_1(z), \ldots, f_m(z)$  are algebraically independent over  $K(z_1, \ldots, z_n)$ , we have det  $A \neq 0$ . By the functional equation (1), we have

$$f(z) = A^k f(\Omega^k z) + \sum_{j=0}^{k-1} A^j b(\Omega^j z) = A^k f(\Omega^k z) + b^{(k)}(z), \qquad b^{(k)}(z) = \sum_{j=0}^{k-1} A^j b(\Omega^j z).$$

Replacing  $\Omega$  by any convenient power of  $\Omega$ , we may assume that the multiplicative subgroup generated by the eigenvalues of A is torsion free. Assume that  $f_1(\alpha), \ldots, f_m(\alpha)$  are algebraically dependent. Then there is a relation of algebraic dependence

$$\sum_{\substack{\mu = (\mu_1, \dots, \mu_m) \\ |\mu| = \mu_1 + \dots + \mu_m \le L}} \tau_{\mu} f_1(\alpha)^{\mu_1} \cdots f_m(\alpha)^{\mu_m} = 0 ,$$

where  $\tau_{\mu}$  are integers not all zero. Let  $t_{\mu}(\mu = (\mu_1, \dots, \mu_m), |\mu| \leq L)$  be indeterminates and put

$$F(z;t) = \sum_{\substack{\mu = (\mu_1, \dots, \mu_m) \\ |\mu| = \mu_1 + \dots + \mu_m \le L}} t_{\mu} f_1(z)^{\mu_1} \cdots f_m(z)^{\mu_m} = \sum_{\mu} t_{\mu} f(z)^{\mu}.$$

We define  $t_{\mu}^{(k)}$  by the equality

$$F(z\,;\,t) = \sum_{\mu} t_{\mu} f(z)^{\mu} = \sum_{\mu} t_{\mu} (A^k f(\Omega^k z) + b^{(k)}(z))^{\mu} = \sum_{\mu} t_{\mu}^{(k)} f(\Omega^k z)^{\mu} \;.$$

Let  $x_{11}, \ldots, x_{1m}, \ldots, x_{m1}, \ldots, x_{mm}, w_1, \ldots, w_m, y_1, \ldots, y_m$  be indeterminates and put

$$\sum_{\mu} t_{\mu} \begin{pmatrix} \begin{pmatrix} x_{11} & \cdots & x_{1m} \\ \vdots & & \vdots \\ x_{m1} & \cdots & x_{mm} \end{pmatrix} \begin{pmatrix} w_{1} \\ \vdots \\ w_{m} \end{pmatrix} + \begin{pmatrix} y_{1} \\ \vdots \\ y_{m} \end{pmatrix}^{\mu} = \sum_{\mu} T_{\mu}(t; x; y) w^{\mu}.$$

Then  $t_{\mu}^{(k)} = T_{\mu}(t; A^k; b^{(k)}(z))$  and

$$F(z;t) = F(\Omega^k z; T(t; A^k; b^{(k)}(z)))$$
.

Therefore

(4) 
$$0 = F(\alpha; \tau) = F(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))).$$

We note that  $T_{\mu}(\tau; A^0; b^{(0)}(z)) = \tau_{\mu}$ . Put

$$V(\tau) = \{Q(t) \in K[t] \mid Q(T(\tau; A^k; y)) = 0 \text{ for any } k \ge 0\}.$$

PROPOSITION 1.  $V(\tau)$  is a prime ideal of K[t].

PROOF.  $Q(T(\tau; A^k; y))$  is a linear recurrence with characteristic roots in a torsion free group. Here a linear recurrence is a sequence of the form

$$\sum_{i=1}^{q} g_i(k)\theta_i^k, \qquad k \ge 0,$$

where  $g_1(x), \ldots, g_q(x)$  are polynomials in x and  $\theta_1, \ldots, \theta_q$  are the characteristic roots.

62 K. NISHIOKA

Suppose that  $Q_1, Q_2 \in K[t]$  and  $Q_1Q_2 \in V(\tau)$ . Then for every k, at least one of  $Q_1(T(\tau; A^k; y))$  and  $Q_2(T(\tau; A^k; y))$  is zero. Thus one of these linear recurrences has infinitely many zeros, and so it is a zero linear recurrence by Skolem-Lech-Mahler's theorem.

PROPOSITION 2. If P(z;t) is a polynomial in the variables  $z=(z_1,\ldots,z_n)$  and  $t=(t_n)$ , then the following assertions are equivalent.

- (i)  $P(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))) = 0$  for all large k.
- (ii) If  $P(z;t) = \sum_{\lambda} Q_{\lambda}(t) z^{\lambda}$ , then  $Q_{\lambda}(t) \in V(\tau)$  for every  $\lambda$ .

PROOF. Assume (i) and put

$$Q_{\lambda}(T(\tau; A^k; f(\alpha) - A^k w)) = \sum_{\mu} R_{\lambda\mu}(k) w^{\mu}.$$

Then  $R_{\lambda\mu}(k)$  are linear recurrences and since  $b^{(k)}(\alpha) = f(\alpha) - A^k f(\Omega^k \alpha)$ ,

$$P(\Omega^k\alpha\,;\,T(\tau\,;\,A^k\,;\,b^{(k)}(\alpha))) = \sum_{\lambda}\sum_{\mu}R_{\lambda\mu}(k)\,f(\Omega^k\alpha)^{\mu}(\Omega^k\alpha)^{\lambda}\;.$$

By Lemma 3,  $R_{\lambda\mu}(k)$  are zero linear recurrences since  $z, f_1(z), \ldots, f_m(z)$  are algebraically independent over K. Hence

$$Q_{\lambda}(T(\tau; A^k; f(\alpha) - A^k w)) = 0$$

for every  $k \ge 0$ . Since  $w_1, \ldots, w_m$  are variables,

$$Q_{\lambda}(T(\tau;A^{k};y))=0$$

for every  $k \ge 0$  and so  $Q_{\lambda}(t) \in V(\tau)$ . The converse is immediate.

DEFINITION. If  $P(z;t) = \sum_{\lambda} p_{\lambda}(t)z^{\lambda}$  is a formal power series in the variables  $z_1, \ldots, z_n$  with coefficients in K[t], then the *index* of P(z;t) is defined to be the least integer  $|\lambda|$  for which  $P_{\lambda}(t) \notin V(\tau)$ . If there are no such integers, we define the *index* of P(z;t) is  $\infty$ .

By Proposition 1, we have

$$\operatorname{index}(P_1(z;t)P_2(z;t)) = \operatorname{index} P_1(z;t) + \operatorname{index} P_2(z;t)$$
.

Proposition 3. index  $F(z;t) < \infty$ .

PROOF.  $F(z;\tau) \neq 0$ , since  $f_1(z), \ldots, f_m(z)$  are algebraically independent. By the property (IV), there exists  $k_0$  such that  $F(\Omega^{k_0}\alpha;\tau) \neq 0$ . Suppose that

$$F(z;t) = \sum_{\lambda} p_{\lambda}(t) z^{\lambda}$$

and index  $F(z;t) = \infty$ . Then  $p_{\lambda}(t) \in V(\tau)$  for every  $\lambda$  and therefore

$$F(\Omega^{k_0}\alpha; \tau) = \sum_i p_{\lambda}(T(\tau; A^0; b^{(0)}(\Omega^{k_0}\alpha)))(\Omega^{k_0}\alpha)^{\lambda} = 0$$

a contradiction.

Let *p* be a nonnegative integer, *R(p)* the *K-*vector space of polynomials in *K[t]* of degree at most *p* in each *t μ ,* and *d(p)* the dimension over *K* of the factor space *R(p) = R(p)/(R(p)n V(τ)).* The coset containing a polynomial *P(ή* of *R(p)* in Λ(p) is denoted by P(ί).

PROPOSITION 4.

PROOF. Every polynomial *Q(t)* e *R(2p)* can be written in the form

$$Q(t) = \sum_{\varepsilon} \left( \prod_{\mu} t_{\mu}^{\varepsilon(\mu)p} \right) Q_{\varepsilon}(t) ,$$

where *ε* ranges through the functions from *{μ}\<sup>μ</sup> \<<sup>L</sup>* to {0, 1} and *Q (t)eR{p).* Let *Pβ) = Y\<sup>μ</sup> tT)P* If {5i(ί), . ,βd(P)(ί)} is a basis of *~R(p),* then {ΛW&W},.. generates *R(2p).*

PROPOSITION 5. *Let p be a sufficiently large natural number. Then there are polynomials P<sup>0</sup> (z;* ί),..., *P<sup>v</sup> (z\* ί)eX[z;ί] *with algebraic integer coefficients and degrees at most p in each variable such that the following assumptions are satisfied.*

- (i) indexP<sup>0</sup> (z; ί)<°o.
- (ii) index(^^ = 0P (z; *t)F(z; t)<sup>h</sup> )>c (p-\-ί)1+n~\ where c<sup>1</sup> is a positive constant.*

PROOF. If *{Q[p)(t),*..., *Q( d f p)(ή}* is a basis of *R(p)* over *K,* a typical polynomial *Ph (z t)* can be expressed in the form

$$P_{h}(z;t) = \sum_{\lambda} P_{h\lambda}(t)z^{\lambda} , \quad \overline{P}_{h\lambda}(t) = \sum_{i=1}^{d(p)} g_{h\lambda i} \overline{Q}_{i}^{(p)}(t) \qquad (q_{h\lambda i} \in K) .$$

Let

$$E(z;t) = \sum_{h=0}^{p} P_h(z;t) F(z;t)^h = \sum_{\lambda} E_{\lambda}(t) z^{\lambda}$$
.

Then *E (t)eR(2p)* and we obtain expressions for the *E (ή* which can be written in terms of *Q[2p\t),*..., *Qtf&iή.* The coefficients of *Q\2p\t) (ί=* 1,..., d(2p)) are a system of *d(2p)* homogeneous linear forms of *ghλi* over *K* whose simultaneous vanishing is equiv alent to *E (t) = 0.* If we wish *E(z; t)* to have index at least equal to /=[2~(L+1)m ' ~ (p + l ) 1 + ~ ] — 1, then we have to solve a system off *<sup>n</sup> )d(2p)(<J<sup>n</sup> d(2p))* homogeneous \ *<sup>n</sup> )* linear equations in (p+ *l)n + 1d(p)* variables *ghλi.* By Proposition 4, we have

$$(p+1)^{n+1}d(p) > J^n 2^{(L+1)^m}d(p) \ge J^n d(2p)$$

This implies that there is a function *E(z t)* with index *I>J* such that index*P<sup>h</sup> {z\t)φco* for some *h.* Let r be the smallest among such *h* and put

$$E_0(z;t) = \sum_{h=r}^{p} P_h(z;t) F(z;t)^{h-r}.$$

Then

$$I = \operatorname{index} F(z; t)^{r} E_{0}(z; t) = r \operatorname{index} F(z; t) + \operatorname{index} E_{0}(z; t) .$$

By Proposition 3, we have

index 
$$E_0(z;t) \ge c_1(p+1)^{1+n^{-1}}$$

and so *E<sup>0</sup> (z; t)* satisfies (i) and (ii).

Let *E(z;t)* be the *Y<sup>j</sup> P h = QP<sup>h</sup> (z;t)F(z;t)<sup>h</sup>* in Proposition 5, and / = index*E(z t).* In what follows, *cί9 c<sup>2</sup> ,* ... are positive constants independent of fc, p while *c<sup>x</sup> (p\ c<sup>2</sup> (p),*. . are positive constants depending on *p* and independent of *k.*

PROPOSITION 6. *Ifk>c<sup>2</sup> (p)<sup>9</sup> then*

$$\log |E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))| \le -c_3(p+1)^{1+n^{-1}} \rho^k$$

PROOF. By the equality

$$f(\alpha) = A^k f(\Omega^k \alpha) + b^{(k)}(\alpha)$$

we have | *bf\a) \ < c\* and

$$|T(\tau; A^k; b^{(k)}(\alpha))| \le c_5^k$$

*E(z t)* is a polynomial in the variables ί with degree at most *2p* in each variable whose coefficients are power series convergent in *U.* Letting

$$E(z;t) = \sum_{\nu} g_{\nu}(z)t^{\nu}, \qquad g_{\nu}(z) = \sum_{\lambda} g_{\nu\lambda}z^{\lambda}$$

we have

$$|g_{\nu\lambda}| \le c_6(p)c_7^{|\lambda|}$$

and

$$E(z;t) = \sum_{\lambda} \left( \sum_{\nu} g_{\nu\lambda} t^{\nu} \right) z^{\lambda}$$

Therefore

$$|E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))| \leq \sum_{|\lambda| \geq I} c_8(p) c_7^{|\lambda|} c_9^{pk} |(\Omega^k \alpha)^{\lambda}|.$$

By the property (III), | *(xik) \<εpk* for some ε< 1. Therefore, if *k>cί0(p),* then

$$\begin{split} |E(\Omega^{k}\alpha\,;\,T(\tau\,;\,A^{k}\,;\,b^{(k)}(\alpha)))\,| &\leq c_{8}(p)\,c_{9}^{pk}\,\sum_{i\,=\,1}^{n}\,\sum_{\lambda_{1},\,\ldots,\,\lambda_{n}\,\geq\,0}\,(c_{7}\varepsilon^{\rho^{k}})^{\lambda_{1}\,+\,\ldots\,+\,\lambda_{n}}\\ &\leq nc_{8}(p)\,c_{9}^{pk}(c_{7}\varepsilon^{\rho^{k}})^{I/n}/(1-c_{7}\varepsilon^{\rho^{k}})^{n}\;. \end{split}$$

*9*

This implies the proposition.

If α is an algebraic number, we denote by |α| the maximum of the absolute values of the conjugates of α and by den(α) the least positive integer such that den(α) is an algebraic integer, and we set ||α||=max{|α|, den(α)}. Let *oceK\** and D = den(α). *\Nκ/Q(Da)\>l,* since *Nκ/Q(Doί)* is a nonzero integer. Hence we have the so-called fundamental inequality

$$|\alpha| \ge D^{-[K:Q]} \overline{|\alpha|}^{-[K:Q]+1} \ge ||\alpha||^{-2[K:Q]}$$

If *a* is a conjugate of α, then for the same reason,

$$|(\alpha^{\sigma})^{-1}| \leq D^{[K:\mathbf{Q}]} \overline{|\alpha|}^{[K:\mathbf{Q}]-1} \leq ||\alpha||^{2[K:\mathbf{Q}]}$$

Since *Nκ/Q(Doc)oί ~* is an algebraic integer,

$$\operatorname{den}(\alpha^{-1}) \leq |N_{K/\mathbf{Q}}(D\alpha)| \leq ||\alpha||^{2[K:\mathbf{Q}]}$$

Therefore we have ||oc"" ^ || < ||α|| 2[K:Q1 .

> PROPOSITION 7. *Ifk>c<sup>4</sup> (p), then*

$$\log ||E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))|| \le c_5 p \rho^k.$$

PROOF. By the equality (4), we have

$$E(\Omega^k\alpha\,;\,T(\tau\,;\,A^k\,;\,b^{(k)}(\alpha))) = P_0(\Omega^k\alpha\,;\,T(\tau\,;\,A^k\,;\,b^{(k)}(\alpha)))$$

Letting *A<sup>k</sup> = (cφ,* we have Hα^H^cξ. By the property (II), we obtain and so

$$||b_i^{(k)}(\alpha)|| \le k \prod_{j=0}^{k-1} m(c_6^j c_7^{\rho^j})^m \le c_8^{\rho^k}.$$

Therefore

$$||T_{\mu}(\tau; A^{k}; b^{(k)}(\alpha))|| \le c_{9}^{\rho^{k}}$$

and

$$||P_0(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))|| \le c_{10}(p)c_{11}^{pp^k}$$

This implies the proposition.

Now we can complete the proof of Theorem 6. By Proposition 2, there exists *k>max(c<sup>2</sup> (p\ c<sup>4</sup> (p))* such that

66 K. NISHIOKA

$$P_0(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))) \neq 0$$
.

By Propositions 6 and 7 and the fundamental inequality, we get

$$-c_3(p+1)^{1+n^{-1}}\rho^k \ge -2[K:\mathbf{Q}]c_5p\rho^k$$
.

Hence

$$c_3(p+1)^{1+n^{-1}} \le 2[K:Q]c_5p$$
,

a contradiction, if p is large.

LEMMA 4. Let C be a field and F a subfield of C. If

$$f(z_1, \ldots, z_n) \in C[[z_1, \ldots, z_n]] \cap F(z_1, \ldots, z_n)$$

then there exist polynomials  $A(z_1, \ldots, z_n)$ ,  $B(z_1, \ldots, z_n) \in F[z_1, \ldots, z_n]$  such that

$$f(z_1, \ldots, z_n) = A(z_1, \ldots, z_n)/B(z_1, \ldots, z_n), \quad B(0, \ldots, 0) \neq 0.$$

PROOF. There are relatively prime polynomials  $A(z_1, ..., z_n)$  and  $B(z_1, ..., z_n)$  in  $F[z_1, ..., z_n]$  such that

$$f(z_1, \ldots, z_n) = A(z_1, \ldots, z_n)/B(z_1, \ldots, z_n)$$
.

We shall show that every prime factor P of B satisfies  $P(0, ..., 0) \neq 0$ . We may assume F to be algebraically closed. Then  $F\{t\} = \bigcup_{n=1}^{\infty} F((t^{1/n}))$  is algebraically closed, where t is a variable. We have the expression

$$P = P_d + P_{d-1} + \cdots + P_0$$
,  $P_d \neq 0$ ,

where  $P_i$  is the sum of the terms of total degree i. Changing the variables  $z_i$  to  $z_i'$  as

$$z_1 = z'_1$$
,  $z_i = z'_i + c_i z'_1$ ,  $c_i \in F$   $(i \ge 2)$ ,

we obtain

$$P(z_1, \ldots, z_n) = P_d(1, c_2, \ldots, c_n) z_1^{\prime d} + \text{(the sum of the terms of degree } \leq d - 1 \text{ in } z_1^{\prime}).$$

We can choose  $c_2, \ldots, c_n$  so that  $P_d(1, c_2, \ldots, c_n) \neq 0$ . Therefore we may assume  $P(z_1, \ldots, z_n) = az_1^d + P_{d-1}(z_2, \ldots, z_n)z_1^{d-1} + \cdots + P_0(z_2, \ldots, z_n)$ ,  $a \in F^{\times}$ .

We can choose  $g_2, \ldots, g_n \in F[[t]]$  which are algebraically independent over F and satisfy  $g_i(0) = 0$ . Then  $P(X, g_2, \ldots, g_n) \in F[[t]][X]$  and the coefficient of the largest degree is a. Suppose that  $P(0, \ldots, 0) = 0$ . Then  $P_0(0, \ldots, 0) = 0$  and therefore there exists a root  $g_1 \in F\{t\}$  of  $P(X, g_2, \ldots, g_n) = 0$  such that  $g_1(0) = 0$ .  $(g_1, \ldots, g_n)$  is a generic point of the algebraic variety defined by  $P(X_1, \ldots, X_n) = 0$  over F. By the equality

$$f(z_1,\ldots,z_n)B(z_1,\ldots,z_n)=A(z_1,\ldots,z_n),$$

we have

$$0 = f(g_1, \ldots, g_n)B(g_1, \ldots, g_n) = A(g_1, \ldots, g_n)$$
.

Hence P must divide A, a contradiction.

PROOF OF THEOREMS 1 AND 2. Let  $\{f_1(z), \ldots, f_s(z)\}$   $(r \le s)$  be a maximal set whose elements are linearly independent over K modulo  $K(z_1, \ldots, z_n)$ . Then  $f_{s+1}(z), \ldots, f_m(z)$  are linear combinations over K modulo  $K(z_1, \ldots, z_n)$ . Therefore  $f_1(z), \ldots, f_s(z)$  satisfy a functional equation of the form (1) and we may assume s = m without loss of generality. By Theorem  $4, f_1(z), \ldots, f_m(z)$  are algebraically independent over  $K(z_1, \ldots, z_n)$ . Since

$$b(z) = f(z) - A f(\Omega z) \in (K \lceil \lceil z_1, \dots, z_n \rceil \rceil)^m,$$

by Lemma 4 we have expressions

$$b_i(z) = p_i(z)/q_i(z)$$
,  $p_i(z)$ ,  $q_i(z) \in K[z_1, ..., z_n]$ ,  $q_i(0, ..., 0) \neq 0$ .

There exists a positive integer  $k_0$  such that if  $k \ge k_0$ , then  $\Omega^k \alpha \in U$  and  $q_i(\Omega^k \alpha) \ne 0$  (i = 1, ..., m). By Theorem  $6, f_1(\Omega^{k_0} \alpha), ..., f_m(\Omega^{k_0} \alpha)$  are algebraically independent. Since

$$\sum_{j=0}^{k_0-1} A^j b(\Omega^j z) = f(z) - A^{k_0} f(\Omega^{k_0} z) \in C[[z_1 - \alpha_1, \dots, z_n - \alpha_n]] \cap K(z_1 - \alpha_1, \dots, z_n - \alpha_n),$$

we obtain

$$f(\alpha) = A^{k_0} f(\Omega^{k_0} \alpha) + B$$
,  $B \in K^m$ ,

by Lemma 4. The values  $f_1(\alpha), \ldots, f_m(\alpha)$  are algebraically independent, since det  $A \neq 0$ . We can prove Theorem 2 similarly by using Theorem 5.

**4.** Examples. Let d be an integer greater than 1 and put

$$f(x,z) = \sum_{k=0}^{\infty} x^k z^{d^k}.$$

Then f(x, z),  $\partial f/\partial x(x, z)$ , ...,  $\partial^l f/\partial x^l(x, z)$  satisfy

$$f(x, z) = xf(x, z^{d}) + z$$

$$\frac{\partial f}{\partial x}(x, z) = x \frac{\partial f}{\partial x}(x, z^{d}) + f(x, z^{d})$$

$$\vdots$$

$$\frac{\partial^{l} f}{\partial x^{l}}(x, z) = x \frac{\partial^{l} f}{\partial x^{l}}(x, z^{d}) + l \frac{\partial^{l-1} f}{\partial x^{l-1}}(x, z^{d}).$$

Let  $a_1, \ldots, a_n$  be distinct nonzero algebraic numbers. By Theorem 3,  $\partial^l f/\partial x^l(a_i, z)$   $(i=1,\ldots,n,\,l\geq 0)$  are algebraically independent over C(z), since  $a_1,\ldots,a_n$  are distinct and  $f(a_i,z)\notin C(z)$ .  $\Omega=(d)$  and a nonzero algebraic number  $\alpha$  with absolute value less

68 K. NISHIOKA

than 1 satisfy the properties (I)-(IV). Therefore *dfldx {a<sup>b</sup> oί)* (i=l,...,« , />0) are algebraically independent by Theorem 1. Hence we have the following theorem.

THEOREM 7. *Let d be an integer greater than* 1, α *a nonzero algebraic number with absolute value less than* 1, *and g(x) = Σ™=oθί dk k . Then g(x) is an entire function and g {l\a) (aeQ<sup>x</sup>* , />0) *are algebraically independent.*

Nishioka [8] proved that the function *Σ™=0% kl x k* has the same property as the function *g(z).*

Next we consider the power series

$$F_{\omega}(z_1, z_2) = \sum_{h_1=1}^{\infty} \sum_{h_2=1}^{[h_1\omega]} z_1^{h_1} z_2^{h_2}$$

where *ω* is quadratic irrational and 0<ω<l . *F (z<sup>1</sup> ,z2 )* converges in the domain {|z <sup>1</sup> |<l,|z <sup>1</sup> ||z <sup>2</sup> Γ<l}an d

$$F_{\omega}(z, 1) = \sum_{k=1}^{\infty} [k\omega] z^{k}.$$

F or suitable algebraic numbers α<sup>l</sup> <sup>5</sup> α<sup>2</sup> , the transcendence of *F (<x<sup>u</sup>* α<sup>2</sup> ) is proved in Mahler [5]. Now we shall prove the following theorem:

THEOREM 8. *Let* α<sup>1</sup> ? α<sup>2</sup>  *be algebraic numbers with* 0<|α <sup>1</sup> |<l , 0<|α <sup>1</sup> | |α <sup>2</sup> | < l . *Then*

$$\frac{\partial^{l_1+l_2} F_{\omega}}{\partial z_1^{l_1} \partial z_2^{l_2}} (\alpha_1, \alpha_2) \qquad (l_1 \ge 0, l_2 \ge 0)$$

*are algebraically independent.*

COROLLARY. *Let f(z) = F (z,* 1), *and let* α *be an algebraic number with* 0< | α | < 1. *Then fil)((x)* (/>0) *are algebraically independent.*

PROOF. Let *ω* be expanded in continued fraction

$$\omega = \frac{1}{a_1 + \frac{1}{a_2 + \dots}}$$

Define *ω<sup>0</sup> , ω<sup>u</sup>* ... by

$$\omega = \omega_0 = \frac{1}{a_1 + \omega_1}, \quad \omega_1 = \frac{1}{a_2 + \omega_2}, \dots$$

Because of the equality (see Mahler [5]),

$$F_{\omega}(z_1,\,z_2)\!=\!(-1)^{\nu}F_{\omega_{\nu}}(z_1^{p_{\nu}}z_2^{q_{\nu}},\,z_1^{p_{\nu-1}}z_2^{q_{\nu-1}})+\sum_{\mu=0}^{\nu-1}(-1)^{\mu}\frac{z_1^{p_{\mu+1}+p_{\mu}}z_2^{q_{\mu+1}+q_{\mu}}}{(1-z_1^{p_{\mu+1}}z_2^{q_{\mu+1}})(1-z_1^{p_{\mu}}z_2^{q_{\mu}})}\;,$$

where  $q_{\nu}/p_{\nu}$  is the  $\nu$ -th convergent of  $\omega$ , we may assume without loss of generality that  $0 < |\alpha_1|, |\alpha_2| < 1$  and  $\omega$  is expanded in a purely periodic continued fraction. Let  $\nu$  be an even period of the continued fraction of  $\omega$  and

$$\Omega = \begin{pmatrix} p_{\nu} & q_{\nu} \\ p_{\nu-1} & q_{\nu-1} \end{pmatrix}.$$

Then we have

$$F_{\omega}(z_1, z_2) = F_{\omega}(\Omega(z_1, z_2)) + b(z_1, z_2), \qquad b(z_1, z_2) \in \mathbf{Q}(z_1, z_2).$$

Letting  $D_1 = z_1 \partial/\partial z_1$ ,  $D_2 = z_2 \partial/\partial z_2$ , we know that  $D_1^{l_1} D_2^{l_2} F_{\omega}(z_1, z_2)$  is a linear combination of  $\{D_1^{h_1} D_2^{h_2} F_{\omega}(\Omega(z_1, z_2))\}_{h_1+h_2=l_1+l_2}$  modulo  $\mathbf{Q}(z_1, z_2)$ . We need the following:

Theorem (Mahler [5]). Suppose that the characteristic polynomial of  $\Omega$  is irreducible over Q and that  $\Omega$  has an eigenvalue  $\rho$  which is greater than the absolute values of all other eigenvalues. We denote by  $A_{ij}$ , the (i, j)-cofactor of the matrix  $\Omega - \rho I$ . If

$$\sum_{i=1}^{n} |A_{i1}| \log |\alpha_{i}| < 0,$$

then  $\Omega$  and  $\alpha = (\alpha_1, \ldots, \alpha_n)$  satisfy the properties (I)–(IV).

Nishioka [10] proves the algebraic independence of the functions  $D_1^{l_1}D_2^{l_2}F_{\omega}(z_1, z_2)$   $(l_1 \ge 0, l_2 \ge 0)$ . By Theorem 1 we complete the proof.

## REFERENCES

- [1] F. R. GANTMACHER, Applications of the theory of matrices, New York, Interscience, 1959.
- [2] K. K. Kubota, On the algebraic independence of holomorphic solutions of certain functional equations and their values, Math. Ann. 227 (1977), 9-50.
- [3] J. H. LOXTON AND A. J. VAN DER POORTEN, Arithmetic properties of certain functions in several variables II, J. Austral. Math. Soc. Ser. A 24 (1977), 393–408.
- [4] J. H. LOXTON AND A. J. VAN DER POORTEN, A class of hypertranscendental functions, Aequationes Math. 16 (1977), 93–106.
- [5] K. Mahler, Arithmetische Eigenschaften der Lösungen einer Klasse von Funktion-algleichungen, Math. Ann. 101 (1929), 342–366.
- [6] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, Math. Z. 32 (1930), 545–585.
- [7] D. W. Masser, A vanishing theorem for power series, Invent. Math. 67 (1982), 275-296.
- [8] K. Nishioka, Algebraic independence of certain power series of algebraic numbers, J. Number Theory 23 (1986), 353–364.
- [9] К. Nishioka, New approach in Mahler's method, J. reine angew. Math. 407 (1990), 202-219.
- [10] K. Nishioka, Note on a paper by Mahler, Tsukuba J. Math. 17 (1993), 455-459.

[11] T. TOPFER, An axiomatization of Nesterenko's method and applications on Mahler functions, J. Number Theory 49 (1994), 1-26.

KEIO UNIVERSITY 4—1 HLYOSHI 4-CHOME, KOHOKU-KU YOKOHAMA, 223 JAPAN