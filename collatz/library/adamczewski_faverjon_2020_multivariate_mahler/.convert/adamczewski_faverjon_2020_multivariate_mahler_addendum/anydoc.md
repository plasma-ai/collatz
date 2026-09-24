ADDENDUM TO: MAHLER’S METHOD IN SEVERAL VARIABLES AND FINITE AUTOMATA

BORIS ADAMCZEWSKI AND COLIN FAVERJON

The aim of this note is to prove the following extension of one of the main results of [2] concerning the algebraic independence of values of *M*-functions at multiplicatively independent algebraic points. We retain the notations introduced in [2].

Theorem A.1. *Let r ≥* 1 *be an integer and* K *⊆* Q *be a field. For every* *integer i,* 1 *≤ i ≤ r, we let qi≥* 2 *be an integer, fi*(*z*) *∈* K[[*z*]] *be an Mqi-* *function, and αi∈* K*,* 0 *< |αi| <* 1*, be such that fi*(*z*) *is well-defined at* *αi. Let us assume that the numbers α₁,...,αrare pairwise multiplicatively* *independent. Then f₁*(*α₁*)*,f₂*(*α₂*)*,...,fr*(*αr*) *are algebraically independent* *over* Q*, unless one of them belongs to* K*.*

TheoremA.1strengthens part (i) of [2, Theorem 1.1] in which a stronger condition was required: the points *αi*had to be (globally) multiplicatively in- dependent and not just pairwise multiplicatively independent. For instance, assuming that *f₁*(*z*)*,f₂*(*z*) and *f₃*(*z*) are *M*-functions that take transcen- dental values at <u>1</u> 2 *,* <u>1</u> 5 and 10 <u>1</u> respectively, TheoremA.1implies that these three numbers are algebraically independent, while [2, Theorem 1.1] could not apply. We deduce from TheoremA.1the following generalization of [2, Theo- rem 2.3].

Theorem A.2. *Let r ≥* 1 *be an integer. Let b₁,...,brbe pairwise multi-* *plicatively independent positive integers, and, for every i,* 1 *≤ i ≤ r, let xi* *be a real number that is automatic in base bi. Then the numbers x₁,...,xr* *are algebraically independent over* Q*, unless one of them is rational.*

We omit the proof of TheoremA.2as it can be deduced from TheoremA.1, just as [2, Theorem 2.3] can be deduced from [2, Theorem 1.1].

The rest of this note is devoted to the proof of TheoremA.1. As with the proof of [2, Theorem 1.1], it mainly relies on some of the general results concerning Mahler’s method in several variables proved in [2] (e.g., Corol- lary 3.5, Corollary 3.9, and Theorem 5.9). The main novelty is the use of a trick introduced by Loxton and van der Poorten [3] in this framework to deal with values of Mahler functions at certain points with multiplicatively dependent coordinates.

1. Proof of TheoremA.1
In order to prove TheoremA.1, we first need three auxiliary results.

This project has received funding from the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation programme under the Grant Agreement No 648132.

BORIS ADAMCZEWSKI AND COLIN FAVERJON

1.1. Auxiliary results. Our first auxiliary result is a lemma concerning algebraic numbers, on which Loxton and van der Poorten’s trick is based. Lemma A.3. *Let α₁,...,αr∈* Q *be algebraic numbers such that* 0 *< |αi| <* 1 *for every i,*1 *≤ i ≤ r. Then there exist multiplicatively independent algebraic*
*numbers β₁,...,βt∈* Q*,* 0 *< |βj| <* 1*,* 1 *≤ j ≤ t, roots of unity ζ₁,...,ζr,*
*and nonnegative integers µi,j,* 1 *≤ i ≤ r,* 1 *≤ j ≤ t, such that*

Y *t* *µ* *αi*= *ζiβ* *j* *i,j* *, ∀i,* 1 *≤ i ≤ r.* *j*=1

*Proof.* This is [3, Lemma 3] (see also [4, Lemma 3.4.9]). □

Our second auxiliary result is the following result about *M*-functions.

Lemma A.4. *Let q ≥* 2 *be an integer, f*(*z*) *be an Mq-function and ζ be a* *root of unity. Then f*(*ζz*) *is also an Mq-function.*

*Proof.* We first recall that the set of *Mq*-functions is a ring containing Q(*z*) *∩* Q[[*z*]] and that, given any positive integer *ℓ*, a power series is an *Mq*-function *q* *k* if and only if it is an *Mqℓ*-function. Let *k* be such that *ζ₀* := *ζ* has order *q* *ℓ* coprime with *q*. Then there exists a positive integer *ℓ* such that *ζ₀* = *ζ₀*. Since *f* (*z*) is also an *Mqℓ*-function, we deduce that *f* (*ζ₀z*) is an *Mqℓ*-function and hence an *Mq*-function. The same argument applies to any power of *ζ₀*, so that *f* (*ζ₀* *i*

*z*) is an *Mq*-function for every integer *i ≥* 0. Given a positive integer
*q* *jkk*(*j−*1) *j*, substituting *z* with *z* and taking *i* := *q*, we thus deduce that *q* *jkk* *f*((*ζz*)) is an *Mq*-function. Now, substituting *ζz* to *z* in the minimal *q*- Mahler equation satisfied by *f* (*z*), we can write *f* (*ζz*) as a linear combination *q* *jk* over Q(*z*) of the series *f*((*ζz*)), *j ∈{*1*,...,r}*, where *r* is the order of this minimal equation. Since *f* (*ζz*) is a power series, we can ensure that *f* (*ζz*) can in fact be written as a linear combination over Q(*z*) *∩*Q[[*z*]] of some *Mq*- functions. It therefore follows that *f* (*ζz*) is an *Mq*-function, as wanted. □

Our third auxiliary result is about algebraic independence of power series.

Lemma A.5. *Let r and t be two positive integers, µ₁,..., µr∈* N *t* *be vectors* *that are pairwise linearly independent over* Q*, and, for every i,* 1 *≤ i ≤ r, let*
*mibe a positive integer and fi,*1(*z*)*,...,fi,mi*(*z*) *∈* Q[[*z*]]*. Let z* := (*z₁,...,zt*)
*be a vector of indeterminates. Then*

tr*.*deg Q(*z*) (*fi,j*(*z* *µi*

):1 *≤ i ≤ r,* 1 *≤ j ≤ mi*)
X *r* = tr*.*deg Q(*z*) (*fi,j*(*z*):1 *≤ j ≤ mi*)*.* *i*=1 *µ* Q *t µi,j* We recall that *zj*:= *i*=1 *z* *i*. In order to prove LemmaA.5, we first need to establish a simple result about cones in R *t*. We define the convex cone *C* spanned by some vectors *µ₁,..., µr∈* R *t* as the set

*C* := *{a₁µ₁* + *···* + *arµr*: *a₁,...,ar∈* R*≥*0*}.*

A basis of *C* is a minimal set of vectors in R *t* such that the convex cone spanned by these vectors is *C*.

ADDENDUM TO: MAHLER’S METHOD IN SEVERAL VARIABLES

Lemma A.6. *Let µ₁,..., µr∈* N *t* *be pairwise linearly independent over* Q *and C denote the convex cone spanned by µ₁,..., µr. Let us assume that* *{µ₁,..., µs} is a basis of C, for some* 1 *≤ s ≤ r. Then, µ₁ does not belong* *to the convex cone C* *◦* *spanned by µ₂,..., µr. Furthermore, for any λ ∈* N *t*

*and any finite set* Γ *⊂* N *t* *, the intersection*

(*λ* + N*µ₁*) *∩* (Γ + *C* *◦* )

*is finite.*

*Proof.* Let us start with the first part of the proof. We first note that, since the vector *µ₁,..., µr*are pairwise linearly independent over Q, *µ₁* is a nonzero vector. By assumption, for every *i*, *s < i ≤ r*, there exist nonnegative real numbers *λi,j*, 1 *≤ j ≤ s*, such that

X *s* (1.1) *µi*= *λi,jµj.* *j*=1

Let us assume by contradiction that *µ₁* belongs to the convex cone spanned
by *µ₂,..., µr*. Then, there exist nonnegative real numbers *θ₂,...,θr*such
that X *r* (1.2) *µ₁* = *θjµj.* *j*=2

We deduce from (1.1) and (1.2) that

X *s* X *r* X *s*

|= θ µ|+|λ θ|µ|
|---|---|---|---|
|j=2 j r|j i=s+1|i j=1 i,j s|j r|
|i=s+1 r|i i,1|j=2 s|j i=s+1 r|
|i=s+1 i|i,1|i=2 j|i=s+1 i|

*µ₁*

!! X X X = *θ λ µ₁* + *θ* + *θiλi,jµj*

and hence !! X X X 1 *− θ λ µ₁* = *θ* + *θ λi,jµj.*

P *r* On the one hand, if 1 *−* *i*=*s*+1 *θiλi,*1*>* 0, then *µ₁* would belong to the convex cone generated by *µ₂,..., µs*, which would contradict the fact that P *r* *{µ₁,..., µs}* is a basis of *C*. On the other hand, if 1 *−* *i*=*s*+1 *θiλi,*1*<* 0, since *µ₁ ̸*= 0, at least one of the coordinates of P *µ₁* would be negative, which *r* is impossible. Hence 1 *−* *i*=*s*+1 *θjλi,*1= 0 and we deduce that

X *r* (1.3) *θj*+ *θiλi,j*= 0*, ∀j,* 2 *≤ j ≤ s.* *i*=*s*+1 Since all these numbers are nonnegative, we first observe that *θj*= 0, for every *j ∈{*2*,...,s}*. Since *µ₁* is nonzero, we infer from (1.2) the existence of *i₀ > s* such that *θi*0*̸*= 0. Then, we deduce from (1.3) that *λi*0*,j*= 0 for every *j ∈{*2*,...,s}*. Thus, it follows from (1.1) that *µi* 0 = *λi*0*,*1*µ₁*, providing a contradiction with the fact that *µ₁,..., µr*are pairwise linearly independent over Q. This concludes the first part of the proof.

BORIS ADAMCZEWSKI AND COLIN FAVERJON

We now turn to the second part. Let *λ ∈* N *t* and Γ be a finite subset of N *t*. Let *d* := inf*κ∈C◦ |µ₁ − κ|* denote the distance between *µ₁* and *C* *◦*. Since we just proved that *µ₁* does not belong to *C* *◦*, we easily deduce that *d >* 0. Set *B* := max*{|γ|* + *|λ|* : *γ ∈* Γ*}.* Let *k ∈* N be such that *λ* + *kµ₁ ∈* Γ + *C* *◦*. Then

*λ* + *kµ₁* = *γ* + *µ,*

for some *γ ∈* Γ and *µ ∈C* *◦*. Since *µ/k ∈C* *◦*, it follows that

*B |γ − λ| µ* *≥* = *µ₁ − ≥ d* *k k k* and hence *k ≤ B/d*. We deduce that

(*λ* + N*µ₁*) *∩* (Γ + *C* *◦* ) *⊂{λ* + *kµ₁* : 0 *≤ k ≤ B/d}.*

In particular, it is a finite set. □

*Proof of LemmaA.5.* We argue by induction on *r*. When *r* = 1, there is nothing to prove. We now assume that *r ≥* 2 and that the result is proven for *r −* 1. Up to reordering the indices, we can assume that *{µ₁,..., µs}* is a basis of the cone *C* spanned by *µ₁,..., µr*, for some *s ≤ r*. According to our induction hypothesis, we only have to prove that

tr*.*deg Q(*z*) (*fi,j*(*z* *µi*

):1 *≤ i ≤ r,* 1 *≤ j ≤ mi*) = tr*.*deg Q(*z*)
(*f₁,j*(*z*):1 *≤ j ≤ m₁*)

+ tr*.*deg Q(*z*) (*fi,j*(*z* *µi*

):2 *≤ i ≤ r,* 1 *≤ j ≤ mi*)*.*
We are going to prove the following stronger fact: for any *g₁*(*z*)*,...,gm*(*z*) *∈* Q[[*z*]] that are linearly independent over Q(*z*), the power series

*g₁*(*z* *µ*1 )*,...,gm*(*z* *µ*1 ) *∈* Q[[*z*]]

are linearly independent over the ring A := Q[[*z* *µ*2 *,..., z* *µr*]][*z*].

Let *g₁*(*z*)*,...,gm*(*z*) *∈* Q[[*z*]] be linearly independent over Q(*z*) and let us assume by contradiction that the series *g₁*(*z* *µ*1 )*,...,gm*(*z* *µ*1 ) are linearly dependent over A. Then, there exist *h₁*(*z*)*,...,hm*(*z*) *∈* A, not all zero, such that

(1.4) *h₁*(*z*)*g₁*(*z* *µ*1 ) + *···* + *hm*(*z*)*gm*(*z* *µ*1

) = 0*.*
Let *C* *◦* denote the convex cone spanned by *µ₂,..., µr*. By definition of A, there exists a finite set Γ *⊂* N *t* such that the support of each *hi*(*z*) is included in Γ + *C* *◦*. Thus, we can write X *hi*(*z*) = *hi,κz* *κ* *, ∀i,*1 *≤ i ≤ m.* *κ∈*Γ+*C◦* We also set *hi,κ*:= 0 when *κ ∈/* Γ +*C* *◦*. Considering the equivalence relation on N *t* defined by *λ₁ ∼ λ₂* if *λ₁ − λ₂ ∈* Z*µ₁*, we can defined a set Λ *⊂* N *t*

by picking the vector of smallest norm in each equivalence class, so that F N *t*

can be written as the disjoint union *λ∈*Λ (*λ* + N*µ₁*). For every *λ ∈* Λ, set Γ*λ*:= (Γ + *C* *◦* ) *∩* (*λ* + N*µ₁*). It follows from LemmaA.6that all the sets Γ*λ*are finite. Since the sets Γ*λ*, *λ ∈* Λ, form a partition of Γ + *C* *◦*, and

since every element of Γ*λ*can be written *λ* + *nµ₁* for some *n ∈* N, we have a decomposition of the form X *hi*(*z*) = *z* *λ* *ai,λ*(*z* *µ*1 )*, ∀i,*1 *≤ i ≤ m,* *λ∈*Λ P *∞ n* where *ai,λ*(*z*) := *n*=0 *hi,λ*+*nµ* 1

*z*. Since all the sets Γ*λ*are finite, the
*ai,λ*(*z*) are in fact polynomials. Since the sets *λ* + N*µ₁*, *λ ∈* Λ, are disjoint, identifying the powers of *z* that belong to *λ* + N*µ₁* in (1.4) leads to X *m* *ai,λ*(*z*)*gi*(*z*) = 0*, ∀λ ∈* Λ*.* *i*=1 Since the power series *g₁*(*z*)*,...,gm*(*z*) are linearly independent over Q(*z*), we deduce that *ai,λ*(*z*) = 0 for every pair (*i, λ*) *∈ {*1*,...,m}×* Λ. Hence *hi*(*z*) = 0 for all *i ∈{*1*,...,m}*, which provides a contradiction. □

1.2. Existence of a suitable linear Mahler system. The following propo- sition ensures the existence of suitable linear Mahler systems in several vari- ables that will be used to deduce TheoremA.1from the main results of [2]. Proposition A.7. *Let q ≥* 2 *be an integer, α₁,...,αr∈* Q *be pairwise* *multiplicatively independent,* 0 *< |αi| <* 1 *and, for every i,* 1 *≤ i ≤ r,* *fi*(*z*) *∈* Q[[*z*]] *be an Mq-function that is well defined at αi. Then there exist*
*t* *a positive integer t, a positive integer ℓ, a point β ∈* Q*, a matrix T ∈Mt*(N)*,* *some vectors µ₁,..., µr∈* N *t* *, and for every i,* 1 *≤ i ≤ r, roots of unity ζi, a* *positive integer miand some Mq-functions gi,*1(*z*)*,...,gi,mi*(*z*) *∈* Q[[*z*]] *such* *that the following hold.*

(a) *For every i ∈{*1*,...,r}, αi*= *ζiβ*
*µi* *.*

(b) *For every i ∈{*1*,...,r}, fi*(*αi*) = *gi,*1(*β*
*µi* )*.*

(c) *For every i ∈ {*1*,...,r}, gi,*1(*z*)*,...,gi,mi*(*z*) *are related by a q*
*ℓ* *-* *Mahler system and β* *µi* *is regular w.r.t. this system.*

(d) *The functions gi,j*(*z*
*µi*

)*,* 1 *≤ i ≤ r,* 1 *≤ j ≤ miare related by a T -*
*Mahler system, where z* = (*z₁,...,zt*) *is a vector of indeterminates.*

(e) *The pair* (*T, β*) *is admissible and the point β is regular w.r.t. this* *system.*
(f) *The spectral radius of T is equal to q*
*ℓ* *.*

(g) *The vectors µ₁,..., µrare pairwise linearly independent over* Q*.*
*Proof.* We first infer from LemmaA.3the existence of a positive integer *t*, multiplicatively independent algebraic numbers *β₁,...,βt*, 0 *< |βj| <* 1, 1 *≤ j ≤ t*, roots of unity *ζ₁,...,ζr*and nonnegative integers *µi,j*, 1 *≤ i ≤ r*, 1 *≤ j ≤ t*, such that

Y *t* *µ* *αi*= *ζiβ* *j* *i,j* *, ∀i,* 1 *≤ i ≤ r.* *j*=1
Setting *β* := (*β₁,...,βt*) and *µi*:= (*µi,*1*,...,µi,t*), we get that (a) is satisfied.
By LemmaA.4, each *fi*(*ζiz*) is an *Mq*-function. Applying [2, Lemma 11.1] to the functions *fi*(*ζiz*) and the points *ζ* *i−* 1 *αi*= *β* *µi*, we can find, for ev-
ery *i ∈ {*1*,...,r}*, some *Mq*-functions *gi,*1(*z*)*,...,gi,mi*(*z*) related by some

BORIS ADAMCZEWSKI AND COLIN FAVERJON

*q* *ℓ* *i* -Mahler system with respect to which *β* *µi* is a regular point and such that *gi,*1(*β* *µi* ) = *fi*(*αi*), so that (b) holds. Iterating each one of these sys- tems an appropriate number of times if necessary, we can further assume that the integers *ℓi*, 1 *≤ i ≤ r*, are all equal to some common integer, say *ℓ*. Hence (c) is satisfied. Let *A₁*(*z*)*,...,Ar*(*z*) denote the matrices asso- ciated with each of these Mahler systems. Let *z* := (*z₁,...,zt*) be a vec- tor of indeterminates and let *B*(*z*) denote the block-diagonal matrix with blocks *A₁*(*z* *µ*1 )*,...,Ar*(*z* *µr* ). Set *T* := *q* *ℓ* I *t*. By construction, the functions *gi,j*(*z* *µi*

), 1 *≤ i ≤ r*, 1 *≤ j ≤ mi*, are related by the *T*-Mahler system as-
sociated with the matrix *B*(*z*), which proves (d). Since, for every *i*, *β* *µi* is regular w.r.t. the *q* *ℓ* -Mahler system associated with the matrix *Ai*(*z*), the point *β* is regular w.r.t. the *T*-Mahler system with matrix *B*(*z*). Further- more, since the coordinates of *β* are multiplicatively independent and of modulus smaller that 1, it follows from [2, Theorem 5.9] that (*T, β*) is ad- missible, hence (e) is satisfied. Since *T* = *q* *ℓ* I *t*, (f) also holds true. Finally, since the numbers *α₁,...,αr*are pairwise multiplicatively independent, so are the numbers *β* *µ*1 *,..., β* *µr*. Thus, the vectors *µ₁,..., µr*are pairwise linearly independent over Q, which proves (g). □

1.3. Proof of TheoremA.1. We are now ready to prove our main result. We assume that none of the complex numbers *f₁*(*α₁*)*,...,fr*(*αr*) belongs to <u>K</u>, so that it remains to prove that they are algebraically independent over
Q. We first notice that, according to [1, Corollaire 1.8], this assumption implies that the numbers *f₁*(*α₁*)*,...,fr*(*αr*) are all transcendental.
Let us divide the natural numbers 1*,...,r* into *s* classes *I₁,..., Is*, such
that *i* and *j* belong to the same class if and only if *qi*and *qj*are multiplica- tively dependent. Since an *Mq*-function is also an *Mqk*-function for every in- teger *k ≥* 1, we can assume without any loss of generality that *qi*= *qj*:= *ρk* whenever *i* and *j* belong to the same class *Ik*. Set *E* := *{f₁*(*α₁*)*,...,fr*(*αr*)*}* and *Ek*:= *{fi*(*αi*) : *i ∈Ik}*, 1 *≤ k ≤ s*.

For each *k ∈{*1*,...,s}*, we consider the Mahler system given by Propo- sitionA.7when applied with *q* = *ρk*and with the pairs (*fi*(*z*)*,αi*), *i ∈Ik*. Let *βk,* (*µi*)*i∈I* *k* *,Tk, zk,* (*gi,j*(*z*))*i∈I* *k* *,*1*≤j≤mi*and *Bk*(*zk*) denote, respectively, the corresponding algebraic point, vectors of nonnegative integers, transfor- mation, vector of indeterminates, family of *Mρ* *k* -functions and matrix asso- ciated with the corresponding *Tk*-Mahler system. PropositionA.7ensures that each pair (*Tk, βk*) is admissible and that the point *βk*is regular w.r.t. the *Tk*-Mahler system associated with the matrix *Bk*(*zk*). Since the numbers *ρ₁,...,ρs*are pairwise multiplicatively independent, Condition (f) of Propo- sitionA.7further implies that the spectral radii of *T₁,...,Ts*are pairwise multiplicatively independent. Thus, we can apply [2, Corollary 3.9] to these *s* Mahler systems. We deduce that

X *s* (1.5) tr*.*deg Q

(*E*) = tr*.*deg
Q (*Ek*)*.* *k*=1 *µi* Now, let us fix *k ∈{*1*,...,s}* and set *Fk*:= *{gi,j*(*β* *k* ) : *i ∈Ik,* 1 *≤ j ≤ mi}* and *µi* *Fk,i*:= *{*(*gi,j*(*β* *k*

):1 *≤ j ≤ mi}, i ∈Ik.*

Applying [2, Corollary 3.5] to the *Tk*-Mahler system associated with the matrix *Bk*(*zk*), we obtain that *µi* tr*.*deg Q (*Fk*) = tr*.*deg Q(*zk*) (*gi,j*(*z* *k* ) : *i ∈Ik,* 1 *≤ j ≤ mi*)*.*

Since Condition (g) of PropositionA.7ensures that the vectors *µi*, *i ∈Ik*, are pairwise linearly independent over Q, it follows from LemmaA.5that *µi* tr*.*deg Q(*zk*) (*gi,j*(*z* *k* ) : *i ∈Ik,* 1 *≤ j ≤ mi*) X = tr*.*deg Q(*z*) (*gi,j*(*z*):1 *≤ j ≤ mi*)*.* *i∈Ik* For each *i ∈Ik*, we infer from Condition (c) of PropositionA.7that we can apply [2, Corollary 3.5] to the Mahler system connecting *gi,*1(*z*)*,...,gi,mi*(*z*) *µi* at the regular point *β* *k*. We obtain that

tr*.*deg Q(*z*) (*gi,j*(*z*):1 *≤ j ≤ mi*) = tr*.*deg Q (*Fk,i*)*.*

Combining these three identities, we get that X (1.6) tr*.*deg Q (*Fk*) = tr*.*deg Q (*Fk,i*)*.* *i∈Ik* We infer from Condition (b) of PropositionA.7that *fi*(*αi*) *∈Fk,i*, so that *Fk*= *∪i∈I* *k* *Fk,i*and *Ek*= *∪i∈I* *k* *fi*(*αi*). Then, it follows from [2, Lemma 10.3] and (1.6) that X tr*.*deg Q (*Ek*) = tr*.*deg Q (*fi*(*αi*))*.* *i∈Ik* Since *fi*(*αi*) is transcendental for all *i*, we have tr*.*deg Q (*fi*(*αi*)) = 1 and we deduce that tr*.*deg Q (*Ek*) = Card(*Ik*). Then, it follows from (1.5) that

X *s* tr*.*deg Q

(*E*) = Card(*Ik*) = *r.* *k*=1
Hence the numbers *f₁*(*α₁*)*,...,fr*(*αr*) are algebraically independent over Q, just as we wanted. □

References

[1]B. Adamczewski et C. Faverjon, *Méthode de Mahler: relations linéaires, transcen-* *dance et applications aux nombres automatiques*, Proc. London Math. Soc. 115 (2017), 55–90. [2]B. Adamczewski, C. Faverjon, *Mahler’s method in several variables and finite au-* *tomata*, to appear in Ann. of Math. (2024), 66 pp. [3]J. H. Loxton and A. J. van der Poorten, *Algebraic independence properties of the* *Fredholm series*, J. Austral. Math. Soc. 26 (1978), 31–45. [4]Ku. Nishioka, Mahler functions and transcendence, Lecture Notes in Math. 1631, Springer-Verlag, Berlin, 1997.

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France *Email address*: boris.adamczewski@math.cnrs.fr

Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, F-69622 Villeurbanne Cedex, France *Email address*: colin.faverjon@riseup.net
