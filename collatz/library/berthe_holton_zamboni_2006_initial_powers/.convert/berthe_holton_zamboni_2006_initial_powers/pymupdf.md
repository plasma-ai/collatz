**INITIAL** **POWERS** **OF** **STURMIAN** **SEQUENCES**


VALERIE [´] BERTHE, [´] CHARLES HOLTON, AND LUCA Q. ZAMBONI


Abstract. We investigate powers of prefixes in Sturmian sequences. We obtain an explicit
formula for ice( _ω_ ) _,_ the initial critical exponent of a Sturmian sequence _ω,_ defined as the
supremum of all real numbers _p >_ 0 for which there exist arbitrary long prefixes of _ω_ of the
form _u_ _[p]_ _,_ in terms of its _S_ -adic representation. This formula is based on Ostrowski’s numeration system. We characterize those irrational slopes _α_ of which there exists a Sturmian
sequence _ω_ beginning in only finitely many words of the form _u_ [2+] _[ε]_ for every fixed _ε_ _>_ 0,
that is for which ice( _ω_ ) = 2 _._ In the process we recover the known results for the index (or
critical exponent) of a Sturmian sequence.


1. Introduction.


There are a number of recent papers on powers of words occurring in Sturmian sequences
(see for instance [1, 2, 3, 8, 9, 19, 18, 29, 34, 40, 43]). Quantities of interest include the
supremum of powers of factors of a sequence (the _index_ or _critical_ _exponent_ of the sequence),
and the limit superior of powers of longer and longer factors of the sequence. It is well-known
that these numbers are finite if and only if the partial quotients of the continued fraction
expansion of the slope of the Sturmian sequence are bounded (see [33]). An explicit formula
for the index of a Sturmian sequence was given by Vandeth (see Theorem 16 in [43]) in terms
of the partial quotients of its slope.

This paper deals with powers of factors occurring at the beginning of Sturmian sequences,
which we call initial powers. The work is motivated in part by a simple observation about the
Fibonacci Sturmian shift, the shift space of all Sturmian sequences of slope 2 ~~_√_~~
1+ 5 _[.]_ [ This space]



Fibonacci Sturmian shift, the shift space of all Sturmian sequences of slope ~~_√_~~
1+ 5 _[.]_ [ This space]

is infinite, minimal and uniquely ergodic; one might expect prefix powers to be somewhat

_√_

uniform. Yet its characteristic sequence begins in no [3+] 5 _≈_ 2 _._ 62 power at all, while every



_√_



uniform. Yet its characteristic sequence begins in no [3+] 5 _≈_ 2 _._ 62 power at all, while every

2
sequence outside the shift orbit of the characteristic sequence begins in arbitrarily long words
repeated 3 or more times. This example leads us to define the _initial_ _critical_ _exponent_ of
a sequence _ω_ over a finite alphabet, denoted ice( _ω_ ) _,_ as the supremum of all real numbers
_p_ _>_ 0 for which there exist arbitrarily long prefixes _u_ of _ω_ such that _u_ _[p]_ is also a prefix of
_ω._ We obtain an explicit formula for the initial critical exponent of a Sturmian sequence, in
terms of a particular _S_ -adic expansion. For characteristic Sturmian sequences, our formula
for ice has probably been known since [36], though Hedlund and Morse did not address this
question specifically. One can also obtain the formula for ice of a characteristic sequence
using Cassaigne’s formula for the recurrence quotient in [14]. See also [9, 45].

Every Sturmian sequence _ω_ on the alphabet _{_ 0 _,_ 1 _}_ admits a unique _S-adic_ representation
as an infinite composition of the form



_ω_ = _T_ _[c]_ [1] _◦_ _τ_ 0 _[a]_ [1] _[◦]_ _[T][ c]_ [2] _[◦]_ _[τ][ a]_ 1 [2] _[◦]_ _[T][ c]_ [3] _[◦]_ _[τ][ a]_ 0 [3] _[◦]_ _[T][ c]_ [4] _[◦]_ _[τ][ a]_ 1 [4] _[◦· · ·]_ _[,]_


1991 _Mathematics_ _Subject_ _Classification._ Primary 37B10; Secondary 37A25,11J70,68R15.
The second author was partially supported by NSF grant DMS-0091946.
The third author was partially supported by NSF grant INT-9726708.

1


2 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


where _T_ denotes the one-sided shift map, _τ_ 0 and _τ_ 1 are the morphisms on _{_ 0 _,_ 1 _}_ _[∗]_ defined by


_τ_ 0(0) = 0 _τ_ 1(0) = 10 _,_


_τ_ 0(1) = 01 _τ_ 1(1) = 1 _,_
_ak_ _≥_ _ck_ _≥_ 0 for all _k,_ _ak_ _≥_ 1 for _k_ _≥_ 2 _,_ and if _ck_ = _ak_ then _ck−_ 1 = 0 _._ The sequence ( _ak_ ) _k≥_ 1
turns out to be the sequence of partial quotients of the slope (defined as the density of the
symbol 1), while ( _ck_ ) _k≥_ 1 is the sequence of digits in the arithmetic _Ostrowski_ _expansion_ of
the intercept of the Sturmian sequence (see for instance [20, 21, 30, 31, 28, 37, 41, 42] and
the references in [10]). From this point of view, the _characteristic_ (or _standard_ ) Sturmian
sequence of a particular slope is the one having _ck_ = 0 for all _k_ . This expansion of _ω_ is
just one of many possible expansions as an infinite composition of morphisms (see work of
Arnoux [39], Arnoux-Fisher [4], Arnoux-Ferenczi-Hubert [6]). In each case these expansions
are intimately linked to the Ostrowski numeration system.

In [3] it is shown that each Sturmian sequence begins in infinitely many squares (see
also [19]), and hence ice( _ω_ ) _≥_ 2 for all Sturmian sequences _ω._ We show that the value 2
is attainable, and give the following characterization of those slopes for which there is a
Sturmian sequence with initial critical exponent equal to 2 :


**Theorem** **1.1.** _Let_ _α_ = [0; _a_ 1 _, a_ 2 _, a_ 3 _, . . ._ ] _be_ _an_ _irrational_ _number_ _and_ _let_ _Xα_ _be_ _the_ _set_ _of_ _all_
_Sturmian_ _sequences_ _of_ _slope_ _α._ _Then_ _there_ _is_ _a_ _Sturmian_ _sequence_ _ω_ _∈_ _Xα_ _with_ ice( _ω_ ) = 2
_if_ _and_ _only_ _if_ _for_ _each_ _pair_ _of_ _positive_ _integers_ ( _s, t_ ) _with_ _s >_ 1 _there_ _are_ _only_ _finitely_ _many_
_indices_ _k_ _for_ _which_ ( _ak, ak_ +1) = ( _s, t_ ) _or_ ( _ak, ak_ +1 _, ak_ +2) = (1 _,_ 1 _, t_ ) _._


We also show how to explicitly construct a Sturmian sequence _ω_ _∈_ _Xα_ with ice( _ω_ ) = 2 in
case one exists.

Write ind _[∗]_ ( _ω_ ) for the limit superior of powers of longer and longer words appearing in a
sequence _ω._ We prove the following relation between ice and ind _[∗]_ for characteristic Sturmian
sequences:


**Theorem** **1.2.** _Let_ _ω_ _be_ _the_ _characteristic_ _Sturmian_ _sequence_ _of_ _slope_ _α._ _Then_

ind _[∗]_ ( _α_ ) = 1 + ice( _ω_ ) _._


The paper is organized as follows. After first recalling some basic facts on Sturmian
sequences and on ice, we introduce in Section 2 two _S_ -adic representations of Sturmian sequences (additive and multiplicative versions) based on Ostrowski’s numeration system, and
conclude the section with a characterization of primitive substitutive Sturmian sequences.
We derive an explicit formula for the ice of a Sturmian sequence in Section 3. We study
general properties of ice in Section 4; special attention is given to the Fibonacci shift in
Section 4.4. We end with a proof of Theorem 1.1 in Section 5.


2. Preliminaries.


2.1. **Definitions** **and** **notation.** Throughout the paper, _α_ denotes an irrational number in
(0 _,_ 1) _._ Consider two two-interval exchange transformations, _Rα_ : [ _−α,_ 1 _−_ _α_ ) _→_ [ _−α,_ 1 _−_ _α_ )
and _R_ [˜] _α_ : ( _−α,_ 1 _−_ _α_ ] _→_ ( _−α,_ 1 _−_ _α_ ] _,_ defined by



_Rα_ ( _z_ ) =




_z_ + _α_ if _z_ _∈_ [ _−α,_ 1 _−_ 2 _α_ )
_z_ + _α −_ 1 if _z_ _∈_ [1 _−_ 2 _α,_ 1 _−_ _α_ )


INITIAL POWERS OF STURMIAN SEQUENCES 3



and



˜
_Rα_ ( _z_ ) =




_z_ + _α_ if _z_ _∈_ ( _−α,_ 1 _−_ 2 _α_ ]
_z_ + _α −_ 1 if _z_ _∈_ (1 _−_ 2 _α,_ 1 _−_ _α_ ] _._



Both can be considered as rotations of angle 2 _πα_, since these are conjugate, after identification of points _−α_ and 1 _−_ _α_, to a circle rotation. A Sturmian sequence _ω_ _∈{_ 0 _,_ 1 _}_ [N] of
_slope_ _α_ is simply the forward itinerary (with respect to the natural partition) of a point
_x ∈_ [ _−α,_ 1 _−_ _α_ ] (called the _intercept_ of _ω_ ) under the action of one of these transformations,
i.e., either

_∀k_ _∈_ N ( _ωk_ = 0 _⇐⇒_ _Rα_ _[k]_ [(] _[x]_ [)] _[ ∈]_ [[] _[−][α,]_ [ 1] _[ −]_ [2] _[α]_ [))]

or



_∀k_ _∈_ N ( _ωk_ = 0 _⇐⇒_ _R_ [˜] _α_ _[k]_ [(] _[x]_ [)] _[ ∈]_ [(] _[−][α,]_ [ 1] _[ −]_ [2] _[α]_ [])] _[.]_

It is clear from this interpretation that the slope of a Sturmian sequence is the density of
the symbol 1 _._
**Notation.** In all that follows, the _coding_ _of_ _the_ _orbit_ _of_ _the_ _point_ _y_ _with_ _respect_ _to_ _the_
_partition_ ( _I, J_ ) _under_ _the_ _action_ _of_ _the_ _two-interval_ _exchange_ _E_ means the sequence _υ_ _∈_
_{_ 0 _,_ 1 _}_ [N] defined by

_∀k_ _∈_ N ( _υk_ = 0 _⇐⇒_ _E_ _[k]_ ( _y_ ) _∈_ _I_ ) _._
A _factor_ of a sequence _ω_ is a finite subsequence of the form _ω_ [ _i, j_ ) := _ωiωi_ +1 _. . . ωj−_ 1 _,_ i.e.,
a finite _word_ that appears in _ω._ The _complexity_ _function p_ : N _→_ N for a sequence _ω_ is given
by

_p_ ( _n_ ) = the number of distinct factors of _ω_ of length _n._

Sturmian sequences are exactly those one-sided infinite sequences with complexity _p_ ( _n_ ) =
_n_ + 1 for every _n_ (see [36, 15]). Write _Xα_ for the set of all Sturmian sequences of slope _α,_
and denote by _T_ the shift map on sequences, i.e., ( _T_ ( _ω_ )) _i_ = _ωi_ +1 _._ Then _Xα_ is a compact, _T_ invariant subset of _{_ 0 _,_ 1 _}_ [N] and the restriction of _T_ to _Xα_ (we shall abuse notation and call it _T_
also) gives us an infinite, minimal, uniquely ergodic (one-sided) shift space. Recall that a map
on a topological space is _minimal_ if the only closed non-empty invariant subset is the whole
space, and is _uniquely_ _ergodic_ if there exists a unique invariant Borel probability measure
on the space. The characteristic sequence of slope _α_ is the unique _left-special_ sequence in
_Xα,_ i.e., the sequence having more than one _T_ -preimage in _Xα_ ; this is the sequence with
intercept 0 (it is the same for _Rα_ and _R_ [˜] _α_ ) and its two shift preimages code respectively the
orbits of _−α_ under _Rα_ and 1 _−_ _α_ under _R_ [˜] _α._ For more details on Sturmian sequences, see

[32, 39].

We shall use in Section 2.3 and 2.4 the notion of induction of a rotation. The _induced_
_transformation_ of the rotation _Rα_ (or similarly of _R_ [˜] _α_ ) on a subinterval _I_ of [ _−α,_ 1 _−_ _α_ ] is
defined as follows. For _x ∈_ _I_, we call _the_ _first_ _return_ _time_ of _x_ in _I_ and denote by _nI_ ( _x_ ) the
smallest integer _m >_ 0 such that _R_ _[m]_ [(] _[x]_ [)] _[ ∈]_ _[I]_ [(] _[m]_ [is] [finite] [since] _[α]_ [is] [irrational).] [The] [induced]



smallest integer _m >_ 0 such that _Rα_ _[m]_ [(] _[x]_ [)] _[ ∈]_ _[I]_ [(] _[m]_ [is] [finite] [since] _[α]_ [is] [irrational).] [The] [induced]

transformation of _Rα_ on _I_ is the map _x �→_ _Rα_ _[n][I]_ [(] _[x]_ [)] ( _x_ ) on _I_ .



transformation of _Rα_ on _I_ is the map _x �→_ _Rα_ _[I]_ ( _x_ ) on _I_ .

A sequence is called _recurrent_ if each of its factors appears infinitely many times, and
_uniformly_ _recurrent_ if each of its factor appears with bounded gaps. If a shift space is
minimal, then any of its sequences is uniformly recurrent, and any shift space generated by
a uniformly recurrent sequence, as the closure of the orbit of this sequence under the action
of the shift, is minimal. A shift space ( _X, T_ ) is said to be _linearly_ _recurrent_ if there exists a
constant _K_ such that, for each _n_ _∈_ N _,_ every factor of length _n_ of a sequence of _X_ appears


4 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


in every factor of length _nK._ If a shift space ( _X, T_ ) is linearly recurrent, then it is minimal,
and it has _sublinear_ _complexity,_ that is, there exists _C_ _>_ 0 such that, for all _n_ _∈_ N _,_ there
are at most _Cn_ different factors of length _n_ in sequences of _X_ . For more details on these
notions, see for instance [39] and [23].

If _i_ _∈{_ 0 _,_ 1 _}_ we denote by ¯ _ı_ the other symbol in _{_ 0 _,_ 1 _}._ Thus ¯ _ı_ = _√_ 1 _−_ _i,_ _τi_ ( _i_ ) = _i,_ and
_τi_ (¯ _ı_ ) = _i_ ¯ _ı._ Throughout the paper we write _θ_ for the golden mean, (1 + 5) _/_ 2 _._ We use Greek



_√_



_τi_ (¯ _ı_ ) = _i_ ¯ _ı._ Throughout the paper we write _θ_ for the golden mean, (1 + 5) _/_ 2 _._ We use Greek

letters _ω_ and _υ_ for infinite sequences, and Roman letters _u, v, w_ for finite words. The length
of a word _w_ over the alphabet _{_ 0 _,_ 1 _}_ is denoted by _|w|_ . We write N for the set of nonnegative
integers (0 _∈_ N) and N _[∗]_ for the set of positive integers.



2.2. **Initial** **critical** **exponent.** Positive integer powers of a finite word _w_ are defined by


_w_ [1] = _w_ and _w_ _[n]_ = _w_ _[n][−]_ [1] _w_ for _n >_ 1 _._


We define _w_ [0] to be the empty word, i.e., the unique word of length 0 _,_ and for arbitrary
_p ≥_ 0 _,_ the _p_ th power of _w_ is given by


_w_ _[p]_ = _w_ _[⌊][p][⌋]_ _u_


where _u_ is the prefix of _w_ of length _⌈_ ( _p −⌊p⌋_ ) _|w|⌉_ _._ Thus, _w_ _[p]_ has length _⌈p|w|⌉_ . A word is
called _primitive_ if it is not an integer power of some shorter word. The _power_ of a word _w_
in a sequence _ω_ is the largest _p_ (possibly _∞_ ) so that _w_ _[p]_ is a factor of _ω._ The _prefix_ _power_
of a word _w_ in a sequence _ω_ is the largest _p_ (possibly _∞_ ) so that _w_ _[p]_ is a prefix of _ω._ We
define _the_ _initial_ _critical_ _exponent_ of _ω,_ denoted by ice( _ω_ ) _,_ as the limit superior of the prefix
powers of the words _ω_ [0 _, n_ ) in _ω._ We similarly define ind _[∗]_ ( _ω_ ) for a sequence _ω_ as the limit
superior as _n_ tends to _∞_ of the largest powers of the factors of length _n_ appearing in _ω._ For
a minimal shift space _X,_ we write ind _[∗]_ ( _X_ ) for the common value of ind _[∗]_ on sequences of _X._
Let us prove some properties of ice and ind _[∗]_ _._


**Proposition** **2.1.** _Let_ ( _X, T_ ) _be_ _a_ _(one-sided)_ _shift_ _space._ _Then_


(1) _For_ _any_ _ω_ _∈_ _X_ _one_ _has_ ice( _ω_ ) _≤_ ice( _Tω_ ) _,_ _and_ _if_ _the_ _inequality_ _is_ _strict_ _then_ _Tω_ _is_



_the_ _shift_ _image_ _of_ _at_ _least_ _two_ _different_ _members_ _of_ _X,_ _i.e.,_ _ω_ _is_ _a_ _left-special_ _element_
_of_ _X._
(2) _If_ ( _X, T_ ) _is_ _minimal_ _then_ max _ω∈X_ ice( _ω_ ) = ind _[∗]_ ( _X_ ) _._

_√_

(3) _If_ _X_ _is_ _infinite_ _and_ _minimal_ _then_ _some_ _ω_ _∈_ _X_ _has_ ice( _ω_ ) _≤_ 1 + _θ_ = (3 + 5) _/_ 2 _._



_√_



(3) _If_ _X_ _is_ _infinite_ _and_ _minimal_ _then_ _some_ _ω_ _∈_ _X_ _has_ ice( _ω_ ) _≤_ 1 + _θ_ = (3 + 5) _/_ 2 _._

(4) _If_ ( _X, T_ ) _is_ _minimal_ _with_ _sublinear_ _complexity_ _then_ ice _is_ _shift_ _invariant_ _off_ _of_ _the_



_union_ _of_ _a_ _finite_ _set_ _of_ _orbits;_ _hence_ ice _is_ _almost_ _everywhere_ _constant_ _with_ _respect_ _to_
_any_ _ergodic_ _Borel_ _measure._
(5) _If_ ( _X, T_ ) _is_ _linearly_ _recurrent_ _then_ ice _is_ _almost_ _everywhere_ _equal_ _to_ ind _[∗]_ ( _X_ ) _with_

_respect_ _to_ _any_ _finite_ _invariant_ _Borel_ _measure._


_Proof._ Let _ω_ _∈_ _X._ If _w_ is a prefix of _ω_ with prefix power _p_ then the _first_ _right_ _conjugate_ of _w,_
i.e., the word _v_ obtained from _w_ by moving the first letter to the end, is a prefix of _Tω_ with
prefix power _p −_ 1 [The] [inequality] [in] [(1)] [follows] [by] [taking] [limits] [as] _[|][w][|]_ [tends] [to] [infinity.]
_|w|_ _[.]_
Now suppose the inequality in (1) is strict. Then ice( _Tω_ ) _>_ 1 _._ Let _vk_ be an increasing
sequence of prefixes of _Tω_ whose corresponding prefix powers _qk_ converge to ice( _Tω_ ) _._ Let _a_
be the first letter of _ω_ and let _b_ be a common last letter for infinitely many of the _vk._ By
passing to a subsequence we may assume that _qk_ _>_ 1 and _vk_ ends in _b_ for all _k._ Note that


INITIAL POWERS OF STURMIAN SEQUENCES 5


_a_ = _b,_ since otherwise, for all _k,_ the first left conjugate of _vk_ is a prefix of _ω_ with prefix
power _qk_ + _|v_ 1 _k|_ [and] [we] [obtain] [a] [contradiction:]

1
lim [lim]
_k→∞_ _[q][k]_ [ +] _|vk|_ _[≤]_ [ice(] _[ω]_ [)] _[ <]_ [ ice(] _[Tω]_ [) =] _k→∞_ _[q][k][.]_



For each _k,_ _Tω_ begins in _vkv_ _[q][k][−]_ [1]



_k_ _[q][k][,]_ [hence] _[av]_ _k_ _[q][k][−]_ [1]



_k_ _[q][k][−]_ [1] and _ω_ begins in _avk_ _[q][k]_



For each _k,_ _Tω_ begins in _vkvk_ _[k]_ and _ω_ begins in _avk_ _[k][,]_ [hence] _[av]_ _k_ _[k]_ and _bvk_ _[k]_ are both

factors of sequences of _X._ But _|v_ _[q][k][−]_ [1] _| →∞_ and each _v_ _[q][k][−]_ [1] is a prefix of _Tω,_ hence _aTω_ and



_k_ _[q][k][−]_ [1] _| →∞_ and each _vk_ _[q][k][−]_ [1]



_k_ _[q][k][−]_ [1] and _bvk_ _[q][k][−]_ [1]



factors of sequences of _X._ But _|vk_ _[k]_ _| →∞_ and each _vk_ _[k]_ is a prefix of _Tω,_ hence _aTω_ and

_bTω_ both belong to _X._
To prove (2) we need the following:
(2 _[′]_ ) For every _p_ _∈_ (0 _,_ ind _[∗]_ ( _X_ )) _,_ every word which appears in sequences of _X_ is a prefix of
some word whose _p_ th power appears in sequences of _X._
Proof of (2 _[′]_ ). By minimality, if _w_ appears in sequences of _X_ then it appears in bounded
gaps, i.e., there exists _N_ = _N_ ( _w_ ) such that for all _ω_ in _X,_ at least one of _ω, Tω, . . ., T_ _[N]_ [(] _[w]_ [)] _[−]_ [1] _ω_
begins in _w._ Choose _η_ _>_ 0 such that _p_ + _η_ _<_ ind _[∗]_ ( _X_ ) _,_ and let _v_ be a word of length at least
_N/η_ such that _v_ _[p]_ [+] _[η]_ appears in sequences of _X._ Then one of the first _N_ _−_ 1 right conjugates
of _v_ has _w_ as a prefix and appears to power _p_ in sequences of _X._
Proof of (2). By (2 _[′]_ ) we can find a sequence _wk_ of words which appear in sequences of _X,_
such that, for each _k, w_ _[p][k]_ [is a prefix of] _[ w][k]_ [+1] _[,]_ [ where] _[ p][k]_ _[≥]_ [1 and] _[ p][k]_ _[→]_ [ind] _[∗]_ [(] _[X]_ [) and] _[ |][w][k][| →∞]_



such that, for each _k, wk_ _[p][k]_ [is a prefix of] _[ w][k]_ [+1] _[,]_ [ where] _[ p][k]_ _[≥]_ [1 and] _[ p][k]_ _[→]_ [ind] _[∗]_ [(] _[X]_ [) and] _[ |][w][k][| →∞]_

as _k_ _→∞._ There is a unique _ω_ _∈_ _X_ having each _wk_ as a prefix, and the construction
guarantees ice( _ω_ ) _≥_ ind _[∗]_ ( _X_ ) _._ We always have ice _≤_ ind _[∗]_ ( _X_ ) _,_ of course.

Part (3) follows from [35].
To prove (4), we use Cassaigne’s result from [13]: The first difference of the complexity
function is bounded if complexity is sublinear. Let _C_ _>_ 0 be an upper bound for the first
difference of the complexity. By minimality, every word _w_ in _X_ of length _n_ has at least
one left extension, that is, a word _aw_ occurring in _X_ for some letter _a_ ; hence there can be
no more than _C_ words of length _n_ which have two or more left extensions and the set of
sequences _ω_ in _X_ that have more than one shift preimage has at most _C_ elements.

Assertion (5) holds trivially if _X_ consists of a single periodic orbit, so let us assume that _X_
is an infinite set. Then ( _X, T_ ) is minimal and has sublinear complexity, and ind _[∗]_ ( _X_ ) _< ∞._
Let _µ_ be a (nonzero) finite invariant Borel measure for ( _X, T_ ) _._ Suppose, for a contradiction,
that _µ{ω_ _∈_ _X_ : ice( _ω_ ) _<_ ind _[∗]_ ( _X_ ) _}_ _>_ 0 _._ For some _ε_ _>_ 0 we must have _µ{ω_ _∈_ _X_ : ice( _ω_ ) _<_
ind _[∗]_ ( _X_ ) _−_ _ε}_ _>_ 0 _._ Fix such an _ε,_ and set _E_ = _{ω_ _∈_ _X_ : ice( _ω_ ) _<_ ind _[∗]_ ( _X_ ) _−_ _ε}._ Let _ν_ be
the Borel probability measure defined by _ν_ ( _B_ ) = _[µ]_ [(] _[E][∩][B]_ [)] _._ As in the proof of part (4), ice is

_µE_
invariant off a finite set of orbits. Thus, _µ_ ( _T_ _[−]_ [1] _E_ _\ E_ ) = 0 _,_ and _ν_ is an invariant measure.
Choose a subsequence ( _nk_ ) _k≥_ 0 of the positive integers such that the sequence of maximal
powers _pk_ of words of length _nk_ converges to ind _[∗]_ ( _X_ ) _._ Linear recurrence implies that the _pk_
are bounded and the _ν_ -measure of the set of sequences beginning in a word of length _nk_ to
power at least _pk −_ _ε_ is bounded away from 0 (see for instance [23]). But then we must have
_ν{ω_ _∈_ _X_ : ice( _ω_ ) _≥_ ind _[∗]_ ( _X_ ) _−_ _ε} >_ 0 _,_ a contradiction. 

The focus of this paper is on the values of ice on the set _Xα_ of all Sturmian sequences of
some fixed irrational slope _α._ It follows from known results (see for instance [43]) that



ind _[∗]_ ( _α_ ) := ind _[∗]_ ( _Xα_ ) = 2 + lim sup

_k→∞_




[ _ak_ ; _ak−_ 1 _, . . ., a_ 1] _,_



where [ _ak_ ; _ak−_ 1 _, . . ., a_ 1] denotes the continued fraction of _ak, ak−_ 1 _, · · ·_ _, a_ 1. This implies in
particular that any Sturmian sequence contains cubes (see also [9]) and that a Sturmian


6 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


sequence has finite index if and only if its slope has bounded partial quotients (this last
result is in [34]). See [14] for a study of the topological structure of the set of values taken
by the index. Recall that _Xα_ is uniquely ergodic.

**Lemma** **2.2.** _The_ _almost_ _everywhere_ _value_ _of_ ice _on_ _Xα_ _is_ ind _[∗]_ ( _α_ ) _._

_Proof._ Suppose first that ind _[∗]_ ( _α_ ) = _∞._ Let _p_ _>_ 2 and _N_ _≥_ 3 _._ There is a primitive word _u_
of length at least _N_ and a power _p_ _[′]_ _≥_ _Np_ + 1 such that _u_ _[p][′]_ appears in _Xα_ and the exponent
_p_ _[′]_ is maximal for words having the same length as _u._

We claim that _u_ _[p][′][−]_ [1] is _left_ _special_, i.e., both 0 _u_ _[p][′][−]_ [1] and 1 _u_ _[p][′][−]_ [1] appear in _Xα._ To see this,
let _a_ be the last letter of _u._ Since _au_ _[p][′]_ is the same as the first left conjugate of _u_ to power
_p_ _[′]_ + 1 [maximality] [of] _[p][′]_ [implies] [that] [this] [word] [does] [not] [appear] [in] _[X][α][.]_ [One] [of] [the] [symbols]
_|u|_ _[,]_
_b_ _∈{_ 0 _,_ 1 _}_ is such that _bu_ _[p][′]_ appears in _Xα,_ and we have just shown that _b_ = _a._ Thus _au_ _[p][′][−]_ [1]

and _bu_ _[p][′][−]_ [1] both appear in _Xα,_ the former as a suffix of _u_ _[p][′]_ and the latter as a prefix of _bu_ _[p][′]_ _._

A _return_ _word_ to a factor _h_ in a sequence _ω_ is a factor _ω_ [ _i, j_ ) _,_ where _h_ occurs in _ω_ starting
at the _i_ th and _j_ th places and nowhere between. Sturmian sequences have the following
properties (see for instance [44]):


    - there is exactly one left special factor of each length;

    - every factor has exactly two return words;

    - the sum of the lengths of the return words to a factor _v_ is at least _|v|_ + 1; and

    - the length of a return word to a left special factor _v_ is bounded above by _|v|_ + 1 _._
We know that _u_ is a return word for _u_ _[p][′][−]_ [1] because _u_ is primitive and _p_ _[′]_ _>_ 3 _._ The other
return word to _u_ _[p][′][−]_ [1] must be a prefix of _u_ _[p][′][−]_ [1] 0 or _u_ _[p][′][−]_ [1] 1 of length at least ( _p_ _[′]_ _−_ 2) _|u|_ + 1 _._
This implies that the set of points of _Xα_ beginning in a suffix of _u_ _[p][′][−]_ [1] of length at least
( _p_ _[′]_ _−_ 1) _|u|/N_ has measure at least




- ( _N_ _−_ 1)( _p_ _[′]_ _−_ 1) _|u|_







_N_ _[−]_ [1]

( _p_ _[′]_ _−_ 2) _|u|_ + 1 _[≥]_ _[N]_ _N_



_N_



_N_



and such points begin in a word of length _|u|_ to power _p._ The result follows easily from this.

In case ind _[∗]_ ( _α_ ) _< ∞,_ the partial quotients of _α_ are bounded and _Xα_ is linearly recurrent
following [23]. Part (5) of Proposition 2.1 applies directly. 

Using this lemma and the formula for ind _[∗]_ ( _α_ ) above, we see that the a.e. value of ice on
_Xα_ is greater than 4 unless the partial quotients _ak_ are eventually 1 _._ Lebesgue almost every
slope _α_ _∈_ (0 _,_ 1) has unbounded partial quotients, and thus, for Lebesgue a.e. _α,_ ice is a.e.
infinite on _Xα._


2.3. **An** **additive** _S_ **-adic** **representation.** Let _ω_ _∈{_ 0 _,_ 1 _}_ [N] be a Sturmian sequence of
slope _α_ . Exactly one of the words _ii_ ( _i_ _∈{_ 0 _,_ 1 _}_ ) is a factor of _ω_ and there is a unique
sequence _ω_ _[′]_ such that _ω_ = _T_ _[b]_ ( _τi_ ( _ω_ _[′]_ )) _,_ where _b_ = 0 if _ω_ begins in _i_ and _b_ = 1 otherwise.
The map _ω_ _�→_ _ω_ _[′]_ on _Xα_ is really just induction on the longer of the two intervals in the
associated two-interval exchange. Specifically, suppose _ω_ codes the orbit of a point _x_ ; if _x_ is
in the longer interval then _ω_ _[′]_ codes the orbit of _x_ in the induced interval exchange, and if _x_
is in the other (shorter) interval then _ω_ _[′]_ codes the orbit of the preimage of _x_ (which is in the
longer interval) in the induced interval exchange. With this interpretation it is clear that _ω_ _[′]_

is also Sturmian. Thus we may iterate this “desubstitution” process to obtain our _additive_
_S-adic_ _expansion_ :


INITIAL POWERS OF STURMIAN SEQUENCES 7


**Proposition** **2.3.** _Let_ _ω_ _be_ _a_ _Sturmian_ _sequence._ _There_ _exist_ _a_ _sequence_ _of_ _Sturmian_ _se-_
_quences_ ( _ω_ [(] _[n]_ [)] ) _n≥_ 1 _and_ _two_ _sequences_ ( _bn_ ) _n≥_ 1 _,_ ( _in_ ) _n≥_ 1 _with_ _values_ _in_ _{_ 0 _,_ 1 _}_ _such_ _that_

(1) _ω_ = _T_ _[b]_ [1] _◦_ _τi_ 1 _◦· · · ◦_ _T_ _[b][n]_ _◦_ _τin_ ( _ω_ [(] _[n]_ [)] ) _for_ _each_ _n,_
(2) ( _in_ ) _is_ _not_ _eventually_ _constant,_
(3) _if_ _in_ = _in_ +1 _and_ _bn_ +1 = 0 _then_ _bn_ = 0 _,_
(4) _if_ _in_ = _in_ +1 _then_ _bn_ _and_ _bn_ +1 _are_ _not_ _both_ 1 _._


_Proof._ The induction process described above gives us the three sequences satisfying assertion
(1). If ( _in_ ) _n≥_ 1 were eventually constant, say _in_ = _i_ for all _n_ _≥_ _N,_ then _ω_ would contain
arbitrary powers of _τi_ 1 _◦· · · ◦_ _τiN_ ( _i_ ) _,_ which is impossible since _ω_ is Sturmian.

Assertions (3) and (4) are easily deduced from the facts that _ω_ 0 [(] _[n]_ [)] is the first letter of

_T_ _[b][n]_ [+1] _◦_ _τin_ +1 _,_ i.e.,



_ω_ 0 [(] _[n]_ [)] =




_in_ +1 if _bn_ +1 = 0 _,_
¯ _ın_ +1 if _bn_ +1 = 1 _,_



and



_bn_ = 1 = _⇒_ _ω_ 0 [(] _[n]_ [)] = ¯ _ın._







It is helpful to think of _T_ _[b]_ [1] _◦τi_ 1 _◦· · ·◦T_ _[b][n]_ _◦τin_ as a composition of “inflations” (the _τim_ ) and
“cuts” (the _T_ _[b][m]_ ) where the amount cut after applying _τim_ to _ω_ [(] _[m]_ [)] is less than the inflated
image of the first letter of _ω_ [(] _[m]_ [)] _,_ i.e., _bm_ _< |τim_ ( _ω_ 0 [(] _[m]_ [)] ) _|._ Extending this notion of _T_ as the map



image of the first letter of _ω_ [(] _[m]_ [)] _,_ i.e., _bm_ _< |τim_ ( _ω_ 0 ) _|._ Extending this notion of _T_ as the map

which cuts off the first letter of a sequence, we shall abuse notation slightly and write _Tw_ for
the suffix of a word _w_ obtained by deleting the first letter. Let us note that, by definition,

         _T b_ 1 _◦_ _τi_ 1 _◦· · · ◦_ _T bn_ _◦_ _τin_ _ω_ 0 [(] _[n]_ [)] _≥_ 1 for all _n_, hence
��� ����



0 [(] _[n]_ [)] _≥_ 1 for all _n_, hence
����



_k≥_ 1



��
_ωk_ [(] _[n]_ [)]







_T_ _[b]_ [1] _◦_ _τi_ 1 _◦· · · ◦_ _T_ _[b][n]_ _◦_ _τin_




- _ω_ 0 [(] _[n]_ [)] _⋆τi_ 1 _◦· · · ◦_ _τin_




- _ω_ [(] _[n]_ [)][�]



= _T_ _[b]_ [1] _◦_ _τi_ 1 _◦· · · ◦_ _T_ _[b][n]_ _◦_ _τin_




_,_



where, for clarity, we have written _⋆_ for concatenation. It is possible that

                 _T b_ 1 _◦_ _τi_ 1 _◦· · · ◦_ _T bn_ _◦_ _τin_ _ω_ 0 [(] _[n]_ [)] = 1 for all _n._
��� ����


This happens, for example, when _in_ = _bn_ = _n_ mod 2 for all _n._

The following useful lemma can be proved by straightforward induction.


**Lemma** **2.4.** _If_ _υ_ _and_ _υ_ _[′]_ _are_ _sequences_ _in_ _{_ 0 _,_ 1 _}_ _beginning_ _in_ _different_ _letters_ _and_ _τ_ _is_ _any_
_composition_ _of_ _the_ _τi_ _then_ _the_ _longest_ _common_ _prefix_ _of_ _τ_ ( _υ_ ) _and_ _τ_ ( _υ_ _[′]_ ) _has_ _length_ _|τ_ (01) _|−_ 2 _._


We next show that what we have is indeed an additive _S_ -adic expansion in the sense of

[23, 25]. The important thing is that the sequences ( _in_ ) _n≥_ 1 and ( _bn_ ) _n≥_ 1 entirely determine
_ω_ - we do not need to keep track of the _ω_ [(] _[n]_ [)] _._


**Proposition** **2.5.** _Every_ _pair_ _of_ _sequences_ ( _in_ ) _n≥_ 1 _,_ ( _bn_ ) _n≥_ 1 _with_ _values_ _in_ _{_ 0 _,_ 1 _}_ _satisfying_
_(2)–(4)_ _of_ _Proposition_ _2.3_ _is_ _the_ _additive_ _S-adic_ _expansion_ _of_ _a_ _unique_ _Sturmian_ _sequence._


_Proof._ Suppose ( _in_ ) _,_ ( _bn_ ) satisfy (2)–(4) of Proposition 2.3. If _υ, υ_ _[′]_ _∈{_ 0 _,_ 1 _}_ [N] then it follows
from Lemma 2.4 and the previous remarks on cuts and inflations that _T_ _[b]_ [1] _◦τi_ 1 _◦· · ·◦T_ _[b][n]_ _◦τin_ ( _υ_ )
and _T_ _[b]_ [1] _◦τi_ 1 _◦· · ·◦T_ _[b][n]_ _◦τin_ ( _υ_ _[′]_ ) have a common prefix of length at least _|τi_ 1 _◦τi_ 2 _◦· · ·◦τin_ ( _in_ ) _|−_ 1 _,_
which tends to infinity as _n_ tends to infinity. Thus _∩_ _[∞]_ _n_ =1 _[T][ b]_ [1] _[◦]_ _[τ][i]_ 1 _[◦· · · ◦]_ _[T][ b][n]_ _[◦]_ _[τ][i]_ _n_ [(] _[{]_ [0] _[,]_ [ 1] _[}]_ [N][)]


8 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


consists of a single point, _ω._ We claim that _ω_ is Sturmian. Indeed, if _υ_ is any Sturmian
sequence then

_ω_ = lim _[◦]_ _[τ][i]_ [1] _[◦· · · ◦]_ _[T][ b][n]_ _[◦]_ _[τ][i][n]_ [(] _[υ]_ [)] _[.]_

_n→∞_ _[T][ b]_ [1]


The morphisms _τ_ 0 and _τ_ 1 are Sturmian (i.e., they take Sturmian sequences to Sturmian
sequences, see [32]) and the complexity of a limit is less than or equal to the limit of the
complexities, hence _ω_ has complexity _p_ ( _n_ ) _≤_ _n_ + 1 and is therefore either Sturmian or
eventually periodic. It follows from the fact that ( _in_ ) _n≥_ 1 is not eventually constant that _ω_ is
not eventually periodic, so _p_ ( _n_ ) _≥_ _n_ + 1 and _ω_ is Sturmian. One checks by induction that _ω_
has ( _in_ ) _n≥_ 1 _,_ ( _bn_ ) _n≥_ 1 as its _S_ -adic expansion. 

Such an expansion will be called the _additive_ _Ostrowski_ _S-adic_ _expansion_ associated with
the sequence _ω_ . We will see below that Ostrowski expansions in the sense of [37] appear in
a natural way when one considers a multiplicative version of these expansions.


2.4. **A** **multiplicative** _S_ **-adic** **expansion.** A more compact version of the additive _S_ -adic
representation is desirable. As a sequence in _{_ 0 _,_ 1 _}_ we can write


_i_ 1 _i_ 2 _. . ._ = 0 _[a]_ [1] 1 _[a]_ [2] 0 _[a]_ [3] 1 _[a]_ [4] _. . ._



with _ai_ _≥_ 1 for _i_ _≥_ 2 _._ Let _sk_ = [�] _j_ _[k]_




_[k]_

_j_ =1 _[a][j]_ [and] _[c][k]_ [=] [�] _n_ _[s][k]_



with _ai_ _≥_ 1 for _i_ _≥_ 2 _._ Let _sk_ = [�] _j_ =1 _[a][j]_ [and] _[c][k]_ [=] [�] _n_ _[k]_ = _sk−_ 1+1 _[b][n][.]_ [For] [all] _[n]_ _[≥]_ [1] [we] [have]

0 _≤_ _cn_ _≤_ _an_ and if _cn_ +1 = _an_ +1 then _cn_ = 0. We also have



_b_ 1 _b_ 2 _. . ._ = 0 _[a]_ [1] _[−][c]_ [1] 1 _[c]_ [1] 0 _[a]_ [2] _[−][c]_ [2] 1 _[c]_ [2] _. . .,_


and for _k_ _>_ 0


_ω_ = _τ_ 0 _[a]_ [1] _[−][c]_ [1] _◦_ ( _T_ _◦_ _τ_ 0) _[c]_ [1] _◦_ _τ_ 1 _[a]_ [2] _[−][c]_ [2] _◦_ ( _T_ _◦_ _τ_ 1) _[c]_ [2] _◦· · · ◦_ _τk_ _[a]_ _−_ _[k][−]_ 1 _[c]_ mod _[k]_ 2 _[◦]_ [(] _[T]_ _[◦]_ _[τ][k][−]_ [1] [mod] [2][)] _[c][k]_ [(] _[ω]_ [(] _[s][k]_ [)][)] _[.]_


To avoid cumbersome notation we shall henceforth write _τn_ for _τn_ mod 2 _._ We can further
simplify to obtain


_ω_ = _T_ _[c]_ [1] _τ_ 0 _[a]_ [1] _[◦]_ _[T][ c]_ [2] _[τ][ a]_ 1 [2] _[◦]_ _[T][ c]_ [3] _[τ][ a]_ 0 [3] _[◦· · · ◦]_ _[T][ c][k][τ][ a]_ _k−_ _[k]_ 1 [(] _[ω]_ [(] _[s][k]_ [)][)] _[.]_


Let _α_ = [0; _a_ 1 + 1 _, a_ 2 _, a_ 3 _, . . ._ ] _._ Set


_p_ 0 = 0 _q_ 0 = 1
_p_ 1 = 1 _q_ 1 = _a_ 1 + 1


and for _k_ _≥_ 2 _,_


_pk_ = _akpk−_ 1 + _pk−_ 2 _qk_ = _akqk−_ 1 + _qk−_ 2 _._


Set _δ−_ 1 = 1 _−_ _α,_ and for _k_ _≥_ 0 put _δk_ = _|qkα −_ _pk|_ = ( _−_ 1) _[k]_ ( _qkα −_ _pk_ ) _._ One has


_∀k_ _∈_ N _,_ _δk−_ 1 = _ak_ +1 _δk_ + _δk_ +1 _._


The _continued_ _fraction_ _convergents_ of _α_ are the rational numbers _pk/qk,_ which, as the name
suggests, converge to _α._ The convergents are, in a sense, the best possible rational approximations to _α._ The following lemma can be proved by straightforward induction.


INITIAL POWERS OF STURMIAN SEQUENCES 9


**Lemma** **2.6.** _Write_ _|w|j_ _for_ _the_ _number_ _of_ _occurrences_ _of_ _the_ _letter_ _j_ _in_ _word_ _w._ _Then_ _for_
_i ∈{_ 0 _,_ 1 _}_



0 _[a]_ [1] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] _[|]_ [0] _[,][ |][τ][ a]_ 0 [1]




- _|τ_ _[a]_ [1]




_[ a]_ 0 [1] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] _[|]_ [1]




- =




( _qk −_ _pk, pk_ ) _i_ = _k_ mod 2
( _qk−_ 1 _−_ _pk−_ 1 _, pk−_ 1) _i_ = _k_ mod 2 _._



It follows that the slope of _ω_ is equal to lim _pk/qk_ = _α._ This means that the _ak_ and hence
also the sequence ( _in_ ) _n≥_ 1 are determined by the slope of _ω._ Translating the condition on
the sequences ( _in_ ) _n≥_ 1 and ( _bn_ ) _n≥_ 1 to a condition on the _ck,_ we have shown how Sturmian
sequences of slope _α_ = [0; _a_ 1 + 1 _, a_ 2 _, . . ._ ] are in one-to-one correspondence with sequences
( _ck_ ) _k≥_ 1 such that 0 _≤_ _ck_ _≤_ _ak_ and if _ck_ +1 = _ak_ +1 then _ck_ = 0 _._


**Proposition** **2.7.** _Let_ _α_ = [0; _a_ 1 + 1 _, a_ 2 _, a_ 3 _, . . ._ ] _._ _Let_ _ω_ _be_ _a_ _Sturmian_ _sequence_ _which_ _codes_
_the_ _orbit_ _of_ _the_ _point_ _x_ _under_ _the_ _action_ _of_ _Rα_ _or_ _R_ [˜] _α._ _There_ _exists_ _a_ _sequence_ _of_ _integers_
( _cn_ ) _n∈_ N _where_



(1) _∀n,_




0 _≤_ _cn_ _≤_ _an,_
_cn_ +1 = _an_ +1 _⇒_ _cn_ = 0 _,_



_and_ _a_ _sequence_ _of_ _Sturmian_ _sequences_ ( _υ_ [(] _[k]_ [)] ) _such_ _that_

(2) _∀k,_ _ω_ = _T_ _[c]_ [1] _τ_ 0 _[a]_ [1] _[◦]_ _[T][ c]_ [2] _[τ][ a]_ 1 [2] _[◦]_ _[T][ c]_ [3] _[τ][ a]_ 0 [3] _[◦· · · ◦]_ _[T][ c][k][τ][ a]_ _k−_ _[k]_ 1 [(] _[υ]_ [(] _[k]_ [)][)] _[,]_



_and_



_∞_



_k_ =1



_x_ =



_∞_



_k_ =1



_ck_ ( _−_ 1) _[k][−]_ [1] _δk−_ 1 =



_ck_ ( _qk−_ 1 _α −_ _pk−_ 1) _._



_Proof._ Let us suppose that _ω_ codes the orbit of _x_ in [ _−α,_ 1 _−_ _α_ ) under the rotation _Rα_ with
respect to the partition ([ _−α,_ 1 _−_ 2 _α_ ) _,_ [1 _−_ 2 _α,_ 1 _−_ _α_ )) (the _R_ [˜] _α_ case is similar). We define
two-interval exchanges _E_ [(] _[n]_ [)] for _n ≥_ 0 as follows:
If _n_ is even then _E_ [(] _[n]_ [)] : [ _−δn, δn−_ 1) _→_ [ _−δn, δn−_ 1) is given by



_E_ [(] _[n]_ [)] ( _z_ ) =




_z_ + _δn_ if _z_ _∈_ [ _−δn, −δn_ + _δn−_ 1)
_z −_ _δn−_ 1 if _z_ _∈_ [ _−δn_ + _δn−_ 1 _, δn−_ 1) _[.]_



If _n_ is odd then _E_ [(] _[n]_ [)] : [ _−δn−_ 1 _, δn_ ) _→_ [ _−δn−_ 1 _, δn_ ) is given by



_E_ [(] _[n]_ [)] ( _z_ ) =




_z_ + _δn−_ 1 if _z_ _∈_ [ _−δn−_ 1 _, −δn−_ 1 + _δn_ )
_._
_z −_ _δn_ if _z_ _∈_ [ _−δn−_ 1 + _δn, δn_ )



Note that _E_ [(0)] equals _Rα_ . We also define inductively a sequence of points ( _x_ [(] _[n]_ [)] ) _n≥_ 0 where



_x_ [(] _[n]_ [)] _∈_





[ _−δn, δn−_ 1) if _n_ is even

[ _−δn−_ 1 _, δn_ ) if _n_ is odd _[,]_



and a sequence of nonnegative integers ( _cn_ ) _n≥_ 1 by setting _x_ [(0)] = _x,_ and for _n >_ 0 :
If _n_ is even then



_cn_ +1 =



�0 if _x_ [(] _[n]_ [)] _∈_ [ _−δn, δn_ +1)

 - _x_ [(] _[n]_ [)] _−δn_ +1  - [(] _[n]_ [)]



_δn_




+ 1 if _x_ [(] _[n]_ [)] _∈_ [ _δn_ +1 _, δn−_ 1)


10 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


and

_x_ [(] _[n]_ [+1)] = _x_ [(] _[n]_ [)] _−_ _cn_ +1 _δn._


If _n_ is odd then



_cn_ +1 =



�0 if _x_ [(] _[n]_ [)] _∈_ [ _−δn_ +1 _, δn_ )

 -  
_−_ _[x]_ [(] _[n]_ [)][+] _[δ][n]_ [+1] if _x_ [(] _[n]_ [)] _∈_ [ _−δn−_ 1 _, −δ_



_δn_




if _x_ [(] _[n]_ [)] _∈_ [ _−δn−_ 1 _, −δn_ +1)



and



_x_ [(] _[n]_ [+1)] = _x_ [(] _[n]_ [)] + _cn_ +1 _δn._



Let us check that the admissibility condition (1) holds. We have easily that _ck_ _≤_ _ak_ for all
_k_ _≥_ 1 _._ If _c_ 2 _k_ +1 = 0 then _x_ [(2] _[k]_ [+1)] _∈_ [ _δ_ 2 _k_ +1 _−_ _δ_ 2 _k, δ_ 2 _k_ +1), and thus _c_ 2 _k_ +2 = _a_ 2 _k_ +2 _._ If _c_ 2 _k_ +2 = 0
then _x_ [(2] _[k]_ [+2)] _∈_ [ _−δ_ 2 _k_ +2 _, −δ_ 2 _k_ +2 + _δ_ 2 _k_ +1), and thus _c_ 2 _k_ +3 = _a_ 2 _k_ +3.



Furthermore, for all _n ∈_ N we have _x_ = _x_ [(] _[n]_ [)] + [�] _k_ _[n]_ =0 _[−]_ [1]



_k_ =0 _[c][k]_ [+1][(] _[−]_ [1)] _[k][δ][k]_ [and] [thus]



_x_ =



_∞_



_k_ =0



_ck_ +1( _−_ 1) _[k]_ _δk._



We claim that if _n_ is even then _E_ [(] _[n]_ [+1)] is the induced transformation of _E_ [(] _[n]_ [)] on the interval

[ _−δn, δn_ +1) _._ Let us check this. If _z_ _∈_ [ _−δn, −δn_ + _δn_ +1) then


_E_ [(] _[n]_ [)] ( _z_ ) = _z_ + _δn_ _∈_ [0 _, δn_ +1)


and thus the induced transformation agrees with _E_ [(] _[n]_ [+1)] on [ _−δn, −δn_ + _δn_ +1) _._ If _z_ _∈_ [ _−δn_ +
_δn_ +1 _, δn_ +1) then

           - _E_ [(] _[n]_ [)][�] _[k]_ ( _z_ ) = _z_ + _kδn_ _≥_ _δn_ +1 for 1 _≤_ _k_ _≤_ _an_ +1


and

        - _E_ [(] _[n]_ [)][�] _[a][n]_ [+1][+1] = _z_ + ( _an_ +1) _δn −_ _δn−_ 1 = _z −_ _δn_ +1 _∈_ [ _−δn,_ 0) _,_


as desired. One similarly checks that for _n_ odd, _E_ [(] _[n]_ [+1)] is the induced transformation on the
interval [ _−δn_ +1 _, δn_ ) of the map _E_ [(] _[n]_ [)] _._

For _n ≥_ 1 we let _υ_ [(] _[n]_ [)] be the Sturmian sequence coding the orbit of _x_ [(] _[n]_ [)] in the two-interval
exchange _E_ [(] _[n]_ [)] with respect to the partition ([ _−δn, −δn_ + _δn−_ 1) _,_ [ _−δn_ + _δn−_ 1 _, δn−_ 1)) if _n_ is
even, and to the partition ([ _−δn−_ 1 _, −δn−_ 1 + _δn_ ) _,_ [ _−δn−_ 1 + _δn, δn_ )) if _n_ is odd. It follows that
_υ_ [(] _[n]_ [)] = _T_ _[c][n]_ [+1] _τn_ _[a]_ +1 _[n]_ [+1][(] _[υ]_ [(] _[n]_ [+1)][)] [holds] [for] [every] _[n.]_ 

**Remarks.** Such an expansion will be called the _(multiplicative)_ _Ostrowski_ _S-adic_ _expansion_
associated with the sequence _ω_ . More generally, an expansion of the form



_x_ =



_∞_



_k_ =0



_ck_ +1( _qkα −_ _pk_ ) _,_



where the sequence of integer digits ( _ck_ ) _k≥_ 1 satisfies the admissibility condition (1) is called
an _Ostrowski_ _expansion_ following [37] (see also [10, 20, 21, 30, 31, 28, 37, 41, 42]). Note that
the characteristic sequence of slope _α_ corresponds to intercept _x_ = 0, having all _ck_ equal to
0.


INITIAL POWERS OF STURMIAN SEQUENCES 11


2.5. **The** **Ostrowski** **odometer.** Let _α_ = [0; _a_ 1 + 1 _, a_ 2 _, . . ._ ] and set

_Kα_ = _{_ ( _ck_ ) _k≥_ 1 _|_ _∀k_ _≥_ 1 ( _ck_ _∈_ N _,_ 0 _≤_ _ck_ _≤_ _ak_ ) and ( _ck_ +1 = _ak_ +1 _⇒_ _ck_ = 0) _}._


It is easy to see that


_Kα_ = _{_ ( _ck_ ) _k≥_ 1 _|_ _∀k_ _≥_ 1 _, ck_ _∈_ N _,_ _c_ 1 _q_ 0 + _· · ·_ + _ckqk−_ 1 _≤_ _qk −_ 1 _}._

Let _c_ = ( _ck_ ) _k≥_ 1 _∈_ _Kα,_ set

_D_ ( _c_ ) = _{k_ _≥_ 1 _|_ _c_ 1 _q_ 0 + _· · ·_ + _ckqk−_ 1 = _qk_ +1 _−_ 1 _},_


and put _m_ ( _c_ ) = sup _D_ ( _c_ ) if _D_ ( _c_ ) is nonempty, and _m_ ( _c_ ) = _−_ 1 otherwise. Note that _m_ ( _c_ ) =
+ _∞_ if and only if _c_ is of the form


_a_ 10 _a_ 30 _. . ._ or 0 _a_ 20 _a_ 4 _. . .,_


and if _m_ ( _c_ ) _>_ 0 then



_c_ =




_a_ 10 _a_ 30 _. . . am_ ( _c_ ) _−_ 10 _cm_ ( _c_ )+1 _cm_ ( _c_ )+2 _. . ._ if _m_ ( _c_ ) is even
0 _a_ 20 _a_ 4 _. . ._ 0 _am_ ( _c_ ) _−_ 10 _cm_ ( _c_ )+1 _cm_ ( _c_ )+2 _. . ._ if _m_ ( _c_ ) is odd _._



Following [26], one can define on the compact set _Kα_ (endowed with the product of the
discrete topologies on the finite sets _{_ 0 _≤_ _d ≤_ _ak}_ ) the addition _σ_ by 1 _,_



_σ_ ( _c_ ) =




0 _[m]_ [(] _[c]_ [)+1] ( _cm_ ( _c_ )+1 + 1) _cm_ ( _c_ )+2 _. . ._ if _m_ ( _c_ ) _< ∞,_
0 _[∞]_ otherwise.



The map _σ_ is called the _Ostrowski_ _α-odometer_ . The map _σ_ : _Kα_ _→_ _Kα_ is onto and
continuous, and ( _Kα, σ_ ) is minimal (for more details, see [26, 7]).


**Proposition** **2.8.** _The_ _dynamical_ _systems_ ( _Kα, σ_ ) _and_ ( _Xα, T_ ) _are_ _topologically_ _conjugate._


_Proof._ The sets _Xα_ and _Kα_ are in one-to-one correspondence via the map Ψ : _Xα_ _→_ _Kα,_
_ω_ _�→_ ( _ck_ ) _k≥_ 1, where ( _ck_ ) _k≥_ 1 is the Ostrowski _S_ -adic expansion of Proposition 2.7.

Suppose _ω_ _∈_ _Xα_ and Ψ( _ω_ ) = _c_ does not have a tail in common with _a_ 10 _a_ 30 _. . ._ or
0 _a_ 20 _a_ 4 _. . . ._ Put _m_ = max _D_ ( _c_ ) and let _υ_ [(] _[k]_ [)] be as in Proposition 2.7. Then _cm_ +1 _< am_ +1 and



_T_ ( _ω_ ) = _T_




- _T_ _[c]_ [1] _τ_ 0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][m][τ][ a]_ _m_ _[m]_ _−_ 1




- _υ_ [(] _[m]_ [)][��]



= _τ_ 0 _[a]_ [1] _[◦· · · ◦]_ _[τ][ a]_ _m_ _[m]_ _−_ 1



= _τ_ 0 _[a]_ [1]

= _τ_ _[a]_ [1]



_m_




- _Tυ_ [(] _[m]_ [)][�]



0 _[a]_ [1] _[◦· · · ◦]_ _[τ][ a]_ _m_ _[m]_ _−_ 1 _[◦]_ _[T][ c][m]_ [+1][+1] _[τ][ a]_ _m_ _[m]_ [+1]



_,_




- _υ_ [(] _[m]_ [+1)][�]



whence Ψ( _Tω_ ) = _σ_ (Ψ( _ω_ )) _._ This holds for a dense set of _ω_ _∈_ _Xα._ 

2.6. **A** **characterization** **of** **primitive** **substitutive** **Sturmian** **sequences.** Let _A_ be a
finite alphabet and denote by _A_ _[∗]_ the free monoid generated by _A_ with concatenation as
the multiplication, i.e, _A_ _[∗]_ is the set of finite words over the alphabet _A._ A _substitution_
is a morphism of the free monoid _A_ _[∗]_ taking each element of _A_ to a nonempty word. A
substitution _τ_ is _primitive_ if there exists an integer _k_ such that for all letters _a, b_ in the
alphabet _A,_ _a_ is a factor of _τ_ _[k]_ ( _b_ ). A sequence _u_ is _primitive_ _substitutive_ if there exist a
primitive substitution _τ_ over an alphabet _B_ and a letter-to-letter morphism _ϕ_ : _B_ _→A_
such that _u_ = _ϕ_ ( _v_ ), where _v_ = _τ_ ( _v_ ) _∈B_ [N] is fixed by _τ_ . We shall characterize primitive
substitutive Sturmian sequences in this section. For characterizations of Sturmian sequences
that are fixed points of substitutions, see [16, 38, 46]. Let us recall a fact about Ostrowski’s
numeration (see for instance [28]):


12 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI



**Theorem** **2.9.** _Let_



_x_ =



_∞_



_k_ =1



_ck_ +1( _qkα −_ _pk_ ) _,_



_where_ _the_ _sequence_ ( _ck_ ) _k≥_ 1 _satisfies_ _the_ _admissibility_ _conditions_ _(1)._ _Suppose_ _α_ _is_ _quadratic._
_Then_ ( _ck_ ) _k≥_ 1 _is_ _eventually_ _periodic_ _if_ _and_ _only_ _if_ _x ∈_ Q( _α_ ) _._


Let _ω_ be a _uniformly_ _recurrent_ _sequence,_ and let _h_ be a factor of _ω._ Recall that a _return_
_word_ to _h_ is a factor _ω_ [ _i, j_ ) _,_ where _h_ occurs in _ω_ starting at the _i_ th and _j_ th places and
nowhere between. Let _Ah_ be the set of return words to _h_ in _ω_ . A sequence _υ_ with the same
set of factors as _ω_ and having _h_ as a prefix can be recoded over the alphabet _Ah._ Indeed
we can naturally write the sequence _υ_ as a concatenation of return words to _h_ and this
decomposition is unique. We enumerate the elements of the set _Ah_ of return words to _h_ in
the order of their first appearance in the sequence _ω_, turning this set into a new alphabet.
We then can recode the sequence _υ_ over this new alphabet. The recoded sequence, called a
_derived_ _sequence_ of _υ,_ is denoted by _Dh_ ( _υ_ ). One can also associate a derived sequence with
a sequence _υ_ not having _h_ as a prefix as follows. Let _p_ be a prefix of a return word in _Ah_
such that the sequence _pυ_ starts with _h_ and has the same set of factors as _ω_ . We will also
call a derived sequence the sequence over _Ah_ obtained by coding the sequence _pυ_ . We will
use the following result [22, 27, 24]:


**Theorem** **2.10.** _A_ _uniformly_ _recurrent_ _sequence_ _is_ _primitive_ _substitutive_ _if_ _and_ _only_ _if_ _the_
_set_ _of_ _derived_ _sequences_ _(up_ _to_ _the_ _alphabet)_ _over_ _all_ _its_ _factors_ _is_ _finite._


Note that an expansion of the form

_ω_ = _τ_ 0 _[a]_ [1] _[−][c]_ [1] _◦_ ( _T_ _◦_ _τ_ 0) _[c]_ [1] _◦_ _τ_ 1 _[a]_ [2] _[−][c]_ [2] _◦_ ( _T_ _◦_ _τ_ 1) _[c]_ [2] _◦· · · ◦_ _τk_ _[a]_ _−_ _[k][−]_ 1 _[c][k]_ _◦_ ( _T_ _◦_ _τk−_ 1) _[c][k]_ ( _ω_ [(] _[s][k]_ [)] ) _._



can explicitly be written as a standard _S_ -adic expansion, that is, as a limit of the composition
of a finite number of substitutions following [25, 23], by introducing the morphisms _τ_ _[′]_ [for]



of a finite number of substitutions following [25, 23], by introducing the morphisms _τi_ [for]

_i ∈{_ 0 _,_ 1 _}_ defined by _τ_ _[′]_ [(] _[i]_ [) =] _[ i]_ [and] _[τ][ ′]_ [(] _[j]_ [) =] _[ ji]_ [,] [for] _[j]_ [=] _[ i]_ [.] [Indeed] [we] [have]



_i_ _[′]_ [(] _[i]_ [) =] _[ i]_ [and] _[τ][ ′]_ _i_




_[ ′]_ _i_ [(] _[j]_ [) =] _[ ji]_ [,] [for] _[j]_ [=] _[ i]_ [.] [Indeed] [we] [have]



_ω_ = _τ_ 0 _[a]_ [1] _[−][c]_ [1] _◦_ ( _τ_ 0 _[′]_ [)] _[c]_ [1] _[◦]_ _[τ][ a]_ 1 [2] _[−][c]_ [2] _◦_ ( _τ_ 1 _[′]_ [)] _[c]_ [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_ _◦_ ( _τk_ _[′]_ _−_ 1 [)] _[c][k]_ [(] _[ω]_ [(] _[s][k]_ [)][)] _[.]_



**Proposition** **2.11.** _A_ _Sturmian_ _sequence_ _ω_ _of_ _slope_ _α_ _which_ _codes_ _the_ _orbit_ _of_ _x_ _is_ _primitive_
_substitutive_ _if_ _and_ _only_ _if_ _α_ _is_ _a_ _quadratic_ _irrational_ _and_ _x ∈_ Q( _α_ ) _._


_Proof._ If _α_ is quadratic and _x ∈_ Q( _α_ ), then ( _ak_ ) _k≥_ 1 and ( _ck_ ) _k≥_ 1 are eventually periodic. The
standard _S_ -adic expansion above (using the _τi_ and _τi_ _[′]_ [)] [is] [eventually] [periodic,] [and] _[ω]_ [is] [seen]

to be primitive substitutive.

Conversely, suppose _ω_ is primitive substitutive. We will use the notation of Proposition 2.7.
The sequences _υ_ [(] _[k]_ [)] are derived sequences. More precisely, if _k_ mod 2 denotes the letter in
_{_ 0 _,_ 1 _}_ with value _k_ mod 2, then

_υ_ [(] _[k]_ [+1)] = _D_ ( _k_ mod 2) _[a]_ _k_ +1 (( _k_ mod 2) _[c][k]_ [+1] _υ_ [(] _[k]_ [)] ) _,_


where ( _k_ mod 2) _[c][k]_ [+1] _υ_ [(] _[k]_ [)] denotes the sequence made of the word ( _k_ mod 2) _[c][k]_ [+1] concatenated
with the sequence _υ_ [(] _[k]_ [)] . Indeed, ( _k_ mod 2) _[c][k]_ [+1] 1 and ( _k_ mod 2) _[c][k]_ [+1][+1] 1 are exactly the two
return words of ( _k_ mod 2) _[c][k]_ [+1] in _ω_, the second one corresponding to the interval of induction.
The derived sequence of a derived sequence is again a derived sequence (up to the alphabet).
Hence following Theorem 2.10, there are two sequences _υ_ [(] _[k]_ [)] and _υ_ [(] _[ℓ]_ [)] which are equal, hence
( _ak_ ) _k≥_ 1 and ( _ck_ ) _k≥_ 1 are eventually periodic. 

INITIAL POWERS OF STURMIAN SEQUENCES 13


3. Calculating initial powers.


The paradigm for our study is that large initial powers of _ω_ come from large initial powers
of the _ω_ [(] _[n]_ [)] _._ Before giving a more precise statement let us prove a simpler fact. Let _ω_ be a
Sturmian sequence and let _in, bn, ω_ [(] _[n]_ [)] be defined as in the previous section. Recall that a
word is primitive if it is not an integer power of a shorter word.


**Lemma** **3.1.** _If_ _ω_ _begins_ _in_ _a_ _word_ _w_ _[r]_ _where_ _r_ _>_ 1 _,_ _|w| >_ 2 _,_ _and_ _w_ _is_ _primitive_ _then_ _there_ _is_
_a_ _prefix_ _w_ [(1)] _of_ _ω_ [(1)] _such_ _that_ _w_ _is_ _a_ _cyclic_ _permutation_ _of_ _τi_ 1( _w_ [(1)] ) _._ _Furthermore,_ _|w_ [(1)] _| ≥_ 2
_and_ _w_ [(1)] _is_ _primitive._


_Proof._ If _b_ 1 = 0 then _ω_ 0 = _ω|w|_ = _i_ 1 _._ The only place that _i_ 1 occurs in the image of a letter
under _τi_ 1 is as the first letter. Thus the longest word of the form _τi_ 1( _ω_ 0 [(1)][)] _[τ][i]_ 1 [(] _[ω]_ 1 [(1)][)] _[ . . . τ][i]_ 1 [(] _[ω]_ _j_ [(1)][)]

which is a prefix of _w_ must in fact be _w,_ so that _w_ [(1)] = _ω_ [(1)] [0 _, j_ ] does the job.

In the case _b_ 1 = 1, we have _τi_ 1( _ω_ [(1)] ) = _i_ 1 _ω_, and _ω_ 0 = _ω|w|_ = ¯ _ı_ 1 _._ Since no sequence in
the image of _τi_ 1 can have ¯ _ı_ 1¯ _ı_ 1 as a factor, it must be that _ω|w|−_ 1 = _i_ 1 _._ The same argument
used in the first case produces a prefix _w_ [(1)] of _ω_ [(1)] for which _τi_ 1( _w_ [(1)] ) = _i_ 1 _w_ [0 _, |w| −_ 2] _,_ and
_i_ 1 _w_ [0 _, |w| −_ 2] is a cyclic permutation of _w._

Now _|τi_ 1( _u_ ) _| ≤_ 2 _|u|_ for any word _u,_ and _|τi_ 1( _w_ [(1)] ) _|_ = _|w| >_ 2 _,_ so we must have _|w_ [(1)] _| ≥_ 2 _,_
and if _w_ [(1)] were an integer power of some shorter word then _w_ would be also, contrary to
the hypothesis. 

We are now prepared to prove an important fact about initial powers. Let us recall that
for all _k_ _>_ 0, _sk_ = [�] _j_ _[k]_ =1 _[a][j]_ [,] [and]

_ω_ = _τ_ 0 _[a]_ [1] _[−][c]_ [1] _◦_ ( _T_ _◦_ _τ_ 0) _[c]_ [1] _◦_ _τ_ 1 _[a]_ [2] _[−][c]_ [2] _◦_ ( _T_ _◦_ _τ_ 1) _[c]_ [2] _◦· · · ◦_ _τk_ _[a]_ _−_ _[k][−]_ 1 _[c][k]_ _◦_ ( _T_ _◦_ _τk−_ 1) _[c][k]_ ( _ω_ [(] _[s][k]_ [)] )

= _T_ _[c]_ [1] _τ_ 0 _[a]_ [1] _[◦]_ _[T][ c]_ [2] _[τ][ a]_ 1 [2] _[◦]_ _[T][ c]_ [3] _[τ][ a]_ 0 [3] _[◦· · · ◦]_ _[T][ c][k][τ][ a]_ _k−_ _[k]_ 1 [(] _[ω]_ [(] _[s][k]_ [)][)] _[.]_


**Proposition** **3.2.** _Suppose_ _ω_ _begins_ _in_ _a_ _word_ _w_ _to_ _power_ _r_ _≥_ 2 _,_ _where_ _|w|_ _≥_ 2 _,_ _and_ _w_
_is_ _primitive._ _Then_ _there_ _is_ _a_ _nonnegative_ _integer_ _m_ _such_ _that_ _w_ _is_ _a_ _cyclic_ _permutation_ _of_
_τi_ 1 _◦· · · ◦_ _τim_ (01) _,_ _and_ _ω_ [(] _[m]_ [)] _begins_ _in_ 01 _or_ 10 _to_ _power_ _> ⌊r⌋−_ 1 _._ _Furthermore,_ _m_ _is_ _one_ _of_
_the_ _numbers_ _sk −_ 1 _or_ _sk −_ _ck −_ 1 _._ _If_ _r_ _≥_ 3 _then_ _m_ _is_ _one_ _of_ _the_ _numbers_ _sk −_ 1 _._


_Proof._ Let _w_ [(1)] be the prefix of _ω_ [(1)] given by Lemma 3.1. If _|w_ [(1)] _| >_ 2 and the prefix power
of _w_ [(1)] in _ω_ [(1)] is _>_ 1 then we can apply the lemma again to get a prefix _w_ [(2)] of _ω_ [(2)] _._ Continue
in this way as long as possible, at the _n_ th step obtaining a prefix _w_ [(] _[n]_ [)] of _ω_ [(] _[n]_ [)] for which
_τin_ ( _w_ [(] _[n]_ [)] ) is a cyclic permutation of _w_ [(] _[n][−]_ [1)] _,_ stopping after _m_ steps when either _|w_ [(] _[m]_ [)] _|_ = 2 or
the prefix power _r_ _[′]_ of _w_ [(] _[m]_ [)] in _ω_ [(] _[m]_ [)] is 1 _._ We shall show that _r_ _[′]_ _>_ 1 and _|w_ [(] _[m]_ [)] _|_ = 2, from which
it follows that _w_ [(] _[m]_ [)] is 01 or 10 since _w_ [(] _[m]_ [)] is primitive, and hence _w_ is a cyclic permutation
of _τi_ 1 _◦· · · ◦_ _τim_ (01) _._

Write ( _w_ [(] _[m]_ [)] ) _[∞]_ for the infinite periodic word _w_ [(] _[m]_ [)] _w_ [(] _[m]_ [)] _w_ [(] _[m]_ [)] _. . . ._ The longest common prefix
shared by ( _w_ [(] _[m]_ [)] ) _[∞]_ and _ω_ [(] _[m]_ [)] is ( _w_ [(] _[m]_ [)] ) _[r][′]_ _,_ so by Lemma 2.4 the longest common prefix of

_τi_ 1 _◦· · · ◦_ _τim_ (( _w_ [(] _[m]_ [)] ) _[∞]_ )


and

_τi_ 1 _◦· · · ◦_ _τim_ ( _ω_ [(] _[m]_ [)] )
has length

_|τi_ 1 _◦· · · ◦_ _τim_ (( _w_ [(] _[m]_ [)] ) _[r][′]_ ) _|_ + _|τi_ 1 _◦· · · ◦_ _τim_ (01) _| −_ 2 _< |τi_ 1 _◦· · · ◦_ _τim_ (( _w_ [(] _[m]_ [)] ) _[r][′]_ [+1] ) _|,_


14 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


since _w_ [(] _[m]_ [)] must contain both a 0 and a 1 _,_ by primitivity of _w_ [(] _[m]_ [)] and _|w_ [(] _[m]_ [)] _|_ _>_ 1 in view of
Lemma 3.1.

On the other hand,

_T_ _[b]_ [1] _◦_ _τi_ 1 _◦· · · ◦_ _T_ _[b][m]_ _◦_ _τim_ (( _w_ [(] _[m]_ [)] ) _[∞]_ )


and

_T_ _[b]_ [1] _◦_ _τi_ 1 _◦· · · ◦_ _T_ _[b][m]_ _◦_ _τim_ ( _ω_ [(] _[m]_ [)] )

have _w_ _[r]_ as their longest common prefix and thus


_τi_ 1 _◦· · · ◦_ _τim_ (( _w_ [(] _[m]_ [)] ) _[∞]_ )


and

_τi_ 1 _◦· · · ◦_ _τim_ ( _ω_ [(] _[m]_ [)] )

have a common prefix of length _≥_ _r|w|._ Putting these inequalities together we have

_|τi_ 1 _◦· · · ◦_ _τim_ (( _w_ [(] _[m]_ [)] ) _[r][′]_ [+1] ) _| > r|τi_ 1 _◦· · · ◦_ _τim_ ( _w_ [(] _[m]_ [)] ) _|_


from which we may deduce that _⌊r_ _[′]_ _⌋≥⌊r⌋−_ 1 and if _r_ or _r_ _[′]_ is an integer then _r_ _[′]_ _>_ _r −_ 1 _._
Thus _r_ _[′]_ _>_ 1 and hence _|w_ [(] _[m]_ [)] _|_ = 2 as claimed. This shows that _ω_ [(] _[m]_ [)] begins in 01 or 10 to
power _r_ _[′]_ _> ⌊r⌋−_ 1 _._

Let us now examine _m_ more closely. We know that _ω_ [(] _[m]_ [)] begins in 010 or 101; indeed
_w_ [(] _[m]_ [)] = 01 or 10 and _r_ _[′]_ _>_ 1. By symmetry we need only to consider the former possibility.
Case 1: _im_ +1 = 0 _._ Since _ω_ [(] _[m]_ [)] begins in 01, then _bm_ +1 = 0 and _ω_ [(] _[m]_ [+1)] must begin in 1.
If _im_ +2 = 0 then this means _bm_ +2 = 1 _,_ i.e., _m_ is one of the numbers _sk_ _−_ _ck_ _−_ 1 _,_ where
0 _< ck_ _< ak._ Otherwise _im_ +2 = 1 and _m_ is one of the _sk −_ 1 _._
Case 2: _im_ +1 = 1 _._ Then _bm_ +1 = 1 and _ω_ [(] _[m]_ [+1)] begins in 00 _,_ which means _im_ +2 = 0 _,_ and hence
_m_ is one of the _sk −_ 1 _._

From the first case we see that if _m_ is one of the numbers _sk −_ _ck −_ 1 (0 _< ck_ _< ak_ ) then
_ω_ [(] _[m]_ [)] = _τ_ 0 _◦_ _T ◦_ _τ_ 0( _ω_ [(] _[m]_ [+2)] ) and _ω_ [(] _[m]_ [+2)] begins in 1, and thus in 10 since 11 does not occur as a
factor in _ω_ [(] _[m]_ [+2)] (one has _im_ +2 = 0), which is enough to guarantee that _ω_ [(] _[m]_ [)] begins in 0100 _,_
i.e., _r_ _[′]_ = 3 _/_ 2 _._ This cannot happen if _r_ _≥_ 3 _,_ since _⌊r_ _[′]_ _⌋≥⌊r⌋−_ 1 _._ 

Now that we know where prefix powers _r_ _≥_ 2 in _ω_ come from we can compute them exactly.


**Proposition** **3.3.** _Let_ _w_ _and_ _r_ _be_ _as_ _in_ _Proposition_ _3.2_ _and_ _let_ _m,_ _ω_ [(] _[m]_ [)] _,_ _and_ _w_ [(] _[m]_ [)] _be_ _as_ _in_
_its_ _proof._ _Assume_ _that_ _r_ _is_ _the_ _largest_ _power_ _of_ _w_ _which_ _is_ _a_ _prefix_ _of_ _ω._ _Then_



P _k_ +1



_qk_ _if_ _m_ = _sk −_ 1



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



_r_ =




 **1** _ak_ +2= _ck_ +2 +



P _k_



=1 _qk−ckqk−_ 1 _if_ _m_ = _sk −_ _ck −_ 1 _with_ 0 _< ck_ _< ak_



1 +



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



_where_ **1** _ak_ +2= _ck_ +2 _is_ 1 _if_ _ak_ +2 = _ck_ +2 _and_ 0 _otherwise._



0 _[a]_ [1] _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(01)] _[with]_



_Conversely,_ _for_ _each_ _k,_ _ω_ _begins_ _in_ _a_ _cyclic_ _permutation_ _of_ _τ_ _[a]_ [1]



P _k_ +1



_prefix_ _power_ **1** _ak_ +2= _ck_ +2 +



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



_qk_ _and_ _for_ _each_ _k_ _such_ _that_ 0 _< ck_ _< ak,_ _ω_ _begins_ _in_ _a_



_cyclic permutation of the word τ_ 0 _[a]_ [1] _[◦][τ][ a]_ 1 [2] _[◦· · ·◦][τ][ a]_ _k−_ _[k][−]_ 1 _[c][k][−]_ [1] (01) _with prefix power_ 1+



P _k_



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



_._
_qk−ckqk−_ 1



Before proving the proposition let us state a lemma closely related to Lemma 2.6 to be
used in the calculation. It is proved easily by induction.


INITIAL POWERS OF STURMIAN SEQUENCES 15


**Lemma** **3.4.** _Let_ _k_ _>_ 0 _and_ _set_ _i_ = _k_ mod 2 _._ _Then_



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [¯] _[ı]_ [)] �� = _qk_ + _qk−_ 1 = 2 +



_k_



_j_ =1



_ajqj−_ 1 _,_



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] �� = _qk,_



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] �� = _qk −_



_cjqj−_ 1 _,_



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [¯] _[ı]_ [)] �� = 2 +



_k_



_j_ =1


_k_



_j_ =1



( _aj_ _−_ _cj_ ) _qj−_ 1 _._



_Proof_ _of_ _Proposition_ _3.3._ First suppose _m_ = _sk_ _−_ 1 _._ Set _i_ = _k_ mod 2. The sequence _ω_ [(] _[s][k]_ [)]



begins in _i_ **[1]** _[ak]_ [+2=] _[ck]_ [+2] [+] _[a][k]_ [+1] _[−][c][k]_ [+1] ¯ _ı._ Indeed, _ω_ [(] _[s][k]_ [)] = _T_ _[c][k]_ [+1] _◦_ _τ_ _[a][k]_ [+1]



begins in _i_ **[1]** _[ak]_ [+2=] _[ck]_ [+2] [+] _[a][k]_ [+1] _[−][c][k]_ [+1] ¯ _ı._ Indeed, _ω_ [(] _[s][k]_ [)] = _T_ _[c][k]_ [+1] _◦_ _τi_ _[k]_ [+1] _ω_ [(] _[s][k]_ [+1][)] ; if _ak_ +2 = _ck_ +2, then

_ω_ [(] _[s][k]_ [+1][)] begins in ¯ _ı_ and _ω_ [(] _[s][k]_ [)] begins in _i_ _[a][k]_ [+1] _[−][c][k]_ [+1] ¯ _ı_ ; if _ak_ +2 = _ck_ +2, _ω_ [(] _[s][k]_ [+1][)] begins in _i_ ¯ _ı_ and since
_ck_ +1 = 0, _ω_ [(] _[s][k]_ [)] begins in _i_ [1+] _[a][k]_ [+1] ¯ _ı_ . The longest common prefix of



_ω_ = _T_ _[c]_ [1] _◦_ _τ_ 0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[ω]_ [(] _[s][k]_ [)][)]



and



_T_ _[c]_ [1] _◦_ _τ_ 0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i][∞]_ [)]



has the following length from Lemma 2.4:



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ **[1]** _[ak]_ [+2=] _[ck]_ [+2] [+] _[a][k]_ [+1] _[−][c][k]_ [+1][)]



�� + �� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [¯] _[ı]_ [)]



�� _−_ 2



=


=


=


=




- **1** _ak_ +2= _ck_ +2 + _ak_ +1 _−_ _ck_ +1 _−_ 1��� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] ��



_k_


( _aj_ _−_ _cj_ ) _qj−_ 1 + ( **1** _ak_ +2= _ck_ +2 + _ak_ +1 _−_ _ck_ +1) _qk_


_j_ =1


_k_ +1


( _aj_ _−_ _cj_ ) _qj−_ 1 + _qk_ ( **1** _ak_ +2= _ck_ +2) _._


_j_ =1



+ _|T_ _[c]_ [1] _◦_ _τ_ 0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] _[|]_ [ +]



�� _τ a_ 0 1 _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [¯] _[ı]_ [)] �� _−_ 2




- **1** _ak_ +2= _ck_ +2 + _ak_ +1 _−_ _ck_ +1)��� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] ��



+



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k]_ _[◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [¯] _[ı]_ [)] �� _−_ 2



in a cyclic permutation of _τ_ 0 _[a]_ [1] _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] [to] [power]

- _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1] [+] _[ q][k]_ **[1]** _[a]_ _k_ +2 [=] _[c]_ _k_ +2 - _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c]_
�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k]_ 1 [(] _[i]_ [)] �� = **1** _ak_ +2= _ck_ +2 + _qk_



Thus _ω_ begins in a cyclic permutation of _τ_ _[a]_ [1]



_._



�� = **1** _ak_ +2= _ck_ +2 +




- _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]



_qk_



Since _τk−_ 1( _i_ ) = ¯ _ıi,_ this power is exactly the value of _r._

Next we consider the case _m_ = _sk −_ _ck −_ 1 with 0 _< ck_ _< ak._ Again, set _i_ = _k_ mod 2 _._ From

_ω_ = _τ_ 0 _[a]_ [1] _[−][c]_ [1] _◦_ ( _T_ _◦_ _τ_ 0) _[c]_ [1] _◦_ _τ_ 1 _[a]_ [2] _[−][c]_ [2] _◦_ ( _T_ _◦_ _τ_ 1) _[c]_ [2] _◦· · · ◦_ _τk_ _[a]_ _−_ _[k][−]_ 1 _[c][k]_ _◦_ ( _T_ _◦_ _τk−_ 1) _[c][k]_ ( _ω_ [(] _[s][k]_ [)] ) _,_


it is easy to see that _ω_ [(] _[s][k][−][c][k]_ [)] begins in _i_ ¯ _ı_ . Indeed, since _ck_ = 0, then _ck_ +1 = _ak_ +1, and _ω_ [(] _[s][k]_ [)]

begins in _i_, which gives _ω_ [(] _[s][k][−][c][k]_ [)] = ( _T_ _◦_ _τk−_ 1) _[c][k]_ ( _ω_ [(] _[s][k]_ [)] ) begins in _i_, and then in _i_ ¯ _ı_, since _ii_ does


16 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


not occur in _ω_ [(] _[s][k][−][c][k]_ [)] . We thus deduce that the longest common prefix of



_ω_ = _T_ _[c]_ [1] _◦_ _τ_ _[a]_ [1]




_[ a]_ _k−_ _[k][−]_ 1 _[c][k]_ ( _ω_ [(] _[s][k][−][c][k]_ [)] )



0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][k][−]_ [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



and



_T_ _[c]_ [1] _◦_ _τ_ _[a]_ [1]



0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][k][−]_ [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



_T_ _[c]_ [1] _◦_ _τ_ 0 _[a]_ [1] _[◦· · · ◦]_ _[T][ c][k][−]_ [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_ ( _i_ _[∞]_ )

has length



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k][−]_ [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



��



_k−_ _[k]_ 1 _[k]_ ( _i_ )



+



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



_k−_ _[k]_ 1 _[k]_ ( _i_ ¯ _ı_ )



�� _−_ 2



=


=


=


=



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k][−]_ [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1][(¯] _[ı][a][k][−][c][k][i]_ [)]



_k−_ 1



_j_ =1


_k_



_j_ =1



( _aj_ _−_ _cj_ ) _qj−_ 1 +



�� + �� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1][(¯] _[ı]_ [)]



��



+



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



_k−_ _[k]_ 1 _[k]_ ( _i_ )



�� _−_ 2



�� _T c_ 1 _◦_ _τ a_ 0 1 _[◦· · · ◦]_ _[T][ c][k][−]_ [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1][(] _[i]_ [¯] _[ı]_ [)]



�� + ( _ak −_ _ck_ ) �� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1][(¯] _[ı]_ [)]



��



+



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



_k−_ _[k]_ 1 _[k]_ ( _i_ )



�� _−_ 2



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



( _aj_ _−_ _cj_ ) _qj−_ 1 + ( _ak −_ _ck_ ) _qk−_ 1 +



_k−_ _[k]_ 1 _[k]_ ( _i_ )



��



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



_k−_ _[k]_ 1 _[k]_ ( _i_ )



�� _._



We also have
�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



�� _τ a_ 0 1 _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_ ( _i_ )�� = _qk −_ _ckqk−_ 1

and thus _ω_ begins in a cyclic permutation of _τ_ _[a]_ [1] _[◦]_ _[τ][ a]_ [2] _[◦· · · ◦]_ _[τ][ a][k][−]_ [1] _[◦]_ _[τ]_



_k−_ _[k]_ 1 _[k]_ ( _i_ )



0 _[a]_ [1] _[◦]_ _[τ][ a]_ 1 [2] _[◦· · · ◦]_ _[τ][ a]_ _k−_ _[k][−]_ 2 [1] _[◦]_ _[τ][ a]_ _k−_ _[k][−]_ 1 _[c][k]_



_k−_ _[k]_ 1 _[k]_ ( _i_ ) to power



1 +




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk −_ _ckqk−_ 1



_._



As in the first case, this is exactly the value of _r._

To prove the “conversely” part of the proposition, simply note that the formulas for the
lengths above do not depend on _r_ or _m_ at all. 

**Corollary** **3.5.**







ice( _ω_ ) = lim sup

_k→∞_



max



�� _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_



_,_ 1 +




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk −_ _ckqk−_ 1



_._



P _k_ +1



P _k_



_Proof._ Set _x_ ( _k_ ) = **1** _ak_ +2= _ck_ +2 +



_Proof._ Set _x_ ( _k_ ) = **1** _ak_ +2= _ck_ +2 + _j_ =1 _qk_ and _y_ ( _k_ ) = 1 + _j_ =1 _qk−ckqk−_ 1 _._ One has from

Proposition 3.3,



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



and _y_ ( _k_ ) = 1 +
_qk_



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



ice( _ω_ ) = max(lim sup

_k→∞_



_x_ ( _k_ ) _,_ lim sup
_k→∞,_ 0 _<ck<ak_



_y_ ( _k_ )) _._



Observe that

_•_ If _ck_ = _ak_ then _y_ ( _k_ ) = _x_ ( _k −_ 2) _._ Thus, if _ck_ +2 = _ak_ +2 then _x_ ( _k_ ) = _y_ ( _k_ + 2) _._

_•_ If _ck_ = 0 and _ck_ +1 = _ak_ +1 then _y_ ( _k_ ) _< y_ ( _k_ + 1) = _x_ ( _k −_ 1) _._

_•_ If _ck_ = 0 and _ck_ +1 _< ak_ +1 then _y_ ( _k_ ) _≤_ _x_ ( _k_ ) _._

The conclusion follows from these observations. 

INITIAL POWERS OF STURMIAN SEQUENCES 17


4. ice for some special Sturmian sequences.


4.1. **Notation.** In all that follows,



_x_ ( _k_ ) = **1** _ak_ +2= _ck_ +2 +




- _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_



_,_



_x_ _[′]_ ( _k_ ) =




- _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_



_,_



_y_ ( _k_ ) = 1 +




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk −_ _ckqk−_ 1



_._



One has



ice( _ω_ ) = lim sup

_k→∞_



max( _x_ ( _k_ ) _, y_ ( _k_ )) = lim sup

_k→∞_



max( _x_ _[′]_ ( _k_ ) _, y_ ( _k_ )) _._



4.2. **Characteristic** **sequence.** Recall that the characteristic sequence _ω_ of slope _α_ is the
sequence obtained by setting all of the _cj_ equal to 0 _._ We prove now Theorem 1.2 that we
recall below.


**Theorem** **1.2** _Let_ _ω_ _be_ _the_ _characteristic_ _Sturmian_ _sequence_ _of_ _slope_ _α._ _Then_


ind _[∗]_ ( _α_ ) = 1 + ice( _ω_ ) _._


_Proof._ We can easily compute ice( _ω_ ) for such sequences from Corollary 3.5:







ice( _ω_ ) = lim sup

_k→∞_


= lim sup

_k→∞_


= lim sup

_k→∞_



max




- _k_ +1
_j_ =1 _[a][j][q][j][−]_ [1]

_qk_

_qk_ +1 + _qk −_ 2

_qk_



�� _k_ +1
_j_ =1 _[a][j][q][j][−]_ [1]

_qk_



_,_ 1 +




- _k_
_j_ =1 _[a][j][q][j][−]_ [1]

_qk_



= lim sup 1 + _[q][k]_ [+1]

_k→∞_ _qk_

= 1 + lim sup[ _ak_



= lim sup



_k→∞_




[ _ak_ +1; _ak, . . ., a_ 1]



_k→∞_

= ind _[∗]_ ( _α_ ) _−_ 1 _._


                         

This quantity is finite if and only if the _ak_ are bounded. One has ice( _ω_ ) _≤_ 3 if and only
if all but finitely many of the _ak_ are equal to 1 _,_ in which case _α ∈_ Q( _θ_ ) and ice( _ω_ ) = 1 + _θ._

We can recover the shift invariance of ice off the orbit of _ω_ as follows. Let _ω_ ( _−α_ ) be the
Sturmian sequence of slope _α_ coding the orbit of _−α_ under under _Rα,_ and let _ω_ (1 _−_ _α_ ) be
the Sturmian sequence of slope _α_ coding the orbit of 1 _−_ _α_ under _R_ [˜] _α._ These sequences are
the two shift preimages of the characteristic sequence _ω_, i.e.,


_ω_ ( _−α_ ) = 0 _ω_ and _ω_ (1 _−_ _α_ ) = 1 _ω._


18 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


Since _σ_ (0 _a_ 20 _a_ 4 _. . ._ ) = _σ_ ( _a_ 10 _a_ 30 _. . ._ ) = 0000 _· · ·_ = Ψ( _ω_ ) _,_ it follows from Proposition 2.8 that


Ψ( _ω_ ( _−α_ )) = 0 _a_ 20 _a_ 4 _. . ._ and Ψ( _ω_ (1 _−_ _α_ )) = _a_ 10 _a_ 30 _. . . ._

Corollary 3.5 shows that for _c_ _∈_ _Kα,_ ice(Ψ _[−]_ [1] ( _c_ )) depends only on the tail of _c,_ which is
by definition the same as that of _σ_ ( _c_ ) unless _c ∈{a_ 10 _a_ 30 _. . .,_ 0 _a_ 20 _a_ 4 _. . . }._ Thus ice = ice _◦T_
on _Xα \ {ω_ ( _−α_ ) _, ω_ (1 _−_ _α_ ) _}._

By Corollary 3.5, one checks that for _ω_ ( _−α_ ), _x_ _[′]_ (2 _k_ ) _≥_ _x_ _[′]_ (2 _k_ + 1) and _y_ (2 _k_ ) _≥_ _y_ (2 _k_ + 1)
for all _k_, and



P2 _k_ +1



P2 _k_



lim sup _k→∞_ max( _x_ _[′]_ (2 _k_ ) _, y_ (2 _k_ )) = = lim sup _k→∞_ max(



_j_ =1 _,odd_ _[a][j]_ _[q][j][−]_ [1]



_,_ 1 +
_q_ 2 _k_



= lim sup _k→∞_ max( _j_ =1 _,oddq_ 2 _k_ _,_ 1 + _j_ =1 _q,odd_ 2 _k−_ 2 ) =

= lim sup _k→∞_ max( _[q]_ [2] _q_ _[k]_ [+1] _[,]_ [ 1 +] _q_ _[q]_ [2] _[k][−]_ [1] [)] _[,]_



_j_ =1 _,odd_ _[a][j]_ _[q][j][−]_ [1]




[2] _[k]_ [+1] _[q]_ [2] _[k][−]_ [1]

_q_ 2 _k_ _[,]_ [ 1 +] _q_ 2 _k−_ 2




[2] _[k][−]_ [1]

_q_ 2 _k−_ 2 [)] _[,]_



hence


and similarly



ice( _ω_ ( _−α_ )) = lim sup

_k→∞_



max( _a_ 2 _k_ +1 + _[q]_ [2] _[k][−]_ [1]

_q_ 2 _k_



max( _a_ 2 _k_ +1 + _[q]_ [2] _[k][−]_ [1]



_,_ 1 + _a_ 2 _k−_ 1 + _[q]_ [2] _[k][−]_ [3]

_q_ 2 _k−_ 2



_,_ 1 + _a_ 2 _k−_ 1 + _[q]_ [2] _[k][−]_ [3]



_,_ 1 + _a_ 2 _k_ + _[q]_ [2] _[k][−]_ [2]

_q_ 2 _k−_ 1



_,_ 1 + _a_ 2 _k_ + _[q]_ [2] _[k][−]_ [2]



) _,_


) _._



ice( _ω_ (1 _−_ _α_ )) = lim sup

_k→∞_



max( _a_ 2 _k_ +2 + _[q]_ [2] _[k]_

_q_ 2 _k_ +1



This implies ice( _ω_ ( _−α_ )) _≤_ ice( _ω_ ) and ice( _ω_ (1 _−_ _α_ )) _≤_ ice( _ω_ ) _._ One may have equality as in
the Fibonacci case ( _α_ = _θ_ = [1; 1 _,_ 1 _, . . ._ ]), as well as a strict inequality as, for instance, for
_α_ = [0; 3 _,_ 1 _,_ 3 _,_ 1 _, . . ._ ].


4.3. **The** **“keep** **one”** **sequence.** The aim of this section is to prove that there exists a
Sturmian sequence of slope _α_ with very little repetition at the beginning, even if _α_ has
unbounded partial quotients (and thus _Xα_ has arbitrarily large powers in its language).


**Proposition** **4.1.** _For_ _every_ _irrational_ _slope_ _α_ _there_ _exists_ _a_ _Sturmian_ _sequence_ _ω_ _∈_ _Xα_
_such_ _that_ _ice_ ( _ω_ ) _≤_ 1 + _θ._


_Proof._ This is a special case of (3) of Proposition 2.1, but we find it interesting to specifically
give the _S_ -adic expansion of such a point _ω._ Set _ck_ = _ak −_ 1 for all _k_ and let _ω_ _∈_ _Xα_ be the
corresponding Sturmian sequence. We claim that ice( _ω_ ) _≤_ _θ_ + 1 _._ By Corollary 3.5,







ice( _ω_ ) = lim sup

_k→∞_


= lim sup

_k→∞_



max


max



�� _k_ +1
_j_ =1 _[q][j][−]_ [1]

_qk_



_,_ 1 +




- _k_
_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2





1 +




- _k_
_j_ =1 _[q][j][−]_ [1]

_qk_



_,_ 1 +








- _k_
_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2



= 1 + lim sup

_k→∞_




- _k_
_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2



_._



Our next lemma completes the proof. 

**Lemma** **4.2.** _The_ _continued_ _fraction_ _convergents_ _qj_ _satisfy_




- _k_
_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2



_< θ._


INITIAL POWERS OF STURMIAN SEQUENCES 19



_Proof._ Our proof is far from elegant and requires consideration of several cases. Let _fn_ be
the Fibonacci sequence _f_ 0 = 0 _, f_ 1 = 1 and _fn_ +1 = _fn_ + _fn−_ 1 _._ Also, set _a_ _[′]_ 1 [=] _[a]_ [1] [+ 1] [and]



the Fibonacci sequence _f_ 0 = 0 _, f_ 1 = 1 and _fn_ +1 = _fn_ + _fn−_ 1 _._ Also, set _a_ 1 [=] _[a]_ [1] [+ 1] [and]

_a_ _[′]_ [=] _[ a][n]_ [for] _[n][ ≥]_ [2] _[.]_




_[′]_ _n_ [=] _[ a][n]_ [for] _[n][ ≥]_ [2] _[.]_



If all of the _a_ _[′]_




_[′]_ _j_ _[,]_ _[j]_ [= 1] _[, . . ., k][ −]_ [1] _[,]_ [are] [equal] [to] [1] [then] _[q][j]_ [=] _[ f][j]_ [+1] [for] [0] _[ ≤]_ _[j]_ _[≤]_ _[k]_ [and]




- _k_
_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2



= _[f][k]_ [+2] _[ −]_ [1]

_fk_ +1



_< θ,_



since _fk_ +2 _/fk_ +1 is one of the continued fraction convergents for _θ._



Otherwise we let _ℓ_ _∈{_ 1 _,_ 2 _, . . ., k −_ 2 _}_ be the greatest index for which _a_ _[′]_



Otherwise we let _ℓ_ _∈{_ 1 _,_ 2 _, . . ., k −_ 2 _}_ be the greatest index for which _aℓ_ [=] [1] _[,]_ [or] [we] [set]

_ℓ_ = 1 if _a_ _[′]_ [=] _[ · · ·]_ [ =] _[ a][′]_ [= 1] [(and] [thus] _[a][′]_ _[>]_ [ 1).] [We] [have]




_[′]_ 1 [=] _[ · · ·]_ [ =] _[ a]_ _k_ _[′]_ _−_ 2 [= 1] [(and] [thus] _[a][′]_



_k−_ 1 _[>]_ [ 1).] [We] [have]



_qr_ = _fr−ℓ_ +1 _qℓ_ + _fr−ℓqℓ−_ 1 for _ℓ_ _≤_ _r_ _≤_ _k −_ 2 _,_


and from the recursive definitions,



P _k_

_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2



=


=


=


_≤_



_k−_ 1 _[−]_ [1)] _[q][k][−]_ [2]



( _fk−ℓ_ +2 _−_ 1) _qℓ_ + ( _fk−ℓ_ +1 _−_ 1) _qℓ−_ 1 + ( _a_ _[′]_



+ ( _ak−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[−]_ [(] _[a]_ _ℓ_ _[−]_ [1) + (] _[a]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]

( _fk−ℓ_ +1 + ( _a_ _[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+ (] _[a]_ _k_ _[′]_ _−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]



_ℓ_ + ( _fk−ℓ_ +1 _−_ 1) _qℓ−_ 1 + ( _ak−_ 1 _[−]_ [1)] _[q][k][−]_ [2] [+] [P] _j_ =1 _[q][j][−]_ [1]

_fk−ℓ_ +1 _qℓ_ + _fk−ℓqℓ−_ 1 + ( _a_ _[′]_ _k−_ 1 _[−]_ [1)] _[q][k][−]_ [2]




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+ (] _[a][′]_




_[′]_ _k−_ 1 _[−]_ [1)] _[q][k][−]_ [2] [+] [P] _j_ _[ℓ]_



_k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1][ + (] _[a][′]_



( _fk−ℓ_ +2 _−_ 1 + ( _a_ _[′]_




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1][ +] [P] _j_ _[ℓ][−]_ =1 [1]



1 + ( _ak−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1][ + (] _[a]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1][ +] [P] _j_ =1 _[q][j][−]_ [1]

( _fk−ℓ_ +1 + ( _a_ _[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+ (] _[a]_ _k_ _[′]_ _−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]

_a_ _[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[ −]_ _[a]_ _ℓ_ _[′]_ [+ (] _[a][′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1][ +] [P] _[ℓ]_ _j_ _[−]_ =1 [2] _[q][j][−]_ [1]

( _fk−ℓ_ +1 + ( _a_ _[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+ (] _[a]_ _k_ _[′]_ _−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+ (] _[a]_ _k_ _[′]_



_k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]



( _fk−ℓ_ +2 + ( _a_ _[′]_




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[ −]_ _[a][′]_




_[′]_ _ℓ_ [+ (] _[a][′]_




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1][ +] [P] _[ℓ]_ _j_ _[−]_ =1 [2]




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+ (] _[a][′]_



_k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2][)] _[q][ℓ][−]_ [1]



( _fk−ℓ_ +2 + ( _a_ _[′]_




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1][)] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[−]_ [(] _[a][′]_ _ℓ_




_[′]_ _ℓ_ _[−]_ [1) + (] _[a][′]_



_,_



since _q_ 0 + _· · ·_ + _qℓ−_ 3 _< qℓ−_ 1 _._ We shall use the fact that _[a]_ [+] _[b]_




_[a]_ [+] _[b]_ _[a]_

_c_ + _d_ [is between] _c_




_[a]_ _[b]_

_c_ [and] _d_



since _q_ 0 + _· · ·_ + _qℓ−_ 3 _< qℓ−_ 1 _._ We shall use the fact that _c_ + _d_ [is between] _c_ [and] _d_ [for any positive]

real numbers _a, b, c, d._




_[′]_ _k−_ 1 _[>]_ [ 1] [then,] [since] _[f][n]_ _f_ [+1] _n_ + [+] _m_ _[m]_



If _a_ _[′]_




_[n]_ [+1] [for] [any] [positive] [integers] _[m, n,]_

_fn_ + _m_ _[< θ]_



_fk−ℓ_ +2 + ( _a_ _[′]_ _k_



_fk−ℓ_ +2 + ( _a_ _[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1]

_fk−ℓ_ +1 + ( _a_ _[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1]




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [1]



_< θ_



and




_[′]_ _ℓ_ _[−]_ [1) + (] _[a][′]_



_fk−ℓ_ +1 _−_ ( _a_ _[′]_




_−_ ( _a_ _[′]_ _ℓ_ _[−]_ [1) + (] _[a]_ _k_ _[′]_ _−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2]

_fk−ℓ_ + ( _a_ _[′]_ _[−]_ [1)] _[f][k][−][ℓ][−]_ [2]




_[′]_ _k−_ 1 _[−]_ [1)] _[f][k][−][ℓ][−]_ [2]



_< θ,_



and the desired inequality follows.



We are left to consider the possibility that _a_ _[′]_




_[′]_ _k−_ 1 [=] [1] [and] _[a][′]_



We are left to consider the possibility that _ak−_ 1 [=] [1] [and] _[a]_ _ℓ_ _[>]_ [1] _[.]_ [The] [inequality] [above]

simplifies to

     - _k_
_j_ =1 _[q][j][−]_ [1] _≤_ _[f][k][−][ℓ]_ [+2] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[ −]_ [(] _[a]_ _ℓ_ _[′]_ _[−]_ [1))] _[q][ℓ][−]_ [1] _._
_qk−_ 1 + _qk−_ 2 _fk−ℓ_ +1 _qℓ_ + _fk−ℓqℓ−_ 1



_≤_ _[f][k][−][ℓ]_ [+2] _[q][ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[ −]_ [(] _[a][′]_



_._




_[ℓ]_ [+ (] _[f][k][−][ℓ]_ [+1] _[ −]_ [(] _[a][′]_ _ℓ_ _[−]_ [1))] _[q][ℓ][−]_ [1]

_fk−ℓ_ +1 _qℓ_ + _fk−ℓqℓ−_ 1




_[−][ℓ]_ [+1] _<_ _θ,_ and the desired inequality

_fk−ℓ_



If _k −_ _ℓ_ is even then _[f][k][−][ℓ]_ [+2] _[θ]_ [and]

_fk−ℓ_ +1 _[<]_



_fk−ℓ_ +1 _−_ ( _a_ _[′]_




_−_ ( _aℓ_ _[−]_ [1)]

_≤_ _[f][k][−][ℓ]_ [+1] _[−]_ [1]
_fk−ℓ_ _fk−ℓ_



follows. In case _k−ℓ_ is odd, we have _k−ℓ_ _≥_ 3 and _[f][k][−][ℓ]_ [+1]




_[′]_ _ℓ_ _[−]_ [1)] _[q][ℓ][−]_ [1] _[>]_




_[k][−][ℓ]_ [+1] _< θ._ Since ( _a_ _[′]_

_fk−ℓ_



_a_ _[′]_



_aℓ_ _[−]_ [1]

_a_ _[′]_ [+1]



_ℓ_

_[′]_ _ℓ_ [+1] _[q][ℓ]_ _[≥]_ [1] 3



follows. In case _k−ℓ_ is odd, we have _k−ℓ_ _≥_ 3 and _[k]_ _f_ _[−]_ _k−_ _[ℓ]_ [+1] _ℓ_ _< θ._ Since ( _aℓ_ _[−]_ [1)] _[q][ℓ][−]_ [1] _[>]_ _aℓ_ _[′]_ _ℓ_ [+1] _[q][ℓ]_ _[≥]_ 3 _[q][ℓ][,]_

we have

     - _kj_ =1 _[q][j][−]_ [1] _[−]_ [1] 3 [)] _[q][ℓ]_ [+] _[ f][k][−][ℓ]_ [+1] _[q][ℓ][−]_ [1]

_≤_ [(] _[f][k][−][ℓ]_ [+2]

_qk−_ 1 + _qk−_ 2 _fk−ℓ_ +1 _qℓ_ + _fk−ℓqℓ−_ 1



_≤_ [(] _[f][k][−][ℓ]_ [+2] _[−]_ [1] 3




_[ℓ]_ [+2] _[−]_ 3 [)] _[q][ℓ]_ [+] _[ f][k][−][ℓ]_ [+1] _[q][ℓ][−]_ [1]

_fk−ℓ_ +1 _qℓ_ + _fk−ℓqℓ−_ 1



and the observation that



_fn−_ 3 [1] [for] _[n][ ≥]_ [5] [completes] [the] [proof.] 
_fn−_ 1 _[< θ]_


20 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


**Remarks.** By Proposition 3.3, _all_ prefix powers _r_ _≥_ 2 in the “keep one” Sturmian sequence
of slope _α_ are of the form



1 +




- _k_
_j_ =1 _[q][j][−]_ [1]

_qk_



or 1 +




- _k_
_j_ =1 _[q][j][−]_ [1]
_qk−_ 1 + _qk−_ 2



_._



We have _qk_ _≥_ _qk−_ 1 + _qk−_ 2 for _k_ _≥_ 2 and thus, by Lemma 4.2, the Sturmian sequence obtained
this way begins in no 1 + _θ_ power at all. It is easy to see from the proof of Lemma 4.2 that

P _k_

lim sup _k→∞_ 1 + _qk−j_ =11+ _[q]_ _q_ _[j]_ _k_ _[−]_ _−_ [1] 2 _[≤]_ [1 +] _[ θ]_ [with] [equality] [if] [and] [only] [if] [(] _[a][k]_ [)] _[k][≥]_ [1] [has] [arbitrarily] [long]

strings of consecutive ones. Thus, ice(“keep one”) _≤_ 1+ _θ._ One can show that equality holds
in this last expression if and only if every sequence of slope _α_ has ice _≥_ 1 + _θ._



P _k_



lim sup _k→∞_ 1 +



4.4. **The** **Fibonacci** **case.** We prove some characteristic properties of the Fibonacci Sturmian shift _X_ 1 _[X][θ][−]_ [1][,] [which] [we] [henceforth] [denote] [by] _[X][θ]_ [.] [Let] [us] [recall] [that] [according] [to]

_θ_ [=]
the results of Section 4.2, the function ice is shift invariant on _Xθ,_ and ice( _ω_ ) = 1 + _θ_ if _ω_
belongs to the Z-orbit of the characteristic sequence. The first statement of the following
proposition also occurs in [9].


**Proposition** **4.3.** _Every_ _ω_ _in_ _the_ _Fibonacci_ _shift_ _Xθ_ _begins_ _in_ _arbitrarily_ _large_ _cubes_ _except_
_those_ _ω_ _in_ _the_ _shift_ _orbit_ _of_ _the_ _characteristic_ _sequence._ _Furthermore,_ _suppose_ _ω_ _∈_ _Xθ_ _is_
_not_ _in_ _the_ _shift_ _orbit_ _of_ _the_ _characteristic_ _sequence._ _Then_ ice( _ω_ ) = 2 + _θ_ _if_ _and_ _only_ _if_ _the_
_Ostrowski_ _expansion_ ( _ck_ ) _k≥_ 1 _of_ _ω_ _contains_ _arbitrarily_ _long_ _strings_ _of_ _consecutive_ 0 _s._


_Proof._ Here we have _a_ 1 = 0 and _aj_ = 1 for all _j_ _≥_ 2 _._ Observe that for _ω_ _∈_ _Xθ,_



ice( _ω_ ) = lim sup

_k→∞_



_y_ ( _k_ ) _._



Indeed, this is an immediate consequence of the following:

_•_ if _ak_ +1 = _ck_ +1 = 1, then _ck_ = 0, and _y_ ( _k_ ) = _x_ _[′]_ ( _k_ ) + 1;

_•_ if _ck_ +1 = _ck_ = 0, then _y_ ( _k_ ) = _x_ _[′]_ ( _k_ );

_•_ if _ck_ +1 = 0 and _ck_ = 1, then _ck−_ 1 = 0, and _y_ ( _k_ ) = 1 + _x_ _[′]_ ( _k −_ 2).
Let _ω_ be a Sturmian sequence of slope _θ,_ with Ostrowski expansion ( _ck_ ) _k≥_ 1 _,_ not belonging
to the shift orbit of the characteristic sequence. That is, ( _ck_ ) _k≥_ 1 ends with neither 0101010 _· · ·_
nor 00000 _· · ·_ .

The pattern 001 must appear infinitely often in the sequence ( _ck_ ) _k≥_ 1. Consider an integer
_k_ for which ( _ck−_ 2 _, ck−_ 1 _, ck_ ) = (0 _,_ 0 _,_ 1) _._ We have



_y_ ( _k_ ) = 1 +



_qk−_ 2 + _qk−_ 3 + [�] _j_ _[k]_ =2 _[−]_ [3][(1] _[ −]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk−_ 2



_._



One easily proves by induction that for any positive integer _ℓ,_



_ℓ_



_j_ =2



(1 _−_ _cj_ ) _qj−_ 1 _≥_ _qℓ−_ 1 _−_ 1 _,_



with equality if and only if _cℓ−i_ _≡_ _ℓ_ _−_ _i_ + 1 mod 2 _,_ for _j_ = 0 _,_ 1 _, . . ., ℓ_ _−_ 1 _._ Thus, if _k_ is large
enough that ( _cj_ ) _[k]_ _j_ =1 _[−]_ [3] [contains] [two] [consecutive] [0s,] [the] [prefix] [of] _[ω]_ [of] [length] _[q][k][−]_ [2] [has] [prefix]

power



_y_ ( _k_ ) _≥_ 2 + _[q][k][−]_ [3][ +] _[ q][k][−]_ [4]

_qk−_ 2



= 3 _._


INITIAL POWERS OF STURMIAN SEQUENCES 21


Consider now an arbitrary index _k._ If _ck_ = 0 then



_y_ ( _k_ ) = 1 +


_≤_ 1 +




- _k−_ 1
_j_ =2 [(1] _[ −]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_

- _k−_ 1
_j_ =2 _[q][j][−]_ [1]

_qk_



= 1 + _[q][k]_ [+1] _[ −]_ [2]

_qk_
_<_ 1 + _θ,_



and if _ck_ = 1 then



_y_ ( _k_ ) = 2 +


= 2 +




- _k−_ 2
_j_ =2 [(1] _[ −]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk−_ 2

_qk−_ 1 _−_ [�] _[k]_ _j_ =2 _[−]_ [2] _[c][j][q][j][−]_ [1]

_qk−_ 2



_._



Since _q_ _[q]_ _k_ _[k]_ _−_ _[−]_ 2 [1] _[→]_ _[θ]_ [ as] _[ k]_ _[→∞][,]_ [ we see that ice(] _[ω]_ [) = 2+] _[θ]_ [ if and only if (] _[c][k]_ [)] _[k][≥]_ [1] [contains arbitrarily]

long strings of consecutive 0s and infinitely many 1s. 

5. Smallest prefix powers.


Now we turn our attention to minimizing ice over _Xα_ and proving Theorem 1.1, which we
recall below.


**Theorem** **1.1** _Let_ _α_ = [0; _a_ 1 _, a_ 2 _, a_ 3 _, . . ._ ] _be_ _an_ _irrational_ _number_ _and_ _Xα_ _be_ _the_ _set_ _of_ _all_
_Sturmian_ _sequences_ _of_ _slope_ _α._ _Then_ _there_ _is_ _a_ _Sturmian_ _sequence_ _ω_ _∈_ _Xα_ _with_ ice( _ω_ ) = 2
_if_ _and_ _only_ _if_ _for_ _each_ _pair_ _of_ _positive_ _integers_ ( _s, t_ ) _with_ _s >_ 1 _there_ _are_ _only_ _finitely_ _many_
_k_ _for_ _which_ ( _ak, ak_ +1) = ( _s, t_ ) _or_ ( _ak, ak_ +1 _, ak_ +2) = (1 _,_ 1 _, t_ ) _._


We deduce from this theorem that if min(ice( _Xα_ )) = 2 then _α_ has unbounded partial
quotients and only finitely many strings of more than than two consecutive 1s in its sequence
of partial quotients ( _ak_ ) _k≥_ 1. The set of _α_ with this property has measure zero, since every
finite sequence of positive integers appears infinitely many times in the sequence of partial
quotients of almost every real number (see for instance [11]). In particular, no Sturmian shift
with a quadratic slope can contain a sequence of ice equal to 2, and by Proposition 2.11,
there are no substitutive Sturmian sequences _ω_ with ice( _ω_ ) = 2 _._


5.1. **Some** **first** **restrictions.** Given the partial quotients _ak_ of _α_ we must choose the _ck_
(satisfying the admissibility condition (1)) so as to minimize the lim sup in Corollary 3.5. A
couple of observations will help narrow the playing field:

_•_ If _ak_ _−_ _ck_ _>_ 2 for infinitely many _k_ then ice( _ω_ ) _≥_ 3 _._ Indeed if _ak_ _−_ _ck_ _≥_ 3, then
_x_ _[′]_ ( _k −_ 1) _≥_ [(] _[a][k][−][c][k]_ [)] _[q][k][−]_ [1] _≥_ 3 _._

_qk−_ 1

_•_ Given a sequence ( _ck_ ) we can define a new sequence _c_ _[′]_ _k_ [by] [setting]



_c_ _[′]_ _k_ [=]




_ck_ if _ak_ = _ck_ or _ak_ +1 = _ck_ +1
_ak −_ 1 otherwise.


22 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI



The sequence _c_ _[′]_



The sequence _ck_ [also] [satisfies] [the] [admissibility] [condition] [(1)] [and] [determines] [a] [Stur-]

mian sequence of slope _α,_ and the only quantities in the formula of Corollary 3.5
which are increased by substituting the _c_ _[′]_ [for] [the] _[c][k]_ [are] [the] [ones] [of] [the] [form]



P _k_



=1 _[j]_ _[j]_ _[j][−]_ [1] where _k_ is an index for which _c_ _[′]_

_qk−ckqk−_ 1



_k_ [for] [the] _[c][k]_ [are] [the] [ones] [of] [the] [form]



_y_ ( _k_ ) = 1 +



_y_ ( _k_ ) = 1 + _j_ =1 _qk−ckqk−_ 1 where _k_ is an index for which _ck_ [=] _[c][k][,]_ [in] [which] [case]

_c_ _[′]_ [=] _[ a][k][ −]_ [1] _[ > c][k]_ [and]



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]




_[′]_ _k_ [=] _[ a][k][ −]_ [1] _[ > c][k]_ [and]



= 1 +


_<_ 1 +



1 +




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][′]_



=1 [(] _[a][j]_ _[−]_ _[c]_ _j_ [)] _[q][j][−]_ [1]

_qk −_ _c_ _[′]_ _k_ _[q][k][−]_ [1]



_k_ _[q][k][−]_ [1]




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][′]_ _j_ [)] _[q][j][−]_ [1]

_qk−_ 1 + _qk−_ 2




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][′]_ _j_ [)] _[q][j][−]_ [1]

_qk−_ 1



_≤_




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]



_qk−_ 1

so that ice of the new sequence is no greater than that of the given sequence.

Consequently, in our quest to minimize ice over _Xα_ we need only consider sequences where
for each _k_




_•_ _ck_ _∈{_ 0 _, ak −_ 1 _, ak}_,

_•_ if _ck_ = 0 or if _ck_ +1 = _ak_ +1, then _ak_ = 1.



5.2. **Special** **slopes.** We describe those slopes _α_ for which _Xα_ has a sequence with ice
equal to 2 _._ First we rule out some of the noncontenders. As before, _α_ = [0; _a_ 1 +1 _, a_ 2 _, a_ 3 _, . . ._ ] _,_



P _k_ +1




_[j]_ _[j]_ _[j][−]_ [1] _,_ _x_ _[′]_ ( _k_ ) =

_qk_



P _k_



P _k_ +1



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



and _y_ ( _k_ ) = 1 +
_qk_



_x_ ( _k_ ) = **1** _ak_ +2= _ck_ +2 +



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



_j_ =1 [(] _[a][j]_ _[−][c][j]_ [)] _[q][j][−]_ [1]



_._
_qk−ckqk−_ 1



**Proposition** **5.1.** _If_ ( _s, t_ ) _is_ _a_ _pair_ _of_ _integers_ _with_ _s_ _>_ 1 _such_ _that_ ( _ak, ak_ +1) = ( _s, t_ ) _for_
_infinitely_ _many_ _k_ _then_ _every_ _ω_ _∈_ _Xα_ _has_ ice( _ω_ ) _≥_ 2 + 2( _s_ +1)(1 _t_ +1)+1 _[.]_


_Proof._ From the results of the previous section, we can restrict ourselves to sequences ( _ck_ ) _k≥_ 1
which satisfy: for all _k,_ if _ck_ = 0 then _ak_ = 1 _._ Fix now an index _k_ for which _ak_ _>_ 1 (and
hence _ck_ _≥_ 1). There are three cases to consider:

**C1:** _ck_ +2 = _ak_ +2 _._ Then _ck_ +1 = 0 _._ We have



_y_ ( _k_ + 2) = 1 +




- _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_



_≥_ 1 + _ak_ +1 + _[a][k][−]_ [1] _[q][k][−]_ [2]

_qk_

1
_≥_ 1 + _ak_ +1 +
2 _ak_ + 1 _[.]_



**C2:** _ck_ +2 _≤_ _ak_ +2 _−_ 2 _._ We have


_x_ ( _k_ + 1) _≥_ _ak_ +2 _−_ _ck_ +2 +




- _kj_ =1+1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_ +1



_≥_ _ak_ +2 _−_ _ck_ +2 + _[a][k][q][k][−]_ [1]

_qk_ +1

1
_≥_ _ak_ +2 _−_ _ck_ +2 +
2 _ak_ +1 + 1 _[.]_


INITIAL POWERS OF STURMIAN SEQUENCES 23


**C3:** _ck_ +2 = _ak_ +2 _−_ 1 _._ Using the fact that _ck_ +1 _<_ _ak_ +1 _,_ which follows here from the

hypothesis that _ak_ _>_ 1 _,_ we have



_y_ ( _k_ + 2) = 1 +


_≥_ 1 +



_qk_ +1 + [�] _j_ _[k]_ =1 [+1][(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_ +1 + _qk_



_qk_ +1 + _qk_ + [�] _j_ _[k]_



_≥_ 2 + _[a][k][−]_ [1] _[q][k][−]_ [2]

_qk_ +1 + _qk_




[�] _j_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_ +1 + _qk_



1
_≥_ 2 +
2( _ak_ + 1)( _ak_ +1 + 1) + 1 _[.]_


In every case, one of _x_ ( _k_ +1) _, y_ ( _k_ +1) and _y_ ( _k_ +2) is at least 2+ 1
2( _ak_ +1)( _ak_ +1+1)+1 _[.]_ [ The result]
follows from this fact and Proposition 3.3. 

**Proposition** **5.2.** _If_ _t_ _is_ _an_ _integer_ _such_ _that_ ( _ak, ak_ +1 _, ak_ +2) = (1 _,_ 1 _, t_ ) _for_ _infinitely_ _many_
_k_ _then_ _every_ _ω_ _∈_ _Xα_ _has_ ice( _ω_ ) _≥_ 2 + 8 _t_ 1+1 _[.]_


_Proof._ Fix an index _k_ for which _ak_ = _ak_ +1 = 1 _,_ and set _t_ = _ak_ +2 _._ We can save ourselves
some labor by noting that in our proof of Proposition 5.1 the assumption _ak_ _>_ 1 was used
only in the third of the three cases, to deduce that _ck_ +1 _<_ _ak_ +1; in the first two cases
the same estimates are valid and we see that one of _x_ ( _k_ + 1) and _y_ ( _k_ + 2) is at least
2 + 1 _/_ 9 _≥_ 2 + 1 _/_ (8 _ak_ +2 + 1) = 2 + 1 _/_ (8 _t_ + 1) _._
In the case that _ck_ +1 = _ak_ +1 we must have _ck_ +2 _< ak_ +2; if we replace _k_ with _k_ +1 in our proof
of Proposition 5.1, we find that one of _x_ ( _k_ +2) and _y_ ( _k_ +3) is at least 2+1 _/_ (4( _ak_ +2 +1)+1) _≥_
2 + 1 _/_ (8 _ak_ +2 + 1) = 2 + 1 _/_ (8 _t_ + 1) _._ 

5.3. **Proof** **of** **Theorem** **1.1.** Finally, we can prove the main theorem.


_Proof_ _of_ _Theorem_ _1.1._ One direction follows from the preceding propositions. Let us prove
the converse. Let _α_ be as in the statement of the theorem,that is, for each pair of positive
integers ( _s, t_ ) with _s >_ 1 there are only finitely many indices _k_ for which


(3) ( _ak, ak_ +1) = ( _s, t_ ) or ( _ak, ak_ +1 _, ak_ +2) = (1 _,_ 1 _, t_ ) _._


We shall define the sequence ( _ck_ ) _k≥_ 1 and check that the Sturmian sequence it represents
has ice equal to 2 _._ Since ice does not depend on the first values of _ck_, we will define the _ck_ for
_k_ large enough such that the pattern 111 no longer appears in _ak, ak_ +1 _, . . . ._ We just require
that the first values of ( _ck_ ) _k≥_ 1 satisfy the admissibility condition (1). Here it is:



_ck_ =













_ak −_ 1 if _ak_ _>_ 1 _,_ _ak−_ 1 _>_ 1 _,_
_ak −_ 1 if _ak_ _>_ 1 _,_ _ak−_ 1 = _ak−_ 2 = 1 _,_
_ak_ if _ak_ _>_ 1 _,_ _ak−_ 1 = 1 _,_ _ak−_ 2 _>_ 1 _,_
0 if _ak_ = 1 and _ak−_ 1 _>_ 1
_ak_ if _ak_ = 1 and _ak−_ 1 = 1 _._












We verify the admissibility condition: If _ck_ = _ak_ then either _ak_ _>_ 1 _,_ _ak−_ 1 = 1 and _ak−_ 2 _>_ 1
or _ak_ = 1 _,_ _ak−_ 1 = 1 and thus _ak−_ 2 _>_ 1; in both cases we have _ck−_ 1 = 0 _._


24 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


Note that _ak −_ _ck_ _∈{_ 0 _,_ 1 _}_ for all _k_ _≥_ 1 _,_ hence _x_ _[′]_ ( _k_ ) _≤_ _y_ ( _k_ ) for every _k_ _≥_ 1. Assume that
ice( _ω_ ) _>_ 2. Then there exists _ε >_ 0 such that _y_ ( _k_ ) _≥_ 2 + _ε_ holds for infinitely many integers
_k_ ; among those _k_, one of the following four possibilities holds for infinitely many of them:

**A** : _ak_ _>_ 1 and _ck_ = _ak −_ 1;

**B** : _ak_ _>_ 1 and _ck_ = _ak_ ;
**C** : _ak_ = _ak−_ 1 = 1;
**D** : _ak_ = 1 and _ak−_ 1 _>_ 1 _._


Case **A** : Suppose _ak_ _>_ 1 and _ck_ = _ak −_ 1 _._ Then either _ak−_ 1 _>_ 1 or _ak−_ 1 = _ak−_ 2 = 1. We thus
get



2 + _ε ≤_ _y_ ( _k_ ) _≤_ 1 +




- _kj_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk−_ 1 + _qk−_ 2



_,_



therefore


Since


we have



_k−_ 3

    
_qj−_ 1 _≤_ _qk−_ 1 + _qk−_ 2 + _qk−_ 3 +


_j_ =1



(1 + _ε_ )( _qk−_ 1 + _qk−_ 2) _≤_



_k_



_j_ =1



_qj−_ 1 _._



_k−_ 3



_j_ =1



_qj−_ 1 _≤_



_k−_ 3



_j_ =1



_ajqj−_ 1 _≤_ _qk−_ 3 + _qk−_ 4 _,_



_ε_ ( _qk−_ 1 + _qk−_ 2) _≤_ 2 _qk−_ 3 + _qk−_ 4 _,_

hence

_ε_ ( _ak−_ 1 _qk−_ 2 + _ak−_ 2 _qk−_ 3) _≤_ 3 _qk−_ 3 _≤_ 3 _qk−_ 2 _._
In particular, _ε_ ( _ak−_ 1 _qk−_ 2) _≤_ 3 _qk−_ 2 and _ε_ ( _ak−_ 2 _qk−_ 3) _≤_ 3 _qk−_ 3 hold for infinitely many _k,_
therefore there exists a pair of integers ( _s, t_ ) such that ( _ak−_ 2 _, ak−_ 1) = ( _s, t_ ) for infinitely
many _k._ It follows from our assumption (3) on _α_ that _s_ = 1 _._ There are two cases to consider:


_•_ _s_ = _t_ = 1 _,_ and thus for infinitely many _k,_


(4) _ak_ _>_ 1 _,_ _ak−_ 1 = _ak−_ 2 = 1 _,_ _ck_ = _ak −_ 1 _,_ _ck−_ 1 = _ak−_ 1 _,_


_ak−_ 3 _>_ 1 _,_ _ck−_ 2 = 0 _,_ _ck−_ 3 _≥_ _ak−_ 3 _−_ 1 _,_

and

_qk−_ 1 + _qk−_ 3 + _qk−_ 4 + [�] _j_ _[k]_ =1 _[−]_ [4][(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]
2 + _ε ≤_ _y_ ( _k_ ) _≤_ 1 +

_qk−_ 1 + _qk−_ 2



= 1 +



_qk−_ 1 + _qk−_ 2 + [�] _j_ _[k]_ =1 _[−]_ [4][(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk−_ 1 + _qk−_ 2



_,_



and thus

_ε_ ( _qk−_ 1 + _qk−_ 2) _≤_ 2 _qk−_ 4 _._

As


_qk−_ 1 + _qk−_ 2 = _qk−_ 2 + _qk−_ 3 + _qk−_ 3 + _qk−_ 4 = 3 _qk−_ 3 + 2 _qk−_ 4 _≥_ (3 _ak−_ 3 + 2) _qk−_ 4 _,_


we see that

_ε_ (3 _ak−_ 3 + 2) _qk−_ 4 _≤_ 2 _qk−_ 4 _._


INITIAL POWERS OF STURMIAN SEQUENCES 25


Since this inequality holds for infinitely many _k,_ there exists an integer _s_ _[′]_ _>_ 1 such
that _ak−_ 3 = _s_ _[′]_, and _ak−_ 2 = _t_ = 1 (by (4)) for infinitely many _k,_ a contradiction with
(3).

_•_ _s_ = 1 and _t >_ 1 _._ We thus have _ak_ _>_ 1, _ak−_ 1 = _t >_ 1, _ak−_ 2 = 1, and _ck_ = _ak −_ 1. One
can assume _ak−_ 3 _>_ 1, by assumption (3) on _α_ (the pattern 11 _t_ appears only finitely
many times). Hence _ck−_ 1 = _ak−_ 1 and _ck−_ 2 = 0 _._ We thus obtain by arguing as in case
_s_ = _t_ = 1,

_ε_ (( _t_ + 2) _ak−_ 3 + ( _t_ + 1)) _qk−_ 4 _≤_ 2 _qk−_ 4 _._
Since this inequality holds for infinitely many _k_, there exists an integer _t_ _[′]_ such that
_ak−_ 3 = _t_ _[′]_ _,_ _ak−_ 2 = 1 and _ak−_ 1 = _t_ for infinitely many _k,_ a contradiction with (3).


Case **B** : Suppose _ak_ _>_ 1 _,_ _ck_ = _ak_ . Then _ak−_ 1 = 1, _ak−_ 2 _>_ 1 and _ck−_ 1 = 0. We have



_qk−_ 2 + [�] _j_ _[k]_ =1 _[−]_ [2]
2 + _ε ≤_ _y_ ( _k_ ) = 1 +



_j_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]



= 2 +




- _kj_ =1 _−_ 2 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk−_ 2



_,_



_qk−_ 2



hence


and



_εqk−_ 2 _≤_ _qk−_ 3 +



_k−_ 3


( _aj_ _−_ _cj_ ) _qj−_ 1 _≤_ 3 _qk−_ 3 _,_


_j_ =1



_εak−_ 2 _qk−_ 3 _≤_ 3 _qk−_ 3 _._
Since this inequality holds for infinitely many _k_, there exists an integer _s_ _>_ 1 such that
_ak−_ 1 = 1 and _ak−_ 2 = _s_ for infinitely many _k,_ a contradiction with (3).
Case **C** : Suppose _ak_ = _ak−_ 1 = 1 _._ Then, by hypothesis, _ak−_ 2 _>_ 1 _,_ _ck_ = 1 and _ck−_ 1 = 0 _._ We
have



_qk−_ 2 + _qk−_ 3 + [�] _j_ _[k]_ =1 _[−]_ [3]
2 + _ε ≤_ _y_ ( _k_ ) = 1 +



_,_




[�] _j_ =1 [(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk−_ 2



that is,

_εqk−_ 2 _≤_ 3 _qk−_ 3 _,_
and

_εak−_ 2 _qk−_ 3 _≤_ 3 _qk−_ 3 _._
Since this inequality holds for infinitely many _k,_ there once again exists an integer _s_ _>_ 1
such that for _ak−_ 1 = 1 and _ak−_ 2 = _s_ for infinitely many _k,_ contrary to hypothesis (3).
Case **D** : Suppose _ak_ = 1 and _ak−_ 1 _>_ 1 _._ Then _ck_ = 0 _._ One has



_qk−_ 1 + _qk−_ 2 + [�] _j_ _[k]_ =1 _[−]_ [2][(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]
2 + _ε ≤_ _y_ ( _k_ ) _≤_ 1 +

_qk_



= 1 +



_qk_ + [�] _j_ _[k]_ =1 _[−]_ [2][(] _[a][j]_ _[−]_ _[c][j]_ [)] _[q][j][−]_ [1]

_qk_



_,_



hence

_εqk_ _≤_ _qk−_ 2 + _qk−_ 3 _,_
and

_ε_ ( _ak−_ 1 + 1) _qk−_ 2 _≤_ _ε_ ( _qk−_ 1 + _qk−_ 2) _≤_ 2 _qk−_ 2 _._
These inequalities hold for infinitely many _k._ It follows that for some _s >_ 1 we have _ak_ = 1
and _ak−_ 1 = _s_ for infinitely many _k,_ a contradiction with (3). 

**Acknowledgements.** We would like to thank Boris Adamczewski, Jean-Paul Allouche,
Fabien Durand and Alain R´emondi`ere for many stimulating discussions.


26 V. BERTHE, [´] C. HOLTON, AND L.Q. ZAMBONI


References


[1] B. ADAMCZEWSKI, R´ep´etitions dans les codages de rotations, _Adv._ _Appl._ _Math._ **34** (2005), 1–29.

[2] B. ADAMCZEWSKI, Y. BUGEAUD, Transcendental continued fractions, preprint 2005.

[3] J.-P. ALLOUCHE, J. P. DAVISON, M. QUEFFELEC, [´] L. Q. ZAMBONI, Transcendence of Sturmian

or morphic continued fractions, _J._ _Number_ _Theory_ **91** (2001), 39–66.

[4] P. ARNOUX, A.M. FISCHER, The scenery flow for geometric structures on the torus: the linear setting,

_Chin._ _Ann._ _of_ _Math._ **22B** (2001), 1–44.

[5] P. ARNOUX, G. RAUZY, Repr´esentation g´eom´etrique de suites de complexit´e 2 _n_ +1, _Bull. Soc. Math._

_France_ **119** (1991), 199–215.

[6] P. ARNOUX, S. FERENCZI, P. HUBERT, Trajectories of rotations, _Acta._ _Arith._ **87** (1999), 209–217.

[7] G. BARAT, P. LIARDET, Dynamical systems originated in the Ostrowski alpha-expansion, _Publ. Math._

_Debrecen_, to appear.

[8] J. BERSTEL, Recent results in Sturmian words, in _Developments in Language Theory,_ (Eds. J. Dassow,

A. Salomaa), World Scientific, Singapore (1996), 13–24.

[9] J. BERSTEL, On the index of Sturmian words, _Jewels_ _are_ _Forever,_ Springer, Berlin (1999), 287–294.

[10] V. BERTHE, [´] Autour du syst`eme de num´eration d’Ostrowski, _Bull._ _Belg._ _Math._ _Soc._ _Simon_ _Stevin_ **8**

(2001), 209–239.

[11] P. BILLINGSLEY, _Ergodic_ _theory_ _and_ _information_, John Wiley & Sons Inc., New York, 1965.

[12] W.-T. CAO, Z.-Y. WEN, Some properties of the factors of Sturmian sequences, _Theoret._ _Comput._ _Sci._

**304** (2003), 365–385.

[13] J. CASSAIGNE, Special factors of sequences with linear subword complexity, _Developments in Language_

_Theory_ _II_ _(DLT’95),_ _Magdeburg_ _(Allemagne)_, World Scientific (1996), 25–34.

[14] J. CASSAIGNE, Limit values of the recurrence quotient in Sturmian sequences, _Theoret._ _Comput._

_Science_ **218** (1999), 3–12.

[15] E. M. COVEN, G. A. HEDLUND, Sequences with minimal block growth, _Math._ _Systems_ _Theory_ **7**

(1973), 138–153.

[16] D. CRISP, W. MORAN, A. POLLINGTON, P. SHIUE, Substitution invariant cutting sequences, _J._

_Th´eorie_ _des_ _Nombres_ _de_ _Bordeaux_ **5** (1993), 123–137.

[17] D. DAMANIK, D. LENZ, Uniform spectral properties of one-dimensional quasicrystals, I. Absence of

eigenvalues, _Comm._ _Math._ _Phys._ **207** (1999), 687–696.

[18] D. DAMANIK, D. LENZ, The index of Sturmian sequences, _Europ. J. Combinatorics_ **23** (2002), 23–29.

[19] D. DAMANIK, R. KILLIP, D. LENZ, Uniform spectral properties of one-dimensional quasicrystals, III.

_α_ -continuity, _Comm._ _Math._ _Phys._ **212** (2000), 191–204.

[20] I. R. DESCOMBES, Sur la r´epartition des sommets d’une ligne polygonale r´eguli`ere non ferm´ee, _Ann._

_Sci._ _Ecole_ _[´]_ _Norm._ _Sup._ **75** (1956), 284–355.

[21] Y. DUPAIN, V. T. SOS, On the one-sided boundedness of the discrepancy-function of the sequence [´] _nα_,

_Acta_ _Arith._ **27** (1980), 363–374.

[22] F. DURAND, A characterization of substitutive sequences using return words, _Discrete_ _Math._ **179**

(1998), 89–101.

[23] F. DURAND, Linearly recurrent subshifts have a finite number of non-periodic subshift factors, _Ergodic_

_Theory_ _Dynam._ _Systems_ **20** (2000), 1061–1078.

[24] F. DURAND, Combinatorial and Dynamical study of substitutions around the Theorem of Cobham,

Dynamics and Randomness, _Nonlinear_ _Phenomena_ _and_ _Complex_ _Systems,_ _Kluwer_ _Acad._ _Pub_ (2002),
53–94.

[25] S. FERENCZI, Rank and symbolic complexity, _Ergodic_ _Theory_ _Dynam._ _Systems_ **16** (1996), 663–682.

[26] P.J. GRABNER, P. LIARDET, R. TICHY, Odometers and systems of numeration, _Acta_ _Arith._ **70**

(1995), 103–123.

[27] C. HOLTON, L. Q. ZAMBONI, Descendants of primitive substitutions, _Theory_ _Comput._ _Systems_ **32**

(1999), 133–157.

[28] S. ITO, H. NAKADA, Approximations of real numbers by the sequence _nα_ and their metrical theory,

_Acta_ _Math._ _Hung._ **52** (1988), 91–100.


INITIAL POWERS OF STURMIAN SEQUENCES 27


[29] J. JUSTIN, G. PIRILLO, Fractional powers in Sturmian words, _Theoret._ _Comput._ _Science_ **223** (2001),

363–376.

[30] J. LESCA, Sur la r´epartition modulo 1 des suites _nα_, _S´eminaire Delange-Pisot-Poitou_ (1966-67), Th´eorie

des Nombres, Fasc. 1, Exp. 15, 7 pp.

[31] J. LESCA, Sur la r´epartition modulo 1 de la suite _nα_, _Acta_ _Arith._ **20** (1972), 345–352.

[32] M. LOTHAIRE, _Algebraic_ _combinatorics_ _on_ _words_, Cambridge University Press 2002.

[33] F. MIGNOSI, Infinite words with linear subword complexity, _Theoret._ _Comput._ _Science_ **65** (1989),

221–242.

[34] F. MIGNOSI, G. PIRILLO, Repetitions in the Fibonacci infinite word, _RAIRO_ _Inform._ _Theor._ _Appl._

**26** (1992), 199–204.

[35] F. MIGNOSI, A. RESTIVO, S. SALEMI, Periodicity and the golden ratio, _Theoret._ _Comput._ _Sci._

**204** (1988), 153–167.

[36] M. MORSE, G. A. HEDLUND, Symbolic dynamics II: Sturmian trajectories, _Amer. J. Math._ **62** (1940),

1–42.

[37] A. OSTROWSKI, Bemerkungen zur Theorie der Diophantischen Approximationen, I, II, _Abh._ _Math._

_Sem._ _Hamburg_ _I_ (1922), 77–98 and 250–251.

[38] B. PARVAIX, Substitution invariant Sturmian bisequences, _J._ _Th´eorie_ _des_ _Nombres_ _de_ _Bordeaux_ **11**

(1999), 201–210.

[39] N. PYTHEAS FOGG, Substitutions in Dynamics, Arithmetics and Combinatorics, (Eds. V. Berth´e, C.

Mauduit, A. Siegel), _Lecture_ _Note_ _in_ _Mathematics_ **1794**, Springer Verlag (2002).

[40] R. RISLEY, L.Q. ZAMBONI, A generalization of Sturmian sequences; combinatorial structure and

transcendence, _Acta_ _Arith._ **95** (2000), 167–184.

[41] V. T. SOS, [´] On the distribution mod 1 of the sequence _nα_, _Ann._ _Univ._ _Sci._ _Budapest,_ _E¨otv¨os_ _Sect._

_Math._ **1** (1958), 127–134.

[42] M. STEWART, Irregularities of uniform distribution, _Acta Math. Acad. Sci. Hung._ **37** (1981), 185–221.

[43] D. VANDETH, Sturmian words and words with a critical exponent, _Theoret._ _Comput._ _Science_ **242**

(2000), 283–300.

[44] L. VUILLON, A characterization of Sturmian words by return words, _European_ _J._ _Combin._ **22** (2001),

263–275.

[45] Z.-X. WEN, Z.-Y. WEN, Some properties of the singular words of the Fibonacci word, _Europ. J. Combin._

**15** (1994), 1–12.

[46] S.-i. YASUTOMI, Sturmian sequences which are invariant under some substitutions, _Number_ _theory_

_and_ _its_ _applications_, (Eds. K. Gyory, S. Kanemitsu), Kluwer (1999), 347–373.


LIRMM, 161 rue Ada, F-34392 Montpellier cedex 5, France

_E-mail_ _address_ : `berthe@lirmm.fr`


Department of Mathematics, University of Texas, Austin TX 78712-0257, US

_E-mail_ _address_ : `cholton@math.utexas.edu`


Department of Mathematics, University of North Texas, Denton, TX 76203-5116, US

_E-mail_ _address_ : `luca@unt.edu`


