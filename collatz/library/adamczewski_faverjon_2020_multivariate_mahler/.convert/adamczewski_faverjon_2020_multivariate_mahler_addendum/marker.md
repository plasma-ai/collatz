## ADDENDUM TO: MAHLER'S METHOD IN SEVERAL VARIABLES AND FINITE AUTOMATA

## BORIS ADAMCZEWSKI AND COLIN FAVERJON

The aim of this note is to prove the following extension of one of the main results of [2] concerning the algebraic independence of values of M-functions at multiplicatively independent algebraic points. We retain the notations introduced in [2].

<span id="page-0-0"></span>**Theorem A.1.** Let  $r \geq 1$  be an integer and  $\mathbb{K} \subseteq \overline{\mathbb{Q}}$  be a field. For every integer i,  $1 \leq i \leq r$ , we let  $q_i \geq 2$  be an integer,  $f_i(z) \in \mathbb{K}[[z]]$  be an  $M_{q_i}$ -function, and  $\alpha_i \in \mathbb{K}$ ,  $0 < |\alpha_i| < 1$ , be such that  $f_i(z)$  is well-defined at  $\alpha_i$ . Let us assume that the numbers  $\alpha_1, \ldots, \alpha_r$  are pairwise multiplicatively independent. Then  $f_1(\alpha_1), f_2(\alpha_2), \ldots, f_r(\alpha_r)$  are algebraically independent over  $\overline{\mathbb{Q}}$ , unless one of them belongs to  $\mathbb{K}$ .

Theorem A.1 strengthens part (i) of [2, Theorem 1.1] in which a stronger condition was required: the points  $\alpha_i$  had to be (globally) multiplicatively independent and not just pairwise multiplicatively independent. For instance, assuming that  $f_1(z), f_2(z)$  and  $f_3(z)$  are M-functions that take transcendental values at  $\frac{1}{2}, \frac{1}{5}$  and  $\frac{1}{10}$  respectively, Theorem A.1 implies that these three numbers are algebraically independent, while [2, Theorem 1.1] could not apply.

We deduce from Theorem A.1 the following generalization of [2, Theorem 2.3].

<span id="page-0-1"></span>**Theorem A.2.** Let  $r \geq 1$  be an integer. Let  $b_1, \ldots, b_r$  be pairwise multiplicatively independent positive integers, and, for every  $i, 1 \leq i \leq r$ , let  $x_i$  be a real number that is automatic in base  $b_i$ . Then the numbers  $x_1, \ldots, x_r$  are algebraically independent over  $\overline{\mathbb{Q}}$ , unless one of them is rational.

We omit the proof of Theorem A.2 as it can be deduced from Theorem A.1, just as [2, Theorem 2.3] can be deduced from [2, Theorem 1.1].

The rest of this note is devoted to the proof of Theorem A.1. As with the proof of [2, Theorem 1.1], it mainly relies on some of the general results concerning Mahler's method in several variables proved in [2] (e.g., Corollary 3.5, Corollary 3.9, and Theorem 5.9). The main novelty is the use of a trick introduced by Loxton and van der Poorten [3] in this framework to deal with values of Mahler functions at certain points with multiplicatively dependent coordinates.

## 1. Proof of Theorem A.1

In order to prove Theorem A.1, we first need three auxiliary results.

This project has received funding from the European Research Council (ERC) under the European Union's Horizon 2020 research and innovation programme under the Grant Agreement No 648132.

1.1. Auxiliary results. Our first auxiliary result is a lemma concerning algebraic numbers, on which Loxton and van der Poorten's trick is based.

<span id="page-1-1"></span>**Lemma A.3.** Let  $\alpha_1, \ldots, \alpha_r \in \overline{\mathbb{Q}}$  be algebraic numbers such that  $0 < |\alpha_i| < 1$  for every  $i, 1 \le i \le r$ . Then there exist multiplicatively independent algebraic numbers  $\beta_1, \ldots, \beta_t \in \overline{\mathbb{Q}}$ ,  $0 < |\beta_j| < 1$ ,  $1 \le j \le t$ , roots of unity  $\zeta_1, \ldots, \zeta_r$ , and nonnegative integers  $\mu_{i,j}$ ,  $1 \le i \le r$ ,  $1 \le j \le t$ , such that

$$\alpha_i = \zeta_i \prod_{j=1}^t \beta_j^{\mu_{i,j}}, \quad \forall i, 1 \le i \le r.$$

*Proof.* This is [3, Lemma 3] (see also [4, Lemma 3.4.9]).

Our second auxiliary result is the following result about M-functions.

<span id="page-1-2"></span>**Lemma A.4.** Let  $q \geq 2$  be an integer, f(z) be an  $M_q$ -function and  $\zeta$  be a root of unity. Then  $f(\zeta z)$  is also an  $M_q$ -function.

Proof. We first recall that the set of  $M_q$ -functions is a ring containing  $\overline{\mathbb{Q}}(z) \cap \overline{\mathbb{Q}}[[z]]$  and that, given any positive integer  $\ell$ , a power series is an  $M_q$ -function if and only if it is an  $M_{q^\ell}$ -function. Let k be such that  $\zeta_0 := \zeta^{q^k}$  has order coprime with q. Then there exists a positive integer  $\ell$  such that  $\zeta_0^{q^\ell} = \zeta_0$ . Since f(z) is also an  $M_{q^\ell}$ -function, we deduce that  $f(\zeta_0 z)$  is an  $M_{q^\ell}$ -function and hence an  $M_q$ -function. The same argument applies to any power of  $\zeta_0$ , so that  $f(\zeta_0^i z)$  is an  $M_q$ -function for every integer  $i \geq 0$ . Given a positive integer j, substituting z with  $z^{q^{jk}}$  and taking  $i := q^{k(j-1)}$ , we thus deduce that  $f((\zeta z)^{q^{jk}})$  is an  $M_q$ -function. Now, substituting  $\zeta z$  to z in the minimal  $q^k$ -Mahler equation satisfied by f(z), we can write  $f(\zeta z)$  as a linear combination over  $\overline{\mathbb{Q}}(z)$  of the series  $f((\zeta z)^{q^{jk}})$ ,  $j \in \{1, \ldots, r\}$ , where r is the order of this minimal equation. Since  $f(\zeta z)$  is a power series, we can ensure that  $f(\zeta z)$  can in fact be written as a linear combination over  $\overline{\mathbb{Q}}(z) \cap \overline{\mathbb{Q}}[[z]]$  of some  $M_q$ -functions. It therefore follows that  $f(\zeta z)$  is an  $M_q$ -function, as wanted.  $\square$ 

Our third auxiliary result is about algebraic independence of power series.

<span id="page-1-0"></span>**Lemma A.5.** Let r and t be two positive integers,  $\mu_1, \ldots, \mu_r \in \mathbb{N}^t$  be vectors that are pairwise linearly independent over  $\mathbb{Q}$ , and, for every i,  $1 \leq i \leq r$ , let  $m_i$  be a positive integer and  $f_{i,1}(z), \ldots, f_{i,m_i}(z) \in \overline{\mathbb{Q}}[[z]]$ . Let  $\mathbf{z} := (z_1, \ldots, z_t)$  be a vector of indeterminates. Then

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z})}(f_{i,j}(\boldsymbol{z}^{\boldsymbol{\mu}_i}) : 1 \leq i \leq r, \ 1 \leq j \leq m_i)$$

$$= \sum_{i=1}^r \operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z})}(f_{i,j}(\boldsymbol{z}) : 1 \leq j \leq m_i).$$

We recall that  $\mathbf{z}^{\boldsymbol{\mu}_j} := \prod_{i=1}^t z_i^{\mu_{i,j}}$ . In order to prove Lemma A.5, we first need to establish a simple result about cones in  $\mathbb{R}^t$ . We define the convex cone  $\mathcal{C}$  spanned by some vectors  $\boldsymbol{\mu}_1, \dots, \boldsymbol{\mu}_r \in \mathbb{R}^t$  as the set

$$C := \{a_1 \mu_1 + \dots + a_r \mu_r : a_1, \dots, a_r \in \mathbb{R}_{>0}\}.$$

A basis of  $\mathcal{C}$  is a minimal set of vectors in  $\mathbb{R}^t$  such that the convex cone spanned by these vectors is  $\mathcal{C}$ .

<span id="page-2-3"></span>**Lemma A.6.** Let  $\mu_1, \ldots, \mu_r \in \mathbb{N}^t$  be pairwise linearly independent over  $\mathbb{Q}$  and  $\mathcal{C}$  denote the convex cone spanned by  $\mu_1, \ldots, \mu_r$ . Let us assume that  $\{\mu_1, \ldots, \mu_s\}$  is a basis of  $\mathcal{C}$ , for some  $1 \leq s \leq r$ . Then,  $\mu_1$  does not belong to the convex cone  $\mathcal{C}^{\circ}$  spanned by  $\mu_2, \ldots, \mu_r$ . Furthermore, for any  $\lambda \in \mathbb{N}^t$  and any finite set  $\Gamma \subset \mathbb{N}^t$ , the intersection

<span id="page-2-0"></span>
$$(\lambda + \mathbb{N}\mu_1) \cap (\Gamma + \mathcal{C}^{\circ})$$

is finite.

*Proof.* Let us start with the first part of the proof. We first note that, since the vector  $\mu_1, \ldots, \mu_r$  are pairwise linearly independent over  $\mathbb{Q}$ ,  $\mu_1$  is a nonzero vector. By assumption, for every  $i, s < i \leq r$ , there exist nonnegative real numbers  $\lambda_{i,j}$ ,  $1 \leq j \leq s$ , such that

(1.1) 
$$\boldsymbol{\mu}_i = \sum_{j=1}^s \lambda_{i,j} \boldsymbol{\mu}_j.$$

Let us assume by contradiction that  $\mu_1$  belongs to the convex cone spanned by  $\mu_2, \ldots, \mu_r$ . Then, there exist nonnegative real numbers  $\theta_2, \ldots, \theta_r$  such that

(1.2) 
$$\boldsymbol{\mu}_1 = \sum_{j=2}^r \theta_j \boldsymbol{\mu}_j.$$

We deduce from (1.1) and (1.2) that

<span id="page-2-1"></span>
$$\mu_1 = \sum_{j=2}^s \theta_j \mu_j + \sum_{i=s+1}^r \theta_i \sum_{j=1}^s \lambda_{i,j} \mu_j$$

$$= \left(\sum_{i=s+1}^r \theta_i \lambda_{i,1}\right) \mu_1 + \sum_{j=2}^s \left(\theta_j + \sum_{i=s+1}^r \theta_i \lambda_{i,j}\right) \mu_j$$

and hence

$$\left(1 - \sum_{i=s+1}^{r} \theta_i \lambda_{i,1}\right) \boldsymbol{\mu}_1 = \sum_{i=2}^{s} \left(\theta_j + \sum_{i=s+1}^{r} \theta_i \lambda_{i,j}\right) \boldsymbol{\mu}_j.$$

On the one hand, if  $1 - \sum_{i=s+1}^r \theta_i \lambda_{i,1} > 0$ , then  $\boldsymbol{\mu}_1$  would belong to the convex cone generated by  $\boldsymbol{\mu}_2, \dots, \boldsymbol{\mu}_s$ , which would contradict the fact that  $\{\boldsymbol{\mu}_1, \dots, \boldsymbol{\mu}_s\}$  is a basis of  $\mathcal{C}$ . On the other hand, if  $1 - \sum_{i=s+1}^r \theta_i \lambda_{i,1} < 0$ , since  $\boldsymbol{\mu}_1 \neq 0$ , at least one of the coordinates of  $\boldsymbol{\mu}_1$  would be negative, which is impossible. Hence  $1 - \sum_{i=s+1}^r \theta_i \lambda_{i,1} = 0$  and we deduce that

<span id="page-2-2"></span>(1.3) 
$$\theta_j + \sum_{i=s+1}^r \theta_i \lambda_{i,j} = 0, \quad \forall j, \ 2 \le j \le s.$$

Since all these numbers are nonnegative, we first observe that  $\theta_j = 0$ , for every  $j \in \{2, ..., s\}$ . Since  $\mu_1$  is nonzero, we infer from (1.2) the existence of  $i_0 > s$  such that  $\theta_{i_0} \neq 0$ . Then, we deduce from (1.3) that  $\lambda_{i_0,j} = 0$  for every  $j \in \{2, ..., s\}$ . Thus, it follows from (1.1) that  $\mu_{i_0} = \lambda_{i_0,1}\mu_1$ , providing a contradiction with the fact that  $\mu_1, ..., \mu_r$  are pairwise linearly independent over  $\mathbb{Q}$ . This concludes the first part of the proof.

We now turn to the second part. Let  $\lambda \in \mathbb{N}^t$  and  $\Gamma$  be a finite subset of  $\mathbb{N}^t$ . Let  $d := \inf_{\kappa \in \mathcal{C}^{\circ}} |\mu_1 - \kappa|$  denote the distance between  $\mu_1$  and  $\mathcal{C}^{\circ}$ . Since we just proved that  $\mu_1$  does not belong to  $\mathcal{C}^{\circ}$ , we easily deduce that d > 0. Set

$$B := \max\{|\boldsymbol{\gamma}| + |\boldsymbol{\lambda}| : \boldsymbol{\gamma} \in \Gamma\}.$$

Let  $k \in \mathbb{N}$  be such that  $\lambda + k\mu_1 \in \Gamma + \mathcal{C}^{\circ}$ . Then

$$\lambda + k\mu_1 = \gamma + \mu \,,$$

for some  $\gamma \in \Gamma$  and  $\mu \in \mathcal{C}^{\circ}$ . Since  $\mu/k \in \mathcal{C}^{\circ}$ , it follows that

$$\frac{B}{k} \ge \frac{|\gamma - \lambda|}{k} = \left| \mu_1 - \frac{\mu}{k} \right| \ge d$$

and hence  $k \leq B/d$ . We deduce that

$$(\boldsymbol{\lambda} + \mathbb{N}\boldsymbol{\mu}_1) \cap (\Gamma + \mathcal{C}^{\circ}) \subset \{\boldsymbol{\lambda} + k\boldsymbol{\mu}_1 \,:\, 0 \leq k \leq B/d\}\,.$$

In particular, it is a finite set.

Proof of Lemma A.5. We argue by induction on r. When r=1, there is nothing to prove. We now assume that  $r\geq 2$  and that the result is proven for r-1. Up to reordering the indices, we can assume that  $\{\mu_1,\ldots,\mu_s\}$  is a basis of the cone  $\mathcal C$  spanned by  $\mu_1,\ldots,\mu_r$ , for some  $s\leq r$ . According to our induction hypothesis, we only have to prove that

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z})}(f_{i,j}(\boldsymbol{z}^{\boldsymbol{\mu}_i}) : 1 \leq i \leq r, 1 \leq j \leq m_i)$$

$$= \operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z})}(f_{1,j}(\boldsymbol{z}) : 1 \leq j \leq m_1)$$

$$+ \operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z})}(f_{i,j}(\boldsymbol{z}^{\boldsymbol{\mu}_i}) : 2 \leq i \leq r, 1 \leq j \leq m_i).$$

We are going to prove the following stronger fact: for any  $g_1(z), \ldots, g_m(z) \in \overline{\mathbb{Q}}[[z]]$  that are linearly independent over  $\overline{\mathbb{Q}}(z)$ , the power series

$$g_1(\boldsymbol{z}^{\boldsymbol{\mu}_1}), \dots, g_m(\boldsymbol{z}^{\boldsymbol{\mu}_1}) \in \overline{\mathbb{Q}}[[\boldsymbol{z}]]$$

are linearly independent over the ring  $\mathbb{A} := \overline{\mathbb{Q}}[[z^{\mu_2}, \dots, z^{\mu_r}]][z]$ .

Let  $g_1(z), \ldots, g_m(z) \in \overline{\mathbb{Q}}[[z]]$  be linearly independent over  $\overline{\mathbb{Q}}(z)$  and let us assume by contradiction that the series  $g_1(z^{\mu_1}), \ldots, g_m(z^{\mu_1})$  are linearly dependent over  $\mathbb{A}$ . Then, there exist  $h_1(z), \ldots, h_m(z) \in \mathbb{A}$ , not all zero, such that

(1.4) 
$$h_1(z)g_1(z^{\mu_1}) + \cdots + h_m(z)g_m(z^{\mu_1}) = 0.$$

Let  $\mathcal{C}^{\circ}$  denote the convex cone spanned by  $\mu_2, \ldots, \mu_r$ . By definition of  $\mathbb{A}$ , there exists a finite set  $\Gamma \subset \mathbb{N}^t$  such that the support of each  $h_i(z)$  is included in  $\Gamma + \mathcal{C}^{\circ}$ . Thus, we can write

<span id="page-3-0"></span>
$$h_i(\boldsymbol{z}) = \sum_{\boldsymbol{\kappa} \in \Gamma + \mathcal{C}^{\circ}} h_{i,\boldsymbol{\kappa}} \boldsymbol{z}^{\boldsymbol{\kappa}}, \qquad \forall i, 1 \leq i \leq m.$$

We also set  $h_{i,\kappa} := 0$  when  $\kappa \notin \Gamma + \mathcal{C}^{\circ}$ . Considering the equivalence relation on  $\mathbb{N}^t$  defined by  $\lambda_1 \sim \lambda_2$  if  $\lambda_1 - \lambda_2 \in \mathbb{Z}\mu_1$ , we can defined a set  $\Lambda \subset \mathbb{N}^t$ by picking the vector of smallest norm in each equivalence class, so that  $\mathbb{N}^t$ can be written as the disjoint union  $\bigsqcup_{\lambda \in \Lambda} (\lambda + \mathbb{N}\mu_1)$ . For every  $\lambda \in \Lambda$ , set  $\Gamma_{\lambda} := (\Gamma + \mathcal{C}^{\circ}) \cap (\lambda + \mathbb{N}\mu_1)$ . It follows from Lemma A.6 that all the sets  $\Gamma_{\lambda}$  are finite. Since the sets  $\Gamma_{\lambda}$ ,  $\lambda \in \Lambda$ , form a partition of  $\Gamma + \mathcal{C}^{\circ}$ , and since every element of  $\Gamma_{\lambda}$  can be written  $\lambda + n\mu_1$  for some  $n \in \mathbb{N}$ , we have a decomposition of the form

$$h_i(z) = \sum_{\lambda \in \Lambda} z^{\lambda} a_{i,\lambda}(z^{\mu_1}), \quad \forall i, 1 \leq i \leq m,$$

where  $a_{i,\lambda}(z) := \sum_{n=0}^{\infty} h_{i,\lambda+n\mu_1} z^n$ . Since all the sets  $\Gamma_{\lambda}$  are finite, the  $a_{i,\lambda}(z)$  are in fact polynomials. Since the sets  $\lambda + \mathbb{N}\mu_1$ ,  $\lambda \in \Lambda$ , are disjoint, identifying the powers of z that belong to  $\lambda + \mathbb{N}\mu_1$  in (1.4) leads to

$$\sum_{i=1}^{m} a_{i,\lambda}(z)g_i(z) = 0, \quad \forall \lambda \in \Lambda.$$

Since the power series  $g_1(z), \ldots, g_m(z)$  are linearly independent over  $\overline{\mathbb{Q}}(z)$ , we deduce that  $a_{i,\lambda}(z) = 0$  for every pair  $(i, \lambda) \in \{1, \ldots, m\} \times \Lambda$ . Hence  $h_i(z) = 0$  for all  $i \in \{1, \ldots, m\}$ , which provides a contradiction.

1.2. Existence of a suitable linear Mahler system. The following proposition ensures the existence of suitable linear Mahler systems in several variables that will be used to deduce Theorem A.1 from the main results of [2].

<span id="page-4-0"></span>**Proposition A.7.** Let  $q \geq 2$  be an integer,  $\alpha_1, \ldots, \alpha_r \in \overline{\mathbb{Q}}$  be pairwise multiplicatively independent,  $0 < |\alpha_i| < 1$  and, for every  $i, 1 \leq i \leq r$ ,  $f_i(z) \in \overline{\mathbb{Q}}[[z]]$  be an  $M_q$ -function that is well defined at  $\alpha_i$ . Then there exist a positive integer t, a positive integer  $\ell$ , a point  $\beta \in \overline{\mathbb{Q}}^t$ , a matrix  $T \in \mathcal{M}_t(\mathbb{N})$ , some vectors  $\mu_1, \ldots, \mu_r \in \mathbb{N}^t$ , and for every  $i, 1 \leq i \leq r$ , roots of unity  $\zeta_i$ , a positive integer  $m_i$  and some  $M_q$ -functions  $g_{i,1}(z), \ldots, g_{i,m_i}(z) \in \overline{\mathbb{Q}}[[z]]$  such that the following hold.

- (a) For every  $i \in \{1, \ldots, r\}$ ,  $\alpha_i = \zeta_i \beta^{\mu_i}$ .
- (b) For every  $i \in \{1, ..., r\}$ ,  $f_i(\alpha_i) = g_{i,1}(\beta^{\mu_i})$ .
- (c) For every  $i \in \{1, ..., r\}$ ,  $g_{i,1}(z), ..., g_{i,m_i}(z)$  are related by a  $q^{\ell}$ -Mahler system and  $\beta^{\mu_i}$  is regular w.r.t. this system.
- (d) The functions  $g_{i,j}(\mathbf{z}^{\boldsymbol{\mu}_i})$ ,  $1 \leq i \leq r$ ,  $1 \leq j \leq m_i$  are related by a T-Mahler system, where  $\mathbf{z} = (z_1, \ldots, z_t)$  is a vector of indeterminates.
- (e) The pair  $(T, \boldsymbol{\beta})$  is admissible and the point  $\boldsymbol{\beta}$  is regular w.r.t. this system.
- (f) The spectral radius of T is equal to  $q^{\ell}$ .
- (g) The vectors  $\mu_1, \ldots, \mu_r$  are pairwise linearly independent over  $\mathbb{Q}$ .

*Proof.* We first infer from Lemma A.3 the existence of a positive integer t, multiplicatively independent algebraic numbers  $\beta_1, \ldots, \beta_t, 0 < |\beta_j| < 1$ ,  $1 \le j \le t$ , roots of unity  $\zeta_1, \ldots, \zeta_r$  and nonnegative integers  $\mu_{i,j}, 1 \le i \le r$ ,  $1 \le j \le t$ , such that

$$\alpha_i = \zeta_i \prod_{j=1}^t \beta_j^{\mu_{i,j}}, \quad \forall i, 1 \le i \le r.$$

Setting  $\boldsymbol{\beta} := (\beta_1, \dots, \beta_t)$  and  $\boldsymbol{\mu}_i := (\mu_{i,1}, \dots, \mu_{i,t})$ , we get that (a) is satisfied. By Lemma A.4, each  $f_i(\zeta_i z)$  is an  $M_q$ -function. Applying [2, Lemma 11.1] to the functions  $f_i(\zeta_i z)$  and the points  $\zeta_i^{-1}\alpha_i = \boldsymbol{\beta}^{\boldsymbol{\mu}_i}$ , we can find, for every  $i \in \{1, \dots, r\}$ , some  $M_q$ -functions  $g_{i,1}(z), \dots, g_{i,m_i}(z)$  related by some

 $q^{\ell_i}$ -Mahler system with respect to which  $\beta^{\mu_i}$  is a regular point and such that  $g_{i,1}(\boldsymbol{\beta}^{\mu_i}) = f_i(\alpha_i)$ , so that (b) holds. Iterating each one of these systems an appropriate number of times if necessary, we can further assume that the integers  $\ell_i$ ,  $1 \le i \le r$ , are all equal to some common integer, say  $\ell$ . Hence (c) is satisfied. Let  $A_1(z), \ldots, A_r(z)$  denote the matrices associated with each of these Mahler systems. Let  $z := (z_1, \ldots, z_t)$  be a vector of indeterminates and let B(z) denote the block-diagonal matrix with blocks  $A_1(\mathbf{z}^{\mu_1}), \ldots, A_r(\mathbf{z}^{\mu_r})$ . Set  $T := q^{\ell} \mathbf{I}_t$ . By construction, the functions  $g_{i,j}(\boldsymbol{z}^{\boldsymbol{\mu}_i}), 1 \leq i \leq r, 1 \leq j \leq m_i$ , are related by the T-Mahler system associated with the matrix B(z), which proves (d). Since, for every i,  $\beta^{\mu_i}$  is regular w.r.t. the  $q^{\ell}$ -Mahler system associated with the matrix  $A_i(z)$ , the point  $\beta$  is regular w.r.t. the T-Mahler system with matrix B(z). Furthermore, since the coordinates of  $\beta$  are multiplicatively independent and of modulus smaller that 1, it follows from [2, Theorem 5.9] that  $(T, \beta)$  is admissible, hence (e) is satisfied. Since  $T = q^{\ell} I_t$ , (f) also holds true. Finally, since the numbers  $\alpha_1, \ldots, \alpha_r$  are pairwise multiplicatively independent, so are the numbers  $\beta^{\mu_1}, \ldots, \beta^{\mu_r}$ . Thus, the vectors  $\mu_1, \ldots, \mu_r$  are pairwise linearly independent over  $\mathbb{Q}$ , which proves (g).

1.3. **Proof of Theorem A.1.** We are now ready to prove our main result. We assume that none of the complex numbers  $f_1(\alpha_1), \ldots, f_r(\alpha_r)$  belongs to  $\mathbb{K}$ , so that it remains to prove that they are algebraically independent over  $\overline{\mathbb{Q}}$ . We first notice that, according to [1, Corollaire 1.8], this assumption implies that the numbers  $f_1(\alpha_1), \ldots, f_r(\alpha_r)$  are all transcendental.

Let us divide the natural numbers  $1, \ldots, r$  into s classes  $\mathcal{I}_1, \ldots, \mathcal{I}_s$ , such that i and j belong to the same class if and only if  $q_i$  and  $q_j$  are multiplicatively dependent. Since an  $M_q$ -function is also an  $M_{q^k}$ -function for every integer  $k \geq 1$ , we can assume without any loss of generality that  $q_i = q_j := \rho_k$  whenever i and j belong to the same class  $\mathcal{I}_k$ . Set  $\mathcal{E} := \{f_1(\alpha_1), \ldots, f_r(\alpha_r)\}$  and  $\mathcal{E}_k := \{f_i(\alpha_i) : i \in \mathcal{I}_k\}, 1 \leq k \leq s$ .

For each  $k \in \{1, \ldots, s\}$ , we consider the Mahler system given by Proposition A.7 when applied with  $q = \rho_k$  and with the pairs  $(f_i(z), \alpha_i)$ ,  $i \in \mathcal{I}_k$ . Let  $\beta_k, (\boldsymbol{\mu}_i)_{i \in \mathcal{I}_k}, T_k, \boldsymbol{z}_k, (g_{i,j}(z))_{i \in \mathcal{I}_k, 1 \leq j \leq m_i}$  and  $B_k(\boldsymbol{z}_k)$  denote, respectively, the corresponding algebraic point, vectors of nonnegative integers, transformation, vector of indeterminates, family of  $M_{\rho_k}$ -functions and matrix associated with the corresponding  $T_k$ -Mahler system. Proposition A.7 ensures that each pair  $(T_k, \boldsymbol{\beta}_k)$  is admissible and that the point  $\boldsymbol{\beta}_k$  is regular w.r.t. the  $T_k$ -Mahler system associated with the matrix  $B_k(\boldsymbol{z}_k)$ . Since the numbers  $\rho_1, \ldots, \rho_s$  are pairwise multiplicatively independent, Condition (f) of Proposition A.7 further implies that the spectral radii of  $T_1, \ldots, T_s$  are pairwise multiplicatively independent. Thus, we can apply [2, Corollary 3.9] to these s Mahler systems. We deduce that

(1.5) 
$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{E}) = \sum_{k=1}^{s} \operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{E}_k).$$

Now, let us fix  $k \in \{1, ..., s\}$  and set  $\mathcal{F}_k := \{g_{i,j}(\beta_k^{\boldsymbol{\mu}_i}) : i \in \mathcal{I}_k, 1 \leq j \leq m_i\}$  and

<span id="page-5-0"></span>
$$\mathcal{F}_{k,i} := \{ (g_{i,j}(\boldsymbol{\beta}_k^{\boldsymbol{\mu}_i}) : 1 \le j \le m_i \}, \quad i \in \mathcal{I}_k.$$

Applying [2, Corollary 3.5] to the  $T_k$ -Mahler system associated with the matrix  $B_k(z_k)$ , we obtain that

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{F}_k) = \operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z}_k)}(g_{i,j}(\boldsymbol{z}_k^{\boldsymbol{\mu}_i}) : i \in \mathcal{I}_k, 1 \leq j \leq m_i).$$

Since Condition (g) of Proposition A.7 ensures that the vectors  $\mu_i$ ,  $i \in \mathcal{I}_k$ , are pairwise linearly independent over  $\mathbb{Q}$ , it follows from Lemma A.5 that

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}(\boldsymbol{z}_k)}(g_{i,j}(\boldsymbol{z}_k^{\boldsymbol{\mu}_i}) : i \in \mathcal{I}_k, \ 1 \leq j \leq m_i)$$

$$= \sum_{i \in \mathcal{I}_k} \operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(g_{i,j}(z) : 1 \leq j \leq m_i).$$

For each  $i \in \mathcal{I}_k$ , we infer from Condition (c) of Proposition A.7 that we can apply [2, Corollary 3.5] to the Mahler system connecting  $g_{i,1}(z), \ldots, g_{i,m_i}(z)$  at the regular point  $\beta_k^{\mu_i}$ . We obtain that

<span id="page-6-4"></span>
$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}(z)}(g_{i,j}(z) : 1 \leq j \leq m_i) = \operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{F}_{k,i}).$$

Combining these three identities, we get that

(1.6) 
$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{F}_k) = \sum_{i \in \mathcal{I}_k} \operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{F}_{k,i}).$$

We infer from Condition (b) of Proposition A.7 that  $f_i(\alpha_i) \in \mathcal{F}_{k,i}$ , so that  $\mathcal{F}_k = \bigcup_{i \in \mathcal{I}_k} F_{k,i}$  and  $\mathcal{E}_k = \bigcup_{i \in \mathcal{I}_k} f_i(\alpha_i)$ . Then, it follows from [2, Lemma 10.3] and (1.6) that

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{E}_k) = \sum_{i \in \mathcal{I}_k} \operatorname{tr.deg}_{\overline{\mathbb{Q}}}(f_i(\alpha_i)).$$

Since  $f_i(\alpha_i)$  is transcendental for all i, we have  $\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(f_i(\alpha_i)) = 1$  and we deduce that  $\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{E}_k) = \operatorname{Card}(\mathcal{I}_k)$ . Then, it follows from (1.5) that

$$\operatorname{tr.deg}_{\overline{\mathbb{Q}}}(\mathcal{E}) = \sum_{k=1}^{s} \operatorname{Card}(\mathcal{I}_k) = r.$$

Hence the numbers  $f_1(\alpha_1), \ldots, f_r(\alpha_r)$  are algebraically independent over  $\overline{\mathbb{Q}}$ , just as we wanted.

## References

- <span id="page-6-3"></span>[1] B. Adamczewski et C. Faverjon, Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques, Proc. London Math. Soc. 115 (2017), 55–90.
- <span id="page-6-0"></span>[2] B. Adamczewski, C. Faverjon, Mahler's method in several variables and finite automata, to appear in Ann. of Math. (2024), 66 pp.
- <span id="page-6-1"></span>[3] J. H. Loxton and A. J. van der Poorten, Algebraic independence properties of the Fredholm series, J. Austral. Math. Soc. 26 (1978), 31–45.
- <span id="page-6-2"></span>[4] Ku. Nishioka, Mahler functions and transcendence, Lecture Notes in Math. 1631, Springer-Verlag, Berlin, 1997.

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France

Email address: boris.adamczewski@math.cnrs.fr

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France

Email address: colin.faverjon@riseup.net