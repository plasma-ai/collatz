ACTA ARITHMETICA

XCII.2 (2000)


**Collatz** **cycles** **with** **few** **descents**


by


T. Brox (Stuttgart)


**1.** **Introduction.** Let _T_ : Z _→_ Z be the function defined by _T_ ( _x_ ) = _x/_ 2
if _x_ is even, _T_ ( _x_ ) = (3 _x_ +1) _/_ 2 if _x_ is odd. _T_ is known as the 3 _x_ +1 _function_
(see [4], [7]). We are interested in the cycles of _T_, referred to as 3 _x_ +1 _cycles_
(see [3]–[5]). The well known Finite Cycle Conjecture asserts that _T_ has only
finitely many cycles. In this note we generalize a theorem due to R. Steiner
(see [4], [6]).

In order to state the result in a concise form, we consider instead of _T_ a
slightly different function _T_ 1 defined by the unique decomposition

(1 _._ 1) 2 _[k]_ [(] _[x]_ [)] _T_ 1( _x_ ) = 3 _x_ + 1 ( _x_ odd) _,_


where _k_ ( _x_ ) _≥_ 1 is the multiplicity of the prime factor 2 in the number 3 _x_ +1.
Note that _T_ 1 is only defined for odd integers. For each odd argument the
iteration _T_ _[k]_ [(] _[x]_ [)] ( _x_ ) is equal to _T_ 1( _x_ ). An odd integer _x_ is called _descending_ if
_k_ ( _x_ ) _≥_ 2.

In what follows, a cycle of _T_ 1 is called a _Collatz_ _cycle_ . By definition,
we can represent a Collatz cycle by a tuple _Γ_ = ( _x_ 1 _, . . ., xn_ ) consisting of
distinct odd integers ( _n_ _≥_ 1). By _|Γ_ _|_ we denote the number of elements in
_Γ_, i.e. the period of the Collatz cycle. Each Collatz cycle consists of the odd
elements in a 3 _x_ + 1 cycle, and conversely. If _k_ denotes the sum of _k_ ( _x_ ) over
all elements of a Collatz cycle, then _k_ is the period of the corresponding
3 _x_ + 1 cycle. Let _δ_ ( _Γ_ ) be the number of descending elements in a Collatz
cycle _Γ_ .


Theorem 1.1. _The_ _number_ _of_ _Collatz_ _cycles_ _satisfying_ _δ_ ( _Γ_ ) _<_ 2 log _|Γ_ _|_
_is_ _finite._


We will prove Theorem 1.1 in the following sections. In Section 4 we
briefly discuss the extension of Theorem 1.1 to 3 _x_ + _d_ mapping (see [2]).
The theorem of R. Steiner states that the fixed point 1 is the only positive


2000 _Mathematics_ _Subject_ _Classification_ : 11D61, 11Z05.


[181]


182 T. Brox


Collatz cycle with _δ_ ( _Γ_ ) = 1. It is easy to deduce the following corollary of
Theorem 1.1, using Lemma 2.2 in Section 2.


Corollary 1.2. _For_ _each_ _fixed_ _ν_ _≥_ 1 _the_ _number_ _of_ _Collatz_ _cycles_ _with_
_δ_ ( _Γ_ ) _≤_ _ν_ _is_ _finite._


**2.** **A** **divisibility** **problem.** In this section we express the existence
problem of a Collatz cycle by an appropriate periodic sequence (see Sections
2, 5 of [3]). Given an odd integer _x_ 0, consider the iteration _xm_ = _T_ 1( _xm−_ 1).
Let _km_ = _k_ ( _xm−_ 1). Because of (1.1), we get

(2 _._ 1) 2 _[k][m]_ _xm_ = 3 _xm−_ 1 + 1 ( _m ≥_ 1) _,_


where it is required that _x_ 1 _, x_ 2 _, . . ._ are odd. Proceeding iteratively, we immediately obtain

(2 _._ 2) 2 _[k]_ [1][+] _[...]_ [+] _[k][m]_ _xm_ = 3 _[m]_ _x_ 0 + _ϕm−_ 1( _k_ 1 _, . . ., km−_ 1) _._


Here _ϕ_ 0 = 1 and



(2 _._ 3) _ϕm_ ( _u_ 1 _, . . ., um_ ) =




- _m_


_l_ =0



3 _[m][−][l]_ 2 _[u]_ [1][+] _[...]_ [+] _[u][l]_ (( _u_ 1 _, . . ., um_ ) _∈_ R _[m]_ ) _,_



where _u_ 1 + _. . ._ + _ul_ is zero if _l_ = 0. For further references see Section 2 of [3].

Assume now ( _x_ 0 _, . . ., xn−_ 1) is a Collatz cycle. By construction, _ki_ _≥_ 1
for 1 _≤_ _i ≤_ _n_ . Since _xn_ = _x_ 0, (2.2) implies


_Mx_ 0 = _ϕn−_ 1( _k_ 1 _, . . ., kn−_ 1) _,_


where

(2 _._ 4) _M_ = 2 _[k]_ _−_ 3 _[n]_ _,_ _k_ = _k_ 1 + _. . ._ + _kn._


Consider ( _x_ 0 _, . . ., xn−_ 1) and ( _k_ 1 _, . . ., kn_ ) as _n_ -periodic sequences _{xi}i∈_ Z,
_{ki}i∈_ Z. Since we can take each _xi_ as start value, we obtain


(2 _._ 5) _Mxi_ = _ϕn−_ 1( _ki_ +1 _, . . ., ki_ + _n−_ 1) ( _i ∈_ Z) _._


Hence _M_ divides the right hand side of (2.5) for each _i_ . Since the Collatz
cycle consists of distinct elements, _n_ is the smallest period of _{ki}_, by (2.5).

Conversely, let _{ki}i∈_ Z be any periodic sequence of positive integers. Let
_n_ be the smallest period of _{ki}_ . Define _M_ and _k_ by (2.4). Let


_Fi_ = _ϕn−_ 1( _ki_ +1 _, . . ., ki_ + _n−_ 1) ( _i ∈_ Z) _._


Note that _Fi_ does not depend on _ki_ . Plainly _{Fi}_ is _n_ -periodic. Because of
(2.3) and periodicity, we get by a simple computation

(2 _._ 6) 2 _[k][i]_ _Fi_ = 3 _Fi−_ 1 + _M_ ( _i ∈_ Z) _._


_Collatz_ _cycles_ _with_ _few_ _descents_ 183


Since each _ki_ is positive, we conclude from (2.3) and (2.4) that

(2 _._ 7) gcd(2 _·_ 3 _, Fi_ ) = 1 ( _i ∈_ Z) _,_

(2 _._ 8) gcd(2 _·_ 3 _, M_ ) = 1 _._


Because of (2.6) and (2.7), _ki_ and _Fi_ are uniquely determined by _Fi−_ 1. If
_Fl_ = _Fm_, then _|m −_ _l|_ is a period of _{ki}_ . Hence _F_ 1 _, . . ., Fn_ are distinct. We
are now ready to prove the following lemmas (see also Section 5 of [3]).

Lemma 2.1. _Let_ _M_ = 2 _[k]_ _−_ 3 _[n]_ _._ _Then_ _either_ _M_ ∤ _Fi_ (1 _≤_ _i_ _≤_ _n_ ) _or_
_M | Fi_ (1 _≤_ _i_ _≤_ _n_ ) _. The latter case corresponds to a Collatz cycle_ ( _x_ 1 _, . . ., xn_ ),
_where_ _xi_ = _Fi/M_ _._

P r o o f. Assume that _M | Fi_ for one _i_ . Then (2.6)–(2.8) imply that for
all _i_, _M | Fi_ and _xi_ = _Fi/M_ is odd. Dividing (2.6) by _M_, we arrive at
_xi_ = _T_ 1( _xi−_ 1), since each _xi_ is odd. Plainly _x_ 1 _, . . ., xn_ are distinct.

Lemma 2.2. _If {ki} generates a Collatz cycle_, _then k_ = _k_ 1+ _. . ._ + _kn_ _≤_ 2 _n._
_In_ _particular_, _for_ _each_ _n_ _≥_ 1, _the_ _number_ _of_ _Collatz_ _cycles_ _with_ _|Γ_ _|_ = _n_ _is_
_finite._


P r o o f. If _{ki}_ generates a Collatz cycle, then _xi_ = _Fi/M_, by Lemma
2.1. If we multiply (2.6) from _i_ = 1 to _i_ = _n_, a simple reduction yields



2 _[k]_ =




- _n_

(3 + 1 _/xi−_ 1) _≤_ 4 _[n]_ _,_

_i_ =1



since _|_ 1 _/xi| ≤_ 1. Hence _k_ _≤_ 2 _n_ .


Remark 2.3. By Lemma 2.1, since _ki_ = 1 ( _i_ _∈_ Z) has period 1, there
exists at most one Collatz cycle with _δ_ ( _Γ_ ) = 0, and this Collatz cycle has
to be a fixed point. In fact, _−_ 1 = 1 _/_ (2 _−_ 3) is a non-descending fixed point.


**3.** **Algebraic** **reformulation.** In order to prove Theorem 1.1, we reformulate the divisibility problem in a more convenient form. As before let
_{ki}i∈_ Z be a periodic sequence of positive integers. Let _n_ be the smallest
period of _{ki}_ . Define

_ϕ_  - _n_ ( _u_ 1 _, . . ., un_ ) = 2 _[u]_ [1] _ϕn−_ 1( _u_ 2 _, . . ., un_ ) _−_ 2 _ϕn−_ 1( _u_ 1 _, . . ., un−_ 1)
(( _u_ 1 _, . . ., un_ ) _∈_ R _[n]_ ) _._

Because of (2.3), we obtain



(3 _._ 1) _ϕ_ - _n_ ( _u_ 1 _, . . ., un_ ) = 2


For each _i ∈_ Z define



_n_ - _−_ 1


_l_ =0



3 _[n][−]_ [(] _[l]_ [+1)] 2 _[u]_ [1][+] _[...]_ [+] _[u][l]_ _{_ 2 _[u][l]_ [+1] _[−]_ [1] _−_ 1 _}._



_F_ - _i_ = _ϕ_ - _n_ ( _ki_ +1 _, . . ., ki_ + _n_ ) _._


184 T. Brox


Then (2.6) implies

(3 _._ 2) _F_ - _i_ = 2 _[k][i]_ [+1] _Fi_ +1 _−_ 2 _Fi_ = _Fi_ + _M_ ( _i ∈_ Z) _._

Let _ν_ be the number of indices _i_ such that 1 _≤_ _i_ _≤_ _n_ and _ki_ _≥_ 2.
We assume _ν_ _≥_ 1. Define strictly ascending numbers _τ_ (1) _, . . ., τ_ ( _ν_ ) by 1 _≤_
_τ_ ( _j_ ) _≤_ _n_ and _kτ_ ( _j_ ) _≥_ 2. Put _τ_ (0) = _τ_ ( _ν_ ) _−_ _n_ . For 1 _≤_ _j_ _≤_ _ν_ let

_hj_ = _kτ_ ( _j_ ) _−_ 1 _,_ _nj_ = _τ_ ( _j_ ) _−_ _τ_ ( _j −_ 1) _._

Consider ( _h_ 1 _, . . ., hν_ ), ( _n_ 1 _, . . ., nν_ ) as _ν_ -periodic sequences _{hi}i∈_ Z, _{ni}i∈_ Z.
By construction, the two sequences consist of positive integers, and _ν_ is the
smallest common period. Also by construction,

(3 _._ 3) _n_ = _n_ 1 + _. . ._ + _nν,_ _k_ = _h_ + _n,_

where

(3 _._ 4) _h_ = _h_ 1 + _. . ._ + _hν._

Given ( _t_ 0 _, . . ., tν−_ 1) _∈_ R _[ν]_ and ( _u_ 1 _, . . ., uν−_ 1) _∈_ R _[ν][−]_ [1], put

(3 _._ 5) _ψ_ 2 _ν−_ 1( _t_ 0 _, u_ 1 _, t_ 1 _, u_ 2 _, . . ., tν−_ 1)



=



_ν_ - _−_ 1


_l_ =0



2 _[t]_ [0][+] _[u]_ [1][+] _[...]_ [+] _[t][l][−]_ [1][+] _[u][l]_ _{_ 2 _[t][l]_ _−_ 1 _}_ 3 _[u][l]_ [+1][+] _[...]_ [+] _[u][ν][−]_ [1] _,_



where the sum in the 2-exponent (3-exponent) is zero if _l_ = 0 ( _l_ = _ν_ _−_ 1).
For each _j_ _∈_ Z define

(3 _._ 6) _Hj_ = _ψ_ 2 _ν−_ 1( _hj, nj_ +1 _, hj_ +1 _, nj_ +2 _, . . ., hj_ + _ν−_ 1) _._

Thus _Hj_ does not depend on _nj_ . Note that _Hj_ _>_ 0 for each _j_ _∈_ Z. Note also
that _{Hj}_ is _ν_ -periodic. We assert

(3 _._ 7) _F_ - _τ_ ( _j_ ) = 2 _[n][j]_ [+1] _Hj_ +1 ( _j_ _∈_ Z) _._

By shift, it is enough to verify (3.7) for _j_ = 0. Also by shift, we can assume
that _τ_ (0) = 0. Then _τ_ ( _j_ ) equals _n_ 1 + _. . ._ + _nj_ (1 _≤_ _j_ _≤_ _ν_ ). In (3.1) only
those terms can survive which are placed at _l_ + 1 = _τ_ ( _j_ ). Hence



_F_ - _τ_ (0) = 2




- _ν_


_j_ =1



3 _[n][−][τ]_ [(] _[j]_ [)] 2 _[h]_ [1][+] _[...]_ [+] _[h][j][−]_ [1][+] _[τ]_ [(] _[j]_ [)] _[−]_ [1] _{_ 2 _[h][j]_ _−_ 1 _}._



In the last formula we take the 2-exponent _n_ 1 _−_ 1 outside the sum. After
some rearrangement, the remaining sum is easily identified as _H_ 1.

Conversely, let _{hj}j∈_ Z, _{nj}j∈_ Z be any periodic sequences consisting of
positive integers. Let _ν_ be the smallest common period of both sequences.
Define _h_, _k_, _n_ by (3.3) and (3.4). Let _Hj_ be given by (3.6). Up to shift, _{ki}_
is uniquely determined by both sequences, i.e. by _{h_ 0 _, n_ 1 _, h_ 1 _, n_ 2 _, . . .}_ . Also
_n_ is the smallest period of _{ki}_ . Because of (2.8), (3.2) and (3.7), we can
reformulate Lemma 2.1.


_Collatz_ _cycles_ _with_ _few_ _descents_ 185


Lemma 3.1. _Let_ _M_ = 2 _[k]_ _−_ 3 _[n]_ _._ _Then_ _either_ _M_ ∤ _Hj_ (1 _≤_ _j_ _≤_ _ν_ ) _or_
_M | Hj_ (1 _≤_ _j_ _≤_ _ν_ ) _._ _The_ _latter_ _case_ _corresponds_ _to_ _a_ _Collatz_ _cycle_ _with_
_|Γ_ _|_ = _n_ _and_ _δ_ ( _Γ_ ) = _ν._


**4.** **Minimum** **of** **the** _H_ **-sequence.** In this section we prove Theorem
1.1 assuming the truth of Lemma 5.1, which will be stated and proved in
Section 5. Consider a pair _{hj}j∈_ Z, _{nj}j∈_ Z of periodic sequences consisting
of positive integers. Define _ν_, _h_, _k_, _n_ as described in the preceding section.
By Lemma 3.1, since each _Hj_ _>_ 0, the two sequences cannot generate a
Collatz cycle if

(4 _._ 1) min _[<][ |][M]_ _[|]_ [ =] _[ |]_ [2] _[k][ −]_ [3] _[n][|][.]_
0 _≤j≤ν−_ 1 _[H][j]_

To prove Theorem 1.1, it is enough, by Lemma 2.2 and Remark 2.3, to show
(4.1) holds for all sufficiently large _n_, assuming that _ν_ _<_ 2 log _n_ .

First we consider the left hand side of (4.1). Let _θ_ = log2 3 and _θ_ 1 = _θ−_ 1.
Note that _θ_ 1 _>_ 0. In order to estimate _Hj_, we replace the bracket inside (3.5)
by 2 _[h][j]_ [+] _[l]_ . Because of periodicity, an easy rearrangement yields



3 _[−][n]_ _Hj_ _<_



_ν_ - _−_ 1


_l_ =0



2 _[−][n][j]_ [+] _[S][j,l]_ ( _j_ _∈_ Z) _,_



where



_Sj,l_ =




- _l_

( _hj_ + _i −_ _θ_ 1 _nj_ + _i_ ) ( _l ≥_ 0) _._

_i_ =0



As a functional of both sequences define

_E_ = min [+] max
0 _≤j≤ν−_ 1 _[{−][n][j]_ 0 _≤l≤ν−_ 1 _[S][j,l][}][.]_

By an elementary estimation,

min 3 _[−][n]_ _Hj_ _< ν_ 2 _[E]_ _._

_j_

We claim that


(4 _._ 2) _E_ _≤_ max(0 _, ∆_ ) _−_ _Aνn,_

where

_Aν_ = _θ_ 1 _/_ ( _θ_ _[ν]_ _−_ 1) _,_ _∆_ = _h −_ _θ_ 1 _n_ = _k −_ _θn._
But (4.2) is a consequence of Lemma 5.1 below, applied with _xj_ = _θ_ 1 _nj_,
_yj_ = _hj_, _α_ = 1 _/θ_ 1. Hence we obtain

min 3 _[−][n]_ _Hj_ _< ν_ 2 [max(0] _[,∆]_ [)] _[−][A][ν]_ _[n]_ _._

_j_

Let _γ_ = 1 _−_ 2 log _θ_ = 0 _._ 0788 _. . ._ If we assume that _ν_ _<_ 2 log _n_, then

( _θ_ _[ν]_ _−_ 1) _[−]_ [1] _n > θ_ _[−][ν]_ _n_ = _n_ [1] _[−][ν]_ [ log] _[ θ/]_ [ log] _[ n]_ _> n_ _[γ]_ _,_


186 T. Brox


and it follows that

(4 _._ 3) min 3 _[−][n]_ _Hj_ _<_ log _n ·_ 2 [1+max(0] _[,∆]_ [)] _[−][θ]_ [1] _[n][γ]_ _._

_j_


We now consider the right hand side of (4.1). By elementary analysis we
get

3 _[−][n]_ _|M_ _|_ = _|_ 2 _[∆]_ _−_ 1 _| ≥_ min( _|∆|,_ 1)2 [max(0] _[,∆]_ [)] _[−]_ [1] _._
Note that we have _n_ _≥_ 1 and _k_ = _h_ + _n_ _≥_ 2. By definition, _|∆|_ _<_ 1 if
_k_ _>_ _θn −_ 1 and _k_ _<_ _θn_ + 1, otherwise _|∆|_ _≥_ 1. A result of A. Baker and
N. Feldman (see Theorem 3.1 in [1]) implies the existence of an effectively
computable constant _C_ 0 _>_ 0 such that

_|∆| > |k_ log 2 _−_ _n_ log 3 _| > {_ max( _k, n_ ) _}_ _[−][C]_ [0] ( _k_ _≥_ 2 _,_ _n ≥_ 1) _._


Since _θn_ + 1 _> n_,

_|∆| > {θn_ + 1 _}_ _[−][C]_ [0] _,_
and therefore

(4 _._ 4) 3 _[−][n]_ _|M_ _| > {θn_ + 1 _}_ _[−][C]_ [0] 2 [max(0] _[,∆]_ [)] _[−]_ [1] _._


If _n_ is large enough, the right side of (4.3) is smaller than the right side of
(4.4), which gives (4.1).


Remark 4.1. We briefly sketch the extension of Theorem 1.1 to the 3 _x_ + _d_
mapping, where _d_ is a positive integer prime to 2 and 3. Define _T_ 1 according
to (1.1), where the right hand side is replaced by 3 _x_ + _d_ . Now _k_ ( _x_ ) is the
multiplicity of 2 in the number 3 _x_ + _d_ . Define a Collatz cycle, descending and
_δ_ ( _Γ_ ) as in Section 1. After an obvious modification of (2.1), in (2.2) replace
_ϕm−_ 1 by _dϕm−_ 1. Note that the definition of _ϕm_ is not affected ( _m_ _≥_ 0).
Hence multiply the right hand side of (2.5) with _d_ . If (2.6) is multiplied with
_d_, it follows that _Fi_ can be replaced by _dFi_ in Lemma 2.1. Similarly to the
proof of Lemma 2.2, if _{ki}_ generates a Collatz cycle, then



2 _[k]_ =




- _n_


_i_ =1



(3 + _d/xi−_ 1) _≤_ (3 + _d_ ) _[n]_ _._



Hence put _k_ _≤_ _C_ 1 _n_ in Lemma 2.2, where _C_ 1 = log2(3+ _d_ ). In Lemma 3.1 put
_dHj_ instead of _Hj_ . Finally multiply the left hand side of (4.1) with _d_ . The
additional factor _d_ causes no harm for the conclusion that the inequality is
true if _n_ is large enough and _ν_ _<_ 2 log _n_ .


**5.** **Upper** **value** **of** _E_ **.** Let there be given an integer _ν_ _≥_ 1 and real
numbers _r_ _>_ 0, _s_ _>_ 0. Let _{xj}j∈_ Z, _{yj}j∈_ Z be _ν_ -periodic sequences of
non-negative real numbers such that


_x_ 1 + _. . ._ + _xν_ = _r,_ _y_ 1 + _. . ._ + _yν_ = _s._


_Collatz_ _cycles_ _with_ _few_ _descents_ 187


For each _j_ _∈_ Z and _l ≥_ 0 define



_Sj,l_ =




- _l_


_i_ =0



( _yj_ + _i −_ _xj_ + _i_ ) _._



Lemma 5.1. _For_ _any_ _real_ _α >_ 0,


min [+] max _[−]_ [1)] _[,]_
0 _≤j≤ν−_ 1 _[{−][αx][j]_ 0 _≤l≤ν−_ 1 _[S][j,l][} ≤]_ [max(0] _[, s][ −]_ _[r]_ [)] _[ −]_ _[r/]_ [(] _[β][ν]_

_where_ _β_ = 1 + 1 _/α._


P r o o f. (a) _Reduction_ _to_ _the_ _case_ _r_ = _s_ . If _r_ = _s_, put _y_   - _j_ = _ryj/s_ . Then
_s_ - = _r_ and




- _l_


_i_ =0




- _l_


_i_ =0



_Sj,l_ =


Hence




- _l_

( _yj_ + _i −_ _y_   - _j_ + _i_ ) +

_i_ =0



( _y_ - _j_ + _i −_ _xj_ + _i_ ) = _[s][ −]_ _[r]_

_s_



_yj_ + _i_ + _S_ [�] _j,l._



max _[≤]_ [max(0] _[, s][ −]_ _[r]_ [) +] max _S_       - _j,l._
0 _≤l≤ν−_ 1 _[S][j,l]_ 0 _≤l≤ν−_ 1

Thus we have to prove the assertion for the case _r_ = _s_ .

(b) _Elimination of_ _{yj}_ . We suppose _r_ = _s_ . Then _{S_ 0 _,l}l≥_ 0 is _ν_ -periodic.
By a simple shift, we can assume


_S_ 0 _,ν−_ 1 = max [= 0] _[.]_

_l≥_ 0 _[S]_ [0] _[,l]_



If 1 _≤_ _j_ _≤_ _ν −_ 1, then


max [=]
0 _≤l≤ν−_ 1 _[S][j,l]_



_ν_ - _−_ 1


_i_ = _j_




- _j−_ 1


_i_ =0



( _yi −_ _xi_ ) =




- _j−_ 1

( _xi −_ _yi_ ) _≤_

_i_ =0



_xi._



Note that the last inequality is sharp if _yj_ = 0 (0 _≤_ _j_ _≤_ _ν −_ 2) and _yν−_ 1 = _r_ .
Now we have to estimate the minimum of


(5 _._ 1) _−αx_ 0 _, −αx_ 1 + _x_ 0 _, −αx_ 2 + _x_ 0 + _x_ 1 _, . . ., −αxν−_ 1 + _x_ 0 + _. . ._ + _xν−_ 2 _._

(c) _Linear_ _optimization_ . Consider _x_ = ( _x_ 0 _, . . ., xν−_ 1) as a vector in R _[ν]_ .
Define linear functionals _L_ 0 _, . . ., Lν−_ 1 according to (5.1). Let _f_ ( _x_ ) be the
minimum of _L_ 0 _x, . . ., Lν−_ 1 _x_ . Let _B_ be the affine subspace _x_ 0+ _. . ._ + _xν−_ 1 = _r_ .
We assert



(5 _._ 2) sup
_x∈B_



_f_ ( _x_ ) = _−r/_ ( _β_ _[ν]_ _−_ 1) _._



In order to prove (5.2), consider the vector

_b_ = _r_ ( _β −_ 1)( _β_ _[ν]_ _−_ 1) _[−]_ [1] ( _β_ [0] _, β_ [1] _, . . ., β_ _[ν][−]_ [1] ) _._


Plainly _b ∈_ _B_ . An easy computation shows


(5 _._ 3) _L_ 0 _b_ = _L_ 1 _b_ = _. . ._ = _Lν−_ 1 _b._


188 T. Brox


Next, _f_ ( _b_ ) equals the right hand side of (5.2). Let _U_ be the linear subspace
where the sum of coordinates equals zero. If _x ∈_ _B_, then _x_ = _b_ + _u_ ( _u ∈_ _U_ ).
By (5.3),

_f_ ( _x_ ) = _f_ ( _b_ ) + min _Lju_ = _f_ ( _b_ ) + _f_ ( _u_ ) ( _x ∈_ _B_ ) _._

_j_

We have to show _f_ ( _u_ ) _≤_ 0. Assume the contrary, that is, each number
_L_ 0 _u, . . ., Lν−_ 1 _u_ is positive. Since _L_ 0 _u >_ 0, we get _u_ 0 _<_ 0. Since _u_ 0 _<_ 0 and
_L_ 1 _u >_ 0, we get _u_ 1 _<_ 0. Repeating the argument, each _uj_ is negative, which
contradicts _u ∈_ _U_ .


**Acknowledgements.** We thank the referee for useful hints and improvements.


**References**


[1] A. Baker, _Transcendental_ _Number_ _Theory_, Cambridge Univ. Press, 1975.

[2] E. G. Belaga and M. Mignotte, _Embedding_ _the_ 3 _x_ + 1 _conjecture_ _in_ _a_ 3 _x_ + _d_
_context_, Experiment. Math. 7 (1998), 145–152.

[3] L. Halbeisen and N. Hungerb¨uhler, _Optimal_ _bounds_ _for_ _the_ _length_ _of_ _rational_
_Collatz_ _cycles_, Acta Arith. 78 (1997), 227–239.

[4] J. C. Lagarias, _The_ 3 _x_ + 1 _problem_ _and_ _its_ _generalizations_, Amer. Math. Monthly
92 (1985), 3–23.

[5] —, _The_ _set_ _of_ _rational_ _cycles_ _for_ _the_ 3 _x_ + 1 _problem_, Acta Arith. 56 (1990), 33–53.

[6] R. P. Steiner, _A_ _theorem_ _on_ _the_ _Syracuse_ _Problem_, in: Proc. 7th Manitoba Conf.
on Numerical Mathematics, 1977, Winnipeg, 1978, 553–559.

[7] G. J. Wirsching, _The Dynamical System Generated by the_ 3 _n_ +1 _Function_, Lecture
Notes in Math. 1681, Springer, Berlin, 1998.


Helblingstr. 21
D-70565 Stuttgart, Germany
E-mail: thomas.brox@daimlerchrysler.com


_Received_ _on_ _12.2.1999_
_and_ _in_ _revised_ _form_ _on_ _15.9.1999_ (3554)


