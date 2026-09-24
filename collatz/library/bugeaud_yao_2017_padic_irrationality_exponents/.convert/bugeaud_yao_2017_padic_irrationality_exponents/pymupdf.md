**Hankel** **determinants,** **Pad´e** **approximations,**
**and** **irrationality** **exponents** **for** _p_ **-adic** **numbers**


_Yann_ _BUGEAUD_ _and_ _Jia-Yan_ _YAO_


**Abstract** . The irrationality exponent of an irrational _p_ -adic number _ξ_, which measures

the approximation rate of _ξ_ by rational numbers, is in general very difficult to compute

explicitly. In this work, we shall show that the irrationality exponents of large classes

of automatic _p_ -adic numbers and Mahler _p_ -adic numbers (which are transcendental)

are exactly equal to 2. Our classes contain the Thue–Morse–Mahler _p_ -adic numbers,

the regular paperfolding _p_ -adic numbers, the Stern _p_ -adic numbers, among others.


**1.** **Introduction** **and** **results**


By Roth’s Theorem the irrationality exponent of any irrational algebraic real number is equal to 2. However, it is in general a very difficult
problem to determine the irrationality exponent of a given transcendental
real number, unless its continued fraction expansion is known. Recently,
a method based on Pad´e approximants was developed in [Bu11] and generalized in several subsequent works; see [BHWY15] and the references
given therein. In the present work we shall show that this method can
be also used to estimate the irrationality exponent of special classes of
transcendental _p_ -adic numbers.

Fix _p_ a prime number. We denote by Q _p_ the field of _p_ -adic numbers,
and by _| · |p_ the _p_ -adic absolute value normalized such that _|p|p_ = 1 _/p_
(for basic properties about _p_ -adic numbers, see for example [Sc06]). The
irrationality exponent of a _p_ -adic irrational number _ξ_, denoted by _µ_ ( _ξ_ ), is
the supremum of the real numbers _µ_ such that the inequality



_r_
_ξ −_
���� _s_



���� _p_



1
_<_
( _H_ ( _r, s_ )) _[µ]_



has infinitely many solutions in integers _r, s_ with _s_ _>_ 0, where we have
set _H_ ( _r, s_ ) = max _{|r|, |s|}_ . It follows from a _p_ -adic version of Dirichlet’s
theorem that the irrationality exponent of any irrational element of Q _p_
is at least equal to 2. By the _p_ -adic analogue of Roth’s theorem (see
for example [Ma61]), the irrationality exponent of any irrational algebraic
_p_ -adic number is equal to 2.


_Key_ _words_ _and_ _phrases._ Hankel determinant, automatic sequence, Thue-Morse sequence, periodicity, regular paperfolding sequence, Stern sequence, irrationality exponent


_Mathematics_ _Subject_ _Classifications._ 05A10, 05A15, 11B50, 11B85, 11J72, 11J82.


1


In the real case one can easily construct, by means of the theory of
continued fractions, explicit examples of real numbers with any given irrationality exponent greater than or equal to 2. However, it seems that
such constructions cannot be transposed to the _p_ -adic setting. So, we have
to use metric Diophantine approximation to prove that there exist _p_ -adic
numbers with any prescribed irrationality exponent greater than or equal
to 2; see Section 9.3 of [Bu04]. When one looks for explicit examples, it
is tempting to consider, for any real number _c ≥_ 2, the _p_ -adic number



_p_ _[⌊][c][k][⌋]_ _,_



_ξc_ =






_k≥_ 1



where _⌊·⌋_ denotes the integer part function. By truncating the expansion
of _ξc_, one can easily get that _µ_ ( _ξc_ ) _≥_ _c_ . And tria _√_ ngle inequalities show
that this inequality is indeed an equality if _c ≥_ (3+ 5) _/_ 2. In the real case,



_√_



that this inequality is indeed an equality if _c ≥_ (3+ 5) _/_ 2. In the real case,

a similar example has been considered in [Bu08] (see also Section 7.6 in

[Bu12]), where continued fractions are used to prove that the irrationality
exponent of [�] _k≥_ 1 [2] _[−⌊][c][k][⌋]_ [(which can be viewed as the real analogue of] _[ ξ][c]_ [)]



exponent of [�] _k≥_ 1 [2] _[−⌊][c][k][⌋]_ [(which can be viewed as the real analogue of] _[ ξ][c]_ [)]

is equal to _c_ for any _c ≥_ 2. As far as we are awar _√_ e, the exact value of _µ_ ( _ξc_ )
is not yet known when _c_ satisfies 2 _≤_ _c <_ (3 + 5) _/_ 2.



_√_



is not yet known when _c_ satisfies 2 _≤_ _c <_ (3 + 5) _/_ 2.

Actually, there are very few concrete examples of transcendental _p_ -adic
numbers whose irrationality exponent is known. One can mention MatalaAho’s paper [Mata93]: the numbers



_RR_ ( _p_ ) =



_∞_



_k_ =0



(1 _−_ _p_ [5] _[k]_ [+2] )(1 _−_ _p_ [5] _[k]_ [+3] )
(1 _−_ _p_ [5] _[k]_ [+1] )(1 _−_ _p_ [5] _[k]_ [+4] )



he considers have irrationality exponent equal to 2, however, they are not
proved to be transcendental. For more examples on _p_ -adic numbers with
irrationality exponent equal to 2, the reader can consult the work [MM09]
of Matala-Aho and Merila.

The goal of the present paper is to present explicit examples of transcendental _p_ -adic numbers whose irrationality exponent is equal to 2, with
a special attention to automatic _p_ -adic numbers.

A _p_ -adic number _ξ_ is automatic if there exist two integers _k, b_ _≥_ 2
such that the _b_ -adic expansion of _ξ_ is _k_ -automatic, where _b_ = _p_ _[w]_ and _w_
is a positive integer. This means that, if we write _ξ_ = [�] _a_ ( _n_ ) _b_ _[n]_ with



_a_ ( _n_ ) _b_ _[n]_ with



_n≥_ 0



_a_ ( _n_ ) _∈_ Z ( _n ≥_ 0) and 0 _≤_ _a_ ( _n_ ) _< b_ ( _n ≥_ 0), then the set of subsequences



�� _a_ ( _k_ _[r]_ _n_ + _s_ ) _[r]_ _[≥]_ [0] _[,]_ [0] _[ ≤]_ _[s < k][r]_ [�]

_n≥_ 0 _[|]_



is finite (For more on automatic sequences, see for example Allouche [Al87]
and also the book of Allouche and Shallit [AS03]). By following the proof


2


of Theorem 6 in [AB07], one can show that an automatic _p_ -adic number
is either rational or transcendental. We have thus a large family of “simple” transcendental _p_ -adic numbers, and one can then try to determine
their irrationality exponents. In the present paper we do not restrict our
attention to automatic numbers and take a more general point of view.

Mahler’s method [Ma29, Ma30a, Ma30b] is a method in transcendence
theory whereby one uses a function _F_ ( _z_ ) _∈_ Z[[ _z_ ]] that satisfies a functional
equation of the form



_n_



_i_ =0



_Pi_ ( _z_ ) _F_ ( _z_ _[d][i]_ ) = 0 _,_



for some integers _n_ _≥_ 1 and _d_ _≥_ 2, and polynomials _P_ 0( _z_ ) _, . . ., Pn_ ( _z_ )
in Z[ _x_ ] with _P_ 0( _z_ ) _Pn_ ( _z_ ) = 0, to give results about the nature of the _p_ adic numbers _F_ ( _b_ ), where, as above, _b_ is an integer power of _p_ . We refer
to such numbers _F_ ( _b_ ) as _Mahler_ _p-adic_ _numbers_ . It is well known that
automatic _p_ -adic numbers are special cases of Mahler _p_ -adic numbers (see
for example [Be94, Theorem 1]).

From now on, we concentrate our attention on a special type of Mahler
equation. Let _d ≥_ 2 be an integer, ( _cm_ ) _m≥_ 0 an integer sequence, and set



_f_ ( _z_ ) =





_cmz_ _[m]_ _._


_m≥_ 0



Suppose that there exist _A_ ( _z_ ), _B_ ( _z_ ), _C_ ( _z_ ), _D_ ( _z_ ) _∈_ Z[ _z_ ] such that




_[A]_ [(] _[z]_ [)] _[C]_ [(] _[z]_ [)]

_B_ ( _z_ ) [+] _D_ ( _z_ )



(1 _._ 1) _f_ ( _z_ ) = _[A]_ [(] _[z]_ [)]



_D_ ( _z_ ) _[f]_ [(] _[z][d]_ [)] _[.]_



Under various assumptions on these polynomials, we shall show that, for
every integer _w_ _≥_ 1, the irrationality exponent of the _p_ -adic number _f_ ( _p_ _[w]_ )
is equal to 2. A precise statement is given in Theorem 3.1. We display
several consequences of this result in Section 4. Among them is Theorem
1.1 below, which is the _p_ -adic analogue of the main result of [Bu11].
Recall here that the Thue–Morse sequence ( _tn_ ) _n≥_ 0 on _{_ 0 _,_ 1 _}_ is defined
recursively by _t_ 0 = 0, _t_ 2 _n_ = _tn_, and _t_ 2 _n_ +1 = 1 _−tn_ for all integers _n ≥_ 0. It
is 2-automatic but not ultimately periodic (see for example [AS03]), thus
all the _p_ -adic numbers _tnp_ _[wn]_ are transcendental.

[�]



_tnp_ _[wn]_ are transcendental.



_n≥_ 0



**Theorem** **1.1.** _Let_ ( _tn_ ) _n≥_ 0 _denote the Thue–Morse sequence over {_ 0 _,_ 1 _}._
_Let_ _p_ _be_ _a_ _prime_ _number_ _and w_ _a_ _positive_ _integer._ _Then,_ _the_ _irrationality_
_exponent_ _of_ _the_ _p-adic_ _number_ _tnp_ _[wn]_ _is_ _equal_ _to_ 2 _._

[�]



_tnp_ _[wn]_ _is_ _equal_ _to_ 2 _._



_n≥_ 0



The proofs of our theorems essentially follow the same lines as the
proofs of the corresponding statements in the real case (see [BHWY15]).


3


However, there is an extra difficulty to overcome, since we do not know
the exact degrees of the polynomials giving the Pad´e approximants to the
power series _f_ which satisfies (1.1).


**2.** **Auxiliary** **results**


The following result is the _p_ -adic analogue of Lemma 4.1 in [AR09].


**Lemma** **2.1.** _Let ξ_ _be an element of_ Q _p._ _Let λ,_ _κ,_ _and θ_ _be real numbers_
_such_ _that_ 0 _<_ _λ_ _≤_ _κ_ _and_ _θ_ _≥_ 1 _._ _Suppose_ _that_ _there_ _exist_ _a_ _sequence_
( _rn/sn_ ) _n≥_ 1 _of_ _rational numbers and_ _positive_ _numerical constants c_ 0 _, c_ 1 _, c_ 2
_such_ _that,_ _for_ _all_ _integers_ _n ≥_ 1 _,_ _we_ _have_


_H_ ( _rn, sn_ ) _< H_ ( _rn_ +1 _, sn_ +1) _≤_ _c_ 0( _H_ ( _rn, sn_ )) _[θ]_ _,_



_c_ 1

_[≤]_
( _H_ ( _rn, sn_ )) [1+] _[κ]_



_rn_
_ξ −_
��� _sn_



_c_ 2
��� _p_ _[≤]_ ( _H_ ( _rn, sn_ )) [1+] _[λ]_ _[.]_



_Then_ _we_ _have_ _µ_ ( _ξ_ ) _≤_ (1 + _κ_ ) _θ/λ._


_Proof_ . Let _r/s_ be a rational number with _H_ ( _r, s_ ) large enough. Then
there exists a unique integer _n_ = _n_ ( _r, s_ ) _≥_ 2 such that


_H_ ( _rn−_ 1 _, sn−_ 1) _<_ (4 _c_ 2 _H_ ( _r, s_ )) [1] _[/λ]_ _≤_ _H_ ( _rn, sn_ ) _._




_[r]_ _[r][n]_

_s_ [=] _sn_



If _[r]_




_[n]_ [then] [we] [obtain]

_sn_ [,]



_c_ 2

_−_
( _H_ ( _rn, sn_ )) [1+] _[λ]_



_r_
_ξ −_
��� _s_



��� _p_ _[≥]_



��� _p_ _[≥]_ _[|][rs][n]_ _|ss_ _[ −]_ _n_ _[sr]_ _|p_ _[n][|][p]_



_rn_
_ξ −_
��� _sn_



��� _rs_ _[−]_ _s_ _[r][n]_ _n_



��� _p_ _[−]_



1 _c_ 2
_≥_
_|rsn −_ _srn|_ _[−]_ ( _H_ ( _rn, sn_ )) [1+] _[λ]_

1 1
_≥_
2 _H_ ( _r, s_ ) _H_ ( _rn, sn_ ) _[−]_ 4 _H_ ( _r, s_ ) _H_ ( _rn, sn_ )

1
=
4 _H_ ( _r, s_ ) _H_ ( _rn, sn_ ) _[,]_


for we have _H_ ( _rn, sn_ ) _≥_ (4 _c_ 2 _H_ ( _r, s_ )) [1] _[/λ]_ . But


(2 _._ 1) _H_ ( _rn, sn_ ) _≤_ _c_ 0( _H_ ( _rn−_ 1 _, sn−_ 1)) _[θ]_ _< c_ 0(4 _c_ 2) _[θ/λ]_ ( _H_ ( _r, s_ )) _[θ/λ]_ _,_


thus, by using that 0 _< λ ≤_ _κ_ and _θ_ _≥_ 1, we obtain



_r_
_ξ −_
��� _s_



1 1
��� _p_ _[≥]_ _c_ 3( _H_ ( _r, s_ )) [1+] _[θ/λ]_ _[≥]_ _c_ 3( _H_ ( _r, s_ )) [(1+] _[κ]_ [)] _[θ/λ]_ _[,]_



where we have put _c_ 3 = 4 _c_ 0(4 _c_ 2) _[θ/λ]_ .


4


_[r]_ _[r][n]_

_s_ [=] _sn_



If _[r]_




_[n]_ [then] [we] [deduce] [from] [(2.1)] [that]
_s_ [=] _sn_ [,]

_r_ _rn_ _c_ 1
_ξ −_ _ξ −_
��� _s_ ��� _p_ [=] ��� _sn_ ��� _p_ _[≥]_ ( _H_ ( _rn, sn_ )) [1+] _[κ]_



_c_ 1 1
��� _p_ _[≥]_ ( _H_ ( _rn, sn_ )) [1+] _[κ]_ _[≥]_ _c_ 4( _H_ ( _r, s_ )) [(1+] _[κ]_ [)] _[θ/λ]_ _[,]_



��� _p_ [=]



_rn_
_ξ −_
��� _sn_



where we have set _c_ 4 = _c_ _[−]_ 1 [1] _[c]_ 0 [1+] _[κ]_ (4 _c_ 2) [(1+] _[κ]_ [)] _[θ/λ]_ .

By the definition of _µ_ ( _ξ_ ), we obtain finally _µ_ ( _ξ_ ) _≤_ (1 + _κ_ ) _θ/λ_ .



Below we summarize several basic facts on Pad´e approximation. For
more details, we refer the reader to [Br80, BG96].


Let F be a field and _z_ be an indeterminate over F. For any sequence
**c** = ( _cm_ ) _m≥_ 0 of elements in F, we put _f_ = _f_ ( _z_ ) = _cmz_ _[m]_, and call it

[�]

_m≥_ 0

the generating function of **c** . For all integers _n ≥_ 1 and _k_ _≥_ 0, the Hankel
determinant of the power series _f_ (or of the sequence **c** ) is defined by



_cmz_ _[m]_, and call it



_m≥_ 0



_ck_ _ck_ +1 _. . ._ _ck_ + _n−_ 1
_ck_ +1 _ck_ +2 _. . ._ _ck_ + _n_
... ... ... ...
_ck_ + _n−_ 1 _ck_ + _n_ _. . ._ _ck_ +2 _n−_ 2



��������



_Hn_ [(] _[k]_ [)][(] _[f]_ [) :=]



��������



_∈_ F _._



By convention, we put _H_ [(] _[k]_ [)]



By convention, we put _H_ 0 [(] _[f]_ [) = 1,] [for] [all] [integers] _[k]_ _[≥]_ [0.] [For] [all] [integers]

_n_ _≥_ 0, write _Hn_ ( _f_ ) := _Hn_ [(0)][(] _[f]_ [).] [The] [sequence] _[H]_ [(] _[f]_ [)] [:=] [(] _[H]_ _n_ [(] _[f]_ [))] _n≥_ 0 [is]



_n_ _≥_ 0, write _Hn_ ( _f_ ) := _Hn_ [(] _[f]_ [).] [The] [sequence] _[H]_ [(] _[f]_ [)] [:=] [(] _[H]_ _n_ [(] _[f]_ [))] _n≥_ 0 [is]

called the _sequence_ _of_ _the_ _Hankel_ _determinants_ of _f_ .

Let _r, s ≥_ 0 be integers. By definition, the Pad´e approximant [ _r/s_ ] _f_ ( _z_ )
to _f_ is the rational fraction _P_ ( _z_ ) _/Q_ ( _z_ ) in F[[ _z_ ]] such that

deg( _P_ ) _≤_ _r,_ deg( _Q_ ) _≤_ _s,_ and _f_ ( _z_ ) _−_ _[P]_ [(] _[z]_ [)]

_Q_ ( _z_ ) [=] _[ O]_ [(] _[z][r]_ [+] _[s]_ [+1][)] _[.]_


The pair ( _P, Q_ ) has no reason to be unique, but the fraction _P_ ( _z_ ) _/Q_ ( _z_ )
is unique (see [Br80, p. 35]). Moreover, if we assume that _P_ and _Q_ are
coprime, then we have _Q_ (0) = 0.

If there exists an integer _k_ _≥_ 1 such that _Hk_ ( _f_ ) is nonzero, then we
know that the Pad´e approximant [ _k −_ 1 _/k_ ] _f_ ( _z_ ) exists and we have

_f_ ( _z_ ) _−_ [ _k −_ 1 _/k_ ] _f_ ( _z_ ) = _[H][k]_ [+1][(] _[f]_ [)]

_Hk_ ( _f_ ) _[z]_ [2] _[k]_ [ +] _[ O]_ [(] _[z]_ [2] _[k]_ [+1][)] _[.]_


This formula is of little help if _Hk_ +1( _f_ ) = 0. But even in this case, we
still have the following fundamental result (for the proof, see [BHWY15]).


**Theorem 2.2.** _With the same notation as above, suppose that there exist_
_two integers ℓ, k_ _such that ℓ> k_ _≥_ 1 _and Hℓ_ ( _f_ ) _Hk_ ( _f_ ) = 0 _._ _Then the Pad´e_
_approximant_ [ _k−_ 1 _/k_ ] _f_ ( _z_ ) _exists, and there exist a nonzero element hk_ _in_ F
_and_ _an_ _integer_ _k_ _[′]_ _such_ _that_ _k_ _≤_ _k_ _[′]_ _< ℓ_ _and_

_f_ ( _z_ ) _−_ [ _k −_ 1 _/k_ ] _f_ ( _z_ ) = _hk z_ _[k]_ [+] _[k][′]_ + _O_ ( _z_ _[k]_ [+] _[k][′]_ [+1] ) _._


5


**3.** **Irrationality** **exponent** **with** **Hankel** **determinants**


In this section, we shall use Hankel determinants to bound from above
the irrationality exponent of _p_ -adic transcendental numbers, which are
values at integer powers of _p_ of power series satisfying a functional equation
of a special type.


**Theorem 3.1.** _Let p be a prime number, w a positive integer, and b_ = _p_ _[w]_ _._



_Let_ ( _cm_ ) _m≥_ 0 _be_ _an_ _integer_ _sequence_ _and_ _f_ ( _z_ ) =



+ _∞_



_m_ =0



_cmz_ _[m]_ _._ _Suppose_ _that_



_there_ _exist_ _an_ _integer_ _d ≥_ 2 _and_ _A_ ( _z_ ) _, B_ ( _z_ ) _, C_ ( _z_ ) _, D_ ( _z_ ) _∈_ Z[ _z_ ] _such_ _that_




_[A]_ [(] _[z]_ [)] _[C]_ [(] _[z]_ [)]

_B_ ( _z_ ) [+] _D_ ( _z_ )



(3 _._ 1) _f_ ( _z_ ) = _[A]_ [(] _[z]_ [)]



_D_ ( _z_ ) _[f]_ [(] _[z][d]_ [)]



_and_ _B_ ( _b_ _[d][m]_ ) _C_ ( _b_ _[d][m]_ ) _D_ ( _b_ _[d][m]_ ) = 0 _,_ _for_ _all_ _integers_ _m_ _≥_ 0 _._ _If_ _there_ _exists_ _an_
_increasing_ _sequence_ _of_ _positive_ _integers_ ( _ni_ ) _i≥_ 0 _such_ _that_ _Hni_ ( _f_ ) = 0 _for_
_all_ _integers_ _i ≥_ 0 _,_ _then,_ _setting_



_ρ_ := lim sup

_i→∞_



_ni_ +1

_ni_



_,_



_the_ _p-adic_ _number_ _f_ ( _b_ ) _is_ _transcendental,_ _and_ _we_ _have_




- _f_ ( _b_ )



_µ_




- _≤_ (1 + _ρ_ ) _ρ_ [3] min _{ρ_ [4] _, d}._



_In_ _particular,_ _the_ _irrationality_ _exponent_ _of_ _f_ ( _b_ ) _is_ _equal_ _to_ 2 _if_ _ρ_ = 1 _._


Theorem 3.1 is the _p_ -adic analogue of Theorem 4.1 in [BHWY15] and
their proofs essentially follow the same lines. Observe, however, that the
dependence on _ρ_ in the upper bound for the irrationality exponent of _f_ ( _b_ )
is much worse in Theorem 3.1 than in its real counterpart. This is due
to the fact that we have to control the degrees of the polynomials giving
the Pad´e approximants to _f_ ( _z_ ). Such a control was not needed in the real
case. Anyway, in both the real and the _p_ -adic settings, we have established
that the irrationality exponent of _f_ ( _b_ ) is equal to 2 when _ρ_ = 1.


_Proof_ . Since there exists an increasing sequence of positive integers ( _ni_ ) _i≥_ 0
such that _Hni_ ( _f_ ) = 0 for all integers _i_ _≥_ 0, we know by Kronecker’s
theorem (see [Sa63, p. 5]) that _f_ ( _z_ ) is not a rational function, thus it is
transcendental over Q( _z_ ) by Fatou’s theorem (see [Fa06]). But _f_ ( _z_ ) has
integer coefficients, so it is also transcendental over C _p_ ( _z_ ) (see [SW88]),
where C _p_ is the topological completion of a fixed algebraic closure of Q _p_ .
Then from the equation (3.1) and the fact that _B_ ( _b_ _[d][m]_ ) _C_ ( _b_ _[d][m]_ ) _D_ ( _b_ _[d][m]_ ) = 0
for all integers _m ≥_ 0, we deduce immediately that _f_ ( _b_ ) is transcendental
(see for example [WX06, p. 464]).


6


In the following we shall only consider the case that _ρ <_ + _∞_ .
By iteration of the formula (3.1), we have, for all integers _m ≥_ 1,




_[A][m]_ [(] _[z]_ [)] _[C][m]_ [(] _[z]_ [)]

_Bm_ ( _z_ ) [+] _Dm_ ( _z_ )



(3 _._ 2) _f_ ( _z_ ) = _[A][m]_ [(] _[z]_ [)]




_[m]_

_Dm_ ( _z_ ) _[f]_ [(] _[z][d][m]_ [)] _[,]_



_m−_ 1

 - _D_ ( _z_ _[d][j]_ ), and

_j_ =0



where we have set _Cm_ ( _z_ ) =



_m−_ 1



_j_ =0



_C_ ( _z_ _[d][j]_ ), _Dm_ ( _z_ ) =



_m−_ 1

- _Bm_ ( _z_ )

_Cj_ ( _z_ ) _A_ ( _z_ _[d][j]_ ) _·_
_Dj_ ( _z_ ) _B_ ( _z_ _[d][j]_ ) _[,]_

_j_ =0



_Bm_ ( _z_ ) = _Dm−_ 1( _z_ )



_m−_ 1



_j_ =0



_B_ ( _z_ _[d][j]_ ) _,_ _Am_ ( _z_ ) =



with _C_ 0( _z_ ) = _D_ 0( _z_ ) = 1. Since _Bm, B_ ; _Cm, C_ ; and _Dm, D_ share the
same properties, we can always assume _d > ρ_ (otherwise everything which
follows holds with _d_ being replaced by _d_ _[k]_, where _k_ _≥_ 1 is the smallest
integer such that _d_ _[k]_ _> ρ_ ).

Put _α_ = deg( _A_ ( _z_ )), _β_ = deg( _B_ ( _z_ )), _γ_ = deg( _C_ ( _z_ )), _δ_ = deg( _D_ ( _z_ )).
Then, as proved in [BHWY15], we have:


deg( _Am_ ( _z_ )) _≤_ ( _α_ + _β_ + _γ_ + _δ_ ) _d_ _[m]_ _,_

deg( _Bm_ ( _z_ )) _≤_ ( _δ_ + _β_ ) _d_ _[m]_ _,_

deg( _Cm_ ( _z_ )) _≤_ _γd_ _[m]_ _,_

deg( _Dm_ ( _z_ )) _≤_ _δd_ _[m]_ _._



Let _i_ _≥_ 0 be an integer. By virtue of Theorem 2.2, we can find an integer _n_ _[′]_ [(] _[n][i]_ _[≤]_ _[n][′]_ _[<]_ _[n][i]_ [+1][),] _[h][i]_ _[∈]_ [Q] _[ \ {]_ [0] _[}]_ [,] [and] _[P][i]_ [(] _[z]_ [)] _[, Q][i]_ [(] _[z]_ [)] _[∈]_ [Z][[] _[z]_ []] [with]




_[′]_ _i_ [(] _[n][i]_ _[≤]_ _[n][′]_ _i_



teger _ni_ [(] _[n][i]_ _[≤]_ _[n]_ _i_ _[<]_ _[n][i]_ [+1][),] _[h][i]_ _[∈]_ [Q] _[ \ {]_ [0] _[}]_ [,] [and] _[P][i]_ [(] _[z]_ [)] _[, Q][i]_ [(] _[z]_ [)] _[∈]_ [Z][[] _[z]_ []] [with]

deg( _Pi_ ( _z_ )) _≤_ _ni_ _−_ 1, deg( _Qi_ ( _z_ )) _≤_ _ni_, and _Qi_ (0) = 0 (see [BHWY15])
such that we have the following equality



(3 _._ 3) _f_ ( _z_ ) _−_ _[P][i]_ [(] _[z]_ [)]



_iSi_ ( _z_ ) _,_




_[i]_

_i_

_Qi_ ( _z_ ) [=] _[ h][i][z][n][i]_ [+] _[n][′]_



_j_ _∈_ Q for all integers _j_ _≥_ 1. Thus for



where _Si_ ( _z_ ) = 1 +



+ _∞_



_j_ =1



_s_ [(] _[i]_ [)]



_j_ [(] _[i]_ [)] _[z][j]_ [,] [with] _[s]_ [(] _j_ _[i]_ [)]



all integers _m ≥_ 1, we have



_f_ ( _z_ _[d][m]_ ) _−_ _[P][i]_ [(] _[z][d][m]_ [)]




_[′]_ _i_ [)] _[d][m]_

_Si_ ( _z_ _[d][m]_ ) _._




_[i]_

_i_

_Qi_ ( _z_ _[d][m]_ ) [=] _[ h][i][z]_ [(] _[n][i]_ [+] _[n][′]_



Combined with the formula (3.2), this gives



_f_ ( _z_ ) _−_ _[A][m]_ [(] _[z]_ [)]




_[C][m]_ [(] _[z]_ [)] _[P][i]_ [(] _[z][d][m]_ [)]

_Dm_ ( _z_ ) _[·]_ _Qi_ ( _z_ _[d][m]_ )




_[A][m]_ [(] _[z]_ [)]

_Bm_ ( _z_ ) _[−]_ _D_ _[C][m]_ _m_ [(] ( _[z]_ _z_ [)] )




_[i]_

_i_

_Qi_ ( _z_ _[d][m]_ ) [=] _[ h][i][z]_ [(] _[n][i]_ [+] _[n][′]_




_[′]_ _i_ [)] _[d][m][ C][m]_ [(] _[z]_ [)]




_[m]_

_Dm_ ( _z_ ) _[S][i]_ [(] _[z][d][m]_ [)] _[.]_



7


To simplify the notation, we define


_Pi,m_ ( _z_ ) = _Am_ ( _z_ ) _Dm_ ( _z_ ) _Qi_ ( _z_ _[d][m]_ ) + _Bm_ ( _z_ ) _Cm_ ( _z_ ) _Pi_ ( _z_ _[d][m]_ ) _,_

_Qi,m_ ( _z_ ) = _Bm_ ( _z_ ) _Dm_ ( _z_ ) _Qi_ ( _z_ _[d][m]_ ) _._


Since _C_ ( _z_ ) _D_ ( _z_ ) = 0, then we can write


_C_ ( _z_ ) = _cηz_ _[η]_ (1 + _zC_ [˜] ( _z_ )) _,_ _D_ ( _z_ ) = _dιz_ _[ι]_ (1 + _zD_ [˜] ( _z_ ))


with _η, ι_ _≥_ 0 integers, _cη, dι_ _∈_ Z _\ {_ 0 _}_, and _C_ [˜] ( _z_ ) _,_ _D_ [˜] ( _z_ ) _∈_ Q[ _z_ ]. Note that

_C_ ˜( _z_ ) _,_ _D_ ˜ ( _z_ ) are bounded on the closed unit disk Z _p_, thus there exists an

[˜]
integer _j_ 0 _>_ 0 such that for all integers _j_ _≥_ _j_ 0, we have _|b_ _[d][j]_ _C_ ( _b_ _[d][j]_ ) _|p_ _<_ 1

[˜] [˜] [˜]
and _|b_ _[d][j]_ _D_ ( _b_ _[d][j]_ ) _|p_ _<_ 1, hence _|_ 1 + _b_ _[d][j]_ _C_ ( _b_ _[d][j]_ ) _|p_ = 1 and _|_ 1 + _b_ _[d][j]_ _D_ ( _b_ _[d][j]_ ) _|p_ = 1,
from which we obtain, for all integers _m > j_ 0,



_Dm_ ( _b_ )

_ι_ ( _d_ _[m]_ _−_

���



_d_ _[m]_ _ι_ _[b]_



_d−_ 1



_σ_ :=


_τ_ :=



_j_ 0



_j_ =0


_j_ 0



_j_ =0



_dj_ ˜ _dj_
��1 + _b_ _C_ ( _b_ )�� _p_ [=]


_dj_ ˜ _dj_
��1 + _b_ _D_ ( _b_ )�� _p_ [=]



_Cm_ ( _b_ )

_η_ ( _d_ _[m]_ _−_

���



_ι_ ( _d_ _[m]_ _−_ 1)



_η_ ( _d_ _[m]_ _−_ 1)



_c_ _[m]_ _η_ _[b]_



_d−_ 1



��� _p_ _[,]_


��� _p_ _[.]_



Note that _Qi_ (0) = 0, so _Qi_ ( _z_ ) is different from zero in a neighborhood of
zero in Q _p_, on which _Si_ ( _z_ ) converges by virtue of (3.3). Hence we can find
an integer _N_ 0 _,i_ _>_ _j_ 0 (which depends only on _i_ ) such that for all integers
_j_ _≥_ _N_ 0 _,i_ we have _Qi_ ( _b_ _[d][j]_ ) = 0 and _|Si_ ( _b_ _[d][j]_ ) _−_ _Si_ (0) _|p_ _<_ 1, for _z_ _�→_ _Si_ ( _z_ )
is continuous at the point _z_ = 0. Thus _|Si_ ( _b_ _[d][j]_ ) _|p_ = _|Si_ (0) _|p_ = 1. Note
also that, by assumption, we have _B_ ( _b_ _[d][j]_ ) _C_ ( _b_ _[d][j]_ ) _D_ ( _b_ _[d][j]_ ) = 0 for all integers
_j_ _≥_ 0. Hence _στ_ = 0, and for all integers _m > N_ 0 _,i_, we have



��� _p_



( _ni_ + _n′i_ [)] _[d][m][ C][m]_ [(] _[b]_ [)]
_hib_
���




_[m]_

_Dm_ ( _b_ ) _[S][i]_ [(] _[b][d][m]_ [)]



(3 _._ 4)



_Pi,m_ ( _b_ )
_f_ ( _b_ ) _−_
��� _Qi,m_ ( _b_ )



��� _p_ [=]



= _[σ]_

_τ_ _[|][h][i][|][p]_



( _ni_ + _n_ _[′]_



��� _cdηι_



��� _m_



_p_ _[|][b][|]_



_p_ _i_ _d−_ 1 _._




_[′]_ _i_ [)] _[d][m]_ [+] [(] _[η][−][ι]_ _d_ [)(] _−_ _[d]_ 1 _[m][−]_ [1)]



Unlike in the real case, we need control the degrees of _Pi_ ( _z_ ) and _Qi_ ( _z_ ).
Note that, for all integers _i ≥_ 2, we have



_f_ ( _z_ ) _−_ _[P][i][−]_ [1][(] _[z]_ [)]




_[i][−]_ [1]

_i_

_Qi−_ 1( _z_ ) [=] _[ h][i][−]_ [1] _[z][n][i][−]_ [1][+] _[n][′]_



_i−_ 1 [�]



1 + _O_ ( _z_ )� _,_



_f_ ( _z_ ) _−_ _[P][i]_ [(] _[z]_ [)]




_[i]_

_i_

_Qi_ ( _z_ ) [=] _[ h][i][z][n][i]_ [+] _[n][′]_



1 + _O_ ( _z_ )� = _z_ _[n][i][−]_ [1][+] _[n]_ _i_ _[′]_ _−_ 1 _O_ ( _z_ ) _,_



1 + _O_ ( _z_ )� = _z_ _[n][i][−]_ [1][+] _[n]_ _i_ _[′]_



_i_ [�]



8


from which we deduce immediately that _[P][i][−]_ [1][(] _[z]_ [)]




_[P][i]_ [(] _[z]_ [)] [However,] _[P][i][−]_ [1][(] _[z]_ [)]

_Qi_ ( _z_ ) [.] _Qi−_ 1( _z_ )




_[P][i][−]_ [1][(] _[z]_ [)] _[P][i]_ [(] _[z]_ [)]

_Qi−_ 1( _z_ ) [=] _Qi_ ( _z_ )



_Qi−_ 1( _z_ ) _Qi_ ( _z_ ) _Qi−_ 1( _z_ )

is the Pad´e approximant [ _ni−_ 1 _−_ 1 _/ni−_ 1] _f_ ( _z_ ) to _f_ . Then, by the unicity
of Pad´e approximant (see [Br80, p. 35]), we deduce that _[P][i]_ [(] _[z]_ [)] [is] [not] [the]



of Pad´e approximant (see [Br80, p. 35]), we deduce that _[i]_ [not] [the]

_Qi_ ( _z_ ) [is]
Pad´e approximant [ _ni−_ 1 _−_ 1 _/ni−_ 1] _f_ ( _z_ ) to _f_, thus we have



(3 _._ 5) deg( _Pi_ ( _z_ )) _≥_ _ni−_ 1 or deg( _Qi_ ( _z_ )) _> ni−_ 1 _._


This simple observation is crucial in the remaining part of the proof.

Recall that _Qi_ ( _b_ _[d][j]_ ) = 0 for all integers _j_ _≥_ _N_ 0 _,i_ . Recall also that, by
assumption, we have _B_ ( _b_ _[d][m]_ ) _C_ ( _b_ _[d][m]_ ) _D_ ( _b_ _[d][m]_ ) = 0 for all integers _m_ _≥_ 0.
Thus we can find two constants _α_ 1 _,i, α_ 2 _,i_ _>_ 0 (which depend only on _i_ )
such that for all integers _m ≥_ 0, we have



_|A_ ( _b_ _[d][m]_ ) _| ≤_ _α_ 2 _,ib_ _[d][m]_ [deg(] _[A]_ [)] _,_

_|Pi_ ( _b_ _[d][m]_ ) _| ≤_ _α_ 2 _,ib_ _[d][m]_ [deg(] _[P][i]_ [)] _,_

_α_ 1 _,ib_ _[d][m]_ [deg(] _[B]_ [)] _≤|B_ ( _b_ _[d][m]_ ) _| ≤_ _α_ 2 _,ib_ _[d][m]_ [deg(] _[B]_ [)] _,_

_α_ 1 _,ib_ _[d][m]_ [deg(] _[C]_ [)] _≤|C_ ( _b_ _[d][m]_ ) _| ≤_ _α_ 2 _,ib_ _[d][m]_ [deg(] _[C]_ [)] _,_

_α_ 1 _,ib_ _[d][m]_ [deg(] _[D]_ [)] _≤|D_ ( _b_ _[d][m]_ ) _| ≤_ _α_ 2 _,ib_ _[d][m]_ [deg(] _[D]_ [)] _,_

_α_ 1 _,ib_ _[d][m]_ [deg(] _[Q][i]_ [)] _≤|Qi_ ( _b_ _[d][m]_ ) _| ≤_ _α_ 2 _,ib_ _[d][m]_ [deg(] _[Q][i]_ [)] _,_



(3 _._ 6)





























where the last one only holds for _m ≥_ _N_ 0 _,i_ . For all integers _i, m ≥_ 1, put


_qi,m_ = _|Qi,m_ ( _b_ ) _|,_ _pi,m_ = _Pi,m_ ( _b_ )sgn( _Qi,m_ ( _b_ )) _,_

_Ti,m_ = max(deg( _Qi,m_ ) _,_ deg( _Pi,m_ )) and _ti,m_ = max( _|pi,m|, |qi,m|,_ 1) _._



We note that _qi,m_ and _pi,m_ are integers. Fix _ε ∈_ (0 _,_ [1]



We note that _qi,m_ and _pi,m_ are integers. Fix _ε ∈_ (0 _,_ 10 [) small enough such]

that _[d]_ _[>]_ 1+ _ε_ [.] [Since] lim _[n][i]_ [= +] _[∞]_ [,] [there] [exists] [an] [integer] _[N]_ [1] _[≥]_ [1] [such]




_[d]_ _ρ_ _[>]_ 11+ _−_ 2 _εε_ [.] [Since] _i→_ lim+ _∞_ _[n][i]_ [= +] _[∞]_ [,] [there] [exists] [an] [integer] _[N]_ [1] _[≥]_ [1] [such]



that for all integers _i ≥_ _N_ 1, we have


(3 _._ 7) _α_ + _β_ + _γ_ + _δ_ + _η_ + _ι <_ _[εn][i]_

4 _[.]_


From the definition of _Pi,m, Qi,m_ and the formula (3.7), we obtain that
for all integers _i > N_ 1 and _m ≥_ 1, we have


_Ti,m_ _≤_ (1 + _[ε]_

2 [)] _[n][i][d][m][.]_


It then follows from the definition of _ti,m_ and the formula (3.6), that there
exists an integer _N_ 1 _,i_ _≥_ _N_ 0 _,i_ such that for all integers _m ≥_ _N_ 1 _,i_, we have


_ti,m_ _≤_ _b_ [(1+] _[ε]_ [)] _[n][i][d][m]_ _._


9


To get a lower bound for _ti,m_ with _i > N_ 1, we distinguish two cases:



**Case** **I:** deg( _Qi_ ( _z_ )) _≥_ (1 _−_ _[ε]_



**Case** **I:** deg( _Qi_ ( _z_ )) _≥_ (1 _−_ 2 [)] _[n][i][−]_ [1][.] [Then,] [for] [all] [integers] _[m]_ _[≥]_ [1,] [we]

have



_Ti,m_ _≥_ deg( _Qi,m_ ) _≥_ deg( _Qi_ ( _z_ _[d][m]_ )) _≥_ (1 _−_ _[ε]_



2 [)] _[n][i][−]_ [1] _[d][m][.]_



It then follows from the definition of _ti,m_ and the formula (3.6) that there
exists an integer _N_ 2 _,i_ _≥_ _N_ 1 _,i_ such that, for all integers _m > N_ 2 _,i_, we have


_ti,m_ _≥_ _qi,m_ _≥_ _b_ [(1] _[−][ε]_ [)] _[n][i][−]_ [1] _[d][m]_ _._


**Case** **II:** deg( _Qi_ ( _z_ )) _≤_ (1 _−_ 2 _[ε]_ [)] _[n][i][−]_ [1][.] [Then] [it] [follows] [from] [the] [formula]

(3.5) that deg( _Pi_ ( _z_ )) _≥_ _ni−_ 1, and for all integers _m ≥_ 1, we have


_Ti,m_ _≥_ deg( _Pi,m_ ) = deg( _Bm_ ( _z_ ) _Cm_ ( _z_ ) _Pi_ ( _z_ _[d][m]_ )) _≥_ _ni−_ 1 _d_ _[m]_ _._


At the same time, from the definition of _ti,m_ and the formula (3.6), we can
find an integer _N_ 3 _,i_ _≥_ _N_ 1 _,i_ such that for all integers _m > N_ 3 _,i_, we have


_ti,m_ _≥|pi,m| ≥_ _b_ [(1] _[−][ε]_ [)] _[n][i][−]_ [1] _[d][m]_ _._


Hence for all integers _i > N_ 1 and _m >_ max( _N_ 2 _,i, N_ 3 _,i_ ), we always have


(3.8) _b_ [(1] _[−][ε]_ [)] _[n][i][−]_ [1] _[d][m]_ _≤_ _ti,m_ _≤_ _b_ [(1+] _[ε]_ [)] _[n][i][d][m]_ _._


Similarly by (3.4) and (3.7), there exists an integer _N_ 4 _,i_ _>_ max( _N_ 2 _,i, N_ 3 _,i_ )
such that for all integers _i > N_ 1 and _m ≥_ _N_ 4 _,i_, we have



1
(3 _._ 9) _[≤]_
_b_ [(] _[n][i]_ [+] _[n]_ _i_ _[′]_ [)(1+] _[ε]_ [)] _[d][m]_



_pi,m_
_f_ ( _b_ ) _−_
��� _qi,m_



1
��� _p_ _[≤]_ _b_ [(] _[n][i]_ [+] _[n]_ _i_ _[′]_ [)(1] _[−][ε]_ [)] _[d][m]_ _[,]_



and by the formula (3.8), we obtain also




_−_



( _ni_ + _n_ _[′]_ _i_ [)(1+] _[ε]_ [)]



( _ni_ + _n_ _[′]_ _i_ [)(1] _[−][ε]_ [)]




_−_



_pi,m_
_f_ ( _b_ ) _−_
��� _qi,m_



��� _p_ _[≤]_ _[t]_



_i,m_ _ni_ (1+ _ε_ ) _._



(3 _._ 10) _t_



_i,mni−_ 1(1 _−ε_ ) _≤_



By the definition of _ρ_, there exists an integer _i_ 0 _>_ _N_ 1 such that for all
integers _i ≥_ _i_ 0, we have _[n]_ _n_ _[i]_ [+1] _i_ _< ρ_ + _ε ≤_ _ρ_ (1 + _ε_ ), and



( _ni_ + _n_ _[′]_ _i_ [)(1 +] _[ ε]_ [)]

_≤_ (1 + _ρ_ ) _ρ_ (1 + 3 _ε_ ) _,_
_ni−_ 1(1 _−_ _ε_ )



( _ni_ + _n_ _[′]_ _i_ [)(1] _[ −]_ _[ε]_ [)]

_≥_ 2(1 _−_ 3 _ε_ ) _._
_ni_ (1 + _ε_ )


10



(3 _._ 11)














In particular, for all integers _i > i_ 0 and for all integers _m ≥_ _N_ 4 _,i_, we have


(3.12) _b_ _[n][i][d][m]_ [(1] _[−]_ [2] _[ε]_ [)] _[/ρ]_ _≤_ _ti,m_ _≤_ _b_ _[n][i][d][m]_ [(1+] _[ε]_ [)] _,_



_d_ (1 _−_ 2 _ε_ )

(3.13) _ti,m_ _< ti,mρ_ (1+ _ε_ ) _≤_ _ti,m_ +1 _≤_ _t_



_ρd_ (1+ _ε_ )

_i,m_ 1 _−_ 2 _ε_ _,_



(3.14) _t_ _[−]_ _i,m_ [(1+] _[ρ]_ [)] _[ρ]_ [(1+3] _[ε]_ [)] _≤_



_pi,m_
_f_ ( _b_ ) _−_
��� _qi,m_



��� _p_ _[≤]_ _[t]_ _i,m_ _[−]_ [2(1] _[−]_ [3] _[ε]_ [)] _._



Applying Lemma 2.1 with (3.13) and (3.14), we obtain


_µ_ ( _f_ ( _b_ )) _≤_ [(1 +] _[ ρ]_ [)] _[ρ]_ [(1 + 3] _[ε]_ [)] _·_ _[ρd]_ [(1 +] _[ ε]_ [)]

2(1 _−_ 3 _ε_ ) _−_ 1 1 _−_ 2 _ε_ _[.]_


Since _ε_ is positive and can be chosen arbitrarily small, we get


(3 _._ 15) _µ_ ( _f_ ( _b_ )) _≤_ _d_ (1 + _ρ_ ) _ρ_ [2] _._




_[√]_ 3

In the following, we assume _ρ_ _<_ _d_ and choose _ε_ _>_ 0 small enough

_[√]_ 3

such that _ρ_ _<_ _d −_ _ε_ . Fix _ℓ>_ 1 an integer such that _d_ _[ℓ][−]_ [1] _>_ _ni_ +1.



In the following, we assume _ρ_ _<_




_[√]_ 3

such that _ρ_ _<_ _d −_ _ε_ . Fix _ℓ>_ 1 an integer such that _d_ _[ℓ][−]_ [1] _>_ _ni_ 0+1.

Let _i_ 1 _> i_ 0 be the smallest integer such that _ni_ 1 _∈_ [ _d_ _[ℓ][−]_ [1] _, d_ _[ℓ]_ _−_ 1] (such an
integer exists maybe not for all _ℓ_, but at least for infinitely many _ℓ_ ). Then
_ni_ 1 _−_ 1 _≤_ _d_ _[ℓ][−]_ [1] _−_ 1, and thus we have



_d_ _[ℓ][−]_ [1] _≤_ _ni_ 1 _<_ ( _ρ_ + _ε_ ) _ni_ 1 _−_ 1 _≤_ ( _ρ_ + _ε_ )( _d_ _[ℓ][−]_ [1] _−_ 1) _._


Since _ni_ 1+1 _<_ ( _ρ_ + _ε_ ) _ni_ 1, we can find an integer _i_ 2 _> i_ 1 such that


_ni_ 2 _<_ ( _ρ_ + _ε_ ) _ni_ 1 _≤_ _ni_ 2+1 _._


So _ni_ 2+1 _<_ ( _ρ_ + _ε_ ) _ni_ 2 _<_ ( _ρ_ + _ε_ ) [3] ( _d_ _[ℓ][−]_ [1] _−_ 1) _≤_ _d_ _[ℓ]_ _−_ 1. Set _i_ 3 = _i_ 2 + 1,


_Aℓ_ = _{ni_ 1 _, ni_ 2 _, ni_ 3 _} ∪{nj_ _∈_ [ _d_ _[ℓ][−]_ [1] _, d_ _[ℓ]_ _−_ 1] _|_ _j_ _> i_ 3 _},_


and denote the elements of _Aℓ_ as _ni_ 1 _< ni_ 2 _< · · · < niω_ . Then _ω_ _≥_ 3 and
we have _d_ _[ℓ]_ _≤_ _niω_ +1 _<_ ( _ρ_ + _ε_ ) _niω_ . Set


_Mℓ_ = max

1 _≤i≤iω_ _[N]_ [4] _[,i][.]_


We arrange the integers _til,m_ (1 _≤_ _l_ _≤_ _ω_ and _m_ _≥_ _Mℓ_ ) as an increasing
sequence, denoted by ( _rℓ,j_ ) _j≥_ 0.

Fix _j_ _≥_ 0, and write _rℓ,j_ = _til,m_ with 1 _≤_ _l ≤_ _ω_ . By (3.12), we have


_b_ _[n][il]_ _[d][m]_ [(1] _[−]_ [2] _[ε]_ [)] _[/ρ]_ _≤_ _til,m_ _≤_ _b_ _[n][il]_ _[d][m]_ [(1+] _[ε]_ [)] _._


11


We distinguish below two cases:


**Case** **I:** _niω_ _>_ _ρnil_ (1 + _ε_ ) _/_ (1 _−_ 2 _ε_ ). Since _ρ_ _≥_ 1, we have _iω_ _>_ _il_ and
thus there exists a smallest integer _v_ such that _l < v_ _≤_ _ω_ such that



_niv_ _> ρnil_



1 + _ε_
1 _−_ 2 _ε_ _[.]_



Consequently we have _tiv,m_ _≥_ _b_ _[n][iv][ d][m]_ [(1] _[−]_ [2] _[ε]_ [)] _[/ρ]_ _> b_ _[n][il]_ _[d][m]_ [(1+] _[ε]_ [)] _≥_ _til,m_ and



log _tiv,m_

log _til,m_



_≤_ _[ρn][i][v]_ [(1 +] _[ ε]_ [)]

_nil_ (1 _−_ 2 _ε_ ) _[.]_



By the minimality of of _v_, we obtain


_niv_ _<_ ( _ρ_ + _ε_ ) _niv−_ 1 _≤_ ( _ρ_ + _ε_ ) _ρnil_


from which we deduce directly



1 + _ε_
1 _−_ 2 _ε_ _[,]_



1 _<_ [log] _[ r][ℓ,j]_ [+1]
log _rℓ,j_



_≤_ [log] _[ t][i][v][,m]_

log _til,m_



_<_ _[ρ]_ [2][(] _[ρ]_ [ +] _[ ε]_ [)(1 +] _[ ε]_ [)][2] _._

(1 _−_ 2 _ε_ ) [2]



**Case** **II:** _niω_ _≤_ _ρnil_ (1 + _ε_ ) _/_ (1 _−_ 2 _ε_ ). Since _niω_ _<_ _d_ _[ℓ]_ _≤_ _dni_ 1, we get
_dni_ 1 _/niω_ _>_ 1 and we obtain, for all _ε >_ 0 small enough and by our choice
of _i_ 3, that



_ρniω_



1 + _ε_

_[≤]_ _[dn][i]_ [3] _[,]_
1 _−_ 2 _ε_ _[<]_ [ (] _[ρ]_ [ +] _[ ε]_ [)] _[dn][i]_ [1]



_ρ_ (1+ _ε_ )
as [to] [1] [when] _[ε]_ [tends] [to] [0.] [Then] [we] [get]
(1 _−_ 2 _ε_ )( _ρ_ + _ε_ ) [converges]



_nil_



log _ti_ 3 _,m_ +1

log _til,m_



_≥_ _[n][i]_ [3] _[d]_ [(1] _[ −]_ [2] _[ε]_ [)]




_[i]_ [3] _[d]_ [(1] _[ −]_ [2] _[ε]_ [)] _[n][i][ω]_

_ρnil_ (1 + _ε_ ) _[>]_ _nil_



_≥_ 1 _._



Moreover, from _niω_ _≤_ _ρnil_ (1 + _ε_ ) _/_ (1 _−_ 2 _ε_ ), we obtain also



log _ti_ 3 _,m_ +1

log _til,m_



_≤_ _[ρdn][i]_ [3][(1 +] _[ ε]_ [)]




_[ρdn][i]_ [3][(1 +] _[ ε]_ [)]

_nil_ (1 _−_ 2 _ε_ ) _[≤]_ _[ρ]_ _n_ [2] _[dn]_ _iω_ (1 _[i]_ [3] _−_ [(1 +] 2 _ε_ _[ ε]_ ) [2][)][2]




[3] _[.]_

_niω_ (1 _−_ 2 _ε_ ) [2]



_d_ _[ℓ]_
Note that _niω_ _>_ _ρ_ + _ε_ [and] _[n][i]_ [3] [=] _[ n][i]_ [2][+1] _[<]_ [ (] _[ρ]_ [ +] _[ ε]_ [)][3][(] _[d][ℓ][−]_ [1] _[ −]_ [1),] [hence]



_dni_ 3

_niω_




_[d]_ [(] _[d][ℓ][−]_ [1] _[ −]_ [1)]
_<_ ( _ρ_ + _ε_ ) [4] _<_ ( _ρ_ + _ε_ ) [4] _,_

_d_ _[ℓ]_


12


and then we deduce

1 _<_ [log] _[ r][ℓ,j]_ [+1]
log _rℓ,j_



_≤_ [log] _[ t][i]_ [3] _[,m]_ [+1]

log _til,m_



_<_ _[ρ]_ [2][(] _[ρ]_ [ +] _[ ε]_ [)][4][(1 +] _[ ε]_ [)][2] _._

(1 _−_ 2 _ε_ ) [2]



Since _ρ ≥_ 1, thus for all integers _j_ _≥_ 0, we have in both cases



(3 _._ 16) 1 _<_ [log] _[ r][ℓ,j]_ [+1]
log _rℓ,j_



_<_ _[ρ]_ [2][(] _[ρ]_ [ +] _[ ε]_ [)][4][(1 +] _[ ε]_ [)][2] _._

(1 _−_ 2 _ε_ ) [2]



Once again applying Lemma 2.1 with (3.14) and (3.16), we get




_[ ρ]_ [)] _[ρ]_ [(1 + 3] _[ε]_ [)]

_·_ _[ρ]_ [2][(] _[ρ]_ [ +] _[ ε]_ [)][4][(1 +] _[ ε]_ [)][2]
2(1 _−_ 3 _ε_ ) _−_ 1 (1 _−_ 2 _ε_ ) [2]



_µ_ ( _f_ ( _b_ )) _≤_ [(1 +] _[ ρ]_ [)] _[ρ]_ [(1 + 3] _[ε]_ [)]



_._
(1 _−_ 2 _ε_ ) [2]



Since _ε_ is positive and can be chosen arbitrarily small, hence we have


(3 _._ 17) _µ_ ( _f_ ( _b_ )) _≤_ (1 + _ρ_ ) _ρ_ [7] _._


The bounds (3.15) and (3.17) are obtained under the assumption that
_d > ρ_ . As noticed previously, we can remove this assumption by replacing
_d_ with _d_ _[k]_, where _k_ is the smallest integer such that _d_ _[k]_ _> ρ_ . In particular,
we have _d_ _[k]_ _≤_ _dρ_ . Consequently, we have shown that


_µ_ ( _f_ ( _b_ )) _≤_ (1 + _ρ_ ) _ρ_ [3] _d_


and, under the assumption _ρ < d_ _[k/]_ [3],


_µ_ ( _f_ ( _b_ )) _≤_ (1 + _ρ_ ) _ρ_ [7] _,_


from which we deduce the desired result by noting that min _{d, ρ_ [4] _}_ = _d_
when _ρ_ _≥_ _d_ _[k/]_ [3] . In particular, if _ρ_ = 1, then _f_ ( _b_ ) _≤_ 2. But _f_ ( _b_ ) is
transcendental, thus its irrationality exponent is equal to 2.


**Remark.** In the statement of Theorem 3.1, if we replace _b_ = _p_ _[w]_ by
_b_ = _rp_ _[w]_ _/s_, where _r, s_ are coprime integers such that _r_ = 0, _s_ _>_ 0 and
_p_ does not divide _rs_, then the same reason (see [WX06, p. 464]) yields
that the _p_ -adic number _f_ ( _rp_ _[w]_ _/s_ ) is transcendental. Moreover, with slight
modifications, we can also show that



�� _w_
_≤_
2 _w −_ log _p_ max _{rp_ _[w]_ _, s}_ [(1 +] _[ ρ]_ [)] _[ρ]_ [3][ min] _[{][ρ]_ [4] _[, d][}][,]_




 
_µ_ _f_



_w_

- _rp_


_s_



if max _{rp_ _[w]_ _, s} < p_ [2] _[w]_ . The verification is slightly technical, but direct and
routine. In the real case, an analogous result was given in [BHWY15]. See
also Dubickas [Dub14] for the irrationality exponent of the Thue–Morse
power series evaluated at the rational number _a/b_ with _a_ [2] _< b_ .


If the sequence ( _cj_ ) _j≥_ 0 takes only finitely many integer values, then the
conditions in Theorem 3.1 can be simplified as follows.


13


**Theorem 3.2.** _Let p be a prime number, w a positive integer, and b_ = _p_ _[w]_ _._
_Let_ ( _cm_ ) _m≥_ 0 _be_ _an_ _integer_ _sequence_ _taking_ _only_ _finitely_ _many_ _values,_



_and_ _set_ _f_ ( _z_ ) =



+ _∞_



_j_ =0



_cjz_ _[j]_ _._ _Suppose_ _that_ _there_ _exist_ _an_ _integer_ _d_ _≥_ 2 _and_



_A_ ( _z_ ) _, B_ ( _z_ ) _,_ _C_ ( _z_ ) _, D_ ( _z_ ) _∈_ Z[ _z_ ] _such_ _that_ _C_ ( _b_ _[d][m]_ ) = 0 _for_ _all_ _m ≥_ 0 _,_ _and_



_f_ ( _z_ ) = _[A]_ [(] _[z]_ [)]




_[A]_ [(] _[z]_ [)] _[C]_ [(] _[z]_ [)]

_B_ ( _z_ ) [+] _D_ ( _z_ )



_D_ ( _z_ ) _[f]_ [(] _[z][d]_ [)] _[.]_



_If there exists an increasing sequence of positive integers_ ( _ni_ ) _i≥_ 0 _such that_
_Hni_ ( _f_ ) = 0 _for_ _all_ _integers_ _i_ _≥_ 0 _and_ lim sup _i→∞_ _nni_ +1 _i_ = 1 _,_ _then_ _the_ _p-adic_

_number_ _f_ ( _b_ ) _is_ _transcendental_ _and_ _its_ _irrationality_ _exponent_ _is_ _equal_ _to_ 2 _._


_Proof_ . Since the sequence ( _cj_ ) _j≥_ 0 is bounded, we can find an integer
_ℓ>_ 2 such that _|cj|_ _<_ _b_ _[d][ℓ][−]_ [1], for all integers _j_ _≥_ 0. As in the proof of
Theorem 3.1, we know also that _f_ ( _z_ ) is not rational, and there exist _Aℓ_ ( _z_ ),
_Bℓ_ ( _z_ ) _, Cℓ_ ( _z_ ), and _Dℓ_ ( _z_ ) in Z[ _z_ ] such that



_ni_ +1



_i→∞_



_i_ +1 = 1 _,_ _then_ _the_ _p-adic_

_ni_



(3 _._ 18) _f_ ( _z_ ) = _[A][ℓ]_ [(] _[z]_ [)]




_[A][ℓ]_ [(] _[z]_ [)] _[C][ℓ]_ [(] _[z]_ [)]

_Bℓ_ ( _z_ ) [+] _Dℓ_ ( _z_ )




_[ℓ]_

_Dℓ_ ( _z_ ) _[f]_ [(] _[z][d][ℓ]_ [)] _[.]_



Moreover _Cℓ_ ( _b_ _[d][m]_ ) = 0 for all integers _m_ _≥_ 0, since _C_ ( _b_ _[d][m]_ ) = 0 for all
integers _m ≥_ 0. Without loss of generality, we can also suppose that


gcd( _Aℓ_ ( _z_ ) _, Bℓ_ ( _z_ )) = 1 and gcd( _Cℓ_ ( _z_ ) _, Dℓ_ ( _z_ )) = 1 _._


We argue by contradiction. Suppose that there is an integer _m_ _≥_ 0 such
that _Bℓ_ ( _b_ _[d][m]_ ) _Dℓ_ ( _b_ _[d][m]_ ) = 0. Then we can write


_Bℓ_ ( _z_ ) = ( _z −_ _b_ _[d][m]_ ) _[s]_ _E_ ( _z_ ) _,_ _Dℓ_ ( _z_ ) = ( _z −_ _b_ _[d][m]_ ) _[t]_ _F_ ( _z_ ) _,_


where _E_ ( _z_ ) _, F_ ( _z_ ) _∈_ Q[ _z_ ] are not equal to zero at _z_ = _b_ _[d][m]_, and _s, t ≥_ 0 are
integers such that max _{s, t} ≥_ 1.

If _s > t_, then from the formula (3.18), we obtain


_Aℓ_ ( _z_ )

( _z −_ _b_ _[d][m]_ ) _[t]_ _f_ ( _z_ ) _−_ _[C][ℓ]_ [(] _[z]_ [)]

_F_ ( _z_ ) _[f]_ [(] _[z][d][ℓ]_ [) =] ( _z −_ _b_ _[d][m]_ ) _[s][−][t]_ _E_ ( _z_ ) _[.]_


The left hand side is regular at _z_ = _b_ _[d][m]_, while the right side is not, giving
us the required contradiction.

If _s ≤_ _t_, then from the formula (3.18), we have



( _z −_ _b_ _[d][m]_ ) _[t]_ _f_ ( _z_ ) _−_ [(] _[z][ −]_ _[b][d][m]_ [)] _[t][−][s][A][ℓ]_ [(] _[z]_ [)]




_[ℓ]_

_F_ ( _z_ ) _[f]_ [(] _[z][d][ℓ]_ [)] _[.]_




[)] _[A][ℓ]_ [(] _[z]_ [)]

= _[C][ℓ]_ [(] _[z]_ [)]
_E_ ( _z_ ) _F_ ( _z_ )



14


Hence _f_ ( _b_ _[d][m]_ [+] _[ℓ]_ ) is a rational number. But ( _cj_ ) _j≥_ 0 is the sequence of coefficients of this rational number in its base- _b_ _[d][m]_ [+] _[ℓ]_ expansion and it is bounded
by _b_ _[d][ℓ][−]_ [1] . Thus, the sequence ( _cj_ ) _j≥_ 0 is ultimately periodic. This gives
again a contradiction since _f_ ( _z_ ) is not rational.

To conclude, it suffices to apply Theorem 3.1 to the formula (3.18).


**4.** **Some** **applications**


All the results in the real case presented in [BHWY15] have corresponding _p_ -adic versions. In this section we only summarize the main
applications of Theorem 3.1.

We begin with the _p_ -adic analogue of Theorem 6.1 from [BHWY15].


**Theorem** **4.1.** _Let_ _f_ ( _z_ ) _∈_ Z[[ _z_ ]] _be_ _a_ _power_ _series_ _such_ _that_


(4 _._ 1) _A_ ( _z_ ) + _B_ ( _z_ ) _f_ ( _z_ ) + _C_ ( _z_ ) _f_ ( _z_ [2] ) = 0 _,_


_where_ _A_ ( _z_ ) _,_ _B_ ( _z_ ) _,_ _and_ _C_ ( _z_ ) _are_ _integer_ _polynomials_ _satisfying_ _one_ _of_ _the_
_following_ _conditions:_


_(i)_ _B_ (0) _≡_ 1 _,_ _C_ (0) _≡_ 0 (mod 2) _,_

_(ii)_ _A_ (0) _≡_ 0 _,_ _B_ (0) _≡_ 1 _,_ _C_ (0) _≡_ 1 (mod 2) _._
_Let_ _p_ _be_ _a_ _prime_ _number,_ _w_ _a_ _positive_ _integer,_ _and_ _b_ = _p_ _[w]_ _such_ _that_
_B_ ( _b_ [2] _[m]_ ) _C_ ( _b_ [2] _[m]_ ) = 0 _for_ _all_ _integers_ _m ≥_ 0 _._ _If_ _f_ ( _z_ ) (mod 2) _is_ _not_ _a_ _rational_
_function,_ _then the p-adic number f_ ( _b_ ) _is transcendental and its irrational-_
_ity_ _exponent_ _is_ _equal_ _to_ 2 _._


_Proof_ . Put _F_ ( _z_ ) = _f_ ( _z_ ) (mod 2) _∈_ F2[[ _z_ ]]. By the formula (4.1), we obtain


_A_ ( _z_ ) + _B_ ( _z_ ) _F_ ( _z_ ) + _C_ ( _z_ ) _F_ ( _z_ ) [2] = 0 _._



By Theorem 5.2 in [BHWY15] (with conditions (i) and (iii), respectively)
the sequence _H_ ( _F_ ) of Hankel determinants of _F_ is ultimately periodic
over F2. Since _F_ ( _z_ ) is not a rational function in F2[[ _z_ ]], there exists an
increasing sequence of positive integers ( _ni_ ) _i≥_ 0 such that _Hni_ ( _F_ ) = 0 for
all _i ≥_ 0 and lim _ni_ +1 = 1. The conclusion comes from Theorem 3.1.



_ni_ +1



_i→∞_



_i_ +1 = 1. The conclusion comes from Theorem 3.1.

_ni_



Theorem 1.1 can be deduced immediately from Theorem 4.1.



_Proof_ _of_ _Theorem_ _1.1_ . Put _f_ ( _z_ ) = [�]

_n≥_ 0



_tnz_ _[n]_ . Then



_z −_ (1 _−_ _z_ [2] ) _f_ ( _z_ ) + (1 _−_ _z_ [2] )(1 _−_ _z_ ) _f_ ( _z_ [2] ) = 0 _._


But the Thue-Morse sequence ( _tn_ (mod 2)) _n≥_ 0 is not ultimately periodic,
thus by Theorem 4.1 (ii), we obtain the desired result.


15


_[k]_

_j_ =0 _[n][j]_ [2] _[j]_ [where]



For all integers _n_ _≥_ 0 with binary expansion _n_ = [�] _j_ _[k]_



_nj_ = 0 _,_ 1 (0 _≤_ _j_ _≤_ _k_ ), put _s_ 2( _n_ ) = [�] _j_ _[k]_



_nj_ = 0 _,_ 1 (0 _≤_ _j_ _≤_ _k_ ), put _s_ 2( _n_ ) = [�] _j_ =0 _[n][j]_ [,] [called] [the] [sum] [of] [the] [binary]

digits of _n_ . One checks that _s_ 2( _n_ ) _≡_ _tn_ (mod 2), for all integers _n ≥_ 0.


Inspired by the above proof and also by the recent work [Co15] of Coons,
we obtain the following result.


**Theorem** **4.2.** _Let_ _p_ _be_ _a_ _prime_ _number_ _and_ _w_ _a_ _positive_ _integer._ _Then,_
_the_ _p-adic_ _number_ _s_ 2( _n_ ) _p_ _[wn]_ _is_ _transcendental,_ _and_ _its_ _irrationality_

[�]



_s_ 2( _n_ ) _p_ _[wn]_ _is_ _transcendental,_ _and_ _its_ _irrationality_



_n≥_ 0



_exponent_ _is_ _equal_ _to_ 2 _._

_Proof_ . Indeed if we put _f_ ( _z_ ) = [�]

_n≥_ 0



_s_ 2( _n_ ) _z_ _[n]_, then



_z −_ (1 _−_ _z_ [2] ) _f_ ( _z_ ) + (1 _−_ _z_ [2] )(1 + _z_ ) _f_ ( _z_ [2] ) = 0 _._


To conclue, it suffices to proceed as for the proof of Theorem 1.1.


**Theorem** **4.3.** _Let_ _f_ ( _z_ ) _∈_ Z[[ _z_ ]] _be_ _the_ _power_ _series_ _defined_ _by_




_,_



(4 _._ 2) _f_ ( _z_ ) =








1 + _uz_ [2] _[n]_ + 2 _z_ [2] _[n]_ [+1] _[ C]_ [(] _[z]_ [2] _[n]_ [)]
_D_ ( _z_ [2] _[n]_ )



_n≥_ 0



_with_ _u ∈_ Z _,_ _C_ ( _z_ ) _, D_ ( _z_ ) _∈_ Z[ _z_ ] _and_ _D_ (0) = 1 _._ _Let_ _p_ _be_ _a_ _prime_ _number,_ _w_
_a_ _positive_ _integer,_ _and_ _b_ = _p_ _[w]_ _such_ _that_ _D_ ( _b_ [2] _[m]_ ) _f_ ( _b_ [2] _[m]_ ) = 0 _for_ _all_ _integers_
_m ≥_ 0 _._ _If_ _f_ ( _z_ ) (mod 4) _is_ _not_ _a_ _rational_ _function,_ _then_ _the_ _p-adic_ _number_
_f_ ( _b_ ) _is_ _transcendental_ _and_ _its_ _irrationality_ _exponent_ _is_ _equal_ _to_ 2 _._


_Proof_ . We proceed exactly as in the proof of Theorem 2.2 of [BHWY15] to
show that there exists an increasing sequence of positive integers ( _ni_ ) _i≥_ 0
such that _Hni_ ( _f_ ) = 0 for all integers _i ≥_ 0 and _i_ lim _→∞_ _nni_ +1 _i_ = 1. We conclude

by applying Theorem 3.1.


**Remark.** Note that Theorem 4.3 can not be deduced from Theorem 4.1,
for _f_ ( _z_ ) (mod 2) is a rational function.


Theorem 1.1 is also a direct consequence of Theorem 4.3.



_ni_ +1



_i→∞_



_i_ +1 = 1. We conclude

_ni_



(1 _−_ 2 _tn_ ) _z_ _[n]_ . Then we have



_Another_ _proof_ _of_ _Theorem_ _1.1_ . Put _f_ ( _z_ ) = [�]



_n≥_ 0



_f_ ( _z_ ) =





(1 _−_ _z_ [2] _[n]_ ) _._


_n≥_ 0



Applying Theorem 4.3 with _C_ ( _z_ ) = 0, _D_ ( _z_ ) = 1, and _u_ = _−_ 1, we obtain
that _µ_ ( _f_ ( _b_ )) = 2. But _f_ ( _b_ ) = 1 _−_ 1 _b_ _[−]_ [2] [�] _tnb_ _[n]_, hence



_tnb_ _[n]_, hence



_n≥_ 0



��

_µ_



��



_tnb_ _[n]_ [�]



= _µ_ ( _f_ ( _b_ )) = 2 _._


16



_n≥_ 0


For all integers _α, β_ _≥_ 0, define the functions



( _−_ 1) _[j]_ _z_ [(] _[j]_ [2] _[β][−][α]_ [+1)2] _[n]_ [+] _[α][−]_ [2] _[α]_ _,_



_n,j≥_ 0



_∞_




1
_Fα,β_ ( _z_ ) =
_z_ [2] _[α]_



_∞_



_n_ =0



_z_ [2] _[n]_ [+] _[α]_

[=]
1 + _z_ [2] _[n]_ [+] _[β]_



_∞_



_n,j≥_ 0



1
_Gα,β_ ( _z_ ) =
_z_ [2] _[α]_



_∞_



_n_ =0



_z_ [2] _[n]_ [+] _[α]_

[=]
1 _−_ _z_ [2] _[n]_ [+] _[β]_



_z_ [(] _[j]_ [2] _[β][−][α]_ [+1)2] _[n]_ [+] _[α][−]_ [2] _[α]_ _._



It is shown in [BHWY15] that _Gα,β_ ( _z_ ) is rational if _β_ = _α_ + 1, and
_Gα,β_ ( _z_ ) (mod 2) is not a rational function if _β_ = _α_ + 1. The sequence of
coefficients of _G_ 0 _,_ 0( _z_ ) is usually called the _Gros sequence_ [Gr72, HKMP13].


For _β_ = _α_ + 1, we have the following result.


**Theorem** **4.4.** _Let_ _α, β_ _≥_ 0 _be_ _integers_ _such_ _that_ _β_ = _α_ + 1 _._ _Let_ _p_ _be_
_a_ _prime_ _number,_ _w_ _a_ _positive_ _integer,_ _and_ _set_ _b_ = _p_ _[w]_ _._ _Then,_ _the_ _p-adic_
_numbers_ _Fα,β_ ( _b_ ) _and_ _Gα,β_ ( _b_ ) _are_ _transcendental_ _and_ _their_ _irrationality_
_exponents_ _are_ _equal_ _to_ 2 _._


_Proof_ . From the definition, we know directly that _Fα,β_ ( _z_ ) and _Gα,β_ ( _z_ )
have integer coefficients in power series expansion. Moreover we have also


(4.5) _−_ 1 + (1 + _z_ [2] _[β]_ ) _Fα,β_ ( _z_ ) _−_ _z_ [2] _[α]_ (1 + _z_ [2] _[β]_ ) _Fα,β_ ( _z_ [2] ) = 0 _,_

(4.6) _−_ 1 + (1 _−_ _z_ [2] _[β]_ ) _Gα,β_ ( _z_ ) _−_ _z_ [2] _[α]_ (1 _−_ _z_ [2] _[β]_ ) _Gα,β_ ( _z_ [2] ) = 0 _._


Note that _Fα,β_ ( _z_ ) (mod 2) = _Gα,β_ ( _z_ ) (mod 2) is not rational over F2. To
conclude, it suffices to apply Theorem 4.1 (i).


Recall here that the regular paperfolding sequence ( _un_ ) _n≥_ 0 on _{_ 0 _,_ 1 _}_ is
defined recursively by _u_ 4 _n_ = 1, _u_ 4 _n_ +2 = 0, and _u_ 2 _n_ +1 = _un_, for all integers
_n ≥_ 0. The _p_ -adic regular paperfolding numbers are defined by



_fRP F_ ( _b_ ) :=





_unb_ _[n]_ _,_


_n≥_ 0



where _p_ is a prime number, _w_ a positive integer, and _b_ = _p_ _[w]_ . Recall also
that the regular paperfolding sequence is 4-automatic but not ultimately
periodic (see for example [AS03]), thus all the regular paperfolding _p_ -adic
numbers _fRP F_ ( _b_ ) are transcendental.


**Theorem 4.5.** _Let p be a prime number, w a positive integer, and b_ = _p_ _[w]_ _._
_Then, the irrationality exponent of the regular paperfolding p-adic number_
_fRP F_ ( _b_ ) _is_ _equal_ _to_ 2


_Proof_ . It suffices to apply Theorem 4.4 to _G_ 0 _,_ 2( _z_ ).


17


Stern’s sequence ( _an_ ) _n≥_ 0 and its twisted version ( _bn_ ) _n≥_ 0 (see [BV13,
Ba10, St58]) are defined respectively by


     - _a_ 0 = 0 _,_ _a_ 1 = 1 _,_
_a_ 2 _n_ = _an,_ _a_ 2 _n_ +1 = _an_ + _an_ +1 ( _n ≥_ 1) _,_


and

    - _b_ 0 = 0 _,_ _b_ 1 = 1 _,_
_b_ 2 _n_ = _−bn,_ _b_ 2 _n_ +1 = _−_ ( _bn_ + _bn_ +1) ( _n ≥_ 1) _._



_∞_



_n_ =0



_bn_ +1 _z_ _[n]_ . Our next result gives the



Put _S_ ( _z_ ) =



_∞_



_n_ =0



_an_ +1 _z_ _[n]_ and _T_ ( _z_ ) =



exact irrationality exponent of the _p_ -adic (twisted) Stern numbers.


**Theorem 4.6.** _Let p be a prime number, w a positive integer, and b_ = _p_ _[w]_ _._
_Then,_ _the_ _p-adic_ _numbers_ _S_ ( _b_ ) _and_ _T_ ( _b_ ) _are_ _transcendental_ _and_ _their_
_irrationality_ _exponents_ _are_ _equal_ _to_ 2 _._


_Proof_ . From the above definitions, we obtain (see also [BV13])


_S_ ( _z_ ) = (1 + _z_ + _z_ [2] ) _S_ ( _z_ [2] ) _,_ _T_ ( _z_ ) = 2 _−_ (1 + _z_ + _z_ [2] ) _T_ ( _z_ [2] ) _._


Han has recently shown in [H15b] that for all integers _n ≥_ 2, we have



_n_ ( _S_ )

_≡_ _[H][n]_ [(] _[T]_ [)]
2 _[n][−]_ [2] 2 _[n][−]_ [2]



_Hn_ ( _S_ )



_≡_
2 _[n][−]_ [2]




- 0 _,_ if _n ≡_ 0 _,_ 1 (mod 4) _,_
1 _,_ if _n ≡_ 2 _,_ 3 (mod 4) _._



Hence there exists an increasing sequence of positive integers ( _ni_ ) _i≥_ 0 such
that _Hni_ ( _S_ ) _Hni_ ( _T_ ) = 0 for all integers _i ≥_ 0, and lim _ni_ +1 = 1. The rest



_ni_ +1



_i→∞_



_i_ +1 = 1. The rest

_ni_



follows from Theorem 3.1.


**Theorem** **4.7.** _Let_ _f_ ( _z_ ) _∈_ Z[[ _z_ ]] _be_ _a_ _power_ _series_ _defined_ _by_



(4 _._ 7) _f_ ( _z_ ) =



_∞_



_n_ =0



_C_ ( _z_ [3] _[n]_ )
_D_ ( _z_ [3] _[n]_ ) _[,]_



_with_ _D_ ( _z_ ) _, C_ ( _z_ ) _∈_ Z[ _z_ ] _such_ _that_ _C_ (0) = _D_ (0) = 1 _._ _Let_ _p_ _be_ _a_ _prime_
_number,_ _w_ _a positive integer,_ _and b_ = _p_ _[w]_ _such that C_ ( _b_ [3] _[m]_ ) _D_ ( _b_ [3] _[m]_ ) = 0 _for_
_all_ _integers_ _m ≥_ 0 _._ _If_ _f_ ( _z_ ) (mod 3) _is_ _not_ _a_ _rational_ _function,_ _then_ _f_ ( _b_ ) _is_
_transcendental_ _and_ _its_ _irrationality_ _exponent_ _is_ _equal_ _to_ 2 _._


_Proof_ . Over the finite field F3, the power series _F_ ( _z_ ) = _f_ ( _z_ ) (mod 3)
satisfies the quadratic equation _−D_ ( _z_ )+ _C_ ( _z_ ) _F_ ( _z_ ) [2] = 0. Consequently by
Theorem 5.2 (iv) in [BHWY15], the sequence _H_ ( _F_ ) is ultimately periodic.
Since _F_ ( _z_ ) is not a rational function in F3[[ _z_ ]], there exists an increasing


18


sequence of positive integers ( _ni_ ) _i≥_ 0 such that _Hni_ ( _F_ ) = 0 for all integers
_i ≥_ 0 and lim _ni_ +1 = 1. The conclusion follows from Theorem 3.1.



_ni_ +1



_i→∞_



_i_ +1 = 1. The conclusion follows from Theorem 3.1.

_ni_



Letting _C_ ( _z_ ) = 1 _−_ _z_ (resp. _C_ ( _z_ ) = 1 _±_ _z_ _−_ _z_ [2] ) and _D_ ( _z_ ) = 1 in
Theorem 4.7, we obtain at once the following corollary. The underlying
Hankel determinants are evaluated in [H15a].


**Corollary** **4.8.** _Let_ _p_ _be_ _a_ _prime_ _number,_ _w_ _a_ _positive_ _integer,_ _and_ _b_ =
_p_ _[w]_ _._ _Then,_ _the_ _p-adic_ _numbers_





(1 _−_ _b_ [3] _[k]_ ) _and_


_k≥_ 0





(1 _± b_ [3] _[k]_ _−_ _b_ [2] _[·]_ [3] _[k]_ )


_k≥_ 0



_are_ _transcendental_ _and_ _their_ _irrationality_ _exponents_ _are_ _equal_ _to_ 2 _._


The Cantor sequence ( _vn_ ) _n≥_ 0 on _{_ 0 _,_ 1 _}_ is defined as follows: for all
integers _n_ _≥_ 0, we have _vn_ = 1 if and only if the ternary expansion of _n_
does not contain the digit 1. The Cantor _p_ -adic numbers take the form



_fC_ ( _b_ ) :=





_vnb_ _[n]_ _,_


_n≥_ 0



where _p_ is a prime number, _w_ a positive integer, and _b_ = _p_ _[w]_ . Recall
also that the Cantor sequence is 3-automatic but not ultimately periodic
(see for example [AS03]), thus all the _p_ -adic Cantor numbers _fC_ ( _b_ ) are
transcendental. Note finally that _fC_ ( _z_ ) = (1 + _z_ [2] ) _fC_ ( _z_ [3] ).


**Theorem 4.9.** _Let p be a prime number, w a positive integer, and b_ = _p_ _[w]_ _._
_Then,_ _the_ _irrationality_ _exponent_ _of_ _the_ _Cantor_ _p-adic_ _number_ _fC_ ( _b_ ) _is_
_equal_ _to_ 2 _._


_Proof_ . Apply Theorem 4.7 with _C_ ( _z_ ) = 1 + _z_ [2] and _D_ ( _z_ ) = 1.


We give below further concrete examples of transcendental numbers
with irrationality exponent equal to 2.


In [Va15], V¨a¨an¨anen studied the following two power series



_L_ ( _z_ ) =



_∞_



_j_ =0



_z_ [2] _[j]_

- _j−_ 1
_i_ =0 [(1] _[ −]_ _[z]_ [2] _[i]_ [)]



_,_ _M_ ( _z_ ) =



_∞_



_j_ =0



( _−_ 1) _[j]_ _z_ [2] _[j]_

- _j−_ 1
_i_ =0 [(1] _[ −]_ _[z]_ [2] _[i]_ [)]



_,_



which satisfy, respectively, the functional equations


_z_ ( _z −_ 1) + (1 _−_ _z_ ) _L_ ( _z_ ) _−_ _L_ ( _z_ [2] ) = 0 _,_

_z_ ( _z −_ 1) + (1 _−_ _z_ ) _M_ ( _z_ ) + _M_ ( _z_ [2] ) = 0 _._


One can check directly that neither _L_ ( _z_ ) nor _M_ ( _z_ ) is rational modulo 2.


19


**Theorem** **4.10.** _Let_ _p_ _be_ _a_ _prime_ _number,_ _w_ _a_ _positive_ _integer,_ _and_
_b_ = _p_ _[w]_ _._ _Then,_ _the_ _p-adic_ _numbers_ _L_ ( _b_ ) _and_ _M_ ( _b_ ) _are_ _transcendental_ _and_
_their_ _irrationality_ _exponents_ _are_ _equal_ _to_ 2 _._


_Proof_ . It suffices to apply Theorem 4.1 (ii).


Fu and Han [FH16] studied the Hankel determinants of the following
power series _F_ 5, _F_ 11, _F_ 13, _F_ 17 _A_, and _F_ 17 _B_, satisfying the equations


_F_ 5( _z_ ) = (1 _−_ _z −_ _z_ [2] _−_ _z_ [3] + _z_ [4] ) _F_ 5( _z_ [5] ) _,_

_F_ 11( _z_ ) = (1 _−_ _z −_ _z_ [2] + _z_ [3] _−_ _z_ [4] + _z_ [5] + _z_ [6] + _z_ [7] + _z_ [8] _−_ _z_ [9] _−_ _z_ [10] ) _F_ 11( _z_ [11] ) _,_

_F_ 13( _z_ ) = (1 _−_ _z −_ _z_ [2] + _z_ [3] _−_ _z_ [4] _−_ _z_ [5] _−_ _z_ [6] _−_ _z_ [7] _−_ _z_ [8]

+ _z_ [9] _−_ _z_ [10] _−_ _z_ [11] + _z_ [12] ) _F_ 13( _z_ [13] )

_F_ 17 _A_ ( _z_ ) = (1 _−_ _z −_ _z_ [2] + _z_ [3] _−_ _z_ [4] + _z_ [5] + _z_ [6] + _z_ [7] + _z_ [8] + _z_ [9]

+ _z_ [10] + _z_ [11] _−_ _z_ [12] + _z_ [13] _−_ _z_ [14] _−_ _z_ [15] + _z_ [16] ) _F_ 17 _A_ ( _z_ [17] ) _,_

_F_ 17 _B_ ( _z_ ) = (1 _−_ _z −_ _z_ [2] _−_ _z_ [3] + _z_ [4] + _z_ [5] _−_ _z_ [6] + _z_ [7] + _z_ [8] + _z_ [9]

_−_ _z_ [10] + _z_ [11] + _z_ [12] _−_ _z_ [13] _−_ _z_ [14] _−_ _z_ [15] + _z_ [16] ) _F_ 17 _B_ ( _z_ [17] )


and established that they verify the following relations


_Hn_ ( _F_ 5) _/_ 2 _[n][−]_ [1] _≡_ _Hn_ ( _F_ 11) _/_ 2 _[n][−]_ [1] _≡_ _Hn_ ( _F_ 13) _/_ 2 _[n][−]_ [1] _≡_ 1 (mod 2) _,_

_Hn_ ( _F_ 17 _A_ ) _/_ 2 _[n][−]_ [1] _≡_ _Hn_ ( _F_ 17 _B_ ) _/_ 2 _[n][−]_ [1] _≡_ 1 (mod 2) _._


All these power series satisfy the conditions of Theorem 3.1, thus we obtain
the following result.


**Theorem** **4.11.** _Let_ _p_ _be_ _a_ _prime_ _number,_ _w_ _a_ _positive_ _integer,_ _and_
_b_ = _p_ _[w]_ _._ _Then,_ _all_ _the_ _p-adic_ _numbers_ _F_ 5( _b_ ) _,_ _F_ 11( _b_ ) _,_ _F_ 13( _b_ ) _,_ _F_ 17 _A_ ( _b_ ) _,_
_F_ 17 _B_ ( _b_ ) _are transcendental and their irrationality exponents are equal to_ 2 _._


**Acknowledgment** This work started as the first author visited Tsinghua
University. He thanks warmly his colleagues for their hospitality. JiaYan YAO would like to thank the National Natural Science Foundation of
China (Grants no. 10990012 and 11371210) for partial financial support.
The authors are also grateful to Keijo V¨a¨an¨anen for having informed them
on Matala-Aho’s paper [Mata93]. Finally they would like to thank heartily
the anonymous referee for pertinent comments and valuable suggestions.


**References**


`[AB07]` Adamczewski, B.; Bugeaud, Y. - On the complexity of algebraic numbers.
I. Expansions in integer bases, _Ann._ _of_ _Math._, **165** ( __ ), pp. 547–565.


20


`[AR09]` Adamczewski, B.; Rivoal, T.  - Irrationality measures for some automatic
real numbers, _Math._ _Proc._ _Cambridge_ _Philos._ _Soc._, **147** ( __ ), pp. 659–678.

`[Al87]` Allouche, J.-P.  - Automates finis en th´eorie des nombres, _Exposition._ _Math._,

**5** ( __ ), pp. 239–266.

`[AS03]` Allouche, J.-P.; Shallit, J..  - _Automatic_ _sequences._ _Theory,_ _applications,_

_generalizations_, Cambridge University Press, Cambridge, __ . xvi+571 pages.

`[Ba10]` Bacher, R.  - Twisting the Stern sequence, `arxiv.org/abs/1005.5627`, __,
19 pages.

`[BG96]` Baker, G. A. Jr.; Graves-Morris, P.  - _Pad´e approximants_, Second edition.

Encyclopedia of Mathematics and its Applications, **59** . Cambridge University
Press, Cambridge, __ . xiv+746 pages.

`[Be94]` Becker, P.-G.  - _k_ -regular power series and Mahler-type functional equations,

_J._ _Number_ _Theory_, **49** ( __ ), pp. 269-286.

`[Br80]` Brezinski, C.  - _Pad´e-type_ _approximation_ _and_ _general_ _orthogonal_ _polynomials_,

International Series of Numerical Mathematics, **50** . Birkh¨auser Verlag, __ .
250 pages.

`[Bu04]` Bugeaud, Y.  - _Approximation_ _by_ _algebraic_ _numbers_, Cambridge Tracts in
Mathematics, **160** . Cambridge University Press, Cambridge, __ . xvi+274
pages.

`[Bu08]` Bugeaud, Y.  - Diophantine approximation and Cantor sets, _Math._ _Ann_, **341**

( __ ), pp. 677–684.

`[Bu11]` Bugeaud, Y.  - On the rational approximation to the Thue-Morse-Mahler num
bers, _Ann._ _Inst._ _Fourier_ _(Grenoble)_, **61** ( __ ), pp. 2065–2076.

`[Bu12]` Bugeaud, Y.  - _Distribution modulo one and Diophantine approximation_, Cam
bridge Tracts in Mathematics, **193** . Cambridge University Press, Cambridge,
__ . xvi+300 pages.

`[BHWY15]` Bugeaud, Y.; Han, G.-N.; Wen, Z.-Y.; Yao, J.-Y. - Hankel determinants,

Pad´e approximations, and irrationality exponents, _Int._ _Mat._ _Res._ _Not._ _IMRN_,
**2016** ( __ ), pp. 1467–1496.

`[BV13]` Bundschuh, P.; V¨a¨an¨anen, K.  - Algebraic independence of the generating
functions of Stern’s sequence and of its twist, _J._ _Th´eor._ _Nombres_ _Bordeaux_, **25**
( __ ), pp. 43–57.

`[Co15]` Coons, M.  - Addendum to: On the rational approximation of the sum of the

reciprocals of the Fermat numbers, _Ramanujan_ _J._, **37** ( __ ), pp. 109–111.

`[Dub14]` Dubickas, A. - On the approximation of the Thue–Morse generating sequence,

_Bull._ _Math._ _Soc._ _Sci._ _Math._ _Roumanie_, **57** ( __ ), pp. 59–71.

`[Fa06]` Fatou, P.  - S´eries trigonom´etriques et s´eries de Taylor, _Acta Math._, **30** ( __ ),

pp. 335–400.

`[FH16]` Fu, H.; Han, G.-N.  - Computer assisted proof for Apwenian sequences related

to Hankel determinants, ISSAC 2016 Conference, Waterloo, Ontario, Canada,
__, 8 pages.

`[Gr72]` Gros, Luc-Agathon-Louis.  - Th´eorie du baguenodier par un clerc de notaire

lyonnais, _Imprimerie_ _d’Aim´e_ _Vingtrinier_, __ .

`[H15a]` Han, G.-N.  - Hankel determinant calculus for the Thue-Morse and related
sequences, _J._ _Number_ _Theory_, **147** ( __ ), pp. 374-395.

`[H15b]` Han, G.-N.  - Hankel continued fraction and its applications,

`http://arxiv.org/abs/1406.1593`, __, 22 pages.

`[HKMP13]` Hinz, A. M.; Klavˇzar, S.; Milutinovi´c, U.; Petr, C. - _The_ _tower_ _of_
_Hanoi—myths_ _and_ _maths_, Birkh¨auser/Springer Basel AG, Basel, __ .

`[Ma29]` Mahler, K.  - Arithmetische Eigenschaften der L¨osungen einer Klass von Funk
tionalgleichungen, _Math._ _Ann._, **101** ( __ ), pp. 342-366.

`[Ma30a]` Mahler, K. - Arithmetische Eigenschaften einer Klasse transzendental-transzendenter

Funktionen, _Math._ _Z._, **32** ( __ ), pp. 545–585.

`[Ma30b]` Mahler, K. - Uber das Verschwinden von Potenzreihen mehrerer Ver¨anderlichen [¨]

in speziellen Punktfolgen, _Math._ _Ann._, **103** ( __ ), pp. 573–587.

`[Ma61]` Mahler, K.  - _Lectures_ _on_ _diophantine approximation_, Notre Dame University,


21


__ . xi+188 pages.

`[Mata93]` Matala-Aho, T. - On Diophantine approximations of the Rogers–Ramanujan

continued fraction, _J._ _Number_ _Theory_, **45** ( __ ), pp. 215–227.

`[MM09]` Matala-Aho, T.; Meril¨a V.  - On Diophantine approximations of Ramanujan

type _q_ -continued fraction, _J._ _Number_ _Theory_, **129** ( __ ), pp. 1044–1055.

`[Sa63]` Salem, R.  - _Algebraic_ _numbers_ _and_ _Fourier_ _analysis_, D. C. Heath and Co.,
Boston, Mass., __ . x+68 pages.

`[St58]` Stern, M. A.  - Uber eine zahlentheoretische Funktion, [¨] _J. Reine Angew._ _Math._,

**55** ( __ ), pp. 193–220.

`[SW88]` Sharif, H.; Woodcock, C. F.  - Algebraic functions over a field of positive characteristic and Hadamard products, _J._ _London_ _Math._ _Soc._, **37** ( __ ),
pp. 395–403.

`[Sc06]` Schikhof, W. H.  - _Ultrametric_ _Calculus_, Cambridge University Press, __ .
xii+306 pages.

`[Va15]` V¨a¨an¨anen, K.  - On rational approximations of certain Mahler functions with

a connection to the Thue–Morse sequence, _Int._ _J._ _Number_ _Theory_, **11** ( __ ),
pp. 487–493.

`[WX06]` Wang, T.-Q; Xu, G.-S.  - _p_ -adic transcendence measures for the values of
functions satisfying algebraic functional equation of Mahler type, _Adv._ _Math._
_(China)_, **35** ( __ ), pp. 463–475.


Yann BUGEAUD, I.R.M.A., Universit´e de Strasbourg et CNRS, 7, rue
Ren´e-Descartes, 67084 Strasbourg, France, `bugeaud@math.unistra.fr`


Jia-Yan YAO, Department of Mathematics, Tsinghua University, Beijing
100084, China, `jyyao@math.tsinghua.edu.cn`


22


