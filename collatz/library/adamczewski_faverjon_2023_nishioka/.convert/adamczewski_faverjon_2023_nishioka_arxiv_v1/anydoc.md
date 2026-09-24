A NEW PROOF OF NISHIOKA’S THEOREM IN MAHLER’S METHOD

BORIS ADAMCZEWSKI AND COLIN FAVERJON

Abstract. In a recent work [3], the authors established new results about general linear Mahler systems in several variables from the per- spective of transcendental number theory, such as a multivariate exten- sion of Nishioka’s theorem. Working with functions of several variables and with different Mahler transformations leads to a number of compli- cations, including the need to prove a general vanishing theorem and to use tools from ergodic Ramsey theory and Diophantine approximation (e.g., a variant of the p-adic Schmidt subspace theorem). These compli- cations make the proof of the main results proved in [3] rather intricate. In this article, we describe our new approach in the special case of lin- ear Mahler systems in one variable. This leads to a new, elementary, and self-contained proof of Nishioka’s theorem, as well as of the lifting theorem more recently obtained by Philippon [22] and the authors [1]. Though the general strategy remains the same as in [3], the proof turns out to be greatly simplified. Beyond its own interest, we hope that read- ing this article will facilitate the understanding of the proof of the main results obtained in [3].

1. Introduction
Throughout this paper, we let q ≥ 2 denote a fixed integer. An Mq- function is a power series f (z) ∈ Q[[z]] satisfying a linear equation of the form q qm p₀(z)f (z) + p₁(z)f (z) + · · · + pm(z)f (z) = 0, where p₀(z),..., pm(z) ∈ Q[z] are not all zero. In the study of Mq-functions, it is often more convenient to consider, instead of linear Mahler equations, linear systems of functional equations of the form     f₁(z) f₁(z q ) ..  ..  (1.1) .  = A(z) . ,

# arXiv:2210.14528v1 [math.NT] 26 Oct 2022

q fm(z) fm(z )

where A(z) ∈ GLm(Q(z)) and f₁(z),..., fm(z) ∈ Q[[z]]. Then, each power series fi(z) is an Mq-function. We recall that an Mq-function is meromorphic in the open unit disc of C (see, for instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless it is a rational function [24, Théorème 4.3]. A point α ∈ C is said to be regular with respect to (1.1) q k if the matrix A(α) is both well-defined and invertible for all integers k ≥ 0. In this framework, the main aim of Mahler’s method is to transfer results about the absence of algebraic (resp. linear) relations between the functions f₁(z),..., fm(z) over Q(z) to the absence of algebraic (resp. linear) rela- tions over Q between their values at non-zero algebraic points lying in the

open unit disc (assuming, of course, that these values are well-defined). In 1990, Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel-Shidlovskii theorem in the theory of Siegel E-functions (see [25]). Given a field K, a field extension L of K, and elements a₁,..., amin L, we let tr.degK(a₁,..., am) denote the transcendence degree over K of the field extension K(a₁,..., am).

Theorem 1.1 (Nishioka’s theorem). Let f₁(z),..., fm(z) be Mq-functions related by a q-Mahler system of the form (1.1) and let α ∈ Q, 0 < |α| < 1, be regular with respect to this system. Then

tr.deg Q (f₁(α),..., fm(α)) = tr.deg Q(z) (f₁(z),..., fm(z)).

Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method, but it also suffers from some limitation which prevent it to cover important applications (see the discussion in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following refinement of Nishioka’s theorem, which we called lifting theorem (or théorème de permanence in French), is needed.

Theorem 1.2 (Lifting theorem). Let f₁(z),..., fm(z) be Mq-functions re- lated by a q-Mahler system of the form (1.1) and let α ∈ Q, 0 < |α| < 1, be regular with respect to this system. Then for any homogenous polynomial P ∈ Q[X₁,..., Xm] such that

P (f₁(α),..., fm(α)) = 0,

there exists a polynomial P ∈ Q[z, X₁,..., Xm], homogeneous in X₁,..., Xm, such that

P (z, f₁(z),..., fm(z)) = 0 and P (α, X₁,..., Xm) = P (X₁,..., Xm).

Again, Theorem 1.2 has an analog in the theory of E-functions: the lifting theorem proved by Beukers [8] using André’s theory of arithmetic Gevrey series [5, 6]. A slightly weaker version of Theorem 1.2 was first proved by Philippon [22]. Theorem 1.2 was then deduced in [1] from Philippon’s lifting theorem. In [1, 22], the lifting theorem is derived from Nishioka’s theorem. Thanks to the work of André [7], pursued by Naguy and Szamuely [17], we now have a general approach based on a suitable Galois theory of linear differential and difference equations that allows one to deduce theorems of the type of Theorem 1.2 from theorems of the type of Theorem 1.1. The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related to elimination theory, which were introduced and developed by Nesterenko in the framework of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently, Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic independence criterion due to Philippon [23]. However, Philippon’s criterion is also based on the same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka’s theorem has the advantage that it can be quantified (see, for instance, [19]), leading to algebraic independence measures. Its main deficiency is that it can hardly be generalised to Mahler systems in several variables.

A NEW PROOF OF NISHIOKA’S THEOREM

In this note, we use the approach recently introduced by the authors [3] to provide new and more elementary proofs of both Nishioka’s theorem and the lifting theorem. This approach takes its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13], Loxton and van der Poorten [15], and Nishioka [20, 21]. The main improvement comes from the introduction of the so-called relation matrices whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 22], we first prove the lifting theorem and then deduce Nishioka’s theorem by using a classical argument, as in Shidlovskii’s proof of the Siegel-Shidlovskii theorem (see [25] or [10]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler’s method in several variables, as has been done in [3]. We hope that reading first this article will facilitate the understanding of the proof of the main results in [3]. In order to avoid the proofs of Theorems 1.1 and 1.2 being buried in tedious computations, we occasionally just outline the main argument and provide more detail in the appendix at the end of the paper. There, we also prove some auxiliary results that can be used to make our proofs of Theorems 1.1 and 1.2 as elementary and self-contained as possible.

2. Lifting the linear relations
We first prove Theorem 1.2 in the particular case of linear relations.

Theorem 2.1. Let f₁(z),..., fm(z) be Mq-functions related by a q-Mahler system of the form (1.1), and let α ∈ Q, 0 < |α| < 1, be regular with respect to this system. Let L ∈ Q[X₁,..., Xm] be a linear form such that

L(f₁(α),..., fm(α)) = 0.

Then, there exists L ∈ Q[z, X₁,..., Xm], linear in X₁,..., Xm, such that

L(z, f₁(z),..., fm(z)) = 0 and L(α, X₁,..., Xm) = L(X₁,..., Xm).

The proof of this theorem is dividing in three subsections. We first es- tablish the existence and properties of some special matrices which can be associated with a linear Mahler system. We call them the relation matrices. Then, we construct an auxiliary function and use it to prove a key lemma about the structure of the linear relations between f₁(z),..., fm(z). Finally, we show how this lemma allows us to lift any linear relation over Q between f₁(α),..., fm(α) into a linear relation over Q(z) between f₁(z),..., fm(z). Throughout this section, we keep the notation of Theorem 2.1.

2.1. Notation. Let d be a positive integer and R be a commutative ring. Given an indeterminate x, we let R[[x]] denote the ring of formal power series with coefficients in R. If R ⊂ C, we let R{x} denote the ring of convergent power series with coefficients in R, that is those elements of R[[x]] that are analytic in some neighborhood of the origin. Given a d-tuple of non-negative integers k = (k₁,..., kd), we set |k| := k₁ + · · · + kd. If X₁,..., Xdare
k 1kd indeterminates, we set X := X 1k · · · X d. The total degree of a polynomial in R[X₁,..., Xd] is defined by () ∑ deg akX k := max{|k| : k ∈ K, ak6= 0}. k∈K

Given an m × n matrix M := (mi,j) with coefficients in R and an m × n matrix µ = (µi,j) with nonnegative integer coefficients, we set ∏ µ M µ := m i,j i,j. 1≤i≤m 1≤j≤n

We use the standard Landau notation O. We also use the notation ≫ as follows. Writing that some property holds true for all integers λ ≫ 1 means that the corresponding property holds true for all λ large enough; writing that some property holds true for all integers λ₁ ≫ λ₂, λ₃ means that the corresponding property holds true for all λ₁ that is sufficiently large w.r.t. λ₂ and λ₃; writing that some property holds true for all integers λ₁ ≫ λ₂ ≫ λ₃ means that the corresponding property holds true for all λ₁ that is sufficiently large w.r.t. λ₂, assuming that λ₂ is itself sufficiently large w.r.t. λ₃.

2.2. Relation matrices. To shorten the notation, we set
f (z) := (f₁(z),..., fm(z)) ⊤.

For every integer k ≥ 0, we set q qk−1 Ak(z) := A(z)A(z) · · · A(z),

so that A₀(z) = Im, the identity matrix of size m, A₁(z) = A(z), and q k (2.1) f (z) = Ak(z)f (z), ∀k ≥ 0.

Let Y := (yi,j)1≤i,j≤mdenote a matrix of indeterminates. Given a field K and a non-negative integer δ₁, we let K[Y]δ1denote the set of polynomials of degree at most δ₁ in each indeterminate yi,j. Given two non-negative integers δ₁ and δ₂, we let K[Y, z]δ1,δ2denote the set of polynomials P ∈ K[Y, z] of degree at most δ₁ in every indeterminate yi,jand of degree at most δ₂ in z. The identity theorem and the fact that α is a regular point with respect to (1.1) ensure that every polynomial P ∈ Q(z)[Y] is well-defined at the point q k (Ak(α), α) for all k ≫ 1. Set q k I := {P ∈ Q(z)[Y] : P (Ak(α), α) = 0, ∀k ≫ 1}.

2.2.1. Estimates for the dimension of certain vector spaces. Let δ₁ and δ₂ be two non-negative integers. Set I(δ₁) := I ∩ Q(z)[Y]δ1and I(δ₁, δ₂) := I ∩ Q[Y, z]δ1,δ2. Note that I(δ₁, δ₂) is a vector subspace of Q[Y, z]δ1,δ2, and let I ⊥ (δ₁, δ₂) denote a complement to I(δ₁, δ₂) in Q[Y, z]δ1,δ2. Lemma 2.2. Let d(δ₁, δ₂) denote the dimension of I
⊥ (δ₁, δ₂) over Q. There exists a positive integer c₁(δ₁), that does not depend on δ₂, such that

d(δ₁, δ₂) ∼ c₁(δ₁)δ₂, as δ₂ tends to infinity.

m² Proof. Set h := (δ₁ + 1) and let ν₁,..., νhdenote an enumeration of the set of all matrices in Mm(Z≥0) whose entries are at most δ₁. Any polynomial P ∈ Q(z)[Y]δ1has a unique decomposition of the form

∑ h P (Y, z) := pj(z)Y νj, j=1

where pj(z) ∈ Q(z), 1 ≤ j ≤ h. Since, by definition, I(δ₁) does not contain any non-zero elements of Q, it is a strict Q(z)-subspace of Q(z)[Y]δ1. Thus, there exist an integer d ≥ 1 and d vectors of polynomials (bi,1(z),..., bi,h) ∈ Q[z] h, 1 ≤ i ≤ d, which are linearly independent over Q(z) and such that for all p₁(z),..., ph(z) ∈ Q(z):

∑ h ∑ h (2.2) pj(z)Y νj ∈ I(δ₁) ⇔ bi,j(z)pj(z) = 0 ∀i, 1 ≤ i ≤ d. j=1 j=1

Since these polynomials only depend on δ₁ (and I), there exists δ1′≥ 0, which only depends on δ₁ (and I), such that

∑ δ 1 ′

b i,j(z) =: bi,j,κz κ, bi,j,κ∈ Q. κ=0 ∑ h ν Let us consider P (Y, z) = j=1 pj(z)Y j ∈ Q[Y, z]δ1,δ2and set ∑ pj(z) =: pj,λz λ, λ∈Z

where the numbers pj,λbelong to Q and pj,λ:= 0 if λ > δ₂ or λ < 0. By (2.2), P belongs to I(δ₁, δ₂) if and only if

∑ h ∑ δ 1 ′

(2.3) bi,j,κpj,γ−κ= 0, ∀(γ, i), 0 ≤ γ ≤ δ₂ + δ1′, 1 ≤ i ≤ d. j=1 κ=0 The number of linearly independent equations in (2.3) is equal to the di- mension of I ⊥ (δ₁, δ₂). As δ₂ tends to infinity, it is equivalent to the number of linearly independent equations in (2.3) such that δ1′≤ γ ≤ δ₂. When γ, δ 1′≤ γ ≤ δ₂, is fixed, the number of linearly independent equations in (2.3) does not depend on γ. Hence there exists a positive integer c(δ₁) which does not depend on δ₂ such that

dim I ⊥ (δ₁, δ₂) ∼ c(δ₁)δ₂, as δ₂ tends to infinity,

as wanted. A more detailed argument is provided in Section A.1.

Lemma 2.3. For every pair of non-negative integers (δ₁, δ₂), one has ⊥ m² ⊥ dim I (2δ₁, δ₂)≤2 dim I (δ₁, δ₂).

Proof. Every P ∈ Q[Y, z]2δ1,δ2can be decomposed as m2 ∑ 2 (2.4) P (Y, z) = eℓ(Y ) δ 1 Pℓ(Y, z), ℓ=1 m² where we let e₁(Y ),..., e₂m2(Y ) denote the 2 distinct monomials of degree at most 1 in each yi,j, and where the polynomials Pℓ(Y, z) all belong to Q[Y, z]δ1,δ2. If each polynomial Pℓbelongs to I(δ₁, δ₂) then P ∈ I(2δ₁, δ₂). Hence, the decomposition (2.4) defines a linear map ()2m2 Q[Y, z]δ1,δ2/I(δ₁, δ₂) 7→ Q[Y, z]2δ1,δ2/I(2δ₁, δ₂)

## that is surjective. The result follows.

2.2.2. Nullstellensatz and relation matrices. In this section, we show how Hilbert’s Nullstellensatz allows us to ensure the existence of a matrix φ, whose coordinates are all algebraic over Q(z), and which we call a relation matrix. Such a matrix encodes the linear relations over Q(z) between the functions f₁(z),..., fm(z) and is the cornerstone of the proof of Theorem 2.1.
## We first prove the following lemma.

Lemma 2.4. The set I is a radical ideal of Q(z)[Y].

Proof. Checking that I is an ideal of Q(z)[Y] is not difficult. If P₁, P₂ ∈ I, q k then P₁ + P₂ vanishes at (Ak(α), α) for all k ≫ 1 and hence P₁ + P₂ ∈ I. q k Now let P₁ ∈ I and P₂ ∈ Q(z)[Y]. On the one hand, P₁(Ak(α), α) = 0 for q k all k ≫ 1 and P₂(Y, z) is well-defined at (Ak(α), α) for k ≫ 1. We deduce that q kqk P₁(Ak(α), α)P₂(Ak(α), α) = 0 ∀k ≫ 1. Hence P₁P₂ ∈ I. Let P ∈ Q(z)[Y] be such that P r ∈ I for some r. If k is a q kr qk non-negative integer such that P (Ak(α), α) = 0, then P (Ak(α), α) = 0. Hence P ∈ I and I is a radical ideal. ⋃ 1/d Throughout this article, we let A ⊂ d≥1 Q((z)) denote the algebraic closure of Q(z) in the field of Puiseux series. By the Newton-Puiseux Theo- rem, A is algebraically closed.

Lemma 2.5. There exists a matrix φ(z) ∈ GLm(A) such that

P (φ(z), z) = 0,

## for all polynomials P ∈ I.

Proof. Let us consider the affine algebraic set V associated with the radical ideal I. That is,

V := {φ(z) ∈ Mm(A) : P (φ(z), z) = 0, ∀P ∈ I}.

According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4, p. 379]), V is non-empty as soon as I is a proper ideal of Q(z)[Y]. But the definition of I implies that non-zero constant polynomials do not belong to I. Hence V is non-empty. Now, let us assume by contradiction that det φ(z) = 0 for all φ(z) in V. By Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial det Y belongs to the radical of the ideal I. Hence det Y ∈ I for I is radical. Thus, det Ak(α) = 0 for k ≫ 1. This provides a contradiction since Ak(α) is invertible for all k ≥ 0. We thus deduce that there exists an invertible matrix φ(z) in V, as wanted.

Definition 2.6. A matrix φ(z) ∈ GLm(A) satisfying the property of Lemma

2.5 is called a relation matrix. The next lemma plays a central role in the proof of Theorem 2.1. Lemma 2.7. Let φ(z) ∈ GLm(A) be a relation matrix. Then
( k ) P φ(z)Ak(z), z q = 0,

for all P ∈ I and all k ≥ 0.

Proof. Let P ∈ I, φ(z) ∈ GLm(A) be a relation matrix, and k be a non- q k negative integer. Set Q(Y, z) := P (Y Ak(z), z) ∈ Q(z)[Y]. For every q ℓ ℓ ≫ 1, the polynomial Q(Y, α) is well-defined and we have

q ℓqℓqℓqkqk+ℓ ), (α)) = P (Ak+ℓ(α), α) = 0,

|Q(A (α), α|) = P (A (α)A (α||
|---|---|---|
|ℓ||ℓ k|
|ℓ|k q|k+ℓ|
|||k|

ℓ since A (α)A (α) = A (α). Hence Q ∈ I and

q k P (φ(z)A (z), z) = Q(φ(z), z) = 0,

as wanted.

2.2.3. Analyticity and relation matrices. We address now the question of the analyticity of relation matrices. Lemma 2.8. Let φ(z) ∈ GLm(A) be a relation matrix. Then the three following properties holds for k ≫ 1.
q k

(a) The point α belongs to the disc of convergence of each of the func- tions f₁(z),..., fm(z).
(b) Each coordinate of φ(z) defines an analytic function on some neigh-
q k borhood of α. q k

(c) The matrix φ(α) is invertible.
q k Proof. Since limk→∞α = 0 and f₁(z),..., fm(z) are analytic on some neighborhood of 0, Property (a) holds for k ≫ 1. Recall that an algebraic function has only finitely many singularities and finitely many zeros. Hence, q k for k ≫ 1, α is neither a singularity of one of the coordinates of φ(z) nor a zero of det φ(z). We deduce that Properties (b) and (c) hold for k ≫ 1.

2.3. The key Lemma. Let
∑ m L(X₁,..., Xm) =: τjXi∈ Q[X₁,..., Xr] j=1 m be defined as in Theorem 2.1. Set τ := (τ₁,..., τm) ∈ Q and X := (X₁,..., Xm) ⊤, so that L(X) = τ X. Given a matrix of indeterminates Y := (yi,j)1≤i,j≤m, we set ∑ F (Y, z) := τiyi,jfj(z) = τ Y f (z) ∈ Q{z}[Y], i,j

where we recall that f (z) := (f₁(z),..., fm(z)) ⊤. Note that F is a linear form in Y. Evaluating at (Im, α), where Imis the identity matrix of size m, we obtain that

∑ m (2.5) F (Im, α) = τifi(α) = L(f (α)) = 0. i=1

Remark 2.9. We have F (Y, z) ∈ Q[Y, f (z)] ⊂ Q{z}[Y]. Also, F (Y, z) can be seen as an element of Q[Y][[z]], as we will sometimes do in what follows.

2.3.1. Iterated relations. For every k ≥ 0, Equality (2.1) implies the following equality in A[Y]:
F (Y, z) = τ Y f (z) q k (2.6) = τ Y Ak(z)f (z) q k = F (Y Ak(z), z).

The point α being regular with respect to (1.1), we deduce from (2.5) that q k (2.7) F (Ak(α), α) = 0, ∀k ≥ 0.

2.3.2. The matrices Θk(z). From now on, we fix a relation matrix φ(z) and a non-negative integer k₀ satisfying the properties of Lemma 2.8. Set
q k0 (2.8) ξ := α.

Item (a) in Lemma 2.8 ensures the existence of a positive real number r₁ < 1 such that 0 < |ξ| < r₁ and such that all the power series f₁(z),..., fm(z) have a radius of convergence larger than r₁. Then, by Item (b) in the same lemma, we can choose r₂ > 0 satisfying 0 < |ξ| + r₂ < r₁ and such that the coefficients of the matrix φ(z) are analytic on the disc D(ξ, r₂). For every k ≥ k₀, we set q k0−1 (2.9) Θk(z) := Ak0(α)φ(α) φ(z)Ak−k0(z)

so that we have Θk(ξ) = Ak(α), for every k ≥ k₀.

Remark 2.10. By Lemma 2.8, the coefficients of Θk0(z) are analytic on the disc D(ξ, r₂). On the other hand, one has q k−1−k0 Θk(z) = Θk−1(z)A(z), ∀k > k₀.

This implies that, for every k ≥ k₀, the coefficients of Θk(z) are analytic on some neighborhood of ξ, that is on some disc D(ξ, rk) ⊂ D(ξ, r₂). In what q k−k0 follows, we will consider the expression F (Θk(z), z). Formally, it is a q k−k0qk−k0 polynomial in f₁(z),..., fm(z) and the coordinates of Θk(z). Note that it also defines an analytic function on D(ξ, rk) ⊂ D(ξ, r₂). In addition, F (Θk0(z), z) is analytic on D(ξ, r₂). Indeed, the functions f₁(z),..., fm(z) are analytic on D(0, r₁) ⊃ D(ξ, r₂), while our choice of k₀ ensures that the coordinates of Θk0(z) are analytic on D(ξ, r₂).

2.3.3. The key lemma. The end of the section is devoted to proof of the following result. Lemma 2.11. One has F (Θk0(z), z) = 0. In what follows, we argue by contradiction, assuming that
## (2.10) F (Θk0(z), z) 6= 0.

We divide the proof of Lemma 2.11 into the four steps (AF), (UB), (NV), and (LB), following the classical proof scheme in transcendental number theory. In Step (AF) we build an auxiliary function by considering some sort of Padé approximant of type I for the first powers of F (Y, z). In Step (UB) we compute some upper bound for the absolute value of the evaluation q k of our auxiliary function at (Ak(α), α), for large k, by means of analytic

estimates. In Step (NV) we prove that our auxiliary function is non-vanishing q k at (Ak(α), α) for infinitely many k. In Step (LB), we provide a lower bound for the absolute value of the evaluation of our auxiliary function at q k (Ak(α), α), for infinitely many k, by using Liouville’s inequality. Finally, we show that the steps (UB) and (LB) lead to a contradiction. ∑ λ Step (AF). Given a formal power series E := λ≥0 eλ(Y )z ∈ Q[Y][[z]] and an integer p > 0, we let

∑ p−1 Ep:= eλ(Y )z λ ∈ Q[Y, z] λ=0

denote the truncation of E at order p with respect to z. We recall that I ⊥ (δ₁, δ₂) is a complement to I(δ₁, δ₂) in Q[Y, z]δ1,δ2. ⌊ ⌋ Lemma 2.12. Let δ₁ ≥ 0 and δ₂ ≫ δ₁ be two integers. Let p := m δ 12 δ +2 2. 2 Then there exist polynomials Pi∈ I ⊥ (δ₁, δ₂), 0 ≤ i ≤ δ₁, not all zero, such that the formal power series

∑ δ 1 E(Y, z) := Pj(Y, z)F (Y, z) j ∈ Q[Y][[z]] j=0

q k−k0 satisfies Ep(Θk(z), z) = 0 for all k ≥ k₀.

## Proof. Set

q k0−1 J (δ₁, δ₂) := {P ∈ Q[z, Y] : P (Ak0(α)φ(α) Y, z) ∈ I(δ₁, δ₂)}.

The Q-vector spaces J (δ₁, δ₂) and I(δ₁, δ₂) have same dimension. This fol- lows directly from the fact that the map

Q[Y, z]δ1,δ2→ Q[Y, z]δ1,δ2 q k 0 −1 P (Y, z) 7→ P (Ak0(α)φ(α) Y, z)

q k 0 −1 is an isomorphism, the matrix Ak0(α)φ(α) being invertible. Further- more, we have

q k−k0 (2.11) P (Θk(z), z) = 0, ∀P ∈ J (δ₁, δ₂), ∀k ≥ k₀.

q k 0 −1 Indeed, if P ∈ J (δ₁, δ₂), then P (Ak0(α)φ(α) Y, z) ∈ I(δ₁, δ₂), and Lemma 2.7 implies that

q k0−1 qk P (Ak0(α)φ(α) φ(z)Ak(z), z) = 0, ∀k ≥ 0.

For k ≥ k₀, replacing k by k − k₀ in the previous equality, we obtain that

q k0−1 qk−k0 P (Ak0(α)φ(α) φ(z)Ak−k0(z), z) = 0.

q k−k0 By (2.9), we thus have P (Θk(z), z) = 0.

Let p be as in the lemma and let us consider the three Q-linear maps: { () ⊥ δ1+1 I (δ₁, δ₂) (P₀(Y, z),..., Pδ1(Y, z))  y { Q[Y]2δ1[[z]] ∑ δj1 j E(Y, z) := Pj(Y, z)F (Y, z) =0  y { Q[Y, z]2δ1,p−1 Ep(Y, z)  y { Q[Y, z]2δ1,p−1/J (2δ₁, p − 1) Ep(Y, z) mod J (2δ₁, p − 1)

Note that these maps are well-defined. By Lemma 2.2, the dimension of the ⊥ c₁(δ₁) Q-vector space I (δ₁, δ₂) is at least equal to δ₂, assuming that δ₂ is 2 large enough. It follows that

(()
)δ +1c₁(δ₁) 1
⊥ (2.12) dim I (δ₁, δ₂) ≥ (δ₁ + 1)δ₂. Q 2

For every pair of non-negative integers (u, v), set

J (u, v) := Q[Y, z]u,v/J (u, v).

Since J (δ₁, δ₂) and I(δ₁, δ₂) have same dimension, Lemma 2.3 implies that m² dim J (2δ₁, p − 1) ≤ 2 dim J (δ₁, p − 1). Q Q Now, if δ₂ is sufficiently large, Lemma 2.2 ensures that

dim J (δ₁, p − 1) ≤ 2c₁(δ₁)p. Q On the other hand, the choice of p ensures that

m2 c₁(δ₁) 2 (2c₁(δ₁)p) < (δ₁ + 1)δ₂ 2 and (2.12) implies that

(()
)δ +1 (
1)
⊥ dim I (δ₁, δ₂) > dim Q[Y, z]2δ1,p−1/J (2δ₁, p − 1). Q Q

Hence the Q-linear map defined by

(P₀(Y, z),..., Pδ1(Y, z)) 7→ Ep(Y, z) mod J (2δ₁, p − 1)

has a non-trivial kernel. We deduce the existence of polynomials P₀,..., Pδ1 ⊥ in I (δ₁, δ₂), not all zero, such that Ep∈ J (2δ₁, p − 1). By (2.11), we obtain qk−k0 that Ep(Θk(z), z) = 0 for all k ≥ k₀. This ends the proof.

Let E ∈ Q[Y][[z]] be a formal power series satisfying the properties of Lemma 2.12 and let v₀ be the smallest index such that the polynomial Pv0 is non-zero. Then the formal power series ∑ j−v0 E(Y, z) := Pj(Y, z)F (Y, z) ∈ Q[Y][[z]] j≥v₀

is the auxiliary function that we were looking for. Note that we have

(2.13) E(Y, z)F (Y, z) v 0 = E(Y, z).

q k−k0 Warning. The function E(Θk(z), z) can be though of as a simultaneous q k−k0 Padé approximant of type I for the first δ₁th powers of F (Θk(z), z). q k−k0 However, we have to be careful: F (Θk(z), z) it is not necessarily a q k−k0 qk−k0 power series in z. It is a linear combination of f₁(z),..., fm(z) whose coefficients are only known to be algebraic over Q(z). We only know q k−k0 that F (Θk(z), z) is analytic in some neighborhood of the point ξ.

Step (UB). The aim of this step is to prove that there exists a real number c₂ > 0 such that q k−c₂qkδ₁δ₂ (2.14) |E(Ak(α), α)| ≤ e, ∀k ≫ δ₂ ≫ δ₁.

q k−k0 v₀ According to Remark 2.10, the functions E(Θk(z), z), F (Θk0(z), z), q k−k0 and E(Θk(z), z) are all analytic on the disc D(ξ, rk). Hence they re- spectively have power series expansions of the form

∑ +∞ q k−k0λ (2.15) E(Θk(z), z) =: eλ,k(z − ξ), eλ,k∈ C, λ=0 ∑ +∞ (2.16) F (Θk0(z), z) v 0 =: aλ(z − ξ) λ, aλ∈ C, λ=0 ∑ +∞ q k−k0λ (2.17) E(Θk(z), z) =: ǫλ,k(z − ξ), ǫλ,k∈ C. λ=0 We need the following result whose proof is postponed after the end of the argument for proving our main upper bound (2.14).

Lemma 2.13. Let p be defined as in Lemma 2.12. There exists a real number γ > 0 that does not depend on the integers δ₁, δ₂, λ, and k, and such that −γqkp |ǫλ,k| ≤ e, ∀k ≫ δ₂ ≫ δ₁, λ.

Using (2.6), we get that q k−k0 F (Θk(z), z) = F (Θk0(z), z), ∀k ≥ k₀.

By (2.13), we thus have q k−k0v₀ qk−k0 (2.18) E(Θk(z), z)F (Θk0(z), z) = E(Θk(z), z),

for all k ≥ k₀ and all z ∈ D(ξ, rk). We use now our assumption that F (Θk0(z), z) is non-zero (see (2.10)). There thus exists at least one non-zero coefficient aλin (2.16). Let us consider the least integer λ₀ such that aλ06= 0. Identifying the coefficients of (z − ξ) λ 0in the power series expansion of both sides of (2.18) with the help of (2.15), (2.16), and (2.17), we obtain that

## (2.19) e0,kaλ0= ǫλ0,k, ∀k ≥ k₀.

Since Θk(ξ) = Ak(α) (see (2.9)) and aλ0depends only on δ₁ but not on k, we infer from Lemma 2.13, Equality (2.19), and the definition of p (see

Lemma 2.12), the existence of a real number c₂ > 0 that does not depend on δ₁, δ₂, and k, such that ∣ ∣ ∣ ∣ ∣qk∣ ∣qk−k0∣ ∣E(Ak(α), α)∣ = ∣E(Θk(ξ), ξ)∣

= |e0,k| = |ǫλ0,k|/|aλ0| −c₂qkδ₁δ₂ ≤ e, ∀k ≫ δ₂ ≫ δ₁.

This proves the upper bound (2.14), as wanted.

Now, it remains to prove Lemma 2.13.

## Proof of Lemma 2.13. Set

G(Y, z) := E(Y, z) − Ep(Y, z) ∈ Q{z}[Y],

where p is defined as in Lemma 2.12. By Lemma 2.12, we have q k−k0qk−k0 (2.20) G(Θk(z), z) = E(Θk(z), z), ∀k ≥ k₀.

Let ν₁,..., νsdenote an enumeration of all the m × m matrices with coeffi- cients in the set {0, 1,..., 2δ₁}. There exists a unique decomposition of the form ∑ s ∑ ∞ G(Y, z) =: gλ,iz λ Y νi, i=1 λ=p

where gλ,i∈ Q. For every i, 1 ≤ i ≤ s, we define the formal power series

∑ ∞ Gi(z) := gλ,iz λ ∈ Q[[z]]. λ=p

By definition of F (Y, z), these series belong to Q[z, f (z)]. In particular, they are analytic on some disc D(0, r) with r > r₁ (where r₁ is defined at the beginning of Section 2.3.2). From the Cauchy-Hadamard inequality, there exists a positive real number γ₁(δ₁, δ₂) such that

(2.21) |gλ,i| ≤ γ₁(δ₁, δ₂)r 1−λ, ∀λ ≥ 0.

q k−k0 For every k ≥ k₀, Gi(z) can thus be written as

∑ ∞ q k−k0λ (2.22) Gi(z) =: gλ,i,kz, λ=qk−k0p

with gλ,i,k∈ Q. Furthermore, this power series is absolutely convergent on the disc D(0, r₁). Since r₁ ≤ 1, we deduce from (2.21) that −λqk0 −k (2.23) |gλ,i,k| ≤ γ₁(δ₁, δ₂)r₁ ≤ γ₁(δ₁, δ₂)r 1−λ,

for all λ ≥ 0, i ∈ {1,..., s}, and k ≥ k₀. On the other hand, every function q k−k0 Gi(z), 1 ≤ i ≤ s, k ≥ k₀, is analytic on the disc D(ξ, rk). Thus, we can write ∑ ∞ q k−k0λ (2.24) Gi(z) =: hλ,i,k(z − ξ), λ=0

where hλ,i,k∈ C. Since by assumption D(ξ, rk) ⊂ D(0, r₁), the two power series expansions (2.22) and (2.24) match on D(ξ, rk). Using the equality

∑ γ( γ ) (2.25) z γ = ((z − ξ) + ξ) γ = ξ γ−λ (z − ξ) λ λ λ=0

and identifying, for every λ ≥ 0, the coefficients of (z − ξ) λ in (2.22) and (2.24), we deduce that () ∑ γ (2.26) hλ,i,k= gγ,i,kξ γ−λ. k−k0 λ γ≥q p γ≥λ

For γ ≥ λ, one has () γ γ!λ (2.27) = ≤ γ. λ (γ − λ)!λ!

Given λ ≥ 0, we have that λ < q k−k0 p as soon as k is large enough, and since |ξ| < r₁, we infer from (2.23) and (2.26) the existence of a real number γ₂ > 0 that does not depend on δ₁, δ₂, λ, and k, such that −γ₂qkp (2.28) |hλ,i,k| ≤ e, ∀k ≫ δ₁, δ₂, λ.

Now, we proceed to bound the absolute value of the coefficients of the power series expansion in z − ξ of Θk(z) νi, 1 ≤ i ≤ s. Given a power series Q(z) ∈ Q{z} and k ≥ 0, we write

∑ ∞ q k−k0λ Q(z) =: qλ,k(z − ξ). λ=0 q k−k0 For all k large enough, ξ belongs to the domain of analyticity of Q(z). Using again (2.25) and (2.27) we obtain that, for every λ ≥ 0, |qλ,k|=O(1) as k tends to infinity, where the underlying constant in the O notation depends both on Q(z) and λ. Fix some λ ≥ 0. Let v ≥ 0 be an integer such that the coordinates of z v A(z) have no poles at 0. The coordinates of z v A(z) are q k−k0 convergent power series at 0, and the points ξ belong to their domain of analyticity for k large enough. Then, the coefficients of (z − ξ) λ in the vqk−k0 qk−k0 power series expansion in z − ξ of each of the coordinates of z A(z) belong to O(1) as k tends to infinity. Using (2.25), we write  k−k −1 vq ∑ 0 ( k−k0 ) −vqk−k0−vqk−k0 vq−λ λ z = ξ 1 + ξ (z − ξ)  λ λ=1 −vqk−k0 = ξ +  

||∞|λ|
|---|---|---|
||λ=1|t=1 λ₁+···+λ|
|∞||λ|
|λ=0|λ,k||

∑ k−k0 ∑ ∑ ∏ t( vq k−k0 ) ξ−vqξ−λi (z − ξ)λ λi t =λ i=1 ∑ =: r (z − ξ).

Using (2.27), we deduce the existence of a real number γ₃ > 0 which does γ₃qk not depend on k and such that |rλ,k| = O(e) as k tends to infinity. It follows that the absolute value of the coefficient of (z − ξ) λ, in the power q k−k0 series expansion in z − ξ of each of the coordinates of A(z), belongs γ₃qk to O(e) as k tends to infinity, where the underlying constant in the O notation depends on λ but not on δ₁, δ₂, and k. By Remark 2.10, the monomial Θk(z) νi is analytic on D(ξ, rk) for every i, 1 ≤ i ≤ s, and every k ≥ k₀. Thus, we can write

∑ +∞ (2.29) Θk(z) νi =: θλ,i,k(z − ξ) λ, λ=0 where θλ,i,k∈ C. Using the recurrence relation

q k−k0 Θk+1(z) = Θk(z)A(z),

we obtain the existence of a real number γ₄(λ) > 0 that does not depend on i, δ₁, δ₂, and k, such that the absolute value of the coefficient of (z − ξ) λ in γ₄(λ)qk2 each of the coordinates of Θk(z) is at most e. Since |νi| ≤ 2m δ₁ for each i, there exists a real number γ₅(λ) > 0 that does not depend on i, δ₁, δ₂, and k, such that γ₅(λ)δ₁qk (2.30) |θλ,i,k| < e, ∀i, 1 ≤ i ≤ s, ∀k ≥ k₀.

From (2.17), (2.20), (2.24), and (2.29), we deduce that ()() ∑ s ∑ +∞ ∑ +∞ ∑ +∞ (2.31) hλ,i,k(z − ξ) λ θλ,i,k(z − ξ) λ = ǫλ,k(z − ξ) λ. i=1 λ=0 λ=0 λ=0

Finally, identifying the coefficents of (z − ξ) λ in both sides of (2.31), we have

∑ s ∑ λ ǫ λ,k= hγ,i,kθλ−γ,i,k. i=1 γ=0

Note that p ≫ δ₁ when δ₂ ≫ δ₁. Inequalities (2.28) and (2.30) imply the existence of a real number γ₆ > 0 that does not depend on δ₁, δ₂, λ, and k, and such that −γ₆qkp |ǫλ,k| ≤ e, ∀k ≫ δ₂ ≫ δ₁, λ. Setting γ := γ₆, this ends the proof.

Step (NV). Let us first recall that by (2.7) we have q k F (Ak(α), α) = 0, ∀k ≥ 0.

By construction of our auxiliary function, we deduce that q kqk E(Ak(α), α) = Pv0(Ak(α), α).

Furthermore, since this construction ensures that Pv0∈/ I, there exists an infinite set of positive integers E such that q k Pv0(Ak(α), α) 6= 0, ∀k ∈ E.

Without any loss of generality, we assume that k ≥ k₀ for all k ∈ E.

Step (LB). Given an algebraic number β, we let h(β) denote the absolute logarithmic Weil height of β (see [26, Chapter 3] or Section A.2 for a defini- tion). In order to prove our lower bound, we only need the following basic properties of the Weil height. The use of the Weil height simplifies some computations but any other standard notion of height would also do the job. Given two algebraic numbers β and γ, one has (see [26, Property 3.3]):

h(β + γ) ≤ h(β) + h(γ) + log 2 (2.32) h(βγ) ≤ h(β) + h(γ) h(β n ) = |n|h(β), β 6= 0, n ∈ Z. ∑ k Let P := k∈K akX ∈ Q[X₁,..., Xn], and β₁,..., βn∈ Q, we deduce from [26, Lemma 3.7] that (2.33) ∑ n ∑ n ∑ h(P (β₁,..., βn)) ≤ log(1 + degX i

(P)) + (degX
i

P)h(βi) + h(ak).
i=1 i=1 k∈K

Given a number field k, we have the fundamental Liouville inequality (see [26, p. 82]):

(2.34) log |β| ≥ −[k : Q]h(β), ∀β 6= 0 ∈ k.

q k We are going to use (2.34) to find a lower bound for |E(Ak(α), α)|. A simple computation by induction on k shows that the height of each coordi- nate of Ak(α) is at most γq k for some γ > 0 that does not depend on k (see Section A.2 for more detail). The polynomial Pv0(Y, z) has degree at most δ₁ in each indeterminate yi,jand degree at most δ₂ in z. Furthermore, its coefficients are algebraic numbers which only depend on the parameters δ₁ and δ₂. Using (2.32) and (2.33), we obtain that the height of the algebraic q kk number Pv0(Ak(α), α) is at most cq δ₂ for some constant c that does not depend on δ₁, δ₂, and k, assuming that k ≫ δ₂ ≥ δ₁. Since these algebraic numbers belong to a fixed number field, Liouville’s inequality ensures the existence of c₃ > 0 that does not depend on δ₁, δ₂, and k, and such that (2.35) q kqk−c₃qkδ₂ |E(Ak(α), α)| = |Pv0(Ak(α), α)| ≥ e, ∀k ∈ E, k ≫ δ₂ ≥ δ₁.

We are now ready to end the proof of our key lemma.

Proof of Lemma 2.11. By Inequalities (2.14) and (2.35), we obtain that

−c₃qkδ₂ qk−c₂qkδ₁δ₂ e ≤ |E(Ak(α), α)| ≤ e, ∀k ∈ E, k ≫ δ₂ ≫ δ₁.

We deduce that c₃ ≥ c₂δ₁.

Since c₂ and c₃ are positive numbers which do not depend on δ₁, this provides a contradiction, as soon as δ₁ is large enough.

2.4. End of the proof of Theorem 2.1. The coordinates of φ(z) being algebraic over Q(z), they generate a finite extension of Q(z). Let k ⊂ A denote this extension and let γ ≥ 1 be the degree of k. We recall that A

is the algebraic closure of Q(z) in the field of Puiseux series. Choosing a primitive element ϕ(z) in k, we obtain a decomposition of the form

∑ γ−1 (2.36) φ(z) =: φj(z)ϕ(z) j, j=0

where the matrices φj(z), 0 ≤ j ≤ γ − 1, have coefficients in Q(z). Let d(z) ∈ Q[z] denote a common denominator of the coordinates of the matrices φj(z). Without any loss of generality, we can assume that in (2.8) the integer q k0 k₀ has been chosen large enough so that ϕ(z) is analytic at ξ = α and q k0 d(α) 6= 0. Let q(z) denote the least common multiple of the denominators of the coordinates of the matrix A − k 0 1

(z). Since α is assumed to be regular
with respect to the Mahler system (1.1), we have that q(α) 6= 0. q k 0 By Lemma 2.11, we know that F (Θk0(z), z) = 0, and substituting z q k 0 qk0 for z, we obtain that F (Θk0(z), z) = 0. The function F (Y, z) being linear in Y, we deduce that ( k ) q0 d(z)q(z)qk0qk0 Fk0Θk0(z), z = 0. d(α q )q(α)

q k 0 qk0 −1 Writing Θk0(z) = Θk0(z)Ak0(z) Ak0(z) and using (2.6), we get that ( k ) q0 d(z)q(z)qk0−1 (2.37) F k0 Θk0(z)Ak0(z), z = 0. d(α q )q(α)

Now, let us consider the linear form in X₁,..., Xndefined by: ( k ) d(z q 0 )q(z)qk0−1 Q(z, X) := τk0Θk0(z)Ak0(z) X. d(α q )q(α)

q k0 Thus, the coefficient of each Xiin Q(z, X) belongs to Q[z, ϕ(z)]. Since q k0 ϕ(z) is analytic at α, the coefficients of Q(z, X) are analytic at α. More- q k0 over, since Θk0(α) = Θk0(ξ) = Ak0(α), we deduce that

Q(α, X) = τ X = L(X).

Finally, it follows from (2.37) that

## Q(z, f (z)) = 0.

There is only one point left to address: we have lifted the linear relation between f₁(α),..., fm(α) into a linear relation between f₁(z),..., fm(z), but q k0 this relation is over Q[z, ϕ(z)]. Since the field Q(z, f (z)) is a regular extension of Q(z) (see [1, Lemme 3.2]), we have that Q(z)(f (z)) and A are linearly disjoint over Q(z) (see [14, Chapter VIII]). Let δ denote the degree of q k0qk0j ϕ(z) over Q(z), so that the functions ϕ(z), 0 ≤ j ≤ δ − 1, are linearly independent over Q(z). Since Q(z)(f (z)) and A are linearly disjoint over Q(z), these functions remain linearly independent over Q(z)(f (z)). Thus, splitting the linear form Q as

∑ δ−1 k0 Q(z, X) =: Qj(z, X)ϕ(z q ) j, j=0

where Qj(z, X) ∈ Q[z, X] are linear forms, we deduce that

Qj(z, f (z)) = 0, ∀j, 0 ≤ j ≤ δ − 1.

## Finally, setting

∑ δ−1 k0 L(z, X) := Qj(z, X)ϕ(α q ) j ∈ Q[z, X], j=0

we obtain that L(z, f (z)) = 0 and L(α, X) = L(X), as wanted. This ends the proof of Theorem 2.1.

3. From linear to algebraic relations
In this section, we end the proof of Theorem 1.2. In order to deduce The- orem 1.2 from Theorem 2.1, the key observation is that, given Mq-functions f₁(z),..., fm(z) related by a q-Mahler system, the Mq-functions obtained by considering all monomials of a given degree in f₁(z),..., fm(z) are also related by a q-Mahler system with no additional singularity. Let us first recall some notation. Let A = (ai,j) and B be matrices with entries in a given commutative ring, with dimension, respectively, (m, n) and (p, q). The Kronecker product of A and B is the matrix A ⊗ B, of size (mp, nq) with block decomposition   a1,1B · · · a1,nB .
.....
. ..  A⊗B :=  . am,1B · · · am,nB

If d ≥ 1 is an integer, we also let

A ⊗d := A ⊗ · · · ⊗ A, ︸ ︷︷ ︸ d times denote the dth Kronecker power of the matrix A.

Proof of Theorem 1.2. Let d denote the total degree of P and λ₁,..., λtbe an enumeration of the set {λ ∈ (Z≥0) m : |λ| = d}. Then, we have

∑ t P =: pjX λj, j=1

where pj∈ Q and X := (X₁,..., Xm). Set f (z) := (f₁(z),..., fm(z)) ⊤. The coordinates of the vector f (z) ⊗d are precisely the monomials of degree d in f₁(z),..., fm(z), with some of them appearing several times (for example, the product f₁(z)f₂(z) appears twice in f (z) ⊗2 ). Using [12, Lemma 4.2.10] or (i) of Lemma A.2 in Section A.3 and a straightforward induction on d, we obtain that

(3.1) f (z) ⊗d = A(z) ⊗d f (z q ) ⊗d.

Since α is a regular point with respect to the system (1.1) the matrix A(z) q k is well-defined and invertible at α for all integers k ≥ 0. The entries of the matrix A(z) ⊗d being products of the entries of A(z), the matrix A(z) ⊗d is q kqk well-defined at α for all integers k ≥ 0. Furthermore, since det A(α) 6= 0 q k⊗d we have det A(α) 6= 0 (see [12, Corollary 4.2.11] or (ii) of Lemma A.2 in

Section A.3), for all integers k ≥ 0. Hence α is a regular point with respect to the system (3.1). For each j, 1 ≤ j ≤ t, let Ij⊂ {1,..., m d } denote the set of integers i for which the ith entry of X ⊗d is X λj. For each j, we pick an integer ijin Ij. Let Y₁,..., Ymd be a family of indeterminates and let us consider the linear form L defined by ∑ t L(Y₁,..., Ymd) := pjYij. j=1

We also let g₁,..., gmd denote the coordinates of f (z) ⊗d. By construction gi(z) = f (z) λj when i ∈ Ij. Thus,

∑ t L(g₁(α),..., gmd(α)) = pjgij(α) = P (f₁(α),..., fm(α)) = 0. j=1

By Theorem 2.1, there exists L ∈ Q[z, Y₁,..., Ymd] linear in Y₁,..., Ymd, such that

L(z, g₁(z),..., gmd (z)) = 0 and L(α, Y₁,..., Ymd) = L(Y₁,..., Ymd). ∑ md Write L =: i=1 l i

(z)Yi, where l₀(z),..., lmd(z) ∈ Q[z]. We deduce that { pjif i = ijfor some j, 1 ≤ j ≤ t,
l i

(α) = 0 otherwise.
Now, set   ∑ t ∑ P (z, X₁,..., Xm) :=  li(z) X λj. j=1 i∈Ij

On the one hand, we have   ∑ t ∑ P (z, f₁(z),..., fm(z)) =  li(z) f (z) λj

j=1 i∈Ij

∑ md = li(z)gi(z) i=1 = L(z, g₁(z),..., gmd (z)) = 0,

while, on the other hand, we have   ∑ t ∑ ∑ t P (α, X) =  li(α) X λj = pjX λj = P (X ). j=1 i∈Ijj=1

## This ends the proof.

4. Deducing Nishioka’s theorem from the lifting theorem In this section, we show how to deduce Nishioka’s theorem from the lifting
theorem.

Proof of Theorem 1.1. We first note that the inequality

tr.deg Q (f₁(α),..., fm(α)) ≤ tr.deg Q(z) (f₁(z),..., fm(z))

always holds. Hence we only have to prove that

(4.1) tα:= tr.deg Q (f₁(α),..., fm(α)) ≥ tr.deg Q(z) (f₁(z),..., fm(z)) =: tz.

Let d ≥ 0 be an integer. We let ϕα(d) denote the dimension of the Q-vector space spanned by the monomials of degree at most d in f₁(α),..., fm(α). We also let ϕz(d) denote the dimension of the Q(z)-vector space spanned by the monomials of degree at most d in f₁(z),..., fm(z). Note that the functions 1, f₁(z),..., fm(z) are related by the q-Mahler system of size m + 1:       1 1 1  f₁(z)     f₁(z q )       (4.2) . =   . . ..  A(z) ..  fm(z) fm(z q )

Furthermore, the point α remains regular with respect to this new system. Applying Theorem 1.2 to (4.2), we obtain that

(4.3) ϕα(d) ≥ ϕz(d), ∀d ≥ 0.

By a result of Hilbert, ϕα(d) and ϕz(d) are polynomials in d of degree res- pectively equal to tαand tzwhen d ≫ 1 (see, for instance, the discussion around the Hilbert-Serre theorem in [27, p. 232]). Thus, there exist two positive real numbers β and γ such that

ϕα(d) ≤ βd t α and ϕz(d) ≥ γd t z, ∀d ≫ 1.

Using (4.3), we deduce (4.1) as wanted.

Remark 4.1. In the proof of Theorem 1.1, we do not need the full strength of Hilbert’s result. Suitable estimates for ϕα(d) and ϕz(d) can be easily achieved by elementary means (see Section A.4).

Remark 4.2. At the end of our proof of Theorem 1.2, we used the fact that the field extension Q(z, f₁(z),..., fm(z)) is a regular extension of Q(z). We stress that this argument is not needed to deduce Nishioka’s theorem. Indeed, without using it, we still obtain that every Q-linear relation between f₁(α),..., fm(α) can be lifted into a linear relation over the algebraic closure A of Q(z) between f₁(z),..., fm(z). Then we could reproduce the previous argument, just replacing Q(z) by A. We would derive the main result since

tr.deg Q(z) (f₁(z),..., fm(z)) = tr.degA(f₁(z),..., fm(z)),

A being by definition algebraic over Q(z).

Appendix A. Addendum to the proofs of Theorems 1.1 and 1.2

In Sections A.1 and A.2, we provide more details about some auxiliary results used in the proof of Theorem 2.1. We also give in Sections A.3 and

A.4 the proof of two elementary auxiliary results that can be used to make the proof of Theorems 1.1 and 1.2 as elementary and self-contained as possible.

A.1. Computation of the dimension of I
⊥ (δ₁, δ₂). We provide here a more detailed argument for the proof of Lemma 2.2.

m² Proof of Lemma 2.2. Set h := (δ₁ + 1) and let ν₁,..., νhdenote an enu- meration of the set of all matrices in Mm(Z≥0) whose entries are at most δ₁. Any polynomial P ∈ Q(z)[Y]δ1has a unique decomposition of the form

∑ h P (Y, z) =: pj(z)Y νj, j=1

where pj(z) ∈ Q(z), 1 ≤ j ≤ h. Since, by definition, I(δ₁) does not contain any non-zero elements of Q, it is a strict Q(z)-subspace of Q(z)[Y]δ1. Thus, there exist an integer d ≥ 1 and d vectors of polynomials (bi,1(z),..., bi,h) ∈ Q[z] h, 1 ≤ i ≤ d, which are linearly independent over Q(z) and such that for all p₁(z),..., ph(z) ∈ Q(z):

∑ h ∑ h (A.1) pj(z)Y νj ∈ I(δ₁) ⇔ bi,j(z)pj(z) = 0 ∀i, 1 ≤ i ≤ d. j=1 j=1

Since none of the vectors (bi,1(z),..., bi,h(z)) is zero, we can choose the polynomials bi,j(z) so that for every i, 1 ≤ i ≤ d, there exists ji, 1 ≤ ji≤ h, such that

## (A.2) bi,ji(0) 6= 0.

Since these polynomials only depend on δ₁ (and I), there exists a non- negative integer δ1′, which only depends on δ₁ (and I), such that they can be written as ∑ δ 1 ′

b i,j(z) =: bi,j,κz κ, κ=0 where the numbers bi,j,κbelong to Q. For every integer κ such that κ > δ1′or κ < 0, we also set bi,j,κ:= 0. Now, let us consider a polynomial P (Y, z) = ∑ h ν pj(z)Y j ∈ Q[Y, z]δ,δand set j=1 1 2

∑ δ 2 pj(z) =: pj,λz λ, λ=0

where the numbers pj,λbelong to Q. We also set pj,λ:= 0 if λ > δ₂ or λ < 0. By (A.1), P belongs to I(δ₁, δ₂) if and only if

∑ h ∑ δ 1 ′

(A.3) bi,j,κpj,γ−κ= 0, ∀(γ, i), 0 ≤ γ ≤ δ₂ + δ1′, 1 ≤ i ≤ d. j=1 κ=0

For each δ₂ ≥ δ1′, we let V (δ₁, δ₂) denote the Q-vector subspace of the dual of Q[Y, z] spanned by the linear forms (A.4) ∑ h ∑ ∑ h ∑ δ 1 ′

Lγ,i: pj,λz λ Y νj 7→ bi,j,κpj,γ−κ, δ1′≤ γ ≤ δ₂, 1 ≤ i ≤ d. j=1 λ j=1 κ=0

Since in (A.3) and (A.4) the parameter γ runs over the same interval up to a finite set that does not depend on δ₂, it follows that

(A.5) dim I ⊥ (δ₁, δ₂) = dim V (δ₁, δ₂) + O(1),

as δ₂ tends to infinity. For every δ₂ ≥ δ1′, we set

c(δ₁, δ₂) := dim V (δ₁, δ₂ + 1) − dim V (δ₁, δ₂).

Frist claim. We have c(δ₁, δ₂)≥1 for all δ₂ ≥ δ₁.

Proof of the first claim. Let us observe that, for every (γ, λ, i, j), we have

(A.6) Lγ,i(z λ Y νj ) = bi,j,γ−λ.

Hence Lγ,i(z δ 2 +1 Y νj

)=0 for all γ ≤ δ₂ and all (i, j), while for every i,
1 ≤ i ≤ d, we infer from (A.6) and (A.2) that Lδ2+1,i(z δ 2 +1 Y νji ) = bi,ji,0= b i,ji(0) 6= 0. We deduce that Lδ2+1,idoes not belong to V (δ₁, δ₂) and hence c(δ₁, δ₂) ≥ 1.

Second claim. The sequence (c(δ₁, δ₂))δ 2 ≥δ1′ is non-increasing.

Proof of the second claim. Note that, by definition, c(δ₁, δ₂) is equal to the number of linear forms in {Lδ2+1,i: 1 ≤ i ≤ d} which are linearly inde- pendent over V (δ₁, δ₂). Let us assume that some of these linear forms, say Lδ2+1,i1,..., Lδ2+1,itare linearly dependent over V (δ₁, δ₂), that is

∑ t θkLδ2+1,i k ∈ V (δ₁, δ₂), k=1 where θ₁,..., θtare algebraic numbers, not all zero. Then we are going to show that we also have ∑ t (A.7) θkLδ2+2,i k ∈ V (δ₁, δ₂ + 1). k=1 The second claim follows directly from (A.7). By assumption, we can write

∑ t ∑ θkLδ2+1,i k = ηγ,iLγ,i, k=1 δ₁′≤γ≤δ₂ 1≤i≤d

where the ηγ,iare algebraic numbers. In order to prove (A.7), we show more precisely that ∑ t ∑ θkLδ2+2,i k = ηγ,iLγ+1,i k=1 δ₁′≤γ≤δ₂ 1≤i≤d or, equivalently, that

∑ t ∑ θkLδ2+2,i k (z λ Y νj ) = ηγ,iLγ+1,i(z λ Y νj ), k=1 δ₁′≤γ≤δ₂ 1≤i≤d

for all (λ, j), λ ≥ 0, 1 ≤ j ≤ h. If λ > 0, we have

∑ t ∑ t θkLδ2+2,i k (z λ Y νj ) = θkbi k ,j,δ2+2−λ k=1 k=1 ∑ t = θkLδ2+1,i k (z λ−1 Y νj ) k=1 ∑ = ηγ,iLγ,i(z λ−1 Y νj ) δ₁ ′ ≤γ≤δ₂ 1≤i≤d ∑ = ηγ,ibi,j,γ+1−λ δ₁ ′ ≤γ≤δ₂ 1≤i≤d ∑ = ηγ,iLγ+1,i(z λ Y νj ). δ₁ ′ ≤γ≤δ₂ 1≤i≤d

If λ = 0, we have

∑ t ∑ t θkLδ2+2,i k (Y νj ) = θkbi k ,j,δ2+2= 0 k=1 k=1 and ∑ ∑ ηγ,iLγ+1,i(Y νj ) = ηγ,ibi,j,γ+1= 0. δ₁ ′ ≤γ≤δ₂ δ₁′≤γ≤δ₂ 1≤i≤d 1≤i≤d This ends the proof of the second claim.

End of the proof of Lemma 2.2. It follows from the two claims that the sequence (c(δ₁, δ₂))δ 2 ≥δ1′ is eventually constant. Let c(δ₁)≥1 denote its limit. Then c(δ₁) is an integer which does not depend on δ₂ and we have

dim V (δ₁, δ₂) ∼ c(δ₁)δ₂, as δ₂ tends to infinity.

By (A.5), we deduce that

dim I ⊥ (δ₁, δ₂) ∼ c(δ₁)δ₂, as δ₂ tends to infinity,

as wanted.

A.2. Height computations. In Section 2.3, we obtained an upper bound
q k for the logarithmic Weil height of the algebraic numbers Pv0(Ak(α), α) during Step (LB). To that end, we claimed that the height of the coordinates of Ak(α) belong to O(q k ) as k tends to infinity. We provide here a proof of this claim. We first recall the definition of the (absolute) logarithmic Weil height of an algebraic number. Let k be a number field. The absolute logarithmic height of a projective point (α₀ : · · · : αn)∈Pn(k) is defined by

1 ∑ h(α₀ : · · · : αn) := dνlog max{|α₀|ν,..., |αn|ν}, [k : Q] ν∈Mk

where ν runs over a complete set Mkof non-equivalent places of k, dν= [kν: Qp] 1, and where the absolute values | · |νare normalized so that the product formula holds: ∏ |x| d ν ν = 1, ∀x 6= 0 ∈ k. ν∈Mk

We also set h(α) := h(1 : α) for all α ∈ k, so that h(0) = 0. We recall that the height of an algebraic number α does not depend on the choice of the number field k containing it. Let S be a finite set of places of k containing the Archimedean ones – that is the places such that ν|Q= ∞. An element α ∈ k such that |α|ν≤ 1 for every ν ∈ Mk\ S is called an S-integer. We recall that S-integers form a ring and that for every S-integer α one has 1 ∑ (A.8) h(α) = dνlog max{1, |α|ν}. [k : Q] ν∈S

(k)
For every k ≥ 0, we set Ak(z) =: (a i,j

(z))1≤i,j≤m, so that A(z) =
(1)
(a i,j

(z))1≤i,j≤m.
Lemma A.1. Let k denote the number field generated over Q by α and the coefficients of the rational functions that form the coordinates of A(z). Then there exists a positive real number γ such that for every integers k, i, and j,

(k) (k) k
k ≥ 0, 1 ≤ i, j ≤ m, a i,j

(α) belongs to k and h(a
i,j

(α)) ≤ γq.
Proof. A straightforward induction using the relation q k (A.9) Ak+1(z) = Ak(z)A(z)

(k)
shows that all the coefficients a i,j

(α) belong to k.
We first assume that A(z) has coefficients in Q[z]. There exists a finite set of places S of k (containing the Archimedean ones) such that all the coefficients of all the coordinates of A(z) and α are S-integers. Then, it

(k)
follows from (A.9) that all the numbers a i,j

(α) are also S-integers (since the
latter form a ring). Let ν be an element of S. There exists a positive real number γ₁(ν) ≥ 1 that does not depend on k such that

(1) qkγ₁(ν)qk
|a i,j

(α)|ν≤ e, ∀k ≥ 0, 1 ≤ i, j ≤ m.
Set γ₁ := max{γ₁(ν) : ν ∈ S}. Let us prove by induction on k that for all ν ∈ S:

(k) γ₂qk
(A.10) |a i,j

(α)|ν≤ e, ∀k ≥ 0, 1 ≤ i, j ≤ m,
where γ₂ := γ₁ + log m. The result is trivial for k = 0, since A₀(z) = Im. Let us assume that the result holds for some k ≥ 0. We infer from (A.9) that

||(k+1)|m|(k) (1)|
|---|---|---|---|
|1Here we let k|i,j denote the completion of k with respect to ν and ν||ℓ=1|i,ℓ ℓ,j|
|convention that if ν| place is complex.|= ∞ then Q|= R and k|is either R if the place is real or C if the|

∑ q k a (α) = a (α)a (α).

ν Q= p, with the Q p ν

It follows that ∑ m (k+1) (k) (1) qk |a i,j

(α)|ν≤ |a
i,ℓ

(α)|ν|a ℓ,j
(α)|ν
ℓ=1 (γ₁+γ₂)qk ≤ me γ₂qk+1 ≤ e.

This proves (A.10). We deduce from (A.8) that

(k)1
∑

(k)
h(a i,j

(α)) = dνlog max{1, |a
i,j

(α)|ν}
[k : Q] ν∈S ≤ γ₃q k, 2 ∑ where γ₃ := [kγ: Q] ν∈S dν. Taking γ := γ₃, this proves the lemma when A(z) has polynomial coefficients. We prove now the general case where the coordinates of A(z) are rational functions. Let b(z) ∈ Q[z] denote the least common multiple of the denomi- nators of the coordinates of A(z). Hence the matrix b(z)A(z) has coefficients in Q[z]. For every k ≥ 0, we set

q qk−1 (A.11) bk(z) := b(z)b(z) · · · b(z),

so that b₀(z) = 1, b₁(z) = b(z), and the matrix bk(z)Ak(z) has coefficients in Q[z]. It follows from the first part of the proof that the height of the coordinates of the matrix bk(α)Ak(α) is at most γ₄q k, for some positive real number γ₄ which does not depend on k. Using (2.32) and (2.33), we obtain q kk that h(b(α)) = O(q) as k tends to infinity. By (2.32), we deduce that there exists a real number γ₅ > 0 such that

h(bk(α)) ≤ γ₅q k, ∀k ≥ 0.

Finally, (2.32) implies that

(k) k
h(a i,j

(α)) ≤ (γ₄ + γ₅)q
and the lemma holds with γ := γ₄ + γ₅.

A.3. Kronecker product. For the sake of completeness, we provide a proof of the basic properties that we used about Kronecker product in Section 3.
## Lemma A.2. The following properties hold.

(i) If A,B, C, and D are matrices such that the products AB and CD are well-defined, then (AB) ⊗ (CD) = (A ⊗ C)(B ⊗ D). (ii) If A and B are two square matrices respectively of size m and n, then
det(A ⊗ B) = (det A) n (det B) m.

In particular, if A is a square matrix of size m and d ≥ 1 is an integer, then det A ⊗d = (det A) md.

Proof. Let us first prove (i). Set A := (ai,j)i,jand B := (bj,k)j,k. Then we have the block matrix decompositions

A⊗C = (ai,jC)i,j, and B⊗D = (bj,kD)j,k.

According to this block decomposition, the (i, k)th block of (A ⊗ C)(B ⊗ D) is ∑ ai,jbj,kCD. j ∑ In the mean time, AB = ( j ai,jbj,k)i,kand thus, the (i, k)th block of (AB)⊗ ∑ (CD) is precisely j ai,jbj,kCD. Now, let us prove (ii). Consider the matrix A ⊗ In. After a suitable permutation of the rows and the columns, one obtains the matrix In⊗ A, which is a block diagonal matrix. Hence

det(A ⊗ In) = det(In⊗ A) = (det A) n.

Similarly, det(Im⊗ B) = (det B) m. We infer from (i) that

A⊗B = (AIm) ⊗ (InB) = (A ⊗ In)(Im⊗ B).

Hence

det(A ⊗ B) = det(In⊗ A) det(Im⊗ B) = (det A) n (det B) m

as wanted. The last property follows now by induction on d.

A.4. Hilbert’s theorem about transcendence degree. In Section 3, we use a result of Hilbert to deduce Theorem 1.1 from Theorem 1.2. Let K be a field, L be a field extension of K, ξ₁,..., ξm∈ L, and ϕ(d) denote the dimension of the K-vector space formed by the polynomials in ξ₁,..., ξmof total degree at most d. Hilbert’s theorem states that ϕ(d) is a polynomial with degree t := tr.degK(ξ₁,..., ξm) for all d large enough. As mentionned in Remark 4.1, we do not need the full strength of Hilbert’s theorem. The following elementary lemma is indeed sufficient to deduce Theorem 1.1. Lemma A.3. We continue with the notation above. There exist two positive real numbers γ₁ and γ₂ that does not depend on d and such that
γ₁d t ≤ ϕ(d) ≤ γ₂d t, ∀d ≥ 1.

Proof. Suppose first that t = 0. Then, K(ξ₁,..., ξm) is a finitely generated extension of K which is algebraic over K. It follows that it has finite degree, say δ, over K. Then, for any d,

## 1 ≤ ϕ(d) ≤ δ.

Taking γ₁ = 1 and γ₂ = δ, this proves the lemma when t = 0. Suppose now that t ≥ 1. Without any loss of generality, we can assume that ξ₁,..., ξtare algebraically independent over K. We first prove the lower bound. By assumption, all the (monomial ) s in ξ₁,..., ξtare linearly independent over K. Since there are d+ t t distinct monomials in ξ₁,..., ξtof degree at most d, we obtain that () t d + t d ϕ(d) ≥ ≥ · t t!

Taking γ₁ = (t!) −1, we obtain the expected lower bound.

Now, let us prove the upper bound by induction on m ≥ t, the integer t being fixed. Suppose that m = t, then () d + tt ϕ(d) = ≤ (t + 1)d. t We assume now that m > t and that the upper bound holds when considering m − 1 elements in L. By assumption, ξmis algebraic over K(ξ₁,..., ξm−1). We first prove the case where ξmis integer over K[ξ₁,..., ξm−1]. In that case, there exist an integer δ ≥ 1 and polynomials P₀,..., Pδ−1∈ K[X₁,..., Xm−1] such that ∑ δ−1 ξ m δ = Pi(ξ₁,..., ξm−1)ξm i. i=0 Let d₀ denote the maximum of the degree of P₀,..., Pδ−1. Let d ≥ δ, then any polynomial of degree at most d in ξ₁,..., ξmcan be decomposed as

Q₀(ξ₁,..., ξm−1) + Q₁(ξ₁,..., ξm−1)ξm+ · · · + Qδ−1(ξ₁,..., ξm−1)ξm δ−1,

where Q₁,..., Qδ−1are polynomials of degree at most (1 + d₀)d. By induc- tion, there exists a positive number γ such that there are at most

γ((1 + d₀)d) t

linearly independent polynomials in ξ₁,..., ξm−1whose degree is at most (1 + d₀)d. Setting γ₂ := δγ(1 + d₀) t, we obtain the expected upper bound when ξmis integer over K[ξ₁,..., ξm−1]. In the general case, there exists a polynomial p ∈ K[X₁,..., Xm−1] such that p(ξ₁,..., ξm−1)ξmis integer over K[ξ₁,..., ξm−1]. Let d₁ denote the degree of p. Then the multiplication by p(ξ₁,..., ξm−1) d induces an in- jection between the vector space of polynomials of degree at most d in ξ₁,..., ξmand the vector space of polynomials of degree at most d(d₁ + 1) in ξ₁,..., ξm−1, p(ξ₁,..., ξm−1)ξm. The dimension of the latter is at most

γ(d₁ + 1) t d t

for some γ > 0, since p(ξ₁,..., ξm−1)ξmis integer over K[ξ₁,..., ξm−1]. Set- ting γ₂ := γ(d₁ + 1) t, we obtain the expected upper bound.

References

[1] B. Adamczewski et C. Faverjon, Méthode de Mahler: relations linéaires, transcen- dance et applications aux nombres automatiques, Proc. London Math. Soc. 115 (2017), 55–90. [2] B. Adamczewski et C. Faverjon, Méthode de Mahler, transcendance et relations linéaires: aspects effectifs, J. Théor. Nombres Bordeaux 30 (2018), 557–573. [3] B. Adamczewski and C. Faverjon, Mahler’s method in several variables and finite automata, preprint 2020, arXiv:2012.08283 [math.NT], 52 pp. [4] B. Adamczewski et C. Faverjon, A new proof of Nishioka’s theorem in Mahler’s method, preprint 2022, arXiv: [math.NT], 27 pp. [5] Y. André, Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité, Annals of Math. 151 (2000), 705–740. [6] Y. André, Séries Gevrey de type arithmétique II. Transcendance sans transcendance, Annals of Math. 151 (2000), 741–756. [7] Y. André, Solution algebras of differential equations and quasi-homogeneous varieties: a new differential Galois correspondence, Ann. Sci. Éc. Norm. Supér. 47 (2014), 449–

467.

[8] F. Beukers, A refined version of the Siegel–Shidlovskii theorem, Annals of Math. 163 (2006), 369–379. [9] P. Dumas, Récurrences mahlériennes, suites automatiques, études asymptotiques, Thèse de doctorat, Université de Bordeaux I, Talence, 1993. [10] N. I. Fel’dman and Yu. V. Nesterenko, Transcendental numbers. Number theory IV, Encyclopaedia Math. Sci. 44, Springer, Berlin, 1998. [11] G. Fernandes, Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka, Ann. Inst. Fourier (Grenoble) 68 (2018), 2553–2580. [12] R. A. Horn and C. R. Johnson, Topics in matrix analysis, Cambridge University Press, Cambridge, 1994. [13] K. K. Kubota, On the algebraic independence of holomorphic solutions of certain functional equations and their values, Math. Ann. 227 (1977), 9–50. [14] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer-Verlag, New York, 2002. [15] J. H. Loxton and A. J. van der Poorten, Arithmetic properties of the solutions of a class of functional equations, J. reine angew. Math. 330 (1982), 159–172. [16] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendente Funktionen, Math. Z. 32 (1930), 545–585. [17] L. Naguy and T. Szamuely, A general theory of André’s solution algebras, Ann. Inst. Fourier (Grenoble) 70 (2020), 2003–2129. [18] Yu. V. Nesterenko, Estimate of the orders of the zeroes of functions of a certain class, and their application in the theory of transcendental numbers (Russian), Izv. Akad. Nauk SSSR Ser. Mat. 41 (1977), 253–284, 477. [19] Ku. Nishioka, New approach in Mahler’s method, J. reine angew. Math. 407 (1990), 202–219. [20] Ku. Nishioka, Algebraic independence by Mahler’s method and S-unit equations, Com- pos. Math. 92 (1994), 87–110. [21] Ku. Nishioka, Algebraic independence of Mahler functions and their values, Tohoku Math. J. 48 (1996), 51–70. [22] P. Philippon, Groupes de Galois et nombres automatiques, J. Lond. Math. Soc. 92 (2015), 596–614. [23] P. Philippon, Critères pour l’indépendance algébrique, Publ. Math. Inst. Hautes Études Sci. 64 (1986), 5–52. [24] B. Randé, Équations fonctionnelles de Mahler et applications aux suites p-régulières, Thèse de doctorat, Université de Bordeaux I, Talence, 1992. [25] A. B. Shidlovskii, Transcendental numbers, De Gruyter Studies in Mathematics 12, Walter de Gruyter & Co., Berlin, 1989. [26] M. Waldschmidt, Diophantine approximation on linear algebraic groups. Transcen- dence properties of the exponential function in several variables, Grundlehren der Mathematischen Wissenschaften 326, Springer-Verlag, Berlin, 2000. [27] O. Zariski and P. Samuel, Commutative algebra II, Graduate Texts in Math. 29 Springer-Verlag, New York-Heidelberg, 1975.

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France Email address: Boris.Adamczewski@math.cnrs.fr

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France Email address: faverjon@math.univ-lyon1.fr
