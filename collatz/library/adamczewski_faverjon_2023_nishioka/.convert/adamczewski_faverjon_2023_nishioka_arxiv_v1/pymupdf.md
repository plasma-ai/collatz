**A** **NEW** **PROOF** **OF** **NISHIOKA’S** **THEOREM** **IN**

**MAHLER’S** **METHOD**


BORIS ADAMCZEWSKI AND COLIN FAVERJON


Abstract. In a recent work [3], the authors established new results
about general linear Mahler systems in several variables from the perspective of transcendental number theory, such as a multivariate extension of Nishioka’s theorem. Working with functions of several variables
and with different Mahler transformations leads to a number of complications, including the need to prove a general vanishing theorem and to
use tools from ergodic Ramsey theory and Diophantine approximation
(e.g., a variant of the p-adic Schmidt subspace theorem). These complications make the proof of the main results proved in [3] rather intricate.
In this article, we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new, elementary,
and self-contained proof of Nishioka’s theorem, as well as of the lifting
theorem more recently obtained by Philippon [22] and the authors [1].
Though the general strategy remains the same as in [3], the proof turns
out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate the understanding of the proof of the main
results obtained in [3].


1. Introduction


Throughout this paper, we let q ≥ 2 denote a fixed integer. An Mqfunction is a power series f (z) ∈ Q[[z]] satisfying a linear equation of the
form

p0(z)f (z) + p1(z)f (z [q] ) + · · · + pm(z)f (z [q][m] ) = 0,
where p0(z), . . ., pm(z) ∈ Q[z] are not all zero. In the study of Mq-functions,
it is often more convenient to consider, instead of linear Mahler equations,
linear systems of functional equations of the form







,








 = A(z)




f1(z)

...
fm(z)












f1(z [q] )

...
fm(z [q] )



(1.1)












where A(z) ∈ GLm(Q(z)) and f1(z), . . ., fm(z) ∈ Q[[z]]. Then, each power
series fi(z) is an Mq-function. We recall that an Mq-function is meromorphic
in the open unit disc of C (see, for instance, [9, Théorème 31]). Furthermore,
it admits the unit circle as a natural boundary, unless it is a rational function

[24, Théorème 4.3]. A point α ∈ C is said to be regular with respect to (1.1)
if the matrix A(α [q][k] ) is both well-defined and invertible for all integers k ≥ 0.

In this framework, the main aim of Mahler’s method is to transfer results
about the absence of algebraic (resp. linear) relations between the functions
f1(z), . . ., fm(z) over Q(z) to the absence of algebraic (resp. linear) relations over Q between their values at non-zero algebraic points lying in the


1


2 BORIS ADAMCZEWSKI AND COLIN FAVERJON


open unit disc (assuming, of course, that these values are well-defined). In
1990, Ku. Nishioka [19] proved the following theorem, which is the analog of
the Siegel-Shidlovskii theorem in the theory of Siegel E-functions (see [25]).
Given a field K, a field extension L of K, and elements a1, . . ., am in L, we
let tr.degK(a1, . . ., am) denote the transcendence degree over K of the field
extension K(a1, . . ., am).


**Theorem** **1.1** (Nishioka’s theorem) **.** Let f1(z), . . ., fm(z) be Mq-functions
related by a q-Mahler system of the form (1.1) and let α ∈ Q, 0 < |α| < 1,
be regular with respect to this system. Then


tr.degQ(f1(α), . . ., fm(α)) = tr.degQ(z)(f1(z), . . ., fm(z)) .


Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method,
but it also suffers from some limitation which prevent it to cover important
applications (see the discussion in Sections 1 and 2 of [1] and also the results
in [2]). For such applications, the following refinement of Nishioka’s theorem,
which we called lifting theorem (or théorème de permanence in French), is
needed.


**Theorem** **1.2** (Lifting theorem) **.** Let f1(z), . . ., fm(z) be Mq-functions related by a q-Mahler system of the form (1.1) and let α ∈ Q, 0 < |α| < 1,
be regular with respect to this system. Then for any homogenous polynomial
P ∈ Q[X1, . . ., Xm] such that


P (f1(α), . . ., fm(α)) = 0,


there exists a polynomial P ∈ Q[z, X1, . . ., Xm], homogeneous in X1, . . ., Xm,
such that


P (z, f1(z), . . ., fm(z)) = 0 and P (α, X1, . . ., Xm) = P (X1, . . ., Xm).


Again, Theorem 1.2 has an analog in the theory of E-functions: the lifting
theorem proved by Beukers [8] using André’s theory of arithmetic Gevrey
series [5, 6]. A slightly weaker version of Theorem 1.2 was first proved by
Philippon [22]. Theorem 1.2 was then deduced in [1] from Philippon’s lifting
theorem. In [1, 22], the lifting theorem is derived from Nishioka’s theorem.
Thanks to the work of André [7], pursued by Naguy and Szamuely [17], we
now have a general approach based on a suitable Galois theory of linear
differential and difference equations that allows one to deduce theorems of
the type of Theorem 1.2 from theorems of the type of Theorem 1.1.

The proof of Nishioka’s theorem deeply relies on tools from commutative
algebra, related to elimination theory, which were introduced and developed
by Nesterenko in the framework of transcendental number theory at the end
of the 1970s (see, for instance, [18]). Recently, Fernandes [11] observed that
Nishioka’s theorem can also be derived from a general algebraic independence
criterion due to Philippon [23]. However, Philippon’s criterion is also based
on the same tools, so that, in the end, both proofs rely on the same argument.
The proof of Nishioka’s theorem has the advantage that it can be quantified
(see, for instance, [19]), leading to algebraic independence measures. Its
main deficiency is that it can hardly be generalised to Mahler systems in
several variables.


A NEW PROOF OF NISHIOKA’S THEOREM 3


In this note, we use the approach recently introduced by the authors [3] to
provide new and more elementary proofs of both Nishioka’s theorem and the
lifting theorem. This approach takes its roots in the original one initiated
by Mahler [16] and developed much later by Kubota [13], Loxton and van
der Poorten [15], and Nishioka [20, 21]. The main improvement comes from
the introduction of the so-called relation matrices whose existence is ensured
by Hilbert Nullstellensatz. In contrast with [1, 22], we first prove the lifting
theorem and then deduce Nishioka’s theorem by using a classical argument,
as in Shidlovskii’s proof of the Siegel-Shidlovskii theorem (see [25] or [10]).
Beyond its elementary aspect, this new approach has the great advantage
of being generalisable within the framework of Mahler’s method in several
variables, as has been done in [3]. We hope that reading first this article
will facilitate the understanding of the proof of the main results in [3]. In
order to avoid the proofs of Theorems 1.1 and 1.2 being buried in tedious
computations, we occasionally just outline the main argument and provide
more detail in the appendix at the end of the paper. There, we also prove
some auxiliary results that can be used to make our proofs of Theorems 1.1
and 1.2 as elementary and self-contained as possible.


2. Lifting the linear relations


We first prove Theorem 1.2 in the particular case of linear relations.


**Theorem** **2.1.** Let f1(z), . . ., fm(z) be Mq-functions related by a q-Mahler
system of the form (1.1), and let α ∈ Q, 0 < |α| < 1, be regular with respect
to this system. Let L ∈ Q[X1, . . ., Xm] be a linear form such that

L(f1(α), . . ., fm(α)) = 0 .


Then, there exists L ∈ Q[z, X1, . . ., Xm], linear in X1, . . ., Xm, such that


L(z, f1(z), . . ., fm(z)) = 0 and L(α, X1, . . ., Xm) = L(X1, . . ., Xm) .


The proof of this theorem is dividing in three subsections. We first establish the existence and properties of some special matrices which can be
associated with a linear Mahler system. We call them the relation matrices.
Then, we construct an auxiliary function and use it to prove a key lemma
about the structure of the linear relations between f1(z), . . ., fm(z). Finally,
we show how this lemma allows us to lift any linear relation over Q between
f1(α), . . ., fm(α) into a linear relation over Q(z) between f1(z), . . ., fm(z).
Throughout this section, we keep the notation of Theorem 2.1.


2.1. **Notation.** Let d be a positive integer and R be a commutative ring.
Given an indeterminate x, we let R[[x]] denote the ring of formal power series
with coefficients in R. If R ⊂ C, we let R{x} denote the ring of convergent
power series with coefficients in R, that is those elements of R[[x]] that are
analytic in some neighborhood of the origin. Given a d-tuple of non-negative
integers k = (k1, . . ., kd), we set |k| := k1 + - · · + kd. If X1, . . ., Xd are
indeterminates, we set X [k] := X1 [k][1] [· · ·][ X] d [k][d][.] [The total] [degree of] [a polynomial]

in R[X1, . . ., Xd] is defined by







:= max{|k| : k ∈ K, ak = 0} .



deg



k∈K

��



akX [k]


4 BORIS ADAMCZEWSKI AND COLIN FAVERJON


Given an m × n matrix M := (mi,j) with coefficients in R and an m × n
matrix µ = (µi,j) with nonnegative integer coefficients, we set



M [µ] :=



1≤i≤m
1≤�j≤n



m [µ] i,j [i,j] [.]



We use the standard Landau notation O. We also use the notation ≫ as
follows. Writing that some property holds true for all integers λ ≫ 1 means
that the corresponding property holds true for all λ large enough; writing
that some property holds true for all integers λ1 ≫ λ2, λ3 means that the
corresponding property holds true for all λ1 that is sufficiently large w.r.t. λ2
and λ3; writing that some property holds true for all integers λ1 ≫ λ2 ≫ λ3
means that the corresponding property holds true for all λ1 that is sufficiently
large w.r.t. λ2, assuming that λ2 is itself sufficiently large w.r.t. λ3.


2.2. **Relation** **matrices.** To shorten the notation, we set

f (z) := (f1(z), . . ., fm(z)) [⊤] .


For every integer k ≥ 0, we set

Ak(z) := A(z)A(z [q] ) · · · A(z [q][k][−][1] ),


so that A0(z) = Im, the identity matrix of size m, A1(z) = A(z), and

(2.1) f (z) = Ak(z)f (z [q][k] ), ∀k ≥ 0 .


Let Y := (yi,j)1≤i,j≤m denote a matrix of indeterminates. Given a field K
and a non-negative integer δ1, we let K[Y ]δ1 denote the set of polynomials of
degree at most δ1 in each indeterminate yi,j. Given two non-negative integers
δ1 and δ2, we let K[Y, z]δ1,δ2 denote the set of polynomials P ∈ K[Y, z] of
degree at most δ1 in every indeterminate yi,j and of degree at most δ2 in z.
The identity theorem and the fact that α is a regular point with respect to
(1.1) ensure that every polynomial P ∈ Q(z)[Y ] is well-defined at the point
(Ak(α), α [q][k] ) for all k ≫ 1. Set

I := {P ∈ Q(z)[Y ] : P (Ak(α), α [q][k] ) = 0, ∀k ≫ 1} .


2.2.1. Estimates for the dimension of certain vector spaces. Let δ1 and δ2
be two non-negative integers. Set I(δ1) := I ∩ Q(z)[Y ]δ1 and I(δ1, δ2) :=
I ∩ Q[Y, z]δ1,δ2. Note that I(δ1, δ2) is a vector subspace of Q[Y, z]δ1,δ2, and
let I [⊥] (δ1, δ2) denote a complement to I(δ1, δ2) in Q[Y, z]δ1,δ2.


**Lemma** **2.2.** Let d(δ1, δ2) denote the dimension of I [⊥] (δ1, δ2) over Q. There
exists a positive integer c1(δ1), that does not depend on δ2, such that


d(δ1, δ2) ∼ c1(δ1)δ2, as δ2 tends to infinity.

Proof. Set h := (δ1 + 1) [m][2] and let ν1, . . ., νh denote an enumeration of the
set of all matrices in Mm(Z≥0) whose entries are at most δ1. Any polynomial
P ∈ Q(z)[Y ]δ1 has a unique decomposition of the form



P (Y, z) :=



h


j=1




pj(z)Y [ν][j],


A NEW PROOF OF NISHIOKA’S THEOREM 5


where pj(z) ∈ Q(z), 1 ≤ j ≤ h. Since, by definition, I(δ1) does not contain
any non-zero elements of Q, it is a strict Q(z)-subspace of Q(z)[Y ]δ1. Thus,
there exist an integer d ≥ 1 and d vectors of polynomials (bi,1(z), . . ., bi,h) ∈
Q[z] [h], 1 ≤ i ≤ d, which are linearly independent over Q(z) and such that
for all p1(z), . . ., ph(z) ∈ Q(z):



h


j=1




bi,j(z)pj(z) = 0 ∀i, 1 ≤ i ≤ d .



(2.2)



h


j=1




pj(z)Y [ν] [j] ∈I(δ1) ⇔



j=1



j=1



Since these polynomials only depend on δ1 (and I), there exists δ [′]



Since these polynomials only depend on δ1 (and I), there exists δ1 [≥] [0][,]

which only depends on δ1 (and I), such that



δ [′]



bi,j(z) =:



1


κ=0




bi,j,κz [κ], bi,j,κ ∈ Q .



κ=0



Let us consider P (Y, z) = j


pj

[�][h]



j=1 [p][j][(][z][)][Y] [ν][j] [∈] [Q][[][Y][, z][]][δ] 1 [,δ] 2 [and] [set]

[h]



pj(z) =:



λ∈Z




pj,λz [λ],



where the numbers pj,λ belong to Q and pj,λ := 0 if λ - δ2 or λ < 0. By
(2.2), P belongs to I(δ1, δ2) if and only if



δ [′]



(2.3)



h


j=1




bi,j,κpj,γ−κ = 0, ∀(γ, i), 0 ≤ γ ≤ δ2 + δ1 [′] [,] [1][ ≤] [i][ ≤] [d .]



j=1



1


κ=0




κ=0



The number of linearly independent equations in (2.3) is equal to the dimension of I [⊥] (δ1, δ2). As δ2 tends to infinity, it is equivalent to the number
of linearly independent equations in (2.3) such that δ [′] [≤] [γ] [≤] [δ][2][.] [When] [γ][,]



of linearly independent equations in (2.3) such that δ1 [≤] [γ] [≤] [δ][2][.] [When] [γ][,]

δ [′] [≤] [γ] [≤] [δ][2][,] [is] [fixed,] [the] [number] [of] [linearly] [independent] [equations] [in] [(][2.3][)]



δ1 [≤] [γ] [≤] [δ][2][,] [is] [fixed,] [the] [number] [of] [linearly] [independent] [equations] [in] [(][2.3][)]

does not depend on γ. Hence there exists a positive integer c(δ1) which does
not depend on δ2 such that

dim I [⊥] (δ1, δ2) ∼ c(δ1)δ2, as δ2 tends to infinity,

as wanted. A more detailed argument is provided in Section A.1. 

**Lemma** **2.3.** For every pair of non-negative integers (δ1, δ2), one has

dim I [⊥] (2δ1, δ2) ≤ 2 [m][2] dim I [⊥] (δ1, δ2) .


Proof. Every P ∈ Q[Y, z]2δ1,δ2 can be decomposed as



(2.4) P (Y, z) =



2 [m][2]


ℓ=1




eℓ(Y ) [δ][1] Pℓ(Y, z),



ℓ=1



where we let e1(Y ), . . ., e2m2 (Y ) denote the 2 [m][2] distinct monomials of degree
at most 1 in each yi,j, and where the polynomials Pℓ(Y, z) all belong to
Q[Y, z]δ1,δ2. If each polynomial Pℓ belongs to I(δ1, δ2) then P ∈I(2δ1, δ2).
Hence, the decomposition (2.4) defines a linear map



m [2]
2
�→ Q[Y, z]2δ1,δ2/I(2δ1, δ2)




Q[Y, z]δ1,δ2/I(δ1, δ2)

- The result



that is surjective. The result follows. 

6 BORIS ADAMCZEWSKI AND COLIN FAVERJON


2.2.2. Nullstellensatz and relation matrices. In this section, we show how
Hilbert’s Nullstellensatz allows us to ensure the existence of a matrix φ,
whose coordinates are all algebraic over Q(z), and which we call a relation
matrix. Such a matrix encodes the linear relations over Q(z) between the
functions f1(z), . . ., fm(z) and is the cornerstone of the proof of Theorem 2.1.


We first prove the following lemma.


**Lemma** **2.4.** The set I is a radical ideal of Q(z)[Y ].


Proof. Checking that I is an ideal of Q(z)[Y ] is not difficult. If P1, P2 ∈I,
then P1 + P2 vanishes at (Ak(α), α [q][k] ) for all k ≫ 1 and hence P1 + P2 ∈I.
Now let P1 ∈I and P2 ∈ Q(z)[Y ]. On the one hand, P1(Ak(α), α [q][k] ) = 0 for
all k ≫ 1 and P2(Y, z) is well-defined at (Ak(α), α [q][k] ) for k ≫ 1. We deduce
that

P1(Ak(α), α [q][k] )P2(Ak(α), α [q][k] ) = 0 ∀k ≫ 1 .
Hence P1P2 ∈I. Let P ∈ Q(z)[Y ] be such that P [r] ∈I for some r. If k is a
non-negative integer such that P (Ak(α), α [q][k] ) [r] = 0, then P (Ak(α), α [q][k] ) = 0.
Hence P ∈I and I is a radical ideal. 
Throughout this article, we let A ⊂ [�] d≥1 [Q][((][z][1][/d][))] [denote] [the] [algebraic]

closure of Q(z) in the field of Puiseux series. By the Newton-Puiseux Theorem, A is algebraically closed.


**Lemma** **2.5.** There exists a matrix φ(z) ∈ GLm(A) such that


P (φ(z), z) = 0,


for all polynomials P ∈I.


Proof. Let us consider the affine algebraic set V associated with the radical
ideal I. That is,


V := {φ(z) ∈Mm(A) : P (φ(z), z) = 0, ∀P ∈I} .


According to the weak form of Hilbert’s Nullstellensatz (see, for instance,

[14, Theorem 1.4, p. 379]), V is non-empty as soon as I is a proper ideal of
Q(z)[Y ]. But the definition of I implies that non-zero constant polynomials
do not belong to I. Hence V is non-empty.

Now, let us assume by contradiction that det φ(z) = 0 for all φ(z) in V.
By Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the
polynomial det Y belongs to the radical of the ideal I. Hence det Y ∈I for
I is radical. Thus, det Ak(α) = 0 for k ≫ 1. This provides a contradiction
since Ak(α) is invertible for all k ≥ 0. We thus deduce that there exists an
invertible matrix φ(z) in V, as wanted. 

**Definition 2.6.** A matrix φ(z) ∈ GLm(A) satisfying the property of Lemma
2.5 is called a relation matrix.


The next lemma plays a central role in the proof of Theorem 2.1.


**Lemma** **2.7.** Let φ(z) ∈ GLm(A) be a relation matrix. Then



P


for all P ∈I and all k ≥ 0.



φ(z)Ak(z), z [q][k] [�]




= 0,


A NEW PROOF OF NISHIOKA’S THEOREM 7


Proof. Let P ∈I, φ(z) ∈ GLm(A) be a relation matrix, and k be a nonnegative integer. Set Q(Y, z) := P (Y Ak(z), z [q][k] ) ∈ Q(z)[Y ]. For every
ℓ ≫ 1, the polynomial Q(Y, α [q][ℓ] ) is well-defined and we have


Q(Aℓ(α), α [q][ℓ] ) = P (Aℓ(α)Ak(α [q][ℓ] ), (α [q][ℓ] ) [q][k] ) = P (Ak+ℓ(α), α [q][k][+][ℓ] ) = 0,


since Aℓ(α)Ak(α [q][ℓ] ) = Ak+ℓ(α). Hence Q ∈I and


P (φ(z)Ak(z), z [q][k] ) = Q(φ(z), z) = 0,


as wanted. 

2.2.3. Analyticity and relation matrices. We address now the question of the
analyticity of relation matrices.


**Lemma** **2.8.** Let φ(z) ∈ GLm(A) be a relation matrix. Then the three
following properties holds for k ≫ 1.

(a) The point α [q][k] belongs to the disc of convergence of each of the func
tions f1(z), . . ., fm(z).
(b) Each coordinate of φ(z) defines an analytic function on some neigh
borhood of α [q][k] .
(c) The matrix φ(α [q][k] ) is invertible.


Proof. Since limk→∞ α [q][k] = 0 and f1(z), . . ., fm(z) are analytic on some
neighborhood of 0, Property (a) holds for k ≫ 1. Recall that an algebraic
function has only finitely many singularities and finitely many zeros. Hence,
for k ≫ 1, α [q][k] is neither a singularity of one of the coordinates of φ(z) nor a
zero of det φ(z). We deduce that Properties (b) and (c) hold for k ≫ 1. 

2.3. **The** **key** **Lemma.** Let



L(X1, . . ., Xm) =:



m


j=1




τjXi ∈ Q[X1, . . ., Xr]



j=1



m

be defined as in Theorem 2.1. Set τ := (τ1, . . ., τm) ∈ Q and X :=

(X1, . . ., Xm) [⊤], so that L(X) = τX. Given a matrix of indeterminates
Y := (yi,j)1≤i,j≤m, we set



be defined as in Theorem 2.1. Set τ := (τ1, . . ., τm) ∈ Q



F (Y, z) :=



i,j




τiyi,jfj(z) = τY f (z) ∈ Q{z}[Y ],



where we recall that f (z) := (f1(z), . . ., fm(z)) [⊤] . Note that F is a linear
form in Y . Evaluating at (Im, α), where Im is the identity matrix of size m,
we obtain that



(2.5) F (Im, α) =



m


i=1




τifi(α) = L(f (α)) = 0 .



Remark 2.9. We have F (Y, z) ∈ Q[Y, f (z)] ⊂ Q{z}[Y ]. Also, F (Y, z) can
be seen as an element of Q[Y ][[z]], as we will sometimes do in what follows.


8 BORIS ADAMCZEWSKI AND COLIN FAVERJON


2.3.1. Iterated relations. For every k ≥ 0, Equality (2.1) implies the following
equality in A[Y ]:


F (Y, z) = τY f (z)

(2.6) = τY Ak(z)f (z [q][k] )

= F (Y Ak(z), z [q][k] ) .


The point α being regular with respect to (1.1), we deduce from (2.5) that

(2.7) F (Ak(α), α [q][k] ) = 0, ∀k ≥ 0 .


2.3.2. The matrices Θk(z). From now on, we fix a relation matrix φ(z) and
a non-negative integer k0 satisfying the properties of Lemma 2.8. Set

(2.8) ξ := α [q][k][0] .


Item (a) in Lemma 2.8 ensures the existence of a positive real number r1 < 1
such that 0 < |ξ| < r1 and such that all the power series f1(z), . . ., fm(z)
have a radius of convergence larger than r1. Then, by Item (b) in the same
lemma, we can choose r2 - 0 satisfying 0 < |ξ| + r2 < r1 and such that the
coefficients of the matrix φ(z) are analytic on the disc D(ξ, r2). For every
k ≥ k0, we set

(2.9) Θk(z) := Ak0(α)φ(α [q][k][0] ) [−][1] φ(z)Ak−k0(z)


so that we have Θk(ξ) = Ak(α), for every k ≥ k0.


Remark 2.10. By Lemma 2.8, the coefficients of Θk0(z) are analytic on the
disc D(ξ, r2). On the other hand, one has

Θk(z) = Θk−1(z)A(z [q][k][−][1][−][k][0] ), ∀k       - k0 .

This implies that, for every k ≥ k0, the coefficients of Θk(z) are analytic on
some neighborhood of ξ, that is on some disc D(ξ, rk) ⊂D(ξ, r2). In what
follows, we will consider the expression F (Θk(z), z [q][k][−][k][0] ). Formally, it is a
polynomial in f1(z [q][k][−][k][0] ), . . ., fm(z [q][k][−][k][0] ) and the coordinates of Θk(z). Note
that it also defines an analytic function on D(ξ, rk) ⊂D(ξ, r2). In addition,
F (Θk0(z), z) is analytic on D(ξ, r2). Indeed, the functions f1(z), . . ., fm(z)
are analytic on D(0, r1) ⊃D(ξ, r2), while our choice of k0 ensures that the
coordinates of Θk0(z) are analytic on D(ξ, r2).


2.3.3. The key lemma. The end of the section is devoted to proof of the
following result.


**Lemma** **2.11.** One has F (Θk0(z), z) = 0.


In what follows, we argue by contradiction, assuming that


(2.10) F (Θk0(z), z) = 0 .


We divide the proof of Lemma 2.11 into the four steps (AF), (UB), (NV),
and (LB), following the classical proof scheme in transcendental number
theory. In Step (AF) we build an auxiliary function by considering some
sort of Padé approximant of type I for the first powers of F (Y, z). In Step
(UB) we compute some upper bound for the absolute value of the evaluation
of our auxiliary function at (Ak(α), α [q][k] ), for large k, by means of analytic


A NEW PROOF OF NISHIOKA’S THEOREM 9


estimates. In Step (NV) we prove that our auxiliary function is non-vanishing
at (Ak(α), α [q][k] ) for infinitely many k. In Step (LB), we provide a lower
bound for the absolute value of the evaluation of our auxiliary function at
(Ak(α), α [q][k] ), for infinitely many k, by using Liouville’s inequality. Finally,
we show that the steps (UB) and (LB) lead to a contradiction.


**Step** **(AF).** Given a formal power series E := λ≥0 [e][λ][(][Y][ )][z][λ] [∈] [Q][[][Y][ ][[][z][]]]

and an integer p > 0, we let



**Step** **(AF).** Given a formal power series E :=

and an integer p > 0, we let

[�]



Ep :=



p−1


λ=0




eλ(Y )z [λ] ∈ Q[Y, z]



λ=0



denote the truncation of E at order p with respect to z. We recall that
I [⊥] (δ1, δ2) is a complement to I(δ1, δ2) in Q[Y, z]δ1,δ2.



**Lemma** **2.12.** Let δ1 ≥ 0 and δ2 ≫ δ1 be two integers. Let p :=



δ1δ2 .
2 [m][2+2]

- such�



Then there exist polynomials Pi ∈I [⊥] (δ1, δ2), 0 ≤ i ≤ δ1, not all zero, such
that the formal power series



E(Y, z) :=



δ1


j=0




Pj(Y, z)F (Y, z) [j] ∈ Q[Y ][[z]]



satisfies Ep(Θk(z), z [q][k][−][k][0] ) = 0 for all k ≥ k0.


Proof. Set


J (δ1, δ2) := {P ∈ Q[z, Y ] : P (Ak0(α)φ(α [q][k][0] ) [−][1] Y, z) ∈I(δ1, δ2)} .


The Q-vector spaces J (δ1, δ2) and I(δ1, δ2) have same dimension. This follows directly from the fact that the map


Q[Y, z]δ1,δ2 → Q[Y, z]δ1,δ2
P (Y, z) �→ P (Ak0(α)φ(α [q][k][0] ) [−][1] Y, z)


is an isomorphism, the matrix Ak0(α)φ(α [q][k][0] ) [−][1] being invertible. Furthermore, we have


(2.11) P (Θk(z), z [q][k][−][k][0] ) = 0, ∀P ∈J (δ1, δ2), ∀k ≥ k0 .


Indeed, if P ∈J (δ1, δ2), then P (Ak0(α)φ(α [q][k][0] ) [−][1] Y, z) ∈I(δ1, δ2), and
Lemma 2.7 implies that


P (Ak0(α)φ(α [q][k][0] ) [−][1] φ(z)Ak(z), z [q][k] ) = 0, ∀k ≥ 0 .


For k ≥ k0, replacing k by k − k0 in the previous equality, we obtain that


P (Ak0(α)φ(α [q][k][0] ) [−][1] φ(z)Ak−k0(z), z [q][k][−][k][0] ) = 0 .


By (2.9), we thus have P (Θk(z), z [q][k][−][k][0] ) = 0.


10 BORIS ADAMCZEWSKI AND COLIN FAVERJON


Let p be as in the lemma and let us consider the three Q-linear maps:



I [⊥] (δ1, δ2)

(P0(Y, z), . . ., P

- 


δ1+1


δ1 (Y




(P0(Y, z), . . ., Pδ1 (Y, z))

Q[Y ]2δ1[[z]]
�
E(Y, z) := j=0 [P][j][(][Y][, z][)][F] [(]


[�][δ][1]



j [δ][1] =0 [P][j][(][Y][, z][)][F] [(][Y][, z][)][j]



Q[Y, z]2δ1,p−1
�

Ep(Y, z)




Ep(Y, z)

Q[Y, z]2δ1,p−1/J (2δ1, p − 1)
�
Ep(Y, z) mod J (2δ1, p − 1)




Note that these maps are well-defined. By Lemma 2.2, the dimension of the
Q-vector space I [⊥] (δ1, δ2) is at least equal to [c][1][(][δ][1][)] δ2, assuming that δ2 is



Q-vector space I (δ1, δ2) is at least equal to [1] 2 [1] δ2, assuming that δ2 is

large enough. It follows that



(2.12) dimQ



I [⊥] (δ1, δ2)
��



δ1+1 [�]
≥ [c][1][(][δ][1][)]

2




(δ1 + 1)δ2 .
2



For every pair of non-negative integers (u, v), set



J (u, v) := Q[Y, z]u,v/J (u, v) .


Since J (δ1, δ2) and I(δ1, δ2) have same dimension, Lemma 2.3 implies that

dimQ J (2δ1, p − 1) ≤ 2 [m][2] dimQ J (δ1, p − 1) .

Now, if δ2 is sufficiently large, Lemma 2.2 ensures that

dimQ J (δ1, p − 1) ≤ 2c1(δ1)p .

On the other hand, the choice of p ensures that

2 [m][2] (2c1(δ1)p) < [c][1][(][δ][1][)] (δ1 + 1)δ2
2

and (2.12) implies that



Q[Y, z]2δ1,p−1/J (2δ1, p − 1) .

- 


dimQ



I [⊥] (δ1, δ2)
��



δ1+1 [�]

   - dimQ




Hence the Q-linear map defined by



(P0(Y, z), . . ., Pδ1 (Y, z)) �→ Ep(Y, z) mod J (2δ1, p − 1)

has a non-trivial kernel. We deduce the existence of polynomials P0, . . ., Pδ1
in I [⊥] (δ1, δ2), not all zero, such that Ep ∈J (2δ1, p - 1). By (2.11), we obtain
that Ep(Θk(z), z [q][k][−][k][0] ) = 0 for all k ≥ k0. This ends the proof. 

Let E ∈ Q[Y ][[z]] be a formal power series satisfying the properties of
Lemma 2.12 and let v0 be the smallest index such that the polynomial Pv0
is non-zero. Then the formal power series



E(Y, z) :=



j≥v0




Pj(Y, z)F (Y, z) [j][−][v][0] ∈ Q[Y ][[z]]


A NEW PROOF OF NISHIOKA’S THEOREM 11


is the auxiliary function that we were looking for. Note that we have

(2.13) E(Y, z)F (Y, z) [v][0] = E(Y, z) .


**Warning.** The function E(Θk(z), z [q][k][−][k][0] ) can be though of as a simultaneous
Padé approximant of type I for the first δ1th powers of F (Θk(z), z [q][k][−][k][0] ).
However, we have to be careful: F (Θk(z), z [q][k][−][k][0] ) it is not necessarily a
power series in z. It is a linear combination of f1(z [q][k][−][k][0] ), . . ., fm(z [q][k][−][k][0] )
whose coefficients are only known to be algebraic over Q(z). We only know
that F (Θk(z), z [q][k][−][k][0] ) is analytic in some neighborhood of the point ξ.


**Step** **(UB).** The aim of this step is to prove that there exists a real number
c2 - 0 such that

(2.14) |E(Ak(α), α [q][k] )| ≤ e [−][c][2][q][k][δ][1][δ][2], ∀k ≫ δ2 ≫ δ1 .


According to Remark 2.10, the functions E(Θk(z), z [q][k][−][k][0] ), F (Θk0(z), z) [v][0],
and E(Θk(z), z [q][k][−][k][0] ) are all analytic on the disc D(ξ, rk). Hence they respectively have power series expansions of the form



(2.15) E(Θk(z), z [q][k][−][k][0] ) =: eλ,k(z − ξ) [λ], eλ,k ∈ C,



E(Θk(z), z [q][k][−][k][0] ) =:



+∞


λ=0




(2.16) F (Θk0(z), z) [v][0] =: aλ(z − ξ) [λ], aλ ∈ C,



F (Θk0(z), z) [v][0] =:



λ=0

+∞


λ=0




(2.17) E(Θk(z), z [q][k][−][k][0] ) =: ǫλ,k(z − ξ) [λ], ǫλ,k ∈ C .



E(Θk(z), z [q][k][−][k][0] ) =:



λ=0

+∞


λ=0




λ=0



We need the following result whose proof is postponed after the end of
the argument for proving our main upper bound (2.14).


**Lemma 2.13.** Let p be defined as in Lemma 2.12. There exists a real number
γ - 0 that does not depend on the integers δ1, δ2, λ, and k, and such that

|ǫλ,k| ≤ e [−][γq][k][p], ∀k ≫ δ2 ≫ δ1, λ .


Using (2.6), we get that

F (Θk(z), z [q][k][−][k][0] ) = F (Θk0(z), z), ∀k ≥ k0 .


By (2.13), we thus have

(2.18) E(Θk(z), z [q][k][−][k][0] )F (Θk0(z), z) [v][0] = E(Θk(z), z [q][k][−][k][0] ),


for all k ≥ k0 and all z ∈D(ξ, rk). We use now our assumption that
F (Θk0(z), z) is non-zero (see (2.10)). There thus exists at least one non-zero
coefficient aλ in (2.16). Let us consider the least integer λ0 such that aλ0 = 0.
Identifying the coefficients of (z − ξ) [λ][0] in the power series expansion of both
sides of (2.18) with the help of (2.15), (2.16), and (2.17), we obtain that


(2.19) e0,kaλ0 = ǫλ0,k, ∀k ≥ k0 .

Since Θk(ξ) = Ak(α) (see (2.9)) and aλ0 depends only on δ1 but not on
k, we infer from Lemma 2.13, Equality (2.19), and the definition of p (see


12 BORIS ADAMCZEWSKI AND COLIN FAVERJON


Lemma 2.12), the existence of a real number c2 - 0 that does not depend
on δ1, δ2, and k, such that



E(Ak(α), αqk ) =


=

��� ���



E(Θk(ξ), ξqk−k0 )


|e0,k|

��� ���



= |e0,k|
= |ǫλ0,k|/|aλ0 |



≤ e [−][c][2][q][k][δ][1][δ][2], ∀k ≫ δ2 ≫ δ1 .


This proves the upper bound (2.14), as wanted.


Now, it remains to prove Lemma 2.13.


Proof of Lemma 2.13. Set


G(Y, z) := E(Y, z) − Ep(Y, z) ∈ Q{z}[Y ],


where p is defined as in Lemma 2.12. By Lemma 2.12, we have

(2.20) G(Θk(z), z [q][k][−][k][0] ) = E(Θk(z), z [q][k][−][k][0] ), ∀k ≥ k0 .



Let ν1, . . ., νs denote an enumeration of all the m × m matrices with coefficients in the set {0, 1, . . ., 2δ1}. There exists a unique decomposition of the
form



G(Y, z) =:



s


i=1




gλ,iz [λ] Y [ν][i],



i=1



∞


λ=p




λ=p



where gλ,i ∈ Q. For every i, 1 ≤ i ≤ s, we define the formal power series



Gi(z) :=



∞


λ=p




gλ,iz [λ] ∈ Q[[z]] .



By definition of F (Y, z), these series belong to Q[z, f (z)]. In particular,
they are analytic on some disc D(0, r) with r - r1 (where r1 is defined
at the beginning of Section 2.3.2). From the Cauchy-Hadamard inequality,
there exists a positive real number γ1(δ1, δ2) such that

(2.21) |gλ,i| ≤ γ1(δ1, δ2)r1 [−][λ], ∀λ ≥ 0 .

For every k ≥ k0, Gi(z [q][k][−][k][0] ) can thus be written as



∞

(2.22) Gi(z [q][k][−][k][0] ) =:

λ=q [k][−][k][0] p

      


gλ,i,kz [λ],



with gλ,i,k ∈ Q. Furthermore, this power series is absolutely convergent on
the disc D(0, r1). Since r1 ≤ 1, we deduce from (2.21) that



(2.23) |gλ,i,k| ≤ γ1(δ1, δ2)r1 [−][λq][k][0][−][k]



1,



1 [−][λq] [0] ≤ γ1(δ1, δ2)r1 [−][λ]



for all λ ≥ 0, i ∈{1, . . ., s}, and k ≥ k0. On the other hand, every function
Gi(z [q][k][−][k][0] ), 1 ≤ i ≤ s, k ≥ k0, is analytic on the disc D(ξ, rk). Thus, we can
write



(2.24) Gi(z [q][k][−][k][0] ) =:



∞


λ=0




hλ,i,k(z − ξ) [λ],


A NEW PROOF OF NISHIOKA’S THEOREM 13


where hλ,i,k ∈ C. Since by assumption D(ξ, rk) ⊂D(0, r1), the two power
series expansions (2.22) and (2.24) match on D(ξ, rk). Using the equality



(2.25) z [γ] = ((z − ξ) + ξ) [γ] =



γ


λ=0




γ

ξ [γ][−][λ] (z − ξ) [λ]

λ

- 


γ
λ




λ=0



and identifying, for every λ ≥ 0, the coefficients of (z - ξ) [λ] in (2.22) and
(2.24), we deduce that



γ

gγ,i,kξ [γ][−][λ] .

λ

- 


(2.26) hλ,i,k =


For γ ≥ λ, one has



γ≥q [k][−][k][0] p

γ�≥λ



(2.27)



γ γ!

=

λ (γ − λ)!λ! [≤] [γ][λ][ .]

- 


Given λ ≥ 0, we have that λ < q [k][−][k][0] p as soon as k is large enough, and
since |ξ| < r1, we infer from (2.23) and (2.26) the existence of a real number
γ2 - 0 that does not depend on δ1, δ2, λ, and k, such that

(2.28) |hλ,i,k| ≤ e [−][γ][2][q][k][p], ∀k ≫ δ1, δ2, λ .


Now, we proceed to bound the absolute value of the coefficients of the
power series expansion in z − ξ of Θk(z) [ν] [i], 1 ≤ i ≤ s. Given a power series
Q(z) ∈ Q{z} and k ≥ 0, we write



Q(z [q][k][−][k][0] ) =:



∞


λ=0




qλ,k(z − ξ) [λ] .



λ=0



For all k large enough, ξ [q][k][−][k][0] belongs to the domain of analyticity of Q(z).
Using again (2.25) and (2.27) we obtain that, for every λ ≥ 0, |qλ,k| = O(1) as
k tends to infinity, where the underlying constant in the O notation depends
both on Q(z) and λ. Fix some λ ≥ 0. Let v ≥ 0 be an integer such that
the coordinates of z [v] A(z) have no poles at 0. The coordinates of z [v] A(z) are
convergent power series at 0, and the points ξ [q][k][−][k][0] belong to their domain
of analyticity for k large enough. Then, the coefficients of (z - ξ) [λ] in the
power series expansion in z − ξ of each of the coordinates of z [vq][k][−][k][0] A(z [q][k][−][k][0] )
belong to O(1) as k tends to infinity. Using (2.25), we write



ξ [−][λ] (z − ξ) [λ]












−1



z [−][vq][k][−][k][0] = ξ [−][vq][k][−][k][0]







1 +



vq [k][−][k][0]


λ=1




vqk−k0

λ




= ξ [−][vq][k][−][k][0] +







ξ [−][vq][k][−][k][0]




λ1+···+λt=λ

 


ξ [−][λ][i]




(z − ξ) [λ]







t


i=1




vqk−k0

λi




λ


t=1




∞


λ=1




=:



∞


λ=0




rλ,k(z − ξ) [λ] .


14 BORIS ADAMCZEWSKI AND COLIN FAVERJON


Using (2.27), we deduce the existence of a real number γ3 - 0 which does
not depend on k and such that |rλ,k| = O(e [γ][3][q][k] ) as k tends to infinity. It
follows that the absolute value of the coefficient of (z - ξ) [λ], in the power
series expansion in z - ξ of each of the coordinates of A(z [q][k][−][k][0] ), belongs
to O(e [γ][3][q][k] ) as k tends to infinity, where the underlying constant in the O
notation depends on λ but not on δ1, δ2, and k.

By Remark 2.10, the monomial Θk(z) [ν] [i] is analytic on D(ξ, rk) for every
i, 1 ≤ i ≤ s, and every k ≥ k0. Thus, we can write



(2.29) Θk(z) [ν] [i] =: θλ,i,k(z − ξ) [λ],



Θk(z) [ν] [i] =:



+∞


λ=0




λ=0



where θλ,i,k ∈ C. Using the recurrence relation



Θk+1(z) = Θk(z)A(z [q][k][−][k][0] ),


we obtain the existence of a real number γ4(λ) > 0 that does not depend on
i, δ1, δ2, and k, such that the absolute value of the coefficient of (z − ξ) [λ] in
each of the coordinates of Θk(z) is at most e [γ][4][(][λ][)][q][k] . Since |νi| ≤ 2m [2] δ1 for
each i, there exists a real number γ5(λ) - 0 that does not depend on i, δ1,
δ2, and k, such that

(2.30) |θλ,i,k| < e [γ][5][(][λ][)][δ][1][q][k], ∀i, 1 ≤ i ≤ s, ∀k ≥ k0 .


From (2.17), (2.20), (2.24), and (2.29), we deduce that



λ=0







θλ,i,k(z − ξ) [λ]



(2.31)



s


i=1




hλ,i,k(z − ξ) [λ]



=



+∞


λ=0




ǫλ,k(z − ξ) [λ] .



i=1



�λ+=0∞

 


λ=0



��λ+=0∞

 


λ=0



Finally, identifying the coefficents of (z − ξ) [λ] in both sides of (2.31), we have



λ


γ=0




ǫλ,k =



s


i=1




hγ,i,kθλ−γ,i,k .



Note that p ≫ δ1 when δ2 ≫ δ1. Inequalities (2.28) and (2.30) imply the
existence of a real number γ6 - 0 that does not depend on δ1, δ2, λ, and k,
and such that

|ǫλ,k| ≤ e [−][γ][6][q][k][p], ∀k ≫ δ2 ≫ δ1, λ .

Setting γ := γ6, this ends the proof. 

**Step** **(NV).** Let us first recall that by (2.7) we have

F (Ak(α), α [q][k] ) = 0, ∀k ≥ 0 .


By construction of our auxiliary function, we deduce that

E(Ak(α), α [q][k] ) = Pv0 (Ak(α), α [q][k] ) .


Furthermore, since this construction ensures that Pv0 ∈I/, there exists an
infinite set of positive integers E such that

Pv0(Ak(α), α [q][k] ) = 0, ∀k ∈E .


Without any loss of generality, we assume that k ≥ k0 for all k ∈E.


A NEW PROOF OF NISHIOKA’S THEOREM 15


**Step** **(LB).** Given an algebraic number β, we let h(β) denote the absolute
logarithmic Weil height of β (see [26, Chapter 3] or Section A.2 for a definition). In order to prove our lower bound, we only need the following basic
properties of the Weil height. The use of the Weil height simplifies some
computations but any other standard notion of height would also do the job.
Given two algebraic numbers β and γ, one has (see [26, Property 3.3]):


h(β + γ) ≤ h(β) + h(γ) + log 2
(2.32) h(βγ) ≤ h(β) + h(γ)

h(β [n] ) = |n|h(β), β = 0, n ∈ Z .


Let P := k∈K [a][k][X] [k] [∈] [Q][[][X][1][, . . ., X][n][]][,] [and] [β][1][, . . ., β][n] [∈] [Q][,] [we] [deduce]

from [26, Lemma 3.7] that
(2.33)

[�]



Let P :=

from [26,
(2.33)

[�]



h(P (β1, . . ., βn)) ≤



n


i=1




log(1 + degXi(P )) +



n


i=1




(degXi P )h(βi) +



k∈K




h(ak) .



i=1



i=1



Given a number field k, we have the fundamental Liouville inequality (see

[26, p. 82]):


(2.34) log |β| ≥−[k : Q]h(β), ∀β = 0 ∈ k .


We are going to use (2.34) to find a lower bound for |E(Ak(α), α [q][k] )|. A
simple computation by induction on k shows that the height of each coordinate of Ak(α) is at most γq [k] for some γ - 0 that does not depend on k (see
Section A.2 for more detail). The polynomial Pv0 (Y, z) has degree at most
δ1 in each indeterminate yi,j and degree at most δ2 in z. Furthermore, its
coefficients are algebraic numbers which only depend on the parameters δ1
and δ2. Using (2.32) and (2.33), we obtain that the height of the algebraic
number Pv0(Ak(α), α [q][k] ) is at most cq [k] δ2 for some constant c that does not
depend on δ1, δ2, and k, assuming that k ≫ δ2 ≥ δ1. Since these algebraic
numbers belong to a fixed number field, Liouville’s inequality ensures the
existence of c3 - 0 that does not depend on δ1, δ2, and k, and such that
(2.35)

|E(Ak(α), α [q][k] )| = |Pv0(Ak(α), α [q][k] )| ≥ e [−][c][3][q][k][δ][2], ∀k ∈E, k ≫ δ2 ≥ δ1 .


We are now ready to end the proof of our key lemma.


Proof of Lemma 2.11. By Inequalities (2.14) and (2.35), we obtain that


e [−][c][3][q][k][δ][2] ≤|E(Ak(α), α [q][k] )| ≤ e [−][c][2][q][k][δ][1][δ][2], ∀k ∈E, k ≫ δ2 ≫ δ1 .


We deduce that

c3 ≥ c2δ1 .

Since c2 and c3 are positive numbers which do not depend on δ1, this provides
a contradiction, as soon as δ1 is large enough. 

2.4. **End** **of** **the** **proof** **of** **Theorem** **2.1.** The coordinates of φ(z) being
algebraic over Q(z), they generate a finite extension of Q(z). Let k ⊂ A
denote this extension and let γ ≥ 1 be the degree of k. We recall that A


16 BORIS ADAMCZEWSKI AND COLIN FAVERJON


is the algebraic closure of Q(z) in the field of Puiseux series. Choosing a
primitive element ϕ(z) in k, we obtain a decomposition of the form



(2.36) φ(z) =:



γ−1


j=0




φj(z)ϕ(z) [j],



where the matrices φj(z), 0 ≤ j ≤ γ - 1, have coefficients in Q(z). Let
d(z) ∈ Q[z] denote a common denominator of the coordinates of the matrices
φj(z). Without any loss of generality, we can assume that in (2.8) the integer
k0 has been chosen large enough so that ϕ(z) is analytic at ξ = α [q][k][0] and
d(α [q][k][0] ) = 0. Let q(z) denote the least common multiple of the denominators
of the coordinates of the matrix A [−] k0 [1][(][z][)][.] [Since] [α] [is] [assumed] [to] [be] [regular]

with respect to the Mahler system (1.1), we have that q(α) = 0.

By Lemma 2.11, we know that F (Θk0(z), z) = 0, and substituting z [q][k][0]

for z, we obtain that F (Θk0(z [q][k][0] ), z [q][k][0] ) = 0. The function F (Y, z) being
linear in Y, we deduce that



Θk0(z [q][k][0] ), z [q][k][0]

    


F



d(z [q][k][0] )q(z)

- d(α [q][k][0] )q(α)



= 0 .



Writing Θk0(z [q][k][0] ) = Θk0(z [q][k][0] )Ak0(z) [−][1] Ak0(z) and using (2.6), we get that







(2.37) F



d(z [q][k][0] )q(z)

- d(α [q][k][0] )q(α)



Θk0(z [q][k][0] )Ak0(z) [−][1], z



= 0 .



Now, let us consider the linear form in X1, . . ., Xn defined by:







Q(z, X) := τ



d(z [q][k][0] )q(z)

- d(α [q][k][0] )q(α)



Θk0(z [q][k][0] )Ak0(z) [−][1]



X .



Thus, the coefficient of each Xi in Q(z, X) belongs to Q[z, ϕ(z [q][k][0] )]. Since
ϕ(z [q][k][0] ) is analytic at α, the coefficients of Q(z, X) are analytic at α. Moreover, since Θk0(α [q][k][0] ) = Θk0(ξ) = Ak0(α), we deduce that


Q(α, X) = τX = L(X) .


Finally, it follows from (2.37) that


Q(z, f (z)) = 0 .


There is only one point left to address: we have lifted the linear relation
between f1(α), . . ., fm(α) into a linear relation between f1(z), . . ., fm(z), but
this relation is over Q[z, ϕ(z [q][k][0] )]. Since the field Q(z, f (z)) is a regular
extension of Q(z) (see [1, Lemme 3.2]), we have that Q(z)(f (z)) and A are
linearly disjoint over Q(z) (see [14, Chapter VIII]). Let δ denote the degree of
ϕ(z [q][k][0] ) over Q(z), so that the functions ϕ(z [q][k][0] ) [j], 0 ≤ j ≤ δ − 1, are linearly
independent over Q(z). Since Q(z)(f (z)) and A are linearly disjoint over
Q(z), these functions remain linearly independent over Q(z)(f (z)). Thus,
splitting the linear form Q as



Q(z, X) =:



δ−1


j=0




Qj(z, X)ϕ(z [q][k][0] ) [j],


A NEW PROOF OF NISHIOKA’S THEOREM 17


where Qj(z, X) ∈ Q[z, X] are linear forms, we deduce that

Qj(z, f (z)) = 0, ∀j, 0 ≤ j ≤ δ − 1 .


Finally, setting



L(z, X) :=



δ−1


j=0




Qj(z, X)ϕ(α [q][k][0] ) [j] ∈ Q[z, X],



we obtain that L(z, f (z)) = 0 and L(α, X) = L(X), as wanted. This ends
the proof of Theorem 2.1. 

3. From linear to algebraic relations


In this section, we end the proof of Theorem 1.2. In order to deduce Theorem 1.2 from Theorem 2.1, the key observation is that, given Mq-functions
f1(z), . . ., fm(z) related by a q-Mahler system, the Mq-functions obtained
by considering all monomials of a given degree in f1(z), . . ., fm(z) are also
related by a q-Mahler system with no additional singularity.

Let us first recall some notation. Let A = (ai,j) and B be matrices with
entries in a given commutative ring, with dimension, respectively, (m, n)
and (p, q). The Kronecker product of A and B is the matrix A ⊗ B, of size
(mp, nq) with block decomposition



.








a1,1B - · · a1,nB
... ... ...
am,1B - · · am,nB



A ⊗ B :=












If d ≥ 1 is an integer, we also let



A [⊗][d] := A ⊗· · · ⊗ A

d times

power of the matrix

    - ��     


,



denote the dth Kronecker power of the matrix A.



Proof of Theorem 1.2. Let d denote the total degree of P and λ1, . . ., λt be
an enumeration of the set {λ ∈ (Z≥0) [m] : |λ| = d}. Then, we have



P =:



t


j=1




pjX [λ][j],



j=1



where pj ∈ Q and X := (X1, . . ., Xm). Set f (z) := (f1(z), . . ., fm(z)) [⊤] . The
coordinates of the vector f (z) [⊗][d] are precisely the monomials of degree d in
f1(z), . . ., fm(z), with some of them appearing several times (for example,
the product f1(z)f2(z) appears twice in f (z) [⊗][2] ). Using [12, Lemma 4.2.10]
or (i) of Lemma A.2 in Section A.3 and a straightforward induction on d, we
obtain that

(3.1) f (z) [⊗][d] = A(z) [⊗][d] f (z [q] ) [⊗][d] .


Since α is a regular point with respect to the system (1.1) the matrix A(z)
is well-defined and invertible at α [q][k] for all integers k ≥ 0. The entries of the
matrix A(z) [⊗][d] being products of the entries of A(z), the matrix A(z) [⊗][d] is
well-defined at α [q][k] for all integers k ≥ 0. Furthermore, since det A(α [q][k] ) = 0
we have det A(α [q][k] ) [⊗][d] = 0 (see [12, Corollary 4.2.11] or (ii) of Lemma A.2 in


18 BORIS ADAMCZEWSKI AND COLIN FAVERJON


Section A.3), for all integers k ≥ 0. Hence α is a regular point with respect
to the system (3.1).

For each j, 1 ≤ j ≤ t, let Ij ⊂{1, . . ., m [d] } denote the set of integers i for
which the ith entry of X [⊗][d] is X [λ][j] . For each j, we pick an integer ij in Ij.
Let Y1, . . ., Ymd be a family of indeterminates and let us consider the linear
form L defined by



L(Y1, . . ., Ymd) :=



t


j=1




pjYij .



j=1



We also let g1, . . ., gmd denote the coordinates of f (z) [⊗][d] . By construction
gi(z) = f (z) [λ][j] when i ∈Ij. Thus,



L(g1(α), . . ., gmd(α)) =



t


j=1




pjgij (α) = P (f1(α), . . ., fm(α)) = 0 .



By Theorem 2.1, there exists L ∈ Q[z, Y1, . . ., Ymd] linear in Y1, . . ., Ymd,
such that


L(z, g1(z), . . ., gmd (z)) = 0 and L(α, Y1, . . ., Ymd) = L(Y1, . . ., Ymd) .



Write L =: i

[�][m] li [d]



i=1 [l][i][(][z][)][Y][i][,] [where] [l][0][(][z][)][, . . ., l] m [d][(][z][)][ ∈] [Q][[][z][]][.] [We] [deduce] [that]



li(α) =



pj if i = ij for some j, 1 ≤ j ≤ t,
0 otherwise .




Now, set


P (z, X1, . . ., Xm) :=


On the one hand, we have


P (z, f1(z), . . ., fm(z)) =


=



t


j=1


m [d]


i=1




li(z)gi(z)







t


j=1




i∈Ij

 [�]



li(z)



i∈Ij







X [λ][j] .








i∈Ij

 [�]



li(z)



i∈Ij







 f (z) [λ][j]



i=1



= L(z, g1(z), . . ., gmd (z)) = 0,



while, on the other hand, we have



i∈Ij







i∈Ij

 [�]



t


j=1




pjX [λ][j] = P (X) .



P (α, X) =



t


j=1




li(α)







 X [λ][j] =



This ends the proof. 


4. Deducing Nishioka’s theorem from the lifting theorem


In this section, we show how to deduce Nishioka’s theorem from the lifting
theorem.


A NEW PROOF OF NISHIOKA’S THEOREM 19


Proof of Theorem 1.1. We first note that the inequality


tr.degQ(f1(α), . . ., fm(α)) ≤ tr.degQ(z)(f1(z), . . ., fm(z))


always holds. Hence we only have to prove that


(4.1) tα := tr.degQ(f1(α), . . ., fm(α)) ≥ tr.degQ(z)(f1(z), . . ., fm(z)) =: tz .


Let d ≥ 0 be an integer. We let ϕα(d) denote the dimension of the Q-vector
space spanned by the monomials of degree at most d in f1(α), . . ., fm(α). We
also let ϕz(d) denote the dimension of the Q(z)-vector space spanned by the
monomials of degree at most d in f1(z), . . ., fm(z). Note that the functions
1, f1(z), . . ., fm(z) are related by the q-Mahler system of size m + 1:









A(z)










 [.]










 [=]



1







1
f1(z [q] )

...
fm(z [q] )



1
f1(z)

...
fm(z)














(4.2)
























Furthermore, the point α remains regular with respect to this new system.
Applying Theorem 1.2 to (4.2), we obtain that


(4.3) ϕα(d) ≥ ϕz(d), ∀d ≥ 0 .


By a result of Hilbert, ϕα(d) and ϕz(d) are polynomials in d of degree respectively equal to tα and tz when d ≫ 1 (see, for instance, the discussion
around the Hilbert-Serre theorem in [27, p. 232]). Thus, there exist two
positive real numbers β and γ such that

ϕα(d) ≤ βd [t][α] and ϕz(d) ≥ γd [t][z], ∀d ≫ 1 .


Using (4.3), we deduce (4.1) as wanted. 

Remark 4.1. In the proof of Theorem 1.1, we do not need the full strength
of Hilbert’s result. Suitable estimates for ϕα(d) and ϕz(d) can be easily
achieved by elementary means (see Section A.4).


Remark 4.2. At the end of our proof of Theorem 1.2, we used the fact
that the field extension Q(z, f1(z), . . ., fm(z)) is a regular extension of Q(z).
We stress that this argument is not needed to deduce Nishioka’s theorem.
Indeed, without using it, we still obtain that every Q-linear relation between
f1(α), . . ., fm(α) can be lifted into a linear relation over the algebraic closure
A of Q(z) between f1(z), . . ., fm(z). Then we could reproduce the previous
argument, just replacing Q(z) by A. We would derive the main result since


tr.degQ(z)(f1(z), . . ., fm(z)) = tr.degA(f1(z), . . ., fm(z)),


A being by definition algebraic over Q(z).


Appendix A. Addendum to the proofs of Theorems 1.1 and 1.2


In Sections A.1 and A.2, we provide more details about some auxiliary
results used in the proof of Theorem 2.1. We also give in Sections A.3 and
A.4 the proof of two elementary auxiliary results that can be used to make the
proof of Theorems 1.1 and 1.2 as elementary and self-contained as possible.


20 BORIS ADAMCZEWSKI AND COLIN FAVERJON


A.1. **Computation** **of** **the** **dimension** **of** I [⊥] (δ1, δ2) **.** We provide here a
more detailed argument for the proof of Lemma 2.2.


Proof of Lemma 2.2. Set h := (δ1 + 1) [m][2] and let ν1, . . ., νh denote an enumeration of the set of all matrices in Mm(Z≥0) whose entries are at most
δ1. Any polynomial P ∈ Q(z)[Y ]δ1 has a unique decomposition of the form



P (Y, z) =:



h


j=1




pj(z)Y [ν][j],



where pj(z) ∈ Q(z), 1 ≤ j ≤ h. Since, by definition, I(δ1) does not contain
any non-zero elements of Q, it is a strict Q(z)-subspace of Q(z)[Y ]δ1. Thus,
there exist an integer d ≥ 1 and d vectors of polynomials (bi,1(z), . . ., bi,h) ∈
Q[z] [h], 1 ≤ i ≤ d, which are linearly independent over Q(z) and such that
for all p1(z), . . ., ph(z) ∈ Q(z):



h

bi,j(z)pj (z) = 0 ∀i, 1 ≤ i ≤ d .

j=1




(A.1)



h


j=1




pj(z)Y [ν][j] ∈I(δ1) ⇔



Since none of the vectors (bi,1(z), . . ., bi,h(z)) is zero, we can choose the
polynomials bi,j(z) so that for every i, 1 ≤ i ≤ d, there exists ji, 1 ≤ ji ≤ h,
such that


(A.2) bi,ji(0) = 0 .


Since these polynomials only depend on δ1 (and I), there exists a nonnegative integer δ1 [′] [,] [which] [only] [depends] [on] [δ][1] [(and] [I][)][,] [such] [that] [they] [can]

be written as



δ [′]



bi,j(z) =:



1


κ=0




bi,j,κz [κ],



κ=0



where the numbers bi,j,κ belong to Q. For every integer κ such that κ > δ [′]



where the numbers bi,j,κ belong to Q. For every integer κ such that κ > δ1 [or]

κ < 0, we also set bi,j,κ := 0. Now, let us consider a polynomial P (Y, z) =
hj=1 [p][j][(][z][)][Y] [ν][j] [∈] [Q][[][Y][, z][]][δ] 1 [,δ] 2 [and] [set]


δ2




pj(z) =:



δ2


λ=0




pj,λz [λ],



λ=0



where the numbers pj,λ belong to Q. We also set pj,λ := 0 if λ > δ2 or λ < 0.
By (A.1), P belongs to I(δ1, δ2) if and only if



δ [′]



(A.3)



h


j=1




1


κ=0




bi,j,κpj,γ−κ = 0, ∀(γ, i), 0 ≤ γ ≤ δ2 + δ1 [′] [,] [1][ ≤] [i][ ≤] [d .]



κ=0



For each δ2 ≥ δ1 [′] [,] [we] [let] [V][ (][δ][1][, δ][2][)] [denote] [the] [Q][-vector] [subspace] [of] [the] [dual]

of Q[Y, z] spanned by the linear forms
(A.4)



pj,λz [λ] Y [ν][j] �→

λ




1


κ=0




δ [′]



h


j=1




Lγ,i :



h


j=1




bi,j,κpj,γ−κ, δ1 [′] [≤] [γ] [≤] [δ][2] [,][ 1][ ≤] [i][ ≤] [d .]



bi,j,κpj,γ−κ, δ [′]



κ=0


A NEW PROOF OF NISHIOKA’S THEOREM 21


Since in (A.3) and (A.4) the parameter γ runs over the same interval up to
a finite set that does not depend on δ2, it follows that

(A.5) dim I [⊥] (δ1, δ2) = dim V (δ1, δ2) + O(1),

as δ2 tends to infinity. For every δ2 ≥ δ1 [′] [,] [we] [set]

c(δ1, δ2) := dim V (δ1, δ2 + 1) − dim V (δ1, δ2) .


Frist claim. We have c(δ1, δ2) ≥ 1 for all δ2 ≥ δ1.


Proof of the first claim. Let us observe that, for every (γ, λ, i, j), we have

(A.6) Lγ,i(z [λ] Y [ν][j] ) = bi,j,γ−λ .

Hence Lγ,i(z [δ][2][+1] Y [ν] [j] ) = 0 for all γ ≤ δ2 and all (i, j), while for every i,
1 ≤ i ≤ d, we infer from (A.6) and (A.2) that Lδ2+1,i(z [δ][2][+1] Y [ν][ji] ) = bi,ji,0 =
bi,ji(0) = 0. We deduce that Lδ2+1,i does not belong to V (δ1, δ2) and hence
c(δ1, δ2) ≥ 1. 

Second claim. The sequence (c(δ1, δ2))δ2≥δ1′ [is] [non-increasing.]


Proof of the second claim. Note that, by definition, c(δ1, δ2) is equal to the
number of linear forms in {Lδ2+1,i : 1 ≤ i ≤ d} which are linearly independent over V (δ1, δ2). Let us assume that some of these linear forms, say
Lδ2+1,i1, . . ., Lδ2+1,it are linearly dependent over V (δ1, δ2), that is



t


k=1




θkLδ2+1,ik ∈ V (δ1, δ2),



k=1



where θ1, . . ., θt are algebraic numbers, not all zero. Then we are going to
show that we also have



(A.7)



t


k=1




θkLδ2+2,ik ∈ V (δ1, δ2 + 1) .



k=1



The second claim follows directly from (A.7).



By assumption, we can write



t


k=1




1 [′] [≤][γ][≤][δ][2]
1≤i≤d



θkLδ2+1,ik =



ηγ,iLγ,i,



δ [′]




[≤][γ][≤]




where the ηγ,i are algebraic numbers. In order to prove (A.7), we show more
precisely that



t


k=1




1 [′] [≤][γ][≤][δ][2]
1≤i≤d



θkLδ2+2,ik =



ηγ,iLγ+1,i



δ [′]




[≤][γ][≤]




or, equivalently, that



t


k=1




1 [′] [≤][γ][≤][δ][2]
1≤i≤d



θkLδ2+2,ik (z [λ] Y [ν][j] ) =



ηγ,iLγ+1,i(z [λ] Y [ν][j] ),



δ [′]




[≤][γ][≤]



22 BORIS ADAMCZEWSKI AND COLIN FAVERJON


for all (λ, j), λ ≥ 0, 1 ≤ j ≤ h. If λ > 0, we have



t

θkLδ2+2,ik (z [λ] Y [ν][j] ) =

k=1



=


=


=


=



t


k=1




k=1

t


k=1




θkbik,j,δ2+2−λ


θkLδ2+1,ik (z [λ][−][1] Y [ν] [j] )



k=1



δ [′]



1 [′] [≤][γ][≤][δ][2]
1≤i≤d



δ [′]



1 [′] [≤][γ][≤][δ][2]
1≤i≤d



ηγ,iLγ,i(z [λ][−][1] Y [ν][j] )


ηγ,ibi,j,γ+1−λ


ηγ,iLγ+1,i(z [λ] Y [ν][j] ) .



δ [′]




[≤][γ][≤]


≤i≤


[≤][γ][≤]


≤i≤


[≤][γ][≤]




1 [′] [≤][γ][≤][δ][2]
1≤i≤d



If λ = 0, we have



t


k=1




ηγ,ibi,j,γ+1 = 0 .



θkbik,j,δ2+2 = 0



k=1



θkLδ2+2,ik (Y [ν][j] ) =


ηγ,iLγ+1,i(Y [ν][j] ) =



t


k=1




and


δ1 [′] [≤][γ][≤]

   


δ [′]




[≤][γ][≤]




1 [′] [≤][γ][≤][δ][2]
1≤i≤d



δ [′]



1 [′] [≤][γ][≤][δ][2]
1≤i≤d



This ends the proof of the second claim. 

End of the proof of Lemma 2.2. It follows from the two claims that the

′
sequence (c(δ1, δ2))δ2≥δ1 [is] [eventually] [constant.] Let c(δ1) ≥ 1 denote its

limit. Then c(δ1) is an integer which does not depend on δ2 and we have


dim V (δ1, δ2) ∼ c(δ1)δ2, as δ2 tends to infinity.


By (A.5), we deduce that


dim I [⊥] (δ1, δ2) ∼ c(δ1)δ2, as δ2 tends to infinity,


as wanted. 

A.2. **Height** **computations.** In Section 2.3, we obtained an upper bound
for the logarithmic Weil height of the algebraic numbers Pv0 (Ak(α), α [q][k] )
during Step (LB). To that end, we claimed that the height of the coordinates
of Ak(α) belong to O(q [k] ) as k tends to infinity. We provide here a proof of
this claim.

We first recall the definition of the (absolute) logarithmic Weil height of
an algebraic number. Let k be a number field. The absolute logarithmic
height of a projective point (α0 : · · · : αn) ∈ Pn(k) is defined by



1
h(α0 : · · · : αn) :=

[k : Q]



ν∈Mk




dν log max{|α0|ν, . . ., |αn|ν},


A NEW PROOF OF NISHIOKA’S THEOREM 23


where ν runs over a complete set Mk of non-equivalent places of k, dν =

[kν : Qp] [1], and where the absolute values | · |ν are normalized so that the
product formula holds:



ν∈Mk




|x| [d] ν [ν] [= 1][,] ∀x = 0 ∈ k .



We also set h(α) := h(1 : α) for all α ∈ k, so that h(0) = 0. We recall that
the height of an algebraic number α does not depend on the choice of the
number field k containing it. Let S be a finite set of places of k containing
the Archimedean ones - that is the places such that ν|Q = ∞. An element
α ∈ k such that |α|ν ≤ 1 for every ν ∈ Mk \ S is called an S-integer. We
recall that S-integers form a ring and that for every S-integer α one has



1
(A.8) h(α) =

[k : Q]



ν∈S




ν∈S



dν log max{1, |α|ν } .



For every k ≥ 0, we set Ak(z) =: (a [(] i,j [k][)]



(a [(1)] i,j [(][z][))][1][≤][i,j][≤][m][.]



i,j [(][z][))][1][≤][i,j][≤][m][,] [so] [that] [A][(][z][)] [=]



**Lemma** **A.1.** Let k denote the number field generated over Q by α and the
coefficients of the rational functions that form the coordinates of A(z). Then
there exists a positive real number γ such that for every integers k, i, and j,
k ≥ 0, 1 ≤ i, j ≤ m, a [(][k][)] [belongs] [to] [k] [and] [h][(][a][(][k][)]

[(][α][)] [(][α][))][ ≤] [γq][k][.]




[(] i,j [k][)][(][α][)] [belongs] [to] [k] [and] [h][(][a][(] i,j [k][)]



i,j [(][α][))][ ≤] [γq][k][.]



Proof. A straightforward induction using the relation

(A.9) Ak+1(z) = Ak(z)A(z [q][k] )



shows that all the coefficients a [(][k][)]



shows that all the coefficients ai,j [(][α][)] [belong] [to] [k][.]

We first assume that A(z) has coefficients in Q[z]. There exists a finite
set of places S of k (containing the Archimedean ones) such that all the
coefficients of all the coordinates of A(z) and α are S-integers. Then, it
follows from (A.9) that all the numbers a [(][k][)][(][α][)] [are also][ S][-integers] [(since the]



follows from (A.9) that all the numbers ai,j [(][α][)] [are also][ S][-integers] [(since the]

latter form a ring). Let ν be an element of S. There exists a positive real
number γ1(ν) ≥ 1 that does not depend on k such that



|a [(1)] i,j [(][α][q][k] [)][|][ν] [≤] [e][γ][1][(][ν][)][q][k][,] ∀k ≥ 0, 1 ≤ i, j ≤ m .



Set γ1 := max{γ1(ν) : ν ∈S}.

Let us prove by induction on k that for all ν ∈S:

(A.10) |a [(] i,j [k][)][(][α][)][|][ν] [≤] [e][γ][2][q][k][,] ∀k ≥ 0, 1 ≤ i, j ≤ m,

where γ2 := γ1 +log m. The result is trivial for k = 0, since A0(z) = Im. Let
us assume that the result holds for some k ≥ 0. We infer from (A.9) that




[(1)] ℓ,j [(][α][q][k] [)][ .]



a [(] i,j [k][+1)] (α) =



m


ℓ=1




a [(][k][)]




[(] i,ℓ [k][)][(][α][)][a][(1)] ℓ,j



1Here we let kν denote the completion of k with respect to ν and ν|Q = p, with the
convention that if ν|Q = ∞ then Qp = R and kν is either R if the place is real or C if the
place is complex.


24 BORIS ADAMCZEWSKI AND COLIN FAVERJON


It follows that



|a [(] i,j [k][+1)] (α)|ν ≤



m


ℓ=1





[(] i,ℓ [k][)][(][α][)][|][ν][ |][a][(1)] ℓ,j



|a [(][k][)]




[(1)] ℓ,j [(][α][q][k] [)][|][ν]



ℓ=1



≤ me [(][γ][1][+][γ][2][)][q][k]



≤ e [γ][2][q][k][+1] .



This proves (A.10). We deduce from (A.8) that



1

h(a [(] i,j [k][)][(][α][))] = [k : Q]


≤ γ3q [k],



ν∈S




dν log max{1, |a [(] i,j [k][)][(][α][)][|][ν] [}]



where γ3 := [kγ:2Q] ν∈S [d][ν] [.] [Taking] [γ] [:=] [γ][3][,] [this] [proves] [the] [lemma] [when]

A(z) has polynomial coefficients.

    


where γ3 := [kγ:2Q]



We prove now the general case where the coordinates of A(z) are rational
functions. Let b(z) ∈ Q[z] denote the least common multiple of the denominators of the coordinates of A(z). Hence the matrix b(z)A(z) has coefficients
in Q[z]. For every k ≥ 0, we set


(A.11) bk(z) := b(z)b(z [q] ) · · · b(z [q][k][−][1] ),


so that b0(z) = 1, b1(z) = b(z), and the matrix bk(z)Ak(z) has coefficients
in Q[z]. It follows from the first part of the proof that the height of the
coordinates of the matrix bk(α)Ak(α) is at most γ4q [k], for some positive real
number γ4 which does not depend on k. Using (2.32) and (2.33), we obtain
that h(b(α [q][k] )) = O(q [k] ) as k tends to infinity. By (2.32), we deduce that
there exists a real number γ5 - 0 such that

h(bk(α)) ≤ γ5q [k], ∀k ≥ 0 .


Finally, (2.32) implies that

h(a [(] i,j [k][)][(][α][))][ ≤] [(][γ][4][ +][ γ][5][)][q][k]


and the lemma holds with γ := γ4 + γ5. 

A.3. **Kronecker product.** For the sake of completeness, we provide a proof
of the basic properties that we used about Kronecker product in Section 3.


**Lemma** **A.2.** The following properties hold.


(i) If A,B, C, and D are matrices such that the products AB and CD

are well-defined, then (AB) ⊗ (CD) = (A ⊗ C)(B ⊗ D).


(ii) If A and B are two square matrices respectively of size m and n, then


det(A ⊗ B) = (det A) [n] (det B) [m] .


In particular, if A is a square matrix of size m and d ≥ 1 is an
integer, then

det A [⊗][d] = (det A) [md] .


A NEW PROOF OF NISHIOKA’S THEOREM 25


Proof. Let us first prove (i). Set A := (ai,j)i,j and B := (bj,k)j,k. Then we
have the block matrix decompositions


A ⊗ C = (ai,jC)i,j, and B ⊗ D = (bj,kD)j,k .

According to this block decomposition, the (i, k)th block of (A ⊗ C)(B ⊗ D)
is

ai,jbj,kCD .

j

     


ai,jbj,kCD .



j



In the mean time, AB = ( [�]

(CD) is precisely j [a][i,j][b][j,k]



In the mean time, AB = ( [�] j [a][i,j][b][j,k][)][i,k][ and thus, the][ (][i, k][)][th block of][ (][AB][)][⊗]

(CD) is precisely j [a][i,j][b][j,k][CD][.]

Now, let us prove (ii). Consider the matrix A ⊗ In. After a suitable
permutation of the [�] rows and the columns, one obtains the matrix In ⊗ A,



(CD) is precisely j [a][i,j][b][j,k][CD][.]

Now, let us prove (ii). Consider the matrix A ⊗ In. After a suitable
permutation of the [�] rows and the columns, one obtains the matrix In ⊗ A,
which is a block diagonal matrix. Hence

det(A ⊗ In) = det(In ⊗ A) = (det A) [n] .

Similarly, det(Im ⊗ B) = (det B) [m] . We infer from (i) that

A ⊗ B = (AIm) ⊗ (InB) = (A ⊗ In)(Im ⊗ B) .

Hence

det(A ⊗ B) = det(In ⊗ A) det(Im ⊗ B) = (det A) [n] (det B) [m]

as wanted. The last property follows now by induction on d. 

A.4. **Hilbert’s** **theorem** **about** **transcendence** **degree.** In Section 3, we
use a result of Hilbert to deduce Theorem 1.1 from Theorem 1.2. Let K
be a field, L be a field extension of K, ξ1, . . ., ξm ∈ L, and ϕ(d) denote the
dimension of the K-vector space formed by the polynomials in ξ1, . . ., ξm of
total degree at most d. Hilbert’s theorem states that ϕ(d) is a polynomial
with degree t := tr.degK(ξ1, . . ., ξm) for all d large enough. As mentionned
in Remark 4.1, we do not need the full strength of Hilbert’s theorem. The
following elementary lemma is indeed sufficient to deduce Theorem 1.1.


**Lemma** **A.3.** We continue with the notation above. There exist two positive
real numbers γ1 and γ2 that does not depend on d and such that

γ1d [t] ≤ ϕ(d) ≤ γ2d [t], ∀d ≥ 1 .


Proof. Suppose first that t = 0. Then, K(ξ1, . . ., ξm) is a finitely generated
extension of K which is algebraic over K. It follows that it has finite degree,
say δ, over K. Then, for any d,


1 ≤ ϕ(d) ≤ δ .


Taking γ1 = 1 and γ2 = δ, this proves the lemma when t = 0. Suppose now
that t ≥ 1. Without any loss of generality, we can assume that ξ1, . . ., ξt are
algebraically independent over K.

We first prove the lower bound. By assumption, all the monomials in

d+t

ξ1, . . ., ξt are linearly independent over K. Since there are t distinct



d+t

ξ1, . . ., ξt are linearly independent over K. Since there are t distinct

monomials in ξ1, . . ., ξt of degree at most d, we obtain that

                              -                              


≥ [d][t]

t!




d+t
t




ϕ(d) ≥



d + t
t




t! [·]



Taking γ1 = (t!) [−][1], we obtain the expected lower bound.


26 BORIS ADAMCZEWSKI AND COLIN FAVERJON


Now, let us prove the upper bound by induction on m ≥ t, the integer t
being fixed. Suppose that m = t, then



≤ (t + 1)d [t] .




ϕ(d) =



d + t
t




We assume now that m > t and that the upper bound holds when considering
m − 1 elements in L. By assumption, ξm is algebraic over K(ξ1, . . ., ξm−1).
We first prove the case where ξm is integer over K[ξ1, . . ., ξm−1]. In that case,
there exist an integer δ ≥ 1 and polynomials P0, . . ., Pδ−1 ∈ K[X1, . . ., Xm−1]
such that



ξm [δ] [=]



δ−1


i=0




Pi(ξ1, . . ., ξm−1)ξm [i] [.]



i=0



Let d0 denote the maximum of the degree of P0, . . ., Pδ−1. Let d ≥ δ, then
any polynomial of degree at most d in ξ1, . . ., ξm can be decomposed as



Q0(ξ1, . . ., ξm−1) + Q1(ξ1, . . ., ξm−1)ξm + · · · + Qδ−1(ξ1, . . ., ξm−1)ξm [δ][−][1],



where Q1, . . ., Qδ−1 are polynomials of degree at most (1 + d0)d. By induction, there exists a positive number γ such that there are at most

γ((1 + d0)d) [t]


linearly independent polynomials in ξ1, . . ., ξm−1 whose degree is at most
(1 + d0)d. Setting γ2 := δγ(1 + d0) [t], we obtain the expected upper bound
when ξm is integer over K[ξ1, . . ., ξm−1].

In the general case, there exists a polynomial p ∈ K[X1, . . ., Xm−1] such
that p(ξ1, . . ., ξm−1)ξm is integer over K[ξ1, . . ., ξm−1]. Let d1 denote the
degree of p. Then the multiplication by p(ξ1, . . ., ξm−1) [d] induces an injection between the vector space of polynomials of degree at most d in
ξ1, . . ., ξm and the vector space of polynomials of degree at most d(d1 + 1)
in ξ1, . . ., ξm−1, p(ξ1, . . ., ξm−1)ξm. The dimension of the latter is at most

γ(d1 + 1) [t] d [t]

for some γ - 0, since p(ξ1, . . ., ξm−1)ξm is integer over K[ξ1, . . ., ξm−1]. Setting γ2 := γ(d1 + 1) [t], we obtain the expected upper bound. 

References


[1] B. Adamczewski et C. Faverjon, Méthode de Mahler: relations linéaires, transcen
dance et applications aux nombres automatiques, Proc. London Math. Soc. **115**
(2017), 55–90.

[2] B. Adamczewski et C. Faverjon, Méthode de Mahler, transcendance et relations

linéaires: aspects effectifs, J. Théor. Nombres Bordeaux **30** (2018), 557–573.

[3] B. Adamczewski and C. Faverjon, Mahler’s method in several variables and finite

automata, preprint 2020, [arXiv:2012.08283](http://arxiv.org/abs/2012.08283) [math.NT], 52 pp.

[4] B. Adamczewski et C. Faverjon, A new proof of Nishioka’s theorem in Mahler’s

method, preprint 2022, arXiv: [math.NT], 27 pp.

[5] Y. André, Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité,

Annals of Math. **151** (2000), 705–740.

[6] Y. André, Séries Gevrey de type arithmétique II. Transcendance sans transcendance,

Annals of Math. **151** (2000), 741–756.

[7] Y. André, Solution algebras of differential equations and quasi-homogeneous varieties:

a new differential Galois correspondence, Ann. Sci. Éc. Norm. Supér. **47** (2014), 449–
467.


A NEW PROOF OF NISHIOKA’S THEOREM 27


[8] F. Beukers, A refined version of the Siegel–Shidlovskii theorem, Annals of Math. **163**

(2006), 369–379.

[9] P. Dumas, Récurrences mahlériennes, suites automatiques, études asymptotiques,

Thèse de doctorat, Université de Bordeaux I, Talence, 1993.

[10] N. I. Fel’dman and Yu. V. Nesterenko, Transcendental numbers. Number theory IV,

Encyclopaedia Math. Sci. **44**, Springer, Berlin, 1998.

[11] G. Fernandes, Méthode de Mahler en caractéristique non nulle: un analogue du
théorème de Ku. Nishioka, Ann. Inst. Fourier (Grenoble) **68** (2018), 2553–2580.

[12] R. A. Horn and C. R. Johnson, Topics in matrix analysis, Cambridge University

Press, Cambridge, 1994.

[13] K. K. Kubota, On the algebraic independence of holomorphic solutions of certain

functional equations and their values, Math. Ann. **227** (1977), 9–50.

[14] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics **211**,

Springer-Verlag, New York, 2002.

[15] J. H. Loxton and A. J. van der Poorten, Arithmetic properties of the solutions of a

class of functional equations, J. reine angew. Math. **330** (1982), 159–172.

[16] K. Mahler, Arithmetische Eigenschaften einer Klasse transzendental-transzendente

Funktionen, Math. Z. **32** (1930), 545–585.

[17] L. Naguy and T. Szamuely, A general theory of André’s solution algebras, Ann. Inst.

Fourier (Grenoble) **70** (2020), 2003–2129.

[18] Yu. V. Nesterenko, Estimate of the orders of the zeroes of functions of a certain class,

and their application in the theory of transcendental numbers (Russian), Izv. Akad.
Nauk SSSR Ser. Mat. **41** (1977), 253–284, 477.

[19] Ku. Nishioka, New approach in Mahler’s method, J. reine angew. Math. **407** (1990),

202–219.

[20] Ku. Nishioka, Algebraic independence by Mahler’s method and S-unit equations, Com
pos. Math. **92** (1994), 87–110.

[21] Ku. Nishioka, Algebraic independence of Mahler functions and their values, Tohoku

Math. J. **48** (1996), 51–70.

[22] P. Philippon, Groupes de Galois et nombres automatiques, J. Lond. Math. Soc. **92**

(2015), 596–614.

[23] P. Philippon, Critères pour l’indépendance algébrique, Publ. Math. Inst. Hautes

Études Sci. **64** (1986), 5–52.

[24] B. Randé, Équations fonctionnelles de Mahler et applications aux suites p-régulières,

Thèse de doctorat, Université de Bordeaux I, Talence, 1992.

[25] A. B. Shidlovskii, Transcendental numbers, De Gruyter Studies in Mathematics **12**,

Walter de Gruyter & Co., Berlin, 1989.

[26] M. Waldschmidt, Diophantine approximation on linear algebraic groups. Transcen
dence properties of the exponential function in several variables, Grundlehren der
Mathematischen Wissenschaften **326**, Springer-Verlag, Berlin, 2000.

[27] O. Zariski and P. Samuel, Commutative algebra II, Graduate Texts in Math. **29**

Springer-Verlag, New York-Heidelberg, 1975.


Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut
Camille Jordan, F-69622 Villeurbanne Cedex, France

Email address: Boris.Adamczewski@math.cnrs.fr


Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut
Camille Jordan, F-69622 Villeurbanne Cedex, France

Email address: faverjon@math.univ-lyon1.fr


