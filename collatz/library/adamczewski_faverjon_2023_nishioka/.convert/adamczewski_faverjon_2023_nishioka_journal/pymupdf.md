# **_Comptes Rendus_**

## **_Mathématique_**

Boris Adamczewski and Colin Faverjon


**A new proof of Nishioka’s theorem in Mahler’s method**


Volume 361 (2023), p. 1011-1028


Published online: 7 September 2023


[https://doi.org/10.5802/crmath.458](https://doi.org/10.5802/crmath.458)


This article is licensed under the
Creative Commons Attribution 4.0 International License.
[http://creativecommons.org/licenses/by/4.0/](http://creativecommons.org/licenses/by/4.0/)


_Les_ Comptes Rendus. Mathématique _sont membres du_

_Centre Mersenne pour l’édition scientifique ouverte_

[www.centre-mersenne.org](https://www.centre-mersenne.org)

e-ISSN : 1778-3569


_Comptes Rendus_
_Mathématique_


**2023**, Vol. 361, p. 1011-1028

```
https://doi.org/10.5802/crmath.458

```

Number theory / _Théorie des nombres_

### A new proof of Nishioka’s theorem in Mahler’s method


**Boris Adamczewski** _[∗]_ **[,]** _**[ a]**_ **and Colin Faverjon** _**[a]**_


_a_ Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille
Jordan, 69622 Villeurbanne Cedex, France


_E-mails:_ [boris.adamczewski@math.cnrs.fr, faverjon@math.univ-lyon1.fr](mailto:boris.adamczewski@math.cnrs.fr)


**Abstract.** In a recent work [3], the authors established new results about general linear Mahler systems in
several variables from the perspective of transcendental number theory, such as a multivariate extension of
Nishioka’s theorem. Working with functions of several variables and with different Mahler transformations
leads to a number of complications, including the need to prove a general vanishing theorem and to use tools
from ergodic Ramsey theory and Diophantine approximation (e.g., a variant of the _p_ -adic Schmidt subspace
theorem). These complications make the proof of the main results proved in [3] rather intricate. In this article,
we describe our new approach in the special case of linear Mahler systems in one variable. This leads to a new,
elementary, and self-contained proof of Nishioka’s theorem, as well as of the lifting theorem more recently
obtained by Philippon [23] and the authors [1]. Though the general strategy remains the same as in [3], the
proof turns out to be greatly simplified. Beyond its own interest, we hope that reading this article will facilitate
the understanding of the proof of the main results obtained in [3].


_Manuscript received 25 October 2022, revised 15 December 2022, accepted 19 December 2022._


**1.** **Introduction**


Throughout this paper, we let _q_ _≥_ 2 denote a fixed integer. An _Mq_ _-function_ is a power series

_f_ ( _z_ ) _∈_ Q _�z�_ satisfying a linear equation of the form

_p_ 0( _z_ ) _f_ ( _z_ ) _+ p_ 1( _z_ ) _f_ ( _z_ _[q]_ ) _+···+ pm_ ( _z_ ) _f_ ( _z_ _[q]_ _[m]_ ) _=_ 0,


where _p_ 0( _z_ ),..., _pm_ ( _z_ ) _∈_ Q[ _z_ ] are not all zero. In the study of _Mq_ -functions, it is often more
convenient to consider, instead of linear Mahler equations, linear systems of functional equations
of the form
   _[q]_ 























_f_ 1( _z_ )

...
_fm_ ( _z_ )



 _= A_ ( _z_ )



_f_ 1( _z_ _[q]_ )

...
_fm_ ( _z_ _[q]_ )



, (1)



where _A_ ( _z_ ) _∈_ GL _m_ (Q( _z_ )) and _f_ 1( _z_ ),..., _fm_ ( _z_ ) _∈_ Q _�z�_ . Then, each power series _fi_ ( _z_ ) is an _Mq_ function. We recall that an _Mq_ -function is meromorphic in the open unit disc of C (see, for


_∗_ Corresponding author.


ISSN (electronic) : 1778-3569 `[https://comptes-rendus.academie-sciences.fr/mathematique/](https://comptes-rendus.academie-sciences.fr/mathematique/)`


1012 Boris Adamczewski and Colin Faverjon


instance, [9, Théorème 31]). Furthermore, it admits the unit circle as a natural boundary, unless
it is a rational function [24, Théorème 4.3]. A point _α ∈_ C is said to be _regular_ with respect to (1) if
the matrix _A_ ( _α_ _[q]_ _[k]_ ) is both well-defined and invertible for all integers _k ≥_ 0.

In this framework, the main aim of Mahler’s method is to transfer results about the absence of
algebraic (resp. linear) relations between the functions _f_ 1( _z_ ),..., _fm_ ( _z_ ) over Q( _z_ ) to the absence
of algebraic (resp. linear) relations over Q between their values at non-zero algebraic points
lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990,
Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel–Shidlovskii
theorem in the theory of Siegel _E_ -functions (see [25]). Given a field K, a field extension L of K,
and elements _a_ 1,..., _am_ in L, we let tr.degK( _a_ 1,..., _am_ ) denote the transcendence degree over K
of the field extension K( _a_ 1,..., _am_ ).


**Theorem 1 (Nishioka’s theorem).** _Let_ _f_ 1( _z_ ),..., _fm_ ( _z_ ) _be Mq_ _-functions related by a Mahler system_
_of the form_ (1) _and let α ∈_ Q _,_ 0 _< |α| <_ 1 _, be regular with respect to this system. Then_


tr.degQ( _f_ 1( _α_ ),..., _fm_ ( _α_ )) _=_ tr.degQ( _z_ )( _f_ 1( _z_ ),..., _fm_ ( _z_ )).


Nishioka’s theorem is undoubtedly a landmark result in Mahler’s method, but it also suffers
from some limitations which prevent it from covering important applications (see the discussion
in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following
refinement of Nishioka’s theorem, which we called _lifting theorem_ (or _théorème de permanence_
in French), is needed.


**Theorem** **2** **(Lifting** **theorem).** _Let_ _f_ 1( _z_ ),..., _fm_ ( _z_ ) _be_ _Mq_ _-functions_ _related_ _by_ _a_ _Mahler_ _system_
_of_ _the_ _form_ (1) _and_ _let_ _α_ _∈_ Q _,_ 0 _<_ _|α|_ _<_ 1 _,_ _be_ _regular_ _with_ _respect_ _to_ _this_ _system._ _Then_ _for_ _any_
_homogenous polynomial P ∈_ Q[ _X_ 1,..., _Xm_ ] _such that_


_P_ ( _f_ 1( _α_ ),..., _fm_ ( _α_ )) _=_ 0,


_there exists a polynomial P ∈_ Q[ _z_, _X_ 1,..., _Xm_ ] _, homogeneous in X_ 1,..., _Xm, such that_


_P_ ( _z_, _f_ 1( _z_ ),..., _fm_ ( _z_ )) _=_ 0 _and P_ ( _α_, _X_ 1,..., _Xm_ ) _= P_ ( _X_ 1,..., _Xm_ ).


Again, Theorem 2 has an analog in the theory of _E_ -functions: the lifting theorem proved by
Beukers [8] using André’s theory of arithmetic Gevrey series [5, 6]. A slightly weaker version of
Theorem 2 was first proved by Philippon [23]. Theorem 2 was then deduced in [1] from Philippon’s
lifting theorem. In [1, 23], the lifting theorem is derived from Nishioka’s theorem. Thanks to the
work of André [7], pursued by Naguy and Szamuely [17], we now have a general approach based
on a suitable Galois theory of linear differential and difference equations that allows one to
deduce theorems of the type of Theorem 2 from theorems of the type of Theorem 1.

The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related
to elimination theory, which were introduced and developed by Nesterenko in the framework
of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently,
Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic
independence criterion due to Philippon [22]. However, Philippon’s criterion is also based on the
same tools, so that, in the end, both proofs rely on the same argument. The proof of Nishioka’s
theorem has the advantage that it can be quantified (see, for instance, [19]), leading to algebraic
independence measures. Its main deficiency is that it can hardly be generalised to Mahler
systems in several variables.

In this note, we use the approach recently introduced by the authors [3] to provide new and
more elementary proofs of both Nishioka’s theorem and the lifting theorem. This approach takes
its roots in the original one initiated by Mahler [16] and developed much later by Kubota [13],
Loxton and van der Poorten [15], and Nishioka [20,21]. The main improvement comes from the


Boris Adamczewski and Colin Faverjon 1013


introduction of the so-called _relation matrices_ whose existence is ensured by Hilbert Nullstellensatz. In contrast with [1, 23], we first prove the lifting theorem and then deduce Nishioka’s theorem by using a classical argument, as in Shidlovskii’s proof of the Siegel–Shidlovskii theorem
(see [10] or [25]). Beyond its elementary aspect, this new approach has the great advantage of being generalisable within the framework of Mahler’s method in several variables, as has been done
in [3]. We hope that reading first this article will facilitate the understanding of the proof of the
main results in [3].


**2.** **Lifting the linear relations**


We first prove Theorem 2 in the particular case of linear relations.


**Theorem 3.** _Let_ _f_ 1( _z_ ),..., _fm_ ( _z_ ) _be Mq_ _-functions related by a Mahler system of the form_ (1) _, and_
_let α ∈_ Q _,_ 0 _< |α| <_ 1 _, be regular with respect to this system. Let L ∈_ Q[ _X_ 1,..., _Xm_ ] _be a linear form_
_such that_

_L_ ( _f_ 1( _α_ ),..., _fm_ ( _α_ )) _=_ 0.

_Then, there exists L ∈_ Q[ _z_, _X_ 1,..., _Xm_ ] _, linear in X_ 1,..., _Xm, such that_


_L_ ( _z_, _f_ 1( _z_ ),..., _fm_ ( _z_ )) _=_ 0 _and_ _L_ ( _α_, _X_ 1,..., _Xm_ ) _= L_ ( _X_ 1,..., _Xm_ ).


The proof of this theorem is divided into three subsections. We first establish the existence
and properties of some special matrices which can be associated with a linear Mahler system. We
call them the _relation matrices_ . Then, we construct an auxiliary function and use it to prove a _key_
_lemma_ about the structure of the linear relations between _f_ 1( _z_ ),..., _fm_ ( _z_ ). Finally, we show how
this lemma allows us to lift any linear relation over Q between _f_ 1( _α_ ),..., _fm_ ( _α_ ) into a linear relation
over Q( _z_ ) between _f_ 1( _z_ ),..., _fm_ ( _z_ ). Throughout this section, we keep the notation of Theorem 3.


2.1. _Notation_


Let _d_ be a positive integer and _R_ be a commutative ring. Given an indeterminate _x_, we let _R�x�_
denote the ring of formal power series with coefficients in _R_ . If _R ⊂_ C, we let _R_ { _x_ } denote the ring
of convergent power series with coefficients in _R_, that is those elements of _R�x�_ that are analytic
in some neighborhood of the origin. Given a _d_ -tuple of non-negative integers _**k**_ _=_ ( _k_ 1,..., _kd_ ), we
set _|_ _**k**_ _|_ : _= k_ 1 _+··· +_ _kd_ . If _X_ 1,..., _Xd_ are indeterminates, we set _**X**_ _**[k]**_ : _= X_ 1 _[k]_ [1] _[···][ X][ k]_ _d_ _[d]_ [. The total degree]

of a polynomial in _R_ [ _X_ 1,..., _Xd_ ] is defined by







deg





 

_**k**_ _∈K_



_a_ _**k X**_ _**[k]**_



: _=_ max{ _|_ _**k**_ _|_ : _**k**_ _∈_ _K_, _a_ _**k**_ _=_ 0}.



Given an _m × n_ matrix _M_ : _=_ ( _mi_, _j_ ) with coefficients in _R_ and an _m × n_ matrix _**µ**_ _=_ ( _µi_, _j_ ) with
nonnegative integer coefficients, we set



_M_ _**[µ]**_ : _=_




 

1 _≤i_ _≤m_
1 _≤_ _j_ _≤n_



_m_



_µi_, _j_
_i_, _j_ [.]



We use the standard Landau notation _O_ . We also use the notation _≫_ as follows. Writing that
some property holds for all integers _λ ≫_ 1 means that the corresponding property holds for all
_λ_ large enough; writing that some property holds for all integers _λ_ 1 _≫_ _λ_ 2, _λ_ 3 means that the
corresponding property holds for all _λ_ 1 that is sufficiently large with respect to _λ_ 2 and _λ_ 3; writing
that some property holds for all integers _λ_ 1 _≫_ _λ_ 2 _≫_ _λ_ 3 means that the corresponding property
holds for all _λ_ 1 that is sufficiently large with respect to _λ_ 2, assuming that _λ_ 2 is itself sufficiently
large with respect to _λ_ 3.


1014 Boris Adamczewski and Colin Faverjon


2.2. _Relation matrices_


To shorten the notation, we set

_**f**_ ( _z_ ) : _=_ ( _f_ 1( _z_ ),..., _fm_ ( _z_ )) _[⊤]_ .


For every integer _k ≥_ 0, we set

_Ak_ ( _z_ ) : _= A_ ( _z_ ) _A_ ( _z_ _[q]_ ) _··· A_ ( _z_ _[q]_ _[k][−]_ [1] ),


so that _A_ 0( _z_ ) _=_ I _m_, the identity matrix of size _m_, _A_ 1( _z_ ) _= A_ ( _z_ ), and

_**f**_ ( _z_ ) _= Ak_ ( _z_ ) _**f**_ ( _z_ _[q]_ _[k]_ ), _∀_ _k ≥_ 0. (2)


Let _**Y**_ : _=_ ( _yi_, _j_ )1 _≤i_, _j_ _≤m_ denote a matrix of indeterminates. Given a field K and a non-negative
integer _δ_ 1, we let K[ _**Y**_ ] _δ_ 1 denote the set of polynomials of degree at most _δ_ 1 in each indeterminate
_yi_, _j_ . Given two non-negative integers _δ_ 1 and _δ_ 2, we let K[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 denote the set of polynomials
_P_ _∈_ K[ _**Y**_, _z_ ] of degree at most _δ_ 1 in every indeterminate _yi_, _j_ and of degree at most _δ_ 2 in _z_ . The
identity theorem and the fact that _α_ is a regular point with respect to (1) ensure that every
polynomial _P ∈_ Q( _z_ )[ _**Y**_ ] is well-defined at the point ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) for all _k ≫_ 1. Set



_I_ : _=_




- _P ∈_ Q( _z_ )[ _**Y**_ ] : _P_ ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _=_ 0, _∀_ _k ≫_ 1




- .



2.2.1. _Estimates for the dimension of certain vector spaces_


Let _δ_ 1 and _δ_ 2 be two non-negative integers. Set _I_ ( _δ_ 1) : _=_ _I_ _∩_ Q( _z_ )[ _**Y**_ ] _δ_ 1 and _I_ ( _δ_ 1, _δ_ 2) : _=_
_I ∩_ Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 . Note that _I_ ( _δ_ 1, _δ_ 2) is a vector subspace of the finite dimensional Q-vector space
Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2, and let _I_ _[⊥]_ ( _δ_ 1, _δ_ 2) denote a complement to _I_ ( _δ_ 1, _δ_ 2) in Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 .


**Lemma 4.** _There exists a positive integer c_ 1( _δ_ 1) _, that does not depend on δ_ 2 _, such that_

dimQ _I_ _[⊥]_ ( _δ_ 1, _δ_ 2) _∼_ _c_ 1( _δ_ 1) _δ_ 2, _as δ_ 2 _tends to infinity._

**Proof.** Set _h_ : _=_ ( _δ_ 1 _+_ 1) _[m]_ [2] and let _**ν**_ 1,..., _**ν**_ _h_ denote an enumeration of the set of all matrices in
_Mm_ (Z _≥_ 0) whose entries are at most _δ_ 1. Any polynomial _P_ _∈_ Q( _z_ )[ _**Y**_ ] _δ_ 1 has a unique decomposition of the form



_P_ ( _**Y**_, _z_ ) : _=_



_h_

- _p j_ ( _z_ ) _**Y**_ _**[ν]**_ _[j]_,

_j_ _=_ 1



where _p j_ ( _z_ ) _∈_ Q( _z_ ), 1 _≤_ _j_ _≤_ _h_ . Since, by definition, _I_ ( _δ_ 1) does not contain any non-zero elements
of Q, it is a strict Q( _z_ )-subspace of Q( _z_ )[ _**Y**_ ] _δ_ 1 . Thus, there exist an integer _d_ _≥_ 1 and _d_ vectors
of polynomials ( _bi_,1( _z_ ),..., _bi_, _h_ ) _∈_ Q[ _z_ ] _[h]_, 1 _≤_ _i_ _≤_ _d_, which are linearly independent over Q( _z_ ) and
such that for all _p_ 1( _z_ ),..., _ph_ ( _z_ ) _∈_ Q( _z_ ):



_h_



_j_ _=_ 1



_h_



_j_ _=_ 1



_p j_ ( _z_ ) _**Y**_ _**[ν]**_ _[j]_ _∈_ _I_ ( _δ_ 1) _⇐⇒_



_bi_, _j_ ( _z_ ) _p j_ ( _z_ ) _=_ 0 _∀_ _i_, 1 _≤_ _i_ _≤_ _d_ . (3)



Since these polynomials only depend on _δ_ 1 (and _I_ ), there exists _δ_ _[′]_ 1 _[≥]_ [0, which only depends on]

_δ_ 1 (and _I_ ), such that



_δ_ _[′]_



_bi_, _j_, _κz_ _[κ]_, _bi_, _j_, _κ ∈_ Q .



_bi_, _j_ ( _z_ ) _=_ :



_δ_ _[′]_ 1




_κ=_ 0

Let us consider _P_ ( _**Y**_, _z_ ) : _=_ [�] _[h]_ _j_ _=_ 1 _[p][ j]_ [ (] _[z]_ [)] _**[Y][ ν]**_ _[j]_ _[∈]_ [Q][[] _**[Y]**_ [,] _[z]_ []] _[δ]_ [1][,] _[δ]_ [2] [and set]






_λ∈_ Z



_p j_ ( _z_ ) _=_ :



_p j_, _λz_ _[λ]_,


Boris Adamczewski and Colin Faverjon 1015


where the numbers _p j_, _λ_ belong to Q and _p j_, _λ =_ 0 if _λ > δ_ 2 or _λ <_ 0. By (3), _P_ belongs to _I_ ( _δ_ 1, _δ_ 2)
if and only if



_h_ _δ_ _[′]_ 1

- 

_j_ _=_ 1 _κ=_ 0



_bi_, _j_, _κp j_, _γ−κ =_ 0, _∀_ ( _γ_, _i_ ), 0 _≤_ _γ ≤_ _δ_ 2 _+_ _δ_ _[′]_ 1 [, 1] _[ ≤]_ _[i]_ _[≤]_ _[d]_ [ .] (4)



The number of linearly independent equations in (4) is equal to the dimension of _I_ _[⊥]_ ( _δ_ 1, _δ_ 2). As
_δ_ 2 tends to infinity, it is equivalent to the number of linearly independent equations in (4) such
that _δ_ _[′]_ _[≤]_ _[γ][ ≤]_ _[δ]_ [2][.] [When] _[γ]_ [,] _[δ][′]_ _[≤]_ _[γ][ ≤]_ _[δ]_ [2][,] [is] [fixed,] [the] [number] [of] [linearly] [independent] [equations]



that _δ_ _[′]_ 1 _[≤]_ _[γ][ ≤]_ _[δ]_ [2][.] [When] _[γ]_ [,] _[δ][′]_ 1 _[≤]_ _[γ][ ≤]_ _[δ]_ [2][,] [is] [fixed,] [the] [number] [of] [linearly] [independent] [equations]

in (4) does not depend on _γ_ . Hence there exists a positive integer _c_ ( _δ_ 1) which does not depend
on _δ_ 2 such that



dimQ _I_ _[⊥]_ ( _δ_ 1, _δ_ 2) _∼_ _c_ ( _δ_ 1) _δ_ 2, as _δ_ 2 tends to infinity.



Note that a more detailed argument can also be found in [4, Section A.1]. 

**Lemma 5.** _For every pair of non-negative integers_ ( _δ_ 1, _δ_ 2) _, one has_

dimQ _I_ _[⊥]_ (2 _δ_ 1, _δ_ 2) _≤_ 2 _[m]_ [2] dimQ _I_ _[⊥]_ ( _δ_ 1, _δ_ 2).


**Proof.** Every _P ∈_ Q[ _**Y**_, _z_ ]2 _δ_ 1, _δ_ 2 can be decomposed as



_P_ ( _**Y**_, _z_ ) _=_



2 _[m]_ [2]



_ℓ=_ 1



_eℓ_ ( _**Y**_ ) _[δ]_ [1] _Pℓ_ ( _**Y**_, _z_ ), (5)



where we let _e_ 1( _**Y**_ ),..., _e_ 2 _m_ 2 ( _**Y**_ ) denote the 2 _[m]_ [2] distinct monomials of degree at most 1 in each
_yi_, _j_, and where the polynomials _Pℓ_ ( _**Y**_, _z_ ) all belong to Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 . If each polynomial _Pℓ_ belongs
to _I_ ( _δ_ 1, _δ_ 2) then _P ∈_ _I_ (2 _δ_ 1, _δ_ 2). Hence, the decomposition (5) defines a linear map



_m_ [2]

- �2
Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 / _I_ ( _δ_ 1, _δ_ 2) _�−→_ Q[ _**Y**_, _z_ ]2 _δ_ 1, _δ_ 2 / _I_ (2 _δ_ 1, _δ_ 2)



that is surjective. The result follows. 

2.2.2. _Nullstellensatz and relation matrices_


In this section, we show how Hilbert’s Nullstellensatz allows us to ensure the existence of a
matrix _**φ**_, whose entries are all algebraic over Q( _z_ ), and which we call a _relation matrix_ . Such a
matrix encodes the linear relations over Q( _z_ ) between the functions _f_ 1( _z_ ),..., _fm_ ( _z_ ) and is the
cornerstone of the proof of Theorem 3.

We first prove the following lemma.


**Lemma 6.** _The set I_ _is a radical ideal of_ Q( _z_ )[ _**Y**_ ] _._


**Proof.** Checking that _I_ is an ideal of Q( _z_ )[ _**Y**_ ] is not difficult. If _P_ 1, _P_ 2 _∈_ _I_, then _P_ 1 _+_ _P_ 2 vanishes
at ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) for all _k ≫_ 1 and hence _P_ 1 _+_ _P_ 2 _∈_ _I_ . Now let _P_ 1 _∈_ _I_ and _P_ 2 _∈_ Q( _z_ )[ _**Y**_ ]. On the one
hand, _P_ 1( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _=_ 0 for all _k_ _≫_ 1 and _P_ 2( _**Y**_, _z_ ) is well-defined at ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) for _k_ _≫_ 1. We
deduce that

_P_ 1( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _P_ 2( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _=_ 0 _∀_ _k ≫_ 1.

Hence _P_ 1 _P_ 2 _∈_ _I_ . Let _P_ _∈_ Q( _z_ )[ _**Y**_ ] be such that _P_ _[r]_ _∈_ _I_ for some _r_ . If _k_ is a non-negative integer
such that _P_ ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _[r]_ _=_ 0, then _P_ ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _=_ 0. Hence _P ∈_ _I_ and _I_ is a radical ideal. 

Throughout this article, we let A _⊂_ [�] _d_ _≥_ 1 [Q][((] _[z]_ [1/] _[d]_ [)) denote the algebraic closure of][ Q][(] _[z]_ [) in the]

field of Puiseux series. By the Newton–Puiseux Theorem, A is algebraically closed.


**Lemma 7.** _There exists a matrix_ _**φ**_ ( _z_ ) _∈_ GL _m_ (A) _such that_


_P_ ( _**φ**_ ( _z_ ), _z_ ) _=_ 0,


_for all polynomials P ∈_ _I ._


1016 Boris Adamczewski and Colin Faverjon


**Proof.** Let us consider the affine algebraic set _V_ associated with the radical ideal _I_ . That is,


_V_ : _=_ { _**φ**_ ( _z_ ) _∈_ _Mm_ (A) : _P_ ( _**φ**_ ( _z_ ), _z_ ) _=_ 0, _∀_ _P ∈_ _I_ }.


According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4,
p. 379]), _V_ is non-empty as soon as _I_ is a proper ideal of Q( _z_ )[ _**Y**_ ]. But the definition of _I_ implies
that non-zero constant polynomials do not belong to _I_ . Hence _V_ is non-empty.

Now, let us assume by contradiction that det _**φ**_ ( _z_ ) _=_ 0 for all _**φ**_ ( _z_ ) in _V_ . By Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.5, p. 380]), the polynomial det _**Y**_ belongs to the radical
of the ideal _I_ . Hence det _**Y**_ _∈_ _I_ for _I_ is radical. Thus, det _Ak_ ( _α_ ) _=_ 0 for _k_ _≫_ 1. This provides a
contradiction since _Ak_ ( _α_ ) is invertible for all _k ≥_ 0. We thus deduce that there exists an invertible
matrix _**φ**_ ( _z_ ) in _V_, as wanted. 

**Definition** **8.** _A_ _matrix_ _**φ**_ ( _z_ ) _∈_ GL _m_ (A) _satisfying_ _the_ _property_ _of_ _Lemma_ _7_ _is_ _called_ _a_ relation
matrix _._


The next lemma plays a central role in the proof of Theorem 3.


**Lemma 9.** _Let_ _**φ**_ ( _z_ ) _∈_ GL _m_ (A) _be a relation matrix. Then_



_P_




_**φ**_ ( _z_ ) _Ak_ ( _z_ ), _z_ _[q]_ _[k]_ [ �]



_=_ 0,



_for all P ∈_ _I_ _and all k ≥_ 0 _._


**Proof.** Let _P_ _∈_ _I_, _**φ**_ ( _z_ ) _∈_ GL _m_ (A) be a relation matrix, and _k_ be a non-negative integer. Set
_Q_ ( _**Y**_, _z_ ) : _= P_ ( _**Y**_ _Ak_ ( _z_ ), _z_ _[q]_ _[k]_ ) _∈_ Q( _z_ )[ _**Y**_ ]. For every _ℓ_ _≫_ 1, the polynomial _Q_ ( _**Y**_, _α_ _[q]_ _[ℓ]_ ) is well-defined
and we have

_Q_ ( _Aℓ_ ( _α_ ), _α_ _[q]_ _[ℓ]_ ) _= P_ ( _Aℓ_ ( _α_ ) _Ak_ ( _α_ _[q]_ _[ℓ]_ ),( _α_ _[q]_ _[ℓ]_ ) _[q]_ _[k]_ ) _= P_ ( _Ak+ℓ_ ( _α_ ), _α_ _[q]_ _[k][+][ℓ]_ ) _=_ 0,

since _Aℓ_ ( _α_ ) _Ak_ ( _α_ _[q]_ _[ℓ]_ ) _= Ak+ℓ_ ( _α_ ). Hence _Q ∈_ _I_ and

_P_ ( _**φ**_ ( _z_ ) _Ak_ ( _z_ ), _z_ _[q]_ _[k]_ ) _= Q_ ( _**φ**_ ( _z_ ), _z_ ) _=_ 0,


as wanted. 

2.2.3. _Analyticity and relation matrices_


We address now the question of the analyticity of relation matrices.


**Lemma 10.** _Let_ _**φ**_ ( _z_ ) _∈_ GL _m_ (A) _be a relation matrix. Then the three following properties holds for_
_k ≫_ 1 _._



(a) _The point α_ _[q]_ _[k]_ _belongs to the disc of convergence of each of the functions_ _f_ 1( _z_ ),..., _fm_ ( _z_ ) _._
(b) _Each entry of_ _**φ**_ ( _z_ ) _defines an analytic function on some neighborhood of α_ _[q]_ _[k]_ _._



(c) _The matrix_ _**φ**_ ( _α_ _[q]_ _[k]_ ) _is invertible._



**Proof.** Since lim _k→∞_ _α_ _[q]_ _[k]_ _=_ 0 and _f_ 1( _z_ ),..., _fm_ ( _z_ ) are analytic on some neighborhood of 0, Property (a) holds for _k ≫_ 1. Recall that an algebraic function has only finitely many singularities and
finitely many zeros. Hence, for _k ≫_ 1, _α_ _[q]_ _[k]_ is neither a singularity of one of the entries of _**φ**_ ( _z_ ) nor
a zero of det _**φ**_ ( _z_ ). We deduce that Properties (b) and (c) hold for _k ≫_ 1. 

2.3. _The key Lemma_



Let



_L_ ( _X_ 1,..., _Xm_ ) _=_ :



_m_



_j_ _=_ 1



_τ_ _j Xi_ _∈_ Q[ _X_ 1,..., _Xr_ ]


Boris Adamczewski and Colin Faverjon 1017


be defined as in Theorem 3. Set _**τ**_ : _=_ ( _τ_ 1,..., _τm_ ) _∈_ Q _[m]_ and _**X**_ : _=_ ( _X_ 1,..., _Xm_ ) _[⊤]_, so that _L_ ( _**X**_ ) _=_ _**τX**_ .
Given a matrix of indeterminates _**Y**_ : _=_ ( _yi_, _j_ )1 _≤i_, _j_ _≤m_, we set



_F_ ( _**Y**_, _z_ ) : _=_






_i_, _j_



_τi yi_, _j f j_ ( _z_ ) _=_ _**τY**_ _**f**_ ( _z_ ) _∈_ Q{ _z_ }[ _**Y**_ ],



where we recall that _**f**_ ( _z_ ) : _=_ ( _f_ 1( _z_ ),..., _fm_ ( _z_ )) _[⊤]_ . Note that _F_ is a linear form in _**Y**_ . Evaluating at
(I _m_, _α_ ), where I _m_ is the identity matrix of size _m_, we obtain that



_F_ (I _m_, _α_ ) _=_



_m_



_i_ _=_ 1



_τi fi_ ( _α_ ) _= L_ ( _**f**_ ( _α_ )) _=_ 0. (6)



**Remark 11.** We have _F_ ( _**Y**_, _z_ ) _∈_ Q[ _**Y**_, _**f**_ ( _z_ )] _⊂_ Q{ _z_ }[ _**Y**_ ]. Also, _F_ ( _**Y**_, _z_ ) can be seen as an element of
Q[ _**Y**_ ] _�z�_, as we will sometimes do in what follows.


2.3.1. _Iterated relations_


For every _k ≥_ 0, Equality (2) implies the following equality in A[ _**Y**_ ]:


_F_ ( _**Y**_, _z_ ) _=_ _**τY**_ _**f**_ ( _z_ )

_=_ _**τY**_ _Ak_ ( _z_ ) _**f**_ ( _z_ _[q]_ _[k]_ ) (7)

_= F_ ( _**Y**_ _Ak_ ( _z_ ), _z_ _[q]_ _[k]_ ).


The point _α_ being regular with respect to (1), we deduce from (6) that


_F_ ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _=_ 0, _∀_ _k ≥_ 0. (8)


2.3.2. _The matrices_ **Θ** _k_ ( _z_ )


From now on, we fix a relation matrix _**φ**_ ( _z_ ) and a non-negative integer _k_ 0 such that the
properties of Lemma 10 hold for all _k ≥_ _k_ 0. Set


_ξ_ : _= α_ _[q]_ _[k]_ [0] . (9)


Item (a) in Lemma 10 ensures the existence of a positive real number _r_ 1 _<_ 1 such that 0 _< |ξ| < r_ 1
and such that all the power series _f_ 1( _z_ ),..., _fm_ ( _z_ ) have a radius of convergence larger than _r_ 1.
Then, by Item (b) in the same lemma, we can choose _r_ 2 _>_ 0 satisfying 0 _< |ξ| + r_ 2 _< r_ 1 and such
that the coefficients of the matrix _**φ**_ ( _z_ ) are analytic on the disc _D_ ( _ξ_, _r_ 2). For every _k ≥_ _k_ 0, we set


**Θ** _k_ ( _z_ ) : _= Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] _**φ**_ ( _z_ ) _Ak−k_ 0 ( _z_ ) (10)


so that we have **Θ** _k_ ( _ξ_ ) _= Ak_ ( _α_ ), for every _k ≥_ _k_ 0.


**Remark** **12.** By Lemma 10, the coefficients of **Θ** _k_ 0 ( _z_ ) are analytic on the disc _D_ ( _ξ_, _r_ 2). On the
other hand, one has

**Θ** _k_ ( _z_ ) _=_ **Θ** _k−_ 1( _z_ ) _A_ ( _z_ _[q]_ _[k][−]_ [1] _[−][k]_ [0] ), _∀_ _k > k_ 0 .


This implies that, for every _k_ _≥_ _k_ 0, the coefficients of **Θ** _k_ ( _z_ ) are analytic on some neighborhood
of _ξ_, that is on some disc _D_ ( _ξ_, _rk_ ) _⊂_ _D_ ( _ξ_, _r_ 2). In what follows, we will consider the expression
_F_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ). Formally, it is a polynomial in _f_ 1( _z_ _[q]_ _[k][−][k]_ [0] ),..., _fm_ ( _z_ _[q]_ _[k][−][k]_ [0] ) and the entries of **Θ** _k_ ( _z_ ).
Note that it also defines an analytic function on _D_ ( _ξ_, _rk_ ) _⊂_ _D_ ( _ξ_, _r_ 2). In addition, _F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) is
analytic on _D_ ( _ξ_, _r_ 2). Indeed, the functions _f_ 1( _z_ ),..., _fm_ ( _z_ ) are analytic on _D_ (0, _r_ 1) _⊃_ _D_ ( _ξ_, _r_ 2), while
our choice of _k_ 0 ensures that the entries of **Θ** _k_ 0 ( _z_ ) are analytic on _D_ ( _ξ_, _r_ 2).


1018 Boris Adamczewski and Colin Faverjon


2.3.3. _The key lemma_


The end of the section is devoted to proof of the following result.


**Lemma 13.** _One has F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) _=_ 0 _._


In what follows, we argue by contradiction, assuming that


_F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) _̸ =_ 0. (11)


We divide the proof of Lemma 13 into the four steps (AF), (UB), (NV), and (LB), following the
classical proof scheme in transcendental number theory. In Step (AF) we build an _auxiliary_
_function_ by considering some sort of Padé approximant of type I for the first powers of _F_ ( _**Y**_, _z_ ). In
Step (UB) we compute some _upper bound_ for the absolute value of the evaluation of our auxiliary
function at ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ), for large _k_, by means of analytic estimates. In Step (NV) we prove that our
auxiliary function is _non-vanishing_ at ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) for infinitely many _k_ . In Step (LB), we provide
a _lower bound_ for the absolute value of the evaluation of our auxiliary function at ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ),
for infinitely many _k_, by using Liouville’s inequality. Finally, we show that the steps (UB) and (LB)
lead to a contradiction.



**Step (AF).** Given a formal power series _E_ : _=_ [�]



_λ≥_ 0 _[e]_ _λ_ [(] _**[Y]**_ [ )] _[z][λ][ ∈]_ [Q][[] _**[Y]**_ [ ]] _[�][z][�]_ [and an integer] _[ p][ >]_ [ 0, we let]



_Ep_ : _=_



_p−_ 1



_λ=_ 0



_eλ_ ( _**Y**_ ) _z_ _[λ]_ _∈_ Q[ _**Y**_, _z_ ]



denote the truncation of _E_ at order _p_ with respect to _z_ . We recall that _I_ _[⊥]_ ( _δ_ 1, _δ_ 2) is a complement
to _I_ ( _δ_ 1, _δ_ 2) in Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 .



**Lemma 14.** _Let δ_ 1 _≥_ 0 _and δ_ 2 _≫_ _δ_ 1 _be two integers. Let p_ : _=_




- _δ_ 1 _δ_ 2
2 _[m]_ [2] _[+]_ [2]




_. Then there exist polynomials_



_Pi_ _∈_ _I_ _[⊥]_ ( _δ_ 1, _δ_ 2) _,_ 0 _≤_ _i_ _≤_ _δ_ 1 _, not all zero, such that the formal power series_



_E_ ( _**Y**_, _z_ ) : _=_



_δ_ 1



_j_ _=_ 0



_P j_ ( _**Y**_, _z_ ) _F_ ( _**Y**_, _z_ ) _[j]_ _∈_ Q[ _**Y**_ ] _�z�_



_satisfies Ep_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ 0 _for all k ≥_ _k_ 0 _._



**Proof.** Set



_J_ ( _δ_ 1, _δ_ 2) : _=_ { _P ∈_ Q[ _z_, _**Y**_ ] : _P_ ( _Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] _**Y**_, _z_ ) _∈_ _I_ ( _δ_ 1, _δ_ 2)}.



The Q-vector spaces _J_ ( _δ_ 1, _δ_ 2) and _I_ ( _δ_ 1, _δ_ 2) have same dimension. This follows directly from the
fact that the map

Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2 _−→_ Q[ _**Y**_, _z_ ] _δ_ 1, _δ_ 2

_P_ ( _**Y**_, _z_ ) _�−→_ _P_ ( _Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] _**Y**_, _z_ )

is an isomorphism, the matrix _Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] being invertible. Furthermore, we have

_P_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ 0, _∀_ _P ∈_ _J_ ( _δ_ 1, _δ_ 2), _∀_ _k ≥_ _k_ 0 . (12)

Indeed, if _P ∈_ _J_ ( _δ_ 1, _δ_ 2), then _P_ ( _Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] _**Y**_, _z_ ) _∈_ _I_ ( _δ_ 1, _δ_ 2), and Lemma 9 implies that

_P_ ( _Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] _**φ**_ ( _z_ ) _Ak_ ( _z_ ), _z_ _[q]_ _[k]_ ) _=_ 0, _∀_ _k ≥_ 0.


For _k ≥_ _k_ 0, replacing _k_ by _k −_ _k_ 0 in the previous equality, we obtain that

_P_ ( _Ak_ 0 ( _α_ ) _**φ**_ ( _α_ _[q]_ _[k]_ [0] ) _[−]_ [1] _**φ**_ ( _z_ ) _Ak−k_ 0 ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ 0.

By (10), we thus have _P_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ 0.


Boris Adamczewski and Colin Faverjon 1019


Let _p_ be as in the lemma and let us consider the three Q-linear maps:



�� _I_ _[⊥]_ ( _δ_ 1, _δ_ 2)� _δ_ 1 _+_ 1



( _P_ 0( _**Y**_, _z_ ),..., _Pδ_ 1 ( _**Y**_, _z_ ))


_↓_

�Q[ _**Y**_ ]2 _δ_ 1 _�z�_

_E_ ( _**Y**_, _z_ ) : _=_ [�] _[δ]_ _j_ _=_ [1] 0 _[P][ j]_ [ (] _**[Y]**_ [,] _[z]_ [)] _[F]_ [(] _**[Y]**_ [,] _[z]_ [)] _[j]_


_↓_

             Q[ _**Y**_, _z_ ]2 _δ_ 1, _p−_ 1
_Ep_ ( _**Y**_, _z_ )


_↓_

�Q[ _**Y**_, _z_ ]2 _δ_ 1, _p−_ 1/ _J_ (2 _δ_ 1, _p −_ 1)

_Ep_ ( _**Y**_, _z_ ) mod _J_ (2 _δ_ 1, _p −_ 1)


Note that these maps are well-defined. By Lemma 4, the dimension of the Q-vector space
_I_ _[⊥]_ ( _δ_ 1, _δ_ 2) is at least equal to _[c]_ [1][(] 2 _[δ]_ [1][)] _δ_ 2, assuming that _δ_ 2 is large enough. It follows that



�� _I_ _[⊥]_ ( _δ_ 1, _δ_ 2)



( _δ_ 1 _+_ 1) _δ_ 2 . (13)
2



dimQ




- _δ_ 1 _+_ 1 [�] _≥_ _[c]_ [1][(] _[δ]_ [1][)]



For every pair of non-negative integers ( _u_, _v_ ), set


_J_ ( _u_, _v_ ) : _=_ Q[ _**Y**_, _z_ ] _u_, _v_ / _J_ ( _u_, _v_ ).


Since _J_ ( _δ_ 1, _δ_ 2) and _I_ ( _δ_ 1, _δ_ 2) have same dimension, Lemma 5 implies that

dimQ _J_ (2 _δ_ 1, _p −_ 1) _≤_ 2 _[m]_ [2] dimQ _J_ ( _δ_ 1, _p −_ 1).

Now, if _δ_ 2 is sufficiently large, Lemma 4 ensures that


dimQ _J_ ( _δ_ 1, _p −_ 1) _≤_ 2 _c_ 1( _δ_ 1) _p_ .


On the other hand, the choice of _p_ ensures that

2 _[m]_ [2][ �] 2 _c_ 1( _δ_ 1) _p_              - _<_ _[c]_ [1][(] _[δ]_ [1][)] ( _δ_ 1 _+_ 1) _δ_ 2

2



and (13) implies that


dimQ



�� _I_ _[⊥]_ ( _δ_ 1, _δ_ 2)




- _δ_ 1 _+_ 1 [�] _>_ dimQ




Q[ _**Y**_, _z_ ]2 _δ_ 1, _p−_ 1/ _J_ (2 _δ_ 1, _p −_ 1)




.



Hence the Q-linear map defined by


( _P_ 0( _**Y**_, _z_ ),..., _Pδ_ 1 ( _**Y**_, _z_ )) _�−→_ _Ep_ ( _**Y**_, _z_ ) mod _J_ (2 _δ_ 1, _p −_ 1)

has a non-trivial kernel. We deduce the existence of polynomials _P_ 0,..., _Pδ_ 1 in _I_ _[⊥]_ ( _δ_ 1, _δ_ 2), not all
zero, such that _Ep_ _∈_ _J_ (2 _δ_ 1, _p −_ 1). By (12), we obtain that _Ep_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ 0 for all _k ≥_ _k_ 0. This
ends the proof. 

Let _E_ _∈_ Q[ _**Y**_ ] _�z�_ be a formal power series satisfying the properties of Lemma 14 and let _v_ 0 be
the smallest index such that the polynomial _Pv_ 0 is non-zero. Then the formal power series



_P j_ ( _**Y**_, _z_ ) _F_ ( _**Y**_, _z_ ) _[j]_ _[−][v]_ [0] _∈_ Q[ _**Y**_ ] _�z�_



E( _**Y**_, _z_ ) : _=_






_j_ _≥v_ 0



is the auxiliary function that we were looking for. Note that we have


E( _**Y**_, _z_ ) _F_ ( _**Y**_, _z_ ) _[v]_ [0] _= E_ ( _**Y**_, _z_ ). (14)


1020 Boris Adamczewski and Colin Faverjon


**Warning.** The function E( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) can be thought of as a simultaneous Padé approximant of type I for the first _δ_ 1th powers of _F_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ). However, we have to be careful: _F_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) it is not necessarily a power series in _z_ . It is a linear combination of

_f_ 1( _z_ _[q]_ _[k][−][k]_ [0] ),..., _fm_ ( _z_ _[q]_ _[k][−][k]_ [0] ) whose coefficients are only known to be algebraic over Q( _z_ ). We only
know that _F_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) is analytic in some neighborhood of the point _ξ_ .


**Step (UB).** The aim of this step is to prove that there exists a real number _c_ 2 _>_ 0 such that

_|_ E( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _| ≤_ _e_ _[−][c]_ [2] _[q]_ _[k]_ _[δ]_ [1] _[δ]_ [2], _∀_ _k ≫_ _δ_ 2 _≫_ _δ_ 1 . (15)

According to Remark 12, the functions E( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ), _F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) _[v]_ [0], and _E_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) are
all analytic on the disc _D_ ( _ξ_, _rk_ ). Hence they respectively have power series expansions of the form



E( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ :


_F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) _[v]_ [0] _=_ :


_E_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _=_ :



_+∞_



_λ=_ 0

_+∞_



_λ=_ 0

_+∞_



_λ=_ 0



_eλ_, _k_ ( _z −_ _ξ_ ) _[λ]_, _eλ_, _k ∈_ C, (16)


_aλ_ ( _z −_ _ξ_ ) _[λ]_, _aλ ∈_ C, (17)


_ϵλ_, _k_ ( _z −_ _ξ_ ) _[λ]_, _ϵλ_, _k ∈_ C . (18)



We need the following result whose proof is postponed after the end of the argument for
proving our main upper bound (15).


**Lemma 15.** _Let p be defined as in Lemma 14. There exists a real number γ >_ 0 _that does not depend_
_on the integers δ_ 1, _δ_ 2 _, λ, and k, and such that_

_|ϵλ_, _k_ _| ≤_ _e_ _[−][γ][q]_ _[k][ p]_, _∀_ _k ≫_ _δ_ 2 _≫_ _δ_ 1, _λ_ .


Using (7), we get that

_F_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _= F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ), _∀_ _k ≥_ _k_ 0 .


By (14), we thus have

E( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) _[v]_ [0] _= E_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ), (19)


for all _k_ _≥_ _k_ 0 and all _z_ _∈_ _D_ ( _ξ_, _rk_ ). We use now our assumption that _F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) is non-zero
(see (11)). There thus exists at least one non-zero coefficient _aλ_ in (17). Let us consider the least
integer _λ_ 0 such that _aλ_ 0 _̸ =_ 0. Identifying the coefficients of ( _z −_ _ξ_ ) _[λ]_ [0] in the power series expansion
of both sides of (19) with the help of (16), (17), and (18), we obtain that


_e_ 0, _k_ _aλ_ 0 _= ϵλ_ 0, _k_, _∀_ _k ≥_ _k_ 0 . (20)


Since **Θ** _k_ ( _ξ_ ) _= Ak_ ( _α_ ) (see (10)) and _aλ_ 0 depends only on _δ_ 1 but not on _k_, we infer from Lemma 15,
Equality (20), and the definition of _p_ (see Lemma 14), the existence of a real number _c_ 2 _>_ 0 that
does not depend on _δ_ 1, _δ_ 2, and _k_, such that

���E( _Ak_ ( _α_ ), _αq_ _k_ )��� _=_ ���E( **Θ** _k_ ( _ξ_ ), _ξq_ _k−k_ 0 )���

_= |e_ 0, _k_ _|_

_= |ϵλ_ 0, _k_ _|_ / _|aλ_ 0 _|_

_≤_ _e_ _[−][c]_ [2] _[q]_ _[k]_ _[δ]_ [1] _[δ]_ [2], _∀_ _k ≫_ _δ_ 2 _≫_ _δ_ 1 .


This proves the upper bound (15), as wanted.

Now, it remains to prove Lemma 15.


**Proof of Lemma 15.** Set



Boris Adamczewski and Colin Faverjon 1021


_G_ ( _**Y**_, _z_ ) : _= E_ ( _**Y**_, _z_ ) _−_ _Ep_ ( _**Y**_, _z_ ) _∈_ Q{ _z_ }[ _**Y**_ ],



where _p_ is defined as in Lemma 14. By Lemma 14, we have

_G_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ) _= E_ ( **Θ** _k_ ( _z_ ), _z_ _[q]_ _[k][−][k]_ [0] ), _∀_ _k ≥_ _k_ 0 . (21)


Let _**ν**_ 1,..., _**ν**_ _s_ denote an enumeration of all the _m × m_ matrices with coefficients in the set
{0,1,...,2 _δ_ 1}. There exists a unique decomposition of the form



_G_ ( _**Y**_, _z_ ) _=_ :



_s_



_i_ _=_ 1



_∞_



_λ=p_



_gλ_, _i z_ _[λ]_ _**Y**_ _**[ν]**_ _[i]_,



where _gλ_, _i_ _∈_ Q. For every _i_, 1 _≤_ _i_ _≤_ _s_, we define the formal power series



_Gi_ ( _z_ ) : _=_



_∞_



_λ=p_



_gλ_, _i z_ _[λ]_ _∈_ Q _�z�_ .



By definition of _F_ ( _**Y**_, _z_ ), these series belong to Q[ _z_, _**f**_ ( _z_ )]. In particular, they are analytic on some
disc _D_ (0, _r_ ) with _r_ _> r_ 1 (where _r_ 1 is defined at the beginning of Section 2.3.2). From the Cauchy–
Hadamard inequality, there exists a positive real number _γ_ 1( _δ_ 1, _δ_ 2) such that

_|gλ_, _i_ _| ≤_ _γ_ 1( _δ_ 1, _δ_ 2) _r_ 1 _[−][λ]_, _∀_ _λ ≥_ 0. (22)

For every _k ≥_ _k_ 0, _Gi_ ( _z_ _[q]_ _[k][−][k]_ [0] ) can thus be written as



_Gi_ ( _z_ _[q]_ _[k][−][k]_ [0] ) _=_ :



_∞_

 

_λ=q_ _[k][−][k]_ [0] _p_



_gλ_, _i_, _k_ _z_ _[λ]_, (23)



with _gλ_, _i_, _k ∈_ Q. Furthermore, this power series is absolutely convergent on the disc _D_ (0, _r_ 1). Since
_r_ 1 _≤_ 1, we deduce from (22) that



_|gλ_, _i_, _k_ _| ≤_ _γ_ 1( _δ_ 1, _δ_ 2) _r_ _[−][λ][q]_ _[k]_ [0] _[−][k]_



1, (24)



1 _[−][λ][q]_ [0] _≤_ _γ_ 1( _δ_ 1, _δ_ 2) _r_ 1 _[−][λ]_



for all _λ ≥_ 0, _i_ _∈_ {1,..., _s_ }, and _k ≥_ _k_ 0. On the other hand, every function _Gi_ ( _z_ _[q]_ _[k][−][k]_ [0] ), 1 _≤_ _i_ _≤_ _s_, _k ≥_ _k_ 0,
is analytic on the disc _D_ ( _ξ_, _rk_ ). Thus, we can write



_Gi_ ( _z_ _[q]_ _[k][−][k]_ [0] ) _=_ :



_∞_

- _hλ_, _i_, _k_ ( _z −_ _ξ_ ) _[λ]_, (25)

_λ=_ 0



where _hλ_, _i_, _k_ _∈_ C. Since by assumption _D_ ( _ξ_, _rk_ ) _⊂_ _D_ (0, _r_ 1), the two power series expansions (23)
and (25) match on _D_ ( _ξ_, _rk_ ). Using the equality



_z_ _[γ]_ _=_ (( _z −_ _ξ_ ) _+_ _ξ_ ) _[γ]_ _=_



_γ_



_λ=_ 0




- _γ_ _λ_




- _γ_
_λ_



_ξ_ _[γ][−][λ]_ ( _z −_ _ξ_ ) _[λ]_ (26)



and identifying, for every _λ ≥_ 0, the coefficients of ( _z −_ _ξ_ ) _[λ]_ in (23) and (25), we deduce that




 

_γ≥q_ _[k][−][k]_ [0] _p_

_γ≥λ_



_gγ_, _i_, _k_ _ξ_ _[γ][−][λ]_ . (27)



_hλ_, _i_, _k =_




- _γ_ _λ_



For _γ ≥_ _λ_, one has

                 - _γ_                  - _γ_ !

_=_ (28)

_λ_ ( _γ_ _−_ _λ_ )! _λ_ ! _[≤]_ _[γ][λ]_ [ .]



Given _λ ≥_ 0, we have that _λ < q_ _[k][−][k]_ [0] _p_ as soon as _k_ is large enough, and since _|ξ| < r_ 1, we infer
from (24), (27) and (28) the existence of a real number _γ_ 2 _>_ 0 that does not depend on _δ_ 1, _δ_ 2, _λ_,
and _k_, such that

_|hλ_, _i_, _k_ _| ≤_ _e_ _[−][γ]_ [2] _[q]_ _[k][ p]_, _∀_ _k ≫_ _δ_ 1, _δ_ 2, _λ_ . (29)


1022 Boris Adamczewski and Colin Faverjon


Now, we proceed to bound the absolute value of the coefficients of the power series expansion
in _z −_ _ξ_ of **Θ** _k_ ( _z_ ) _**[ν]**_ _[i]_, 1 _≤_ _i_ _≤_ _s_ . Given a power series _Q_ ( _z_ ) _∈_ Q{ _z_ } and _k ≥_ 0, we write



_∞_

_Q_ ( _z_ _[q]_ _[k][−][k]_ [0] ) _=_ : 
_λ=_ 0



_qλ_, _k_ ( _z −_ _ξ_ ) _[λ]_ .



For all _k_ large enough, _ξ_ _[q]_ _[k][−][k]_ [0] belongs to the domain of analyticity of _Q_ ( _z_ ). Using again (26)
and (28) we obtain that, for every _λ ≥_ 0, _|qλ_, _k_ _| = O_ (1) as _k_ tends to infinity, where the underlying
constant in the _O_ notation depends both on _Q_ ( _z_ ) and _λ_ . Fix some _λ_ _≥_ 0. Let _v_ _≥_ 0 be an
integer such that the entries of _z_ _[v]_ _A_ ( _z_ ) have no poles at 0. The entries of _z_ _[v]_ _A_ ( _z_ ) are convergent
power series at 0, and the points _ξ_ _[q]_ _[k][−][k]_ [0] belong to their domain of analyticity for _k_ large enough.
Then, the coefficients of ( _z −_ _ξ_ ) _[λ]_ in the power series expansion in _z −_ _ξ_ of each of the entries of
_z_ _[vq]_ _[k][−][k]_ [0] _A_ ( _z_ _[q]_ _[k][−][k]_ [0] ) belong to _O_ (1) as _k_ tends to infinity. Using (26), we write



_vq_ _[k][−][k]_ [0]

 

_λ=_ 1




- _vq_ _[k][−][k]_ [0]

_λ_





_ξ_ _[−][λ]_ ( _z −_ _ξ_ ) _[λ]_



 _−_ 1






_z_ _[−][vq]_ _[k][−][k]_ [0] _= ξ_ _[−][vq]_ _[k][−][k]_ [0]


_= ξ_ _[−][vq]_ _[k][−][k]_ [0]






1 _+_















_λ_
_ξ_ _[−][vq]_ _[k][−][k]_ [0] 
_t_ _=_ 1




 

_λ_ 1 _+···+λt =λ_



( _z −_ _ξ_ ) _[λ]_




- _t_ - _vq_ _[k][−][k]_ [0]

_i_ _=_ 1 _λi_



_ξ_ _[−][λ][i]_



_+_



_∞_



_λ=_ 1



_=_ :



_∞_



_λ=_ 0



_rλ_, _k_ ( _z −_ _ξ_ ) _[λ]_ .



Using (28), we deduce the existence of a real number _γ_ 3 _>_ 0 which does not depend on _k_ and such
that _|rλ_, _k_ _| = O_ ( _e_ _[γ]_ [3] _[q]_ _[k]_ ) as _k_ tends to infinity. It follows that the absolute value of the coefficient
of ( _z −_ _ξ_ ) _[λ]_, in the power series expansion in _z −_ _ξ_ of each of the entries of _A_ ( _z_ _[q]_ _[k][−][k]_ [0] ), belongs to
_O_ ( _e_ _[γ]_ [3] _[q]_ _[k]_ ) as _k_ tends to infinity, where the underlying constant in the _O_ notation depends on _λ_ but
not on _δ_ 1, _δ_ 2, and _k_ .

By Remark 12, the monomial **Θ** _k_ ( _z_ ) _**[ν]**_ _[i]_ is analytic on _D_ ( _ξ_, _rk_ ) for every _i_, 1 _≤_ _i_ _≤_ _s_, and every
_k ≥_ _k_ 0. Thus, we can write



_+∞_

**Θ** _k_ ( _z_ ) _**[ν]**_ _[i]_ _=_ : 
_λ=_ 0



_θλ_, _i_, _k_ ( _z −_ _ξ_ ) _[λ]_, (30)



where _θλ_, _i_, _k ∈_ C. Using the recurrence relation

**Θ** _k+_ 1( _z_ ) _=_ **Θ** _k_ ( _z_ ) _A_ ( _z_ _[q]_ _[k][−][k]_ [0] ),


we obtain the existence of a real number _γ_ 4( _λ_ ) _>_ 0 that does not depend on _i_, _δ_ 1, _δ_ 2, and _k_,
such that the absolute value of the coefficient of ( _z −_ _ξ_ ) _[λ]_ in each of the entries of **Θ** _k_ ( _z_ ) is at most
_e_ _[γ]_ [4][(] _[λ]_ [)] _[q]_ _[k]_ . Since _|_ _**ν**_ _i_ _| ≤_ 2 _m_ [2] _δ_ 1 for each _i_, there exists a real number _γ_ 5( _λ_ ) _>_ 0 that does not depend
on _i_, _δ_ 1, _δ_ 2, and _k_, such that

_|θλ_, _i_, _k_ _| < e_ _[γ]_ [5][(] _[λ]_ [)] _[δ]_ [1] _[q]_ _[k]_, _∀_ _i_, 1 _≤_ _i_ _≤_ _s_, _∀_ _k ≥_ _k_ 0 . (31)


From (18), (21), (25), and (30), we deduce that







_s_



_i_ _=_ 1




- _+∞_

 

_λ=_ 0



_hλ_, _i_, _k_ ( _z −_ _ξ_ ) _[λ]_



�� _+∞_

 

_λ=_ 0



_θλ_, _i_, _k_ ( _z −_ _ξ_ ) _[λ]_



_=_



_+∞_

- _ϵλ_, _k_ ( _z −_ _ξ_ ) _[λ]_ . (32)

_λ=_ 0



Finally, identifying the coefficents of ( _z −_ _ξ_ ) _[λ]_ in both sides of (32), we have



_ϵλ_, _k =_



_s_ _λ_

- 

_i_ _=_ 1 _γ=_ 0



_hγ_, _i_, _k_ _θλ−γ_, _i_, _k_ .


Boris Adamczewski and Colin Faverjon 1023


Note that _p_ _≫_ _δ_ 1 when _δ_ 2 _≫_ _δ_ 1. Inequalities (29) and (31) imply the existence of a real number
_γ_ 6 _>_ 0 that does not depend on _δ_ 1, _δ_ 2, _λ_, and _k_, and such that

_|ϵλ_, _k_ _| ≤_ _e_ _[−][γ]_ [6] _[q]_ _[k][ p]_, _∀_ _k ≫_ _δ_ 2 _≫_ _δ_ 1, _λ_ .


Setting _γ_ : _= γ_ 6, this ends the proof. 

**Step (NV).** Let us first recall that by (8) we have

_F_ ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _=_ 0, _∀_ _k ≥_ 0.


By construction of our auxiliary function, we deduce that

E( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _= Pv_ 0 ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ).


Furthermore, since this construction ensures that _Pv_ 0 _∉_ _I_, there exists an infinite set of positive
integers _E_ such that

_Pv_ 0 ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _̸ =_ 0, _∀_ _k ∈_ _E_ .

Without any loss of generality, we assume that _k ≥_ _k_ 0 for all _k ∈_ _E_ .


**Step (LB).** Given an algebraic number _β_, we let _h_ ( _β_ ) denote the absolute logarithmic Weil height
of _β_ (see [26, Chapter 3] for a definition). In order to prove our lower bound, we only need the
following basic properties of the Weil height. The use of the logarithmic Weil height simplifies
some computations but any other standard notion of height would also do the job. Given two
algebraic numbers _β_ and _γ_, one has (see [26, Property 3.3]):


_h_ ( _β_ _+_ _γ_ ) _≤_ _h_ ( _β_ ) _+_ _h_ ( _γ_ ) _+_ log2


_h_ ( _βγ_ ) _≤_ _h_ ( _β_ ) _+_ _h_ ( _γ_ ) (33)

_h_ ( _β_ _[n]_ ) _= |n|h_ ( _β_ ), _β̸ =_ 0, _n ∈_ Z .

Let _P_ : _=_ [�] _**k**_ _∈K_ _[a]_ _**k**_ _**[X][ k]**_ _[∈]_ [Q][[] _[X]_ 1 [,...,] _[ X]_ _n_ [], and] _[ β]_ 1 [,...,] _[β]_ _n_ _[∈]_ [Q][, we deduce from [26, Lemma 3.7] that]



_h_ ( _P_ ( _β_ 1,..., _βn_ )) _≤_



_n_



_i_ _=_ 1



log(1 _+_ deg _Xi_ ( _P_ )) _+_






_**k**_ _∈K_



_n_



_i_ _=_ 1



(deg _Xi P_ ) _h_ ( _βi_ ) _+_



_h_ ( _a_ _**k**_ ). (34)



Given a number field **k**, we have the fundamental _Liouville inequality_ (see [26, p. 82]):


log _|β| ≥−_ [ **k** : Q] _h_ ( _β_ ), _∀_ _β̸ =_ 0 _∈_ **k** . (35)

We are going to use (35) to find a lower bound for _|_ E( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _|_ . A simple computation by
induction on _k_ shows that the height of each entry of _Ak_ ( _α_ ) is at most _γq_ _[k]_ for some _γ >_ 0 that
does not depend on _k_ (see [4, Section A.2] for more details). The polynomial _Pv_ 0 ( _**Y**_, _z_ ) has degree
at most _δ_ 1 in each indeterminate _yi_, _j_ and degree at most _δ_ 2 in _z_ . Furthermore, its coefficients
are algebraic numbers which only depend on the parameters _δ_ 1 and _δ_ 2. Using (33) and (34),
we obtain that the height of the algebraic number _Pv_ 0 ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) is at most _cq_ _[k]_ _δ_ 2 for some
constant _c_ that does not depend on _δ_ 1, _δ_ 2, and _k_, assuming that _k ≫_ _δ_ 2 _≥_ _δ_ 1. Since these algebraic
numbers belong to a fixed number field, Liouville’s inequality ensures the existence of _c_ 3 _>_ 0 that
does not depend on _δ_ 1, _δ_ 2, and _k_, and such that

_|_ E( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _| = |Pv_ 0 ( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _| ≥_ _e_ _[−][c]_ [3] _[q]_ _[k]_ _[δ]_ [2], _∀_ _k ∈_ _E_, _k ≫_ _δ_ 2 _≥_ _δ_ 1 . (36)


We are now ready to end the proof of our key lemma.


**Proof of Lemma 13.** By Inequalities (15) and (36), we obtain that

_e_ _[−][c]_ [3] _[q]_ _[k]_ _[δ]_ [2] _≤|_ E( _Ak_ ( _α_ ), _α_ _[q]_ _[k]_ ) _| ≤_ _e_ _[−][c]_ [2] _[q]_ _[k]_ _[δ]_ [1] _[δ]_ [2], _∀_ _k ∈_ _E_, _k ≫_ _δ_ 2 _≫_ _δ_ 1 .


We deduce that

_c_ 3 _≥_ _c_ 2 _δ_ 1 .


1024 Boris Adamczewski and Colin Faverjon


Since _c_ 2 and _c_ 3 are positive numbers which do not depend on _δ_ 1, this provides a contradiction,
as soon as _δ_ 1 is large enough. 

2.4. _End of the proof of Theorem 3_


The entries of _**φ**_ ( _z_ ) being algebraic over Q( _z_ ), they generate a finite extension of Q( _z_ ). Let **k** _⊂_ A
denote this extension and let _γ ≥_ 1 be the degree of **k** . We recall that A is the algebraic closure
of Q( _z_ ) in the field of Puiseux series. Choosing a primitive element _ϕ_ ( _z_ ) in **k**, we obtain a
decomposition of the form



_**φ**_ ( _z_ ) _=_ :



_γ−_ 1



_j_ _=_ 0



_**φ**_ _j_ ( _z_ ) _ϕ_ ( _z_ ) _[j]_, (37)



where the matrices _**φ**_ _j_ ( _z_ ), 0 _≤_ _j_ _≤_ _γ−_ 1, have coefficients in Q( _z_ ). Let _d_ ( _z_ ) _∈_ Q[ _z_ ] denote a common
denominator of the entries of the matrices _**φ**_ _j_ ( _z_ ). Without any loss of generality, we can assume

that in (9) the integer _k_ 0 has been chosen large enough so that _ϕ_ ( _z_ ) is analytic at _ξ = α_ _[q]_ _[k]_ [0] and
_d_ ( _α_ _[q]_ _[k]_ [0] ) _̸ =_ 0. Let _q_ ( _z_ ) denote the least common multiple of the denominators of the entries of the
matrix _A_ _[−]_ [1]

_k_ 0 [(] _[z]_ [). Since] _[ α]_ [ is assumed to be regular with respect to the Mahler system (1), we have]
that _q_ ( _α_ ) _̸ =_ 0.

By Lemma 13, we know that _F_ ( **Θ** _k_ 0 ( _z_ ), _z_ ) _=_ 0, and substituting _z_ _[q]_ _[k]_ [0] for _z_, we obtain that
_F_ ( **Θ** _k_ 0 ( _z_ _[q]_ _[k]_ [0] ), _z_ _[q]_ _[k]_ [0] ) _=_ 0. The function _F_ ( _**Y**_, _z_ ) being linear in _**Y**_, we deduce that







_F_




- _d_ ( _z_ _[q]_ _[k]_ [0] ) _q_ ( _z_ )

_d_ ( _α_ _[q]_ _[k]_ [0] ) _q_ ( _α_ )



**Θ** _k_ 0 ( _z_ _[q]_ _[k]_ [0] ), _z_ _[q]_ _[k]_ [0]



_=_ 0.



Writing **Θ** _k_ 0 ( _z_ _[q]_ _[k]_ [0] ) _=_ **Θ** _k_ 0 ( _z_ _[q]_ _[k]_ [0] ) _Ak_ 0 ( _z_ ) _[−]_ [1] _Ak_ 0 ( _z_ ) and using (7), we get that







_F_




- _d_ ( _z_ _[q]_ _[k]_ [0] ) _q_ ( _z_ )

_d_ ( _α_ _[q]_ _[k]_ [0] ) _q_ ( _α_ ) **Θ** _k_ 0 ( _z_ _[q]_ _[k]_ [0] ) _Ak_ 0 ( _z_ ) _[−]_ [1], _z_



_=_ 0. (38)



Now, let us consider the linear form in _X_ 1,..., _Xn_ defined by:







_Q_ ( _z_, _**X**_ ) : _=_ _**τ**_




- _d_ ( _z_ _[q]_ _[k]_ [0] ) _q_ ( _z_ )

_d_ ( _α_ _[q]_ _[k]_ [0] ) _q_ ( _α_ )



**Θ** _k_ 0 ( _z_ _[q]_ _[k]_ [0] ) _Ak_ 0 ( _z_ ) _[−]_ [1]



_**X**_ .



Thus, the coefficient of each _Xi_ in _Q_ ( _z_, _**X**_ ) belongs to Q[ _z_, _ϕ_ ( _z_ _[q]_ _[k]_ [0] )]. Since _ϕ_ ( _z_ _[q]_ _[k]_ [0] ) is analytic at
_α_, the coefficients of _Q_ ( _z_, _**X**_ ) are analytic at _α_ . Moreover, since **Θ** _k_ 0 ( _α_ _[q]_ _[k]_ [0] ) _=_ **Θ** _k_ 0 ( _ξ_ ) _=_ _Ak_ 0 ( _α_ ), we
deduce that

_Q_ ( _α_, _**X**_ ) _=_ _**τX**_ _= L_ ( _**X**_ ).


Finally, it follows from (38) that


_Q_ ( _z_, _**f**_ ( _z_ )) _=_ 0.


There is only one point left to address: we have lifted the linear relation between _f_ 1( _α_ ),..., _fm_ ( _α_ )
into a linear relation between _f_ 1( _z_ ),.. ., _fm_ ( _z_ ), but this relation is over Q[ _z_, _ϕ_ ( _z_ _[q]_ _[k]_ [0] )]. Since the field
Q( _z_, _**f**_ ( _z_ )) is a regular extension of Q( _z_ ) (see [1, Lemme 3.2]), we have that Q( _z_ )( _**f**_ ( _z_ )) and A are

linearly disjoint over Q( _z_ ) (see [14, Chapter VIII]). Let _δ_ denote the degree of _ϕ_ ( _z_ _[q]_ _[k]_ [0] ) over Q( _z_ ), so
that the functions _ϕ_ ( _z_ _[q]_ _[k]_ [0] ) _[j]_, 0 _≤_ _j_ _≤_ _δ−_ 1, are linearly independent over Q( _z_ ). Since Q( _z_ )( _**f**_ ( _z_ )) and
A are linearly disjoint over Q( _z_ ), these functions remain linearly independent over Q( _z_ )( _**f**_ ( _z_ )).
Thus, splitting the linear form _Q_ as



_Q =_ :



_δ−_ 1

- _Q j_ ( _z_, _**X**_ ) _ϕ_ ( _z_ _[q]_ _[k]_ [0] ) _[j]_,

_j_ _=_ 0


Boris Adamczewski and Colin Faverjon 1025


where _Q j_ ( _z_, _**X**_ ) _∈_ Q[ _z_, _**X**_ ] are linear forms, we deduce that


_Q j_ ( _z_, _**f**_ ( _z_ )) _=_ 0, _∀_ _j_, 0 _≤_ _j_ _≤_ _δ_ _−_ 1.


Finally, setting



_L_ ( _z_, _**X**_ ) : _=_



_δ−_ 1

- _Q j_ ( _z_, _**X**_ ) _ϕ_ ( _α_ _[q]_ _[k]_ [0] ) _[j]_ _∈_ Q[ _z_, _**X**_ ],

_j_ _=_ 0



we obtain that _L_ ( _z_, _**f**_ ( _z_ )) _=_ 0 and _L_ ( _α_, _**X**_ ) _= L_ ( _**X**_ ), as wanted. This ends the proof of Theorem 3. 

**3.** **From linear to algebraic relations**


In this section, we deduce Theorem 2 from Theorem 3. The key observation is that, given
_Mq_ -functions _f_ 1( _z_ ),..., _fm_ ( _z_ ) related by a Mahler system, the monomials of a given degree in

_f_ 1( _z_ ),..., _fm_ ( _z_ ) are also related by a Mahler system with no additional singularities.

Let us first recall some notation. Let _A_ _=_ ( _ai_, _j_ ) and _B_ be matrices with entries in a given
commutative ring, with dimension, respectively, ( _m_, _n_ ) and ( _p_, _q_ ). The Kronecker product of _A_
and _B_ is the matrix _A ⊗_ _B_, of size ( _mp_, _nq_ ) with block decomposition



_a_ 1,1 _B_ _···_ _a_ 1, _nB_

... ... ...
_am_,1 _B_ _···_ _am_, _nB_






 .



_A ⊗_ _B_ : _=_










If _d ≥_ 1 is an integer, we also set



_A_ _[⊗][d]_ : _=_ _A ⊗···⊗_ _A_

    - ��    _d_ times



.



We will use only basic facts about the Kronecker product that can be found in [12] and are also
reproved in [4, Section A.3].


**Proof of Theorem 2.** Let _d_ denote the total degree of _P_ and _**λ**_ 1,..., _**λ**_ _t_ be an enumeration of the
set { _**λ**_ _∈_ (Z _≥_ 0) _[m]_ : _|_ _**λ**_ _| = d_ }. Then, we have



_P =_ :



_t_



_j_ _=_ 1



_p j_ _**X**_ _**[λ]**_ _[j]_,



where _p j_ _∈_ Q and _**X**_ : _=_ ( _X_ 1,..., _Xm_ ). Set _**f**_ ( _z_ ) : _=_ ( _f_ 1( _z_ ),..., _fm_ ( _z_ )) _[⊤]_ . The entries of the vector _**f**_ ( _z_ ) _[⊗][d]_

are precisely the monomials of degree _d_ in _f_ 1( _z_ ),..., _fm_ ( _z_ ), with some of them appearing several
times (for example, the product _f_ 1( _z_ ) _f_ 2( _z_ ) appears twice in _**f**_ ( _z_ ) _[⊗]_ [2] ). Using [12, Lemma 4.2.10] and
a straightforward induction on _d_, we obtain that


_**f**_ ( _z_ ) _[⊗][d]_ _= A_ ( _z_ ) _[⊗][d]_ _**f**_ ( _z_ _[q]_ ) _[⊗][d]_ . (39)


Since _α_ is a regular point with respect to the system (1) the matrix _A_ ( _z_ ) is well-defined and
invertible at _α_ _[q]_ _[k]_ for all integers _k_ _≥_ 0. The entries of the matrix _A_ ( _z_ ) _[⊗][d]_ being products of the
entries of _A_ ( _z_ ), the matrix _A_ ( _z_ ) _[⊗][d]_ is well-defined at _α_ _[q]_ _[k]_ for all integers _k ≥_ 0. Furthermore, since
det _A_ ( _α_ _[q]_ _[k]_ ) _̸ =_ 0 we have det _A_ ( _α_ _[q]_ _[k]_ ) _[⊗][d]_ _=_ 0 (see [12, Corollary 4.2.11]), for all integers _k ≥_ 0. Hence _α_
is a regular point with respect to the system (39).

For each _j_, 1 _≤_ _j_ _≤_ _t_, let _Ij_ _⊂_ {1,..., _m_ _[d]_ } denote the set of integers _i_ for which the _i_ th entry of
_**X**_ _[⊗][d]_ is _**X**_ _**[λ]**_ _[j]_ . For each _j_, we pick an integer _i j_ in _Ij_ . Let _Y_ 1,..., _Ymd_ be a family of indeterminates
and let us consider the linear form _L_ defined by



_L_ ( _Y_ 1,..., _Ymd_ ) : _=_



_t_



_j_ _=_ 1



_p j Yi j_ .


1026 Boris Adamczewski and Colin Faverjon



We also let _g_ 1,..., _gmd_ denote the entries of _**f**_ ( _z_ ) _[⊗][d]_ . By construction _gi_ ( _z_ ) _=_ _**f**_ ( _z_ ) _**[λ]**_ _[j]_ when _i_ _∈_ _Ij_ .
Thus,



_L_ ( _g_ 1( _α_ ),..., _gmd_ ( _α_ )) _=_



_t_



_j_ _=_ 1



_p j gi j_ ( _α_ ) _= P_ ( _f_ 1( _α_ ),..., _fm_ ( _α_ )) _=_ 0.



By Theorem 3, there exists _L ∈_ Q[ _z_, _Y_ 1,..., _Ymd_ ] linear in _Y_ 1,..., _Ymd_, such that

_L_ ( _z_, _g_ 1( _z_ ),..., _gmd_ ( _z_ )) _=_ 0 and _L_ ( _α_, _Y_ 1,..., _Ymd_ ) _= L_ ( _Y_ 1,..., _Ymd_ ).

Write _L =_ : [�] _i_ _[m]_ _=_ _[d]_ 1 _[l][i]_ [(] _[z]_ [)] _[Y][i]_ [, where] _[ l]_ [0][(] _[z]_ [),...,] _[l]_ _m_ _[d]_ [ (] _[z]_ [)] _[ ∈]_ [Q][[] _[z]_ []. We deduce that]



_li_ ( _α_ ) _=_




- _p j_ if _i_ _= i j_ for some _j_, 1 _≤_ _j_ _≤_ _t_,


0 otherwise.



Now, set


On the one hand, we have



_li_ ( _z_ )


  




_**X**_ _**[λ]**_ _[j]_ .


_**f**_ ( _z_ ) _**[λ]**_ _[j]_



_P_ ( _z_, _X_ 1,..., _Xm_ ) : _=_



_t_  
- 

_j_ _=_ 1 _i_ _∈Ij_



_t_

_P_ ( _z_, _f_ 1( _z_ ),..., _fm_ ( _z_ )) _=_ 
_j_ _=_ 1


_m_ _[d]_

_=_       

_i_ _=_ 1





 

_i_ _∈Ij_



_li_ ( _z_ )



_li_ ( _z_ ) _gi_ ( _z_ )



_= L_ ( _z_, _g_ 1( _z_ ),..., _gmd_ ( _z_ )) _=_ 0,



while, on the other hand, we have









 

_i_ _∈Ij_



_t_



_j_ _=_ 1



_p j_ _**X**_ _**[λ]**_ _[j]_ _= P_ ( _**X**_ ).



_P_ ( _α_, _**X**_ ) _=_



_t_



_j_ _=_ 1



_li_ ( _α_ )



_**X**_ _**[λ]**_ _[j]_ _=_



This ends the proof. 

**4.** **Deducing Nishioka’s theorem from the lifting theorem**


In this section, we show how to deduce Nishioka’s theorem from the lifting theorem.


**Proof of Theorem 1.** We first note that the inequality


tr.degQ( _f_ 1( _α_ ),..., _fm_ ( _α_ )) _≤_ tr.degQ( _z_ )( _f_ 1( _z_ ),..., _fm_ ( _z_ ))

always holds. Hence we only have to prove that


_tα_ : _=_ tr.degQ( _f_ 1( _α_ ),..., _fm_ ( _α_ )) _≥_ tr.degQ( _z_ )( _f_ 1( _z_ ),..., _fm_ ( _z_ )) _=_ : _tz_ . (40)


Let _d ≥_ 0 be an integer. We let _ϕα_ ( _d_ ) denote the dimension of the Q-vector space spanned by the
monomials of degree at most _d_ in _f_ 1( _α_ ),..., _fm_ ( _α_ ). We also let _ϕz_ ( _d_ ) denote the dimension of the
Q( _z_ )-vector space spanned by the monomials of degree at most _d_ in _f_ 1( _z_ ),..., _fm_ ( _z_ ). Note that the



functions 1, _f_ 1( _z_ ),..., _fm_ ( _z_ ) are related by the Mahler system of size _m +_ 1:

   















1











1
_f_ 1( _z_ _[q]_ )

...
_fm_ ( _z_ _[q]_ )











1
_f_ 1( _z_ )

...
_fm_ ( _z_ )









_=_ 







_A_ ( _z_ )







. (41)



Furthermore, the point _α_ remains regular with respect to this new system. Applying Theorem 2
to (41), we obtain that

_ϕα_ ( _d_ ) _≥_ _ϕz_ ( _d_ ), _∀_ _d ≥_ 0. (42)


Boris Adamczewski and Colin Faverjon 1027


By a result of Hilbert, _ϕα_ ( _d_ ) and _ϕz_ ( _d_ ) are polynomials in _d_ of degree respectively equal to _tα_ and
_tz_ when _d ≫_ 1 (see, for instance, the discussion around the Hilbert–Serre theorem in [27, p. 232]).
Thus, there exist two positive real numbers _β_ and _γ_ such that

_ϕα_ ( _d_ ) _≤_ _βd_ _[t][α]_ and _ϕz_ ( _d_ ) _≥_ _γd_ _[t][z]_, _∀_ _d ≫_ 1.


Using (42), we deduce (40) as wanted. 

**Remark** **16.** In the proof of Theorem 1, we do not need the full strength of Hilbert’s result.
Suitable estimates for _ϕα_ ( _d_ ) and _ϕz_ ( _d_ ) can be easily achieved by elementary means (see [4,
Section A.4]).


**Remark** **17.** At the end of our proof of Theorem 2, we used the fact that the field extension
Q( _z_, _f_ 1( _z_ ),..., _fm_ ( _z_ )) is a regular extension of Q( _z_ ). We stress that this argument is not needed to

deduce Nishioka’s theorem. Indeed, without using it, we still obtain that every Q-linear relation
between _f_ 1( _α_ ),..., _fm_ ( _α_ ) can be lifted into a linear relation over the algebraic closure A of Q( _z_ )
between _f_ 1( _z_ ),..., _fm_ ( _z_ ). Then we could reproduce the previous argument, just replacing Q( _z_ ) by
A. We would derive the main result since


tr.degQ( _z_ )( _f_ 1( _z_ ),..., _fm_ ( _z_ )) _=_ tr.degA( _f_ 1( _z_ ),..., _fm_ ( _z_ )),


A being by definition algebraic over Q( _z_ ).


**References**


[1] B. Adamczewski, C. Faverjon, “Méthode de Mahler: relations linéaires, transcendance et applications aux nombres

automatiques”, _Proc. Lond. Math. Soc._ **115** (2017), no. 1, p. 55-90.

[2] ———, “Méthode de Mahler, transcendance et relations linéaires: aspects effectifs”, _J. Théor. Nombres Bordeaux_ **30**

(2018), no. 2, p. 557-573.

[3] [———, “Mahler’s method in several variables and finite automata”, https://arxiv.org/abs/2012.08283, 2020.](https://arxiv.org/abs/2012.08283)

[4] [———, “A new proof of Nishioka’s theorem in Mahler’s method”, https://arxiv.org/abs/2210.14528, 2022.](https://arxiv.org/abs/2210.14528)

[5] Y. André, “Séries Gevrey de type arithmétique I. Théorèmes de pureté et de dualité”, _Ann. Math._ **151** (2000), no. 2,

p. 705-740.

[6] ———, “Séries Gevrey de type arithmétique II. Transcendance sans transcendance”, _Ann. Math._ **151** (2000), no. 2,

p. 741-756.

[7] ———, “Solution algebras of differential equations and quasi-homogeneous varieties: a new differential Galois

correspondence”, _Ann. Sci. Éc. Norm. Supér._ **47** (2014), no. 2, p. 449-467.

[8] F. Beukers, “A refined version of the Siegel–Shidlovskii theorem”, _Ann. Math._ **163** (2006), no. 1, p. 369-379.

[9] P. Dumas, “Récurrences mahlériennes, suites automatiques, études asymptotiques”, PhD Thesis, Université Bor
[deaux I, Talence, 1993, https://theses.hal.science/tel-00614660.](https://theses.hal.science/tel-00614660)

[10] N. I. Fel’dman, Y. V. Nesterenko, _Transcendental_ _numbers._ _Number_ _theory_ _IV_, Encyclopaedia of Mathematical Sci
ences, vol. 44, Springer, 1998.

[11] G. Fernandes, “Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka”, _Ann._

_Inst. Fourier_ **68** (2018), no. 6, p. 2553-2580.

[12] R. A. Horn, C. R. Johnson, _Topics in matrix analysis_, Cambridge University Press, 1994.

[13] K. K. Kubota, “On the algebraic independence of holomorphic solutions of certain functional equations and their

values”, _Math. Ann._ **227** (1977), p. 9-50.

[14] S. Lang, _Algebra, 3rd revised ed_, Graduate Texts in Mathematics, vol. 211, Springer, 2002.

[15] J. H. Loxton, A. J. van der Poorten, “Arithmetic properties of the solutions of a class of functional equations”, _J. Reine_

_Angew. Math._ **330** (1982), p. 159-172.

[16] K. Mahler, “Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen”, _Math._ _Z._ **32**

(1930), p. 545-585.

[17] L. Nagy, T. Szamuely, “A general theory of André’s solution algebras”, _Ann. Inst. Fourier_ **70** (2020), no. 5, p. 2003-2129.

[18] Y. V. Nesterenko, “Estimate of the orders of the zeroes of functions of a certain class, and their application in the

theory of transcendental numbers”, _Izv. Akad. Nauk SSSR, Ser. Mat._ **41** (1977), p. 253-284.

[19] K. Nishioka, “New approach in Mahler’s method”, _J. Reine Angew. Math._ **407** (1990), p. 202-219.

[20] ———, “Algebraic independence by Mahler’s method and S-unit equations”, _Compos. Math._ **92** (1994), no. 1, p. 87
110.


1028 Boris Adamczewski and Colin Faverjon


[21] ———, “Algebraic independence of Mahler functions and their values”, _Tôhoku Math. J._ **48** (1996), no. 1, p. 51-70.

[22] P. Philippon, “Critères pour l’indépendance algébrique”, _Publ. Math., Inst. Hautes Étud. Sci._ **64** (1986), p. 5-52.

[23] ———, “Groupes de Galois et nombres automatiques”, _J. Lond. Math. Soc._ **92** (2015), no. 3, p. 596-614.

[24] B. Randé, “Équations fonctionnelles de Mahler et applications aux suites _p_ -régulières”, PhD Thesis, Université

[Bordeaux I, Talence, 1992, https://theses.hal.science/tel-01183330.](https://theses.hal.science/tel-01183330)

[25] A. B. Shidlovskij, _Transcendental numbers_, De Gruyter Studies in Mathematics, vol. 12, Walter de Gruyter, 1989.

[26] M. Waldschmidt, _Diophantine approximation on linear algebraic groups. Transcendence properties of the exponential_

_function in several variables_, Grundlehren der Mathematischen Wissenschaften, vol. 326, Springer, 2000.

[27] O. Zariski, P. Samuel, _Commutative algebra II_, Graduate Texts in Mathematics, vol. 29, Springer, 1976.


