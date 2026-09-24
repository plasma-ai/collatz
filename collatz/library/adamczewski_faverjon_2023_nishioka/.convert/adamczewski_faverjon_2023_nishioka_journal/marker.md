# *Comptes Rendus Mathématique*

Boris Adamczewski and Colin Faverjon

**A new proof of Nishioka's theorem in Mahler's method**

Volume 361 (2023), p. 1011-1028

Published online: 7 September 2023

<https://doi.org/10.5802/crmath.458>

This article is licensed under the Creative Commons Attribution 4.0 International License. <http://creativecommons.org/licenses/by/4.0/>

*Les* Comptes Rendus. Mathématique *sont membres du Centre Mersenne pour l'édition scientifique ouverte* [www.centre-mersenne.org](https://www.centre-mersenne.org) e-ISSN : 1778-3569

**2023**, Vol. 361, p. 1011-1028 https://doi.org/10.5802/crmath.458

Number theory / Théorie des nombres

# A new proof of Nishioka's theorem in Mahler's method

Boris Adamczewski\*, a and Colin Faverjona

<sup>a</sup> Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 69622 Villeurbanne Cedex, France

E-mails: boris.adamczewski@math.cnrs.fr, faverjon@math.univ-lyon1.fr

**Abstract.** In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka's theorem. Working with functions of several variables and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (e.g., a variant of the *p*-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka's theorem, as well as of the lifting theorem more recently obtained by Philippon [23] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main results obtained in [3].

Manuscript received 25 October 2022, revised 15 December 2022, accepted 19 December 2022.

#### 1. Introduction

Throughout this paper, we let  $q \ge 2$  denote a fixed integer. An  $M_q$ -function is a power series  $f(z) \in \overline{\mathbb{Q}}[\![z]\!]$  satisfying a linear equation of the form

$$p_0(z) f(z) + p_1(z) f(z^q) + \dots + p_m(z) f(z^{q^m}) = 0,$$

where  $p_0(z),...,p_m(z)\in \overline{\mathbb{Q}}[z]$  are not all zero. In the study of  $M_q$ -functions, it is often more convenient to consider, instead of linear Mahler equations, linear systems of functional equations of the form

<span id="page-1-0"></span>
$$\begin{pmatrix} f_1(z) \\ \vdots \\ f_m(z) \end{pmatrix} = A(z) \begin{pmatrix} f_1(z^q) \\ \vdots \\ f_m(z^q) \end{pmatrix}, \tag{1}$$

where  $A(z) \in \mathrm{GL}_m(\overline{\mathbb{Q}}(z))$  and  $f_1(z), \ldots, f_m(z) \in \overline{\mathbb{Q}}[z]$ . Then, each power series  $f_i(z)$  is an  $M_q$ -function. We recall that an  $M_q$ -function is meromorphic in the open unit disc of  $\mathbb{C}$  (see, for

<sup>\*</sup> Corresponding author.

instance, [\[9,](#page-17-2) Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [\[24,](#page-18-1) Théorème 4.3]. A point *α* ∈ C is said to be *regular* with respect to [\(1\)](#page-1-0) if the matrix *A*(*α q k* ) is both well-defined and invertible for all integers *k* ≥ 0.

In this framework, the main aim of Mahler's method is to transfer results about the absence of algebraic (resp. linear) relations between the functions *f*1(*z*),..., *fm*(*z*) over Q(*z*) to the absence of algebraic (resp. linear) relations over Q between their values at non-zero algebraic points lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [\[19\]](#page-17-3) proved the following theorem, which is the analog of the Siegel–Shidlovskii theorem in the theory of Siegel *E*-functions (see [\[25\]](#page-18-2)). Given a field K, a field extension L of K, and elements *a*1,...,*a<sup>m</sup>* in L, we let tr.degK(*a*1,...,*am*) denote the transcendence degree over K of the field extension K(*a*1,...,*am*).

<span id="page-2-1"></span>**Theorem 1 (Nishioka's theorem).** *Let f*1(*z*),..., *fm*(*z*) *be M<sup>q</sup> -functions related by a Mahler system of the form* [\(1\)](#page-1-0) *and let α* ∈ Q*,* 0 < |*α*| < 1*, be regular with respect to this system. Then*

$$\operatorname{tr.deg}_{\mathbb{Q}}^{-}(f_1(\alpha),\ldots,f_m(\alpha)) = \operatorname{tr.deg}_{\mathbb{Q}(z)}^{-}(f_1(z),\ldots,f_m(z)).$$

Nishioka's theorem is undoubtedly a landmark result in Mahler's method, but it also suffers from some limitations which prevent it from covering important applications (see the discussion in Sections 1 and 2 of [\[1\]](#page-17-1) and also the results in [\[2\]](#page-17-4)). For such applications, the following refinement of Nishioka's theorem, which we called *lifting theorem* (or *théorème de permanence* in French), is needed.

<span id="page-2-0"></span>**Theorem 2 (Lifting theorem).** *Let f*1(*z*),..., *fm*(*z*) *be M<sup>q</sup> -functions related by a Mahler system of the form* [\(1\)](#page-1-0) *and let α* ∈ Q*,* 0 < |*α*| < 1*, be regular with respect to this system. Then for any homogenous polynomial P* ∈ Q[*X*1,...,*Xm*] *such that*

$$P(f_1(\alpha),\ldots,f_m(\alpha))=0,$$

*there exists a polynomial P* ∈ Q[*z*,*X*1,...,*Xm*]*, homogeneous in X*1,...,*Xm, such that*

$$\overline{P}(z, f_1(z), \dots, f_m(z)) = 0$$
 and  $\overline{P}(\alpha, X_1, \dots, X_m) = P(X_1, \dots, X_m)$ .

Again, Theorem [2](#page-2-0) has an analog in the theory of *E*-functions: the lifting theorem proved by Beukers [\[8\]](#page-17-5) using André's theory of arithmetic Gevrey series [\[5,](#page-17-6) [6\]](#page-17-7). A slightly weaker version of Theorem [2](#page-2-0) was first proved by Philippon [\[23\]](#page-18-0). Theorem [2](#page-2-0) was then deduced in [\[1\]](#page-17-1) from Philippon's lifting theorem. In [\[1,](#page-17-1) [23\]](#page-18-0), the lifting theorem is derived from Nishioka's theorem. Thanks to the work of André [\[7\]](#page-17-8), pursued by Naguy and Szamuely [\[17\]](#page-17-9), we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem [2](#page-2-0) from theorems of the type of Theorem [1.](#page-2-1)

The proof of Nishioka's theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [\[18\]](#page-17-10)). Recently, Fernandes [\[11\]](#page-17-11) observed that Nishioka's theorem can also be derived from a general algebraic independence criterion due to Philippon [\[22\]](#page-18-3). However, Philippon's criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka's theorem has the advantage that it can be quantified (see, for instance, [\[19\]](#page-17-3)), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables.

In this note, we use the approach recently introduced by the authors [\[3\]](#page-17-0) to provide new and more elementary proofs of both Nishioka's theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [\[16\]](#page-17-12) and developed much later by Kubota [\[13\]](#page-17-13), Loxton and van der Poorten [\[15\]](#page-17-14), and Nishioka [\[20,](#page-17-15) [21\]](#page-18-4). The main improvement comes from the introduction of the so-called *relation matrices* whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 23], we first prove the lifting theorem and then deduce Nishioka's theorem by using a classical argument, as in Shidlovskii's proof of the Siegel–Shidlovskii theorem (see [10] or [25]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler's method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3].

## 2. Lifting the linear relations

We first prove Theorem 2 in the particular case of linear relations.

<span id="page-3-0"></span>**Theorem 3.** Let  $f_1(z),...,f_m(z)$  be  $M_q$ -functions related by a Mahler system of the form (1), and let  $\alpha \in \overline{\mathbb{Q}}, 0 < |\alpha| < 1$ , be regular with respect to this system. Let  $L \in \overline{\mathbb{Q}}[X_1,...,X_m]$  be a linear form such that

$$L(f_1(\alpha),\ldots,f_m(\alpha))=0$$
.

Then, there exists  $\overline{L} \in \overline{\mathbb{O}}[z, X_1, \dots, X_m]$ , linear in  $X_1, \dots, X_m$ , such that

$$\overline{L}(z, f_1(z), \dots, f_m(z)) = 0$$
 and  $\overline{L}(\alpha, X_1, \dots, X_m) = L(X_1, \dots, X_m)$ .

The proof of this theorem is divided into three subsections. We first establish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the *relation matrices*. Then, we construct an auxiliary function and use it to prove a *key lemma* about the structure of the linear relations between  $f_1(z), \ldots, f_m(z)$ . Finally, we show how this lemma allows us to lift any linear relation over  $\overline{\mathbb{Q}}$  between  $f_1(\alpha), \ldots, f_m(\alpha)$  into a linear relation over  $\overline{\mathbb{Q}}(z)$  between  $f_1(z), \ldots, f_m(z)$ . Throughout this section, we keep the notation of Theorem 3.

#### 2.1. Notation

Let d be a positive integer and R be a commutative ring. Given an indeterminate x, we let R[x] denote the ring of formal power series with coefficients in R. If  $R \subset \mathbb{C}$ , we let  $R\{x\}$  denote the ring of convergent power series with coefficients in R, that is those elements of R[x] that are analytic in some neighborhood of the origin. Given a d-tuple of non-negative integers  $\mathbf{k} = (k_1, \ldots, k_d)$ , we set  $|\mathbf{k}| := k_1 + \cdots + k_d$ . If  $X_1, \ldots, X_d$  are indeterminates, we set  $\mathbf{X}^{\mathbf{k}} := X_1^{k_1} \cdots X_d^{k_d}$ . The total degree of a polynomial in  $R[X_1, \ldots, X_d]$  is defined by

$$\deg\left(\sum_{k\in K}a_{k}X^{k}\right):=\max\{|\boldsymbol{k}|:\boldsymbol{k}\in K,\,a_{k}\neq0\}.$$

Given an  $m \times n$  matrix  $M := (m_{i,j})$  with coefficients in R and an  $m \times n$  matrix  $\mu = (\mu_{i,j})$  with nonnegative integer coefficients, we set

$$M^{\boldsymbol{\mu}} := \prod_{\substack{1 \le i \le m \\ 1 \le j \le n}} m_{i,j}^{\mu_{i,j}}.$$

We use the standard Landau notation  $\mathcal{O}$ . We also use the notation  $\gg$  as follows. Writing that some property holds for all integers  $\lambda\gg 1$  means that the corresponding property holds for all  $\lambda$  large enough; writing that some property holds for all integers  $\lambda_1\gg \lambda_2,\lambda_3$  means that the corresponding property holds for all  $\lambda_1$  that is sufficiently large with respect to  $\lambda_2$  and  $\lambda_3$ ; writing that some property holds for all integers  $\lambda_1\gg \lambda_2\gg \lambda_3$  means that the corresponding property holds for all  $\lambda_1$  that is sufficiently large with respect to  $\lambda_2$ , assuming that  $\lambda_2$  is itself sufficiently large with respect to  $\lambda_3$ .

#### 2.2. Relation matrices

To shorten the notation, we set

$$f(z) := (f_1(z), ..., f_m(z))^{\top}.$$

For every integer  $k \ge 0$ , we set

$$A_k(z) := A(z)A(z^q)\cdots A(z^{q^{k-1}}),$$

so that  $A_0(z) = I_m$ , the identity matrix of size m,  $A_1(z) = A(z)$ , and

<span id="page-4-1"></span>
$$\mathbf{f}(z) = A_k(z)\mathbf{f}(z^{q^k}), \qquad \forall \ k \ge 0.$$

Let  $Y := (y_{i,j})_{1 \le i,j \le m}$  denote a matrix of indeterminates. Given a field  $\mathbb{K}$  and a non-negative integer  $\delta_1$ , we let  $\mathbb{K}[Y]_{\delta_1}$  denote the set of polynomials of degree at most  $\delta_1$  in each indeterminate  $y_{i,j}$ . Given two non-negative integers  $\delta_1$  and  $\delta_2$ , we let  $\mathbb{K}[Y,z]_{\delta_1,\delta_2}$  denote the set of polynomials  $P \in \mathbb{K}[Y,z]$  of degree at most  $\delta_1$  in every indeterminate  $y_{i,j}$  and of degree at most  $\delta_2$  in z. The identity theorem and the fact that  $\alpha$  is a regular point with respect to (1) ensure that every polynomial  $P \in \overline{\mathbb{Q}}(z)[Y]$  is well-defined at the point  $(A_k(\alpha), \alpha^{q^k})$  for all  $k \gg 1$ . Set

$$\mathscr{I} := \left\{ P \in \overline{\mathbb{Q}}(z)[Y] : P(A_k(\alpha), \alpha^{q^k}) = 0, \forall k \gg 1 \right\}.$$

# 2.2.1. Estimates for the dimension of certain vector spaces

Let  $\delta_1$  and  $\delta_2$  be two non-negative integers. Set  $\mathscr{I}(\delta_1) := \mathscr{I} \cap \overline{\mathbb{Q}}(z)[Y]_{\delta_1}$  and  $\mathscr{I}(\delta_1, \delta_2) := \mathscr{I} \cap \overline{\mathbb{Q}}[Y, z]_{\delta_1, \delta_2}$ . Note that  $\mathscr{I}(\delta_1, \delta_2)$  is a vector subspace of the finite dimensional  $\overline{\mathbb{Q}}$ -vector space  $\overline{\mathbb{Q}}[Y, z]_{\delta_1, \delta_2}$ , and let  $\mathscr{I}^{\perp}(\delta_1, \delta_2)$  denote a complement to  $\mathscr{I}(\delta_1, \delta_2)$  in  $\overline{\mathbb{Q}}[Y, z]_{\delta_1, \delta_2}$ .

<span id="page-4-2"></span>**Lemma 4.** There exists a positive integer  $c_1(\delta_1)$ , that does not depend on  $\delta_2$ , such that

$$\dim_{\overline{\mathbb{Q}}} \mathscr{I}^{\perp}(\delta_1, \delta_2) \sim c_1(\delta_1)\delta_2$$
, as  $\delta_2$  tends to infinity.

**Proof.** Set  $h:=(\delta_1+1)^{m^2}$  and let  $\boldsymbol{v}_1,\ldots,\boldsymbol{v}_h$  denote an enumeration of the set of all matrices in  $\mathcal{M}_m(\mathbb{Z}_{\geq 0})$  whose entries are at most  $\delta_1$ . Any polynomial  $P\in \overline{\mathbb{Q}}(z)[Y]_{\delta_1}$  has a unique decomposition of the form

$$P(\mathbf{Y},z) := \sum_{j=1}^{h} p_j(z) \mathbf{Y}^{\mathbf{v}_j},$$

where  $p_j(z) \in \overline{\mathbb{Q}}(z)$ ,  $1 \leq j \leq h$ . Since, by definition,  $\mathscr{I}(\delta_1)$  does not contain any non-zero elements of  $\overline{\mathbb{Q}}$ , it is a strict  $\overline{\mathbb{Q}}(z)$ -subspace of  $\overline{\mathbb{Q}}(z)[Y]_{\delta_1}$ . Thus, there exist an integer  $d \geq 1$  and d vectors of polynomials  $(b_{i,1}(z), \ldots, b_{i,h}) \in \overline{\mathbb{Q}}[z]^h$ ,  $1 \leq i \leq d$ , which are linearly independent over  $\overline{\mathbb{Q}}(z)$  and such that for all  $p_1(z), \ldots, p_h(z) \in \overline{\mathbb{Q}}(z)$ :

<span id="page-4-0"></span>
$$\sum_{j=1}^{h} p_{j}(z) \mathbf{Y}^{\mathbf{v}_{j}} \in \mathcal{J}(\delta_{1}) \Longleftrightarrow \sum_{j=1}^{h} b_{i,j}(z) p_{j}(z) = 0 \quad \forall i, 1 \le i \le d.$$
 (3)

Since these polynomials only depend on  $\delta_1$  (and  $\mathscr{I}$ ), there exists  $\delta_1' \ge 0$ , which only depends on  $\delta_1$  (and  $\mathscr{I}$ ), such that

$$b_{i,j}(z) =: \sum_{\kappa=0}^{\delta'_1} b_{i,j,\kappa} z^{\kappa}, \qquad b_{i,j,\kappa} \in \overline{\mathbb{Q}}.$$

Let us consider  $P(Y, z) := \sum_{j=1}^{h} p_j(z) Y^{v_j} \in \overline{\mathbb{Q}}[Y, z]_{\delta_1, \delta_2}$  and set

$$p_j(z) =: \sum_{\lambda \in \mathbb{Z}} p_{j,\lambda} z^{\lambda},$$

where the numbers  $p_{j,\lambda}$  belong to  $\overline{\mathbb{Q}}$  and  $p_{j,\lambda}=0$  if  $\lambda>\delta_2$  or  $\lambda<0$ . By (3), P belongs to  $\mathscr{I}(\delta_1,\delta_2)$  if and only if

<span id="page-5-0"></span>
$$\sum_{j=1}^{h} \sum_{\kappa=0}^{\delta'_{1}} b_{i,j,\kappa} p_{j,\gamma-\kappa} = 0, \qquad \forall (\gamma,i), 0 \le \gamma \le \delta_{2} + \delta'_{1}, 1 \le i \le d.$$
 (4)

The number of linearly independent equations in (4) is equal to the dimension of  $\mathscr{I}^{\perp}(\delta_1, \delta_2)$ . As  $\delta_2$  tends to infinity, it is equivalent to the number of linearly independent equations in (4) such that  $\delta_1' \leq \gamma \leq \delta_2$ . When  $\gamma$ ,  $\delta_1' \leq \gamma \leq \delta_2$ , is fixed, the number of linearly independent equations in (4) does not depend on  $\gamma$ . Hence there exists a positive integer  $c(\delta_1)$  which does not depend on  $\delta_2$  such that

$$\dim_{\overline{\mathbb{Q}}} \mathscr{I}^{\perp}(\delta_1, \delta_2) \sim c(\delta_1)\delta_2$$
, as  $\delta_2$  tends to infinity.

Note that a more detailed argument can also be found in [4, Section A.1].

<span id="page-5-3"></span>**Lemma 5.** For every pair of non-negative integers  $(\delta_1, \delta_2)$ , one has

$$\dim_{\overline{\mathbb{Q}}} \mathscr{I}^{\perp}(2\delta_1, \delta_2) \leq 2^{m^2} \dim_{\overline{\mathbb{Q}}} \mathscr{I}^{\perp}(\delta_1, \delta_2).$$

**Proof.** Every  $P \in \overline{\mathbb{Q}}[Y, z]_{2\delta_1, \delta_2}$  can be decomposed as

<span id="page-5-1"></span>
$$P(Y,z) = \sum_{\ell=1}^{2^{m^2}} e_{\ell}(Y)^{\delta_1} P_{\ell}(Y,z),$$
 (5)

where we let  $e_1(Y), \ldots, e_{2^{m^2}}(Y)$  denote the  $2^{m^2}$  distinct monomials of degree at most 1 in each  $y_{i,j}$ , and where the polynomials  $P_{\ell}(Y,z)$  all belong to  $\overline{\mathbb{Q}}[Y,z]_{\delta_1,\delta_2}$ . If each polynomial  $P_{\ell}$  belongs to  $\mathscr{I}(\delta_1,\delta_2)$  then  $P \in \mathscr{I}(2\delta_1,\delta_2)$ . Hence, the decomposition (5) defines a linear map

$$\left(\overline{\mathbb{Q}}[Y,z]_{\delta_1,\delta_2}/\mathscr{I}(\delta_1,\delta_2)\right)^{2^{m^2}} \longmapsto \overline{\mathbb{Q}}[Y,z]_{2\delta_1,\delta_2}/\mathscr{I}(2\delta_1,\delta_2)$$

that is surjective. The result follows.

# 2.2.2. Nullstellensatz and relation matrices

In this section, we show how Hilbert's Nullstellensatz allows us to ensure the existence of a matrix  $\phi$ , whose entries are all algebraic over  $\overline{\mathbb{Q}}(z)$ , and which we call a *relation matrix*. Such a matrix encodes the linear relations over  $\overline{\mathbb{Q}}(z)$  between the functions  $f_1(z), \ldots, f_m(z)$  and is the cornerstone of the proof of Theorem 3.

We first prove the following lemma.

**Lemma 6.** The set  $\mathscr{I}$  is a radical ideal of  $\overline{\mathbb{Q}}(z)[Y]$ .

**Proof.** Checking that  $\mathscr{I}$  is an ideal of  $\overline{\mathbb{Q}}(z)[Y]$  is not difficult. If  $P_1, P_2 \in \mathscr{I}$ , then  $P_1 + P_2$  vanishes at  $(A_k(\alpha), \alpha^{q^k})$  for all  $k \gg 1$  and hence  $P_1 + P_2 \in \mathscr{I}$ . Now let  $P_1 \in \mathscr{I}$  and  $P_2 \in \overline{\mathbb{Q}}(z)[Y]$ . On the one hand,  $P_1(A_k(\alpha), \alpha^{q^k}) = 0$  for all  $k \gg 1$  and  $P_2(Y, z)$  is well-defined at  $(A_k(\alpha), \alpha^{q^k})$  for  $k \gg 1$ . We deduce that

$$P_1(A_k(\alpha),\alpha^{q^k})P_2(A_k(\alpha),\alpha^{q^k})=0 \qquad \forall \ k\gg 1\,.$$

Hence  $P_1P_2 \in \mathscr{I}$ . Let  $P \in \overline{\mathbb{Q}}(z)[Y]$  be such that  $P^r \in \mathscr{I}$  for some r. If k is a non-negative integer such that  $P(A_k(\alpha), \alpha^{q^k})^r = 0$ , then  $P(A_k(\alpha), \alpha^{q^k})^r = 0$ . Hence  $P \in \mathscr{I}$  and  $\mathscr{I}$  is a radical ideal.  $\square$ 

Throughout this article, we let  $\mathbb{A} \subset \bigcup_{d \geq 1} \overline{\mathbb{Q}}((z^{1/d}))$  denote the algebraic closure of  $\overline{\mathbb{Q}}(z)$  in the field of Puiseux series. By the Newton–Puiseux Theorem,  $\mathbb{A}$  is algebraically closed.

<span id="page-5-2"></span>**Lemma 7.** There exists a matrix  $\phi(z) \in GL_m(\mathbb{A})$  such that

$$P(\phi(z), z) = 0$$

for all polynomials  $P \in \mathcal{I}$ .

**Proof.** Let us consider the affine algebraic set V associated with the radical ideal  $\mathscr{I}$ . That is,

$$\mathcal{V} := \{ \boldsymbol{\phi}(z) \in \mathcal{M}_m(\mathbb{A}) : P(\boldsymbol{\phi}(z), z) = 0, \ \forall \ P \in \mathcal{I} \}.$$

According to the weak form of Hilbert's Nullstellensatz (see, for instance, [14, Theorem 1.4, p. 379]),  $\mathcal{V}$  is non-empty as soon as  $\mathscr{I}$  is a proper ideal of  $\overline{\mathbb{Q}}(z)[Y]$ . But the definition of  $\mathscr{I}$  implies that non-zero constant polynomials do not belong to  $\mathscr{I}$ . Hence  $\mathscr{V}$  is non-empty.

Now, let us assume by contradiction that  $\det \phi(z) = 0$  for all  $\phi(z)$  in  $\mathcal{V}$ . By Hilbert's Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial  $\det Y$  belongs to the radical of the ideal  $\mathscr{I}$ . Hence  $\det Y \in \mathscr{I}$  for  $\mathscr{I}$  is radical. Thus,  $\det A_k(\alpha) = 0$  for  $k \gg 1$ . This provides a contradiction since  $A_k(\alpha)$  is invertible for all  $k \geq 0$ . We thus deduce that there exists an invertible matrix  $\phi(z)$  in  $\mathscr{V}$ , as wanted.

**Definition 8.** A matrix  $\phi(z) \in GL_m(\mathbb{A})$  satisfying the property of Lemma 7 is called a relation matrix.

The next lemma plays a central role in the proof of Theorem 3.

<span id="page-6-4"></span>**Lemma 9.** Let  $\phi(z) \in GL_m(\mathbb{A})$  be a relation matrix. Then

$$P\left(\boldsymbol{\phi}(z)A_k(z),z^{q^k}\right)=0,$$

for all  $P \in \mathcal{I}$  and all  $k \geq 0$ .

**Proof.** Let  $P \in \mathcal{I}$ ,  $\phi(z) \in \mathrm{GL}_m(\mathbb{A})$  be a relation matrix, and k be a non-negative integer. Set  $Q(Y,z) := P(YA_k(z),z^{q^k}) \in \overline{\mathbb{Q}}(z)[Y]$ . For every  $\ell \gg 1$ , the polynomial  $Q(Y,\alpha^{q^\ell})$  is well-defined and we have

$$Q(A_{\ell}(\alpha), \alpha^{q^{\ell}}) = P(A_{\ell}(\alpha)A_k(\alpha^{q^{\ell}}), (\alpha^{q^{\ell}})^{q^k}) = P(A_{k+\ell}(\alpha), \alpha^{q^{k+\ell}}) = 0,$$

since  $A_{\ell}(\alpha)A_k(\alpha^{q^{\ell}}) = A_{k+\ell}(\alpha)$ . Hence  $Q \in \mathcal{I}$  and

$$P(\phi(z)A_k(z), z^{q^k}) = O(\phi(z), z) = 0,$$

as wanted.  $\Box$ 

#### 2.2.3. Analyticity and relation matrices

We address now the question of the analyticity of relation matrices.

<span id="page-6-3"></span>**Lemma 10.** Let  $\phi(z) \in GL_m(\mathbb{A})$  be a relation matrix. Then the three following properties holds for  $k \gg 1$ 

- <span id="page-6-0"></span>(a) The point  $\alpha^{q^k}$  belongs to the disc of convergence of each of the functions  $f_1(z), \ldots, f_m(z)$ .
- <span id="page-6-1"></span>(b) Each entry of  $\phi(z)$  defines an analytic function on some neighborhood of  $\alpha^{q^k}$ .
- <span id="page-6-2"></span>(c) The matrix  $\phi(\alpha^{q^k})$  is invertible.

**Proof.** Since  $\lim_{k\to\infty} \alpha^{q^k} = 0$  and  $f_1(z), \ldots, f_m(z)$  are analytic on some neighborhood of 0, Property (a) holds for  $k\gg 1$ . Recall that an algebraic function has only finitely many singularities and finitely many zeros. Hence, for  $k\gg 1$ ,  $\alpha^{q^k}$  is neither a singularity of one of the entries of  $\phi(z)$  nor a zero of  $\det \phi(z)$ . We deduce that Properties (b) and (c) hold for  $k\gg 1$ .

# 2.3. The key Lemma

Let

$$L(X_1,\ldots,X_m) =: \sum_{i=1}^m \tau_j X_i \in \overline{\mathbb{Q}}[X_1,\ldots,X_r]$$

be defined as in Theorem 3. Set  $\boldsymbol{\tau} := (\tau_1, \dots, \tau_m) \in \overline{\mathbb{Q}}^m$  and  $\boldsymbol{X} := (X_1, \dots, X_m)^\top$ , so that  $L(\boldsymbol{X}) = \boldsymbol{\tau} \boldsymbol{X}$ . Given a matrix of indeterminates  $\boldsymbol{Y} := (y_{i,j})_{1 \le i,j \le m}$ , we set

$$F(\boldsymbol{Y},z) := \sum_{i,j} \tau_i y_{i,j} f_j(z) = \boldsymbol{\tau} \boldsymbol{Y} \boldsymbol{f}(z) \in \overline{\mathbb{Q}} \{z\} [\boldsymbol{Y}],$$

where we recall that  $f(z) := (f_1(z), ..., f_m(z))^{\top}$ . Note that F is a linear form in Y. Evaluating at  $(I_m, \alpha)$ , where  $I_m$  is the identity matrix of size m, we obtain that

<span id="page-7-0"></span>
$$F(\mathbf{I}_m, \alpha) = \sum_{i=1}^m \tau_i f_i(\alpha) = L(\mathbf{f}(\alpha)) = 0.$$
 (6)

**Remark 11.** We have  $F(Y, z) \in \overline{\mathbb{Q}}[Y, f(z)] \subset \overline{\mathbb{Q}}\{z\}[Y]$ . Also, F(Y, z) can be seen as an element of  $\overline{\mathbb{Q}}[Y][z]$ , as we will sometimes do in what follows.

#### 2.3.1. Iterated relations

For every  $k \ge 0$ , Equality (2) implies the following equality in A[Y]:

<span id="page-7-3"></span>
$$F(Y,z) = \tau Y f(z)$$

$$= \tau Y A_k(z) f(z^{q^k})$$

$$= F(Y A_k(z), z^{q^k}).$$
(7)

The point  $\alpha$  being regular with respect to (1), we deduce from (6) that

<span id="page-7-5"></span>
$$F(A_k(\alpha), \alpha^{q^k}) = 0, \qquad \forall \ k \ge 0.$$
 (8)

# <span id="page-7-4"></span>2.3.2. The matrices $\Theta_k(z)$

From now on, we fix a relation matrix  $\phi(z)$  and a non-negative integer  $k_0$  such that the properties of Lemma 10 hold for all  $k \ge k_0$ . Set

<span id="page-7-6"></span>
$$\xi := \alpha^{q^{k_0}}. \tag{9}$$

Item (a) in Lemma 10 ensures the existence of a positive real number  $r_1 < 1$  such that  $0 < |\xi| < r_1$  and such that all the power series  $f_1(z), \ldots, f_m(z)$  have a radius of convergence larger than  $r_1$ . Then, by Item (b) in the same lemma, we can choose  $r_2 > 0$  satisfying  $0 < |\xi| + r_2 < r_1$  and such that the coefficients of the matrix  $\phi(z)$  are analytic on the disc  $\mathcal{D}(\xi, r_2)$ . For every  $k \ge k_0$ , we set

<span id="page-7-1"></span>
$$\mathbf{\Theta}_{k}(z) := A_{k_{0}}(\alpha) \phi(\alpha^{q^{k_{0}}})^{-1} \phi(z) A_{k-k_{0}}(z)$$
(10)

so that we have  $\Theta_k(\xi) = A_k(\alpha)$ , for every  $k \ge k_0$ .

<span id="page-7-2"></span>**Remark 12.** By Lemma 10, the coefficients of  $\Theta_{k_0}(z)$  are analytic on the disc  $\mathcal{D}(\xi, r_2)$ . On the other hand, one has

$$\Theta_k(z) = \Theta_{k-1}(z) A(z^{q^{k-1-k_0}}), \quad \forall k > k_0.$$

This implies that, for every  $k \ge k_0$ , the coefficients of  $\mathbf{\Theta}_k(z)$  are analytic on some neighborhood of  $\xi$ , that is on some disc  $\mathscr{D}(\xi, r_k) \subset \mathscr{D}(\xi, r_2)$ . In what follows, we will consider the expression  $F(\mathbf{\Theta}_k(z), z^{q^{k-k_0}})$ . Formally, it is a polynomial in  $f_1(z^{q^{k-k_0}}), \ldots, f_m(z^{q^{k-k_0}})$  and the entries of  $\mathbf{\Theta}_k(z)$ . Note that it also defines an analytic function on  $\mathscr{D}(\xi, r_k) \subset \mathscr{D}(\xi, r_2)$ . In addition,  $F(\mathbf{\Theta}_{k_0}(z), z)$  is analytic on  $\mathscr{D}(\xi, r_2)$ . Indeed, the functions  $f_1(z), \ldots, f_m(z)$  are analytic on  $\mathscr{D}(0, r_1) \supset \mathscr{D}(\xi, r_2)$ , while our choice of  $k_0$  ensures that the entries of  $\mathbf{\Theta}_{k_0}(z)$  are analytic on  $\mathscr{D}(\xi, r_2)$ .

#### 2.3.3. The key lemma

The end of the section is devoted to proof of the following result.

<span id="page-8-0"></span>**Lemma 13.** One has  $F(\Theta_{k_0}(z), z) = 0$ .

In what follows, we argue by contradiction, assuming that

<span id="page-8-4"></span>
$$F(\mathbf{\Theta}_{k_0}(z), z) \neq 0. \tag{11}$$

We divide the proof of Lemma 13 into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an *auxiliary function* by considering some sort of Padé approximant of type I for the first powers of F(Y,z). In Step (UB) we compute some *upper bound* for the absolute value of the evaluation of our auxiliary function at  $(A_k(\alpha), \alpha^{q^k})$ , for large k, by means of analytic estimates. In Step (NV) we prove that our auxiliary function is *non-vanishing* at  $(A_k(\alpha), \alpha^{q^k})$  for infinitely many k. In Step (LB), we provide a *lower bound* for the absolute value of the evaluation of our auxiliary function at  $(A_k(\alpha), \alpha^{q^k})$ , for infinitely many k, by using Liouville's inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction.

<span id="page-8-1"></span>**Step (AF).** Given a formal power series  $E := \sum_{\lambda \ge 0} e_{\lambda}(Y) z^{\lambda} \in \overline{\mathbb{Q}}[Y][[z]]$  and an integer p > 0, we let

$$E_p := \sum_{\lambda=0}^{p-1} e_{\lambda}(\mathbf{Y}) z^{\lambda} \in \overline{\mathbb{Q}}[\mathbf{Y}, z]$$

denote the truncation of E at order p with respect to z. We recall that  $\mathscr{I}^{\perp}(\delta_1, \delta_2)$  is a complement to  $\mathscr{I}(\delta_1, \delta_2)$  in  $\overline{\mathbb{Q}}[Y, z]_{\delta_1, \delta_2}$ .

<span id="page-8-3"></span>**Lemma 14.** Let  $\delta_1 \ge 0$  and  $\delta_2 \gg \delta_1$  be two integers. Let  $p := \left\lfloor \frac{\delta_1 \delta_2}{2^{m^2+2}} \right\rfloor$ . Then there exist polynomials  $P_i \in \mathscr{I}^{\perp}(\delta_1, \delta_2), 0 \le i \le \delta_1$ , not all zero, such that the formal power series

$$E(\boldsymbol{Y},z) := \sum_{j=0}^{\delta_1} P_j(\boldsymbol{Y},z) F(\boldsymbol{Y},z)^j \in \overline{\mathbb{Q}}[\boldsymbol{Y}][\![z]\!]$$

satisfies  $E_p(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0$  for all  $k \ge k_0$ .

Proof. Set

$$\mathcal{J}(\delta_1,\delta_2) := \{P \in \overline{\mathbb{Q}}[z,\boldsymbol{Y}] \ : \ P(A_{k_0}(\alpha)\boldsymbol{\phi}(\alpha^{q^{k_0}})^{-1}\boldsymbol{Y},z) \in \mathcal{J}(\delta_1,\delta_2)\} \, .$$

The  $\overline{\mathbb{Q}}$ -vector spaces  $\mathscr{J}(\delta_1,\delta_2)$  and  $\mathscr{J}(\delta_1,\delta_2)$  have same dimension. This follows directly from the fact that the map

$$\begin{split} \overline{\mathbb{Q}}[Y,z]_{\delta_1,\delta_2} &\longrightarrow \overline{\mathbb{Q}}[Y,z]_{\delta_1,\delta_2} \\ P(Y,z) &\longmapsto P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}Y,z) \end{split}$$

is an isomorphism, the matrix  $A_{k_0}(\alpha) \phi(\alpha^{q^{k_0}})^{-1}$  being invertible. Furthermore, we have

<span id="page-8-2"></span>
$$P(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0, \qquad \forall \ P \in \mathcal{J}(\delta_1, \delta_2), \ \forall \ k \ge k_0.$$
 (12)

Indeed, if  $P \in \mathcal{J}(\delta_1, \delta_2)$ , then  $P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}Y, z) \in \mathcal{J}(\delta_1, \delta_2)$ , and Lemma 9 implies that

$$P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}\phi(z)A_k(z),z^{q^k})=0, \quad \forall k \ge 0.$$

For  $k \ge k_0$ , replacing k by  $k - k_0$  in the previous equality, we obtain that

$$P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}\phi(z)A_{k-k_0}(z),z^{q^{k-k_0}})=0.$$

By (10), we thus have  $P(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0$ .

Let p be as in the lemma and let us consider the three  $\overline{\mathbb{Q}}$ -linear maps:

$$\begin{cases} \left( \mathscr{I}^{\perp}(\delta_{1}, \delta_{2}) \right)^{\delta_{1}+1} \\ \left( P_{0}(\boldsymbol{Y}, z), \dots, P_{\delta_{1}}(\boldsymbol{Y}, z) \right) \\ \downarrow \\ \left\{ \overline{\mathbb{Q}}[\boldsymbol{Y}]_{2\delta_{1}} [\![z]\!] \\ E(\boldsymbol{Y}, z) := \sum_{j=0}^{\delta_{1}} P_{j}(\boldsymbol{Y}, z) F(\boldsymbol{Y}, z)^{j} \\ \downarrow \\ \left\{ \overline{\mathbb{Q}}[\boldsymbol{Y}, z]_{2\delta_{1}, p-1} \\ E_{p}(\boldsymbol{Y}, z) \\ \downarrow \\ \left\{ \overline{\mathbb{Q}}[\boldsymbol{Y}, z]_{2\delta_{1}, p-1} / \mathscr{J}(2\delta_{1}, p-1) \\ E_{p}(\boldsymbol{Y}, z) \bmod \mathscr{J}(2\delta_{1}, p-1) \right\} \end{cases}$$

Note that these maps are well-defined. By Lemma 4, the dimension of the  $\overline{\mathbb{Q}}$ -vector space  $\mathscr{I}^{\perp}(\delta_1,\delta_2)$  is at least equal to  $\frac{c_1(\delta_1)}{2}\delta_2$ , assuming that  $\delta_2$  is large enough. It follows that

<span id="page-9-0"></span>
$$\dim_{\overline{\mathbb{Q}}} \left( \left( \mathscr{I}^{\perp}(\delta_1, \delta_2) \right)^{\delta_1 + 1} \right) \ge \frac{c_1(\delta_1)}{2} (\delta_1 + 1) \delta_2. \tag{13}$$

For every pair of non-negative integers (u, v), set

$$\overline{\mathcal{J}}(u,v) := \overline{\mathbb{Q}}[Y,z]_{u,v}/\mathcal{J}(u,v).$$

Since  $\mathcal{J}(\delta_1, \delta_2)$  and  $\mathcal{J}(\delta_1, \delta_2)$  have same dimension, Lemma 5 implies that

$$\dim_{\overline{\mathbb{Q}}} \overline{\mathcal{J}}(2\delta_1, p-1) \le 2^{m^2} \dim_{\overline{\mathbb{Q}}} \overline{\mathcal{J}}(\delta_1, p-1).$$

Now, if  $\delta_2$  is sufficiently large, Lemma 4 ensures that

$$\dim_{\overline{\mathbb{Q}}} \overline{\mathscr{J}}(\delta_1, p-1) \leq 2c_1(\delta_1)p.$$

On the other hand, the choice of *p* ensures that

$$2^{m^2} (2c_1(\delta_1)p) < \frac{c_1(\delta_1)}{2} (\delta_1 + 1)\delta_2$$

and (13) implies that

$$\dim_{\overline{\mathbb{Q}}}\left(\left(\mathcal{I}^{\perp}(\delta_1,\delta_2)\right)^{\delta_1+1}\right) > \dim_{\overline{\mathbb{Q}}}\left(\overline{\mathbb{Q}}[Y,z]_{2\delta_1,p-1}/\mathcal{J}(2\delta_1,p-1)\right).$$

Hence the  $\overline{\mathbb{Q}}$ -linear map defined by

$$(P_0(\boldsymbol{Y},z),\dots,P_{\delta_1}(\boldsymbol{Y},z))\longmapsto E_p(\boldsymbol{Y},z)\mod\mathcal{J}(2\delta_1,p-1)$$

has a non-trivial kernel. We deduce the existence of polynomials  $P_0, \ldots, P_{\delta_1}$  in  $\mathscr{I}^{\perp}(\delta_1, \delta_2)$ , not all zero, such that  $E_p \in \mathscr{J}(2\delta_1, p-1)$ . By (12), we obtain that  $E_p(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0$  for all  $k \geq k_0$ . This ends the proof.

Let  $E \in \overline{\mathbb{Q}}[Y][z]$  be a formal power series satisfying the properties of Lemma 14 and let  $v_0$  be the smallest index such that the polynomial  $P_{v_0}$  is non-zero. Then the formal power series

$$\mathfrak{E}(\boldsymbol{Y},z) := \sum_{j \geq v_0} P_j(\boldsymbol{Y},z) F(\boldsymbol{Y},z)^{j-v_0} \in \overline{\mathbb{Q}}[\boldsymbol{Y}][\![z]\!]$$

is the auxiliary function that we were looking for. Note that we have

<span id="page-9-1"></span>
$$\mathfrak{E}(\mathbf{Y}, z)F(\mathbf{Y}, z)^{\nu_0} = E(\mathbf{Y}, z). \tag{14}$$

**Warning.** The function  $\mathfrak{E}(\Theta_k(z), z^{q^{k-k_0}})$  can be thought of as a simultaneous Padé approximant of type I for the first  $\delta_1$ th powers of  $F(\Theta_k(z), z^{q^{k-k_0}})$ . However, we have to be careful:  $F(\Theta_k(z), z^{q^{k-k_0}})$  it is not necessarily a power series in z. It is a linear combination of  $f_1(z^{q^{k-k_0}}), \ldots, f_m(z^{q^{k-k_0}})$  whose coefficients are only known to be algebraic over  $\overline{\mathbb{Q}}(z)$ . We only know that  $F(\Theta_k(z), z^{q^{k-k_0}})$  is analytic in some neighborhood of the point  $\xi$ .

<span id="page-10-0"></span>**Step (UB).** The aim of this step is to prove that there exists a real number  $c_2 > 0$  such that

<span id="page-10-4"></span><span id="page-10-1"></span>
$$|\mathfrak{E}(A_k(\alpha), \alpha^{q^k})| \le e^{-c_2 q^k \delta_1 \delta_2}, \qquad \forall \ k \gg \delta_2 \gg \delta_1. \tag{15}$$

According to Remark 12, the functions  $\mathfrak{E}(\Theta_k(z), z^{q^{k-k_0}})$ ,  $F(\Theta_{k_0}(z), z)^{\nu_0}$ , and  $E(\Theta_k(z), z^{q^{k-k_0}})$  are all analytic on the disc  $\mathcal{D}(\xi, r_k)$ . Hence they respectively have power series expansions of the form

$$\mathfrak{E}(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{+\infty} e_{\lambda, k} (z - \xi)^{\lambda}, \qquad e_{\lambda, k} \in \mathbb{C},$$
(16)

$$F(\mathbf{\Theta}_{k_0}(z), z)^{\nu_0} =: \sum_{\lambda=0}^{+\infty} a_{\lambda} (z - \xi)^{\lambda}, \qquad a_{\lambda} \in \mathbb{C},$$
(17)

$$E(\mathbf{\Theta}_{k}(z), z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{+\infty} \epsilon_{\lambda, k} (z - \xi)^{\lambda}, \qquad \epsilon_{\lambda, k} \in \mathbb{C}.$$
 (18)

We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (15).

<span id="page-10-6"></span>**Lemma 15.** Let p be defined as in Lemma 14. There exists a real number  $\gamma > 0$  that does not depend on the integers  $\delta_1, \delta_2, \lambda$ , and k, and such that

<span id="page-10-5"></span><span id="page-10-2"></span>
$$|\epsilon_{\lambda,k}| \le e^{-\gamma q^k p}, \quad \forall k \gg \delta_2 \gg \delta_1, \lambda.$$

Using (7), we get that

$$F(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = F(\mathbf{\Theta}_{k_0}(z), z), \quad \forall k \ge k_0.$$

By (14), we thus have

<span id="page-10-3"></span>
$$\mathfrak{E}(\mathbf{\Theta}_{k}(z), z^{q^{k-k_0}}) F(\mathbf{\Theta}_{k_0}(z), z)^{\nu_0} = E(\mathbf{\Theta}_{k}(z), z^{q^{k-k_0}}), \tag{19}$$

for all  $k \ge k_0$  and all  $z \in \mathcal{D}(\xi, r_k)$ . We use now our assumption that  $F(\Theta_{k_0}(z), z)$  is non-zero (see (11)). There thus exists at least one non-zero coefficient  $a_{\lambda}$  in (17). Let us consider the least integer  $\lambda_0$  such that  $a_{\lambda_0} \ne 0$ . Identifying the coefficients of  $(z - \xi)^{\lambda_0}$  in the power series expansion of both sides of (19) with the help of (16), (17), and (18), we obtain that

<span id="page-10-7"></span>
$$e_{0,k}a_{\lambda_0} = \epsilon_{\lambda_0,k}, \ \forall \ k \ge k_0.$$
 (20)

Since  $\Theta_k(\xi) = A_k(\alpha)$  (see (10)) and  $a_{\lambda_0}$  depends only on  $\delta_1$  but not on k, we infer from Lemma 15, Equality (20), and the definition of p (see Lemma 14), the existence of a real number  $c_2 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ , and k, such that

$$\begin{split} \left| \mathfrak{E}(A_k(\alpha), \alpha^{q^k}) \right| &= \left| \mathfrak{E}(\mathbf{\Theta}_k(\xi), \xi^{q^{k-k_0}}) \right| \\ &= |e_{0,k}| \\ &= |\epsilon_{\lambda_0, k}| / |a_{\lambda_0}| \\ &\leq e^{-c_2 q^k \delta_1 \delta_2}, \qquad \forall \ k \gg \delta_2 \gg \delta_1. \end{split}$$

This proves the upper bound (15), as wanted.

Now, it remains to prove Lemma 15.

#### Proof of Lemma 15. Set

$$G(\mathbf{Y}, z) := E(\mathbf{Y}, z) - E_{p}(\mathbf{Y}, z) \in \overline{\mathbb{Q}}\{z\}[\mathbf{Y}],$$

where p is defined as in Lemma 14. By Lemma 14, we have

<span id="page-11-7"></span>
$$G(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = E(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}), \quad \forall \ k \ge k_0.$$
 (21)

Let  $v_1,...,v_s$  denote an enumeration of all the  $m \times m$  matrices with coefficients in the set  $\{0,1,...,2\delta_1\}$ . There exists a unique decomposition of the form

$$G(\mathbf{Y},z) =: \sum_{i=1}^{s} \sum_{\lambda=n}^{\infty} g_{\lambda,i} z^{\lambda} \mathbf{Y}^{\mathbf{v}_{i}},$$

where  $g_{\lambda,i} \in \overline{\mathbb{Q}}$ . For every  $i, 1 \le i \le s$ , we define the formal power series

$$G_i(z) := \sum_{\lambda=p}^{\infty} g_{\lambda,i} z^{\lambda} \in \overline{\mathbb{Q}}[\![z]\!].$$

By definition of F(Y, z), these series belong to  $\overline{\mathbb{Q}}[z, f(z)]$ . In particular, they are analytic on some disc  $\mathcal{D}(0, r)$  with  $r > r_1$  (where  $r_1$  is defined at the beginning of Section 2.3.2). From the Cauchy–Hadamard inequality, there exists a positive real number  $\gamma_1(\delta_1, \delta_2)$  such that

<span id="page-11-0"></span>
$$|g_{\lambda,i}| \le \gamma_1(\delta_1, \delta_2) r_1^{-\lambda}, \quad \forall \ \lambda \ge 0.$$
 (22)

For every  $k \ge k_0$ ,  $G_i(z^{q^{k-k_0}})$  can thus be written as

<span id="page-11-1"></span>
$$G_i(z^{q^{k-k_0}}) =: \sum_{\lambda=q^{k-k_0}p}^{\infty} g_{\lambda,i,k} z^{\lambda}, \qquad (23)$$

with  $g_{\lambda,i,k} \in \overline{\mathbb{Q}}$ . Furthermore, this power series is absolutely convergent on the disc  $\mathcal{D}(0,r_1)$ . Since  $r_1 \leq 1$ , we deduce from (22) that

<span id="page-11-3"></span>
$$|g_{\lambda,i,k}| \le \gamma_1(\delta_1, \delta_2) r_1^{-\lambda q^{k_0 - k}} \le \gamma_1(\delta_1, \delta_2) r_1^{-\lambda},$$
 (24)

for all  $\lambda \ge 0$ ,  $i \in \{1, ..., s\}$ , and  $k \ge k_0$ . On the other hand, every function  $G_i(z^{q^{k-k_0}})$ ,  $1 \le i \le s$ ,  $k \ge k_0$ , is analytic on the disc  $\mathcal{D}(\xi, r_k)$ . Thus, we can write

<span id="page-11-2"></span>
$$G_i(z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{\infty} h_{\lambda,i,k}(z-\xi)^{\lambda}, \tag{25}$$

where  $h_{\lambda,i,k} \in \mathbb{C}$ . Since by assumption  $\mathcal{D}(\xi, r_k) \subset \mathcal{D}(0, r_1)$ , the two power series expansions (23) and (25) match on  $\mathcal{D}(\xi, r_k)$ . Using the equality

<span id="page-11-6"></span>
$$z^{\gamma} = ((z - \xi) + \xi)^{\gamma} = \sum_{\lambda=0}^{\gamma} {\gamma \choose \lambda} \xi^{\gamma-\lambda} (z - \xi)^{\lambda}$$
 (26)

and identifying, for every  $\lambda \ge 0$ , the coefficients of  $(z-\xi)^{\lambda}$  in (23) and (25), we deduce that

<span id="page-11-4"></span>
$$h_{\lambda,i,k} = \sum_{\substack{\gamma \ge q^{k-k_0} \\ \gamma \ge \lambda}} {\gamma \choose \lambda} g_{\gamma,i,k} \xi^{\gamma-\lambda} . \tag{27}$$

For  $\gamma \geq \lambda$ , one has

<span id="page-11-5"></span>
$$\binom{\gamma}{\lambda} = \frac{\gamma!}{(\gamma - \lambda)! \lambda!} \le \gamma^{\lambda} .$$
 (28)

Given  $\lambda \ge 0$ , we have that  $\lambda < q^{k-k_0}p$  as soon as k is large enough, and since  $|\xi| < r_1$ , we infer from (24), (27) and (28) the existence of a real number  $\gamma_2 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ ,  $\lambda$ , and k, such that

<span id="page-11-8"></span>
$$|h_{\lambda,i,k}| \le e^{-\gamma_2 q^k p}, \quad \forall k \gg \delta_1, \delta_2, \lambda.$$
 (29)

Now, we proceed to bound the absolute value of the coefficients of the power series expansion in  $z - \xi$  of  $\Theta_k(z)^{\mathbf{v}_i}$ ,  $1 \le i \le s$ . Given a power series  $Q(z) \in \overline{\mathbb{Q}}\{z\}$  and  $k \ge 0$ , we write

$$Q(z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{\infty} q_{\lambda,k} (z-\xi)^{\lambda}.$$

For all k large enough,  $\xi^{q^{k-k_0}}$  belongs to the domain of analyticity of Q(z). Using again (26) and (28) we obtain that, for every  $\lambda \geq 0$ ,  $|q_{\lambda,k}| = \mathcal{O}(1)$  as k tends to infinity, where the underlying constant in the  $\mathcal{O}$  notation depends both on Q(z) and  $\lambda$ . Fix some  $\lambda \geq 0$ . Let  $v \geq 0$  be an integer such that the entries of  $z^v A(z)$  have no poles at 0. The entries of  $z^v A(z)$  are convergent power series at 0, and the points  $\xi^{q^{k-k_0}}$  belong to their domain of analyticity for k large enough. Then, the coefficients of  $(z-\xi)^{\lambda}$  in the power series expansion in  $z-\xi$  of each of the entries of  $z^{vq^{k-k_0}}A(z^{q^{k-k_0}})$  belong to  $\mathcal{O}(1)$  as k tends to infinity. Using (26), we write

$$\begin{split} z^{-vq^{k-k_0}} &= \xi^{-vq^{k-k_0}} \left(1 + \sum_{\lambda=1}^{vq^{k-k_0}} \binom{vq^{k-k_0}}{\lambda} \xi^{-\lambda} (z - \xi)^{\lambda} \right)^{-1} \\ &= \xi^{-vq^{k-k_0}} \\ &\quad + \sum_{\lambda=1}^{\infty} \left( \xi^{-vq^{k-k_0}} \sum_{t=1}^{\lambda} \sum_{\lambda_1 + \dots + \lambda_t = \lambda} \prod_{i=1}^t \binom{vq^{k-k_0}}{\lambda_i} \xi^{-\lambda_i} \right) (z - \xi)^{\lambda} \\ &=: \sum_{\lambda=0}^{\infty} r_{\lambda,k} (z - \xi)^{\lambda} \,. \end{split}$$

Using (28), we deduce the existence of a real number  $\gamma_3 > 0$  which does not depend on k and such that  $|r_{\lambda,k}| = \mathcal{O}(e^{\gamma_3 q^k})$  as k tends to infinity. It follows that the absolute value of the coefficient of  $(z-\xi)^{\lambda}$ , in the power series expansion in  $z-\xi$  of each of the entries of  $A(z^{q^{k-k_0}})$ , belongs to  $\mathcal{O}(e^{\gamma_3 q^k})$  as k tends to infinity, where the underlying constant in the  $\mathcal{O}$  notation depends on  $\lambda$  but not on  $\delta_1$ ,  $\delta_2$ , and k.

By Remark 12, the monomial  $\Theta_k(z)^{\mathbf{v}_i}$  is analytic on  $\mathcal{D}(\xi, r_k)$  for every  $i, 1 \le i \le s$ , and every  $k \ge k_0$ . Thus, we can write

<span id="page-12-0"></span>
$$\mathbf{\Theta}_{k}(z)^{\mathbf{v}_{i}} =: \sum_{\lambda=0}^{+\infty} \theta_{\lambda,i,k} (z - \xi)^{\lambda}, \tag{30}$$

where  $\theta_{\lambda,i,k} \in \mathbb{C}$ . Using the recurrence relation

$$\mathbf{\Theta}_{k+1}(z) = \mathbf{\Theta}_k(z) A(z^{q^{k-k_0}}),$$

we obtain the existence of a real number  $\gamma_4(\lambda) > 0$  that does not depend on i,  $\delta_1$ ,  $\delta_2$ , and k, such that the absolute value of the coefficient of  $(z - \xi)^{\lambda}$  in each of the entries of  $\Theta_k(z)$  is at most  $e^{\gamma_4(\lambda)q^k}$ . Since  $|\mathbf{v}_i| \le 2m^2\delta_1$  for each i, there exists a real number  $\gamma_5(\lambda) > 0$  that does not depend on i,  $\delta_1$ ,  $\delta_2$ , and k, such that

<span id="page-12-2"></span>
$$|\theta_{\lambda,i,k}| < e^{\gamma_5(\lambda)\delta_1 q^k}, \qquad \forall i, 1 \le i \le s, \forall k \ge k_0.$$
(31)

From (18), (21), (25), and (30), we deduce that

<span id="page-12-1"></span>
$$\sum_{i=1}^{s} \left( \sum_{\lambda=0}^{+\infty} h_{\lambda,i,k} (z - \xi)^{\lambda} \right) \left( \sum_{\lambda=0}^{+\infty} \theta_{\lambda,i,k} (z - \xi)^{\lambda} \right) = \sum_{\lambda=0}^{+\infty} \epsilon_{\lambda,k} (z - \xi)^{\lambda}. \tag{32}$$

Finally, identifying the coefficients of  $(z-\xi)^{\lambda}$  in both sides of (32), we have

$$\epsilon_{\lambda,k} = \sum_{i=1}^{s} \sum_{\gamma=0}^{\lambda} h_{\gamma,i,k} \theta_{\lambda-\gamma,i,k}.$$

<span id="page-13-3"></span>

Note that  $p \gg \delta_1$  when  $\delta_2 \gg \delta_1$ . Inequalities (29) and (31) imply the existence of a real number  $\gamma_6 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ ,  $\lambda$ , and k, and such that

$$|\epsilon_{\lambda,k}| \le e^{-\gamma_6 q^k p}, \quad \forall k \gg \delta_2 \gg \delta_1, \lambda.$$

Setting  $\gamma := \gamma_6$ , this ends the proof.

<span id="page-13-0"></span>Step (NV). Let us first recall that by (8) we have

$$F(A_k(\alpha), \alpha^{q^k}) = 0, \quad \forall k \ge 0.$$

By construction of our auxiliary function, we deduce that

$$\mathfrak{E}(A_k(\alpha), \alpha^{q^k}) = P_{\nu_0}(A_k(\alpha), \alpha^{q^k}).$$

Furthermore, since this construction ensures that  $P_{v_0} \notin \mathcal{I}$ , there exists an infinite set of positive integers  $\mathscr{E}$  such that

$$P_{\nu_0}(A_k(\alpha), \alpha^{q^k}) \neq 0, \quad \forall k \in \mathscr{E}.$$

Without any loss of generality, we assume that  $k \ge k_0$  for all  $k \in \mathcal{E}$ .

<span id="page-13-1"></span>**Step (LB).** Given an algebraic number  $\beta$ , we let  $h(\beta)$  denote the absolute logarithmic Weil height of  $\beta$  (see [26, Chapter 3] for a definition). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the logarithmic Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers  $\beta$  and  $\gamma$ , one has (see [26, Property 3.3]):

$$h(\beta + \gamma) \le h(\beta) + h(\gamma) + \log 2$$

$$h(\beta \gamma) \le h(\beta) + h(\gamma)$$

$$h(\beta^{n}) = |n|h(\beta), \quad \beta \ne 0, \ n \in \mathbb{Z}.$$
(33)

Let  $P := \sum_{k \in K} a_k X^k \in \overline{\mathbb{Q}}[X_1, \dots, X_n]$ , and  $\beta_1, \dots, \beta_n \in \overline{\mathbb{Q}}$ , we deduce from [26, Lemma 3.7] that

<span id="page-13-4"></span>
$$h(P(\beta_1, \dots, \beta_n)) \le \sum_{i=1}^n \log(1 + \deg_{X_i}(P)) + \sum_{i=1}^n (\deg_{X_i}(P)) h(\beta_i) + \sum_{k \in K} h(a_k).$$
 (34)

Given a number field **k**, we have the fundamental *Liouville inequality* (see [26, p. 82]):

<span id="page-13-2"></span>
$$\log|\beta| \ge -[\mathbf{k}: \mathbb{O}]h(\beta), \qquad \forall \beta \ne 0 \in \mathbf{k}. \tag{35}$$

We are going to use (35) to find a lower bound for  $|\mathfrak{E}(A_k(\alpha),\alpha^{q^k})|$ . A simple computation by induction on k shows that the height of each entry of  $A_k(\alpha)$  is at most  $\gamma q^k$  for some  $\gamma>0$  that does not depend on k (see [4, Section A.2] for more details). The polynomial  $P_{v_0}(Y,z)$  has degree at most  $\delta_1$  in each indeterminate  $y_{i,j}$  and degree at most  $\delta_2$  in z. Furthermore, its coefficients are algebraic numbers which only depend on the parameters  $\delta_1$  and  $\delta_2$ . Using (33) and (34), we obtain that the height of the algebraic number  $P_{v_0}(A_k(\alpha),\alpha^{q^k})$  is at most  $cq^k\delta_2$  for some constant c that does not depend on  $\delta_1,\delta_2$ , and k, assuming that  $k\gg\delta_2\geq\delta_1$ . Since these algebraic numbers belong to a fixed number field, Liouville's inequality ensures the existence of  $c_3>0$  that does not depend on  $\delta_1,\delta_2$ , and k, and such that

<span id="page-13-5"></span>
$$|\mathfrak{E}(A_k(\alpha), \alpha^{q^k})| = |P_{\nu_0}(A_k(\alpha), \alpha^{q^k})| \ge e^{-c_3 q^k \delta_2}, \qquad \forall \ k \in \mathcal{E}, \ k \gg \delta_2 \ge \delta_1.$$
 (36)

We are now ready to end the proof of our key lemma.

**Proof of Lemma 13.** By Inequalities (15) and (36), we obtain that

$$e^{-c_3q^k\delta_2} \leq |\mathfrak{E}(A_k(\alpha),\alpha^{q^k})| \leq e^{-c_2q^k\delta_1\delta_2}, \qquad \forall \ k \in \mathcal{E}, \ k \gg \delta_2 \gg \delta_1.$$

We deduce that

$$c_3 \ge c_2 \delta_1$$
.

Since  $c_2$  and  $c_3$  are positive numbers which do not depend on  $\delta_1$ , this provides a contradiction, as soon as  $\delta_1$  is large enough.

# 2.4. End of the proof of Theorem 3

The entries of  $\phi(z)$  being algebraic over  $\overline{\mathbb{Q}}(z)$ , they generate a finite extension of  $\overline{\mathbb{Q}}(z)$ . Let  $\mathbf{k} \subset \mathbb{A}$  denote this extension and let  $\gamma \geq 1$  be the degree of  $\mathbf{k}$ . We recall that  $\mathbb{A}$  is the algebraic closure of  $\overline{\mathbb{Q}}(z)$  in the field of Puiseux series. Choosing a primitive element  $\varphi(z)$  in  $\mathbf{k}$ , we obtain a decomposition of the form

$$\boldsymbol{\phi}(z) =: \sum_{j=0}^{\gamma-1} \boldsymbol{\phi}_j(z) \varphi(z)^j, \tag{37}$$

where the matrices  $\phi_j(z)$ ,  $0 \le j \le \gamma - 1$ , have coefficients in  $\overline{\mathbb{Q}}(z)$ . Let  $d(z) \in \overline{\mathbb{Q}}[z]$  denote a common denominator of the entries of the matrices  $\phi_j(z)$ . Without any loss of generality, we can assume that in (9) the integer  $k_0$  has been chosen large enough so that  $\varphi(z)$  is analytic at  $\xi = \alpha^{q^{k_0}}$  and  $d(\alpha^{q^{k_0}}) \ne 0$ . Let q(z) denote the least common multiple of the denominators of the entries of the matrix  $A_{k_0}^{-1}(z)$ . Since  $\alpha$  is assumed to be regular with respect to the Mahler system (1), we have that  $q(\alpha) \ne 0$ .

By Lemma 13, we know that  $F(\mathbf{\Theta}_{k_0}(z), z) = 0$ , and substituting  $z^{q^{k_0}}$  for z, we obtain that  $F(\mathbf{\Theta}_{k_0}(z^{q^{k_0}}), z^{q^{k_0}}) = 0$ . The function F(Y, z) being linear in Y, we deduce that

$$F\left(\frac{d(z^{q^{k_0}})q(z)}{d(\alpha^{q^{k_0}})q(\alpha)}\mathbf{\Theta}_{k_0}(z^{q^{k_0}}), z^{q^{k_0}}\right) = 0.$$

Writing  $\Theta_{k_0}(z^{q^{k_0}}) = \Theta_{k_0}(z^{q^{k_0}}) A_{k_0}(z)^{-1} A_{k_0}(z)$  and using (7), we get that

<span id="page-14-0"></span>
$$F\left(\frac{d(z^{q^{k_0}})q(z)}{d(\alpha^{q^{k_0}})q(\alpha)}\mathbf{\Theta}_{k_0}(z^{q^{k_0}})A_{k_0}(z)^{-1},z\right) = 0.$$
(38)

Now, let us consider the linear form in  $X_1, ..., X_n$  defined by:

$$Q(z, \mathbf{X}) := \tau \left( \frac{d(z^{q^{k_0}}) q(z)}{d(\alpha^{q^{k_0}}) q(\alpha)} \mathbf{\Theta}_{k_0}(z^{q^{k_0}}) A_{k_0}(z)^{-1} \right) \mathbf{X}.$$

Thus, the coefficient of each  $X_i$  in  $Q(z, \mathbf{X})$  belongs to  $\overline{\mathbb{Q}}[z, \varphi(z^{q^{k_0}})]$ . Since  $\varphi(z^{q^{k_0}})$  is analytic at  $\alpha$ , the coefficients of  $Q(z, \mathbf{X})$  are analytic at  $\alpha$ . Moreover, since  $\mathbf{\Theta}_{k_0}(\alpha^{q^{k_0}}) = \mathbf{\Theta}_{k_0}(\xi) = A_{k_0}(\alpha)$ , we deduce that

$$Q(\alpha, \mathbf{X}) = \boldsymbol{\tau} \mathbf{X} = L(\mathbf{X}).$$

Finally, it follows from (38) that

$$Q(z, \boldsymbol{f}(z)) = 0.$$

There is only one point left to address: we have lifted the linear relation between  $f_1(\alpha),\ldots,f_m(\alpha)$  into a linear relation between  $f_1(z),\ldots,f_m(z)$ , but this relation is over  $\overline{\mathbb{Q}}[z,\varphi(z^{q^{k_0}})]$ . Since the field  $\overline{\mathbb{Q}}(z,f(z))$  is a regular extension of  $\overline{\mathbb{Q}}(z)$  (see [1, Lemme 3.2]), we have that  $\overline{\mathbb{Q}}(z)(f(z))$  and  $\mathbb{A}$  are linearly disjoint over  $\overline{\mathbb{Q}}(z)$  (see [14, Chapter VIII]). Let  $\delta$  denote the degree of  $\varphi(z^{q^{k_0}})$  over  $\overline{\mathbb{Q}}(z)$ , so that the functions  $\varphi(z^{q^{k_0}})^j$ ,  $0 \le j \le \delta - 1$ , are linearly independent over  $\overline{\mathbb{Q}}(z)$ . Since  $\overline{\mathbb{Q}}(z)(f(z))$  and  $\mathbb{A}$  are linearly disjoint over  $\overline{\mathbb{Q}}(z)$ , these functions remain linearly independent over  $\overline{\mathbb{Q}}(z)(f(z))$ . Thus, splitting the linear form Q as

$$Q =: \sum_{j=0}^{\delta-1} Q_j(z, \boldsymbol{X}) \varphi(z^{q^{k_0}})^j,$$

where  $Q_i(z, X) \in \overline{\mathbb{Q}}[z, X]$  are linear forms, we deduce that

$$Q_j(z, \boldsymbol{f}(z)) = 0, \quad \forall j, 0 \le j \le \delta - 1.$$

Finally, setting

$$\overline{L}(z, X) := \sum_{i=0}^{\delta-1} Q_j(z, X) \varphi(\alpha^{q^{k_0}})^j \in \overline{\mathbb{Q}}[z, X],$$

we obtain that  $\bar{L}(z, f(z)) = 0$  and  $\bar{L}(\alpha, X) = L(X)$ , as wanted. This ends the proof of Theorem 3.  $\Box$ 

# 3. From linear to algebraic relations

In this section, we deduce Theorem 2 from Theorem 3. The key observation is that, given  $M_q$ -functions  $f_1(z), \ldots, f_m(z)$  related by a Mahler system, the monomials of a given degree in  $f_1(z), \ldots, f_m(z)$  are also related by a Mahler system with no additional singularities.

Let us first recall some notation. Let  $A = (a_{i,j})$  and B be matrices with entries in a given commutative ring, with dimension, respectively, (m, n) and (p, q). The Kronecker product of A and B is the matrix  $A \otimes B$ , of size (mp, nq) with block decomposition

$$A \otimes B := \begin{pmatrix} a_{1,1}B & \cdots & a_{1,n}B \\ \vdots & \ddots & \vdots \\ a_{m,1}B & \cdots & a_{m,n}B \end{pmatrix}.$$

If  $d \ge 1$  is an integer, we also set

$$A^{\otimes d} := \underbrace{A \otimes \cdots \otimes A}_{d \text{ times}}.$$

We will use only basic facts about the Kronecker product that can be found in [12] and are also reproved in [4, Section A.3].

**Proof of Theorem 2.** Let d denote the total degree of P and  $\lambda_1, ..., \lambda_t$  be an enumeration of the set  $\{\lambda \in (\mathbb{Z}_{\geq 0})^m : |\lambda| = d\}$ . Then, we have

$$P =: \sum_{j=1}^t p_j X^{\lambda_j},$$

where  $p_j \in \overline{\mathbb{Q}}$  and  $X := (X_1, \ldots, X_m)$ . Set  $f(z) := (f_1(z), \ldots, f_m(z))^{\top}$ . The entries of the vector  $f(z)^{\otimes d}$  are precisely the monomials of degree d in  $f_1(z), \ldots, f_m(z)$ , with some of them appearing several times (for example, the product  $f_1(z) f_2(z)$  appears twice in  $f(z)^{\otimes 2}$ ). Using [12, Lemma 4.2.10] and a straightforward induction on d, we obtain that

<span id="page-15-0"></span>
$$\mathbf{f}(z)^{\otimes d} = A(z)^{\otimes d} \mathbf{f}(z^q)^{\otimes d}. \tag{39}$$

Since  $\alpha$  is a regular point with respect to the system (1) the matrix A(z) is well-defined and invertible at  $\alpha^{q^k}$  for all integers  $k \geq 0$ . The entries of the matrix  $A(z)^{\otimes d}$  being products of the entries of A(z), the matrix  $A(z)^{\otimes d}$  is well-defined at  $\alpha^{q^k}$  for all integers  $k \geq 0$ . Furthermore, since  $\det A(\alpha^{q^k}) \neq 0$  we have  $\det A(\alpha^{q^k})^{\otimes d} \neq 0$  (see [12, Corollary 4.2.11]), for all integers  $k \geq 0$ . Hence  $\alpha$  is a regular point with respect to the system (39).

For each  $j, 1 \le j \le t$ , let  $\mathscr{I}_j \subset \{1, \ldots, m^d\}$  denote the set of integers i for which the ith entry of  $X^{\otimes d}$  is  $X^{\lambda_j}$ . For each j, we pick an integer  $i_j$  in  $\mathscr{I}_j$ . Let  $Y_1, \ldots, Y_{m^d}$  be a family of indeterminates and let us consider the linear form L defined by

$$L(Y_1,...,Y_{m^d}) := \sum_{j=1}^t p_j Y_{i_j}.$$

We also let  $g_1, ..., g_{m^d}$  denote the entries of  $f(z)^{\otimes d}$ . By construction  $g_i(z) = f(z)^{\lambda_j}$  when  $i \in \mathcal{I}_j$ . Thus,

$$L(g_1(\alpha),...,g_{m^d}(\alpha)) = \sum_{j=1}^t p_j g_{i_j}(\alpha) = P(f_1(\alpha),...,f_m(\alpha)) = 0.$$

By Theorem 3, there exists  $\overline{L}\in\overline{\mathbb{Q}}[z,Y_1,\ldots,Y_{m^d}]$  linear in  $Y_1,\ldots,Y_{m^d}$ , such that

$$\overline{L}(z,g_1(z),\ldots,g_{m^d}(z))=0\quad\text{ and }\quad \overline{L}(\alpha,Y_1,\ldots,Y_{m^d})=L(Y_1,\ldots,Y_{m^d})\,.$$

Write  $\overline{L}=:\sum_{i=1}^{m^d}l_i(z)Y_i$ , where  $l_0(z),\ldots,l_{m^d}(z)\in\overline{\mathbb{Q}}[z].$  We deduce that

$$l_i(\alpha) = \begin{cases} p_j & \text{if } i = i_j \text{ for some } j, 1 \le j \le t, \\ 0 & \text{otherwise.} \end{cases}$$

Now, set

$$\overline{P}(z, X_1, \dots, X_m) := \sum_{j=1}^t \left( \sum_{i \in \mathscr{I}_j} l_i(z) \right) X^{\lambda_j}.$$

On the one hand, we have

$$\overline{P}(z, f_1(z), \dots, f_m(z)) = \sum_{j=1}^t \left( \sum_{i \in \mathscr{I}_j} l_i(z) \right) \boldsymbol{f}(z)^{\lambda_j} \\
= \sum_{i=1}^{m^d} l_i(z) g_i(z) \\
= \overline{L}(z, g_1(z), \dots, g_{m^d}(z)) = 0,$$

while, on the other hand, we have

$$\overline{P}(\alpha, \mathbf{X}) = \sum_{j=1}^t \left( \sum_{i \in \mathcal{I}_j} l_i(\alpha) \right) \mathbf{X}^{\lambda_j} = \sum_{j=1}^t p_j \mathbf{X}^{\lambda_j} = P(\mathbf{X}).$$

This ends the proof.

#### 4. Deducing Nishioka's theorem from the lifting theorem

In this section, we show how to deduce Nishioka's theorem from the lifting theorem.

**Proof of Theorem 1.** We first note that the inequality

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(f_1(\alpha),\ldots,f_m(\alpha)) \leq \operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(f_1(z),\ldots,f_m(z))$$

always holds. Hence we only have to prove that

<span id="page-16-2"></span>
$$t_{\alpha} := \operatorname{tr.deg}_{\overline{\mathbb{Q}}}(f_1(\alpha), \dots, f_m(\alpha)) \ge \operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(f_1(z), \dots, f_m(z)) =: t_z. \tag{40}$$

Let  $d \ge 0$  be an integer. We let  $\varphi_{\alpha}(d)$  denote the dimension of the  $\overline{\mathbb{Q}}$ -vector space spanned by the monomials of degree at most d in  $f_1(\alpha), \ldots, f_m(\alpha)$ . We also let  $\varphi_z(d)$  denote the dimension of the  $\overline{\mathbb{Q}}(z)$ -vector space spanned by the monomials of degree at most d in  $f_1(z), \ldots, f_m(z)$ . Note that the functions  $1, f_1(z), \ldots, f_m(z)$  are related by the Mahler system of size m+1:

<span id="page-16-0"></span>
$$\begin{pmatrix}
1 \\
f_1(z) \\
\vdots \\
f_m(z)
\end{pmatrix} = \begin{pmatrix}
1 \\
A(z)
\end{pmatrix} \begin{pmatrix}
1 \\
f_1(z^q) \\
\vdots \\
f_m(z^q)
\end{pmatrix}.$$
(41)

Furthermore, the point  $\alpha$  remains regular with respect to this new system. Applying Theorem 2 to (41), we obtain that

<span id="page-16-1"></span>
$$\varphi_{\alpha}(d) \ge \varphi_{z}(d), \quad \forall \ d \ge 0.$$
 (42)

By a result of Hilbert, *ϕα*(*d*) and *ϕ<sup>z</sup>* (*d*) are polynomials in *d* of degree respectively equal to *t<sup>α</sup>* and *t<sup>z</sup>* when *d* ≫ 1 (see, for instance, the discussion around the Hilbert–Serre theorem in [\[27,](#page-18-6) p. 232]). Thus, there exist two positive real numbers *β* and *γ* such that

$$\varphi_{\alpha}(d) \le \beta d^{t_{\alpha}} \text{ and } \varphi_{z}(d) \ge \gamma d^{t_{z}}, \quad \forall d \gg 1.$$

Using [\(42\)](#page-16-1), we deduce [\(40\)](#page-16-2) as wanted. □

**Remark 16.** In the proof of Theorem [1,](#page-2-1) we do not need the full strength of Hilbert's result. Suitable estimates for *ϕα*(*d*) and *ϕ<sup>z</sup>* (*d*) can be easily achieved by elementary means (see [\[4,](#page-17-17) Section A.4]).

**Remark 17.** At the end of our proof of Theorem [2,](#page-2-0) we used the fact that the field extension Q(*z*, *f*1(*z*),..., *fm*(*z*)) is a regular extension of Q(*z*). We stress that this argument is not needed to deduce Nishioka's theorem. Indeed, without using it, we still obtain that every Q-linear relation between *f*1(*α*),..., *fm*(*α*) can be lifted into a linear relation over the algebraic closure A of Q(*z*) between *f*1(*z*),..., *fm*(*z*). Then we could reproduce the previous argument, just replacing Q(*z*) by A. We would derive the main result since

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(f_1(z),\ldots,f_m(z)) = \operatorname{tr.deg}_{\mathbb{A}}(f_1(z),\ldots,f_m(z)),$$

A being by definition algebraic over Q(*z*).

# **References**

- <span id="page-17-1"></span>[1] B. Adamczewski, C. Faverjon, "Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques", *Proc. Lond. Math. Soc.* **115** (2017), no. 1, p. 55-90.
- <span id="page-17-4"></span>[2] ——— , "Méthode de Mahler, transcendance et relations linéaires: aspects effectifs", *J. Théor. Nombres Bordeaux* **30** (2018), no. 2, p. 557-573.
- <span id="page-17-0"></span>[3] ——— , "Mahler's method in several variables and finite automata", [https://arxiv.org/abs/2012.08283,](https://arxiv.org/abs/2012.08283) 2020.
- <span id="page-17-17"></span>[4] ——— , "A new proof of Nishioka's theorem in Mahler's method", [https://arxiv.org/abs/2210.14528,](https://arxiv.org/abs/2210.14528) 2022.
- <span id="page-17-6"></span>[5] Y. André, "Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité", *Ann. Math.* **151** (2000), no. 2, p. 705-740.
- <span id="page-17-7"></span>[6] ——— , "Séries Gevrey de type arithmétique II. Transcendance sans transcendance", *Ann. Math.* **151** (2000), no. 2, p. 741-756.
- <span id="page-17-8"></span>[7] ——— , "Solution algebras of differential equations and quasi-homogeneous varieties: a new differential Galois correspondence", *Ann. Sci. Éc. Norm. Supér.* **47** (2014), no. 2, p. 449-467.
- <span id="page-17-5"></span>[8] F. Beukers, "A refined version of the Siegel–Shidlovskii theorem", *Ann. Math.* **163** (2006), no. 1, p. 369-379.
- <span id="page-17-2"></span>[9] P. Dumas, "Récurrences mahlériennes, suites automatiques, études asymptotiques", PhD Thesis, Université Bordeaux I, Talence, 1993, [https://theses.hal.science/tel-00614660.](https://theses.hal.science/tel-00614660)
- <span id="page-17-16"></span>[10] N. I. Fel'dman, Y. V. Nesterenko, *Transcendental numbers. Number theory IV*, Encyclopaedia of Mathematical Sciences, vol. 44, Springer, 1998.
- <span id="page-17-11"></span>[11] G. Fernandes, "Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka", *Ann. Inst. Fourier* **68** (2018), no. 6, p. 2553-2580.
- <span id="page-17-19"></span>[12] R. A. Horn, C. R. Johnson, *Topics in matrix analysis*, Cambridge University Press, 1994.
- <span id="page-17-13"></span>[13] K. K. Kubota, "On the algebraic independence of holomorphic solutions of certain functional equations and their values", *Math. Ann.* **227** (1977), p. 9-50.
- <span id="page-17-18"></span>[14] S. Lang, *Algebra, 3rd revised ed*, Graduate Texts in Mathematics, vol. 211, Springer, 2002.
- <span id="page-17-14"></span>[15] J. H. Loxton, A. J. van der Poorten, "Arithmetic properties of the solutions of a class of functional equations", *J. Reine Angew. Math.* **330** (1982), p. 159-172.
- <span id="page-17-12"></span>[16] K. Mahler, "Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen", *Math. Z.* **32** (1930), p. 545-585.
- <span id="page-17-9"></span>[17] L. Nagy, T. Szamuely, "A general theory of André's solution algebras", *Ann. Inst. Fourier* **70** (2020), no. 5, p. 2003-2129.
- <span id="page-17-10"></span>[18] Y. V. Nesterenko, "Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers", *Izv. Akad. Nauk SSSR, Ser. Mat.* **41** (1977), p. 253-284.
- <span id="page-17-3"></span>[19] K. Nishioka, "New approach in Mahler's method", *J. Reine Angew. Math.* **407** (1990), p. 202-219.
- <span id="page-17-15"></span>[20] ——— , "Algebraic independence by Mahler's method and S-unit equations", *Compos. Math.* **92** (1994), no. 1, p. 87- 110.

- <span id="page-18-4"></span>[21] ——— , "Algebraic independence of Mahler functions and their values", *Tôhoku Math. J.* **48** (1996), no. 1, p. 51-70.
- <span id="page-18-3"></span>[22] P. Philippon, "Critères pour l'indépendance algébrique", *Publ. Math., Inst. Hautes Étud. Sci.* **64** (1986), p. 5-52.
- <span id="page-18-0"></span>[23] ——— , "Groupes de Galois et nombres automatiques", *J. Lond. Math. Soc.* **92** (2015), no. 3, p. 596-614.
- <span id="page-18-1"></span>[24] B. Randé, "Équations fonctionnelles de Mahler et applications aux suites *p*-régulières", PhD Thesis, Université Bordeaux I, Talence, 1992, [https://theses.hal.science/tel-01183330.](https://theses.hal.science/tel-01183330)
- <span id="page-18-2"></span>[25] A. B. Shidlovskij, *Transcendental numbers*, De Gruyter Studies in Mathematics, vol. 12, Walter de Gruyter, 1989.
- <span id="page-18-5"></span>[26] M. Waldschmidt, *Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential function in several variables*, Grundlehren der Mathematischen Wissenschaften, vol. 326, Springer, 2000.
- <span id="page-18-6"></span>[27] O. Zariski, P. Samuel, *Commutative algebra II*, Graduate Texts in Mathematics, vol. 29, Springer, 1976.