**ADDENDUM** **TO:** **MAHLER’S** **METHOD** **IN** **SEVERAL**

**VARIABLES** **AND** **FINITE** **AUTOMATA**


BORIS ADAMCZEWSKI AND COLIN FAVERJON


The aim of this note is to prove the following extension of one of the main
results of [2] concerning the algebraic independence of values of _M_ -functions
at multiplicatively independent algebraic points. We retain the notations
introduced in [2].


**Theorem** **A.1.** _Let_ _r_ _≥_ 1 _be_ _an_ _integer_ _and_ K _⊆_ Q _be_ _a_ _field._ _For_ _every_
_integer_ _i,_ 1 _≤_ _i_ _≤_ _r,_ _we_ _let_ _qi_ _≥_ 2 _be_ _an_ _integer,_ _fi_ ( _z_ ) _∈_ K[[ _z_ ]] _be_ _an_ _Mqi-_
_function,_ _and_ _αi_ _∈_ K _,_ 0 _<_ _|αi|_ _<_ 1 _,_ _be_ _such_ _that_ _fi_ ( _z_ ) _is_ _well-defined_ _at_
_αi._ _Let_ _us_ _assume_ _that_ _the_ _numbers_ _α_ 1 _, . . ., αr_ _are_ _pairwise_ _multiplicatively_
_independent._ _Then_ _f_ 1( _α_ 1) _, f_ 2( _α_ 2) _, . . ., fr_ ( _αr_ ) _are_ _algebraically_ _independent_
_over_ Q _,_ _unless_ _one_ _of_ _them_ _belongs_ _to_ K _._


Theorem A.1 strengthens part (i) of [2, Theorem 1.1] in which a stronger
condition was required: the points _αi_ had to be (globally) multiplicatively independent and not just pairwise multiplicatively independent. For instance,
assuming that _f_ 1( _z_ ) _, f_ 2( _z_ ) and _f_ 3( _z_ ) are _M_ -functions that take transcendental values at [1] [1] 1 [Theorem] [A.1] [implies] [that] [these]

2 _[,]_ 5 [and] 10 [respectively,]
three numbers are algebraically independent, while [2, Theorem 1.1] could
not apply.

We deduce from Theorem A.1 the following generalization of [2, Theorem 2.3].


**Theorem** **A.2.** _Let_ _r_ _≥_ 1 _be_ _an_ _integer._ _Let_ _b_ 1 _, . . ., br_ _be_ _pairwise_ _multi-_
_plicatively_ _independent_ _positive_ _integers,_ _and,_ _for_ _every_ _i,_ 1 _≤_ _i_ _≤_ _r,_ _let_ _xi_
_be_ _a_ _real_ _number_ _that_ _is_ _automatic_ _in_ _base_ _bi._ _Then_ _the_ _numbers_ _x_ 1 _, . . ., xr_
_are_ _algebraically_ _independent_ _over_ Q _,_ _unless_ _one_ _of_ _them_ _is_ _rational._


We omit the proof of Theorem A.2 as it can be deduced from Theorem A.1,
just as [2, Theorem 2.3] can be deduced from [2, Theorem 1.1].


The rest of this note is devoted to the proof of Theorem A.1. As with
the proof of [2, Theorem 1.1], it mainly relies on some of the general results
concerning Mahler’s method in several variables proved in [2] (e.g., Corollary 3.5, Corollary 3.9, and Theorem 5.9). The main novelty is the use of
a trick introduced by Loxton and van der Poorten [3] in this framework to
deal with values of Mahler functions at certain points with multiplicatively
dependent coordinates.


1. Proof of Theorem A.1


In order to prove Theorem A.1, we first need three auxiliary results.


This project has received funding from the European Research Council (ERC) under
the European Union’s Horizon 2020 research and innovation programme under the Grant
Agreement No 648132.


1


2 BORIS ADAMCZEWSKI AND COLIN FAVERJON


1.1. **Auxiliary** **results.** Our first auxiliary result is a lemma concerning
algebraic numbers, on which Loxton and van der Poorten’s trick is based.


**Lemma A.3.** _Let α_ 1 _, . . ., αr_ _∈_ Q _be algebraic numbers such that_ 0 _< |αi| <_ 1
_for every i,_ 1 _≤_ _i ≤_ _r._ _Then there exist multiplicatively independent algebraic_
_numbers_ _β_ 1 _, . . ., βt_ _∈_ Q _,_ 0 _<_ _|βj|_ _<_ 1 _,_ 1 _≤_ _j_ _≤_ _t,_ _roots_ _of_ _unity_ _ζ_ 1 _, . . ., ζr,_
_and_ _nonnegative_ _integers_ _µi,j,_ 1 _≤_ _i ≤_ _r,_ 1 _≤_ _j_ _≤_ _t,_ _such_ _that_



_αi_ = _ζi_



_t_



_j_ =1



_βj_ _[µ][i,j]_ _,_ _∀i,_ 1 _≤_ _i ≤_ _r ._



_Proof._ This is [3, Lemma 3] (see also [4, Lemma 3.4.9]). 

Our second auxiliary result is the following result about _M_ -functions.


**Lemma** **A.4.** _Let_ _q_ _≥_ 2 _be_ _an_ _integer,_ _f_ ( _z_ ) _be_ _an_ _Mq-function_ _and_ _ζ_ _be_ _a_
_root_ _of_ _unity._ _Then_ _f_ ( _ζz_ ) _is_ _also_ _an_ _Mq-function._


_Proof._ We first recall that the set of _Mq_ -functions is a ring containing Q( _z_ ) _∩_
Q[[ _z_ ]] and that, given any positive integer _ℓ_, a power series is an _Mq_ -function
if and only if it is an _Mqℓ_ -function. Let _k_ be such that _ζ_ 0 := _ζ_ _[q][k]_ has order



coprime with _q_ . Then there exists a positive integer _ℓ_ such that _ζ_ _[q][ℓ]_



coprime with _q_ . Then there exists a positive integer _ℓ_ such that _ζ_ 0 = _ζ_ 0.

Since _f_ ( _z_ ) is also an _Mqℓ_ -function, we deduce that _f_ ( _ζ_ 0 _z_ ) is an _Mqℓ_ -function
and hence an _Mq_ -function. The same argument applies to any power of _ζ_ 0, so
that _f_ ( _ζ_ _[i][z]_ [)][ is an] _[ M][q]_ [-function for every integer] _[ i][ ≥]_ [0][.] [Given a positive integer]



that _f_ ( _ζ_ 0 _[i][z]_ [)][ is an] _[ M][q]_ [-function for every integer] _[ i][ ≥]_ [0][.] [Given a positive integer]

_j_, substituting _z_ with _z_ _[q][jk]_ and taking _i_ := _q_ _[k]_ [(] _[j][−]_ [1)], we thus deduce that
_f_ (( _ζz_ ) _[q][jk]_ ) is an _Mq_ -function. Now, substituting _ζz_ to _z_ in the minimal _q_ _[k]_ Mahler equation satisfied by _f_ ( _z_ ), we can write _f_ ( _ζz_ ) as a linear combination
over Q( _z_ ) of the series _f_ (( _ζz_ ) _[q][jk]_ ), _j_ _∈{_ 1 _, . . ., r}_, where _r_ is the order of this
minimal equation. Since _f_ ( _ζz_ ) is a power series, we can ensure that _f_ ( _ζz_ )
can in fact be written as a linear combination over Q( _z_ ) _∩_ Q[[ _z_ ]] of some _Mq_ functions. It therefore follows that _f_ ( _ζz_ ) is an _Mq_ -function, as wanted. 

Our third auxiliary result is about algebraic independence of power series.


**Lemma A.5.** _Let r_ _and t be two positive integers,_ _**µ**_ 1 _, . . .,_ _**µ**_ _r_ _∈_ N _[t]_ _be vectors_
_that_ _are_ _pairwise_ _linearly_ _independent_ _over_ Q _,_ _and,_ _for_ _every_ _i,_ 1 _≤_ _i ≤_ _r,_ _let_
_mi_ _be a positive integer and fi,_ 1( _z_ ) _, . . ., fi,mi_ ( _z_ ) _∈_ Q[[ _z_ ]] _._ _Let_ _**z**_ := ( _z_ 1 _, . . ., zt_ )
_be_ _a_ _vector_ _of_ _indeterminates._ _Then_


tr _._ degQ( _**z**_ )( _fi,j_ ( _**z**_ _**[µ]**_ _[i]_ ) : 1 _≤_ _i ≤_ _r,_ 1 _≤_ _j_ _≤_ _mi_ )



=



_r_



_i_ =1



tr _._ degQ( _z_ )( _fi,j_ ( _z_ ) : 1 _≤_ _j_ _≤_ _mi_ ) _._




_[t]_

_i_ =1 _[z]_ _i_ _[µ][i,j]_



We recall that _**z**_ _**[µ]**_ _[j]_ := [�] _i_ _[t]_



We recall that _**z**_ _[j]_ := [�] _i_ =1 _[z]_ _i_ . In order to prove Lemma A.5, we first

need to establish a simple result about cones in R _[t]_ . We define the convex
cone _C_ spanned by some vectors _**µ**_ 1 _, . . .,_ _**µ**_ _r_ _∈_ R _[t]_ as the set

_C_ := _{a_ 1 _**µ**_ 1 + _· · ·_ + _ar_ _**µ**_ _r_ : _a_ 1 _, . . ., ar_ _∈_ R _≥_ 0 _} ._

A basis of _C_ is a minimal set of vectors in R _[t]_ such that the convex cone
spanned by these vectors is _C_ .


ADDENDUM TO: MAHLER’S METHOD IN SEVERAL VARIABLES 3


**Lemma** **A.6.** _Let_ _**µ**_ 1 _, . . .,_ _**µ**_ _r_ _∈_ N _[t]_ _be_ _pairwise_ _linearly_ _independent_ _over_ Q
_and_ _C_ _denote_ _the_ _convex_ _cone_ _spanned_ _by_ _**µ**_ 1 _, . . .,_ _**µ**_ _r._ _Let_ _us_ _assume_ _that_
_{_ _**µ**_ 1 _, . . .,_ _**µ**_ _s}_ _is_ _a_ _basis_ _of_ _C,_ _for_ _some_ 1 _≤_ _s_ _≤_ _r._ _Then,_ _**µ**_ 1 _does_ _not_ _belong_
_to_ _the_ _convex_ _cone_ _C_ _[◦]_ _spanned_ _by_ _**µ**_ 2 _, . . .,_ _**µ**_ _r._ _Furthermore,_ _for_ _any_ _**λ**_ _∈_ N _[t]_

_and_ _any_ _finite_ _set_ Γ _⊂_ N _[t]_ _,_ _the_ _intersection_

( _**λ**_ + N _**µ**_ 1) _∩_ (Γ + _C_ _[◦]_ )


_is_ _finite._


_Proof._ Let us start with the first part of the proof. We first note that,
since the vector _**µ**_ 1 _, . . .,_ _**µ**_ _r_ are pairwise linearly independent over Q, _**µ**_ 1
is a nonzero vector. By assumption, for every _i_, _s_ _<_ _i_ _≤_ _r_, there exist
nonnegative real numbers _λi,j_, 1 _≤_ _j_ _≤_ _s_, such that



(1.1) _**µ**_ _i_ =



_s_



_j_ =1



_λi,j_ _**µ**_ _j ._



Let us assume by contradiction that _**µ**_ 1 belongs to the convex cone spanned
by _**µ**_ 2 _, . . .,_ _**µ**_ _r_ . Then, there exist nonnegative real numbers _θ_ 2 _, . . ., θr_ such
that



_r_



_j_ =2



(1.2) _**µ**_ 1 =



_θj_ _**µ**_ _j ._



We deduce from (1.1) and (1.2) that



_**µ**_ 1 =


=


and hence

    
1 _−_



_r_



_i_ = _s_ +1



_s_



_j_ =2



_θj_ _**µ**_ _j_ +



_θiλi,_ 1



_r_



_i_ = _s_ +1


 


_θi_



_s_



_j_ =1



_λi,j_ _**µ**_ _j_




  
_θiλi,j_


 



- _r_

 

_i_ = _s_ +1



_θiλi,_ 1


 


_r_



_i_ = _s_ +1



_**µ**_ _j_



_s_



_j_ =2





_θj_ +



_**µ**_ 1 +



_r_



_i_ = _s_ +1



_**µ**_ 1 =



_s_



_i_ =2





_θj_ +



_θiλi,j_



_**µ**_ _j ._



On the one hand, if 1 _−_ [�] _[r]_



On the one hand, if 1 _−_ [�] _i_ = _s_ +1 _[θ][i][λ][i,]_ [1] _[>]_ [0][,] [then] _**[µ]**_ 1 [would] [belong] [to] [the]

convex cone generated by _**µ**_ 2 _, . . .,_ _**µ**_ _s_, which would contradict the fact that
_{_ _**µ**_ 1 _, . . .,_ _**µ**_ _s}_ is a basis of _C_ . On the other hand, if 1 _−_ [�] _[r]_ _i_ = _s_ +1 _[θ][i][λ][i,]_ [1] _[<]_ [0][,]



_{_ _**µ**_ 1 _, . . .,_ _**µ**_ _s}_ is a basis of _C_ . On the other hand, if 1 _−_ [�] _i_ = _s_ +1 _[θ][i][λ][i,]_ [1] _[<]_ [0][,]

since _**µ**_ 1 = 0, at least one of the coordinates of _**µ**_ 1 would be negative, which
is impossible. Hence 1 _−_ [�] _[r]_ _[θ][j][λ][i,]_ [1] [= 0] [and] [we] [deduce] [that]



_i_ = _s_ +1 _[θ][j][λ][i,]_ [1] [= 0] [and] [we] [deduce] [that]



_r_

    
(1.3) _θj_ +


_i_ = _s_ +1



_θiλi,j_ = 0 _,_ _∀j,_ 2 _≤_ _j_ _≤_ _s ._



Since all these numbers are nonnegative, we first observe that _θj_ = 0, for
every _j_ _∈{_ 2 _, . . ., s}_ . Since _**µ**_ 1 is nonzero, we infer from (1.2) the existence of
_i_ 0 _> s_ such that _θi_ 0 = 0. Then, we deduce from (1.3) that _λi_ 0 _,j_ = 0 for every
_j_ _∈{_ 2 _, . . ., s}_ . Thus, it follows from (1.1) that _**µ**_ _i_ 0 = _λi_ 0 _,_ 1 _**µ**_ 1, providing a
contradiction with the fact that _**µ**_ 1 _, . . .,_ _**µ**_ _r_ are pairwise linearly independent
over Q. This concludes the first part of the proof.


4 BORIS ADAMCZEWSKI AND COLIN FAVERJON


We now turn to the second part. Let _**λ**_ _∈_ N _[t]_ and Γ be a finite subset of
N _[t]_ . Let _d_ := inf _**κ**_ _∈C◦_ _|_ _**µ**_ 1 _−_ _**κ**_ _|_ denote the distance between _**µ**_ 1 and _C_ _[◦]_ . Since
we just proved that _**µ**_ 1 does not belong to _C_ _[◦]_, we easily deduce that _d_ _>_ 0.
Set

_B_ := max _{|_ _**γ**_ _|_ + _|_ _**λ**_ _|_ : _**γ**_ _∈_ Γ _} ._
Let _k_ _∈_ N be such that _**λ**_ + _k_ _**µ**_ 1 _∈_ Γ + _C_ _[◦]_ . Then


_**λ**_ + _k_ _**µ**_ 1 = _**γ**_ + _**µ**_ _,_

for some _**γ**_ _∈_ Γ and _**µ**_ _∈C_ _[◦]_ . Since _**µ**_ _/k_ _∈C_ _[◦]_, it follows that



_B_

_k_ _[≥]_ _[|]_ _**[γ]**_ _[ −]_ _k_ _**[λ]**_ _[|]_



_B_



=
_k_



_**µ**_
��� _**µ**_ 1 _−_ _k_



_≥_ _d_
���



and hence _k_ _≤_ _B/d_ . We deduce that

( _**λ**_ + N _**µ**_ 1) _∩_ (Γ + _C_ _[◦]_ ) _⊂{_ _**λ**_ + _k_ _**µ**_ 1 : 0 _≤_ _k_ _≤_ _B/d} ._


In particular, it is a finite set. 

_Proof_ _of_ _Lemma_ _A.5._ We argue by induction on _r_ . When _r_ = 1, there is
nothing to prove. We now assume that _r_ _≥_ 2 and that the result is proven
for _r −_ 1. Up to reordering the indices, we can assume that _{_ _**µ**_ 1 _, . . .,_ _**µ**_ _s}_ is
a basis of the cone _C_ spanned by _**µ**_ 1 _, . . .,_ _**µ**_ _r_, for some _s_ _≤_ _r_ . According to
our induction hypothesis, we only have to prove that


tr _._ degQ( _**z**_ )( _fi,j_ ( _**z**_ _**[µ]**_ _[i]_ ) : 1 _≤_ _i ≤_ _r,_ 1 _≤_ _j_ _≤_ _mi_ )

= tr _._ degQ( _z_ )( _f_ 1 _,j_ ( _z_ ) : 1 _≤_ _j_ _≤_ _m_ 1)

+ tr _._ degQ( _**z**_ )( _fi,j_ ( _**z**_ _**[µ]**_ _[i]_ ) : 2 _≤_ _i ≤_ _r,_ 1 _≤_ _j_ _≤_ _mi_ ) _._


We are going to prove the following stronger fact: for any _g_ 1( _z_ ) _, . . ., gm_ ( _z_ ) _∈_
Q[[ _z_ ]] that are linearly independent over Q( _z_ ), the power series

_g_ 1( _**z**_ _**[µ]**_ [1] ) _, . . ., gm_ ( _**z**_ _**[µ]**_ [1] ) _∈_ Q[[ _**z**_ ]]


are linearly independent over the ring A := Q[[ _**z**_ _**[µ]**_ [2] _, . . .,_ _**z**_ _**[µ]**_ _[r]_ ]][ _**z**_ ].


Let _g_ 1( _z_ ) _, . . ., gm_ ( _z_ ) _∈_ Q[[ _z_ ]] be linearly independent over Q( _z_ ) and let
us assume by contradiction that the series _g_ 1( _**z**_ _**[µ]**_ [1] ) _, . . ., gm_ ( _**z**_ _**[µ]**_ [1] ) are linearly
dependent over A. Then, there exist _h_ 1( _**z**_ ) _, . . ., hm_ ( _**z**_ ) _∈_ A, not all zero, such
that

(1.4) _h_ 1( _**z**_ ) _g_ 1( _**z**_ _**[µ]**_ [1] ) + _· · ·_ + _hm_ ( _**z**_ ) _gm_ ( _**z**_ _**[µ]**_ [1] ) = 0 _._

Let _C_ _[◦]_ denote the convex cone spanned by _**µ**_ 2 _, . . .,_ _**µ**_ _r_ . By definition of A,
there exists a finite set Γ _⊂_ N _[t]_ such that the support of each _hi_ ( _**z**_ ) is included
in Γ + _C_ _[◦]_ . Thus, we can write



_hi_ ( _**z**_ ) =




 

_**κ**_ _∈_ Γ+ _C_ _[◦]_



_hi,_ _**κz**_ _**[κ]**_ _,_ _∀i,_ 1 _≤_ _i ≤_ _m._



We also set _hi,_ _**κ**_ := 0 when _**κ**_ _∈/_ Γ + _C_ _[◦]_ . Considering the equivalence relation
on N _[t]_ defined by _**λ**_ 1 _∼_ _**λ**_ 2 if _**λ**_ 1 _−_ _**λ**_ 2 _∈_ Z _**µ**_ 1, we can defined a set Λ _⊂_ N _[t]_

by picking the vector of smallest norm in each equivalence class, so that N _[t]_



can be written as the disjoint union [�] _**λ**_ _∈_ Λ [(] _**[λ]**_ [ +][ N] _**[µ]**_ 1 [)][.] [For] [every] _**[λ]**_ _[∈]_ [Λ][,] [set]

Γ _**λ**_ := (Γ + _C_ _[◦]_ ) _∩_ ( _**λ**_ + N _**µ**_ 1). It follows from Lemma A.6 that all the sets
Γ _**λ**_ are finite. Since the sets Γ _**λ**_, _**λ**_ _∈_ Λ, form a partition of Γ + _C_ _[◦]_, and


ADDENDUM TO: MAHLER’S METHOD IN SEVERAL VARIABLES 5


since every element of Γ _**λ**_ can be written _**λ**_ + _n_ _**µ**_ 1 for some _n_ _∈_ N, we have
a decomposition of the form



_hi_ ( _**z**_ ) =






_**λ**_ _∈_ Λ



_**z**_ _**[λ]**_ _ai,_ _**λ**_ ( _**z**_ _**[µ]**_ [1] ) _,_ _∀i,_ 1 _≤_ _i ≤_ _m,_



where _ai,_ _**λ**_ ( _z_ ) := [�] _n_ _[∞]_ =0 _[h][i,]_ _**[λ]**_ [+] _[n]_ _**[µ]**_ 1 _[z][n]_ [.] Since all the sets Γ _**λ**_ are finite, the

_ai,_ _**λ**_ ( _z_ ) are in fact polynomials. Since the sets _**λ**_ + N _**µ**_ 1, _**λ**_ _∈_ Λ, are disjoint,
identifying the powers of _**z**_ that belong to _**λ**_ + N _**µ**_ 1 in (1.4) leads to



_m_



_i_ =1



_ai,_ _**λ**_ ( _z_ ) _gi_ ( _z_ ) = 0 _,_ _∀_ _**λ**_ _∈_ Λ _._



Since the power series _g_ 1( _z_ ) _, . . ., gm_ ( _z_ ) are linearly independent over Q( _z_ ),
we deduce that _ai,_ _**λ**_ ( _z_ ) = 0 for every pair ( _i,_ _**λ**_ ) _∈{_ 1 _, . . ., m} ×_ Λ. Hence
_hi_ ( _**z**_ ) = 0 for all _i ∈{_ 1 _, . . ., m}_, which provides a contradiction. 

1.2. **Existence of a suitable linear Mahler system.** The following proposition ensures the existence of suitable linear Mahler systems in several variables that will be used to deduce Theorem A.1 from the main results of

[2].


**Proposition** **A.7.** _Let_ _q_ _≥_ 2 _be_ _an_ _integer,_ _α_ 1 _, . . ., αr_ _∈_ Q _be_ _pairwise_
_multiplicatively_ _independent,_ 0 _<_ _|αi|_ _<_ 1 _and,_ _for_ _every_ _i,_ 1 _≤_ _i_ _≤_ _r,_
_fi_ ( _z_ ) _∈_ Q[[ _z_ ]] _be_ _an_ _Mq-function_ _that_ _is_ _well_ _defined_ _at_ _αi._ _Then_ _there_ _exist_

~~_t_~~

_a positive integer t, a positive integer ℓ, a point_ _**β**_ _∈_ Q _, a matrix T_ _∈Mt_ (N) _,_

_some_ _vectors_ _**µ**_ 1 _, . . .,_ _**µ**_ _r_ _∈_ N _[t]_ _,_ _and_ _for_ _every_ _i,_ 1 _≤_ _i ≤_ _r,_ _roots_ _of_ _unity_ _ζi,_ _a_
_positive_ _integer_ _mi_ _and_ _some_ _Mq-functions_ _gi,_ 1( _z_ ) _, . . ., gi,mi_ ( _z_ ) _∈_ Q[[ _z_ ]] _such_
_that_ _the_ _following_ _hold._

(a) _For_ _every_ _i ∈{_ 1 _, . . ., r},_ _αi_ = _ζi_ _**β**_ _**[µ]**_ _[i]_ _._
(b) _For_ _every_ _i ∈{_ 1 _, . . ., r},_ _fi_ ( _αi_ ) = _gi,_ 1( _**β**_ _**[µ]**_ _[i]_ ) _._

(c) _For_ _every_ _i_ _∈{_ 1 _, . . ., r},_ _gi,_ 1( _z_ ) _, . . ., gi,mi_ ( _z_ ) _are_ _related_ _by_ _a_ _q_ _[ℓ]_ _-_

_Mahler_ _system_ _and_ _**β**_ _**[µ]**_ _[i]_ _is_ _regular_ _w.r.t._ _this_ _system._
(d) _The_ _functions_ _gi,j_ ( _**z**_ _**[µ]**_ _[i]_ ) _,_ 1 _≤_ _i_ _≤_ _r,_ 1 _≤_ _j_ _≤_ _mi_ _are_ _related_ _by_ _a_ _T_ _-_

_Mahler_ _system,_ _where_ _**z**_ = ( _z_ 1 _, . . ., zt_ ) _is_ _a_ _vector_ _of_ _indeterminates._
(e) _The_ _pair_ ( _T,_ _**β**_ ) _is_ _admissible_ _and_ _the_ _point_ _**β**_ _is_ _regular_ _w.r.t._ _this_

_system._
(f) _The_ _spectral_ _radius_ _of_ _T_ _is_ _equal_ _to_ _q_ _[ℓ]_ _._
(g) _The_ _vectors_ _**µ**_ 1 _, . . .,_ _**µ**_ _r_ _are_ _pairwise_ _linearly_ _independent_ _over_ Q _._


_Proof._ We first infer from Lemma A.3 the existence of a positive integer
_t_, multiplicatively independent algebraic numbers _β_ 1 _, . . ., βt_, 0 _<_ _|βj|_ _<_ 1,
1 _≤_ _j_ _≤_ _t_, roots of unity _ζ_ 1 _, . . ., ζr_ and nonnegative integers _µi,j_, 1 _≤_ _i ≤_ _r_,
1 _≤_ _j_ _≤_ _t_, such that



_αi_ = _ζi_



_t_



_j_ =1



_βj_ _[µ][i,j]_ _,_ _∀i,_ 1 _≤_ _i ≤_ _r ._



Setting _**β**_ := ( _β_ 1 _, . . ., βt_ ) and _**µ**_ _i_ := ( _µi,_ 1 _, . . ., µi,t_ ), we get that (a) is satisfied.
By Lemma A.4, each _fi_ ( _ζiz_ ) is an _Mq_ -function. Applying [2, Lemma 11.1]
to the functions _fi_ ( _ζiz_ ) and the points _ζi_ _[−]_ [1] _αi_ = _**β**_ _**[µ]**_ _[i]_, we can find, for ev
ery _i_ _∈{_ 1 _, . . ., r}_, some _Mq_ -functions _gi,_ 1( _z_ ) _, . . ., gi,mi_ ( _z_ ) related by some


6 BORIS ADAMCZEWSKI AND COLIN FAVERJON


_q_ _[ℓ][i]_ -Mahler system with respect to which _**β**_ _**[µ]**_ _[i]_ is a regular point and such
that _gi,_ 1( _**β**_ _**[µ]**_ _[i]_ ) = _fi_ ( _αi_ ), so that (b) holds. Iterating each one of these systems an appropriate number of times if necessary, we can further assume
that the integers _ℓi_, 1 _≤_ _i_ _≤_ _r_, are all equal to some common integer, say
_ℓ_ . Hence (c) is satisfied. Let _A_ 1( _z_ ) _, . . ., Ar_ ( _z_ ) denote the matrices associated with each of these Mahler systems. Let _**z**_ := ( _z_ 1 _, . . ., zt_ ) be a vector of indeterminates and let _B_ ( _**z**_ ) denote the block-diagonal matrix with
blocks _A_ 1( _**z**_ _**[µ]**_ [1] ) _, . . ., Ar_ ( _**z**_ _**[µ]**_ _[r]_ ). Set _T_ := _q_ _[ℓ]_ I _t_ . By construction, the functions
_gi,j_ ( _**z**_ _**[µ]**_ _[i]_ ), 1 _≤_ _i_ _≤_ _r_, 1 _≤_ _j_ _≤_ _mi_, are related by the _T_ -Mahler system associated with the matrix _B_ ( _**z**_ ), which proves (d). Since, for every _i_, _**β**_ _**[µ]**_ _[i]_ is
regular w.r.t. the _q_ _[ℓ]_ -Mahler system associated with the matrix _Ai_ ( _z_ ), the
point _**β**_ is regular w.r.t. the _T_ -Mahler system with matrix _B_ ( _**z**_ ). Furthermore, since the coordinates of _**β**_ are multiplicatively independent and of
modulus smaller that 1, it follows from [2, Theorem 5.9] that ( _T,_ _**β**_ ) is admissible, hence (e) is satisfied. Since _T_ = _q_ _[ℓ]_ I _t_, (f) also holds true. Finally,
since the numbers _α_ 1 _, . . ., αr_ are pairwise multiplicatively independent, so
are the numbers _**β**_ _**[µ]**_ [1] _, . . .,_ _**β**_ _**[µ]**_ _[r]_ . Thus, the vectors _**µ**_ 1 _, . . .,_ _**µ**_ _r_ are pairwise
linearly independent over Q, which proves (g). 

1.3. **Proof** **of** **Theorem** **A.1.** We are now ready to prove our main result.
We assume that none of the complex numbers _f_ 1( _α_ 1) _, . . ., fr_ ( _αr_ ) belongs to
K, so that it remains to prove that they are algebraically independent over
Q. We first notice that, according to [1, Corollaire 1.8], this assumption
implies that the numbers _f_ 1( _α_ 1) _, . . ., fr_ ( _αr_ ) are all transcendental.

Let us divide the natural numbers 1 _, . . ., r_ into _s_ classes _I_ 1 _, . . ., Is_, such
that _i_ and _j_ belong to the same class if and only if _qi_ and _qj_ are multiplicatively dependent. Since an _Mq_ -function is also an _Mqk_ -function for every integer _k_ _≥_ 1, we can assume without any loss of generality that _qi_ = _qj_ := _ρk_
whenever _i_ and _j_ belong to the same class _Ik_ . Set _E_ := _{f_ 1( _α_ 1) _, . . ., fr_ ( _αr_ ) _}_
and _Ek_ := _{fi_ ( _αi_ ) : _i ∈Ik}_, 1 _≤_ _k_ _≤_ _s_ .


For each _k_ _∈{_ 1 _, . . ., s}_, we consider the Mahler system given by Proposition A.7 when applied with _q_ = _ρk_ and with the pairs ( _fi_ ( _z_ ) _, αi_ ), _i_ _∈Ik_ .
Let _**β**_ _k,_ ( _**µ**_ _i_ ) _i∈Ik_ _, Tk,_ _**z**_ _k,_ ( _gi,j_ ( _z_ )) _i∈Ik,_ 1 _≤j≤mi_ and _Bk_ ( _**z**_ _k_ ) denote, respectively,
the corresponding algebraic point, vectors of nonnegative integers, transformation, vector of indeterminates, family of _Mρk_ -functions and matrix associated with the corresponding _Tk_ -Mahler system. Proposition A.7 ensures
that each pair ( _Tk,_ _**β**_ _k_ ) is admissible and that the point _**β**_ _k_ is regular w.r.t.
the _Tk_ -Mahler system associated with the matrix _Bk_ ( _**z**_ _k_ ). Since the numbers
_ρ_ 1 _, . . ., ρs_ are pairwise multiplicatively independent, Condition (f) of Proposition A.7 further implies that the spectral radii of _T_ 1 _, . . ., Ts_ are pairwise
multiplicatively independent. Thus, we can apply [2, Corollary 3.9] to these
_s_ Mahler systems. We deduce that



(1.5) tr _._ degQ ~~(~~ _E_ ) =



_s_



_k_ =1



tr _._ degQ ~~(~~ _Ek_ ) _._



Now, let us fix _k_ _∈{_ 1 _, . . ., s}_ and set _Fk_ := _{gi,j_ ( _**β**_ _**[µ]**_ _k_ _[i]_ [)] [:] _[i][ ∈I][k][,]_ [1] _[ ≤]_ _[j]_ _[≤]_ _[m][i][}]_

and



_Fk,i_ := _{_ ( _gi,j_ ( _**β**_ _**[µ]**_ _k_ _[i]_ [)] [:] [1] _[ ≤]_ _[j]_ _[≤]_ _[m][i][}][,]_ _i ∈Ik ._


ADDENDUM TO: MAHLER’S METHOD IN SEVERAL VARIABLES 7


Applying [2, Corollary 3.5] to the _Tk_ -Mahler system associated with the
matrix _Bk_ ( _**z**_ _k_ ), we obtain that

tr _._ degQ ~~(~~ _Fk_ ) = tr _._ degQ( _**z**_ _k_ )( _gi,j_ ( _**z**_ _**[µ]**_ _k_ _[i]_ [)] [:] _[i][ ∈I][k][,]_ [1] _[ ≤]_ _[j]_ _[≤]_ _[m][i]_ [)] _[ .]_

Since Condition (g) of Proposition A.7 ensures that the vectors _**µ**_ _i_, _i_ _∈Ik_,
are pairwise linearly independent over Q, it follows from Lemma A.5 that

tr _._ degQ( _**z**_ _k_ )( _gi,j_ ( _**z**_ _**[µ]**_ _k_ _[i]_ [)] [:] _[i][ ∈I][k][,]_ [1] _[ ≤]_ _[j]_ _[≤]_ _[m][i]_ [)]



=






_i∈Ik_



tr _._ degQ( _z_ )( _gi,j_ ( _z_ ) : 1 _≤_ _j_ _≤_ _mi_ ) _._



For each _i ∈Ik_, we infer from Condition (c) of Proposition A.7 that we can
apply [2, Corollary 3.5] to the Mahler system connecting _gi,_ 1( _z_ ) _, . . ., gi,mi_ ( _z_ )
at the regular point _**β**_ _**[µ]**_ _k_ _[i]_ [.] [We] [obtain] [that]

tr _._ degQ( _z_ )( _gi,j_ ( _z_ ) : 1 _≤_ _j_ _≤_ _mi_ ) = tr _._ degQ ~~(~~ _Fk,i_ ) _._


Combining these three identities, we get that



(1.6) tr _._ degQ ~~(~~ _Fk_ ) =






_i∈Ik_



tr _._ degQ ~~(~~ _Fk,i_ ) _._



We infer from Condition (b) of Proposition A.7 that _fi_ ( _αi_ ) _∈Fk,i_, so that
_Fk_ = _∪i∈Ik_ _Fk,i_ and _Ek_ = _∪i∈Ik_ _fi_ ( _αi_ ). Then, it follows from [2, Lemma 10.3]
and (1.6) that




  
tr _._ degQ ~~(~~ _Ek_ ) =

_i∈Ik_



tr _._ degQ ~~(~~ _fi_ ( _αi_ )) _._



Since _fi_ ( _αi_ ) is transcendental for all _i_, we have tr _._ degQ( _fi_ ( _αi_ )) = 1 and we
deduce that tr _._ degQ ~~(~~ _Ek_ ) = Card( _Ik_ ). Then, it follows from (1.5) that



tr _._ degQ ~~(~~ _E_ ) =



_s_



_k_ =1



Card( _Ik_ ) = _r ._



Hence the numbers _f_ 1( _α_ 1) _, . . ., fr_ ( _αr_ ) are algebraically independent over Q,
just as we wanted. 

References


[1] B. Adamczewski et C. Faverjon, _Méthode_ _de_ _Mahler:_ _relations_ _linéaires,_ _transcen-_

_dance_ _et_ _applications_ _aux_ _nombres_ _automatiques_, Proc. London Math. Soc. **115**
(2017), 55–90.

[2] B. Adamczewski, C. Faverjon, _Mahler’s_ _method_ _in_ _several_ _variables_ _and_ _finite_ _au-_

_tomata_, to appear in Ann. of Math. (2024), 66 pp.

[3] J. H. Loxton and A. J. van der Poorten, _Algebraic_ _independence_ _properties_ _of_ _the_

_Fredholm_ _series_, J. Austral. Math. Soc. **26** (1978), 31–45.

[4] Ku. Nishioka, Mahler functions and transcendence, Lecture Notes in Math. **1631**,

Springer-Verlag, Berlin, 1997.


Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut

Camille Jordan, F-69622 Villeurbanne Cedex, France


_Email_ _address_ : `boris.adamczewski@math.cnrs.fr`


Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut

Camille Jordan, F-69622 Villeurbanne Cedex, France


_Email_ _address_ : `colin.faverjon@riseup.net`


