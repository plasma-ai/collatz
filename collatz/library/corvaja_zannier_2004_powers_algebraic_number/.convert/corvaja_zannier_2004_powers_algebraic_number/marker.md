# **On the rational approximations to the powers of an algebraic number: Solution of two problems of Mahler and Mend s France**

by

PIETRO CORVAJA

and **UMBERTO** ZANNIER

*Universith di Udine Udine, Italy* 

*Scuola Normale Superiore Pisa, Italy* 

## **1.** Introduction

About fifty years ago Mahler [Ma] proved that *if ~> 1 is rational but not an integer and if* 0<l<l, *then the fractional part of (~n is larger than l n except for a finite set of integers n depending on ~ and I.* His proof used a p-adic version of Roth's theorem, as in previous work by Mahler and especially by Ridout.

At the end of that paper Mahler pointed out that the conclusion does not hold if c~ is a suitable algebraic number, as e.g. 1 (1 + x/~ ) ; of course, a counterexample is provided by any *Pisot* number, i.e. a real algebraic integer c~>l all of whose conjugates different from cr have absolute value less than 1 (note that rational integers larger than 1 are Pisot numbers according to our definition). Mahler also added that *"It* would be of some interest to know which algebraic numbers have the same property as [the rationals in the theorem]".

Now, it seems that even replacing Ridout's theorem with the modern versions of Roth's theorem, valid for several valuations and approximations in any given number field, the method of Mahler does not lead to a complete solution to his question.

One of the objects of the present paper is to answer Mahler's question completely; our methods will involve a suitable version of the Schmidt subspace theorem, which may be considered as a multi-dimensional extension of the results mentioned by Roth, Mahler and Ridout. We state at once our first theorem, where as usual we denote by IIx]] the distance of the complex number x from the nearest integer in Z, i.e.

Ilxll := min{Jx-mJ : mCZ}.

THEOREM 1. *Let* a>l *be a real algebraic number and let* 0<l<1. *Suppose that II anll < In for infinitely many natural numbers n. Then there is a positive integer d such that a d is a Pisot number. In particular, a is an algebraic integer.* 

We remark that the conclusion is best possible. For assume that for some positive integer d, /3:--a d is a Pisot number. Then for every positive multiple n of d we have Ilanll << I n, where l is the dth root of the maximum absolute value of the conjugates of/3 different from/3. Here, Mahler's example with the golden ratio is typical.

Also, the conclusion is not generally true without the assumption that a is algebraic; for this see the appendix.

The present application of the subspace theorem seems different from previous ones, and occurs in Lemma 3 below. Related methods actually enable us to answer as well a question raised by Mend~s France about the length of the periods of the continued fractions for a n, where a is now a quadratic irrational; this appears as Problem 6 in [Me]. We shall prove, more generally, the following result:

THEOREM 2. *Let* a>0 *be a real quadratic irrational. If a is neither the square root of a rational number, nor a unit in the ring of integers of* Q(a), *then the period length of the continued fraction for a n tends to infinity with n. If a is the square root of a rational number, the period length of the continued fraction for* a 2n+1 *tends to infinity. If a is a unit, the period length of the continued fraction for a n is bounded.* 

Clearly, if a is the square root of a rational number, then the continued fraction for a ~n is finite,(1) so Theorem 2 gives a complete answer to the problem of Mendbs France.

The main tool in the proof of both theorems is the following new lower bound for the fractional parts of S-units in algebraic number fields. We first need a definition:

*Definition.* We call a (complex) algebraic number a a *pseudo-Pisot* number if

- (i) lal > 1 and all its conjugates have (complex) absolute value strictly less than 1;
- (ii) a has an integral trace: WrQ(a)/Q(a)EZ.

Of course, pseudo-Pisot numbers are "well approximated" by their trace, hence are good candidates for having a small fractional part compared to their height. The algebraic integers among the pseudo-Pisot numbers are just the usual Pisot numbers. We shall prove the following result:

<sup>(1)</sup> Its length tends to infinity by a result of Pourchet, proved in greater generality in [CZ].

MAIN THEOREM. *Let* FcQ • *be a finitely generated multiplicative group of algebraic numbers, let 5cQ • be a non-zero algebraic number and let* ~>0 *be fixed. Then there are only finitely many pairs (q,u)~z• with* d=[Q(u):Q] *such that 1Saul>l, 5qu is not a pseudo-Pisot number and* 

$$0 < \|\delta q u\| < H(u)^{-\varepsilon} q^{-d-\varepsilon}. \tag{1.1}$$

Note again that, conversely, starting with a Pisot number a and taking q=l and u=(f ~ for n=l, 2, ... produces an infinite sequence of solutions to 0< *Ilqull* <H(u) -~ for a suitable s>0.

The above main theorem can be viewed as a Thue-Roth inequality with "moving target", as the theorem in [CZ], where we considered quotients of power sums with integral roots instead of elements of a finitely generated multiplicative group. The main application of the theorem in [CZ] also concerned continued fractions, as for our Theoram 2.

#### 2. Proofs

We shall use the following notation: Let K be a number field, embedded in C and Galois over Q. We denote by M/( (rasp. M~) the set of places (resp. archimedean places) of K; for each place v we denote by 1 Iv the absolute value corresponding to v, normalized *with respect to K;* by this we mean that if *vEM~* then there exists an automorphism *aEGal(K/Q)* of K such that, for all *xEK,* 

$$|x|_v = |\sigma(x)|^{d(\sigma)/[K:\mathbf{Q}]},$$

where d(a)=l if *a(K)=KcR,* and d(a)=2 otherwise (note that *d(a)* is now constant since *K/Q* is Galois). Non-archimedean absolute values are normalized accordingly, so that the product formula holds and the absolute Weit height reads

$$H(x) = \prod_{v \in M_K} \max\{1, |x|_v\}.$$

For a vector x=(xl, *...,Xn)CK n* and a place *vEMK* we shall denote by I]xl]~ the *v-norm*  of x, namely,(2)

$$\|\mathbf{x}\|_{v} := \max\{|x_{1}|_{v}, ..., |x_{n}|_{v}\},\$$

<sup>(2)</sup> We believe that there will be no confusion with the previously recalled symbol Ilxll for the distance to the nearest integer.

and by H(x) the *projective height* 

$$H(\mathbf{x}) = \prod_{v \in M_K} \max\{|x_1|_v, ..., |x_n|_v\}.$$

We begin by proving the main theorem. First of all notice that, by enlarging if necessary the multiplicative group F, we can reduce to the situation where FcK • is the group of S-units:

$$\Gamma = \mathcal{O}_S^{\times} = \{ u \in K : |u|_v = 1 \text{ for all } v \notin S \}$$

of a suitable number field K, Galois over Q, with respect to a suitable finite set of places S, containing the arehimedean ones and stable under Gatois conjugation.

Our first lemma can be easily deduced from a theorem of Evertse, which in turn was obtained as an application of the already mentioned subspace theorem; we prefer to give a proof for completeness.

LEMMA 1. *Let K and S be as before, al, ...,an be distinct automorphisms of K,*  /kl,...,An *be non-zero elements of K,* ~>0 *be a positive real number and wCS be a distinguished place. Let =~C O~ be an infinite set of solutions uEO~ of the inequality* 

$$|\lambda_1\sigma_1(u)+...+\lambda_n\sigma_n(u)|_w < \max\{|\sigma_1(u)|_w,...,|\sigma_n(u)|_w\}H(u)^{-\varepsilon}.$$

*Then there exists a non-trivial linear relation of the form* 

$$a_1\sigma_1(u)+\ldots+a_n\sigma_n(u)=0,\quad a_i\!\in\!K,$$

*satisfied by infinitely many elements of =.* 

*Proof.* Let ~ be as in the lemma. Going to an infinite subset of ~ we may assume that *lal(U)lw=max{tal(U)l~,* ..., lan(u)l~,} for all the involved u's. Let us consider, for each *yES, n* linear forms Lv,1, ..., L~,n in n variables x=(xl, ..., xn) as follows: Put

$$L_{w,1}(\mathbf{x}) := \lambda_1 x_1 + \dots + \lambda_n x_n$$

while for *(v,i)ES•* with *(v,i)#(w,* l), put L,,~(x)=xi. Note that the linear forms *L~,I, ..., Lv,n* are indeed linearly independent. Now put

$$\mathbf{x} = (\sigma_1(u), ..., \sigma_d(u)) \in (\mathcal{O}_S^{\times})^d$$

and consider the double product

$$\prod_{v \in S} \prod_{i=1}^n \frac{|L_{v,i}(\mathbf{x})|_v}{\|\mathbf{x}\|_v}.$$

By multiplying and dividing by Ix~l~=l~(u)l~, and using the fact that the coordinates of x are S-units, we obtain the equality

$$\prod_{v \in S} \prod_{i=1}^{n} \frac{|L_{v,i}(\mathbf{x})|_{v}}{\|\mathbf{x}\|_{v}} = |\lambda_{1}\sigma_{1}(u) + ... + \lambda_{n}\sigma_{n}(u)|_{w} |\sigma_{1}(u)|_{w}^{-1} H(\mathbf{x})^{-n}.$$

Since uC~, we have

$$|\lambda_1\sigma_1(u)+\ldots+\lambda_n\sigma_n(u)|_w\,|\sigma_1(u)|_w^{-1}< H(u)^{-\varepsilon},$$

and then

$$\prod_{v \in S} \prod_{i=1}^n \frac{|L_{v,i}(\mathbf{x})|_v}{\|\mathbf{x}\|_v} < H(\mathbf{x})^{-n} H(u)^{-\varepsilon}.$$

The height of the point x=(al(u), ..., ad(U)) is easily compared with the height of u by the estimate

$$H(\mathbf{x}) \leqslant H(u)^{[K:\mathbf{Q}]}$$
.

Hence the above upper bound for the double product also gives

$$\prod_{v \in S} \prod_{i=1}^{n} \frac{|L_{v,i}(\mathbf{x})|_{v}}{\|\mathbf{x}\|_{v}} < H(\mathbf{x})^{-n-\varepsilon/[K:\mathbf{Q}]}.$$

Now, an application of the subspace theorem in the form given in e.g. [S, Chapter V, Theorem 1D'] gives the desired result. []

Our next tool is a very special case of the so-called unit-equation theorem, proved by Evertse and van der Poorten-Schlickewei. It also rests on the subspace theorem:

LEMMA 2. *Let K, S and al, ...,an be as before,* e>0 *be a real number and al, ...,an be non-zero elements of K. Suppose that ~C(9~ is an infinite set of solutions to the equation* 

$$a_1\sigma_1(u) + \ldots + a_n\sigma_n(u) = 0$$

*Then there exist two distinct indices i# j, two non-zero elements a, bC K • and an infinite subset 2C~ of 2 such that for all uE~,* 

$$a\sigma_i(u) + b\sigma_j(u) = 0.$$

For a proof of this lemma, see IS, Chapter IV].

Our last lemma is the key of the proof of the main theorem; its proof is once more based on the subspace theorem.

LEMMA 3. *Let K and S be as before, kcK be a subfield of K of degree d over Q, and*  5EK x *be a non-zero element of K. Let* E>0 *be given. Suppose that we have an infinite sequence P~ of points (q, u) EZ x (0~ Mk) such that lSqu] > 1, 5qu is not a pseudo-Pisot number and* 

$$0 < \|\delta q u\| < H(u)^{-\varepsilon} q^{-d-\varepsilon}. \tag{2.1}$$

*Then there exists a proper subfield k'ck, an element* 3'Ek x *and an infinite subsequence P.'C E such that for all (q, u) E E', u/5'E k'.* 

Note that Lemma 3 gives a finiteness result in the ease k=Q, since the rational field Q admits no proper subfields.

*Pro@* Let us suppose that the hypotheses of the lemma are satisfied, so in particular E is an infinite sequence of solutions of (2.1). We begin by observing that, by Roth's theorem [S, Chapter II, Theorem 2A], in any such infinite sequence u cannot be fixed; so we have *H(u)-+cc* in the set E. Let *H:=Gal(K/k)cGal(K/Q)* be the subgroup fixing k. Let {Ol,..., *ad}* (d= [k: Q]) be a (complete) set of representatives for the left cosets of H in Gal(K/Q), containing the identity 01. Each automorphism *oEGal(K/Q)* defines an arehimedean valuation on K by the formula

$$|x|_{\varrho} := |\varrho^{-1}(x)|^{d(\varrho)/[K:\mathbf{Q}]},$$
 (2.2)

where as usual I" I denotes the usual complex absolute value. Two distinct automorphisms 01 and 02 define the same valuation if and only if 0~-1op2 is the complex conjugation. Let now (q, u)EZ be a solution of (2.1) and let pEZ be the nearest integer to *5qu.*  Then for each pEGal(K/Q) we have, with the notation of (2.2),

$$\|\delta qu\|^{d(\varrho)/[K:\mathbf{Q}]} = |\delta qu - p|^{d(\varrho)/[K:\mathbf{Q}]} = |\varrho(\delta)\varrho(qu) - p|_{\varrho}. \tag{2.3}$$

Let, for each *vEM~, Pv* be an automorphism defining the valuation v according to the rule (2.2): *Ixlv:=lxlov;* then the set *{Ov:vcM~}* represents the left eosets of the subgroup generated by the complex conjugation in Gal(K/Q). Let Si, for i=1, ..., d, be the subset of M~ formed by those valuations v such that 0v coincides with oi on k; note that *SIU...USd=M~.* We take the product of the terms in (2.3) for 0 running over the set {0v :v E Mo~ }; this corresponds to taking the product over all arehimedean valuations. Then we obtain

$$\prod_{v \in M_{\infty}} |\varrho_v(\delta)\varrho_v(qu) - p|_v = \prod_{i=1}^d \prod_{v \in S_i} |\varrho_v(\delta)\sigma_i(qu) - p|_v.$$

By (2.3) and the well-known formula *~].vEMd(O~,)=[K:Q],* it follows that

$$\prod_{i=1}^{d} \prod_{v \in S_i} |\varrho_v(\delta) \sigma_i(qu) - p|_v = ||\delta qu||.$$
(2.4)

Now, let us define for each v E S a set of d+ 1 linearly independent linear forms in d+ 1 variables (x0, Xl, ..., *Xd)* in the following way: for an archimedean valuation vES~ (i=1, ..., d) put

$$L_{v,0}(x_0, x_1, ..., x_d) = x_0 - \varrho_v(\delta)x_i,$$

and for all *vES\M~* or *O<j<.d* put

$$L_{v,j}(x_0, x_1, ..., x_d) = x_j.$$

Plainly the forms *L~,o, ..., Lv,d* are independent for each *vES.* Finally, let xE/s d+l be the point

$$\mathbf{x} = (p, q\sigma_1(u), ..., q\sigma_d(u)) \in K^{d+1}.$$

Let us estimate the double product

$$\prod_{v \in S} \prod_{j=0}^{d} \frac{|L_{v,j}(\mathbf{x})|_v}{\|\mathbf{x}\|_v}.$$
(2.5)

Using the fact that *L~,,j(x)=qaj(u)* for j>~l and that the *Cry(U)* are S-units, we obtain, from the product formula,

$$\prod_{v \in S} \prod_{j=1}^{d} |L_{v,j}(\mathbf{x})|_{v} \leqslant \prod_{v \in M_{\infty}} \prod_{j=1}^{d} |q|_{v} = |q|^{d}.$$
(2.6)

Since the coordinates of x are S-integers, the product of the denominators in (2.5) is ~>H(N) d+l (llxllv~l for v outside S); then in view of (2.4) and (2.6),

$$\prod_{v \in S} \prod_{j=0}^{d} \frac{|L_{v,j}(\mathbf{x})|_v}{\|\mathbf{x}\|_v} \leqslant H(\mathbf{x})^{-d-1} |q|^d \|\delta qu\| \leqslant H(\mathbf{x})^{-d-1} (qH(u))^{-\varepsilon},$$

the last inequality being justified by the fact that (q,u)EE; hence (2.1) holds. Since *H(x)<.lql.lplH(u) d* and *[pl<~l@ul+l<~lql.lglH(u)d+l<~lqlH(u) 2d* for all but finitely many pairs (q,u)EE (recall that *H(u)--+oc* for (q,u)EE), we have *]qi2g(u)3d>~g(x),*  so the last displayed inequality gives

$$\prod_{v \in S} \prod_{j=0}^{d} \frac{|L_{v,j}(\mathbf{x})|_{v}}{\|\mathbf{x}\|_{v}} \leq H(\mathbf{x})^{-d-1-\varepsilon/3d}.$$

An application of the subspace theorem in the form given e.g. in [S, Chapter V, Theorem 1D ~] implies the existence of a hyperplane containing infinitely many points x= *(p, qal (u), ..., qag(u)).* We then obtain a non-trivial linear relation of the form

$$a_0 p + a_1 q \sigma_1(u) + \dots + a_d q \sigma_d(u) = 0, \quad a_i \in K,$$
 (2.7)

satisfied by infinitely many pairs (q, u)EE. Our next goal is to prove the following result:

CLAIM. *There exists such a non-trivial relation with vanishing coefficient ao, i.e. one involving only the conjugates of u.* 

*Proof.* Rewriting the above linear relation, if a0~0, we obtain

$$p = -\frac{a_1}{a_0} q \sigma_1(u) - \dots - \frac{a_d}{a_0} q \sigma_d(u).$$
 (2.8)

Suppose first that for some index je{2, ...,d}, *aj(al/ao)r* then by applying the automorphism aj to both sides of (2.8) and subtracting term-by-term from (2.8) to eliminate p, we obtain a linear relation involving only the terms *a~(u), ..., ad(u).* Such a relation is non-trivial since the coefficient of aj (u) becomes *Gj (al/ao)-aj/ao.* Hence we have proved our claim in this case.

Therefore, we may and shall assume that *aj/ao =aj (al/ao)* for all j, so in particular all coefficients *aj/ao* are non-zero. Let us then rewrite (2.8) in a simpler form as

$$p = q(\sigma_1(\lambda)\sigma_1(u) + \dots + \sigma_d(\lambda)\sigma_d(u))$$
(2.9)

with *A=-al/aor* Suppose now that A does not belong to k. Then there exists an automorphism *TEH* with T(A)~A. (Recall that H is the subgroup of Gal(K/Q) fixing k, and that {al=id, a2, ..., 6d} is a complete set of representatives of left cosets of H.) By applying the automorphism 7- to both sides of (2.9) and subtracting term-by-term from (2.9) to eliminate p, we obtain the linear relation

$$(\lambda - \tau(\lambda)) \, \sigma_1(u) + \sum_{i=2}^d \left( \sigma_i(\lambda) \, \sigma_i(u) - \tau \circ \sigma_i(\lambda) \, \tau \circ \sigma_i(u) \right) = 0.$$

Note that Toaj coincides on k with some ~ri. Note also that since *TEH* and a2, ..., ad ~H, no ~-oaj with j~>2 can belong to H. Hence the above relation can again be written as a linear combination of the a~(u); in such an expression the coefficient of *al(u)* will remain A- ~-(/~), and will therefore be non-zero, so we obtain a non-trivial relation among the *ai(u),* as claimed.

Therefore we may and shall suppose that AEk and write (2.9) in the simpler form

$$p = q \operatorname{Tr}_{k/\mathbf{Q}}(\lambda u) = \operatorname{Tr}_{k/\mathbf{Q}}(q\lambda u). \tag{2.10}$$

After adding *-Squ* to both sides in (2.9), recalling that (q, u) is a solution to (2.1) and that o" 1 is the identity, we obtain

$$|p-\delta qu| = |(\lambda-\delta)q\sigma_1(u) + q\sigma_2(\lambda)\sigma_2(u) + \ldots + q\sigma_d(\lambda)\sigma_d(u)| < q^{-d-\varepsilon}H(u)^{-\varepsilon} \leqslant q^{-1}H(u)^{-\varepsilon}.$$

In particular,

$$|(\lambda - \delta)u + \sigma_2(\lambda)\sigma_2(u) + \dots + \sigma_d(\lambda)\sigma_d(u)| < q^{-1}H(u)^{-\varepsilon}.$$
(2.11)

We want to apply Lemma 1. We distinguish two cases:

*First case: )~=5* (in particular *5Ek).* In this case the algebraic number *qSu=q)~u* has an integral trace. Since by assumption it is not a pseudo-Pisot number, the maximum modulus of its conjugates la2(qAu)l , ..., *I ad(qs* is /> 1. This yields

$$\max\{|\sigma_2(u)|, ..., |\sigma_d(u)|\} \geqslant q^{-1}\max\{|\sigma_2(\lambda)|, ..., |\sigma_d(\lambda)|\}^{-1}.$$

Hence from (2.11) we deduce that infinitely many pairs (q, u)E E satisfy the inequality of Lemma 1, where w is the archimedean place associated to the given embedding K~-+C, n= d- 1, Ai--ai+l (A) and with a2, ..., ad instead of al, ..., an. The conclusion of Lemma 1 provides what we claimed.

*Second case: ~#5.* In this case the first term does appear in (2.11). Since we supposed that *IqSu I* > 1, we have

$$\max\{|\sigma_1(u)|, ..., |\sigma_d(u)|\} \geqslant |u| > |\delta|^{-1}q^{-1},$$

so we can again apply Lemma 1 (with the same place w as in the first case, *n=d* and .~1:()~--(~), )~2=O'2()~), ..., *)~d~-Crd()~))* and conclude as in the first ease.

This finishes the proof of the claim, i.e. a relation of the kind (2.7) without the term *aop* is satisfied for all pairs (q, u) in an infinite set E C E. []

Returning to the proof of Lemma 3, we can apply the unit theorem of Evertse and van der Poorten-Schlickewei in the form of Lemma 2, which implies that a non-trivial relation of the form *aaj(u)+bc~i(u)--O* for some *i~j* and a, *bEK •* is satisfied for *(q,u)*  in an infinite subset E ~ of E. We rewrite it as

$$-\sigma_i^{-1}\Big(\frac{a}{b}\Big)(\sigma_i^{-1}\circ\sigma_j)(u)=u.$$

Then for any two solutions (q', u~), *(q", u')EE',* the element *u:=ul/u"Ck* is fixed by the automorphism *a~loaj~H,* and thus u belongs to the proper subfield *M:=K (H'~:I~*  of k. In other words, if we let (q~, 5 ~) be any solution, then infinitely many solutions are of the form (q', v) for some v of the form *v=u5 ~* with *uEk ~ as* wanted. []

*Proof of the main theorem.* As we have already remarked, we can suppose that the finitely generated group FcQ x is the group of S-units in a number field K, where K is Galois over Q containing 5, and S is stable under Galois conjugation as in Lemmas 1, 2 and 3.

Suppose by contradiction that we have an infinite set EcZ x (9~ of solutions (q, u) to the inequality (2.1). Let us define by induction a sequence *{5~}i~oCK,* an infinite decreasing chain Ei of infinite subsets of E and an infinite strictly decreasing chain *ki* of subfields of K with the following properties:

*For each natural number n>~O, EnC(Z• knCkn-1, kn~kn-1 and all but finitely many pairs* (q, u)CE~ *satisfy the inequalities 15o ... 5nqu]> l and* 

$$\|\delta_0 \dots \delta_n q u\| < q^{-d-\varepsilon} H(u)^{-\varepsilon/(n+1)}. \tag{2.12}$$

We shall eventually deduce a contradiction from the fact that the number field K does not admit any infinite decreasing chain of subfields. We proceed as follows: put 5o--5, *ko=K* and E0--E. Suppose that we have defined *5n, kn* and En for a natural number n. Applying Lemma 3 with *k=kn* and *5=5o...5n,* we obtain that there exists an element *5,~+lEkn,* a proper subfield kn+l of k~ and an infinite set En+lCEn such that all pairs (q,u)EEn+l satisfy *U=Sn+lV* with *vEk~+l.* Now, since for *vcK, H(Sn+lV)~H(Sn+I)-IH(v),* we have in particular that for almost all *vEK, H(Sn+lV)~ H(v)(n+l)/(n+2);* then all but finitely many such pairs satisfy

$$\|\delta_0 \dots \delta_n \delta_{n+1} q v\| < q^{-1-\varepsilon} H(v)^{-\varepsilon/(n+2)},$$

and the inductive hypothesis is fulfilled.

The contradiction is then obtained as noticed above, concluding the proof of the main theorem. E]

To prove Theorem 1 we also need the following result:

LEMMA 4. *Let a be an algebraic number. Suppose that for all n in an infinite set ~cN, there exists a positive integer qnCZ such that the sequence ~n~+qn satisfies* 

$$\lim_{n \to \infty} \frac{\log q_n}{n} = 0$$
 and  $\operatorname{Tr}_{\mathbf{Q}(\alpha)/\mathbf{Q}}(q_n \alpha^n) \in \mathbf{Z} \setminus \{0\}$ 

*(the limit being taken for nE T~). Then a is either the h-th root of a rational number (for some positive integer h), or an algebraic integer.* 

*Proof.* It is essentially an application of Lemma 1, so it still depends on the subspace theorem. Let us suppose that a is not an algebraic integer. Let K be the Galois closure of the extension Q((~)/Q and let h be the order of the torsion group of K • Since -~ is an infinite subset of N, there exists an integer rE{0, ..., h-l} such that infinitely many elements of ~ are of the form *n=r+hm.* Let us denote by ~ the infinite subset of N composed of those integers m such that *r+hmE~.* Let al,...,adEGal(K/Q), where *d=[Q(ah):Q],* be a set of automorphisms of g giving all the embedding *Q(ah)c--~g.*  In other terms, if *HCGal(K/Q)* is the subgroup fixing Q(ah), the set {ch,...,crd} is a complete set of representatives of left cosets of H in Gal(K/Q). This proves that if d=l then a is an hth root of a rational number. Suppose the contrary and recall moreover that a is not an algebraic integer; we try to obtain a contradiction. Since a is not an algebraic integer, there exists a finite absolute value w of K such that ]a[~ >1. Let *H'CGal(K/Q)* be the subgroup fixing Q(a), so that we have the inclusions H'C HC Gal(K/Q), corresponding to the chain Q *(a h) c Q (a) c K.* 

For each *i=l,* ..., d, let T/CGal(K/Q) be a complete set of representatives for the set of automorphisms coinciding with ai in Q(c~h), modulo Hq In other words, the elements of Ti, when restricted to Q(a), give all the embedding of Q(a)r whose restrictions to Q(a h) coincide with hi. Also *T1U...UTd* is a complete set of embeddings of Q(a) in K. Then we can write the trace of *a n (n=r+hm) as* 

$$\operatorname{Tr}_{\mathbf{Q}(\alpha)/\mathbf{Q}}(\alpha^{r+hm}) = \sum_{i=1}^{d} \left( \sum_{\tau \in T_i} \tau(\alpha^r) \right) \sigma_i(\alpha^h)^m = \lambda_1 \sigma_1(\alpha^h)^m + \dots + \lambda_d \sigma_d(\alpha^h)^m,$$

where Ai=}-]~cT~ ~-(ar). Note that not all the coefficients Ai can vanish, since then the trace would also vanish. Since the trace of *qnO~ n* is integral, we have *[WrQ(a)/Q(o~n)[w~*  [qnl~l; then, since *logqn=o(n),* for every *~<log[a[w/logg(a)* and sufficiently large mEE t we have

$$|\lambda_1 \sigma_1(\alpha^{hm}) + \ldots + \lambda_d \sigma_d(\alpha^{hm})|_w \leqslant |q_{r+hm}|_w^{-1} < |\alpha^{hm}|_w H(\alpha^{hm})^{-\epsilon}.$$

Applying Lemma 1 we arrive at a non-trivial equation of the form

$$a_1\sigma_1(\alpha^h)^m + \dots + a_d\sigma_d(\alpha^h)^m = 0$$

satisfied by infinitely many integers m. An application of the Skolem-Mahle~Lech theorem leads to the conclusion that for two indices *ir* some ratio *ai(ah)/aj(ah)= (a~(v~)/crj (a)) h* is a root of unity. But then it equals 1, since *cri(a)/aj (a)* lies in K • (and by assumption h is the exponent of the torsion group of K • Then ai coincides with aj on Q(ah). This contradiction concludes the proof. []

*Proof of Theorem* 1. Let us suppose that the hypotheses of Theorem I are satisfied, so that [[an[[ <l n for infinitely many n. Then, either a is a dth root of an integer, and we are done, or [[a n [[ r 0 for all n > 1. In this case, taking any ~ <- log *l/log H(a)* we obtain that for infinitely many n,

$$0 < \|\alpha^n\| < H(\alpha^n)^{-\varepsilon},$$

and of course the sequence a n belongs to a finitely generated subgroup of Q• Then our main theorem, with q=l and *u=a n,* implies that infinitely many numbers a n are pseudo-Pisot numbers, and in particular have integral trace. For large n, their trace cannot vanish since lal >1, while its conjugates have absolute value less than 1; then by Lemma 4, a n is an algebraic integer, so it is a Pisot number as wanted. []

#### 3. Proof of Theorem 2

We recall some basic facts about continued fractions. number. We will use the notation Let a> 1 be a real irrational

$$\alpha = [a_0, a_1, \ldots],$$

where a0, al, ... are positive integers, to denote the continued fraction for a. We also let *Ph* and *qh,* for h=O, 1, ..., be the numerator and denominator of the truncated continued fraction [a0, al, ..., *ah],* so that, by a well-known fact, for all h we have

$$\left|\frac{p_h}{q_h} - \alpha\right| \leqslant \frac{1}{q_h^2 a_{h+1}}.\tag{3.1}$$

Also, we have the recurrence relation

$$q_{h+1} = a_{h+1}q_h + q_{h-1} (3.2)$$

holding for h/> 2. Let

$$T = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \operatorname{GL}_2(\mathbf{Z})$$

be a unimodular matrix, and let [b0, bl,...] be the continued fraction of

$$T(\alpha) := \frac{a\alpha + b}{c\alpha + d}.$$

Then there exists an integer k such that for all large *h, bh=ah+k.* 

Consider now the case of a real *quadratic* irrational number a>0, and let a t be its (algebraic) conjugate. The continued fraction of a is eventually periodic; it is purely periodic if and only if a > 1 and -1 < at< 0; we call such a quadratic irrational *reduced.* In this case the period of *-1/a t* is the "reversed" period of a. For every quadratic irrational number there exists a unimodular transformation T C GL2(Z) such that *T(a)* is reduced (this is equivalent to saying that the expansion of a is eventually periodic). Since the transformation *x~+-l/x* is also unimodular, it follows that in any case, a and a t have a period of the same length. We can summarize these facts as follows:

FACTS. Let  $\alpha$  be a real quadratic irrational and  $\alpha'$  its conjugate. The continued fraction development of  $\alpha$  is eventually periodic. The quadratic irrationals

$$|\alpha|, |\alpha'|, \left|\frac{1}{\alpha}\right| \quad and \quad \left|\frac{1}{\alpha'}\right|$$

have periods of the same length.

We begin by proving the easier part of Theorem 2, namely:

CLAIM. If  $\alpha > 0$  is a unit in the ring of integers of  $\mathbf{Q}(\alpha)$ , then the period length for the continued fraction for  $\alpha^n$  is uniformly bounded, and in fact is  $\leq 2$  for all large n.

*Proof.* Let us begin with the case of odd powers of a unit  $\alpha > 1$ , with  $\alpha' < 0$ , i.e. a unit of norm -1. Let us denote by  $t_n = \alpha^n + (\alpha')^n = \operatorname{Tr}_{\mathbf{Q}(\alpha)/\mathbf{Q}}(\alpha^n)$  the trace of  $\alpha^n$ . Then for all odd integers n, the number  $\alpha^n$  satisfies the relation  $(\alpha^n)^2 - t_n \alpha^n - 1 = 0$ , i.e.

$$\alpha^n = t_n + \frac{1}{\alpha^n};$$

hence its continued fraction is simply  $[\overline{t_n}]$ , and has period one.

We shall now consider units  $\alpha^n$  of norm 1, so including also even powers of units of norm -1. Suppose that  $\alpha>1$ , with  $0<\alpha'<1$ , is such a unit, so that  $\alpha'=\alpha^{-1}$ . Denoting again by  $t_n$  the trace of  $\alpha^n$ , we see that the integral part of  $\alpha^n$  is  $t_n-1$ , so we put  $a_0(n)=t_n-1$ . We have

$$(\alpha^n - a_0(n))^{-1} = (1 - (\alpha')^n)^{-1} = \frac{1 - \alpha^n}{(1 - (\alpha')^n)(1 - \alpha^n)} = \frac{\alpha^n - 1}{t_n - 2}.$$

For sufficiently large n, its integral part is 1. So put  $a_1(n)=1$  (at least for sufficiently large n). Then

$$\left(\frac{\alpha^n - 1}{t_n - 2} - 1\right)^{-1} = \left(\frac{\alpha^n - 1 - t_n + 2}{t_n - 2}\right)^{-1} = \frac{t_n - 2}{1 - (\alpha')^n}.$$

Again for sufficiently large n, the integral part of the above number is  $t_n-2$ , so put  $a_2(n)=t_n-2$ . Now

$$\frac{t_n-2}{1-(\alpha')^n}-(t_n-2)=\frac{t_n-2-t_n+t_n(\alpha')^n+2-2(\alpha')^n}{1-(\alpha')^n}=\frac{1+(\alpha')^{2n}-2(\alpha')^n}{1-(\alpha')^n}=1-(\alpha')^n,$$

where we used the equation satisfied by  $(\alpha')^n$  to simplify the numerator. Then

$$\left(\frac{t_n-2}{1-(\alpha')^n}-a_2(n)\right)^{-1}=(1-(\alpha')^n)^{-1}=\frac{\alpha^n-1}{t_n-2},$$

and the algorithm ends giving the continued fraction expansion, valid for sufficiently large n,

$$\alpha^n = [a_0(n), \overline{a_1(n), a_2(n)}] = [t_n - 1, \overline{1, t_n} - 2].$$

We now prove our last lemma:

LEMMA 5. *Let* c~>l *be a real quadratic number, not the square root of a rational number. Let* a0(n),al(n),.., *be the partial quotients of the continued fraction for an. Then either ~ is a Pisot number, or for every i with i~O,* 

$$\lim_{n \to \infty} \frac{\log a_i(n)}{n} = 0. \tag{3.3}$$

*If* a>l *is the square root of a rational number, then* (3.3) *holds provided the limit is taken over odd integers n.* 

*Proof.* We argue by contradiction. Let hEN, h>0, be the minimum index i such that (3.3) does not hold. Then for a positive real 6 and all n in an infinite set EcN,

$$a_h(n) > e^{\delta n}. (3.4)$$

Here it is meant that -- contains only odd integers if c~ is the square root of a rational number.

On the other hand, since (3.3) holds for all *i=l,...,h-1,* we have, in view of the recurrence relation (3.2), that the denominators *qh-l(n)* of

$$\frac{p_{h-1}(n)}{q_{h-1}(n)} = [a_0(n), a_1(n), ..., a_{h-1}(n)]$$

satisfy

$$\lim_{n \to \infty} \frac{\log q_{h-1}(n)}{n} = 0. \tag{3.5}$$

Put e=5/2 log H(c~). By the vanishing of the above limit we have, in particular,

$$q_{h-1}(n)^{1+\varepsilon} \leqslant e^{\delta n/2}$$

for sufficiently large nEE. In view of (3.1) we have, for all such n,

$$\left| \alpha^n - \frac{p_{h-1}(n)}{q_{h-1}(n)} \right| < \frac{1}{q_{h-1}(n)^2 e^{\delta n}} < \frac{1}{q_{h-1}(n)^{3+\varepsilon} e^{\delta n/2}},$$

which can be rewritten as

$$||q_{h-1}(n)\alpha^n|| < q_{h-1}(n)^{-2-\varepsilon}H(\alpha^n)^{-\varepsilon}.$$

An application of our main theorem, with u=a n (for nEE), gives the conclusion that for large n the algebraic number *qh-l(n)a n* is pseudo-Pisot. Now, taking into account (3.5), our Lemma 4 implies that (~ is an algebraic integer (it cannot have a vanishing trace, since then it would be the square root of a rational number, which we excluded). This in

turn implies that a n is a Pisot number. Since a is a quadratic irrational and an is not a rational, a itself is a Pisot number. []

We can now finish the proof of Theorem 2. Let a be a real quadratic irrational number; let us first treat the case when c~ is not the square root of a rational number. Suppose that for all positive integers n in an infinite set E C N, the period of the continued fraction of oL n has the same length r. We would like to prove that a is a unit.

Let us first show that, by the above-mentioned facts, we can reduce to the case where

$$\alpha > 1$$
 and  $\alpha > |\alpha'|$ . (3.6)

In fact, after replacing, if necessary, c~ by • we can suppose that ~>1. Observe now that if c~=-~ then c~ is the square root of a rational number, which we have excluded. Thus I~l#la' I (since we cannot have ~=a'). If now ~>la'l, we are done; otherwise I~'l>a>l; in this case we replace a by +cg, and obtain (3.6) as wanted.

So, from now on, let us suppose that (3.6) holds for a. Then for all *n>~no(o~)* we have ~n>(cd)n+2, SO there exists an integer kn such that

$$\alpha^n - k_n > 1$$
 and  $-1 < (\alpha^n - k_n)' < 0$ ,

and so c~n-kn is reduced. Then we have for all nE~,

$$\alpha^{n} - k_{n} = [\overline{a_{0}(n), a_{1}(n), ..., a_{r-1}(n)}]$$

where a0(n), *..., a~\_l (n)* are positive integers and the period *(ao(n), ...,a~-l(n))* is the same as the one for a n (still for n in the infinite set E). Suppose first that a is not a Pisot number. We would like to derive a contradiction. Our Lemma 5 implies that all partial quotients *ai(n)* satisfy (3.3), including *ao(n)=ar(n).* The algebraic numbers *an-kn* and *(a~)n-kn* satisfy, for nEE, the algebraic equation

$$x = [a_0(n); a_1(n), ..., a_{r-1}(n), x] = \frac{p_{r-1}(n)x + p_{r-2}(n)}{q_{r-1}(n)x + q_{r-2}(n)}$$

which can also be written as

$$q_{r-1}(n)x^2 + (q_{r-2}(n) - p_{r-1}(n))x - p_{r-2}(n) = 0.$$

In view of (3.5), the coefficients of this equation have logarithms that are o(n), whence the logarithmic heights of *XmO~n--]gn* and *x':(o/)n-kn* are *o(n)* for nEE. But then we would have

$$\log |\alpha^n - (\alpha')^n| = o(n).$$

which is clearly impossible.

We have then proved that c~ is a Pisot number, so it is an algebraic integer and satisfies I c~'l< 1. But now the quadratic irrational +l/c~' also satisfies (3.6), so the same reasoning implies that 1/a', and hence 1/c~, is also an integer. This proves that a is a unit as wanted.

The method is exactly the same in the second case, when *a= V/--a/b* is the square root of a positive rational number *a/b.* Here too, by replacing, if necessary, c~ with l/a, we reduce to the case a>l. In this case the pre-period has length one, so (a~-kn) -1 is reduced, where kn is the integral part of (~n. Under the hypothesis that the period length of ol n remains bounded for an infinite set of odd integers, we can still apply our Lemma 5 and conclude as before.

# **Appendix**

In this appendix we show that the word "algebraic" cannot be removed from the statement of Theorem 1. A little more precisely, we prove the following statement:

*There exists a real number* c~>l *such that II(~nll<~2 -n for infinitely many positive integers n, but a d is not a Pisot number for any positive integer d.* 

Our assertion will follow from a simple construction which we are going to explain. For a set I of positive real numbers and a positive real t, we put *I t* := *{xt:x E I }.* 

We start by choosing an arbitrary sequence {/~n}n~l of real numbers in the interval [0, 89 we shall then define inductively integers b0, bl, ... and closed intervals *Io,I1, ...*  of positive length and contained in [2, oo). We set /0=[2,3] and bo=l, and having constructed *In* and bn we continue as follows. Let bn+l be a positive integer divisible by n+l and such that I b"+x contains an interval of length larger than 2; such an integer will certainly exist, since by induction every element of In is ~>2 and since In has positive length.

Put *Bn=bo ... bn.* Then we choose In+l to be any subinterval of I b"+l of the shape

$$I_{n+1} = [q + \beta_{n+1}, q + \beta_{n+1} + 2^{-B_{n+1}}],$$

where *q=qn* is an integer. This will be possible since I bn+l has length larger than 2. Clearly q~>2, so *In+l* has the required properties.

For nEN, let now Jn denote the closed interval *I~/B".* Since *In+lCI bn+l,* we have Jn+l C Jn for all n, and J0 =I0 = [2, 3]. Hence there exists a E A n~=o *Jn* such that c~ 7> 2.

Note that *aS"EIn;* hence we conclude that *for n>~l the fractional part* {a s"} *of (~Bn lies between/3n and/3n+2 -Bn.* 

To obtain our original assertion, we apply this construction by choosing ~n=0 for even integers n~>l, and fin= 5, 1 say, for odd n. We then have in the first place

$$\|\alpha^{B_n}\| \leqslant \{\alpha^{B_n}\} \leqslant 2^{-B_n}$$

for all even integers n>~l. This yields the first required property of c~, since Bn--+oc.

Further, suppose that c~ d were a Pisot number for some positive integer d. Then for some fixed positive A<I we would have *Iladmll<<Am* for every integer m>l (by a well-known argument, used also in the previous proofs of this paper). However, this is not possible, because for odd integers *n>d* we have that Bn is divisible by d (recall that <sup>1</sup>and 1 \_l ,~--Bn bn is divisible by n for n>0), and the fractional part of a B" is between g g\_- , <sup>1</sup>whence the norm IlaB"ll is ~>g.

This concludes the argument. It should be noted that the construction may easily be sharpened; also, Theorem 1 obviously implies that any a likewise obtained is necessarily transcendental.

## References

- [CZ] CORVAJA, P. & ZANNIER, U., On the length of the continued fraction for the ratio of two power sums. To appear in *J. Thdor. Nombres Bordeaux.*
- [Ma] MAHLER, K., On the fractional parts of the powers of a rational number, II. *Mathematika,*  4 (1957), 122-124.
- [Me] MENDES FRANCE, M., Remarks and problems on finite and periodic continued fractions. *Enseign. Math.,* 39 (1993), 249-257.
- IS] SCHMIDT, W. M., *Diophantine Approximations and Diophantine Equations.* Lecture Notes in Math., 1467. Springer, Berlin, 1991.

PIETRO CORVAJA Dipartimento di Matematica e Informatica UniversitY. di Udine Via delle Scienze IT-33100 Udine Italy corvaj a@dimi.uniud.it

UMBERTO ZANNIER Scuola Normale Superiore Piazza dei Cavalieri, 7 IT-56100 Pisa Italy u.zannier@sns.it

*Received April 13, 2004*