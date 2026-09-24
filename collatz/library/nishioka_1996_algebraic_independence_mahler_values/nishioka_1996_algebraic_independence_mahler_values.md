## ALGEBRAIC INDEPENDENCE OF MAHLER FUNCTIONS AND THEIR VALUES

KUMIKO NISHIOKA

(Received September 21, 1994, revised March 9, 1995)

**Abstract.** General theorems are proved on the algebraic independence of Mahler functions in several variables and their values at algebraic points.

**1. Introduction and results.** Using Nesterenko's results, we have a satisfactory result (Nishioka [9]) on the algebraic independence of the values of Mahler functions of one variable. However we have been unable to get such a result in the case of several variables (see Töpfer [11]). Here we study the algebraic independence of the following Mahler functions and their values by Mahler's method.

Let  $\Omega = (\omega_{ij})$  be an  $n \times n$  matrix with nonnegative integer entries. If  $z = (z_1, \dots, z_n)$  is a point of  $C^n$ , we define a transformation  $\Omega: C^n \rightarrow C^n$  by

$$\Omega z = \left( \prod_{j=1}^n z_j^{\omega_{1j}}, \dots, \prod_{j=1}^n z_j^{\omega_{nj}} \right).$$

Let  $K$  be an algebraic number field,  $f_1(z), \dots, f_m(z)$  power series of  $n$  variables  $z_1, \dots, z_n$  with coefficients in  $K$ , convergent in an  $n$ -polydisc  $U$  around the origin. We assume that  $f_1(z), \dots, f_m(z)$  satisfy a functional equation of the form

$$(1) \quad \begin{pmatrix} f_1(z) \\ \vdots \\ f_m(z) \end{pmatrix} = A \begin{pmatrix} f_1(\Omega z) \\ \vdots \\ f_m(\Omega z) \end{pmatrix} + \begin{pmatrix} b_1(z) \\ \vdots \\ b_m(z) \end{pmatrix},$$

where  $A$  is an  $m \times m$  matrix with entries in  $K$  and  $b_i(z)$  are rational functions of  $z_1, \dots, z_n$  with coefficients in  $K$ . Furthermore we suppose that the matrix  $\Omega$  and an algebraic point  $\alpha = (\alpha_1, \dots, \alpha_n)$ , where  $\alpha_i$  are nonzero algebraic numbers, have the following four properties.

(I)  $\Omega$  is non-singular and none of its eigenvalues is a root of unity.

Let  $\rho$  be the maximum of the absolute values of the eigenvalues of  $\Omega$ . Then  $\rho$  is an eigenvalue of  $\Omega$  (Gantmacher [1]) and  $\rho > 1$ .

(II) Every entry of the matrix  $\Omega^k$  is  $O(\rho^k)$  as  $k$  tends to infinity.

If every eigenvalue of  $\Omega$  of the absolute value  $\rho$  is a simple root of the minimal polynomial of  $\Omega$ , then the property (II) is fulfilled.

(III) If we put  $\Omega^k \alpha = (\alpha_1^{(k)}, \dots, \alpha_n^{(k)})$ , then

$$\log|\alpha_i^{(k)}| \leq -c\rho^k, \quad 1 \leq i \leq n,$$

for all sufficiently large  $k$ , where  $c$  is a positive constant.

(IV) If  $f(z)$  is any nonzero power series of  $n$  variables with complex coefficients which converges in some neighborhood of the origin, then there are infinitely many natural numbers  $k$  such that  $f(\Omega^k \alpha) \neq 0$ .

Masser [7] gives a property which is equivalent to (IV).

The power series  $f_1(z), \dots, f_r(z)$  are said to be linearly independent over  $K$  modulo  $K(z_1, \dots, z_n)$  ( $K[z_1, \dots, z_n]$ ) if  $c_1 f_1(z) + \dots + c_r f_r(z) \notin K(z_1, \dots, z_n)$  ( $K[z_1, \dots, z_n]$ ) for any  $c_1, \dots, c_r \in K$  which are not all zero.

**THEOREM 1.** *Suppose  $\alpha \in U$ . If  $f_1(z), \dots, f_r(z)$  ( $r \leq m$ ) are linearly independent over  $K$  modulo the rational function field  $K(z_1, \dots, z_n)$ , then  $f_1(\alpha), \dots, f_r(\alpha)$  are algebraically independent.*

**COROLLARY.** *If  $\alpha \in U$ , then*

$$\text{trans.deg}_K K(f_1(\alpha), \dots, f_m(\alpha)) = \text{trans.deg}_{K(z)} K(z)(f_1(z), \dots, f_m(z)).$$

**THEOREM 2.** *Suppose that all  $b_i(z)$  in the functional equation (1) are polynomials. If  $f_1(z), \dots, f_r(z)$  ( $r \leq m$ ) are linearly independent over  $K$  modulo the polynomial ring  $K[z_1, \dots, z_n]$ , then  $f_1(\alpha), \dots, f_r(\alpha)$  are algebraically independent for  $\alpha \in U$ .*

Kubota [2] and Loxton-van der Poorten [3] study the case where the matrix  $A$  is diagonal. We note that they need the further assumption that  $\Omega^k \alpha$  ( $k \geq 0$ ) are not poles of  $b_i(z)$ .

In Section 2, we shall study the algebraic independence of the functions  $f_1(z), \dots, f_m(z)$ , and in Section 3, the algebraic independence of the values  $f_1(\alpha), \dots, f_m(\alpha)$ . Finally in Section 4, we shall give some examples.

**ACKNOWLEDGEMENT.** The author would like to express her gratitude to the referees for their suggestions.

**2. Algebraic independence of Mahler functions.** Let  $C$  be a field of characteristic 0,  $L$  the rational function field  $C(z_1, \dots, z_n)$  and  $M$  the quotient field of the formal power series ring  $C[[z_1, \dots, z_n]]$ . Let  $\Omega$  be an  $n \times n$  matrix with nonnegative integer entries which is nonsingular and has no roots of unity as eigenvalues. We define an endomorphism  $\tau: M \rightarrow M$  by

$$f^\tau(z) = f(\Omega z) \quad (f \in M),$$

where  $\Omega z$  is defined as in Section 1.

The following lemma, which is more general than Lemma 1 in Loxton-van der Poorten [4], can be proved in the same way.

LEMMA 1. *If  $g \in M$  satisfies*

$$g^T = cg + d, \quad c, d \in C,$$

*then  $g \in C$ .*

PROOF. From the theory of nonnegative matrices (cf. Gantmacher [1]), the matrix  $\Omega$  has a positive eigenvalue  $\rho(> 1)$  such that no eigenvalue of  $\Omega$  has modulus exceeding  $\rho$ , and to this dominant eigenvalue there corresponds a nonnegative eigenvector  $u$  such that  $\Omega u = \rho u$ . By renumbering the variables, if necessary, we may take  $u = {}^t(u_1, \dots, u_m, 0, \dots, 0)$  with  $u_1, \dots, u_m > 0$ . This forces  $\Omega$  to have the partitioned form

$$\Omega = \begin{pmatrix} A & B \\ 0 & D \end{pmatrix},$$

where  $A$  is  $m \times m$  and  $D$  is  $(n-m) \times (n-m)$  and  $A$  and  $D$  are nonsingular and have no roots of unity as eigenvalues.

We prove the lemma by induction on  $n$ . The lemma is immediate in the case  $n=1$ . We put

$$\{R = \langle \mu, u \rangle \mid \mu \in N^n\} = \{R_0, R_1, \dots\}, \quad 0 = R_0 < R_1 < \dots,$$

where  $\langle \mu, u \rangle = \mu_1 u_1 + \dots + \mu_n u_n$  for  $\mu = (\mu_1, \dots, \mu_n)$ ,  $u = (u_1, \dots, u_n)$ . If  $f(z) \in C[[z_1, \dots, z_n]]$ , we can decompose it as follows:

$$f(z) = \sum_R f_R(z), \quad \text{with} \quad f_R(z) = \sum_{\langle \mu, u \rangle = R} f_\mu z^\mu,$$

where  $R$  runs through the sequence  $\{R_k\}_{k \geq 0}$  and each  $f_R(z)$  is a polynomial in  $z' = (z_1, \dots, z_m)$  of which the coefficients are power series of  $z'' = (z_{m+1}, \dots, z_n)$ . Note that, if we write  $z_j = y_j s^{\mu_j}$  for  $1 \leq j \leq n$ , then

$$f_R(z) = f_R(y) s^R, \quad f_R(\Omega z) = f_R(\Omega y) s^{\rho R}.$$

We suppose  $g(z) \neq 0$  and

$$g(z) = p(z)/q(z), \quad p(z), q(z) \in C[[z_1, \dots, z_n]].$$

Letting  $p(z) = \sum_R p_R(z)$ ,  $q(z) = \sum_R q_R(z)$ , we have

$$\begin{aligned} (*) \quad & \left( \sum_R p_R(\Omega y) s^{\rho R} \right) \left( \sum_R q_R(y) s^R \right) \\ & = c \left( \sum_R p_R(y) s^R \right) \left( \sum_R q_R(\Omega y) s^{\rho R} \right) + d \left( \sum_R q_R(y) s^R \right) \left( \sum_R q_R(\Omega y) s^{\rho R} \right). \end{aligned}$$

Take the least  $R_i$  and  $R_j$  such that  $p_{R_i}(y) \neq 0$  and  $q_{R_j}(y) \neq 0$ , respectively. We observe that  $R_i = R_j$ . For if  $R_i > R_j$ , then the term with least degree in  $s$  on the left hand side above is  $p_{R_i}(\Omega y) q_{R_j}(y) s^{\rho R_i + R_j}$  and that of the right hand side above is

 $dq_{R_j}(y)q_{R_j}(\Omega y)s^{R_j+\rho R_j}$ , a contradiction. In the case  $R_i < R_j$ , we can also deduce a contradiction. Hence  $R_i = R_j$  and comparing the coefficients of the terms of lowest degree in  $s$  of both sides, we have

$$p_{R_i}(\Omega y)q_{R_i}(y) = cp_{R_i}(y)q_{R_i}(\Omega y) + dq_{R_i}(y)q_{R_i}(\Omega y).$$

We shall show below that this implies  $p_{R_i}(y)/q_{R_i}(y) \in C$ . We omit the subscript  $R_i$ . We can write  $p(y)$  and  $q(y)$  as polynomials in  $y' = (y_1, \dots, y_m)$ , say,

$$p(y) = \sum_{\mu} p_{\mu}(y'')y'^{\mu}, \quad q(y) = \sum_{\mu} q_{\mu}(y'')y'^{\mu},$$

where the coefficients are power series in  $y'' = (y_{m+1}, \dots, y_n)$ . Then

$$p(\Omega^k y) = \sum_{\mu} p_{\mu}(D^k y'')y''^{\mu} (BD^{k-1} + ABD^{k-2} + \dots + A^{k-1}B)y'^{\mu} A^k,$$

$$q(\Omega^k y) = \sum_{\mu} q_{\mu}(D^k y'')y''^{\mu} (BD^{k-1} + ABD^{k-2} + \dots + A^{k-1}B)y'^{\mu} A^k.$$

We define the rank of a term  $ay'^{\mu}$ , with  $a \neq 0$ , to be  $\mu$ . Ranks are ordered lexicographically. For  $k=0, 1, 2, \dots$ , let  $\mu_k A^k$  and  $v_k A^k$  be the exponents of the terms of lowest rank in the polynomials  $p(\Omega^k y)$  and  $q(\Omega^k y)$ , respectively. The ranks  $\mu_k$  and  $v_k$  are uniquely determined since  $A$  is nonsingular. Because  $v_k$  has only finitely many possibilities, there are a vector  $v$  and an infinite set  $A$  of nonnegative integers such that  $v_k = v$  for any  $k \in A$ . Since  $\mu_k$  also has only finitely many possibilities, there are nonnegative integers  $h, k \in A$  such that  $h < k$  and  $\mu_h = \mu_k (= \mu)$ . Since

$$\frac{p(\Omega^h y)}{q(\Omega^h y)} = c^h \frac{p(y)}{q(y)} + (c^{h-1} + c^{h-2} + \dots + 1)d,$$

$$\frac{p(\Omega^k y)}{q(\Omega^k y)} = c^k \frac{p(y)}{q(y)} + (c^{k-1} + c^{k-2} + \dots + 1)d,$$

we have

$$\frac{p(\Omega^k y)}{q(\Omega^k y)} = c^{k-h} \frac{p(\Omega^h y)}{q(\Omega^h y)} + d'.$$

Therefore

$$p(\Omega^k y)q(\Omega^h y) = c^{k-h} p(\Omega^h y)q(\Omega^k y) + d' q(\Omega^k y)q(\Omega^h y).$$

The terms of lowest rank of  $p(\Omega^k y)q(\Omega^h y)$ ,  $p(\Omega^h y)q(\Omega^k y)$  and  $q(\Omega^k y)q(\Omega^h y)$  are  $\mu_k A^k + v_h A^h$ ,  $\mu_h A^h + v_k A^k$  and  $v_k A^k + v_h A^h$ , respectively. Hence two of these are equal and so  $\mu = v$ . Comparing the coefficients of the terms of lowest rank on the left and right hand sides, we get

$$p_\mu(D^k y'') q_\mu(D^h y'') = c^{k-h} p_\mu(D^h y'') q_\mu(D^k y'') + d' q_\mu(D^k y'') q_\mu(D^h y'').$$

By the induction hypothesis,  $p_\mu(D^h y'') = a q_\mu(D^h y'')$  for some  $a \in C^\times$ , and therefore  $p_\mu(y'') = a q_\mu(y'')$ . If we put  $r(y) = p(y) - a q(y)$ , then  $r(y)$  has no term of rank  $\mu = v$  and

$$\begin{aligned} r(\Omega y) q(y) &= p(\Omega y) q(y) - a q(\Omega y) q(y) \\ &= c p(y) q(\Omega y) + d q(y) q(\Omega y) - a q(\Omega y) q(y) \\ &= c r(y) q(\Omega y) + (c a + d - a) q(y) q(\Omega y). \end{aligned}$$

If  $r(y) \neq 0$ , we can apply the above construction to  $r(y)$  in place of  $p(y)$  and reach a contradiction. Thus  $r(y) = 0$  and  $p_{R_i}(y) = a q_{R_i}(y)$ , where  $a = c a + d$ . Next we shall prove that  $p_{R_j}(y) = a q_{R_j}(y)$  for any  $j \geq i$  by induction on  $j$ . We may assume  $c \neq 0$ . We compare the coefficients of  $s^{\rho R_i + R_j}$  on both sides of (\*). If  $\rho R_i + R_j = \rho R_{i'} + R_{j'}$  for some  $(i', j') \neq (i, j)$ ,  $(i', j' \geq i)$ , we can easily see that  $i', j' < j$ . By the induction hypothesis, we get

$$p_{R_{i'}}(y) = a q_{R_{i'}}(y), \quad p_{R_{j'}}(y) = a q_{R_{j'}}(y).$$

Hence

$$a q_{R_i}(\Omega y) q_{R_j}(y) = p_{R_i}(\Omega y) q_{R_j}(y) = c p_{R_j}(y) q_{R_i}(\Omega y) + d q_{R_j}(y) q_{R_i}(\Omega y).$$

Dividing both sides by  $q_{R_i}(\Omega y)$ , we get

$$a q_{R_j}(y) = c p_{R_j}(y) + d q_{R_j}(y).$$

Since  $a - d = c a$  and  $c \neq 0$ , we have  $p_{R_j}(y) = a q_{R_j}(y)$ . Hence the assertion is proved and we get  $g(z) = p(z)/q(z) = a$ .

**THEOREM 3.** Suppose that  $f_{ij} \in M$  ( $i = 1, \dots, k, j = 1, \dots, n(i)$ ) satisfy the functional equation

$$\begin{pmatrix} f_{i1}^\tau \\ \vdots \\ \vdots \\ f_{in(i)}^\tau \end{pmatrix} = \begin{pmatrix} a_i & & & & 0 \\ a_{2,1}^{(i)} & a_i & & & \\ \vdots & & \ddots & & \\ a_{n(i),1}^{(i)} & \cdots & a_{n(i),n(i)-1}^{(i)} & a_i \end{pmatrix} \begin{pmatrix} f_{i1} \\ \vdots \\ \vdots \\ f_{in(i)} \end{pmatrix} + \begin{pmatrix} b_{i1} \\ \vdots \\ \vdots \\ b_{in(i)} \end{pmatrix},$$

where  $a_i, a_{si}^{(i)} \in C$ ,  $a_i \neq 0$ ,  $a_{ss-1}^{(i)} \neq 0$  and  $b_{ij} \in L$ . If  $f_{ij}$  ( $i = 1, \dots, k, j = 1, \dots, n(i)$ ) are algebraically dependent over  $L$ , then there exist a nonempty subset  $\{i_1, \dots, i_r\}$  of  $\{1, \dots, k\}$  and nonzero elements  $c_1, \dots, c_r$  of  $C$  such that

$$a_{i_1} = \cdots = a_{i_r}, \quad g = c_1 f_{i_1,1} + \cdots + c_r f_{i_r,1} \in L.$$

Here  $g$  satisfies  $g^\tau = a_{i_1} g + c_1 b_{i_1,1} + \cdots + c_r b_{i_r,1}$ .

**PROOF.** We prove the theorem by induction on  $\sum_{i=1}^k n(i)$ . We assume that  $\sum_{i=1}^k n(i) \geq 1$  and that  $f_{ij}$  ( $i = 1, \dots, k, j = 1, \dots, n(i)$ ) are algebraically dependent over  $L$ .

By the induction hypothesis we may assume  $f_{ij}$  ( $i=1, \dots, k, j=1, \dots, n(i)$ ) except  $f_{kn(k)}$  are algebraically independent over  $L$ . Let  $X_{ij}$  ( $i=1, \dots, k, j=1, \dots, n(i)$ ) be indeterminates and define an endomorphism  $T$  of the polynomial ring  $M[X]$  by

$$Ta = a^T \quad (a \in M),$$

$$\begin{pmatrix} TX_{i1} \\ \vdots \\ \vdots \\ TX_{in(i)} \end{pmatrix} = \begin{pmatrix} a_i & & & & 0 \\ a_{21}^{(i)} & a_i & & & \\ \vdots & & \ddots & & \\ a_{n(i)1}^{(i)} & \cdots & a_{n(i)n(i)-1}^{(i)} & a_i \end{pmatrix} \begin{pmatrix} X_{i1} \\ \vdots \\ \vdots \\ X_{in(i)} \end{pmatrix} + \begin{pmatrix} b_{i1} \\ \vdots \\ \vdots \\ b_{in(i)} \end{pmatrix}.$$

There exists a nonconstant polynomial  $F \in L[X]$  such that  $F(f)=0$ . We may assume  $F$  to be irreducible. Put

$$F = \sum_I b_I X^I \quad (b_I \in L).$$

Then

$$TF(f) = \sum_I b_I^T (f^T)^I = \left( \sum_I b_I f^I \right)^T = 0.$$

As a polynomial of  $X_{kn(k)}$ ,  $F$  divides  $TF$ . Since  $F$  is irreducible in  $L[X]$ ,  $F$  divides  $TF$  in  $L[X]$ . Comparing the total degrees of  $F$  and  $TF$ , we have

$$TF = aF \quad \text{for some } a \in L.$$

The nonzero monomials of  $F$  can be ordered lexicographically with

$$X_{11} < X_{12} < \cdots < X_{1n(i)} < X_{21} < \cdots < X_{kn(k)}.$$

We may assume that the coefficient of the largest term of  $F$  is 1. Comparing the coefficients of the largest terms of  $TF$  and  $aF$ , we get  $a \in C$ . Let  $P$  be a polynomial with the least total degree among the nonconstant elements of  $L[X]$  such that

$$TF = aF + c \quad \text{for some } a, c \in C.$$

Suppose that

$$(2) \quad TP = aP + c, \quad a, c \in C.$$

We denote by  $D_{ij}$  the derivation  $\partial/\partial X_{ij}$ . Then we have

$$a_i T D_{in(i)} P = D_{in(i)} T P = D_{in(i)} (aP + c) = a D_{in(i)} P.$$

Since

$$\text{total deg } D_{in(i)} P < \text{total deg } P,$$

 $D_{in(i)} P$  must belong to  $L$ . By Lemma 1 we obtain

$$D_{in(i)}P = c_{in(i)} \in C.$$

Then  $Q = P - \sum_{i=1}^k c_{in(i)} X_{in(i)}$  is a polynomial of  $X_{ij}$  ( $i = 1, \dots, k, j = 1, \dots, n(i)-1$ ) with coefficients in  $L$ . Since

$$\begin{aligned} D_{in(i)-1}TQ &= a_i TD_{in(i)-1}Q = a_i TD_{in(i)-1}P, \\ D_{in(i)-1}TQ &= D_{in(i)-1}\left(aP + c - \sum_{r=1}^k c_{rn(r)}\left(\sum_{s=1}^{n(r)} a_{n(r)s}^{(r)} X_{rs} + b_{rn(r)}\right)\right) \\ &= aD_{in(i)-1}P - c_{in(i)}a_{n(i)n(i)-1}^{(i)} \end{aligned}$$

and

$$\text{total deg } D_{in(i)-1}P < \text{total deg } P,$$

 $D_{in(i)-1}P$  must belong to  $L$ . By Lemma 1,

$$D_{in(i)-1}P = c_{in(i)-1} \in C.$$

Continuing this, we obtain

$$P = \sum_{i,j} c_{ij} X_{ij} + b \quad (c_{ij} \in C, b \in L).$$

By the equality (2),

$$\begin{aligned} (3) \quad TP &= \sum_{i,j} c_{ij} (a_i X_{ij} + a_{jj-1}^{(i)} X_{ij-1} + \cdots + a_{j1}^{(i)} X_{i1} + b_{ij}) + b^r \\ &= a \left( \sum_{i,j} c_{ij} X_{ij} + b \right) + c. \end{aligned}$$

Let  $\{i_1, \dots, i_r\}$  be the set of  $i$  for which there exists nonzero  $c_{ij}$  for some  $j$  and define

$$J_h = \max\{j \mid c_{ih,j} \neq 0\}, \quad 1 \leq h \leq r.$$

Comparing the coefficient of  $X_{ih,J_h}$  on the left hand side with the right hand side in (3), we have  $c_{ih,J_h} a_{ih} = a c_{ih,J_h}$  and therefore  $a_{i_1} = \cdots = a_{i_r} = a$ . Assume  $J_h > 1$  for some  $h$ . Comparing the coefficient of  $X_{ih,J_h-1}$  in (3), we have

$$c_{ih,J_h} a_{J_h,J_h-1}^{(i_h)} + c_{ih,J_h-1} a_{i_h} = a c_{ih,J_h-1}.$$

This contradicts the assumption  $a_{J_h,J_h-1}^{(i_h)} \neq 0$ . Therefore  $J_h = 1$  for every  $h$  and

$$P = \sum_{h=1}^r c_{ih,1} X_{ih,1} + b, \quad c_{ih,1} \neq 0, \quad b \in L.$$

By the equality (3),

$$TP = \sum_{h=1}^r c_{i_{h1}}(a_{i_{h1}}X_{i_{h1}} + b_{i_{h1}}) + b^\tau = a \left( \sum_{h=1}^r c_{i_{h1}}X_{i_{h1}} + b \right) + c$$

and therefore

$$\sum_{h=1}^r c_{i_{h1}}b_{i_{h1}} + b^\tau = ab + c.$$

By this we obtain

$$\left( \sum_{h=1}^r c_{i_{h1}}f_{i_{h1}} + b \right)^\tau = \sum_{h=1}^r c_{i_{h1}}(af_{i_{h1}} + b_{i_{h1}}) + b^\tau = a \left( \sum_{h=1}^r c_{i_{h1}}f_{i_{h1}} + b \right) + c.$$

By Lemma 1,  $\sum_{h=1}^r c_{i_{h1}}f_{i_{h1}} + b$  must belong to  $C$ . This completes the proof.

**THEOREM 4.** *Let  $f_1(z), \dots, f_m(z) \in M$  satisfy the functional equation (1), where  $A$  is an  $m \times m$  matrix with entries in  $C$  and  $b_i(z) \in L$ . If  $f_1, \dots, f_m$  are algebraically dependent over  $L$ , then there exist  $c_1, \dots, c_m \in C$ , not all zero, such that*

$$\sum_{i=1}^m c_i f_i \in L.$$

**PROOF.** When  $\det A = 0$ , the assertion is trivial. Thus we assume  $\det A \neq 0$ . Let  $B = P^{-1}A^{-1}P$  be the Jordan canonical form of the matrix  $A^{-1}$ , where  $B$  and  $P$  are  $m \times m$  matrices with entries in the algebraic closure  $\bar{C}$  of  $C$ . Then we have

$$P^{-1} \begin{pmatrix} f_1^\tau \\ \vdots \\ f_m^\tau \end{pmatrix} = P^{-1} \begin{pmatrix} f_1 \\ \vdots \\ f_m \end{pmatrix} - A^{-1} \begin{pmatrix} b_1 \\ \vdots \\ b_m \end{pmatrix} = BP^{-1} \begin{pmatrix} f_1 \\ \vdots \\ f_m \end{pmatrix} - P^{-1}A^{-1} \begin{pmatrix} b_1 \\ \vdots \\ b_m \end{pmatrix}.$$

By applying Theorem 3 to the matrix  $B$ , there exists a nonzero vector  $(c_1, \dots, c_m) \in \bar{C}^m$  such that

$$g(z) = (c_1, \dots, c_m)P^{-1} \begin{pmatrix} f_1 \\ \vdots \\ f_m \end{pmatrix} \in \bar{C}(z_1, \dots, z_n).$$

Putting  $(d_1, \dots, d_m) = (c_1, \dots, c_m)P^{-1}$ , we get

$$g = d_1 f_1 + \dots + d_m f_m,$$

where  $d_1, \dots, d_m$  are not all zero. We can put

$$g = p/q, \quad p \in \bar{C}[z_1, \dots, z_n], \quad q \in C[z_1, \dots, z_n].$$

Let  $f \in C[[z_1, \dots, z_n]]$  be a common denominator of  $f_1, \dots, f_m$ . There exist elements  $\beta_1, \dots, \beta_s$  of  $\bar{C}$  which are linearly independent over  $C$  such that  $d_1, \dots, d_m$  and the

coefficients of  $p$  are linear combinations of  $\beta_1, \dots, \beta_s$  over  $C$ . Comparing the coefficients of  $\beta_i$  in the equality

$$fqf_1d_1 + \dots + fqf_md_m = fp,$$

we complete the proof.

**LEMMA 2.** *If  $A, B \in C[z_1, \dots, z_n]$  are coprime, then so are  $A^\tau$  and  $B^\tau$ .*

**PROOF.** We may assume  $C$  to be algebraically closed. Assume that an irreducible polynomial  $P$  divides both  $A^\tau$  and  $B^\tau$ . Let  $x = (x_1, \dots, x_n)$  be a generic point of the algebraic variety defined by  $P$  over  $C$ . Since  $A^\tau(x) = B^\tau(x) = 0$ , we know that  $\Omega x$  is a zero of both  $A$  and  $B$ . By the fact that

$$\text{trans.deg}_C C(\Omega x) = \text{trans.deg}_C C(x) = n - 1,$$

 $\Omega x$  is a generic point of the algebraic variety defined by an irreducible polynomial  $Q$  over  $C$ . Hence  $Q$  divides both  $A$  and  $B$ , a contradiction.

**THEOREM 5.** *Let  $f_1, \dots, f_m \in M$  satisfy the assumptions of Theorem 4 and  $b_i(z) \in C[z_1, \dots, z_n]$  for every  $i$ . If  $f_1, \dots, f_m$  are algebraically dependent over  $L$ , then there exist  $c_1, \dots, c_m \in C$ , not all zero, such that*

$$\sum_{i=1}^m c_i f_i \in C[z_1, \dots, z_n].$$

**PROOF.** When  $\det A = 0$ , the assertion is trivial. We thus assume  $\det A \neq 0$ . In the same way as in the proof of Theorem 4, we get  $g \in \bar{C}(z_1, \dots, z_n)$ , where  $g$  satisfies a functional equation

$$g^\tau = ag + b, \quad a \in \bar{C}, \quad b \in \bar{C}[z_1, \dots, z_n].$$

Put  $g = A/B$ , where  $A, B \in \bar{C}[z_1, \dots, z_n]$  are coprime. Then by Lemma 2,  $A^\tau$  and  $B^\tau$  are coprime and

$$BA^\tau = aAB^\tau + bBB^\tau.$$

Therefore  $B^\tau$  divides  $B$  and  $B$  divides  $B^\tau$ . Hence  $B^\tau/B \in \bar{C}$ . By Lemma 1,  $B$  must belong to  $\bar{C}$  and so  $g \in \bar{C}[z_1, \dots, z_n]$ . We can complete the proof in the same way as in the proof of Theorem 4.

**3. Algebraic independence of the values of Mahler functions.** The following lemma was proved by Loxton and van der Poorten (cf. [9]). We restate it here for the reader's convenience.

**LEMMA 3.** *Suppose that  $\Omega$ ,  $\alpha$  satisfy the properties (I)–(IV) and*

$$\psi(z; x) = \sum_{i=1}^q \sum_{j=1}^{d_i} \theta_i^x x^{j-1} g_{ij}(z),$$

where  $\theta_i$  are distinct nonzero complex numbers and  $g_{ij}(z) \in C[[z_1, \dots, z_n]]$  are regular at the origin. If  $\psi(\Omega^k \alpha, k) = 0$  for all sufficiently large  $k$ , then  $g_{ij}(z) = 0$  for every  $i, j$ .

**PROOF.** We prove this by induction on  $\sum_{i=1}^q d_i$ . If  $\sum_{i=1}^q d_i = 1$ , the lemma is true by the property (IV). Let  $\sum_{i=1}^q d_i > 1$  and  $g(z) = g_{qd_q}(z) \neq 0$ . We may assume  $\theta_q = 1$ . Consider

$$\xi(z; x) = g(\Omega z)\psi(z; x) - g(z)\psi(\Omega z; x+1) = \sum_{i=1}^{q-1} \sum_{j=1}^{d_i} \theta_i^x x^{j-1} h_{ij}(z) + \sum_{j=1}^{d_q-1} x^{j-1} h_j(x),$$

where

$$h_j(z) = g(\Omega z)g_{qj}(z) - g(z) \sum_{s=j}^{d_q} \binom{s-1}{j-1} g_{qs}(\Omega z) \quad (j = 1, \dots, d_q - 1)$$

and

$$h_{ij}(z) = g(\Omega z)g_{ij}(z) - \theta_i g(z) \sum_{s=j}^{d_i} \binom{s-1}{j-1} g_{is}(\Omega z) \quad (j = 1, \dots, q-1, j = 1, \dots, d_i).$$

Now,  $\xi(\Omega^k \alpha; k) = 0$  for all sufficiently large  $k$ , so by the induction hypothesis,  $h_j(z)$  and  $h_{ij}(z)$  are all identically zero. Since

$$h_{d_q-1}(z) = g(\Omega z)g_{qd_q-1}(z) - g(z)(g_{qd_q-1}(\Omega z) + (d_q-1)g_{qd_q}(\Omega z)) = 0,$$

we have

$$\frac{g_{qd_q-1}(z)}{g(z)} = \frac{g_{qd_q-1}(\Omega z)}{g(\Omega z)} + d_q - 1.$$

By Lemma 1,  $g_{qd_q-1}(z)/g(z) \in C$ , and so  $d_q - 1 = 0$ . By the assumption  $\sum_{i=1}^q d_i > 1$ , we know that  $q \geq 2$  and

$$h_{1d_1}(z) = g(\Omega z)g_{1d_1}(z) - \theta_1 g(z)g_{1d_1}(\Omega z) = 0.$$

Thus  $g_{1d_1}(z)/g(z) \in C$  by Lemma 1. Since  $\theta_1 \neq 1$ , we have  $g_{1d_1}(z) = 0$ . By the induction hypothesis,  $g_{ij}(z)$  are all identically zero.

**THEOREM 6.** Suppose that  $f_1(z), \dots, f_m(z) \in K[[z_1, \dots, z_n]]$  satisfy the functional equation (1),  $\Omega$ ,  $\alpha$  satisfy the properties (I)–(IV) and for all  $k \geq 0$ ,  $\Omega^k \alpha \in U$  and  $b_i(z)$  are defined at  $\Omega^k \alpha$ . If  $f_1(z), \dots, f_m(z)$  are algebraically independent over  $K(z_1, \dots, z_n)$ , then  $f_1(\alpha), \dots, f_m(\alpha)$  are algebraically independent.

We note that  $f_1(z), \dots, f_m(z)$  are algebraically independent over  $K(z_1, \dots, z_n)$  if and only if they are algebraically independent over  $C(z_1, \dots, z_n)$ .

**PROOF.** We may assume that  $\alpha_1, \dots, \alpha_n$  and the eigenvalues of  $A$  are all contained in  $K$ . Since  $f_1(z), \dots, f_m(z)$  are algebraically independent over  $K(z_1, \dots, z_n)$ , we have  $\det A \neq 0$ . By the functional equation (1), we have

$$f(z) = A^k f(\Omega^k z) + \sum_{j=0}^{k-1} A^j b(\Omega^j z) = A^k f(\Omega^k z) + b^{(k)}(z), \quad b^{(k)}(z) = \sum_{j=0}^{k-1} A^j b(\Omega^j z).$$

Replacing  $\Omega$  by any convenient power of  $\Omega$ , we may assume that the multiplicative subgroup generated by the eigenvalues of  $A$  is torsion free. Assume that  $f_1(\alpha), \dots, f_m(\alpha)$  are algebraically dependent. Then there is a relation of algebraic dependence

$$\sum_{\substack{\mu = (\mu_1, \dots, \mu_m) \\ |\mu| = \mu_1 + \dots + \mu_m \leq L}} \tau_\mu f_1(\alpha)^{\mu_1} \cdots f_m(\alpha)^{\mu_m} = 0,$$

where  $\tau_\mu$  are integers not all zero. Let  $t_\mu(\mu = (\mu_1, \dots, \mu_m), |\mu| \leq L)$  be indeterminates and put

$$F(z; t) = \sum_{\substack{\mu = (\mu_1, \dots, \mu_m) \\ |\mu| = \mu_1 + \dots + \mu_m \leq L}} t_\mu f_1(z)^{\mu_1} \cdots f_m(z)^{\mu_m} = \sum_\mu t_\mu f(z)^\mu.$$

We define  $t_\mu^{(k)}$  by the equality

$$F(z; t) = \sum_\mu t_\mu f(z)^\mu = \sum_\mu t_\mu (A^k f(\Omega^k z) + b^{(k)}(z))^\mu = \sum_\mu t_\mu^{(k)} f(\Omega^k z)^\mu.$$

Let  $x_{11}, \dots, x_{1m}, \dots, x_{m1}, \dots, x_{mm}, w_1, \dots, w_m, y_1, \dots, y_m$  be indeterminates and put

$$\sum_\mu t_\mu \left( \begin{pmatrix} x_{11} & \cdots & x_{1m} \\ \vdots & & \vdots \\ x_{m1} & \cdots & x_{mm} \end{pmatrix} \begin{pmatrix} w_1 \\ \vdots \\ w_m \end{pmatrix} + \begin{pmatrix} y_1 \\ \vdots \\ y_m \end{pmatrix} \right)^\mu = \sum_\mu T_\mu(t; x; y) w^\mu.$$

Then  $t_\mu^{(k)} = T_\mu(t; A^k; b^{(k)}(z))$  and

$$F(z; t) = F(\Omega^k z; T(t; A^k; b^{(k)}(z))).$$

Therefore

$$(4) \quad 0 = F(\alpha; \tau) = F(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))).$$

We note that  $T_\mu(\tau; A^0; b^{(0)}(z)) = \tau_\mu$ . Put

$$V(\tau) = \{Q(t) \in K[t] \mid Q(T(\tau; A^k; y)) = 0 \text{ for any } k \geq 0\}.$$

**PROPOSITION 1.**  *$V(\tau)$  is a prime ideal of  $K[t]$ .*

**PROOF.**  $Q(T(\tau; A^k; y))$  is a linear recurrence with characteristic roots in a torsion free group. Here a linear recurrence is a sequence of the form

$$\sum_{i=1}^q g_i(k) \theta_i^k, \quad k \geq 0,$$

where  $g_1(x), \dots, g_q(x)$  are polynomials in  $x$  and  $\theta_1, \dots, \theta_q$  are the characteristic roots.

Suppose that  $Q_1, Q_2 \in K[t]$  and  $Q_1 Q_2 \in V(\tau)$ . Then for every  $k$ , at least one of  $Q_1(T(\tau; A^k; y))$  and  $Q_2(T(\tau; A^k; y))$  is zero. Thus one of these linear recurrences has infinitely many zeros, and so it is a zero linear recurrence by Skolem-Lech-Mahler's theorem.

**PROPOSITION 2.** *If  $P(z; t)$  is a polynomial in the variables  $z = (z_1, \dots, z_n)$  and  $t = (t_\mu)$ , then the following assertions are equivalent.*

- (i)  $P(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))) = 0$  for all large  $k$ .
- (ii) If  $P(z; t) = \sum_\lambda Q_\lambda(t) z^\lambda$ , then  $Q_\lambda(t) \in V(\tau)$  for every  $\lambda$ .

**PROOF.** Assume (i) and put

$$Q_\lambda(T(\tau; A^k; f(\alpha) - A^k w)) = \sum_\mu R_{\lambda\mu}(k) w^\mu.$$

Then  $R_{\lambda\mu}(k)$  are linear recurrences and since  $b^{(k)}(\alpha) = f(\alpha) - A^k f(\Omega^k \alpha)$ ,

$$P(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))) = \sum_\lambda \sum_\mu R_{\lambda\mu}(k) f(\Omega^k \alpha)^\mu (\Omega^k \alpha)^\lambda.$$

By Lemma 3,  $R_{\lambda\mu}(k)$  are zero linear recurrences since  $z, f_1(z), \dots, f_m(z)$  are algebraically independent over  $K$ . Hence

$$Q_\lambda(T(\tau; A^k; f(\alpha) - A^k w)) = 0$$

for every  $k \geq 0$ . Since  $w_1, \dots, w_m$  are variables,

$$Q_\lambda(T(\tau; A^k; y)) = 0$$

for every  $k \geq 0$  and so  $Q_\lambda(t) \in V(\tau)$ . The converse is immediate.

**DEFINITION.** If  $P(z; t) = \sum_\lambda p_\lambda(t) z^\lambda$  is a formal power series in the variables  $z_1, \dots, z_n$  with coefficients in  $K[t]$ , then the *index* of  $P(z; t)$  is defined to be the least integer  $|\lambda|$  for which  $P_\lambda(t) \notin V(\tau)$ . If there are no such integers, we define the *index* of  $P(z; t)$  is  $\infty$ .

By Proposition 1, we have

$$\text{index}(P_1(z; t) P_2(z; t)) = \text{index} P_1(z; t) + \text{index} P_2(z; t).$$

**PROPOSITION 3.**  $\text{index} F(z; t) < \infty$ .

**PROOF.**  $F(z; \tau) \neq 0$ , since  $f_1(z), \dots, f_m(z)$  are algebraically independent. By the property (IV), there exists  $k_0$  such that  $F(\Omega^{k_0} \alpha; \tau) \neq 0$ . Suppose that

$$F(z; t) = \sum_\lambda p_\lambda(t) z^\lambda$$

and  $\text{index} F(z; t) = \infty$ . Then  $p_\lambda(t) \in V(\tau)$  for every  $\lambda$  and therefore

$$F(\Omega^{k_0} \alpha; \tau) = \sum_\lambda p_\lambda(T(\tau; A^0; b^{(0)}(\Omega^{k_0} \alpha))) (\Omega^{k_0} \alpha)^\lambda = 0,$$

a contradiction.

Let  $p$  be a nonnegative integer,  $R(p)$  the  $K$ -vector space of polynomials in  $K[t]$  of degree at most  $p$  in each  $t_\mu$ , and  $d(p)$  the dimension over  $K$  of the factor space  $\bar{R}(p) = R(p)/(R(p) \cap V(\tau))$ . The coset containing a polynomial  $P(t)$  of  $R(p)$  in  $\bar{R}(p)$  is denoted by  $\bar{P}(t)$ .

**PROPOSITION 4.**  $d(2p) \leq 2^{(L+1)m} d(p)$ .

**PROOF.** Every polynomial  $Q(t) \in R(2p)$  can be written in the form

$$Q(t) = \sum_{\varepsilon} \left( \prod_{\mu} t_{\mu}^{\varepsilon(\mu)p} \right) Q_{\varepsilon}(t),$$

where  $\varepsilon$  ranges through the functions from  $\{\mu\}_{|\mu| \leq L}$  to  $\{0, 1\}$  and  $Q_{\varepsilon}(t) \in R(p)$ . Let  $P_{\varepsilon}(t) = \prod_{\mu} t_{\mu}^{\varepsilon(\mu)p}$ . If  $\{\bar{Q}_1(t), \dots, \bar{Q}_{d(p)}(t)\}$  is a basis of  $\bar{R}(p)$ , then  $\{\bar{P}_{\varepsilon}(t)\bar{Q}_i(t)\}_{i,\varepsilon}$  generates  $\bar{R}(2p)$ .

**PROPOSITION 5.** Let  $p$  be a sufficiently large natural number. Then there are polynomials  $P_0(z; t), \dots, P_p(z; t) \in K[z; t]$  with algebraic integer coefficients and degrees at most  $p$  in each variable such that the following assumptions are satisfied.

- (i) index  $P_0(z; t) < \infty$ .
- (ii) index  $(\sum_{h=0}^p P_h(z; t) F(z; t)^h) \geq c_1(p+1)^{1+n^{-1}}$ , where  $c_1$  is a positive constant.

**PROOF.** If  $\{\bar{Q}_1^{(p)}(t), \dots, \bar{Q}_{d(p)}^{(p)}(t)\}$  is a basis of  $\bar{R}(p)$  over  $K$ , a typical polynomial  $P_h(z; t)$  can be expressed in the form

$$P_h(z; t) = \sum_{\lambda} P_{h\lambda}(t) z^{\lambda}, \quad \bar{P}_{h\lambda}(t) = \sum_{i=1}^{d(p)} g_{h\lambda i} \bar{Q}_i^{(p)}(t) \quad (g_{h\lambda i} \in K).$$

Let

$$E(z; t) = \sum_{h=0}^p P_h(z; t) F(z; t)^h = \sum_{\lambda} E_{\lambda}(t) z^{\lambda}.$$

Then  $E_{\lambda}(t) \in R(2p)$  and we obtain expressions for the  $\bar{E}_{\lambda}(t)$  which can be written in terms of  $\bar{Q}_1^{(2p)}(t), \dots, \bar{Q}_{d(2p)}^{(2p)}(t)$ . The coefficients of  $\bar{Q}_i^{(2p)}(t)$  ( $i=1, \dots, d(2p)$ ) are a system of  $d(2p)$  homogeneous linear forms of  $g_{h\lambda i}$  over  $K$  whose simultaneous vanishing is equivalent to  $\bar{E}_{\lambda}(t) = \bar{0}$ . If we wish  $E(z; t)$  to have index at least equal to  $J = [2^{-(L+1)mn^{-1}}(p+1)^{1+n^{-1}}] - 1$ , then we have to solve a system of  $\binom{J+n-1}{n} d(2p)(\leq J^n d(2p))$  homogeneous linear equations in  $(p+1)^{n+1} d(p)$  variables  $g_{h\lambda i}$ . By Proposition 4, we have

$$(p+1)^{n+1} d(p) > J^n 2^{(L+1)m} d(p) \geq J^n d(2p).$$

This implies that there is a function  $E(z; t)$  with index  $I \geq J$  such that index  $P_h(z; t) \neq \infty$  for some  $h$ . Let  $r$  be the smallest among such  $h$  and put

$$E_0(z; t) = \sum_{h=r}^p P_h(z; t) F(z; t)^{h-r}.$$

Then

$$I = \text{index } F(z; t)^* E_0(z; t) = r \text{ index } F(z; t) + \text{index } E_0(z; t).$$

By Proposition 3, we have

$$\text{index } E_0(z; t) \geq c_1(p+1)^{1+n-1},$$

and so  $E_0(z; t)$  satisfies (i) and (ii).

Let  $E(z; t)$  be the  $\sum_{h=0}^p P_h(z; t) F(z; t)^h$  in Proposition 5, and  $I = \text{index } E(z; t)$ . In what follows,  $c_1, c_2, \dots$  are positive constants independent of  $k, p$  while  $c_1(p), c_2(p), \dots$  are positive constants depending on  $p$  and independent of  $k$ .

**PROPOSITION 6.** *If  $k > c_2(p)$ , then*

$$\log |E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))| \leq -c_3(p+1)^{1+n-1} \rho^k.$$

**PROOF.** By the equality

$$f(\alpha) = A^k f(\Omega^k \alpha) + b^{(k)}(\alpha),$$

we have  $|b_i^{(k)}(\alpha)| \leq c_4^k$  and

$$|T(\tau; A^k; b^{(k)}(\alpha))| \leq c_5^k.$$

 $E(z; t)$  is a polynomial in the variables  $t$  with degree at most  $2p$  in each variable whose coefficients are power series convergent in  $U$ . Letting

$$E(z; t) = \sum_v g_v(z) t^v, \quad g_v(z) = \sum_\lambda g_{v\lambda} z^\lambda,$$

we have

$$|g_{v\lambda}| \leq c_6(p) c_7^{|\lambda|}$$

and

$$E(z; t) = \sum_\lambda \left( \sum_v g_{v\lambda} t^v \right) z^\lambda.$$

Therefore

$$|E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))| \leq \sum_{|\lambda| \geq I} c_8(p) c_7^{|\lambda|} c_9^{pk} |(\Omega^k \alpha)^\lambda|.$$

By the property (III),  $|\alpha_i^{(k)}| \leq \varepsilon^{\rho^k}$  for some  $\varepsilon < 1$ . Therefore, if  $k > c_{10}(p)$ , then

$$\begin{aligned} |E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))| &\leq c_8(p) c_9^{pk} \sum_{i=1}^n \sum_{\substack{\lambda_1, \dots, \lambda_n \geq 0 \\ \lambda_i \geq I/n}} (c_7 \varepsilon^{\rho^k})^{\lambda_1 + \dots + \lambda_n} \\ &\leq n c_8(p) c_9^{pk} (c_7 \varepsilon^{\rho^k})^{I/n} / (1 - c_7 \varepsilon^{\rho^k})^n. \end{aligned}$$

This implies the proposition.

If  $\alpha$  is an algebraic number, we denote by  $\overline{|\alpha|}$  the maximum of the absolute values of the conjugates of  $\alpha$  and by  $\text{den}(\alpha)$  the least positive integer such that  $\text{den}(\alpha)$  is an algebraic integer, and we set  $\|\alpha\| = \max\{\overline{|\alpha|}, \text{den}(\alpha)\}$ . Let  $\alpha \in K^\times$  and  $D = \text{den}(\alpha)$ .  $|N_{K/Q}(D\alpha)| \geq 1$ , since  $N_{K/Q}(D\alpha)$  is a nonzero integer. Hence we have the so-called fundamental inequality

$$|\alpha| \geq D^{-[K:Q]} \overline{|\alpha|}^{-[K:Q]+1} \geq \|\alpha\|^{-2[K:Q]}.$$

If  $\alpha^\sigma$  is a conjugate of  $\alpha$ , then for the same reason,

$$|(\alpha^\sigma)^{-1}| \leq D^{[K:Q]} \overline{|\alpha|}^{[K:Q]-1} \leq \|\alpha\|^{2[K:Q]}.$$

Since  $N_{K/Q}(D\alpha)\alpha^{-1}$  is an algebraic integer,

$$\text{den}(\alpha^{-1}) \leq |N_{K/Q}(D\alpha)| \leq \|\alpha\|^{2[K:Q]}.$$

Therefore we have  $\|\alpha^{-1}\| \leq \|\alpha\|^{2[K:Q]}$ .

**PROPOSITION 7.** *If  $k > c_4(p)$ , then*

$$\log \|E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))\| \leq c_5 p \rho^k.$$

**PROOF.** By the equality (4), we have

$$E(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))) = P_0(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))).$$

Letting  $A^k = (a_{ij}^{(k)})$ , we have  $\|a_{ij}^{(k)}\| \leq c_6^k$ . By the property (II), we obtain  $\|b_i(\Omega^k \alpha)\| \leq c_7^k$  and so

$$\|b_i^{(k)}(\alpha)\| \leq k \prod_{j=0}^{k-1} m(c_6^j c_7^{\rho^j})^m \leq c_8^{\rho^k}.$$

Therefore

$$\|T_\mu(\tau; A^k; b^{(k)}(\alpha))\| \leq c_9^{\rho^k}$$

and

$$\|P_0(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha)))\| \leq c_{10}(p) c_{11}^{p\rho^k}.$$

This implies the proposition.

Now we can complete the proof of Theorem 6. By Proposition 2, there exists  $k > \max(c_2(p), c_4(p))$  such that

$$P_0(\Omega^k \alpha; T(\tau; A^k; b^{(k)}(\alpha))) \neq 0.$$

By Propositions 6 and 7 and the fundamental inequality, we get

$$-c_3(p+1)^{1+n^{-1}} \rho^k \geq -2[K:Q]c_5p\rho^k.$$

Hence

$$c_3(p+1)^{1+n^{-1}} \leq 2[K:Q]c_5p,$$

a contradiction, if  $p$  is large.

**LEMMA 4.** *Let  $C$  be a field and  $F$  a subfield of  $C$ . If*

$$f(z_1, \dots, z_n) \in C[[z_1, \dots, z_n]] \cap F(z_1, \dots, z_n),$$

*then there exist polynomials  $A(z_1, \dots, z_n), B(z_1, \dots, z_n) \in F[z_1, \dots, z_n]$  such that*

$$f(z_1, \dots, z_n) = A(z_1, \dots, z_n)/B(z_1, \dots, z_n), \quad B(0, \dots, 0) \neq 0.$$

**PROOF.** There are relatively prime polynomials  $A(z_1, \dots, z_n)$  and  $B(z_1, \dots, z_n)$  in  $F[z_1, \dots, z_n]$  such that

$$f(z_1, \dots, z_n) = A(z_1, \dots, z_n)/B(z_1, \dots, z_n).$$

We shall show that every prime factor  $P$  of  $B$  satisfies  $P(0, \dots, 0) \neq 0$ . We may assume  $F$  to be algebraically closed. Then  $F\{t\} = \bigcup_{n=1}^{\infty} F((t^{1/n}))$  is algebraically closed, where  $t$  is a variable. We have the expression

$$P = P_d + P_{d-1} + \dots + P_0, \quad P_d \neq 0,$$

where  $P_i$  is the sum of the terms of total degree  $i$ . Changing the variables  $z_i$  to  $z'_i$  as

$$z_1 = z'_1, \quad z_i = z'_i + c_i z'_1, \quad c_i \in F \ (i \geq 2),$$

we obtain

$$P(z_1, \dots, z_n) = P_d(1, c_2, \dots, c_n) z'_1^d + (\text{the sum of the terms of degree } \leq d-1 \text{ in } z'_1).$$

We can choose  $c_2, \dots, c_n$  so that  $P_d(1, c_2, \dots, c_n) \neq 0$ . Therefore we may assume

$$P(z_1, \dots, z_n) = a z_1^d + P_{d-1}(z_2, \dots, z_n) z_1^{d-1} + \dots + P_0(z_2, \dots, z_n), \quad a \in F^\times.$$

We can choose  $g_2, \dots, g_n \in F[[t]]$  which are algebraically independent over  $F$  and satisfy  $g_i(0) = 0$ . Then  $P(X, g_2, \dots, g_n) \in F[[t]][X]$  and the coefficient of the largest degree is  $a$ . Suppose that  $P(0, \dots, 0) = 0$ . Then  $P_0(0, \dots, 0) = 0$  and therefore there exists a root  $g_1 \in F\{t\}$  of  $P(X, g_2, \dots, g_n) = 0$  such that  $g_1(0) = 0$ .  $(g_1, \dots, g_n)$  is a generic point of the algebraic variety defined by  $P(X_1, \dots, X_n) = 0$  over  $F$ . By the equality

$$f(z_1, \dots, z_n) B(z_1, \dots, z_n) = A(z_1, \dots, z_n),$$

we have

$$0 = f(g_1, \dots, g_n)B(g_1, \dots, g_n) = A(g_1, \dots, g_n).$$

Hence  $P$  must divide  $A$ , a contradiction.

PROOF OF THEOREMS 1 AND 2. Let  $\{f_1(z), \dots, f_s(z)\}$  ( $r \leq s$ ) be a maximal set whose elements are linearly independent over  $K$  modulo  $K(z_1, \dots, z_n)$ . Then  $f_{s+1}(z), \dots, f_m(z)$  are linear combinations over  $K$  modulo  $K(z_1, \dots, z_n)$ . Therefore  $f_1(z), \dots, f_s(z)$  satisfy a functional equation of the form (1) and we may assume  $s=m$  without loss of generality. By Theorem 4,  $f_1(z), \dots, f_m(z)$  are algebraically independent over  $K(z_1, \dots, z_n)$ . Since

$$b(z) = f(z) - Af(\Omega z) \in (K[[z_1, \dots, z_n]])^m,$$

by Lemma 4 we have expressions

$$b_i(z) = p_i(z)/q_i(z), \quad p_i(z), q_i(z) \in K[z_1, \dots, z_n], \quad q_i(0, \dots, 0) \neq 0.$$

There exists a positive integer  $k_0$  such that if  $k \geq k_0$ , then  $\Omega^k \alpha \in U$  and  $q_i(\Omega^k \alpha) \neq 0$  ( $i = 1, \dots, m$ ). By Theorem 6,  $f_1(\Omega^{k_0} \alpha), \dots, f_m(\Omega^{k_0} \alpha)$  are algebraically independent. Since

$$\sum_{j=0}^{k_0-1} A^j b(\Omega^j z) = f(z) - A^{k_0} f(\Omega^{k_0} z) \in C[[z_1 - \alpha_1, \dots, z_n - \alpha_n]] \cap K(z_1 - \alpha_1, \dots, z_n - \alpha_n),$$

we obtain

$$f(\alpha) = A^{k_0} f(\Omega^{k_0} \alpha) + B, \quad B \in K^m,$$

by Lemma 4. The values  $f_1(\alpha), \dots, f_m(\alpha)$  are algebraically independent, since  $\det A \neq 0$ . We can prove Theorem 2 similarly by using Theorem 5.

**4. Examples.** Let  $d$  be an integer greater than 1 and put

$$f(x, z) = \sum_{k=0}^{\infty} x^k z^{d^k}.$$

Then  $f(x, z), \partial f / \partial x(x, z), \dots, \partial^l f / \partial x^l(x, z)$  satisfy

$$\begin{aligned} f(x, z) &= xf(x, z^d) + z \\ \frac{\partial f}{\partial x}(x, z) &= x \frac{\partial f}{\partial x}(x, z^d) + f(x, z^d) \\ &\vdots \\ \frac{\partial^l f}{\partial x^l}(x, z) &= x \frac{\partial^l f}{\partial x^l}(x, z^d) + l \frac{\partial^{l-1} f}{\partial x^{l-1}}(x, z^d). \end{aligned}$$

Let  $a_1, \dots, a_n$  be distinct nonzero algebraic numbers. By Theorem 3,  $\partial^l f / \partial x^l(a_i, z)$  ( $i = 1, \dots, n, l \geq 0$ ) are algebraically independent over  $C(z)$ , since  $a_1, \dots, a_n$  are distinct and  $f(a_i, z) \notin C(z)$ .  $\Omega = (d)$  and a nonzero algebraic number  $\alpha$  with absolute value less

than 1 satisfy the properties (I)–(IV). Therefore  $\partial^l f / \partial x^l(a_i, \alpha)$  ( $i=1, \dots, n, l \geq 0$ ) are algebraically independent by Theorem 1. Hence we have the following theorem.

**THEOREM 7.** *Let  $d$  be an integer greater than 1,  $\alpha$  a nonzero algebraic number with absolute value less than 1, and  $g(x) = \sum_{k=0}^{\infty} \alpha^k x^k$ . Then  $g(x)$  is an entire function and  $g^{(l)}(a)$  ( $a \in \bar{Q}^\times, l \geq 0$ ) are algebraically independent.*

Nishioka [8] proved that the function  $\sum_{k=0}^{\infty} \alpha^k x^k$  has the same property as the function  $g(z)$ .

Next we consider the power series

$$F_{\omega}(z_1, z_2) = \sum_{h_1=1}^{\infty} \sum_{h_2=1}^{[h_1 \omega]} z_1^{h_1} z_2^{h_2},$$

where  $\omega$  is quadratic irrational and  $0 < \omega < 1$ .  $F_{\omega}(z_1, z_2)$  converges in the domain  $\{|z_1| < 1, |z_2| < 1\}$  and

$$F_{\omega}(z, 1) = \sum_{k=1}^{\infty} [k\omega] z^k.$$

For suitable algebraic numbers  $\alpha_1, \alpha_2$ , the transcendence of  $F_{\omega}(\alpha_1, \alpha_2)$  is proved in Mahler [5]. Now we shall prove the following theorem:

**THEOREM 8.** *Let  $\alpha_1, \alpha_2$  be algebraic numbers with  $0 < |\alpha_1| < 1, 0 < |\alpha_2| < 1$ . Then*

$$\frac{\partial^{l_1+l_2} F_{\omega}}{\partial z_1^{l_1} \partial z_2^{l_2}}(\alpha_1, \alpha_2) \quad (l_1 \geq 0, l_2 \geq 0)$$

are algebraically independent.

**COROLLARY.** *Let  $f(z) = F_{\omega}(z, 1)$ , and let  $\alpha$  be an algebraic number with  $0 < |\alpha| < 1$ . Then  $f^{(l)}(\alpha)$  ( $l \geq 0$ ) are algebraically independent.*

**PROOF.** Let  $\omega$  be expanded in continued fraction

$$\omega = \frac{1}{a_1 + \frac{1}{a_2 + \dots + 1}}.$$

Define  $\omega_0, \omega_1, \dots$  by

$$\omega = \omega_0 = \frac{1}{a_1 + \omega_1}, \quad \omega_1 = \frac{1}{a_2 + \omega_2}, \dots$$

Because of the equality (see Mahler [5]),

$$F_{\omega}(z_1, z_2) = (-1)^v F_{\omega_v}(z_1^{p_v} z_2^{q_v}, z_1^{p_{v-1}} z_2^{q_{v-1}}) + \sum_{\mu=0}^{v-1} (-1)^{\mu} \frac{z_1^{p_{\mu+1}+p_{\mu}} z_2^{q_{\mu+1}+q_{\mu}}}{(1-z_1^{p_{\mu+1}} z_2^{q_{\mu+1}})(1-z_1^{p_{\mu}} z_2^{q_{\mu}})},$$

where  $q_v/p_v$  is the  $v$ -th convergent of  $\omega$ , we may assume without loss of generality that  $0 < |\alpha_1|, |\alpha_2| < 1$  and  $\omega$  is expanded in a purely periodic continued fraction. Let  $v$  be an even period of the continued fraction of  $\omega$  and

$$\Omega = \begin{pmatrix} p_v & q_v \\ p_{v-1} & q_{v-1} \end{pmatrix}.$$

Then we have

$$F_{\omega}(z_1, z_2) = F_{\omega}(\Omega(z_1, z_2)) + b(z_1, z_2), \quad b(z_1, z_2) \in \mathcal{Q}(z_1, z_2).$$

Letting  $D_1 = z_1 \partial / \partial z_1$ ,  $D_2 = z_2 \partial / \partial z_2$ , we know that  $D_1^{l_1} D_2^{l_2} F_{\omega}(z_1, z_2)$  is a linear combination of  $\{D_1^{h_1} D_2^{h_2} F_{\omega}(\Omega(z_1, z_2))\}_{h_1+h_2=l_1+l_2}$  modulo  $\mathcal{Q}(z_1, z_2)$ . We need the following:

**THEOREM (Mahler [5]).** *Suppose that the characteristic polynomial of  $\Omega$  is irreducible over  $\mathcal{Q}$  and that  $\Omega$  has an eigenvalue  $\rho$  which is greater than the absolute values of all other eigenvalues. We denote by  $A_{ij}$ , the (i,j)-cofactor of the matrix  $\Omega - \rho I$ . If*

$$\sum_{i=1}^n |A_{i1}| \log |\alpha_i| < 0,$$

*then  $\Omega$  and  $\alpha = (\alpha_1, \dots, \alpha_n)$  satisfy the properties (I)–(IV).*

Nishioka [10] proves the algebraic independence of the functions  $D_1^{l_1} D_2^{l_2} F_{\omega}(z_1, z_2)$  ( $l_1 \geq 0, l_2 \geq 0$ ). By Theorem 1 we complete the proof.

REFERENCES

[ 1 ] F. R. GANTMACHER, Applications of the theory of matrices, New York, Interscience, 1959.  
 [ 2 ] K. K. KUBOTA, On the algebraic independence of holomorphic solutions of certain functional equations and their values, Math. Ann. 227 (1977), 9–50.  
 [ 3 ] J. H. LOXTON AND A. J. VAN DER POORTEN, Arithmetic properties of certain functions in several variables II, J. Austral. Math. Soc. Ser. A 24 (1977), 393–408.  
 [ 4 ] J. H. LOXTON AND A. J. VAN DER POORTEN, A class of hypertranscendental functions, Aequationes Math. 16 (1977), 93–106.  
 [ 5 ] K. MAHLER, Arithmetische Eigenschaften der Lösungen einer Klasse von Funktion-algleichungen, Math. Ann. 101 (1929), 342–366.  
 [ 6 ] K. MAHLER, Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen, Math. Z. 32 (1930), 545–585.  
 [ 7 ] D. W. MASSER, A vanishing theorem for power series, Invent. Math. 67 (1982), 275–296.  
 [ 8 ] K. NISHIOKA, Algebraic independence of certain power series of algebraic numbers, J. Number Theory 23 (1986), 353–364.  
 [ 9 ] K. NISHIOKA, New approach in Mahler’s method, J. reine angew. Math. 407 (1990), 202–219.  
 [ 10 ] K. NISHIOKA, Note on a paper by Mahler, Tsukuba J. Math. 17 (1993), 455–459.

[11] T. TÖPFER, An axiomatization of Nesterenko's method and applications on Mahler functions, J. Number Theory 49 (1994), 1-26.

KEIO UNIVERSITY

4-1 HIYOSHI 4-CHOME, KOHOKU-KU

YOKOHAMA, 223

JAPAN