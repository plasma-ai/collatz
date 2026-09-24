# A NEW PROOF OF NISHIOKA'S THEOREM IN MAHLER'S METHOD

#### BORIS ADAMCZEWSKI AND COLIN FAVERJON

Abstract. In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka's theorem. Working with functions of several variables and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (e.g., a variant of the p-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka's theorem, as well as of the lifting theorem more recently obtained by Philippon [22] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main results obtained in [3].

### 1. Introduction

Throughout this paper, we let  $q \geq 2$  denote a fixed integer. An  $M_q$ function is a power series  $f(z) \in \overline{\mathbb{Q}}[[z]]$  satisfying a linear equation of the
form

<span id="page-0-0"></span>
$$p_0(z)f(z) + p_1(z)f(z^q) + \dots + p_m(z)f(z^{q^m}) = 0,$$

where  $p_0(z), \ldots, p_m(z) \in \overline{\mathbb{Q}}[z]$  are not all zero. In the study of  $M_q$ -functions, it is often more convenient to consider, instead of linear Mahler equations, linear systems of functional equations of the form

(1.1) 
$$\begin{pmatrix} f_1(z) \\ \vdots \\ f_m(z) \end{pmatrix} = A(z) \begin{pmatrix} f_1(z^q) \\ \vdots \\ f_m(z^q) \end{pmatrix},$$

where  $A(z) \in \mathrm{GL}_m(\overline{\mathbb{Q}}(z))$  and  $f_1(z), \ldots, f_m(z) \in \overline{\mathbb{Q}}[[z]]$ . Then, each power series  $f_i(z)$  is an  $M_q$ -function. We recall that an  $M_q$ -function is meromorphic in the open unit disc of  $\mathbb{C}$  (see, for instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [24, Théorème 4.3]. A point  $\alpha \in \mathbb{C}$  is said to be regular with respect to (1.1) if the matrix  $A(\alpha^{q^k})$  is both well-defined and invertible for all integers  $k \geq 0$ .

In this framework, the main aim of Mahler's method is to transfer results about the absence of algebraic (resp. linear) relations between the functions  $f_1(z), \ldots, f_m(z)$  over  $\overline{\mathbb{Q}}(z)$  to the absence of algebraic (resp. linear) relations over  $\overline{\mathbb{Q}}$  between their values at non-zero algebraic points lying in the

open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [\[19\]](#page-26-3) proved the following theorem, which is the analog of the Siegel-Shidlovskii theorem in the theory of Siegel E-functions (see [\[25\]](#page-26-4)). Given a field K, a field extension L of K, and elements a1, . . . , a<sup>m</sup> in L, we let tr.degK(a1, . . . , am) denote the transcendence degree over K of the field extension K(a1, . . . , am).

<span id="page-1-1"></span>Theorem 1.1 (Nishioka's theorem). Let f1(z), . . . , fm(z) be Mq-functions related by a q-Mahler system of the form [\(1.1\)](#page-0-0) and let α ∈ Q, 0 < |α| < 1, be regular with respect to this system. Then

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(f_1(\alpha),\ldots,f_m(\alpha)) = \operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(f_1(z),\ldots,f_m(z)).$$

Nishioka's theorem is undoubtedly a landmark result in Mahler's method, but it also suffers from some limitation which prevent it to cover important applications (see the discussion in Sections 1 and 2 of [\[1\]](#page-25-1) and also the results in [\[2\]](#page-25-2)). For such applications, the following refinement of Nishioka's theorem, which we called lifting theorem (or théorème de permanence in French), is needed.

<span id="page-1-0"></span>Theorem 1.2 (Lifting theorem). Let f1(z), . . . , fm(z) be Mq-functions related by a q-Mahler system of the form [\(1.1\)](#page-0-0) and let α ∈ Q, 0 < |α| < 1, be regular with respect to this system. Then for any homogenous polynomial P ∈ Q[X1, . . . , Xm] such that

$$P(f_1(\alpha),\ldots,f_m(\alpha))=0,$$

there exists a polynomial P ∈ Q[z, X1, . . . , Xm], homogeneous in X1, . . . , Xm, such that

$$\overline{P}(z, f_1(z), \dots, f_m(z)) = 0$$
 and  $\overline{P}(\alpha, X_1, \dots, X_m) = P(X_1, \dots, X_m).$ 

Again, Theorem [1.2](#page-1-0) has an analog in the theory of E-functions: the lifting theorem proved by Beukers [\[8\]](#page-26-5) using André's theory of arithmetic Gevrey series [\[5,](#page-25-3) [6\]](#page-25-4). A slightly weaker version of Theorem [1.2](#page-1-0) was first proved by Philippon [\[22\]](#page-26-0). Theorem [1.2](#page-1-0) was then deduced in [\[1\]](#page-25-1) from Philippon's lifting theorem. In [\[1,](#page-25-1) [22\]](#page-26-0), the lifting theorem is derived from Nishioka's theorem. Thanks to the work of André [\[7\]](#page-25-5), pursued by Naguy and Szamuely [\[17\]](#page-26-6), we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem [1.2](#page-1-0) from theorems of the type of Theorem [1.1.](#page-1-1)

The proof of Nishioka's theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [\[18\]](#page-26-7)). Recently, Fernandes [\[11\]](#page-26-8) observed that Nishioka's theorem can also be derived from a general algebraic independence criterion due to Philippon [\[23\]](#page-26-9). However, Philippon's criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka's theorem has the advantage that it can be quantified (see, for instance, [\[19\]](#page-26-3)), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables.

In this note, we use the approach recently introduced by the authors [3] to provide new and more elementary proofs of both Nishioka's theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13], Loxton and van der Poorten [15], and Nishioka [20, 21]. The main improvement comes from the introduction of the so-called relation matrices whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 22], we first prove the lifting theorem and then deduce Nishioka's theorem by using a classical argument, as in Shidlovskii's proof of the Siegel-Shidlovskii theorem (see [25] or [10]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler's method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3]. In order to avoid the proofs of Theorems 1.1 and 1.2 being buried in tedious computations, we occasionally just outline the main argument and provide more detail in the appendix at the end of the paper. There, we also prove some auxiliary results that can be used to make our proofs of Theorems 1.1 and 1.2 as elementary and self-contained as possible.

### 2. Lifting the linear relations

We first prove Theorem 1.2 in the particular case of linear relations.

<span id="page-2-0"></span>**Theorem 2.1.** Let  $f_1(z), \ldots, f_m(z)$  be  $M_q$ -functions related by a q-Mahler system of the form (1.1), and let  $\alpha \in \overline{\mathbb{Q}}$ ,  $0 < |\alpha| < 1$ , be regular with respect to this system. Let  $L \in \overline{\mathbb{Q}}[X_1, \ldots, X_m]$  be a linear form such that

$$L(f_1(\alpha),\ldots,f_m(\alpha))=0.$$

Then, there exists  $\overline{L} \in \overline{\mathbb{Q}}[z, X_1, \dots, X_m]$ , linear in  $X_1, \dots, X_m$ , such that  $\overline{L}(z, f_1(z), \dots, f_m(z)) = 0$  and  $\overline{L}(\alpha, X_1, \dots, X_m) = L(X_1, \dots, X_m)$ .

The proof of this theorem is dividing in three subsections. We first establish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the relation matrices. Then, we construct an auxiliary function and use it to prove a key lemma about the structure of the linear relations between  $f_1(z), \ldots, f_m(z)$ . Finally, we show how this lemma allows us to lift any linear relation over  $\overline{\mathbb{Q}}$  between  $f_1(\alpha), \ldots, f_m(\alpha)$  into a linear relation over  $\overline{\mathbb{Q}}(z)$  between  $f_1(z), \ldots, f_m(z)$ . Throughout this section, we keep the notation of Theorem 2.1.

2.1. **Notation.** Let d be a positive integer and R be a commutative ring. Given an indeterminate x, we let R[[x]] denote the ring of formal power series with coefficients in R. If  $R \subset \mathbb{C}$ , we let  $R\{x\}$  denote the ring of convergent power series with coefficients in R, that is those elements of R[[x]] that are analytic in some neighborhood of the origin. Given a d-tuple of non-negative integers  $\mathbf{k} = (k_1, \ldots, k_d)$ , we set  $|\mathbf{k}| := k_1 + \cdots + k_d$ . If  $X_1, \ldots, X_d$  are indeterminates, we set  $\mathbf{X}^{\mathbf{k}} := X_1^{k_1} \cdots X_d^{k_d}$ . The total degree of a polynomial in  $R[X_1, \ldots, X_d]$  is defined by

$$\deg\left(\sum_{\boldsymbol{k}\in K}a_{\boldsymbol{k}}\boldsymbol{X}^{\boldsymbol{k}}\right):=\max\{|\boldsymbol{k}|:\boldsymbol{k}\in K\,,\,a_{\boldsymbol{k}}\neq0\}\,.$$

Given an m × n matrix M := (mi,j ) with coefficients in R and an m × n matrix µ = (µi,j ) with nonnegative integer coefficients, we set

$$M^{\boldsymbol{\mu}} := \prod_{\substack{1 \leq i \leq m \\ 1 \leq j \leq n}} m_{i,j}^{\mu_{i,j}} .$$

We use the standard Landau notation O. We also use the notation ≫ as follows. Writing that some property holds true for all integers λ ≫ 1 means that the corresponding property holds true for all λ large enough; writing that some property holds true for all integers λ<sup>1</sup> ≫ λ2, λ<sup>3</sup> means that the corresponding property holds true for all λ<sup>1</sup> that is sufficiently large w.r.t. λ<sup>2</sup> and λ3; writing that some property holds true for all integers λ<sup>1</sup> ≫ λ<sup>2</sup> ≫ λ<sup>3</sup> means that the corresponding property holds true for all λ<sup>1</sup> that is sufficiently large w.r.t. λ2, assuming that λ<sup>2</sup> is itself sufficiently large w.r.t. λ3.

# 2.2. Relation matrices. To shorten the notation, we set

$$\mathbf{f}(z) := (f_1(z), \dots, f_m(z))^{\top}.$$

For every integer k ≥ 0, we set

<span id="page-3-0"></span>
$$A_k(z) := A(z)A(z^q)\cdots A(z^{q^{k-1}}),$$

so that A0(z) = Im, the identity matrix of size m, A1(z) = A(z), and

(2.1) 
$$f(z) = A_k(z)f(z^{q^k}), \qquad \forall k \ge 0.$$

Let Y := (yi,j )1≤i,j≤<sup>m</sup> denote a matrix of indeterminates. Given a field K and a non-negative integer δ1, we let K[Y ]δ<sup>1</sup> denote the set of polynomials of degree at most δ<sup>1</sup> in each indeterminate yi,j . Given two non-negative integers δ<sup>1</sup> and δ2, we let K[Y , z]δ1,δ<sup>2</sup> denote the set of polynomials P ∈ K[Y , z] of degree at most δ<sup>1</sup> in every indeterminate yi,j and of degree at most δ<sup>2</sup> in z. The identity theorem and the fact that α is a regular point with respect to [\(1.1\)](#page-0-0) ensure that every polynomial P ∈ Q(z)[Y ] is well-defined at the point (Ak(α), α<sup>q</sup> k ) for all k ≫ 1. Set

$$\mathcal{I} := \{ P \in \overline{\mathbb{Q}}(z)[\mathbf{Y}] : P(A_k(\alpha), \alpha^{q^k}) = 0, \ \forall k \gg 1 \}.$$

2.2.1. Estimates for the dimension of certain vector spaces. Let δ<sup>1</sup> and δ<sup>2</sup> be two non-negative integers. Set I(δ1) := I ∩ Q(z)[Y ]δ<sup>1</sup> and I(δ1, δ2) := I ∩ Q[Y , z]δ1,δ<sup>2</sup> . Note that I(δ1, δ2) is a vector subspace of Q[Y , z]δ1,δ<sup>2</sup> , and let I <sup>⊥</sup>(δ1, δ2) denote a complement to I(δ1, δ2) in Q[Y , z]δ1,δ<sup>2</sup> .

<span id="page-3-1"></span>Lemma 2.2. Let d(δ1, δ2) denote the dimension of I <sup>⊥</sup>(δ1, δ2) over Q. There exists a positive integer c1(δ1), that does not depend on δ2, such that

$$d(\delta_1, \delta_2) \sim c_1(\delta_1)\delta_2$$
, as  $\delta_2$  tends to infinity.

Proof. Set h := (δ<sup>1</sup> + 1)m<sup>2</sup> and let ν1, . . . , ν<sup>h</sup> denote an enumeration of the set of all matrices in Mm(Z≥0) whose entries are at most δ1. Any polynomial P ∈ Q(z)[Y ]δ<sup>1</sup> has a unique decomposition of the form

$$P(\boldsymbol{Y}, z) := \sum_{j=1}^{h} p_j(z) \boldsymbol{Y}^{\boldsymbol{\nu}_j},$$

where  $p_j(z) \in \overline{\mathbb{Q}}(z)$ ,  $1 \leq j \leq h$ . Since, by definition,  $\mathcal{I}(\delta_1)$  does not contain any non-zero elements of  $\overline{\mathbb{Q}}$ , it is a strict  $\overline{\mathbb{Q}}(z)$ -subspace of  $\overline{\mathbb{Q}}(z)[Y]_{\delta_1}$ . Thus, there exist an integer  $d \geq 1$  and d vectors of polynomials  $(b_{i,1}(z), \ldots, b_{i,h}) \in \overline{\mathbb{Q}}[z]^h$ ,  $1 \leq i \leq d$ , which are linearly independent over  $\overline{\mathbb{Q}}(z)$  and such that for all  $p_1(z), \ldots, p_h(z) \in \overline{\mathbb{Q}}(z)$ :

<span id="page-4-0"></span>(2.2) 
$$\sum_{j=1}^{h} p_j(z) \mathbf{Y}^{\nu_j} \in \mathcal{I}(\delta_1) \Leftrightarrow \sum_{j=1}^{h} b_{i,j}(z) p_j(z) = 0 \quad \forall i, \ 1 \le i \le d.$$

Since these polynomials only depend on  $\delta_1$  (and  $\mathcal{I}$ ), there exists  $\delta'_1 \geq 0$ , which only depends on  $\delta_1$  (and  $\mathcal{I}$ ), such that

$$b_{i,j}(z) =: \sum_{\kappa=0}^{\delta'_1} b_{i,j,\kappa} z^{\kappa}, \qquad b_{i,j,\kappa} \in \overline{\mathbb{Q}}.$$

Let us consider  $P(Y,z) = \sum_{j=1}^h p_j(z) Y^{\nu_j} \in \overline{\mathbb{Q}}[Y,z]_{\delta_1,\delta_2}$  and set

$$p_j(z) =: \sum_{\lambda \in \mathbb{Z}} p_{j,\lambda} z^{\lambda},$$

where the numbers  $p_{j,\lambda}$  belong to  $\overline{\mathbb{Q}}$  and  $p_{j,\lambda} := 0$  if  $\lambda > \delta_2$  or  $\lambda < 0$ . By (2.2), P belongs to  $\mathcal{I}(\delta_1, \delta_2)$  if and only if

<span id="page-4-1"></span>(2.3) 
$$\sum_{i=1}^{h} \sum_{\kappa=0}^{\delta'_1} b_{i,j,\kappa} p_{j,\gamma-\kappa} = 0, \qquad \forall (\gamma,i), \ 0 \le \gamma \le \delta_2 + \delta'_1, \ 1 \le i \le d.$$

The number of linearly independent equations in (2.3) is equal to the dimension of  $\mathcal{I}^{\perp}(\delta_1, \delta_2)$ . As  $\delta_2$  tends to infinity, it is equivalent to the number of linearly independent equations in (2.3) such that  $\delta'_1 \leq \gamma \leq \delta_2$ . When  $\gamma$ ,  $\delta'_1 \leq \gamma \leq \delta_2$ , is fixed, the number of linearly independent equations in (2.3) does not depend on  $\gamma$ . Hence there exists a positive integer  $c(\delta_1)$  which does not depend on  $\delta_2$  such that

$$\dim \mathcal{I}^{\perp}(\delta_1, \delta_2) \sim c(\delta_1)\delta_2$$
, as  $\delta_2$  tends to infinity,

as wanted. A more detailed argument is provided in Section A.1.  $\Box$ 

<span id="page-4-3"></span>**Lemma 2.3.** For every pair of non-negative integers  $(\delta_1, \delta_2)$ , one has

<span id="page-4-2"></span>
$$\dim \mathcal{I}^{\perp}(2\delta_1, \delta_2) \leq 2^{m^2} \dim \mathcal{I}^{\perp}(\delta_1, \delta_2)$$
.

*Proof.* Every  $P \in \overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_1,\delta_2}$  can be decomposed as

(2.4) 
$$P(\boldsymbol{Y}, z) = \sum_{\ell=1}^{2^{m^2}} e_{\ell}(\boldsymbol{Y})^{\delta_1} P_{\ell}(\boldsymbol{Y}, z),$$

where we let  $e_1(\boldsymbol{Y}), \ldots, e_{2^{m^2}}(\boldsymbol{Y})$  denote the  $2^{m^2}$  distinct monomials of degree at most 1 in each  $y_{i,j}$ , and where the polynomials  $P_{\ell}(\boldsymbol{Y},z)$  all belong to  $\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_1,\delta_2}$ . If each polynomial  $P_{\ell}$  belongs to  $\mathcal{I}(\delta_1,\delta_2)$  then  $P \in \mathcal{I}(2\delta_1,\delta_2)$ . Hence, the decomposition (2.4) defines a linear map

$$\left(\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_1,\delta_2}/\mathcal{I}(\delta_1,\delta_2)\right)^{2^{m^2}} \mapsto \overline{\mathbb{Q}}[\boldsymbol{Y},z]_{2\delta_1,\delta_2}/\mathcal{I}(2\delta_1,\delta_2)$$

that is surjective. The result follows:

2.2.2. Nullstellensatz and relation matrices. In this section, we show how Hilbert's Nullstellensatz allows us to ensure the existence of a matrix  $\phi$ , whose coordinates are all algebraic over  $\overline{\mathbb{Q}}(z)$ , and which we call a relation matrix. Such a matrix encodes the linear relations over  $\overline{\mathbb{Q}}(z)$  between the functions  $f_1(z), \ldots, f_m(z)$  and is the cornerstone of the proof of Theorem 2.1.

We first prove the following lemma.

**Lemma 2.4.** The set  $\mathcal{I}$  is a radical ideal of  $\overline{\mathbb{Q}}(z)[Y]$ .

Proof. Checking that  $\mathcal{I}$  is an ideal of  $\overline{\mathbb{Q}}(z)[\mathbf{Y}]$  is not difficult. If  $P_1, P_2 \in \mathcal{I}$ , then  $P_1 + P_2$  vanishes at  $(A_k(\alpha), \alpha^{q^k})$  for all  $k \gg 1$  and hence  $P_1 + P_2 \in \mathcal{I}$ . Now let  $P_1 \in \mathcal{I}$  and  $P_2 \in \overline{\mathbb{Q}}(z)[\mathbf{Y}]$ . On the one hand,  $P_1(A_k(\alpha), \alpha^{q^k}) = 0$  for all  $k \gg 1$  and  $P_2(\mathbf{Y}, z)$  is well-defined at  $(A_k(\alpha), \alpha^{q^k})$  for  $k \gg 1$ . We deduce that

$$P_1(A_k(\alpha), \alpha^{q^k})P_2(A_k(\alpha), \alpha^{q^k}) = 0 \quad \forall k \gg 1.$$

Hence  $P_1P_2 \in \mathcal{I}$ . Let  $P \in \overline{\mathbb{Q}}(z)[Y]$  be such that  $P^r \in \mathcal{I}$  for some r. If k is a non-negative integer such that  $P(A_k(\alpha), \alpha^{q^k})^r = 0$ , then  $P(A_k(\alpha), \alpha^{q^k}) = 0$ . Hence  $P \in \mathcal{I}$  and  $\mathcal{I}$  is a radical ideal.

Throughout this article, we let  $\mathbb{A} \subset \bigcup_{d \geq 1} \overline{\mathbb{Q}}((z^{1/d}))$  denote the algebraic closure of  $\overline{\mathbb{Q}}(z)$  in the field of Puiseux series. By the Newton-Puiseux Theorem,  $\mathbb{A}$  is algebraically closed.

<span id="page-5-0"></span>**Lemma 2.5.** There exists a matrix  $\phi(z) \in GL_m(\mathbb{A})$  such that

$$P(\phi(z), z) = 0,$$

for all polynomials  $P \in \mathcal{I}$ .

*Proof.* Let us consider the affine algebraic set V associated with the radical ideal  $\mathcal{I}$ . That is,

$$\mathcal{V} := \{ \phi(z) \in \mathcal{M}_m(\mathbb{A}) : P(\phi(z), z) = 0, \forall P \in \mathcal{I} \}.$$

According to the weak form of Hilbert's Nullstellensatz (see, for instance, [14, Theorem 1.4, p. 379]),  $\mathcal{V}$  is non-empty as soon as  $\mathcal{I}$  is a proper ideal of  $\overline{\mathbb{Q}}(z)[Y]$ . But the definition of  $\mathcal{I}$  implies that non-zero constant polynomials do not belong to  $\mathcal{I}$ . Hence  $\mathcal{V}$  is non-empty.

Now, let us assume by contradiction that  $\det \phi(z) = 0$  for all  $\phi(z)$  in  $\mathcal{V}$ . By Hilbert's Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial  $\det \mathbf{Y}$  belongs to the radical of the ideal  $\mathcal{I}$ . Hence  $\det \mathbf{Y} \in \mathcal{I}$  for  $\mathcal{I}$  is radical. Thus,  $\det A_k(\alpha) = 0$  for  $k \gg 1$ . This provides a contradiction since  $A_k(\alpha)$  is invertible for all  $k \geq 0$ . We thus deduce that there exists an invertible matrix  $\phi(z)$  in  $\mathcal{V}$ , as wanted.

**Definition 2.6.** A matrix  $\phi(z) \in GL_m(\mathbb{A})$  satisfying the property of Lemma 2.5 is called a *relation matrix*.

The next lemma plays a central role in the proof of Theorem 2.1.

<span id="page-5-1"></span>**Lemma 2.7.** Let  $\phi(z) \in GL_m(\mathbb{A})$  be a relation matrix. Then

$$P\left(\phi(z)A_k(z),z^{q^k}\right)=0\,,$$

for all  $P \in \mathcal{I}$  and all k > 0.

*Proof.* Let  $P \in \mathcal{I}$ ,  $\phi(z) \in \mathrm{GL}_m(\mathbb{A})$  be a relation matrix, and k be a non-negative integer. Set  $Q(\boldsymbol{Y},z) := P(\boldsymbol{Y}A_k(z),z^{q^k}) \in \overline{\mathbb{Q}}(z)[\boldsymbol{Y}]$ . For every  $\ell \gg 1$ , the polynomial  $Q(\boldsymbol{Y},\alpha^{q^\ell})$  is well-defined and we have

$$Q(A_{\ell}(\alpha),\alpha^{q^{\ell}}) = P(A_{\ell}(\alpha)A_{k}(\alpha^{q^{\ell}}),(\alpha^{q^{\ell}})^{q^{k}}) = P(A_{k+\ell}(\alpha),\alpha^{q^{k+\ell}}) = 0,$$

since  $A_{\ell}(\alpha)A_k(\alpha^{q^{\ell}}) = A_{k+\ell}(\alpha)$ . Hence  $Q \in \mathcal{I}$  and

$$P(\phi(z)A_k(z), z^{q^k}) = Q(\phi(z), z) = 0,$$

as wanted.  $\Box$ 

2.2.3. Analyticity and relation matrices. We address now the question of the analyticity of relation matrices.

<span id="page-6-1"></span>**Lemma 2.8.** Let  $\phi(z) \in GL_m(\mathbb{A})$  be a relation matrix. Then the three following properties holds for  $k \gg 1$ .

- (a) The point  $\alpha^{q^k}$  belongs to the disc of convergence of each of the functions  $f_1(z), \ldots, f_m(z)$ .
- (b) Each coordinate of  $\phi(z)$  defines an analytic function on some neighborhood of  $\alpha^{q^k}$ .
- (c) The matrix  $\phi(\alpha^{q^k})$  is invertible.

*Proof.* Since  $\lim_{k\to\infty} \alpha^{q^k} = 0$  and  $f_1(z), \ldots, f_m(z)$  are analytic on some neighborhood of 0, Property (a) holds for  $k \gg 1$ . Recall that an algebraic function has only finitely many singularities and finitely many zeros. Hence, for  $k \gg 1$ ,  $\alpha^{q^k}$  is neither a singularity of one of the coordinates of  $\phi(z)$  nor a zero of det  $\phi(z)$ . We deduce that Properties (b) and (c) hold for  $k \gg 1$ .  $\square$ 

## <span id="page-6-2"></span>2.3. The key Lemma. Let

$$L(X_1,\ldots,X_m) =: \sum_{j=1}^m \tau_j X_i \in \overline{\mathbb{Q}}[X_1,\ldots,X_r]$$

be defined as in Theorem 2.1. Set  $\boldsymbol{\tau} := (\tau_1, \dots, \tau_m) \in \overline{\mathbb{Q}}^m$  and  $\boldsymbol{X} := (X_1, \dots, X_m)^\top$ , so that  $L(\boldsymbol{X}) = \boldsymbol{\tau} \boldsymbol{X}$ . Given a matrix of indeterminates  $\boldsymbol{Y} := (y_{i,j})_{1 \leq i,j \leq m}$ , we set

$$F(\boldsymbol{Y},z) := \sum_{i,j} \tau_i y_{i,j} f_j(z) = \boldsymbol{\tau} \boldsymbol{Y} \boldsymbol{f}(z) \in \overline{\mathbb{Q}} \{z\} [\boldsymbol{Y}],$$

where we recall that  $f(z) := (f_1(z), \dots, f_m(z))^{\top}$ . Note that F is a linear form in Y. Evaluating at  $(I_m, \alpha)$ , where  $I_m$  is the identity matrix of size m, we obtain that

<span id="page-6-0"></span>(2.5) 
$$F(\mathbf{I}_m, \alpha) = \sum_{i=1}^m \tau_i f_i(\alpha) = L(\mathbf{f}(\alpha)) = 0.$$

Remark 2.9. We have  $F(\boldsymbol{Y},z) \in \overline{\mathbb{Q}}[\boldsymbol{Y},\boldsymbol{f}(z)] \subset \overline{\mathbb{Q}}\{z\}[\boldsymbol{Y}]$ . Also,  $F(\boldsymbol{Y},z)$  can be seen as an element of  $\overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$ , as we will sometimes do in what follows.

2.3.1. Iterated relations. For every  $k \ge 0$ , Equality (2.1) implies the following equality in  $\mathbb{A}[Y]$ :

<span id="page-7-3"></span>(2.6) 
$$F(\mathbf{Y}, z) = \boldsymbol{\tau} \mathbf{Y} f(z) \\ = \boldsymbol{\tau} \mathbf{Y} A_k(z) f(z^{q^k}) \\ = F(\mathbf{Y} A_k(z), z^{q^k}).$$

The point  $\alpha$  being regular with respect to (1.1), we deduce from (2.5) that

<span id="page-7-6"></span><span id="page-7-5"></span>(2.7) 
$$F(A_k(\alpha), \alpha^{q^k}) = 0, \quad \forall k \ge 0.$$

2.3.2. The matrices  $\Theta_k(z)$ . From now on, we fix a relation matrix  $\phi(z)$  and a non-negative integer  $k_0$  satisfying the properties of Lemma 2.8. Set

<span id="page-7-7"></span>
$$\xi := \alpha^{q^{k_0}}.$$

Item (a) in Lemma 2.8 ensures the existence of a positive real number  $r_1 < 1$  such that  $0 < |\xi| < r_1$  and such that all the power series  $f_1(z), \ldots, f_m(z)$  have a radius of convergence larger than  $r_1$ . Then, by Item (b) in the same lemma, we can choose  $r_2 > 0$  satisfying  $0 < |\xi| + r_2 < r_1$  and such that the coefficients of the matrix  $\phi(z)$  are analytic on the disc  $\mathcal{D}(\xi, r_2)$ . For every  $k \ge k_0$ , we set

(2.9) 
$$\Theta_k(z) := A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}\phi(z)A_{k-k_0}(z)$$

so that we have  $\Theta_k(\xi) = A_k(\alpha)$ , for every  $k \geq k_0$ .

<span id="page-7-2"></span>Remark 2.10. By Lemma 2.8, the coefficients of  $\Theta_{k_0}(z)$  are analytic on the disc  $\mathcal{D}(\xi, r_2)$ . On the other hand, one has

<span id="page-7-1"></span>
$$\Theta_k(z) = \Theta_{k-1}(z) A(z^{q^{k-1-k_0}}), \quad \forall k > k_0.$$

This implies that, for every  $k \geq k_0$ , the coefficients of  $\Theta_k(z)$  are analytic on some neighborhood of  $\xi$ , that is on some disc  $\mathcal{D}(\xi, r_k) \subset \mathcal{D}(\xi, r_2)$ . In what follows, we will consider the expression  $F(\Theta_k(z), z^{q^{k-k_0}})$ . Formally, it is a polynomial in  $f_1(z^{q^{k-k_0}}), \ldots, f_m(z^{q^{k-k_0}})$  and the coordinates of  $\Theta_k(z)$ . Note that it also defines an analytic function on  $\mathcal{D}(\xi, r_k) \subset \mathcal{D}(\xi, r_2)$ . In addition,  $F(\Theta_{k_0}(z), z)$  is analytic on  $\mathcal{D}(\xi, r_2)$ . Indeed, the functions  $f_1(z), \ldots, f_m(z)$  are analytic on  $\mathcal{D}(0, r_1) \supset \mathcal{D}(\xi, r_2)$ , while our choice of  $k_0$  ensures that the coordinates of  $\Theta_{k_0}(z)$  are analytic on  $\mathcal{D}(\xi, r_2)$ .

2.3.3. The key lemma. The end of the section is devoted to proof of the following result.

<span id="page-7-0"></span>Lemma 2.11. One has 
$$F(\Theta_{k_0}(z), z) = 0$$
.

<span id="page-7-4"></span>In what follows, we argue by contradiction, assuming that

$$(2.10) F(\mathbf{\Theta}_{k_0}(z), z) \neq 0.$$

We divide the proof of Lemma 2.11 into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an auxiliary function by considering some sort of Padé approximant of type I for the first powers of  $F(\mathbf{Y}, z)$ . In Step (UB) we compute some upper bound for the absolute value of the evaluation of our auxiliary function at  $(A_k(\alpha), \alpha^{q^k})$ , for large k, by means of analytic

estimates. In Step (NV) we prove that our auxiliary function is non-vanishing at  $(A_k(\alpha), \alpha^{q^k})$  for infinitely many k. In Step (LB), we provide a lower bound for the absolute value of the evaluation of our auxiliary function at  $(A_k(\alpha), \alpha^{q^k})$ , for infinitely many k, by using Liouville's inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction.

Step (AF). Given a formal power series  $E := \sum_{\lambda \geq 0} e_{\lambda}(Y) z^{\lambda} \in \overline{\mathbb{Q}}[Y][[z]]$  and an integer p > 0, we let

$$E_p := \sum_{\lambda=0}^{p-1} e_{\lambda}(\mathbf{Y}) z^{\lambda} \in \overline{\mathbb{Q}}[\mathbf{Y}, z]$$

denote the truncation of E at order p with respect to z. We recall that  $\mathcal{I}^{\perp}(\delta_1, \delta_2)$  is a complement to  $\mathcal{I}(\delta_1, \delta_2)$  in  $\overline{\mathbb{Q}}[\mathbf{Y}, z]_{\delta_1, \delta_2}$ .

<span id="page-8-1"></span>**Lemma 2.12.** Let  $\delta_1 \geq 0$  and  $\delta_2 \gg \delta_1$  be two integers. Let  $p := \left\lfloor \frac{\delta_1 \delta_2}{2^{m^2+2}} \right\rfloor$ . Then there exist polynomials  $P_i \in \mathcal{I}^{\perp}(\delta_1, \delta_2), \ 0 \leq i \leq \delta_1$ , not all zero, such that the formal power series

$$E(\boldsymbol{Y},z) := \sum_{j=0}^{\delta_1} P_j(\boldsymbol{Y},z) F(\boldsymbol{Y},z)^j \in \overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$$

satisfies  $E_n(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0$  for all  $k \ge k_0$ .

Proof. Set

$$\mathcal{J}(\delta_1, \delta_2) := \{ P \in \overline{\mathbb{Q}}[z, \mathbf{Y}] : P(A_{k_0}(\alpha) \phi(\alpha^{q^{k_0}})^{-1} \mathbf{Y}, z) \in \mathcal{I}(\delta_1, \delta_2) \}.$$

The  $\overline{\mathbb{Q}}$ -vector spaces  $\mathcal{J}(\delta_1, \delta_2)$  and  $\mathcal{I}(\delta_1, \delta_2)$  have same dimension. This follows directly from the fact that the map

$$\overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}} \rightarrow \overline{\mathbb{Q}}[\boldsymbol{Y},z]_{\delta_{1},\delta_{2}} 
P(\boldsymbol{Y},z) \mapsto P(A_{k_{0}}(\alpha)\boldsymbol{\phi}(\alpha^{q^{k_{0}}})^{-1}\boldsymbol{Y},z)$$

is an isomorphism, the matrix  $A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}$  being invertible. Furthermore, we have

<span id="page-8-0"></span>
$$(2.11) P(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0, \forall P \in \mathcal{J}(\delta_1, \delta_2), \ \forall k \ge k_0.$$

Indeed, if  $P \in \mathcal{J}(\delta_1, \delta_2)$ , then  $P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}\boldsymbol{Y}, z) \in \mathcal{I}(\delta_1, \delta_2)$ , and Lemma 2.7 implies that

$$P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}\phi(z)A_k(z), z^{q^k}) = 0, \quad \forall k \ge 0.$$

For  $k \geq k_0$ , replacing k by  $k - k_0$  in the previous equality, we obtain that

$$P(A_{k_0}(\alpha)\phi(\alpha^{q^{k_0}})^{-1}\phi(z)A_{k-k_0}(z),z^{q^{k-k_0}})=0.$$

By (2.9), we thus have  $P(\Theta_k(z), z^{q^{k-k_0}}) = 0$ .

Let p be as in the lemma and let us consider the three  $\overline{\mathbb{Q}}$ -linear maps:

$$\begin{cases} \left(\mathcal{I}^{\perp}(\delta_{1}, \delta_{2})\right)^{\delta_{1}+1} \\ \left(P_{0}(\boldsymbol{Y}, z), \dots, P_{\delta_{1}}(\boldsymbol{Y}, z)\right) \\ \downarrow \\ \left\{ \begin{array}{c} \overline{\mathbb{Q}}[\boldsymbol{Y}]_{2\delta_{1}}[[z]] \\ E(\boldsymbol{Y}, z) := \sum_{j=0}^{\delta_{1}} P_{j}(\boldsymbol{Y}, z)F(\boldsymbol{Y}, z)^{j} \\ \downarrow \\ \left\{ \begin{array}{c} \overline{\mathbb{Q}}[\boldsymbol{Y}, z]_{2\delta_{1}, p-1} \\ E_{p}(\boldsymbol{Y}, z) \end{array} \right. \\ \left\{ \begin{array}{c} \overline{\mathbb{Q}}[\boldsymbol{Y}, z]_{2\delta_{1}, p-1} \\ E_{p}(\boldsymbol{Y}, z) \end{array} \right. \\ \left\{ \begin{array}{c} \overline{\mathbb{Q}}[\boldsymbol{Y}, z]_{2\delta_{1}, p-1} / \mathcal{J}(2\delta_{1}, p-1) \\ E_{p}(\boldsymbol{Y}, z) \end{array} \right. \end{cases}$$

Note that these maps are well-defined. By Lemma 2.2, the dimension of the  $\overline{\mathbb{Q}}$ -vector space  $\mathcal{I}^{\perp}(\delta_1, \delta_2)$  is at least equal to  $\frac{c_1(\delta_1)}{2}\delta_2$ , assuming that  $\delta_2$  is large enough. It follows that

(2.12) 
$$\dim_{\overline{\mathbb{Q}}} \left( \left( \mathcal{I}^{\perp}(\delta_1, \delta_2) \right)^{\delta_1 + 1} \right) \ge \frac{c_1(\delta_1)}{2} (\delta_1 + 1) \delta_2.$$

For every pair of non-negative integers (u, v), set

<span id="page-9-0"></span>
$$\overline{\mathcal{J}}(u,v) := \overline{\mathbb{Q}}[\boldsymbol{Y},z]_{u,v}/\mathcal{J}(u,v)$$
.

Since  $\mathcal{J}(\delta_1, \delta_2)$  and  $\mathcal{I}(\delta_1, \delta_2)$  have same dimension, Lemma 2.3 implies that

$$\dim_{\overline{\mathbb{Q}}} \overline{\mathcal{J}}(2\delta_1, p-1) \leq 2^{m^2} \dim_{\overline{\mathbb{Q}}} \overline{\mathcal{J}}(\delta_1, p-1).$$

Now, if  $\delta_2$  is sufficiently large, Lemma 2.2 ensures that

$$\dim_{\overline{\mathbb{Q}}} \overline{\mathcal{J}}(\delta_1, p-1) \leq 2c_1(\delta_1)p$$
.

On the other hand, the choice of p ensures that

$$2^{m^2} \left( 2c_1(\delta_1)p \right) < \frac{c_1(\delta_1)}{2} (\delta_1 + 1)\delta_2$$

and (2.12) implies that

$$\dim_{\overline{\mathbb{Q}}} \left( \left( \mathcal{I}^{\perp}(\delta_1, \delta_2) \right)^{\delta_1 + 1} \right) > \dim_{\overline{\mathbb{Q}}} \left( \overline{\mathbb{Q}}[\boldsymbol{Y}, z]_{2\delta_1, p - 1} / \mathcal{J}(2\delta_1, p - 1) \right) .$$

Hence the  $\overline{\mathbb{Q}}$ -linear map defined by

$$(P_0(\boldsymbol{Y}, z), \dots, P_{\delta_1}(\boldsymbol{Y}, z)) \mapsto E_p(\boldsymbol{Y}, z) \mod \mathcal{J}(2\delta_1, p-1)$$

has a non-trivial kernel. We deduce the existence of polynomials  $P_0, \ldots, P_{\delta_1}$  in  $\mathcal{I}^{\perp}(\delta_1, \delta_2)$ , not all zero, such that  $E_p \in \mathcal{J}(2\delta_1, p-1)$ . By (2.11), we obtain that  $E_p(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = 0$  for all  $k \geq k_0$ . This ends the proof.

Let  $E \in \overline{\mathbb{Q}}[Y][[z]]$  be a formal power series satisfying the properties of Lemma 2.12 and let  $v_0$  be the smallest index such that the polynomial  $P_{v_0}$  is non-zero. Then the formal power series

$$\mathfrak{E}(\boldsymbol{Y},z) := \sum_{j \geq v_0} P_j(\boldsymbol{Y},z) F(\boldsymbol{Y},z)^{j-v_0} \in \overline{\mathbb{Q}}[\boldsymbol{Y}][[z]]$$

is the auxiliary function that we were looking for. Note that we have

<span id="page-10-1"></span>(2.13) 
$$\mathfrak{E}(\mathbf{Y}, z)F(\mathbf{Y}, z)^{v_0} = E(\mathbf{Y}, z).$$

Warning. The function  $\mathfrak{E}(\Theta_k(z), z^{q^{k-k_0}})$  can be though of as a simultaneous Padé approximant of type I for the first  $\delta_1$ th powers of  $F(\Theta_k(z), z^{q^{k-k_0}})$ . However, we have to be careful:  $F(\Theta_k(z), z^{q^{k-k_0}})$  it is not necessarily a power series in z. It is a linear combination of  $f_1(z^{q^{k-k_0}}), \ldots, f_m(z^{q^{k-k_0}})$  whose coefficients are only known to be algebraic over  $\overline{\mathbb{Q}}(z)$ . We only know that  $F(\Theta_k(z), z^{q^{k-k_0}})$  is analytic in some neighborhood of the point  $\xi$ .

**Step (UB).** The aim of this step is to prove that there exists a real number  $c_2 > 0$  such that

<span id="page-10-0"></span>
$$(2.14) |\mathfrak{E}(A_k(\alpha), \alpha^{q^k})| \le e^{-c_2 q^k \delta_1 \delta_2}, \forall k \gg \delta_2 \gg \delta_1.$$

According to Remark 2.10, the functions  $\mathfrak{E}(\Theta_k(z), z^{q^{k-k_0}})$ ,  $F(\Theta_{k_0}(z), z)^{v_0}$ , and  $E(\Theta_k(z), z^{q^{k-k_0}})$  are all analytic on the disc  $\mathcal{D}(\xi, r_k)$ . Hence they respectively have power series expansions of the form

<span id="page-10-2"></span>(2.15) 
$$\mathfrak{E}(\boldsymbol{\Theta}_k(z), z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{+\infty} e_{\lambda,k} (z-\xi)^{\lambda}, \quad e_{\lambda,k} \in \mathbb{C},$$

(2.16) 
$$F(\boldsymbol{\Theta}_{k_0}(z), z)^{v_0} =: \sum_{\lambda=0}^{+\infty} a_{\lambda} (z - \xi)^{\lambda}, \quad a_{\lambda} \in \mathbb{C},$$

(2.17) 
$$E(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{+\infty} \epsilon_{\lambda,k} (z-\xi)^{\lambda}, \quad \epsilon_{\lambda,k} \in \mathbb{C}.$$

We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (2.14).

<span id="page-10-4"></span>**Lemma 2.13.** Let p be defined as in Lemma 2.12. There exists a real number  $\gamma > 0$  that does not depend on the integers  $\delta_1, \delta_2, \lambda$ , and k, and such that

$$|\epsilon_{\lambda,k}| \le e^{-\gamma q^k p}, \quad \forall k \gg \delta_2 \gg \delta_1, \lambda.$$

Using (2.6), we get that

<span id="page-10-3"></span>
$$F(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = F(\mathbf{\Theta}_{k_0}(z), z), \ \forall k \ge k_0.$$

By (2.13), we thus have

(2.18) 
$$\mathfrak{E}(\mathbf{\Theta}_{k}(z), z^{q^{k-k_0}}) F(\mathbf{\Theta}_{k_0}(z), z)^{v_0} = E(\mathbf{\Theta}_{k}(z), z^{q^{k-k_0}}),$$

for all  $k \geq k_0$  and all  $z \in \mathcal{D}(\xi, r_k)$ . We use now our assumption that  $F(\Theta_{k_0}(z), z)$  is non-zero (see (2.10)). There thus exists at least one non-zero coefficient  $a_{\lambda}$  in (2.16). Let us consider the least integer  $\lambda_0$  such that  $a_{\lambda_0} \neq 0$ . Identifying the coefficients of  $(z - \xi)^{\lambda_0}$  in the power series expansion of both sides of (2.18) with the help of (2.15), (2.16), and (2.17), we obtain that

<span id="page-10-5"></span>
$$(2.19) e_{0,k} a_{\lambda_0} = \epsilon_{\lambda_0,k}, \quad \forall k \ge k_0.$$

Since  $\Theta_k(\xi) = A_k(\alpha)$  (see (2.9)) and  $a_{\lambda_0}$  depends only on  $\delta_1$  but not on k, we infer from Lemma 2.13, Equality (2.19), and the definition of p (see

Lemma 2.12), the existence of a real number  $c_2 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ , and k, such that

$$\begin{split} \left| \mathfrak{E}(A_k(\alpha), \alpha^{q^k}) \right| &= \left| \mathfrak{E}(\mathbf{\Theta}_k(\xi), \xi^{q^{k-k_0}}) \right| \\ &= \left| e_{0,k} \right| \\ &= \left| \epsilon_{\lambda_0,k} \right| / |a_{\lambda_0}| \\ &\leq e^{-c_2 q^k \delta_1 \delta_2}, \quad \forall k \gg \delta_2 \gg \delta_1 \,. \end{split}$$

This proves the upper bound (2.14), as wanted.

Now, it remains to prove Lemma 2.13.

Proof of Lemma 2.13. Set

<span id="page-11-4"></span>
$$G(\mathbf{Y}, z) := E(\mathbf{Y}, z) - E_p(\mathbf{Y}, z) \in \overline{\mathbb{Q}}\{z\}[\mathbf{Y}],$$

where p is defined as in Lemma 2.12. By Lemma 2.12, we have

(2.20) 
$$G(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}) = E(\mathbf{\Theta}_k(z), z^{q^{k-k_0}}), \quad \forall k \ge k_0$$

Let  $\nu_1, \ldots, \nu_s$  denote an enumeration of all the  $m \times m$  matrices with coefficients in the set  $\{0, 1, \ldots, 2\delta_1\}$ . There exists a unique decomposition of the form

$$G(\mathbf{Y}, z) =: \sum_{i=1}^{s} \sum_{\lambda=p}^{\infty} g_{\lambda,i} z^{\lambda} \mathbf{Y}^{\nu_i},$$

where  $g_{\lambda,i} \in \overline{\mathbb{Q}}$ . For every  $i, 1 \leq i \leq s$ , we define the formal power series

$$G_i(z) := \sum_{\lambda=p}^{\infty} g_{\lambda,i} z^{\lambda} \in \overline{\mathbb{Q}}[[z]].$$

By definition of F(Y, z), these series belong to  $\overline{\mathbb{Q}}[z, f(z)]$ . In particular, they are analytic on some disc  $\mathcal{D}(0, r)$  with  $r > r_1$  (where  $r_1$  is defined at the beginning of Section 2.3.2). From the Cauchy-Hadamard inequality, there exists a positive real number  $\gamma_1(\delta_1, \delta_2)$  such that

<span id="page-11-0"></span>
$$(2.21) |g_{\lambda,i}| \le \gamma_1(\delta_1, \delta_2) r_1^{-\lambda}, \forall \lambda \ge 0.$$

For every  $k \ge k_0$ ,  $G_i(z^{q^{k-k_0}})$  can thus be written as

<span id="page-11-1"></span>
$$(2.22) G_i(z^{q^{k-k_0}}) =: \sum_{\lambda=q^{k-k_0}p}^{\infty} g_{\lambda,i,k} z^{\lambda},$$

with  $g_{\lambda,i,k} \in \overline{\mathbb{Q}}$ . Furthermore, this power series is absolutely convergent on the disc  $\mathcal{D}(0,r_1)$ . Since  $r_1 \leq 1$ , we deduce from (2.21) that

<span id="page-11-3"></span>(2.23) 
$$|g_{\lambda,i,k}| \le \gamma_1(\delta_1, \delta_2) r_1^{-\lambda q^{k_0-k}} \le \gamma_1(\delta_1, \delta_2) r_1^{-\lambda},$$

for all  $\lambda \geq 0$ ,  $i \in \{1, \ldots, s\}$ , and  $k \geq k_0$ . On the other hand, every function  $G_i(z^{q^{k-k_0}})$ ,  $1 \leq i \leq s$ ,  $k \geq k_0$ , is analytic on the disc  $\mathcal{D}(\xi, r_k)$ . Thus, we can write

<span id="page-11-2"></span>(2.24) 
$$G_i(z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{\infty} h_{\lambda,i,k} (z-\xi)^{\lambda},$$

where  $h_{\lambda,i,k} \in \mathbb{C}$ . Since by assumption  $\mathcal{D}(\xi, r_k) \subset \mathcal{D}(0, r_1)$ , the two power series expansions (2.22) and (2.24) match on  $\mathcal{D}(\xi, r_k)$ . Using the equality

<span id="page-12-1"></span>(2.25) 
$$z^{\gamma} = ((z - \xi) + \xi)^{\gamma} = \sum_{\lambda=0}^{\gamma} {\gamma \choose \lambda} \xi^{\gamma-\lambda} (z - \xi)^{\lambda}$$

and identifying, for every  $\lambda \geq 0$ , the coefficients of  $(z - \xi)^{\lambda}$  in (2.22) and (2.24), we deduce that

<span id="page-12-0"></span>(2.26) 
$$h_{\lambda,i,k} = \sum_{\substack{\gamma \ge q^{k-k_0} p \\ \gamma \ge \lambda}} {\gamma \choose \lambda} g_{\gamma,i,k} \xi^{\gamma-\lambda}.$$

For  $\gamma \geq \lambda$ , one has

<span id="page-12-2"></span>(2.27) 
$$\binom{\gamma}{\lambda} = \frac{\gamma!}{(\gamma - \lambda)!\lambda!} \le \gamma^{\lambda}.$$

Given  $\lambda \geq 0$ , we have that  $\lambda < q^{k-k_0}p$  as soon as k is large enough, and since  $|\xi| < r_1$ , we infer from (2.23) and (2.26) the existence of a real number  $\gamma_2 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ ,  $\lambda$ , and k, such that

$$(2.28) |h_{\lambda,i,k}| \le e^{-\gamma_2 q^k p}, \forall k \gg \delta_1, \delta_2, \lambda.$$

Now, we proceed to bound the absolute value of the coefficients of the power series expansion in  $z - \xi$  of  $\Theta_k(z)^{\nu_i}$ ,  $1 \le i \le s$ . Given a power series  $Q(z) \in \overline{\mathbb{Q}}\{z\}$  and  $k \ge 0$ , we write

<span id="page-12-3"></span>
$$Q(z^{q^{k-k_0}}) =: \sum_{\lambda=0}^{\infty} q_{\lambda,k} (z-\xi)^{\lambda}.$$

For all k large enough,  $\xi^{q^{k-k_0}}$  belongs to the domain of analyticity of Q(z). Using again (2.25) and (2.27) we obtain that, for every  $\lambda \geq 0$ ,  $|q_{\lambda,k}| = \mathcal{O}(1)$  as k tends to infinity, where the underlying constant in the  $\mathcal{O}$  notation depends both on Q(z) and  $\lambda$ . Fix some  $\lambda \geq 0$ . Let  $v \geq 0$  be an integer such that the coordinates of  $z^v A(z)$  have no poles at 0. The coordinates of  $z^v A(z)$  are convergent power series at 0, and the points  $\xi^{q^{k-k_0}}$  belong to their domain of analyticity for k large enough. Then, the coefficients of  $(z - \xi)^{\lambda}$  in the power series expansion in  $z - \xi$  of each of the coordinates of  $z^{vq^{k-k_0}} A(z^{q^{k-k_0}})$  belong to  $\mathcal{O}(1)$  as k tends to infinity. Using (2.25), we write

$$z^{-vq^{k-k_0}} = \xi^{-vq^{k-k_0}} \left( 1 + \sum_{\lambda=1}^{vq^{k-k_0}} {vq^{k-k_0} \choose \lambda} \xi^{-\lambda} (z - \xi)^{\lambda} \right)^{-1}$$

$$= \xi^{-vq^{k-k_0}} + \sum_{\lambda=1}^{\infty} \left( \xi^{-vq^{k-k_0}} \sum_{t=1}^{\lambda} \sum_{\lambda_1 + \dots + \lambda_t = \lambda} \prod_{i=1}^{t} {vq^{k-k_0} \choose \lambda_i} \xi^{-\lambda_i} \right) (z - \xi)^{\lambda}$$

$$=: \sum_{\lambda=0}^{\infty} r_{\lambda,k} (z - \xi)^{\lambda}.$$

Using (2.27), we deduce the existence of a real number  $\gamma_3 > 0$  which does not depend on k and such that  $|r_{\lambda,k}| = \mathcal{O}(e^{\gamma_3 q^k})$  as k tends to infinity. It follows that the absolute value of the coefficient of  $(z - \xi)^{\lambda}$ , in the power series expansion in  $z - \xi$  of each of the coordinates of  $A(z^{q^{k-k_0}})$ , belongs to  $\mathcal{O}(e^{\gamma_3 q^k})$  as k tends to infinity, where the underlying constant in the  $\mathcal{O}$  notation depends on  $\lambda$  but not on  $\delta_1$ ,  $\delta_2$ , and k.

By Remark 2.10, the monomial  $\Theta_k(z)^{\nu_i}$  is analytic on  $\mathcal{D}(\xi, r_k)$  for every  $i, 1 \leq i \leq s$ , and every  $k \geq k_0$ . Thus, we can write

(2.29) 
$$\mathbf{\Theta}_{k}(z)^{\nu_{i}} =: \sum_{\lambda=0}^{+\infty} \theta_{\lambda,i,k} (z-\xi)^{\lambda},$$

where  $\theta_{\lambda,i,k} \in \mathbb{C}$ . Using the recurrence relation

<span id="page-13-0"></span>
$$\mathbf{\Theta}_{k+1}(z) = \mathbf{\Theta}_k(z) A(z^{q^{k-k_0}})$$

we obtain the existence of a real number  $\gamma_4(\lambda) > 0$  that does not depend on  $i, \, \delta_1, \, \delta_2$ , and k, such that the absolute value of the coefficient of  $(z - \xi)^{\lambda}$  in each of the coordinates of  $\Theta_k(z)$  is at most  $e^{\gamma_4(\lambda)q^k}$ . Since  $|\boldsymbol{\nu}_i| \leq 2m^2\delta_1$  for each i, there exists a real number  $\gamma_5(\lambda) > 0$  that does not depend on  $i, \, \delta_1, \, \delta_2$ , and k, such that

<span id="page-13-2"></span>(2.30) 
$$|\theta_{\lambda,i,k}| < e^{\gamma_5(\lambda)\delta_1 q^k}, \qquad \forall i, \ 1 \le i \le s, \ \forall k \ge k_0.$$

From (2.17), (2.20), (2.24), and (2.29), we deduce that

<span id="page-13-1"></span>
$$(2.31) \qquad \sum_{i=1}^{s} \left( \sum_{\lambda=0}^{+\infty} h_{\lambda,i,k} (z-\xi)^{\lambda} \right) \left( \sum_{\lambda=0}^{+\infty} \theta_{\lambda,i,k} (z-\xi)^{\lambda} \right) = \sum_{\lambda=0}^{+\infty} \epsilon_{\lambda,k} (z-\xi)^{\lambda}.$$

Finally, identifying the coefficients of  $(z-\xi)^{\lambda}$  in both sides of (2.31), we have

$$\epsilon_{\lambda,k} = \sum_{i=1}^{s} \sum_{\gamma=0}^{\lambda} h_{\gamma,i,k} \theta_{\lambda-\gamma,i,k} .$$

Note that  $p \gg \delta_1$  when  $\delta_2 \gg \delta_1$ . Inequalities (2.28) and (2.30) imply the existence of a real number  $\gamma_6 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ ,  $\lambda$ , and k, and such that

$$|\epsilon_{\lambda,k}| \le e^{-\gamma_6 q^k p}, \qquad \forall k \gg \delta_2 \gg \delta_1, \lambda.$$

Setting  $\gamma := \gamma_6$ , this ends the proof.

**Step (NV).** Let us first recall that by (2.7) we have

$$F(A_k(\alpha), \alpha^{q^k}) = 0, \quad \forall k \ge 0.$$

By construction of our auxiliary function, we deduce that

$$\mathfrak{E}(A_k(\alpha), \alpha^{q^k}) = P_{v_0}(A_k(\alpha), \alpha^{q^k}).$$

Furthermore, since this construction ensures that  $P_{v_0} \notin \mathcal{I}$ , there exists an infinite set of positive integers  $\mathcal{E}$  such that

$$P_{v_0}(A_k(\alpha), \alpha^{q^k}) \neq 0, \quad \forall k \in \mathcal{E}.$$

Without any loss of generality, we assume that  $k \geq k_0$  for all  $k \in \mathcal{E}$ .

Step (LB). Given an algebraic number  $\beta$ , we let  $h(\beta)$  denote the absolute logarithmic Weil height of  $\beta$  (see [26, Chapter 3] or Section A.2 for a definition). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers  $\beta$  and  $\gamma$ , one has (see [26, Property 3.3]):

<span id="page-14-1"></span>(2.32) 
$$h(\beta + \gamma) \leq h(\beta) + h(\gamma) + \log 2$$
$$h(\beta \gamma) \leq h(\beta) + h(\gamma)$$
$$h(\beta^n) = |n|h(\beta), \quad \beta \neq 0, \ n \in \mathbb{Z}.$$

Let  $P := \sum_{k \in K} a_k X^k \in \overline{\mathbb{Q}}[X_1, \dots, X_n]$ , and  $\beta_1, \dots, \beta_n \in \overline{\mathbb{Q}}$ , we deduce from [26, Lemma 3.7] that

<span id="page-14-2"></span>
$$h(P(\beta_1, \dots, \beta_n)) \le \sum_{i=1}^n \log(1 + \deg_{X_i}(P)) + \sum_{i=1}^n (\deg_{X_i} P) h(\beta_i) + \sum_{k \in K} h(a_k).$$

Given a number field  $\mathbf{k}$ , we have the fundamental *Liouville inequality* (see [26, p. 82]):

<span id="page-14-0"></span>(2.34) 
$$\log |\beta| \ge -[\mathbf{k} : \mathbb{Q}]h(\beta), \quad \forall \beta \ne 0 \in \mathbf{k}.$$

We are going to use (2.34) to find a lower bound for  $|\mathfrak{E}(A_k(\alpha), \alpha^{q^k})|$ . A simple computation by induction on k shows that the height of each coordinate of  $A_k(\alpha)$  is at most  $\gamma q^k$  for some  $\gamma > 0$  that does not depend on k (see Section A.2 for more detail). The polynomial  $P_{v_0}(Y, z)$  has degree at most  $\delta_1$  in each indeterminate  $y_{i,j}$  and degree at most  $\delta_2$  in z. Furthermore, its coefficients are algebraic numbers which only depend on the parameters  $\delta_1$  and  $\delta_2$ . Using (2.32) and (2.33), we obtain that the height of the algebraic number  $P_{v_0}(A_k(\alpha), \alpha^{q^k})$  is at most  $cq^k\delta_2$  for some constant c that does not depend on  $\delta_1$ ,  $\delta_2$ , and k, assuming that  $k \gg \delta_2 \ge \delta_1$ . Since these algebraic numbers belong to a fixed number field, Liouville's inequality ensures the existence of  $c_3 > 0$  that does not depend on  $\delta_1$ ,  $\delta_2$ , and k, and such that (2.35)

<span id="page-14-3"></span>
$$|\mathfrak{E}(A_k(\alpha), \alpha^{q^k})| = |P_{v_0}(A_k(\alpha), \alpha^{q^k})| \ge e^{-c_3 q^k \delta_2}, \quad \forall k \in \mathcal{E}, k \gg \delta_2 \ge \delta_1.$$

We are now ready to end the proof of our key lemma.

*Proof of Lemma 2.11.* By Inequalities (2.14) and (2.35), we obtain that

$$e^{-c_3q^k\delta_2} \le |\mathfrak{E}(A_k(\alpha), \alpha^{q^k})| \le e^{-c_2q^k\delta_1\delta_2}, \quad \forall k \in \mathcal{E}, k \gg \delta_2 \gg \delta_1.$$

We deduce that

$$c_3 \geq c_2 \delta_1$$
.

Since  $c_2$  and  $c_3$  are positive numbers which do not depend on  $\delta_1$ , this provides a contradiction, as soon as  $\delta_1$  is large enough.

2.4. End of the proof of Theorem 2.1. The coordinates of  $\phi(z)$  being algebraic over  $\overline{\mathbb{Q}}(z)$ , they generate a finite extension of  $\overline{\mathbb{Q}}(z)$ . Let  $\mathbf{k} \subset \mathbb{A}$  denote this extension and let  $\gamma \geq 1$  be the degree of  $\mathbf{k}$ . We recall that  $\mathbb{A}$ 

is the algebraic closure of  $\overline{\mathbb{Q}}(z)$  in the field of Puiseux series. Choosing a primitive element  $\varphi(z)$  in  $\mathbf{k}$ , we obtain a decomposition of the form

(2.36) 
$$\phi(z) =: \sum_{j=0}^{\gamma-1} \phi_j(z) \varphi(z)^j,$$

where the matrices  $\phi_j(z)$ ,  $0 \leq j \leq \gamma - 1$ , have coefficients in  $\overline{\mathbb{Q}}(z)$ . Let  $d(z) \in \overline{\mathbb{Q}}[z]$  denote a common denominator of the coordinates of the matrices  $\phi_j(z)$ . Without any loss of generality, we can assume that in (2.8) the integer  $k_0$  has been chosen large enough so that  $\varphi(z)$  is analytic at  $\xi = \alpha^{q^{k_0}}$  and  $d(\alpha^{q^{k_0}}) \neq 0$ . Let q(z) denote the least common multiple of the denominators of the coordinates of the matrix  $A_{k_0}^{-1}(z)$ . Since  $\alpha$  is assumed to be regular with respect to the Mahler system (1.1), we have that  $q(\alpha) \neq 0$ .

By Lemma 2.11, we know that  $F(\mathbf{\Theta}_{k_0}(z), z) = 0$ , and substituting  $z^{q^{k_0}}$  for z, we obtain that  $F(\mathbf{\Theta}_{k_0}(z^{q^{k_0}}), z^{q^{k_0}}) = 0$ . The function  $F(\mathbf{Y}, z)$  being linear in  $\mathbf{Y}$ , we deduce that

$$F\left(\frac{d(z^{q^{k_0}})q(z)}{d(\alpha^{q^{k_0}})q(\alpha)}\boldsymbol{\Theta}_{k_0}(z^{q^{k_0}}), z^{q^{k_0}}\right) = 0.$$

Writing  $\Theta_{k_0}(z^{q^{k_0}}) = \Theta_{k_0}(z^{q^{k_0}}) A_{k_0}(z)^{-1} A_{k_0}(z)$  and using (2.6), we get that

(2.37) 
$$F\left(\frac{d(z^{q^{k_0}})q(z)}{d(\alpha^{q^{k_0}})q(\alpha)}\mathbf{\Theta}_{k_0}(z^{q^{k_0}})A_{k_0}(z)^{-1},z\right) = 0.$$

Now, let us consider the linear form in  $X_1, \ldots, X_n$  defined by:

<span id="page-15-0"></span>
$$Q(z, \mathbf{X}) := \tau \left( \frac{d(z^{q^{k_0}})q(z)}{d(\alpha^{q^{k_0}})q(\alpha)} \mathbf{\Theta}_{k_0}(z^{q^{k_0}}) A_{k_0}(z)^{-1} \right) \mathbf{X}.$$

Thus, the coefficient of each  $X_i$  in  $Q(z, \mathbf{X})$  belongs to  $\overline{\mathbb{Q}}[z, \varphi(z^{q^{k_0}})]$ . Since  $\varphi(z^{q^{k_0}})$  is analytic at  $\alpha$ , the coefficients of  $Q(z, \mathbf{X})$  are analytic at  $\alpha$ . Moreover, since  $\Theta_{k_0}(\alpha^{q^{k_0}}) = \Theta_{k_0}(\xi) = A_{k_0}(\alpha)$ , we deduce that

$$Q(\alpha, \mathbf{X}) = \boldsymbol{\tau} \mathbf{X} = L(\mathbf{X})$$
.

Finally, it follows from (2.37) that

$$Q(z, \mathbf{f}(z)) = 0.$$

There is only one point left to address: we have lifted the linear relation between  $f_1(\alpha), \ldots, f_m(\alpha)$  into a linear relation between  $f_1(z), \ldots, f_m(z)$ , but this relation is over  $\overline{\mathbb{Q}}[z, \varphi(z^{q^{k_0}})]$ . Since the field  $\overline{\mathbb{Q}}(z, \mathbf{f}(z))$  is a regular extension of  $\overline{\mathbb{Q}}(z)$  (see [1, Lemme 3.2]), we have that  $\overline{\mathbb{Q}}(z)(\mathbf{f}(z))$  and  $\mathbb{A}$  are linearly disjoint over  $\overline{\mathbb{Q}}(z)$  (see [14, Chapter VIII]). Let  $\delta$  denote the degree of  $\varphi(z^{q^{k_0}})$  over  $\overline{\mathbb{Q}}(z)$ , so that the functions  $\varphi(z^{q^{k_0}})^j$ ,  $0 \le j \le \delta - 1$ , are linearly independent over  $\overline{\mathbb{Q}}(z)$ . Since  $\overline{\mathbb{Q}}(z)(\mathbf{f}(z))$  and  $\mathbb{A}$  are linearly disjoint over  $\overline{\mathbb{Q}}(z)$ , these functions remain linearly independent over  $\overline{\mathbb{Q}}(z)(\mathbf{f}(z))$ . Thus, splitting the linear form Q as

$$Q(z, \boldsymbol{X}) =: \sum_{j=0}^{\delta-1} Q_j(z, \boldsymbol{X}) \varphi(z^{q^{k_0}})^j,$$

where  $Q_j(z, \mathbf{X}) \in \overline{\mathbb{Q}}[z, \mathbf{X}]$  are linear forms, we deduce that

$$Q_j(z, \boldsymbol{f}(z)) = 0, \quad \forall j, \ 0 \le j \le \delta - 1.$$

Finally, setting

$$\overline{L}(z, \boldsymbol{X}) := \sum_{j=0}^{\delta-1} Q_j(z, \boldsymbol{X}) \varphi(\alpha^{q^{k_0}})^j \in \overline{\mathbb{Q}}[z, \boldsymbol{X}],$$

<span id="page-16-1"></span>we obtain that  $\overline{L}(z, \boldsymbol{f}(z)) = 0$  and  $\overline{L}(\alpha, \boldsymbol{X}) = L(\boldsymbol{X})$ , as wanted. This ends the proof of Theorem 2.1.

#### 3. From Linear to Algebraic relations

In this section, we end the proof of Theorem 1.2. In order to deduce Theorem 1.2 from Theorem 2.1, the key observation is that, given  $M_q$ -functions  $f_1(z), \ldots, f_m(z)$  related by a q-Mahler system, the  $M_q$ -functions obtained by considering all monomials of a given degree in  $f_1(z), \ldots, f_m(z)$  are also related by a q-Mahler system with no additional singularity.

Let us first recall some notation. Let  $A = (a_{i,j})$  and B be matrices with entries in a given commutative ring, with dimension, respectively, (m, n) and (p, q). The Kronecker product of A and B is the matrix  $A \otimes B$ , of size (mp, nq) with block decomposition

$$A \otimes B := \left( \begin{array}{ccc} a_{1,1}B & \cdots & a_{1,n}B \\ \vdots & \ddots & \vdots \\ a_{m,1}B & \cdots & a_{m,n}B \end{array} \right).$$

If d > 1 is an integer, we also let

$$A^{\otimes d} := \underbrace{A \otimes \cdots \otimes A}_{\text{d times}},$$

denote the dth Kronecker power of the matrix A.

Proof of Theorem 1.2. Let d denote the total degree of P and  $\lambda_1, \ldots, \lambda_t$  be an enumeration of the set  $\{\lambda \in (\mathbb{Z}_{\geq 0})^m : |\lambda| = d\}$ . Then, we have

$$P =: \sum_{j=1}^{t} p_j \boldsymbol{X}^{\lambda_j} ,$$

where  $p_j \in \overline{\mathbb{Q}}$  and  $\boldsymbol{X} := (X_1, \dots, X_m)$ . Set  $\boldsymbol{f}(z) := (f_1(z), \dots, f_m(z))^{\top}$ . The coordinates of the vector  $\boldsymbol{f}(z)^{\otimes d}$  are precisely the monomials of degree d in  $f_1(z), \dots, f_m(z)$ , with some of them appearing several times (for example, the product  $f_1(z)f_2(z)$  appears twice in  $\boldsymbol{f}(z)^{\otimes 2}$ ). Using [12, Lemma 4.2.10] or (i) of Lemma A.2 in Section A.3 and a straightforward induction on d, we obtain that

<span id="page-16-0"></span>(3.1) 
$$\mathbf{f}(z)^{\otimes d} = A(z)^{\otimes d} \mathbf{f}(z^q)^{\otimes d}.$$

Since  $\alpha$  is a regular point with respect to the system (1.1) the matrix A(z) is well-defined and invertible at  $\alpha^{q^k}$  for all integers  $k \geq 0$ . The entries of the matrix  $A(z)^{\otimes d}$  being products of the entries of A(z), the matrix  $A(z)^{\otimes d}$  is well-defined at  $\alpha^{q^k}$  for all integers  $k \geq 0$ . Furthermore, since det  $A(\alpha^{q^k}) \neq 0$  we have det  $A(\alpha^{q^k})^{\otimes d} \neq 0$  (see [12, Corollary 4.2.11] or (ii) of Lemma A.2 in

Section A.3), for all integers  $k \geq 0$ . Hence  $\alpha$  is a regular point with respect to the system (3.1).

For each  $j, 1 \leq j \leq t$ , let  $\mathcal{I}_j \subset \{1, \ldots, m^d\}$  denote the set of integers i for which the ith entry of  $\mathbf{X}^{\otimes d}$  is  $\mathbf{X}^{\lambda_j}$ . For each j, we pick an integer  $i_j$  in  $\mathcal{I}_j$ . Let  $Y_1, \ldots, Y_{m^d}$  be a family of indeterminates and let us consider the linear form L defined by

$$L(Y_1, \dots, Y_{m^d}) := \sum_{j=1}^t p_j Y_{i_j}$$
.

We also let  $g_1, \ldots, g_{m^d}$  denote the coordinates of  $\mathbf{f}(z)^{\otimes d}$ . By construction  $g_i(z) = \mathbf{f}(z)^{\lambda_j}$  when  $i \in \mathcal{I}_j$ . Thus,

$$L(g_1(\alpha),\ldots,g_{m^d}(\alpha)) = \sum_{j=1}^t p_j g_{i_j}(\alpha) = P(f_1(\alpha),\ldots,f_m(\alpha)) = 0.$$

By Theorem 2.1, there exists  $\overline{L} \in \overline{\mathbb{Q}}[z, Y_1, \dots, Y_{m^d}]$  linear in  $Y_1, \dots, Y_{m^d}$ , such that

$$\overline{L}(z, g_1(z), \dots, g_{m^d}(z)) = 0$$
 and  $\overline{L}(\alpha, Y_1, \dots, Y_{m^d}) = L(Y_1, \dots, Y_{m^d})$ .

Write  $\overline{L} =: \sum_{i=1}^{m^d} l_i(z) Y_i$ , where  $l_0(z), \dots, l_{m^d}(z) \in \overline{\mathbb{Q}}[z]$ . We deduce that

$$l_i(\alpha) = \begin{cases} p_j & \text{if } i = i_j \text{ for some } j, \ 1 \le j \le t, \\ 0 & \text{otherwise}. \end{cases}$$

Now, set

$$\overline{P}(z, X_1, \dots, X_m) := \sum_{j=1}^t \left( \sum_{i \in \mathcal{I}_j} l_i(z) \right) \boldsymbol{X}^{\boldsymbol{\lambda}_j}.$$

On the one hand, we have

$$\overline{P}(z, f_1(z), \dots, f_m(z)) = \sum_{j=1}^t \left( \sum_{i \in \mathcal{I}_j} l_i(z) \right) \mathbf{f}(z)^{\lambda_j}$$

$$= \sum_{i=1}^{m^d} l_i(z) g_i(z)$$

$$= \overline{L}(z, g_1(z), \dots, g_{m^d}(z)) = 0,$$

while, on the other hand, we have

$$\overline{P}(\alpha, \mathbf{X}) = \sum_{j=1}^{t} \left( \sum_{i \in \mathcal{I}_j} l_i(\alpha) \right) \mathbf{X}^{\lambda_j} = \sum_{j=1}^{t} p_j \mathbf{X}^{\lambda_j} = P(\mathbf{X}).$$

This ends the proof.

## 4. Deducing Nishioka's theorem from the lifting theorem

In this section, we show how to deduce Nishioka's theorem from the lifting theorem.

Proof of Theorem 1.1. We first note that the inequality

$$\operatorname{tr.deg}_{\overline{\mathbb{O}}}(f_1(\alpha),\ldots,f_m(\alpha)) \leq \operatorname{tr.deg}_{\overline{\mathbb{O}}(z)}(f_1(z),\ldots,f_m(z))$$

always holds. Hence we only have to prove that

<span id="page-18-2"></span>
$$(4.1) \ t_{\alpha} := \operatorname{tr.deg}_{\overline{\mathbb{Q}}}(f_1(\alpha), \dots, f_m(\alpha)) \ge \operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(f_1(z), \dots, f_m(z)) =: t_z.$$

Let  $d \geq 0$  be an integer. We let  $\varphi_{\alpha}(d)$  denote the dimension of the  $\overline{\mathbb{Q}}$ -vector space spanned by the monomials of degree at most d in  $f_1(\alpha), \ldots, f_m(\alpha)$ . We also let  $\varphi_z(d)$  denote the dimension of the  $\overline{\mathbb{Q}}(z)$ -vector space spanned by the monomials of degree at most d in  $f_1(z), \ldots, f_m(z)$ . Note that the functions  $1, f_1(z), \ldots, f_m(z)$  are related by the q-Mahler system of size m+1:

<span id="page-18-0"></span>(4.2) 
$$\begin{pmatrix} 1 \\ f_1(z) \\ \vdots \\ f_m(z) \end{pmatrix} = \begin{pmatrix} 1 \\ & A(z) \end{pmatrix} \begin{pmatrix} 1 \\ f_1(z^q) \\ \vdots \\ f_m(z^q) \end{pmatrix}.$$

Furthermore, the point  $\alpha$  remains regular with respect to this new system. Applying Theorem 1.2 to (4.2), we obtain that

(4.3) 
$$\varphi_{\alpha}(d) \ge \varphi_{z}(d), \quad \forall d \ge 0.$$

By a result of Hilbert,  $\varphi_{\alpha}(d)$  and  $\varphi_{z}(d)$  are polynomials in d of degree respectively equal to  $t_{\alpha}$  and  $t_{z}$  when  $d \gg 1$  (see, for instance, the discussion around the Hilbert-Serre theorem in [27, p. 232]). Thus, there exist two positive real numbers  $\beta$  and  $\gamma$  such that

<span id="page-18-1"></span>
$$\varphi_{\alpha}(d) \leq \beta d^{t_{\alpha}} \text{ and } \varphi_{z}(d) \geq \gamma d^{t_{z}}, \quad \forall d \gg 1.$$

Using (4.3), we deduce (4.1) as wanted.

<span id="page-18-3"></span>Remark 4.1. In the proof of Theorem 1.1, we do not need the full strength of Hilbert's result. Suitable estimates for  $\varphi_{\alpha}(d)$  and  $\varphi_{z}(d)$  can be easily achieved by elementary means (see Section A.4).

Remark 4.2. At the end of our proof of Theorem 1.2, we used the fact that the field extension  $\overline{\mathbb{Q}}(z, f_1(z), \dots, f_m(z))$  is a regular extension of  $\overline{\mathbb{Q}}(z)$ . We stress that this argument is not needed to deduce Nishioka's theorem. Indeed, without using it, we still obtain that every  $\overline{\mathbb{Q}}$ -linear relation between  $f_1(\alpha), \dots, f_m(\alpha)$  can be lifted into a linear relation over the algebraic closure  $\mathbb{A}$  of  $\overline{\mathbb{Q}}(z)$  between  $f_1(z), \dots, f_m(z)$ . Then we could reproduce the previous argument, just replacing  $\overline{\mathbb{Q}}(z)$  by  $\mathbb{A}$ . We would derive the main result since

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(f_1(z),\ldots,f_m(z)) = \operatorname{tr.deg}_{\mathbb{A}}(f_1(z),\ldots,f_m(z)),$$

A being by definition algebraic over  $\overline{\mathbb{Q}}(z)$ .

#### APPENDIX A. ADDENDUM TO THE PROOFS OF THEOREMS 1.1 AND 1.2

In Sections A.1 and A.2, we provide more details about some auxiliary results used in the proof of Theorem 2.1. We also give in Sections A.3 and A.4 the proof of two elementary auxiliary results that can be used to make the proof of Theorems 1.1 and 1.2 as elementary and self-contained as possible.

<span id="page-19-0"></span>A.1. Computation of the dimension of  $\mathcal{I}^{\perp}(\delta_1, \delta_2)$ . We provide here a more detailed argument for the proof of Lemma 2.2.

Proof of Lemma 2.2. Set  $h := (\delta_1 + 1)^{m^2}$  and let  $\nu_1, \ldots, \nu_h$  denote an enumeration of the set of all matrices in  $\mathcal{M}_m(\mathbb{Z}_{\geq 0})$  whose entries are at most  $\delta_1$ . Any polynomial  $P \in \overline{\mathbb{Q}}(z)[Y]_{\delta_1}$  has a unique decomposition of the form

$$P(\boldsymbol{Y}, z) =: \sum_{j=1}^{h} p_j(z) \boldsymbol{Y}^{\boldsymbol{\nu}_j} ,$$

where  $p_j(z) \in \overline{\mathbb{Q}}(z)$ ,  $1 \leq j \leq h$ . Since, by definition,  $\mathcal{I}(\delta_1)$  does not contain any non-zero elements of  $\overline{\mathbb{Q}}$ , it is a strict  $\overline{\mathbb{Q}}(z)$ -subspace of  $\overline{\mathbb{Q}}(z)[Y]_{\delta_1}$ . Thus, there exist an integer  $d \geq 1$  and d vectors of polynomials  $(b_{i,1}(z), \ldots, b_{i,h}) \in \overline{\mathbb{Q}}[z]^h$ ,  $1 \leq i \leq d$ , which are linearly independent over  $\overline{\mathbb{Q}}(z)$  and such that for all  $p_1(z), \ldots, p_h(z) \in \overline{\mathbb{Q}}(z)$ :

<span id="page-19-1"></span>(A.1) 
$$\sum_{j=1}^{h} p_j(z) \mathbf{Y}^{\boldsymbol{\nu}_j} \in \mathcal{I}(\delta_1) \Leftrightarrow \sum_{j=1}^{h} b_{i,j}(z) p_j(z) = 0 \quad \forall i, \ 1 \le i \le d.$$

Since none of the vectors  $(b_{i,1}(z), \ldots, b_{i,h}(z))$  is zero, we can choose the polynomials  $b_{i,j}(z)$  so that for every  $i, 1 \leq i \leq d$ , there exists  $j_i, 1 \leq j_i \leq h$ , such that

(A.2) 
$$b_{i,j_i}(0) \neq 0$$
.

Since these polynomials only depend on  $\delta_1$  (and  $\mathcal{I}$ ), there exists a non-negative integer  $\delta'_1$ , which only depends on  $\delta_1$  (and  $\mathcal{I}$ ), such that they can be written as

<span id="page-19-4"></span>
$$b_{i,j}(z) =: \sum_{\kappa=0}^{\delta'_1} b_{i,j,\kappa} z^{\kappa},$$

where the numbers  $b_{i,j,\kappa}$  belong to  $\overline{\mathbb{Q}}$ . For every integer  $\kappa$  such that  $\kappa > \delta'_1$  or  $\kappa < 0$ , we also set  $b_{i,j,\kappa} := 0$ . Now, let us consider a polynomial  $P(\mathbf{Y}, z) = \sum_{j=1}^h p_j(z) \mathbf{Y}^{\boldsymbol{\nu}_j} \in \overline{\mathbb{Q}}[\mathbf{Y}, z]_{\delta_1, \delta_2}$  and set

$$p_j(z) =: \sum_{\lambda=0}^{\delta_2} p_{j,\lambda} z^{\lambda},$$

where the numbers  $p_{j,\lambda}$  belong to  $\overline{\mathbb{Q}}$ . We also set  $p_{j,\lambda} := 0$  if  $\lambda > \delta_2$  or  $\lambda < 0$ . By (A.1), P belongs to  $\mathcal{I}(\delta_1, \delta_2)$  if and only if

<span id="page-19-2"></span>(A.3) 
$$\sum_{j=1}^{h} \sum_{\kappa=0}^{\delta'_1} b_{i,j,\kappa} p_{j,\gamma-\kappa} = 0, \qquad \forall (\gamma,i), \ 0 \le \gamma \le \delta_2 + \delta'_1, \ 1 \le i \le d.$$

For each  $\delta_2 \geq \delta_1'$ , we let  $V(\delta_1, \delta_2)$  denote the  $\overline{\mathbb{Q}}$ -vector subspace of the dual of  $\overline{\mathbb{Q}}[Y, z]$  spanned by the linear forms (A.4)

<span id="page-19-3"></span>
$$L_{\gamma,i}: \sum_{j=1}^h \sum_{\lambda} p_{j,\lambda} z^{\lambda} \boldsymbol{Y}^{\boldsymbol{\nu}_j} \mapsto \sum_{j=1}^h \sum_{\kappa=0}^{\delta_1'} b_{i,j,\kappa} p_{j,\gamma-\kappa}, \quad \delta_1' \leq \gamma \leq \delta_2, 1 \leq i \leq d.$$

Since in (A.3) and (A.4) the parameter  $\gamma$  runs over the same interval up to a finite set that does not depend on  $\delta_2$ , it follows that

(A.5) 
$$\dim \mathcal{I}^{\perp}(\delta_1, \delta_2) = \dim V(\delta_1, \delta_2) + \mathcal{O}(1),$$

as  $\delta_2$  tends to infinity. For every  $\delta_2 \geq \delta_1'$ , we set

<span id="page-20-2"></span><span id="page-20-0"></span>
$$c(\delta_1, \delta_2) := \dim V(\delta_1, \delta_2 + 1) - \dim V(\delta_1, \delta_2).$$

Frist claim. We have  $c(\delta_1, \delta_2) \geq 1$  for all  $\delta_2 \geq \delta_1$ .

*Proof of the first claim.* Let us observe that, for every  $(\gamma, \lambda, i, j)$ , we have

(A.6) 
$$L_{\gamma,i}(z^{\lambda} \mathbf{Y}^{\nu_j}) = b_{i,j,\gamma-\lambda}.$$

Hence  $L_{\gamma,i}(z^{\delta_2+1}\boldsymbol{Y}^{\boldsymbol{\nu}_j})=0$  for all  $\gamma\leq\delta_2$  and all (i,j), while for every  $i,1\leq i\leq d$ , we infer from (A.6) and (A.2) that  $L_{\delta_2+1,i}(z^{\delta_2+1}\boldsymbol{Y}^{\boldsymbol{\nu}_{j_i}})=b_{i,j_i,0}=b_{i,j_i}(0)\neq 0$ . We deduce that  $L_{\delta_2+1,i}$  does not belong to  $V(\delta_1,\delta_2)$  and hence  $c(\delta_1,\delta_2)\geq 1$ .

Second claim. The sequence  $(c(\delta_1, \delta_2))_{\delta_2 \geq \delta'_1}$  is non-increasing.

Proof of the second claim. Note that, by definition,  $c(\delta_1, \delta_2)$  is equal to the number of linear forms in  $\{L_{\delta_2+1,i}: 1 \leq i \leq d\}$  which are linearly independent over  $V(\delta_1, \delta_2)$ . Let us assume that some of these linear forms, say  $L_{\delta_2+1,i_1}, \ldots, L_{\delta_2+1,i_t}$  are linearly dependent over  $V(\delta_1, \delta_2)$ , that is

$$\sum_{k=1}^{t} \theta_k L_{\delta_2 + 1, i_k} \in V(\delta_1, \delta_2),$$

where  $\theta_1, \ldots, \theta_t$  are algebraic numbers, not all zero. Then we are going to show that we also have

(A.7) 
$$\sum_{k=1}^{t} \theta_k L_{\delta_2 + 2, i_k} \in V(\delta_1, \delta_2 + 1).$$

The second claim follows directly from (A.7).

By assumption, we can write

<span id="page-20-1"></span>
$$\sum_{k=1}^{t} \theta_k L_{\delta_2+1, i_k} = \sum_{\substack{\delta_1' \le \gamma \le \delta_2 \\ 1 < i < d}} \eta_{\gamma, i} L_{\gamma, i},$$

where the  $\eta_{\gamma,i}$  are algebraic numbers. In order to prove (A.7), we show more precisely that

$$\sum_{k=1}^{t} \theta_k L_{\delta_2+2, i_k} = \sum_{\substack{\delta_1' \le \gamma \le \delta_2 \\ 1 \le i \le d}} \eta_{\gamma, i} L_{\gamma+1, i}$$

or, equivalently, that

$$\sum_{k=1}^{t} \theta_k L_{\delta_2+2, i_k}(z^{\lambda} \boldsymbol{Y}^{\boldsymbol{\nu}_j}) = \sum_{\substack{\delta_1' \leq \gamma \leq \delta_2 \\ 1 \leq i \leq d}} \eta_{\gamma, i} L_{\gamma+1, i}(z^{\lambda} \boldsymbol{Y}^{\boldsymbol{\nu}_j}),$$

for all  $(\lambda, j)$ ,  $\lambda \geq 0$ ,  $1 \leq j \leq h$ . If  $\lambda > 0$ , we have

$$\sum_{k=1}^{t} \theta_{k} L_{\delta_{2}+2,i_{k}}(z^{\lambda} \mathbf{Y}^{\boldsymbol{\nu}_{j}}) = \sum_{k=1}^{t} \theta_{k} b_{i_{k},j,\delta_{2}+2-\lambda}$$

$$= \sum_{k=1}^{t} \theta_{k} L_{\delta_{2}+1,i_{k}}(z^{\lambda-1} \mathbf{Y}^{\boldsymbol{\nu}_{j}})$$

$$= \sum_{\substack{\delta'_{1} \leq \gamma \leq \delta_{2} \\ 1 \leq i \leq d}} \eta_{\gamma,i} L_{\gamma,i}(z^{\lambda-1} \mathbf{Y}^{\boldsymbol{\nu}_{j}})$$

$$= \sum_{\substack{\delta'_{1} \leq \gamma \leq \delta_{2} \\ 1 \leq i \leq d}} \eta_{\gamma,i} b_{i,j,\gamma+1-\lambda}$$

$$= \sum_{\substack{\delta'_{1} \leq \gamma \leq \delta_{2} \\ 1 \leq i \leq d}} \eta_{\gamma,i} L_{\gamma+1,i}(z^{\lambda} \mathbf{Y}^{\boldsymbol{\nu}_{j}}).$$

If  $\lambda = 0$ , we have

$$\sum_{k=1}^{t} \theta_k L_{\delta_2 + 2, i_k}(\mathbf{Y}^{\nu_j}) = \sum_{k=1}^{t} \theta_k b_{i_k, j, \delta_2 + 2} = 0$$

and

$$\sum_{\substack{\delta_1' \leq \gamma \leq \delta_2 \\ 1 \leq i \leq d}} \eta_{\gamma,i} L_{\gamma+1,i}(\boldsymbol{Y}^{\boldsymbol{\nu}_j}) = \sum_{\substack{\delta_1' \leq \gamma \leq \delta_2 \\ 1 \leq i \leq d}} \eta_{\gamma,i} b_{i,j,\gamma+1} = 0.$$

This ends the proof of the second claim.

End of the proof of Lemma 2.2. It follows from the two claims that the sequence  $(c(\delta_1, \delta_2))_{\delta_2 \geq \delta'_1}$  is eventually constant. Let  $c(\delta_1) \geq 1$  denote its limit. Then  $c(\delta_1)$  is an integer which does not depend on  $\delta_2$  and we have

$$\dim V(\delta_1, \delta_2) \sim c(\delta_1)\delta_2$$
, as  $\delta_2$  tends to infinity.

By (A.5), we deduce that

$$\dim \mathcal{I}^{\perp}(\delta_1, \delta_2) \sim c(\delta_1)\delta_2$$
, as  $\delta_2$  tends to infinity,

<span id="page-21-0"></span>as wanted.  $\Box$ 

A.2. **Height computations.** In Section 2.3, we obtained an upper bound for the logarithmic Weil height of the algebraic numbers  $P_{v_0}(A_k(\alpha), \alpha^{q^k})$  during Step (LB). To that end, we claimed that the height of the coordinates of  $A_k(\alpha)$  belong to  $\mathcal{O}(q^k)$  as k tends to infinity. We provide here a proof of this claim.

We first recall the definition of the (absolute) logarithmic Weil height of an algebraic number. Let  $\mathbf{k}$  be a number field. The absolute logarithmic height of a projective point  $(\alpha_0 : \cdots : \alpha_n) \in \mathbb{P}_n(\mathbf{k})$  is defined by

$$h(\alpha_0: \dots : \alpha_n) := \frac{1}{[\mathbf{k}:\mathbb{Q}]} \sum_{\nu \in M_{\mathbf{k}}} d_{\nu} \log \max\{|\alpha_0|_{\nu}, \dots, |\alpha_n|_{\nu}\},$$

where  $\nu$  runs over a complete set  $M_{\mathbf{k}}$  of non-equivalent places of  $\mathbf{k}$ ,  $d_{\nu} = [\mathbf{k}_{\nu} : \mathbb{Q}_p]^1$ , and where the absolute values  $|\cdot|_{\nu}$  are normalized so that the product formula holds:

$$\prod_{\nu \in M_{\mathbf{k}}} |x|_{\nu}^{d_{\nu}} = 1, \qquad \forall x \neq 0 \in \mathbf{k}.$$

We also set  $h(\alpha) := h(1 : \alpha)$  for all  $\alpha \in \mathbf{k}$ , so that h(0) = 0. We recall that the height of an algebraic number  $\alpha$  does not depend on the choice of the number field  $\mathbf{k}$  containing it. Let  $\mathcal{S}$  be a finite set of places of  $\mathbf{k}$  containing the Archimedean ones – that is the places such that  $\nu_{|\mathbb{Q}} = \infty$ . An element  $\alpha \in \mathbf{k}$  such that  $|\alpha|_{\nu} \leq 1$  for every  $\nu \in M_{\mathbf{k}} \setminus \mathcal{S}$  is called an  $\mathcal{S}$ -integer. We recall that  $\mathcal{S}$ -integers form a ring and that for every  $\mathcal{S}$ -integer  $\alpha$  one has

<span id="page-22-3"></span>(A.8) 
$$h(\alpha) = \frac{1}{[\mathbf{k} : \mathbb{Q}]} \sum_{\nu \in \mathcal{S}} d_{\nu} \log \max\{1, |\alpha|_{\nu}\}.$$

For every  $k \geq 0$ , we set  $A_k(z) =: (a_{i,j}^{(k)}(z))_{1 \leq i,j \leq m}$ , so that  $A(z) = (a_{i,j}^{(1)}(z))_{1 \leq i,j \leq m}$ .

**Lemma A.1.** Let  $\mathbf{k}$  denote the number field generated over  $\mathbb{Q}$  by  $\alpha$  and the coefficients of the rational functions that form the coordinates of A(z). Then there exists a positive real number  $\gamma$  such that for every integers k, i, and j,  $k \geq 0$ ,  $1 \leq i, j \leq m$ ,  $a_{i,j}^{(k)}(\alpha)$  belongs to  $\mathbf{k}$  and  $h(a_{i,j}^{(k)}(\alpha)) \leq \gamma q^k$ .

Proof. A straightforward induction using the relation

<span id="page-22-1"></span>(A.9) 
$$A_{k+1}(z) = A_k(z)A(z^{q^k})$$

shows that all the coefficients  $a_{i,j}^{(k)}(\alpha)$  belong to **k**.

We first assume that A(z) has coefficients in  $\overline{\mathbb{Q}}[z]$ . There exists a finite set of places  $\mathcal{S}$  of  $\mathbf{k}$  (containing the Archimedean ones) such that all the coefficients of all the coordinates of A(z) and  $\alpha$  are  $\mathcal{S}$ -integers. Then, it follows from (A.9) that all the numbers  $a_{i,j}^{(k)}(\alpha)$  are also  $\mathcal{S}$ -integers (since the latter form a ring). Let  $\nu$  be an element of  $\mathcal{S}$ . There exists a positive real number  $\gamma_1(\nu) \geq 1$  that does not depend on k such that

$$|a_{i,j}^{(1)}(\alpha^{q^k})|_{\nu} \le e^{\gamma_1(\nu)q^k}, \quad \forall k \ge 0, 1 \le i, j \le m.$$

Set  $\gamma_1 := \max\{\gamma_1(\nu) : \nu \in \mathcal{S}\}.$ 

Let us prove by induction on k that for all  $\nu \in \mathcal{S}$ :

(A.10) 
$$|a_{i,j}^{(k)}(\alpha)|_{\nu} \le e^{\gamma_2 q^k}, \quad \forall k \ge 0, 1 \le i, j \le m,$$

where  $\gamma_2 := \gamma_1 + \log m$ . The result is trivial for k = 0, since  $A_0(z) = I_m$ . Let us assume that the result holds for some  $k \geq 0$ . We infer from (A.9) that

<span id="page-22-2"></span>
$$a_{i,j}^{(k+1)}(\alpha) = \sum_{\ell=1}^{m} a_{i,\ell}^{(k)}(\alpha) a_{\ell,j}^{(1)}(\alpha^{q^k}).$$

<span id="page-22-0"></span><sup>&</sup>lt;sup>1</sup>Here we let  $\mathbf{k}_{\nu}$  denote the completion of  $\mathbf{k}$  with respect to  $\nu$  and  $\nu|_{\mathbb{Q}} = p$ , with the convention that if  $\nu|_{\mathbb{Q}} = \infty$  then  $\mathbb{Q}_p = \mathbb{R}$  and  $\mathbf{k}_{\nu}$  is either  $\mathbb{R}$  if the place is real or  $\mathbb{C}$  if the place is complex.

It follows that

$$|a_{i,j}^{(k+1)}(\alpha)|_{\nu} \leq \sum_{\ell=1}^{m} |a_{i,\ell}^{(k)}(\alpha)|_{\nu} |a_{\ell,j}^{(1)}(\alpha^{q^{k}})|_{\nu}$$

$$\leq me^{(\gamma_{1}+\gamma_{2})q^{k}}$$

$$\leq e^{\gamma_{2}q^{k+1}}.$$

This proves (A.10). We deduce from (A.8) that

$$h(a_{i,j}^{(k)}(\alpha)) = \frac{1}{[\mathbf{k}:\mathbb{Q}]} \sum_{\nu \in \mathcal{S}} d_{\nu} \log \max\{1, |a_{i,j}^{(k)}(\alpha)|_{\nu}\}$$

$$\leq \gamma_{3} q^{k},$$

where  $\gamma_3 := \frac{\gamma_2}{[\mathbf{k}:\mathbb{Q}]} \sum_{\nu \in \mathcal{S}} d_{\nu}$ . Taking  $\gamma := \gamma_3$ , this proves the lemma when A(z) has polynomial coefficients.

We prove now the general case where the coordinates of A(z) are rational functions. Let  $b(z) \in \overline{\mathbb{Q}}[z]$  denote the least common multiple of the denominators of the coordinates of A(z). Hence the matrix b(z)A(z) has coefficients in  $\overline{\mathbb{Q}}[z]$ . For every  $k \geq 0$ , we set

(A.11) 
$$b_k(z) := b(z)b(z^q)\cdots b(z^{q^{k-1}})$$

so that  $b_0(z) = 1$ ,  $b_1(z) = b(z)$ , and the matrix  $b_k(z)A_k(z)$  has coefficients in  $\overline{\mathbb{Q}}[z]$ . It follows from the first part of the proof that the height of the coordinates of the matrix  $b_k(\alpha)A_k(\alpha)$  is at most  $\gamma_4q^k$ , for some positive real number  $\gamma_4$  which does not depend on k. Using (2.32) and (2.33), we obtain that  $h(b(\alpha^{q^k})) = \mathcal{O}(q^k)$  as k tends to infinity. By (2.32), we deduce that there exists a real number  $\gamma_5 > 0$  such that

$$h(b_k(\alpha)) \le \gamma_5 q^k, \quad \forall k \ge 0.$$

Finally, (2.32) implies that

$$h(a_{i,j}^{(k)}(\alpha)) \le (\gamma_4 + \gamma_5)q^k$$

<span id="page-23-1"></span>and the lemma holds with  $\gamma := \gamma_4 + \gamma_5$ .

A.3. Kronecker product. For the sake of completeness, we provide a proof of the basic properties that we used about Kronecker product in Section 3.

<span id="page-23-0"></span>Lemma A.2. The following properties hold.

- (i) If A,B, C, and D are matrices such that the products AB and CD are well-defined, then  $(AB) \otimes (CD) = (A \otimes C)(B \otimes D)$ .
- (ii) If A and B are two square matrices respectively of size m and n, then

$$\det(A \otimes B) = (\det A)^n (\det B)^m.$$

In particular, if A is a square matrix of size m and  $d \ge 1$  is an integer, then

$$\det A^{\otimes d} = (\det A)^{md}.$$

*Proof.* Let us first prove (i). Set  $A := (a_{i,j})_{i,j}$  and  $B := (b_{j,k})_{j,k}$ . Then we have the block matrix decompositions

$$A \otimes C = (a_{i,j}C)_{i,j}$$
, and  $B \otimes D = (b_{j,k}D)_{j,k}$ .

According to this block decomposition, the (i,k)th block of  $(A \otimes C)(B \otimes D)$  is

$$\sum_{j} a_{i,j} b_{j,k} CD.$$

In the mean time,  $AB = (\sum_j a_{i,j} b_{j,k})_{i,k}$  and thus, the (i,k)th block of  $(AB) \otimes (CD)$  is precisely  $\sum_j a_{i,j} b_{j,k} CD$ .

Now, let us prove (ii). Consider the matrix  $A \otimes I_n$ . After a suitable permutation of the rows and the columns, one obtains the matrix  $I_n \otimes A$ , which is a block diagonal matrix. Hence

$$\det(A \otimes I_n) = \det(I_n \otimes A) = (\det A)^n.$$

Similarly,  $\det(\mathbf{I}_m \otimes B) = (\det B)^m$ . We infer from (i) that

$$A \otimes B = (AI_m) \otimes (I_n B) = (A \otimes I_n)(I_m \otimes B)$$
.

Hence

$$\det(A \otimes B) = \det(I_n \otimes A) \det(I_m \otimes B) = (\det A)^n (\det B)^m$$

<span id="page-24-0"></span>as wanted. The last property follows now by induction on d.

A.4. Hilbert's theorem about transcendence degree. In Section 3, we use a result of Hilbert to deduce Theorem 1.1 from Theorem 1.2. Let  $\mathbb{K}$  be a field,  $\mathbb{L}$  be a field extension of  $\mathbb{K}$ ,  $\xi_1, \ldots, \xi_m \in \mathbb{L}$ , and  $\varphi(d)$  denote the dimension of the  $\mathbb{K}$ -vector space formed by the polynomials in  $\xi_1, \ldots, \xi_m$  of total degree at most d. Hilbert's theorem states that  $\varphi(d)$  is a polynomial with degree  $t := \operatorname{tr.deg}_{\mathbb{K}}(\xi_1, \ldots, \xi_m)$  for all d large enough. As mentionned in Remark 4.1, we do not need the full strength of Hilbert's theorem. The following elementary lemma is indeed sufficient to deduce Theorem 1.1.

**Lemma A.3.** We continue with the notation above. There exist two positive real numbers  $\gamma_1$  and  $\gamma_2$  that does not depend on d and such that

$$\gamma_1 d^t \le \varphi(d) \le \gamma_2 d^t, \quad \forall d \ge 1.$$

*Proof.* Suppose first that t = 0. Then,  $\mathbb{K}(\xi_1, \dots, \xi_m)$  is a finitely generated extension of  $\mathbb{K}$  which is algebraic over  $\mathbb{K}$ . It follows that it has finite degree, say  $\delta$ , over  $\mathbb{K}$ . Then, for any d,

$$1 \le \varphi(d) \le \delta$$
.

Taking  $\gamma_1 = 1$  and  $\gamma_2 = \delta$ , this proves the lemma when t = 0. Suppose now that  $t \geq 1$ . Without any loss of generality, we can assume that  $\xi_1, \ldots, \xi_t$  are algebraically independent over  $\mathbb{K}$ .

We first prove the lower bound. By assumption, all the monomials in  $\xi_1, \ldots, \xi_t$  are linearly independent over  $\mathbb{K}$ . Since there are  $\binom{d+t}{t}$  distinct monomials in  $\xi_1, \ldots, \xi_t$  of degree at most d, we obtain that

$$\varphi(d) \ge \binom{d+t}{t} \ge \frac{d^t}{t!}.$$

Taking  $\gamma_1 = (t!)^{-1}$ , we obtain the expected lower bound.

Now, let us prove the upper bound by induction on  $m \geq t$ , the integer t being fixed. Suppose that m = t, then

$$\varphi(d) = {d+t \choose t} \le (t+1)d^t$$
.

We assume now that m > t and that the upper bound holds when considering m-1 elements in  $\mathbb{L}$ . By assumption,  $\xi_m$  is algebraic over  $\mathbb{K}(\xi_1,\ldots,\xi_{m-1})$ . We first prove the case where  $\xi_m$  is integer over  $\mathbb{K}[\xi_1,\ldots,\xi_{m-1}]$ . In that case, there exist an integer  $\delta \geq 1$  and polynomials  $P_0,\ldots,P_{\delta-1} \in \mathbb{K}[X_1,\ldots,X_{m-1}]$  such that

$$\xi_m^{\delta} = \sum_{i=0}^{\delta-1} P_i(\xi_1, \dots, \xi_{m-1}) \xi_m^i.$$

Let  $d_0$  denote the maximum of the degree of  $P_0, \ldots, P_{\delta-1}$ . Let  $d \geq \delta$ , then any polynomial of degree at most d in  $\xi_1, \ldots, \xi_m$  can be decomposed as

$$Q_0(\xi_1,\ldots,\xi_{m-1}) + Q_1(\xi_1,\ldots,\xi_{m-1})\xi_m + \cdots + Q_{\delta-1}(\xi_1,\ldots,\xi_{m-1})\xi_m^{\delta-1},$$

where  $Q_1, \ldots, Q_{\delta-1}$  are polynomials of degree at most  $(1+d_0)d$ . By induction, there exists a positive number  $\gamma$  such that there are at most

$$\gamma((1+d_0)d)^t$$

linearly independent polynomials in  $\xi_1, \ldots, \xi_{m-1}$  whose degree is at most  $(1+d_0)d$ . Setting  $\gamma_2 := \delta \gamma (1+d_0)^t$ , we obtain the expected upper bound when  $\xi_m$  is integer over  $\mathbb{K}[\xi_1, \ldots, \xi_{m-1}]$ .

In the general case, there exists a polynomial  $p \in \mathbb{K}[X_1, \ldots, X_{m-1}]$  such that  $p(\xi_1, \ldots, \xi_{m-1})\xi_m$  is integer over  $\mathbb{K}[\xi_1, \ldots, \xi_{m-1}]$ . Let  $d_1$  denote the degree of p. Then the multiplication by  $p(\xi_1, \ldots, \xi_{m-1})^d$  induces an injection between the vector space of polynomials of degree at most d in  $\xi_1, \ldots, \xi_m$  and the vector space of polynomials of degree at most  $d(d_1 + 1)$  in  $\xi_1, \ldots, \xi_{m-1}, p(\xi_1, \ldots, \xi_{m-1})\xi_m$ . The dimension of the latter is at most

$$\gamma (d_1 + 1)^t d^t$$

for some  $\gamma > 0$ , since  $p(\xi_1, \dots, \xi_{m-1})\xi_m$  is integer over  $\mathbb{K}[\xi_1, \dots, \xi_{m-1}]$ . Setting  $\gamma_2 := \gamma(d_1 + 1)^t$ , we obtain the expected upper bound.

## References

- <span id="page-25-1"></span>[1] B. Adamczewski et C. Faverjon, Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques, Proc. London Math. Soc. 115 (2017), 55–90.
- <span id="page-25-2"></span>[2] B. Adamczewski et C. Faverjon, Méthode de Mahler, transcendance et relations linéaires: aspects effectifs, J. Théor. Nombres Bordeaux 30 (2018), 557–573.
- <span id="page-25-0"></span>[3] B. Adamczewski and C. Faverjon, Mahler's method in several variables and finite automata, preprint 2020, arXiv:2012.08283 [math.NT], 52 pp.
- [4] B. Adamczewski et C. Faverjon, A new proof of Nishioka's theorem in Mahler's method, preprint 2022, arXiv: [math.NT], 27 pp.
- <span id="page-25-3"></span>[5] Y. André, Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité, Annals of Math. 151 (2000), 705–740.
- <span id="page-25-4"></span>[6] Y. André, Séries Gevrey de type arithmétique II. Transcendance sans transcendance, Annals of Math. 151 (2000), 741–756.
- <span id="page-25-5"></span>[7] Y. André, Solution algebras of differential equations and quasi-homogeneous varieties: a new differential Galois correspondence, Ann. Sci. Éc. Norm. Supér. 47 (2014), 449–467.

- <span id="page-26-5"></span>[8] F. Beukers, A refined version of the Siegel–Shidlovskii theorem, Annals of Math. 163 (2006), 369–379.
- <span id="page-26-1"></span>[9] P. Dumas, Récurrences mahlériennes, suites automatiques, études asymptotiques, Thèse de doctorat, Université de Bordeaux I, Talence, 1993.
- <span id="page-26-15"></span><span id="page-26-8"></span>[10] N. I. Fel'dman and Yu. V. Nesterenko, Transcendental numbers. Number theory IV, Encyclopaedia Math. Sci. 44, Springer, Berlin, 1998.
- [11] G. Fernandes, Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka, Ann. Inst. Fourier (Grenoble) 68 (2018), 2553–2580.
- <span id="page-26-18"></span>[12] R. A. Horn and C. R. Johnson, Topics in matrix analysis, Cambridge University Press, Cambridge, 1994.
- <span id="page-26-11"></span>[13] K. K. Kubota, On the algebraic independence of holomorphic solutions of certain functional equations and their values, Math. Ann. 227 (1977), 9–50.
- <span id="page-26-16"></span>[14] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer-Verlag, New York, 2002.
- <span id="page-26-12"></span>[15] J. H. Loxton and A. J. van der Poorten, Arithmetic properties of the solutions of a class of functional equations, J. reine angew. Math. 330 (1982), 159–172.
- <span id="page-26-10"></span>[16] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendente Funktionen, Math. Z. 32 (1930), 545–585.
- <span id="page-26-6"></span>[17] L. Naguy and T. Szamuely, A general theory of André's solution algebras, Ann. Inst. Fourier (Grenoble) 70 (2020), 2003–2129.
- <span id="page-26-7"></span>[18] Yu. V. Nesterenko, Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers (Russian), Izv. Akad. Nauk SSSR Ser. Mat. 41 (1977), 253–284, 477.
- <span id="page-26-13"></span><span id="page-26-3"></span>[19] Ku. Nishioka, New approach in Mahler's method, J. reine angew. Math. 407 (1990), 202–219.
- [20] Ku. Nishioka, Algebraic independence by Mahler's method and S-unit equations, Compos. Math. 92 (1994), 87–110.
- <span id="page-26-14"></span>[21] Ku. Nishioka, Algebraic independence of Mahler functions and their values, Tohoku Math. J. 48 (1996), 51–70.
- <span id="page-26-0"></span>[22] P. Philippon, Groupes de Galois et nombres automatiques, J. Lond. Math. Soc. 92 (2015), 596–614.
- <span id="page-26-9"></span>[23] P. Philippon, Critères pour l'indépendance algébrique, Publ. Math. Inst. Hautes Études Sci. 64 (1986), 5–52.
- <span id="page-26-2"></span>[24] B. Randé, Équations fonctionnelles de Mahler et applications aux suites p-régulières, Thèse de doctorat, Université de Bordeaux I, Talence, 1992.
- <span id="page-26-4"></span>[25] A. B. Shidlovskii, Transcendental numbers, De Gruyter Studies in Mathematics 12, Walter de Gruyter & Co., Berlin, 1989.
- <span id="page-26-17"></span>[26] M. Waldschmidt, Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential function in several variables, Grundlehren der Mathematischen Wissenschaften 326, Springer-Verlag, Berlin, 2000.
- <span id="page-26-19"></span>[27] O. Zariski and P. Samuel, Commutative algebra II, Graduate Texts in Math. 29 Springer-Verlag, New York-Heidelberg, 1975.

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France

Email address: Boris.Adamczewski@math.cnrs.fr

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France

Email address: faverjon@math.univ-lyon1.fr