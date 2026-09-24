Comptes Rendus

Mathématique

Boris Adamczewski and Colin Faverjon

A new proof of Nishioka’s theorem in Mahler’s method

Volume 361 (2023), p. 1011-1028 Published online: 7 September 2023

https://doi.org/10.5802/crmath.458

This article is licensed under the Creative Commons Attribution 4.0 International License.

| |
|---|


http://creativecommons.org/licenses/by/4.0/

Les Comptes Rendus. Mathématique sont membres du Centre Mersenne pour l’édition scientifique ouverte

www.centre-mersenne.org e-ISSN : 1778-3569

Comptes Rendus Mathématique

2023, Vol. 361, p. 1011-1028

https://doi.org/10.5802/crmath.458

Number theory/Théorie des nombres

# A new proof of Nishioka’s theorem in Mahler’s method

### Boris Adamczewski∗,a and Colin Faverjona

a Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 69622 Villeurbanne Cedex, France E-mails: boris.adamczewski@math.cnrs.fr, faverjon@math.univ-lyon1.fr

Abstract. In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka’s theorem. Working with functions of several variables and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (e.g., a variant of the p-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka’s theorem, as well as of the lifting theorem more recently obtained by Philippon [23] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main results obtained in [3].

Manuscript received 25 October 2022, revised 15 December 2022, accepted 19 December 2022.

## 1. Introduction

Throughout this paper, we let q ≥ 2 denote a fixed integer. An Mq-function is a power series f (z) ∈ Q z satisfying a linear equation of the form

p0(z)f (z)+p1(z)f (zq)+···+pm(z)f (zqm) = 0,

where p0(z),...,pm(z) ∈ Q[z] are not all zero. In the study of Mq-functions, it is often more convenientto consider, instead of linear Mahler equations, linear systems of functional equations

of the form 

   , (1)

   = A(z)

  

f1(zq) . fm(zq)

f1(z) . fm(z)

 

where A(z) ∈ GLm(Q(z)) and f1(z),..., fm(z) ∈ Q z . Then, each power series fi(z) is an Mqfunction. We recall that an Mq-function is meromorphic in the open unit disc of C (see, for

∗ Corresponding author.

ISSN (electronic) : 1778-3569 https://comptes-rendus.academie-sciences.fr/mathematique/

instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [24, Théorème 4.3]. A point α ∈ C is said to be regular with respect to (1) if the matrix A(αqk) is both well-defined and invertible for all integers k ≥ 0.

In this framework, the main aim of Mahler’s method is to transfer results about the absence of algebraic (resp. linear) relations between the functions f1(z),..., fm(z) over Q(z) to the absence of algebraic (resp. linear) relations over Q between their values at non-zero algebraic points lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel–Shidlovskii theorem in the theory of Siegel E-functions (see [25]). Given a field K, a field extension L of K, and elements a1,...,am in L, we let tr.degK(a1,...,am) denote the transcendence degree over K of the field extension K(a1,...,am).

- Theorem 1 (Nishioka’s theorem). Let f1(z),..., fm(z) be Mq-functions related by a Mahler system of the form (1) and let α ∈ Q, 0 &lt; |α| &lt; 1, be regular with respect to this system. Then

tr.degQ(f1(α),..., fm(α)) = tr.degQ(z)(f1(z),..., fm(z)).

Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method, but it also suffers from some limitations which prevent it from covering important applications (see the discussion in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following refinement of Nishioka’s theorem, which we called lifting theorem (or théorème de permanence in French), is needed.

- Theorem 2 (Lifting theorem). Let f1(z),..., fm(z) be Mq-functions related by a Mahler system of the form (1) and let α ∈ Q, 0 &lt; |α| &lt; 1, be regular with respect to this system. Then for any homogenous polynomial P ∈ Q[X1,...,Xm] such that


P(f1(α),..., fm(α)) = 0, there exists a polynomial P ∈ Q[z,X1,...,Xm], homogeneous in X1,...,Xm, such that P(z, f1(z),..., fm(z)) = 0 and P(α,X1,...,Xm) = P(X1,...,Xm).

Again, Theorem 2 has an analog in the theory of E-functions: the lifting theorem proved by Beukers [8] using André’s theory of arithmetic Gevrey series [5, 6]. A slightly weaker version of

- Theorem 2 was first proved by Philippon [23]. Theorem 2 was then deduced in [1] from Philippon’s lifting theorem. In [1,23], the lifting theorem is derived from Nishioka’s theorem. Thanks to the work of André [7], pursued by Naguy and Szamuely [17], we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem 2 from theorems of the type of Theorem 1.


The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently, Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic independence criterion due to Philippon [22]. However, Philippon’s criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka’s theorem has the advantage that it can be quantified (see, for instance, [19]), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables.

In this note, we use the approach recently introduced by the authors [3] to provide new and more elementary proofs of both Nishioka’s theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13], Loxton and van der Poorten [15], and Nishioka [20,21]. The main improvement comes from the

introduction of the so-called relation matrices whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 23], we first prove the lifting theorem and then deduce Nishioka’s theorem by using a classical argument, as in Shidlovskii’s proof of the Siegel–Shidlovskii theorem (see [10] or [25]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler’s method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3].

- 2. Lifting the linear relations We first prove Theorem 2 in the particular case of linear relations.


- Theorem 3. Let f1(z),..., fm(z) be Mq-functions related by a Mahler system of the form (1), and let α ∈ Q, 0 &lt; |α| &lt; 1, be regular with respect to this system. Let L ∈ Q[X1,...,Xm] be a linear form such that


L(f1(α),..., fm(α)) = 0. Then, there exists L ∈ Q[z,X1,...,Xm], linear in X1,...,Xm, such that L(z, f1(z),..., fm(z)) = 0 and L(α,X1,...,Xm) = L(X1,...,Xm).

The proof of this theorem is divided into three subsections. We first establish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the relation matrices. Then, we construct an auxiliary function and use it to prove a key lemma about the structure of the linear relations between f1(z),..., fm(z). Finally, we show how this lemma allows us to lift any linear relation over Q between f1(α),..., fm(α) into a linear relation over Q(z) between f1(z),..., fm(z). Throughout this section, we keep the notation of Theorem 3.

- 2.1. Notation


Let d be a positive integer and R be a commutative ring. Given an indeterminate x, we let R x denote the ring of formal power series with coefficients in R. If R ⊂ C, we let R{x} denote the ring of convergent power series with coefficients in R, that is those elements of R x that are analytic in some neighborhood of the origin. Given a d-tuple of non-negative integers k = (k1,...,kd), we set |k| := k1 +···+kd. If X1,...,Xd are indeterminates, we set Xk := X1k1 ···Xdkd. The total degree of a polynomial in R[X1,...,Xd] is defined by

akXk := max{|k| : k ∈ K , ak ̸= 0}.

deg

k∈K

Given an m ×n matrix M := (mi,j) with coefficients in R and an m ×n matrix µ = (µi,j) with nonnegative integer coefficients, we set

miµ,ij,j .

Mµ :=

- 1≤i≤m
- 1≤j≤n


We use the standard Landau notation O. We also use the notation ≫ as follows. Writing that some property holds for all integers λ ≫ 1 means that the corresponding property holds for all λ large enough; writing that some property holds for all integers λ1 ≫ λ2,λ3 means that the corresponding property holds for all λ1 that is sufficiently large with respect to λ2 and λ3; writing that some property holds for all integers λ1 ≫ λ2 ≫ λ3 means that the corresponding property holds for all λ1 that is sufficiently large with respect to λ2, assuming that λ2 is itself sufficiently large with respect to λ3.

- 2.2. Relation matrices


To shorten the notation, we set

f (z) := (f1(z),..., fm(z))⊤. For every integer k ≥ 0, we set

Ak(z) := A(z)A(zq)··· A(zqk−1), so that A0(z) = Im, the identity matrix of size m, A1(z) = A(z), and

f (z) = Ak(z)f (zqk), ∀ k ≥ 0. (2)

Let Y := (yi,j)1≤i,j≤m denote a matrix of indeterminates. Given a field K and a non-negative integer δ1, we let K[Y ]δ1 denote the set of polynomials of degree at most δ1 in each indeterminate yi,j. Given two non-negative integers δ1 and δ2, we let K[Y ,z]δ1,δ2 denote the set of polynomials P ∈ K[Y ,z] of degree at most δ1 in every indeterminate yi,j and of degree at most δ2 in z. The identity theorem and the fact that α is a regular point with respect to (1) ensure that every polynomial P ∈ Q(z)[Y ] is well-defined at the point (Ak(α),αqk) for all k ≫ 1. Set

I := P ∈ Q(z)[Y ] : P(Ak(α),αqk) = 0, ∀ k ≫ 1 .

- 2.2.1. Estimates for the dimension of certain vector spaces


Let δ1 and δ2 be two non-negative integers. Set I(δ1) := I ∩ Q(z)[Y ]δ1 and I(δ1,δ2) := I ∩Q[Y ,z]δ1,δ2. Note that I(δ1,δ2) is a vector subspace of the finite dimensional Q-vector space Q[Y ,z]δ1,δ2, and let I⊥(δ1,δ2) denote a complement to I(δ1,δ2) in Q[Y ,z]δ1,δ2.

- Lemma 4. There exists a positive integer c1(δ1), that does not depend on δ2, such that dimQI⊥(δ1,δ2) ∼ c1(δ1)δ2, as δ2 tends to infinity.


Proof. Set h := (δ1 +1)m2 and let ν1,...,νh denote an enumeration of the set of all matrices in Mm(Z≥0) whose entries are at most δ1. Any polynomial P ∈ Q(z)[Y ]δ1 has a unique decomposition of the form

h

pj(z)Y νj ,

P(Y ,z) :=

j=1

where pj(z) ∈ Q(z), 1 ≤ j ≤ h. Since, by definition, I(δ1) does not contain any non-zero elements of Q, it is a strict Q(z)-subspace of Q(z)[Y ]δ1. Thus, there exist an integer d ≥ 1 and d vectors of polynomials (bi,1(z),...,bi,h) ∈ Q[z]h, 1 ≤ i ≤ d, which are linearly independent over Q(z) and such that for all p1(z),...,ph(z) ∈ Q(z):

h

h

pj(z)Y νj ∈ I(δ1) ⇐⇒

bi,j(z)pj(z) = 0 ∀ i, 1 ≤ i ≤ d . (3)

j=1

j=1

Since these polynomials only depend on δ1 (and I), there exists δ′1 ≥ 0, which only depends on

- δ1 (and I), such that


δ′1

bi,j,κzκ, bi,j,κ ∈ Q.

bi,j(z) =:

κ=0

Let us consider P(Y ,z) := hj=1 pj(z)Y νj ∈ Q[Y ,z]δ1,δ2 and set pj(z) =:

pj,λzλ,

λ∈Z

where the numbers pj,λ belong to Q and pj,λ = 0 if λ &gt; δ2 or λ &lt; 0. By (3), P belongs to I(δ1,δ2) if and only if

δ′1

h

bi,j,κpj,γ−κ = 0, ∀ (γ,i), 0 ≤ γ ≤ δ2 +δ′1, 1 ≤ i ≤ d . (4) The number of linearly independent equations in (4) is equal to the dimension of I⊥(δ1,δ2). As

κ=0

j=1

- δ2 tends to infinity, it is equivalent to the number of linearly independent equations in (4) such


that δ′1 ≤ γ ≤ δ2. When γ, δ′1 ≤ γ ≤ δ2, is fixed, the number of linearly independent equations in (4) does not depend on γ. Hence there exists a positive integer c(δ1) which does not depend on δ2 such that

dimQI⊥(δ1,δ2) ∼ c(δ1)δ2, as δ2 tends to infinity. Note that a more detailed argument can also be found in [4, Section A.1]. □

- Lemma 5. For every pair of non-negative integers (δ1,δ2), one has dimQI⊥(2δ1,δ2) ≤ 2m2 dimQI⊥(δ1,δ2).

Proof. Every P ∈ Q[Y ,z]2δ1,δ2 can be decomposed as

P(Y ,z) =

2m2

ℓ=1

eℓ(Y )δ1Pℓ(Y ,z), (5)

where we let e1(Y ),...,e2m2(Y ) denote the 2m2 distinct monomials of degree at most 1 in each yi,j, and where the polynomials Pℓ(Y ,z) all belong to Q[Y ,z]δ1,δ2. If each polynomial Pℓ belongs to I(δ1,δ2) then P ∈ I(2δ1,δ2). Hence, the decomposition (5) defines a linear map

Q[Y ,z]δ1,δ2/I(δ1,δ2)

2m2

 −→ Q[Y ,z]2δ1,δ2/I(2δ1,δ2) that is surjective. The result follows. □ 2.2.2. Nullstellensatz and relation matrices

In this section, we show how Hilbert’s Nullstellensatz allows us to ensure the existence of a matrix φ, whose entries are all algebraic over Q(z), and which we call a relation matrix. Such a matrix encodes the linear relations over Q(z) between the functions f1(z),..., fm(z) and is the cornerstone of the proof of Theorem 3.

We first prove the following lemma.

- Lemma 6. The set I is a radical ideal of Q(z)[Y ]. Proof. Checking that I is an ideal of Q(z)[Y ] is not difficult. If P1,P2 ∈ I, then P1 +P2 vanishes at (Ak(α),αqk) for all k ≫ 1 and hence P1 +P2 ∈ I. Now let P1 ∈ I and P2 ∈ Q(z)[Y ]. On the one hand, P1(Ak(α),αqk) = 0 for all k ≫ 1 and P2(Y ,z) is well-defined at (Ak(α),αqk) for k ≫ 1. We deduce that

P1(Ak(α),αqk)P2(Ak(α),αqk) = 0 ∀ k ≫ 1. Hence P1P2 ∈ I. Let P ∈ Q(z)[Y ] be such that Pr ∈ I for some r. If k is a non-negative integer such that P(Ak(α),αqk)r = 0, then P(Ak(α),αqk) = 0. Hence P ∈ I and I is a radical ideal. □

Throughout this article, we let A ⊂ d≥1Q((z1/d)) denote the algebraic closure of Q(z) in the field of Puiseux series. By the Newton–Puiseux Theorem, A is algebraically closed.

- Lemma 7. There exists a matrix φ(z) ∈ GLm(A) such that P(φ(z),z) = 0,


for all polynomials P ∈ I.

Proof. Let us consider the affine algebraic set V associated with the radical ideal I. That is,

V := {φ(z) ∈ Mm(A) : P(φ(z),z) = 0, ∀ P ∈ I}.

According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4, p. 379]), V is non-empty as soon as I is a proper ideal of Q(z)[Y ]. But the definition of I implies that non-zero constant polynomials do not belong to I. Hence V is non-empty.

Now, let us assume by contradiction that detφ(z) = 0 for all φ(z) in V . By Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial detY belongs to the radical of the ideal I. Hence detY ∈ I for I is radical. Thus, det Ak(α) = 0 for k ≫ 1. This provides a contradiction since Ak(α) is invertible for all k ≥ 0. We thus deduce that there exists an invertible matrix φ(z) in V , as wanted. □

Definition 8. A matrix φ(z) ∈ GLm(A) satisfying the property of Lemma 7 is called a relation matrix.

The next lemma plays a central role in the proof of Theorem 3.

- Lemma 9. Let φ(z) ∈ GLm(A) be a relation matrix. Then P φ(z)Ak(z),zqk = 0,

for all P ∈ I and all k ≥ 0.

Proof. Let P ∈ I, φ(z) ∈ GLm(A) be a relation matrix, and k be a non-negative integer. Set Q(Y ,z) := P(Y Ak(z),zqk) ∈ Q(z)[Y ]. For every ℓ ≫ 1, the polynomial Q(Y ,αqℓ) is well-defined and we have

Q(Aℓ(α),αqℓ) = P(Aℓ(α)Ak(αqℓ),(αqℓ)qk) = P(Ak+ℓ(α),αqk+ℓ) = 0, since Aℓ(α)Ak(αqℓ) = Ak+ℓ(α). Hence Q ∈ I and

P(φ(z)Ak(z),zqk) =Q(φ(z),z) = 0,

- as wanted. □


2.2.3. Analyticity and relation matrices We address now the question of the analyticity of relation matrices.

- Lemma 10. Let φ(z) ∈ GLm(A) be a relation matrix. Then the three following properties holds for k ≫ 1.


- (a) The point αqk belongs to the disc of convergence of each of the functions f1(z),..., fm(z).
- (b) Each entry of φ(z) defines an analytic function on some neighborhood of αqk.
- (c) The matrix φ(αqk) is invertible.


Proof. Since limk→∞αqk = 0 and f1(z),..., fm(z) are analytic on some neighborhood of 0, Property (a) holds for k ≫ 1. Recall that an algebraic function has only finitely many singularities and finitely many zeros. Hence, for k ≫ 1, αqk is neither a singularity of one of the entries of φ(z) nor a zero of detφ(z). We deduce that Properties (b) and (c) hold for k ≫ 1. □

- 2.3. The key Lemma


Let

L(X1,...,Xm) =:

m

τj Xi ∈ Q[X1,...,Xr]

j=1

be defined as in Theorem 3. Set τ := (τ1,...,τm) ∈ Qm and X := (X1,...,Xm)⊤, so that L(X) = τX. Given a matrix of indeterminates Y := (yi,j)1≤i,j≤m, we set

F(Y ,z) :=

τi yi,j fj(z) = τY f (z) ∈ Q{z}[Y ],

i,j

where we recall that f (z) := (f1(z),..., fm(z))⊤. Note that F is a linear form in Y . Evaluating at (Im,α), where Im is the identity matrix of size m, we obtain that

m

τi fi(α) = L(f (α)) = 0. (6)

F(Im,α) =

i=1

- Remark 11. We have F(Y ,z) ∈ Q[Y , f (z)] ⊂ Q{z}[Y ]. Also, F(Y ,z) can be seen as an element of Q[Y ] z , as we will sometimes do in what follows.

2.3.1. Iterated relations For every k ≥ 0, Equality (2) implies the following equality in A[Y ]: F(Y ,z) = τY f (z)

= τY Ak(z)f (zqk) (7)

= F(Y Ak(z),zqk). The point α being regular with respect to (1), we deduce from (6) that F(Ak(α),αqk) = 0, ∀ k ≥ 0. (8)

- 2.3.2. The matrices Θk(z)


From now on, we fix a relation matrix φ(z) and a non-negative integer k0 such that the properties of Lemma 10 hold for all k ≥ k0. Set

ξ := αqk0 . (9)

Item (a) in Lemma 10 ensures the existence of a positive real number r1 &lt; 1 such that 0 &lt; |ξ| &lt; r1 and such that all the power series f1(z),..., fm(z) have a radius of convergence larger than r1. Then, by Item (b) in the same lemma, we can choose r2 &gt; 0 satisfying 0 &lt; |ξ|+r2 &lt; r1 and such that the coefficients of the matrix φ(z) are analytic on the disc D(ξ,r2). For every k ≥ k0, we set

Θk(z) := Ak0(α)φ(αqk0)−1φ(z)Ak−k0(z) (10) so that we have Θk(ξ) = Ak(α), for every k ≥ k0.

- Remark 12. By Lemma 10, the coefficients of Θk0(z) are analytic on the disc D(ξ,r2). On the other hand, one has


Θk(z) = Θk−1(z)A(zqk−1−k0), ∀ k &gt; k0.

This implies that, for every k ≥ k0, the coefficients of Θk(z) are analytic on some neighborhood of ξ, that is on some disc D(ξ,rk) ⊂ D(ξ,r2). In what follows, we will consider the expression F(Θk(z),zqk−k0). Formally, it is a polynomial in f1(zqk−k0),..., fm(zqk−k0) and the entries of Θk(z). Note that it also defines an analytic function on D(ξ,rk) ⊂ D(ξ,r2). In addition, F(Θk0(z),z) is analytic on D(ξ,r2). Indeed, the functions f1(z),..., fm(z) are analytic on D(0,r1) ⊃ D(ξ,r2), while our choice of k0 ensures that the entries of Θk0(z) are analytic on D(ξ,r2).

- 2.3.3. The key lemma The end of the section is devoted to proof of the following result.


- Lemma 13. One has F(Θk0(z),z) = 0. In what follows, we argue by contradiction, assuming that

F(Θk0(z),z) ̸= 0. (11) We divide the proof of Lemma 13 into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an auxiliary function by considering some sort of Padé approximant of type I for the first powers of F(Y ,z). In Step (UB) we compute some upper bound for the absolute value of the evaluation of our auxiliary function at (Ak(α),αqk), for large k, by means of analytic estimates. In Step (NV) we prove that our auxiliary function is non-vanishing at (Ak(α),αqk) for infinitely many k. In Step (LB), we provide a lower bound for the absolute value of the evaluation of our auxiliary function at (Ak(α),αqk), for infinitely many k, by using Liouville’s inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction.

Step (AF). Given a formal power series E := λ≥0eλ(Y )zλ ∈ Q[Y ] z and an integer p &gt; 0, we let

Ep :=

p−1

λ=0

eλ(Y )zλ ∈ Q[Y ,z]

denote the truncation of E at order p with respect to z. We recall that I⊥(δ1,δ2) is a complement to I(δ1,δ2) in Q[Y ,z]δ1,δ2.

- Lemma 14. Let δ1 ≥ 0 and δ2 ≫ δ1 be two integers. Let p := δ1δ2 2m2+2


. Then there exist polynomials Pi ∈ I⊥(δ1,δ2), 0 ≤ i ≤ δ1, not all zero, such that the formal power series

δ1

Pj(Y ,z)F(Y ,z)j ∈ Q[Y ] z

E(Y ,z) :=

j=0

satisfies Ep(Θk(z),zqk−k0) = 0 for all k ≥ k0. Proof. Set

J(δ1,δ2) := {P ∈ Q[z,Y ] : P(Ak0(α)φ(αqk0)−1Y ,z) ∈ I(δ1,δ2)}.

The Q-vector spaces J(δ1,δ2) and I(δ1,δ2) have same dimension. This follows directly from the fact that the map

Q[Y ,z]δ1,δ2 −→ Q[Y ,z]δ1,δ2

P(Y ,z)  −→ P(Ak0(α)φ(αqk0)−1Y ,z) is an isomorphism, the matrix Ak0(α)φ(αqk0)−1 being invertible. Furthermore, we have

P(Θk(z),zqk−k0) = 0, ∀ P ∈ J(δ1,δ2), ∀ k ≥ k0. (12) Indeed, if P ∈ J(δ1,δ2), then P(Ak0(α)φ(αqk0)−1Y ,z) ∈ I(δ1,δ2), and Lemma 9 implies that

P(Ak0(α)φ(αqk0)−1φ(z)Ak(z),zqk) = 0, ∀ k ≥ 0. For k ≥ k0, replacing k by k −k0 in the previous equality, we obtain that

P(Ak0(α)φ(αqk0)−1φ(z)Ak−k0(z),zqk−k0) = 0. By (10), we thus have P(Θk(z),zqk−k0) = 0.

Let p be as in the lemma and let us consider the three Q-linear maps: I⊥(δ1,δ2) δ1+1

(P0(Y ,z),...,Pδ1(Y ,z)) ↓

Q[Y ]2δ1 z E(Y ,z) := δj=1 0Pj(Y ,z)F(Y ,z)j

↓

Q[Y ,z]2δ1,p−1 Ep(Y ,z)

↓

Q[Y ,z]2δ1,p−1/J(2δ1,p −1) Ep(Y ,z) mod J(2δ1,p −1)

Note that these maps are well-defined. By Lemma 4, the dimension of the Q-vector space I⊥(δ1,δ2) is at least equal to c1(2δ1)δ2, assuming that δ2 is large enough. It follows that

c1(δ1) 2

dimQ I⊥(δ1,δ2) δ1+1 ≥

(δ1 +1)δ2. (13) For every pair of non-negative integers (u,v), set

J(u,v) := Q[Y ,z]u,v/J(u,v). Since J(δ1,δ2) and I(δ1,δ2) have same dimension, Lemma 5 implies that

dimQJ(2δ1,p −1) ≤ 2m2 dimQJ(δ1,p −1). Now, if δ2 is sufficiently large, Lemma 4 ensures that

dimQJ(δ1,p −1) ≤ 2c1(δ1)p . On the other hand, the choice of p ensures that

c1(δ1) 2

2m2 2c1(δ1)p &lt;

(δ1 +1)δ2 and (13) implies that

dimQ I⊥(δ1,δ2) δ1+1 &gt; dimQ Q[Y ,z]2δ1,p−1/J(2δ1,p −1) . Hence the Q-linear map defined by

(P0(Y ,z),...,Pδ1(Y ,z))  −→ Ep(Y ,z) mod J(2δ1,p −1)

has a non-trivial kernel. We deduce the existence of polynomials P0,...,Pδ1 in I⊥(δ1,δ2), not all zero, such that Ep ∈ J(2δ1,p −1). By (12), we obtain that Ep(Θk(z),zqk−k0) = 0 for all k ≥ k0. This ends the proof. □

Let E ∈ Q[Y ] z be a formal power series satisfying the properties of Lemma 14 and let v0 be the smallest index such that the polynomial Pv0 is non-zero. Then the formal power series

Pj(Y ,z)F(Y ,z)j−v0 ∈ Q[Y ] z

E(Y ,z) :=

j≥v0

is the auxiliary function that we were looking for. Note that we have

E(Y ,z)F(Y ,z)v0 = E(Y ,z). (14)

Warning. The function E(Θk(z),zqk−k0) can be thought of as a simultaneous Padé approximant of type I for the first δ1th powers of F(Θk(z),zqk−k0). However, we have to be careful: F(Θk(z),zqk−k0) it is not necessarily a power series in z. It is a linear combination of f1(zqk−k0),..., fm(zqk−k0) whose coefficients are only known to be algebraic over Q(z). We only know that F(Θk(z),zqk−k0) is analytic in some neighborhood of the point ξ.

Step (UB). The aim of this step is to prove that there exists a real number c2 &gt; 0 such that

|E(Ak(α),αqk)| ≤ e−c2qkδ1δ2 , ∀ k ≫ δ2 ≫ δ1. (15) According to Remark 12, the functions E(Θk(z),zqk−k0), F(Θk0(z),z)v0, and E(Θk(z),zqk−k0) are all analytic on the disc D(ξ,rk). Hence they respectively have power series expansions of the form

- E(Θk(z),zqk−k0) =:

+∞

λ=0

eλ,k(z −ξ)λ, eλ,k ∈ C, (16)

- F(Θk0(z),z)v0 =:


+∞

aλ(z −ξ)λ, aλ ∈ C, (17)

λ=0

+∞

E(Θk(z),zqk−k0) =:

ϵλ,k(z −ξ)λ, ϵλ,k ∈ C. (18)

λ=0

We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (15).

- Lemma15. Let p be defined as in Lemma 14. There exists a real number γ &gt; 0 that does not depend on the integers δ1,δ2, λ, and k, and such that


|ϵλ,k| ≤ e−γqkp , ∀ k ≫ δ2 ≫ δ1,λ. Using (7), we get that

F(Θk(z),zqk−k0) = F(Θk0(z),z), ∀ k ≥ k0. By (14), we thus have

E(Θk(z),zqk−k0)F(Θk0(z),z)v0 = E(Θk(z),zqk−k0), (19)

for all k ≥ k0 and all z ∈ D(ξ,rk). We use now our assumption that F(Θk0(z),z) is non-zero (see (11)). There thus exists at least one non-zero coefficient aλ in (17). Let us consider the least integer λ0 such that aλ0 ̸= 0. Identifying the coefficients of (z −ξ)λ0 in the power series expansion of both sides of (19) with the help of (16), (17), and (18), we obtain that

e0,kaλ0 = ϵλ0,k , ∀ k ≥ k0. (20)

Since Θk(ξ) = Ak(α) (see (10)) and aλ0 depends only on δ1 but not on k, we infer from Lemma 15, Equality (20), and the definition of p (see Lemma 14), the existence of a real number c2 &gt; 0 that does not depend on δ1, δ2, and k, such that

E(Ak(α),αqk) = E(Θk(ξ),ξqk−k0)

= |e0,k|

= |ϵλ0,k|/|aλ0| ≤ e−c2qkδ1δ2 , ∀ k ≫ δ2 ≫ δ1.

This proves the upper bound (15), as wanted. Now, it remains to prove Lemma 15.

#### Proof of Lemma 15. Set

G(Y ,z) := E(Y ,z)−Ep(Y ,z) ∈ Q{z}[Y ], where p is defined as in Lemma 14. By Lemma 14, we have

G(Θk(z),zqk−k0) = E(Θk(z),zqk−k0), ∀ k ≥ k0. (21)

Let ν1,...,νs denote an enumeration of all the m × m matrices with coefficients in the set {0,1,...,2δ1}. There exists a unique decomposition of the form

s

∞

gλ,izλY νi ,

G(Y ,z) =:

i=1

λ=p

- where gλ,i ∈ Q. For every i, 1 ≤ i ≤ s, we define the formal power series

Gi(z) :=

∞

λ=p

gλ,izλ ∈ Q z .

By definition of F(Y ,z), these series belong to Q[z, f (z)]. In particular, they are analytic on some disc D(0,r) with r &gt; r1 (where r1 is defined at the beginning of Section 2.3.2). From the Cauchy– Hadamard inequality, there exists a positive real number γ1(δ1,δ2) such that

|gλ,i| ≤ γ1(δ1,δ2)r1−λ, ∀ λ ≥ 0. (22) For every k ≥ k0, Gi(zqk−k0) can thus be written as

Gi(zqk−k0) =:

∞

λ=qk−k0p

gλ,i,kzλ, (23)

with gλ,i,k ∈ Q. Furthermore, this power series is absolutely convergent on the disc D(0,r1). Since r1 ≤ 1, we deduce from (22) that

|gλ,i,k| ≤ γ1(δ1,δ2)r−λq

k0−k

1 ≤ γ1(δ1,δ2)r1−λ, (24)

for all λ ≥ 0, i ∈ {1,...,s}, and k ≥ k0. On the other hand, every functionGi(zqk−k0), 1 ≤ i ≤ s, k ≥ k0, is analytic on the disc D(ξ,rk). Thus, we can write

Gi(zqk−k0) =:

∞

λ=0

hλ,i,k(z −ξ)λ, (25)

- where hλ,i,k ∈ C. Since by assumption D(ξ,rk) ⊂ D(0,r1), the two power series expansions (23) and (25) match on D(ξ,rk). Using the equality


γ

γ λ

ξγ−λ(z −ξ)λ (26)

zγ = ((z −ξ)+ξ)γ =

λ=0

and identifying, for every λ ≥ 0, the coefficients of (z −ξ)λ in (23) and (25), we deduce that

γ λ

gγ,i,kξγ−λ. (27)

hλ,i,k =

γ≥qk−k0p γ≥λ

For γ ≥ λ, one has

γ! (γ−λ)!λ! ≤ γλ. (28)

γ λ =

Given λ ≥ 0, we have that λ &lt; qk−k0p as soon as k is large enough, and since |ξ| &lt; r1, we infer from (24), (27) and (28) the existence of a real number γ2 &gt; 0 that does not depend on δ1, δ2, λ, and k, such that

|hλ,i,k| ≤ e−γ2qkp , ∀ k ≫ δ1,δ2,λ. (29)

Now, we proceed to bound the absolute value of the coefficients of the power series expansion

in z −ξ of Θk(z)νi , 1 ≤ i ≤ s. Given a power series Q(z) ∈ Q{z} and k ≥ 0, we write Q(zqk−k0) =:

∞

qλ,k(z −ξ)λ.

λ=0

For all k large enough, ξqk−k0 belongs to the domain of analyticity of Q(z). Using again (26) and (28) we obtain that, for every λ ≥ 0, |qλ,k| = O(1) as k tends to infinity, where the underlying constant in the O notation depends both on Q(z) and λ. Fix some λ ≥ 0. Let v ≥ 0 be an integer such that the entries of zv A(z) have no poles at 0. The entries of zv A(z) are convergent power series at 0, and the points ξqk−k0 belong to their domain of analyticity for k large enough. Then, the coefficients of (z −ξ)λ in the power series expansion in z −ξ of each of the entries of zvqk−k0 A(zqk−k0) belong to O(1) as k tends to infinity. Using (26), we write

 

 1+

−1

vqk−k0

vqk−k0 λ

z−vqk−k0 = ξ−vqk−k0

ξ−λ(z −ξ)λ

λ=1

= ξ−vqk−k0

vqk−k0 λi

t

∞

λ

ξ−vqk−k0

ξ−λi (z −ξ)λ

+

t=1 λ1+···+λt=λ

i=1

λ=1

∞

rλ,k(z −ξ)λ.

=:

λ=0

Using (28), we deduce the existence of a real number γ3 &gt; 0 which does not depend on k and such that |rλ,k| = O(eγ3qk) as k tends to infinity. It follows that the absolute value of the coefficient of (z −ξ)λ, in the power series expansion in z −ξ of each of the entries of A(zqk−k0), belongs to O(eγ3qk) as k tends to infinity, where the underlying constant in the O notation depends on λ but not on δ1, δ2, and k.

By Remark 12, the monomial Θk(z)νi is analytic on D(ξ,rk) for every i, 1 ≤ i ≤ s, and every k ≥ k0. Thus, we can write

+∞

Θk(z)νi =:

θλ,i,k(z −ξ)λ, (30) where θλ,i,k ∈ C. Using the recurrence relation

λ=0

Θk+1(z) = Θk(z)A(zqk−k0),

we obtain the existence of a real number γ4(λ) &gt; 0 that does not depend on i, δ1, δ2, and k, such that the absolute value of the coefficient of (z −ξ)λ in each of the entries of Θk(z) is at most eγ4(λ)qk. Since |νi| ≤ 2m2δ1 for each i, there exists a real number γ5(λ) &gt; 0 that does not depend on i, δ1, δ2, and k, such that

|θλ,i,k| &lt; eγ5(λ)δ1qk , ∀ i, 1 ≤ i ≤ s, ∀ k ≥ k0. (31) From (18), (21), (25), and (30), we deduce that

s

+∞

+∞

+∞

hλ,i,k(z −ξ)λ

θλ,i,k(z −ξ)λ =

ϵλ,k(z −ξ)λ. (32)

i=1

λ=0

λ=0

λ=0

Finally, identifying the coefficents of (z −ξ)λ in both sides of (32), we have

s

λ

hγ,i,kθλ−γ,i,k .

ϵλ,k =

γ=0

i=1

Note that p ≫ δ1 when δ2 ≫ δ1. Inequalities (29) and (31) imply the existence of a real number γ6 &gt; 0 that does not depend on δ1, δ2, λ, and k, and such that

|ϵλ,k| ≤ e−γ6qkp , ∀ k ≫ δ2 ≫ δ1,λ. Setting γ := γ6, this ends the proof. □ Step (NV). Let us first recall that by (8) we have

F(Ak(α),αqk) = 0, ∀ k ≥ 0. By construction of our auxiliary function, we deduce that

E(Ak(α),αqk) = Pv0(Ak(α),αqk).

Furthermore, since this construction ensures that Pv0 ∉ I, there exists an infinite set of positive integers E such that

Pv0(Ak(α),αqk) ̸= 0, ∀ k ∈ E . Without any loss of generality, we assume that k ≥ k0 for all k ∈ E.

Step (LB). Given an algebraic number β, we let h(β) denote the absolute logarithmic Weil height of β (see [26, Chapter 3] for a definition). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the logarithmic Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers β and γ, one has (see [26, Property 3.3]):

h(β+γ) ≤ h(β)+h(γ)+log2 h(βγ) ≤ h(β)+h(γ) (33) h(βn) = |n|h(β), β ̸= 0, n ∈ Z.

Let P := k∈K akXk ∈ Q[X1,...,Xn], and β1,...,βn ∈ Q, we deduce from [26, Lemma 3.7] that h(P(β1,...,βn)) ≤

n

n

h(ak). (34) Given a number field k, we have the fundamental Liouville inequality (see [26, p. 82]):

(degXi P)h(βi)+

log(1+degXi (P))+

k∈K

i=1

i=1

log|β| ≥ −[k : Q]h(β), ∀ β ̸= 0 ∈ k. (35)

We are going to use (35) to find a lower bound for |E(Ak(α),αqk)|. A simple computation by induction on k shows that the height of each entry of Ak(α) is at most γqk for some γ &gt; 0 that does not depend on k (see [4, Section A.2] for more details). The polynomial Pv0(Y ,z) has degree

- at most δ1 in each indeterminate yi,j and degree at most δ2 in z. Furthermore, its coefficients are algebraic numbers which only depend on the parameters δ1 and δ2. Using (33) and (34),


we obtain that the height of the algebraic number Pv0(Ak(α),αqk) is at most cqkδ2 for some constant c that does not depend on δ1, δ2, and k, assuming that k ≫ δ2 ≥ δ1. Since these algebraic numbers belong to a fixed number field, Liouville’s inequality ensures the existence of c3 &gt; 0 that does not depend on δ1, δ2, and k, and such that

|E(Ak(α),αqk)| = |Pv0(Ak(α),αqk)| ≥ e−c3qkδ2 , ∀ k ∈ E, k ≫ δ2 ≥ δ1. (36) We are now ready to end the proof of our key lemma.

Proof of Lemma 13. By Inequalities (15) and (36), we obtain that

e−c3qkδ2 ≤ |E(Ak(α),αqk)| ≤ e−c2qkδ1δ2 , ∀ k ∈ E, k ≫ δ2 ≫ δ1. We deduce that

c3 ≥ c2δ1.

Since c2 and c3 are positive numbers which do not depend on δ1, this provides a contradiction, as soon as δ1 is large enough. □

- 2.4. End of the proof of Theorem 3


The entries of φ(z) being algebraic over Q(z), they generate a finite extension of Q(z). Let k ⊂ A denote this extension and let γ ≥ 1 be the degree of k. We recall that A is the algebraic closure of Q(z) in the field of Puiseux series. Choosing a primitive element ϕ(z) in k, we obtain a decomposition of the form

γ−1

φj(z)ϕ(z)j , (37)

φ(z) =:

j=0

where the matrices φj(z), 0 ≤ j ≤ γ−1, have coefficients in Q(z). Let d(z) ∈ Q[z] denote a common denominator of the entries of the matrices φj(z). Without any loss of generality, we can assume that in (9) the integer k0 has been chosen large enough so that ϕ(z) is analytic at ξ = αqk0 and d(αqk0) ̸= 0. Let q(z) denote the least common multiple of the denominators of the entries of the matrix A−k1

(z). Since α is assumed to be regular with respect to the Mahler system (1), we have that q(α) ̸= 0.

0

By Lemma 13, we know that F(Θk0(z),z) = 0, and substituting zqk0 for z, we obtain that F(Θk0(zqk0),zqk0) = 0. The function F(Y ,z) being linear in Y , we deduce that

d(zqk0)q(z) d(αqk0)q(α)

Θk0(zqk0),zqk0 = 0.

F

Writing Θk0(zqk0) = Θk0(zqk0)Ak0(z)−1Ak0(z) and using (7), we get that

d(zqk0)q(z) d(αqk0)q(α)

Θk0(zqk0)Ak0(z)−1,z = 0. (38)

F

Now, let us consider the linear form in X1,...,Xn defined by:

d(zqk0)q(z) d(αqk0)q(α)

Θk0(zqk0)Ak0(z)−1 X .

Q(z,X) := τ

Thus, the coefficient of each Xi in Q(z,X) belongs to Q[z,ϕ(zqk0)]. Since ϕ(zqk0) is analytic at α, the coefficients of Q(z,X) are analytic at α. Moreover, since Θk0(αqk0) = Θk0(ξ) = Ak0(α), we deduce that

Q(α,X) = τX = L(X). Finally, it follows from (38) that

Q(z, f (z)) = 0.

There is only one point left to address: we have lifted the linear relation between f1(α),..., fm(α) into a linear relation between f1(z),..., fm(z), but this relation is over Q[z,ϕ(zqk0)]. Since the field Q(z, f (z)) is a regular extension of Q(z) (see [1, Lemme 3.2]), we have that Q(z)(f (z)) and A are linearly disjoint over Q(z) (see [14, Chapter VIII]). Let δ denote the degree of ϕ(zqk0) over Q(z), so that the functions ϕ(zqk0)j, 0 ≤ j ≤ δ−1, are linearly independent over Q(z). Since Q(z)(f (z)) and A are linearly disjoint over Q(z), these functions remain linearly independent over Q(z)(f (z)). Thus, splitting the linear form Q as

δ−1

Qj(z,X)ϕ(zqk0)j ,

Q =:

j=0

where Qj(z,X) ∈ Q[z,X] are linear forms, we deduce that

Qj(z, f (z)) = 0, ∀ j, 0 ≤ j ≤ δ−1. Finally, setting

δ−1

Qj(z,X)ϕ(αqk0)j ∈ Q[z,X],

L(z,X) :=

j=0

we obtain that L(z, f (z)) = 0 and L(α,X) = L(X), as wanted. This ends the proof of Theorem 3. □

## 3. From linear to algebraic relations

In this section, we deduce Theorem 2 from Theorem 3. The key observation is that, given Mq-functions f1(z),..., fm(z) related by a Mahler system, the monomials of a given degree in f1(z),..., fm(z) are also related by a Mahler system with no additional singularities.

Let us first recall some notation. Let A = (ai,j) and B be matrices with entries in a given commutative ring, with dimension, respectively, (m,n) and (p,q). The Kronecker product of A and B is the matrix A ⊗B, of size (mp,nq) with block decomposition

  

   .

a1,1B ··· a1,nB

... . am,1B ··· am,nB

A ⊗B :=

.

If d ≥ 1 is an integer, we also set

A⊗d := A ⊗···⊗ A

.

d times

We will use only basic facts about the Kronecker product that can be found in [12] and are also reproved in [4, Section A.3].

Proof of Theorem 2. Let d denote the total degree of P and λ1,...,λt be an enumeration of the set {λ ∈ (Z≥0)m : |λ| = d}. Then, we have

t

pj Xλj ,

P =:

j=1

where pj ∈ Q and X := (X1,...,Xm). Set f (z) := (f1(z),..., fm(z))⊤. The entries of the vector f (z)⊗d are precisely the monomials of degree d in f1(z),..., fm(z), with some of them appearing several times (for example, the product f1(z)f2(z) appears twice in f (z)⊗2). Using [12, Lemma 4.2.10] and a straightforward induction on d, we obtain that

f (z)⊗d = A(z)⊗d f (zq)⊗d . (39)

Since α is a regular point with respect to the system (1) the matrix A(z) is well-defined and invertible at αqk for all integers k ≥ 0. The entries of the matrix A(z)⊗d being products of the entries of A(z), the matrix A(z)⊗d is well-defined at αqk for all integers k ≥ 0. Furthermore, since det A(αqk) ̸= 0 we have det A(αqk)⊗d ̸= 0 (see [12, Corollary 4.2.11]), for all integers k ≥ 0. Hence α is a regular point with respect to the system (39).

For each j, 1 ≤ j ≤ t, let Ij ⊂ {1,...,md} denote the set of integers i for which the ith entry of

X⊗d is Xλj . For each j, we pick an integer ij in Ij. Let Y1,...,Ymd be a family of indeterminates and let us consider the linear form L defined by

t

L(Y1,...,Ymd) :=

pjYij .

j=1

We also let g1,...,gmd denote the entries of f (z)⊗d. By construction gi(z) = f (z)λj when i ∈ Ij. Thus,

t

pj gij (α) = P(f1(α),..., fm(α)) = 0.

L(g1(α),...,gmd(α)) =

j=1

By Theorem 3, there exists L ∈ Q[z,Y1,...,Ymd] linear in Y1,...,Ymd, such that

L(z,g1(z),...,gmd(z)) = 0 and L(α,Y1,...,Ymd) = L(Y1,...,Ymd). Write L =: mi=d1li(z)Yi, where l0(z),...,lmd(z) ∈ Q[z]. We deduce that

pj if i = ij for some j, 1 ≤ j ≤ t , 0 otherwise.

li(α) =

Now, set

t

li(z) Xλj . On the one hand, we have

P(z,X1,...,Xm) :=

j=1 i∈Ij

t

li(z) f (z)λj

P(z, f1(z),..., fm(z)) =

j=1 i∈Ij

md

li(z)gi(z)

=

i=1

= L(z,g1(z),...,gmd(z)) = 0, while, on the other hand, we have

t

t

pj Xλj = P(X).

li(α) Xλj =

P(α,X) =

j=1

j=1 i∈Ij

This ends the proof. □

## 4. Deducing Nishioka’s theorem from the lifting theorem

In this section, we show how to deduce Nishioka’s theorem from the lifting theorem. Proof of Theorem 1. We first note that the inequality

tr.degQ(f1(α),..., fm(α)) ≤ tr.degQ(z)(f1(z),..., fm(z)) always holds. Hence we only have to prove that

tα := tr.degQ(f1(α),..., fm(α)) ≥ tr.degQ(z)(f1(z),..., fm(z)) =: tz . (40)

Let d ≥ 0 be an integer. We let ϕα(d) denote the dimension of the Q-vector space spanned by the monomials of degree at most d in f1(α),..., fm(α). We also let ϕz(d) denote the dimension of the Q(z)-vector space spanned by the monomials of degree at most d in f1(z),..., fm(z). Note that the functions 1, f1(z),..., fm(z) are related by the Mahler system of size m +1:













1 f1(z) . fm(z)

1 f1(zq) . fm(zq)

|1| |
|---|---|
| |A(z)|


. (41)

=

 

 

 

 

 

 

Furthermore, the point α remains regular with respect to this new system. Applying Theorem 2 to (41), we obtain that

ϕα(d) ≥ ϕz(d), ∀ d ≥ 0. (42)

By a result of Hilbert, ϕα(d) and ϕz(d) are polynomials in d of degree respectively equal to tα and tz when d ≫ 1 (see, for instance, the discussion around the Hilbert–Serre theorem in [27, p. 232]). Thus, there exist two positive real numbers β and γ such that

ϕα(d) ≤ βdtα and ϕz(d) ≥ γdtz , ∀ d ≫ 1. Using (42), we deduce (40) as wanted. □

- Remark 16. In the proof of Theorem 1, we do not need the full strength of Hilbert’s result.

Suitable estimates for ϕα(d) and ϕz(d) can be easily achieved by elementary means (see [4, Section A.4]).

- Remark 17. At the end of our proof of Theorem 2, we used the fact that the field extension


Q(z, f1(z),..., fm(z)) is a regular extension of Q(z). We stress that this argument is not needed to deduce Nishioka’s theorem. Indeed, without using it, we still obtain that every Q-linear relation

between f1(α),..., fm(α) can be lifted into a linear relation over the algebraic closure A of Q(z) between f1(z),..., fm(z). Then we could reproduce the previous argument, just replacing Q(z) by A. We would derive the main result since

tr.degQ(z)(f1(z),..., fm(z)) = tr.degA(f1(z),..., fm(z)), A being by definition algebraic over Q(z).

## References

- [1] B. Adamczewski, C. Faverjon, “Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques”, Proc. Lond. Math. Soc. 115 (2017), no. 1, p. 55-90.
- [2] ———, “Méthode de Mahler, transcendance et relations linéaires: aspects effectifs”, J. Théor. Nombres Bordeaux 30

(2018), no. 2, p. 557-573.

- [3] ———, “Mahler’s method in several variables and finite automata”, https://arxiv.org/abs/2012.08283, 2020.
- [4] ———, “A new proof of Nishioka’s theorem in Mahler’s method”, https://arxiv.org/abs/2210.14528, 2022.
- [5] Y. André, “Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité”, Ann. Math. 151 (2000), no. 2, p. 705-740.
- [6] ———, “Séries Gevrey de type arithmétique II. Transcendance sans transcendance”, Ann. Math. 151 (2000), no. 2, p. 741-756.
- [7] ———, “Solution algebras of differential equations and quasi-homogeneous varieties: a new differential Galois correspondence”, Ann. Sci. Éc. Norm. Supér. 47 (2014), no. 2, p. 449-467.
- [8] F. Beukers, “A refined version of the Siegel–Shidlovskii theorem”, Ann. Math. 163 (2006), no. 1, p. 369-379.
- [9] P. Dumas, “Récurrences mahlériennes, suites automatiques, études asymptotiques”, PhD Thesis, Université Bordeaux I, Talence, 1993, https://theses.hal.science/tel-00614660.
- [10] N. I. Fel’dman, Y. V. Nesterenko, Transcendental numbers. Number theory IV, Encyclopaedia of Mathematical Sciences, vol. 44, Springer, 1998.
- [11] G. Fernandes, “Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka”, Ann. Inst. Fourier 68 (2018), no. 6, p. 2553-2580.
- [12] R. A. Horn, C. R. Johnson, Topics in matrix analysis, Cambridge University Press, 1994.
- [13] K. K. Kubota, “On the algebraic independence of holomorphic solutions of certain functional equations and their values”, Math. Ann. 227 (1977), p. 9-50.
- [14] S. Lang, Algebra, 3rd revised ed, Graduate Texts in Mathematics, vol. 211, Springer, 2002.
- [15] J. H. Loxton, A. J. van der Poorten, “Arithmetic properties of the solutions of a class of functional equations”, J. Reine Angew. Math. 330 (1982), p. 159-172.
- [16] K. Mahler, “Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen”, Math. Z. 32

(1930), p. 545-585.

- [17] L. Nagy, T. Szamuely, “A general theory of André’s solution algebras”, Ann. Inst. Fourier 70 (2020), no. 5, p. 2003-2129.
- [18] Y. V. Nesterenko, “Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers”, Izv. Akad. Nauk SSSR, Ser. Mat. 41 (1977), p. 253-284.
- [19] K. Nishioka, “New approach in Mahler’s method”, J. Reine Angew. Math. 407 (1990), p. 202-219.
- [20] ———, “Algebraic independence by Mahler’s method and S-unit equations”, Compos. Math. 92 (1994), no. 1, p. 87110.


- [21] ———, “Algebraic independence of Mahler functions and their values”, Tôhoku Math. J. 48 (1996), no. 1, p. 51-70.
- [22] P. Philippon, “Critères pour l’indépendance algébrique”, Publ. Math., Inst. Hautes Étud. Sci. 64 (1986), p. 5-52.
- [23] ———, “Groupes de Galois et nombres automatiques”, J. Lond. Math. Soc. 92 (2015), no. 3, p. 596-614.
- [24] B. Randé, “Équations fonctionnelles de Mahler et applications aux suites p-régulières”, PhD Thesis, Université Bordeaux I, Talence, 1992, https://theses.hal.science/tel-01183330.
- [25] A. B. Shidlovskij, Transcendental numbers, De Gruyter Studies in Mathematics, vol. 12, Walter de Gruyter, 1989.
- [26] M. Waldschmidt, Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential function in several variables, Grundlehren der Mathematischen Wissenschaften, vol. 326, Springer, 2000.
- [27] O. Zariski, P. Samuel, Commutative algebra II, Graduate Texts in Mathematics, vol. 29, Springer, 1976.


