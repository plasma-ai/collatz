Canadian Journal of Mathematics **48** (1996), 1154–1169.


**THE** 3 _x_ + 1 **CONJUGACY** **MAP**


Daniel J. Bernstein, Jeffrey C. Lagarias


19960215


Abstract. The 3 _x_ +1 map _T_ and the shift map _S_ are defined by _T_ ( _x_ ) = (3 _x_ +1) _/_ 2
for _x_ odd, _T_ ( _x_ ) = _x/_ 2 for _x_ even, while _S_ ( _x_ ) = ( _x −_ 1) _/_ 2 for _x_ odd, _S_ ( _x_ ) = _x/_ 2 for
_x_ even. The 3 _x_ + 1 conjugacy map Φ on the 2-adic integers **Z** 2 conjugates _S_ to _T_,
i.e., Φ _◦_ _S ◦_ Φ _[−]_ [1] = _T_ . The map Φ mod 2 _[n]_ induces a permutation Φ _n_ on **Z** _/_ 2 _[n]_ **Z** . We
study the cycle structure of Φ _n_ . In particular we show that it has order 2 _[n][−]_ [4] for
_n ≥_ 6. We also count 1-cycles of Φ _n_ for _n_ up to 1000; the results suggest that Φ has
exactly two odd fixed points. The results generalize to the _ax_ + _b_ map, where _ab_ is
odd.


1. Introduction


The 3 _x_ + 1 problem concerns iteration of the 3 _x_ + 1 function



(1.1) _T_ ( _x_ ) =




- (3 _x_ + 1) _/_ 2 if _x ≡_ 1 (mod 2)


_x/_ 2 if _x ≡_ 0 (mod 2)



on the integers **Z** . The well-known 3 _x_ + 1 Conjecture asserts that, for each positive integer _n_, some iterate _T_ _[k]_ ( _n_ ) equals 1, i.e., all orbits on the positive integers
eventually reach the cycle _{_ 1 _,_ 2 _}_ .

The 3 _x_ + 1 function (1.1) is defined on the larger domain **Z** 2 of 2-adic integers.
It is a measure-preserving map on **Z** 2 with respect to the 2-adic measure, and it
is strongly mixing, so it is ergodic; see [8]. More is true. Let _S_ : **Z** 2 _→_ **Z** 2 be the
2 **-adic** **shift** **map** defined by



(1.2) _S_ ( _x_ ) =




- ( _x −_ 1) _/_ 2 if _x ≡_ 1 (mod 2)


_x/_ 2 if _x ≡_ 0 (mod 2);



i.e., _S_ ( [�] _[∞]_




_[∞]_

_i_ =0 _[b][i]_ [2] _[i]_ [)] [=] [�] _i_ _[∞]_



i.e., _S_ ( [�] _i_ =0 _[b][i]_ [2] _[i]_ [)] [=] [�] _i_ =0 _[b][i]_ [+1][2] _[i]_ [,] [if] [each] _[b][i]_ [is] [0] [or] [1.] Then _T_ is topologically

conjugate to _S_ : there is a homeomorphism Φ : **Z** 2 _→_ **Z** 2 with


(1.3) Φ _◦_ _S ◦_ Φ _[−]_ [1] = _T._


In fact _T_ is metrically conjugate to _S_ : one map Φ satisfying (1.3) preserves the
2-adic measure. Thus _T_ is Bernoulli.
The map Φ is determined by (1.3) up to multiplication on the right by an automorphism of the shift _S_ . It is known that the automorphism group of _S_ is


1991 _Mathematics_ _Subject_ _Classification_ . Primary 11B75.


Typeset by _AMS_ -TEX
1


2 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


isomorphic to **Z** _/_ 2 **Z**, with nontrivial element _V_ ( _x_ ) = _−_ 1 _−_ _x_ . (See [6, Theorem 6.9]
and the introduction to [3].) We obtain a unique function Φ by adding to (1.3) the
side condition Φ(0) = 0. We call Φ the 3 _x_ + 1 **conjugacy** **map** . This function has
been constructed several times, apparently first in [8], where Φ _[−]_ [1] is denoted _Q∞_,
and also in [1], [2].

An important property of Φ is that it is solenoidal. Here we say that a function
_f_ on **Z** 2 is **solenoidal** if, for every _n_, it induces a function mod 2 _[n]_, i.e.,


_x ≡_ _y_ (mod 2 _[n]_ ) = _⇒_ _f_ ( _x_ ) _≡_ _f_ ( _y_ ) (mod 2 _[n]_ ) _._


This solenoidal property, together with Φ(0) = 0, implies that


(1.4) Φ( _x_ ) _≡_ _x_ (mod 2) _._


For completeness, we give a self-contained proof that Φ is unique. Let Φ and Φ _[′]_

be two invertible functions satisfying (1.3) and (1.4). Write _Q_ and _Q_ _[′]_ for their
inverses. Then _S ◦_ _Q_ = _Q ◦_ _T_ and _S ◦_ _Q_ _[′]_ = _Q_ _[′]_ _◦_ _T_, and (1.4) gives _Q ≡_ _Q_ _[′]_ (mod 2).
If _Q ≡_ _Q_ _[′]_ (mod 2 _[k]_ ) then _Q_ _◦_ _T_ = _Q_ _[′]_ _◦_ _T_ (mod 2 _[k]_ ), so _S ◦_ _Q ≡_ _S ◦_ _Q_ _[′]_ (mod 2 _[k]_ ). Now
_S_ _◦_ _Q_ and _S_ _◦_ _Q_ _[′]_ agree in the bottom _k_ bits, and _Q_ and _Q_ _[′]_ agree in the bottom
bit, so _Q_ and _Q_ _[′]_ agree in the bottom _k_ + 1 bits. Hence _Q_ _≡_ _Q_ _[′]_ (mod 2 _[k]_ [+1] ). By
induction _Q ≡_ _Q_ _[′]_ (mod 2 _[k]_ ) for every _k_, so _Q_ = _Q_ _[′]_, so Φ = Φ _[′]_ .

There is an explicit formula for Φ _[−]_ [1] ([8]). Let _T_ _[m]_ denote the _m_ th iterate of _T_ .
Then



(1.5) Φ _[−]_ [1] ( _x_ ) =



_∞_
�( _T_ _[i]_ ( _x_ ) mod 2)2 _[i]_ _._


_i_ =0



This implies (1.3) and (1.4), and also shows that Φ _[−]_ [1] is solenoidal.

There is also an explicit formula for Φ ([2]). For _x ∈_ **Z** 2, expand _x_ as



_x_ =






_l_



2 _[d][l]_ _,_



in which _{dl}_ is a finite or infinite sequence with 0 _≤_ _d_ 1 _< d_ 2 _< · · ·_ . Then



(1.6) Φ( _x_ ) = _−_






_l_



3 _[−][l]_ 2 _[d][l]_ _._



This also implies (1.3) and (1.4), and shows that Φ is solenoidal.

Various properties of the 3 _x_ + 1 map under iteration can be formulated in terms
of properties of Φ. The 3 _x_ + 1 Conjecture is reformulated as follows ([2], [8]). Here
**Z** [+] denotes the positive integers.


3 _x_ + 1 **Conjecture.** **Z** [+] _⊆_ Φ( [1] 3 **[Z]** [)] _[.]_


Furthermore, it is known that Φ( **Q** _∩_ **Z** 2) _⊆_ **Q** _∩_ **Z** 2. (This is easily proven from
(1.6); see [2].) The following conjecture is proposed in [8].


THE 3 _x_ + 1 CONJUGACY MAP 3


**Periodicity** **Conjecture.** Φ( **Q** _∩_ **Z** 2) = **Q** _∩_ **Z** 2 _._



This would imply that the 3 _x_ + 1 function _T_ has no divergent trajectories on
**Z** . Recall that a trajectory - _T_ _[k]_ ( _n_ ) : _k_ _≥_ 1� is **divergent** if it contains an infinite



**Z** . Recall that a trajectory - _T_ _[k]_ ( _n_ ) : _k_ _≥_ 1� is **divergent** if it contains an infinite

number of distinct elements, so that �� _T k_ ( _n_ )�� _→∞_ as _k_ _→∞_ . In fact, if




- _T_ _[k]_ ( _n_ ) : _k_ _≥_ 1



�� _T k_ ( _n_ )�� _→∞_ as _k_ _→∞_ . In fact, if



_T_ 3 _,k_ ( _x_ ) =




- (3 _x_ + _k_ ) _/_ 2 if _x ≡_ 1 (mod 2),


_x/_ 2 if _x ≡_ 0 (mod 2),



then the Periodicity Conjecture is equivalent to the assertion that, for all _k_ _≡_
_±_ 1 (mod 6), the 3 _x_ + _k_ function has no divergent trajectories on **Z** . (This follows
from [9, Corollary 2.1b].)

This paper studies the 3 _x_ + 1 conjugacy map Φ for its own sake. The function
Φ is a solenoidal bijection; it induces permutations Φ _n_ of **Z** _/_ 2 _[n]_ **Z** . Our object is to
determine properties of the cycle structure of the permutations Φ _n_ . In effect, our
results give information about the iterates Φ _[k]_ of Φ. We prove in particular that Φ _n_
contains three “long” cycles of length 2 _[n][−]_ [4], for all _n ≥_ 6.

We remark that the results we prove are not related to the 3 _x_ + 1 Conjecture
in any immediate way; indeed for the iterates _T_ _[k]_ the conjugacy (1.3) gives Φ _◦_
_S_ _[k]_ _◦_ Φ _[−]_ [1] = _T_ _[k]_, a relation which does not involve Φ _[k]_ for any _k_ _≥_ 2. We do note
that the Periodicity Conjecture is equivalent, for _any_ _k_ _≥_ 1, to the assertion that
Φ _[k]_ ( **Q** _∩_ **Z** 2) = **Q** _∩_ **Z** 2. Consequently information about Φ _[k]_ may conceivably prove
useful in resolving the Periodicity Conjecture.

The contents of the paper are as follows. In _§_ 2 we give a table of the cycle lengths
of Φ _n_ for _n_ _≤_ 20. This table motivated our results. We also give data on 1-cycles
of Φ _n_ for _n ≤_ 1000. We conjecture that Φ has exactly two odd fixed points. In _§_ 3
we formulate results on the progressive stabilization of the “long” cycles of Φ _n_ . In
_§_ 4 we generalize these results to the conjugacy map for the _ax_ + _b_ function



_Ta,b_ ( _x_ ) =




- ( _ax_ + _b_ ) _/_ 2 if _x ≡_ 1 (mod 2)


_x/_ 2 if _x ≡_ 0 (mod 2),



where _ab_ is odd. We prove all these results in _§_ 5. The proofs are based on Theorem
5.1, which keeps track of the highest-order significant bit in the orbit of _x_ mod 2 _[n]_ [+2] .
In _§_ 6 we reconsider “short” cycles of Φ _n_, and present a heuristic argument that
relates their asymptotics to the number of global periodic points. This heuristic is
consistent with the data on 1-cycles presented in _§_ 2.

There are two appendices on solenoidal maps. Appendix A shows the equivalence
of “solenoidal bijection,” “solenoidal homeomorphism,” and “2-adic isometry.” Appendix B shows that a wide class of functions _U_ generalizing the 3 _x_ + 1 map _T_ are
conjugate to the 2-adic shift _S_ by a solenoidal conjugacy map Φ _U_ .

Finally, we note that, for odd _k_, the map _Q_ ( _x_ ) = _kx_ conjugates the 3 _x_ + 1
function to the 3 _x_ + _k_ function; i.e., _Q ◦_ _T_ _◦_ _Q_ _[−]_ [1] = _T_ 3 _,k_ . Thus the cycle structure
of the permutations mod 2 _[n]_ of all the conjugacy maps Φ3 _,k_ are identical. Other
properties of the 3 _x_ + 1 conjugacy map appear in [2], [10], [11]. In particular, Φ
and Φ _[−]_ [1] are nowhere differentiable on **Z** 2; see [10], [2].

We thank Mike Boyle and Doug Lind for supplying references concerning the
automorphism group of the one-sided shift, and the referee for helpful comments.


4 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


2. Empirical Data and Two Conjectures


By (1.4), Φ _n_ takes odd numbers to odd numbers. Let Φ [ˆ] _n_ : ( **Z** _/_ 2 _[n]_ **Z** ) _[∗]_ _→_
( **Z** _/_ 2 _[n]_ **Z** ) _[∗]_ denote its restriction. The properties of Φ _n_ are completely determined
by Φ [ˆ] _n_ . Indeed, Φ(2 _[j]_ _x_ ) = 2 _[j]_ Φ( _x_ ) by (1.6), so the action of Φ [ˆ] _n−j_ describes the
action of Φ _n_ on odd numbers times 2 _[j]_ .

Each Φ [ˆ] _n_ consists of cycles of various lengths, all of which are powers of 2. (See
_§_ 3 for a proof.) The exact form of Φ [ˆ] _n_ for _n ≤_ 6 appears in Table 2.1.


_n_ ˆΦ _n_ order(Φ [ˆ] _n_ )


2 identity 1
3 _{_ 1 _,_ 5 _}_ 2
4 _{_ 1 _,_ 5 _} {_ 9 _,_ 13 _}_ 2
5 _{_ 1 _,_ 21 _} {_ 5 _,_ 17 _} {_ 7 _,_ 23 _} {_ 9 _,_ 29 _,_ 25 _,_ 13 _}_ 4
6 _{_ 1 _,_ 21 _} {_ 3 _,_ 35 _} {_ 5 _,_ 17 _,_ 37 _,_ 49 _} {_ 7 _,_ 23 _} {_ 9 _,_ 29 _,_ 25 _,_ 13 _}_
_{_ 19 _,_ 51 _} {_ 27 _,_ 59 _} {_ 33 _,_ 53 _} {_ 39 _,_ 55 _} {_ 41 _,_ 61 _,_ 57 _,_ 45 _}_ 4


Table 2.1. Cycle structure of Φ [ˆ] _n_, _n ≤_ 6. 1-cycles are omitted.


Table 2.2 below lists the number of cycles of various lengths in Φ [ˆ] _n_ for _n_ _≤_ 20.
Let _Xn,j_ denote the set of cycles of Φ [ˆ] _n_ of period 2 _[j]_, and let _|Xn,j|_ be the number
of such cycles. From Table 2.2 we see, empirically, that


(2.1) order(Φ [ˆ] _n_ ) = 2 _[n][−]_ [4] _,_ _n ≥_ 6 _._


We also see a progressive stabilization of the number of “long” cycles in Φ [ˆ] _n_ . In
_§_ 3– _§_ 5 we prove both these facts.

How does _|Xn,j|_, the number of cycles of Φ [ˆ] _n_ of size 2 _[j]_, behave as _n_ _→∞_, for
fixed _j_ ? We give data for the simplest case _|Xn,_ 0 _|_ of 1-cycles. Table 2.3 gives all
values of _|Xn,_ 0 _|_ for _n_ _≤_ 100, and Table 2.4 gives values of _|Xn,_ 0 _|_ at intervals of
10 for _n_ _≤_ 1000. We computed the values _|Xn,_ 0 _|_ recursively for increasing _n_ by
tracking each 1-cycle individually.


( _k, j_ ) 0 1 2 3 4 5 6 7 8 9
1 12 32 52 80 116 106 152 124 110
2 2 16 38 54 82 122 112 144 124 108
3 2 26 36 56 96 124 110 120 130 108
4 4 22 38 54 106 124 112 108 128 92
5 6 18 36 54 116 114 106 114 128 96
6 6 20 36 54 90 128 92 132 136 96
7 8 18 50 68 82 118 106 140 124 102
8 14 12 60 68 92 94 116 144 118 108
9 14 16 62 84 102 92 122 144 104 88
10 10 26 50 92 108 100 132 144 98 90


Table 2.3. Number of 1-cycles in Φ [ˆ] 10 _j_ + _k_ .


THE 3 _x_ + 1 CONJUGACY MAP 5


( _n, j_ ) 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
2 2
3 2 1
4 4 2
5 6 3 1
6 6 7 3
7 8 10 3 3
8 14 17 8 0 3
9 14 21 18 4 0 3
10 10 35 24 14 2 0 3
11 12 40 37 18 12 2 0 3
12 16 48 70 23 16 10 2 0 3
13 26 53 79 60 24 11 10 2 0 3
14 22 63 111 98 50 14 11 10 2 0 3
15 18 81 129 153 84 40 11 11 10 2 0 3
16 20 96 179 186 137 78 31 11 11 10 2 0 3
17 18 91 242 236 207 131 61 29 11 11 10 2 0 3
18 12 104 305 308 312 192 105 56 29 11 11 10 2 0 3
19 16 86 375 401 432 307 152 99 54 29 11 11 10 2 0 3
20 26 95 424 573 564 445 281 133 91 54 29 11 11 10 2 0 3


Table 2.2. Number of cycles _|Xn,j|_ of Φ [ˆ] _n_ of order 2 _[j]_, 0 _≤_ _j_ _≤_ _n_ .


( _k, j_ ) 0 1 2 3 4 5 6 7 8 9
1 10 96 380 700 844 1278 1078 1330 1944 2030
2 26 90 458 788 840 1176 1130 1142 2180 2162
3 50 116 452 916 1134 1000 1212 1170 2194 2230
4 92 156 544 780 942 914 1270 1240 2226 2128
5 108 240 574 678 874 998 1462 1346 2130 2206
6 100 278 588 908 910 1110 1476 1538 2294 2362
7 132 282 628 818 866 1172 1360 1562 2204 2354
8 144 320 634 784 932 1172 1358 1778 2184 2362
9 98 378 784 870 1060 1072 1190 1974 2114 2242
10 90 404 714 892 1150 1086 1208 1808 2056 2308


Table 2.4. Number of 1-cycles in Φ [ˆ] 100 _j_ +10 _k_ .


The tables show that _|Xn,_ 0 _|_ behaves irregularly, but has a general tendency to
increase. In _§_ 6 we present a heuristic model which suggests that


(2.2) _|Xn,_ 0 _| ∼_ _F_ 0 _n_ as _n →∞,_


where _F_ 0 is the number of odd fixed points of Φ. Comparison with Table 2.4
suggests the following conjecture.


**Fixed** **Point** **Conjecture.** _The_ 3 _x_ +1 _conjugacy_ _map_ Φ _has_ _exactly_ _two_ _odd_ _fixed_
_points._


We searched for odd rational fixed points, and immediately found two: _x_ = _−_ 1
and _x_ = 1 _/_ 3. The conjecture thus asserts that these are the only odd fixed points


6 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


of Φ. We do not know of any approach to determine the existence or non-existence
of non-rational odd fixed points.

More generally we propose the following conjecture.


3 _x_ +1 **Conjugacy** **Finiteness** **Conjecture.** _For_ _each_ _j_ _≥_ 0 _,_ _the_ 3 _x_ +1 _conjugacy_
_map_ Φ _has_ _finitely_ _many_ _odd_ _periodic_ _points_ _of_ _period_ 2 _[j]_ _._


We have no idea whether the 3 _x_ + 1 conjugacy map Φ has finitely many odd
periodic points in total. There are examples of _ax_ + _b_ conjugacy maps that have
no odd periodic points; see _§_ 4.


3. Cycle structure of Φ _n_ : Inert Cycles and Stable Cycles


There is a simple relation between the cycles of Φ _n_ and those of Φ _n_ +1: For
_x_ _∈_ **Z** 2, the cycle _σn_ +1( _x_ ) that _x_ belongs to in Φ _n_ +1 has length _|σn_ +1( _x_ ) _|_ either
equal to or double the length of the cycle _σn_ ( _x_ ) that _x_ belongs to in Φ _n_ .

This follows from a more general fact. Call a function _fn_ +1 : **Z** _/m_ _[n]_ [+1] **Z** _→_
**Z** _/m_ _[n]_ [+1] **Z consistent** **mod** _m_ _[n]_ if it induces a function _fn_ from **Z** _/m_ _[n]_ **Z** to **Z** _/m_ _[n]_ **Z**,
i.e., if


(3.1) _x_ 1 _≡_ _x_ 2 (mod _m_ _[n]_ ) = _⇒_ _fn_ +1( _x_ 1) _≡_ _fn_ +1( _x_ 2) (mod _m_ _[n]_ ) _._


**Lemma** **3.1.** _Let_ _fn_ +1 : **Z** _/m_ _[n]_ [+1] **Z** _→_ **Z** _/m_ _[n]_ [+1] **Z** _be_ _a_ _function_ _which_ _is_ _consistent_
_mod_ _m_ _[n]_ _._ _If_ _x_ _is_ _a_ _purely_ _periodic_ _point_ _of_ _fn_ +1 _then_ _x_ _is_ _a_ _purely_ _periodic_ _point_ _of_
_fn_ _and_

_|σn_ +1( _x_ ) _|_ = _k |σn_ ( _x_ ) _|_


_for_ _some_ _integer_ _k_ _with_ 1 _≤_ _k_ _≤_ _m._


_Proof._ The image of _σn_ +1( _x_ ) under projection mod _m_ _[n]_ consists of _k_ copies of a
purely periodic orbit _σn_ ( _x_ ), for some _k_ _≥_ 1. The bound _k_ _≤_ _m_ follows because any
element of **Z** _/m_ _[n]_ **Z** has only _m_ distinct preimages in **Z** _/m_ _[n]_ [+1] **Z** . 

Lemma 3.1 applies to Φ _n_ +1, because Φ is solenoidal. Since _m_ = 2 we have


_|σn_ +1( _x_ ) _|_ = _k |σn_ ( _x_ ) _|_ with _k_ = 1 or 2 _._


We call a cycle _σn_ +1( _x_ ) **split** if _|σn_ +1( _x_ ) _|_ = _|σn_ ( _x_ ) _|_, because _σn_ ( _x_ ) lifts to two
cycles mod 2 _[n]_ [+1], namely _σn_ +1( _x_ ) and _σn_ +1( _x_ ) + 2 _[n]_ . If _|σn_ +1( _x_ ) _|_ = 2 _|σn_ ( _x_ ) _|_ we
call _σn_ +1( _x_ ) **inert**, because _σn_ ( _x_ ) has lifted to a single cycle. If _σn_ +1( _x_ ) is an inert
cycle, and _|σn_ ( _x_ ) _|_ = _p_, then _|σn_ +1( _x_ ) _|_ = 2 _p_ and


(3.2) Φ _[p]_ _n_ +1 [(] _[x]_ [)] _[ ≡]_ _[x]_ [ + 2] _[n]_ [(mod 2] _[n]_ [+1][)] _[.]_


By induction on _n_, the length of any cycle _|σn_ ( _x_ ) _|_ is a power of 2.

We call a cycle _σn_ ( _x_ ) **stable** if _σm_ ( _x_ ) is an inert cycle for all _m ≥_ _n_ . If _σn_ ( _x_ ) is
a stable cycle, then


_|σm_ ( _x_ ) _|_ = 2 _[m][−][n]_ [+1] _|σn−_ 1( _x_ ) _|,_ _m ≥_ _n._


For a stable cycle _σn_ ( _x_ ), Lemma 3.1 guarantees that the map Φ restricted to


_{y_ _∈_ **Z** 2 : _y_ _≡_ _xi_ (mod 2 _[n]_ ) for some _xi_ _∈_ _σn_ ( _x_ ) _}_


has no periodic points.

Our main result concerning Φ is as follows.


THE 3 _x_ + 1 CONJUGACY MAP 7


**Theorem** **3.1.** _For_ _the_ 3 _x_ + 1 _conjugacy_ _map_ Φ _,_ _suppose_ _that_ _|σn_ ( _x_ ) _|_ _≥_ 4 _and_
_that_ _σn_ ( _x_ ) _and_ _σn_ +1( _x_ ) _are_ _both_ _inert_ _cycles._ _Then_ _σn_ +2( _x_ ) _is_ _also_ _an_ _inert_ _cycle._
_Consequently_ _σn_ ( _x_ ) _is_ _a_ _stable_ _cycle._


Theorem 3.1 follows from Corollary 5.1 at the end of _§_ 5.
The hypothesis _|σn_ ( _x_ ) _|_ _≥_ 4 is necessary in Theorem 3.1. For example, _σ_ 5(3) =
_{_ 3 _}_, so both _σ_ 6(3) = _{_ 3 _,_ 35 _}_ and _σ_ 7(3) = _{_ 3 _,_ 99 _,_ 67 _,_ 35 _}_ are inert, but _σ_ 8(3) =
_{_ 3 _,_ 227 _,_ 195 _,_ 163 _}_ is split.


**Corollary** **3.1a.** order(Φ [ˆ] _n_ ) = order(Φ _n_ ) = 2 _[n][−]_ [4] _,_ _for_ _n ≥_ 6 _._


_Proof._ _σ_ 6(5) = _{_ 5 _,_ 17 _,_ 37 _,_ 49 _}_ is stable. 

We next consider Table 2.2 in light of Theorem 3.1. Again let _Xn,j_ denote the
set of cycles of Φ [ˆ] _n_ of period 2 _[j]_ . Call _Xn,j_ **stabilized** if it consists entirely of stable
cycles.


**Corollary** **3.1b.** _Assume_ _that_ _all_ _Xn,n−j_ _are_ _stabilized_ _for_ 0 _≤_ _j_ _≤_ _k −_ 1 _,_ _and_ _that_
_|Xn,n−k|_ = _|Xn_ +1 _,n_ +1 _−k|_ = _|Xn_ +2 _,n_ +2 _−k|._ _Then_ _Xm,m−k_ _is_ _stabilized_ _for_ _m_ _≥_ _n,_
_and_ _|Xm,m−k|_ = _|Xn,n−k|._


This criterion gives the stabilized region indicated in Table 2.2. For _n_ = 20 over
90% of all elements in ( **Z** _/_ 2 _[n]_ **Z** ) _[∗]_ are in stable cycles.


4. The _ax_ + _b_ Conjugacy Map


Consider now the _ax_ + _b_ function



(4.1) _Ta,b_ ( _x_ ) =




- ( _ax_ + _b_ ) _/_ 2 if _x ≡_ 1 (mod 2)


_x/_ 2 if _x ≡_ 0 (mod 2),



where _ab_ is odd. See [4], [5], [7], and [12] for various properties of _Ta,b_ under
iteration on **Z** .

The 2-adic shift map _S_ is conjugate to the general _ax_ + _b_ function _Ta,b_ by the
_ax_ + _b_ **conjugacy** **map** Φ _a,b_ : **Z** 2 _→_ **Z** 2; i.e., Φ _a,b ◦_ _S ◦_ Φ _[−]_ _a,b_ [1] [=] _[ T][a,b]_ [.] [If] _[x]_ [ =][ �] _l_ [2] _[d][l]_ [,]



_ax_ + _b_ **conjugacy** **map** Φ _a,b_ : **Z** 2 _→_ **Z** 2; i.e., Φ _a,b ◦_ _S ◦_ Φ _[−]_ _a,b_ [1] [=] _[ T][a,b]_ [.] [If] _[x]_ [ =][ �] _l_ [2] _[d][l]_ [,]

where _{dl}_ is a finite or infinite sequence with 0 _≤_ _d_ 1 _< d_ 2 _< · · ·_, then



_a,b_ [1] [=] _[ T][a,b]_ [.] [If] _[x]_ [ =][ �]



(4.2) Φ _a,b_ ( _x_ ) = _−b_






_l_



_a_ _[−][l]_ 2 _[d][l]_ ;



see [2]. Associated to Φ _a,b_ are the permutations Φ _a,b,n_ on **Z** _/_ 2 _[n]_ **Z** obtained by
reducing Φ _a,b_ mod 2 _[n]_ . The following result generalizes Theorem 3.1.


**Theorem** **4.1.** _For_ _the_ _ax_ + _b_ _conjugacy_ _map_ Φ _a,b,_ _suppose_ _that_ _a_ _cycle_ _σn_ ( _x_ ) _of_
Φ _a,b,n_ _has_ _|σn_ ( _x_ ) _|_ _≥_ 4 _._ _(i)_ _If_ _a_ _≡_ 1 (mod 4) _,_ _and_ _σn_ ( _x_ ) _is_ _an_ _inert_ _cycle,_ _then_
_σn_ +1( _x_ ) _is_ _an_ _inert_ _cycle._ _(ii)_ _If_ _a_ _≡_ 3 (mod 4) _,_ _and_ _σn_ ( _x_ ) _and_ _σn_ +1( _x_ ) _are_ _both_
_inert_ _cycles,_ _then_ _σn_ +2( _x_ ) _is_ _an_ _inert_ _cycle._


This theorem follows from Corollary 5.1 in _§_ 5. The proof actually shows that in
case (i) the weaker hypothesis _|σn_ ( _x_ ) _| ≥_ 2 suffices, when _b ≡_ 3 (mod 4).

There are examples of _ax_ + _b_ conjugacy maps Φ _a,b_ for which all cycles eventually
become stable. Such Φ _a,b_ then have no odd periodic points. Using Theorem 4.1 we
easily check that the 25 _x −_ 3 conjugacy map when taken mod 32 has an odd part
consisting of two stable cycles of period 8.


8 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


5. The Highest Order Bit


Throughout this section, Φ = Φ _a,b_ is a general _ax_ + _b_ conjugacy map, where _a_
and _b_ are odd. We analyze the high bit of the iterates of Φ mod 2 _[n]_ [+2] . All earlier
results follow from Theorem 5.1 below.

For _x ∈_ **Z** 2, expand _x_ as



(5.1) _x_ =



_∞_



_k_ =0



bit _k_ ( _x_ )2 _[k]_ _,_



where bit _k_ ( _x_ ) is either 0 or 1. Define the bit sums



(5.2) pop _k_ ( _x_ ) :=



_k_



_j_ =0



bit _j_ ( _x_ ) _._



The _ax_ + _b_ conjugacy map is then given by



(5.3) Φ _a,b_ ( _x_ ) =


by (4.2).



_∞_



_k_ =0



_−b_
_a_ [pop] _[k]_ [(] _[x]_ [)] [bit] _[k]_ [(] _[x]_ [)2] _[k][,]_



**Lemma** **5.1.** _If_ _y, z_ _∈_ **Z** 2 _with_ _z_ _≡_ _y_ (mod 2 _[n]_ ) _,_ _then_


Φ( _z_ ) _−_ Φ( _y_ ) _−_ ( _z −_ _y_ )



(5.4)



_≡_ 2 _[n]_ [+1]




(bit _n_ ( _y_ ) + bit _n_ ( _z_ )) (mod 2 _[n]_ [+2] ) _._




- _ab_ + 1
+ _[b]_ [(] _[a][ −]_ [1)]
2 2



2 pop _n−_ 1( _y_ )



_Proof._ Expand Φ( _z_ ) _−_ Φ( _y_ ) (mod 2 _[n]_ [+2] ) using (5.3). We have bit _k_ ( _z_ ) = bit _k_ ( _y_ ) and
pop _k_ ( _z_ ) = pop _k_ ( _y_ ) for 0 _≤_ _k_ _≤_ _n −_ 1, so the first _n_ terms in Φ( _z_ ) _−_ Φ( _y_ ) cancel.
Thus




- - _−b_
bit _n_ ( _z_ ) _−_

_a_ [pop] _[n]_ [(] _[y]_ [)]




- bit _n_ ( _y_ )



Φ( _z_ ) _−_ Φ( _y_ ) _≡_ 2 _[n]_



�� _−b_
_a_ [pop] _[n]_ [(] _[z]_ [)]




- _−b_
_a_ [pop] _[n]_ [+1][(] _[y]_ [)]




- bit _n_ +1( _y_ ) _._



+ 2 _[n]_ [+1]



�� _−b_
_a_ [pop] _[n]_ [+1][(] _[z]_ [)]




bit _n_ +1( _z_ ) _−_



Substitute _a_ _[−]_ [1] _≡_ _a_ (mod 4) in the coefficient of 2 _[n]_, and _b_ _≡_ _a_ _[−]_ [1] _≡_ 1 (mod 2) in
the coefficient of 2 _[n]_ [+1] :


Φ( _z_ ) _−_ Φ( _y_ ) _≡_ 2 _[n]_ ( _ba_ [pop] _[n]_ [(] _[y]_ [)] bit _n_ ( _y_ ) _−_ _ba_ [pop] _[n]_ [(] _[z]_ [)] bit _n_ ( _z_ ))
(5.5)

+ 2 _[n]_ [+1] (bit _n_ +1( _z_ ) _−_ bit _n_ +1( _y_ )) (mod 2 _[n]_ [+2] ) _._


On the other hand


(5.6) _z −_ _y_ _≡_ 2 _[n]_ (bit _n_ ( _z_ ) _−_ bit _n_ ( _y_ )) + 2 _[n]_ [+1] (bit _n_ +1( _z_ ) _−_ bit _n_ +1( _y_ )) (mod 2 _[n]_ [+2] ) _._


Subtract (5.6) from (5.5):


Φ( _z_ ) _−_ Φ( _y_ ) _−_ ( _z−y_ ) _≡_ 2 _[n]_ (( _ba_ [pop] _[n]_ [(] _[y]_ [)] +1) bit _n_ ( _y_ ) _−_ ( _ba_ [pop] _[n]_ [(] _[z]_ [)] +1) bit _n_ ( _z_ )) (mod 2 _[n]_ [+2] ) _._


THE 3 _x_ + 1 CONJUGACY MAP 9


Substitute _a_ _[k]_ _≡_ 1 + ( _a −_ 1) _k_ (mod 4), pop _k_ ( _x_ ) bit _k_ ( _x_ ) = (1 + pop _k−_ 1( _x_ )) bit _k_ ( _x_ ),
and then pop _n−_ 1( _z_ ) = pop _n−_ 1( _y_ ):


Φ( _z_ ) _−_ Φ( _y_ ) _−_ ( _z −_ _y_ )

_≡_ 2 _[n]_ (( _b_ (1 + ( _a −_ 1) pop _n_ ( _y_ )) + 1) bit _n_ ( _y_ )

_−_ ( _b_ (1 + ( _a −_ 1) pop _n_ ( _z_ )) + 1) bit _n_ ( _z_ ))

_≡_ 2 _[n]_ (( _ab_ + 1 + _b_ ( _a −_ 1) pop _n−_ 1( _y_ )) bit _n_ ( _y_ )

_−_ ( _ab_ + 1 + _b_ ( _a −_ 1) pop _n−_ 1( _z_ )) bit _n_ ( _z_ ))

_≡_ 2 _[n]_ (( _ab_ + 1 + _b_ ( _a −_ 1) pop _n−_ 1( _y_ ))(bit _n_ ( _y_ ) _−_ bit _n_ ( _z_ ))




(bit _n_ ( _y_ ) _−_ bit _n_ ( _z_ )) (mod 2 _[n]_ [+2] ) _._



_≡_ 2 _[n]_ [+1]




- _ab_ + 1
+ _[b]_ [(] _[a][ −]_ [1)]
2 2



2 pop _n−_ 1( _y_ )



This is equivalent to (5.4). 

Now fix _x ∈_ **Z** 2, and fix _n ≥_ 0. Set _|σn_ ( _x_ ) _|_ = 2 _[j]_ and assume from now on that


(5.7) _σn_ +1( _x_ ) is inert,


so that _|σn_ +1( _x_ ) _|_ = 2 _[j]_ [+1] . We wish to determine whether or not _σn_ +2( _x_ ) is inert.
According to (3.2) this occurs if and only if


(5.8) Φ [2] _[j]_ [+1] ( _x_ ) _≡_ _x_ + 2 _[n]_ [+1] (mod 2 _[n]_ [+2] ) _._


We now introduce the quantities


_ek_ [ _i_ ] := bit _k_ (Φ _[i]_ ( _x_ )) _._


In terms of the _ek_ [ _i_ ], we have


(5.9) _σn_ +2( _x_ ) is inert _⇐⇒_ _en_ +1[0] = _en_ +1[2 _[j]_ [+1] ] _,_


by (5.8). We proceed to evaluate _en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0] mod 2. The main theorems
of this paper are deduced from the following formula.


**Theorem** **5.1.** _If_ _|σn_ ( _x_ ) _|_ = 2 _[j]_ _and_ _σn_ +1( _x_ ) _is_ _an_ _inert_ _cycle,_ _then_


(5.10) _en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0] _≡_ 1 + _[ab]_ [ + 1] 2 _[j]_ + _[b]_ [(] _[a][ −]_ [1)] _N_ (mod 2) _,_

2 2


_where_



(5.11) _N_ =



2 _[j]_ _−_ 1



_i_ =0



pop _n−_ 1(Φ _[i]_ ( _x_ )) _._



_Proof._ First we define _Xi_ = (Φ _[i]_ [+1+2] _[j]_ ( _x_ ) _−_ Φ _[i]_ [+1] ( _x_ )) _−_ (Φ _[i]_ [+2] _[j]_ ( _x_ ) _−_ Φ _[i]_ ( _x_ )). Since
_σn_ +1( _x_ ) is an inert cycle, Φ _[i]_ [+2] _[j]_ ( _x_ ) _≡_ Φ _[i]_ ( _x_ ) + 2 _[n]_ (mod 2 _[n]_ [+1] ), so, by Lemma 5.1,




(mod 2 _[n]_ [+2] ) _._



_Xi_ _≡_ 2 _[n]_ [+1]




- _ab_ + 1
+ _[b]_ [(] _[a][ −]_ [1)]
2 2



2 pop _n−_ 1(Φ _[i]_ ( _x_ ))


10 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


Adding up the _Xi_ gives




- _ab_ + 1
2 _[j]_ + _[b]_ [(] _[a][ −]_ [1)] _N_
2 2




(mod 2 _[n]_ [+2] ) _._



(5.12)



2 _[j]_ _−_ 1



_i_ =0



_Xi_ _≡_ 2 _[n]_ [+1]



Next define _Yi_ = 2 _[n]_ (( _en_ [ _i_ + 1 + 2 _[j]_ ] _−_ _en_ [ _i_ + 1]) _−_ ( _en_ [ _i_ + 2 _[j]_ ] _−_ _en_ [ _i_ ])). The sum of
the _Yi_ telescopes:



2 _[j]_ _−_ 1



_i_ =0



_Yi_ = 2 _[n]_ ( _en_ [2 _[j]_ [+1] ] _−_ _en_ [2 _[j]_ ] _−_ _en_ [2 _[j]_ ] + _en_ [0]) _._



Since _σn_ +1( _x_ ) is an inert cycle, _en_ [0] = _en_ [2 _[j]_ [+1] ] = _en_ [2 _[j]_ ], so



(5.13)



2 _[j]_ _−_ 1



_i_ =0



_Yi_ = 2 _[n]_ (2 _en_ [0] _−_ 2 _en_ [2 _[j]_ ]) _≡_ 2 _[n]_ [+1] (mod 2 _[n]_ [+2] ) _._



On the other hand,


_Xi −_ _Yi_ _≡_ 2 _[n]_ [+1] ( _en_ +1[ _i_ + 1 + 2 _[j]_ ] _−_ _en_ +1[ _i_ + 1] _−_ _en_ +1[ _i_ + 2 _[j]_ ] + _en_ +1[ _i_ ])

_≡_ 2 _[n]_ [+1] ( _en_ +1[ _i_ + 1 + 2 _[j]_ ] + _en_ +1[ _i_ + 1] _−_ _en_ +1[ _i_ + 2 _[j]_ ] _−_ _en_ +1[ _i_ ]) _._


In this form the sum of _Xi −_ _Yi_ also telescopes:


2 _[j]_ _−_ 1

  - ( _Xi −_ _Yi_ ) _≡_ 2 _[n]_ [+1] ( _en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0]) (mod 2 _[n]_ [+2] ) _._


_i_ =0


Comparing this sum with (5.12) and (5.13), we get




           - _ab_ + 1           2 _[n]_ [+1] ( _en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0]) _≡_ 2 _[n]_ [+1] 2 _[j]_ + _[b]_ [(] _[a][ −]_ [1)] _N_ _−_ 2 _[n]_ [+1] (mod 2 _[n]_ [+2] ) _,_
2 2


which implies (5.10). 

**Corollary** **5.1.** _(i)_ _If_ _a ≡_ 1 (mod 4) _,_ _then_



_en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0] _≡_




- 1 (mod 2) _if_ _b ≡_ 3 (mod 4) _or_ _j_ _≥_ 1


0 (mod 2) _otherwise._



_(ii)_ _If_ _a ≡_ 3 (mod 4) _,_ _and_ _σn_ ( _x_ ) _is_ _inert,_ _then_



_en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0] _≡_




- 1 (mod 2) _if_ _j_ _≥_ 2 _,_


0 (mod 2) _if_ _j_ = 1 _._



Note that (i) proves Theorem 4.1(i), and (ii) proves Theorem 4.1(ii), using (5.9).
Theorem 3.1 then follows as a special case of Theorem 4.1(ii).


_Proof._ (i) Here _a ≡_ 1 (mod 4), so the term involving _N_ in (5.10) drops out.


THE 3 _x_ + 1 CONJUGACY MAP 11


(ii) Here _a ≡_ 3 (mod 4), and _j_ _≥_ 1, so (5.10) simplifies to


_en_ +1[2 _[j]_ [+1] ] _−_ _en_ +1[0] _≡_ 1 + _N_ (mod 2) _._


The inertness of _σn_ ( _x_ ) gives


bit _n−_ 1(Φ _[i]_ [+2] _[j][−]_ [1] ( _x_ )) = 1 _−_ bit _n−_ 1(Φ _[i]_ ( _x_ )) _,_



so


Thus


_N_ =



2 _[j][−]_ [1] _−_ 1



_i_ =0




- pop _n−_ 1(Φ _[i]_ [+2] _[j][−]_ [1] ( _x_ )) + pop _n−_ 1(Φ _[i]_ ( _x_ )) _≡_



1 = 2 _[j][−]_ [1] (mod 2) _._



pop _n−_ 1(Φ _[i]_ [+2] _[j][−]_ [1] ( _x_ )) + pop _n−_ 1(Φ _[i]_ ( _x_ )) _≡_ 1 (mod 2) _._



2 _[j][−]_ [1] _−_ 1



_i_ =0



Now (ii) follows. 

6. Cycle Structure of Φ [ˆ] _n_ : Short Cycles


We consider the behavior of “short” cycles of the 3 _x_ + 1 conjugacy map; i.e.,
the behavior of _|Xn,j|_ as _n_ _→∞_ for fixed _j_ . We describe a heuristic model which
relates the asymptotics of _|Xn,j|_ to the number of global odd periodic points of Φ.

We first note that the odd periodic points Per _[∗]_ (Φ) of Φ determine the entire set
Per(Φ) of periodic points of Φ. The relation


(6.1) Φ(2 _x_ ) = 2Φ( _x_ )


implies that _x_ has period 2 _[j]_ if and only if 2 _x_ has period 2 _[j]_ . Thus



(6.2) Per(Φ) =



�2 _[k]_ _x_ : _k_ _≥_ 0 and _x ∈_ Per _[∗]_ (Φ)� _._



Let _Fj_ be the number of orbits of Φ containing an odd periodic point of minimal
period 2 _[j]_ . The 3 _x_ +1 Conjugacy Finiteness Conjecture of _§_ 2 asserts that all _Fj_ are
finite.

We obtain a simple heuristic model for the 1-cycles _Xn,_ 1 of Φ [ˆ] _n_ by classifying
them into two types: those arising by reduction mod 2 _[n]_ from an odd fixed point of
Φ, and all the rest. Call these “immortal” and “mortal” 1-cycles, respectively. Our
heuristic model is to assume that each “mortal” 1-cycle has equal probability of
splitting or remaining inert, independently of all other 1-cycles. When a “mortal”
1-cycle splits, both its progeny in _Xn_ +1 _,_ 1 are “mortal.” An “immortal” 1-cycle in
_Xn,_ 1 always splits, and gives rise to two 1-cycles in _Xn_ +1 _,_ 1, at least one of which is
“immortal.” We also assume that only _F_ 0 “immortal” 1-cycles appear in total, i.e.,
for all large enough _n_ each “immortal” 1-cycle splits into one “immortal” 1-cycle
and one “mortal” 1-cycle.

This model is a branching process model with two types of individuals. The
expected number of individuals _Zn,_ 1 at step _n_ is


(6.3) _E_ [ _Zn,_ 1] = _F_ 0 _n_ + _c_ 0 _,_


12 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


where _c_ 0 is a constant depending on the levels of the initial occurrences of the _F_ 0
“immortal” 1-cycles. The empirical data in Tables 6.3 and 6.4 seem consistent with
this model, with _F_ 0 = 2. We know that _F_ 0 _≥_ 2 in any case. The two “immortal”
1-cycles that we know of both appear at _n_ = 1, so that if _F_ 0 = 2, then _c_ 0 = 0 in
(6.3).

To obtain a heuristic model for _|Xn,j|_ when _j_ _≥_ 1, we use a refined classification
of cycles of Φ [ˆ] _n_ . A **step** consists of passing from Φ [ˆ] _n−_ 1 to Φ [ˆ] _n_ . For 0 _≤_ _d_ _≤_ _j_ _≤_ _n_
let _Xn,j,d_ denote the set of cycles of Φ [ˆ] _n_ of size 2 _[j]_ which have remained inert for
exactly _d_ steps. Let _Yn,j,d_ denote the subset of _Xn,j,d_ that consists of cycles that
split in going to Φ [ˆ] _n_ +1. Then we have



_|Xn_ +1 _,j,_ 0 _|_ = 2



_n_



_d_ =0



_|Yn,j,d|_



and

_|Xn_ +1 _,j_ +1 _,d_ +1 _|_ = _|Xn,j,d| −|Yn,j,d| ._


We know the following facts about these quantities:


(1) If a cycle of length at least 8 has been inert for _d ≥_ 2 steps, it remains inert.

Thus _|Yn,j,d|_ = 0 if _j_ _≥_ 3 and _d ≥_ 2.
(2) Any cycle of length 4 which has been inert for _d_ = 2 steps must split; i.e.,

_|Xn,_ 2 _,_ 2 _|_ = _|Yn,_ 2 _,_ 2 _|_ .
(3) Any odd periodic point _x_ of Φ of period 2 _[j]_ gives rise to a cycle of period 2 _[j]_

of Φ [ˆ] _n_ for all sufficiently large _n_ . This cycle always splits. Such cycles are
in both _Xn,j,_ 0 and _Yn,j,_ 0.

The quantity we are interested in is



_|Xn,j|_ =



_n_



_d_ =0



_|Xn,j,d| ._



The facts above imply that _|Xn,j|_ is entirely determined by knowledge of _|Xm,j,_ 0 _|_,
_|Ym,j,_ 0 _|_, and _|Ym,j,_ 1 _|_, for all _m ≤_ _n_ .

Our heuristic model is then to suppose the following:


(1) Each cycle in _Xn,j,_ 1 has (independently) probability 1 _/_ 2 of falling in _Yn,j,_ 1.
(2) Each “mortal” cycle in _Xn,j,_ 0 has (independently) probability 1 _/_ 2 of falling

in _Yn,j,_ 0, and if so its two progeny in _Xn_ +1 _,j,_ 0 are “mortal.”
(3) Each “immortal” cycle in _Xn,j,_ 0 lies in _Yn,j,_ 0, and one of its progeny in

_Xn_ +1 _,j,_ 0 is “immortal” and the other is “mortal,” with finitely many exceptions.

This is a multi-type branching process model. If _Zn,j_ denotes the total number of
individuals in such a process, then one may calculate that, for large _n_,

(6.4) _E_ [ _Zn,_ 1] = [1] [1] [1]

4 _[F]_ [0] _[n]_ [2][ + (] _[F]_ [1][ +] 4 _[F]_ [0][)] _[n][ −]_ _[F]_ [1][ +] 2 _[F]_ [0][ +] _[ c]_ [1] _[,]_


in which _c_ 1 is a constant depending on the initial occurrence of “immortal” cycles.
(We assume that _c_ 0 = 0.) For _j_ _≥_ 2, where stable cycles may occur, the formula
for _E_ [ _Zn,j_ ] becomes quite complicated.

It might be interesting to further compare predictions of this model for _j_ _≥_ 1
with actual data for Φ. We know of one odd periodic cycle of Φ of length 2, namely
_{_ 1 _, −_ 1 _/_ 3 _}_ ; i.e., Φ(1) = _−_ 1 _/_ 3 and Φ( _−_ 1 _/_ 3) = 1. Thus _F_ 1 _≥_ 1.


THE 3 _x_ + 1 CONJUGACY MAP 13


Appendix A. Solenoidal Maps


Call a map _F_ : **Z** 2 _→_ **Z** 2 **solenoidal** if, for all _n_,


(A.1) _x ≡_ _y_ (mod 2 _[n]_ ) = _⇒_ _F_ ( _x_ ) _≡_ _F_ ( _y_ ) (mod 2 _[n]_ ) _._


An equivalent condition in terms of the 2-adic metric _|·|_ 2 is that _F_ is **nonexpand-**
**ing** ; i.e.,


(A.2) _|F_ ( _x_ ) _−_ _F_ ( _y_ ) _|_ 2 _≤|x −_ _y|_ 2 _,_ all _x, y_ _∈_ **Z** 2.


If _F_ 1 and _F_ 2 are solenoidal maps, then so is _F_ 1 _◦_ _F_ 2.

Call a family of functions _Fn_ : **Z** _/_ 2 _[n]_ **Z** _→_ **Z** _/_ 2 _[n]_ **Z** **compatible** if _Fn_ agrees with
_Fn−_ 1 under projection _πn_ : **Z** _/_ 2 _[n]_ **Z** _→_ **Z** _/_ 2 _[n][−]_ [1] **Z** ; i.e., if _πn_ _◦_ _Fn_ = _Fn−_ 1 _◦_ _πn_ . A
compatible family _{Fn}_ has an **inverse** **limit** _F_ : **Z** 2 _→_ **Z** 2 defined by


(A.3) _F_ ( _x_ ) _≡_ _Fn_ ( _x_ ) (mod 2 _[n]_ ) _,_ for all _n_ .


The term “solenoidal” is justified by the following lemma.


**Lemma** **A.1.** _F_ _is_ _solenoidal_ _if_ _and_ _only_ _if_ _F_ _is_ _the_ _inverse_ _limit_ _of_ _a_ _compatible_
_family_ _{Fn}._

_Proof._ If _F_ is solenoidal, then _F_ mod 2 _[n]_ induces a function _Fn_ : **Z** _/_ 2 _[n]_ **Z** _→_ **Z** _/_ 2 _[n]_ **Z**,
for each _n_ ; and _{Fn}_ is a compatible family. The reverse implication follows from
(A.3). 

**Lemma** **A.2.** _Let_ _U_ _be_ _the_ _inverse_ _limit_ _of_ _a_ _compatible_ _family_ _{Un}._ _Then_ _the_
_following_ _are_ _equivalent._ _(i)_ _U_ _is_ _a_ _bijection._ _(ii)_ _For_ _each_ _n,_ _Un_ _is_ _a_ _permutation._
_(iii)_ _For_ _each_ _n,_ _if_ _U_ ( _x_ ) _≡_ _U_ ( _y_ ) (mod 2 _[n]_ ) _then_ _x ≡_ _y_ (mod 2 _[n]_ ) _._



_Proof._ (i) = _⇒_ (ii). _U_ is surjective, so _Un_ is surjective.



(ii) = _⇒_ (i). Write _Vn_ = _Un_ _[−]_ [1]



(ii) = _⇒_ (i). Write _Vn_ = _Un_ [1][.] [Then] _[{][V][n][}]_ [is] [a] [compatible] [family.] [Let] _[V]_ [be] [its]

inverse limit. By construction _U_ _◦_ _V_ is the inverse limit of identity functions, so
_U_ _◦_ _V_ is the identity. Similarly _V_ _◦_ _U_ is the identity. Hence _U_ is a bijection.

(ii) = _⇒_ (iii). If _U_ ( _x_ ) _≡_ _U_ ( _y_ ) (mod 2 _[n]_ ) then _Un_ ( _x_ mod 2 _[n]_ ) = _Un_ ( _y_ mod 2 _[n]_ ) so
_x_ mod 2 _[n]_ = _y_ mod 2 _[n]_ .

(iii) = _⇒_ (ii). Suppose that _Un_ ( _a_ ) = _Un_ ( _b_ ). Select _x_ and _y_ in **Z** 2 such that
_a_ = _x_ mod 2 _[n]_, _b_ = _y_ mod 2 _[n]_ . Then _Un_ ( _x_ mod 2 _[n]_ ) = _Un_ ( _y_ mod 2 _[n]_ ), so _U_ ( _x_ ) _≡_
_U_ ( _y_ ) (mod 2 _[n]_ ), so _x ≡_ _y_ (mod 2 _[n]_ ), so _a_ = _b_ . 

**Corollary** **A.3.** _The_ _following_ _are_ _equivalent._ _(i)_ _U_ _is_ _a_ _solenoidal_ _bijection._ _(ii)_
_U_ _is_ _a_ _solenoidal_ _homeomorphism._ _(iii)_ _U_ _is_ _a_ 2 _-adic_ _isometry._


_U_ is a 2 **-adic** **isometry** if _|U_ ( _x_ ) _−_ _U_ ( _y_ ) _|_ 2 = _|x −_ _y|_ 2.


_Proof._ (i) = _⇒_ (iii). _U_ is solenoidal so _|U_ ( _x_ ) _−_ _U_ ( _y_ ) _|_ 2 _≤|x −_ _y|_ 2. On the other
hand, by Lemma A.1, _U_ is an inverse limit; and _U_ is a bijection, so _|U_ ( _x_ ) _−_ _U_ ( _y_ ) _|_ 2 _≥_
_|x −_ _y|_ 2 by Lemma A.2(i = _⇒_ iii).

(iii) = _⇒_ (ii). Since _|U_ ( _x_ ) _−_ _U_ ( _y_ ) _|_ 2 _≤|x −_ _y|_ 2, _U_ is solenoidal. By Lemma
A.1, _U_ is an inverse limit; by Lemma A.2(iii = _⇒_ i), _U_ is a bijection. Since
_|U_ ( _x_ ) _−_ _U_ ( _y_ ) _|_ 2 _≥|x −_ _y|_ 2, _U_ _[−]_ [1] is solenoidal. Finally, solenoidal implies continuous.



(ii) = _⇒_ (i). Immediate. 

14 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


Appendix B. Functions Solenoidally Conjugate to the Shift


For any two solenoidal bijections _V_ 0 _, V_ 1 define _UV_ 0 _,V_ 1 : **Z** 2 _→_ **Z** 2 by



_U_ ( _x_ ) =




- _V_ 0( _x/_ 2) if _x ≡_ 0 (mod 2),

_V_ 1(( _x −_ 1) _/_ 2) if _x ≡_ 1 (mod 2).



For example, take _V_ 0( _x_ ) = _x_ and _V_ 1( _x_ ) = _ax_ + ( _a_ + _b_ ) _/_ 2; then _UV_ 0 _,V_ 1 is the _ax_ + _b_
function.

In this appendix we show that a map is solenoidally conjugate to the 2-adic shift
map _S_ —i.e., conjugate to _S_ by a solenoidal bijection—if and only if it is of the
form _UV_ 0 _,V_ 1.


**Lemma** **B.1.** _Let_ _V_ _be_ _a_ _solenoidal_ _bijection._ _If_ _z_ _≡_ _w_ (mod 2 _[m][−]_ [1] ) _then_ _V_ ( _z_ ) _≡_
_V_ ( _w_ ) + _z −_ _w_ (mod 2 _[m]_ ) _._


_Proof._ If _z_ _≡_ _w_ (mod 2 _[m]_ ) then _V_ ( _z_ ) _≡_ _V_ ( _w_ ) (mod 2 _[m]_ ).

If _z_ _≡_ _w_ + 2 _[m][−]_ [1] (mod 2 _[m]_ ) then still _V_ ( _z_ ) _≡_ _V_ ( _w_ ) (mod 2 _[m][−]_ [1] ). By Corollary A.3, _V_ is an isometry, so if _V_ ( _z_ ) _≡_ _V_ ( _w_ ) (mod 2 _[m]_ ) then _z_ _≡_ _w_ (mod 2 _[m]_ ),
contradiction. Thus _V_ ( _z_ ) _≡_ _V_ ( _w_ ) + 2 _[m][−]_ [1] (mod 2 _[m]_ ). 

**Lemma** **B.2.** _Set_ _U_ = _UV_ 0 _,V_ 1 _._ _Fix_ _m_ _≥_ 1 _._ _If_ _y_ _≡_ _x_ + 2 _[m]_ _e_ (mod 2 _[m]_ [+1] ) _then_
_U_ ( _y_ ) _≡_ _U_ ( _x_ ) + 2 _[m][−]_ [1] _e_ (mod 2 _[m]_ ) _._


_Proof._ Put _b_ = _x_ mod 2; then _U_ ( _x_ ) = _Vb_ ( _S_ ( _x_ )). Also _U_ ( _y_ ) = _Vb_ ( _S_ ( _y_ )), since _y_ _≡_
_x_ (mod 2). We have _S_ ( _y_ ) _≡_ _S_ ( _x_ ) + 2 _[m][−]_ [1] _e_ (mod 2 _[m]_ ); by Lemma B.1, _Vb_ ( _S_ ( _y_ )) _≡_
_Vb_ ( _S_ ( _x_ )) + 2 _[m][−]_ [1] _e_ (mod 2 _[m]_ ). 

**Lemma** **B.3.** _Set_ _U_ = _UV_ 0 _,V_ 1 _._ _Fix_ _m_ _≥_ _j_ _≥_ 1 _._ _If_ _y_ _≡_ _x_ + 2 _[m]_ _e_ (mod 2 _[m]_ [+1] ) _then_
_U_ _[j]_ ( _y_ ) _≡_ _U_ _[j]_ ( _x_ ) + 2 _[m][−][j]_ _e_ (mod 2 _[m][−][j]_ [+1] ) _._


_Proof._ Lemma B.2 and induction on _j_ . 

**Lemma** **B.4.** _Set_ _U_ = _UV_ 0 _,V_ 1 _._ _Fix_ _m_ _≥_ 1 _._ _If_ _y_ _≡_ _x_ + 2 _[m]_ _e_ (mod 2 _[m]_ [+1] ) _then_
_U_ _[m]_ ( _y_ ) _≡_ _U_ _[m]_ ( _x_ ) + _e_ (mod 2) _._


_Proof._ Lemma B.3 with _j_ = _m_ . 

**Lemma** **B.5.** _Set_ _U_ = _UV_ 0 _,V_ 1 _._ _Fix_ _b_ 0 _, b_ 1 _, b_ 2 _, . . ._ _∈{_ 0 _,_ 1 _}._ _Define_ _x_ 0 = 0 _and_
_xm_ +1 = _xm_ + 2 _[m]_ ( _bm −_ _U_ _[m]_ ( _xm_ )) _._ _Then_ _y_ _≡_ _xm_ (mod 2 _[m]_ ) _if_ _and_ _only_ _if_ _U_ _[i]_ ( _y_ ) _≡_
_bi_ (mod 2) _for_ 0 _≤_ _i < m._


_Proof._ We induct on _m_ . For _m_ = 0 there is nothing to prove.

Say _y_ _≡_ _xm_ +1 (mod 2 _[m]_ [+1] ). Then _y_ _≡_ _xm_ + 2 _[m]_ ( _bm_ _−_ _U_ _[m]_ ( _xm_ )) (mod 2 _[m]_ [+1] );
by Lemma B.4, _U_ _[m]_ ( _y_ ) _≡_ _U_ _[m]_ ( _xm_ ) + _bm_ _−_ _U_ _[m]_ ( _xm_ ) = _bm_ (mod 2). Also _y_ _≡_
_xm_ (mod 2 _[m]_ ), so by the inductive hypothesis _U_ _[i]_ ( _y_ ) _≡_ _bi_ (mod 2) for 0 _≤_ _i < m_ .

Conversely, say _U_ _[i]_ ( _y_ ) _≡_ _bi_ (mod 2) for 0 _≤_ _i_ _≤_ _m_ . By the inductive hypothesis
_y_ _≡_ _xm_ (mod 2 _[m]_ ). Write _y_ = _xm_ +2 _[m]_ _e_ . Then _bm_ _≡_ _U_ _[m]_ ( _y_ ) _≡_ _U_ _[m]_ ( _xm_ )+ _e_ (mod 2)
by Lemma B.4. Thus _y_ _≡_ _xm_ + 2 _[m]_ ( _bm −_ _U_ _[m]_ ( _xm_ )) = _xm_ +1 (mod 2 _[m]_ [+1] ). 
**Theorem** **B.1.** _Set_ _U_ = _UV_ 0 _,V_ 1 _._ _Define_ _Q_ ( _x_ ) = [�] _m_ _[∞]_ =0 [(] _[U][ m]_ [(] _[x]_ [)] [mod 2)2] _[m][.]_ _[Then]_

_Q_ _is_ _a_ _solenoidal_ _bijection,_ _and_ _U_ = _Q_ _[−]_ [1] _◦_ _S ◦_ _Q._


Thus any map of the form _UV_ 0 _,V_ 1 is solenoidally conjugate to _S_ . (See Theorem
B.2 below for the converse.) _Q_ _[−]_ [1] generalizes the _ax_ + _b_ conjugacy map.


THE 3 _x_ + 1 CONJUGACY MAP 15


_Proof._ Injective: Say _Q_ ( _y_ ) = _Q_ ( _x_ ). Define _bm_ = _U_ _[m]_ ( _x_ ) mod 2; then _U_ _[m]_ ( _y_ ) _≡_
_U_ _[m]_ ( _x_ ) _≡_ _bm_ (mod 2). Next define _x_ 0 = 0 and _xm_ +1 = _xm_ + 2 _[m]_ ( _bm_ _−_ _U_ _[m]_ ( _xm_ )).
By Lemma B.5, _y_ _≡_ _xm_ (mod 2 _[m]_ ) and _x_ _≡_ _xm_ (mod 2 _[m]_ ). Thus _y_ _≡_ _x_ (mod 2 _[m]_ )
for every _m_ ; i.e., _y_ = _x_ .

Solenoidal: Say _y_ _≡_ _x_ (mod 2 _[n]_ ). Define _bm_ = _U_ _[m]_ ( _x_ ) mod 2, _x_ 0 = 0, and
_xm_ +1 = _xm_ + 2 _[m]_ ( _bm_ _−_ _U_ _[m]_ ( _xm_ )). Then _x_ _≡_ _xn_ (mod 2 _[n]_ ) by Lemma B.5, so
_y_ _≡_ _xn_ (mod 2 _[n]_ ); by Lemma B.5 again, _U_ _[m]_ ( _y_ ) _≡_ _bm_ (mod 2) for 0 _≤_ _m < n_ . Thus
_Q_ ( _y_ ) _≡_ _Q_ ( _x_ ) (mod 2 _[n]_ ).

Surjective: Given _b_ = [�] _i_ _[∞]_ =0 _[b][i]_ [2] _[i]_ [with] _[ b][i]_ _[∈{]_ [0] _[,]_ [ 1] _[}]_ [, define] _[ x]_ [0] [= 0 and] _[ x][m]_ [+1] [=] _[ x][m]_ [+]

2 _[m]_ ( _bm −_ _U_ _[m]_ ( _xm_ )). Since _xm_ +1 _≡_ _xm_ (mod 2 _[m]_ ) the sequence _x_ 1 _, x_ 2 _, . . ._ converges
to a 2-adic limit _y_, with _y_ _≡_ _xm_ (mod 2 _[m]_ ). By Lemma B.5, _U_ _[m]_ ( _y_ ) _≡_ _bm_ (mod 2)
for all _m_ . Thus _Q_ ( _y_ ) = _b_ .

Finally, it is immediate from the definition of _Q_ that _Q ◦_ _U_ = _S ◦_ _Q_ .  

**Theorem** **B.2.** _Let_ _Q_ _be_ _a_ _solenoidal_ _bijection._ _Define_ _U_ = _Q_ _[−]_ [1] _◦_ _S_ _◦_ _Q._ _Then_
_U_ = _UV_ 0 _,V_ 1 _for_ _some_ _solenoidal_ _bijections_ _V_ 0 _, V_ 1 _._

_Proof._ If _Q_ (0) is even then _Q_ _[−]_ [1] ( _x_ ) _≡_ _x_ (mod 2) for all _x_ ; so write



_Q_ _[−]_ [1] ( _x_ ) =




- 2 _W_ 0( _x/_ 2) if _x ≡_ 0 (mod 2),

1 + 2 _W_ 1(( _x −_ 1) _/_ 2) if _x ≡_ 1 (mod 2).



Then _W_ 0 _, W_ 1 are solenoidal bijections, and _U_ = _UV_ 0 _,V_ 1 where _Vi_ = _Q ◦_ _Wi_ .

Similarly, if _Q_ (0) is odd then _Q_ _[−]_ [1] ( _x_ ) _≡−_ 1 _−_ _x_ (mod 2) for all _x_ ; so write



_Q_ _[−]_ [1] ( _x_ ) =




- 1 + 2 _W_ 0( _x/_ 2) if _x ≡_ 0 (mod 2),

2 _W_ 1(( _x −_ 1) _/_ 2) if _x ≡_ 1 (mod 2).



Again _W_ 0 _, W_ 1 are solenoidal bijections, and _U_ = _UV_ 0 _,V_ 1 where _Vi_ = _Q ◦_ _Wi_ . 

References


1. E. Akin, _Why_ _is_ _the_ 3 _x_ + 1 _problem_ _so_ _hard?_, to appear, Math. Magazine.
2. D. J. Bernstein, _A_ _non-iterative_ 2 _-adic_ _statement_ _of_ _the_ 3 _x_ +1 _conjecture_, Proc. Amer. Math.
Soc. **121** (1994), 405–408.
3. M. Boyle, J. Franks, B. Kitchens, _Automorphisms_ _of_ _one-sided_ _subshifts_ _of_ _finite_ _type_, Ergod.
Th. Dyn. Sys. **10** (1990), 421–449.
4. R. E. Crandall, _On_ _the_ _‘_ 3 _x_ + 1 _’_ _problem_, Math. Comp. **32** (1978), 1281–1292.
5. Z. Franco, C. Pomerance, _On_ _a_ _conjecture_ _of_ _Crandall_ _concerning_ _the_ _QX_ + 1 _problem_, to
appear, Math. Comp. **49** (1995).
6. G. Hedlund, _Endomorphisms_ _and_ _automorphisms_ _of_ _the_ _shift_ _dynamical_ _system_, Math. Systems Theory **3** (1969), 320–375.
7. E. Heppner, _Eine_ _Bemerkung_ _zum_ _Hasse-Syracuse_ _Algorithmus_, Arch. Math. **31** (1978), 317–
320.
8. J. C. Lagarias, _The_ 3 _x_ + 1 _problem_ _and_ _its_ _generalizations_, Amer. Math. Monthly **92** (1985),
3–23.
9. J. C. Lagarias, _The_ _set_ _of_ _rational_ _cycles_ _for_ _the_ 3 _x_ + 1 _problem_, Acta Arithmetica **56** (1990),
33–53.
10. H. M¨uller, _Das_ _‘_ 3 _n_ + 1 _’_ _Problem_, Mitteilungen der Math. Ges. Hamburg **12** (1991), 231–251.
11. H. M¨uller, _Uber_ _[¨]_ _eine_ _Klasse_ 2 _-adischer_ _Funktionen_ _im_ _Zussamenhang_ _mit_ _dem_ _“_ 3 _x_ + 1 _”-_
_Problem_, Abh. Math. Sem. Univ. Hamburg **64** (1994), 293–302.
12. R. P. Steiner, _On_ _the_ _“QX_ + 1 _problem,”_ _Q_ _odd,_ _I,_ _II_, Fibonacci Quart. **19** (1981), 285–288,
293–296.


Department of Mathematics, University of California, Berkeley, CA 94720

_Current_ _address_ : Department of Mathematics, Statistics, and Computer Science, The University of Illinois at Chicago, Chicago, IL 60607–7045


16 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS


_E-mail_ _address_ : `djb@math.uic.edu`


AT&T Bell Laboratories, Murray Hill, NJ 07974

_E-mail_ _address_ : `jcl@research.att.com`


