# <u>Comptes Rendus</u>

## Mathématique

#### Boris Adamczewski and Colin Faverjon

##### A new proof of Nishioka’s theorem in Mahler’s method

Volume 361 (2023), p. 1011-1028

Published online: 7 September 2023

[https://doi.org/10.5802/crmath.458](https://doi.org/10.5802/crmath.458)

This article is licensed under the Creative Commons Attribution 4.0 International License. [http://creativecommons.org/licenses/by/4.0/](http://creativecommons.org/licenses/by/4.0/)

##### Les Comptes Rendus. Mathématique sont membres du

##### Centre Mersenne pour l’édition scientifique ouverte

www.centre-mersenne.org e-ISSN : 1778-3569

#### Comptes Rendus Mathématique

**2023**, Vol. 361, p. 1011-1028 [https://doi.org/10.5802/crmath.458](https://doi.org/10.5802/crmath.458)

##### Number theory / Théorie des nombres

### A new proof of Nishioka’s theorem in Mahler’s method

##### Boris Adamczewski

*∗***, *a*** **and Colin Faverjon** ***a***

*a*Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 69622 Villeurbanne Cedex, France *E-mails:* boris.adamczewski@math.cnrs.fr,faverjon@math.univ-lyon1.fr

**Abstract.** In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka’s theorem. Working with functions of several variables and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (e.g., a variant of the *p*-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka’s theorem, as well as of the lifting theorem more recently obtained by Philippon [23] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main results obtained in [3].

*Manuscript received 25 October 2022, revised 15 December 2022, accepted 19 December 2022.*

##### 1. Introduction

Throughout this paper, we let *q ≥* 2 denote a fixed integer. An *Mq-function* is a power series *f* (*z*) *∈* **Q***z* satisfying a linear equation of the form *q qm* *p*0(*z*) *f* (*z*)*+ p*1(*z*) *f* (*z*)*+ · · · + pm*(*z*) *f* (*z*) *=*0,

where *p*0(*z*),... ,*pm*(*z*) *∈* **Q**[*z*] are not all zero. In the study of *Mq*-functions, it is often more convenient to consider, instead of linear Mahler equations, linear systems of functional equations of the form     *f* 1

(*z*) *f*1(*z*
*q* ) ..  ..  . *= A*(*z*) . , (1)

*f* *m*(*z*) *fm*(*z* *q* )

where *A*(*z*) *∈* GL*m*(**Q**(*z*)) and *f*1(*z*),..., *fm*(*z*) *∈* **Q***z*. Then, each power series *fi*(*z*) is an *Mq*- function. We recall that an *Mq*-function is meromorphic in the open unit disc of **C** (see, for

*∗*Corresponding author.

ISSN (electronic) : 1778-3569 [https://comptes-rendus.academie-sciences.fr/mathematique/](https://comptes-rendus.academie-sciences.fr/mathematique/)

##### 1012 Boris Adamczewski and Colin Faverjon

instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [24, Théorème 4.3]. A point *α ∈***C** is said to be *regular* with respect to (1) if *q* *k* the matrix *A*(*α*) is both well-defined and invertible for all integers *k ≥* 0. In this framework, the main aim of Mahler’s method is to transfer results about the absence of algebraic (resp. linear) relations between the functions *f*1(*z*),..., *fm*(*z*) over **Q**(*z*) to the absence of algebraic (resp. linear) relations over **Q** between their values at non-zero algebraic points lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel–Shidlovskii theorem in the theory of Siegel *E*-functions (see [25]). Given a field **K**, a field extension **L** of **K**, and elements *a*1,... ,*am*in **L**, we let tr. deg**K**(*a*1,... ,*am*) denote the transcendence degree over **K** of the field extension **K**(*a*1,... ,*am*).

**Theorem 1 (Nishioka’s theorem).** *Let f*1(*z*),..., *fm*(*z*)*be Mq-functions related by a Mahler system* *of the form* (1) *and let α ∈***Q***,*0*< |α| <*1*, be regular with respect to this system. Then*

tr. deg **Q** ( *f*1(*α*),..., *fm*(*α*))*=*tr. deg **Q**(*z*) ( *f*1(*z*),..., *fm*(*z*)).

Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method, but it also suffers from some limitations which prevent it from covering important applications (see the discussion in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following refinement of Nishioka’s theorem, which we called *lifting theorem* (or *théorème de permanence* in French), is needed.

**Theorem 2 (Lifting theorem).** *Let f*1(*z*),..., *fm*(*z*) *be Mq-functions related by a Mahler system* *of the form* (1) *and let α ∈* **Q**<u>,</u> 0 *< |α| <* 1*, be regular with respect to this system. Then for any* *homogenous polynomial P ∈***Q**[*X*1,... ,*Xm*] *such that*

*P* ( *f*1(*α*),..., *fm*(*α*))*=*0,

*there exists a polynomial P ∈***Q**[*z*, *X*1,... ,*Xm*]*, homogeneous in X*1,... ,*Xm, such that*

*P* (*z*, *f*1(*z*),..., *fm*(*z*))*=* 0 *and P*(*α*, *X*1,... ,*Xm*)*= P*(*X*1,... ,*Xm*).

Again, Theorem2has an analog in the theory of *E*-functions: the lifting theorem proved by Beukers [8] using André’s theory of arithmetic Gevrey series [5,6]. A slightly weaker version of Theorem2was first proved by Philippon [23]. Theorem2was then deduced in [1] from Philippon’s lifting theorem. In [1,23], the lifting theorem is derived from Nishioka’s theorem. Thanks to the work of André [7], pursued by Naguy and Szamuely [17], we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem2from theorems of the type of Theorem1. The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently, Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic independence criterion due to Philippon [22]. However, Philippon’s criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka’s theorem has the advantage that it can be quantified (see, for instance, [19]), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables. In this note, we use the approach recently introduced by the authors [3] to provide new and more elementary proofs of both Nishioka’s theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13], Loxton and van der Poorten [15], and Nishioka [20,21]. The main improvement comes from the

Boris Adamczewski and Colin Faverjon 1013

introduction of the so-called *relation matrices* whose existence is ensured by Hilbert Nullstellen- satz. In contrast with [1,23], we first prove the lifting theorem and then deduce Nishioka’s the- orem by using a classical argument, as in Shidlovskii’s proof of the Siegel–Shidlovskii theorem (see [10] or [25]). Beyond its elementary aspect, this new approach has the great advantage of be- ing generalisable within the framework of Mahler’s method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3].

##### 2. Lifting the linear relations

We first prove Theorem2in the particular case of linear relations.

**Theorem 3.** *Let f*1(*z*),..., *fm*(*z*) *be Mq-functions related by a Mahler system of the form* (1)*, and* *let α ∈* **Q***,*0 *< |α| <* 1*, be regular with respect to this system. Let L ∈* **Q**[*X*1,... ,*Xm*] *be a linear form* *such that* *L*( *f*1(*α*),..., *fm*(*α*))*=*0.

*Then, there exists L ∈***Q**[*z*, *X*1,... ,*Xm*]*, linear in X*1,... ,*Xm, such that*

*L*(*z*, *f*1(*z*),..., *fm*(*z*))*=* 0 *and L*(*α*, *X*1,... ,*Xm*)*= L*(*X*1,... ,*Xm*).

The proof of this theorem is divided into three subsections. We first establish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the *relation matrices*. Then, we construct an auxiliary function and use it to prove a *key* *lemma* about the structure of the linear relations between *f*1(*z*),..., *fm*(*z*). Finally, we show how this lemma allows us to lift any linear relation over**Q**between *f*1(*α*),..., *fm*(*α*) into a linear relation over **Q**(*z*) between *f*1(*z*),..., *fm*(*z*). Throughout this section, we keep the notation of Theorem3.

##### 2.1. Notation

Let *d* be a positive integer and *R* be a commutative ring. Given an indeterminate *x*, we let *Rx* denote the ring of formal power series with coefficients in *R*. If *R ⊂***C**, we let *R*{*x*} denote the ring of convergent power series with coefficients in *R*, that is those elements of *Rx* that are analytic in some neighborhood of the origin. Given a *d*-tuple of non-negative integers ***k** =* (*k*1,... ,*kd*), we set *|**k**|* :*= k*1*+ · · · + kd*. If *X*1,... ,*Xd*are indeterminates, we set ***X*** ***k*** :*= X* 1 *k₁* *· · · X* *dk* *d*. The total degree of a polynomial in *R*[*X*1,... ,*Xd*] is defined by Ã! X ***k*** deg *a**kX*** :*=*max{*|**k**|* : ***k** ∈ K*, *a**k**̸=* 0}. ***k**∈K* Given an *m × n* matrix *M* :*=* (*mi*, *j*) with coefficients in *R* and an *m × n* matrix ***µ** =* (*µi*, *j*) with nonnegative integer coefficients, we set ***µ*** Y*µ* *i*, *j* *M* :*= m* *i*, *j*. 1*≤i ≤m* 1*≤ j ≤n*

We use the standard Landau notation *O*. We also use the notation *≫* as follows. Writing that some property holds for all integers *λ ≫* 1 means that the corresponding property holds for all *λ* large enough; writing that some property holds for all integers *λ*1*≫ λ*2, *λ*3means that the corresponding property holds for all *λ*1that is sufficiently large with respect to *λ*2and *λ*3; writing that some property holds for all integers *λ*1*≫ λ*2*≫ λ*3means that the corresponding property holds for all *λ*1that is sufficiently large with respect to *λ*2, assuming that *λ*2is itself sufficiently large with respect to *λ*3.

##### 1014 Boris Adamczewski and Colin Faverjon

##### 2.2. Relation matrices

##### To shorten the notation, we set

***f*** (*z*) :*=* ( *f*1(*z*),..., *fm*(*z*)) *⊤*.

For every integer *k ≥* 0, we set

*q qk−*1 *Ak*(*z*) :*= A*(*z*)*A*(*z*)*· · · A*(*z*),

so that *A*0(*z*) *=* I*m*, the identity matrix of size *m*, *A*1(*z*)*= A*(*z*), and

*q* *k* ***f*** (*z*)*= Ak*(*z*) ***f*** (*z*), *∀ k ≥* 0. (2)

Let ***Y*** :*=* (*yi*, *j*)1*≤i*,*j ≤m*denote a matrix of indeterminates. Given a field **K** and a non-negative integer*δ*1, we let**K**[***Y***]*δ₁*denote the set of polynomials of degree at most*δ*1in each indeterminate *y* *i*, *j*. Given two non-negative integers *δ*1and *δ*2, we let **K**[***Y***, *z*]*δ₁*,*δ₂*denote the set of polynomials *P ∈* **K**[***Y***, *z*] of degree at most *δ*1in every indeterminate *yi*, *j*and of degree at most *δ*2in *z*. The identity theorem and the fact that *α* is a regular point with respect to (1) ensure that every *q* *k* polynomial *P ∈***Q**(*z*)[***Y***] is well-defined at the point (*Ak*(*α*),*α*) for all *k ≫* 1. Set © *q* *k* ª *I* :*= P ∈***Q**(*z*)[***Y***] : *P* (*Ak*(*α*),*α*) *=*0, *∀ k ≫*1.

2.2.1. *Estimates for the dimension of certain vector spaces* Let *δ*1and *δ*2be two non-negative integers. Set *I* (*δ*1) :*=I∩* **Q**(*z*)[***Y***]*δ₁*and *I* (*δ*1, *δ*2) :*=* <u>I</u> *∩***Q**[***Y***, *z*]*δ₁*,*δ₂*. Note that *I* (*δ*1, *δ*2) is a vector subspace of the finite dimensional **Q**-vector space **Q**[***Y***, *z*]*δ₁*,*δ₂*, and let *I*
*⊥* (*δ*1, *δ*2) denote a complement to *I* (*δ*1, *δ*2) in **Q**[***Y***, *z*]*δ₁*,*δ₂*.

**Lemma 4.** *There exists a positive integer c*1(*δ*1)*, that does not depend on δ*2*, such that*

dim **Q** *I* *⊥* (*δ*1, *δ*2)*∼ c*1(*δ*1)*δ*2, *as δ*2*tends to infinity.*

*m*2 **Proof.** Set *h* :*=* (*δ*1*+*1) and let ***ν***1,... ,***ν**h*denote an enumeration of the set of all matrices in *Mm*(**Z***≥*0) whose entries are at most *δ*1. Any polynomial *P ∈* **Q**(*z*)[***Y***]*δ₁*has a unique decomposi- tion of the form X *h* ***ν*** *P* (***Y***, *z*) :*= pj*(*z*)***Y**j*, *j =*1

where *pj*(*z*) *∈* **Q**(*z*), 1 *≤ j ≤ h*. Since, by definition, *I* (*δ*1) does not contain any non-zero elements of **Q**, it is a strict **Q**(*z*)-subspace of **Q**(*z*)[***Y***]*δ₁*. Thus, there exist an integer *d ≥* 1 and *d* vectors of polynomials (*bi*,1(*z*),... ,*bi*,*h*) *∈* <u>Q</u>[*z*] *h*, 1 *≤ i ≤ d*, which are linearly independent over **Q**(*z*) and such that for all *p*1(*z*),... ,*ph*(*z*) *∈* **Q**(*z*):

X *h* ***ν*** X *h* *pj*(*z*)***Y**j∈ I*(*δ*1)*⇐⇒ bi*, *j*(*z*)*pj*(*z*) *=* 0 *∀ i*, 1 *≤ i ≤ d*. (3) *j =*1 *j =*1

Since these polynomials only depend on *δ*1(and *I*), there exists *δ* *′* 1 *≥* 0, which only depends on *δ*1(and *I*), such that

X *δ₁* *κ* *′*

*bi*, *j*(*z*) *=*: *bi*, *j*,*κz*, *bi*, *j*,*κ∈* **Q**. *κ=*0 P*hj = **ν*** *j* Let us consider *P* (***Y***, *z*) :*=* 1 *pj*(*z*)***Y** ∈* **Q**[***Y***, *z*]*δ₁*,*δ₂*and set X *λ* *pj*(*z*) *=*: *pj*,*λz*, *λ∈***Z**

Boris Adamczewski and Colin Faverjon 1015

where the numbers *pj*,*λ*belong to **Q** and *pj*,*λ=*0 if *λ > δ*2or *λ <* 0. By (3), *P* belongs to *I* (*δ*1, *δ*2) if and only if X *h*X*δ₁* *′* *′*

*bi*, *j*,*κpj*,*γ−κ=*0, *∀* (*γ*, *i*), 0 *≤ γ ≤ δ*2*+ δ*1, 1 *≤ i ≤ d*. (4) *j =*1*κ=*0 The number of linearly independent equations in (4) is equal to the dimension of *I* *⊥* (*δ*1, *δ*2). As *δ*2tends to infinity, it is equivalent to the number of linearly independent equations in (4) such that *δ* *′* 1 *≤ γ ≤ δ*2. When *γ*, *δ* *′* 1 *≤ γ ≤ δ*2, is fixed, the number of linearly independent equations in (4) does not depend on *γ*. Hence there exists a positive integer *c*(*δ*1) which does not depend on *δ*2such that dim **Q** *I* *⊥* (*δ*1, *δ*2)*∼ c*(*δ*1)*δ*2, as *δ*2tends to infinity.

Note that a more detailed argument can also be found in [4, Section A.1]. □

**Lemma 5.** *For every pair of non-negative integers* (*δ*1, *δ*2)*, one has* *⊥ m*2*⊥* dim **Q** *I* (2*δ*1, *δ*2) *≤* 2 dim **Q** *I* (*δ*1, *δ*2).

**Proof.** Every *P ∈***Q**[***Y***, *z*]2*δ₁*,*δ₂*can be decomposed as

2 X *m*2 *P* (***Y***, *z*) *= eℓ*(***Y***) *δ₁* *Pℓ*(***Y***, *z*), (5) *ℓ=*1 *m*2 where we let *e*1(***Y***),... ,*e* 2 *m*2 (***Y***) denote the 2 distinct monomials of degree at most 1 in each *y* *i*, *j*, and where the polynomials *Pℓ*(***Y***, *z*) all belong to **Q**[***Y***, *z*]*δ₁*,*δ₂*. If each polynomial *Pℓ*belongs to *I* (*δ*1, *δ*2) then *P ∈ I* (2*δ*1, *δ*2). Hence, the decomposition (5) defines a linear map ³ ´2*m*2 **Q**[***Y***, *z*]*δ₁*,*δ₂*/*I* (*δ*1, *δ*2) *7−→***Q**[***Y***, *z*]2*δ₁*,*δ₂*/*I*(2*δ*1, *δ*2)

that is surjective. The result follows. □

2.2.2. *Nullstellensatz and relation matrices* In this section, we show how Hilbert’s Nullstellensatz allows us to ensure the existence of a matrix ***φ***, whose entries are all algebraic over **Q**(*z*), and which we call a *relation matrix*. Such a matrix encodes the linear relations over **Q**(*z*) between the functions *f*1(*z*),..., *fm*(*z*) and is the cornerstone of the proof of Theorem3. We first prove the following lemma. **Lemma 6.** *The set I is a radical ideal of* **Q**(*z*)[***Y***]*.* **Proof.** Checking that *I* is an ideal of **Q**(*z*)[***Y***] is not difficult. If *P*1, *P*2*∈ I*, then *P*1*+ P*2vanishes *q*
*k* at (*Ak*(*α*),*α*) for all *k ≫* 1 and hence *P*1*+ P*2*∈ I*. Now let *P*1*∈ I* and *P*2*∈* **Q**(*z*)[***Y***]. On the one *q* *kqk* hand, *P*1(*Ak*(*α*),*α*) *=* 0 for all *k ≫* 1 and *P*2(***Y***, *z*) is well-defined at (*Ak*(*α*),*α*) for *k ≫* 1. We deduce that *q* *kqk* <u>P</u>1(*Ak*(*α*),*α*)*P*2(*Ak*(*α*),*α*) *=* 0 *∀ k ≫* 1.

Hence *P*1*P*2*∈ I*. Let *P ∈* **Q**(*z*)[***Y***] be such that *P* *r* *∈ I* for some *r*. If *k* is a non-negative integer *q* *kr qk* such that *P* (*Ak*(*α*),*α*) *=*0, then *P* (*Ak*(*α*),*α*) *=*0. Hence *P ∈ I* and *I* is a radical ideal. □ S1/*d* Throughout this article, we let **A** *⊂d ≥*1**Q**((*z*)) denote the algebraic closure of **Q**(*z*) in the field of Puiseux series. By the Newton–Puiseux Theorem, **A** is algebraically closed.

**Lemma 7.** *There exists a matrix **φ***(*z*) *∈*GL*m*(**A**) *such that*

*P* (***φ***(*z*),*z*) *=*0,

##### for all polynomials P ∈ I.

##### 1016 Boris Adamczewski and Colin Faverjon

**Proof.** Let us consider the affine algebraic set *V* associated with the radical ideal *I*. That is,

*V* :*=* {***φ***(*z*)*∈ Mm*(**A**) : *P* (***φ***(*z*),*z*) *=*0, *∀ P ∈ I*}.

According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4,

p. 379]), *V* is non-empty as soon as *I* is a proper ideal of **Q**(*z*)[***Y***]. But the definition of *I* implies that non-zero constant polynomials do not belong to *I*. Hence *V* is non-empty. Now, let us assume by contradiction that det***φ***(*z*) *=* 0 for all ***φ***(*z*) in *V*. By Hilbert’s Nullstel- lensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial det***Y*** belongs to the radical of the ideal *I*. Hence det***Y** ∈ I* for *I* is radical. Thus, det*Ak*(*α*) *=* 0 for *k ≫* 1. This provides a contradiction since *Ak*(*α*) is invertible for all *k ≥* 0. We thus deduce that there exists an invertible matrix ***φ***(*z*) in *V*, as wanted. □ **Definition 8.** *A matrix **φ***(*z*) *∈* GL*m*(**A**) *satisfying the property of Lemma7is called a* relation matrix*.* The next lemma plays a central role in the proof of Theorem3. **Lemma 9.** *Let **φ***(*z*) *∈*GL*m*(**A**) *be a relation matrix. Then*
³ *k* ´ *P **φ***(*z*)*Ak*(*z*),*z* *q* *=*0,

*for all P ∈ I and all k ≥*0*.*

**Proof.** Let *P∈I*, ***φ***(*z*) *∈* GL*m*(**A**) be a relation matrix, and *k* be a non-negative integer. Set *q* *kqℓ* *Q*(***Y***, *z*) :*= P*(***Y** Ak*(*z*),*z*) *∈* **Q**(*z*)[***Y***]. For every *ℓ ≫* 1, the polynomial *Q*(***Y***, *α*) is well-defined and we have *q* *ℓqℓqℓqkqk+ℓ* *Q*(*Aℓ*(*α*),*α*)*= P*(*Aℓ*(*α*)*Ak*(*α*), (*α*))*= P*(*Ak+ℓ*(*α*),*α*) *=*0,

*q* *ℓ* since *Aℓ*(*α*)*Ak*(*α*)*= Ak+ℓ*(*α*). Hence *Q ∈ I* and

*q* *k* *P* (***φ***(*z*)*Ak*(*z*),*z*)*= Q*(***φ***(*z*),*z*) *=*0,

##### as wanted. □

2.2.3. *Analyticity and relation matrices* We address now the question of the analyticity of relation matrices. **Lemma 10.** *Let **φ***(*z*) *∈*GL*m*(**A**) *be a relation matrix. Then the three following properties holds for* *k ≫*1*.*
*q* *k*

(a) *The point α belongs to the disc of convergence of each of the functions f*1(*z*),..., *fm*(*z*)*.*
*q* *k*

(b) *Each entry of **φ***(*z*) *defines an analytic function on some neighborhood of α.*
*q* *k*

(c) *The matrix **φ***(*α*) *is invertible.*
*q* *k* **Proof.** Since lim*k→∞α =* 0 and *f*1(*z*),..., *fm*(*z*) are analytic on some neighborhood of 0, Prop- erty (a) holds for *k ≫* 1. Recall that an algebraic function has only finitely many singularities and *q* *k* finitely many zeros. Hence, for *k ≫* 1, *α* is neither a singularity of one of the entries of ***φ***(*z*) nor a zero of det***φ***(*z*). We deduce that Properties (b) and (c) hold for *k ≫* 1. □

##### 2.3. The key Lemma

Let X *m* *L*(*X*1,... ,*Xm*) *=*: *τjXi∈* **Q**[*X*1,... ,*Xr*] *j =*1

Boris Adamczewski and Colin Faverjon 1017

be defined as in Theorem3. Set ***τ*** :*=* (*τ*1,... ,*τm*) *∈* **Q** *m* and ***X*** :*=* (*X*1,... ,*Xm*) *⊤*, so that *L*(***X***) *= **τX***. Given a matrix of indeterminates ***Y*** :*=* (*yi*, *j*)1*≤i*,*j ≤m*, we set X *F* (***Y***, *z*) :*= τiyi*, *jfj*(*z*) *=**τY f*** (*z*) *∈* **Q**{*z*}[***Y***], *i*, *j*

where we recall that ***f*** (*z*) :*=* ( *f*1(*z*),..., *fm*(*z*)) *⊤*. Note that *F* is a linear form in ***Y***. Evaluating at (I*m*, *α*), where I*m*is the identity matrix of size *m*, we obtain that

X *m* *F*(I*m*, *α*) *= τifi*(*α*)*= L*( ***f*** (*α*))*=*0. (6) *i =*1

**Remark 11.** We have *F* (***Y***, *z*) *∈* **Q**[***Y***, ***f*** (*z*)] *⊂* **Q**{*z*}[***Y***]. Also, *F* (***Y***, *z*) can be seen as an element of **Q**[***Y***]*z*, as we will sometimes do in what follows.

2.3.1. *Iterated relations* For every *k ≥* 0, Equality (2) implies the following equality in **A**[***Y***]:
##### F (Y, z) =τY f (z)

*q* *k* *=**τY** Ak*(*z*) ***f*** (*z*) (7)

*q* *k* *= F*(***Y** Ak*(*z*),*z*).

The point *α* being regular with respect to (1), we deduce from (6) that

*q* *k* *F* (*Ak*(*α*),*α*) *=*0, *∀ k ≥* 0. (8)

2.3.2. *The matrices* **Θ***k*(*z*) From now on, we fix a relation matrix ***φ***(*z*) and a non-negative integer *k*0such that the properties of Lemma10hold for all *k ≥ k*0. Set
*q* *k* 0 *ξ* :*= α*. (9)

Item (a) in Lemma10ensures the existence of a positive real number *r*1*<*1 such that 0 *< |ξ| < r*1 and such that all the power series *f*1(*z*),..., *fm*(*z*) have a radius of convergence larger than *r*1. Then, by Item (b) in the same lemma, we can choose *r*2*>* 0 satisfying 0 *< |ξ| + r*2*< r*1and such that the coefficients of the matrix ***φ***(*z*) are analytic on the disc *D*(*ξ*, *r*2). For every *k ≥ k*0, we set

*q* *k* 0*−*1 **Θ***k*(*z*) :*= Ak₀*(*α*)***φ***(*α*) ***φ***(*z*)*Ak−k₀*(*z*) (10)

so that we have **Θ***k*(*ξ*)*= Ak*(*α*), for every *k ≥ k*0.

**Remark 12.** By Lemma10, the coefficients of **Θ***k₀*(*z*) are analytic on the disc *D*(*ξ*, *r*2). On the other hand, one has *q* *k−*1*−k*0 **Θ***k*(*z*) *=* **Θ***k−*1(*z*)*A*(*z*), *∀ k > k*0.

This implies that, for every *k ≥ k*0, the coefficients of **Θ***k*(*z*) are analytic on some neighborhood of *ξ*, that is on some disc *D*(*ξ*, *rk*) *⊂ D*(*ξ*, *r*2). In what follows, we will consider the expression *q* *k−k*0*qk−k*0*qk−k*0 *F* (**Θ***k*(*z*),*z*). Formally, it is a polynomial in *f*1(*z*),..., *fm*(*z*) and the entries of **Θ***k*(*z*). Note that it also defines an analytic function on *D*(*ξ*, *rk*) *⊂ D*(*ξ*, *r*2). In addition, *F* (**Θ***k₀*(*z*),*z*) is analytic on *D*(*ξ*, *r*2). Indeed, the functions *f*1(*z*),..., *fm*(*z*) are analytic on *D*(0,*r*1)*⊃ D*(*ξ*, *r*2), while our choice of *k*0ensures that the entries of **Θ***k₀*(*z*) are analytic on *D*(*ξ*, *r*2).

##### 1018 Boris Adamczewski and Colin Faverjon

2.3.3. *The key lemma* The end of the section is devoted to proof of the following result. **Lemma 13.** *One has F*(**Θ***k₀*(*z*),*z*) *=* 0*.* In what follows, we argue by contradiction, assuming that
*F* (**Θ***k₀*(*z*),*z*)*̸=* 0. (11)

We divide the proof of Lemma13into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an *auxiliary* *function* by considering some sort of Padé approximant of type I for the first powers of *F* (***Y***, *z*). In Step (UB) we compute some *upper bound* for the absolute value of the evaluation of our auxiliary *q* *k* function at (*Ak*(*α*),*α*), for large*k*, by means of analytic estimates. In Step (NV) we prove that our *q* *k* auxiliary function is *non-vanishing* at (*Ak*(*α*),*α*) for infinitely many *k*. In Step (LB), we provide *q* *k* a *lower bound* for the absolute value of the evaluation of our auxiliary function at (*Ak*(*α*),*α*), for infinitely many *k*, by using Liouville’s inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction. P *λ* **Step (AF).** Given a formal power series *E* :*=λ≥*0*eλ*(***Y***)*z ∈* **Q**[***Y***]*z* and an integer *p >* 0, we let

*p* X *−*1 *Ep*:*= eλ*(***Y***)*z* *λ* *∈* **Q**[***Y***, *z*] *λ=*0

denote the truncation of *E* at order *p* with respect to *z*. We recall that *I* *⊥* (*δ*1, *δ*2) is a complement to *I* (*δ*1, *δ*2) in **Q**[***Y***, *z*]*δ₁*,*δ₂*. j k **Lemma 14.** *Let δ*1*≥* 0 *and δ*2*≫ δ*1*be two integers. Let p* :*=* <u>δ</u> *m* <u>1</u> 2 <u>δ</u> *+* <u>2</u> 2 *. Then there exist polynomials*

*P ∈ I* *⊥* (*δ*, *δ*)*,*0*≤ i ≤ δ, not all zero, such that the formal power series* 2 *i* 1 2 1

X *δ₁* *j* *E* (***Y***, *z*) :*= Pj*(***Y***, *z*)*F* (***Y***, *z*) *∈* **Q**[***Y***]*z* *j =*0

*q* *k−k*0 *satisfies Ep*(**Θ***k*(*z*),*z*) *=* 0 *for all k ≥ k*0*.*

**Proof.** Set *q* *k* 0*−*1 *J* (*δ*1, *δ*2) :*=* {*P ∈***Q**[*z*, ***Y***] : *P* (*Ak₀*(*α*)***φ***(*α*) ***Y***, *z*)*∈ I*(*δ*1, *δ*2)}.

The **Q**-vector spaces *J* (*δ*1, *δ*2) and *I* (*δ*1, *δ*2) have same dimension. This follows directly from the fact that the map **Q**[***Y***, *z*]*δ₁*,*δ₂−→***Q**[***Y***, *z*]*δ₁*,*δ₂*

*q* *k* 0*−*1 *P* (***Y***, *z*)*7−→ P*(*Ak₀*(*α*)***φ***(*α*) ***Y***, *z*)

*q* *k* 0*−*1 is an isomorphism, the matrix *Ak₀*(*α*)***φ***(*α*) being invertible. Furthermore, we have

*q* *k−k*0 *P* (**Θ***k*(*z*),*z*) *=*0, *∀ P ∈ J*(*δ*1, *δ*2), *∀ k ≥ k*0. (12)

*q* *k* 0*−*1 Indeed, if *P ∈ J*(*δ*1, *δ*2), then *P* (*Ak₀*(*α*)***φ***(*α*) ***Y***, *z*)*∈ I*(*δ*1, *δ*2), and Lemma9implies that

*q* *k* 0*−*1 *qk* *P* (*Ak₀*(*α*)***φ***(*α*) ***φ***(*z*)*Ak*(*z*),*z*) *=*0, *∀ k ≥* 0.

For *k ≥ k*0, replacing *k* by *k − k*0in the previous equality, we obtain that

*q* *k* 0*−*1 *qk−k*0 *P* (*Ak₀*(*α*)***φ***(*α*) ***φ***(*z*)*Ak−k₀*(*z*),*z*) *=*0.

*q* *k−k*0 By (10), we thus have *P* (**Θ***k*(*z*),*z*) *=*0.

Boris Adamczewski and Colin Faverjon 1019

Let *p* be as in the lemma and let us consider the three **Q**-linear maps: (¡ ¢ *⊥ δ₁+*1 *I* (*δ*1, *δ*2)

(*P*0(***Y***, *z*),... ,*Pδ₁*(***Y***, *z*))

*↓* ( **Q**[***Y***]2*δ₁z* P*δj =* 1 *j* *E* (***Y***, *z*) :*= Pj*(***Y***, *z*)*F* (***Y***, *z*) 0 *↓* ( **Q**[***Y***, *z*]2*δ₁*,*p−*1

##### Ep(Y, z)

*↓* ( **Q**[***Y***, *z*]2*δ₁*,*p−*1/*J*(2*δ*1,*p −*1)

##### Ep(Y, z) mod J(2δ1,p −1)

Note that these maps are well-defined. By Lemma4, the dimension of the **Q**-vector space *⊥* <u>c₁(δ₁)</u> *I* (*δ*1, *δ*2) is at least equal to *δ*2, assuming that *δ*2is large enough. It follows that 2 ³¡

|¢|´ c (δ )|
|---|---|
|⊥ δ +1|1 1|
|1 2|1|

1 dim *I* (*δ*, *δ*) *≥* (*δ +*1)*δ*2. (13) **Q** 2 For every pair of non-negative integers (*u*, *v*), set

*J* (*u*, *v*) :*=* **Q**[***Y***, *z*]*u*,*v*/*J* (*u*, *v*).

Since *J* (*δ*1, *δ*2) and *I* (*δ*1, *δ*2) have same dimension, Lemma5implies that

*m*2 dim *J*(2*δ*1,*p −*1)*≤* 2 dim *J* (*δ*1,*p −*1). **Q Q**

Now, if *δ*2is sufficiently large, Lemma4ensures that

dim *J* (*δ*1,*p −*1)*≤* 2*c*1(*δ*1)*p*. **Q**

On the other hand, the choice of *p* ensures that

¡ ¢ <u>c1(δ1)</u> *m²* 2 2*c*1(*δ*1)*p <* (*δ*1*+*1)*δ*2 2 and (13) implies that ³¡ ¢ ´ ³ ´ *⊥ δ +*11 dim *I* (*δ*1, *δ*2) *>*dim **Q**[***Y***, *z*]2*δ₁*,*p−*1/*J*(2*δ*1,*p −*1). **Q Q**

Hence the **Q**-linear map defined by

(*P*0(***Y***, *z*),... ,*Pδ₁*(***Y***, *z*)) *7−→ Ep*(***Y***, *z*) mod *J*(2*δ*1,*p −*1)

*⊥* has a non-trivial kernel. We deduce the existence of polynomials *P*0,... ,*Pδ₁*in *I* (*δ*1, *δ*2), not all *qk−k*0 zero, such that *Ep∈ J* (2*δ*1,*p −*1). By (12), we obtain that *Ep*(**Θ***k*(*z*),*z*) *=*0 for all *k ≥ k*0. This ends the proof. □

Let *E ∈* **Q**[***Y***]*z* be a formal power series satisfying the properties of Lemma14and let *v*0be the smallest index such that the polynomial *Pv₀*is non-zero. Then the formal power series X *j −v* E(***Y***, *z*) :*= Pj*(***Y***, *z*)*F* (***Y***, *z*)0*∈* **Q**[***Y***]*z* *j ≥v*0

is the auxiliary function that we were looking for. Note that we have

*v*0*= E*(***Y***, *z*). E(***Y***, *z*)*F* (***Y***, *z*) (14)

##### 1020 Boris Adamczewski and Colin Faverjon

*q* *k−k*0 **Warning.** The function E(**Θ***k*(*z*),*z*) can be thought of as a simultaneous Padé approx- *q* *k−k*0 imant of type I for the first *δ*1th powers of *F* (**Θ***k*(*z*),*z*). However, we have to be care- *q* *k−k*0 ful: *F* (**Θ***k*(*z*),*z*) it is not necessarily a power series in *z*. It is a linear combination of *q* *k−k*0*qk−k*0 *f* 1

(*z*),..., *fm*(*z*) whose coefficients are only known to be algebraic over **Q**(*z*). We only
*q* *k−k*0 know that *F* (**Θ***k*(*z*),*z*) is analytic in some neighborhood of the point *ξ*.

**Step (UB).** The aim of this step is to prove that there exists a real number *c*2*>*0 such that

*q* *k−c* 2 *q* *k* *δ* 1 *δ* 2 *|*E(*Ak*(*α*),*α*)*| ≤ e*, *∀ k ≫ δ₂ ≫ δ₁*. (15)

*q* *k−k*0*v* 0*q* *k−k*0 According to Remark12, the functions E(**Θ***k*(*z*),*z*), *F* (**Θ***k₀*(*z*),*z*), and *E* (**Θ***k*(*z*),*z*) are all analytic on the disc*D*(*ξ*, *rk*). Hence they respectively have power series expansions of the form

*q* *k−k*0 *+∞* X *λ* E(**Θ***k*(*z*),*z*) *=*: *eλ*,*k*(*z − ξ*), *eλ*,*k∈* **C**, (16) *λ=*0 *+∞* X *F* (**Θ***k₀*(*z*),*z*) *v₀* *=*: *aλ*(*z − ξ*) *λ*, *aλ∈* **C**, (17) *λ=*0

*q* *k−k*0 *+∞* X *λ* *E* (**Θ***k*(*z*),*z*) *=*: *ϵλ*,*k*(*z − ξ*), *ϵλ*,*k∈* **C**. (18) *λ=*0

We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (15).

**Lemma 15.** *Let p be defined as in Lemma14. There exists a real number γ >*0*that does not depend* *on the integers δ*1, *δ*2*, λ, and k, and such that*

*−γqkp* *|ϵλ*,*k| ≤ e*, *∀ k ≫ δ*2*≫ δ*1, *λ*.

Using (7), we get that

*q* *k−k*0 *F* (**Θ***k*(*z*),*z*)*= F*(**Θ***k₀*(*z*),*z*), *∀ k ≥ k*0.

By (14), we thus have

*q* *k−k*0*v* 0*q* *k−k*0 E(**Θ***k*(*z*),*z*)*F* (**Θ***k*0(*z*),*z*) *= E*(**Θ***k*(*z*),*z*), (19)

for all *k ≥ k*0and all *z ∈ D*(*ξ*, *rk*). We use now our assumption that *F* (**Θ***k₀*(*z*),*z*) is non-zero (see (11)). There thus exists at least one non-zero coefficient *aλ*in (17). Let us consider the least integer *λ*0such that *aλ₀̸=* 0. Identifying the coefficients of (*z − ξ*) *λ₀* in the power series expansion of both sides of (19) with the help of (16), (17), and (18), we obtain that

*e* 0,*kaλ₀= ϵλ₀*,*k*, *∀ k ≥ k*0. (20)

Since **Θ***k*(*ξ*)*= Ak*(*α*) (see (10)) and *aλ₀*depends only on *δ*1but not on *k*, we infer from Lemma15, Equality (20), and the definition of *p* (see Lemma14), the existence of a real number *c*2*>* 0 that does not depend on *δ*1, *δ*2, and *k*, such that ¯ *k* ¯ ¯ *k−k* ¯ ¯*q*¯ ¯*q*0 ¯ ¯E(*Ak*(*α*),*α*)¯*=*¯E(**Θ***k*(*ξ*),*ξ*)¯

*= |e*0,*k|*

*= |ϵλ₀*,*k|*/*|aλ₀|*

*−c*2*qkδ*1*δ*2 *≤ e*, *∀ k ≫ δ ≫ δ*.

This proves the upper bound (15), as wanted. Now, it remains to prove Lemma15.

Boris Adamczewski and Colin Faverjon 1021

**Proof of Lemma15.** Set *G*(***Y***, *z*) :*= E*(***Y***, *z*)*− Ep*(***Y***, *z*) *∈* **Q**{*z*}[***Y***],

where *p* is defined as in Lemma14. By Lemma14, we have

*q* *k−k*0*qk−k*0 *G*(**Θ***k*(*z*),*z*)*= E*(**Θ***k*(*z*),*z*), *∀ k ≥ k*0. (21)

Let ***ν***1,... ,***ν**s*denote an enumeration of all the *m × m* matrices with coefficients in the set {0, 1,..., 2*δ*1}. There exists a unique decomposition of the form X *s*X*∞* *λ **ν*** *G*(***Y***, *z*) *=*: *gλ*,*iz **Y**i*, *i =*1*λ=p*

where *gλ*,*i∈* **Q**. For every *i*, 1 *≤ i ≤ s*, we define the formal power series

X *∞* *λ* *Gi*(*z*) :*= gλ*,*iz ∈* **Q***z*. *λ=p*

By definition of *F* (***Y***, *z*), these series belong to **Q**[*z*, ***f*** (*z*)]. In particular, they are analytic on some disc *D*(0,*r*) with *r > r*1(where *r*1is defined at the beginning of Section2.3.2). From the Cauchy– Hadamard inequality, there exists a positive real number *γ*1(*δ*1, *δ*2) such that

*|gλ*,*i| ≤ γ*1(*δ*1, *δ*2)*r*1 *−λ*, *∀ λ ≥* 0. (22)

*q* *k−k*0 For every *k ≥ k*0, *Gi*(*z*) can thus be written as

*q* *k−k*0X *∞* *λ* *Gi*(*z*) *=*: *gλ*,*i*,*kz*, (23) *λ=qk−k*0 *p*

with *gλ*,*i*,*k∈* **Q**. Furthermore, this power series is absolutely convergent on the disc *D*(0,*r*1). Since *r* 1*≤*1, we deduce from (22) that *−λqk*0*−k−λ* *|gλ*,*i*,*k| ≤ γ*1(*δ*1, *δ*2)*r* 1 *≤ γ*1(*δ*1, *δ*2)*r*1, (24)

*q* *k−k*0 for all *λ ≥* 0, *i ∈* {1,... ,*s*}, and *k ≥ k*0. On the other hand, every function*Gi*(*z*), 1 *≤ i ≤ s*,*k ≥ k*0, is analytic on the disc *D*(*ξ*, *rk*). Thus, we can write

*q* *k−k*0X *∞* *λ* *Gi*(*z*) *=*: *hλ*,*i*,*k*(*z − ξ*), (25) *λ=*0 where *hλ*,*i*,*k∈* **C**. Since by assumption *D*(*ξ*, *rk*) *⊂ D*(0,*r*1), the two power series expansions (23) and (25) match on *D*(*ξ*, *rk*). Using the equality

*γ γ* X *γ* *γγ−λ λ* Ã!

*z =*((*z − ξ*)*+ ξ*) *= ξ* (*z − ξ*) (26) *λ=*0 *λ*

and identifying, for every *λ ≥* 0, the coefficients of (*z − ξ*) *λ* in (23) and (25), we deduce that Ã! X *γ* *γ−λ* *hλ*,*i*,*k= gγ*,*i*,*kξ*. (27) *γ≥qk−k*0*p* *λ* *γ≥λ*

For *γ ≥ λ*, one has Ã! *γ* <u>γ!</u>*λ* *= ≤ γ*. (28) *λ* (*γ − λ*)!*λ*!

Given *λ ≥* 0, we have that *λ < q* *k−k₀* *p* as soon as *k* is large enough, and since *|ξ| < r*1, we infer from (24), (27) and (28) the existence of a real number *γ*2*>* 0 that does not depend on *δ*1, *δ*2, *λ*, and *k*, such that *−γ*2*qkp* *|hλ*,*i*,*k| ≤ e*, *∀ k ≫ δ*, *δ*, *λ*. (29)

##### 1022 Boris Adamczewski and Colin Faverjon

Now, we proceed to bound the absolute value of the coefficients of the power series expansion in *z − ξ* of **Θ***k*(*z*) ***ν*** *i*, 1 *≤ i ≤ s*. Given a power series*Q*(*z*) *∈* **Q**{*z*} and *k ≥* 0, we write

*q* *k−k*0X *∞* *λ* *Q*(*z*) *=*: *qλ*,*k*(*z − ξ*). *λ=*0

*q* *k−k*0 For all *k* large enough, *ξ* belongs to the domain of analyticity of *Q*(*z*). Using again (26) and (28) we obtain that, for every *λ ≥* 0, *|qλ*,*k| = O*(1) as *k* tends to infinity, where the underlying constant in the *O* notation depends both on *Q*(*z*) and *λ*. Fix some *λ ≥* 0. Let *v ≥* 0 be an integer such that the entries of *z* *v* *A*(*z*) have no poles at 0. The entries of *z* *v* *A*(*z*) are convergent *q* *k−k*0 power series at 0, and the points *ξ* belong to their domain of analyticity for *k* large enough. Then, the coefficients of (*z − ξ*) *λ* in the power series expansion in *z − ξ* of each of the entries of *v qk−k*0*qk−k*0 *z A*(*z*) belong to *O*(1) as *k* tends to infinity. Using (26), we write  *k−k*Ã! *−*1 *v q*X0*k−k₀* *−v qk−k*0*−v qk−k*01 *v q−λ λ* *z = ξ + ξ* (*z − ξ*) *λ=*1 *λ*

*−v qk−k*0 *= ξ* Ã Ã!!

|∞|λ|t|
|---|---|---|
|λ=1|t =1 λ₁+···+λ|=λ i =1|
|∞ λ=0 λ,k|λ||
|||3|

X *−v qk−k*0 X X Y *v qk−k₀* *−λ λ* *+ ξ ξi*(*z − ξ*) *t* *λi*

X *=*: *r* (*z − ξ*).

Using (28), we deduce the existence of a real number*γ >*0 which does not depend on*k* and such *γ* 3 *q* *k* that *|rλ*,*k| = O*(*e*) as *k* tends to infinity. It follows that the absolute value of the coefficient *λ qk−k*0 of (*z − ξ*), in the power series expansion in *z − ξ* of each of the entries of *A*(*z*), belongs to *γ* 3 *q* *k* *O* (*e*) as *k* tends to infinity, where the underlying constant in the *O* notation depends on *λ* but not on *δ*1, *δ*2, and *k*. By Remark12, the monomial **Θ***k*(*z*) ***ν*** *i*is analytic on *D*(*ξ*, *r* *k* ) for every *i*, 1 *≤ i ≤ s*, and every *k ≥ k*0. Thus, we can write *+∞* X **Θ***k*(*z*) ***ν*** *i=*: *θ* *λ*,*i*,*k*(*z − ξ*) *λ*, (30) *λ=*0 where *θλ*,*i*,*k∈* **C**. Using the recurrence relation

*q* *k−k*0 **Θ***k+*1(*z*) *=* **Θ***k*(*z*)*A*(*z*),

we obtain the existence of a real number *γ*4(*λ*) *>* 0 that does not depend on *i*, *δ*1, *δ*2, and *k*, such that the absolute value of the coefficient of (*z − ξ*) *λ* in each of the entries of **Θ***k*(*z*) is at most *γ* 4

(*λ*)*qk*2
*e*. Since *|**ν**i| ≤* 2*m δ*1for each *i*, there exists a real number *γ*5(*λ*) *>* 0 that does not depend on *i*, *δ*1, *δ*2, and *k*, such that
*γ* 5

(*λ*)*δ*1*qk*
*|θλ*,*i*,*k| < e*, *∀ i*, 1 *≤ i ≤ s*, *∀ k ≥ k*0. (31)

From (18), (21), (25), and (30), we deduce that Ã! Ã! X *s +∞*X *λ* *+∞* X *λ* *+∞* X *λ* *hλ*,*i*,*k*(*z − ξ*) *θλ*,*i*,*k*(*z − ξ*) *= ϵλ*,*k*(*z − ξ*). (32) *i =*1 *λ=*0 *λ=*0 *λ=*0

Finally, identifying the coefficents of (*z − ξ*) *λ* in both sides of (32), we have

X *s*X*λ* *ϵ* *λ*,*k= hγ*,*i*,*kθλ−γ*,*i*,*k*. *i =*1*γ=*0

Boris Adamczewski and Colin Faverjon 1023

Note that *p ≫ δ*1when *δ*2*≫ δ*1. Inequalities (29) and (31) imply the existence of a real number *γ*6*>*0 that does not depend on *δ*1, *δ*2, *λ*, and *k*, and such that

*−γ*6*qkp* *|ϵλ*,*k| ≤ e*, *∀ k ≫ δ*2*≫ δ*1, *λ*.

Setting *γ* :*= γ₆*, this ends the proof. □

**Step (NV).** Let us first recall that by (8) we have

*q* *k* *F* (*Ak*(*α*),*α*) *=*0, *∀ k ≥* 0.

By construction of our auxiliary function, we deduce that

*q* *kqk* E(*Ak*(*α*),*α*)*= Pv*0(*Ak*(*α*),*α*).

Furthermore, since this construction ensures that *Pv₀∉ I*, there exists an infinite set of positive integers *E* such that *q* *k* *Pv₀*(*Ak*(*α*),*α*)*̸=* 0, *∀ k ∈ E*.

Without any loss of generality, we assume that *k ≥ k*0for all *k ∈ E*.

**Step (LB).** Given an algebraic number *β*, we let*h*(*β*) denote the absolute logarithmic Weil height of *β* (see [26, Chapter 3] for a definition). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the logarithmic Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers *β* and *γ*, one has (see [26, Property 3.3]):

*h*(*β + γ*)*≤ h*(*β*)*+ h*(*γ*) *+*log 2

*h*(*βγ*)*≤ h*(*β*)*+ h*(*γ*) (33)

*h*(*β* *n* )*= |n|h*(*β*), *β ̸=* 0, *n ∈***Z**. P ***k*** Let *P* :*=**k**∈Ka**kX** ∈* **Q**[*X*1,... ,*Xn*], and *β*1,... ,*βn∈* **Q**, we deduce from [26, Lemma 3.7] that X *n*X*n*X *h*(*P* (*β*1,... ,*βn*))*≤* log(1*+*deg*X* *i*

(*P*))*+* (deg*X*
*i*

*P*)*h*(*βi*) *+ h*(*a**k***). (34)
*i =*1 *i =*1 ***k**∈K* Given a number field **k**, we have the fundamental *Liouville inequality* (see [26, p. 82]):

log*|β| ≥ −*[**k** : **Q**]*h*(*β*), *∀ β ̸=*0 *∈* **k**. (35)

*q* *k* We are going to use (35) to find a lower bound for *|*E(*Ak*(*α*),*α*)*|*. A simple computation by induction on *k* shows that the height of each entry of *Ak*(*α*) is at most *γq* *k* for some *γ >* 0 that does not depend on *k* (see [4, Section A.2] for more details). The polynomial *Pv₀*(***Y***, *z*) has degree at most *δ*1in each indeterminate *yi*, *j*and degree at most *δ*2in *z*. Furthermore, its coefficients are algebraic numbers which only depend on the parameters *δ*1and *δ*2. Using (33) and (34), *q* *kk* we obtain that the height of the algebraic number *Pv₀*(*Ak*(*α*),*α*) is at most *c q δ*2for some constant*c* that does not depend on*δ*1, *δ*2, and*k*, assuming that*k ≫ δ*2*≥ δ*1. Since these algebraic numbers belong to a fixed number field, Liouville’s inequality ensures the existence of *c*3*>*0 that does not depend on *δ*1, *δ*2, and *k*, and such that

*q* *kqk−c* 3 *q* *k* *δ* 2 *|*E(*Ak*(*α*),*α*)*| = |Pv*0(*Ak*(*α*),*α*)*| ≥ e*, *∀ k ∈ E*, *k ≫ δ₂ ≥ δ₁*. (36)

We are now ready to end the proof of our key lemma.

**Proof of Lemma13.** By Inequalities (15) and (36), we obtain that

*−c*3*qkδ*2*qk−c*2*qkδ*1*δ*2 *e ≤ |*E(*Ak*(*α*),*α*)*| ≤ e*, *∀ k ∈ E*, *k ≫ δ₂ ≫ δ₁*.

We deduce that *c* 3*≥ c*2*δ*1.

##### 1024 Boris Adamczewski and Colin Faverjon

Since *c*2and *c*3are positive numbers which do not depend on *δ*1, this provides a contradiction, as soon as *δ₁* is large enough. □

##### 2.4. End of the proof of Theorem3

The entries of ***φ***(*z*) being algebraic over **Q**(*z*), they generate a finite extension of **Q**(*z*). Let **k** *⊂* **A** denote this extension and let *γ ≥* 1 be the degree of **k**. We recall that **A** is the algebraic closure of **Q**(*z*) in the field of Puiseux series. Choosing a primitive element *ϕ*(*z*) in **k**, we obtain a decomposition of the form *γ* X *−*1 ***φ***(*z*) *=*: ***φ**j*(*z*)*ϕ*(*z*) *j*, (37) *j =*0

where the matrices***φ**j*(*z*), 0 *≤ j ≤ γ−*1, have coefficients in**Q**(*z*). Let*d* (*z*) *∈* **Q**[*z*] denote a common denominator of the entries of the matrices ***φ**j*(*z*). Without any loss of generality, we can assume *q* *k* 0 that in (9) the integer *k*0has been chosen large enough so that *ϕ*(*z*) is analytic at *ξ = α* and *q* *k* 0 *d* (*α*)*̸=* 0. Let *q*(*z*) denote the least common multiple of the denominators of the entries of the matrix *A* *−* *k₀* 1

(*z*). Since *α* is assumed to be regular with respect to the Mahler system (1), we have
that *q*(*α*)*̸=* 0. *q* *k* 0 By Lemma13, we know that *F* (**Θ***k₀*(*z*),*z*) *=* 0, and substituting *z* for *z*, we obtain that *q* *k* 0*qk*0 *F* (**Θ***k₀*(*z*),*z*) *=*0. The function *F* (***Y***, *z*) being linear in ***Y***, we deduce that Ã*k* 0 ! <u>d (z</u> *q* <u>)q(z)</u>*qk*0*qk*0 *F* *k* 0 **Θ***k₀*(*z*),*z =*0. *d* (*αq*)*q*(*α*)

*q* *k* 0*qk*0*−*1 Writing **Θ***k₀*(*z*) *=* **Θ***k₀*(*z*)*Ak₀*(*z*) *Ak₀*(*z*) and using (7), we get that Ã*k* 0 ! <u>d (z</u> *q* <u>)q(z)</u>*qk*0*−*1 *F* *k* 0 **Θ***k₀*(*z*)*Ak₀*(*z*), *z =*0. (38) *d* (*αq*)*q*(*α*)

Now, let us consider the linear form in *X*1,... ,*Xn*defined by: Ã*k* 0 ! <u>d (z</u> *q* <u>)q(z)</u>*qk*0*−*1 *Q*(*z*, ***X***) :*= **τ*** *k* 0 **Θ***k₀*(*z*)*Ak₀*(*z*) ***X***. *d* (*αq*)*q*(*α*)

*q* *k* 0*qk*0 Thus, the coefficient of each *Xi*in *Q*(*z*, ***X***) belongs to **Q**[*z*, *ϕ*(*z*)]. Since *ϕ*(*z*) is analytic at *q* *k* 0 *α*, the coefficients of *Q*(*z*, ***X***) are analytic at *α*. Moreover, since **Θ***k₀*(*α*) *=* **Θ***k₀*(*ξ*) *= Ak₀*(*α*), we deduce that

##### Q(α, X) =τX = L(X).

Finally, it follows from (38) that

##### Q(z, f (z))=0.

There is only one point left to address: we have lifted the linear relation between *f*1(*α*),..., *fm*(*α*) *q* *k* 0 into a linear relation between *f*1(*z*),..., *fm*(*z*), but this relation is over **Q**[*z*, *ϕ*(*z*)]. Since the field **Q**(*z*, ***f*** (*z*)) is a regular extension of **Q**(*z*) (see [1, Lemme 3.2]), we have that **Q**(*z*)(***f*** (*z*)) and **A** are *q* *k* 0 linearly disjoint over **Q**(*z*) (see [14, Chapter VIII]). Let *δ* denote the degree of *ϕ*(*z*) over **Q**(*z*), so *q* *k* 0*j* that the functions *ϕ*(*z*), 0 *≤ j ≤ δ−*1, are linearly independent over **Q**(*z*). Since **Q**(*z*<u>)(</u>***f*** (*z*)) and **A** are linearly disjoint over **Q**(*z*), these functions remain linearly independent over **Q**(*z*)(***f*** (*z*)). Thus, splitting the linear form*Q* as

*δ* X *−*1 *k* 0 *Q =*: *Qj*(*z*, ***X***)*ϕ*(*z* *q* ) *j*, *j =*0

Boris Adamczewski and Colin Faverjon 1025

where*Qj*(*z*, ***X***) *∈* **Q**[*z*, ***X***] are linear forms, we deduce that

*Qj*(*z*, ***f*** (*z*))*=*0, *∀ j*, 0 *≤ j ≤ δ −*1.

Finally, setting *δ* X *−*1 *k* 0 *L*(*z*, ***X***) :*= Qj*(*z*, ***X***)*ϕ*(*α* *q* ) *j* *∈* **Q**[*z*, ***X***], *j =*0

we obtain that*L*(*z*, ***f*** (*z*))*=*0 and*L*(*α*, ***X***)*= L*(***X***), as wanted. This ends the proof of Theorem3. □

##### 3. From linear to algebraic relations

In this section, we deduce Theorem2from Theorem3. The key observation is that, given *Mq*-functions *f*1(*z*),..., *fm*(*z*) related by a Mahler system, the monomials of a given degree in *f* 1

(*z*),..., *fm*(*z*) are also related by a Mahler system with no additional singularities. Let us first recall some notation. Let *A =* (*ai*, *j*) and *B* be matrices with entries in a given
commutative ring, with dimension, respectively, (*m*, *n*) and (*p*, *q*). The Kronecker product of *A* and *B* is the matrix *A⊗B*, of size (*mp*,*nq*) with block decomposition   *a*1,1*B · · · a*1,*nB*
......... 
*A⊗B* :*=*  .

##### am,1B · · · am,nB

If *d ≥* 1 is an integer, we also set *A* *⊗d* :*=* | *A ⊗ · · · ⊗* {z *A* }. *d* times We will use only basic facts about the Kronecker product that can be found in [12] and are also reproved in [4, Section A.3].

**Proof of Theorem2.** Let *d* denote the total degree of *P* and ***λ***1,... ,***λ**t*be an enumeration of the set {***λ** ∈* (**Z***≥*0) *m* : *|**λ**| = d*}. Then, we have

X *t* ***λ*** *P =*: *pj**X**j*, *j =*1

where *pj∈* **Q**and ***X*** :*=* (*X*1,... ,*Xm*). Set ***f*** (*z*) :*=* ( *f*1(*z*),..., *fm*(*z*)) *⊤*. The entries of the vector ***f*** (*z*) *⊗d*

are precisely the monomials of degree *d* in *f*1(*z*),..., *fm*(*z*), with some of them appearing several times (for example, the product *f*1(*z*) *f*2(*z*) appears twice in ***f*** (*z*) *⊗*2 ). Using [12, Lemma 4.2.10] and a straightforward induction on *d*, we obtain that

***f*** (*z*) *⊗d* *= A*(*z*) *⊗d* ***f*** (*z* *q* ) *⊗d*

. (39)
Since *α* is a regular point with respect to the system (1) the matrix *A*(*z*) is well-defined and *q* *k⊗d* invertible at *α* for all integers *k ≥* 0. The entries of the matrix *A*(*z*) being products of the *⊗d qk* entries of *A*(*z*), the matrix *A*(*z*) is well-defined at *α* for all integers *k ≥* 0. Furthermore, since *q* *kqk⊗d* det*A*(*α*)*̸=* 0 we have det*A*(*α*) *̸=* 0 (see [12, Corollary 4.2.11]), for all integers *k ≥* 0. Hence *α* is a regular point with respect to the system (39). For each *j*, 1 *≤ j ≤ t*, let *Ij⊂* {1,... ,*m* *d* } denote the set of integers *i* for which the *i*th entry of ***X*** *⊗d* is ***X*** ***λ**j*. For each *j*, we pick an integer *ij*in *Ij*. Let *Y*1,... ,*Ymd* be a family of indeterminates and let us consider the linear form *L* defined by

X *t* *L*(*Y*1,... ,*Ymd*) :*= pjYij*. *j =*1

##### 1026 Boris Adamczewski and Colin Faverjon

*⊗d **λ**j* We also let *g*1,... ,*gmd* denote the entries of ***f*** (*z*). By construction *gi*(*z*) *= **f*** (*z*) when *i ∈ Ij*. Thus, X*t* *L*(*g*1(*α*),... ,*gmd* (*α*))*= pjgij*(*α*)*= P*( *f*1(*α*),..., *fm*(*α*))*=*0. *j =*1

By Theorem3, there exists *L ∈***Q**[*z*, *Y*1,... ,*Ymd*] linear in *Y*1,... ,*Ymd*, such that

*L*(*z*, *g*1(*z*),... ,*gmd* (*z*))*=* 0 and *L*(*α*, *Y*1,... ,*Ymd*)*= L*(*Y*1,... ,*Ymd*). P*md* Write *L =*: *li*(*z*)*Yi*, where *l*0(*z*),... ,*lmd* (*z*) *∈* **Q**[*z*]. We deduce that *i =*1 ( *pj*if *i = ij*for some *j*, 1 *≤ j ≤ t*, *li*(*α*) *=* 0 otherwise.

Now, set Ã! X*t*X ***λ*** *P* (*z*, *X*1,... ,*Xm*) :*= li*(*z*) ***X**j*. *j =*1 *i ∈Ij* On the one hand, we have Ã! X*t*X ***λ*** *P* (*z*, *f*1(*z*),..., *fm*(*z*))*= li*(*z*) ***f*** (*z*)*j* *j =*1 *i ∈Ij* *md* X *= li*(*z*)*gi*(*z*) <u>i</u> *=*1 *= L*(*z*, *g*1(*z*),... ,*gmd* (*z*))*=*0,

while, on the other hand, we have Ã! X*t*X X*t* ***λ λ*** *P* (*α*, ***X***) *= li*(*α*) ***X**j= pj**X**j= P*(***X***). *j =*1 *i ∈Ijj =*1

##### This ends the proof. □

##### 4. Deducing Nishioka’s theorem from the lifting theorem

In this section, we show how to deduce Nishioka’s theorem from the lifting theorem.

**Proof of Theorem1.** We first note that the inequality

tr. deg ( *f*1(*α*),..., *fm*(*α*))*≤*tr. deg ( *f*1(*z*),..., *fm*(*z*)) **Q Q**(*z*) always holds. Hence we only have to prove that

*tα*:*=*tr. deg**Q**( *f*1(*α*),..., *fm*(*α*))*≥*tr. deg**Q**(*z*)( *f*1(*z*),..., *fm*(*z*))*=*: *tz*. (40)

Let *d ≥* 0 be an integer. We let *ϕα*(*d*) denote the dimension of the **Q**-vector space spanned by the monomials of degree at most *d* in *f*1(*α*),..., *fm*(*α*). We also let *ϕz*(*d*) denote the dimension of the **Q**(*z*)-vector space spanned by the monomials of degree at most*d* in *f*1(*z*),..., *fm*(*z*). Note that the functions 1, *f*1(*z*),..., *fm*(*z*) are related by the Mahler system of size *m +*1:       1 1 <u>1</u>  *q*  *f*1(*z*)       *f*1(*z*)    *=*    . (41) .. .  .   *A*(*z*)  ..  *q* *fm*(*z*) *fm*(*z*)

Furthermore, the point *α* remains regular with respect to this new system. Applying Theorem2 to (41), we obtain that *ϕα*(*d*)*≥ ϕz*(*d*), *∀ d ≥* 0. (42)

Boris Adamczewski and Colin Faverjon 1027

By a result of Hilbert, *ϕα*(*d*) and *ϕz*(*d*) are polynomials in *d* of degree respectively equal to *tα*and *t* *z*when *d ≫* 1 (see, for instance, the discussion around the Hilbert–Serre theorem in [27, p. 232]). Thus, there exist two positive real numbers *β* and *γ* such that

*ϕα*(*d*)*≤ βd* *t* *α*and *ϕ* *z*

(*d*)*≥ γd* *t* *z*, *∀ d ≫* 1.
Using (42), we deduce (40) as wanted. □

**Remark 16.** In the proof of Theorem1, we do not need the full strength of Hilbert’s result. Suitable estimates for *ϕα*(*d*) and *ϕz*(*d*) can be easily achieved by elementary means (see [4, Section A.4]).

**Remark 17.** At the end of our proof of Theorem2, we used the fact that the field extension **Q**(*z*, *f*1(*z*),..., *fm*(*z*)) is a regular extension of **Q**(*z*). We stress that this argument is not needed to deduce Nishioka’s theorem. Indeed, without using it, we still obtain that every **Q**-linear relation between *f*1(*α*),..., *fm*(*α*) can be lifted into a linear relation over the algebraic closure **A** <u>of</u> **Q**(*z*) between *f*1(*z*),..., *fm*(*z*). Then we could reproduce the previous argument, just replacing **Q**(*z*) by

**A**. We would derive the main result since
tr. deg **Q**(*z*) ( *f*1(*z*),..., *fm*(*z*))*=*tr. deg**A**( *f*1(*z*),..., *fm*(*z*)),

**A** being by definition algebraic over **Q**(*z*).

##### References

[1]B. Adamczewski, C. Faverjon, “Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques”, *Proc. Lond. Math. Soc.***115** (2017), no. 1, p. 55-90. [2]———, “Méthode de Mahler, transcendance et relations linéaires: aspects effectifs”, *J. Théor. Nombres Bordeaux* **30** (2018), no. 2, p. 557-573. [3]———, “Mahler’s method in several variables and finite automata”,[https://arxiv.org/abs/2012.08283](https://arxiv.org/abs/2012.08283), 2020. [4]———, “A new proof of Nishioka’s theorem in Mahler’s method”,[https://arxiv.org/abs/2210.14528](https://arxiv.org/abs/2210.14528), 2022. [5]Y. André, “Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité”, *Ann. Math.***151** (2000), no. 2,

p. 705-740.
[6]———, “Séries Gevrey de type arithmétique II. Transcendance sans transcendance”, *Ann. Math.***151** (2000), no. 2,

p. 741-756.
[7]———, “Solution algebras of differential equations and quasi-homogeneous varieties: a new differential Galois correspondence”, *Ann. Sci. Éc. Norm. Supér.***47** (2014), no. 2, p. 449-467. [8]F. Beukers, “A refined version of the Siegel–Shidlovskii theorem”, *Ann. Math.***163** (2006), no. 1, p. 369-379. [9]P. Dumas, “Récurrences mahlériennes, suites automatiques, études asymptotiques”, PhD Thesis, Université Bor- deaux I, Talence, 1993,[https://theses.hal.science/tel-00614660](https://theses.hal.science/tel-00614660). [10]N. I. Fel’dman, Y. V. Nesterenko, *Transcendental numbers. Number theory IV*, Encyclopaedia of Mathematical Sci- ences, vol. 44, Springer, 1998. [11]G. Fernandes, “Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka”, *Ann.* *Inst. Fourier* **68** (2018), no. 6, p. 2553-2580. [12]R. A. Horn, C. R. Johnson, *Topics in matrix analysis*, Cambridge University Press, 1994. [13]K. K. Kubota, “On the algebraic independence of holomorphic solutions of certain functional equations and their values”, *Math. Ann.***227** (1977), p. 9-50. [14]S. Lang, *Algebra, 3rd revised ed*, Graduate Texts in Mathematics, vol. 211, Springer, 2002. [15]J. H. Loxton, A. J. van der Poorten, “Arithmetic properties of the solutions of a class of functional equations”, *J. Reine* *Angew. Math.***330** (1982), p. 159-172. [16]K. Mahler, “Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen”, *Math. Z.* **32** (1930), p. 545-585. [17]L. Nagy, T. Szamuely, “A general theory of André’s solution algebras”, *Ann. Inst. Fourier* **70** (2020), no. 5, p. 2003-2129. [18]Y. V. Nesterenko, “Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers”, *Izv. Akad. Nauk SSSR, Ser. Mat.***41** (1977), p. 253-284. [19]K. Nishioka, “New approach in Mahler’s method”, *J. Reine Angew. Math.***407** (1990), p. 202-219. [20]———, “Algebraic independence by Mahler’s method and S-unit equations”, *Compos. Math.***92** (1994), no. 1, p. 87-

110.

##### 1028 Boris Adamczewski and Colin Faverjon

[21]———, “Algebraic independence of Mahler functions and their values”, *Tôhoku Math. J.***48** (1996), no. 1, p. 51-70. [22]P. Philippon, “Critères pour l’indépendance algébrique”, *Publ. Math., Inst. Hautes Étud. Sci.***64** (1986), p. 5-52. [23]———, “Groupes de Galois et nombres automatiques”, *J. Lond. Math. Soc.***92** (2015), no. 3, p. 596-614. [24]B. Randé, “Équations fonctionnelles de Mahler et applications aux suites *p*-régulières”, PhD Thesis, Université Bordeaux I, Talence, 1992,[https://theses.hal.science/tel-01183330](https://theses.hal.science/tel-01183330). [25]A. B. Shidlovskij, *Transcendental numbers*, De Gruyter Studies in Mathematics, vol. 12, Walter de Gruyter, 1989. [26]M. Waldschmidt, *Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential* *function in several variables*, Grundlehren der Mathematischen Wissenschaften, vol. 326, Springer, 2000. [27]O. Zariski, P. Samuel, *Commutative algebra II*, Graduate Texts in Mathematics, vol. 29, Springer, 1976.
