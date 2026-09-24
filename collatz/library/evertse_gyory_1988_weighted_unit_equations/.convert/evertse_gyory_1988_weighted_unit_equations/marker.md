# COMPOSITIO MATHEMATICA

# J. H. EVERTSE

# K. GYÖRY

## On the numbers of solutions of weighted unit equations

*Compositio Mathematica*, tome 66, n<sup>o</sup> 3 (1988), p. 329-354

<[http://www.numdam.org/item?id=CM\\_1988\\_\\_66\\_3\\_329\\_0](http://www.numdam.org/item?id=CM_1988__66_3_329_0)>

© Foundation Compositio Mathematica, 1988, tous droits réservés.

L'accès aux archives de la revue « Compositio Mathematica » ([http:](http://http://www.compositio.nl/) [//http://www.compositio.nl/](http://http://www.compositio.nl/)) implique l'accord avec les conditions générales d'utilisation (<http://www.numdam.org/conditions>). Toute utilisation commerciale ou impression systématique est constitutive d'une infraction pénale. Toute copie ou impression de ce fichier doit contenir la présente mention de copyright.

*Article numérisé dans le cadre du programme Numérisation de documents anciens mathématiques* <http://www.numdam.org/>

## On the numbers of solutions of weighted unit equations

## J.H. EVERTSE1 & K. GYÖRY2

1 University of Leiden, Department of Mathematics, P.O. Box 9512, 2300 RA Leiden, The Netherland.s; 'Kossuth Lajos University, Mathematical Institute, 4010 Debrecen, Hungary

Received 6 October 1987; accepted in revised form 8 January 1988

### §0. Introduction

Let K be a finitely generated extension field of Q, let r be a finitely generated subgroup of the multiplicative group K\* of non-zero elements of K, and let 0(j, ... , a,, E K\*. Many problems of number theory lead to equations of the types

$$x_1 + \cdots + x_n = 1 \quad \text{in} \quad x_1, \dots, x_n \in \Gamma$$
 (0)

or more generally

$$\alpha_1 x_1 + \cdots + \alpha_n x_n = 1 \quad \text{in} \quad x_1, \dots, x_n \in \Gamma,$$

where, in particular, 0393 is the unit group of a subring of K which is finitely generated over Z. Hence the above equations are called unit equations and weighted unit equations, respectively. For a general survey on these equations and their applications we refer to Evertse, Gyôry, Stewart and Tijdeman [7].

For n = 2, several results are known about the number of solutions of ( 1 ). In 1985, Evertse and Gyôry [6] derived in case n - 2 an explicit upper bound for the number of solutions of (1) which is independent of a, and a2. Two tuples (03B11, ... , 1 y,), (03B21, ... , 03B2n) with non-zero entries in K\* are called F-equivalent if there are El' ... , e, E F such that 03B2l = 03B1l03B5l for i = 1, ..., n. Obviously, the number of solutions of ( 1 ) does not change when (03B11, ... , 03B1n) is replaced by a r-equivalent tuple. In 1987, Evertse, Gyôry, Stewart and Tijdeman [8] proved that in case n = 2 ( 1 ) has at most two solutions for all but finitely many r-equivalence classes of pairs (03B11, e(2) e (K\* )2.

In the present paper we shall partly generalize the results mentioned above to the case n > 2. We shall prove (cf. Theorem 1 in §1) that the number of solutions of (1) with

$$\sum_{j \in J} \alpha_j x_j \neq 0 \text{ for each non-empty subset } J \text{ of } \{1, \dots, n\}$$
 (2)

can be bounded above by a number (not explicitly computable by our method) which does not depend on  $\alpha_1, \ldots, \alpha_n$ . This provides a refinement of a theorem of Evertse [2] and van der Poorten and Schlickewei [11] which says that (1) has only finitely many solutions with property (2). By using Theorem 1 we shall also extend our result on equation (1) to systems of weighted unit equations (cf. Theorem 2). Our Theorem 1 will be deduced in §4 from the following generalization (cf. Theorem 4 in §1) of the result of Evertse, Győry, Stewart and Tijdeman [8] mentioned above: apart from the tuples  $(\alpha_1, \ldots, \alpha_n)$  belonging to at most finitely many  $\Gamma$ -equivalence classes depending only on n and  $\Gamma$ , the set of solutions of (1) is contained in the union of fewer than  $2^{(n+1)!}$  proper linear subspaces of  $K^n$ . We shall derive this bound in §3, by combining a generalization of the method applied in [8] for the case n=2 with the result of [2] and [11] quoted above. Finally, we shall give an application of Theorem 4 to the case n=3 (cf. Theorem 5 in §1).

We shall consider equation (1) also over function fields. Let K be a function field of transcendence degree 1 over an algebraically closed field  $\mathbb{K}$  of characteristic 0, let  $\Gamma$  be the group of S-units in K where S is a finite set of valuations on K, and let  $\alpha_1, \ldots, \alpha_n$  be non-zero elements of K. A solution  $(x_1, \ldots, x_n)$  of (1) is called degenerate if  $\alpha_1 x_1, \ldots, \alpha_n x_n$  belong to  $\mathbb{K}$ . As an analogue of Theorem 4, we shall derive an explicit upper bound for the minimal number of proper linear subspaces of  $K^n$  in the union of which the set of non-degenerate solutions of (1) is contained (cf. Theorem 6 in §2). This bound is also independent of  $\alpha_1, \ldots, \alpha_n$ . In deriving our bound we shall use an effective upper bound of Brownawell and Masser [1] for the heights of solutions of (1) and a "higher dimensional gap principle".

Applications of our results are given in the recent papers [13] and [5].

#### §1. Weighted unit equations over finitely generated fields

Let K be a finitely generated extension field of  $\mathbb{Q}$ ,  $n \ge 1$  an integer,  $\alpha_1, \ldots, \alpha_n$  elements of  $K^*$ , and  $\Gamma$  a finitely generated multiplicative subgroup of  $K^*$ . A solution  $(x_1, \ldots, x_n)$  of the weighted unit equation

$$\alpha_1 x_1 + \cdots + \alpha_n x_n = 1 \quad \text{in} \quad x_1, \dots, x_n \in \Gamma$$
 (1)

is called non-degenerate if

$$\sum_{J \in J} \alpha_J x_J \neq 0 \text{ for each non-empty subset } J \text{ of } \{1, \dots, n\}$$
 (2)

and *degenerate* otherwise. It is clear that if  $\Gamma$  is infinite and if (1) has a degenerate solution then (1) has infinitely many degenerate solutions. For non-degenerate solutions we have the following result.

THEOREM 1. The number of non-degenerate solutions of (1) is at most  $C_1 = C_1(n, \Gamma)$ , where  $C_1$  is a number depending only on n and  $\Gamma$ .

This is a refinement of a result of Evertse [2] and van der Poorten and Schlickewei [11] (cf. Lemma 1 in §3 and the Remark made after the lemma) on the finiteness of the number of non-degenerate solutions of (1).

For n = 1, Theorem 1 is trivial. For n = 2, the solutions of (1) are all non-degenerate. In the case n = 2 an explicit expression for  $C_1$  has been evaluated by Evertse and Győry [6]. As we mentioned above, for n > 2 we are not able to make explicit the bound  $C_1$  occurring in Theorem 1.

Let  $k \ge 1$  be an integer. As a generalization of equation (1), consider the system of weighted unit equations

$$\begin{pmatrix}
\alpha_{11}x_1 + \cdots + \alpha_{1n}x_n = \alpha_{10} \\
\vdots \\
\alpha_{k1}x_1 + \cdots + \alpha_{kn}x_n = \alpha_{k0}
\end{pmatrix} \quad \text{in} \quad x_1, \dots, x_n \in \Gamma$$
(3)

where  $\alpha_{i,j} \in K$  for  $i = 1, \ldots, k$  and  $j = 0, \ldots, n$ , and at least one of the  $\alpha_{i,0}$  is different from zero. We shall say that a solution  $(x_1, \ldots, x_n)$  of (3) is degenerate if  $\sum_{j \in J} \alpha_{i,j} x_j = 0$  for  $i = 1, \ldots, k$  and for a proper non-empty subset J of  $\{1, \ldots, n\}$ , and non-degenerate otherwise. In §4 we shall deduce from Theorem 1 the following

THEOREM 2. The number of non-degenerate solutions of (3) is at most  $C_2 = C_2(n, \Gamma)$ , where  $C_2$  is a number depending only on n and  $\Gamma$ .

For k = 1 Theorem 2 reduces to Theorem 1, hence Theorem 2 and Theorem 1 are equivalent.

In the remainder of this section it will be assumed that  $n \ge 2$ . In §4 we shall prove in an elementary way that Theorem 1 is equivalent also to the following theorem.

THEOREM 3. All solutions of (1) are contained in the union of at most  $C_3 = C_3(n, \Gamma)$  (n-1)-dimensional linear subspaces of  $K^n$ , where  $C_3$  is a number depending only on and  $\Gamma$ .

The tuples  $(\alpha_1, \ldots, \alpha_n)$ ,  $(\beta_1, \ldots, \beta_n)$  in  $(K^*)^n$  are called  $\Gamma$ -equivalent if  $\beta_i = \alpha_i \varepsilon_i$  for some  $\varepsilon_i \in \Gamma$  for  $i = 1, \ldots, n$ . It is obvious that the number of (non-degenerate) solutions of (1) as well as the minimal number of (n-1)-dimensional subspaces of  $K^n$  containing all the solutions of (1) remain unchanged if  $(\alpha_1, \ldots, \alpha_n)$  is replaced by a  $\Gamma$ -equivalent tuple. The main result of this section is as follows.

THEOREM 4. For all but finitely many  $\Gamma$ -equivalence classes of tuples  $(\alpha_1, \ldots, \alpha_n) \in (K^*)^n$ , the set of solutions of (1) is contained in the union of fewer than  $2^{(n+1)!}$  (n-1)-dimensional linear subspaces of  $K^n$ .

As we shall see in §4, Theorem 3 easily follows from Theorem 4 and Lemma 1 of §3.

It is possible to generalize Theorems 1 to 4 to the case that K is any subfield of  $\mathbb{C}$  and  $\Gamma$  is any subgroup of finite rank of  $\mathbb{C}^*$ . For the proofs it suffices to replace Lemma 1 of §3 on unit equations as we use it by a more general version due to Laurent [9] (cf. Remark 2 in §3).

For n=2, Theorem 4 implies that apart from finitely many  $\Gamma$ -equivalence classes of pairs  $(\alpha_1, \alpha_2) \in (K^*)^2$ , the equation

$$\alpha_1 x_1 + \alpha_2 x_2 = 1 \quad \text{in} \quad x_1, x_2 \in \Gamma$$
 (4)

has fewer than 2<sup>6</sup> solutions. We note that Evertse, Győry, Stewart and Tijdeman [8] proved a similar result with the upper bound 2 which is already best possible.

For n=3, a result of similar type can be deduced from Theorem 4. To state this result we need some further notation. Let  $\{z_1,\ldots,z_q\}$  be a transcendence basis of K over  $\mathbb Q$ . Then K is a finite extension of degree d, say, of the field  $K_0=\mathbb Q(z_1,\ldots,z_q)$ . The polynomial ring  $\mathcal O=\mathbb Z[z_1,\ldots,z_q]$  is a unique factorization domain in which the prime elements are the rational primes and the primitive irreducible non-constant polynomials in  $\mathcal O$ . To every prime element  $\pi$  of  $\mathcal O$  corresponds an (additive) valuation  $v_\pi$  on  $K_0$  with the property that  $v_\pi(\pi)=1$  and  $v_\pi(a/b)=0$  if a,b are elements of  $\mathcal O$  not divisible by  $\pi$ . Thus we have a set of pairwise inequivalent valuations on  $K_0$  with value group  $\mathbb Z$ . Each of these valuations can be extended in at most d different ways to K. Let  $m_K$  denote the set of these extensions, and let S be a finite subset of  $m_K$  of cardinality s. One can show that

$$\Gamma_{S} := \{ \alpha \in K : v(\alpha) = 0 \text{ for all } v \in m_{K} \setminus S \}$$
 (5)

is a finitely generated multiplicative subgroup of  $K^*$ . Moreover, every finitely generated multiplicative subgroup of  $K^*$  can be embedded in some subgroup  $\Gamma_S$  of  $K^*$ .

THEOREM 5. For all but, finitely many is-equivalence classes ofa. = (LlI' Ll2, 03B13) E (K\*)3, the equation

$$\alpha_1 x_1 + \alpha_2 x_2 + \alpha_3 x_3 = 1 \quad in \quad x_1, x_2, x_3 \in \Gamma_S$$
 (6)

has fe»'er than 226 x 73d+2B non-degenerate solutions.

Theorem 4 implies that apart from finitely many Fs-equivalence classes of a E (K\*)3, the solutions of (6) are contained in the union of at most 24! proper linear subspaces of K3. However, the non-degenerate solutions (x, , X2' x3) contained in such a subspace satisfy a weighted unit equation of the form

$$\beta_{l_1} x_{l_1} + \beta_{l_2} x_{l_2} = 1 \quad \text{in} \quad x_{l_1}, x_{l_2} \in \Gamma_S$$
 (7)

for some distinct il, i2 ~ {1, 2, 3} and some 03B2l1, y2 E K\*. Now Theorem 1 of Evertse and Gyôry [6] implies that the number of solutions of (7) is at most 4 x 73d+2B and hence Theorem 5 follows.

We note that in view of an example given by Evertse, Gyôry, Stewart and Tijdeman (cf. [8], §§0,5) the bound occurring in Theorem 5 cannot be replaced by a bound which is polynomial in terms of s.

The above results suggest the following

CONJECTURE. It is possible to give an explicit expression C(n), in terms of n only, such that for every a, , ... , 03B1n E K\*, the number of non-degenerate solutions of the equation

$$\alpha_1 x_1 + \cdots + \alpha_n x_n = 1$$
 in  $x_1, \ldots, x_n \in \Gamma_s$ 

is at most C(n)"'.

## §2. Weighted unit equations over function fields

Let K be a function field of transcendence degree 1 with algebraically closed constant field Ik of characteristic 0. Thus K is a finite extension of |k(t), where t is a transcendental element of K over Ik. The field K can be endowed with a set MK of additive valuations with value group Z for which

$$\mathbb{k} = \{0\} \cup \{\alpha \in K : v(\alpha) = 0 \text{ for each } v \text{ in } M_K\}$$
 (8)

holds. Let S be a finite subset of MK . An element a of K is called an S-unit if v(a) - 0 for all v in MKBS. The S-units form a multiplicative group which is denoted by Us. The group Us contains Ik\* as a subgroup and Us/lk\* is finitely generated. We shall prove the following analogue of Theorem 4 for the function field case. As usual, e denotes the number 2.71828 ....

THEOREM 6. Let K, Ik, S be as above. Let g be the genus of Kllk, s the cardinality of S, and n ~ 2 an integer. Then for every 03B11 , ..., 1 Y, E K\*, the set of solutions of

$$\alpha_1 x_1 + \cdots + \alpha_n x_n = 1 \text{ in } x_1, \dots, x_n \in U_S$$

$$\text{with } \alpha_1 x_1, \dots, \alpha_n x_n \text{ not all in } \mathbb{k}$$
(9)

is contained in the union of at most

$$\{\log (g + 2)\} \times \{e(n + 1)\}^{(n+1)s+2}$$

(n - 1 )-dimensional l inear subspaces of ' Kn .

Note that when oc,, ... , an are not all S-units, the condition that 03B11x1, ... , anxn do not all belong to Ik holds for all S-units x1 , ... , x,,. If 03B11, ... , an are all S-units, then the solutions of (9) with 03B11x1, ... , an xn E Ik are not contained in the union of finitely many (n - 1 )-dimensional linear subspaces of Kn.

For n = 2, Theorem 6 gives the upper bound

$$\{\log (g + 2)\}(3e)^{3s+2}$$

for the number of solutions of (9). We note that in case n = 2 Evertse [4] established the upper bound 2 x 72s for the number of solutions, a bound which is better and independent of g.

Theorem 6 will be proved in §5. The proof will involve the following results: a "gap principle" by which one can estimate the minimal number of (n - 1 )-dimensional subspaces of Kn containing all solutions of (9) with bounded heights; and an explicit upper bound, due to Brownawell and Masser [1], for the heights of the non-degenerate solutions of (9). (We mention that, independently, J.F. Voloch [15], Thm. 4) derived the same upper bound for the heights of the solutions je,, ... , xn of (9), but subject to the slightly stronger condition that al xl , ..., 03B1nxn are linearly independent over Ik. The bound obtained in [1] and [ 15] sharpens an earlier inequality of Mason [10].) We remark that by using the method of proof of Theorem 4 instead of the gap principle just mentioned it is possible to get a bound similar to that of Theorem 6, but with a much worse dependence on the number of unknowns n.

REMARK. The higher dimensional gap principle for weighted S-unit equations over function fields has an analogue for number fields (cf. §5, Lemma 6) which gives an upper bound for the number of subspaces containing the solutions of (1) with small height if  $\Gamma$  is the group  $U_S$  of S-units in some algebraic number field K. By combining this gap principle with a mean to deal with the large solutions, such as a quantitative version of Schlickewei's p-adic subspace theorem over number fields, it would be possible to obtain an explicit upper bound, independent of the coefficients, for the number of subspaces containing all solutions (or for the number of non-degenerate solutions) of (1) with  $\Gamma = U_s$ . Just before this paper went to press, at the Conference on Diophantine Approximations in Oberwolfach (14-18 March, 1988), Schlickewei announced that he succeeded in making his subspace theorem quantitative. He used this together with a gap principle that he obtained independently of us, to show that (1) has at most  $(C(n, d)s)^{6}$  non-degenerate solutions, where  $\Gamma = U_{S}$  as above, s is the cardinality of S,  $d = [K:\mathbb{Q}]$  and C(n, d) is some explicit function of n and d.

#### §3. Proof of Theorem 4

We shall use the same notation as in Section 1. Theorem 4 will be proved by an extension to the case n > 2 of the method used in [8] for the case n = 2. The basic idea of our proof is as follows. Any n + 1 solutions  $\mathbf{x}_i = (x_{i1}, \dots, x_m)$ ,  $i = 0, \dots, n$ , of (1) satisfy the equation

$$\Delta(\mathbf{X}_0, \ldots, \mathbf{X}_{n-1}, \mathbf{X}_n) = \begin{vmatrix} X_{01} & \ldots & X_{0n} & 1 \\ \vdots & \vdots & \vdots \\ X_{n-1,1} & \ldots & X_{n-1,n} & 1 \\ X_{n-1} & \ldots & X_{nn} & 1 \end{vmatrix} = 0.$$

We shall show that if the set of solutions of (1) is not contained in the union of fewer than  $2^{(n+1)!}$  proper subspaces of  $K^n$ , then there are a subsum  $\Sigma = \Sigma_0 + \Sigma_1 X_{n-1} + \cdots + \Sigma_n X_{nn}$  of the polynomial  $\Delta$ , solutions  $\mathbf{x}_0, \ldots, \mathbf{x}_{n-1}$  of (1) with  $\widetilde{\Sigma}_k = \Sigma_k(\mathbf{x}_0, \ldots, \mathbf{x}_{n-1}) \neq 0$   $(k = 0, \ldots, n)$ , and n linearly independent solutions  $\mathbf{y}_0, \ldots, \mathbf{y}_{n-1}$  of (1) such that  $l_{\Sigma}(\mathbf{y}_i) = 0$ ,  $l_{\Sigma'}(\mathbf{y}_i) \neq 0$  for each proper non-empty subsum  $\Sigma'$  of  $\Sigma$  for  $i = 0, \ldots, n-1$ ,

336

where  $l_{\Sigma} = \tilde{\Sigma}_0 + \tilde{\Sigma}_1 X_{n1} + \cdots + \tilde{\Sigma}_n X_{nn}$  and  $l_{\Sigma'}$  is defined similarly. But  $l_{\Sigma}(\mathbf{y}_i)$  is the sum of at most (n+1)! elements from  $\Gamma$ , hence, applying Lemma 1 below with  $i=0,\ldots,n-1$  one can prove that the  $y_{ij}/y_{0j}$   $(i=0,\ldots,n-1;j=1,\ldots,n)$  belong to a finite subset of  $K^*$  depending only on n and  $\Gamma$ . Since  $(y_{i1}/y_{01},\ldots,y_{in}/y_{0n})$  for  $i=0,\ldots,n-1$  are linearly independent and, by (1),

$$\sum_{j=1}^{n} (\alpha_{j} y_{0j}) (y_{ij}/y_{0j}) = 1 \text{ for } i = 0, \ldots, n-1,$$

it will follow that the  $\alpha_j y_{0j}$  (j = 1, ..., n) belong to a finite subset of  $K^*$  which depends only on n and  $\Gamma$ . This will prove the assertion of Theorem 4.

We now turn to the detailed proof of Theorem 4. We shall need two lemmas.

LEMMA 1. Let  $n \ge 1$  be an integer. The equation

$$x_1 + \cdots + x_n = 1$$
 in  $x_1, \ldots, x_n \in \Gamma$ 

has only finitely many non-degenerate solutions.

REMARK 1. In case that  $\Gamma$  is contained in an algebraic number field (algebraic number field case), this lemma has been proved independently by Evertse [2] and van der Poorten and Schlickewei [11]. In their paper, van der Poorten and Schlickewei gave a rough sketch of a specialization argument by which this lemma in the general case can be deduced from Lemma 1 in the algebraic number field case. Up to now, no complete exposition of this specialization argument has been published. For the sake of completeness only, we shall show in the Appendix how to derive Lemma 1 in the general case from Lemma 1 in the algebraic number field case. However, our arguments will be different from those of van der Poorten and Schlickewei. Instead of a specialization argument we shall use our Theorem 6 on S-unit equations over function fields.

REMARK 2. Using the above version of Lemma 1, Laurent [9] generalized Lemma 1 to the case that K is any subfield of  $\mathbb{C}$  and  $\Gamma$  is any subgroup of finite rank of  $\mathbb{C}^*$ .

To state Lemma 2 we need some further notation. Next let  $n \ge 2$  be an integer. For every  $\alpha = (\alpha_1, \ldots, \alpha_n) \in (K^*)^n$ , denote by  $l_{\alpha}$  the linear

polynomial  $\alpha_1 X_1 + \cdots + \alpha_n X_n - 1$  and by  $H_{\alpha}$  the (n-1)-dimensional linear subvariety (i.e., a hyperplane not necessarily containing  $\mathbf{0}$ ) of  $K^n$  which consists of  $\mathbf{y} \in K^n$  with  $I_{\alpha}(\mathbf{y}) = 0$ . For every subset  $\mathcal{S}$  of  $H_{\alpha}$  we define  $M(\mathcal{S}, H_{\alpha})$  as the smallest number of hyperspaces (i.e. (n-1)-dimensional linear subspaces) of  $K^n$ , the union of which contains  $\mathcal{S}$ . If  $k \ge 1$  is an integer and

$$P(X_1, \ldots, X_k) = \sum_{(i_1, \ldots, i_k) \in I} a_{i_1, \ldots, i_k} X_1^{i_1} \ldots X_k^{i_k} \in K[X_1, \ldots, X_k]$$

with a finite, non-empty subset I of k-tuples of non-negative integers, then by a subsum of P we mean a polynomial

$$Q(X_1, \ldots, X_k) = \sum_{(i_1, \ldots, i_k) \in J} a_{i_1, \ldots, i_k} X_1^{i_1} \ldots X_k^{i_k}$$

where J is a non-empty subset of I.

LEMMA 2. Let  $\alpha \in (K^*)^n$  and let  $\mathscr S$  be a subset of  $H_{\alpha}$  with  $M(\mathscr S, H_{\alpha}) \ge 2^{(n+1)!}$ . Then for  $k=1,\ldots,n$  the following holds: there are  $\mathbf x_0=(x_{01},\ldots,x_{0n}),\ldots,\mathbf x_{k-1}=(x_{k-1,1},\ldots,x_{k-1,n})\in \mathscr S$  such that all subsums of all  $(k\times k)$  subdeterminants of the matrix

$$A_{k,n} := \begin{pmatrix} 1 & X_{01} & \dots & X_{0n} \\ & \cdot & & & \\ & \cdot & & & \\ & \cdot & & & \\ 1 & X_{k-1,1} & \dots & X_{k-1,n} \end{pmatrix}$$

are non-zero for  $X_{01} = x_{01}, \ldots, X_{k-1,n} = x_{k-1,n}$ .

*Proof of Lemma 2.* We shall proceed by induction on k. For k = 1 the lemma is obvious. Suppose that the lemma holds for k = p - 1 where  $p \ge 1$  (induction hypothesis). We shall prove it for k = p.

For convenience, we shall assume throughout this section that  $X_{00} = X_{10} = \cdots = X_{n0} = 1$  and  $x_{00} = \cdots = x_{n0} = 1$ . By the induction hypothesis there are  $\mathbf{x}_0 = (x_{01}, \dots, x_{0n}), \dots, \mathbf{x}_{p-2} = (x_{p-2,1}, \dots, x_{p-2,n}) \in \mathcal{S}$  such that all subsums of all  $(p-1) \times (p-1)$  subdeterminants of  $A_{p-1,n}$  are non-zero at  $x_{01}, \dots, x_{p-2,n}$ . Let B be a subsum of some  $p \times p$  subdeterminant of  $A_{pn}$ ,

$$\begin{bmatrix} X_{0,i_1} & \dots & X_{0,i_p} \\ \vdots & & & & \\ \vdots & & & & \\ X_{p-1,i_1} & \dots & X_{p-1,i_p} \end{bmatrix},$$

say. Then B can be written as B,, Xp- 1,1l + ... + BtpXp-1,lp, where each B,, is either identically 0 or, up to sign, a subsum of some ( p - 1) x ( p - 1) subdeterminant of Ap-1,n. To the subsum B we associate the linear polynomial

$$l_B(\mathbf{X}) = \widetilde{B}_{i_1} X_{i_1} + \cdots + \widetilde{B}_{i_p} X_{i_p},$$

where Bl, is obtained from B,, by replacing Xoo,..., Xp-2,n by x00,..., Xp-2,fp respectively. At least one of the polynomials B,, is not identically 0, whence is, up to sign, a subsum of some ( p - 1) (p - 1) subdeterminant of Ap-1,n. Therefore, none of the polynomials lB is identically 0. Moreover, each polynomial 1, is linearly independent of l03B1, since each 1, has at most p ~ n non-zero terms, whereas l03B1 has n + 1 non-zero terms. There are at most (n+1p) p x p subdeterminants of Ap"P and each subdeteminant has less than 2p! subsums. This implies that there are at most (n+1p) 2P' polynomials IB' But (n+1p 1)2P' 2(n+1)', hence, by the assumption M (!/, H03B1) ~ 2(n+1)!, there must be an xp-1 in Y with 1, (xp ~ 0 for each subsum B of each p x p subdeterminant of Ap,n. This implies at once that B(xo, ... , xp-1) ~ 0 for each subsum B of each p x p subdeterminant of Ap,n. D

Proqf of Theorem 4. We have to prove that M(F" n H03B1, H03B1) 2(n+1)' for all but finitely many T-equivalence classes of 03B1 E (K\*)n. Suppose that M (r" n H03B1, H03B1) ~ 2(n+1)' for some a E (K\*)". We shall show that the set of oc having this property is contained in the union of at most finitely many r-equivalence classes.

Each subsum E of the determinant

$$\Delta = \begin{pmatrix} X_{00} & \dots & X_{0n} \\ \vdots & & & \\ X_{n0} & \dots & X_{nn} \end{bmatrix}$$

can be written as 03A30Xn0 + LI Xnl + ··· + 03A3nXnn where Y-, is either identically 0 or, up to sign, a subsum of some n x n subdeterminant of An,n for i = 0, ... , n. L is called full if none of the polynomials Lo, ... , Ln is identically 0. By Lemma 2 there are xo - (xo, , ... , x0n), ... , xn-1 = (Xn-1,1, ... , xn-1,n) in rn n H« such that each subsum of each n x n subdeterminant of An,n is different from zero in xo 1 ..., xn-I,n' To each subsum E of 0394 we associate the linear polynomial 1, = 0X0 + 1X1 + - - - + nXn where i, is obtained from 03A3l by substituting xoo, ... , xn-,,n for Xoo, ... , Xn-1,n, respectively. By our choice of x0,..., Xn -1' none of the polynomials IL is identically 0. Further, for every y in 0393n n Ha there is a subsum E

such that

$$l_{\Sigma}(\mathbf{y}) = 0, \ l_{\Sigma'}(\mathbf{y}) \neq 0 \text{ for each subsum } \Sigma' \text{ of } \Sigma \text{ with } \Sigma' \neq \Sigma.$$
(10)

This follows from the fact that A(xo, ... , Xn-1, y) = 0 for each y in 0393n ~ H(1.' Elements y of F" n Ha with property (10) are said to be Eassociated.

The set of subsums of A is divided into three classes:

- (I) the subsums which are not full;
- (II) the full subsums Y- for which the set of E-associated y in hn n H« is contained in a single hyperspace of K",
- (III) the full subsums Y- for which rn ~ H03B1 contains n linearly independent L-associated elements yo , ... , yn-1.

if Y- is not a full subsum of A, then obviously 1, is linearly independent of 1(1.' Further, A has fewer than 2(n+1)' subsums. Hence the set of elements y in F" ~ H03B1 which are 03A3-associated for some £ in class 1 or II is contained in the union of fewer than 2(n+1)! hyperspaces of Kn. Therefore, class III is non-empty. We shall show that this implies that 03B1 must belong to one of at most finitely many r-equivalence classes depending on n and r only.

Let 03A3 be a subsum of A in class III. Then Y- can be written as

$$\Sigma (\mathbf{X}_0, \ldots, \mathbf{X}_n) = \sum_{i=0}^n \left\{ \sum_{k \in J_i} P_k(\mathbf{X}_0, \ldots, \mathbf{X}_{n-1}) \right\} X_m$$

where each Pk is a monomial, multiplied by 1 or - 1, and each index set J, is non-empty. Consider the equation

$$\left\{
\sum_{i=0}^{n} \sum_{k \in J_{i}} z_{ik} = 0, \\
\sum_{i=0}^{n} \sum_{k \in I_{i}} z_{ik} \neq 0 \text{ for each tuple of subsets} \\
L_{0}, \ldots, L_{n} \text{ of } J_{0}, \ldots, J_{n} \text{ respectively, for which} \\
\text{at least one } L_{i} \text{ is non-empty and at least one} \\
L_{i} \text{ is different from } J_{i}
\right\}$$
(11)

The number of terms in equation (11) is at most (n + 1)!. Hence, by Lemma 1, each quotient Z,k 1 Z/I must belong to a finite set f, c K\* which depends only on n and  $\Gamma$ . Let  $\mathbf{y} = (y_1, \ldots, y_n)$  be a  $\Sigma$ -associated element of  $\Gamma^n \cap H_{\alpha}$ , and let  $y_0 = 1$ . Then  $z_{ik} = P_k(\mathbf{x}_0, \ldots, \mathbf{x}_{n-1})y_i$   $(i = 0, \ldots, n, k \in J_i)$  is a solution of (11). Hence for each i, k, j, l,

$$\frac{P_k(\mathbf{x}_0,\ldots,\mathbf{x}_{n-1})y_i}{P_l(\mathbf{x}_0,\ldots,\mathbf{x}_{n-1})y_i} \in \mathscr{J}_1.$$

But this implies that for any two  $\Sigma$ -associated  $\mathbf{y} = (y_1, \ldots, y_n), \mathbf{y}' = (y_1', \ldots, y_n')$  in  $\Gamma^n \cap H_{\alpha}$  and all i, j in  $\{0, \ldots, n\}$  we have

$$\frac{y_2}{y_i} \middle/ \frac{y_2'}{y_i'} \in \mathscr{J}_2,\tag{12}$$

where  $y_0' = 1$  and  $\mathcal{J}_2$  is a finite subset of  $K^*$ , depending only on n and  $\Gamma$ , which is obtained by taking all quotients of the elements of  $\mathcal{J}_1$ . Let now  $\mathbf{y}_0, \ldots, \mathbf{y}_{n-1}$  be n linearly independent,  $\Sigma$ -associated elements of  $\Gamma^n \cap H_{\alpha}$ . These exist, since by assumption,  $\Sigma$  belongs to class III. Let  $\mathbf{y}_i = (y_{i1}, \ldots, y_{in})$  for  $i = 0, \ldots, n-1$ , and put

$$\beta_j = \alpha_j y_{0j}$$
 for  $j = 1, ..., n$ ;  
 $w_{ij} = y_{ij}/y_{0j}$  for  $i = 0, ..., n - 1, j = 1, ..., n$ ;

and

340

$$\mathbf{w}_i = (w_{i1}, \dots, w_{in}) \text{ for } i = 0, \dots, n-1.$$

Then  $\beta = (\beta_1, \ldots, \beta_n)$  is  $\Gamma$ -equivalent to  $\alpha$ . Further,  $\mathbf{w}_0, \mathbf{w}_1, \ldots, \mathbf{w}_{n-1}$  are linearly independent in  $K^n$ , and, in view of  $\mathbf{y}_0, \ldots, \mathbf{y}_{n-1} \in H_{\alpha}$ ,

$$\sum_{i=1}^{n} \beta_{j} w_{ij} = 1 \text{ for } i = 0, ..., n-1.$$

By Cramer's rule,  $\beta_1, \ldots, \beta_n$  are uniquely determined by the  $w_{ij}$ . But, by (12), each  $w_{ij}$  belongs to  $\mathcal{J}_2$ . Hence the tuple  $\boldsymbol{\beta} = (\beta_1, \ldots, \beta_n)$  belongs to a finite subset of  $(K^*)^n$  which depends only on n and  $\Gamma$ . Since  $\boldsymbol{\alpha}$  is  $\Gamma$ -equivalent to  $\boldsymbol{\beta}$ , this implies that  $\boldsymbol{\alpha}$  belongs to one of at most finitely many  $\Gamma$ -equivalence classes depending only on n and  $\Gamma$ . This completes the proof of Theorem 4.

#### §4. Equivalence of Theorem 1 and Theorem 3. Proofs of Theorems 3 and 2

In this section we shall first show that Theorems 1 and 3 are equivalent. Then we shall deduce Theorem 3 from Theorem 4, and Theorem 2 from Theorem 1.

We shall use the notation introduced in §1. In particular, K is a finitely generated extension field of  $\mathbb{Q}$ , and  $\Gamma$  is a finitely generated multiplicative subgroup of  $K^*$ . Our aim is to prove that the following two statements are equivalent:

(i) For  $n \ge 1$ , and for every  $(\alpha_1, \ldots, \alpha_n) \in (K^*)^n$ , the equation

$$\alpha_1 x_1 + \cdots + \alpha_n x_n = 1 \quad in \quad x_1, \ldots, x_n \in \Gamma$$
 (1)

has at most  $C_1(n, \Gamma)$  non-degenerate solutions, where  $C_1(n, \Gamma)$  depends only on n and  $\Gamma$ ;

(ii) For  $n \ge 2$ , and for every  $(\alpha_1, \ldots, \alpha_n) \in (K^*)^n$ , the set of solutions of equation (1) is contained in the union of at most  $C_3(n, \Gamma)$  (n-1)-dimensional linear subspaces of  $K^n$ , where  $C_3(n, \Gamma)$  depends only on n and  $\Gamma$ .

*Proof.* First we shall prove the implication (i)  $\Rightarrow$  (ii). By (i), the set of non-degenerate solutions of (1) is contained in at most  $C_1(n, \Gamma)$  (n-1)-dimensional linear subspaces of  $K^n$ . Further, the set of degenerate solutions of (1) is contained in fewer than  $2^n$  (n-1)-dimensional linear subspaces of  $K^n$ . This proves (ii).

We shall now show that (ii)  $\Rightarrow$  (i). We shall prove (i) by induction on the number of unknowns n of (1). For n = 1, (i) is trivially true with  $C_1(1, \Gamma) = 1$ . Let  $p \ge 2$ , and suppose that (i) has been proved for all positive integers n < p. We shall show that this implies (i) for n = p.

By (ii), the set of non-degenerate solutions of (1) is contained in the union of at most  $C_3(p, \Gamma)$  (p-1)-dimensional linear subspaces of  $K^p$ . Let V denote one of these subspaces, and consider the non-degenerate solutions  $(x_1, \ldots, x_p)$  of (1) contained in V. There exist  $\gamma_1, \ldots, \gamma_p \in K$ , not all zero, such that

$$\gamma_1 x_1 + \cdots + \gamma_p x_p = 0$$
 identically on  $V$ .

This implies that each solution  $(x_1, \ldots, x_n) \in V$  of (1) satisfies

$$\delta_{\iota_1} x_{\iota_1} + \cdots + \delta_{\iota_r} x_{\iota_r} = 1 \tag{13}$$

for some positive integer s with s < p, where  $\delta_{i_1}, \ldots, \delta_{i_s}$  are non-zero elements of K. For every non-degenerate solution  $(x_1, \ldots, x_p)$  of (1) which

satisfies (13) there is a non-empty subset J of  $\{1, \ldots, s\}$  such that

$$\sum_{j \in J} \delta_{i_j} x_{i_j} = 1, \quad \sum_{j \in L} \delta_{i_j} x_{i_j} \neq 0 \text{ for each non-empty subset } L \text{ of } J.$$
 (14)

Now the induction hypothesis implies that the number of tuples  $(x_{i_1}: j \in J)$  where  $(x_1, \ldots, x_p)$  is a solution of (1) with property (14) is at most  $C_1(|J|, \Gamma)$  (here |J| denotes the cardinality of J). But it follows again from the induction hypothesis that the number of non-degenerate solutions of (1) with given values for  $x_{i_j}(j \in J)$  is at most  $C_1(p - |J|, \Gamma)$ . The total number of non-degenerate solutions of (1) with property (14) is therefore bounded above by  $C_1(|J|, \Gamma) \cdot C_1(p - |J|, \Gamma)$ . Further, the number of tuples  $(\gamma_1, \ldots, \gamma_p)$  and  $(\delta_{i_1}, \ldots, \delta_{i_r})$  considered above is at most  $C_3(p, \Gamma)$ , and the number of subsets of  $\{1, \ldots, s\}$  of cardinality j is at most  $\binom{p}{i}$ . Hence it follows that the number of non-degenerate solutions of (1) is at most

$$C_1(p, \Gamma) := C_3(p, \Gamma) \sum_{j=1}^{p-1} {p \choose j} C_1(j, \Gamma) C_1(p-j, \Gamma).$$

This completes the proof of (i).

Proof of Theorem 3. We may suppose without loss of generality that K is generated over  $\mathbb{Q}$  by the elements of  $\Gamma$ . Indeed, if (1) has at most n-1 linearly independent solutions then all solutions of (1) are contained in a single (n-1)-dimensional linear subspace of  $K^n$ . Otherwise, if there are n linearly independent solutions of (1) then, by Cramer's rule, the coefficients  $\alpha_1, \ldots, \alpha_n$  of (1) are uniquely determined by the coordinates of these solutions and hence belong to the field  $\mathbb{Q}(\Gamma)$ .

It follows from Theorem 4 that there exists a finite set  $\mathscr{J}$  of elements of  $K^n$ , depending only on n and  $\Gamma$ , with the following property: If the set of solutions of (1) is not contained in the union of fewer than  $2^{(n+1)!}$  (n-1)-dimensional linear subspaces of  $K^n$ , then  $(\alpha_1, \ldots, \alpha_n)$  is  $\Gamma$ -equivalent to one of the elements of  $\mathscr{J}$ . Further, denoting by  $\Gamma_{\mathscr{J}}$  the multiplicative subgroup of  $K^*$  generated by  $\Gamma$  and the coordinates of the elements of  $\mathscr{J}$ , we have  $\alpha_1, \ldots, \alpha_n \in \Gamma_{\mathscr{J}}$ . It is clear that the group  $\Gamma_{\mathscr{J}}$  is finitely generated and depends only on n and  $\Gamma$ . For any solution  $(x_1, \ldots, x_n)$  of (1),  $(\alpha_1 x_1, \ldots, \alpha_n x_n)$  is a solution of the equation

$$y_1 + \cdots + y_n = 1 \quad \text{in} \quad y_1, \ldots, y_n \in \Gamma_{\mathcal{J}}.$$
 (15)

It follows now from Lemma 1 and the equivalence of Theorem 1 and Theorem 3 that the set of solutions of (15) is contained in the union of at

most  $C_4(n, \Gamma)$  (n-1)-dimensional linear subspaces of  $K^n$ . This implies, however, that the set of solutions of (1) is also contained in the union of at most  $C_4(n, \Gamma)$  (n-1)-dimensional subspaces of  $K^n$ . This completes the proof of Theorem 3.

Proof of Theorem 2. We shall proceed by induction on n. For n = 1, Theorem 2 is true with  $C_2(1, \Gamma) = 1$ . Let  $p \ge 2$  be an integer, and suppose that the assertion has been already proved for all positive integers n < p. As we shall see, this implies Theorem 2 for n = p.

We may suppose without loss of generality that  $\alpha_{10} \neq 0$  and hence that  $\alpha_{10} = 1$ . For every non-degenerate solution  $(x_1, \ldots, x_p)$  of (3) there exists a non-empty subset J of  $\{1, \ldots, p\}$  such that

$$\sum_{j \in J} \alpha_{1j} x_j = 1, \quad \sum_{j \in L} \alpha_{1j} x_j \neq 0 \text{ for each non-empty subset } L \text{ of } J.$$
 (16)

It follows from Theorem 1 that the number of tuples  $(x_j: j \in J)$  where  $(x_1, \ldots, x_p)$  is a non-degenerate solution of (3) with property (16) is at most  $C_1(|J|, \Gamma)$ . Further, the induction hypothesis implies that (3) has at most  $C_2(p-|J|, \Gamma)$  non-degenerate solutions with given values for  $x_j$   $(j \in J)$ , where  $C_2(0, \Gamma) = 1$ . Hence the number of non-degenerate solutions of (3) having property (16) is at most  $C_1(|J|, \Gamma) \times C_2(p-|J|, \Gamma)$ . Finally, taking into consideration all possible non-empty subsets J of  $\{1, \ldots, p\}$ , we obtain that the number of non-degenerate solutions of (3) is bounded above by

$$C_2(p,\Gamma) := \sum_{j=1}^p \binom{p}{j} C_1(j,\Gamma) C_2(p-j,\Gamma).$$

This proves Theorem 2.

#### §5. Proof of Theorem 6

We use the notation introduced in §2. In particular, K is a finite extension of k(t), where k is an algebraically closed field of characteristic 0 and t is a transcendental element of K over k. Further, g denotes the genus of K/k, and  $M_K$  the maximal set of additive valuations on K with value group  $\mathbb{Z}$ . Then  $M_K$  satisfies (8), as well as the Sum Formula:

$$\sum_{v \in M_h} v(\alpha) = 0 \quad \text{for every } \alpha \text{ in } K^*.$$

Let S be a finite subset of MK of cardinality s. If S = 0 (i.e. s = 0) then (8) implies that the S-units in K are just the elements of lk\*. In this case it follows from (9) that

$$\alpha'_1 x_1 + \cdots + \alpha'_n x_n = 0$$
 for all solutions of (9) in S-units  $x_1, \ldots, x_n$ 

where 03B1'1, ... , 03B1'n, denote the derivatives of oc,, ... , Lln, respectively, with respect to t. This shows that for S = 0 all solutions of (9) are contained in a single proper subspace of Kn . Therefore, it sufïices to prove Theorem 6 for non-empty S.

By P" (K) we denote the n-dimensional projective space over K, that is the collection of lines of the vector space K"+ through the origin; these lines in K"+' will be called projective points. The projective point through x = (x1, ... , xn) ~ 0 is denoted by x> or (x0: ... : Xn), where xo, ... , Xn are called the homogeneous coordinates of the projective point; they are determined up to a common factor. P"(1k) (n ~ 2) denotes the set of lines in K" +' 1 through the points in Ikn+1 B{0}. Thus

$$\mathbb{P}^n(\mathbb{k}) = \{(\lambda \xi_0 : \lambda \xi_1 : \ldots : \lambda \xi_n) : (\xi_0, \ldots, \xi_n) \in \mathbb{k}^{n+1} \setminus \{\mathbf{0}\}, \lambda \in K^*\}$$

A projective subspace of Pn(K) is the collection of lines of a linear subspace of Kn+1.

For each 
$$\mathbf{x} = (x_0, \ldots, x_n) \in K^{n+1} \setminus \{\mathbf{0}\}$$
 and  $v \in M_K$  we put

$$v(\mathbf{x}) = \min (v(x_0), \ldots, v(x_n)).$$

Further, for each x> E P"(K) we define the height H(x>) by

$$H(\langle \mathbf{x} \rangle) = -\sum_{v \in M_k} v(\mathbf{x})$$

By the Sum Formula, H(x>) is well-defined, that is independent of the choice of the projective coordinates of x>. It is easy to check that

$$\mathbb{P}^n(\mathbb{k}) = \{ \langle \mathbf{x} \rangle \in \mathbb{P}^n(K) : H(\langle \mathbf{x} \rangle) = 0 \},$$

and

$$H(\langle \mathbf{x} \rangle) \ge 1$$
 for every  $\langle \mathbf{x} \rangle \in \mathbb{P}^n(K) \backslash \mathbb{P}^n(\mathbb{k})$ .

Let X be the (n - 1 )-dimensional projective subspace of Pn(K) defined by

$$\mathscr{H} = \{(x_0: \ldots : x_n) \in \mathbb{P}^n(K): x_0 + \cdots + x_n = 0\}.$$

For any v = (vo , ... , vn) ~ (K\*)n+1 and any finite', non-empty subset S of MK, let Y(v) be the subset of X defined by

$$\mathcal{S}(\mathbf{v}) = \left\{ \langle \mathbf{x} \rangle = (x_0 : \dots : x_n) \in \mathcal{H} : \langle \mathbf{x} \rangle \notin \mathbb{P}^n(\mathbb{K}), \\ v\left(\frac{x_0}{v_0}\right) = \dots = v\left(\frac{x_n}{v_n}\right) \text{ for every } v \in M_K \backslash S \right\}.$$

If 03B11 = -v1/v0,..., 03B1n = - vn/v0 then there is a one-to-one relationship between the elements of Y(v) and the solutions of the equation

$$\alpha_1 y_1 + \cdots + \alpha_n y_n = 1 \text{ in } S\text{-units } y_1, \ldots, y_n$$
with  $\alpha_1, y_1, \ldots, \alpha_n y_n \text{ not all in } \mathbb{k}$ . (17)

Namely, a solution (y1, ... , Yn) of (17) corresponds to the projective point (vo : v1y1 : ... : vnyn) in Y(v). In order to prove Theorem 6, it suffices to prove the following

THEOREM 6'. Let K, Ik be as above, and let S be a finite, non-empty subset of MK of cardinality s. Then for every v E (K\*)" + 1 , the set o, f projective points in Y(v) is contained in the union of at most

$$\{\log (g + 2)\} \times \{e(n + 1)\}^{(n+1)(n+2)}$$

(n - 2)-dimensional projective subspaces of ye.

In the proof of Theorem 6' several lemmas will be needed. The first is a combinatorial lemma.

LEMMA 3. Let B be a real number with 0 B 1, let q ~ 1 be an integer, and put R(B) = (1 - B)-1BB/(B-1). Then there exists a set W of cardinality at most max (1, (2B)-1)R(B)q-1, consisting of tuples (rl , ..., Uq) with 0393j ~ 0 forj = 1, ... , q and Li = 0393j = B, with the following property: .for every set

of real there exists a tuple (03931, ... , rq) E 11/ such that

$$G_j \geq \Gamma_j M$$
 for  $j = 1, \ldots, q$ .

Proof: Put 1; = e-Gj6, ^ = e-M. Then 0 Fj ~ 1 for j = 1,..., q and A. Further, Gj ~ 0393jM for j == 1, ... , q if and only if Fj ~ Ar, for j = 1,..., q. Now Lemma 3 follows at once from Lemma 4 of [3].

For each v = (vo, ..., vn) E (K\*)n +' and each finite, non-empty subset S of MK, put

D

$$A_S(\mathbf{v}) = \sum_{v \in M_{\mathbf{v}} \setminus S} \sum_{i=0}^{n} \{ v(v_i) - v(\mathbf{v}) \}.$$

The quotient As(v)IH(v) can be considered as some kind of S-defect for v, in the sense of Vojta's conjectures (cf. [14], Chapter 3). As(v) measures, in some respect, how far v is away from a tuple of S-units. The quantity As(v) will play an important rôle in the proof of Theorem 6'. In the sequel, we fix a tuple v == (vo, ... , vn ) E (K\*)n+1 and a finite, non-empty subset S of MK of cardinality s. The next lemma states that projective points in g(v) cannot have large heights.

LEMMA 4. For every x> = (x,: ... : xn) E Y(v) with non-vanishing subsums:

$$\sum_{j \in J} x_j \neq 0 \text{ for each proper, non-empty subset } J \text{ of } \{0, \dots, n\},$$
 (18)

we have H((x)) x i-n(n 1) {2g + s + As(v)}.

Proof. If v(v0) = v(v1) = ··· = v(vn) for all v in MKBS then As(v) = 0 and v(x0) = ··· = v(xn ) for all (xo : ... : xn ) E Y(v) and v in MKBS. Further, we have (x) = (1 : x, lx,: x,, Ixo) where the coordinates are all S-units. Hence Lemma 4 follows at once from Theorem B of Brownawell and Masser [1]. Now suppose that there are v in MKBS for which v(v0), ... , v(vn) are not all equal, and let S' be the set of these v. Let s' denote the cardinality of S'. For each v in S' we have, noting that its value group is Z,

$$\sum_{i=0}^{n} \{v(v_1) - v(v)\} \ge \max(v(v_0), \ldots, v(v_n)) - \min(v(v_0), \ldots, v(v_n))$$

Hence

$$A_s(\mathbf{v}) \geq \sum_{v \in S'} \sum_{i=0}^n \{v(v_i) - v(\mathbf{v})\} \geq s'$$

Now Lemma 4 follows by applying Theorem B of Brownawell and Masser [1] in the same way as above, with S ~ S' instead of S. D

The next lemma (a higher dimensional "gap principle") is our main tool to estimate the number of (n - 2)-dimensional projective subspaces of Jf containing the projective points of Y(v) with heights not exceeding some given bound.

LEMMA 5. Let B be a real number with nl(n + 1) B 1, and let P > 0. Then the set of projective points x> of Y(v) with

$$P \le H(\langle \mathbf{x} \rangle) < \frac{1 - B}{n - 1} A_S(\mathbf{v}) + \left\{ 1 + \frac{(n + 1)B - n}{n - 1} \right\} P \tag{19}$$

is contained in the union of at most (n + 1)s{e/(1 - B)Ins-1 (n - 2)-dimensional projective subspaces of .Yf.

Proof. Let x> = (xo: x1: ... : Xn) E Y(v). First we shall show that

$$\sum_{v \in S} \sum_{i=0}^{n} \left\{ v(x_i) - v(\mathbf{x}) \right\} = (n+1)H(\langle \mathbf{x} \rangle) - A_S(\mathbf{v}). \tag{20}$$

Indeed, by the Sum Formula and the definition of the height we have

$$\sum_{v \in S} \sum_{i=0}^{n} \left\{ v(x_i) - v(\mathbf{x}) \right\} = (n+1)H(\langle \mathbf{x} \rangle) - \sum_{v \in M_K \backslash S} \sum_{i=0}^{n} \left\{ v(x_i) - v(\mathbf{x}) \right\}.$$
(21)

Further, since x> E g(v) we have v(x0/v0) = ··· = v(xnlvn). Thus

$$\sum_{i=0}^{n} \{v(x_i) - v(\mathbf{x})\} = \sum_{i=0}^{n} \{v(v_i) - v(v)\} \text{ for all } v \text{ in } M_K \setminus S.$$

Together with (21) and the definition of AS(v) this implies (20). For v E S, let iv E {0, ... , n} be a fixed element such that v(xi,) = v(x). Then (20) can be rewritten as

$$\sum_{v \in S} \sum_{i \neq l_n} \left\{ v(x_i) - v(\mathbf{x}) \right\} = (n+1)H(\langle (\mathbf{x} \rangle) - A_S(\mathbf{v}))$$
 (22)

where i =1 iv is used as an abbreviation for i e {0, ... , n}B{iv}.

We now apply Lemma 3 to (22). We infer that there is a set 1ro of tuples of cardinality at most R(B)m-1 with 0393w ~ 0 for all v e S, i ~ iv and LVEs 03A3i~lv0393w == B, such that there is a tuple (0393w)v~S,i~lv e W0 with

$$v(x_i) - v(\mathbf{x}) \ge \Gamma_{m}((n+1)H(\langle \mathbf{x} \rangle) - A_{S}(\mathbf{v}))$$
 for all  $v \in S$ ,  $i \ne i_m$ . (23)

It is easy to check that R(B) ~ e/(1 - B) for all B with 0 B 1. Taking into consideration that there are at most (n + 1)s possibilities for the tuple (iv)v~S, we infer that each (x) = (xo : ... : xn) E Y(v) satisfies at least one of at most (n + 1)s(e/(1 - B))ns-1 systems of inequalities of type (23). Hence it sufïices to prove that the set of projective points x> = (xo : ... : xn) in Y(v) satisfying both (19) and (23) for fixed tuples (iv)v~S, (0393w)v~S,i~lv is contained in a single (n - 2)-dimensional projective subspace ofjf.

Suppose that the projective points in Y(v) satisfying both (19) and (23) for some fixed tuples (iv)v~S, are not contained in a single (n - 2) dimensional projective subspace of X. Then there are x1>, ... , xn> in ,-91(v) satisfying (19) and (23) such that the vectors x, , ... , xn are linearly independent over K. Suppose that xl = (x,o, ... , xm) for i - 1, ... , n, and that H(x1>) ~ H(x2>) ~ ··· H(xn>). For each v in MK, let

$$\Delta_v = v \begin{pmatrix} \begin{vmatrix} X_{1,\sigma(1)} & X_{1,\sigma(2)} & \dots & X_{1,\sigma(n)} \\ \vdots & & & & \\ \vdots & & & & \\ X_{n,\sigma(1)} & X_{n,\sigma(2)} & \dots & X_{n,\sigma(n)} \end{vmatrix} \end{pmatrix} - \sum_{i=1}^n v(\mathbf{x}_i)$$

where 1 AI denotes the determinant of matrix A, and 6 is some permutation of (0, ... , n). (6 also acts on 0). Since x1 >, ... , xn> E x,.1v is independent of a. Further, .1v is independent of the choice of the homogeneous coordinates of the projective points x1>, ... , xn >, respectively. Since x1 , ... , xn are linearly independent over K, the determinant in the definition of .1v is non-zero. Hence the Sum Formula implies that

$$\sum_{v \in M_K} \Delta_v = \sum_{i=1}^n H(\langle \mathbf{x}_i \rangle). \tag{24}$$

We now estimate 0394v from below. First take v E S, and let a be a permutation of (0, ... , n) with cr(0) == iv . The determinant in the definition of Av has n! terms, each being of the type

$$\pm x_{\tau(1),\sigma(1)} x_{\tau(2),\sigma(2)} \dots x_{\tau(n),\sigma(n)}$$

where r is some permutation of (1, ... , n). For one of the permutations r we have

$$\Delta_{v} \geq v(x_{\tau(1),\sigma(1)} \dots x_{\tau(n),\sigma(n)}) - \sum_{i=1}^{n} v(\mathbf{x}_{i}) = \sum_{i=1}^{n} \{v(x_{\tau(i),\sigma(i)}) - v(\mathbf{x}_{\tau(i)})\}.$$
(25)

But by (23) and H(x03C4(1)>) ~ H(x1>), we have

$$v(x_{\tau(t),\sigma(t)}) - v(x_{\tau(t)}) \ge \Gamma_{\sigma(t),v}((n+1)H(\langle \mathbf{x}_{\tau(t)} \rangle) - A_{S}(\mathbf{v}))$$
  
 
$$\ge \Gamma_{\sigma(t),v}((n+1)H(\langle \mathbf{x}_{t} \rangle) - A_{S}(\mathbf{v})) \quad \text{for} \quad i = 1,\ldots,n$$

Together with (25) this implies that for each v in S,

$$\Delta_{v} \geq \left(\sum_{i=1}^{n} \Gamma_{\sigma(i),v}\right) ((n+1)H(\langle \mathbf{x}_{1} \rangle) - A_{S}(\mathbf{v}))$$

$$= \left(\sum_{i \neq i_{n}} \Gamma_{iv}\right) ((n+1)H(\langle \mathbf{x}_{1} \rangle) - A_{S}(\mathbf{v})).$$

Hence

$$\sum_{v \in S} \Delta_v \ge B((n+1)H(\langle \mathbf{x}_1 \rangle) - A_S(\mathbf{v})).$$

Now take v E MKB S. Let 6 be a permutation of (0, ... , n) such that v(v03C3(0)) - v(v) = min (v(vo ), ... , v(vn )). Again, there is a permutation i of (1, ... , n) such that (25) holds:

$$\Delta_{v} \geq \sum_{t=1}^{n} \{ v(x_{\tau(t),\sigma(t)}) - v(\mathbf{x}_{\tau(t)}) \}.$$

But since we have

$$v(x_{\tau(t),\sigma(t)}) - v(\mathbf{x}_{\tau(t)}) = v(v_{\sigma(t)}) - v(\mathbf{v}) \quad \text{for} \quad i = 0, \ldots, n,$$

and v(v03C3(0)) - v(v) = 0, so that

$$\Delta_v \geq \sum_{i=0}^n \left\{ v(v_{\sigma(i)}) - v(v) \right\} = \sum_{i=0}^n \left\{ v(v_i) - v(v) \right\} \quad \text{for} \quad v \in M_K \setminus S.$$

This implies that

$$\sum_{v \in M_K \setminus S} \Delta_v \geq A_S(v).$$

By combining this inequality with (24) and (25) we infer that

$$\sum_{i=1}^{n} H(\langle \mathbf{x}_{i} \rangle) \geq B((n+1)H(\langle \mathbf{x}_{1} \rangle) - A_{S}(\mathbf{v})) + A_{S}(\mathbf{v}),$$

whence

$$(n-1)H(\langle \mathbf{x}_n \rangle) \ge \sum_{i=2}^n H(\langle \mathbf{x}_i \rangle)$$

$$\ge \{B(n+1)-1\}H(\langle \mathbf{x}_1 \rangle) + (1-B)A_S(\mathbf{v}).$$

Since by assumption H(x1>) ~ P, we obtain

$$H(\langle \mathbf{x}_n \rangle) \ge \frac{1-B}{n-1} A_S(\mathbf{v}) + \left\{ 1 + \frac{B(n+1)-n}{n-1} \right\} F$$

which contradicts the fact that xn> satisfies (19). Thus our assumption that the projective points in Y(v) satisfying both (19) and (23) do not belong to a single (n - 2)-dimensional projective subspace of leads to a contradiction. This completes the proof of Lemma 5. D

REMARK. Let K be an algebraic number field. Then it is possible to choose a set of multiplicative valuations {}v~MK on K which are normalized in the usual way and which satisfy the Product Formula IIvE MK locl, - 1. For each v in MK, put v(03B1) = log loclv for a E K\*, v(0) = oo. Let S be a finite subset of MK of cardinality s containing all archimedian valuations. Define the height H and the quantity As(v), the set Y(v), and the projective space Yf in the same way as for function fields. Then one can derive the following analogue of Lemma 5 for algebraic number fields, in essentially the same way as for function fields.

LEMMA 6. Let B be a real number with nl(n + 1) B 1, and let P > 0. Then the set of projective points x> of Y(v) with

$$P \le H(\langle \mathbf{x} \rangle) < \frac{1-B}{n-1} A_S(\mathbf{v}) - \frac{1}{n-1} \log n! + \left\{ 1 + \frac{(n+1)B-n}{n-1} \right\} P$$

is contained in the union of at most (n + 1)s(e/( 1 - B))ns-1 (n - 2)-dimensional projective subspaces of X.

In the algebraic number field case, two other "higher dimensional gap principles" have been established recently by J.H. Silverman ([12], Thm. 8) and W.M. Schmidt (announced at the Number Theory Conference in Budapest, 20-25 July, 1987).

Proof of Theorein 6'. The projective points (xo: XI: ... : xn) in Y(v) for which 03A3j~J xj = 0 for some proper, non-empty subset J of {0, ..., n} obviously belong to at most 2n+ 1 (n - 2)-dimensional projective subspaces of X. In the sequel we consider the remaining solutions, i.e. those with

$$\sum_{j \in J} x_j \neq 0 \text{ for each proper, non-empty subset } J \text{ of } \{0, \dots, n\}.$$
 (18)

Let B be a real with n/(n + 1) B 1 which will be specified later. It follows by repeated application of Lemma 5 that for each integer k > 0 and each Q with

$$Q > \frac{1-B}{(n+1)B-n} A_S(\mathbf{v})$$

the set of projective points x> of Y(v) with

$$Q - \frac{1 - B}{(n+1)B - n} A_{S}(\mathbf{v}) \le H(\langle \mathbf{x} \rangle)$$

$$< \left\{ 1 + \frac{(n+1)B - n}{n-1} \right\}^{k} Q - \frac{1 - B}{(n+1)B - n} A_{S}(\mathbf{v})$$
(26)

is contained in the union of at most

$$k \times (n+1)^{s} \left(\frac{e}{1-B}\right)^{ns-1}$$

(n - 2)-dimensional subspaces of e. Together with Lemma 4 and the fact that each x> in Pn(K)BPn(Ik) has height ~ 1 we obtain the following:

Let

$$Q = 1 + \frac{1 - B}{(n+1)B - n} A_S(v)$$

and let k be the smallest integer such that

$$\left\{1 + \frac{(n+1)B - n}{n-1}\right\}^{k} \left(1 + \frac{1 - B}{(n+1)B - n} A_{S}(\mathbf{v})\right) 
> \frac{1}{2}n(n-1)(2g + s + A_{S}(\mathbf{v})) + \frac{1 - B}{(n+1)B - n} A_{S}(\mathbf{v}).$$
(27)

Then the set of projective points of Y(v) is contained in the union of at most

$$2^{n+1} + k \times (n+1)^s \left(\frac{e}{1-B}\right)^{ns-1} \tag{28}$$

(n - 2)-dimensional projective subspaces of X. (Here we included also the solutions with certain vanishing subsums). We choose

$$B := 1 - \frac{1}{(n+1)\left(1+\frac{1}{ns}\right)}$$

Then

$$\log\left(1 + \frac{(n+1)B - n}{n-1}\right) > \frac{1}{2(ns+1)(n-1)}.$$
 (29)

Further, since s ~ 1,

$$\frac{\frac{1}{2}n(n-1)(2g+s+A_S(\mathbf{v})) + \{[1-B]/[(n+1)B-n]\}A_S(\mathbf{v})}{1+\{[1-B]/[(n+1)B-n]\}A_S(\mathbf{v})}$$

$$= \frac{\frac{1}{2}n(n-1)(2g+s+A_S(\mathbf{v})) + (ns/(n+1))A_S(\mathbf{v})}{1+(ns/(n+1))A_S(\mathbf{v})}$$

$$\leq \frac{1}{2}(n^2+1)(2g+s).$$

In view of (27) and (29) this implies that

$$k \le 2(n-1)(ns+1)\log(\frac{1}{2}(n^2+1)(2g+s))+1.$$

Now a straightforward computation shows that the number in (28) is bounded above by

$$2^{n+1} + \left[2(n-1)(ns+1)\log\left\{\frac{1}{2}(n^2+1)(2g+s)\right\} + 1\right](n+1)^{s} \times \left\{e(n+1)\left(1+\frac{1}{ns}\right)\right\}^{ns}$$

$$\leq \frac{3e(n-1)ns\log\left\{\frac{1}{2}(n^2+1)(2g+s)\right\}}{e^{s+2}(n+1)^3} \times \left\{e(n+1)\right\}^{(n+1)s+2}$$

$$\leq \left\{\log(g+2)\right\} \times \left\{e(n+1)\right\}^{(n+1)s+2}.$$

This completes the proof of Theorem 6'. 0

## Appendix

In this Appendix we shall prove Lemma 1 of §3 in the general case, supposing that this Lemma is true in the algebraic number field case. Let F be a finitely generated multiplicative subgroup of the group of non-zero elements of a field of characteristic 0, and let K be the smallest subfield containing r. Then K is finitely generated over Q and has finite transcendence degree over Q, q say. By the equivalence of Theorem 1 and Theorem 3 shown in §4, it sufHces to prove that the set of solutions of the equation

$$x_1 + \cdots + x_n = 1 \quad \text{in} \quad x_1, \dots, x_n \in \Gamma$$
 (A)

is contained in the union of at most finetely many (n - l)-dimensional linear subspaces of K" . We shall prove this assertion by induction on the transcendence degree q.

If q = 0, then our assertion follows from Lemma 1 in the algebraic number field case (cf. [2], [11]) and from the equivalence of Theorem 1 and Theorem 3. Suppose that our assertion holds for all q p, where p ~ 1. Assume that K has transcendence degree p. There is a subfield K' in K for which K/K' has transcendence degree 1. Denote by Ik the algebraic closure of K', and by L the composite of the fields K and Ik (in a fixed algebraic closure of K). Then L is a function field with constant field Ik. By the induction hypothesis, the solutions (xl , ... , x" ) of (A) with x1, ... , xn ~ T n lk\* are contained in only finitely many (n - 1)-dimensional linear subspaces of K". Further, by Theorem 6, noting that r can be contained in the group of S-units for some finite set of valuations S on L, the solutions (x, , ... , xn) of (A) for which at least one of x, , ... , xn does not belong to r n lk\* are contained in finitely many (n - 1 )-dimensional linear subspaces of L" . But this implies that the solutions in question belong to finitely many (n - 1 )-dimensional linear subspaces of Kn. Thus our assertion is proved for q - p. 0

## Acknowledgements

J.H. Evertse was supported by the Netherlands Organization for the Advancement of Pure Research (Z.W.O.). K. Gyôry was supported in part by Grant 273 from the Hungarian National Foundation for Scientific Research. We thank the referee for his helpful suggestions and comments.

#### References

- 1. W.D. Brownawell and D.W. Masser: Vanishing sums in function fields. Proc. Cambridge Philos. Soc. 100 (1986) 427-434.
- 2. J.H. Evertse: On sums of S-units and linear recurrences, Comp. Math. 53 (1984) 225-244.
- 3. J.H. Evertse: On equations in S-units and the Thue-Mahler equation. Invent. Math. 75 (1984) 561-584.
- 4. J.H. Evertse: On equations in two S-units over function fields of characteristic 0. Acta Arith. 47 (1986) 233-253.
- 5. J.H. Evertse, I. Gaál and K. Györy: On the numbers of solutions of decomposable polynomial equations, to appear.
- 6. J.H. Evertse and K. Györy: On unit equations and decomposable form equations. J. Reine Angew. Math. 358 (1985) 6-19.
- 7. J.H. Evertse, K. Györy, C.L. Stewart and R. Tijdeman: S-unit equations and their applications. In: New Advances in Transcendence Theory. Cambridge, to appear.
- 8. J.H. Evertse, K. Györy, C.L. Stewart and R. Tijdeman: On S-unit equations in two unknowns. Invent. Math., to appear.
- 9. M. Laurent: Equations diophantiennes exponentielles. Invent. Math. 78 (1984) 299-327.
- 10. R.C. Mason: Norm form equations I. J. Number Theory 22 (1986) 190-207.
- 11. J. van der Poorten and H.P. Schlickewei: The growth conditions for recurrence sequences. Macquarie Univ. Math. Rep. 82-0041, North Ryde, Australia, (1982).
- 12. J.H. Silverman: Integral points on abelian surfaces are widely spaced, Comp. Math. 61 (1987) 253-266.
- 13. R. Tijdeman and Lianxiang Wang: Simultaneous weighted sums of elements of finitely generated multiplicative groups, to appear.
- 14. P. Vojta: Diophantine Approximations and Value Distribution Theory. Lecture Notes in Mathematics 1239, Springer Verlag, Berlin (1987).
- 15. J.F. Voloch: Diagonal equations over function fields. Bol. Soc. Bras. 16 (1985) 29-39.