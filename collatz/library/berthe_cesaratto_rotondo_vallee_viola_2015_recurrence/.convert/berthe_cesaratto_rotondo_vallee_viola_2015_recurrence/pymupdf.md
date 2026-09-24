# **Recurrence function on Sturmian words:** **a probabilistic study**

V. Berth´e [1], E. Cesaratto [2], P. Rotondo [3], B. Vall´ee [4], and A. Viola [3]


1 LIAFA, CNRS UMR 7089, Univ. Paris Diderot, France
2 Conicet and Univ. Nac. of Gral. Sarmiento, Argentina
3 Universidad de la Rep´ublica,Uruguay
4 GREYC, CNRS UMR 6072, Univ. de Caen, France


**Abstract.** This paper is a first attempt to describe the probabilistic
behaviour of a random Sturmian word. It performs the probabilistic
analysis of the recurrence function which provides precise information
on the structure of such a word. With each Sturmian word of slope _α_,
we associate particular sequences of factor lengths which have a given
“position” with respect to the sequence of continuants of _α_, we then let
_α_ to be uniformly drawn inside the unit interval [0 _,_ 1]. This probabilistic
model is well-adapted to better understand the role of the position in
the recurrence properties.


**1** **Introduction**


The recurrence function measures the “complexity” of an infinite word and describes the possible occurrences of finite factors inside it together with the maximal gaps between successive occurrences. This recurrence function is thus widely
studied, notably in the case of Sturmian words (see [3,9]) which are in a precise
sense the simplest infinite words which are not eventually periodic (see e.g. [8]).
With each Sturmian word is associated an irrational number _α_, and many of
its characteristics depend on the continued fraction expansion of _α_ . This is in
particular the case for the recurrence function _n_ _�→_ _Rα_ ( _n_ ), where the integer
_Rα_ ( _n_ ) is the length of the smallest “window” which is needed for discovering
the set _Lα_ ( _n_ ) of all the finite factors of length _n_ inside _α_ . As this set _Lα_ ( _n_ ) is
widely used in many applications of Sturmian words (for instance quasicrystals,
or digital geometry), the function _n_ _�→_ _Rα_ ( _n_ ) thus intervenes very often as a
pre-computation cost, and it is important to better understand this function “on
average”, when the real _α_ is randomly chosen in the unit interval.
Most of the classical studies on the recurrence function deal with a _fixed_ _α_, and
the usual focus is put on _extremal_ behaviours of the recurrence function. Here,
we adopt a “dual” approach which is probabilistic: with each _α_, we associate
_particular_ sequences of indices _n_ (i.e., factor lengths), which have a _given_ “position” with respect to the sequence of continuants ( _qk_ ( _α_ )) _k_, we then let _α_ be
_uniformly_ _drawn_ inside the unit interval, and we perform a _probabilistic_ study to
better understand the role of the position in the recurrence function.
The expression of the recurrence function is recalled in Section 2. Our viewpoint
and our main results are given in Section 3. Proofs are provided in Section 4.


2 V. Berth´e, E. Cesaratto, P. Rotondo, B. Vall´ee, and A. Viola


**2** **The** **recurrence** **function** **of** **Sturmian** **words**



_√_



**Notation.** In the sequel _ϕ_ = ( 5 _−_ 1) _/_ 2 = 0 _._ 6180339 _. . ._ stands for the inverse

of the golden ratio, and for two integers _a, b_, the set of integers _n_ that satisfy
_a ≤_ _n ≤_ _b_ is denoted by [[ _a, b_ ]] := [ _a, b_ ] _∩_ N.
We consider a finite set _A_ of _symbols_, called _alphabet_ . Let _u_ = ( _un_ ) _n∈_ N be an
infinite word in _A_ [N] . A finite word _w_ of length _n_ is a factor of _u_ if there exists an
index _m_ for which _w_ = _um . . . um_ + _n−_ 1. Let _Lu_ ( _n_ ) stand for the set of factors of
length _n_ of _u_ . Two functions describe the set _Lu_ ( _n_ ) inside the word _u_, namely
the complexity and the recurrence function.

The ( _factor_ ) _complexity function_ of the infinite word _u_ is defined as the sequence
_n_ _�→_ _pu_ ( _n_ ) := _|Lu_ ( _n_ ) _|_ . The eventually periodic words are the simplest ones, in
terms of the complexity function, and satisfy _pu_ ( _n_ ) _≤_ _n_ for some _n_ . The simplest
words that are not eventually periodic satisfy the equality _pu_ ( _n_ ) = _n_ +1 for each
_n_ _≥_ 0 _._ Such words do exist, they are called _Sturmian_ _words_ . Moreover, Morse
and Hedlund provided a powerful arithmetic description of Sturmian words (see
also [8] for more on Sturmian words).



**Notation.** In the sequel _ϕ_ = (



**Proposition** **1.** [Morse and Hedlund][9] _Associate_ _with_ _a_ _pair_ ( _α, β_ ) _∈_ [0 _,_ 1] [2]

_the_ _two_ _infinite_ _words_ S( _α, β_ ) _and_ S( _α, β_ ) _whose_ _n-th_ _symbols_ _are_ _respectively_


_u_ ~~_n_~~ = _⌊α_ ( _n_ + 1) + _β⌋−⌊αn_ + _β⌋,_ _un_ = _⌈α_ ( _n_ + 1) + _β⌉−⌈αn_ + _β⌉._


_Then_ _a_ _word_ _u ∈{_ 0 _,_ 1 _}_ [N] _is_ _Sturmian_ _if_ _and_ _only_ _if_ _it_ _equals_ S( _α, β_ ) _or_ S( _α, β_ )
_for_ _a_ _pair_ ( _α, β_ ) _formed_ _with_ _an_ _irrational_ _α ∈_ ]0 _,_ 1[ _and_ _a_ _real_ _β_ _∈_ [0 _,_ 1[ _._


It is also important to study where finite factors occur inside the infinite word
_u_ . An infinite word _u_ _∈A_ [N] is _uniformly_ _recurrent_ if every factor of _u_ appears
infinitely often and with bounded gaps. More precisely, denote by _wu_ ( _q, n_ ) the
minimal number of symbols _uk_ with _k_ _≥_ _q_ which have to be inspected for
discovering the whole set _Lu_ ( _n_ ) from the index _q_ . Then,the integer _wu_ ( _q, n_ ) is a
sort of “waiting time”. Then _u_ is uniformly recurrent if each set _{wu_ ( _q, n_ ); _q_ _∈_
N _}_ is bounded, and the _recurrence_ _function_ _n �→_ _Ru_ ( _n_ ) is defined as

_Ru_ ( _n_ ) := max _{wu_ ( _q, n_ ); _q_ _∈_ N _}_ .

We then recover the usual definition: Any factor of length _Ru_ ( _n_ ) of _u_ contains all
the factors of length _n_ of _u_, and the length _Ru_ ( _n_ ) is the smallest integer which
satisfies this property. The inequality _Ru_ ( _n_ ) _≥_ _pu_ ( _n_ ) + _n −_ 1 thus holds.
Any Sturmian word is uniformly recurrent. Its recurrence function only depends
on the slope _α_ and is thus denoted by _n_ _�→_ _Rα_ ( _n_ ). Moreover, it only depends
on _α_ via its _continuants_ . We now recall this notion which plays a central role in
the paper. Consider the _continued_ _fraction_ _expansion_ of the irrational _α_



1
_α_ =



1
_m_ 1 +



= [ _m_ 1 _, m_ 2 _, . . ., mk, . . ._ ] _._



... + 1



_mk_ + [1]



...


Recurrence function on Sturmian words: a probabilistic study 3


The positive integers _mk_ are called the _partial_ _quotients_ . The truncated expansion [ _m_ 1 _, . . ., mk_ ] at depth _k_ defines a rational, and the _continuant_ _qk_ ( _α_ ) is the
denominator of this rational. The continuant sequence satisfies _q−_ 1 = 0 _, q_ 0 = 1
and for any _k_ _≥_ 1 the recurrence _qk_ = _mkqk−_ 1 + _qk−_ 2 for all _k_ .
The following result due to Morse and Hedlund relates the recurrence function
_Rα_ ( _n_ ) and the sequence _k_ _�→_ _qk_ ( _α_ ).


**Proposition** **2.** [Morse and Hedlund] [9] _For any Sturmian word of slope α, the_
_recurrence_ _function_ _n �→_ _Rα_ ( _n_ ) _is_ _piecewise_ _affine_ _and_ _satisfies_


_Rα_ ( _n_ ) = _n −_ 1 + _qk_ ( _α_ ) + _qk−_ 1( _α_ ) _,_ _for_ _any_ _n ∈_ [[ _qk−_ 1( _α_ ) _, qk_ ( _α_ ) _−_ 1]] _._



Rα (n)


30


25


20


15


10


5



Rα (n)


40


30


20


10









**Fig. 1.** Two instances of recurren ~~_√_~~ ce functions _n �→_ _Rα_ ( _n_ ) associated with _α_ = _ϕ_ [2] (left)
and _α_ = 1 _/e_ (right), with _ϕ_ = ( 5 _−_ 1) _/_ 2 being the inverse of the golden ratio.



~~_√_~~



5 _−_ 1) _/_ 2 being the inverse of the golden ratio.



It is thus natural to study the quotient _S_ ( _α, n_ ) := ( _Rα_ ( _n_ )+1) _/n_ . When _n_ belongs
to the interval [[ _qk−_ 1( _α_ ) _, qk_ ( _α_ ) _−_ 1]], this quotient depends itself on two quotients:
the quotient _xk_ ( _α_ ) := _qk−_ 1( _α_ ) _/qk_ ( _α_ ), and the quotient _yk_ ( _α_ ) := _n/qk_ ( _α_ ), and




[) + 1]

= 1 + [1 +] _[ x][k]_ [(] _[α]_ [)]
_n_ _yk_ ( _α_ )



_S_ ( _α, n_ ) := _[R][α]_ [(] _[n]_ [) + 1]



_._ (1)
_yk_ ( _α_ )



As _yk_ ( _α_ ) belongs to the interval [ _xk_ ( _α_ ) _,_ 1], the following bounds hold


1
2 + _xk_ ( _α_ ) _≤_ _[R][α]_ [(] _[n]_ [) + 1] _≤_ 2 + (2)
_n_ _xk_ ( _α_ )


(the lower bound holds for _n_ close to _qk_ ( _α_ ) whereas the upper bound is attained
for _n_ = _qk−_ 1( _α_ )).
The ratio _xk_ ( _α_ ) belongs to ]0 _,_ 1], and the Borel-Bernstein Theorem (see e.g. [6])
proves that lim inf _k→∞_ _xk_ ( _α_ ) = 0 for almost any irrational _α_ . More precisely:


**Proposition** **3.** ( _i_ ) _For_ _any_ _irrational_ _real_ _α,_ _one_ _has_



lim inf

_n→∞_



_Rα_ ( _n_ ) _≤_ 3 _._

_n_



( _ii_ ) [Morse and Hedlund] [9] _For_ _almost_ _any_ _irrational_ _α,_ _one_ _has_



_Rα_ ( _n_ )
_n_ (log _n_ ) [1+] _[ε]_ [= 0] _[for]_ _[ε >]_ [ 0] _[.]_



lim sup

_n→∞_



_Rα_ ( _n_ )
_and_ lim sup
_n_ log _n_ [= +] _[∞][,]_ _n→∞_


4 V. Berth´e, E. Cesaratto, P. Rotondo, B. Vall´ee, and A. Viola


**3** **Probabilistic** **model** **and** **main** **results**


The two extreme bounds in Eq.(2) may be very different, notably when _xk_ ( _α_ ) is
small. We wish to study the behaviour of the ratio _S_ ( _α, n_ ) when _n_ is any integer
in [[ _qk−_ 1( _α_ ) _, qk_ ( _α_ ) _−_ 1]]. Eq.(1) shows the role of the quotient _n/qk_ (called _yk_ ( _α_ )
there) and leads to the notion of _position_ .


**3.1** **Position.**


We consider a fixed sequence ( _µk_ ) _k_ with values in [0 _,_ 1[, and for each _α_ _∈I_ :=

[0 _,_ 1], and each _k_ _∈_ N, we consider the real number at (barycentric) position _µk_
inside the interval [[ _qk−_ 1( _α_ ) _, qk_ ( _α_ ) _−_ 1]], namely

_n_       - _k_ _[⟨][µ][k][⟩]_ ( _α_ ) := _qk−_ 1( _α_ ) + _µk_ ( _qk_ ( _α_ ) _−_ _qk−_ 1( _α_ )),
together with its integer part (which belongs to [[ _qk−_ 1( _α_ ) _, qk_ ( _α_ ) _−_ 1]]),



_n_ _[⟨][µ][k][⟩]_



_k_ _[⟨][µ][k][⟩]_ ( _α_ ) = _⌊n_ - _[⟨]_ _k_ _[µ][k][⟩]_



_k_ _[k]_ ( _α_ ) _⌋_ = _qk−_ 1( _α_ ) + _⌊µk_ ( _qk_ ( _α_ ) _−_ _qk−_ 1( _α_ )) _⌋._



The subsequence ( _n_ _[⟨][µ][k][⟩]_



The subsequence ( _nk_ _[k]_ ( _α_ )) _k_ is _the_ _subsequence_ _associated_ _with_ _the_ _positions_ _µk_ .

We are interested in the subsequence of _n �→_ _S_ ( _α, n_ ) associated with the subsequence _{n_ _[⟨][µ][k][⟩]_ ( _α_ ) _,_ _k_ _∈_ N _}_, and we then let _S_ _[⟨][µ][k][⟩]_ ( _α_ ) := _S_ ( _α, n_ _[⟨][µ][k][⟩]_ ( _α_ )), namely



_k_ _[⟨][µ][k][⟩]_ ( _α_ ) _,_ _k_ _∈_ N _}_, and we then let _Sk_ _[⟨][µ][k][⟩]_



_k_ _[⟨][µ][k][⟩]_ ( _α_ ) := _S_ ( _α, n_ _[⟨]_ _k_ _[µ][k][⟩]_



_k_ _[k]_ ( _α_ )), namely



_k_ _[⟨][µ][k][⟩]_ ( _α_ ) = 1 + _[q][k][−]_ [1][(] _[⟨][α][µ]_ [) +] _[⟩]_ _[ q][k]_ [(] _[α]_ [)]



_qk−_ 1( _α_ ) + _qk_ ( _α_ )
= 1 + (3)
_qk−_ 1( _α_ ) + _⌊µk_ ( _qk_ ( _α_ ) _−_ _qk−_ 1( _α_ ) _⌋_ _[.]_



_S_ _[⟨][µ][k][⟩]_



_n_ _[⟨][µ][k][⟩]_



_k_ _[k]_ ( _α_ )



If we drop the integer part in the expression of _S_ _[⟨][µ][k][⟩]_



If we drop the integer part in the expression of _Sk_ _[k]_, we deal with the sequence

_S_ - _k_ _[⟨][µ][k][⟩]_ ( _α_ ) := _S_ ( _α,_ - _n_ _[⟨]_ _k_ _[µ][k][⟩]_ ( _α_ )), namely,



_k_ _[k]_ ( _α_ )), namely,



_S_ - _k_ _[⟨][µ][k][⟩]_ ( _α_ ) = 1 + _[q][k][−]_ [1][(] _[α]_ [) +] _[ q][k]_ [(] _[α]_ [)]

_n_        - _[⟨]_ _k_ _[µ][k][⟩]_ ( _α_ )



_qk−_ 1( _α_ ) + _qk_ ( _α_ )
= 1 + (4)
_qk−_ 1( _α_ ) + _µk_ ( _qk_ ( _α_ ) _−_ _qk−_ 1( _α_ )) _[,]_



which is expressed with the two sequences ( _xk_ ( _α_ )) _k_ and ( _µk_ ) as


1 + _x_
_S_     - _k_ _[⟨][µ][k][⟩]_ ( _α_ ) = _fµk_ ( _xk_ ( _α_ )) with _fµ_ ( _x_ ) := 1 + _x_ + _µ_ (1 _−_ _x_ ) _[.]_ (5)


The study of the function _fµ_ provides a precise knowledge on the sequence

_S_ - _k_ _[⟨][µ][k][⟩]_ ( _α_ ), that may be “tranfered” to the sequence _Sk_ _[⟨][µ][k][⟩]_ ( _α_ ) since the two se
quences are “close enough”. The following result provides such a first instance
of this strategy:


**Proposition** **4.** _Consider a sequence_ ( _µk_ ) _k_ _with µk_ _∈_ [0 _,_ 1] _, and let α ∈_ [0 _,_ 1] _\_ Q _._


( _i_ ) _Denote_ _by_ _mk_ _the_ _k-th_ _partial_ _quotient_ _of_ _α._ _Then,_ _xk_ ( _α_ ) _≤_ 1 _/_ ( _mk_ + 1) _and_




- _mk_ + 2
3 _,_ 1 +
_µkmk_ + 1



_S_ - _k_ _[⟨][µ][k][⟩]_ ( _α_ ) _∈_




- _mk_ + 2 1 + _µkmk_ + 1 _[,]_ [ 3] _or_ _S_ - _k_ _[⟨][µ][k][⟩]_ ( _α_ ) _∈_







_depending_ _whether_ _µk_ _∈_ [1 _/_ 2 _,_ 1] _or_ _µk_ _∈_ [0 _,_ 1 _/_ 2] _._


Recurrence function on Sturmian words: a probabilistic study 5


( _ii_ ) _The_ _sequence_ _Sk_ _[⟨][µ][k][⟩]_ ( _α_ ) _is_ _bounded_ _if_ _α_ _has_ _bounded_ _partial_ _quotients_ _or_ _if_ _the_

_sequence_ ( _µk_ ) _admits_ _a_ _strictly_ _positive_ _lower_ _bound._


_Proof._ The map _fµ_ : [0 _,_ 1] _→_ R is strictly decreasing when _µ_ _∈_ ]0 _,_ 1 _/_ 2[, and
strictly increasing when _µ ∈_ ]1 _/_ 2 _,_ 1[. This is the constant function equal to 3 when
_µ_ = 1 _/_ 2. For any _a_ _∈_ ]0 _,_ 1[, the image _fµ_ ([ _a,_ 1]) is the interval with endpoints 3
and _fµ_ ( _a_ ). This proves Assertion ( _i_ ).

With the two inequalities



_n_ - _[⟨]_ _k_ _[µ][⟩]_ _≥_ _n_ _[⟨]_ _k_ _[µ][⟩]_




_[⟨]_ _k_ _[µ][⟩]_ _≥_ _qk−_ 1 _≥_ _ϕ_ [1] _[−][k]_, 0 _≤_ _n_ - _[⟨]_ _k_ _[µ][⟩]_ _−_ _n_ _[⟨]_ _k_ _[µ][⟩]_



_k_ _≤_ 1,



we obtain the inequality



_qk_ + _qk−_ 1

_n_  - _[⟨]_ _k_ _[µ][⟩]_



_k_ _[⟨][µ][⟩]_ = _[q][k][⟨][µ]_ [ +] _[⟩]_ _[ q][k][⟨][−][µ]_ [1] _[⟩]_



1

_[⟨]_ _k_ _[µ][⟩]_ [)] _[ ≤]_

_qk−_ 1



_≤_ _ϕ_ _[k][−]_ [1][ �] _Sk_ _[⟨][µ][⟩]_ _,_ (6)



0 _≤_ _Sk_ _[⟨][µ][⟩]_ _−_ _S_ [�] _k_ _[⟨][µ][⟩]_



_n_ _[⟨][µ][⟩]_




_[⟨]_ _k_ _[µ][⟩]_ _·_ - _n_ _[⟨]_ _k_ _[µ][⟩]_



( _n_ - _[⟨]_ _k_ _[µ][⟩]_




_[⟨]_ _k_ _[µ][⟩]_ _−_ _n_ _[⟨]_ _k_ _[µ][⟩]_



and we apply ( _i_ ).


**3.2** **Probabilistic** **model**



Let us describe now our _probabilistic_ _model_ . We choose a sequence ( _µk_ ) _k_ of
positions that will be _fixed_ . This defines, for each real _α_, a sequence of indices
_nk_ := _nk_ _[⟨][µ][k][⟩]_, and then a sequence of real numbers _k_ _�→_ _Sk_ _[⟨][µ][k][⟩]_ ( _α_ ). When the real



_k_ _[⟨][µ][k][⟩]_, and then a sequence of real numbers _k_ _�→_ _Sk_ _[⟨][µ][k][⟩]_



_nk_ := _nk_ _[k]_, and then a sequence of real numbers _k_ _�→_ _Sk_ _[k]_ ( _α_ ). When the real

_α_ is random, and uniformly drawn in the unit interval _I_ = [0 _,_ 1], the sequence
_k_ _�→_ _Sk_ _[⟨][µ][k][⟩]_ becomes a sequence of random variables, and we study the mean

value and the distribution of the sequence _k_ _�→_ _S_ _[⟨][µ][k][⟩]_ for _k_ _→∞_ .



value and the distribution of the sequence _k_ _�→_ _Sk_ _[k]_ for _k_ _→∞_ .

For any position, the index _n_ _[⟨][µ][k][⟩]_ belongs to the interval [[ _qk−_ 1



For any position, the index _nk_ _[k]_ belongs to the interval [[ _qk−_ 1 _, qk_ _−_ 1]]. Then,

as the expectations for _α ∈_ [0 _,_ 1] of the two extreme sequences _k_ _�→_ log _qk−_ 1( _α_ ),
_k_ _�→_ log _qk_ ( _α_ ) satisfy the same estimates (see [7]), it is also the case for the
expectation for _α ∈_ [0 _,_ 1] of the sequence _k_ _�→_ log _n_ _[⟨][µ][k][⟩]_ ( _α_ ). It thus satisfies



_k_ _[k]_ ( _α_ ). It thus satisfies



_π_ [2]

_[⟨]_ _k_ _[µ][k][⟩]_ ] =



E[log _n_ _[⟨][µ][k][⟩]_



(7)
12 log 2 _[k]_ [ +] _[ O]_ [(1)] _[,]_



and it is of linear growth with respect to _k_ .


**3.3** **Results** **for** **a** **constant** **position** _**µ**_


We first consider the case where the sequence ( _µk_ ) _k_ is a constant sequence that
takes a fixed value _µ_, and we study the expectation and the distribution of the
sequence _k_ _�→_ _Sk_ _[⟨][µ][⟩]_ of random variables, when _k_ _→∞_, as a function of the

position _µ_ . Theorem 1 below shows that there are two main cases:


( _a_ ) the case when _µ_ = 0; here, the expectations are infinite, but the functions

_k_ _�→_ _Sk_ _[⟨]_ [0] _[⟩]_ admit a limit density;

( _b_ ) the case when _µ_ = 0; here, both the expectations and the densities have a

finite limit; the case _µ_ = 1 _/_ 2 is particular, as the limit density is a Dirac
measure, concentrated at the value 3.


6 V. Berth´e, E. Cesaratto, P. Rotondo, B. Vall´ee, and A. Viola


For indices _n_ associated with parameters _µ_ satisfying _µ_ _≥_ _µ_ 0 _>_ 0, we exhibit a
behaviour for the sequence _n_ _�→_ _Rα_ ( _n_ ) which is thus “linear on average”; the
“log _n_ ” behaviour of Proposition 3 does not occur in this case.

_√_

**Theorem** **1.** [Fixed position _µ_ ] _Let_ _ϕ_ = ( 5 _−_ 1) _/_ 2 _<_ 1 _._ _The_ _following_ _holds_

_for_ _the_ _random_ _variables_ _S_ _[⟨][µ][⟩]_ _._



_√_



**Theorem** **1.** [Fixed position _µ_ ] _Let_ _ϕ_ = (



_k_ _._



( _i_ ) [Expectations] _For_ _each_ _µ ∈_ ]0 _,_ 1] _,_ _their_ _expected_ _values_ E[ _Sk_ _[⟨][µ][⟩]_ ] _satisfy_




- _[|]_ [ log] _[ µ][|]_
_ϕ_ _[k]_

1 _−_ _µ_




_,_ (8)



1

E[ _Sk_ _[⟨][µ][⟩]_ ] = 1 + log 2



_|_ log _µ|_



_|_ log _µ|_ - _ϕ_ 2 _k_

1 _−_ _µ_ [+] _[ O]_ _µ_



_µ_




+ _O_



_with_ _the_ _constants_ _in_ _the_ _O–term_ _being_ _uniform_ _with_ _respect_ _to_ _µ_ _and_ _k._
( _ii_ ) [Limit density] _For_ _each_ _µ_ _∈_ [0 _,_ 1] _with_ _µ_ = 1 _/_ 2 _,_ _they_ _admit_ _a_ _limit_ _density_

_s_ _[⟨][µ][⟩]_ _equal_ _to_




**1** _Iµ_ ( _x_ ) _,_ (9)



1
_s_ _[⟨][µ][⟩]_ ( _x_ ) =
log 2




- 1
( _x −_ 1) _|x_ (1 _−_ _µ_ ) + _µ −_ 2 _|_



_where_ _Iµ_ _is_ _the_ _real_ _interval_ _with_ _endpoints_ 3 _and_ 1 + 1 _/µ._
_More_ _precisely,_ _for_ _any_ _b ∈_ _Iµ,_ _one_ _has_




=




- _b_



_s_ _[⟨][µ][⟩]_ ( _x_ ) _dx_ + [1]
0 _b_



_b_ _[O]_



_,_




- _ϕ_ _[k]_ [�]



P




_Sk_ _[⟨][µ][⟩]_ _≤_ _b_



_where_ _the_ _constant_ _of_ _the_ _O–term_ _is_ _uniform_ _with_ _respect_ _to_ _b_ _and_ _k._ _It_ _is_
_also uniform with respect to µ when µ satisfies |µ−_ 1 _/_ 2 _| ≥_ _µ_ 0 _for any µ_ 0 _>_ 0 _._



limk



S

h



5



Sk




- i




- i



µ

k� 


4.5


4


3.5


3


2.5
µ
0 0.2 0.4 0.6 0.8 1


**Fig. 2.** On the left, the graph of lim _k→∞_ E[ _Sk_ _[⟨][µ][⟩]_ ] as a function of _µ_ . On the right, the

graph of the density _s_ _[⟨]_ [0] _[⟩]_ .


**3.4** **Results** **when** **the** **sequence** _**µk**_ _**→**_ **0**


We now focus on the difficult case, when the sequence ( _µk_ ) _k_ is no longer constant,
and we consider a sequence ( _µk_ ) _k_ of positions which tends to 0. We first consider
in Theorem 2 below sequences ( _µk_ ) _k_ which tend exponentially fast to 0, and we
observe that the expectations are of order _k_ . We then consider general sequences
( _µk_ ) _k_ which tend to 0, and we show that the associated random variables admit a
limit density, with a speed of convergence which depends on the sequence ( _µk_ ) _k_ .


Recurrence function on Sturmian words: a probabilistic study 7


**Theorem** **2.** [Sequence _µk_ _→_ 0] _The_ _following_ _holds_ _for_ _the_ _random_ _variables_
_Sk_ _[⟨][µ][⟩]_ _associated_ _with_ _a_ _sequence_ _µk_ _→_ 0 _._


( _i_ ) [Expectations] _Consider_ _the_ _sequence_ _µk_ = _τ_ _[k]_ _,_ _with_ _τ_ _∈_ [ _ϕ_ [2] _,_ 1[ _._ _Then_



_k_ _[⟨][τ][ k][⟩]_ ] = _k_ _[|]_ [ log] _[ τ]_ _[|]_



E[ _S_ _[⟨][τ][ k][⟩]_



(10)
log 2 [+] _[ O]_ [(1)] _[,]_



_where_ _the_ _constant_ _hidden_ _in_ _the_ _O–term_ _is_ _uniform_ _with_ _respect_ _to_ _τ_ _and_ _k._
_For_ _any_ _α,_ _and_ _for_ _each_ _τ_ _∈_ [ _ϕ_ [2] _,_ 1[ _,_ _there_ _exists_ _an_ _increasing_ _subsequence_
_N_ ( _α, τ_ ) _of_ _indices_ _n_ _for_ _which_




= _O_ (1) ( _n →∞_ ) _._ (11)



E




- _Rα_ ( _n_ ) _−_ [12] _[|]_ [ log] _[ τ]_ _[|]_ log _n_
_n_ _π_ [2]



_For_ _any_ _τ_ _<_ 1 _,_ _if_ _µk_ _is_ _drawn_ _uniformly_ _in_ [0 _,_ 1] _,_ _the_ _conditional_ _expectation_
_with_ _respect_ _to_ _the_ _event_ [ _µk_ _≥_ _τ_ _[k]_ ] _satisfies_



lim
_k→∞_ [E]




_Sk_ _[⟨][µ][k][⟩]_




_S_ _[⟨][µ][k][⟩]_




     - _π_ [2]

[ _µk_ _≥_ _τ k_ ] = 1 +
��� 6 log 2 _[.]_



( _ii_ ) [Limit density] _For_ _any_ _sequence_ _µk_ _→_ 0 _,_ _the_ _random_ _variables_ _Sk_ _[⟨][µ][k][⟩]_ _admit_

_as_ _limit_ _density_ _the_ _density_ _s_ _[⟨]_ [0] _[⟩]_ _equal_ _to_



1
_s_ _[⟨]_ [0] _[⟩]_ ( _x_ ) =
log 2



1
( _x −_ 1)( _x −_ 2) **[1]** [[3] _[,][∞]_ []][(] _[x]_ [)] _[.]_



_More_ _precisely,_ _for_ _any_ _b ≥_ 3 _,_ _the_ _probability_ P[ _Sk_ _[⟨][µ][k][⟩]_ _≥_ _b_ ] _satisfies_




+ _O_ ( _µk_ ) + [1]

_b_ _[O]_



1

P[ _Sk_ _[⟨][µ][k][⟩]_ _≥_ _b_ ] = log 2 [log]




- _b −_ 1
_b −_ 2




- _ϕ_ _[k]_ [�]



_,_



_where_ _the_ _constants_ _hidden_ _in_ _the_ _O–term_ _are_ _uniform_ _to_ _respect_ _to_ _b_ _and_ _k._
_If_ _now_ _the_ _sequences_ ( _bk_ ) _k_ _and_ ( _µk_ ) _k_ _satisfy_ _the_ _following_ _three_ _conditions_
_(bk_ _→∞,_ _µk_ _→_ 0 _with_ _bkµk_ _→_ 0 _),_ _then_




 _Sk_ _[⟨][µ][k][⟩]_ _≥_ _bk_




 _S_ _[⟨][µ][k][⟩]_




- 1
=
log 2 _[.]_



lim
_k→∞_ _[b][k][ ·]_ [ P]



_Remark_ _1._ The estimate (7) together with (10) yields (11). We have then exhibited a log _n_ behaviour “on average” for the ratio _Rα_ ( _n_ ) _/n_ for (an infinity
of) particular subsequences _n_ (which depend on _α_ ). On the contrary, when the
position is not too small, the ratio _Rα_ ( _n_ ) _/n_ remains bounded (on average).


**4** **Strategy** **for** **the** **proofs.**


We begin with Theorem 1 which deals with a fixed position _µ_ . There are three
main steps in the proof of Theorem 1.


8 V. Berth´e, E. Cesaratto, P. Rotondo, B. Vall´ee, and A. Viola


( _i_ ) We drop the integer part in the expression of _Sk_ _[⟨][µ][⟩]_ and deal with the sequence

_S_  - _k_ _[⟨][µ][⟩]_ ( _α_ ) that can be written as _fµ_ ( _xk_ ( _α_ )) (see (5))). This is an instance of a
smooth sequence (as defined in Section 4.1 below). We express its mean value
and its distribution with the _k_ -th iterate of the Perron Frobenius operator
**H** .
( _ii_ ) With the spectral properties of the operator **H** (described in Section 4.2),



when acting on the Banach space _BV_ ( _I_ ) of the functions of bounded variation on the unit interval _I_, we obtain the asymptotics of the expectations
and the expression of the limit distribution, always for the sequence _S_ [�] _k_ _[⟨][µ][⟩]_ .



and the expression of the limit distribution, always for the sequence _S_ [�] _k_ .

( _iii_ ) We return to the initial sequence _S_ _[⟨][µ][⟩]_ with the following estimates



_k_ with the following estimates



E[ _S_ _[⟨][µ][⟩]_



_k_ ]



_k_ _[⟨][µ][⟩]_ ] = E[ _S_ [�] _k_ _[⟨][µ][⟩]_



_k_ _≤_ _b_ ] = _O_




- _ϕk_


_b_




_,_ (12)



�1 + _O_ ( _ϕ_ _[k]_ )� _,_ P[ _S_ _[⟨][µ][⟩]_



_k_ _[⟨][µ][⟩]_ _≤_ _b_ ] _−_ P[ _S_ [�] _k_ _[⟨][µ][⟩]_



which are refinements of Eq.(6) and will be proven in an extended version.


Since the probabilistic estimates obtained in Theorem 1 are uniform with respect
to _µ_ and _k_, we may extend them to the case where _µ_ depends on _k_, and we may
study the interesting case where the sequence ( _µk_ ) _k_ tends to 0 for _k_ _→∞_ . We
then obtain the results of Theorem 2.


_Remark_ _2._ There are two error terms in the asymptotic estimates (8) of the
expectations. The first one comes from the spectral gap of the Perron-Frobenius
operator and the second one arises when one takes into account integer parts in
the definition of _Sk_ _[⟨][µ][⟩]_ .


**4.1** **Smooth** **sequences**

The sequence _S_ [�] _k_ _[⟨][µ][⟩]_ provides an instance of a smooth sequence, defined as follows:

**Definition** **1.** _A_ _sequence_ _of_ _random_ _variables_ ( _Tk_ ) _defined_ _on_ _the_ _unit_ _interval_
_I_ = [0 _,_ 1] _is_ _a_ smooth sequence _if_ _there_ _exists_ _a_ _function_ _f_ _∈_ _BV_ ( _I_ ) _for_ _which_

_Tk_ ( _α_ ) = _f_ ( _xk_ ( _α_ )) _with_ _xk_ ( _α_ ) = _[q][k][−]_ [1][(] _[α]_ [)] _for_ _all_ _α ∈I._

_qk_ ( _α_ )


Here, we deal with the function _fµ_ defined in (5), whose inverse map _gµ_ is


_−_ 1 _−_ _µ_ + _µx_
_gµ_ : _fµ_ ( _I_ ) _�→_ [0 _,_ 1] _,_ _gµ_ ( _x_ ) =
2 _−_ _µ −_ _x_ (1 _−_ _µ_ ) _[.]_


For _µ ∈_ ]0 _,_ 1[, the function _fµ_ is integrable on _I_, and its _L_ [1] –norm satisfies


1
_∥fµ∥L_ 1 = 1 + 1 _−_ _µ_ [+] (1 [1] _[ −]_ _−_ [2] _µ_ _[µ]_ ) [2] _[|]_ [ log] _[ µ][|][,]_ _∥f_ 1 _∥L_ 1 = 5 _/_ 2 _._

Moreover, always for _µ ∈_ ]0 _,_ 1[, the function _fµ_ is monotonic and thus of bounded
variation, with a total variation equal to (1 _/µ_ ) _|_ 1 _−_ 2 _µ|_, hence _∥fµ∥BV_ = _O_ (1 _/µ_ ).
Remark that _f_ 0 does not belong to _BV_ ( _I_ ).


We now recall some basic facts on the underlying dynamical system, together
with the Perron-Frobenius operator, that will be useful in the sequel.


Recurrence function on Sturmian words: a probabilistic study 9


**4.2** **The** **dynamical** **system** **and** **the** **Perron-Frobenius** **operator**


_**The underlying dynamical system.**_ We consider the dynamical system ( _I, V_ )
associated with the unit interval _I_ and the Gauss map _V_, defined by




=




- 1 
for _x_ = 0, _V_ (0) = 0 _._

_x_



_V_ ( _x_ ) = [1]

_x_ _[−]_




- 1

_x_



The map _V_ builds the continued fraction expansion of _α_, via the function
_m_ ( _α_ ) := _⌊_ 1 _/α⌋_, as


_α_ = [ _m_ 1 _, m_ 2 _, . . ., mk, . . ._ ] with _mk_ +1( _α_ ) = _m_ ( _V_ _[k]_ ( _α_ )) for all _k_ _≥_ 0 _._


The inverse branches of _V_ belong to the set




_,_



_H_ :=




- 1
_hm_ : _x �→_ _m ≥_ 1
_m_ + _x_ [;]



and the inverse branches of _V_ _[k]_ belong to the set


_H_ _[k]_ = _{hm_ 1 _◦_ _hm_ 2 _◦_ _. . . ◦_ _hmk_ : _m_ 1 _, . . ., mk_ _≥_ 1 _}_ _._


For a _k_ -uple _**m**_ = ( _m_ 1 _, m_ 2 _, . . ., mk_ ), let _h_ _**m**_ := _hm_ 1 _◦_ _hm_ 2 _◦_ _. . . ◦_ _hmk_ . The linear
fractional transformation _h_ _**m**_ is expressed with two sequences of continuants
( _pk_ ) _k,_ ( _qk_ ) _k_ under the form



1
_h_ _**m**_ ( _x_ ) = _hm_ 1 _◦_ _hm_ 2 _◦_ _. . . ◦_ _hmk_ ( _x_ ) =



1
_m_ 1 +



= _[p][k][−]_ [1] _[ x]_ [ +] _[ p][k]_

_qk−_ 1 _x_ + _qk_



_._



... + 1
_mk_ + _x_



Remark that the continuants _qk, pk_ which are just defined only depend on the
_k_ -uple _**m**_ = ( _m_ 1 _, m_ 2 _, . . ., mk_ ). However, there is no conflict with our previous
definition of the sequence _qk_ ( _α_ ) given in Section 2, since, for any _α_ which belongs
to the interval _h_ _**m**_ ( _I_ ), the equality _qk_ ( _α_ ) = _qk_ ( _**m**_ ) holds.

The mirror property (described for instance in [1]) relates the coefficients of
_h_ = _hm_ 1 _◦_ _hm_ 2 _◦_ _. . . ◦_ _hmk_ and those of its mirror [�] _h_ := _hmk_ _◦_ _hmk−_ 1 _◦_ _. . . ◦_ _hm_ 1:



_h_ ( _y_ ) = _[p][k][−]_ [1] _[y]_ [ +] _[ p][k]_

_qk−_ 1 _y_ + _qk_



= _⇒_ - _h_ ( _y_ ) = _[p][k][−]_ _pk_ [1] _[y]_ _y_ [ +] + _[ q]_ _q_ _[k]_ _k_ _[−]_ [1]



_._



_**Perron-Frobenius operator.**_ When the unit interval is endowed with a density
_f_, after one iteration of _V_, it is endowed with the density



**H** [ _f_ ]( _x_ ) :=




- _|h_ _[′]_ ( _x_ ) _| · f_ _◦_ _h_ ( _x_ ) _,_


_h∈H_



and after _k_ iterations of _V_, with the density



**H** _[k]_ [ _f_ ]( _x_ ) =






_h∈H_ _[k]_



_|h_ _[′]_ ( _x_ ) _| · f_ _◦_ _h_ ( _x_ ) _._


10 V. Berth´e, E. Cesaratto, P. Rotondo, B. Vall´ee, and A. Viola


The operator **H** is called the Perron Frobenius operator.
Now, at _x_ = 0, the two maps _h_ and [�] _h_ satisfy _|h_ _[′]_ (0) _|_ = _|_ [�] _h_ _[′]_ (0) _|_ = 1 _/qk_ [2][,] [and] [the]

equality _qk−_ 1 _/qk_ = [�] _h_ (0) holds. With this remark, the _k_ -th iterate **H** _[k]_ generates
the continuants _qk_,




=






_h∈H_ _[k]_



_f_




_._ (13)



1
_qk_ [2]



1
_qk_ [2]



**H** _[k]_ [ _f_ ](0) =






_h∈H_ _[k]_



_f_




- _pk_
_qk_




- _qk−_ 1
_qk_



We now summarize some classical spectral properties of the operator **H** (see e.g.

[6] or [2]). When acting on the Banach space _BV_ ( _I_ ) of functions of bounded
variation, the operator **H** admits a unique dominant eigenvalue _λ_ = 1, with
an eigenfunction proportional to _ψ_ ( _x_ ) = 1 _/_ (1 + _x_ ), and it has a subdominant
spectral radius equal to _ϕ_ [2] . Moreover, the adjoint **H** _[∗]_ has an eigenmeasure proportional to the Lebesgue measure. Then, for any _g_ _∈_ _BV_ ( _I_ ), the iterate **H** _[k]_ [ _g_ ]
decomposes as



1
**H** _[k]_ [ _g_ ]( _x_ ) =
log 2



1  1 + _x_ _[·]_ _I_



_g_ ( _x_ ) _dx_ + _O_ ( _ϕ_ [2] _[k]_ ) _∥g∥BV ._ (14)



**4.3** **Smooth** **random** **variables** **and** **Perron-Frobenius** **operator**


We now perform Step ( _i_ ) in the proof of Theorem 1. The following lemma (inspired by [5]) expresses the expectation and distribution of smooth sequences in
terms of the Perron-Frobenius operator **H** .


**Lemma** **1.** _Assume_ _that_ ( _Tk_ ) _is_ _a_ _smooth_ _sequence_ _associated_ _with_ _the_ _function_
_f_ _._ _Then,_ _the_ _expected_ _value_ E[ _Tk_ ] _and_ _the_ _distribution_ _of_ _the_ _random_ _variable_
( _Tk_ ) _are_ _both_ _expressed_ _with_ _the_ _k-th_ _iterate_ _of_ _the_ _Perron-Frobenius_ _operator_ **H** _:_




- 1
**1** _J_ _◦_ _f_ ( _x_ ) _·_
1 + _x_




(0) _,_



E[ _Tk_ ] = **H** _[k]_




- 1
_f_ ( _x_ ) _·_
1 + _x_




(0) _,_ P[ _Tk_ _∈_ _J_ ] = **H** _[k]_



_where_ _J_ _is_ _a_ _subinterval_ _of_ _I._


_Proof._ For each index _k_, consider the family of linear fractional transformations
_h ∈H_ _[k]_ . The intervals _h_ ( _I_ ) form a partition of the interval _I_, and the length of
the interval _h_ ( _I_ ) is expressed as a function of the continuants _qk_, as






 _._




1
_|h_ ( _I_ ) _|_ = [1]
_qk_ ( _qk_ + _qk−_ 1) [=] _qk_ [2]



_q_ [2]



_k_





1

 1 + _[q][k][−]_ [1]

_qk_



Moreover _Tk_ ( _α_ ) is constant on the interval _h_ ( _I_ ), and equal to _f_ ( _qk−_ 1 _/qk_ ). Finally




- 1
with _ℓ_ ( _x_ ) =
1 + _x_ _[f]_ [(] _[x]_ [)] _[.]_



1
_qk_ [2]



E[ _Tk_ ] :=






_I_



_Tk_ ( _α_ )d _α_ =






_h∈H_ _[k]_



_ℓ_




- _qk−_ 1
_qk_


Recurrence function on Sturmian words: a probabilistic study 11


With Relation (13), the last expression is exactly **H** _[k]_ [ _ℓ_ ](0).
We now consider, for any _J_ _⊂_ R, the probability P[ _Tk_ _∈_ _J_ ] = E[ **1** _J_ _◦_ _Tk_ ]. Using
the same transforms as above (now applied to the function **1** _J_ _◦_ _f_ ( _x_ )) yields




(0) _._



P[ _Tk_ _∈_ _J_ ] = **H** _[k]_




- 1
**1** _J_ _◦_ _f_ ( _x_ ) _·_
1 + _x_



**4.4** **Asymptotic** **study** **of** **smooth** **variables**


We now perform Step ( _ii_ ) in the proof of Theorem 1. Since the probabilistic
characteristics of the random variable _Tk_ are expressed with the _k_ -th iterate
of the Perron Frobenius operator **H**, their asymptotics will be related to the
dominant spectral properties of this operator when it acts on the Banach space
_BV_ ( _I_ ) of the functions of bounded variation on the unit interval, and we use
the decomposition (14).


**Lemma** **2.** _The_ _following_ _asymptotics_ _hold,_ _for_ _any_ _smooth_ _sequence_ ( _Tk_ ) _rela-_
_tive_ _to_ _a_ _function_ _f_ _∈_ _BV_ ( _I_ ) _:_



1
E[ _Tk_ ] =
log 2






_I_



1
_f_ ( _x_ ) _·_
1 + _x_ _[dx]_ [ +] _[ O]_ [(] _[ϕ]_ [2] _[k][∥][f]_ _[∥][BV]_ [ )] _[,]_



1
P[ _Tk_ _∈_ _J_ ] =
log 2






_I_



1
**1** _J_ _◦_ _f_ ( _x_ ) _·_
1 + _x_ _[dx]_ [ +] _[ O]_ [(] _[ϕ]_ [2] _[k]_ [)] _[,]_



_where_ _J_ _is_ _a_ _subinterval_ _of_ _I._ _If_ _moreover_ _the_ _function_ _f_ _is_ _of_ _class_ _C_ [1] _and_
_monotonic,_ _with_ _an_ _inverse_ _function_ _g,_ _the_ _random_ _variable_ _Tk_ _admits_ _a_ _limit_
_density;_ _for_ _any_ _interval_ [ _a, b_ ] _⊂_ _f_ ( _I_ ) _,_ _one_ _has_



1 + _g_ ( _a_ )
log
���� 1 + _g_ ( _b_ )



+ _O_ ( _ϕ_ 2 _k_ ) _._
����



1
P[ _Tk_ _∈_ [ _a, b_ ]] =
log 2




- _b_


_a_



_|g_ _[′]_ ( _u_ ) _|_ 1
1 + _g_ ( _u_ ) _[du]_ [ +] _[ O]_ [(] _[ϕ]_ [2] _[k]_ [) =] log 2



_Proof._ This is just an easy application of the decomposition (14). For the distribution, the norm _∥_ **1** _J_ _◦_ _f_ _· ψ∥BV_ admits an upper bound which neither depend
on the function _f_ nor on the interval _J_ .


The previous lemma entails the following asymptotics for the probabilistic characteristics of the sequence _S_ [�] _k_ _[⟨][µ][⟩]_ . Recall that the density _s_ _[⟨][µ][⟩]_ is defined in (9).

**Lemma** **3.** _For_ _µ ∈_ ]0 _,_ 1] _,_ _the_ _two_ _following_ _asymptotic_ _estimates,_ _namely_




_S_ - _k_ _[⟨][µ][⟩]_ _∈_ _J_



1

E[ _S_ [�] _k_ _[⟨][µ][⟩]_ ] = 1+ log 2



_|_ log _µ|_ - _ϕ_ 2 _k_

1 _−_ _µ_ [+] _[O]_ _µ_



_|_ log _µ|_



_µ_




=






_J_



_s_ _[⟨][µ][⟩]_ ( _x_ ) _dx_ + _O_ ( _ϕ_ [2] _[k]_ ) _._




_,_ P



_The_ _second_ _estimate_ _also_ _holds_ _for_ _µ_ = 0 _._


_Proof._ This is just the application of the previous lemma for _f_ := _fµ_ . The
function _fµ_ belongs to _BV_ ( _I_ ) for _µ >_ 0, with norm _∥fµ∥BV_ = _O_ (1 _/µ_ ).


This ends Step ( _ii_ ) of the proof of Theorem 1. The estimates (12) needed in
Step ( _iii_ ) will be proven in the extended version, together with some hints for
Theorem 2.


12 V. Berth´e, E. Cesaratto, P. Rotondo, B. Vall´ee, and A. Viola


**5** **Conclusion**


With a Sturmian word of slope _α_, and a sequence ( _µk_ ), we have associated a
sequence of indices _nk_ (lengths of factors) defined by their barycentric position
_µk_ inside [[ _qk−_ 1( _α_ ) _, qk_ ( _α_ ) _−_ 1]]. We then have elucidated the role played by the
position in the behaviour of the recurrence of a random Sturmian word.
We plan to extend our probabilistic study in three directions, and consider three
probabilistic models. The first two models were already dealt with in [4] for the
study of Kronecker sequences, and the last one has been considered in [11].

_Reals with bounded partial quotients._ This type of slope _α_ gives rise to Sturmian
words whose recurrence function is proven to be linear (see Lemma 4). For a
bound _M_, we restrict _α_ to the set _R_ [[] _[M]_ []] of numbers whose partial quotients are
at most _M_, endowed with the Hausdorff measure, and we wish to observe the
transition when _M_ _→∞_ .

_Rational_ _numbers._ This type of slope _α_ gives rise to periodic words, and occurs
for Christoffel words. For a bound _N_, we restrict _α_ to the set _Q_ [ _N_ ] of rationals
with denominator at most _N_, endowed with the uniform distribution, and we
wish to observe the transition when _N_ _→∞_ . This will explain how a periodic
word “becomes” Sturmian.

_Quadratic_ _irrationals._ This type of slope _α_ occurs for substitutive Sturmian
words. There is a natural notion of size associated with such numbers _α_, closely
related to the period of their continued fraction expansion, and we wish to observe the transition when the size tends to _∞_ .


**References**


1. B. Adamczewski and J.-P. Allouche, _Reversals_ _and_ _palindromes_ _in_ _continued_ _frac-_
_tions_, heoret. Comput. Sci. **380** (2007), 220–237.
2. J. Bourdon, B. Daireaux and B. Vall´ee, _Dynamical_ _analysis_ _of_ _α-Euclidean_ _Algo-_
_rithms_, Journal of Algorithms **44** (2002), 246–285.
3. J. Cassaigne, _Limit_ _values_ _of_ _the_ _recurrent_ _quotient_ _of_ _Sturmian_ _sequences_, Theoret. Comput. Sci. **218** (1999), 3–12.
4. E. Cesaratto and B. Vall´ee, _Pseudo-randomness_ _of_ _a_ _random_ _Kronecker_ _sequence._
_An_ _instance_ _of_ _dynamical_ _analysis_, to appear as a chapter in the book _Combina-_
_torics,_ _Words_ _and_ _Symbolic_ _Dynamics_, (ed : Val´erie Berth´e and Michel Rigo).
5. P. Flajolet and B. Vall´ee, _Continued_ _fraction_ _algorithms,_ _functional_ _operators,_
_and_ _structure_ _constants_, Theoret. Comput. Sci. **94** (1998), 1–34.
6. M. Iosifescu and C. Kraaikamp, _Metrical_ _Theory_ _of_ _Continued_ _Fractions_, Collection Mathematics and Its Applications, Vol 547, Kluwer Academic Press, 2002.
7. P. L´evy, _Sur_ _le_ _d´eveloppement_ _en_ _fraction_ _continue_ _d’un_ _nombre_ _choisi_ _au_ _hasard_,
Compositio Mathematica **3** (1936), 286–303.
8. Lothaire, M., _Algebraic_ _Combinatorics_ _on_ _Words_, vol. 90, Encyclopedia of Mathematics and Its Applications. Cambridge University Press, 2002.
9. M. Morse and G. Hedlund, _Symbolics_ _dynamics_ _II._ _Sturmian_ _trajectories_, American Journal of Mathematics **62** (1940), 1–42.
10. B. Vall´ee, _Dynamique_ _des_ _fractions_ _continues_ _`a_ _contraintes_ _p´eriodiques_, Journal
of Number Theory **72** (1998), no. 2, 183–235.


Recurrence function on Sturmian words: a probabilistic study 13


11. B. Vall´ee, _Dynamique_ _des_ _fractions_ _continues_ _`a_ _contraintes_ _p´eriodiques_, Journal
of Number Theory **72** (1998), no. 2, 183–235.


