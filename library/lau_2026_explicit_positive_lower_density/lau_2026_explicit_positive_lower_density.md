**EXPLICIT** **POSITIVE** **LOWER** **DENSITY** **FOR** **THE** **COLLATZ** **CONJECTURE**


KENNY LAU


Abstract. Lech Mazur proved that a positive proportion of integers _n_ reach 1 under the Collatz
map in at most 10 _._ 46 log _n_ steps. We give a quantitative refinement of his construction. For every

_N_, at least _⌊N/_ 2 [2][2163] _⌋_ odd positive integers _n_ _<_ _N_ reach 1 within 10 _._ 46 log _n_ ordinary steps and

3 _._ 4881 log _n_ accelerated steps. We also obtain results for paths that include any prescribed integer
_t_ not divisible by 3. AxiomProver was used to obtain and formalize this result in Lean.


1. Introduction


For a positive integer _n_, define the Collatz map _T_ ( _n_ ) with the rule



_T_ ( _n_ ) =




- _n/_ 2 _,_ _n_ even
3 _n_ + 1 _,_ _n_ odd _[.]_



**Conjecture** **1.1** (Collatz) **.** _Every_ _positive_ _integer_ _n_ _reaches_ 1 _under_ _finitely_ _many_ _iterations_ _of_ _T_ _._


For example, using the starting value 17 we obtain the orbit


17 _→_ 52 _→_ 26 _→_ 13 _→_ 40 _→_ 20 _→_ 10 _→_ 5 _→_ 16 _→_ 8 _→_ 4 _→_ 2 _→_ 1 _._


The Collatz map can be accelerated by focusing on only the odd values in an orbit. Given an
odd number _n_, the next step 3 _n_ + 1 is even, and then we keep dividing by 2 until we reach an odd
value. In other words, the next odd number in the orbit after _n_ is

_S_ ( _n_ ) := [3] _[n]_ [ + 1]

2 _[a]_

where _a_ = ord2(3 _n_ + 1) is the exponent in the highest power of 2 that divides 3 _n_ + 1. _S_ here is
called the Syracuse map, or the accelerated Collatz map. For example, using the same starting
value 17, the accelerated orbit is now


17 _→_ 13 _→_ 5 _→_ 1


which picks out precisely the odd numbers from the original unaccelerated orbit.

Our main result establishes an _explicit_ _positive_ _density_ of starting values that reach 1, with
explicit control on number of steps:

**Corollary** **1.2.** _Let_ _DA_ = 2 [2][2163] _._ _Then,_ _for_ _every_ _N_ _,_ _at_ _least_ _⌊N/DA⌋_ _odd_ _starting_ _values_ _n < N_

_reach_ 1 _within_ _⌊_ 10 _._ 46 log _n⌋_ _ordinary_ _steps_ _and_ _⌊_ 3 _._ 4881 log _n⌋_ _accelerated_ _steps._


We obtain this as a corollary of a more general theorem, which we also prove in this paper:

**Theorem** **1.3.** _Let_ _t_ _be_ _a_ _positive_ _integer_ _not_ _divisible_ _by_ 3 _,_ _and_ _let_ _c_ ( _t_ ) = _t_ _[−]_ [25] _[/]_ [11] _DA_ _[−]_ [1] _[.]_ _[Then,]_ _[for]_

_every_ _N_ _,_ _at_ _least_ _⌊c_ ( _t_ ) _N_ _⌋_ _odd_ _starting_ _values_ _n < N_ _reach_ _t_ _within_ _⌊_ 10 _._ 46 log( _n/t_ ) _⌋_ _ordinary_ _steps_
_using_ _the_ _Collatz_ _map_ _and_ _reach_ _the_ _odd_ _part_ _of_ _t_ _within_ _⌊_ 3 _._ 4881 log( _n/t_ ) _⌋_ _accelerated_ _steps_ _using_
_the_ _Syracuse_ _map._


_Remark_ 1.4 _._ If _t_ is additionally odd, i.e. gcd( _t,_ 6) = 1, then we can replace “the odd part of _t_ ” with

just _t_ .


2020 _Mathematics_ _Subject_ _Classification._ Primary 11B83; Secondary 37P99, 60G50.
_Key_ _words_ _and_ _phrases._ Collatz conjecture, arithmetic dynamics.


1


2 KENNY LAU


_Remark_ 1.5 _._ We require _t_ to be not divisible by 3 because otherwise the only starting values that

reach _t_ are 2 _[k]_ _t_, which has density 0.


As a corollary of the main result, we obtain a conditional theorem:


**Corollary** **1.6.** _If_ _the_ _Collatz_ _conjecture_ _holds_ _for_ _almost_ _all_ _positive_ _integers,_ _then_ _it_ _is_ _universally_
_true._ _More_ _precisely,_ _if_ _we_ _have_



lim
_X→∞_



# _{_ 1 _≤_ _n ≤_ _X_ _| Collatz_ _is_ _true_ _for_ _n}_

= 1 _,_
_X_



_then_ _the_ _Collatz_ _Conjecture_ _is_ _true._


_Proof._ Assume that almost all starting values reach 1. Now let _t_ be a starting value that does not
reach 1. If _t_ is divisible by 3, then after consecutive even steps followed by one odd step, _t_ will not
be divisible by 3. By the main theorem, a positive density of starting values reach _t_, which implies
they do not reach 1, and hence it is not true that almost all starting values reach 1. 

We briefly describe some historical notes about the Collatz conjecture. Krasikov and Lagarias

[5] proved that at least _X_ [0] _[.]_ [84] integers below _X_ reach 1, for sufficiently large _X_ . Tao [9] proved
that, for any function _f_ tending to infinity, for almost every starting value _n_, the Collatz orbit of
_n_ eventually falls under _f_ ( _n_ ). Here “almost every” is in the sense of logarithmic density.

From Tao’s proof it follows that if _t_ is sufficiently large then a positive logarithmic density, namely
1 _−_ _CT_ (log _t_ ) _[−][c][t]_, of starting values eventually reach some value below _t_ . We remark that using the
proofs in this paper, the constants can be determined explicitly, but this is out of the scope of this
paper. Then Mazur [7] proved:


**Theorem** **1.7.** _There_ _exist_ _X_ 0 _and_ _c_ _>_ 0 _with_ _the_ _property_ _that_ _for_ _every_ _X_ _≥_ _X_ 0 _,_ _at_ _least_ _cX_
_starting_ _values_ _n < X_ _reach_ 1 _within_ 10 _._ 46 log _n_ _steps._


The pair of constants ( _X_ 0 _, c_ ) is not explicitly specified in Mazur’s proof, but Appendix B reconstructs their values to be




_,_ _DM_ = 2 [2][22222173]



( _X_ 0 _, c_ ) =




_DM_ _, DM_ _[−]_ [1]



_._ (1.1)



Mazur also proved [6] that, more generally, for any prescribed target _t_ with 3 ∤ _t_, a positive
proportion of integers eventually reach _t_, without a bound on the number of steps. Shaik [8],
building on Mazur’s construction, obtains a positive proportion reaching 1 within _c_ log _n_ steps for
every _c >_ 3 _/_ log(4 _/_ 3) _≈_ 10 _._ 428.

The paper is organized as follows: Section 2 provides a summary of the main argument in
Sections 3–8. Then Sections 9–14 establishes a key Fourier bound, while Sections 15 and 16 provide
key estimates. Then Appendices A and B contain numerical computations, Appendix C produces
the formal Lean certificate, and Appendix D declares the AI usage in this paper.


2. Outline of the proof


We provide a high-level overview of the argument in this paper. Recall that we require 3 ∤ _t_
(Remark 1.5). We now further assume that:


_t_ is odd (H1)


We will explain the minor modification to the argument for even _t_ in Section 2.5.3.


2.1. **Preliminaries.** We outline some basic facts about the Collatz problem.


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 3



2.1.1. _The_ _random_ _model._ Recall that the Syracuse map _S_, which is the accelerated Collatz map,
sends an odd number _n_ to [3] _[n]_ 2 [+1] _[a]_ where _a_ = ord2(3 _n_ +1). Given a random even number, there is a [1] 2

chance that it is exactly divisible by 2 once, then a [1] [that] [it] [is] [exactly] [divisible] [by] [2] [twice,]

4 [chance]
and so on. Therefore, _a_ can be modeled by a geometric random variable _A_ where P( _A_ = _a_ ) = 2 _[−][a]_ .
The average value of _a_ is



2 [+1] _[a]_ where _a_ = ord2(3 _n_ +1). Given a random even number, there is a [1] 2



_a_ 2 _[−][a]_ = 2 _._



E( _A_ ) =



_∞_




_a_ =1



2.1.2. _The_ _heuristic_ _number_ _of_ _steps._ Since the expected value of _a_ is 2, heuristically the Syracuse
map is expected to send _n_ to [3] _[n]_ [+1] _≈_ [3] [This] [means] [that] _[n]_ [should] [reach] [1] [in] [about]

2 [2] 4 _[n]_ [.]

log4 _/_ 3( _n_ ) _≈_ 3 _._ 476 log _n_


accelerated steps using the Syracuse map. Since each Syracuse application with _a_ corresponds to
_a_ + 1 ordinary steps using the Collatz map, and the expected value of _a_ is 2, this means that _n_
should reach 1 in about

(2 + 1) log4 _/_ 3( _n_ ) _≈_ 10 _._ 428 log _n_
ordinary steps. More generally, if we want _n_ to reach _t_ instead, then heuristically that would take
3 _._ 476 log _[n]_ [steps] [and] [10] _[.]_ [428 log] _[n]_ [steps.]
_t_ [accelerated] _t_ [ordinary]


2.2. **First** **reduction:** **lower** **bound** **for** **total** **weight** **of** **words** **landing** **in** **a** **window.** In
this section we explain the backward tree model and reduce the goal to obtaining a lower bound
for the total weight of the words that result in a starting value in the window [ _X,_ 32 _X_ ).


2.2.1. _Walking_ _backwards._ Instead of following the Syracuse map _S_ forwards, we analyze the preimages under _S_, in order to construct a large set of sources that will reach the given target _t_ .

Suppose _S_ ( _n_ _[′]_ ) = _n_ for some odd _n_ and _n_ _[′]_ . We know that for some _a ∈_ N _>_ 0 we have




[+1] _≈_ [3]

2 [2] 4




[This] [means] [that] _[n]_ [should] [reach] [1] [in] [about]
4 _[n]_ [.]



_n_ = [3] _[n][′]_ [ + 1] _,_

2 _[a]_



which is equivalent to



_n_ _[′]_ = [2] _[a][n][ −]_ [1]



_._
3



This parametrizes the solutions _n_ _[′]_ given _n_ in terms of _a_, provided the expression gives an integer.

The set of valid solutions depends on the residue class of _n_ modulo 6. If _n_ _≡_ 1 (mod 6), then
the valid solutions are given by _a_ = 2 _,_ 4 _,_ 6 _, · · ·_ . For example,

_S_ _[−]_ [1] (7) = _{_ 9 _,_ 37 _,_ 149 _,_ 597 _,_ 2389 _, · · · }._


If _n ≡_ 5 (mod 6), then the valid solutions are given by _a_ = 1 _,_ 3 _,_ 5 _, · · ·_ . For example,

_S_ _[−]_ [1] (11) = _{_ 7 _,_ 29 _,_ 117 _,_ 469 _,_ 1877 _, · · · }._


Finally, if _n ≡_ 3 (mod 6) then there are no valid solutions.


2.2.2. _Letters_ _and_ _words._ Consider the Syracuse orbit 11 _→_ 17 _→_ 13 _→_ 5 _→_ 1. The values of _a_ in
each step are (1 _,_ 2 _,_ 3 _,_ 4). So if we want to start from the target 1 and describe the path backwards
to reach the source 11, we would write _w_ = (4 _,_ 3 _,_ 2 _,_ 1), which we call a _word_ . Each component is
called a _letter_ . The example word here has 4 letters.

As we have seen in Section 2.2.1, not all words correspond to valid integer-valued sources, but if
the resulting source is an integer, then all of the intermediate steps are integers (Remark 3.1).


2.2.3. _Number_ _of_ _steps._ Given a word _w_ = ( _a_ 1 _, · · ·_ _, ad_ ), we define its _degree_ to be


deg( _w_ ) := _a_ 1 + _· · ·_ + _ad._


We also denote by _|w|_ the _length_ of the word, which is _d_ . The constructed source then takes _|w|_

accelerated steps to reach the target _t_, and _|w|_ + deg( _w_ ) ordinary steps (Section 3).


4 KENNY LAU


2.2.4. _Weight._ A backward step dictated by the letter _a_ causes the value to be multiplied by approximately [2] _[a]_ [As] [a] [result,] [if] [we] [go] [backwards] [through] [the] [whole] [word] _[w]_ [,] [then] [the] [value] [will]

3 [.]
be multiplied by approximately 3 _[−|][w][|]_ 2 [deg(] _[w]_ [)] . For the example in Section 2.2.2, we verify that
11 _≈_ 3 _[−]_ [4] 2 [4+3+2+1] _≈_ 12 _._ 642. In fact this will always be an overestimate.
We now define the _weight_ of a word _w_ to be

wt( _w_ ) := 3 _[|][w][|]_ 2 _[−]_ [deg(] _[w]_ [)] _,_


which is the reciprocal of the previous value, so that the source is approximately the target divided
by wt( _w_ ). We always have

wt( _w_ ) _≤_ _[t]_

_s_
where _t_ is the target and _s_ is the source.


2.2.5. _Window_ _and_ _reduction._ To obtain the bound in the main theorem, we consider the window

[ _X,_ 32 _X_ ) and try to construct many sources that land in the window. If _t_ is not part of a cycle,
then two different words cannot produce the same source (Lemma 3.3), so the problem reduces to
a count of words. We record this constraint as an explicit hypothesis:


_t_ is not part of a cycle. (H2)

Given the target _t_ and a valid word _w_ with source _s ∈_ [ _X,_ 32 _X_ ), we have wt( _w_ ) _≤_ _[t]_ _t_ [which]

_s_ _[≤]_ _X_ [,]
implies

_X_

_t_ [wt(] _[w]_ [)] _[ ≤]_ [1] _[.]_

Summing this over all valid words whose source lands in [ _X,_ 32 _X_ ), we obtain that the count of such
words is at least _X/t_ times the total weight _βX_ ( _t_ ) of these words, which is (3.3).

Therefore, the main theorem reduces to obtaining an (explicit) constant lower bound of _βX_ ( _t_ ),
with control over the lengths and degrees of the words, in view of Section 2.2.3.


2.3. **A** **mixing** **lemma.** In this section we explain an important lemma that relates to the stability
of the set of valid words across different lengths.


2.3.1. _Residue_ _and_ _offset._ Consider words of length 3, with target _t_ . Say the word is ( _a_ 1 _, a_ 2 _, a_ 3).
This word is valid iff the source is an integer, where we recall the source is given by

[2] _[a]_ [2] [2] _[a]_ [1] 3 _[ t][−]_ [1] _−_ 1
2 _[a]_ [3] 3 _−_ 1 = [2] _[a]_ [1][+] _[a]_ [2][+] _[a]_ [3] _[t][ −]_ [2] _[a]_ [2][+] _[a]_ [3] _[−]_ [2] _[a]_ [3] _[·]_ [ 3] _[ −]_ [9] _._
3 27

Noting that 2 is invertible modulo any power of 3, we conclude that this is an integer iff

_t ≡_ 2 _[−][a]_ [1] + 2 _[−][a]_ [1] _[−][a]_ [2] _·_ 3 + 2 _[−][a]_ [1] _[−][a]_ [2] _[−][a]_ [3] _·_ 9 (mod 27) _._


Generalizing this, we can define the offset off( _w_ ) of a word _w_ = ( _a_ 1 _, · · ·_ _, ad_ ) to be

off( _w_ ) := 2 _[−][a]_ [1] + 2 _[−][a]_ [1] _[−][a]_ [2] _·_ 3 + _· · ·_ + 2 _[−][a]_ [1] _[−···−][a][d]_ 3 _[d][−]_ [1]


so that _w_ is valid iff _t_ _≡_ off( _w_ ) (mod 3 _[|][w][|]_ ), which is Remark 3.1. Furthermore, given any _q_ _∈_ N,
we denote by off _q_ ( _w_ ) the residue of off( _w_ ) in Z _/_ 3 _[q]_ Z.


2.3.2. _Residue_ _density._ Recall our probabilistic model where each letter is modeled by a random
variable _A_ with P( _A_ = _a_ ) = 2 _[−][a]_ . We form random words _W_ by combining independent letters. The
probability of a particular word being chosen is P( _W_ = _w_ ) = 2 _[−]_ [deg(] _[w]_ [)], so wt( _w_ ) = 3 _[|][w][|]_ P( _W_ = _w_ ).

Consider the distribution of off _d_ ( _W_ ) _∈_ Z _/_ 3 _[d]_ Z, i.e. the residue of the offset of a random word.
Define the _residue_ _density_ _ρd_ ( _y_ ) := 3 _[d]_ P(off _d_ ( _W_ ) = _y_ ) for _y_ _∈_ Z _/_ 3 _[d]_ Z. This value coincides with the
total weight of length- _d_ words that are valid for _t_ (see (3.5)):






_w_



wt( _w_ ) _·_ 1off _d_ ( _w_ )= _t_ =






_w_



3 _[d]_ P( _W_ = _w_ ) _·_ 1off _d_ ( _w_ )= _t_ = 3 _[d]_ P(off _d_ ( _W_ ) = _t_ ) = _ρd_ ( _t_ ) _._


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 5


2.3.3. _Mixing._ The residue density _ρd_ depends on _d_ and could differ wildly across different _d_ . However, we have a _fine-scale_ _mixing_ lemma, in the sense of Tao [9], which states that for large enough
_d_, the residue density _ρd_ is, on average over residues, well approximated by _ρm_ for much smaller _m_ .
More precisely,



3 _[−][d]_ 

_y∈_ Z _/_ 3 _[d]_ Z



_|ρd_ ( _y_ ) _−_ _ρm_ ( _y_ mod 3 _[m]_ ) _| ≤_ 2 [96] _m_ _[−]_ [1] _[.]_ [45] log _m_



for any _d ≥_ _m ≥_ 2 [80], and the same average is also at most 2 [365] _m_ _[−]_ [1] _[.]_ [8693] log _m_ . The first bound has
the smaller constant and is used for the propagation estimate below, and the second has the larger
exponent and is used for the census inequality. They come from two Fourier bounds with different
parameters. This is Proposition 4.1, proved in Section 4.


2.4. **Constructing** **a** **large** **family** **of** **words.** Recall we need a constant lower bound of the total
weight _βX_ ( _t_ ) of words whose source lands in [ _X,_ 32 _X_ ), so we need a controlled way to construct
many such words to satisfy this constraint.


2.4.1. _Growing_ _the_ _family_ _generation_ _by_ _generation._ We construct a family _Lj_ of words generation
by generation (Section 5). _L_ 0 consists of only the empty word. At generation _j_, we take every word
in the previous generation, and extend it by every element of a yet to be constructed set FC( _δj, Rj_ ).
We then keep the words _w_ that are valid for the target _t_ and that additionally satisfy an unspecified

filter that among other things has the effect of forcing the inequality 0 _≤_ off( _w_ ) _≤_ [3]

4 [+2] _[−]_ [8][, whenever]
_j_ _≥_ 29.

We choose _Rj_ = 29 + _⌊j/_ 56 _⌋_ explicitly, but leave _δj_ undefined here except that _δ_ 0 = 16544 and
it behaves like 16544 _·_ 1 _._ 01 _[j]_ .

We now describe FC( _δ, R_ ), the set of _first_ _crossings_ with average length _δ_ and allowed overshoot
_R_ . For any word _w_ = ( _a_ 1 _, · · ·_ _, ad_ ), draw the word-graph ( _i,_ deg _i_ ( _w_ )) where deg _i_ ( _w_ ) := _a_ 1 + _· · ·_ + _ai_
is the partial degree. Then draw a straight line passing through ( _δ,_ 2 _δ_ ) with slope log2(3) _≈_
1 _._ 585. Chop each word off at the _first_ _crossing_ of the line, and keep the words with length in
( _δ_ _−⌊_ 3 _δ/_ 5 _⌋, δ_ + _⌊_ 3 _δ/_ 5 _⌋_ ] and overshoot _≤_ _R_ . Note that by the first crossing construction, these

words are prefix-disjoint, meaning no word is a prefix of any other word. Recall that the average
value of a letter is 2, so almost all words eventually cross the line, and the expected place of crossing
is ( _δ,_ 2 _δ_ ), so these words have expected length approximately _δ_ and expected degree approximately
2 _δ_ .


2.4.2. _Weighted_ _density._ We define the _weighted_ _density_ _Zj_ ( _t_ ) at generation _j_ (Section 5) to be



_Zj_ ( _t_ ) :=






_w∈Lj_



wt( _w_ ) _ρ⌊_ 14 _[δ][j]_ _[⌋]_ [(] _[s][w]_ [)]



where _sw_ is the source of the word _w_ from target _t_ . Recall the residue density _ρ_ represents how
well words can continue from _sw_ .


2.4.3. _Terminal_ _extension._ We now construct a family _Lj,X_ of words that will finally have sources
landing near _X_ : take every word in _Lj_ and add every extension in FC [term] _X_ ( _w, δj, Rj_ ) so that the

resulting word is valid, where FC [term] is a slight modification of FC that among other things forces
the sources to be _≥_ _X_ .

We will use a notion of _X_ being _reachable_ from _j_, which we do not define here (see Section 5),
but it roughly means that _X_ is not far away from a typical source of words in _Lj_ .


2.4.4. _Terminal_ _weighted_ _density._ We then define the _terminal_ _weighted_ _density_ _Zj,X_ [term][(] _[t]_ [)] [to] [be]



_Zj,X_ [term][(] _[t]_ [) :=]




 

_w∈Lj,X_



wt( _w_ ) _ρ⌊_ 14 _[δ][j]_ _[⌋]_ [(] _[s][w]_ [)] _[,]_



with a similar interpretation as the weighted density.


6 KENNY LAU


2.5. **Key** **estimates** **and** **the** **final** **proof.** We now state several key estimates for the quantities
above that are proved in this paper (Section 6), and explain how they lead to a proof of the main
theorem.


2.5.1. _Key_ _estimates._ The weighted density enjoys a propagation error bound from one generation
to the next. Precisely, for any _j_ _≥_ 9853, Proposition 6.1 and Corollary 6.2 state that

_|Zj_ +1( _t_ ) _−_ _Zj_ ( _t_ ) _| ≤_ 0 _._ 007584 _·_ 0 _._ 990945 _[j][−]_ [9853] + 2 _[−]_ [90] _·_ 0 _._ 995 _[j][−]_ [9853] _._ (2.1)


As a consequence, the sum of all these errors from generation 9853 onwards is less than 6 _/_ 7
(Lemma 6.3), so it suffices that the main term at that generation exceeds 6 _/_ 7 by a margin.

We indeed have a large enough main term. Precisely, let _j_ 0 := 9853 and _d_ 0 := 5 _·_ 2 [160] . This _d_ 0
is enough to dominate the subscript of every _ρ_ that appears in the definition of _Zj_ 0, so that _Zj_ 0 is
periodic with period 3 _[d]_ [0] . Because of the filter, the words of _Lj_ 0 concentrate in one residue class
modulo 3 [8], so we average over that class. The estimate we need is that the average value of _Zj_ 0( _t_ )
across the residues _t ≡_ 6275 (mod 3 [8] ) is greater than [13] [which] [is] [supplied] [by] [Proposition] [6.7:]

15 [,]



1  3 _[d]_ [0] _[−]_ [8]

_t∈_ Z _/_ 3 _[d]_ [0] Z
_t≡_ 6275 (mod 3 [8] )



_Zj_ 0( _t_ ) _>_ [13] 15 _[.]_ (2.2)



Now we bring _X_ into the picture, and seek a large enough bound for _X_ such that it is reachable
from some _j_ that is large enough for the estimates below. Proposition 6.9 then tells us the following:

Let _t ≥_ 2 [66176] . Then every _X_ _≥_ 2 [2][352] _t_ is reachable from some _j_ _≥_ 23000. (2.3)


This requires another hypothesis on _t_ :

_t ≥_ 2 [66176] _._ (H3)

We now provide an estimate to connect the weighted density to the terminal weighted density.
Precisely, for _j_ _≥_ 23000 and _X_ reachable from _j_, according to Proposition 6.11,

_|Zj,X_ [term][(] _[t]_ [)] _[ −]_ _[Z][j]_ [(] _[t]_ [)] _[| ≤]_ [2][169] _[ ·]_ [ 0] _[.]_ [993] _[j][.]_ (2.4)


And finally an inequality to connect the terminal weighted density to the total weight: for any
_j_ and any _X_ reachable from _j_, (6.13) provides us with the bound

_Zj,X_ [term][(] _[t]_ [)] _[ ≤]_ [2][177] _[t]_ [14] _[/]_ [11] _[β][X]_ [(] _[t]_ [) + 2] _[−]_ [32] _[.]_ (2.5)


2.5.2. _Final_ _proof._ We now combine the five estimates above. Firstly from the estimate on the
average weighted density (2.2), we know that there is some residue _y_ 0 _∈_ Z _/_ 3 _[d]_ [0] Z with

_Zj_ 0( _y_ 0) _>_ [13] 15 _[,]_

which leads to our final hypothesis on _t_ :

_t ≡_ _y_ 0 (mod 3 _[d]_ [0] ) (H4)

Now following the reachability estimate (2.3), we let _X_ _≥_ 2 [2][352] _t_, with _j_ _≥_ 23000 so that _X_ is
reachable from _j_ . This lets us use the estimate on propagation error (2.1), which tells us that the
errors from generation _j_ 0 onwards (Lemma 6.3) sum to less than [6] 7 [,] [so] [that] [we] [can] [obtain]

_Zj_ ( _t_ ) _>_ 2 _[−]_ [28] _,_


at which point the estimate on terminal weighted density (2.4) gives us

_Zj,X_ [term][(] _[t]_ [)] _[ >]_ [ 2] _[−]_ [29] _[.]_


Now the inequality linking terminal weighted density with total weight (2.5) gives us

_βX_ ( _t_ ) _>_ 2 _[−]_ [207] _t_ _[−]_ [14] _[/]_ [11] _,_


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 7


which we can substitute back into the reduction in Section 2.2.5 to obtain the count we desired,
namely that

# _{s ∈_ [ _X,_ 32 _X_ ) maps to _t} >_ 2 _[−]_ [207] _t_ _[−]_ [25] _[/]_ [11] _X,_


subject to the hypotheses (H1), (H2), (H3), (H4). This is Proposition 7.1.



2.5.3. _Discharging_ _the_ _hypotheses:_ _choosing_ _a_ _seed._ Recall the hypotheses require that _t ≥_ 2 [66176] is
odd, _t_ is not part of a cycle, and _t_ has a specific residue modulo 3 _[d]_ [0] . We now describe the process
of removing those hypotheses, which mirrors Proposition 7.3. Starting with an arbitrary _t_ with
3 ∤ _t_, we will obtain a seed _t_ 1 that satisfies the hypotheses above, with some constraints between
the seed _t_ 1 and the original target _t_ .

The seed _t_ 1 will be chosen from [2] _[a][t]_ 3 _[−]_ [1], so that _t_ 1 will reach _t_ with only one odd step at the

beginning, and the rest of the steps will be the even step where the value is divided by 2. This
discharges _t_ 1 being odd (Hypothesis (H1)). If _t_ is odd, then _t_ 1 will reach _t_ in one Syracuse step;
otherwise _t_ 1 will still reach the odd part of _t_ in one Syracuse step.

Valid choices of _a_ that make _t_ 1 an integer will always be either all the even numbers or all the
odd numbers. By modular arithmetic, these choices of _t_ 1 meet every residue class modulo any
power of 3 (Lemma 7.2). This discharges the residue requirement (Hypothesis (H4)).

The bound requirement (Hypothesis (H3)) is discharged by simply choosing a larger _a_, which
leaves us with the requirement that _t_ 1 cannot be part of a cycle (Hypothesis (H2)), which is
discharged by choosing _two_ potential candidates for _t_ 1. They both map to (the odd part of) _t_ in
one step under the Syracuse map, so they cannot both be part of a cycle.

The resulting seed _t_ 1 can be bounded in terms of _t_ using Proposition 7.3, which says that


_t_ 1 _≤_ _DAt._


2.5.4. _Final_ _proof_ _for_ _general_ _t._ Using Section 2.5.2 for the seed _t_ 1, we deduce that for _X_ _≥_ 2 [2][352] _t_ 1,
we have

# _{s ∈_ [ _X,_ 32 _X_ ) maps to _t_ 1 _} >_ 2 _[−]_ [207] _t_ _[−]_ 1 [25] _[/]_ [11] _X._

Translating this back to _t_, using the bound _t_ 1 _≤_ _DAt_, gives us that for _X_ _≥_ _DAt_, we have

# _{s ∈_ [ _X,_ 32 _X_ ) maps to _t} ≥_ _t_ _[−]_ [25] _[/]_ [11] _DA_ _[−]_ [1] _[X.]_



The exact version of this bound is Proposition 7.4. Note that there is some abuse of notation
here considering that _DA_ is a triple exponential and hence absorbs many smaller operations. This
also covers replacing _X_ with 1 [to] [align] [with] [the] [main] [theorem] [counting] [numbers] _[<]_ _[X]_ [.] [For]
32 _[X]_



_X_ _< DAt_ the count




_t_ _[−]_ [25] _[/]_ [11] _D_ _[−]_ [1]



_A_ _[X]_




in the main theorem is 0, so no lower bound on _X_ is needed.



2.6. **The** **bound** **for** **the** **number** **of** **steps.** What remains is control on the length of the words
involved, as well as their degrees (Section 8). This follows from the construction since at each
generation we pick the words at their first crossing with the line, which puts constraints on their
expected lengths and degrees.

Recall that the heuristic number of steps is 3 _._ 476 log _[n]_ _[n]_

_t_ [accelerated steps and 10] _[.]_ [428 log] _t_ [ordinary]

steps. The extra slack in the main theorem allows the bounds on step count to hold. We also use
the fact that the seed _t_ 1 is chosen to reach (the odd part of) the target _t_ in one accelerated step,
which provides a simple bound for also the number of ordinary steps for this part.



Recall that the heuristic number of steps is 3 _._ 476 log _[n]_




_[n]_
_t_ [accelerated steps and 10] _[.]_ [428 log] _t_



3. Words and residue densities


This section makes the objects of Section 2 precise: valid words, their weights and offsets, the
reduction to a lower bound for the total weight, and the residue density with its branch transfers.


8 KENNY LAU


A _word_ _w_ = ( _a_ 1 _, . . ., ad_ ) is a finite sequence of positive integers, of length _|w|_ = _d_ . It describes a
walk backwards along the Syracuse map _S_ : each letter _a_ picks the preimage (2 _[a]_ _n −_ 1) _/_ 3 of _n_ under
_S_, as in Section 2.2.1. Starting from a positive odd _n_, the _inverse_ _trajectory_ of _w_ is

_x_ 0 = _n,_ _xi_ = [2] _[a][i][x][i][−]_ [1] _[ −]_ [1] (1 _≤_ _i ≤|w|_ ) _._

3

The word is _valid_ _at_ _n_ if all _xi_ are positive odd integers. Then 3 _xi_ + 1 = 2 _[a][i]_ _xi−_ 1 with _xi−_ 1 odd, so
_S_ ( _xi_ ) = _xi−_ 1: the Collatz map _T_ takes _xi_ to _xi−_ 1 in one step _x_ _�→_ 3 _x_ + 1 followed by _ai_ halvings.
Hence the _source_ src( _w, n_ ) = _x|w|_ reaches _n_ in _|w|_ accelerated steps and _|w|_ +deg( _w_ ) ordinary steps,
where


deg _i_ ( _w_ ) = _a_ 1 + _· · ·_ + _ai,_ deg( _w_ ) = deg _|w|_ ( _w_ ) _,_



wt( _w_ ) = 3 _[|][w][|]_ 2 _[−]_ [deg(] _[w]_ [)] _,_ off( _w_ ) =



_|w|_



_i_ =1



3 _[i][−]_ [1] 2 _[−]_ [deg] _[i]_ [(] _[w]_ [)]



are the _partial_ _degrees_, the _degree_, the _weight_ and the _offset_ of _w_ . Iterating _xi−_ 1 = (3 _xi_ + 1) _/_ 2 _[a][i]_
gives the basic identity


_n_ = wt( _w_ ) src( _w, n_ ) + off( _w_ ) _,_ (3.1)


which defines src( _w, n_ ) = ( _n −_ off( _w_ )) _/_ wt( _w_ ) for every word. For a concatenation _vw_,


wt( _vw_ ) = wt( _v_ ) wt( _w_ ) _,_ off( _vw_ ) = off( _v_ ) + wt( _v_ ) off( _w_ ) _._ (3.2)


For example, _w_ = (3 _,_ 2) at _n_ = 5 gives _x_ 1 = 13 and _x_ 2 = 17, and indeed 329 _[·]_ [ 17 +] 32 [7] [= 5.]


_Remark_ 3.1 (Validity is a congruence; cf. [7, Section 2], [9, Lemma 2.1]) _._ A word _w_ is valid at a

positive odd _n_ if and only if _n ≡_ off( _w_ ) (mod 3 _[|][w][|]_ ). Indeed 2 [deg(] _[w]_ [)] off( _w_ ) is an integer, so validity
and (3.1) give the congruence. Conversely, if it holds then _x|w|_ is an integer; the forward relations
put every _xi_ in Z[1 _/_ 2] and the backward relations put it in Z[1 _/_ 3], so every _xi_ is an integer, odd
because 2 _[a][i]_ _xi−_ 1 _−_ 1 is odd, and positive.


3.1. **Distinct** **sources** **and** **the** **reduction.** To count sources through the weights of their words,
distinct words must have distinct sources; this holds unless the target lies on a cycle. A positive
odd integer _y_ is _S-periodic_ if _S_ _[◦][j]_ ( _y_ ) = _y_ for some _j_ _≥_ 1 (that is, _y_ lies on a cycle of _S_ ), where _f_ _[◦][k]_

denotes the _k_ -fold iterate of a map _f_ .


**Lemma** **3.2** (Periodic points) **.** _Let_ _y, y_ _[′]_ _be_ _positive_ _odd_ _integers._

(1) _If_ _y_ _and_ _y_ _[′]_ _are_ _S-periodic_ _and_ _S_ ( _y_ ) = _S_ ( _y_ _[′]_ ) _,_ _then_ _y_ = _y_ _[′]_ _._
(2) _If y_ _is not S-periodic,_ _then for every_ _positive_ _odd n there is_ _at most one_ _r_ _∈_ N _with S_ _[◦][r]_ ( _n_ ) =

_y._


_Proof._ For (1), let _S_ _[◦][j]_ ( _y_ ) = _y_ and _S_ _[◦][j][′]_ ( _y_ _[′]_ ) = _y_ _[′]_ with _j, j_ _[′]_ _≥_ 1; then _r_ = _jj_ _[′]_ satisfies _S_ _[◦][r]_ ( _y_ ) = _y_ and
_S_ _[◦][r]_ ( _y_ _[′]_ ) = _y_ _[′]_, so _y_ = _S_ _[◦]_ [(] _[r][−]_ [1)] ( _S_ ( _y_ )) = _S_ _[◦]_ [(] _[r][−]_ [1)] ( _S_ ( _y_ _[′]_ )) = _y_ _[′]_ . For (2), if _S_ _[◦][r]_ ( _n_ ) = _y_ = _S_ _[◦][r][′]_ ( _n_ ) with
_r_ _< r_ _[′]_, then _S_ _[◦]_ [(] _[r][′][−][r]_ [)] ( _y_ ) = _y_ . 

**Lemma** **3.3** (Distinct sources) **.** _Let n be a positive odd integer that is not S-periodic._ _Then distinct_
_words_ _valid_ _at_ _n_ _have_ _distinct_ _sources._


_Proof._ Let _w_ be valid at _n_ with source _s_ . Reading its inverse trajectory backwards from _s_, the value
before a value _x_ _[′]_ is (3 _x_ _[′]_ +1) _/_ 2 _[a]_, where _a_ is the letter between them, and this is an odd integer only
for _a_ = ord2(3 _x_ _[′]_ + 1), where ord _p_ ( _y_ ) is the exponent of the prime _p_ in _y_ . So _|w|_ and _s_ determine _w_,
and _S_ _[◦|][w][|]_ ( _s_ ) = _n_ . By Lemma 3.2(2), _s_ determines _|w|_ . 

EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 9


For real _X_ _>_ 0 and a positive odd _n_, let _βX_ ( _n_ ) be the total weight of the words valid at _n_ whose
source lies in [ _X,_ 32 _X_ ). If _n_ is not _S_ -periodic, these sources are distinct by Lemma 3.3, and each
such word has wt( _w_ ) _≤_ _n/_ src( _w, n_ ) _≤_ _n/X_ by (3.1), since off( _w_ ) _≥_ 0. Hence

# _{_ src( _w, n_ ) : _w_ valid at _n,_ src( _w, n_ ) _∈_ [ _X,_ 32 _X_ ) _} ≥_ _[X]_ (3.3)

_n_ _[β][X]_ [(] _[n]_ [)] _[.]_


3.2. **The** **random** **model** **and** **the** **residue** **density.** By Remark 3.1, the total weight of the
words of length _d_ valid at _n_ depends only on _n_ modulo 3 _[d]_ ; the random model computes it as a
function on residues. Write _Gd_ = Z _/_ 3 _[d]_ Z, call _d_ its _level_, and write [ _x_ ] _d_ _∈_ _Gd_ for the reduction of
_x_ _∈_ Z[1 _/_ 2]; a function on _Gd_ is evaluated at such _x_ through [ _x_ ] _d_ . Take independent letters with
P( _ai_ = _a_ ) = 2 _[−][a]_ for _a_ _≥_ 1, and call _W_ the resulting random word; a word _w_ occurs as a prefix of
_W_ with probability 2 _[−]_ [deg(] _[w]_ [)] . Let the _offset_ _law_ _µd_ be the probability mass function on _Gd_ of the
offset residue [off( _W≤d_ )] _d_ of the first _d_ letters, and put the _residue_ _density_

_ρd_ ( _y_ ) = 3 _[d]_ _µd_ ( _y_ ) _._ (3.4)

Write _⟨f_ _⟩d_ = 3 _[−][d]_ [ �] _y∈Gd_ _[f]_ [(] _[y]_ [)] [for] _[f]_ [:] _[G][d]_ _[→]_ [C][,] [and] [pr] _d,m_ [:] _[G][d]_ _[→]_ _[G][m]_ [(] _[m]_ _[≤]_ _[d]_ [)] [for] [reduction;] [then]

_⟨f_ _◦_ pr _d,m⟩d_ = _⟨f_ _⟩m_ and _⟨ρd⟩d_ = 1. Reduction modulo 3 _[m]_ sends _µd_ to _µm_ ( _projectivity_ ). For _d ≥_ 1
the law lives on units, since off( _W≤d_ ) _≡_ 2 _[−][a]_ [1] (mod 3). By Remark 3.1,




- wt( _w_ ) **1** [ _w_ valid at _n_ ] = _ρd_ ( _n_ ) _,_ (3.5)

_|w|_ = _d_



where **1** [ _E_ ] is 1 if the statement _E_ holds and 0 otherwise.

To average quantities such as _ρk_ (src( _w, n_ )) over the residue of _n_, we transport functions along
words as in [7, Section 2]. For a word _w_, the map _σw_ : _Gk_ _→_ _Gk_ + _|w|_, _σw_ ( _y_ ) = wt( _w_ ) _y_ + off( _w_ ), is
well-defined and injective, since its linear coefficient is 3 _[|][w][|]_ times a unit. For _f_ on _Gk_, the _branch_
_transfer_ _Twf_ on _Gk_ + _|w|_ equals wt( _w_ ) _f_ ( _y_ ) at _σw_ ( _y_ ) and zero off the image. By [7, Lemma 2.1],

_⟨Twf_ _⟩k_ + _|w|_ = 2 _[−]_ [deg(] _[w]_ [)] _⟨f_ _⟩k,_ _⟨|Twf_ _|⟩k_ + _|w|_ = 2 _[−]_ [deg(] _[w]_ [)] _⟨|f_ _|⟩k._ (3.6)


For positive odd _n_, Remark 3.1 and injectivity of _σw_ give



( _Twf_ )( _n_ ) =



�wt( _w_ ) _f_ (src( _w, n_ )) _,_ _w_ valid at _n,_
(3.7)
0 _,_ otherwise _._



By (3.2), _Twρk_ is 3 _[k]_ [+] _[|][w][|]_ times the law of the offset residue of _W≤k_ + _|w|_ restricted to the event that
_W_ begins with _w_ .


4. Mixing


This section proves the mixing lemma of Section 2 (Proposition 4.1) from the Fourier bound
(4.2), and derives the transfer estimate used by propagation and by the terminal error (Lemma 4.8).

Here _n_ denotes a level.

The Fourier bound is proved for two parameter sets, indexed by _ι ∈{_  - _,_ b _}_ (Table 1): the original
set o, whose larger exponent serves the terminal error and the census, and the bootstrap set b,
whose much smaller threshold serves propagation. Put



_A_ - = [21193]




[17] _aι_ = _Aι −_ [1]

10 _[,]_ 4




[21193] _A_ b = [17]

10000 _[,]_ 10



_n_ 0 = 2 [80] _,_ (4.1)
4 _[,]_



so _a_ - = [18693] 10000 [and] _[a]_ [b] [=] [29] 20 [.] [Theorem] [14.6,] [an] [explicit] [form] [of] [[9,] [Proposition] [1.17]] [proved] [in]

Sections 9–14, gives for each _ι_, every _n_ _≥_ 1 and every frequency _ξ_ _∈_ _Gn_ prime to 3 the _Fourier_
_bound_




- _Aι,_ _µ_ - _n_ ( _ξ_ ) = 
_y∈Gn_



_|µ_ - _n_ ( _ξ_ ) _| ≤_




- _DF_ ( _ι_ )
_n_



_µn_ ( _y_ ) _e_ _[−]_ [2] _[π]_ [i] _[ξy/]_ [3] _[n]_ _,_ (4.2)


10 KENNY LAU


with _DF_ ( _ι_ ) and _BF_ ( _ι_ ) as in Definition A.5; by Lemma A.6(3), log2 _BF_ (o) _<_ 325 _._ 7939550288 and
log2 _BF_ (b) _<_ 88 _._ 1188851177. Mixing is proved first between levels whose ratio is at most 2725
(Lemma 4.7) and then along a geometric chain of levels in ratio _c_ ch = 1000 [1079] [.] [The] [chain] [is] [summed]

exactly by the _mixing_ _profile_

M _ι_ ( _x_ ) = 18 _BF_ ( _ι_ ) _x_ _[−][a][ι]_ (c _ι_ log _x_ + d _ι_ ) + s _x_ _[−]_ [2] ( _x ≥_ _n_ 0) _,_ (4.3)

where, with z _ι_ = _c_ _[a]_ ch _[ι]_ [,]



1
c _ι_ = d _ι_ = [z] _[ι]_ [ log] _[ c]_ [ch]
z _ι −_ 1 _[,]_ (z _ι −_ 1) [2]



15 [15000000]

[2] ch _[−]_ [1] [=] 164241




[z] _[ι]_ [ log] _[ c]_ [ch] _[,]_ s = 15

(z _ι −_ 1) [2] _c_ [2] ch



164241 _[.]_



**Proposition** **4.1** (Fine-scale mixing) **.** _Let_ _ι ∈{_ - _,_ b _}._ _For_ _integers_ _n_ 0 _≤_ _m ≤_ _d,_


_⟨|ρd −_ _ρm ◦_ pr _d,m |⟩d_ _≤_ M _ι_ ( _m_ ) _._ (4.4)

_The_ _profile_ M _ι_ _is_ _nonincreasing_ _on_ [ _n_ 0 _, ∞_ ) _,_ _and_ _for_ _real_ _x ≥_ _n_ 0

Mo( _x_ ) _≤_ 126 _BF_ (o) _x_ _[−][a]_ [o] log _x_ + 105 _x_ _[−]_ [2] _≤_ 2 [365] _x_ _[−][a]_ [o] log _x,_ Mb( _x_ ) _≤_ 2 [96] _x_ _[−][a]_ [b] log _x._ (4.5)


4.1. **Tail** **estimates.** Mixing discards the random words whose partial degrees or offsets are atypical; two tail bounds control them. The first is a Chernoff bound for partial degrees.


**Lemma** **4.2** (Geometric tail) **.** _For_ _real_ t _<_ log 2 _put_ Mgeo(t) = E _e_ [t][(] _[a]_ [1] _[−]_ [2)] = _e_ _[−]_ [t] _/_ (2 _−_ _e_ [t] ) _._ _Then_
0 _≤_ log Mgeo(t) _≤_ 8t [2] _for_ _|_ t _|_ _≤_ 1 _/_ 4 _,_ _and_ log Mgeo(t) _≤_ 9t [2] _/_ 8 _for_ _|_ t _|_ _≤_ 1 _/_ 32 _._ _For_ _integers_ _d_ _≥_ 1 _and_
_real_ _x ≥_ 0 _,_



P( _|_ deg _d_ ( _W_ ) _−_ 2 _d| ≥_ _x_ ) _≤_ 2 exp




- 
_−_ min _{x_ [2] _/_ (32 _d_ ) _, x/_ 8 _}_ _._ (4.6)



_Proof._ The formula for Mgeo is a geometric series. Its logarithm has value and derivative zero at
0, and its second derivative 2 _e_ [t] _/_ (2 _−_ _e_ [t] ) [2] is nonnegative and increasing, at most 6 on _|_ t _| ≤_ 1 _/_ 4 (as
_e_ [1] _[/]_ [4] _≤_ 4 _/_ 3) and at most [496] [9] _[≤]_ [32] _[/]_ [31); Taylor’s formula gives the bounds.]

225 _[<]_ 4 [on] _[ |]_ [t] _[| ≤]_ [1] _[/]_ [32 (as] _[ e]_ [1] _[/]_ [32]
Since E _e_ [t][(deg] _[d]_ [(] _[W]_ [)] _[−]_ [2] _[d]_ [)] = Mgeo(t) _[d]_, the Cramér–Chernoff method [1, Section 2.2] for _±_ (deg _d_ ( _W_ ) _−_ 2 _d_ )
with t = min( _x/_ (16 _d_ ) _,_ 1 _/_ 4) gives (4.6) (cf. [7, Section 3.1]). 

The second bounds the offset, which has a 1 _/x_ tail.


**Lemma** **4.3** (Offset tail) **.** _For_ _every_ _n ∈_ N _and_ _real_ _x ≥_ 0 _,_ P(off( _W≤n_ ) _≥_ _x_ ) _≤_ 7 _/_ ( _x_ + 2) _._


_Proof._ First, for real _x ≥_ 5,



3 

_a≥_ 1



2 _[−][a]_ 1

(4.7)
2 _[a]_ _x_ + 5 _[≤]_ _x_ + 2 _[.]_



Indeed 3 _·_ 2 _[−][a]_ [3] _[·]_ [4] _[−][a]_ _−_ 15 _·_ 4 _[−][a]_ [summing] [with]
2 _[a]_ _x_ +5 [=] _x_ _x_ (2 _[a]_ _x_ +5) [;] [�]



_a_ [4] _[−][a]_ [=] [1] 3




[keeping] [the] [terms] _[a]_ [ = 1] _[,]_ [ 2] [of] [the]
3 [and]



subtracted series, it suffices that 2 15(18 _x_ +25) [that is 15(18] _[x]_ [ + 25)(] _[x]_ [ + 2)] _[ −]_ [32(2] _[x]_ [ + 5)(4] _[x]_ [ +]
_x_ +2 _[≤]_ 16(2 _x_ +5)(4 _x_ +5) [,]
5) = 14 _x_ [2] _−_ 45 _x −_ 50 _≥_ 0, which holds for _x ≥_ 5.
Now induct on _n_ . For _n_ = 0 the offset is 0, and 1 _≤_ 7 _/_ 2. For _x <_ 5 the bound exceeds 1. For _x ≥_ 5,
write _W≤n_ = ( _a_ ) _v_ ; then off( _W≤n_ ) = 2 _[−][a]_ (1+3 off( _v_ )), so the event is off( _v_ ) _≥_ _xa_ = (2 _[a]_ _x_ _−_ 1) _/_ 3 _≥_ 0,
where _v_ is a random word of length _n −_ 1 independent of _a_ . By the induction hypothesis and (4.7),
the probability is at most [�] _a_ [2] _[−][a]_ _xa_ 7+2 [= 21][ �] _a_ 2 _[a]_ 2 _x_ _[−]_ +5 _[a]_ _[≤]_ _x_ +27 [.] 

4.2. **From** **the** **Fourier** **bound** **to** **mixing.** For _m_ _≤_ _n_, let Av _n,m_ average a function on each
fiber of pr _n,m_, and put Osc _n,m_ ( _f_ ) = [�] _y_ _[|][f]_ [(] _[y]_ [)] _[ −]_ [Av] _[n,m][ f]_ [(] _[y]_ [)] _[|]_ [.] [A] [frequency] _[ξ]_ _[∈]_ _[G][n]_ _[factors]_ _[through]_

_Gm_ if 3 _[n][−][m]_ _| ξ_ . By projectivity, Av _n,m µn_ = 3 _[−][n]_ _ρm ◦_ pr _n,m_, so Osc _n,m_ ( _µn_ ) = _⟨|ρn −_ _ρm ◦_ pr _n,m |⟩n_ .
For _m_ _≤_ _r_ _≤_ _n_, Av _n,m_ = Av _n,m_ Av _n,r_ and projectivity identifies Osc _n,m_ (Av _n,r µn_ ) with Osc _r,m_ ( _µr_ ),
so the triangle inequality gives



7
_a_ [2] _[−][a]_ _xa_ +2 [= 21][ �]



_a_



2 _[−][a]_ 7 2 _[a]_ _x_ +5 _[≤]_ _x_ +2 [.]



4.2. **From** **the** **Fourier** **bound** **to** **mixing.** For _m_ _≤_ _n_, let Av _n,m_ average a function on each
fiber of pr _n,m_, and put Osc _n,m_ ( _f_ ) = [�] _y_ _[|][f]_ [(] _[y]_ [)] _[ −]_ [Av] _[n,m][ f]_ [(] _[y]_ [)] _[|]_ [.] [A] [frequency] _[ξ]_ _[∈]_ _[G][n]_ _[factors]_ _[through]_



Osc _n,m_ ( _µn_ ) _≤_ Osc _n,r_ ( _µn_ ) + Osc _r,m_ ( _µr_ ) _._ (4.8)


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 11


For functions on _Gn_, _∥· ∥_ 1 and _∥· ∥∞_ are the unnormalized _ℓ_ [1] and supremum norms, and _∗_ is
convolution in counting measure.


**Lemma** **4.4** (Convolution oscillation) **.** _Let_ 0 _≤_ _m_ _≤_ _n_ _be_ _integers_ _and_ Λ _≥_ 0 _._ _Suppose_ _f, ψ_ _are_
_complex-valued_ _functions_ _on_ _Gn_ _and_ _|ψ_ [�] ( _ξ_ ) _|_ _≤_ Λ _for_ _all_ _frequencies_ _that_ _do_ _not_ _factor_ _through_ _Gm._
_Then_



Osc _n,m_ ( _f_ _∗_ _ψ_ ) [2] _≤_ Λ [2] 3 _[n]_ [ �]



_|f_ ( _y_ ) _|_ [2] _._



_y_


_Proof._ This is the computation of [9, (6.10)–(6.11)]. Fiber averaging keeps exactly the Fourier
coefficients at frequencies factoring through _Gm_, so Cauchy–Schwarz and Parseval give



_∥f_ _∗_ _ψ −_ Av _n,m_ ( _f_ _∗_ _ψ_ ) _∥_ [2] 1 _[≤]_ 
_ξ_ not factoring through _Gm_



_|f_ ( _ξ_ ) _ψ_ ( _ξ_ ) _|_ [2] _≤_ Λ [2] 3 _[n]_ [ �]

[�] [�]

_y_



_|f_ ( _y_ ) _|_ [2] _._




                           

4.3. **A** **fixed** **binary** **clock.** Following [9, Section 6], we cut a random word of length _n_ where its
partial degree first exceeds a height _N_ with 2 _[N]_ [+1] just above 3 _[n]_ . The part before the cut, the _head_,
has offset determined up to few collisions, and the part after it is a fresh random word, whose offset
law inherits the Fourier bound. Throughout this subsection _n ≥_ _n_ 0 and




- _N_ +1 _−_ _h_

2




_,_ _k_ + =




- _N_ +1 + _h_

2




_,_ j = _⌈_ 2 log2 _n⌉_ _._



_N_ = _⌈n_ log2 3 _⌉−_ 1 _,_ _h_ =




- ~~�~~ 128 _n_ log _n_ - _,_ _k−_ =



(4.9)
From 1 _._ 58 _<_ log2 3 _<_ 1 _._ 585, log _n ≥_ 80 log 2 _>_ 55 and the monotonicity of (log _n_ ) _/n_ on [ _n_ 0 _, ∞_ ) one
gets

_n_
64 log _n ≤_ _h ≤_ 0 _< k−,_ 21600 _k_ + _<_ 17119 _n_ + 32400 _,_ j + 1 _<_ 3 log _n._ (4.10)
21600 _[,]_

Realize the letters _a_ 1 _, a_ 2 _, . . ._ as the waiting times between the successes of independent fair bits,
so that the partial degrees are the positions of the successes. Expose the first _N_ bits, and let _D_ be
their number of successes, at positions _s_ 1 _<_ _· · ·_ _<_ _sD_ . Each pattern of these bits has probability
2 _[−][N]_, _D_ has the binomial law with parameters _N_ and [1] [and] [given] _[D]_ [=] _[d]_ [the] [set] _[{][s]_ [1] _[, . . ., s][d][}]_ [is]
2 [,]
a uniform _d_ -subset of _{_ 1 _, . . ., N_ _}_ . For a set _C_ = _{s_ 1 _<_ _· · ·_ _<_ _sd}_ put _O_ ( _C_ ) = [�] _i≤d_ [3] _[i][−]_ [1][2] _[−][s][i]_ [;] [so]

_O_ ( _{s_ 1 _, . . ., sD}_ ) = off( _W≤D_ ). After the last exposed success the remaining waiting times are fresh
geometric variables, by memorylessness, so on _D_ _< n_, by (3.2),

off( _W≤n_ ) = _O_ ( _{s_ 1 _, . . ., sD}_ ) + 3 _[D]_ 2 _[−][N]_ off( _W≤_ _[′]_ _n−D_ [)] _[,]_ (4.11)

where _W_ _[′]_ is a random word independent of the exposed bits. Retaining _k−_ _≤_ _D_ _≤_ _k_ + _−_ 1 means
that the partial degrees first exceed _N_ at a letter in ( _k−, k_ +]; then _D_ _< n_ by (4.10). Split the head
offset into the _shells_ _I_ 0 = [0 _,_ 1) and _Ij_ = [2 _[j][−]_ [1] _,_ 2 _[j]_ ), 1 _≤_ _j_ _≤_ j, of lengths _|I_ 0 _|_ = 1 and _|Ij|_ = 2 _[j][−]_ [1] .
The _slices_ are the events _D_ = _d_, _O_ ( _{s_ 1 _, . . ., sD}_ ) _∈_ _Ij_, for _k−_ _≤_ _d ≤_ _k_ + _−_ 1 and 0 _≤_ _j_ _≤_ j; they are
disjoint. The rest has probability at most

4 _n_ _[−]_ [16] + 7 _n_ _[−]_ [2] _._ (4.12)


Indeed _D_ _< k−_ forces deg _k−_ ( _W_ ) _≥_ _N_ + 1 _≥_ 2 _k−_ + 2 _h_, and _D_ _≥_ _k_ + forces deg _k_ +( _W_ ) _≤_ _N_ _≤_ 2 _k_ + _−_
2 _h−_ 1; by (4.6) with _x_ = 2 _h_ and _k_ + _< n_, whose exponent is at least min( _h_ [2] _/_ (8 _n_ ) _, h/_ 4) _≥_ 16 log _n_ by
(4.10), each has probability at most 2 _n_ _[−]_ [16] . And _O_ ( _{s_ 1 _, . . ., sD}_ ) _≥_ 2 [j] _≥_ _n_ [2] forces off( _W≤n_ ) _≥_ _n_ [2],

of probability at most 7 _n_ _[−]_ [2] by Lemma 4.3.

For a slice let Γ _d,j_ be the measure on _Gn_ of the residue of the head offset, Γ _d,j_ ( _y_ ) = 2 _[−][N]_ # _{C_ :
_|C|_ = _d,_ _O_ ( _C_ ) _∈_ _Ij,_ [ _O_ ( _C_ )] _n_ = _y}_, and let _pd,j_ = _∥_ Γ _d,j∥_ 1 and _pd_ = P( _D_ = _d_ ). By (4.11), the
restriction of _µn_ to the slice is Γ _d,j_ _∗Ld_, where the _tail_ _law_ _Ld_ is the law of 3 _[d]_ 2 _[−][N]_ [off( _W≤_ _[′]_ _n−d_ [)]] _[n]_ [.]

**Lemma** **4.5** (Head packing) **.** _For_ _every_ _slice,_ 3 _[n]_ _∥_ Γ _d,j∥∞_ _<_ _|Ij|_ + 2 _and_ 3 _[n]_ [ �] _y_ [Γ] _[d,j]_ [(] _[y]_ [)][2] _[≤]_ [(] _[|][I][j][|]_ [ +]

2) _pd,j._


12 KENNY LAU


_Proof._ Distinct _d_ -subsets _C_ have distinct offsets _O_ ( _C_ ), since offsets determine words of a fixed
length [9, Lemma 6.2]. So the integers 2 _[N]_ _O_ ( _C_ ) in one slice are distinct and lie in an interval
of length 2 _[N]_ _|Ij|_, and at most 2 _[N]_ _|Ij|_ 3 _[−][n]_ + 1 of them lie in one residue class modulo 3 _[n]_ . Hence
3 _[n]_ Γ _d,j_ ( _y_ ) _≤|Ij|_ + 3 _[n]_ 2 _[−][N]_ _<_ _|Ij|_ + 2, as 3 _[n]_ _<_ 2 _[N]_ [+1] . The second bound follows by multiplying by
Γ _d,j_ ( _y_ ) and summing. 

The shell of the head offset is controlled by a tail bound for the offset of a uniform random subset,
the conditional form of Lemma 4.3.


**Lemma** **4.6** (Offsets of random subsets) **.** _Let_ _R_ _be_ _a_ _uniform_ _d-subset_ _of_ _{_ 1 _, . . ., N_ _[′]_ _}._

(1) _If_ _N_ _[′]_ _≥_ 2 _and_ 100( _d −_ 1) _≤_ 51( _N_ _[′]_ _−_ 1) _,_ _then_ E ~~�~~ _O_ ( _R_ ) _≤_ 40 _._

(2) _If_ 3 _n ≤_ 2 _N_ _[′]_ _,_ _|_ 2 _d −_ _N_ _[′]_ _| ≤_ 2 _h_ + 4 _and_ 0 _< x ≤_ 2 _n_ [2] _,_ _then_ P( _O_ ( _R_ ) _≥_ _x_ ) _<_ 8 _/x._



_Proof._ For (1), let _p_ = ( _d −_ 1) _/_ ( _N_ _[′]_ _−_ 1). For _s_ _≤_ _N_ _[′]_, given _s_ _∈R_, the number _Xs_ of elements _√_ of
_R_ below _s_ has factorial moments E� _Xs_ - = - _s−_ 1� ( _d−_ 1) _···_ ( _d−k_ ) - _s−_ 1� _pk_, so E3 _Xs/_ 2 _≤_ (1 + ( 3 _−_

_k_ _k_ ( _N_ _[′]_ _−_ 1) _···_ ( _N_ _[′]_ _−k_ ) _[≤]_ _k_

1) _p_ ) _[s][−]_ [1] . By subadditivity of the square root, ~~�~~ _O_ ( _R_ ) _≤√_ [�] _s∈R_ [3] _[X][s][/]_ [2][2] _[−][s/]_ [2] _√_ [,] [a][nd] [P][(] _[s][ ∈R]_ [) =] _[ d/N]_ _[′]_ _[≤]_

1, so E� _O_ ( _R_ ) _≤_ 2 _[−]_ [1] _[/]_ [2][ �] [x] _[s][−]_ [1] [with] [x][ = 2] _[−]_ [1] _[/]_ [2][(1 + (] 3 _−_ 1) _p_ ) _≤_ [49+51] ~~_√_~~ 3 _<_ [39] [.]




- = - _s−_ 1
_k_




- ( _d−_ 1) _···_ ( _d−k_ )
( _N_ _[′]_ _−_ 1) _···_ ( _N_ _[′]_ _−k_ ) _[≤]_




- _s−_ 1
_k_



_√_

- _pk_, so E3 _Xs/_ 2 _≤_ (1 + (




- _Xs_
_k_



3 _−_



1) _p_ ) _[s][−]_ [1] . By subadditivity of the square root, ~~�~~ _O_ ( _R_ ) _≤_ [�]



_√_
3 _−_ 1) _p_ ) _≤_ [49+51] ~~_√_~~



~~_√_~~ 3
100 2



3 _<_ [39]

2 40



_s≥_ 1 [x] _[s][−]_ [1] [with] [x][ = 2] _[−]_ [1] _[/]_ [2][(1 + (]



_√_



1, so E _O_ ( _R_ ) _≤_ 2 [ �] _s≥_ 1 [x] [with] [x][ = 2] [(1 + (] 3 _−_ 1) _p_ ) _≤_ 100 ~~_√_~~ 2 _<_ 40 [.]

For (2), put _q_ = _⌈_ 2048 log _n⌉_, and expose the membership of 1 _, . . ., q_ in _R_ one by one. Each
conditional probability is at most ( _N_ _[′]_ _/_ 2+ _h_ +2) _/_ ( _N_ _[′]_ _−_ _q_ ), so every pattern of these _q_ memberships
has probability at most 2 _[−][q]_ (1+ _[q]_ [+2] _[h]_ [+4] _[<]_ [100]

_[′]_ [)] _[q]_ [2] _[−][q]_ [, the exponent] _[ q]_ [(] _[q]_ [+2] _[h]_ [+4)] _[/]_ [(] _[N]_ _[′][ −]_ _[q]_ [) being below]



has probability at most 2 _[−][q]_ (1+ _[q]_ [+2] _[h]_ [+4] _[<]_ [100]

_N_ _[′]_ _−q_ [)] _[q]_ 99 [2] _[−][q]_ [, the exponent] _[ q]_ [(] _[q]_ [+2] _[h]_ [+4)] _[/]_ [(] _[N]_ _[′][ −]_ _[q]_ [) being below]

1001 [on] _[n][ ≥]_ _[n]_ [0][.] [Write] _[O]_ [(] _[R]_ [) =] _[ O]_ [e][ + 3][k][2] _[−][q][O]_ [f] [,] [where] _[O]_ [e] [collects] [the] [k] [elements] [of] _[R]_ [at] [most] _[q]_ [and]
_O_ f is the offset of the rest, shifted by _q_ . For fair bits _O_ e is the offset of at most _q_ letters of a random
word, so the pattern bound and Lemma 4.3 give P( _O_ e _≥_ 10099 _[x]_ [)] _[≤]_ [100] 99 _[·]_ 99 _x/_ 7100 [=] 9801 [70000] _x_ [.] [Given] [the]
exposed memberships, the rest of _R_ is a uniform subset of _q_ + 1 _, . . ., N_ _[′]_ satisfying the hypothesis
of (1), so E _[√]_ _O_ f _≤_ 40; the factorial moments of k give, as in (1), E(3 [k] _[/]_ [2] 2 _[−][q/]_ [2] ) _≤_ (39 _/_ 40) _[q]_ _≤_ _n_ _[−]_ [256] _[/]_ [5] .
By Markov’s inequality and _x_ _≤_ 2 _n_ [2], P(3 [k] 2 _[−][q]_ _O_ f _≥_ 100 _x_ [)] _[≤]_ [400] _[n][−]_ [256] _[/]_ [5] _[x][−]_ [1] _[/]_ [2] _[<]_ 1001 _x_ [.] Finally
70000 1 9801 [+] 100 _[<]_ [ 8.]


**Lemma** **4.7** (Local mixing) **.** _Let_ _ι ∈{_ - _,_ b _}_ _and_ _let_ _n_ 0 _≤_ _m ≤_ _n_ _be_ _integers_ _with_ 25 _n ≤_ 27 _m._ _Then_




[+2] _[h]_ [+4] _[<]_ [100]

_N_ _[′]_ _−q_ [)] _[q]_ 99



Osc _n,m_ ( _µn_ ) _≤_ M [loc] _ι_




[loc] _ι_ [(] _[n]_ [)] _[,]_ M [loc] _ι_




[loc] _ι_ [(] _[x]_ [) = 18] _[B][F]_ [(] _[ι]_ [)] _[x][−][a][ι]_ [ log] _[ x]_ [ + 15] _[x][−]_ [2] _[.]_



_Proof._ Let _ξ_ _∈_ _Gn_ not factor through _Gm_, of order 3 _[s]_ in _Gn_, so _s ≥_ _m_ + 1. The Fourier coefficient
of _Ld_ at _ξ_ is that of _µn−d_ at 2 _[−][N]_ _ξ_ reduced into _Gn−d_, of order 3 _[s][−][d]_ ; by projectivity it is _µ_ - _s−d_ ( _ξ_ _[′]_ )
for some _ξ_ _[′]_ prime to 3. For _d ≤_ _k_ + _−_ 1, (4.10) and _m ≥_ 27 [25] _[n]_ [give] _[s][ −]_ _[d >]_ [2] 15 _[n]_ [,] [so] [(4.2)] [bounds] [it] [by]

(15 _DF_ ( _ι_ ) _/_ (2 _n_ )) _[A][ι]_ = _BF_ ( _ι_ ) _n_ _[−][A][ι]_ . Lemmas 4.4 and 4.5 give



Osc _n,m_ (Γ _d,j_ _∗Ld_ ) _≤_ _BF_ ( _ι_ ) _n_ _[−][A][ι]_




( _|Ij|_ + 2) _pd,j._




[3] _[n]_ _[|]_ [2] _[d][ −]_ _[N]_ _[|]_ _[≤]_ [2] _[h]_ [ + 4,] [so] [Lemma] [4.6(2)] [with] _[x]_ [=] [2] _[j][−]_ [1] _[≤]_ [2] _[n]_ [2]

2 [and]



For _k−_ _≤_ _d_ _≤_ _k_ + _−_ 1, _N_ _≥_ [3] _[n]_




                 
gives _pd,j_ _≤_ _pdqj_ with _q_ 0 = 1 and _qj_ = min(1 _,_ 2 [4] _[−][j]_ ). The values ( _|Ij|_ + 2) _qj_ for _j_ _≤_ 4 are

_√_ _√_ _√_ _√_



gives _pd,j_ _≤_ _pdqj_ with _q_ 0 = 1 and _qj_ = min(1 _,_ 2 [4] _[−][j]_ ). The values



_√_
3 _,_



_√_
3 _,_ 2 _,_



_√_
6 _,_



3 _,_ 3 _,_ 2 _,_ 6 _,_ 10, with sum below 12, and for _j_ _≥_ 5 they are at most 3; as j _≥_ 4, their sum

over _j_ _≤_ j is below 3j. With the weig _√_ hts _ϖd_ = 1 + 4( _d_ _−_ _N/_ 2) [2] _/N_, whose mean under the
binomial law is 2, and _√_ [�] _d∈_ Z _[ϖ]_ _d_ _[−]_ [1] _≤_ 2+ _[π]_ 2 _N_ (comparison with the integral), Cauchy–Schwarz gives



_√_

_[π]_

2



(binomial law is 2, and [�] _√pd_ )2 _≤_ 4 + _π√N_ [�] _<d_ 4 _∈_ Z _[√][ϖ]_ _nd_ . Summing _≤_ 2+ 2 _N_ over(comparison with the integral), Cauchy–Schwarz givesthe slices, the retained part of _µn_ has oscillation at



_d∈_ Z _[ϖ]_ _d_ _[−]_ [1]



_d_ _[−]_ [1] _≤_ 2+ _[π]_ 2



( [�] _d_ _√pd_ )2 _≤_ 4 + _π√N_ _<_ 4Z _[√]_ _nd_ . Summing2 over the slices, the retained part of _µn_ has oscillation at

most

_BF_ ( _ι_ ) _n_ _[−][A][ι]_ _·_ 2 _n_ [1] _[/]_ [4] _·_ 3j _<_ 18 _BF_ ( _ι_ ) _n_ _[−][a][ι]_ log _n,_

by (4.10). Fiber averaging is an _ℓ_ [1] contraction, so the rest adds at most twice its probability,
8 _n_ _[−]_ [16] + 14 _n_ _[−]_ [2] _≤_ 15 _n_ _[−]_ [2], by (4.12). 


_√pd_ )2 _≤_ 4 + _π_



_√_



_d_


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 13


_Proof_ _of_ _Proposition_ _4.1._ Fix _ι_ and write _a_ = _aι_, _c_ = _c_ ch, z = z _ι_, c = c _ι_, d = d _ι_, M = M _ι_
and M [loc] = M [loc] _ι_ [.] As 1 _≤_ _a_ _≤_ 2, 1 _<_ z _≤_ _c_ [2] _<_ 2, so c _≥_ 1, d _>_ 0 and s _≥_ 15; hence

M [loc] _≤_ M on [1 _, ∞_ ). For _x_ _≥_ _n_ 0, _a_ log _x_ _≥_ 1, and then _x_ _[−][a]_ log _x_ is nonincreasing (its logarithmic
derivative is (1 _−_ _a_ log _x_ ) _/x_ ); so M and M [loc] are nonincreasing on [ _n_ 0 _, ∞_ ). Since ( _cx_ ) _[−][a]_ = _x_ _[−][a]_ _/_ z,
log( _cx_ ) = log _x_ +log _c_, (c +1) _/_ z = c, ((c +1) log _c_ + d) _/_ z = d and (s +15) _/c_ [2] = s, the profile satisfies
the exact identity

M( _cx_ ) + M [loc] ( _cx_ ) = M( _x_ ) ( _x >_ 0) _._


We prove Osc _n,m_ ( _µn_ ) _≤_ M( _m_ ) for _n_ 0 _≤_ _m_ _≤_ _n_ by induction on _n −_ _m_ ; this is (4.4). Let _q_ =

_⌊_ 27 _m/_ 25 _⌋_ ; as _m_ _≥_ 1000, _q_ _≥_ _cm_ _>_ _m_ . If _n_ _≤_ _q_, Lemma 4.7 gives Osc _n,m_ ( _µn_ ) _≤_ M [loc] ( _n_ ) _≤_
M [loc] ( _m_ ) _≤_ M( _m_ ). Otherwise (4.8) with _r_ = _q_, the induction hypothesis for ( _n, q_ ), Lemma 4.7 for
( _q, m_ ) and monotonicity give


Osc _n,m_ ( _µn_ ) _≤_ M( _q_ ) + M [loc] ( _q_ ) _≤_ M( _cm_ ) + M [loc] ( _cm_ ) = M( _m_ ) _._

For (4.5) let _x ≥_ _n_ 0, so log _x ≥_ 80 log 2 _>_ [160] 3 [.] [For] _[ ι]_ [ = o:] [the series log] 1 [1+] _−y_ _[y]_ [= 2][ �] _k≥_ 0 _[y]_ [2] _[k]_ [+1] _[/]_ [(2] _[k]_ [ +]

1) at _y_ = 207979 [and] [log(1 +] _[ y]_ [)] _[≤]_ _[y]_ [give] 2079158 _[≤]_ [log] _[ c]_ _[≤]_ 100079 [,] [so] _[a]_ [o][ log] _[ c]_ _[≥]_ 50071 [and] [z][o] _[≥]_ [1 +] 500 [71] [+]
12 [(] 500 [71] [)][2] _[>]_ 20 [23] [.] [Hence] [c][o] _[≤]_ [20] 3 [,] [and] [since] [z] _[/]_ [(][z] _[ −]_ [1)][2] [decreases] [for] [z] _[ >]_ [ 1,] [d][o] _[≤]_ 100079 _[·]_ [460] 9 [=] [1817] 450 [.] [So]




         - 20 3
18(co log _x_ + do) _≤_ 18 [1817]
3 [+] 160 _[·]_ 450




log _x_ =




120 + [49059]
36000




log _x <_ 126 log _x,_



and s _≤_ 105 as 15 _·_ 10 [6] _≤_ 105 _·_ 164241. Then _x_ _[−]_ [2] _≤_ _x_ _[−][a]_ [o] _≤_ _x_ _[−][a]_ [o] log _x_ and 126 _BF_ (o) + 105 _<_
2 [333] _≤_ 2 [365] . For _ι_ = b: the same series and the partial sum of order 8 of the exponential series
give 0 _._ 076034686275 _<_ log _c_ _<_ 0 _._ 076034686276 and zb _>_ 1 _._ 116557504, hence cb _<_ 8 _._ 5794562 and
db _<_ 6 _._ 24902664; so cb log _x_ + db _≤_ (cb + 1603 [d][b][) log] _[ x <]_ [ 8] _[.]_ [7 log] _[ x]_ [.] [With] _[B][F]_ [ (b)] _[ <]_ [ 2][88] _[.]_ [12] _[<]_ [ 1] _[.]_ [09] _[ ·]_ [ 2][88]

and s _<_ 92, Mb( _x_ ) _≤_ (18 _·_ 8 _._ 7 _·_ 1 _._ 09 _·_ 2 [88] + 92) _x_ _[−][a]_ [b] log _x <_ 2 [96] _x_ _[−][a]_ [b] log _x_ . 


4.4. **Transfer through a prefix-disjoint family.** Each generation of Section 5 appends one word
from a family and then continues randomly; if the family captures almost all of the probability,
the residue density after the appended word is close to the residue density of the unconditioned
random word. For a finite family _V_ of words write mass( _V_ ) = [�] _w∈V_ [2] _[−]_ [deg(] _[w]_ [)] [for] [its] _[mass]_ [and] [call]

1 _−_ mass( _V_ ) its _deficit_ . The family is _prefix-disjoint_ if no word is a proper prefix of another; then
the events that _W_ begins with _w_ ( _w_ _∈V_ ) are disjoint and mass( _V_ ) _≤_ 1. For _k_ _∈_ N and _Q ≥_ _k_ + _|w|_,
write _Tw,Qρk_ = _Tw_ ( _ρk ◦_ pr _Q−|w|,k_ ).


**Lemma** **4.8** (Finite transfer) **.** _Let_ _ι ∈{_ - _,_ b _}_ _and_ _d, k, m ∈_ N _,_ _put_ _Q_ = _d_ + _k,_ _and_ _suppose_ _k_ _≥_ _n_ 0
_and_ _n_ 0 _≤_ _m ≤_ _Q._ _If_ _V_ _is_ _a_ _finite_ _prefix-disjoint_ _family_ _whose_ _words_ _have_ _length_ _at_ _most_ _d,_ _then_



_⟨_ 
���



_Tw,Qρk −_ _ρm ◦_ pr _Q,m_



_⟩Q_ _≤_ M _ι_ ( _k_ ) + M _ι_ ( _m_ ) + 1 _−_ mass( _V_ ) _._
���



_w∈V_

_Proof._ This is [7, (3.7)] in our normalization. Put _A_ _[∗]_ = [�] _w∈V_ _[T][w][ρ]_ _Q−|w|_ [.] [Since] _[Q][ −|][w][|]_ _[≥]_ _[k]_ [,] [(4.4)]

bounds _⟨|ρk ◦_ pr _Q−|w|,k −ρQ−|w||⟩Q−|w|_ by M _ι_ ( _k_ ), and (3.6) multiplies it by 2 _[−]_ [deg(] _[w]_ [)] ; summing, the
first sum differs from _A_ _[∗]_ by at most mass( _V_ )M _ι_ ( _k_ ) _≤_ M _ι_ ( _k_ ) in mean. By (3.2) and the disjointness
of the events, _A_ _[∗]_ is 3 _[Q]_ times the restriction of _µQ_ to the event that _W_ begins with a word of _V_,
so 0 _≤_ _A_ _[∗]_ _≤_ _ρQ_ and _⟨ρQ_ _−_ _A_ _[∗]_ _⟩Q_ = 1 _−_ mass( _V_ ). Finally (4.4) bounds _⟨|ρQ_ _−_ _ρm_ _◦_ pr _Q,m |⟩Q_ by
M _ι_ ( _m_ ). 

5. The family of words


This section constructs the families _Lj_ and _Lj,X_ of Section 2 and the weighted densities _Zj_ and
_Zj,X_ [term][.] [The] [estimates] [on] [scales,] [first-crossing] [families] [and] [the] [histogram] [are] [proved] [in] [Sections] [15–]

16.


14 KENNY LAU


5.1. **Scales** **and** **first** **crossings.** Generation _j_ appends to each word a _block_, a word of length
about the _scale_ _δj_ whose overshoot (defined below) is at most the _cap_ _Rj_ . With _eδ_ = _⌈δ/_ 100 _⌉_, the
scales are _δ_ 0 = 16544 and _δj_ +1 = _δj_ + _eδj_, and the caps are


_Rj_ = 29 + _⌊j/_ 56 _⌋_ _._


The first scale is large enough that the first block family is nearly complete (Lemma 15.8); the
increments make the sources of generation _j_ exceed 16 _[δ][j]_ (Lemma 5.3); and the caps grow so that
the losses 2 _[−]_ [(] _[R][j]_ [+1)] decay geometrically (15.1). Put _g_ = 101 _/_ 100; the scales grow geometrically
and linearly (Lemma 15.1(1)). The integer comparisons 101 [70] _>_ 2 _·_ 100 [70] and 101 [69] _<_ 2 _·_ 100 [69]



give 1 _/_ 70 _<_ log2 _g_ _<_ 1 _/_ 69. The _levels_ are _kj_ = _⌊δj/_ 4 _⌋_ . Put _R_ Σ = [�]



give 1 _/_ 70 _<_ log2 _g_ _<_ 1 _/_ 69. The _levels_ are _kj_ = _⌊δj/_ 4 _⌋_ . Put _R_ Σ = [�] _i<j_ [(] _[R][i]_ [+ 3),] [suppressing]

_j_ ; it bounds the spread of the sources of a generation (Lemma 16.1). Since _Ri_ + 3 _≤_ 32 + _i/_ 56,
_R_ Σ + 1 _≤_ 1 + 32 _j_ + _j_ ( _j −_ 1) _/_ 112, and _j_ [2] _/_ 82 exceeds the right side by _j_ ( [15] _[j][ −]_ [3583] [)] _[ −]_ [1,] [which] [is]



_R_ Σ + 1 _≤_ 1 + 32 _j_ + _j_ ( _j −_ 1) _/_ 112, and _j_ [2] _/_ 82 exceeds the right side by _j_ ( 4592 [15] _[j][ −]_ [3583] 112 [)] _[ −]_ [1,] [which] [is]

positive for _j_ _≥_ 9853 (at _j_ = 9853 the bracket is 223 [Hence]
1148 [).]



_R_ Σ + 1 _<_ _[j]_ [2] ( _j_ _≥_ 9853) _._ (5.1)

82




[lo] _δ_ [=] _[δ]_ _[−]_ _[ℓ][δ]_ [,] _[d]_ [hi] _δ_



For an integer scale _δ_ _≥_ 256, put _ℓδ_ = _⌊_ 3 _δ/_ 5 _⌋_, _d_ [lo] _δ_



For an integer scale _δ_ _≥_ 256, put _ℓδ_ = _⌊_ 3 _δ/_ 5 _⌋_, _dδ_ [=] _[δ]_ _[−]_ _[ℓ][δ]_ [,] _[d]_ _δ_ [=] _[δ]_ [+] _[ ℓ][δ]_ [,] [and,] [with] _[B]_ [0][(] _[n]_ [)] [=]

_⌈n_ log2 3 _⌉_, the _shift_ _radius_ _rδ_ = 2 _ℓδ −_ _B_ 0( _ℓδ_ ) _−_ 2 _eδ_ . For an integer shift _u_ define the _line_



_Hδ,u_ ( _d_ ) = 2 _δ_ + _B_ 0(( _d −_ _δ_ )+) _−_ _B_ 0(( _δ −_ _d_ )+) + _u −_ _rδ,_



where _x_ + = max( _x,_ 0). For _n_ _∈_ N, _n_ log2 3 _≤_ _B_ 0( _n_ ) _<_ _n_ log2 3 + 1, and _B_ 0( _n_ ) = bitlen(3 _[n]_ ) for
_n ≥_ 1, where the _bit_ _length_ bitlen( _x_ ) of _x ∈_ N is the least _k_ _∈_ N with _x <_ 2 _[k]_ . Hence, for all integers
_δ_ _≥_ 256, _u_ and _d ≥_ 0,
�� _Hδ,u_ ( _d_ ) _−_ �2 _δ_ + ( _d −_ _δ_ ) log2 3 + _u −_ _rδ_ ��� _<_ 1 _,_ (5.2)
so _Hδ,rδ_ is the line of Section 2 through ( _δ,_ 2 _δ_ ) of slope log2 3, rounded to integers, and _Hδ,u_ is that
line raised by _u −_ _rδ_ . A word _w_ of length _d_ and degree _Hδ,u_ ( _d_ ) + _o_ has 2 [deg(] _[w]_ [)] 3 _[−][d]_ _≈_ (4 _/_ 3) _[δ]_ 2 _[u][−][r][δ]_ [+] _[o]_ :
by (3.1) it enlarges the source by a factor that does not depend on its length. The shift radius is
chosen so that, for every shift 0 _≤_ _u ≤_ 2 _rδ_, most random words cross the line at a length in ( _d_ [lo] _δ_ _[, d]_ _δ_ [hi][]]




[lo] _δ_ _[, d]_ _δ_ [hi]



chosen so that, for every shift 0 _≤_ _u ≤_ 2 _rδ_, most random words cross the line at a length in ( _dδ_ _[, d]_ _δ_ []]

(Lemma 15.7); blocks use _u_ = _rδ_, the terminal extension all _u ∈_ [0 _,_ 2 _rδ_ ].



**Lemma** **5.1** (Shift radius) **.** _For_ _δ_ _≥_ 256 _,_ 1000229 _[δ][ −]_ [4] _[ < r][δ]_ _[≤]_ 100 [23] _[δ][.]_

_Proof._ Since _B_ 0( _ℓδ_ ) _≥_ _ℓδ_ log2 3 _≥_ 12 [19] _[ℓ][δ]_ [(as] [3][12] _[>]_ [ 2][19][),] _[ℓ][δ]_ _[≤]_ [3] _[δ/]_ [5] [and] _[e][δ]_ _[≥]_ _[δ/]_ [100,] _[r][δ]_ _[≤]_ 12 [5] _[·]_ [3] 5 _[δ]_ _[−]_ 50 _[δ]_ [=]

10023 _δ_ [.] [Also] _[B]_ [0][(] _[ℓ][δ]_ [)] _[ < ℓ][δ]_ [ log][2][ 3 + 1,] [2] _[ −]_ [log][2][ 3] _[ >]_ 200 [83] [(Lemma] [A.1(1)),] _[ℓ][δ]_ _[≥]_ [3] _[δ/]_ [5] _[ −]_ [1] [and] _[e][δ]_ _[< δ/]_ [100 + 1]
give



_rδ_ _>_ [83]

200




- 3 _δ_ 
_−_ 1 _−_ _[δ]_ [229]
5 _[−]_ [1] 50 _[−]_ [2 =] 1000 _[δ][ −]_ [683] 200 _[.]_







A word _w_ belongs to the _first-crossing_ _family_ FC _u_ ( _δ, R_ ), where _R_ _∈_ N, if _d_ [lo]




[lo] _δ_ _[<]_ _[|][w][|]_ _[≤]_ _[d]_ [hi] _δ_



A word _w_ belongs to the _first-crossing_ _family_ FC _u_ ( _δ, R_ ), where _R_ _∈_ N, if _dδ_ _[<]_ _[|][w][|]_ _[≤]_ _[d]_ _δ_ [,] [its]

partial degrees stay strictly below the line at lengths _d_ [lo] _[, . . .,][ |][w][| −]_ [1] [(so] _[|][w][|]_ [is] [the] _[first]_ _[crossing]_ [),]



partial degrees stay strictly below the line at lengths _d_ [lo] _δ_ _[, . . .,][ |][w][| −]_ [1] [(so] _[|][w][|]_ [is] [the] _[first]_ _[crossing]_ [),]

and _Hδ,u_ ( _|w|_ ) _≤_ deg( _w_ ) _≤_ _Hδ,u_ ( _|w|_ ) + _R_ . Its _overshoot_ is deg( _w_ ) _−_ _Hδ,u_ ( _|w|_ ) _∈_ [0 _, R_ ]. Such a
family is finite and prefix-disjoint (Lemma 15.2). The _block_ _family_ FC( _δ, R_ ), from which the blocks
are drawn, is the subfamily of the first crossings of Section 2, that is of FC _rδ_ ( _δ, R_ ), with length in

[ _δ −_ _ℓ_ [c] _[, δ]_ [ +] _[ ℓ]_ [c][]] [(the] _[length]_ _[restriction]_ [),] [where]




[c] _δ_ _[, δ]_ [ +] _[ ℓ]_ [c] _δ_



_δ_ []] [(the] _[length]_ _[restriction]_ [),] [where]



_ℓ_ [c] _δ_ [= min]



��� - 32 _δ ⌈_ log2 _δ⌉_ _, ℓδ −_ 1 ;



it narrows the length spread for the histogram estimate (5.8) and the step bounds at a deficit of
order _δ_ _[−]_ [3] _[/]_ [2] (Lemma 15.6). For _δ_ _≥_ 2 [40],

20000 _ℓ_ [c] _δ_ _[≤]_ _[δ.]_ (5.3)


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 15


Indeed, with _k_ = _⌊_ log2 _δ⌋≥_ 40, _⌈_ log2 _δ⌉≤_ _k_ + 1, 2 _[k]_ _≤_ _δ_ and ( _k_ + 1) _/_ 2 _[k]_ nonincreasing,




- 1312 [1] 1

[+] _[≤]_
2 [40] 2 [40] 20000 _[,]_



_ℓ_ [c] _δ_

_δ_ _[<]_




32( _k_ + 1)
+ [1]
2 _[k]_ _δ_ _[≤]_



the last being the rational comparison 1312 _/_ 2 [40] _≤_ (1 _/_ 20000 _−_ 2 _[−]_ [40] ) [2] .


**Lemma** **5.2** (Weight, offset and source of a first-crossing word) **.** _Let_ _δ_ _≥_ 256 _,_ _u_ _and_ _R_ _≥_ 0 _be_
_integers,_ _and_ _let_ _w_ _∈_ FC _u_ ( _δ, R_ ) _._ _Then_

(1) 2 _[−][R][−]_ [1+] _[r][δ][−][u]_ (3 _/_ 4) _[δ]_ _<_ wt( _w_ ) _<_ 2 [1+] _[r][δ][−][u]_ (3 _/_ 4) _[δ]_ _;_
(2) 0 _<_ off( _w_ ) _<_ 2 _[δ]_ _;_
(3) _if_ _u_ = _rδ,_ _then_ 16 _[e][δ]_ wt( _w_ ) _<_ [1] 2 _[;]_

(4) _for_ _every_ _odd_ _n ≥_ 16 _[δ]_ _,_


2 _[u][−][r][δ][−]_ [2] (4 _/_ 3) _[δ]_ _n <_ src( _w, n_ ) _<_ 2 _[R]_ [+1+] _[u][−][r][δ]_ (4 _/_ 3) _[δ]_ _n._ (5.4)



_Proof._ For (1), wt( _w_ ) = 3 _[|][w][|]_ 2 _[−]_ [deg(] _[w]_ [)] and _Hδ,u_ ( _|w|_ ) _≤_ deg( _w_ ) _≤_ _Hδ,u_ ( _|w|_ ) + _R_ ; insert (5.2). For (2),
as in [7, proof of Proposition 3.1]: every summand of off( _w_ ) is positive and, since the letters are
at least 1, the _i_ th summand is at most 3 _[i][−]_ [1] 2 _[−][i]_ ; as _|w| ≤_ _d_ [hi] _[≤]_ [8] _[δ/]_ [5] [and] [(3] _[/]_ [2)][8] _[<]_ [ 2][5][,] [0] _[ <]_ [ off(] _[w]_ [)] _[ <]_



at least 1, the _i_ th summand is at most 3 _[i][−]_ [1] 2 _[−][i]_ ; as _|w| ≤_ _d_ [hi] _δ_ _[≤]_ [8] _[δ/]_ [5] [and] [(3] _[/]_ [2)][8] _[<]_ [ 2][5][,] [0] _[ <]_ [ off(] _[w]_ [)] _[ <]_

(3 _/_ 2) _[|][w][|]_ _<_ 2 _[δ]_ . For (3), _eδ_ _≥_ 3 and _δ_ _>_ 100( _eδ_ _−_ 1); the integer inequality 4 [100] _>_ 4096 _·_ 3 [100] says
(4 _/_ 3) [100] _>_ 16 [3], so (4 _/_ 3) _[δ]_ _>_ 16 [3(] _[e][δ][−]_ [1)] _≥_ 4 _·_ 16 _[e][δ]_, and with (1), 16 _[e][δ]_ wt( _w_ ) _<_ [1] [(4] _[/]_ [3)] _[δ]_ _[·]_ [ 2(3] _[/]_ [4)] _[δ]_ [=] [1] [.]



(4 _/_ 3) [100] _>_ 16 [3], so (4 _/_ 3) _[δ]_ _>_ 16 [3(] _[e][δ][−]_ [1)] _≥_ 4 _·_ 16 _[e][δ]_, and with (1), 16 _[e][δ]_ wt( _w_ ) _<_ [1] _[·]_ [ 2(3] _[/]_ [4)] _[δ]_ [=] [1]

4 [(4] _[/]_ [3)] _[δ]_ 2 [.]
For (4), which is [7, (3.5)] for general _u_, (2) gives 0 _<_ off( _w_ ) _<_ 2 _[δ]_ _≤_ _n/_ 2, so wt( _w_ ) src( _w, n_ ) =
_n −_ off( _w_ ) _∈_ ( _n/_ 2 _, n_ ); insert (1). 


5.2. **The** **selector** **and** **the** **family** _Lj_ **.** Consider the words _w_ = _v_ 0 _· · · vj−_ 1 with _vi_ _∈_ FC( _δi, Ri_ ).
Since each FC( _δi, Ri_ ) is prefix-disjoint, such a word determines its _blocks_ _vi_ : if _v_ 0 _· · · vj−_ 1 _w_ =
_v_ _[′]_ _[· · ·][ v][′]_ _[w][′]_ [with] _[v][i][, v][′]_ _[∈]_ [FC(] _[δ][i][, R][i]_ [),] [then] [one] [of] _[v]_ [0] _[, v][′]_ [is] [a] [prefix] [of] [the] [other,] [so] _[v]_ [0] [=] _[v][′]_ [,] [and]



0 _[′]_ _[· · ·][ v]_ _j_ _[′]_ _−_ 1 _[w][′]_ [with] _[v][i][, v]_ _i_ _[′]_



_v_ 0 _[′]_ _[· · ·][ v]_ _j_ _[′]_ _−_ 1 _[w][′]_ [with] _[v][i][, v]_ _i_ _[′]_ _[∈]_ [FC(] _[δ][i][, R][i]_ [),] [then] [one] [of] _[v]_ [0] _[, v]_ 0 _[′]_ [is] [a] [prefix] [of] [the] [other,] [so] _[v]_ [0] [=] _[v]_ 0 _[′]_ [,] [and]

cancelling and inducting gives _vi_ = _vi_ _[′]_ [and] _[w]_ [=] _[ w][′]_ [.] [For] _[i][ ≤]_ _[j]_ [write] _[w][<i]_ [=] _[ v]_ [0] _[ · · ·][ v][i][−]_ [1][.]



_i_ _[′]_ _[∈]_ [FC(] _[δ][i][, R][i]_ [),] [then] [one] [of] _[v]_ [0] _[, v][′]_



cancelling and inducting gives _vi_ = _vi_ _[′]_ [and] _[w]_ [=] _[ w][′]_ [.] [For] _[i][ ≤]_ _[j]_ [write] _[w][<i]_ [=] _[ v]_ [0] _[ · · ·][ v][i][−]_ [1][.]

By (3.2), the offset of a long word is dominated by its first block, since later blocks enter with tiny
weights. The _selector_ bounds the offset of the first block, which sharpens the histogram estimate
(5.8), and the offsets of the next 28 blocks, which are otherwise only bounded by 2 _[δ][i]_ : it retains _w_ if



off( _v_ 0) _≤_ 4 [3] ( _j_ _≥_ 1) _,_ off( _vi_ ) _≤_ 2 [600] (0 _< i <_ min( _j,_ 29)) _._ (5.5)



These words form the set _L_ [¯] _j_ of _selected_ _words_ ; _L_ [¯] 0 consists of the empty word. The selector involves
only the first 29 blocks, so for _j_ _≥_ 29 every word of _L_ [¯] _j_ extended by a word of FC( _δj, Rj_ ) lies in

_L_ ¯ _j_ +1, and every word of _L_ ¯ _j_ has

0 _≤_ off( _w_ ) _≤_ [3] (5.6)
4 [+ 2] _[−]_ [8]

(Lemma 16.2). Lemma 6.6 shows that the selector keeps a large mass on a residue class of the first

eight letters.

For a positive odd integer _t_, let _Lj_ = _Lj_ ( _t_ ) be the set of words of _L_ [¯] _j_ valid at _t_, and for _w_ _∈_ _Lj_
write _sw_ = src( _w, t_ ) for its source; the empty word has _sw_ = _t_ . A prefix of a valid word is valid, so
_w<i_ _∈_ _Li_ for _w_ _∈_ _Lj_ and _i_ _≤_ _j_ ; the block _vi_ is valid at _sw<i_, with source _sw<i_ +1 from there, so by
(3.1)

_[−]_ [of][(] _[v][i]_ [)]
_sw<i_ +1 = _[s][w][<i]_ wt( _vi_ ) ( _i < j_ ) _._ (5.7)


**Lemma** **5.3** (Growth of sources) **.** _Let_ _t ≥_ 16 [16544] _be_ _odd,_ _j_ _∈_ N _and_ _w_ _∈_ _Lj._ _For_ _every_ _i < j,_


_sw<i_ _≥_ 16 _[δ][i]_ _,_ 16 _[e][δi]_ _sw<i_ _< sw<i_ +1 _,_ 14 [(4] _[/]_ [3)] _[δ][i][s][w][<i]_ _[≤]_ _[s][w][<i]_ [+1] _[≤]_ [2] _[R][i]_ [+1][(4] _[/]_ [3)] _[δ][i][s][w][<i][.]_


_In_ _particular_ _sw_ _≥_ 16 _[δ][j]_ _._


16 KENNY LAU


_Proof._ We prove _sw<i_ _≥_ 16 _[δ][i]_ by induction on _i_ ; the case _i_ = 0 is _t_ _≥_ 16 _[δ]_ [0] . If _sw<i_ _≥_ 16 _[δ][i]_, then
Lemma 5.2(2) gives 0 _<_ off( _vi_ ) _<_ 2 _[δ][i]_ _≤_ _sw<i/_ 2, and by (5.7) and Lemma 5.2(3),

_sw<i_ +1 _>_ _sw<i_ _[≥]_ [16] _[δ][i]_ [+] _[e][δi]_ [= 16] _[δ][i]_ [+1] _[.]_
2 wt( _vi_ ) _[>]_ [ 16] _[e][δi]_ _[s][w][<i]_


The third claim is (5.4) with _u_ = _rδi_ and _R_ = _Ri_ . 

The _weighted_ _density_ is



_Zj_ ( _t_ ) = 
_w∈Lj_



wt( _w_ ) _ρkj_ ( _sw_ ) _._



By (3.5), it weighs each word of _Lj_ by the total weight of its valid continuations of length _kj_ . The
_histogram_ _estimate_ (Proposition 16.5) says that the weighted sources do not concentrate on few

residues: for _j_ _≥_ 9853, 0 _≤_ _q_ _≤_ 2 _δj_, any _f_ : _Gq_ _→_ R, and any subset of _Lj_,






_w_



wt( _w_ ) _|f_ ( _sw_ ) _| ≤_ 344 _j_ [5] _[/]_ [2] _g_ _[j/]_ [2] _⟨|f_ _|⟩q._ (5.8)



5.3. **The** **terminal** **extension.** To bring the sources into [ _X,_ 32 _X_ ), each _w_ _∈_ _Lj_ receives a last
word whose line is shifted according to _sw_ . Let _X_ _>_ 0 be real. For an integer scale _δ_ _≥_ 256 and a
real _n >_ 0, set, as in [7, Section 5],



_δ_ [lo][(] _[n]_ [) =] [(4] _[/]_ [3)] _[δ][n]_

_[r]_



_X_ [lo]



_Xδ_ [hi]
4 _·_ 2 _[r][δ]_ _[,]_



_δ_ [hi][(] _[n]_ [) = 2][2] _[r][δ]_ _[X]_ _δ_ [lo]



_δ_ [(] _[n]_ [)] _[.]_



By (5.4), every _v_ _∈_ FC _u_ ( _δ, R_ ) and every odd _n ≥_ 16 _[δ]_ satisfy 2 _[u]_ _X_ [lo]



By (5.4), every _v_ _∈_ FC _u_ ( _δ, R_ ) and every odd _n ≥_ 16 satisfy 2 _Xδ_ [(] _[n]_ [)] _[ <]_ [ src(] _[v, n]_ [)] _[ <]_ [ 2] _[X]_ _δ_ [(] _[n]_ [).]

The real _X_ is _reachable_ at generation _j_ if _X_ [lo][(] _[s][w]_ [)] _[ < X]_ _[≤]_ _[X]_ [hi][(] _[s][w]_ [)] [for every] _[w]_ _[∈]_ _[L][j]_ [.] [For] _[ w]_ _[∈]_ _[L][j]_ [let]



_δ_ [lo] _j_ [(] _[s][w]_ [)] _[ < X]_ _[≤]_ _[X]_ _δ_ [hi] _j_



_δ_ [lo][(] _[n]_ [)] _[ <]_ [ src(] _[v, n]_ [)] _[ <]_ [ 2] _[R]_ [+3+] _[u][X]_ _δ_ [lo]



The real _X_ is _reachable_ at generation _j_ if _Xδ_ [lo] _j_ [(] _[s][w]_ [)] _[ < X]_ _[≤]_ _[X]_ _δ_ [hi] _j_ [(] _[s][w]_ [)] [for every] _[w]_ _[∈]_ _[L][j]_ [.] [For] _[ w]_ _[∈]_ _[L][j]_ [let]

the _terminal_ _shift_ _uw_ be the least integer _u ≥_ 0 with 2 _[u]_ _Xδ_ [lo][(] _[s][w]_ [)] _[ ≥]_ _[X]_ [.] [If] _[X]_ [is] [reachable] [at] _[j]_ [,] [then]



_δ_ [lo] _j_ [(] _[s][w]_ [)] _[ ≥]_ _[X]_ [.] [If] _[X]_ [is] [reachable] [at] _[j]_ [,] [then]



_X_ _≤_ 2 _[u][w]_ _Xδ_ [lo] _j_ [(] _[s][w]_ [)] _[ <]_ [ 2] _[X,]_ 0 _≤_ _uw_ _≤_ 2 _rδj_ _._



For _R_ _∈_ N, let FC [term] _X_ ( _w, δj, R_ ) be the words _v_ _∈_ FC _uw_ ( _δj, R_ ) that are valid at _sw_ and satisfy the

_mask_

2 _|v| ≤_ _Hδj_ _,uw_ ( _|v|_ ) + _⌊δj/_ 8 _⌋_ _,_ (5.9)


the terminal restriction of [7, (5.2)], which bounds the length of _v_ by its degree and is used only
in Lemma 8.2(3). The _terminal_ _extension_ _Lj,X_ consists of the words _wv_ with _w_ _∈_ _Lj_ and _v_ _∈_
FC [term] _X_ ( _w, δj, Rj_ ); its sources are at least _X_ . Define the _terminal_ _weighted_ _density_ and the _terminal_

_weight_, which uses only the cap 1 (the census in Section 6 reduces the cap _Rj_ to 1),



wt( _v_ ) _ρkj_ (src( _v, sw_ )) _,_




 

_v∈_ FC [term] _X_ ( _w,δj_ _,_ 1)







_Zj,X_ [term][(] _[t]_ [) =]



_v∈_ FC [term] _X_ ( _w,δj_ _,Rj_ )



_βj,X_ [term][(] _[t]_ [) =]




- wt( _w_ )


_w∈Lj_


- wt( _w_ )


_w∈Lj_



wt( _v_ ) _,_



and let Src _j,X_ ( _t_ ) be the set of sources src( _v, sw_ ) of the words _wv_, _w_ _∈_ _Lj_, _v_ _∈_ FC [term] _X_ ( _w, δj,_ 1). If

_t_ _≥_ 16 [16544] and _X_ is reachable at _j_, these sources lie in [ _X,_ 32 _X_ ) [7, Lemma 6.1], since _sw_ _≥_ 16 _[δ][j]_
(Lemma 5.3): the factor 2 comes from the rounding of _uw_, and the factor 16 from overshoot at most



1 and the slack 3 above. The words _wv_ are valid at _t_ and distinct, since _v_ 0 _· · · vj−_ 1 _v_ determines
_v_ 0 _, . . ., vj−_ 1 and _v_ as for the blocks of _Lj_ ; so _βj,X_ [term][(] _[t]_ [)] _[ ≤]_ _[β][X]_ [(] _[t]_ [).] [If moreover] _[ t]_ [ is not] _[ S]_ [-periodic, their]

sources are distinct (Lemma 3.3) and wt( _wv_ ) _≤_ _t/X_, so the argument of (3.3) gives



_Xβj,X_ [term][(] _[t]_ [)] _[ ≤]_ _[t]_ [ # Src] _[j,X]_ [(] _[t]_ [)] _[.]_ (5.10)


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 17


6. Key estimates


This section proves the key estimates of Section 2: propagation (Proposition 6.1, with the geometric form (6.5) and the tail Lemma 6.3), the average at generation _j_ 0 (Proposition 6.7), reachability
(Proposition 6.9), the terminal error (Proposition 6.11) and the census inequality (6.12) with its

short form (6.13). Apart from the average and the census, the arguments are Mazur’s [7, Proposition 3.1, Sections 4–6 and 8]. Throughout, _t_ is a positive odd integer, and


_j_ 0 = 9853 _,_ _J_ c = 23000 : (6.1)


propagation runs from _j_ 0, and the count uses the generations _j_ _≥_ _J_ c.


6.1. **Propagation.** Passing from _Zj_ to _Zj_ +1 appends a block and moves the level from _kj_ to _kj_ +1;
the resulting transfer errors (Lemma 4.8) are summed over _Lj_ by the histogram estimate. For
_j_ _≥_ _j_ 0 the level is large enough for Proposition 4.1 and the block family has small deficit:

_kj_ _≥_ max( _n_ 0 _,_ 2 [12] _g_ _[j]_ ) _,_ 1 _−_ mass(FC( _δj, Rj_ )) _≤_ [1] 2 _[g][−]_ [3] _[j/]_ [2][ + 2] _[−]_ [29] _[−][j/]_ [56] _[.]_ (6.2)


The first bound is Lemma 15.1(2) and the second is Lemma 15.9. Define, with the bootstrap profile
Mb of (4.3),



_Ej_ = 344 _j_ [5] _[/]_ [2] _g_ _[j/]_ [2][�]



2Mb(2 [12] _g_ _[j]_ ) + [1] 2 _[g][−]_ [3] _[j/]_ [2][ + 2] _[−]_ [29] _[−][j/]_ [56][�] _._ (6.3)



**Proposition** **6.1** (Propagation) **.** _For_ _every_ _j_ _≥_ _j_ 0 _,_


_|Zj_ +1( _t_ ) _−_ _Zj_ ( _t_ ) _| ≤_ _Ej._ (6.4)


_Proof._ This is [7, Proposition 3.1] with explicit constants. Put _Q_ = _d_ [hi] _δj_ [+] _[k][j]_ [+1][.] [Since] _[δ][j]_ [+1] _[≤]_

(51 _/_ 50) _δj_, _Q ≤_ (8 _/_ 5 + 51 _/_ 200) _δj_ _<_ 2 _δj_ . Define on _GQ_



_Dj_ =




 

_v∈_ FC( _δj_ _,Rj_ )



_Tv,Qρkj_ +1 _−_ _ρkj_ _◦_ pr _Q,kj ._



Since _j_ _≥_ 29, the words of _Lj_ +1 are exactly the words _wv_ with _w_ _∈_ _Lj_ and _v_ _∈_ FC( _δj, Rj_ ) valid at
_sw_, so (3.7) gives



_Zj_ +1( _t_ ) _−_ _Zj_ ( _t_ ) =






_w∈Lj_



wt( _w_ ) _Dj_ ( _sw_ ) _._



Lemma 4.8 with _ι_ = b at the levels _kj_ +1 _, kj_ _≥_ 2 [12] _g_ _[j]_ _≥_ _n_ 0, the monotonicity of Mb and (6.2) bound
_⟨|Dj|⟩Q_ by the bracket in (6.3). Apply (5.8). 

The majorant decays geometrically from _j_ 0 on.


**Corollary** **6.2** (Geometric form of propagation) **.** _For_ _every_ _j_ _≥_ _j_ 0 _,_



_Ej_ _≤_ 0 _._ 007584 _·_ 0 _._ 990945 _[j][−][j]_ [0] + 2 _[−]_ [90][�] [199]

200




- _j−j_ 0
_._ (6.5)



_Proof._ Write _a_ = _a_ b = 20 [29] [and] [y] [=] _[g]_ [1] _[/]_ [2][2] _[−]_ [1] _[/]_ [56][.] [Inserting] [(4.3)] [with] _[x]_ [=] [2][12] _[g][j]_ [,] [log] _[ x]_ [=] [12 log 2 +]

_j_ log _g_, into (6.3) splits _Ej_ into three parts. The first is



_j_ [mx] = 36 _·_ 344 _BF_ (b)2 _[−]_ [12] _[a]_ _j_ [5] _[/]_ [2] _g_ _[−]_ [(] _[a][−]_ [1] 2



_E_ [mx]



2 [)] _[j]_ [�] cb(12 log 2 + _j_ log _g_ ) + db� _._



The second, from s _x_ _[−]_ [2] and [1] [is] [at] [most] [344(][s] _[/]_ [2][23][ +] [1] _[<]_ [ 2][8] _[j]_ [5] _[/]_ [2] _[g][−][j]_ [.] [The] [third] [is] [at]

2 _[g][−]_ [3] _[j/]_ [2][,] 2 [)] _[j]_ [5] _[/]_ [2] _[g][−][j]_
most 2 _[−]_ [20] _j_ [5] _[/]_ [2] y _[j]_, as 344 _<_ 2 [9] . We bound each by a geometric sequence from _j_ 0; the bounds below
for the ratios of consecutive terms decrease in _j_, so it suffices to check them at _j_ 0.



The second, from s _x_ _[−]_ [2] and [1]



The ratio _E_ [mx]



_j_ [mx] +1 _[/E]_ _j_ [mx]



_j_ [mx] is at most (1 + [1] _j_




[1] [because] [the] [affine] [factor] [grows] [by] [at] [most] [the]

_j_ [)][7] _[/]_ [2] _[g][−]_ [19] _[/]_ [20][,]



factor 1 + [1] [As] [7] [1] 7 [log] _[ g]_ _[>]_ [ 0] _[.]_ [009950330853168,] [this] [is] [at] [most] _[e][−]_ [9097] _[/]_ [10][6] _[<]_

_j_ [.] 2 [log(1 +] _j_ 0 [)] _[ ≤]_ 19706 [and]

0 _._ 990945. Evaluating _Ej_ [mx] 0 with log2 _BF_ (b) _<_ 88 _._ 1188851177, cb _<_ 8 _._ 5794562, db _<_ 6 _._ 24902664



factor 1 + [1]




[1] [As] [7]

_j_ [.] 2


18 KENNY LAU


(proof of Proposition 4.1) and rational enclosures of log 2, log _g_ and _e_ _[x]_ from partial sums of their



series gives _E_ [mx]



gives _Ej_ 0 _[<]_ [ 0] _[.]_ [007583.]

For the second part the ratio is (1 + [1]




[100] [by] [the] [integer] [comparison] [(] _[j]_ [0][ + 1)][5] _[ ·]_

101 _[≤]_ [0] _[.]_ [990945,]




[1]

_j_ [)][5] _[/]_ [2 ] 101 [100]



10 [16] _≤_ _j_ 0 [5] _[·]_ [ 100085445][2][;] [and] [2][8] _[j]_ 0 [5] _[/]_ [2] _g_ _[−][j]_ [0] _<_ 2 [8+34] _[−]_ [140] _<_ 10 _[−]_ [6], by _j_ 0 [5]




[16] _≤_ _j_ 0 [5] _[·]_ [ 100085445][2][;] [and] [2][8] _[j]_ 0 [5] _[/]_ [2] _g_ _[−][j]_ [0] _<_ 2 [8+34] _[−]_ [140] _<_ 10 _[−]_ [6], by _j_ 0 [5] _[<]_ [ 2][68] [and] _[g][j]_ [0] _[>]_ [ 2][140][.]

For the third part the ratio is (1 + [1] [)][5] _[/]_ [2][y] _[ ≤]_ [199] [,] [by] [the] [comparison] [of] [56th] [powers]



For the third part the ratio is (1 + [1] [by] [the] [comparison] [of] [56th] [powers] [(] _[j]_ [0][ + 1)][140] _[ ·]_

_j_ [)][5] _[/]_ [2][y] _[ ≤]_ 200 [199] [,]

101 [28] _·_ 200 [56] _≤_ 2 _·j_ 0 [140] _·_ 100 [28] _·_ 199 [56] . As y _<_ 1, y [56] = _g_ [28] _/_ 2 and _j_ 0 _≥_ 56 _·_ 175, y _[j]_ [0] _≤_ ( _g_ [28] _/_ 2) [175] _≤_ 2 _[−]_ [104],
by 101 [4900] _·_ 2 [104] _≤_ 2 [175] _·_ 100 [4900] ; so 2 _[−]_ [20] _j_ [5] _[/]_ [2] y _[j]_ [0] _<_ 2 _[−]_ [20+34] _[−]_ [104] = 2 _[−]_ [90] . Adding the three geometric




[1]

_j_ [)][5] _[/]_ [2][y] _[ ≤]_ 200 [199]



by 101 [4900] _·_ 2 [104] _≤_ 2 [175] _·_ 100 [4900] ; so 2 _[−]_ [20] _j_ 0 [5] _[/]_ [2] y _[j]_ [0] _<_ 2 _[−]_ [20+34] _[−]_ [104] = 2 _[−]_ [90] . Adding the three geometric

bounds gives (6.5). 

**Lemma** **6.3** (Propagation tail) **.** [�] _j≥j_ 0 _[E][j]_ _[<]_ [7584] 9055 [+ 2] _[−]_ [82] _[<]_ [ 0] _[.]_ [8376] _[ <]_ 7 [6] _[.]_ _[Consequently,]_ _[if]_ _[Z][j]_ [0][(] _[t]_ [)] _[ >]_

6 _[then]_ _[Z][j]_ [(] _[t]_ [)] _[ >]_ [ 2] _[−]_ [28] _[for]_ _[every]_ _[j]_ _[≥]_ _[j]_ [0] _[.]_
7 [+ 2] _[−]_ [28] _[,]_



_j≥j_ 0 _[E][j]_ _[<]_ [7584] 9055



**Lemma** **6.3** (Propagation tail) **.** [�]



_Proof._ Sum the two geometric series of (6.5): 0 _._ 007584 _/_ (1 _−_ 0 _._ 990945) = [7584]

9055 [and 2] _[−]_ [90] _[ ·]_ [200] _[ <]_ [ 2] _[−]_ [82][.]
The consequence follows by summing (6.4) from _j_ 0 to _j −_ 1. 

6.2. **Average** **at** **generation** _j_ 0 **.** At generation _j_ 0 the words are short enough that _Zj_ 0( _t_ ) depends
only on _t_ modulo 3 _[d]_ [0], where

_d_ 0 = 5 _·_ 2 [160] _≥_ 1668728 _g_ _[j]_ [0] _,_ (6.6)

by the integer comparison 1668728 _·_ 101 _[j]_ [0] _≤_ 5 _·_ 2 [160] _·_ 100 _[j]_ [0] . So 2 [162] _< d_ 0 and, as 317 _·_ 5 _<_ 1600,

4 + [317] 200 _[d]_ [0] _[<]_ [ 2][163] _[.]_ (6.7)

The mean of _Zj_ 0 on a residue class modulo 3 [8] is the selected mass with a prescribed offset residue
of the first eight letters, which is computed through the joint law of the offset and that residue.


**Lemma** **6.4** (Period of _Zj_ 0) **.** _Every_ _word_ _of_ _L_ [¯] _j_ 0 _has_ _length_ _at_ _most_ _d_ 0 _−_ _kj_ 0 _._ _Consequently,_ _as_ _a_
_function_ _of_ _t,_ _Zj_ 0( _t_ ) _depends_ _only_ _on_ _t_ mod 3 _[d]_ [0] _,_ _and_ _on_ _Gd_ 0



_Zj_ 0 =






_w∈L_ [¯] _j_ 0



_Tw,d_ 0 _ρkj_ 0 _._




[c] _δi_ _[≤]_ [8] 5



_Proof._ Block _i_ has length at most _δi_ + _ℓ_ [c] _δi_ _[≤]_ [8] 5 _[δ][i]_ [,] [and] [at] [most] [20001] 20000 _[δ][i]_ [if] _[δ][i]_ _[≥]_ [2][40][,] [by] [(5.3).] [By]

Lemma 15.1(1), _δi_ _≤_ _g_ _[−]_ [(] _[i][′][−][i]_ [)] _δi′_ for _i ≤_ _i_ _[′]_, so the scales below 2 [40] sum to less than 2 [40][ �] _k≥_ 0 _[g][−][k]_ [=]



_Proof._ Block _i_ has length at most _δi_ + _ℓ_ [c] _δ_



Lemma 15.1(1), _δi_ _≤_ _g_ _[−]_ [(] _[i][′][−][i]_ [)] _δi′_ for _i ≤_ _i_ _[′]_, so the scales below 2 [40] sum to less than 2 [40][ �] _k≥_ 0 _[g][−][k]_ [=]

101 _·_ 2 [40], and all scales _δi_, _i < j_ 0, sum to less than 100 _δj_ 0. As _δj_ 0 _≥_ 16544 _g_ _[j]_ [0] _>_ 2 [55] _>_ 200 _·_ [8] 5 _[·]_ [101] _[·]_ [2][40]



and _kj_ 0 _≤_ _δj_ 0 _/_ 4, the length plus _kj_ 0 is less than




- 1 [20001] 1
4 [+ 100] _[ ·]_ 20000 [+] 200




_δj_ 0 = [20052] _[<]_ [20052] _·_ 16644 _g_ _[j]_ [0] _≤_ 1668728 _g_ _[j]_ [0] _≤_ _d_ 0 _._

200 _[δ][j]_ [0] 200



For _w_ _∈_ _L_ [¯] _j_ 0, (3.7) shows that the term of _w_ in the displayed sum, at a positive odd _t_, is
wt( _w_ ) _ρkj_ 0 ( _sw_ ) if _w_ is valid at _t_ and zero otherwise, so the sum is _Zj_ 0( _t_ ). 

For integers _D_ _≥_ _q_ _≥_ 0, _r_ _∈_ _Gq_ and real _x_, the _joint_ _law_ of the offset and the offset residue of
the first _q_ letters is

_FD,q_ ( _r, x_ ) = P�off( _W≤D_ ) _≤_ _x,_ [off( _W≤q_ )] _q_ = _r_             - _._ (6.8)


**Lemma** **6.5** (Joint law) **.** _For_ _every_ _D_ _≥_ 8 _,_ _FD,_ 8([6275]8 _,_ [3] 4 [)] _[ ≥]_ [617014680840434] _[ ·]_ [ 2] _[−]_ [62] _[.]_

_Proof._ Conditioning on the first letter _a_ and writing _W_ = ( _a_ ) _W_ _[′]_, (3.2) gives off( _W≤D_ ) = 2 _[−][a]_ (1 +
3 off( _W≤_ _[′]_ _D−_ 1 [)),] [and] [for] _[q]_ _[≥]_ [1,] [[off(] _[W][≤][q]_ [)]] _[q]_ [=] _[r]_ [holds] [if] [and] [only] [if] [3] _[|]_ [2] _[a][r]_ [˜] _[ −]_ [1] [and] [[off(] _[W]_ _≤_ _[ ′]_ _q−_ 1 [)]] _[q][−]_ [1]

is the residue of (2 _[a]_ _r_ ˜ _−_ 1) _/_ 3, where _r_ ˜ is any integer representing _r_ . Hence




[2] _[a][x][ −]_ [1]
_q−_ 1 _[,]_ 3




_,_







_FD,q_ ( _r, x_ ) =




 

_a≥_ 1 _,_ 3 _|_ 2 _[a]_ _r_ ˜ _−_ 1



_a_
�� 2 _r_ ˜ _−_ 1
2 _[−][a]_ _FD−_ 1 _,q−_ 1
3


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 19


and the level _q_ = 0 satisfies the same recursion without the residue condition and _FD,_ 0(0 _, x_ ) _≥_
max(0 _,_ 1 _−_ 7 _/_ ( _x_ + 2)) by Lemma 4.3. Lemma A.10 gives tables of integers, read as nonnegative
step functions of the offset on a finite grid, times 2 _[−]_ [62] : a nondecreasing one at level 0, at most the
maximum of 1 _−_ 7 _/_ ( _x_ + 2) and the right side of the recursion evaluated on it, and ones at levels
1 _≤_ _q_ _≤_ 8, at most the right side of the recursion evaluated on the tables of level _q −_ 1. Induction
on _D_, using the monotonicity of _FD,q_ in _x_, shows that the tables are below the joint laws for every
_D_ ; the entry of the level-8 table at ([6275]8 _,_ [3] 4 [)] [is] [617014680840434.] 
**Lemma** **6.6** (Selected mass in a residue class) **.** _For_ _every_ _j_ _≥_ 29 _,_ _the_ _mass_ _of_ _the_ _words_ _of_ _L_ [¯] _j_
_whose_ _first_ _eight_ _letters_ _have_ _offset_ _residue_ [6275]8 _exceeds_



�� 199
_._
200 _[−]_ [2] _[−]_ [592][�]



m8 =




- 617014680840434 1

_−_
2 [62] 20000000



_Proof._ Every block of scale _δ_ 0 has length greater than _d_ [lo]



_Proof._ Every block of scale _δ_ 0 has length greater than _d_ [lo] 16544 [=] [6618] _[≥]_ [8,] [so] [the] [offset] [residue] [of]

the first eight letters is that of _v_ 0. The degree is additive under concatenation and the conditions
of (5.5) concern separate blocks, so the mass in question is _m_ _[′]_ - _[m][i]_ [,] [where] _[m][′]_ [is] [the] [mass] [of]



of (5.5) concern separate blocks, so the mass in question is _m_ _[′]_ 0 �0 _<i<j_ _[m][i]_ [,] [where] _[m][′]_ 0 [is] [the] [mass] [of]

the _v_ _∈_ FC( _δ_ 0 _, R_ 0) with off( _v_ ) _≤_ [3] [and] [[off(] _[v][≤]_ [8][)]][8] [=] [[6275]][8][,] _[m][i]_ [is] [the] [mass] [of] [the] _[v]_ _[∈]_ [FC(] _[δ][i][, R][i]_ [)]



the _v_ _∈_ FC( _δ_ 0 _, R_ 0) with off( _v_ ) _≤_ 4 [and] [[off(] _[v][≤]_ [8][)]][8] [=] [[6275]][8][,] _[m][i]_ [is] [the] [mass] [of] [the] _[v]_ _[∈]_ [FC(] _[δ][i][, R][i]_ [)]

with off( _v_ ) _≤_ 2 [600] for 0 _< i <_ 29, and _mi_ = mass(FC( _δi, Ri_ )) for _i ≥_ 29. Offsets of prefixes increase,
and the events that _W_ begins with a word of a prefix-disjoint family are disjoint. So if _D_ = _d_ [hi] _δ_ 0 [,]

off( _W≤D_ ) _≤_ [3] [,] [[off(] _[W][≤]_ [8][)]][8] [=] [[6275]][8] [and] _[W]_ [begins] [with] [some] _[v]_ _[∈]_ [FC(] _[δ]_ [0] _[, R]_ [0][),] [then] _[v]_ [is] [counted]



off( _W≤D_ ) _≤_ 4 [,] [[off(] _[W][≤]_ [8][)]][8] [=] [[6275]][8] [and] _[W]_ [begins] [with] [some] _[v]_ _[∈]_ [FC(] _[δ]_ [0] _[, R]_ [0][),] [then] _[v]_ [is] [counted]

in _m_ _[′]_ [;] [by] [Lemmas] [6.5] [and] [15.8,]



0 [;] [by] [Lemmas] [6.5] [and] [15.8,]



1

_m_ _[′]_ 0 _[≥]_ _[F][D,]_ [8][([6275]][8] _[,]_ [3] 4 [)] _[ −]_ [(1] _[ −]_ [mass(FC(] _[δ]_ [0] _[, R]_ [0][)))] _[ >]_ [617014680840434] _−_

2 [62] 20000000 _[.]_



Likewise Lemma 4.3 gives _mi_ _≥_ _m_ ¯ _i_ _−ci_ with _m_ ¯ _i_ = mass(FC( _δi, Ri_ )), _ci_ = 7 _/_ (2 [600] +2) for 0 _< i <_ 29
and _ci_ = 0 otherwise. As 0 _≤_ _mi_ _≤_ _m_ ¯ _i_ _≤_ 1, telescoping gives [�] 0 _<i<j_ _[m]_ [¯] _[i]_ _[−]_ [�] 0 _<i<j_ _[m][i]_ _[≤]_ [�] _i_ _[c][i]_ [=]



and _ci_ = 0 otherwise. As 0 _≤_ _mi_ _≤_ _m_ ¯ _i_ _≤_ 1, telescoping gives [�] 0 _<i<j_ _[m]_ [¯] _[i]_ _[−]_ [�] 0 _<i<j_ _[m][i]_ _[≤]_ [�] _i_ _[c][i]_ [=]

196 _/_ (2 [600] + 2) _<_ 2 _[−]_ [592], and [�] 0 _<i<j_ _[m]_ [¯] _[i]_ _[≥]_ [�] _i<j_ _[m]_ [¯] _[i]_ _[>]_ [199] 200 [by] [Lemma] [15.10.] 
**Proposition** **6.7** (Average at generation _j_ 0) **.** _The_ _mean_ _of_ _Zj_ 0 _over_ _the_ _residues_ _y_ _∈_ _Gd_ 0 _with_
_y_ _≡_ 6275 (mod 3 [8] ) _is_ _at_ _least_ 6561m8 _>_ [13] 15 [+ 2] _[−]_ [28] _[.]_ _[In]_ _[particular]_ _[some]_ _[y]_ [0] _[∈]_ _[G][d]_ [0] _[has]_ _[Z][j]_ [0][(] _[y]_ [0][)] _[ >]_ [13] 15 _[.]_




[Lemma] [15.10.]    200 [by]



**Proposition** **6.7** (Average at generation _j_ 0) **.** _The_ _mean_ _of_ _Zj_ 0 _over_ _the_ _residues_ _y_ _∈_ _Gd_ 0 _with_
_y_ _≡_ 6275 (mod 3 [8] ) _is_ _at_ _least_ 6561m8 _>_ [13] 15 [+ 2] _[−]_ [28] _[.]_ _[In]_ _[particular]_ _[some]_ _[y]_ [0] _[∈]_ _[G][d]_ [0] _[has]_ _[Z][j]_ [0][(] _[y]_ [0][)] _[ >]_ [13] 15 _[.]_

_Proof._ Let _w_ _∈_ _L_ [¯] _j_ 0, so _|w| ≥_ 8. By (3.2), wt( _w_ ) _≡_ 0 and off( _w_ ) _≡_ off( _w≤_ 8) (mod 3 [8] ) in Z[1 _/_ 2], so
the image of _σw_ lies in the residue class of off( _w≤_ 8) modulo 3 [8], and _Tw,d_ 0 _ρkj_ 0 vanishes off it. By
(3.6) and _⟨ρk⟩k_ = 1, its sum over _Gd_ 0 is 3 _[d]_ [0] 2 _[−]_ [deg(] _[w]_ [)] . By Lemma 6.4, the sum of _Zj_ 0 over the class

of 6275 is therefore 3 _[d]_ [0] times the mass in Lemma 6.6, which exceeds 3 _[d]_ [0] m8 as _j_ 0 _≥_ 29. The class
has 3 _[d]_ [0] _[−]_ [8] elements, and 6561m8 _−_ [13] _[−]_ [2] _[−]_ [28] _[>]_ [ 0] _[.]_ [0064] [by] [Lemma] [A.10.] 



[13] 15 _[−]_ [2] _[−]_ [28] _[>]_ [ 0] _[.]_ [0064] [by] [Lemma] [A.10.] 


_δ_ [hi] _j_ [(] _[s][w]_ [)],] _[w]_ _[∈]_ _[L][j]_ [,] [with] _[lower]_ _[ends]_ _[X]_ _δ_ [lo] _j_



6.3. **Reachability.** The _generation-j_ _ranges_ ( _Xδ_ [lo] _j_ [(] _[s][w]_ [)] _[, X]_ _δ_ [hi] _j_



6.3. **Reachability.** The _generation-j_ _ranges_ ( _Xδj_ [(] _[s][w]_ [)] _[, X]_ _δj_ [(] _[s][w]_ [)],] _[w]_ _[∈]_ _[L][j]_ [,] [with] _[lower]_ _[ends]_ _[X]_ _δj_ [(] _[s][w]_ [)]

and _upper_ _ends_ _Xδ_ [hi] _j_ [(] _[s][w]_ [),] [intersect] [in] [the] [set] [of] _[X]_ [reachable] [at] _[j]_ [;] [consecutive] [intersections] [overlap]

and move to infinity. The overlap holds because the sources of _Lj_ differ by a factor at most 2 _[R]_ [Σ]
(Lemma 16.1), which (5.1) bounds.

**Lemma** **6.8** (Consecutive generations overlap) **.** _Let_ _t ≥_ 16 [16544] _be_ _odd_ _and_ _j_ _≥_ _J_ c _._ _For_ _all_ _w_ _[′]_ _∈_ _Lj_
_and_ _w_ _∈_ _Lj_ +1 _,_ _X_ [lo] [(] _[s][w]_ [)] _[ < X]_ [hi][(] _[s][w][′]_ [)] _[.]_



_δ_ [lo] _j_ +1 [(] _[s][w]_ [)] _[ < X]_ _δ_ [hi] _j_



_δj_ [(] _[s][w][′]_ [)] _[.]_



_Proof._ Let _k_ = _⌊j/_ 70 _⌋≥_ 328. By Lemma 15.1(1) and _g_ [70] _>_ 2, _δj_ _≥_ 16544 _·_ 2 _[k]_ _≥_ 16544� _k_ 3� _≥_

148896 _k_ [2], as ( _k −_ 1)( _k −_ 2) _≥_ 54 _k_ ; and _j_ _<_ 71 _k_, so 100037 _[δ][j]_ _[≥]_ [5041] _[k]_ [2] _[> j]_ [2][.] [Also] _[δ][j]_ _[≤]_ _[δ][j]_ [+1] _[≤]_ [101] 100 _[δ][j]_ [ +]
1. Lemmas 5.3 and 16.1 give _sw_ _≤_ 2 _[R][j]_ [+1] (4 _/_ 3) _[δ][j]_ _sw<j_ _≤_ 2 _[R][j]_ [+1+] _[R]_ [Σ] (4 _/_ 3) _[δ][j]_ _sw′_ . Since _Xδ_ [hi] _j_ [(] _[s][w][′]_ [)] [=]

2 _[r][δj]_ (4 _/_ 3) _[δ][j]_ _sw′/_ 4, it suffices that (4 _/_ 3) _[δ][j]_ [+1] 2 _[R][j]_ [+1+] _[R]_ [Σ] _<_ 2 _[r][δj]_ [ +] _[r][δj]_ [+1] . The inequality 2 [19] _≤_ 3 [12] gives
(4 _/_ 3) _[δ]_ _≤_ 2 [5] _[δ/]_ [12], so (4 _/_ 3) _[δ][j]_ [+1] _≤_ 2 [505] _[δ][j]_ _[/]_ [1200+5] _[/]_ [12] . By Lemma 5.1, _rδj_ + _rδj_ +1 _≥_ 1000458 _[δ][j]_ _[−]_ [8.] As
458 [223] 37 37
1000 _[−]_ 1200 [505] [=] 6000 _[>]_ 1000 [, it suffices that] _[ R][j]_ [+] _[R]_ [Σ] [+10] _[ <]_ 1000 _[δ][j]_ [, and indeed, by (5.1),] _[ R][j]_ [+] _[R]_ [Σ] [+10] _[ <]_
38 + _[j]_ _[j]_ [2] 56 [+] 82 _[≤]_ _[j]_ [2][.]


20 KENNY LAU


**Proposition** **6.9** (Reachability) **.** _Let_ _t_ _≥_ 16 [16544] _be_ _odd._ _Every_ _real_ _X_ _≥_ 2 [2][352] _t_ _is_ _reachable_ _at_
_some_ _generation_ _j_ _≥_ _J_ c _._


_Proof._ We follow [7, Lemma 6.2] in the effective form of [7, Section 8.5]. Put gr( _δ_ ) = 2 _δ −⌊_ 19 _δ/_ 12 _⌋_,
l0 = 0 and l _j_ +1 = l _j_ + _Rj_ + 1 + gr( _δj_ ) (cf. [7, Section 8.2]). The inequality 2 [19] _≤_ 3 [12] gives
(4 _/_ 3) _[δ]_ _≤_ 2 [gr(] _[δ]_ [)], so Lemma 5.3 and induction give _sw_ _≤_ 2 [l] _[j]_ _t_ for _w_ _∈_ _Lj_ . By Lemma 5.1 and
gr( _δ_ ) _<_ [5] _[δ]_ [+1,] _[ X]_ [hi][(] _[n]_ [) = 2] _[r][δ]_ [(4] _[/]_ [3)] _[δ][n/]_ [4] _[ ≤]_ [2] _[r][δ]_ [+gr(] _[δ]_ [)] _[−]_ [2] _[n]_ [ with] _[ r][δ]_ [ +gr(] _[δ]_ [)] _[−]_ [2] _[ <]_ [97] _[δ]_ _[−]_ [1] _[ <][ ⌊]_ [2] _[δ/]_ [3] _[⌋]_ [.] [Hence]




[5] _[δ]_ [97] _[δ]_

12 [+1,] _[ X]_ _δ_ [hi][(] _[n]_ [) = 2] _[r][δ]_ [(4] _[/]_ [3)] _[δ][n/]_ [4] _[ ≤]_ [2] _[r][δ]_ [+gr(] _[δ]_ [)] _[−]_ [2] _[n]_ [ with] _[ r][δ]_ [ +gr(] _[δ]_ [)] _[−]_ [2] _[ <]_ 150



gr( _δ_ ) _<_ 12 [+1,] _[ X]_ _δ_ [hi][(] _[n]_ [) = 2] _[r][δ]_ [(4] _[/]_ [3)] _[δ][n/]_ [4] _[ ≤]_ [2] _[r][δ]_ [+gr(] _[δ]_ [)] [2] _[n]_ [ with] _[ r][δ]_ [ +gr(] _[δ]_ [)] _[−]_ [2] _[ <]_ 150 _[−]_ [1] _[ <][ ⌊]_ [2] _[δ/]_ [3] _[⌋]_ [.] [Hence]

every upper end at generation _J_ c is at most 2 _[B]_ _t_, where _B_ = l _J_ c + _⌊_ 2 _δJ_ c _/_ 3 _⌋_ . Using _Rj_ +1 _≤_ 30+ _j/_ 56,
Lemma 15.1(1) and [�] _j<J_ _[g][j]_ _[<]_ [ 100] _[g][J]_ [,] [with] _[J]_ [=] _[ J]_ [c][,]



_j<J_ _[g][j]_ _[<]_ [ 100] _[g][J]_ [,] [with] _[J]_ [=] _[ J]_ [c][,]



_B_ _<_ 31 _J_ + _[J]_ [2] [5] [+ 11096] _[ g][J]_ _[<]_ [ 2][30][ + 2][20] _[g][J]_ _[.]_

112 [+] 12 _[·]_ [ 1664400] _[ g][J]_



As 101 [348] _<_ 2 [5] _·_ 100 [348], _g_ [69] _<_ 2 and _J_ = 348 _·_ 66 + 32, _g_ _[J]_ _<_ 2 [330] _·_ 2, so _B_ _<_ 2 [30] + 2 [351] _≤_ 2 [352], and
every upper end at generation _J_ c is below _X_ .

For _i_ _≥_ _J_ c and _w_ _∈_ _Li_, Lemma 5.3 gives _sw_ _≥_ 16 _[δ][i]_, so _Xδ_ [hi] _i_ [(] _[s][w]_ [)] _[≥]_ [2] _[δ][i]_ _[→∞]_ [.] [Let] _[j]_ _[≥]_ _[J]_ [c] [be]

least such that every upper end at generation _j_ is at least _X_ . If _j_ = _J_ c, then _LJ_ c is empty and
_X_ is reachable vacuously. Otherwise some upper end at generation _j −_ 1 _≥_ _J_ c is below _X_, and by
Lemma 6.8 every lower end at generation _j_ is below it, hence below _X_ . 

6.4. **The** **terminal** **error.** The terminal extension appends to _w_ words of FC _uw_ ( _δj, Rj_ ), a family
that depends on _w_ only through its terminal shift; grouping _Lj_ by shift reduces the terminal error
to transfer errors, at the cost of a factor equal to the number of shifts.


**Lemma** **6.10** (Few terminal shifts) **.** _Let_ _t ≥_ 16 [16544] _be_ _odd,_ _j_ _≥_ _j_ 0 _and_ _X_ _>_ 0 _._ _Then_ _the_ _terminal_
_shifts_ _uw,_ _w_ _∈_ _Lj,_ _take_ _fewer_ _than_ _j_ [2] _/_ 82 _values._


_Proof._ We follow [7, proof of Proposition 5.2]. Assume _Lj_ = _∅_ and let _w_ min _∈_ _Lj_ have the least
source. Since _X_ [lo][(] _[n]_ [)] [is] [positive] [and] [linear] [in] _[n]_ [,] _[u][w]_ [is] [nonincreasing] [in] _[s][w]_ [,] [so] _[u][w]_ _[≤]_ _[u][w]_ [.] [By]



For _i_ _≥_ _J_ c and _w_ _∈_ _Li_, Lemma 5.3 gives _sw_ _≥_ 16 _[δ][i]_, so _Xδ_ [hi]



source. Since _Xδ_ [lo] _j_ [(] _[n]_ [)] [is] [positive] [and] [linear] [in] _[n]_ [,] _[u][w]_ [is] [nonincreasing] [in] _[s][w]_ [,] [so] _[u][w]_ _[≤]_ _[u][w]_ min [.] [By]

Lemma 16.1, _sw_ _≤_ 2 _[R]_ [Σ] _sw_ min, so 2 _[u][w]_ [+] _[R]_ [Σ] _Xδ_ [lo][(] _[s][w]_ min [)] _[≥]_ _[X]_ [and] _[u][w]_ min _[≤]_ _[u][w]_ [+] _[ R]_ [Σ][.] [Thus] [all] [shifts] [lie]



Lemma 16.1, _sw_ _≤_ 2 _[R]_ [Σ] _sw_ min, so 2 _[u][w]_ [+] _[R]_ [Σ] _Xδ_ [lo] _j_ [(] _[s][w]_ min [)] _[≥]_ _[X]_ [and] _[u][w]_ min _[≤]_ _[u][w]_ [+] _[ R]_ [Σ][.] [Thus] [all] [shifts] [lie]

in a set of at most _R_ Σ + 1 _< j_ [2] _/_ 82 integers, by (5.1). 
**Proposition** **6.11** (Terminal error) **.** _Let_ _t ≥_ 16 [16544] _be_ _odd._ _For_ _j_ _≥_ _j_ 0 _and_ _every_ _X_ _reachable_ _at_
_j,_



_|Zj,X_ [term][(] _[t]_ [)] _[ −]_ _[Z][j]_ [(] _[t]_ [)] _[| ≤]_ _[T][j]_ [= 5] _[j]_ [9] _[/]_ [2] _[g][j/]_ [2][�]



2Mo(2 [12] _g_ _[j]_ ) + (2 [32] + 2 [29] ) _g_ _[−]_ [6] _[j]_ + 2 _[−]_ [29] _[−][j/]_ [56][�] _,_



_and_ _for_ _j_ _≥_ _J_ c



_Tj_ _≤_ 2 [169] _·_ 0 _._ 993 _[j]_ ; (6.9)
_in_ _particular,_ _for_ _j_ _≥_ _J_ c _,_



_j,X_ [term][(] _[t]_ [)] _[ −]_ _[Z][j]_ [(] _[t]_ [)] _[|][ <]_ [ 2] _[−]_ [29] _[.]_ (6.10)



_|Z_ [term]



_Proof._ We follow [7, Proposition 5.2]. Put _Q_ = _d_ [hi] _δj_ [+] _[ k][j]_ _[<]_ [ 2] _[δ][j]_ [,] [and] [group] [the] [words] [of] _[L][j]_ [by] [their]

terminal shift; by Lemma 6.10 there are fewer than _j_ [2] _/_ 82 groups. For each shift 0 _≤_ _u_ _≤_ 2 _rδj_
define on _GQ_




 - _Tv,Qρkj_ _._

_v∈_ FC _u_ ( _δj_ _,Rj_ )

_v_ fails (5.9)



_Du_ [term] =




 

_v∈_ FC _u_ ( _δj_ _,Rj_ )



_Tv,Qρkj_ _−_ _ρkj_ _◦_ pr _Q,kj_ _,_ _D_ ˜ _u_ [term] =



_Tv,Qρkj_ _−_ _ρkj_ _◦_ pr _Q,kj_ _,_ _D_ ˜ _u_ [term]



By (3.7), _Z_ [term]



_u_




_w_ : _uw_ = _u_ [wt(] _[w]_ [)]



By (3.7), _Zj,X_ [term][(] _[t]_ [)] _[ −]_ _[Z][j]_ [(] _[t]_ [) =] [�] _u_ - _w_ : _uw_ = _u_ [wt(] _[w]_ [)] - _Du_ term _−_ _D_ [˜] _u_ [term] �( _sw_ ). Lemma 4.8 with _ι_ = o at the

levels _kj, kj_ and Lemma 15.7 give _⟨|Du_ [term] _|⟩Q_ _≤_ 2Mo( _kj_ ) + 2 [116] _δj_ _[−]_ [6] + 2 _[−]_ [(] _[R][j]_ [+1)] ; also _D_ [˜] _u_ [term] _≥_ 0 and,



_j,X_ [term][(] _[t]_ [)] _[ −]_ _[Z][j]_ [(] _[t]_ [) =] [�]



_u_ [term] _|⟩Q_ _≤_ 2Mo( _kj_ ) + 2 [116] _δj_ _[−]_ [6]



_j_ _[−]_ [6] + 2 _[−]_ [(] _[R][j]_ [+1)] ; also _D_ [˜] _u_ [term]




- _Du_ term _−_ _D_ [˜] _u_ [term]



_u_



levels _kj, kj_ and Lemma 15.7 give _⟨|Du_ [term] _|⟩Q_ _≤_ 2Mo( _kj_ ) + 2 [116] _δj_ + 2 [(] _[R][j]_ [+1)] ; also _Du_ [term] _≥_ 0 and,

by (3.6), its mean is the mass of the words failing the mask, at most 2 [113] _δj_ _[−]_ [6] by the same lemma.

Apply (5.8) to each group and sum over fewer than _j_ [2] _/_ 82 shifts; as 344 _/_ 82 _<_ 5,



_|Zj,X_ [term][(] _[t]_ [)] _[ −]_ _[Z][j]_ [(] _[t]_ [)] _[| ≤]_ [5] _[j]_ [9] _[/]_ [2] _[g][j/]_ [2][�]



2Mo( _kj_ ) + (2 [116] + 2 [113] ) _δj_ _[−]_ [6] + 2 _[−]_ [(] _[R][j]_ [+1)][�]



_._


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 21


This is at most _Tj_ : Mo( _kj_ ) _≤_ Mo(2 [12] _g_ _[j]_ ) by (6.2) and monotonicity, _δj_ _≥_ 2 [14] _g_ _[j]_ by Lemma 15.1(1),
and _Rj_ + 1 _≥_ 29 + _j/_ 56.

Let _j_ _≥_ _J_ c and _xj_ = 2 [12] _g_ _[j]_ . By (4.5), _Tj_ _≤_ _τ_ 1( _j_ ) + _τ_ 2( _j_ ) + _τ_ 3( _j_ ) + _τ_ 4( _j_ ) with



_τ_ 1 = 1260 _j_ [9] _[/]_ [2] _g_ _[j/]_ [2] _BF_ (o) _x_ _[−]_ _j_ _[a]_ [o]



_j_ _[,]_




_[−]_ _j_ _[a]_ [o] log _xj,_ _τ_ 2 = 1050 _j_ [9] _[/]_ [2] _g_ _[j/]_ [2] _x_ _[−]_ _j_ [2]



_τ_ 3 = 5(2 [32] + 2 [29] ) _j_ [9] _[/]_ [2] _g_ _[−]_ [11] _[j/]_ [2] _,_ _τ_ 4 = 5 _·_ 2 _[−]_ [29] _j_ [9] _[/]_ [2] _g_ _[j/]_ [2] 2 _[−][j/]_ [56] _._


Each _τi_ ( _j_ +1) _/τi_ ( _j_ ) is below 0 _._ 993. Indeed (1+1 _/j_ ) [9] _[/]_ [2] _≤_ (23001 _/_ 23000) [9] _[/]_ [2] ; log _xj_ +1 _/_ log _xj_ _≤_ 1+1 _/j_
since log _xj_ _≥_ _j_ log _g_ ; and _g_ [1] _[/]_ [2] _[−][a]_ [o] _<_ [100] 101 [,] _[g][−]_ [3] _[/]_ [2] _[<]_ [100] 101 [.] [So] [the] [four] [ratios] [are] [at] [most] [100] 101 [(] [23001] 23000 [)][11] _[/]_ [2][,]

100 [and (] [101] [after raising]
101 [(] 23000 [23001] [)][9] _[/]_ [2][, (] [100] 101 [)][11] _[/]_ [2][(] [23001] 23000 [)][9] _[/]_ [2] 100 [)][1] _[/]_ [2][2] _[−]_ [1] _[/]_ [56][(] [23001] 23000 [)][9] _[/]_ [2][, and each is below 0] _[.]_ [993;]
to the powers 2, 2, 2 and 56 these are comparisons of rationals. At _j_ = _J_ c, with log2 _BF_ (o) _<_
325 _._ 7939550288 (Lemma A.6(3)), interval arithmetic gives _τ_ 1 _<_ 2 _[−]_ [65] _[.]_ [35], _τ_ 2 _<_ 2 _[−]_ [444], _τ_ 3 _<_ 2 _[−]_ [1716]

and _τ_ 4 _<_ 2 _[−]_ [207], so _TJ_ c _<_ 2 _[−]_ [65] _[.]_ [3] _<_ 2 [169] _·_ 0 _._ 993 _[J]_ [c], the right side being above 2 _[−]_ [64] _[.]_ [1] . Hence (6.9) holds
for every _j_ _≥_ _J_ c, and (6.10) follows from 2 [169] _·_ 0 _._ 993 [23000] _<_ 2 _[−]_ [64] . 

6.5. **The** **census.** The terminal weighted density weighs each source by _ρkj_, which might be large
on a few residues; the census bounds it by the terminal weight, splitting _ρkj_ into a bounded part
at a lower level and a remainder Φ of small average, on which distinct sources cannot concentrate.
As in [7, Proposition 5.3], it is applied through the maps lift _i_ ( _s_ ) = 4 _[i]_ _s_ + (4 _[i]_ _−_ 1) _/_ 3, _i ≥_ 0.


**Proposition** **6.12** (Census) **.** _Let_ 0 _≤_ _m ≤_ _q_ _be_ _integers_ _and_ _let_ _X_ _≥_ 3 _[q]_ _be_ _real._ _Let_ _S_ _be_ _a_ _set_ _of_
_integers_ _in_ [ _X,_ 32 _X_ ) _with_ _nonnegative_ _weights_ _υs_ _≤_ _t/X._ _Suppose_ w _,_ Φ _≥_ 0 _on_ _Gq,_ 0 _≤_ w _≤_ _U_ _on_

_Gm,_ _and_ w _≤_ w _◦_ pr _q,m_ +Φ _._ _Then_



4 _[−][i]_ w(lift _i_ ( _s_ )) _≤_ [4] 3 _[U]_

_s∈S_






_s∈S_



_υs_






_i≥_ 0



_υs_ + 44 _t⟨_ Φ _⟩q._ (6.11)



_Proof._ The contribution from w is at most _U_ [�]



_Proof._ The contribution from w is at most _U_ [�] _s_ _[υ][s]_ - _i≥_ 0 [4] _[i]_ [=] 3 _[U]_ [�] _s_ _[υ][s]_ [.] [For] [each] [fixed] _[i]_ [,] [lift] _[i]_ [is] [a]

permutation of _Gq_ because 4 _[i]_ is a unit. Each residue class contains at most 31 _X/_ 3 _[q]_ + 1 _≤_ 33 _X/_ 3 _[q]_



_s_ _[υ][s]_




- _i≥_ 0 [4] _[−][i]_ [=] [4] 3



integers of [ _X,_ 32 _X_ ), since _X_ _≥_ 3 _[q]_ . As the elements of _S_ are distinct and Φ _≥_ 0,



33 _X_ 3 _[q]_

_y∈Gq_






_s∈S_



_υs_ Φ(lift _i_ ( _s_ )) _≤_ _[t]_

_X_



Φ( _y_ ) = 33 _t⟨_ Φ _⟩q._



Summing against 4 _[−][i]_ gives 44 _t⟨_ Φ _⟩q_ . This counting is that of [7, Proposition 5.3]. 

The bounded part is obtained by clipping the residue density: discarding the words of atypical
degree or large offset leaves a subdensity bounded by packing, at a cost that is small on average.


**Lemma** **6.13** (Finite clipping) **.** _Let_ _n_ _≥_ 3 _and_ 1 _≤_ _m_ _≤_ _n_ _be_ _integers_ _and_ _B_ _>_ 0 _real._ _There_ _is_
_ρ_ ~~_m_~~ : _Gm_ _→_ R _with_



2 _[,]_ _⟨ρm −_ _ρm⟩m_ _≤_ 2 _n_ _[−]_ [8] + [2][13] _[√]_ _B_ _[n]_ [ log] _[ n]_



0 _≤_ _ρm_ _≤_ _ρm,_ _ρm_ _≤_ _[B]_



_._
_B_



_√_

_Proof._ Put _ℓ_ cl = - 256 _m_ log _n_ ~~�~~ + _⌈_ 64 log _n⌉_, _l_ cl = _⌈_ log2(8 _·_ 3 _m/B_ ) _⌉_ and _x_ cl = _B/_ (4(2 _ℓ_ cl + 1)), and

let _V_ be the set of words _u_ of length _m_ with _|_ deg( _u_ ) _−_ 2 _m|_ _≤_ _ℓ_ cl, deg( _u_ ) _≥_ _l_ cl and off( _u_ ) _≤_ _x_ cl.
Let _ρ_ ~~_m_~~ ( _y_ ) = 3 _[m]_ P( _W≤m_ _∈V,_ [off( _W≤m_ )] _m_ = _y_ ), so 0 _≤_ _ρ_ ~~_m_~~ _≤_ _ρm_ . Fix _y_ and a degree _l_ _≥_ _l_ cl. The
integers 2 _[l]_ off( _u_ ), for the words _u_ _∈V_ of degree _l_ with offset residue _y_, are distinct, since offsets
determine words of a fixed length [9, Lemma 6.2], lie in [0 _,_ 2 _[l]_ _x_ cl] and are congruent modulo 3 _[m]_ ; so
there are at most 2 _[l]_ _x_ cl3 _[−][m]_ + 1 of them, each of probability 2 _[−][l]_ . Summing over the at most 2 _ℓ_ cl + 1
degrees _l ≥_ _l_ cl,



_Proof._ Put _ℓ_ cl =



_ρ_ ~~_m_~~ ( _y_ ) _≤_ (2 _ℓ_ cl + 1) _x_ cl + 3 _[m]_ [�]

_l≥l_ cl



2 _[−][l]_ = _[B]_ _[≤]_ _[B]_
4 [+ 2] _[ ·]_ [ 3] _[m]_ [2] _[−][l]_ [cl] 2 _[.]_


22 KENNY LAU


The mean _⟨ρm_ _−_ _ρ_ ~~_m_~~ _⟩m_ is the probability that _W≤m_ _∈V/_ . By (4.6), whose exponent is at least
8 log _n_ at _x_ = _ℓ_ cl, P( _|_ deg _m_ ( _W_ ) _−_ 2 _m| > ℓ_ cl) _≤_ 2 _n_ _[−]_ [8] . Next P(deg _m_ ( _W_ ) _< l_ cl) _≤_ 2 _[l]_ [cl] _[−]_ [1] E2 _[−]_ [deg] _[m]_ [(] _[W]_ [)] =
2 _[l]_ [cl] _[−]_ [1] 3 _[−][m]_ _<_ 8 _/B_ . By Lemma 4.3, P(off( _W≤m_ ) _>_ _x_ cl) _<_ 7 _/x_ cl = 28(2 _ℓ_ cl + 1) _/B_, and 2 _ℓ_ cl + 1 _<_
32 _[√]_ _n_ log _n_ + 128 log _n_ + 5 _≤_ 165 _[√]_ _n_ log _n_, as log _n ≥_ 1 and log _n ≤_ _[√]_ _n_ log _n_ . Finally 8 + 28 _·_ 165 _<_
2 [13] . 

Let _t_ _≥_ 16 [16544] be odd and not _S_ -periodic, let _X_ be reachable at _j_, and let _w_ _∈_ _Lj_ . A word
_v_ _∈_ FC [term] ( _w, δj, Rj_ ) with overshoot _o_ gives, after subtracting 2 _i_ from its last letter, _i_ = _⌊o/_ 2 _⌋_, a



_v_ _∈_ FC _X_ ( _w, δj, Rj_ ) with overshoot _o_ gives, after subtracting 2 _i_ from its last letter, _i_ = _⌊o/_ 2 _⌋_, a

word _v_ _[′]_ _∈_ FC [term] _X_ ( _w, δj,_ 1) with the same length, the same earlier letters and the mask, and with

src( _v, sw_ ) = lift _i_ (src( _v_ _[′]_ _, sw_ )) and wt( _v_ ) = 4 _[−][i]_ wt( _v_ _[′]_ ), since adding 2 to the last letter turns a source
_s_ _[′]_ into 4 _s_ _[′]_ + 1 [7, proof of Proposition 5.3]; and ( _v_ _[′]_ _, i_ ) determines _v_ . So _Zj,X_ [term][(] _[t]_ [)] [is] [at] [most] [the]

left side of (6.11) for w = _ρkj_, _S_ = Src _j,X_ ( _t_ ) and the weights _υs_ = wt( _wv_ _[′]_ ) _≤_ _t/X_ of the sources
_s_ = src( _v_ _[′]_ _, sw_ ), whose total is _βj,X_ [term][(] _[t]_ [).]

If _Lj_ is empty, _Zj,X_ [term][(] _[t]_ [)] [=] [0] [and] [(6.12)] [below] [is] [trivial;] [otherwise] [reachability,] _[s][w]_ _[≥]_ [16] _[δ][j]_ [and]

_rδj_ _≤_ 3 _δj/_ 10 give _X_ _>_ 16 _[δ][j]_ _/_ (4 _·_ 3 _[δ][j]_ ) _>_ 3 _[k][j]_ . Let _n_ _≥_ _n_ 0 be an integer and _B_ _>_ 0, and put
_m_ = min( _kj, n_ ). Apply Proposition 6.12 with _q_ = _kj_, w = _ρ_ ~~_m_~~ of Lemma 6.13, _U_ = _B/_ 2 and
Φ = ( _ρm −_ _ρ_ ~~_m_~~ ) _◦_ pr _kj_ _,m_ + _|ρkj_ _−_ _ρm ◦_ pr _kj_ _,m |_, which is nonnegative with _ρkj_ _≤_ _ρm ◦_ pr _kj_ _,m_ +Φ. The
second term of Φ vanishes if _kj_ _≤_ _n_, and otherwise has mean at most Mo( _n_ ) _≤_ 2 [365] _n_ _[−][a]_ [o] log _n_ by
(4.4) and (4.5). Hence, for every integer _n ≥_ _n_ 0 and real _B_ _>_ 0,



_v_ _, sw_ ), whose total is _βj,X_ [(] _[t]_ [).]

If _Lj_ is empty, _Zj,X_ [term][(] _[t]_ [)] [=] [0] [and]



_j,X_ [term][(] _[t]_ [)] _[ ≤]_ [2]



_Z_ [term]



_j,X_ [(] _[t]_ [) + 44] _[t]_
3 _[Bβ]_ [term]




2 _n_ _[−]_ [8] + [2][13] _[√][n]_ [ log] _[ n]_ + 2 [365] _n_ _[−][a]_ [o] log _n_
_B_




_._ (6.12)



With _n_ and _B_ chosen from _t_, the error term becomes negligible:



_j,X_ [term][(] _[t]_ [)] _[ ≤]_ [2][177] _[t]_ [14] _[/]_ [11] _[β]_ _j,X_ [term]



_Z_ [term]



_j,X_ [term][(] _[t]_ [) + 2] _[−]_ [32] _[.]_ (6.13)



Indeed, write _a_ = _a_ - and f = 1 + log _t_, and take _n_ = _⌈xt⌉_ with _xt_ = (2 [420] _t_ f) [1] _[/a]_ _≥_ 2 [420] _[/a]_ _>_ _n_ 0,
and _B_ = 2 [52] _t_ _[√]_ _n_ log _n_ . Then _n_ _<_ 2 _xt_ and log _n_ _≤_ log 2 + [1] [(420 log 2 + log] _[ t]_ [ + log][ f][)] _[≤]_ [256][f][,] [using]



and _B_ = 2 [52] _t_ _n_ log _n_ . Then _n_ _<_ 2 _xt_ and log _n_ _≤_ log 2 + _a_ [(420 log 2 + log] _[ t]_ [ + log][ f][)] _[≤]_ [256][f][,] [using]

log f _≤_ log _t_ and 1 + [420] _<_ 256. So 2 [365] _n_ _[−][a]_ log _n_ _≤_ 2 [365+8] _[−]_ [420] _/t_, 2 _n_ _[−]_ [8] _≤_ 2 _/x_ [8] _[≤]_ [2] _[−]_ [419] _[/t]_ [and]



_a_ _<_ 256. So 2 [365] _n_ _[−][a]_ log _n_ _≤_ 2 [365+8] _[−]_ [420] _/t_, 2 _n_ _[−]_ [8] _≤_ 2 _/x_ [8] _t_



log f _≤_ log _t_ and 1 + [420] _a_ _<_ 256. So 2 [365] _n_ _[−][a]_ log _n_ _≤_ 2 [365+8] _[−]_ [420] _/t_, 2 _n_ _[−]_ [8] _≤_ 2 _/x_ [8] _t_ _[≤]_ [2] _[−]_ [419] _[/t]_ [and]

2 [13] _[√]_ _n_ log _n/B_ = 2 _[−]_ [39] _/t_ ; and 44(2 _[−]_ [47] + 2 _[−]_ [419] + 2 _[−]_ [39] ) _<_ 2 _[−]_ [32] . Moreover

~~�~~ 9 [210] 1 1 [1] 5000 28693
_n_ log _n ≤_ 2 2 [+] _a_ _t_ 2 _a_ f 2 [+] 2 _a_ _<_ 2 [117] _t_ 18693 f 37386 _,_


and, as _t_ [1079] _[/]_ [205623] _≥_ 1 + 1079 [f][28693] _[/]_ [37386] _[≤]_ [f] _[≤]_ [205623] _[<]_ [2][8] _[t]_ [1079] _[/]_ [205623][.] [Since]
205623 [log] _[ t]_ [,] 1079 _[t]_ [1079] _[/]_ [205623]
1 + 18693 [5000] [+] 2056231079 [=] [14] 11 [,] _[B]_ _[<]_ [2][52+117+8] _[t]_ [14] _[/]_ [11][,] [and] [(6.12)] [gives] [(6.13).] [Since] _[β]_ _j,X_ [term][(] _[t]_ [)] _[≤]_ _[β][X]_ [(] _[t]_ [),] [the]
same bound holds with _βX_ ( _t_ ).


7. Proof of the main theorem


This section combines the key estimates into a count for a target _t_ satisfying the hypotheses
of Section 2 (Proposition 7.1), chooses a seed that satisfies them (Proposition 7.3), and deduces
Theorem 1.3, using the step bounds of Section 8.


7.1. **The** **count** **under** **the** **hypotheses.**


**Proposition** **7.1** (Count under the hypotheses) **.** _Let_ _t_ _≥_ 16 [16544] _be_ _odd_ _and_ _not_ _S-periodic,_ _with_
_Zj_ 0( _t_ ) _>_ 7 [6] [+ 2] _[−]_ [28] _[.]_ _[Then]_ _[every]_ _[real]_ _[X]_ _[≥]_ [2][2][352] _[t]_ _[is]_ _[reachable]_ _[at]_ _[some]_ _[generation]_ _[j]_ _[≥]_ _[J]_ [c] _[,]_ _[and]_ _[at]_ _[every]_

_such_ _j_



9 [210]
2 [+] _a_ _t_



1 1 [1] 5000 28693
2 _a_ f 2 [+] 2 _a_ _<_ 2 [117] _t_ 18693 f 37386 _,_



_βj,X_ [term][(] _[t]_ [)] _[ >]_ [ 2] _[−]_ [207] _[t][−]_ [14] _[/]_ [11] _[,]_ # Src _j,X_ ( _t_ ) _>_ 2 _[−]_ [207] _t_ _[−]_ [25] _[/]_ [11] _X._ (7.1)

_Proof._ Proposition 6.9 gives _j_ . As _j_ _≥_ _J_ c _>_ _j_ 0, Lemma 6.3 gives _Zj_ ( _t_ ) _>_ 2 _[−]_ [28], and (6.10) gives
_Zj,X_ [term][(] _[t]_ [)] _[ >]_ [ 2] _[−]_ [28] _[ −]_ [2] _[−]_ [29] [= 2] _[−]_ [29][.] [By] [(6.13),]

_βj,X_ [term][(] _[t]_ [)] _[ >]_ [ (2] _[−]_ [29] _[ −]_ [2] _[−]_ [32][)2] _[−]_ [177] _[t][−]_ [14] _[/]_ [11] [= 7] _[ ·]_ [ 2] _[−]_ [209] _[t][−]_ [14] _[/]_ [11] _[>]_ [ 2] _[−]_ [207] _[t][−]_ [14] _[/]_ [11] _[,]_


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 23


and the second bound follows by (5.10). 

These hypotheses follow from (H1)–(H4): (H3) is _t_ _≥_ 2 [66176] = 16 [16544], not being _S_ -periodic is
(H2), and (H4) gives _Zj_ 0( _t_ ) = _Zj_ 0( _y_ 0) _>_ 15 [13] _[>]_ [6] 7 [+ 2] _[−]_ [28] [by] [Lemma] [6.4,] [as] 15 [13] _[−]_ 7 [6] [=] 1051 [.]


7.2. **Choosing** **a** **seed.** A general target need not satisfy the hypotheses of Proposition 7.1, so we
apply it to a _seed_ _t_ 1 that does, chosen among the integers that reach the target in one odd step. Let
_t_ be a positive integer with 3 ∤ _t_ . As 2 [66178] = 4 [33089] _≡_ 1 (mod 3), exactly one _a_ _[◦]_ _∈{_ 66178 _,_ 66179 _}_
has 2 _[a][◦]_ _t_ _≡_ 1 (mod 3), and the _candidate_ _seeds_ are the integers (2 _[a]_ _t −_ 1) _/_ 3 with _a_ _≡_ _a_ _[◦]_ (mod 2)
and _a ≥_ _a_ _[◦]_ . They increase with _a_, and 3 _·_ (2 _[a]_ _t −_ 1) _/_ 3 + 1 = 2 _[a]_ _t_, so a candidate reaches _t_ after one
odd step and _a_ halvings.


**Lemma** **7.2** (Candidate residues) **.** _Let t_ _[′]_ _be an integer with t_ _[′]_ _≡_ 1 (mod 3) _,_ _and let q, i_ 0 _∈_ N _._ _Then_
_the_ _integers_ (4 _[i]_ _t_ _[′]_ _−_ 1) _/_ 3 _,_ _i_ 0 _≤_ _i < i_ 0 + 3 _[q]_ _,_ _meet_ _every_ _residue_ _class_ _modulo_ 3 _[q]_ _exactly_ _once._

_Proof._ For _t_ _[′]_ = 1 this is [7, Lemma 4.1]. First, ord3(4 _[e]_ _−_ 1) = 1 + ord3( _e_ ) for every integer
_e_ _≥_ 1, by induction on ord3( _e_ ). If 3 ∤ _e_, then (4 _[e]_ _−_ 1) _/_ 3 = [�] _i<e_ [4] _[i]_ _[≡]_ _[e]_ _[≡]_ [0] [(mod] [3).] [If] _[e]_ [=] [3] _[e][′]_ [,]

put _x_ = 4 _[e][′]_ = 1 + 3 _z_ ; then 4 _[e]_ _−_ 1 = ( _x −_ 1)( _x_ [2] + _x_ + 1) with _x_ [2] + _x_ + 1 = 3 + 9 _z_ + 9 _z_ [2], so
ord3(4 _[e]_ _−_ 1) = ord3(4 _[e][′]_ _−_ 1) + 1. Now let _i_ 0 _≤_ _i < i_ _[′]_ _< i_ 0 + 3 _[q]_ and _e_ = _i_ _[′]_ _−_ _i_, so ord3( _e_ ) _< q_ . The
difference of the two integers is 4 _[i]_ _t_ _[′]_ (4 _[e]_ _−_ 1) _/_ 3, and since 3 ∤ 4 _[i]_ _t_ _[′]_ its 3-adic order is ord3( _e_ ) _<_ _q_ . So
the 3 _[q]_ integers are pairwise incongruent modulo 3 _[q]_ . 

With _DA_ as in Section 1, the integer comparison 3 [200] _<_ 2 [317] and (6.7) give


[317]
log2 _DA_ = 2 [2][163] _>_ 2 [4+] 200 _[d]_ [0] _>_ 16 _·_ 3 _[d]_ [0] _._ (7.2)


**Proposition** **7.3** (The seed) **.** _Let_ _t_ _be_ _a_ _positive_ _integer_ _with_ 3 ∤ _t._ _There_ _is_ _a_ _candidate_ _seed_
_t_ 1 = (2 _[a]_ _t −_ 1) _/_ 3 _with_ _a <_ 66180 + 4 _·_ 3 _[d]_ [0] _that_ _is_ _odd,_ _not_ _S-periodic,_ _satisfies_

2 [66176] _t < t_ 1 _<_ 2 [5] _[·]_ [3] _[d]_ [0] _t < DAt_ _and_ _Zj_ 0( _t_ 1) _>_ [13] 15 _[,]_

_and_ _reaches_ _t_ _in_ 1 + _a_ _ordinary_ _steps;_ _S_ ( _t_ 1) _is_ _the_ _odd_ _part_ _of_ _t._

_Proof._ By Proposition 6.7 there is _y_ 0 _∈_ _Gd_ 0 with _Zj_ 0( _y_ 0) _>_ [13] 15 [.] [Apply] [Lemma] [7.2] [with] _[t][′]_ [=] [2] _[a][◦][t]_

and _q_ = _d_ 0, once with _i_ 0 = 0 and once with _i_ 0 = 3 _[d]_ [0] : this gives two candidate seeds (4 _[i]_ _t_ _[′]_ _−_ 1) _/_ 3,
_i_ _<_ 2 _·_ 3 _[d]_ [0], congruent to _y_ 0 modulo 3 _[d]_ [0], with _a_ = _a_ _[◦]_ + 2 _i_ _≤_ 66177 + 4 _·_ 3 _[d]_ [0] . Each is odd, as
2 _[a]_ _t −_ 1 is odd, satisfies _Zj_ 0 = _Zj_ 0( _y_ 0) by Lemma 6.4, and lies between (2 [66178] _t −_ 1) _/_ 3 _>_ 2 [66176] _t_ and
2 _[a]_ _t/_ 3 _<_ 2 [5] _[·]_ [3] _[d]_ [0] _t_ _<_ _DAt_, as 66177 _<_ 3 [11] _≤_ 3 _[d]_ [0] and by (7.2). Since 3 _t_ 1 + 1 = 2 _[a]_ _t_, _S_ ( _t_ 1) is the odd
part of _t_, so the two candidates have the same image under _S_, and by Lemma 3.2(1) at most one
of them is _S_ -periodic. 

7.3. **General** **targets.** Every integer that reaches the seed reaches _t_, so Proposition 7.1 for the
seed counts integers reaching _t_ . Let _t_ be a positive integer with 3 ∤ _t_, fix _t_ 1 as in Proposition 7.3.


**Proposition** **7.4.** _For_ _every_ _real_ _X_ _≥_ _DAt,_ _at_ _least_ _X/_ ( _t_ [25] _[/]_ [11] _DA_ ) _odd_ _n_ _<_ _X_ _reach_ _t_ _within_
_⌊_ 10 _._ 46 log( _n/t_ ) _⌋_ _ordinary_ _steps_ _and_ _reach_ _the_ _odd_ _part_ _of_ _t_ _within_ _⌊_ 3 _._ 4881 log( _n/t_ ) _⌋_ _accelerated_
_steps._


_Proof._ As _d_ 0 _≥_ 352, 2 [352] _≤_ 2 _[d]_ [0] _<_ 3 _[d]_ [0], so (7.2) gives 5 + 2 [352] + 5 _·_ 3 _[d]_ [0] _<_ 16 _·_ 3 _[d]_ [0] _<_ log2 _DA_ and
212 + [125] 11 [3] _[d]_ [0] _[<]_ [log][2] _[ D][A]_ [.] [Hence] _[X/]_ [32] _[≥]_ [2][2][352][+5] _[·]_ [3] _[d]_ [0] _[t]_ _[>]_ [2][2][352] _[t]_ [1][.] [The] [seed] _[t]_ [1] [is] [odd,] [not] _[S]_ [-periodic,]
at least 2 [66176] = 16 [16544], and has _Zj_ 0( _t_ 1) _>_ 15 [13] _[>]_ [6] 7 [+ 2] _[−]_ [28][,] [so] [Proposition] [7.1] [applies] [to] [it] [at] _[X/]_ [32:]

at some _j_ _≥_ _J_ c with _X/_ 32 reachable,




_[−]_ 1 [25] _[/]_ [11] _X_ _>_ 2 _[−]_ [212] _[−]_ [125] 11



# Src _j,X/_ 32( _t_ 1) _>_ 2 _[−]_ [212] _t_ _[−]_ 1 [25] _[/]_ [11]




[125] 11 [3] _[d]_ [0] _t_ _[−]_ [25] _[/]_ [11] _X_ _≥_ _X_

_t_ [25] _[/]_ [11] _DA_



_._


24 KENNY LAU


Every source in Src _j,X/_ 32( _t_ 1) is odd, lies in [ _X/_ 32 _, X_ ), and satisfies both step bounds by Proposition 8.4. 

_Proof_ _of_ _Theorem_ _1.3._ Let _c_ ( _t_ ) be as in Section 1 and _X_ _>_ 0. If _X_ _≥_ _DAt_, Proposition 7.4 gives at
least _c_ ( _t_ ) _X_ _≥⌊c_ ( _t_ ) _X⌋_ odd _n_ _<_ _X_ with both step bounds. If _X_ _<_ _DAt_, then _c_ ( _t_ ) _X_ _<_ _t_ _[−]_ [14] _[/]_ [11] _≤_ 1,
so _⌊c_ ( _t_ ) _X⌋_ = 0. 

8. The number of steps


This section proves the step bounds used in Proposition 7.4 (Proposition 8.4), following [7,
Section 7]: the steps beyond the heuristic log( _s/t_ ) _/_ log(4 _/_ 3) of Section 2 are paid by the deviation
of the degree from twice the length, which the lines, the length restriction and the mask bound,
and by the steps from the seed to the target.

Throughout, _t_ and _t_ 1 are as in Section 7.3; only _t_ 1 odd, 3 _t_ 1 + 1 = 2 _[a]_ _t_ and _t_ 1 _>_ 2 [66176] _t_ are used.
For a generation _j_ define, suppressing _j_,




_,_ _c_ src = [28559]

100000 _[.]_




- 1
3 +
4096






_i<j_



_ℓ_ [c] _δi_ _[,]_ _c_ step = log



_δ_ Σ =






_i≤j_



_δi,_ _ℓ_ [c] Σ [=]



_c_ step bounds each step log(3 + 1 _/y_ ) of an inverse trajectory with values _y_ _≥_ 4096, and _c_ src is the
rate in Lemma 8.3. We use (2 _−_ log2 3) log 2 = log(4 _/_ 3) and



287682
_<_ log [4]
10 [6] 3




[4] log 2 _<_ [347]

3 _[,]_ 500




[347] [7] _c_ step _−_ log 3 _<_ 1 (8.1)

500 _[<]_ 10 _[,]_ 12288 [;]



the first two are Lemma A.1(3), and the last is log(1 + 1 _/_ 12288) _<_ 1 _/_ 12288.



**Lemma** **8.1** (Scale sums) **.** _Let_ _j_ _≥_ _J_ c _._ _Then_ _(1)_ _δj_ _≥_ 2 [40] _j,_ _and_ _hence_ 2 [22] ( _j_ + 1) _≤_ _δ_ Σ _;_ _(2)_
_δj_ _≤_ 16544 + _δ_ Σ _/_ 100 + _j;_ _and_ _(3)_ 9000 _ℓ_ [c] Σ _[≤]_ _[δ]_ [Σ] _[.]_

_Proof._ For (1), let _k_ = _⌊j/_ 70 _⌋≥_ 328; by Lemma 15.1(1) and _g_ [70] _>_ 2, _δj_ _≥_ 16544 _·_ 2 _[k]_ _≥_ 2 [14+] _[k]_, and
2 _[k][−]_ [26] _≥_ 70( _k_ + 1) _> j_ by induction on _k_ _≥_ 328; so _δj_ _≥_ 2 [40] _j_ and 2 [22] ( _j_ + 1) _≤_ 2 [23] _j_ _≤_ _δj_ _≤_ _δ_ Σ. For
(2), _eδ_ _< δ/_ 100 + 1, so



_eδi_ _≤_ 16544 + _[δ]_ [Σ]



_δj_ = 16544 +






_i<j_



100 [+] _[ j.]_




[c] _δ_ _[≤]_ _[ℓ][δ]_ _[≤]_ _[δ]_ [,] [and] [20000] _[ℓ]_ [c] _δ_



For (3), as in [7, (7.1)], _ℓ_ [c]




[c] _δ_ _[≤]_ _[δ]_ [for] _[δ]_ _[≥]_ [2][40] [by] [(5.3).] [The] [scales] [below] [2][40]



sum to less than 101 _·_ 2 [40] (proof of Lemma 6.4), and the other terms contribute at most _δ_ Σ _/_ 20000.
By (1), _δ_ Σ _≥_ _δj_ _≥_ 2 [342], hence 9000 _ℓ_ [c] Σ _[≤]_ [9000] _[ ·]_ [ 101] _[ ·]_ [ 2][40][ +] 20 [9] _[δ]_ [Σ] _[≤]_ _[δ]_ [Σ][,] [as] [9000] _[ ·]_ [ 101] _[ ·]_ [ 2][40] _[<]_ [ 2][60][.] 
Let _j_ _≥_ _J_ c, let _X_ be reachable at _j_ for the target _t_ 1, and let _s_ _∈_ Src _j,X_ ( _t_ 1) be the source of
_wv_, with _w_ = _v_ 0 _· · · vj−_ 1 _∈_ _Lj_ ( _t_ 1) and _v_ _∈_ FC [term] _X_ ( _w, δj,_ 1); we call _s_ a _counted_ _source_ . The word

_wv_ is valid at _t_ 1. Its inverse trajectory from _t_ 1 has one value after each number _k_ = 0 _,_ 1 _, . . ., |wv|_
of letters, the first being _t_ 1 and the last _s_ ; for _i_ _≤_ _j_ the value after _|w<i|_ letters is _sw<i_ _≥_ 16 _[δ][i]_
(Lemma 5.3, as _t_ 1 _>_ 16 [16544] ).



20 [9] _[δ]_ [Σ] _[≤]_ _[δ]_ [Σ][,] [as] [9000] _[ ·]_ [ 101] _[ ·]_ [ 2][40] _[<]_ [ 2][60][.] 



[c] Σ _[≤]_ [9000] _[ ·]_ [ 101] _[ ·]_ [ 2][40][ +] [9]



Let _j_ _≥_ _J_ c, let _X_ be reachable at _j_ for the target _t_ 1, and let _s_ _∈_ Src _j,X_ ( _t_ 1) be the source of
_wv_, with _w_ = _v_ 0 _· · · vj−_ 1 _∈_ _Lj_ ( _t_ 1) and _v_ _∈_ FC [term] _X_ ( _w, δj,_ 1); we call _s_ a _counted_ _source_ . The word



**Lemma** **8.2** (Inverse trajectory of a counted source) **.** _In_ _this_ _notation,_ _(1)_ _every_ _value_ _of_ _the_
_inverse_ _trajectory_ _of_ _wv_ _is_ _at_ _least_ 4096 _;_ _(2)_ deg( _wv_ ) log 2 _≤_ log _s −_ log _t_ 1 + _|wv| c_ step _;_ _and_ _(3)_



deg( _wv_ ) _≥_ 2 _|wv| −_ (2 _−_ log2 3) _ℓ_ [c] Σ




[c] Σ _[−]_ _[j][ −]_ _[δ][j][/]_ [8] _[.]_



_Proof._ For (1), we follow [7, Section 7]. The first value is _t_ 1 _>_ 2 [66176] . Let _y_ be the value after
_k_ letters, where either _|w<i|_ _<_ _k_ _≤|w<i_ +1 _|_ with _i_ _<_ _j_, or _|w|_ _<_ _k_ _≤|wv|_ and _i_ = _j_ . Then
_S_ _[◦]_ [(] _[k][−|][w][<i][|]_ [)] ( _y_ ) = _sw<i_, and _S_ at most doubles every positive odd integer, so _sw<i_ _≤_ 2 _[k][−|][w][<i][|]_ _y_, where
_k −|w<i| ≤_ _d_ [hi] _δi_ _[≤]_ [8] _[δ][i][/]_ [5;] [hence] _[y]_ _[≥]_ [16] _[δ][i]_ [2] _[−]_ [8] _[δ][i][/]_ [5] [= 2][12] _[δ][i][/]_ [5] _[>]_ [ 4096.]

For (2), write _wv_ = ( _a_ 1 _, . . ., a|wv|_ ). If _y_ and _y_ _[′]_ are the values after _k_ and _k_ _−_ 1 letters, then
3 _y_ + 1 = 2 _[a][k]_ _y_ _[′]_, so _ak_ log 2 = log _y_ _−_ log _y_ _[′]_ + log(3 + 1 _/y_ ). Summing over _k_, the first two terms
telescope to log _s −_ log _t_ 1, and by (1) each last term is at most _c_ step; this is [7, (7.4)].


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 25



For (3), which is [7, (7.3)] with _ℓ_ [c]



For (3), which is [7, (7.3)] with _ℓδ_ [in] [place] [of] [his] [width,] [let] _[i]_ _[<]_ _[j]_ [.] By (5.2) with _u_ = _rδi_,

deg( _vi_ ) _≥_ _Hδi,rδi_ ( _|vi|_ ) _>_ 2 _|vi| −_ (2 _−_ log2 3)( _|vi| −_ _δi_ ) _−_ 1, and _|vi| −_ _δi_ _≤_ _ℓ_ [c] _δi_ [by] [the] [length] [restriction.]



deg( _vi_ ) _≥_ _Hδi,rδi_ ( _|vi|_ ) _>_ 2 _|vi| −_ (2 _−_ log2 3)( _|vi| −_ _δi_ ) _−_ 1, and _|vi| −_ _δi_ _≤_ _ℓδi_ [by] [the] [length] [restriction.]

As 2 _−_ log2 3 _>_ 0, deg( _vi_ ) _≥_ 2 _|vi| −_ (2 _−_ log2 3) _ℓ_ [c] _δi_ _[−]_ [1.] [For] _[v]_ [,] [the] [first] [crossing] [and] [the] [mask] [(5.9)]



As 2 _−_ log2 3 _>_ 0, deg( _vi_ ) _≥_ 2 _|vi| −_ (2 _−_ log2 3) _ℓ_ [c] _δi_ _[−]_ [1.] [For] _[v]_ [,] [the] [first] [crossing] [and] [the] [mask] [(5.9)]

give deg( _v_ ) _≥_ _Hδj_ _,uw_ ( _|v|_ ) _≥_ 2 _|v| −_ _δj/_ 8. Summing proves (3). 

**Lemma** **8.3** (Size of a counted source) **.** _Every_ _s ∈_ Src _j,X_ ( _t_ 1) _satisfies_ log( _s/t_ ) _≥_ _c_ src _δ_ Σ _._


_Proof._ This is [7, (7.2)] with this paper’s scales. Apply (5.4) to _vi_ at _sw<i_ _≥_ 16 _[δ][i]_ with _u_ = _rδi_ for
_i_ _<_ _j_, and to _v_ at _sw_ with _u_ = _uw_ _≥_ 0: each word of scale _δ_ multiplies the value by more than
2 _[u][−][r][δ][−]_ [2] (4 _/_ 3) _[δ]_ . Hence log( _s/t_ ) _≥_ log( _t_ 1 _/t_ )+ _δ_ Σ log 3 [4] _[−]_ [(] _[r][δ][j]_ [+2] _[j]_ [+2) log 2.] [By Lemmas 5.1 and 8.1(2),]
_rδj_ _≤_ 103 _[δ][j]_ _[≤]_ [24816] 5 + 10003 _[δ]_ [Σ][ +] 10 [3] _[j]_ [,] [and] [2] _[j]_ [+ 2 +] 10 [3] _[j]_ _[≤]_ [26] 10 [(] _[j]_ [+ 1).] [Since] [log(] _[t]_ [1] _[/t]_ [)] _[>]_ [66176 log 2] _[>]_
248165 log 2 and _j_ + 1 _≤_ _δ_ Σ _/_ 2 [22] by Lemma 8.1(1),



log( _s/t_ ) _≥_ _δ_ Σ




- - 3 26
log [4]

3 _[−]_ [log 2] 1000 [+] 10 _·_ 2 [22]



��
_,_



and by (8.1) the bracket exceeds [287682]

[6]




_−_ [347]
10 [6] 500




[347] - 3 26 - = 598945709 501733 
500 1000 [+] 10 _·_ 2 [22] 2097152000 [=] _[ c]_ [src][ +] 52428800000 [.]



**Proposition** **8.4** (Step bounds) **.** _Let_ _t_ odd _be_ _the_ _odd_ _part_ _of_ _t._ _Each_ _s ∈_ Src _j,X_ ( _t_ 1) _reaches_ _t_ _within_

- 52350 [log(] _[s/t]_ [)] - _ordinary_ _steps_ _and_ _t_ odd _within_ - 3488110000 [log(] _[s/t]_ [)] - _accelerated_ _steps._


_Proof._ As _j_ _≥_ _J_ c, Lemmas 8.1 and 8.3 apply. For the accelerated steps we follow the proof of

[7, Lemma 7.2]. Put _c_ gain = 2 log 2 _−_ _c_ step; by (8.1), log(4 _/_ 3) _−_ 1 _/_ 12288 _<_ _c_ gain _<_ log(4 _/_ 3).
Lemma 8.2(2) and (3), multiplied out with (2 _−_ log2 3) log 2 = log(4 _/_ 3), give



_c_ gain( _|wv|_ + 1) _≤_ log _s −_ log _t_ 1 + _c_ gain + log [4] Σ [+]

3 _[ℓ]_ [c]




_j_ + _[δ][j]_

8




log 2 _._



By Lemma 8.1(3), log [4] 3 _[ℓ]_ Σ [c] _[≤]_ [log] [4] 3 _[δ]_ [Σ] _[/]_ [9000.] [By] [Lemma] [8.1(2),] _[j]_ [+] _[ δ][j][/]_ [8] _[≤]_ [2068 +] 800 _[δ]_ [Σ] [+] [9] 8 _[j]_ [,] [and]

by log 2 _<_ 347 _/_ 500 _<_ 7 _/_ 10 and Lemma 8.1(1), [9] _[j]_ [ log 2] _[<]_ _[δ]_ [Σ] _[/]_ [10][6] [and] _δ_ Σ [log 2] _[<]_ 7 _δ_ Σ [.] [Finally]



By Lemma 8.1(3), log [4]




[4] [4]

3 _[ℓ]_ Σ [c] _[≤]_ [log] 3



by log 2 _<_ 347 _/_ 500 _<_ 7 _/_ 10 and Lemma 8.1(1), [9] _[<]_ _[δ]_ [Σ] _[/]_ [10][6] [and] _δ_ Σ _[<]_ 7 _δ_ Σ [Finally]

8 _[j]_ [ log 2] 800 [log 2] 8000 [.]
_c_ gain + 2068 log 2 _<_ 2069 log 2 _<_ log( _t_ 1 _/t_ ). As 1 _/_ 10 [6] + 7 _/_ 8000 = 219 _/_ 250000, we obtain, as in [7,
(7.6)],



_c_ gain( _|wv|_ + 1) _≤_ log( _s/t_ ) +




- log(4 _/_ 3) 219
+
9000 250000




_δ_ Σ _._ (8.2)



Put _c_ acc = 34881 _/_ 10000, the constant of [7, (7.7)]. Since 0 _≤_ _δ_ Σ _≤_ log( _s/t_ ) _/c_ src, it suffices for
_|wv|_ + 1 _≤_ _c_ acc log( _s/t_ ) that _c_ src + [log(4] 9000 _[/]_ [3)] + 250000219 _[≤]_ _[c]_ [src] _[c]_ [acc] _[c]_ [gain][.] [Using] _[c]_ [gain] _[>]_ [ log(4] _[/]_ [3)] _[ −]_ [1] _[/]_ [12288]

and log(4 _/_ 3) _>_ 287682 _/_ 10 [6], the right side minus the left side exceeds the rational residual




- 1
_c_ src _c_ acc _−_
9000




- 287682 219 25365007801

_−_ _[c]_ [src] _[c]_ [acc] (8.3)
10 [6] 12288 _[−]_ _[c]_ [src] _[ −]_ 250000 [=] 192000000000000000 _[>]_ [ 0] _[.]_



Hence _|wv|_ + 1 _≤_ _c_ acc log( _s/t_ ). Since _s_ reaches _t_ 1 in _|wv|_ accelerated steps and _S_ ( _t_ 1) = _t_ odd, _s_
reaches _t_ odd within _|wv|_ + 1 accelerated steps.

For the ordinary steps we follow the proof of [7, Lemma 7.3]. By Section 3, _s_ reaches _t_ 1 in
_|wv|_ + deg( _wv_ ) ordinary steps, and _t_ 1 reaches _t_ in 1 + _a_ more, where 3 _t_ 1 + 1 = 2 _[a]_ _t_ ; so _s_ reaches _t_
within _N_ ord = _|wv|_ + 1 + deg( _wv_ ) + _a_ ordinary steps. As _t_ 1 _>_ 4096, _a_ log 2 = log(3 _t_ 1 + 1) _−_ log _t ≤_
log _t_ 1 + _c_ step _−_ log _t_, and adding Lemma 8.2(2) gives (deg( _wv_ ) + _a_ ) log 2 _≤_ log( _s/t_ ) + ( _|wv|_ + 1) _c_ step.
With _|wv|_ + 1 _≤_ _c_ acc log( _s/t_ ),



_N_ ord log 2 _≤_ ( _|wv|_ + 1)(log 2 + _c_ step) + log( _s/t_ ) _≤_


It remains to prove the inequality [7, (7.9)],




- _c_ acc(log 2 + _c_ step) + 1� log( _s/t_ ) _._



_c_ acc(log 2 + _c_ step) + 1 _≤_ [523] (8.4)

50 [log 2] _[.]_


26 KENNY LAU


By (8.1) and Lemma A.1(1), _c_ step _<_ (317 _/_ 200) log 2 + 1 _/_ 12288, so it suffices that


             - 523             - _c_ acc
log 2 _≥_
50 _[−]_ [517] 200 _[c]_ [acc] 12288 [+ 1] _[.]_


The bracket is 2886523 _/_ 2000000 _>_ 0, and by log 2 _>_ 693147180 _/_ 10 [9] (Lemma A.1(3)) the difference
of the two sides exceeds


693147180 _c_ acc 43510569153

_·_ [2886523]
10 [9] 2000000 _[−]_ 12288 _[−]_ [1 =] 400000000000000 _[>]_ [ 0] _[.]_


Both step counts are integers, so both bounds may be floored. 

9. The Fourier bound: black points and triangles


This section and the next five prove the Fourier bound (4.2) for both indices _ι ∈{_  - _,_ b _}_ at once,
following Tao’s argument [9, Section 7] with explicit constants; the index enters only through the
parameters of Table 1. Section 11 bounds _|µ_ - _n_ ( _ξ_ ) _|_ by the expected penalty of a random walk, which
gains a factor below 1 at the white points of Definition 9.2, and reduces its decay to a descent step
proved in three cases in Sections 12–14; Section 10 supplies the laws of the walk. Here we describe
the geometry of the points at which the character sum gains no cancellation: these _black_ points
form disjoint triangles, every point bordering a triangle is _white_, and the angles of the points just
above a triangle are close to odd dyadic fractions. In Sections 9–14 the letter _j_ denotes the first
coordinate of a point and _J_ is as in Definition 9.1, and from Section 10 on _b_ (also _b_ _[k]_ ) denotes a
hold word and **b** a list of hold words; the generations, scales and families of Sections 5–7 do not
occur there.


**Definition** **9.1** (Standing conventions) **.** From now on, _n_ _≥_ 1, _J_ = _⌊n/_ 2 _⌋_, _ξ_ _∈_ _Gn_ is a frequency
prime to 3, and _ε_ = 37037 _/_ 10 [6] is the constant of Definition A.2. The objects defined below depend
on _n_ and _ξ_ ; this dependence is suppressed from the notation.


The arguments of this section use only 0 _< ε <_ 1 _/_ 27, which holds as 27 _ε_ = 999999 _/_ 10 [6] .


9.1. **Points, angles, white and black points.** In the character sum, the cancellation contributed
by the _j_ th pair ( _a_ 2 _j−_ 1 _, a_ 2 _j_ ) of letters of the random word _W_ is governed by the angle, defined next,
of the point ( _j,_ deg2 _j_ ( _W_ )) (see Lemma 11.1).


**Definition** **9.2** (Points and angles) **.** A _point_ is an element _p_ = ( _j, l_ ) of _P_ = Z _≥_ 1 _×_ Z; we write
_j_ ( _p_ ) = _j_ and _l_ ( _p_ ) = _l_, the _raw_ _length_ and _height_ of _p_, and add points coordinatewise. Points _p_ = _v_
are _cardinal_ _neighbours_ if _|j_ ( _p_ ) _−_ _j_ ( _v_ ) _|_ + _|l_ ( _p_ ) _−_ _l_ ( _v_ ) _|_ = 1. For _y_ _∈_ _Gn_, let _y_ ˜ _∈_ Z be the representative
of _y_ with _|y_ ˜ _|_ _<_ 3 _[n]_ _/_ 2 (it is unique, as 3 _[n]_ is odd) and put sfr( _y_ ) = _y/_ ˜ 3 _[n]_, the _signed_ _fractional_ _part_ .
The _angle_ of _p_ = ( _j, l_ ) is



_ϑ_ ( _p_ ) = sfr�res( _p_ )� _,_ res( _p_ ) =



�32( _j−_ 1)21 _−l_ 
_n_ _[ξ.]_



A point _p_ is _white_ if _j_ ( _p_ ) _≤_ _J_ and _|ϑ_ ( _p_ ) _|_ _>_ _ε_, and _black_ if _j_ ( _p_ ) _≤_ _J_ and _|ϑ_ ( _p_ ) _|_ _≤_ _ε_ . Points with
_j_ ( _p_ ) _> J_ are neither.


Since the numerator of sfr( _y_ ) is the representative of least modulus,

_y_ _[′]_ _∈_ Z _,_ _y_ _[′]_ _≡_ _y,_ _|y_ _[′]_ _| <_ 3 _[n]_ _/_ 2 = _⇒_ sfr( _y_ ) = _[y][′]_ [;] _|_ sfr( _ky_ ) _| ≤_ _k|_ sfr( _y_ ) _|_ ( _k_ _∈_ N) _,_ (9.1)

3 _[n]_

the second because _k ·_ 3 _[n]_ sfr( _y_ ) represents _ky_ .

Moving a point one step right multiplies its residue by 9, and one step down by 2; the southeast
distance measures the resulting growth of the angle (Lemma 9.4).


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 27


**Definition** **9.3** (Southeast distance and the constant _λ_ ) **.** For points _u, v_ with _j_ ( _u_ ) _≤_ _j_ ( _v_ ) and
_l_ ( _v_ ) _≤_ _l_ ( _u_ ) put the _southeast_ _distance_


se( _u, v_ ) = ( _j_ ( _v_ ) _−_ _j_ ( _u_ )) log 9 + ( _l_ ( _u_ ) _−_ _l_ ( _v_ )) log 2 _,_


so that _e_ [se(] _[u,v]_ [)] = 9 _[j]_ [(] _[v]_ [)] _[−][j]_ [(] _[u]_ [)] 2 _[l]_ [(] _[u]_ [)] _[−][l]_ [(] _[v]_ [)] is a positive integer. Let _λ_ = log 2 _/_ log 9, the slope of the
hypotenuse of a triangle (Definition 9.9).


**Lemma** **9.4** (Southeast transport) **.** _Let_ _u, v_ _∈P_ _with_ _j_ ( _u_ ) _≤_ _j_ ( _v_ ) _and_ _l_ ( _v_ ) _≤_ _l_ ( _u_ ) _,_ _and_ _put_
_k_ = _e_ [se(] _[u,v]_ [)] _._ _Then_ res( _v_ ) = _k_ res( _u_ ) _and_ _|ϑ_ ( _v_ ) _|_ _≤_ _k|ϑ_ ( _u_ ) _|._ _If_ _moreover_ _k|ϑ_ ( _u_ ) _|_ _<_ 1 _/_ 2 _,_ _then_
_ϑ_ ( _v_ ) = _kϑ_ ( _u_ ) _._


_Proof._ As in [9, (7.12)], 3 [2(] _[j]_ [(] _[v]_ [)] _[−]_ [1)] 2 [1] _[−][l]_ [(] _[v]_ [)] = _k ·_ 3 [2(] _[j]_ [(] _[u]_ [)] _[−]_ [1)] 2 [1] _[−][l]_ [(] _[u]_ [)] in Z[1 _/_ 2]; apply [ _·_ ] _n_ and multiply by
_ξ_ . The bound follows from the second part of (9.1), and the equality, as in [9, (7.18)], from its first
part with _y_ _[′]_ = _k ·_ 3 _[n]_ _ϑ_ ( _u_ ). 

**Lemma** **9.5** (Angles are bounded below) **.** _If_ _j_ ( _p_ ) _≤_ _J,_ _then_ 3 _[n]_ [+1] _[−]_ [2] _[j]_ [(] _[p]_ [)] _|ϑ_ ( _p_ ) _|_ _≥_ 1 _/_ 3 _;_ _in_ _particular_
_ϑ_ ( _p_ ) = 0 _._


_Proof._ This is the proof of [9, (7.16)] with _ε_ replaced by _|ϑ_ ( _p_ ) _|_ : for _p_ = ( _j, l_ ) and _k_ = _n_ +1 _−_ 2 _j_ _≥_ 1,
3 _[k]_ res( _p_ ) = 3 _[n][−]_ [1] [2 [1] _[−][l]_ ] _nξ_ is represented by _±_ 3 _[n][−]_ [1], so 1 _/_ 3 = _|_ sfr(3 _[k]_ res( _p_ )) _| ≤_ 3 _[k]_ _|ϑ_ ( _p_ ) _|_ by (9.1). 

9.2. **Angles** **of** **neighbouring** **points.** The proof of [9, Lemma 7.4] assumes 0 _<_ _ε_ _<_ 1 _/_ 100; our
_ε_ is larger, which is why we reprove its ingredients with explicit thresholds. The next lemma is a
quantitative form of the claims (ii) and (iii) of that proof, which concern points with _|ϑ|_ _≤_ 1 _/_ 100:
it recovers the angle of a point exactly from the angles of two cardinal neighbours.

**Lemma** **9.6** (Quantitative claims (ii) and (iii)) **.** _Let_ _p_ = ( _j, l_ ) _∈P_ _and_ _let_ _ϑ_ [¯] 1 _,_ _ϑ_ [¯] 2 _be_ _real_ _numbers_
_with_ _|ϑ_ ( _j, l −_ 1) _| ≤_ _ϑ_ [¯] 2 _._ _Each_ _of_ _the_ _following_ _implies_ 2 _ϑ_ ( _p_ ) = _ϑ_ ( _j, l −_ 1) _:_

(ii) _|ϑ_ ( _j_ + 1 _, l_ ) _| ≤_ _ϑ_ [¯] 1 _and_ 2 _ϑ_ [¯] 1 + 9 _ϑ_ [¯] 2 _<_ 1 _;_
(iii) _j_ _≥_ 2 _,_ _|ϑ_ ( _j −_ 1 _, l_ ) _| ≤_ _ϑ_ [¯] 1 _and_ 18 _ϑ_ [¯] 1 + _ϑ_ [¯] 2 _<_ 1 _._

_Proof._ Write _y_ 2 = 3 _[n]_ _ϑ_ ( _j, l −_ 1); by Lemma 9.4 it represents 2 res( _p_ ). In each case _ϑ_ [¯] 1 _≥_ 0, so _ϑ_ [¯] 2 _<_ 1.

(ii) Let _y_ 1 = 3 _[n]_ _ϑ_ ( _j_ + 1 _, l_ ), which represents 9 res( _p_ ). Then 2 _y_ 1 _−_ 9 _y_ 2 _≡_ 18 res( _p_ ) _−_ 18 res( _p_ ) = 0
and _|_ 2 _y_ 1 _−_ 9 _y_ 2 _| <_ 3 _[n]_, so 2 _y_ 1 = 9 _y_ 2. The integer _y_ 1 _−_ 4 _y_ 2 represents 9 res( _p_ ) _−_ 8 res( _p_ ) = res( _p_ ) and
equals _y_ 2 _/_ 2, of modulus at most _ϑ_ [¯] 2 3 _[n]_ _/_ 2 _<_ 3 _[n]_ _/_ 2. By (9.1), _ϑ_ ( _p_ ) = _y_ 2 _/_ (2 _·_ 3 _[n]_ ).

(iii) Let _y_ 3 = 3 _[n]_ _ϑ_ ( _j_ _−_ 1 _, l_ ), which represents res( _j_ _−_ 1 _, l_ ); then res( _p_ ) = 9 res( _j_ _−_ 1 _, l_ ) and _y_ 2
represents 18 res( _j −_ 1 _, l_ ). As before _|_ 18 _y_ 3 _−_ _y_ 2 _|_ _<_ 3 _[n]_ forces _y_ 2 = 18 _y_ 3, and 9 _y_ 3 = _y_ 2 _/_ 2 represents
res( _p_ ) with modulus less than 3 _[n]_ _/_ 2, so _ϑ_ ( _p_ ) = _y_ 2 _/_ (2 _·_ 3 _[n]_ ). 

**Corollary** **9.7** (Small angles along a row or column) **.** _Let_ ( _j, l_ ) _∈P_ _and_ _m ∈_ N _._

(a) _If_ _|ϑ_ ( _j_ + _m, l_ ) _|_ _≤_ _ε_ _and_ _|ϑ_ ( _j_ + _k, l_ _−_ 1) _|_ _≤_ _ε_ _for_ 0 _≤_ _k_ _<_ _m,_ _then_ _|ϑ_ ( _j_ + _k, l_ ) _|_ _≤_ _ε_ _for_

0 _≤_ _k_ _≤_ _m._
(b) _If_ _|ϑ_ ( _j, l_ ) _| ≤_ _ε_ _and_ _|ϑ_ ( _j_ + _k, l −_ 1) _| ≤_ _ε_ _for_ 1 _≤_ _k_ _≤_ _m,_ _then_ _|ϑ_ ( _j_ + _k, l_ ) _| ≤_ _ε_ _for_ 0 _≤_ _k_ _≤_ _m._

(c) _If_ _|ϑ_ ( _j, l_ ) _| ≤_ _ε_ _and_ _|ϑ_ ( _j_ + 1 _, l_ + _k_ ) _| ≤_ _ε_ _for_ 1 _≤_ _k_ _≤_ _m,_ _then_ _|ϑ_ ( _j, l_ + _k_ ) _| ≤_ _ε_ _for_ 0 _≤_ _k_ _≤_ _m._

_Proof._ Take _ϑ_ [¯] 1 = _ϑ_ [¯] 2 = _ε_, so that 2 _ϑ_ [¯] 1 + 9 _ϑ_ [¯] 2 = 11 _ε_ _<_ 1 and 18 _ϑ_ [¯] 1 + _ϑ_ [¯] 2 = 19 _ε_ _<_ 1. In (a), induct
downwards on _k_ using Lemma 9.6(ii) at ( _j_ + _k, l_ ): _|ϑ_ ( _j_ + _k, l_ ) _|_ = _|ϑ_ ( _j_ + _k, l −_ 1) _|/_ 2 _≤_ _ε_ . In (b),
induct upwards on _k_ using Lemma 9.6(iii) at ( _j_ + _k, l_ ), where _j_ + _k_ _≥_ 2. In (c), induct on _k_ using
Lemma 9.6(ii) at ( _j, l_ + _k_ ), whose right neighbour is ( _j_ +1 _, l_ + _k_ ) and lower neighbour ( _j, l_ + _k−_ 1). 

9.3. **Column** **tops** **and** **canonical** **triangles.** To make the decomposition of the black points
canonical, each black point is assigned the triangle whose corner is reached by moving up through
black points of its column as far as possible and then left through black points of that row, as in
the proof of [9, Lemma 7.4]. Moving up stops: if _p_ = ( _j, l_ ) is black, then ( _j, l_ + _k_ ) is white for
some 1 _≤_ _k_ _≤_ 2 _n_ . Otherwise ( _j, l_ + _k_ ) is black for 0 _≤_ _k_ _≤_ 2 _n_, since _j_ _≤_ _J_ . Moving down one


28 KENNY LAU


step doubles the angle exactly, by Lemma 9.4 and 2 _ε_ _<_ 1 _/_ 2; hence _|ϑ_ ( _p_ ) _|_ = 4 _[n]_ _|ϑ_ ( _j, l_ + 2 _n_ ) _|_ . By
Lemma 9.5 and 3 _[n]_ [+1] _[−]_ [2] _[j]_ _≤_ 3 _[n][−]_ [1] _<_ 4 _[n]_, this is at least 1 _/_ 3 _>_ _ε_, contradicting blackness of _p_ . As
every point _v_ with _j_ ( _v_ ) _≤_ _J_ is either black or white, the following objects are well defined.


**Definition** **9.8** (Column top, gap, row start) **.** Let _p_ = ( _j, l_ ) be black. Its _column_ _top_ _l∗_ ( _p_ ) is
the unique _l_ _[′′]_ _≥_ _l_ such that ( _j, l_ _[′]_ ) is black for _l_ _≤_ _l_ _[′]_ _≤_ _l_ _[′′]_ and ( _j, l_ _[′′]_ + 1) is white. Its _gap_ is
gap( _p_ ) = _l∗_ ( _p_ ) _−_ _l_ ( _p_ ) _∈_ N. Its _row_ _start_ _j∗_ ( _p_ ) is the unique _j_ _[′]_ _∈_ [1 _, j_ ] such that ( _i, l∗_ ( _p_ )) is black for
_j_ _[′]_ _≤_ _i ≤_ _j_ and either _j_ _[′]_ = 1 or ( _j_ _[′]_ _−_ 1 _, l∗_ ( _p_ )) is white.


**Definition** **9.9** (Triangles and the canonical family) **.** A _triangle_ is a triple ∆= ( _j_ ∆ _, l_ ∆ _, S_ ∆) _∈_
Z _≥_ 1 _×_ Z _×_ R, with _corner_ _p_ ∆ = ( _j_ ∆ _, l_ ∆) and _size_ _S_ ∆. A point _v_ _lies_ _in_ ∆, written _v_ _∈_ ∆, if


_j_ ( _v_ ) _≥_ _j_ ∆ _,_ _l_ ( _v_ ) _≤_ _l_ ∆ _,_ se( _p_ ∆ _, v_ ) _≤_ _S_ ∆ _._


The _top_ _edge_ of ∆is the row _l_ = _l_ ∆, and its _left_ _edge_ is the column _j_ = _j_ ∆. For a black point _p_,
the _canonical_ _triangle_ is



∆( _p_ ) =




- _ε_
_j∗_ ( _p_ ) _,_ _l∗_ ( _p_ ) _,_ log
_|ϑ_ ( _j∗_ ( _p_ ) _, l∗_ ( _p_ )) _|_




_,_



and the _canonical_ _family_ is T = _{_ ∆( _p_ ) : _p_ black _}_ .


Thus _v_ _∈_ ∆means that _v_ lies weakly southeast of the corner and weakly left of the hypotenuse
_j_ _−_ _j_ ∆ = _λ_ ( _l_ _−_ _l_ ∆) + _S_ ∆ _/_ log 9. Membership is _closed_ _to_ _the_ _northwest_ : if _v_ _∈_ ∆and _j_ ∆ _≤_
_j_ ( _v_ _[′]_ ) _≤_ _j_ ( _v_ ), _l_ ( _v_ ) _≤_ _l_ ( _v_ _[′]_ ) _≤_ _l_ ∆, then _v_ _[′]_ _∈_ ∆, since se( _p_ ∆ _, ·_ ) decreases. Also every _v_ _∈_ ∆satisfies
_j_ ( _v_ ) _≤_ _j_ ∆ + _S_ ∆ _/_ log 9.


**Lemma** **9.10** (Canonical triangles) **.** _Let_ _p_ _be_ _black_ _and_ ∆= ∆( _p_ ) _._ _Then_

(a) _p_ ∆ _is_ _black,_ _|ϑ_ ( _p_ ∆) _|_ = _εe_ _[−][S]_ [∆] _and_ _S_ ∆ _≥_ 0 _;_
(b) _(the_ right-end bound _)_


_j_ ∆ + _S_ ∆ _/_ log 9 _≤_ _n/_ 2 + 1 _−_ log(1 _/ε_ ) _/_ log 9 _< n/_ 2 _−_ 1 _/_ 2 _≤_ _J_ ; (9.2)


(c) _every_ _v_ _∈_ ∆ _is_ _black._


_Proof._ (a) The corner is black by Definition 9.8, so _j_ ∆ _≤_ _J_, _ϑ_ ( _p_ ∆) = 0 by Lemma 9.5, and the size
is defined by the stated formula; _S_ ∆ _≥_ 0 as _|ϑ_ ( _p_ ∆) _| ≤_ _ε_ .

(b) Lemma 9.5 gives log(1 _/|ϑ_ ( _p_ ∆) _|_ ) _≤_ ( _n_ +2 _−_ 2 _j_ ∆) log 3 = ( _n/_ 2+1 _−_ _j_ ∆) log 9. Subtract log(1 _/ε_ )
to obtain the first inequality. The second follows from log(1 _/ε_ ) _>_ log 27 = [3] [and] [the] [third]

2 [log 9,]
from _J_ = _⌊n/_ 2 _⌋_ .

(c) By Lemma 9.4 and (a), _|ϑ_ ( _v_ ) _| ≤_ _e_ [se(] _[p]_ [∆] _[,v]_ [)] _εe_ _[−][S]_ [∆] _≤_ _ε_ . By (b), _j_ ( _v_ ) _≤_ _j_ ∆ + _S_ ∆ _/_ log 9 _< n/_ 2 _−_ 1 _/_ 2,
so _j_ ( _v_ ) _≤_ _J_ . 

9.4. **The** **neighbourhood** **of** **a** **triangle** **and** **the** **partition** **of** **the** **black** **points.** The _cardinal_
_neighbourhood_ of a triangle ∆consists of the points not in ∆that are cardinal neighbours of a point

of ∆. Tao’s claim ( _∗_ ) in the proof of [9, Lemma 7.4] makes every point within distance 1 [1]
10 [log] _ε_ [of]
a triangle white, for small _ε_ . The next lemma is its cardinal-neighbour case, proved for _ε_ _<_ 1 _/_ 27
by Tao’s three cases.


**Lemma** **9.11** (White neighbourhood) **.** _Let_ _p_ _be_ _black._ _Every_ _point_ _of_ _the_ _cardinal_ _neighbourhood_
_of_ ∆( _p_ ) _is_ _white._


_Proof._ We follow the proof of claim ( _∗_ ) in [9, Lemma 7.4], with distance 1 in place of 1 [1] [since]
10 [log] _ε_ [;]
_v_ below is itself black, Corollary 9.7 replaces Tao’s claims (i)–(iii) and weakly black points. Write
∆= ∆( _p_ ), and let _v_ _∈/_ ∆be a cardinal neighbour of _x_ _∈_ ∆. As _j_ ( _x_ ) _≤_ _j_ ∆ + _S_ ∆ _/_ log 9 _<_ _J_ by

Lemma 9.10(b), _j_ ( _v_ ) _≤_ _J_, so it suffices to show that _v_ is not black. Recall _j_ ∆ _≤_ _j_ ( _p_ ), that ( _i, l_ ∆)
is black for _j_ ∆ _≤_ _i ≤_ _j_ ( _p_ ), and that _p_ _[′]_ = ( _j_ ( _p_ ) _, l_ ∆ + 1) is white. Tao’s three cases are exhaustive.


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 29


_Case_ _1:_ _j_ ( _v_ ) _≥_ _j_ ∆, _l_ ( _v_ ) _≤_ _l_ ∆. Then _S_ ∆ _<_ se( _p_ ∆ _, v_ ) _≤_ _S_ ∆ + log 9, as a cardinal step
changes se( _p_ ∆ _, ·_ ) by at most log 9. Since 9 _ε_ _<_ 1 _/_ 2, Lemma 9.4 and Lemma 9.10(a) give _|ϑ_ ( _v_ ) _|_ =
_εe_ [se(] _[p]_ [∆] _[,v]_ [)] _[−][S]_ [∆] _> ε_ .

_Case_ _2:_ _j_ ( _v_ ) _≥_ _j_ ∆, _l_ ( _v_ ) _>_ _l_ ∆. Then _v_ = _x_ + (0 _,_ 1) and _l_ ( _x_ ) = _l_ ∆; suppose _v_ is black. If
_j_ ( _v_ ) _< j_ ( _p_ ), Corollary 9.7(b), started at _v_ along the black points ( _j_ ( _v_ ) + _k, l_ ∆), 1 _≤_ _k_ _≤_ _j_ ( _p_ ) _−_ _j_ ( _v_ ),
gives _|ϑ_ ( _p_ _[′]_ ) _| ≤_ _ε_ . If _j_ ( _v_ ) _> j_ ( _p_ ), the points ( _j_ ( _p_ )+ _k, l_ ∆), 0 _≤_ _k_ _< j_ ( _v_ ) _−_ _j_ ( _p_ ), lie in ∆by northwest
closure from _x_ and are black by Lemma 9.10(c), and Corollary 9.7(a), ending at _v_, gives the same.
If _j_ ( _v_ ) = _j_ ( _p_ ), then _p_ _[′]_ = _v_ . So _p_ _[′]_ is black, as _j_ ( _p_ _[′]_ ) _≤_ _J_ ; but it is white.

_Case_ _3:_ _j_ ( _v_ ) _<_ _j_ ∆. Then _v_ = _x −_ (1 _,_ 0), _j_ ∆ _≥_ 2 and _l_ ( _v_ ) _≤_ _l_ ∆, so _v_ _[′]_ = ( _j_ ∆ _−_ 1 _, l_ ∆) is white;
suppose _v_ is black. The points ( _j_ ∆ _, l_ ( _v_ ) + _k_ ), 1 _≤_ _k_ _≤_ _l_ ∆ _−_ _l_ ( _v_ ), lie between _x_ and _p_ ∆, hence in ∆,
and are black; Corollary 9.7(c), started at _v_, gives _|ϑ_ ( _v_ _[′]_ ) _| ≤_ _ε_, so _v_ _[′]_ is black, a contradiction. 

**Lemma** **9.12** (Membership and coherence) **.** _Let_ _p_ _be_ _black._ _Then_ _p_ _∈_ ∆( _p_ ) _._ _If_ _v_ _∈_ ∆( _p_ ) _is_ _black,_
_then_ _l∗_ ( _v_ ) = _l∗_ ( _p_ ) _and_ ∆( _v_ ) = ∆( _p_ ) _._


_Proof._ As in the last paragraph of the proof of [9, Lemma 7.4], with Lemma 9.11 in place of claim
( _∗_ ). Write ∆= ∆( _p_ ). By Lemma 9.11, a black cardinal neighbour of a point of ∆lies in ∆. The

corner lies in ∆because _S_ ∆ _≥_ 0. Walking right through the black points ( _i, l_ ∆), _j_ ∆ _≤_ _i ≤_ _j_ ( _p_ ), and
then down through the black points ( _j_ ( _p_ ) _, l_ _[′]_ ), _l_ ( _p_ ) _≤_ _l_ _[′]_ _≤_ _l_ ∆, every point lies in ∆; the last one is _p_ .

Let _v_ _∈_ ∆be black. By northwest closure and Lemma 9.10(c), the points ( _j_ ( _v_ ) _, l_ _[′]_ ) with _l_ ( _v_ ) _≤_
_l_ _[′]_ _≤_ _l_ ∆ are black. The point ( _j_ ( _v_ ) _, l_ ∆ + 1) is not in ∆and is a cardinal neighbour of ( _j_ ( _v_ ) _, l_ ∆) _∈_ ∆,
so it is white by Lemma 9.11. Hence _l∗_ ( _v_ ) = _l_ ∆ by Definition 9.8. Similarly the points ( _i, l_ ∆),
_j_ ∆ _≤_ _i ≤_ _j_ ( _v_ ), lie in ∆and are black, and either _j_ ∆ = 1 or ( _j_ ∆ _−_ 1 _, l_ ∆) is white, so _j∗_ ( _v_ ) = _j_ ∆. The
corners agree, and the size depends only on the corner. 

**Proposition** **9.13** (Partition of the black points) **.** _A_ _point_ _is_ _black_ _if_ _and_ _only_ _if_ _it_ _lies_ _in_ _some_
∆ _∈_ T _._ _Two_ _members_ _of_ T _with_ _a_ _common_ _point_ _are_ _equal._


_Proof._ A black _p_ lies in ∆( _p_ ), and points of canonical triangles are black, by Lemmas 9.12 and 9.10(c).
If _x ∈_ ∆( _p_ ) _∩_ ∆( _p_ _[′]_ ), then _x_ is black and Lemma 9.12 gives ∆( _p_ ) = ∆( _x_ ) = ∆( _p_ _[′]_ ). 

9.5. **Exit** **points** **above** **a** **triangle.** In Section 12 a random walk leaves a triangle ∆ _∈_ T from
a point _p_ _∈_ ∆at height _l_ ∆ _−_ _l_ ( _p_ ) below the top edge and first lands above that edge, at an _exit_
_point_ ( _j_ ( _p_ ) + _r, l_ ∆ + _o_ ) with _r, o ≥_ 1. When _r_ is not too large, the exit point lies before the horizon
_j_ = _J_ and its angle is an odd dyadic fraction up to a small error, which the packet envelopes of
Lemma 11.5 turn into cancellation.


**Lemma** **9.14** (Exit points) **.** _For_ _ω_ _∈_ N _put_ _fω_ = _⌊_ (5 _ω_ + 16) _/_ 16 _⌋._ _Let_ ∆ _∈_ T _,_ _p_ _∈_ ∆ _and_
_ω_ = _l_ ∆ _−_ _l_ ( _p_ ) _,_ _which_ _is_ gap( _p_ ) _by_ _Lemmas_ _9.10(c)_ _and_ _9.12,_ _and_ _let_ _p_ ˆ = ( _j_ ( _p_ ) _, l_ ∆) _._

(a) _j_ ( _p_ ) + _r_ _≤_ _J_ _for_ _every_ _integer_ 0 _≤_ _r_ _≤_ _fω._
(b) _Let_ 1 _≤_ _r_ _≤_ _fω_ _and_ _o ≥_ 1 _be_ _integers_ _and_ _e_ = ( _j_ ( _p_ ) + _r,_ _l_ ∆ + _o_ ) _._ _Then_

_ϑ_ ( _e_ ) = _[m]_ [ +] _[ β]_

2 _[o]_


_for_ _an_ _odd_ _integer_ _m_ _and_ _a_ _real_ _β_ _with_ _|β| ≤_ 9 _[r]_ _ε_ 2 _[−][ω]_ _≤_ 9 _ε <_ [1]

3 _[.]_
(c) 3 _[n]_ _ϑ_ (ˆ _p_ ) _is_ _an_ _odd_ _integer_ _and_ _|ϑ_ (ˆ _p_ ) _| ≤_ _ε_ 2 _[−][ω]_ _._


_Proof._ Since _fω_ _≤_ 1+5 _ω/_ 16 and 9 [5] _≤_ 2 [16], 9 _[r]_ _≤_ 9 _[f][ω]_ _≤_ 9 _·_ 2 _[ω]_ for 0 _≤_ _r_ _≤_ _fω_ . Hence 3 _ε_ 9 _[r]_ _≤_ 27 _ε_ 2 _[ω]_ _<_
2 _[ω]_ .
(a) Membership of _p_ gives _j_ ( _p_ ) _≤_ _j_ ∆ + _S_ ∆ _/_ log 9 _−_ _λω_, so Lemma 9.10(b) gives _j_ ( _p_ ) _≤_ _n/_ 2 +
1 _−_ log(1 _/ε_ ) _/_ log 9 _−_ _λω_ . Taking logarithms in 9 _[r]_ _<_ 2 _[ω]_ _/_ (3 _ε_ ) gives _r_ _<_ _λω_ + log(1 _/ε_ ) _/_ log 9 _−_ 1 _/_ 2.
Adding, 2( _j_ ( _p_ ) + _r_ ) _< n_ + 1, so _j_ ( _p_ ) + _r_ _≤_ _J_ .


30 KENNY LAU


(c) The point _p_ ˆ lies in ∆by northwest closure; let _N_ = 3 _[n]_ _ϑ_ (ˆ _p_ ). By Lemma 9.4, Lemma 9.10(a)
and _S_ ∆ _≥_ ( _j_ ( _p_ ) _−_ _j_ ∆) log 9 + _ω_ log 2,

_|ϑ_ (ˆ _p_ ) _| ≤_ 9 _[j]_ [(] _[p]_ [)] _[−][j]_ [∆] _εe_ _[−][S]_ [∆] _≤_ _ε_ 2 _[−][ω]_ _._


The integer _N_ is odd. Otherwise _N/_ 2 represents res(ˆ _p_ + (0 _,_ 1)), since res(ˆ _p_ ) = 2 res(ˆ _p_ + (0 _,_ 1)) by
Lemma 9.4 and 2 is invertible modulo 3 _[n]_ ; as _|N/_ 2 _| <_ 3 _[n]_ _/_ 2, (9.1) gives _|ϑ_ (ˆ _p_ +(0 _,_ 1)) _|_ = _|ϑ_ (ˆ _p_ ) _|/_ 2 _≤_ _ε/_ 2.
But _p_ ˆ + (0 _,_ 1) _∈/_ ∆is a cardinal neighbour of _p_ ˆ _∈_ ∆, hence white by Lemma 9.11, a contradiction.

(b) By Lemma 9.4, the point ( _j_ ( _p_ ) + _r, l_ ∆) has residue 9 _[r]_ res(ˆ _p_ ) = 2 _[o]_ res( _e_ ), so 2 _[o]_ 3 _[n]_ _ϑ_ ( _e_ ) =
9 _[r]_ _N_ + _m_ 3 _[n]_ for an integer _m_ . Here 2 _[o]_ 3 _[n]_ _ϑ_ ( _e_ ) is even and 9 _[r]_ _N_ and 3 _[n]_ are odd, so _m_ is odd. Dividing
by 2 _[o]_ 3 _[n]_ gives _ϑ_ ( _e_ ) = ( _m_ + _β_ ) _/_ 2 _[o]_ with _β_ = 9 _[r]_ _ϑ_ (ˆ _p_ ), and _|β|_ _≤_ 9 _[r]_ _ε_ 2 _[−][ω]_ _≤_ 9 _ε_ _<_ 1 _/_ 3 by (c), the first
paragraph and 27 _ε <_ 1. 

10. The renewal process


This section splits the raw letters (sums of consecutive pairs of letters) of a random word after
each raw letter 4 or 5, where [9, §7.3] splits after each raw letter 3; the pieces are independent, so
their hold points form a random walk with independent steps, the _renewal_ _process_ or hold walk of
Lemma 10.4, along which the penalty of Section 11 factorizes. In place of the local limit bounds of

[9, Lemmas 2.2, 7.6, 7.7], we prove exact laws, exponential moments and explicit tail bounds for it,
used in Sections 11–14.

Nothing here depends on _n_ or _ξ_ . Throughout, _a_ 1 _, a_ 2 _, . . ._ are the independent random letters of
the random word _W_, and deg _i_ = deg _i_ ( _W_ ) are its partial degrees (Section 3), and - _Nk_ - = 0 unless




- _N_
_k_



the random word _W_, and deg _i_ = deg _i_ ( _W_ ) are its partial degrees (Section 3), and - _k_ - = 0 unless

0 _≤_ _k_ _≤_ _N_ .



10.1. **Raw** **letters** **and** **holds.**


**Definition** **10.1** (Raw letters) **.** The _raw_ _letters_ of a word are the pair sums _ci_ = _a_ 2 _i−_ 1 + _a_ 2 _i_ ( _i ≥_ 1),
so that _c_ 1 + _· · ·_ + _ck_ = deg2 _k_ (deg0 = 0). For _c_ _∈_ Z put q( _c_ ) = ( _c −_ 1)2 _[−][c]_ if _c_ _≥_ 2 and q( _c_ ) = 0
otherwise. Since exactly _c_ _−_ 1 pairs of positive integers have sum _c_, each of probability 2 _[−][c]_, the raw
letters are independent with law P( _ci_ = _c_ ) = q( _c_ ). Below, a _word_ _of_ _raw_ _letters_ is a deterministic
word **c** = ( **c** 1 _, . . .,_ **c** _k_ ) _∈_ Z _[k]_ . For _k_ _∈_ N and _l ∈_ Z put



_k_



_i_ =1



R( _k, l_ ) = P(deg2 _k_ = _l_ ) =


The raw letters 4 and 5 are called _closing_ .




 

**c** _∈_ Z _[k]_ _,_ **c** _i≥_ 2
**c** 1+ _···_ + **c** _k_ = _l_



q( **c** _i_ ) _._



All exact formulas below come from one classical observation [3, Section VI.8]: the letters are
the waiting times between successes in a sequence of independent fair Bernoulli trials, so the set
_A_ = _{_ deg1 _,_ deg2 _, . . .}_ of success times contains each positive integer independently with probability
1 _/_ 2, and _|A ∩_ [1 _, l_ ] _|_ is binomial with parameters _l_ and 1 _/_ 2.



**10.2** (Sums of raw letters) **.** (1) [�] _c_ [q][(] _[c]_ [) = 1] _[, and]_ [�] _c>m_ [q][(] _[c]_ [) = (] _[m]_ [+1)2] _[−][m]_ _[for][ m][ ∈]_ [N] _[.]_

(2) R(0 _, l_ ) = **1** [ _l_ = 0] _;_ _for_ _k_ _≥_ 1 _,_ R( _k, l_ ) = - _l−_ 1 �2 _−l_ _if_ _l ≥_ 1 _and_ R( _k, l_ ) = 0 _if_ _l ≤_ 0 _._



**Lemma** **10.2** (Sums of raw letters) **.** (1) [�]



_c_ [q][(] _[c]_ [) = 1] _[, and]_ [�]



(2) R(0 _, l_ ) = **1** [ _l_ = 0] _;_ _for_ _k_ _≥_ 1 _,_ R( _k, l_ ) = - _l−_ 1 �2 _−l_ _if_ _l ≥_ 1 _and_ R( _k, l_ ) = 0 _if_ _l ≤_ 0 _._

2 _k−_ 1
(3) [�] _k≥_ 1 [R][(] _[k, l]_ [) =] [1] 4 _[for]_ _[every]_ _[integer]_ _[l][ ≥]_ [2] _[.]_



_k≥_ 1 [R][(] _[k, l]_ [) =] [1] 4



(3) [�] _k≥_ 1 [R][(] _[k, l]_ [) =] 4 _[for]_ _[every]_ _[integer]_ _[l][ ≥]_ [2] _[.]_

(4) _For_ _l, k_ _∈_ N _,_ P(deg2 _k_ _≤_ _l <_ deg2 _k_ +2) = 



- _l_ +1 �2 _−l._
2 _k_ +1



_Proof._ The raw letters are almost surely finite, so [�] _c_ [q][(] _[c]_ [) = 1,] [and] _[c]_ [1] _[> m]_ [means] _[|A ∩]_ [[1] _[, m]_ []] _[| ≤]_ [1,]

of probability (1 + _m_ )2 _[−][m]_ . Part (2) is the negative binomial law [3, Section VI.8]: for _k, l_ _≥_ 1,
deg2 _k_ = _l_ means _l ∈A_ and _|A∩_ [1 _, l−_ 1] _|_ = 2 _k_ _−_ 1. Summing over _k_ _≥_ 1, [�] _k_ [R][(] _[k, l]_ [) is the probability]



_Proof._ The raw letters are almost surely finite, so [�]



deg2 _k_ = _l_ means _l ∈A_ and _|A∩_ [1 _, l−_ 1] _|_ = 2 _k_ _−_ 1. Summing over _k_ _≥_ 1, [�] _k_ [R][(] _[k, l]_ [) is the probability]

that _l_ _∈A_ and _|A ∩_ [1 _, l −_ 1] _|_ is odd, which is [1] _[·]_ [1] [when] _[l][ −]_ [1] _[≥]_ [1.] [Finally] [deg] _[≤]_ _[l]_ _[<]_ [deg]



that _l_ _∈A_ and _|A ∩_ [1 _, l −_ 1] _|_ is odd, which is [1] 2 _[·]_ [1] 2 [when] _[l][ −]_ [1] _[≥]_ [1.] [Finally] [deg][2] _[k]_ _[≤]_ _[l]_ _[<]_ [deg][2] _[k]_ [+2]

means _|A ∩_ [1 _, l_ ] _| ∈{_ 2 _k,_ 2 _k_ + 1 _}_, of probability (� _l_ - + - _l_ �)2 _−l_ = - _l_ +1 �2 _−l_ . 



 - _l_ - + - _l_ �)2 _−l_ = - _l_ +1 �2 _−l_ . 2 _k_ 2 _k_ +1 2 _k_ +1


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 31


We split the sequence of raw letters after each closing letter; the possible pieces are the hold
words below.


**Definition** **10.3** (Hold words) **.** For ( _j, l_ ) _∈P_, let B _j,l_ be the set of _hold words_ _b_ = ( **c** 1 _, . . .,_ **c** _j_ ) _∈_ Z _[j]_

with all **c** _i_ _≥_ 2, with **c** _i_ _∈{/_ 4 _,_ 5 _}_ for _i_ _<_ _j_, with **c** _j_ _∈{_ 4 _,_ 5 _}_, and with **c** 1 + _· · ·_ + **c** _j_ = _l_ ; such a _b_
has _length_ _|b|_ = _j_ and _hold_ _point_ pt( _b_ ) = ( _j, l_ ), its raw length and height. Let B = [�] ( _j,l_ ) _∈P_ [B] _[j,l]_ [,] [a]



has _length_ _|b|_ = _j_ and _hold_ _point_ pt( _b_ ) = ( _j, l_ ), its raw length and height. Let B = [�] ( _j,l_ ) _∈P_ [B] _[j,l]_ [,] [a]

countable set. For a list **b** = ( _b_ [1] _, . . ., b_ _[K]_ ) _∈_ B _[K]_ put pt _k_ ( **b** ) = pt( _b_ [1] ) + _· · ·_ + pt( _b_ _[k]_ ) for 0 _≤_ _k_ _≤_ _K_,
so that pt0( **b** ) = (0 _,_ 0) _∈P/_ and _j_ (pt _k_ ( **b** )) _≥_ _k_ ; the _raw_ _word_ of **b** is the concatenation _b_ [1] _b_ [2] _· · · b_ _[K]_ .
For a word of raw letters **c** = ( **c** 1 _, . . .,_ **c** _k_ ) put q( **c** ) = [�] _i_ _[k]_ =1 [q][(] **[c]** _[i]_ [),] [and] [for] [a] [list] [let] [q] [be] [q] [of] [its] [raw]



For a word of raw letters **c** = ( **c** 1 _, . . .,_ **c** _k_ ) put q( **c** ) = [�] _i_ =1 [q][(] **[c]** _[i]_ [),] [and] [for] [a] [list] [let] [q] [be] [q] [of] [its] [raw]

word. Put



_N_



_i_ =1



_η_ ( _yi_ ) ( **y** _∈P_ _[N]_ ) _,_ (10.1)



q( _b_ ) ( _y_ _∈P_ ) _,_ _η_ _[⊗][N]_ ( **y** ) =



_η_ ( _y_ ) =




 

_b∈_ B: pt( _b_ )= _y_



with _η_ _[⊗]_ [0] = 1, and _ν_ 45( _r_ ) = 16 [5] [(] [11] 16 [)] _[r][−]_ [1] [for] _[r]_ _[≥]_ [1,] _[ν]_ [45][(] _[r]_ [) = 0] [for] _[r]_ _[≤]_ [0.]


The pieces of the random raw letters are the _random_ _holds_ . A hold word is also called a _hold_ .


**Lemma** **10.4** (Holds are independent) **.** _Almost_ _surely_ _infinitely_ _many_ _raw_ _letters_ _are_ _closing._ _The_
_successive_ _random_ _holds_ _are_ _independent,_ _each_ _equal_ _to_ _a_ _given_ _hold_ _word_ _b_ _with_ _probability_ q( _b_ ) _._
_Consequently:_


(1) _the_ _hold_ _points_ h1 _,_ h2 _, . . ._ _are_ _independent_ _with_ _law_ _η,_ _the_ hold law _,_ _so_ [�] _y∈P_ _[η]_ [(] _[y]_ [)] [=] [1] _[and]_

_η_ _[⊗][N]_ _is_ _the_ _law_ _of_ (h1 _, . . .,_ h _N_ ) _;_
(2) _the_ _raw_ _length_ _j_ (h1) _of_ _the_ _first_ _hold_ _point_ _has_ _the_ _law_



P( _j_ (h1) = _r_ ) =






_l_



_η_ ( _r, l_ ) = _ν_ 45( _r_ ) ( _r_ _≥_ 1); (10.2)



(3) _each_ B _j,l_ _is_ _finite,_ _and_ _η_ ( _j, l_ ) = 0 _implies_ _l ≥_ 2 _j_ + 2 _≥_ 4 _;_
(4) W _N_ = h1 + _· · ·_ + h _N_ _,_ _the_ hold walk _,_ _equals_ ( _i,_ deg2 _i_ ) _,_ _where_ _i_ _is_ _the_ _index_ _of_ _the_ _N_ _th_ _closing_

_raw_ _letter;_ _it_ _is_ pt _N_ ( **b** ) _for_ _the_ _list_ **b** _of_ _the_ _first_ _N_ _random_ _holds;_
(5) _for_ _every_ _K_ _∈_ N _,_ [�] **b** _∈_ B _[K]_ [ q][(] **[b]** [) = 1] _[,]_ _[and]_ _[if]_ [0] _[ ≤]_ _[m][ ≤]_ _[K]_ _[and]_ **[c]** _[ ∈]_ [Z] _[m][,]_ _[then]_






**b** _∈_ B _[K]_



q( **b** ) **1** [ _the_ _raw_ _word_ _of_ **b** _begins_ _with_ **c** ] =



_m_



_i_ =1



q( **c** _i_ ) _._ (10.3)



_Proof._ Each raw letter is closing with probability q(4) + q(5) = 3 [1] 5 [independently,] [so]
16 [+] 8 [=] 16 [,]
almost surely infinitely many are. Since a hold word has exactly one closing letter, at its end,
the first _N_ holds are given hold words _b_ [1] _, . . ., b_ _[N]_ if and only if the raw letters begin with their
concatenation, an event of probability [�] _i_ _[N]_ =1 [q][(] _[b][i]_ [).] [Summing] [q][(] _[b]_ [)] [over] [the] [hold] [words] _[b]_ [of] [length] _[r]_

factorizes as




- _r−_ 1 5
16 [=] _[ ν]_ [45][(] _[r]_ [)] _[,]_



��


_c/∈{_ 4 _,_ 5 _}_



q( _c_ )� _r−_ 1�q(4) + q(5)� = - 11

16



by Lemma 10.2(1). Summing over _r_ _≥_ 1 gives [�]



by Lemma 10.2(1). Summing over _r_ _≥_ 1 gives [�] _b_ [q][(] _[b]_ [)] [=] [1,] [the] [sum] [running] [over] [all] [hold] [words,]

so the holds are independent with law q on hold words. This proves (1) and (2). In (3), the raw
letters of a word in B _j,l_ lie in [2 _, l_ ], and _l ≥_ 2( _j −_ 1) + 4. Part (4) holds because the _N_ th hold ends
at the _N_ th closing letter. In (5), the first _K_ random holds equal **b** with probability q( **b** ), which
gives the total mass 1; their concatenation, the raw word of **b**, has length at least _K_ _≥_ _m_, so the
event in (10.3) is that the first _m_ raw letters equal **c**, of probability [�] _i_ _[m]_ =1 [q][(] **[c]** _[i]_ [).] 



        _i_ =1 [q][(] **[c]** _[i]_ [).]


32 KENNY LAU


10.2. **First** **passage** **over** **a** **height.** The exit from a triangle in Section 9 is modelled by the first
time the hold walk, started at gap _ω_ below the top edge, rises above that edge.


**Definition** **10.5** (First passage) **.** Let _ω_ _∈_ N. The _first-passage_ _index_ _Nω_ is the least _N_ _≥_ 1
with _l_ (W _N_ ) _>_ _ω_ . Since every _l_ (h _i_ ) _≥_ 4, it exists and _Nω_ _≤⌊ω/_ 4 _⌋_ + 1. The _first-passage_ _law_ is
F _ω_ ( _x_ ) = P(W _Nω_ = _x_ ) for _x ∈_ Z _×_ Z, where, as for points, _j_ ( _x_ ) and _l_ ( _x_ ) denote the coordinates of _x_ .
Equivalently, call **y** _∈P_ _[K]_ a _first-passage_ _list_ _over_ _height_ _ω_ if _l_ ( _y_ 1) + _· · ·_ + _l_ ( _yk_ ) _≤_ _ω_ for _k_ _< K_ and
_l_ ( _y_ 1) + _· · ·_ + _l_ ( _yK_ ) _>_ _ω_ ; then F _ω_ ( _x_ ) is the sum of _η_ _[⊗][K]_ ( **y** ) over _K_ _≥_ 1 and the first-passage lists **y**
with _y_ 1 + _· · ·_ + _yK_ = _x_ .


The _first-passage_ _overshoot_ over height _ω_ is _l_ (W _Nω_ ) _−_ _ω_ _≥_ 1. The _horizontal_ _first-passage_ _co-_
_ordinate_ over height _ω_ is _j_ (W _Nω_ ), and its law _r_ _�→_ [�] _x_ : _j_ ( _x_ )= _r_ [F] _[ω]_ [(] _[x]_ [)] [is] [the] _[horizontal]_ _[first-passage]_

_law_ .


**Lemma** **10.6** (First-passage law) **.** _Let_ _ω_ _∈_ N _._

(1) F _ω_ _is_ _a_ _probability_ _on_ Z _×_ Z _,_ _and_ F _ω_ ( _x_ ) = 0 _implies_ _x ∈P_ _(that_ _is,_ _j_ ( _x_ ) _≥_ 1 _)_ _and_ _l_ ( _x_ ) _> ω._
(2) W _Nω_ = ( _i,_ deg2 _i_ ) _for_ _the_ _least_ _index_ _i_ _with_ _ci_ _closing_ _and_ deg2 _i_ _> ω._


_Proof._ Part (1) holds since _Nω_ is finite, _j_ (W _Nω_ ) _≥_ _Nω_ _≥_ 1, and _l_ (W _Nω_ ) _>_ _ω_ . Part (2) follows
from Lemma 10.4(4): the points W _N_, _N_ _≥_ 1, are the points ( _i,_ deg2 _i_ ) at the closing indices _i_, in
increasing order. 

10.3. **Exponential** **moments.** Chernoff bounds for sums of hold points need the exponential
moments of one hold point.


**Definition** **10.7.** For real t and real _X, y_ _>_ 0 put






( _j,l_ ) _∈P_



_ν_ 45( _r_ ) _e_ [t] _[r]_ = E _e_ [t] _[j]_ [(][h][1][)] _,_ G( _X, y_ ) =



_η_ ( _j, l_ ) _X_ _[j]_ _y_ _[l]_ = E _X_ _[j]_ [(][h][1][)] _y_ _[l]_ [(][h][1][)] _,_



M45(t) =






_r≥_ 1



with values in [0 _, ∞_ ], and V( _y_ ) = G(1 _, y_ ) = E _y_ _[l]_ [(][h][1][)] .


**Lemma** **10.8** (Moments of one hold point) **.** (1) _If_ 11 _e_ [t] _<_ 16 _,_ _then_ M45(t) = 5 _e_ [t] _/_ (16 _−_ 11 _e_ [t] ) _<_
_∞._
(2) _If_ 0 _≤_ t _≤_ 1 _/_ 1024 _,_ _then_ M45(t) _≤_ _e_ [13][t] _[/]_ [4] _._
(3) M45(1 _/_ 16) _≤_ 5 _/_ 4 _._
_y_ [2]
(4) _Let_ _X_ _>_ 0 _and_ 0 _< y_ _<_ 2 _,_ _and_ _put_ Vnc( _y_ ) = (2 _−y_ ) [2] _[−]_ 16 [3] _[y]_ [4] _[ −]_ [1] 8 _[y]_ [5] _[.]_ _[If]_ _[X]_ [V][nc][(] _[y]_ [)] _[ <]_ [ 1] _[,]_ _[then]_

[3] [+] [1]

16 _[y]_ [4] 8 _[y]_ [5][)]

G( _X, y_ ) = _[X]_ [(] _< ∞._

1 _−_ _X_ Vnc( _y_ )


(5) V(27 _/_ 25) _<_ 8 _._



_Proof._ Part (1) is a geometric series. For (2), _e_ _[−]_ [t] _≥_ 1 _−_ t gives 16 _e_ _[−]_ [t] _−_ 11 _≥_ 5 _−_ 16t _>_ 0, so
M45(t) = 5 _/_ (16 _e_ _[−]_ [t] _−_ 11), and it suffices that 5 _−_ 16t _≥_ 5 _e_ _[−]_ [13][t] _[/]_ [4] . Since _e_ _[−]_ [13][t] _[/]_ [4] _≤_ 1 _−_ [13] [t] [+] [1] [(] [13] [t][)][2] [for]



M45(t) = 5 _/_ (16 _e_ _[−]_ [t] _−_ 11), and it suffices that 5 _−_ 16t _≥_ 5 _e_ _[−]_ [13][t] _[/]_ [4] . Since _e_ _[−]_ [13][t] _[/]_ [4] _≤_ 1 _−_ [13] 4 [t] [+] [1] 2 [(] [13] 4 [t][)][2] [for]

t _≥_ 0, the right side is at most 5 _−_ [65] [t] [+] [845] [t][2][,] [which is at most 5] _[−]_ [16][t][ because][ t] _[ ≤]_ [1] _[/]_ [1024] _[ <]_ [ 8] _[/]_ [845.]



t _≥_ 0, the right side is at most 5 _−_ [65] [845] [which is at most 5] _[−]_ [16][t][ because][ t] _[ ≤]_ [1] _[/]_ [1024] _[ <]_ [ 8] _[/]_ [845.]

4 [t] [+] 32 [t][2][,]
For (3), _e_ [1] _[/]_ [16] _≤_ 16 _/_ 15 by _e_ _[−]_ [1] _[/]_ [16] _≥_ 15 _/_ 16, and by (1) M45(t) = 5 _e_ [t] _/_ (16 _−_ 11 _e_ [t] ) increases with _e_ [t] on
(0 _,_ 16 _/_ 11), with value 5 _/_ 4 at _e_ [t] = 16 _/_ 15.

For (4), _X_ _[j]_ _y_ _[l]_ = [�] _i_ _[j]_ =1 _[Xy]_ **[c]** _[i]_ [for] _[b]_ [=] [(] **[c]** [1] _[, . . .,]_ **[ c]** _[j]_ [)] _[∈]_ [B] _[j,l]_ [,] [so] [the] [factorization] [in] [the] [proof] [of]

Lemma 10.4 gives G( _X, y_ ) = [�] _j≥_ 1 [(] _[X]_ [V][nc][(] _[y]_ [))] _[j][−]_ [1] _[X]_ [(] 16 [3] _[y]_ [4] [+] [1] 8 _[y]_ [5][).] Here [�] _c_ [q][(] _[c]_ [)] _[y][c]_ [=] [�] _c≥_ 2 [(] _[c]_ _[−]_



For (4), _X_ _[j]_ _y_ _[l]_ = [�] _i_ _[j]_



_j≥_ 1 [(] _[X]_ [V][nc][(] _[y]_ [))] _[j][−]_ [1] _[X]_ [(] [3]




[3] [+] [1] Here

16 _[y]_ [4] 8 _[y]_ [5][).] [�]



_c_ [q][(] _[c]_ [)] _[y][c]_ [=] [�]



Lemma 10.4 gives G( _X, y_ ) = [�] _j≥_ 1 [(] _[X]_ [V][nc][(] _[y]_ [))] _[j]_ [1] _[X]_ [(] 16 _[y]_ [4] [+] 8 _[y]_ [5][).] Here [�] _c_ [q][(] _[c]_ [)] _[y][c]_ [=] [�] _c≥_ 2 [(] _[c]_ _[−]_

1)( _y/_ 2) _[c]_ = _y_ [2] _/_ (2 _−_ _y_ ) [2], so Vnc( _y_ ) is the sum of q( _c_ ) _y_ _[c]_ over _c_ _∈{/_ 4 _,_ 5 _}_, a nonnegative number.
Sum the geometric series.

For (5), exact evaluation gives Vnc(27 _/_ 25) = 77640184719 _/_ 82656250000 _<_ 1 and, by (4) with
_X_ = 1, V(27 _/_ 25) = 36266065281 _/_ 5016065281 _<_ 8. 

**Lemma** **10.9** (Sums of hold points) **.** _Let_ _N_ _∈_ N _._


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 33


(1) _For_ _real_ t _,_ E _e_ [t][(] _[j]_ [(][h][1][)+] _[···]_ [+] _[j]_ [(][h] _[N]_ [))] = M45(t) _[N]_ _in_ [0 _, ∞_ ] _._
(2) _For_ _real_ _X, y_ _>_ 0 _,_ _an_ _integer_ 0 _≤_ _u ≤_ _N_ _and_ _an_ _event_ _E_ _determined_ _by_ h1 _, . . .,_ h _u,_


E� **1** _EX_ _j_ (W _N_ ) _yl_ (W _N_ )� = G( _X, y_ ) _N_ _−u_ E� **1** _EX_ _j_ (W _u_ ) _yl_ (W _u_ )�



_in_ [0 _, ∞_ ] _,_ _with_ W0 = (0 _,_ 0) _and_ 0 _· ∞_ = 0 _._




       
(3) _For_ _real_ m _,_ P m _≤_ 10






_i≤N_




- _N_
2 _[−]_ 160 [m]




_._




  
_j_ (h _i_ ) _≤_ exp



_x∈P_ [F] _[ω]_ [(] _[x]_ [)] _[e]_ [t] _[j]_ [(] _[x]_ [)] _[≤]_ [M][45][(][t][)] _[ω]_ [+1] _[<][ ∞][.]_



(4) _For_ _ω_ _∈_ N _and_ _real_ t _≥_ 0 _with_ 11 _e_ [t] _<_ 16 _,_ [�]



_Proof._ Parts (1) and (2) are independence (Lemma 10.4(1)): W _N_ = W _u_ + h _u_ +1 + _· · ·_ + h _N_, with
h _u_ +1 _, . . .,_ h _N_ independent of h1 _, . . .,_ h _u_ . Part (3) is the exponential Markov inequality: the probability is at most _e_ _[−]_ [m] _[/]_ [160] M45(1 _/_ 16) _[N]_ ; apply Lemma 10.8(3) and 5 _/_ 4 _<_ 1 + [1] [+] [1] _[≤]_ _[e]_ [1] _[/]_ [2][.] [In] [(4)] [the]



bility is at most _e_ _[−]_ [m] _[/]_ [160] M45(1 _/_ 16) _[N]_ ; apply Lemma 10.8(3) and 5 _/_ 4 _<_ 1 + [1] 2 [+] [1] 8 _[≤]_ _[e]_ [1] _[/]_ [2][.] [In] [(4)] [the]

sum is E _e_ [t] _[j]_ [(][W] _[Nω]_ [ )] ; since _Nω_ _≤_ _ω_ +1 and t _≥_ 0, t _j_ (W _Nω_ ) _≤_ t [�] _i≤ω_ +1 _[j]_ [(][h] _[i]_ [),] [so (1) and Lemma 10.8(1)]



sum is E _e_ _[Nω]_ ; since _Nω_ _≤_ _ω_ +1 and t _≥_ 0, t _j_ (W _Nω_ ) _≤_ t [�] _i≤ω_ +1 _[j]_ [(][h] _[i]_ [),] [so (1) and Lemma 10.8(1)]

apply. 


10.4. **First-passage** **overshoot.** The first passage over a height does not overshoot it by much.


**Lemma** **10.10** (First-passage overshoot tail) **.** _For_ _integers_ _ω_ _≥_ 64 _and_ k _≥_ 1 _,_



�k
_._




 

_x_ : _l_ ( _x_ ) _≥ω_ +k



F _ω_ ( _x_ ) _<_ 9




- 25

27



_Proof._ Put W0 = (0 _,_ 0) and, for _m_ _∈_ Z, let u( _m_ ) = [�] _N_ _≥_ 0 [P][(] _[l]_ [(][W] _[N]_ [)] [=] _[m]_ [)] [be] [the] [expected] [number]

of _N_ _≥_ 0 with _l_ (W _N_ ) = _m_ . By Lemma 10.4(4), the heights _l_ (W _N_ ), _N_ _≥_ 1, are the deg2 _i_ at the
closing indices _i_ . Since _ck_ +1 is independent of deg2 _k_,



u( _m_ ) = **1** [ _m_ = 0] +






_k≥_ 0



�q(4)R( _k, m −_ 4) + q(5)R( _k, m −_ 5)� _._



By Lemma 10.2(2),(3), [�] _k≥_ 0 [R][(] _[k, l]_ [)] [is] [1] [at] _[l]_ [=] [0,] [is] [1] _[/]_ [4] [for] _[l]_ _[≥]_ [2,] [and] [vanishes] [otherwise.] [With]

q(4) = 3 _/_ 16 and q(5) = 1 _/_ 8, for _m ∈_ N,



u( _m_ ) = **1** [ _m_ = 0] + [3] [1] [3] [1]

16 **[1]** [[] _[m]_ [ = 4] +] 8 **[1]** [[] _[m]_ [ = 5] +] 64 **[1]** [[] _[m][ ≥]_ [6] +] 32 **[1]** [[] _[m][ ≥]_ [7]] _[,]_



so u( _m_ ) _≤_ [5] [3] [1]

64 [+] **[ 1]** [[] _[m]_ [ = 0] +] 16 **[1]** [[] _[m]_ [ = 4] +] 8 **[1]** [[] _[m]_ [ = 5].]
The left side of the claim is P( _l_ (W _Nω_ ) _≥_ _ω_ + k). On this event, _N_ = _Nω −_ 1 is the unique _N_ _≥_ 0
with _l_ (W _N_ ) _≤_ _ω_ and _l_ (h _N_ +1) _≥_ _ω_ + k _−_ _l_ (W _N_ ); conversely, any such _N_ equals _Nω −_ 1. Since h _N_ +1
is independent of W _N_, with _y_ = 27 _/_ 25,



_ω_



_m_ =0



u( _m_ ) _y_ _[m][−][ω]_ _,_



P( _l_ (W _Nω_ ) _≥_ _ω_ + k) =



_ω_



_m_ =0



u( _m_ )P( _l_ (h1) _≥_ _ω_ + k _−_ _m_ ) _≤_ V( _y_ ) _y_ _[−]_ [k]



and



_ω_



_m_ =0



u( _m_ ) _y_ _[m][−][ω]_ _≤_ [5]

64






_i≥_ 0




- - 9
1 + [3] [1] _≤_ [135] [9]
16 _[y]_ [4][ +] 8 _[y]_ [5] 128 [+] 128 [=] 8 _[.]_



_y_ _[−][i]_ + _y_ _[−][ω]_



The last step uses the exact rational comparison (25 _/_ 27) [64] _·_ 224805889 _/_ 156250000 _<_ 9 _/_ 128 (the left
side is 0 _._ 0104 _. . ._ ), where 224805889 _/_ 156250000 = 1+ [3] [1] [Lemma 10.8(5) gives][ V][(] _[y]_ [)] _[ <]_ [ 8.] 
16 _[y]_ [4][+] 8 _[y]_ [5][.]


10.5. **The** **horizontal** **first-passage** **law.** The horizontal first-passage law is a mixture of two
binomial rows (Lemma 10.13), whose tails give the horizontal tail of the first passage (Lemma 10.14).
We first bound binomial rows.


34 KENNY LAU



**Lemma** **10.11** (Binomial bounds) **.** _For_ _N_ _∈_ N _and_ _k_ _∈_ Z _,_ (� _N_ �2 _−N_ )2 _≤_ 2 _/_ (3 _N_ + 2) _;_ _in_ _particular_

_k_

R( _k, l_ ) _≤_ (2(3 _l −_ 1)) _[−]_ [1] _[/]_ [2] _for_ _all_ _k_ _∈_ N _and_ _integers_ _l ≥_ 1 _._ _For_ _N_ _≥_ 1 _and_ _real_ _u ≥_ 0 _,_




- _N_
_k_



**Lemma** **10.11** (Binomial bounds) **.** _For_ _N_ _∈_ N _and_ _k_ _∈_ Z _,_ (








 

_|k−N/_ 2 _|≥u_




- _N_


_k_





2 _[−][N]_ _≤_ 2 _e_ _[−]_ [2] _[u]_ [2] _[/N]_ _._



_Proof._ We have (3 _m_ +1)��2 _m_ �4 _−m_ �2 _≤_ 1 by induction on _m_ : it holds at _m_ = 0, and �2 _m_ +2�4 _−m−_ 1 =

_m_ _m_ +1

�2 _m_ �4 _−m_ (2 _m_ +1) _/_ (2 _m_ +2) with (3 _m_ +4)(2 _m_ +1)2 = 12 _m_ 3 +28 _m_ 2 +19 _m_ +4 _≤_ (3 _m_ +1)(2 _m_ +2)2.
_m_



��2 _m_
_m_



�4 _−m_ �2 _≤_ 1 by induction on _m_ : it holds at _m_ = 0, and �2 _m_ +2
_m_ +1



_Proof._ We have (3 _m_ +1)



�2 _m_ �4 _−m_ (2 _m_ +1) _/_ (2 _m_ +2) with (3 _m_ +4)(2 _m_ +1)2 = 12 _m_ 3 +28 _m_ 2 +19 _m_ +4 _≤_ (3 _m_ +1)(2 _m_ +2)2.
_m_

The largest coefficient of row _N_ is the middle one. For _N_ = 2 _m_ this gives the claim; for _N_ = 2 _m_ +1,
�2 _m_ +1�2 _−N_ = �2 _m_ +2�4 _−m−_ 1, whose square is at most 1 _/_ (3 _m_ + 4) = 2 _/_ (3 _N_ + 5). By Lemma 10.2(2),
_m_ _m_ +1



�2 _−N_ = �2 _m_ +2
_m_ +1



�2 _m_ +1�2 _−N_ = �2 _m_ +2�4 _−m−_ 1, whose square is at most 1 _/_ (3 _m_ + 4) = 2 _/_ (3 _N_ + 5). By Lemma 10.2(2),
_m_ _m_ +1

R( _k, l_ ) is 0 or [1] - _l−_ 1 �2 _−_ ( _l−_ 1) _≤_ 1 [(2] _[/]_ [(3] _[l][ −]_ [1))][1] _[/]_ [2][.]



R( _k, l_ ) is 0 or [1] - _l−_ 1 �2 _−_ ( _l−_ 1) _≤_ 1

2 2 _k−_ 1 2 [(2] _[/]_ [(3] _[l][ −]_ [1))][1] _[/]_ [2][.]
The last bound is Hoeffding’s inequality [4, Theorem 2] for a sum of _N_ independent fair Bernoulli
variables, applied to each of the two tails. 


**Definition** **10.12** (Binomial masses) **.** For _l ∈_ N and _i ∈_ Z put








[cl] _l_ [(] _[i]_ [) =] [1]







8



p _l_ ( _i_ ) =


and p [cl] _l_ [(] _[i]_ [) = 0] [otherwise.]




- _l_ + 1

2 _i_ + 1



2 _[−][l]_ _,_ p [cl]




- _l −_ 1
2 _i −_ 1



2 _[−][l]_ ( _l, i ≥_ 1) _,_



By Lemma 10.2, p _l_ ( _i_ ) is the probability that deg2 _i_ _≤_ _l <_ deg2 _i_ +2, and for _l ≥_ 2, p [cl] _l_



By Lemma 10.2, p _l_ ( _i_ ) is the probability that deg2 _i_ _≤_ _l <_ deg2 _i_ +2, and for _l ≥_ 2, p _l_ [(] _[i]_ [) =][ q][(5)][R][(] _[i, l]_ [)]

is the probability that deg2 _i_ = _l_ and _ci_ +1 = 5. Odd-index sums of binomial rows give [�] _i_ [p] _[l]_ [(] _[i]_ [) = 1]



is the probability that deg2 _i_ = _l_ and _ci_ +1 = 5. Odd-index sums of binomial rows give [�] _i_ [p] _[l]_ [(] _[i]_ [) = 1]

and, for _l ≥_ 2, [�] _i_ [p] _l_ [cl][(] _[i]_ [) = 1] _[/]_ [32.]


**Lemma** **10.13** (Exact horizontal first-passage law) **.** _Let ω_ _≥_ 6 _and r_ _≥_ 1 _be integers,_ _and l_ = _ω_ _−_ 4 _._
_Then_



_i_ [p] _l_ [cl]



_l_ [(] _[i]_ [) = 1] _[/]_ [32.]



�p _l_ ( _k_ ) _−_ pcl _l_ [(] _[k]_ [)] - _ν_ 45( _r −_ 1 _−_ _k_ ) _._




 

_x_ : _j_ ( _x_ )= _r_



F _ω_ ( _x_ ) = p [cl] _l_ [(] _[r][ −]_ [1) +]



F _ω_ ( _x_ ) = p [cl] _l_



_r−_ 2




_k_ =0



_Proof._ By Lemma 10.6(2), the left side is P( _i_ 1 = _r_ ), where _i_ 1 = _j_ (W _Nω_ ). Let _i_ 0 be the largest _i ≥_ 0
with deg2 _i_ _≤_ _l_ ; then _i_ 0 _< i_ 1. Closing indices _i ≤_ _i_ 0 have deg2 _i_ _≤_ _l_ _≤_ _ω_ . If _ci_ 0+1 = 5 and deg2 _i_ 0 = _l_,
then deg2 _i_ 0+2 = _ω_ + 1 and _i_ 1 = _i_ 0 + 1. Otherwise a closing letter at _i_ 0 + 1 gives deg2 _i_ 0+2 _≤_ _ω_, while
every closing index _i_ _≥_ _i_ 0 + 2 has deg2 _i_ _≥_ deg2 _i_ 0+2 +4 _>_ _ω_ ; so _i_ 1 is the first closing index after
_i_ 0 + 1. Therefore _{i_ 1 = _r}_ is the disjoint union of _{_ deg2 _r−_ 2 = _l,_ _cr_ = 5 _}_, of probability p [cl] _l_ [(] _[r][ −]_ [1)]

(zero for _r_ = 1, since _l_ = 0), and, for 0 _≤_ _k_ _≤_ _r −_ 2, of the events


  - _{_ deg2 _k_ _≤_ _l <_ deg2 _k_ +2 _} \ {_ deg2 _k_ = _l,_ _ck_ +1 = 5 _}_   - _∩{ck_ +2 _, . . ., cr−_ 1 not closing _,_ _cr_ closing _}._

The two parts are independent, with probabilities p _l_ ( _k_ ) _−_ p [cl] _l_ [(] _[k]_ [)] [and] _[ν]_ [45][(] _[r][ −]_ [1] _[ −]_ _[k]_ [).] 

**Lemma** **10.14** (Horizontal tail of the first passage) **.** _For_ _ω_ _∈_ N _and_ _real_ _u ≥_ 2 _,_



4 _e_ _[−][u/]_ [256] _if_ _ω_ _≤_ 5 _,_




 

_x_ : _|j_ ( _x_ ) _−ω/_ 4 _|≥u_







F _ω_ ( _x_ ) _≤_









  - _u_ [2]
4 exp _−_



2( _ω −_ 4)




+ 2 _e_ _[−][u/]_ [256] _if_ _ω_ _≥_ 6 _._



_Proof._ _Case_ _1._ Suppose _ω_ _≤_ 5. A nonzero term has _j_ ( _x_ ) _≥_ 1, so _j_ ( _x_ ) _−_ _ω/_ 4 _≥−_ [1]



_Proof._ _Case_ _1._ Suppose _ω_ _≤_ 5. A nonzero term has _j_ ( _x_ ) _≥_ 1, so _j_ ( _x_ ) _−_ _ω/_ 4 _≥−_ _[−][u]_ [;] [hence]

4 _[>]_
_j_ ( _x_ ) _−_ _ω/_ 4 _≥_ _u_ and _j_ ( _x_ ) _≥_ _u_ . Markov’s inequality, Lemma 10.9(4) with exponent 1 _/_ 16 and
Lemma 10.8(3) bound the left side by (5 _/_ 4) _[ω]_ [+1] _e_ _[−][u/]_ [16] _≤_ (5 _/_ 4) [6] _e_ _[−][u/]_ [16] _≤_ 4 _e_ _[−][u/]_ [256], as (5 _/_ 4) [6] =
15625 _/_ 4096.
_Case_ _2._ Suppose _ω_ _≥_ 6. Put _l_ = _ω_ _−_ 4 _≥_ 2; then _r −_ _ω/_ 4 = ( _r −_ 1) _−_ _l/_ 4 for _r_ = _j_ ( _x_ ). Let
_J_ = _{i_ _≥_ 0 : _|i −_ _l/_ 4 _|_ _≥_ _u/_ 2 _}_ . By Pascal’s rule p _l_ ( _i_ ) = (� _l_ - + - _l_ �)2 _−l_ _≥_ pcl _l_ [(] _[i]_ [).] [For] _[i]_ _[∈J]_



_J_ = _{i_ _≥_ 0 : _|i −_ _l/_ 4 _|_ _≥_ _u/_ 2 _}_ . By Pascal’s rule p _l_ ( _i_ ) = (�2 _li_ - + �2 _i_ +1 _l_ �)2 _−l_ _≥_ pcl _l_ [(] _[i]_ [).] [For] _[i]_ _[∈J]_

and _i_ _[′]_ _∈{_ 2 _i,_ 2 _i_ + 1 _}_ we have _|i_ _[′]_ _−_ _l/_ 2 _|_ _≥_ 2 _|i −_ _l/_ 4 _| −_ 1 _≥_ _u −_ 1 _≥_ _u/_ 2, so Lemma 10.11 gives


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 35




- _i∈J_ [p] _[l]_ [(] _[i]_ [)] _[≤]_ [2] _[e][−][u]_ [2] _[/]_ [(2] _[l]_ [)][.] [Sum] [Lemma] [10.13] [over] [the] _[r]_ [with] _[|]_ [(] _[r][ −]_ [1)] _[ −]_ _[l/]_ [4] _[|]_ _[≥]_ _[u]_ [.] [The] [p][cl] _l_




- _i∈J_ [p] _[l]_ [(] _[i]_ [)] _[≤]_ [2] _[e]_ [.] [Sum] [Lemma] [10.13] [over] [the] _[r]_ [with] _[|]_ [(] _[r][ −]_ [1)] _[ −]_ _[l/]_ [4] _[|]_ _[≥]_ _[u]_ [.] [The] [p] _l_ [-part] [is] [at]

most [�] _i∈J_ [p] _[l]_ [(] _[i]_ [).] [In] [the] [remaining] [part,] [with] _[k]_ [=] _[r][ −]_ [1] _[ −]_ _[i]_ _[≥]_ [1,] _[|][i]_ [ +] _[ k][ −]_ _[l/]_ [4] _[|]_ _[≥]_ _[u]_ [forces] _[i]_ _[∈J]_ [or]



most [�] _i∈J_ [p] _[l]_ [(] _[i]_ [).] [In] [the] [remaining] [part,] [with] _[k]_ [=] _[r][ −]_ [1] _[ −]_ _[i]_ _[≥]_ [1,] _[|][i]_ [ +] _[ k][ −]_ _[l/]_ [4] _[|]_ _[≥]_ _[u]_ [forces] _[i]_ _[∈J]_ [or]

_k_ _≥_ _u/_ 2, so it is at most




- _u/_ 2 _−_ 1
_≤_ 2 _e_ _[−][u]_ [2] _[/]_ [(2] _[l]_ [)] + 2 _e_ _[−][u/]_ [256] _,_




- 11

16






_i∈J_



_ν_ 45( _k_ ) _≤_ 2 _e_ _[−][u]_ [2] _[/]_ [(2] _[l]_ [)] +



p _l_ ( _i_ ) +






_k≥u/_ 2



using log(16 _/_ 11) _≥_ 5 _/_ 16. The total is at most 4 _e_ _[−][u]_ [2] _[/]_ [(2] _[l]_ [)] + 2 _e_ _[−][u/]_ [256] . 

11. The character sum and the weighted maxima


This section bounds _|µ_  - _n_ ( _ξ_ ) _|_ by the expectation [�] _y_ _[η]_ [(] _[y]_ [)][Q][(] _[y]_ [)] [of] [the] [expected] [penalty] [Q] [(Proposi-]

tion 11.13, used in Theorem 14.6), following [9, §§7.1, 7.3], but with cancellation at every raw letter
up to 16 (Lemma 11.2 and the paid rewards of Definition 11.6). It then introduces the weighted
maxima Q _m_, whose descent step Q _m_ _≤_ Q _m−_ 1 is proved in Sections 12–14.

The constants _z_ = 133 _[κ]_ [=] 3187 [those] [of] [Definition] [A.2;] _[κz]_ [=] 423871 [Every] [series]
3125 [and] 20000 [are] 62500000 [.]
below is indexed by a countable set and has nonnegative terms or converges absolutely, so it may
be rearranged and regrouped freely. For _p ∈P_ and _k_ _∈_ Z write _p −_ (0 _, k_ ) = ( _j_ ( _p_ ) _, l_ ( _p_ ) _−_ _k_ ).


11.1. **Pairing.** Grouping the letters in pairs, as in [9, §7.1], bounds _|µ_ - _n_ ( _ξ_ ) _|_ by an average of
products of the following factors, one for each raw letter **c** _i_ at its point ( _i,_ **c** 1 + _· · ·_ + **c** _i_ ). For an
integer _t ≥_ 1 and real _θ_, and for _p ∈P_ and an integer _c_, put



Φ _t_ ( _θ_ ) = [1]

_t_



���



_t−_ 1



_a_ =0



_e_ [2] _[π]_ [i(2] _[a][−]_ [1)] _[θ]_ [��] _,_ _φc_ ( _p_ ) = Φ _c−_ 1

       



- _ϑ_ ( _p_ )� ( _c ≥_ 2) _,_ (11.1)



and _φc_ ( _p_ ) = 1 for _c ≤_ 1. By the triangle inequality, 0 _≤_ _φc_ ( _p_ ) _≤_ 1.


**Lemma** **11.1** (Pairing) **.**



_J_



_i_ =1



_|µ_ - _n_ ( _ξ_ ) _| ≤_






**c** _∈_ Z _[J]_



q( **c** _i_ ) _φ_ **c** _i_




- _i,_ **c** 1 + _· · ·_ + **c** _i_ - _._ (11.2)



_Proof._ Let **e** ( _y_ ) = _e_ _[−]_ [2] _[π]_ [i] _[ξy/]_ [3] _[n]_ for _y_ _∈_ _Gn_, evaluated at elements of Z[1 _/_ 2] after reduction (Section 3).
Then _µ_ - _n_ ( _ξ_ ) = E **e** (off( _W≤n_ )) is the sum of [9, (7.2)] for the character **e**, since the expression in

[9, (1.29)] is off( _W≤n_ ) letter for letter. Tao’s pair sums _a_ 2 _i−_ 1 + _a_ 2 _i_ are the raw letters, with law
q (Definition 10.1), and given _a_ 2 _i−_ 1 + _a_ 2 _i_ = _c_ the letter _a_ 2 _i_ is uniform on _{_ 1 _, . . ., c −_ 1 _}_ . So, with
_pi_ = ( _i,_ **c** 1 + _· · ·_ + **c** _i_ ) and _xi_ = 3 [2(] _[i][−]_ [1)] 2 _[−][l]_ [(] _[p][i]_ [)], [9, (7.4)–(7.5)] read



_c−_ 1



_k_ =1



_J_



_i_ =1



1
q( **c** _i_ ) _|f_ ( _xi,_ **c** _i_ ) _|,_ _f_ ( _x, c_ ) =
_c −_ 1



_|µ_ - _n_ ( _ξ_ ) _| ≤_






**c** _∈_ Z _[J]_



**e**



�(2 _k_ + 3) _x_ - _,_



where the terms with some **c** _i_ _≤_ 1 vanish. Since 2 _[k]_ + 3 = 5 + 2(2 _[k][−]_ [1] _−_ 1) and **e** (2 _xi_ ) = _e_ _[−]_ [2] _[π]_ [i] _[ϑ]_ [(] _[p][i]_ [)]

(Definition 9.2), we have **e** ((2 _[k]_ +3) _xi_ ) = **e** (5 _xi_ ) _e_ _[−]_ [2] _[π]_ [i(2] _[k][−]_ [1] _[−]_ [1)] _[ϑ]_ [(] _[p][i]_ [)] . The sum over _k_ of the last factors is

the complex conjugate of the sum in (11.1) with _t_ = **c** _i_ _−_ 1 and _a_ = _k_ _−_ 1, so _|f_ ( _xi,_ **c** _i_ ) _|_ = _φ_ **c** _i_ ( _pi_ ). 

11.2. **Cancellation** **at** **white** **points.** At a white point the factors _φ_ 3, _φ_ 4, _φ_ 5 are bounded away
from 1.


**Lemma** **11.2** (White cancellation) **.** _If_ _p ∈P_ _is_ _white,_ _then_


_φ_ 3( _p_ ) _< e_ _[−][κz]_ _,_ _φ_ 4( _p_ ) _< e_ _[−][z]_ _,_ _φ_ 5( _p_ ) _< e_ _[−][z]_ _._


36 KENNY LAU



_Proof._ Put _x_ = _π|ϑ_ ( _p_ ) _| ∈_ ( _πε,_ _[π]_ [a][ =] _[ e]_ [2i] _[x]_ [and] _[x][◦]_ [= 3] _[.]_ [1415] _[ ε]_ [ =] [232703471] . Replacing _ϑ_ ( _p_ ) by _−ϑ_ ( _p_ )

2 [],] 2 _·_ 10 [9]
conjugates the sum in (11.1), so _φc_ ( _p_ ) = _c−_ 1 1 ��� _ca−_ =02 [a][2] _[a][−]_ [1][��][.] [Since] _[π]_ _[>]_ [ 3] _[.]_ [1415,]



_Proof._ Put _x_ = _π|ϑ_ ( _p_ ) _| ∈_ ( _πε,_ _[π]_



��� _ca−_ =02 [a][2] _[a][−]_ [1][��][.] [Since] _[π]_ _[>]_ [ 3] _[.]_ [1415,]



0 _< x◦_ _< πε < x ≤_ _[π]_
2 _[.]_



We use the Taylor bounds sin _y_ _≥_ _y_ _−_ _y_ [3] _/_ 6 for _y_ _≥_ 0, cos _y_ _≤_ 1 _−_ _y_ [2] _/_ 2 + _y_ [4] _/_ 24, and _e_ _[−][y]_ _≥_
1 _−_ _y_ + _y_ [2] _/_ 2 _−_ _y_ [3] _/_ 6 for _y_ _≥_ 0. The exponents 2 _[a]_ _−_ 1 in (11.1) are 0 _,_ 1 _,_ 3 _,_ 7 for _a_ = 0 _,_ 1 _,_ 2 _,_ 3.
_The_ _raw_ _letter_ 3 _._ As in [9, Lemma 7.2], _φ_ 3( _p_ ) = [1] _[|]_ [1 +][ a] _[|]_ [=] [cos] _[ x]_ [.] [As] [cos] [decreases] [on] [[0] _[, π]_ [],]



_The_ _raw_ _letter_ 3 _._ As in [9, Lemma 7.2], _φ_ 3( _p_ ) = 2 _[|]_ [1 +][ a] _[|]_ [=] [cos] _[ x]_ [.] [As] [cos] [decreases] [on] [[0] _[, π]_ [],]

cos _x <_ cos _x◦_ _≤_ 1 _−_ _x_ [2] _◦_ _[/]_ [2 +] _[ x]_ [4] _◦_ _[/]_ [24.] [The] [exact] [rational] [comparison]




[2] _◦_ _[/]_ [2 +] _[ x]_ [4] _◦_ _[/]_ [24.] [The] [exact] [rational] [comparison]




_◦_ _◦_
1 _−_ _[x]_ [2] _[x]_ [4] [(] _[κz]_ [)][2]
2 [+] 24 _[<]_ [ 1] _[ −]_ _[κz]_ [ +] 2




[)][2]

_−_ [(] _[κz]_ [)][3]
2 6



_≤_ _e_ _[−][κz]_
6



(decimal values 0 _._ 9932387 _. . ._ and 0 _._ 9932410 _. . ._ ) proves the first bound.

_The_ _raw_ _letter_ 4 _._ Here _φ_ 4( _p_ ) = 3 [1] _[|]_ [1 +][ a][ +][ a][3] _[|]_ [,] [and] [since] _[|]_ [a] _[|]_ [ = 1,]

_|_ 1 + a + a [3] _|_ [2] = 3 + 2 cos 2 _x_ + 2 cos 4 _x_ + 2 cos 6 _x_ = 9 _−_ 4h(u) _,_ h(u) = 14u _−_ 28u [2] + 16u [3] _,_



by the multiple-angle formulas in u = sin [2] _x_ . As sin increases on [0 _,_ _[π]_



by the multiple-angle formulas in u = sin [2] _x_ . As sin increases on [0 _,_ _[π]_ 2 [], sin] _[ x >]_ [ sin] _[ x][◦]_ _[≥]_ _[x][◦]_ _[−]_ _[x]_ _◦_ [3] _[/]_ [6] _[ >]_

0, so u _>_ u _◦_ = ( _x◦_ _−_ _x_ [3] _◦_ _[/]_ [6)][2][.] [If] [u] _[≤]_ [1] 4 [,] [then] [h] [is] [nondecreasing] [on] [[0] _[,]_ [1] 4 []] [(as] [h] _[′]_ [(] _[y]_ [)] _[≥]_ [14] _[ −]_ [56] _[y]_ [),] [so]
h(u) _≥_ h(u _◦_ ). If u _>_ [1] [, then][ h][(][u][)] _[−]_ [7] [u][ = 16][u][(][u] _[−]_ [7] [)][2] _[≥]_ [0 gives][ h][(][u][)] _[ >]_ [7] [.] [Exact rational arithmetic]



h(u) _≥_ h(u _◦_ ). If u _>_ 4 [1] [, then][ h][(][u][)] _[−]_ [7] 4 [u][ = 16][u][(][u] _[−]_ [7] 8 [)][2] _[≥]_ [0 gives][ h][(][u][)] _[ >]_ 16 [7] [.] [Exact rational arithmetic]

gives u _◦_ _<_ [1] [,] 18362 _[<]_ [ h][(][u] _[◦]_ [)] _[ <]_ [7] [and]




[1] 18362 [7]

4 [,] 100000 _[<]_ [ h][(][u] _[◦]_ [)] _[ <]_ 16 [and]




        9 _−_ 4 _·_ [18362] 1 _−_ 2 _z_ + 2 _z_ [2] _−_ [4] _≤_ 9 _e_ _[−]_ [2] _[z]_
100000 _[<]_ [ 9] 3 _[z]_ [3][�]



(decimal values 8 _._ 26552 and 8 _._ 26559 _. . ._ ; the last step is the Taylor bound at _y_ = 2 _z_ ). In both cases



) _>_ [18362] [hence] [9] _[φ]_ [4][(] _[p]_ [)][2] [= 9] _[ −]_ [4][h][(][u][)] _[ <]_ [ 9] _[e][−]_ [2] _[z]_ [.]

100000 [,]
_The_ _raw_ _letter_ 5 _._ By the triangle inequality and _|_ 1 + _e_ [2i] _[y]_ _|_ = 2 _|_ cos _y|_,



h(u) _>_ [18362]



_φ_ 5( _p_ ) = [1] 4 _[|]_ [1 +][ a][ +][ a][3][ +][ a][7] _[| ≤]_ [1] 4 - _|_ 1 + a _|_ + _|_ 1 + a4 _|_ - = 12 - _|_ cos _x|_ + _|_ cos 4 _x|_ - _._



If _x_ _≤_ _[π]_ [then] [4] _[x][◦]_ _[<]_ [4] _[x]_ _[≤]_ _[π]_ [so] [0] _[≤]_ [cos 4] _[x]_ _[<]_ [cos 4] _[x][◦]_ [,] [and] _[φ]_ [5][(] _[p]_ [)] _[<]_ [1] _[ −]_ [(4] _[x][◦]_ [)][2] _[/]_ [4 + (4] _[x][◦]_ [)][4] _[/]_ [48,]

8 [,] 2 [,]
which is less than 0 _._ 947. If _[π]_ _[<]_ _[x]_ _[<]_ _π_ [,] [then] _[|]_ [ cos 4] _[x][|]_ _[<]_ 1 [and] _[φ]_ [5][(] _[p]_ [)] _[<]_ 3 [.] If _x_ _≥_ _π_ [,] [then]



If _x_ _≤_ _[π]_



_√_
0 _≤_ cos _x ≤_




_[π]_ _[x]_ _[<]_ _π_ [then] _[|]_ [ cos 4] _[x][|]_ _[<]_ 1 _[φ]_ [5][(] _[p]_ [)] _[<]_ 3 If _x_ _≥_ _π_ [then]

8 _[<]_ 6 [,] 2 [and] 4 [.] 6 [,]



3 [87] _[φ]_ [5][(] _[p]_ [)] _[ <]_ [187] [All] [three] [bounds] [are] [below] [1] _[ −]_ _[z]_ [=] [2992] 2 _[<]_ 100 [and] 200 [.] 3125 _[≤]_ _[e][−][z]_ [.]



11.3. **Packets.** A raw letter _c_ _≥_ 5 need not sit at a white point to cancel: a block of consecutive
terms of the sum defining _φc_ ( _p_ ) is the sum defining _φ_ 4 or _φ_ 5 at a point below _p_, and cancels if that
point is white or if its angle is near an odd dyadic fraction.


**Lemma** **11.3** (Disjoint packets) **.** _Let_ _c ≥_ 2 _be_ _an_ _integer,_ _θ_ _real,_ _and_ _let_ _S_ _be_ _a_ _finite_ _set_ _of_ _pairs_
( _k, t_ ) _∈_ N _×_ Z _≥_ 1 _with_ _k_ + _t_ _≤_ _c −_ 1 _whose_ packets _{k, k_ + 1 _, . . ., k_ + _t −_ 1 _}_ _are_ _pairwise_ _disjoint._
_Then_



( _c −_ 1) Φ _c−_ 1( _θ_ ) _≤_ ( _c −_ 1) _−_






( _k,t_ ) _∈S_



_t_ +






( _k,t_ ) _∈S_



_t_ Φ _t_ (2 _[k]_ _θ_ ) _._



_In_ _particular_ ( _c −_ 1) _φc_ ( _p_ ) _≤_ ( _c −_ 1) _−_ [�]



( _k,t_ ) _∈S_ _[t φ][t]_ [+1][(] _[p][ −]_ [(0] _[, k]_ [))] _[for]_ _[p][ ∈P][.]_



( _k,t_ ) _∈S_ _[t]_ [ +][ �]



_Proof._ Split the sum ( _c −_ 1)Φ _c−_ 1( _θ_ ) = _|_ [�] _a_ _[c][−]_ =0 [2] _[e]_ [2] _[π]_ [i(2] _[a][−]_ [1)] _[θ][|]_ [into] [the] [packets] [of] _[S]_ [and] [the] [remaining]

_c −_ 1 _−_ [�] _[t]_ [terms,] [each] [of] [modulus] [1,] [and] [apply] [the] [triangle] [inequality.] [For] [(] _[k, t]_ [)] _[ ∈]_ _[S]_ [,] [2] _[k]_ [+] _[a][ −]_ [1 =]



_Proof._ Split the sum ( _c −_ 1)Φ _c−_ 1( _θ_ ) = _|_ [�] _a_ _[c][−]_ =0 [2]



_c −_ 1 _−_ [�] _S_ _[t]_ [terms,] [each] [of] [modulus] [1,] [and] [apply] [the] [triangle] [inequality.] [For] [(] _[k, t]_ [)] _[ ∈]_ _[S]_ [,] [2] _[k]_ [+] _[a][ −]_ [1 =]

(2 _[k]_ _−_ 1) + 2 _[k]_ (2 _[a]_ _−_ 1), so the packet has modulus _t_ Φ _t_ (2 _[k]_ _θ_ ). For the second claim take _θ_ = _ϑ_ ( _p_ ):

_ϑ_ ( _p −_ (0 _, k_ )) _−_ 2 _[k]_ _ϑ_ ( _p_ ) _∈_ Z, since res( _p −_ (0 _, k_ )) = 2 _[k]_ res( _p_ ) (Lemma 9.4), and Φ _t_ has period 1. 


The angles of exit points are odd dyadic fractions up to an error at most 1 _/_ 3 (Lemma 9.14(b)).
At such angles Φ _t_ is bounded away from 1.


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 37


**Definition** **11.4** (Packet envelope table) **.** Let _TU_ be the set of the 21 pairs ( _s, t_ ) for which the
following table has an entry _Us,t_ ; each entry is an exact terminating decimal.


_s\t_ 2 3 4 5 6 7
1 0 _._ 5 0 _._ 590 0 _._ 504
2 0 _._ 867 0 _._ 579 0 _._ 626
3 0 _._ 96593 0 _._ 800 0 _._ 535
4 0 _._ 992 0 _._ 94741 0 _._ 775
5 0 _._ 99786 0 _._ 98672 0 _._ 93963
6 0 _._ 999465 0 _._ 996672 0 _._ 984682 0 _._ 939
7 0 _._ 940
8 0 _._ 943


**Lemma** **11.5** (Packet envelopes) **.** _For_ _every_ ( _s, t_ ) _∈_ _TU_ _,_ _every_ _odd_ _integer_ _m_ _and_ _every_ _real_ _β_ _with_
_|β| ≤_ [1] 3 _[,]_ [Φ] _[t]_ �( _m_ + _β_ ) _/_ 2 _s_ - _≤_ _Us,t._


_Proof._ Expanding the square,



_t_ [2] Φ _t_ ( _θ_ ) [2] = _gt_ ( _θ_ ) := _t_ + 2



cos

0 _≤i<j≤t−_ 1







�2 _π_ (2 _j_ _−_ 2 _i_ ) _θ_ - _._



For ( _s, t_ ) = (1 _,_ 2), Φ2( _θ_ ) = _|_ cos( _πθ_ ) _|_ and _θ_ = ( _m_ + _β_ ) _/_ 2 lies within [1]



For ( _s, t_ ) = (1 _,_ 2), Φ2( _θ_ ) = _|_ cos( _πθ_ ) _|_ and _θ_ = ( _m_ + _β_ ) _/_ 2 lies within [1] 6 [of] [an] [odd] [multiple] [of] [1] 2 [,] [so]

Φ2( _θ_ ) _≤_ cos _[π]_ [=] [1] [.] [For] [the] [other] [20] [pairs] [we] [show] _[g][t]_ _[<]_ _[t]_ [2] _[U]_ _s,t_ [2] [on] [the] [set] [of] _[θ]_ [in] [question] [by] [a]



Φ2( _θ_ ) _≤_ cos _[π]_ 3 [=] [1] 2 [.] [For] [the] [other] [20] [pairs] [we] [show] _[g][t]_ _[<]_ _[t]_ [2] _[U]_ _s,t_ [2] [on] [the] [set] [of] _[θ]_ [in] [question] [by] [a]

finite computation in exact integer arithmetic. The function _gt_ is even, 1-periodic, and Lipschitz
with constant _Lt_ = [88] - _i<j<t_ [(2] _[j]_ _[−]_ [2] _[i]_ [),] [as] _[π]_ _[<]_ [22] [.] [Reducing] _[m]_ [modulo] [2] _[s]_ [and] [replacing] _[θ]_ [by] _[−][θ]_



7 - _i<j<t_ [(2] _[j]_ _[−]_ [2] _[i]_ [),] [as] _[π]_ _[<]_ [22] 7



with constant _Lt_ = [88] 7 - _i<j<t_ [(2] _[j]_ _[−]_ [2] _[i]_ [),] [as] _[π]_ _[<]_ [22] 7 [.] [Reducing] _[m]_ [modulo] [2] _[s]_ [and] [replacing] _[θ]_ [by] _[−][θ]_

if necessary, _θ_ lies in a cell [( _m_ _[′]_ _−_ [1] [)] _[/]_ [2] _[s][,]_ [ (] _[m][′]_ [ +] [1] [)] _[/]_ [2] _[s]_ []] [with] _[m][′]_ [odd] [and] [1] _[≤]_ _[m][′]_ _[≤]_ [2] _[s][−]_ [1][.] [All] [points]



if necessary, _θ_ lies in a cell [( _m_ _[′]_ _−_ [1] [1] [with] _[m][′]_ [odd] [and] [1] _[≤]_ _[m][′]_ _[≤]_ [2] _[s][−]_ [1][.] [All] [points]

3 [)] _[/]_ [2] _[s][,]_ [ (] _[m][′]_ [ +] 3 [)] _[/]_ [2] _[s]_ []]
used below are multiples of 1 _/_ (3 _·_ 2 _[s]_ [+20] ). At such a point the turn _ϕ_ = (2 _[j]_ _−_ 2 _[i]_ ) _θ_ of each cosine
is reduced to _α_ = _|ϕ −_ - _ϕ_ + [1] - _|_ _∈_ [0 _,_ [1] [];] [if] _[α]_ _[≤]_ [1] [,] [cos(2] _[πϕ]_ [)] [is] [at] [most] [the] [Taylor] [polynomial] [of]




- _ϕ_ + [1]



2




- _|_ _∈_ [0 _,_ [1]




[1] [if] _[α]_ _[≤]_ [1] [cos(2] _[πϕ]_ [)] [is] [at] [most] [the] [Taylor] [polynomial] [of]

2 [];] 4 [,]



degree 14 of cos at 2 _π_ 0 _α_, _π_ 0 = 3 _._ 141592654, plus 10 _[−]_ [9], and if _α >_ [1]



degree 14 of cos at 2 _π_ 0 _α_, _π_ 0 = 3 _._ 141592654, plus 10 _[−]_ [9], and if _α >_ [1] 4 [,] [cos(2] _[πϕ]_ [) =] _[ −]_ [cos(2] _[π]_ [(] [1] 2 _[−]_ _[α]_ [))]

is bounded in the same way; here 10 _[−]_ [9] exceeds 2(8 _/_ 5) [16] _/_ 16! + [1] _[|][π][ −]_ _[π]_ [0] _[|]_ [,] [a] [bound] [for] [the] [Lagrange]



is bounded in the same way; here 10 [9] exceeds 2(8 _/_ 5) [16] _/_ 16! + [a] [bound] [for] [the] [Lagrange]

2 _[|][π][ −]_ _[π]_ [0] _[|]_ [,]
remainder of Taylor’s formula plus the error from _π_ 0, since 2 _π_ 0 _α_ _≤_ 8 _/_ 5 and _|π −_ _π_ 0 _|_ _<_ 5 _·_ 10 _[−]_ [10] .
These upper bounds, rounded up to multiples of 2 _[−]_ [64], give an upper bound for _gt_ at the point. A
segment [ _θ_ 0 _, θ_ 1] is accepted if the larger of the bounds at its ends plus _Lt_ ( _θ_ 1 _−_ _θ_ 0) _/_ 2 is less than
_t_ [2] _U_ [2] [, which bounds] _[ g][t]_ [on the segment;] [otherwise it is split at] _[ ⌊]_ [(] _[N]_ [0] [+] _[ N]_ [1][)] _[/]_ [2] _[⌋]_ _[/Q]_ [, where] _[ θ][i]_ [=] _[ N][i][/Q]_



_t_ [2] _Us,t_ [2] [, which bounds] _[ g][t]_ [on the segment;] [otherwise it is split at] _[ ⌊]_ [(] _[N]_ [0] [+] _[ N]_ [1][)] _[/]_ [2] _[⌋]_ _[/Q]_ [, where] _[ θ][i]_ [=] _[ N][i][/Q]_

and _Q_ = 3 _·_ 2 _[s]_ [+20], and each part is treated in the same way. Starting from the cells and splitting at
most 20 times, every segment is accepted, for each of the 20 pairs; at most 831 segments are tested
per pair. 

11.4. **Paid rewards and the penalty.** The descent step needs the cancellation of every raw letter,
not only of the raw letters 3, 4, 5 at white points. The paid reward _Rc_ ( _p_ ) below records it: _e_ _[−][zR][c]_ [(] _[p]_ [)]

bounds _φc_ ( _p_ ), with the bounds of Lemmas 11.2 and 11.3 as a floor and the actual value of _φc_ ( _p_ ),
capped at 2 _[−]_ [16], for 3 _≤_ _c ≤_ 16.


**Definition** **11.6** (Paid rewards) **.** Let _c_ be an integer and _p_ _∈P_ . A pair ( _k, t_ ) _∈_ N _× {_ 3 _,_ 4 _}_ with
_k_ + _t_ _≤_ _c −_ 1 is _admissible_ if _p −_ (0 _, k_ ) is white, and the _coverage_ _Mc_ ( _p_ ) is the largest value of
�( _k,t_ ) _∈S_ _[t]_ [over] [the] [sets] _[S]_ [of] [admissible] [pairs] [with] [pairwise] [disjoint] [packets] [(with] _[M][c]_ [(] _[p]_ [)] [=] [0] [for]
_S_ = _∅_ ). The _baseline_ _reward_ is



_Rc_ [old][(] _[p]_ [) =]








_κ_ **1** [ _p_ white] _,_ _c_ = 3 _,_

**1** [ _p_ white] _,_ _c_ = 4 _,_
**1** [ _p_ white] + [18351] [not] [white] _[,]_ _[p][ −]_ [(0] _[,]_ [ 1)] [white]] _[,]_ _c_ = 5 _,_
25000 **[1]** [[] _[p]_
_Mc_ ( _p_ ) - _z_ 






_Mc_ ( _p_ ) �1 _−_ _z_ - _,_ 6 _≤_ _c ≤_ 16 _,_

_c−_ 1 2

0 otherwise _._



_c−_ 1


38 KENNY LAU



The _paid_ _reward_ is _Rc_ ( _p_ ) = max� _Rc_ old [(] _[p]_ [)] _[,][ −][z][−]_ [1] _[φ][c]_ [(] _[p]_ [)] _[,]_ [ 2] _[−]_ [16][)] - if 3 _≤_ _c_ _≤_ 16 and _j_ ( _p_ ) _≤_ _J_,

and _Rc_ ( _p_ ) = _Rc_ [old][(] _[p]_ [)] [otherwise.] [The] _[residual]_ _[reward]_ [is] _[R]_ _c_ [res][(] _[p]_ [) =] _[ R][c]_ [(] _[p]_ [)] _[ −]_ **[1]** [[] _[c][ ∈{]_ [4] _[,]_ [ 5] _[}]_ []] **[ 1]** [[] _[p]_ [white].]



The _paid_ _reward_ is _Rc_ ( _p_ ) = max




- _Rc_ old [(] _[p]_ [)] _[,][ −][z][−]_ [1][ log max(] _[φ][c]_ [(] _[p]_ [)] _[,]_ [ 2] _[−]_ [16][)]



_c_ [old][(] _[p]_ [)] [otherwise.] [The] _[residual]_ _[reward]_ [is] _[R]_ _c_ [res]



_c_ [res][(] _[p]_ [) =] _[ R][c]_ [(] _[p]_ [)] _[ −]_ **[1]** [[] _[c][ ∈{]_ [4] _[,]_ [ 5] _[}]_ []] **[ 1]** [[] _[p]_ [white].]



Here [18351] [3]

25000 [=] 4 [(1] _[ −]_ _[z]_ 2 [).]



**Lemma** **11.7** (Paid rewards) **.** _Let_ _c_ _be_ _an_ _integer_ _and_ _p ∈P._



(1) _Rc_ ( _p_ ) _≥_ _Rc_ [old]



_c_ [old][(] _[p]_ [)] _[ ≥]_ [0] _[and]_ _[R]_ _c_ [res]



(1) _Rc_ ( _p_ ) _≥_ _Rc_ [old][(] _[p]_ [)] _[ ≥]_ [0] _[and]_ _[R]_ _c_ [res][(] _[p]_ [)] _[ ≥]_ [0] _[;]_ _[if]_ _[j]_ [(] _[p]_ [)] _[ > J][,]_ _[then]_ _[R][c]_ [(] _[p]_ [) = 0] _[.]_

(2) _φc_ ( _p_ ) _≤_ _e_ _[−][zR]_ _c_ [old] ( _p_ ) _and_ _φc_ ( _p_ ) _≤_ _e−zRc_ ( _p_ ) _._



(2) _φc_ ( _p_ ) _≤_ _e_ _[−][zR]_ _c_ [old] ( _p_ ) _and_ _φc_ ( _p_ ) _≤_ _e−zRc_ ( _p_ ) _._

(3) _If_ 3 _≤_ _c ≤_ 16 _and_ _j_ ( _p_ ) _≤_ _J,_ _then_ _e_ _[−][zR][c]_ [(] _[p]_ [)] _≤_ max( _φc_ ( _p_ ) _,_ 2 _[−]_ [16] ) _._



_Proof._ (1) The first inequality holds by definition, and each case of _R_ [old]



_Proof._ (1) The first inequality holds by definition, and each case of _Rc_ [old] is nonnegative. If _c ∈{_ 4 _,_ 5 _}_

and _p_ is white, then _Rc_ [old][(] _[p]_ [)] [=] [1,] [so] _[R]_ _c_ [res][(] _[p]_ [)] _[≥]_ [0;] [otherwise] _[R]_ _c_ [res][(] _[p]_ [)] [=] _[R][c]_ [(] _[p]_ [).] [If] _[j]_ [(] _[p]_ [)] _[>]_ _[J]_ [,] [no] [point]

_p −_ (0 _, k_ ) is white, so _Mc_ ( _p_ ) = 0 and _Rc_ ( _p_ ) = _Rc_ [old][(] _[p]_ [) = 0.]



_c_ [old][(] _[p]_ [)] [=] [1,] [so] _[R]_ _c_ [res]



_c_ [res][(] _[p]_ [)] _[≥]_ [0;] [otherwise] _[R]_ _c_ [res]



(0 _, k_ ) is white, so _Mc_ ( _p_ ) = 0 and _Rc_ ( _p_ ) = _Rc_ [(] _[p]_ [) = 0.]

(2) The second bound follows from the first, since also _φc_ ( _p_ ) _≤_ max( _φc_ ( _p_ ) _,_ 2 _[−]_ [16] ) and _y_ _�→_ _e_ _[−][zy]_



decreases. For the first we may assume _R_ [old]



decreases. For the first we may assume _Rc_ [old][(] _[p]_ [)] _[>]_ [0,] [as] _[φ][c]_ _[≤]_ [1.] [If] _[c]_ _[∈{]_ [3] _[,]_ [ 4] _[,]_ [ 5] _[}]_ [and] _[p]_ [is] [white,]

apply Lemma 11.2. If _c_ = 5, _p_ is not white and _p −_ (0 _,_ 1) is white, Lemma 11.3 with _S_ = _{_ (1 _,_ 3) _}_
and Lemma 11.2 give _φ_ 5( _p_ ) _≤_ [1] [(1 + 3] _[e][−][z]_ [)] _[ ≤]_ [1] _[ −]_ [3] _[z]_ [(1] _[ −]_ _[z]_ [)] _[ ≤]_ _[e][−][zR]_ 5 [old] ( _p_ ), using _e−z_ _≤_ 1 _−_ _z_ + _z_ 2 _/_ 2



and Lemma 11.2 give _φ_ 5( _p_ ) _≤_ [1] 4 [(1 + 3] _[e][−][z]_ [)] _[ ≤]_ [1] _[ −]_ [3] 4 _[z]_ [(1] _[ −]_ _[z]_ 2 [)] _[ ≤]_ _[e][−][zR]_ 5 [old] ( _p_ ), using _e−z_ _≤_ 1 _−_ _z_ + _z_ 2 _/_ 2

and 1 _−_ _y_ _≤_ _e_ _[−][y]_ . If 6 _≤_ _c_ _≤_ 16, take _S_ attaining _M_ = _Mc_ ( _p_ ); as _t_ + 1 _∈{_ 4 _,_ 5 _}_ for ( _k, t_ ) _∈_ _S_,
Lemmas 11.3 and 11.2 give



_M_
_φc_ ( _p_ ) _≤_ 1 _−_
_c −_ 1



�1 _−_ _e−z_ - _≤_ 1 _−_ _z_ _M_ �1 _−_ _[z]_
_c −_ 1 2




- _≤_ _e_ _[−][zR]_ _c_ [old] ( _p_ ) _._



(3) By definition _Rc_ ( _p_ ) _≥−z_ _[−]_ [1] log max( _φc_ ( _p_ ) _,_ 2 _[−]_ [16] ).  

**Definition** **11.8** (White factor and penalty) **.** For _p ∈P_ the _white_ _factor_ is w( _p_ ) = _e_ _[−][z]_ if _p_ is white,
and w( _p_ ) = 1 otherwise. For a word of raw letters **c** = ( **c** 1 _, . . .,_ **c** _j_ ) _∈_ Z _[j]_, the _penalty_ is



Pen( **c** ) =



_j_



_i_ =1



_e_ _[−][zR]_ **[c]** _[i]_ [(] _[i,]_ **[ c]** [1][+] _[···]_ [+] **[c]** _[i]_ [)] _∈_ (0 _,_ 1] _._



11.5. **Splitting** **the** **penalty** **into** **holds.** Splitting the raw letters into holds turns the penalty
into a product along the hold walk: the white factors w at the hold points carry the reward **1** [white]
of the closing letters, and the internal factor carries the residual rewards of all letters of a hold
(Lemma 11.10).


**Definition** **11.9** (Internal factors) **.** For _x_ _∈_ N _×_ Z and a hold _b_ = ( **c** 1 _, . . .,_ **c** _|b|_ ) (Definition 10.3),
the _internal_ _factor_ is



I( _x_ ; _b_ ) =



_|b|_



_i_ =1



_e_ _[−][zR]_ **c** [res] _i_ [(] _[x]_ [+(] _[i,]_ **[ c]** [1][+] _[···]_ [+] **[c]** _[i]_ [))] _∈_ (0 _,_ 1] _._



**c** [res] _i_ [(] _[x]_ [+(] _[i,]_ **[ c]** [1][+] _[···]_ [+] **[c]** _[i]_ [))] _∈_ (0 _,_ 1] _._



**Lemma** **11.10** (Penalty along holds) **.** _Let_ _K_ _≥_ _J,_ _let_ **b** _∈_ B _[K]_ _,_ _and_ _let_ **c** _be_ _the_ _first_ _J_ _raw_ _letters_
_of_ _its_ _raw_ _word._ _Then_




- - - _[K]_
pt _k_ ( **b** )

_k_ =1



I�pt _k−_ 1( **b** ); _bk_ - _._



�pt _k−_ 1( **b** ); _bk_ - _._



Pen( **c** ) =



_K_



_k_ =1



w



_Proof._ For a hold _b_ = ( **c** 1 _, . . .,_ **c** _r_ ) and _x ∈_ N _×_ Z, the letters **c** _i_, _i < r_, are not closing, so _R_ **c** [res]



_Proof._ For a hold _b_ = ( **c** 1 _, . . .,_ **c** _r_ ) and _x ∈_ N _×_ Z, the letters **c** _i_, _i < r_, are not closing, so _R_ **c** _i_ [=] _[ R]_ **[c]** _i_ [,]

while the closing letter sits at _y_ = _x_ + pt( _b_ ), where w( _y_ ) _e_ _[−][zR]_ **c** [res] _r_ [(] _[y]_ [)] = _e_ _[−][zR]_ **[c]** _r_ [(] _[y]_ [)] . Hence



**c** [res] _r_ [(] _[y]_ [)] = _e_ _[−][zR]_ **[c]** _r_ [(] _[y]_ [)] . Hence



_r_



_i_ =1



_e_ _[−][zR]_ **[c]** _[i]_ [(] _[x]_ [+(] _[i,]_ **[ c]** [1][+] _[···]_ [+] **[c]** _[i]_ [))] _._



w




- _x_ + pt( _b_ )� I( _x_ ; _b_ ) =



The raw letters **c** _[k]_ 1 _[, . . .,]_ **[ c]** _[k]_ _|b_ _[k]_ _|_ [of] _[b][k]_ [occupy] [positions] _[j]_ [(pt] _[k][−]_ [1][(] **[b]** [)) + 1] _[, . . ., j]_ [(pt] _[k]_ [(] **[b]** [))] [of] [the] [raw] [word,]



and the sum of the raw letters of the raw word up to **c** _[k]_




_[k]_ _i_ [is] _[l]_ [(pt] _k−_ 1 [(] **[b]** [)) +] **[ c]** _[k]_ 1




_[k]_ 1 [+] _[ · · ·]_ [ +] **[ c]** _i_ _[k]_ [.] [Hence,] [with]


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 39



_x_ = pt _k−_ 1( **b** ), the right side of the claim is [�] _i_ _[e]_ _−zR_ **c** _′i_ [(] _[i,]_ **[c]** 1 _[′]_ [+] _[···]_ [+] **[c]** _[′]_ _i_ [)] over the entire raw word **c** _′_, whose

length is at least _K_ _≥_ _J_ . The raw letters beyond position _J_ have points of raw length greater than
_J_, where the rewards vanish (Lemma 11.7(1)), so their factors are 1. 


_x_ = pt _k−_ 1( **b** ), the right side of the claim is [�]



_−zR_ **c** _′_



_i_ _[e]_



_′_

_i_ [(] _[i,]_ **[c]** _[′]_



11.6. **Reduction** **to** **the** **expected** **penalty.** The character sum is bounded by the average
penalty of the hold walk (Proposition 11.13), the analogue of [9, (7.34)]. We truncate Tao’s infinite product after _K_ holds, so that U _K_ below is a sum over finite lists of holds, with no infinite
product of random factors.


**Definition** **11.11** (The expected penalty) **.** For _K_ _∈_ N and _p ∈P_ let




- - - _[K]_
_p_ + pt _k_ ( **b** )

_k_ =1



U _K_ ( _p_ ) =






**b** _∈_ B _[K]_



q( **b** )



_K_

- w


_k_ =0



I� _p_ + pt _k−_ 1( **b** ); _bk_ - _,_



and call Q( _p_ ) = U _J_ ( _p_ ) the _expected_ _penalty_ of a hold walk started at _p_, counting the white factor
at _p_ itself.


**Lemma** **11.12** (Properties of the expected penalty) **.** _Let_ _p ∈P._


(1) 0 _≤_ U _K_ ( _p_ ) _≤_ 1 _for_ _all_ _K,_ _and_ U _K_ ( _p_ ) = Q( _p_ ) _whenever_ _j_ ( _p_ ) + _K_ _≥_ _J._ _If_ _j_ ( _p_ ) _>_ _J,_ _then_



Q( _p_ ) = 1 _._
(2) Q( _p_ ) = w( _p_ )


(3) Q( _p_ ) _≤_ w( _p_ )






_b∈_ B



_y∈P_



q( _b_ ) I( _p_ ; _b_ ) Q� _p_ + pt( _b_ )� _._


_η_ ( _y_ ) Q( _p_ + _y_ ) _._



_Proof._ Part (2) is the analogue of [9, (7.35)], with internal factors and truncated sums. All factors
in Definition 11.11 lie in (0 _,_ 1] and the lists have total mass 1 (Lemma 10.4(5)), so 0 _≤_ U _K_ _≤_ 1.
Writing a list in B _[K]_ [+1] as ( _b,_ **b** _[′]_ ) with pt _i_ ( _b,_ **b** _[′]_ ) = pt( _b_ ) + pt _i−_ 1( **b** _[′]_ ) for _i_ _≥_ 1 gives the one-step

identity



U _K_ +1( _p_ ) = w( _p_ )






_b∈_ B



q( _b_ ) I( _p_ ; _b_ ) U _K_




- _p_ + pt( _b_ )� _._ (11.3)



Splitting off the last hold instead shows that U _K_ +1( _p_ ) = U _K_ ( _p_ ) when _j_ ( _p_ ) + _K_ _≥_ _J_ : the new
factors w( _p_ + pt _K_ +1( **b** )) and I( _p_ + pt _K_ ( **b** ); _b_ _[K]_ [+1] ) are evaluated at points of raw length at least
_j_ ( _p_ ) + _K_ + 1 _> J_, which are not white and where the rewards vanish, so they equal 1, and the last
hold then sums to mass 1. By induction, U _K_ ( _p_ ) does not depend on _K_ once _j_ ( _p_ )+ _K_ _≥_ _J_ ; as _K_ = _J_
qualifies, the common value is Q( _p_ ). If _j_ ( _p_ ) _>_ _J_, the same reasoning makes every factor equal to
1, and Q( _p_ ) = 1. This proves (1). For (2), apply (11.3) with _K_ = _J_, noting U _J_ +1( _p_ ) = Q( _p_ ) by (1).
For (3), drop I _≤_ 1 in (2) and group the holds by their point using (10.1). 

**Proposition** **11.13** (Character sum and expected penalty) **.**



_|µ_ - _n_ ( _ξ_ ) _| ≤_






_y∈P_



_η_ ( _y_ ) Q( _y_ ) _._ (11.4)



_Proof._ If _J_ = 0, then Q( _y_ ) = 1 for every _y_ _∈P_ (Lemma 11.12(1)), so the right side is 1, while
_|µ_ - _n_ ( _ξ_ ) _| ≤_ [�] _x_ _[µ][n]_ [(] _[x]_ [) = 1.]

Let _J_ _≥_ 1. By Lemma 11.7(2), _φc_ ( _p_ ) _≤_ _e_ _[−][zR][c]_ [(] _[p]_ [)] for every integer _c_ and every _p_ _∈P_, so (11.2)
gives



_J_



_i_ =1



_|µ_ - _n_ ( _ξ_ ) _| ≤_






**c** _∈_ Z _[J]_



q( **c** _i_ ) Pen( **c** ) _._


40 KENNY LAU


By (10.3) with _m_ = _K_ = _J_, the mass [�] _i_ [q][(] **[c]** _[i]_ [) is the total mass of the lists] **[ b]** _[ ∈]_ [B] _[J]_ [whose raw word]

begins with **c** . Summing over **c** first and applying Lemma 11.10, the right side becomes






**b** _∈_ B _[J]_



_J_
�pt _k_ ( **b** )� 
_k_ =1



I�pt _k−_ 1( **b** ); _bk_ - _._



q( **b** )



_J_



_k_ =1



w



Write **b** = ( _b_ [1] _,_ **b** _[′]_ ) and _y_ = pt( _b_ [1] ), so that pt _k_ ( **b** ) = _y_ + pt _k−_ 1( **b** _[′]_ ) for _k_ _≥_ 1. Summing over
**b** _[′]_ _∈_ B _[J][−]_ [1] turns the summand into q( _b_ [1] ) I((0 _,_ 0); _b_ [1] ) U _J−_ 1( _y_ ), by Definition 11.11. Since _j_ ( _y_ ) _≥_ 1,
Lemma 11.12(1) gives U _J−_ 1( _y_ ) = Q( _y_ ). Finally drop I _≤_ 1 and group the holds _b_ [1] by their point,
using (10.1). 


11.7. **Weighted** **maxima** **near** **the** **horizon.** To show that Q( _p_ ) decays like a power of the
distance to the horizon _j_ = _J_, we follow [9, (7.38)–(7.41)] and track the largest weighted value _d_ _[A]_ _J_ [Q]

within distance _m_ of the horizon; a bound on it that does not grow with _m_ is the decay we need.


**Definition** **11.14** (Weighted maxima) **.** For _p ∈P_ let _dJ_ ( _p_ ) = max( _J −_ _j_ ( _p_ ) _,_ 1), the _distance_ _to_ _the_
_horizon_ _j_ = _J_ . For an integer _m_ _≥_ 1, a _boundary_ _point_ for _m_ is a _p_ _∈P_ with _j_ ( _p_ ) + _m_ = _J_ . For

a real exponent _A ≥_ 0, suppressed from the notation, and an integer _m ≥_ 0, the _weighted_ _maxima_
are




- _dJ_ ( _p_ ) _A_ Q( _p_ ) : _p ∈P,_ _j_ ( _p_ ) _≥_ _J_ _−_ _m_ - _._



Q _m_ = sup



**Lemma** **11.15** (Basic properties of the weighted maxima) **.** _Let_ _A ≥_ 0 _and_ _let_ _m ≥_ 0 _be_ _an_ _integer._

(1) 0 _≤_ Q _m_ _≤_ max( _m,_ 1) _[A]_ _._
(2) _If_ _j_ ( _p_ ) _≥_ _J_ _−_ _m,_ _then_ _dJ_ ( _p_ ) _[A]_ Q( _p_ ) _≤_ Q _m._


_Proof._ As in [9, (7.39)]: if _j_ ( _p_ ) _≥_ _J_ _−_ _m_, then 1 _≤_ _dJ_ ( _p_ ) _≤_ max( _m,_ 1) and 0 _≤_ Q( _p_ ) _≤_ 1
(Lemma 11.12(1)), and the set in Definition 11.14 contains the point ( _J_ + 1 _,_ 0). 

**Lemma** **11.16** (Boundary reduction) **.** _Let_ _A ≥_ 0 _and_ _let_ _m ≥_ 1 _be_ _an_ _integer._

(1) _If_ _r_ _≥_ 1 _and_ _j_ ( _p_ ) + _m_ = _J_ + _r,_ _then_ Q( _p_ ) _≤_ max( _m −_ _r,_ 1) _[−][A]_ Q _m−_ 1 _._
(2) _If_ Q( _p_ ) _≤_ _m_ _[−][A]_ Q _m−_ 1 _for_ _every_ _boundary_ _point_ _p_ _for_ _m,_ _then_ Q _m_ _≤_ Q _m−_ 1 _._


_Proof._ As in [9, §7.4] (the bound opening Case 1, and the reduction of (7.40) to (7.41)), by
Lemma 11.15(2): in (1), _j_ ( _p_ ) _≥_ _J_ _−_ ( _m −_ 1) and _dJ_ ( _p_ ) = max( _m −_ _r,_ 1); in (2), a point with
_j_ ( _p_ ) _≥_ _J_ _−_ _m_ either has _j_ ( _p_ ) _≥_ _J_ _−_ ( _m −_ 1) or is a boundary point for _m_, where _dJ_ ( _p_ ) = _m_ . 

For the index _ι_ take _A_ = _Aι_ . By Lemma 11.16(2), the descent step Q _m_ _≤_ Q _m−_ 1 (Proposition 14.4)
reduces to the bound Q( _p_ ) _≤_ _m_ _[−][A][ι]_ Q _m−_ 1 at every boundary point _p_ for _m_, which is white or black
as _j_ ( _p_ ) _<_ _J_ . We prove it in three cases, with the Case-2 split s _ι_ of Table 1: _Case_ _1_, _p_ is white;
_Case_ _2_, _p_ is black with gap( _p_ ) _≤_ s _ιm_ ; and _Case_ _3_, _p_ is black with gap( _p_ ) _>_ s _ιm_ . Case 1 needs

one hold (Section 14); Cases 2 and 3 follow the hold walk through the trace of Section 12, and are
completed in Sections 14 and 13.


12. The trace


This section proves the explicit form of [9, Lemma 7.9] used in Case 3 (Section 13): from any
starting point, the average of the discounted reward _e_ _[−][z]_ [ Rw] at the ( _k_ + 1)st trace time is at most
( [77] [(Lemma 12.16).] [It rests on the bound] [77]

100 [)] _[k]_ 100 [for one step of the entry kernel (Proposition 12.15).]
At most gaps this bound comes from the reward collected at the first raw crossing of the top edge
of a triangle, whose angle is an odd dyadic fraction (Lemma 9.14); at six gaps it comes from finite
trees of raw prefixes. The same crossing bounds give the bound 1 _−_ _d_ pass for one passage at every
gap, used in Case 2 (Lemma 14.3). The discount rate of the trace is the cancellation _z_ at a white
point (Lemma 11.2). All sums below have nonnegative terms and values in [0 _, ∞_ ] unless stated
otherwise, and are rearranged freely.


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 41


12.1. **Paths** **and** **rewards.** A path follows the hold walk for a fixed number of holds. Its reward
adds the paid raw rewards _Rc_ of Definition 11.6, which can be positive at black as well as white
points; each white closing point contributes at least 1.


**Definition** **12.1** (Paths and rewards) **.** For a list **b** = ( _b_ [1] _, . . ., b_ _[L]_ ) _∈_ B _[L]_, _L_ _∈_ N, write _|_ **b** _|_ = _L_,
**b** [ _i,i′_ ] = ( _b_ _[i]_ _, . . ., b_ _[i][′]_ ), and **ww** _[′]_ for the concatenation of lists. The _path_ of **b** from _o_ ¯ _∈P_ is y _u_ (¯ _o,_ **b** ) =

_o_ ¯ + ptmin( _u,L_ )( **b** ), _u ∈_ N. The _reward_ of a hold _b_ = ( **c** 1 _, . . .,_ **c** _|b|_ ) at a point _x_ is



rw( _x, b_ ) =



_|b|_



_i_ =1



_R_ **c** _i_




- _x_ + ( _i,_ **c** 1 + _· · ·_ + **c** _i_ )� _,_



and the _accumulated_ _reward_ is Rw(¯ _o,_ **b** ; _u_ ) = [�] _i_ [min(] =1 _[u,L]_ [)] rw(y _i−_ 1(¯ _o,_ **b** ) _, b_ _[i]_ ). The _raw_ _word_ of **b** is the

concatenation of its holds, of length _M_ = _j_ (pt _L_ ( **b** )); _σi_ ( **b** ), 0 _≤_ _i ≤_ _M_, denotes the sum of its first
_i_ raw letters.


The raw letters of a hold other than its closing letter lie outside _{_ 4 _,_ 5 _}_, so Definitions 11.8 and 11.9
give

w( _x_ + pt( _b_ )) I( _x_ ; _b_ ) = _e_ _[−][z]_ [ rw(] _[x,b]_ [)] _._ (12.1)


**Lemma** **12.2** (Elementary properties) **.** _Let_ _o_ ¯ _∈P,_ **w** _∈_ B _[L]_ [1] _,_ **w** _[′]_ _∈_ B _[L]_ [2] _and_ **b** _∈_ B _[L]_ _._

(1) _For_ Ψ _≥_ 0 _on_ B _[L]_ [1] _×_ B _[L]_ [2] _,_




 

**b** _∈_ B _[L]_ [1+] _[L]_ [2]



q( **w** )q( **w** _[′]_ )Ψ( **w** _,_ **w** _[′]_ ) _._



q( **b** )Ψ( **b** [1 _,L_ 1] _,_ **b** [ _L_ 1+1 _,L_ 1+ _L_ 2]) =






**w** _,_ **w** _[′]_



(2) y _u_ (¯ _o,_ **ww** _[′]_ ) = y _u_ (¯ _o,_ **w** ) _for_ _u_ _≤_ _L_ 1 _,_ y _L_ 1+ _u_ (¯ _o,_ **ww** _[′]_ ) = y _u_ (y _L_ 1(¯ _o,_ **w** ) _,_ **w** _[′]_ ) _and_ Rw(¯ _o,_ **ww** _[′]_ ; _L_ 1 +

_u_ ) = Rw(¯ _o,_ **w** ; _L_ 1) + Rw(y _L_ 1(¯ _o,_ **w** ) _,_ **w** _[′]_ ; _u_ ) _for_ _u ∈_ N _._
(3) _For_ _u ≤_ _u_ _[′]_ _,_ _with_ y _u_ = y _u_ (¯ _o,_ **b** ) _and_ _k_ = min( _u_ _[′]_ _, L_ ) _−_ min( _u, L_ ) _,_ _we_ _have_ _j_ (y _u′_ ) _−_ _j_ (y _u_ ) _≥_ _k,_



_and_ _l_ (y _u′_ ) _−_ _l_ (y _u_ ) _≥_ 4 _k_ _if_ q( **b** ) = 0 _._
(4) _For_ _L_ _[′]_ _∈_ N _,_ _the_ _masses_ _of_ _the_ _lists_ _in_ _a_ _prefix-disjoint_ _set_ _of_ _lists_ _of_ _length_ _at_ _most_ _L_ _[′]_ _sum_

_to_ _at_ _most_ 1 _._
(5) _For_ _u ≤_ _L,_ Rw(¯ _o,_ **b** ; _u_ ) _≥_ # _{_ 1 _≤_ _i ≤_ _u_ : y _i_ (¯ _o,_ **b** ) _white},_ _and_ _u �→_ Rw(¯ _o,_ **b** ; _u_ ) _is_ _nondecreas-_

_ing._
(6) _With_ **c** _the_ _raw_ _word_ _of_ **b** _and_ _M_ _its_ _length,_ Rw(¯ _o,_ **b** ; _L_ ) = [�] _i_ _[M]_ =1 _[R]_ **[c]** _i_ [(¯] _[o]_ [ + (] _[i, σ][i]_ [(] **[b]** [)))] _[.]_

_Proof._ (1) Concatenation is a bijection B _[L]_ [1] _×_ B _[L]_ [2] _→_ B _[L]_ [1][+] _[L]_ [2] and the mass is multiplicative. (2)
follows from pt _L_ 1+ _u_ ( **ww** _[′]_ ) = pt _L_ 1( **w** ) + pt _u_ ( **w** _[′]_ ). (3) Every hold point ( _j, l_ ) has _j_ _≥_ 1, and _l_ _≥_ 4
if the hold has positive mass (Lemma 10.4(3)). (4) Extend every list **w** of the set by all lists of
length _L_ _[′]_ _−|_ **w** _|_ ; by (1) the extensions of **w** carry mass q( **w** ), and the extensions of distinct lists are
disjoint subsets of B _[L][′]_, which has mass 1 (Lemma 10.4(5)). (5) Rewards are nonnegative, and the
closing letter of the _i_ th hold sits at y _i_ and has reward at least 1 there if y _i_ is white (Definition 11.6).
(6) The _i_ th raw letter of the _k_ th hold has index _q_ = _j_ (pt _k−_ 1( **b** )) + _i_ in the raw word, and the point

attached to it in Definition 12.1 is _o_ ¯ + ( _q, σq_ ( **b** )). 

12.2. **Gaps** **and** **the** **trace** **times.** The trace times mark the successive entries of a path into
triangles. Each new entry lies above the top edge of the triangle entered before, so between two
entries the path makes a full passage over that edge. A black point _p_ lies in ∆( _p_ ) and _l_ ∆( _p_ ) = _l∗_ ( _p_ )
(Lemma 9.12 and Definition 9.9), so its gap gap( _p_ ) = _l∗_ ( _p_ ) _−_ _l_ ( _p_ ) _≥_ 0 (Definition 9.8) is the distance

from _p_ up to the top edge of ∆( _p_ ).

Call the path y _u_ = y _u_ (¯ _o,_ **b** ) of **b** _∈_ B _[L]_ _complete_ if _j_ (¯ _o_ )+ _L > J_ . If y _u_ is black on a complete path,
then _u < L_ and _j_ (¯ _o_ ) + _u ≤_ _J_, since otherwise _j_ (y _u_ ) _≥_ _j_ (¯ _o_ ) + min( _u, L_ ) _> J_ by Lemma 12.2(3). A
time _u_ is a _hit_ if y _u_ is black.


42 KENNY LAU


**Definition** **12.3** (Trace times) **.** The _trace_ _times_ _u_ 1 _<_ _u_ 2 _<_ _· · ·_ of a complete path are defined
as follows: _u_ 1 is the least hit, if there is one; once _ui_ is defined, _ui_ +1 is the least hit _u_ _>_ _ui_ with
_l_ (y _u_ ) _> l∗_ (y _ui_ ), if there is one. Since hits are less than _L_, the sequence is finite.


For _p_ _∈P_ and a list **w** write _p_ **w** = y _|_ **w** _|_ ( _p,_ **w** ), and _pb_ = _p_ + pt( _b_ ) for a hold _b_ . For _o_ ¯ _∈P_ let
_U_ (¯ _o_ ), the _bridge_ _lists_, be the set of lists **w** of positive mass such that _o_ ¯ **w** is black and y _u_ (¯ _o,_ **w** ) is not
black for _u < |_ **w** _|_ . For a black _v_ let _E_ ( _v_ ), the _entry_ _lists_, be the set of nonempty lists **w** of positive
mass such that _v_ **w** is black with _l_ ( _v_ **w** ) _>_ _l∗_ ( _v_ ), and no y _u_ ( _v,_ **w** ) with 1 _≤_ _u_ _<_ _|_ **w** _|_ has these two
properties. Both sets are prefix-disjoint, and their lists **w** satisfy _j_ (¯ _o_ ) + _|_ **w** _| ≤_ _j_ (¯ _o_ **w** ) _≤_ _J_ . The path
of a list agrees with the path of each of its prefixes up to the prefix’s length. So, for the complete
path of a list **b** _∈_ B _[L]_ of positive mass from _o_ ¯, _u_ 1 exists and equals _u_ ˜ if and only if _u_ ˜ _≤_ _L_ and
**b** [1 _,u_ ˜] _∈U_ (¯ _o_ ); and if _o_ ¯ = _v_ is black, then _u_ 1 = 0, and _u_ 2 exists and equals _u_ ˜ if and only if 1 _≤_ _u_ ˜ _≤_ _L_
and **b** [1 _,u_ ˜] _∈E_ ( _v_ ).


**Lemma** **12.4** (Restart at a trace time) **.** _Let_ y _u_ = y _u_ (¯ _o,_ **b** ) _be_ _the_ _complete_ _path_ _of_ **b** _∈_ B _[L]_ _from_ _o_ ¯ _._
_Suppose_ _ui_ = _u_ ˜ _exists,_ _and_ _let_ y _u_ _[′]_ [=][ y] _[u]_ [(][y] _[u]_ [˜] _[,]_ **[ b]** [˜ _u_ +1 _,L_ ] [)] _[.]_ _[Then]_ _[j]_ [(][y] _[u]_ [˜][) + (] _[L][ −]_ _[u]_ [˜][)] _[ > J][,]_ _[and]_ _[for]_ _[every]_ _[k]_ _[≥]_ [1] _[,]_



_Suppose_ _ui_ = _u_ ˜ _exists,_ _and_ _let_ y _u_ [=][ y] _[u]_ [(][y] _[u]_ [˜] _[,]_ **[ b]** [˜ _u_ +1 _,L_ ] [)] _[.]_ _[Then]_ _[j]_ [(][y] _[u]_ [˜][) + (] _[L][ −]_ _[u]_ [˜][)] _[ > J][,]_ _[and]_ _[for]_ _[every]_ _[k]_ _[≥]_ [1] _[,]_

_ui−_ 1+ _k_ _exists_ _if_ _and_ _only_ _if_ _the_ _kth_ _trace_ _time_ _u_ _[′]_ _k_ _[of]_ [y] _[′]_ _[does,]_ _[and]_ _[then]_ _[u][i][−]_ [1+] _[k]_ [=] _[u]_ [˜][ +] _[ u][′]_ _k_ _[.]_

_Proof._ By Lemma 12.2(3),(2), _j_ (y _u_ ˜) _≥_ _j_ (¯ _o_ ) + _u_ ˜ and y _u_ _[′]_ [=] [y] _[u]_ [˜][+] _[u]_ [.] [Since] [y] 0 _[′]_ [=] [y] _[u]_ [˜] [is] [black,] _[u][′]_ 1 [=] [0,]

matching _ui_ = _u_ ˜, and both sequences are continued by the same rule applied to the same points. 



_[′]_ _k_ _[of]_ [y] _[′]_ _[does,]_ _[and]_ _[then]_ _[u][i][−]_ [1+] _[k]_ [=] _[u]_ [˜][ +] _[ u][′]_



_k_ _[.]_



_Proof._ By Lemma 12.2(3),(2), _j_ (y _u_ ˜) _≥_ _j_ (¯ _o_ ) + _u_ ˜ and y _[′]_



_u_ _[′]_ [=] [y] _[u]_ [˜][+] _[u]_ [.] [Since] [y] _[′]_



12.3. **One** **passage.** Between two trace times the path climbs from a black point _v_ above its
column top. For _ω_ _∈_ N let Π _ω_ be the set of nonempty lists **f** of positive mass with _l_ (pt _i_ ( **f** )) _≤_ _ω_ for
_i_ _<_ _|_ **f** _|_ and _l_ (pt _|_ **f** _|_ ( **f** )) _>_ _ω_, that is, the lists whose hold points form a first-passage list over height
_ω_ (Definition 10.5). Grouping lists by their hold points and using (10.1) gives, for Ψ _≥_ 0,






**f** _∈_ Π _ω_



q( **f** ) Ψ(pt _|_ **f** _|_ ( **f** )) =






_x∈P_



F _ω_ ( _x_ )Ψ( _x_ ) _._ (12.2)



In particular [�] **f** _∈_ Π _ω_ [q][(] **[f]** [) = 1.] [The reward of a passage is bounded below at the place where its raw]

word first exceeds _ω_ .


**Lemma** **12.5** (First raw crossings) **.** _Let_ _ω_ _∈_ N _._ _For_ _integers_ _c_ _≥_ 2 _,_ 1 _≤_ _o_ _≤_ _c_ _and_ _r_ _≥_ 1
_let_ _Xω_ ( _c, o, r_ ) _be_ _the_ _set_ _of_ **f** _∈_ Π _ω_ _whose_ _raw_ _word_ _has_ _length_ _at_ _least_ _r,_ _rth_ _raw_ _letter_ _c,_ _and_

_σr_ ( **f** ) = _ω_ + _o._

(1) _The_ _sets_ _Xω_ ( _c, o, r_ ) _partition_ Π _ω;_ _for_ **f** _∈Xω_ ( _c, o, r_ ) _,_ _r_ _is_ _the_ _least_ _index_ _with_ _σr_ ( **f** ) _> ω,_ _and_

_the_ _position_ _r_ _lies_ _in_ _the_ _last_ _hold_ _of_ **f** _._
(2) _For_ Ψ _≥_ 0 _on_ _finite_ _words,_




 

**f** _∈Xω_ ( _c,o,r_ )






**s**



q( **f** )Ψ( **c** ( **f** )) = q( _c_ )






**a**



q( **a** )q( **s** )Ψ( **a** _c_ **s** ) _,_



_where_ **c** ( **f** ) _is the raw word,_ **a** _runs over the words of r_ _−_ 1 _raw letters with sum ω_ + _o−c,_ _and_

**s** _is_ _empty_ _if_ _c_ _∈{_ 4 _,_ 5 _}_ _and_ _runs_ _over_ _the_ _hold_ _words_ _if_ _c_ _∈{/_ 4 _,_ 5 _}._ _In_ _particular_ _the_ _mass_
_of_ _Xω_ ( _c, o, r_ ) _is_ q( _c_ )R( _r −_ 1 _, ω_ + _o −_ _c_ ) _,_ _and_ _if_ _c_ _∈{/_ 4 _,_ 5 _}_ _and_ _H_ _∈_ N _,_ _the_ _lists_ _of_ _Xω_ ( _c, o, r_ )
_whose_ _raw_ _word_ _has_ _length_ _greater_ _than_ _r_ + _H_ _have_ _mass_ q( _c_ )R( _r −_ 1 _, ω_ + _o −_ _c_ )( [11]

16 [)] _[H]_ _[.]_
(3) _For_ _v_ _∈P_ _and_ **f** _∈Xω_ ( _c, o, r_ ) _,_ Rw( _v,_ **f** ; _|_ **f** _|_ ) _≥_ _Rc_ ( _v_ + ( _r, ω_ + _o_ )) _._


_Proof._ Raw letters of lists of positive mass are at least 2, so _i �→_ _σi_ ( **f** ) increases strictly, from 0 to
_l_ (pt _|_ **f** _|_ ( **f** )) _>_ _ω_ . If **f** _∈Xω_ ( _c, o, r_ ), then _σr−_ 1( **f** ) = _ω_ + _o −_ _c_ _≤_ _ω_ _<_ _σr_ ( **f** ), so _r_ is the least index
with _σr_ _> ω_ ; conversely that index _r_, its letter _c_ and _o_ = _σr −_ _ω_ _∈_ [1 _, c_ ] define a class containing **f** .
Every hold but the last ends at height at most _ω_, and the hold containing position _r_ ends above _ω_,
so it is the last one. This proves (1). For (2), a word of raw letters whose last letter is closing is the
raw word of exactly one list of positive mass (cut after each closing letter), with mass the product
of the letter masses. By (1), the raw words of _Xω_ ( _c, o, r_ ) are exactly the words **a** _c_ **s** described: if


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 43


_c_ is closing the word ends at _r_, and otherwise the letters after _r_ up to the next closing letter form
a hold word. Summing over **a** gives R( _r −_ 1 _, ω_ + _o −_ _c_ ) (Definition 10.1), and the hold words have
total mass 1 and those with more than _H_ raw letters, i.e. at least _H_ nonclosing ones, have mass

- _N_ _≥H_ [(] 16 [11] [)] _[N]_ 16 [5] [= (] 16 [11] [)] _[H]_ [.] [(3)] [follows] [from] [Lemma] [12.2(6),] [since] [rewards] [are] [nonnegative.] 

The angle at a crossing point within the exit width _fω_ = _⌊_ (5 _ω_ + 16) _/_ 16 _⌋_ is an odd dyadic fraction,
perturbed by at most 9 _[r]_ _ε_ 2 _[−][ω]_ (Lemma 9.14), and the raw-letter factor there is bounded by disjoint
packets of the sum (11.1), as in the proof of Lemma 11.5. For a raw letter _c_ _≥_ 3 write the factor
as Φ _c−_ 1, so that _φc_ ( _p_ ) = Φ _c−_ 1( _ϑ_ ( _p_ )), and put




[cap] _c_ ( _θ_ ) = max _{_ Φ _c−_ 1( _θ_ ) _,_ 2 _[−]_ [16] _}_ (3 _≤_ _c ≤_ 16) _,_ Φ [cap] _c_



Φ [cap]



_c_ = 1 otherwise _._



By Definition 11.6, _e_ _[−][zR][c]_ [(] _[p]_ [)] _≤_ Φ [cap]




[cap] _c_ ( _ϑ_ ( _p_ )) for every _p_ with _j_ ( _p_ ) _≤_ _J_ . The function Φ [cap] _c_



By Definition 11.6, _e_ _[c]_ _≤_ Φ _c_ ( _ϑ_ ( _p_ )) for every _p_ with _j_ ( _p_ ) _≤_ _J_ . The function Φ _c_ is even and

has period 1, as the frequencies 2 _[a]_ _−_ 1 are integers.


**Definition** **12.6** (Packet gains) **.** An _envelope_ _table_ is a finite set _T_ of pairs ( _s, t_ ) of integers _s ≥_ 1,
_t ≥_ 2 with numbers _Vs,t_ _∈_ [0 _,_ 1]. For 3 _≤_ _c ≤_ 16 and 1 _≤_ _o ≤_ _c_, a _packet_ _family_ for ( _c, o_ ) is a set of
pairs ( _i, t_ ) with _i ≥_ 0, _i_ + _t ≤_ _c_ _−_ 1 and ( _o_ _−_ _i, t_ ) _∈_ _T_, whose index sets _{i, . . ., i_ + _t_ _−_ 1 _}_ are pairwise
disjoint, and



_ac,o_ [ _V_ ] = max






( _i,t_ )



_t_ (1 _−_ _Vo−i,t_ )



over the packet families (computed by the downward recursion _F_ ( _c −_ 1) = 0, _F_ ( _i_ ) = max( _{F_ ( _i_ +
1) _} ∪{t_ (1 _−_ _Vo−i,t_ ) + _F_ ( _i_ + _t_ ) _}_ ), _ac,o_ [ _V_ ] = _F_ (0)). The _packet_ _gains_ are _δc,o_ = _ac,o_ [ _U_ ] _/_ ( _c −_ 1), with
the table _U_ of Lemma 11.5.


**Lemma** **12.7** (Packet families) **.** _Let_ _V_ _be_ _an_ _envelope_ _table_ _with_ Φ _t_ (( _m_ + _β_ ) _/_ 2 _[s]_ ) _≤_ _Vs,t_ _for_ _every_
( _s, t_ ) _in_ _it,_ _every_ _odd_ _m_ _and_ _every_ _real_ _|β|_ _≤_ _β_ [¯] _._ _Let_ 3 _≤_ _c_ _≤_ 16 _,_ 1 _≤_ _o_ _≤_ _c,_ _m_ _odd,_ _|β|_ _≤_ _β_ [¯] _and_



_θ_ _≡_ ( _m_ + _β_ ) _/_ 2 _[o]_ (mod 1) _._ _Then_ Φ _c−_ 1( _θ_ ) _≤_ 1 _−_ _ac,o_ [ _V_ ] _/_ ( _c −_ 1) _._ _Moreover_ 0 _≤_ _δc,o_ _≤_ [1]



_θ_ _≡_ ( _m_ + _β_ ) _/_ 2 (mod 1) _._ _Then_ Φ _c−_ 1( _θ_ ) _≤_ 1 _−_ _ac,o_ [ _V_ ] _/_ ( _c −_ 1) _._ _Moreover_ 0 _≤_ _δc,o_ _≤_ 2 _[;]_ _[in]_ _[particular]_

_δ_ 3 _,_ 1 = [1] 2 _[and]_ _[δ]_ [4] _[,]_ [1] [=] 100 [41] _[.]_

_Proof._ Apply Lemma 11.3 to an optimal packet family, with Φ _t_ (2 _[i]_ _θ_ ) _≤_ _Vo−i,t_ as 2 _[i]_ _θ_ _≡_ ( _m_ + _β_ ) _/_ 2 _[o][−][i]_ .
The entries of _U_ lie in [ [1] 2 _[,]_ [ 1],] [so] [each] [packet] [contributes] [at] [most] _[t/]_ [2] [and] _[δ][c,o]_ _[≤]_ [1] 2 [;] [the] [two] [values]

are exact evaluations. 



[1] 2 _[and]_ _[δ]_ [4] _[,]_ [1] [=] 100 [41] _[.]_



_Proof._ Apply Lemma 11.3 to an optimal packet family, with Φ _t_ (2 _[i]_ _θ_ ) _≤_ _Vo−i,t_ as 2 _[i]_ _θ_ _≡_ ( _m_ + _β_ ) _/_ 2 _[o][−][i]_ .
The entries of _U_ lie in [ [1] _[,]_ [ 1],] [so] [each] [packet] [contributes] [at] [most] _[t/]_ [2] [and] _[δ][c,o]_ _[≤]_ [1] [;] [the] [two] [values]



**Lemma** **12.8** (Reward at an exit point) **.** _Let_ _v_ _be_ _black,_ _ω_ = gap( _v_ ) _,_ 1 _≤_ _r_ _≤_ _fω,_ 3 _≤_ _c_ _≤_ 16
_and_ 1 _≤_ _o_ _≤_ _c,_ _and_ _put_ _y_ = _v_ + ( _r, ω_ + _o_ ) _._ _Then_ _j_ ( _y_ ) _≤_ _J,_ _ϑ_ ( _y_ ) _≡_ ( _m_ + _β_ ) _/_ 2 _[o]_ _with_ _m_ _odd_ _and_



_|β| ≤_ 9 _[r]_ _ε_ 2 _[−][ω]_ _<_ [1]




_[and]_
3 _[,]_
_e_ _[−][zR][c]_ [(] _[y]_ [)] _≤_ Φ [cap]



_c_ ( _ϑ_ ( _y_ )) _≤_ 1 _−_ _δc,o._



_Proof._ Here _y_ = ( _j_ ( _v_ ) + _r, l_ ∆( _v_ ) + _o_ ), and Lemma 9.14(a),(b) give _j_ ( _y_ ) _≤_ _J_ and the localization.
Lemma 12.7 with _V_ = _U_ and _β_ [¯] = [1] [11.5),] [and] [2] _[−]_ [16] _[<]_ [1] [finish] [the] [proof.] 
3 [(Lemma] 2 _[≤]_ [1] _[ −]_ _[δ][c,o]_ [,]


At a few gaps we need sharper bounds for single factors, obtained on finitely many cells.


**Lemma** **12.9** (Capped factors on cells) **.**



(1) _With_ _aj_ = 2 _[j]_ _−_ 1 _and_ _ℓc_ = 7( _c_ 44 _−_ 1) - _cj−_ =02 _[|][a][j]_ _[−]_ _[a][⌊]_ [(] _[c][−]_ [2)] _[/]_ [2] _[⌋][|]_ _[for]_ [3] _[≤]_ _[c]_ _[≤]_ [16] _[(][ℓ][c]_ [=] [0] _[otherwise),]_
_|_ Φ [cap] ( _θ_ ) _−_ Φ [cap] ( _θ_ _[′]_ ) _| ≤_ _ℓc|θ −_ _θ_ _[′]_ _|._



_|_ Φ [cap] _c_ ( _θ_ ) _−_ Φ [cap] _c_ ( _θ_ _[′]_ ) _| ≤_ _ℓc|θ −_ _θ_ _[′]_ _|._

(2) _For_ _rational_ _θ_ _let_ _U_ _c_ ( _θ_ ) _be_ _the_ _least_ _k/_ 10 [8] _,_ _k_ _∈_ N _,_ _with_ ( _k/_ 10 [8] ) [2] _≥_ ( _c_ _−_ 1) _[−]_ [2][�] _c_ _−_ 1 +




[cap] _c_ ( _θ_ ) _−_ Φ [cap] _c_



2 [�] _i<j<c−_ 1 [cos][+][((] _[a][j][ −]_ _[a][i]_ [)] _[θ]_ [)] - _,_ _clipped_ _to_ [ 152610 [8] _[,]_ [ 1]] _[,]_ _[where]_ [cos][+][(] _[x]_ [)] _[is]_ [1] _[if]_ _[x][ ∈]_ [Z] _[and]_ _[otherwise]_

_the_ _degree-_ 24 _Taylor_ _polynomial_ _of_ cos _at_ 2 _π_ 0 _τ_ _,_ _τ_ _∈_ [ _−_ [1] _[,]_ [1] [)] _[the]_ _[reduction]_ _[of]_ _[x]_ _[modulo]_ [1]



2 [�] _i<j<c−_ 1 [cos][+][((] _[a][j][ −]_ _[a][i]_ [)] _[θ]_ [)]



_the_ _degree-_ 24 _Taylor_ _polynomial_ _of_ cos _at_ 2 _π_ 0 _τ_ _,_ _τ_ _∈_ [ _−_ [1] 2 _[,]_ [1] 2 [)] _[the]_ _[reduction]_ _[of]_ _[x]_ _[modulo]_ [1]

_and_ _π_ 0 = 3141592653589793 _/_ 10 [15] _,_ _plus_ (22 _/_ 7) [26] _/_ 26! + 10 _[−]_ [15] _(possibly_ _rounded_ _up)._ _Then_
Φ [cap] ( _θ_ ) _≤_ _U_ _c_ ( _θ_ ) _._



Φ [cap] _c_ ( _θ_ ) _≤_ _U_ _c_ ( _θ_ ) _._

(3) Φ2(( _m_ + _β_ ) _/_ 2) _≤_ [11]




_[for]_ _[odd]_ _[m]_ _[and]_ _[real]_ _[β][.]_
7 _[|][β][|]_


44 KENNY LAU



(4) _For_ _every_ _odd_ _m_ _and_ _real_ _|β| ≤_ _β_ [¯] _,_ Φ [cap]



_For_ _every_ _odd_ _m_ _and_ _real_ _|β| ≤_ _β_ [¯] _,_ Φ [cap] _c_ (( _m_ + _β_ ) _/_ 2 _[o]_ ) _< u_ _for_ _the_ _five_ _quadruples_ ( _c, o,_ _β, u_ [¯] ) _:_

(4 _,_ 1 _,_ [1] _[,]_ [9] [)] _[,]_ [(5] _[,]_ [ 2] _[,]_ [1] _[,]_ [23] [)] _[,]_ [(6] _[,]_ [ 3] _[,]_ [1] _[,]_ [14] [)] _[,]_ [(7] _[,]_ [ 4] _[,]_ [1] _[,]_ [4] [)] _[,]_ [(4] _[,]_ [ 1] _[,]_ [1] _[,]_ [21] [)] _[.]_




[1] [9] [(5] _[,]_ [ 2] _[,]_ [1] [23] [(6] _[,]_ [ 3] _[,]_ [1] [14] [(7] _[,]_ [ 4] _[,]_ [1] [4] [(4] _[,]_ [ 1] _[,]_ [1] [21]

24 _[,]_ 25 [)] _[,]_ 24 _[,]_ 50 [)] _[,]_ 24 _[,]_ 25 [)] _[,]_ 24 _[,]_ 5 [)] _[,]_ 12 _[,]_ 50 [)] _[.]_



_Proof._ (1) Multiplying the sum by _e_ _[−]_ [2] _[π]_ [i] _[a][⌊]_ [(] _[c][−]_ [2)] _[/]_ [2] _[⌋][θ]_ does not change its modulus; the reverse triangle
inequality, _|e_ [i] _[x]_ _−_ _e_ [i] _[y]_ _|_ _≤|x −_ _y|_ and 2 _π_ _<_ [44] [the] [bound] [for] [Φ] _[c][−]_ [1][,] [and] [a] [maximum] [with] [a]

7 [give]
constant preserves it. (2) ( _c_ _−_ 1) [2] Φ _c−_ 1( _θ_ ) [2] = _c_ _−_ 1 + 2 [�] _i<j_ [cos(2] _[π]_ [(] _[a][j]_ _[−]_ _[a][i]_ [)] _[θ]_ [).] The standard



constant preserves it. (2) ( _c_ _−_ 1) [2] Φ _c−_ 1( _θ_ ) [2] = _c_ _−_ 1 + 2 [�] _i<j_ [cos(2] _[π]_ [(] _[a][j]_ _[−]_ _[a][i]_ [)] _[θ]_ [).] The standard

value _π_ = 3 _._ 14159265358979323 _. . ._ gives _π_ 0 _<_ _π_ _<_ _π_ 0 + 10 _[−]_ [15] _<_ [22] [;] [cosine] [is] [1-Lipschitz,] [and] [the]



value _π_ = 3 _._ 14159265358979323 _. . ._ gives _π_ 0 _<_ _π_ _<_ _π_ 0 + 10 _<_ 7 [;] [cosine] [is] [1-Lipschitz,] [and] [the]

Lagrange remainder of the Taylor polynomial is at most (22 _/_ 7) [26] _/_ 26!. Since 2 _[−]_ [16] _<_ [1526][8] [and Φ] _[ ≤]_ [1,]



Lagrange remainder of the Taylor polynomial is at most (22 _/_ 7) [26] _/_ 26!. Since 2 [16] _<_ 10 [8] [and Φ] _[ ≤]_ [1,]

the clipping is harmless. (3) Φ2( _θ_ ) = _|_ cos _πθ|_, and _|_ cos( _π_ ( _m_ + _β_ ) _/_ 2) _|_ = _|_ sin( _πβ/_ 2) _|_ _≤_ _[π]_ _[|][β][|]_ [.] [(4)]



the clipping is harmless. (3) Φ2( _θ_ ) = _|_ cos _πθ|_, and _|_ cos( _π_ ( _m_ + _β_ ) _/_ 2) _|_ = _|_ sin( _πβ/_ 2) _|_ _≤_ 2 _[|][β][|]_ [.] [(4)]

By periodicity it suffices to take 1 _≤_ _m_ _<_ 2 _[o]_ odd. Cut [ _−β,_ [¯] _β_ [¯] ] into 64 equal closed intervals; on
each, (1) and (2) at the midpoint bound the factor by _U_ _c_ (midpoint)+ _ℓc_ 2 _[−][o]_ [ ¯] _β/_ 64. Exact evaluation
at the 1024 cells gives the maxima 73783307 [2527137353] [222172771] 8752089581 51834043 [in] [the]
210000000 [,] 5600000000 [,] 400000000 [,] 14400000000 [and] 131250000 [,]
order listed, each below _u_ . 

At gaps 12 and 19 every crossing index is so small that the perturbation is below 1 1
12 [and] 24 [,]
and at every gap the raw letter 3 crossing with overshoot 1 is nearly a zero of Φ2. This sharpens
the packet coefficients as follows. For _ω_ _∈_ N put _ςω_ = min _{_ 1 _,_ max _{_ 2 _[−]_ [16] _,_ [11] _[ε]_ [9] _[f][ω]_ [2] _[−][ω][}}]_ [,] [let] _[δ]_ _ω,_ [rep] 3 _,_ 1 [=]



the packet coefficients as follows. For _ω_ _∈_ N put _ςω_ = min _{_ 1 _,_ max _{_ 2 _[−]_ [16] _,_ [11] 7 _[ε]_ [9] _[f][ω]_ [2] _[−][ω][}}]_ [,] [let] _[δ]_ _ω,_ [rep] 3 _,_ 1 [=]

max _{_ [1] _[,]_ [ 1] _[ −]_ _[ς][ω][}]_ [,] _[δ]_ [rep] [=] [29] [,] _[δ]_ [rep] [=] [16] [,] [and] _[δ]_ [rep] [=] _[ δ][c,o]_ [otherwise,] [and] [define] [the] _[crossing]_ _[gain]_




[1] 2 _[,]_ [ 1] _[ −]_ _[ς][ω][}]_ [,] _[δ]_ 12 [rep] _,_ 4 _,_ 1 [=] [29] 50 [,] _[δ]_ 19 [rep] _,_ 4 _,_ 1 [=] [16] 25 [,] [and] _[δ]_ _ω,c,o_ [rep] [=] _[ δ][c,o]_ [otherwise,] [and] [define] [the] _[crossing]_ _[gain]_



_fω_

- R( _r −_ 1 _, ω_ + _o −_ _c_ ) _._ (12.3)


_r_ =1



D( _ω_ ) =



16



_c_ =3



q( _c_ )



_c_



_o_ =1



_δω,c,o_ [rep]



**Lemma** **12.10** (Reward over one passage) **.** _Let_ _v_ _be_ _black_ _and_ _ω_ = gap( _v_ ) _,_ _and_ _put_ _S_ ( _v_ ) =

- **f** _∈_ Π _ω_ [q][(] **[f]** [)] _[e][−][z]_ [ Rw(] _[v,]_ **[f]** [;] _[|]_ **[f]** _[|]_ [)] _[.]_ _[Then]_ _[S]_ [(] _[v]_ [)] _[ ≤]_ [1] _[ −]_ [D][(] _[ω]_ [)] _[;]_ _[if]_ _[ω]_ [= 3] _[,]_ _[then]_ _[S]_ [(] _[v]_ [)] _[ ≤]_ [1] _[ −]_ 160 [37] _[;]_ _[and]_ _[for]_ _[every]_ _[ω][,]_

_S_ ( _v_ ) _≤_ 1 _−_ _d_ pass _,_ _d_ pass = [3661359] _._

10 [8]



_Proof._ For a set _I_ of triples ( _c, o, r_ ) and numbers _uc,o,r_ _∈_ [0 _,_ 1] bounding _e_ _[−][z]_ [ Rw] on _Xω_ ( _c, o, r_ ),
Lemma 12.5(1),(2) give _S_ ( _v_ ) _≤_ 1 _−_ [�] [(1] _[ −]_ _[u][c,o,r]_ [)][q][(] _[c]_ [)][R][(] _[r][ −]_ [1] _[, ω]_ [ +] _[ o][ −]_ _[c]_ [),] [as] [the] [classes] [are] [disjoint]



Lemma 12.5(1),(2) give _S_ ( _v_ ) _≤_ 1 _−_ [�] _I_ [(1] _[ −]_ _[u][c,o,r]_ [)][q][(] _[c]_ [)][R][(] _[r][ −]_ [1] _[, ω]_ [ +] _[ o][ −]_ _[c]_ [),] [as] [the] [classes] [are] [disjoint]

and _e_ _[−][z]_ [ Rw] _≤_ 1. Take the triples with 3 _≤_ _c_ _≤_ 16, 1 _≤_ _o_ _≤_ _c_, 1 _≤_ _r_ _≤_ _fω_ and _uc,o,r_ = 1 _−_ _δω,c,o_ [rep] [.]



and _e_ _≤_ 1. Take the triples with 3 _≤_ _c_ _≤_ 16, 1 _≤_ _o_ _≤_ _c_, 1 _≤_ _r_ _≤_ _fω_ and _uc,o,r_ = 1 _−_ _δω,c,o_ [.]

By Lemma 12.5(3) and Lemma 12.8, _e_ _[−][z]_ [ Rw] _≤_ Φ [cap] ( _ϑ_ ( _y_ )) _≤_ 1 _−_ _δc,o_ at _y_ = _v_ + ( _r, ω_ + _o_ ). For



By Lemma 12.5(3) and Lemma 12.8, _e_ _[z]_ [ Rw] _≤_ Φ [cap] _c_ ( _ϑ_ ( _y_ )) _≤_ 1 _−_ _δc,o_ at _y_ = _v_ + ( _r, ω_ + _o_ ). For

( _c, o_ ) = (3 _,_ 1), Lemma 12.9(3) also gives Φ [cap] ( _ϑ_ ( _y_ )) _≤_ _ςω_ . For ( _c, o_ ) = (4 _,_ 1) and _ω_ = 12 _,_ 19, _f_ 12 = 4,



( _c, o_ ) = (3 _,_ 1), Lemma 12.9(3) also gives Φ3 ( _ϑ_ ( _y_ )) _≤_ _ςω_ . For ( _c, o_ ) = (4 _,_ 1) and _ω_ = 12 _,_ 19, _f_ 12 = 4,

_f_ 19 = 6, and 9 [4] _ε_ 2 _[−]_ [12] _<_ 121 [,] [9][6] _[ε]_ [2] _[−]_ [19] _[<]_ 241 [,] [so] [Lemma] [12.9(4)] [gives] [the] [factors] [21] 50 [and] 259 [.] [This]
proves _S_ ( _v_ ) _≤_ 1 _−_ D( _ω_ ). At _ω_ = 3 take instead the four triples ( _c, c −_ 3 _,_ 1), 4 _≤_ _c ≤_ 7: here _f_ 3 = 1,
_|β| ≤_ 9 _ε/_ 8 _<_ [1] [,][ R][(0] _[,]_ [ 0) = 1, and Lemma 12.9(4) gives] _[ S]_ [(] _[v]_ [)] _[ ≤]_ [1] _[−]_ [(] [3] _[·]_ [16] [+] [1] _[·]_ [27] [+] [5] _[·]_ [11] [+] [3] _[·]_ [1] [) =]



_|β| ≤_ 9 _ε/_ 8 _<_ [1] [3] [16] [1] [27] [5] [11] [3] [1]

24 [,][ R][(0] _[,]_ [ 0) = 1, and Lemma 12.9(4) gives] _[ S]_ [(] _[v]_ [)] _[ ≤]_ [1] _[−]_ [(] 16 _[·]_ 25 [+] 8 _[·]_ 50 [+] 64 _[·]_ 25 [+] 64 _[·]_ 5 [) =]
1 _−_ [37]
160 [.]
For the last bound we show D( _ω_ ) _≥_ _d_ pass for _ω_ = 3, the case _ω_ = 3 being 16037 _[>]_ _[d]_ [pass][.] [Each]
D( _ω_ ) is an explicit rational, as R( _k, l_ ) = - _l−_ 1 �2 _−l_ for _k, l_ _≥_ 1 (Lemma 10.2). Exact evaluation



D( _ω_ ) is an explicit rational, as R( _k, l_ ) = - _l−_ 1 �2 _−l_ for _k, l_ _≥_ 1 (Lemma 10.2). Exact evaluation

2 _k−_ 1
gives D(0) = 59987721 [D][(1)] [=] 832326661 [D][(6)] [=] 108692439667 [D][(9)] [=] 911532121133
1638400000 _[≥]_ _[d]_ [pass][,] 6553600000 [,] 524288000000 [,] 4194304000000 [,]
D(13) = 7713203895523 [D][(16)] [=] [195010696398427] [and,] [over] [the] [other] [505] [integers] [2] _[≤]_ _[ω]_ _[≤]_ [511,] [the]
33554432000000 [,] 858993459200000 [,]
minimum D(15) = [61817834604121] [.] [For] _[ ω]_ _[≥]_ [512:] [first, for 2] _[ ≤]_ _[l][ ≤]_ _[ω]_ [,] _[f][ω]_ [R][(] _[r][−]_ [1] _[, l]_ [)] _[ ≥]_ [1] _[−]_ [25] _[≥]_ [231] [.]



268435456000000 [61817834604121] [.] [For] _[ ω]_ _[≥]_ [512:] [first, for 2] _[ ≤]_ _[l][ ≤]_ _[ω]_ [,][ �] _[f]_ _r_ =1 _[ω]_ [R][(] _[r][−]_ [1] _[, l]_ [)] _[ ≥]_ [1] 4



minimum D(15) = 268435456000000 [61817834604121] [.] [For] _[ ω]_ _[≥]_ [512:] [first, for 2] _[ ≤]_ _[l][ ≤]_ _[ω]_ [,][ �] _[f]_ _r_ =1 _[ω]_ [R][(] _[r][−]_ [1] _[, l]_ [)] _[ ≥]_ [1] 4 _[−]_ 2 [25] _ω_ _[≥]_ 1024 [231] [.]

Indeed the full row sums to [1] [(Lemma] [10.2),] [and] [the] [omitted] [part] [is] [at] [most] [1] [P][(] _[X]_ _[≥]_ [2] _[f][ω]_ _[−]_ [1)]



Indeed the full row sums to [1] 4 [(Lemma] [10.2),] [and] [the] [omitted] [part] [is] [at] [most] [1] 2 [P][(] _[X]_ _[≥]_ [2] _[f][ω]_ _[−]_ [1)]

for _X_ binomial with parameters _l −_ 1 _,_ [1] [whose] [threshold] [exceeds] [the] [mean] [by] [at] [least] _[ω][−]_ [3] _≥_ _[ω]_

2 [,] 8 10 [,]

while Var _X_ _≤_ _[ω]_ [;] [apply] [Chebyshev’s] [inequality.] [Second,] [writing] _[ω]_ [= 16] _[k]_ [ +] _[ s]_ [,] [0] _[ ≤]_ _[s <]_ [ 16,] _[k]_ _[≥]_ [32,]




[1] [whose] [threshold] [exceeds] [the] [mean] [by] [at] [least] _[ω][−]_ [3] _≥_ _[ω]_

2 [,] 8



while Var _X_ _≤_ [apply] [Chebyshev’s] [inequality.] [Second,] [writing] _[ω]_ [= 16] _[k]_ [ +] _[ s]_ [,] [0] _[ ≤]_ _[s <]_ [ 16,] _[k]_ _[≥]_ [32,]

4 [;]
we have _fω_ = 5 _k_ + 1 + _⌊_ 5 _s/_ 16 _⌋_ and 9 _[⌊]_ [5] _[s/]_ [16] _[⌋]_ _≤_ 2 _[s]_, so 9 _[f][ω]_ 2 _[−][ω]_ _≤_ 9(9 [5] _/_ 2 [16] ) [32] and _ςω_ _<_ 501 [by] [exact]
comparison. Hence



D( _ω_ ) _≥_ [231]

1024



�� [16]


_c_ =3




- 49
50 _[−]_ 2 [1]



��
= [231]

1024




- 15036545331 [3]
16384000000 [+] 25




= [3927606451461]

16777216000000 _[,]_



q( _c_ )



_c_



_o_ =1



_δc,o_ + [1]

4



which exceeds _d_ pass. 

EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 45


**Lemma** **12.11** (Entry lists split) **.** _Let_ _v_ _be_ _black_ _and_ _ω_ = gap( _v_ ) _._ _The_ _map_ ( **f** _,_ **w** ) _�→_ **fw** _is_ _a_
_bijection_ _from_ _the_ _pairs_ _with_ **f** _∈_ Π _ω_ _and_ **w** _∈U_ ( _v_ **f** ) _onto_ _E_ ( _v_ ) _._


_Proof._ For a list **b**, _l_ (y _u_ ( _v,_ **b** )) _> l∗_ ( _v_ ) if and only if _l_ (pt _u_ ( **b** )) _> ω_ . Given **b** _∈E_ ( _v_ ), let _k_ be the least
index with _l_ (pt _k_ ( **b** )) _>_ _ω_ . Then **f** = **b** [1 _,k_ ] is the only prefix of **b** in Π _ω_, every y _u_ ( _v,_ **b** ) with _u_ _≥_ _k_
lies above _l∗_ ( _v_ ) (Lemma 12.2(3)), and the conditions defining _E_ ( _v_ ) say that **b** [ _k_ +1 _,|_ **b** _|_ ] _∈U_ (y _k_ ( _v,_ **b** )).
The same facts show that each **fw** lies in _E_ ( _v_ ). 

12.4. **The** **entry** **kernel.** For _p_ _∈P_ and a list **w** write q _[p]_ ( **w** ) = q( **w** ) _e_ _[−][z]_ [ Rw(] _[p,]_ **[w]** [;] _[|]_ **[w]** _[|]_ [)] . The _entry_
_kernel_ acts on nonnegative functions on black points by



KΨ( _v_ ) =




 

**w** _∈E_ ( _v_ )



q _[v]_ ( **w** ) Ψ( _v_ **w** );



it is positive and homogeneous. The _bridge_ _mass_ of _p_ _∈P_ is Br( _p_ ) = [�] **w** _∈U_ ( _p_ ) [q] _[p]_ [(] **[w]** [)] _[≤]_ [1,] [by]

Lemma 12.2(4). By Lemma 12.11 and Lemma 12.2(1),(2),



K **1** ( _v_ ) =




 

**f** _∈_ Πgap( _v_ )



q _[v]_ ( **f** ) Br( _v_ **f** ) _≤_ _S_ ( _v_ ) _,_ (12.4)



with _S_ ( _v_ ) as in Lemma 12.10. Hence K **1** ( _v_ ) _≤_ 1 _−_ D(gap( _v_ )) _<_ [77]

100 [unless gap(] _[v]_ [)] _[ ∈{]_ [0] _[,]_ [ 1] _[,]_ [ 6] _[,]_ [ 9] _[,]_ [ 13] _[,]_ [ 16] _[}]_
(for gap( _v_ ) = 3 use 37 23 [At] [these] [six] [gaps] [a] [single] [crossing] [is] [not] [enough,] [and] [we] [follow]
160 _[>]_ 100 [).]
the raw word further: as long as a raw letter cannot end the entry, the path is continued, and each
factor read off along the way is paid.



**Definition** **12.12** (Entry trees) **.** A _policy_ is a set _W_ of triples ( _r, h, c_ ) of integers with _c_ _≥_ 2 and
_h_ + _c_ bounded; the triple ( _r, h, c_ ) means that the raw letter _c_ at depth _r_ and height _h_ is _continued_ .
A _tree_ _datum_ _of_ _height_ _H_ is a pair (cut _, W_ ) of a function cut : N _→_ N and a policy such that
_c_ _≤_ cut( _h_ ) for ( _r, h, c_ ) _∈_ _W_, cut(0) _≤_ min(16 _, H_ ), and cut( _h_ + _c_ ) _≤_ 16, _h_ + _c_ + cut( _h_ + _c_ ) _≤_ _H_
for ( _r, h, c_ ) _∈_ _W_ . For real _X_ put _ψr,h,c_ ( _X_ ) = Φ [cap] _c_ (9 _[r]_ _X/_ 2 _[h]_ [+] _[c]_ ) if 2 _≤_ _c_ _≤_ cut( _h_ ) and _ψr,h,c_ = 1

otherwise, and define the _tree_ _cost_ by downward recursion on _h_ :



_Fr,h_ ( _X_ ) = 1 _−_



cut( _h_ )



_c_ =2



q( _c_ )�1 _−_ _ψr,h,c_ ( _X_ ) _Gr,h,c_ ( _X_ )� _,_



with _Gr,h,c_ = _Fr_ +1 _,h_ + _c_ if ( _r, h, c_ ) _∈_ _W_ and _Gr,h,c_ = 1 otherwise, and its _Lipschitz_ _constant_ _Lr,h_ =
9 _[r]_ 2 _[−][h]_ [ �][cut(] _c_ =3 _[h]_ [)] q( _c_ ) _ℓc_ 2 _[−][c]_ + [�] ( _r,h,c_ ) _∈W_ [q][(] _[c]_ [)] _[L][r]_ [+1] _[,h]_ [+] _[c]_ [.] [For] _[ ω]_ _[∈]_ [N][,] [integers] _[ C, H]_ _[′][, m]_ [ and reals] _[ a][ ≤]_ _[b]_ [,] [the]



_white-test_ _policy_ _W_ _[ω,C,H]_ _[′]_



( _r,h,c_ ) _∈W_ [q][(] _[c]_ [)] _[L][r]_ [+1] _[,h]_ [+] _[c]_ [.] [For] _[ ω]_ _[∈]_ [N][,] [integers] _[ C, H]_ _[′][, m]_ [ and reals] _[ a][ ≤]_ _[b]_ [,] [the]



_white-test_ _policy_ _Wm,a,b_ _[ω,C,H]_ _[′]_ consists of the triples with 2 _≤_ _c_ _≤_ _C_, _h_ + _c_ _≤_ _H_ _[′]_ and either _c_ _∈{/_ 4 _,_ 5 _}_,

or _h_ + _c ≤_ _ω_, or




- 9 _r_ (2 _ωm_ + _[a]_ [+] 2 _[b]_ [)] _,_ Z
2 _[h]_ [+] _[c]_




_> ε._
2 _[h]_ [+] _[c]_ [+1]



dist





_−_ [9] _[r]_ [(] _[b][ −]_ _[a]_ [)]



A policy is _valid_ at a black point _v_ if, for every ( _r, h, c_ ) _∈_ _W_ with _c ∈{_ 4 _,_ 5 _}_, the point _v_ +( _r_ +1 _, h_ + _c_ )
is white or _l_ ( _v_ ) + _h_ + _c ≤_ _l∗_ ( _v_ ). The _root_ _correction_ is _Tω,k_ = [�] _c_ [16] =max( _k,ω,_ 2)+1 [q][(] _[c]_ [)] _[δ][c,c][−][ω]_ [.]


**Lemma** **12.13** (Tree costs) **.** _Let_ _v_ _be_ _black,_ _ω_ = gap( _v_ ) _and_ _B_ _≥_ 1 _._



(1) _There_ _are_ _an_ _odd_ _m_ _with_ 0 _<_ _m_ _<_ 2 _[B]_ _and_ _a_ _real_ _α_ _with_ _|α|_ _≤_ 9 _ε_ _such_ _that_ _ϑ_ ( _v_ + ( _r, h_ )) _≡_



9 _[r][−]_ [1] (2 _[ω]_ _m_ + _α_ ) _/_ 2 _[h]_ (mod 1) _for_ _all_ _r_ _≥_ 1 _and_ 0 _≤_ _h ≤_ _ω_ + _B._
(2) _If_ _m, α_ _are_ _as_ _in_ _(1),_ _H_ _[′]_ _≤_ _ω_ + _B_ _and_ _a ≤_ _α ≤_ _b,_ _then_ _W_ _[ω,C,H]_ _[′]_



(2) _If_ _m, α_ _are_ _as_ _in_ _(1),_ _H_ _≤_ _ω_ + _B_ _and_ _a ≤_ _α ≤_ _b,_ _then_ _Wm,a,b_ _is_ _valid_ _at_ _v._

(3) _If_ _m, α_ _are_ _as_ _in_ _(1)_ _with_ _ω_ + _B_ = _H,_ _and_ (cut _, W_ ) _is_ _a_ _tree_ _datum_ _of_ _height_ _H_ _valid_ _at_ _v,_

_then_ K **1** ( _v_ ) _≤_ _F_ 0 _,_ 0(2 _[ω]_ _m_ + _α_ ) _−_ _Tω,_ cut(0) _._
(4) 0 _≤_ _Fr,h_ _≤_ 1 _and_ _|Fr,h_ ( _X_ ) _−_ _Fr,h_ ( _X_ _[′]_ ) _| ≤_ _Lr,h|X_ _−_ _X_ _[′]_ _|;_ _Lr,h_ _increases_ _with_ _W_ _._
(5) _For_ _the_ _cutoff_ cut [0] ( _h_ ) = min _{_ 12 _,_ 17 _−_ _h}_ _(h ≤_ 17 _),_ _W_ = _Wm,a,b_ [0] _[,]_ [12] _[,]_ [14] _and_ _every_ _real_ _X,_ _F_ 0 _,_ 0( _X_ )

_is_ _unchanged_ _when_ ( _m, a, b, X_ ) _is_ _replaced_ _by_ (2 [17] _−_ _m, −b, −a,_ 2 [17] _−_ _X_ ) _._



_then_ K **1** ( _v_ ) _≤_ _F_ 0 _,_ 0(2 _[ω]_ _m_ + _α_ ) _−_ _Tω,_ cut(0) _._
(4) 0 _≤_ _Fr,h_ _≤_ 1 _and_ _|Fr,h_ ( _X_ ) _−_ _Fr,h_ ( _X_ _[′]_ ) _| ≤_ _Lr,h|X_ _−_ _X_ _[′]_ _|;_ _Lr,h_ _increases_ _with_ _W_ _._
(5) _For_ _the_ _cutoff_ cut [0] ( _h_ ) = min _{_ 12 _,_ 17 _−_ _h}_ _(h ≤_ 17 _),_ _W_ = _W_ [0] _[,]_ [12] _[,]_ [14] _and_ _every_


46 KENNY LAU



_Proof._ (1) Let _v_ ˆ = ( _j_ ( _v_ ) _, l∗_ ( _v_ )) and _N_ = 3 _[n]_ _ϑ_ (ˆ _v_ ); by Lemma 9.14(c) with ∆= ∆( _v_ ) and _p_ = _v_, _N_
is odd and _|N_ _|/_ 3 _[n]_ _≤_ _ε_ 2 _[−][ω]_ . Choose _m_ with _m_ 3 _[n]_ _≡−_ 9 _N_ (mod 2 _[B]_ ); it is odd. Put _α_ = 9 _·_ 2 _[ω]_ _N/_ 3 _[n]_ .
For _y_ = _v_ + ( _r, h_ ), residue transport (Lemma 9.4) along the row and the column gives 2 _[h]_ res( _y_ ) =
9 _[r]_ 2 _[ω]_ res(ˆ _v_ ), and the integer _K_ = 9 _[r][−]_ [1] 2 _[ω]_ ( _m_ 3 _[n]_ + 9 _N_ ) _/_ 2 _[h]_ satisfies 2 _[h]_ _K_ _≡_ 9 _[r]_ 2 _[ω]_ _N_ (mod 3 _[n]_ ); since
2 _[h]_ is invertible modulo 3 _[n]_, _K_ represents res( _y_ ), and _K/_ 3 _[n]_ = 9 _[r][−]_ [1] (2 _[ω]_ _m_ + _α_ ) _/_ 2 _[h]_ . (2) If _h_ + _c_ _≤_ _ω_
the point lies at height at most _l∗_ ( _v_ ). Otherwise, by (1) its angle is within 9 _[r]_ ( _b −_ _a_ ) _/_ 2 _[h]_ [+] _[c]_ [+1] of
9 _[r]_ (2 _[ω]_ _m_ + _[a]_ [+] _[b]_ [modulo] [1,] [so] [the] [test] [gives] _[|][ϑ][|]_ _[>]_ _[ε]_ [and] [the] [point] [is] [white.] [(3)] [Let] **[w]** _[∈E]_ [(] _[v]_ [)]
2 [)] _[/]_ [2] _[h]_ [+] _[c]_
with raw word **c** . Follow **c** from the root: the edge ( _i_ _−_ 1 _,_ **c** 1 + _· · ·_ + **c** _i−_ 1 _,_ **c** _i_ ) is either in _W_ or not. It
cannot be in _W_ at the last position of **c** : a nonclosing letter does not end a hold, and by validity a
continued closing letter ends at a white point or at height at most _l∗_ ( _v_ ), so not at the end of an entry.
Hence **c** begins with exactly one _leaf_ **l**, a word whose edges are continued except the last. Along **l**,
Rw( _v,_ **w** ; _|_ **w** _|_ ) is at least the sum of the rewards at the points _v_ + ( _i,_ **l** 1 + _· · ·_ + **l** _i_ ) (Lemma 12.2(6));
these points have _j_ _≤_ _J_ since the entry ends at a black point further right, and their heights are
at most _H_, so by (1) and Definition 11.6 their factors are at most _ψi−_ 1 _,_ **l** 1+ _···_ + **l** _i−_ 1 _,_ **l** _i_ (2 _[ω]_ _m_ + _α_ ). The
entry lists beginning with **l** have mass at most [�] _i_ [q][(] **[l]** _[i]_ [) (extend them to raw length] _[ J]_ [and use (10.3)),]



entry lists beginning with **l** have mass at most [�] _i_ [q][(] **[l]** _[i]_ [) (extend them to raw length] _[ J]_ [and use (10.3)),]

and, by induction on _h_, _F_ 0 _,_ 0 is the sum over leaves of [�] _i_ [q][(] **[l]** _[i]_ [)] _[ψ][i]_ [.] [Finally,] [for] _[c >]_ [ max(cut(0)] _[, ω,]_ [ 2)]



and, by induction on _h_, _F_ 0 _,_ 0 is the sum over leaves of [�] _i_ [q][(] **[l]** _[i]_ [)] _[ψ][i]_ [.] [Finally,] [for] _[c >]_ [ max(cut(0)] _[, ω,]_ [ 2)]

the one-letter leaf ( _c_ ) has factor 1 in _F_ 0 _,_ 0, while Lemma 12.8 with _r_ = 1, _o_ = _c_ _−_ _ω_ bounds its factor
by 1 _−_ _δc,c−ω_ ; this gives the correction _Tω,_ cut(0). (4) By downward induction on _h_, using _ψ_ _∈_ [0 _,_ 1],

- _c_ [q][(] _[c]_ [) = 1,] _[|][pg][ −]_ _[p][′][g][′][| ≤|][p][ −]_ _[p][′][|]_ [ +] _[ |][g][ −]_ _[g][′][|]_ [for] [numbers] [in] [[0] _[,]_ [ 1],] [and] [(Lemma] [12.9(1))] [the] [constant]
_ℓc_ 9 _[r]_ 2 _[−][h][−][c]_ of _ψr,h,c_ . (5) All retained heights satisfy _h_ + _c ≤_ 17, so 9 _[r]_ (2 [17] _−_ _X_ ) _/_ 2 _[h]_ [+] _[c]_ _≡−_ 9 _[r]_ _X/_ 2 _[h]_ [+] _[c]_ ;
the capped factors are even and 1-periodic, and dist( _·,_ Z) is even, so the policies and the costs
coincide. 

**Lemma** **12.14** (The six special gaps) **.** _If_ _v_ _is_ _black_ _and_ gap( _v_ ) _∈{_ 0 _,_ 1 _,_ 6 _,_ 9 _,_ 13 _,_ 16 _},_ _then_ K **1** ( _v_ ) _<_

77
100 _[.]_

_Proof._ For a tree datum and a cell [ _a, b_ ] we bound _F_ 0 _,_ 0 by _node_ _values_ : if _fc_ _≥_ _ψr,h,c_ and _gc_ _≥_ _Gr,h,c_
(with _gc_ _≥_ 1 unless the edge is continued), then _Fr,h_ _≤_ 1 _−_ [�] _c_ [q][(] _[c]_ [)(1] _[ −]_ _[f][c][g][c]_ [),] [because] _[ψ, G][ ∈]_ [[0] _[,]_ [ 1]]



(with _gc_ _≥_ 1 unless the edge is continued), then _Fr,h_ _≤_ 1 _−_ [�] _c_ [q][(] _[c]_ [)(1] _[ −]_ _[f][c][g][c]_ [),] [because] _[ψ, G][ ∈]_ [[0] _[,]_ [ 1]]

(Lemma 12.13(4)).

_Gap_ 0 _._ Lemma 12.13(1) with _B_ = 17 gives an odd _m_ _<_ 2 [17] and _|α|_ _≤_ 9 _ε_ _<_ [1] [Take] [cut][0][(] _[h]_ [)] [=]

3 [.]
min _{_ 12 _,_ 17 _−_ _h}_ for _h_ _≤_ 17 and _W_ = _W_ [0] _[,]_ [12] _[,]_ [14][;] [every] [triple] [of] _[W]_ [has] _[c]_ _[≤]_ [12] [and] _[h]_ [ +] _[ c]_ _[≤]_ [14,] [so]



_Gap_ 0 _._ Lemma 12.13(1) with _B_ = 17 gives an odd _m_ _<_ 2 [17] and _|α|_ _≤_ 9 _ε_ _<_ [1]



min _{_ 12 _,_ 17 _−_ _h}_ for _h_ _≤_ 17 and _W_ = _Wm,a,b_ [;] [every] [triple] [of] _[W]_ [has] _[c]_ _[≤]_ [12] [and] _[h]_ [ +] _[ c]_ _[≤]_ [14,] [so]

(cut [0] _, W_ ) is a tree datum of height 17, valid at _v_ by Lemma 12.13(2). By Lemma 12.13(3), it suffices

to find _a ≤_ _α ≤_ _b_ in [ _−_ 3 [1] _[,]_ [1] 3 []] [with] _[F]_ [0] _[,]_ [0][(] _[m]_ [ +] _[ α]_ [)] _[ <]_ 100 [77] [+] _[ T]_ [0] _[,]_ [12][,] [where] _[T]_ [0] _[,]_ [12] [=] [�] _c_ [16] =13 [q][(] _[c]_ [)] _[δ][c,c]_ [=] 131072001197 [.]

By Lemma 12.13(5) we may assume _m_ _<_ 2 [16] (replace ( _m, α_ ) by (2 [17] _−_ _m, −α_ )). This is a finite
computation. The odd integers are split into 84 residue classes _m_ 0 + 2 _[k]_ Z, _k_ _≤_ 17, obtained
from 1 + 2Z by repeated halving; four of them contain no _m_ _<_ 2 [16] . The cells are the dyadic
subintervals [ _[p][−]_ [1] _[,]_ _[p]_ [+1] []] [of] [[] _[−]_ [1] _[,]_ [1] [].] [For] [a] [class,] [a] [cell] [and] [every] [triple] [with] _[h]_ [ +] _[ c]_ _[≤]_ _[k]_ [,] [the] [white]



to find _a ≤_ _α ≤_ _b_ in [ _−_ [1]



subintervals [ 3 _[p]_ _·_ _[−]_ 2 _[d]_ [1] _[,]_ 3 _[p]_ _·_ [+1] 2 _[d]_ []] [of] [[] _[−]_ [1] 3 _[,]_ [1] 3 [].] [For] [a] [class,] [a] [cell] [and] [every] [triple] [with] _[h]_ [ +] _[ c]_ _[≤]_ _[k]_ [,] [the] [white]

test of Definition 12.12 and the factor _ψr,h,c_ ( _m_ + _β_ ), up to the Lipschitz term _ℓc_ 9 _[r]_ 2 _[−][h][−][c]_ times
the half-width (Lemma 12.9(1)), depend only on the class and the cell. Bound each factor by its
value at the midpoint, computed from rigorous enclosures of the units _e_ [2] _[π]_ [i2] _[j]_ _[q]_ (a degree-17 Taylor
polynomial at a rational multiple of _π_, followed by repeated squaring, all with error bounds on
the scale 2 _[−]_ [60] ), plus the Lipschitz term; treat edges with _h_ + _c_ _>_ _k_ or a failed white test as not
continued; and compute the node values from depth 8 down to the root, rounding upward. A cell
is accepted if the root value is below 77 [and] [otherwise] [replaced] [by] [its] [two] [halves.] [The]
100 [+] _[ T]_ [0] _[,]_ [12][,]
computation, in exact integer arithmetic, accepts 211 cells of depth at most 6 for the 80 classes,
covering [ _−_ [1] _[,]_ [1] []] [for] [each] [class,] [with] [least] [margin] [greater] [than] [2] _[.]_ [26] _[ ·]_ [ 10] _[−]_ [4][.]



covering [ _−_ [1] [1] [for] [each] [class,] [with] [least] [margin] [greater] [than] [2] _[.]_ [26] _[ ·]_ [ 10] _[−]_ [4][.]

3 _[,]_ 3 []]
_Gaps_ 1 _,_ 6 _,_ 9 _,_ 13 _,_ 16 _._ Let _p_ = 4 for _ω_ _∈{_ 1 _,_ 6 _,_ 9 _}_ and _p_ = 1 for _ω_ _∈{_ 13 _,_ 16 _}_ . Lemma 12.13(1)
with _B_ = _p_ + 8 gives _m_ _<_ 2 _[p]_ [+8] and _α_ . Take the constant cutoff 8 and _W_ = _Wm,a,b_ _[ω,]_ [8] _[,ω]_ [+] _[p]_, a tree

datum of height _ω_ + _p_ + 8, valid at _v_ . The root corrections are _T_ 1 _,_ 8 = 13107200004595457 [,] _[T]_ [6] _[,]_ [8] [=] 163840000013575489 [,]
_T_ 9 _,_ 8 = 204800000800801 [,] _[T]_ [13] _[,]_ [8] [=] 3276800000697807 [and] _[T]_ [16] _[,]_ [8] [=] [0.] [For] [each] [odd] _[m]_ _[<]_ [2] _[p]_ [+8][,] [start] [from] [[] _[−]_ [1] 3 _[,]_ [1] 3 []]


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 47


(from its halves if _ω_ _∈{_ 6 _,_ 9 _}_, from its quarters if _ω_ _∈{_ 13 _,_ 16 _}_ ); on a cell with half-width _δ_ and

midpoint _u_, bound _F_ 0 _,_ 0(2 _[ω]_ _m_ + _u_ ) by node values with the factors computed from the cosine formula
of Lemma 12.9(2) (a degree-14 Taylor polynomial at 2 _π ·_ [3141592654], error at most 10 _[−]_ [9] ), and add

10 [9]
Λ _δ_, where Λ bounds _L_ 0 _,_ 0 for the policy of all triples with _c_ _≤_ 8, _h_ + _c_ _≤_ _ω_ + _p_, which contains

_W_ (Lemma 12.13(4)). Accept the cell if the result is below 77 [and] [otherwise] [halve] [it.]
100 [+] _[ T][ω,]_ [8][,]
The computation accepts 2204, 4096, 4112, 1024 and 1054 pairs of a value of _m_ and a cell for
_ω_ = 1 _,_ 6 _,_ 9 _,_ 13 _,_ 16, with least margin greater than 1 _._ 39 _·_ 10 _[−]_ [5] (at _ω_ = 16). 


**Proposition** **12.15** (The entry kernel) **.** _For_ _every_ _black_ _point_ _v_ _and_ _every_ _k_ _∈_ N _,_ K **1** ( _v_ ) _≤_ [77]



**Proposition** **12.15** (The entry kernel) **.** _For_ _every_ _black_ _point_ _v_ _and_ _every_ _k_ _∈_ N _,_ K **1** ( _v_ ) _≤_

100 _[and]_
K _[k]_ **1** ( _v_ ) _≤_ ( [77]

100 [)] _[k][.]_


_Proof._ The first bound is Lemma 12.14 at the six special gaps, and (12.4) with Lemma 12.10
elsewhere: 37 61817834604121 3927606451461 [exceed] 23 [The] [powers] [follow] [by] [induction,] [as]
160 [,] 268435456000000 [and] 16777216000000 [all] 100 [.]
K is positive and homogeneous. 

12.5. **Accumulated** **rewards** **at** **the** **trace** **times.** For **b** _∈_ B _[L]_ whose path from _o_ ¯ is complete
and _k_ _∈_ N, put _Zk_ +1(¯ _o,_ **b** ) = _e_ _[−][z]_ [ Rw(¯] _[o,]_ **[b]** [;] _[u][k]_ [+1][)] if _uk_ +1 exists, and _Zk_ +1(¯ _o,_ **b** ) = 0 otherwise.


**Lemma** **12.16** (Explicit form of Tao’s Lemma 7.9) **.** _Let_ _o_ ¯ _∈P_ _and_ _L ∈_ N _with_ _j_ (¯ _o_ )+ _L > J._ _Then_




[77]

100 [)] _[k][.]_



(1) _if_ _o_ ¯ = _v_ _is_ _black,_ _then_ [�] **b** _∈_ B _[L]_ [ q][(] **[b]** [)] _[Z][k]_ [+1][(] _[v,]_ **[ b]** [) =][ K] _[k]_ **[1]** [(] _[v]_ [)] _[for]_ _[every]_ _[k]_ _[∈]_ [N] _[;]_

(2) _for_ _every_ _k_ _∈_ N _,_ [�] **b** _∈_ B _[L]_ [ q][(] **[b]** [)] _[Z][k]_ [+1][(¯] _[o,]_ **[ b]** [)] _[ ≤]_ [(] 100 [77] [)] _[k][.]_



(1) _if_ _o_ ¯ = _v_ _is_ _black,_ _then_ [�]




[77]

100 [)] _[k][.]_



**b** _∈_ B _[L]_ [ q][(] **[b]** [)] _[Z][k]_ [+1][(¯] _[o,]_ **[ b]** [)] _[ ≤]_ [(] [77]



_Proof._ (1) We induct on _k_, for all black _v_ and all _L_ with _j_ ( _v_ ) + _L > J_ at once. For _k_ = 0, _u_ 1 = 0,
_Z_ 1 = 1 and the total mass is 1. For the step, the description of _u_ 2, Lemma 12.4 with _i_ = 2 and
Lemma 12.2(2) give, for **b** of positive mass,



_Zk_ +2( _v,_ **b** ) =



_L_



_u_ =1



**1** [ **b** [1 _,u_ ] _∈E_ ( _v_ )] _e_ _[−][z]_ [ Rw(] _[v,]_ **[b]** [[1] _[,u]_ []][;] _[u]_ [)] _Zk_ +1(y _u_ ( _v,_ **b** ) _,_ **b** [ _u_ +1 _,L_ ]) _,_



with at most one nonzero term. Split **b** at _u_ by Lemma 12.2(1). For **w** _∈E_ ( _v_ ), _v_ **w** is black,
_j_ ( _v_ **w** ) + _L −|_ **w** _|_ _>_ _J_ and _|_ **w** _|_ _≤_ _J_ _−_ _j_ ( _v_ ) _<_ _L_, so the induction hypothesis evaluates the sum over
the remainder as K _[k]_ **1** ( _v_ **w** ), and the total is K _[k]_ [+1] **1** ( _v_ ).

(2) In the same way, the description of _u_ 1 and Lemma 12.4 with _i_ = 1 give






**b**



q _[o]_ [¯] ( **w** ) 

**w** _[′]_ _∈_ B _[L][−|]_ **[w]** _[|]_



q( **w** _[′]_ ) _Zk_ +1(¯ _o_ **w** _,_ **w** _[′]_ ) _,_



q( **b** ) _Zk_ +1(¯ _o,_ **b** ) =




 

**w** _∈U_ (¯ _o_ )



and (1), Proposition 12.15 and Br(¯ _o_ ) _≤_ 1 conclude. 

13. Boundary points far below the top edge


This section proves Case 3 of the descent step (Section 11) for each index _ι ∈{_  - _,_ b _}_ : the boundary
point _p_ for _m_ is black and lies at gap gap( _p_ ) _>_ s _ιm_ below the top edge of its triangle (Lemma 13.26).
Following Tao [9, Case 3 of Proposition 7.8 and Lemma 7.10], we continue the hold walk after its
first passage above the top edge, keeping the reward paid during that passage. Outside rare events,
a low reward forces many trace times on a fixed schedule (Lemma 13.3), which Lemma 12.16
makes unlikely; the main rare event, a visit to a large triangle, is bounded by a packing estimate
(Lemma 13.19). The paid first passage has mass less than qmass = 12500038177 [(Lemma] [13.13),] [and] [for]
_ι_ = b the last trace factors are replaced by stopped stages (Lemma 13.22).

Throughout, _ι_ is fixed and Q, Q _m_ are formed with the exponent _Aι_ ; we put _λ_ 0 = _λ −_ [1] 4 [;] [then]

5 _[<]_ 8 [1] [158497] [127] [comparisons] [9][5] _[≤]_ [2][16][,] [2][25] _[<]_ [9][8][,] [9][50000] _[<]_ [2][158497][).] [The]
16 _[≤]_ _[λ]_ 25 [and] _λ_ _[<]_ 50000 _[<]_ 40 [(exact]



Throughout, _ι_ is fixed and Q, Q _m_ are formed with the exponent _Aι_ ; we put _λ_ 0 = _λ −_ [1]



5 _[<]_ 8 [1] [158497] [127] [comparisons] [9][5] _[≤]_ [2][16][,] [2][25] _[<]_ [9][8][,] [9][50000] _[<]_ [2][158497][).] [The]
16 _[≤]_ _[λ]_ 25 [and] _λ_ _[<]_ 50000 _[<]_ 40 [(exact]

schedule constants _Tι_, _rι_, _p_ 0( _ι_ ), _αι_, _Hι_ are those of Table 1, the size factors _Ki_ ( _ι_ ) are those of
Definition A.2, and _pi_, _Si_, _Pι_, _Vι_ are those of Definition A.3; we drop the index _ι_ from _Ki_, _pi_ and
_Si_ . For _u ∈_ N let _i_ ( _u_ ) be the least _i ≤_ _rι_ with _u ≤_ _pi_ ( _i_ ( _u_ ) = _rι_ if _u > prι_ ), and put



_βι_ ( _u_ ) = _Si_ ( _u_ ) _,_ _hι_ ( _u_ ) = _⌈αιβι_ ( _u_ ) _⌉_ + _Hι,_ g _ι_ ( _u_ ) = _u_ + _hι_ ( _u_ ) + _Tι_ + 1 _._


48 KENNY LAU


Since _Ki_ +1 _≥_ 268 and 268 _αι_ _≥_ 1, _Si_ _≤_ _Si_ +1; so _βι_, _hι_ and g _ι_ are nondecreasing, _βι_ ( _u_ ) = _Si_
for _pi−_ 1 _<_ _u_ _≤_ _pi_ ( _p−_ 1 = _−_ 1), and g _ι_ ( _pi_ ) = _pi_ +1. Also _Tι_ + 1 = _p_ 0, and _Vι_ _≥_ 2 [18] and Ω _ι_ _≥_
max(2 [34] _,_ 512 _Vι_ ) by Lemma A.4.


13.1. **The** **fresh** **law** **and** **the** **Case** **3** **events.** In Case 3 the path is restarted at a boundary
point _p ∈P_ after a first passage over height _ω_ _∈_ N; the law F _ω_ dominates the paid first passage of
Section 13.4 and serves for tail and packing bounds.


**Definition** **13.1** (Fresh law) **.** The _atoms_ are the pairs _a_ = ( _x,_ **b** ) with _x ∈P_ and **b** = ( _b_ [1] _, . . ., b_ _[J]_ ) _∈_
B _[J]_ . The _fresh_ _law_ is P _p,ω_ ( _a_ ) = F _ω_ ( _x_ )q( **b** ), and P _p,ω_ ( _Q_ ) = [�] _a∈Q_ [P] _[p,ω]_ [(] _[a]_ [).] [The] _[fresh]_ _[path]_ [and] [its]



B . The _fresh_ _law_ is P _p,ω_ ( _a_ ) = F _ω_ ( _x_ )q( **b** ), and P _p,ω_ ( _Q_ ) = [�] _a∈Q_ [P] _[p,ω]_ [(] _[a]_ [).] [The] _[fresh]_ _[path]_ [and] [its]

accumulated reward are _y_ _[p]_ [(] _[a]_ [) =][ y] _[u]_ [(] _[p]_ [ +] _[ x,]_ **[ b]** [)] [and] [Rw] _[p]_ [(] _[a]_ [) = Rw(] _[p]_ [ +] _[ x,]_ **[ b]** [;] _[ u]_ [).]



_u_ _[p]_ [(] _[a]_ [) =][ y] _[u]_ [(] _[p]_ [ +] _[ x,]_ **[ b]** [)] [and] [Rw] _[p]_ _u_



_u_ [(] _[a]_ [) = Rw(] _[p]_ [ +] _[ x,]_ **[ b]** [;] _[ u]_ [).]



By Lemmas 10.6(1) and 10.4(5), P _p,ω_ is a probability, and every fresh path is complete. Splitting
**b** after _k_ _≤_ _J_ holds and grouping by hold points (Lemma 12.2(1), (10.1)) gives, for Ψ _≥_ 0,






_a_



P _p,ω_ ( _a_ )Ψ� _x,_ (pt( _b_ 1) _, . . .,_ pt( _bk_ ))� = 
_x_



_η_ _[⊗][k]_ ( **h** )Ψ( _x,_ **h** ) _._ (13.1)



F _ω_ ( _x_ )






**h** _∈P_ _[k]_



**Definition** **13.2** (Case 3 events) **.** For _p ∈P_ and _m ∈_ N let



Low _[p]_ = _{a_ : Rw _[p]_




_[p]_ _m_ [=] _[ {][a]_ [ :] [400 (] _[j]_ [(] _[y]_ _P_ _[p]_



_Pι_ [(] _[a]_ [))] _[ −]_ _[j]_ [(] _[p]_ [))] _[ ≥]_ [317] _[m][}][,]_




_[p]_ _Pι−_ 1 [(] _[a]_ [)] _[ ≤]_ _[T][ι][}][,]_ Bad _[p]_



_u_ + _hι_ ( _u_ )

 

_i_ = _u_ +1




                    
_l_ (pt( _b_ _[i]_ )) _≤_ [13] [for] [some] _[u]_ [with] _[u]_ [ +] _[ h][ι]_ [(] _[u]_ [)] _[ ≤]_ _[P][ι][ −]_ [1] _._

9 _[β][ι]_ [(] _[u]_ [)]



Clr =




_a_ :



An atom has an _oversize_ _hit_ at time _u ≤_ _Pι −_ 1 if _yu_ _[p]_ [(] _[a]_ [)] _[ ∈]_ [∆for] [some] [∆] _[∈]_ [T] [with] _[S]_ ∆ _[≥]_ _[β][ι]_ [(] _[u]_ [).]




_[p]_ _m_ [the] [advance] _[j]_ [(] _[y]_ _P_ _[p]_



Off Bad _[p]_ _m_ [the] [advance] _[j]_ [(] _[y]_ _P_ _[p]_ _ι_ [)] _[ −]_ _[j]_ [(] _[p]_ [)] [stays] [below] [317] 400 _[m]_ [,] [so] [the] [factor] [max(] _[m][ −·][,]_ [ 1)] _[−][A][ι]_ [of] [the]

boundary reduction stays comparable to _m_ _[−][A][ι]_ ; without oversize hits and slow clearing the path
climbs out of every triangle it enters on schedule.



Off Bad _[p]_



_P_ _[p]_ _ι_ [)] _[ −]_ _[j]_ [(] _[p]_ [)] [stays] [below] [317] 400



13.2. **The** **trace** **times** **come** **on** **schedule.**



**Lemma** **13.3** (The trace times come on schedule) **.** _Let_ _p ∈P,_ _m ∈_ N _with_ _j_ ( _p_ ) + _m_ = _J,_ _Pι_ _≤_ _J,_
_and_ _let_ _a_ = ( _x,_ **b** ) _∈_ Low _[p]_ _\_ Bad _[p]_ _[with]_ [q][(] **[b]** [)][ = 0] _[;]_ _[write]_ _[y][u]_ [=] _[ y][p]_ [(] _[a]_ [)] _[.]_




_[p]_ _m_ _[with]_ [q][(] **[b]** [)][ = 0] _[;]_ _[write]_ _[y][u]_ [=] _[ y]_ _u_ _[p]_



_u_ [(] _[a]_ [)] _[.]_



(1) _j_ ( _yu_ ) _≤_ _J_ _for_ _u ≤_ _Pι,_ _and_ _every_ _set_ _of_ _Tι_ + 1 _consecutive_ _times_ _in_ [1 _, Pι −_ 1] _contains_ _a_ _hit._

_In_ _particular_ _u_ 1 _≤_ _p_ 0 _._
(2) _Let_ _q_ _≤_ _prι_ _be_ _a_ _hit_ _with_ g _ι_ ( _q_ ) _≤_ _Pι −_ 1 _and_ _no_ _oversize_ _hit_ _at_ _q,_ _and_ _suppose_ _a_ _∈/_ Clr _._ _Then_

_there_ _is_ _a_ _hit_ _c_ _with_ _q_ _< c ≤_ g _ι_ ( _q_ ) _and_ _l_ ( _yc_ ) _> l∗_ ( _yq_ ) _._
(3) _If_ _a_ _∈/_ Clr _,_ 0 _≤_ _k_ _≤_ _rι_ _and_ _a_ _has_ _no_ _oversize_ _hit_ _at_ _a_ _time_ _u ≤_ _pk−_ 1 _,_ _then_ _the_ _fresh_ _path_ _has_

_at_ _least_ _k_ + 1 _trace_ _times_ _and_ _ui_ _≤_ _pi−_ 1 _for_ 1 _≤_ _i ≤_ _k_ + 1 _._



_Proof._ (1) As _a_ _∈/_ Bad _[p]_



_Proof._ (1) As _a_ _∈/_ Bad _m_ [,] _[j]_ [(] _[y][P]_ _ι_ [)] _[ < j]_ [(] _[p]_ [)+] _[m]_ [ =] _[ J]_ [,] [and] _[ j]_ [(] _[y][u]_ [) increases with] _[ u]_ [.] [By Lemma 12.2(5) the]

number of white points among _y_ 1 _, . . ., yPι−_ 1 is at most Rw _[p]_ _P_ _−_ 1 [(] _[a]_ [)] _[≤]_ _[T][ι]_ [,] [so] [a] [run] [of] _[T][ι]_ [ + 1] [times]



number of white points among _y_ 1 _, . . ., yPι−_ 1 is at most Rw _Pι−_ 1 [(] _[a]_ [)] _[≤]_ _[T][ι]_ [,] [so] [a] [run] [of] _[T][ι]_ [ + 1] [times]

contains a point which is not white, hence black. As _Tι_ + 1 = _p_ 0 _≤_ _Pι −_ 1, _u_ 1 _≤_ _p_ 0.

(2) Let ∆= ∆( _yq_ ); then _yq_ _∈_ ∆, _l_ ∆ = _l∗_ ( _yq_ ) and _S_ ∆ _< βι_ ( _q_ ). Membership gives gap( _yq_ ) log 2 _≤_
_S_ ∆, and log 2 _>_ 13 [9] [, so gap(] _[y][q]_ [)] _[ <]_ [13] 9 _[β][ι]_ [(] _[q]_ [).] [As] _[ a]_ _[∈][/]_ [Clr and] _[ q]_ [+] _[h][ι]_ [(] _[q]_ [)] _[ ≤]_ _[P][ι]_ _[−]_ [1] _[ ≤]_ _[J]_ [,] _[ l]_ [(] _[y][q]_ [+] _[h]_ _ι_ [(] _[q]_ [)][)] _[−][l]_ [(] _[y][q]_ [)] _[ >]_

13 [so] _[l]_ [(] _[y][u]_ [)] _[>]_ _[l][∗]_ [(] _[y][q]_ [)] [for] _[u]_ _[≥]_ _[q]_ [ +] _[ h][ι]_ [(] _[q]_ [)] [(Lemma] [12.2(3)).] [By] [(1)] [the] [run] [[] _[q]_ [ +] _[ h][ι]_ [(] _[q]_ [) + 1] _[,]_ [ g] _[ι]_ [(] _[q]_ [)]]
9 _[β][ι]_ [(] _[q]_ [),]
contains a hit.



(2) Let ∆= ∆( _yq_ ); then _yq_ _∈_ ∆, _l_ ∆ = _l∗_ ( _yq_ ) and _S_ ∆ _< βι_ ( _q_ ). Membership gives gap( _yq_ ) log 2 _≤_
_S_ ∆, and log 2 _>_ [9] [, so gap(] _[y][q]_ [)] _[ <]_ [13] _[β][ι]_ [(] _[q]_ [).] [As] _[ a]_ _[∈][/]_ [Clr and] _[ q]_ [+] _[h][ι]_ [(] _[q]_ [)] _[ ≤]_ _[P][ι]_ _[−]_ [1] _[ ≤]_ _[J]_ [,] _[ l]_ [(] _[y][q]_ [+] _[h]_ _ι_ [(] _[q]_ [)][)] _[−][l]_ [(] _[y][q]_ [)] _[ >]_



(3) By induction on _i_ : (1) gives _u_ 1 _≤_ _p_ 0, and if _ui_ _≤_ _pi−_ 1 with _i_ _≤_ _k_, then g _ι_ ( _ui_ ) _≤_ g _ι_ ( _pi−_ 1) =
_pi_ _≤_ _Pι −_ 1 and there is no oversize hit at _ui_, so (2) gives _ui_ +1 _≤_ _pi_ . 

**Lemma** **13.4** (Discounted mass at the trace times) **.** _Let_ _p_ _∈P,_ _k_ _∈_ N _,_ _ϕ_ _≥_ 0 _on_ _P,_ _D_ _⊆P,_
_and_ _let_ _S_ _be_ _a_ _set_ _of_ _atoms_ ( _x,_ **b** ) _with_ _x ∈_ _D_ _whose_ _fresh_ _path_ _has_ _at_ _least_ _k_ + 1 _trace_ _times,_ _with_


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 49


_uk_ +1 _≤_ _Pι −_ 1 _._ _Then_




- _k_ 

_x∈D_




- 77

100



_ϕ_ ( _x_ ) _._




 

( _x,_ **b** ) _∈S_



_ϕ_ ( _x_ )q( **b** ) _e_ _[−][z]_ [ Rw] _Pι_ _[p]_ _−_ 1 [(] _[x,]_ **[b]** [)] _≤_



_Proof._ As the accumulated reward is nondecreasing, _e_ _[−][z]_ [ Rw] _Pι_ _[p]_ _−_ 1 _≤Zk_ +1( _p_ + _x,_ **b** ). Enlarge _S_ to all

atoms with _x ∈_ _D_ and apply Lemma 12.16(2) with _L_ = _J_ . 


**Lemma** **13.5** (Slow clearing is rare) **.** _Let_ _p_ _∈P,_ _ω_ _∈_ N _and_ _Pι_ _≤_ _J._ _Then_ P _p,ω_ (Clr) _≤_ _Eι_ [cl]



**Lemma** **13.5** (Slow clearing is rare) **.** _Let_ _p_ _∈P,_ _ω_ _∈_ N _and_ _Pι_ _≤_ _J._ _Then_ P _p,ω_ (Clr) _≤_ _Eι_ _[,]_ _[with]_

_E_ [cl] _[as]_ _[in]_ _[Definition]_ _[13.23.]_



_ι_ _[as]_ _[in]_ _[Definition]_ _[13.23.]_



_Proof._ Put _y_ = _y_ [cl]



_ι_ [cl][,] _[v]_ [=] _[ v]_ _ι_ [cl]



_ι_ [cl] [(Definition] [13.14).] [Fix] _[u]_ [with] _[u]_ [ +] _[ h][ ≤]_ _[P][ι]_ _[−]_ [1,] _[h]_ [ =] _[ h][ι]_ [(] _[u]_ [),] _[Y]_ [=] [13] 9



_Proof._ Put _y_ = _yι_ [,] _[v]_ [=] _[ v]_ _ι_ [(Definition] [13.14).] [Fix] _[u]_ [with] _[u]_ [ +] _[ h][ ≤]_ _[P][ι]_ _[−]_ [1,] _[h]_ [ =] _[ h][ι]_ [(] _[u]_ [),] _[Y]_ [=] 9 _[β][ι]_ [(] _[u]_ [).]

By (13.1) the atoms with [�] _i_ _[u]_ = [+] _u_ _[h]_ +1 _[l]_ [(pt(] _[b][i]_ [))] _[ ≤]_ _[Y]_ [have] [mass] [at] [most] [�] **h** _∈P_ _[h][ η][⊗][h]_ [(] **[h]** [)] **[1]** [[][�] _[l]_ [(] **[h]** _[i]_ [)] _[ ≤]_ _[Y]_ [ ]] _[ ≤]_



By (13.1) the atoms with [�] _i_ _[u]_ = [+] _u_ _[h]_ +1 _[l]_ [(pt(] _[b][i]_ [))] _[ ≤]_ _[Y]_ [have] [mass] [at] [most] [�] **h** _∈P_ _[h][ η][⊗][h]_ [(] **[h]** [)] **[1]** [[][�] _[l]_ [(] **[h]** _[i]_ [)] _[ ≤]_ _[Y]_ [ ]] _[ ≤]_

_y_ _[−][Y]_ V( _y_ ) _[h]_ _≤_ _y_ _[vh][−][Y]_, by Lemma 13.15(3). If _pi−_ 1 _<_ _u_ _≤_ _pi_, then _βι_ ( _u_ ) = _Si_ and _hι_ ( _u_ ) = _hι_ ( _pi_ ),
so _vh −_ _Y_ = _ti/_ (1 _−_ _y_ ) with _ti_ = _t_ [cl] _i_ [(] _[ι]_ [)] _[>]_ [0,] [and] [log] _[ y]_ _[≤−]_ [(1] _[ −]_ _[y]_ [)] [gives] _[y][vh][−][Y]_ _[≤]_ _[e][−][t][i]_ _[≤]_ [1] _[/P]_ [80][(] _[t][i]_ [)]




_[u]_ _i_ = [+] _u_ _[h]_ +1 _[l]_ [(pt(] _[b][i]_ [))] _[ ≤]_ _[Y]_ [have] [mass] [at] [most] [�]



so _vh −_ _Y_ = _ti/_ (1 _−_ _y_ ) with _ti_ = _t_ [cl] _i_ [(] _[ι]_ [)] _[>]_ [0,] [and] [log] _[ y]_ _[≤−]_ [(1] _[ −]_ _[y]_ [)] [gives] _[y][vh][−][Y]_ _[≤]_ _[e][−][t][i]_ _[≤]_ [1] _[/P]_ [80][(] _[t][i]_ [)]

(Lemma A.1(4)). The admissible _u_ in the block ( _pi−_ 1 _, pi_ ] ([0 _, p_ 0] for _i_ = 0) are those with _u_ _≤_

_Pι −_ 1 _−_ _hι_ ( _pi_ ), and their number is _n_ [cl] _i_ [(] _[ι]_ [).] [Sum] [over] [the] [blocks.] 


_Pι −_ 1 _−_ _hι_ ( _pi_ ), and their number is _n_ [cl] _i_



13.3. **Row** **geometry** **of** **triangles.** For a triangle ∆and _l_ _∈_ Z put tip∆ = _l_ ∆ _−_ _S_ ∆ _/_ log 2 and
row∆( _l_ ) = _j_ ∆ + _λ_ ( _l −_ tip∆), the height at which the hypotenuse meets the left edge and the right
end of row _l_ . After a first passage over height _ω_ the fresh path lies a little above the top edge of
∆, about _ω/_ 4 to the right, while the rows of ∆widen by _λω_ over that height. Making explicit the

geometric steps of the proof of [9, Lemma 7.10], we show that large triangles met there have tips
at or above _l_ ∆ and corners in well-separated columns.


**Lemma** **13.6** (Rows of a triangle) **.** _Let_ ∆ _be a triangle and_ ( _j, l_ ) _∈P_ _with l ≤_ _l_ ∆ _._ _Then_ ( _j, l_ ) _∈_ ∆ _if_
_and_ _only_ _if_ _j_ ∆ _≤_ _j_ _≤_ row∆( _l_ ) _._ _Every_ ( _j, l_ ) _∈_ ∆ _satisfies_ _l ≥_ tip∆ _and_ ( _j −_ _j_ ∆) log 9 _≤_ ( _l_ _−_ tip∆) log 2 _._


_Proof._ Since _S_ ∆ _−_ ( _l_ ∆ _−_ _l_ ) log 2 = ( _l −_ tip∆) log 2, the third membership condition reads, as in [9,
(7.65)], ( _j −_ _j_ ∆) log 9 _≤_ ( _l −_ tip∆) log 2, that is, _j_ _≤_ row∆( _l_ ). With _j_ _≥_ _j_ ∆ it forces _l ≥_ tip∆. 

**Lemma** **13.7** (Tips of nearby triangles) **.** _Let_ ∆ = ∆ _[′]_ _be_ _members_ _of_ T _,_ _p ∈_ ∆ _and_ _ω_ = gap( _p_ ) _._ _Let_
( _j, l_ ) _∈_ ∆ _[′]_ _with_ _l_ ∆ _≤_ _l ≤_ _l_ ∆ + _W_ _and_ _|j −_ ( _j_ ( _p_ )+ _ω/_ 4) _| ≤_ _Y,_ _where_ _W, Y_ _≥_ 0 _and_ _Y_ + _λW_ +1 _≤_ _ωλ_ 0 _._
_Then_ tip∆ _′_ _≥_ _l_ ∆ _._


_Proof._ Suppose tip∆ _′_ _<_ _l_ ∆; as in the proof of [9, Lemma 7.10], we find a point in both triangles,
contradicting Proposition 9.13. Put _ȷ_ ¯ = row∆ _′_ ( _l_ ∆) _> j_ ∆ _′_ . By Lemma 13.6, _j_ _≤_ row∆ _′_ ( _l_ ) _≤_ _ȷ_ ¯ + _λW_ .
Let _j_ _[′]_ = min( _j, ⌊ȷ_ ¯ _⌋_ ); then _j_ ∆ _′_ _≤_ _j_ _[′]_ _≤_ _ȷ_ ¯, 0 _≤_ _j_ _−j_ _[′]_ _≤_ _λW_ +1, and ( _j_ _[′]_ _, l_ ∆) _∈_ ∆ _[′]_ as _l_ ∆ _≤_ _l ≤_ _l_ ∆ _′_ . On the
other hand _λ_ 0 _≤_ [1] 4 [, so] _[ Y]_ [ +] _[λW]_ [ +1] _[ ≤]_ _[ω/]_ [4; hence] _[ j][′]_ _[≥]_ _[j]_ [(] _[p]_ [)] _[ ≥]_ _[j]_ [∆] [and] _[ j][′]_ _[≤]_ _[j]_ [(] _[p]_ [)+(] [1] 4 [+] _[λ]_ [0][)] _[ω]_ [=] _[ j]_ [(] _[p]_ [)+] _[λω]_ [.]

Multiplying by log 9 and using the membership of _p_, ( _j_ _[′]_ _−j_ ∆) log 9 _≤_ ( _j_ ( _p_ ) _−j_ ∆) log 9+ _ω_ log 2 _≤_ _S_ ∆,
so ( _j_ _[′]_ _, l_ ∆) _∈_ ∆as well. 

For ∆ _∈_ T and reals S and _W_ _≥_ 0, the _anchor_ _set_ Anc(∆ _,_ S _, W_ ) _⊆_ Z consists of the _j_ ∆ _′_ of the
∆ _[′]_ _∈_ T with _S_ ∆ _′_ _≥_ S and _l_ ∆ _≤_ tip∆ _′_ _≤_ _l_ ∆ + _W_ .


**Lemma** **13.8** (Anchors are separated) **.** _Let_ ∆ _∈_ T _,_ _and_ _let_ _W_ _≥_ 0 _and_ S _>_ 0 _be_ _reals_ _with_
A = _b_ anS _−_ _W_ _−_ 1 _>_ 0 _._ _Distinct_ _elements_ _ζ_ _< ζ_ _[′]_ _of_ Anc(∆ _,_ S _, W_ ) _satisfy_ _ζ_ _[′]_ _−_ _ζ_ _> λ_ A _._


_Proof._ Let ∆ _[′]_ _,_ ∆ _[′′]_ define _ζ_ and _ζ_ _[′]_ ; they are distinct. As in the proof of [9, Lemma 7.10], we
compare their rows at the height [ˆ] _l_ = _l_ ∆ + _⌊_ S _/_ log 2 _⌋_ . Since _b_ an _<_ 1 _/_ log 2 (Lemma 13.15(4)),
_⌊_ S _/_ log 2 _⌋_ _>_ S _/_ log 2 _−_ 1 _>_ _W_, so tip∆ _′,_ tip∆ _′′_ _≤_ _l_ ∆ + _W_ _<_ [ˆ] _l_ and _l_ ∆ _′_ = tip∆ _′_ + _S_ ∆ _′/_ log 2 _≥_ [ˆ] _l_,
and likewise for ∆ _[′′]_ . By Lemma 13.6, ( _ζ_ _[′]_ _,_ [ˆ] _l_ ) _∈_ ∆ _[′′]_ ; if _ζ_ _[′]_ _≤_ row∆ _′_ ( [ˆ] _l_ ), then ( _ζ_ _[′]_ _,_ [ˆ] _l_ ) _∈_ ∆ _[′]_ as well,
contradicting Proposition 9.13. Hence _ζ_ _[′]_ _−_ _ζ_ _> λ_ ( [ˆ] _l −_ tip∆ _′_ ) _≥_ _λ_ (S _/_ log 2 _−_ 1 _−_ _W_ ) _> λ_ A. 

50 KENNY LAU


13.4. **The** **paid** **first** **passage.** In Tao’s argument the reward of the first passage above the top
edge is discarded. We keep it: the first passage then has total mass less than qmass at large gaps
(Lemma 13.13), which pays for most of the budget. For _v_ _∈P_ put H( _v_ ) = Q( _v_ ) _/_ w( _v_ ), and for a

black point _e_ with _ω_ = gap( _e_ ) define the _paid_ _first_ _passage_



F� _e_ ( _x_ ) = 
**f** _∈_ Π _ω_ : pt _|_ **f** _|_ ( **f** )= _x_



q( **f** ) _e_ _[−][z]_ [ Rw(] _[e,]_ **[f]** [;] _[|]_ **[f]** _[|]_ [)] _,_ P� _e_ ( _x,_ **b** ) = F� _e_ ( _x_ )q( **b** ) _._



As rewards are nonnegative, 0 _≤_ F [�] _e_ _≤_ F _ω_ by (12.2), so P [�] _e_ _≤_ P _e,ω_ .


**Lemma** **13.9** (Paid continuation) **.** _Let_ _e_ _be_ _black_ _and_ 1 _≤_ _L ≤_ _J._ _Then_



P� _e_ ( _a_ ) _e_ _[−][z]_ [ Rw] _L_ _[e]_ _−_ 1 [(] _[a]_ [)] Q( _yL_ _[e]_ [(] _[a]_ [))] _[.]_



Q( _e_ ) _≤_






_a_



_Proof._ By Lemma 11.12(2) and (12.1), H( _v_ ) = [�] _b_ [q][(] _[b]_ [)] _[e][−][z]_ [ rw(] _[v,b]_ [)][H][(] _[v]_ [ + pt(] _[b]_ [))] [for] [every] _[v]_ _[∈P]_ [,] [and]

iterating, H( _v_ ) = [�] **b** _∈_ B _[K]_ [ q][(] **[b]** [)] _[e][−][z]_ [ Rw(] _[v,]_ **[b]** [;] _[K]_ [)][H][(] _[v]_ **[b]** [)] [(Lemma] [12.2(1),(2)).] [Apply] [the] [one-step] [identity]



_Proof._ By Lemma 11.12(2) and (12.1), H( _v_ ) = [�]



iterating, H( _v_ ) = [�] **b** _∈_ B _[K]_ [ q][(] **[b]** [)] _[e][−][z]_ [ Rw(] _[v,]_ **[b]** [;] _[K]_ [)][H][(] _[v]_ **[b]** [)] [(Lemma] [12.2(1),(2)).] [Apply] [the] [one-step] [identity]

at _e_ and expand only the lists whose holds all end at height at most _l_ ( _e_ ) + _ω_ ; after _⌊ω/_ 4 _⌋_ + 1 steps
none remain (Lemma 12.2(3)), and the expanded terms are exactly the lists of Π _ω_ . As _e_ is black,
w( _e_ ) = 1, so Q( _e_ ) = [�] _x_ [F][�] _[e]_ [(] _[x]_ [)][H][(] _[e]_ [ +] _[ x]_ [).] [For] _[o]_ [ =] _[ e]_ [ +] _[ x]_ [,] [the] [iterated] [identity] [with] _[K]_ [=] _[ L]_ [and] [(12.1)]



w( _e_ ) = 1, so Q( _e_ ) = [�] _x_ [F][�] _[e]_ [(] _[x]_ [)][H][(] _[e]_ [ +] _[ x]_ [).] [For] _[o]_ [ =] _[ e]_ [ +] _[ x]_ [,] [the] [iterated] [identity] [with] _[K]_ [=] _[ L]_ [and] [(12.1)]

for the last hold give H( _o_ ) _≤_ [�] _[L]_ [ q][(] **[b]** [)] _[e][−][z]_ [ Rw(] _[o,]_ **[b]** [;] _[L][−]_ [1)][Q][(] _[o]_ **[b]** [),] [as] [I] _[≤]_ [1.] [Extending] **[b]** [to] _[J]_ [holds]



for the last hold give H( _o_ ) _≤_ [�] **b** _∈_ B _[L]_ [ q][(] **[b]** [)] _[e][−][z]_ [ Rw(] _[o,]_ **[b]** [;] _[L][−]_ [1)][Q][(] _[o]_ **[b]** [),] [as] [I] _[≤]_ [1.] [Extending] **[b]** [to] _[J]_ [holds]

changes neither factor (Lemma 12.2(1),(2)). 


13.5. **The** **paid** **mass** **of** **a** **long** **first** **passage.** A first passage over a long gap _ω_ first crosses
height _ω_ at a raw letter _c_, raw index _r_ and overshoot _o_ (Lemma 12.5). For _r_ _≤⌊_ 9 _ω/_ 32 _⌋_ the angles
at the crossing point and at the following raw positions of the same hold, up to height 17 above the
top edge, are determined by seventeen bits of the column-top residue up to a perturbation below
10 _[−]_ [6] ; the paid factors there are bounded by cost tables which are periodic in _r_, and averaging them
against the rows of raw-prefix masses gives the bound qmass.

**Lemma** **13.10** (Narrow envelopes) **.** _Let_ _U_ _[′]_ _be_ _the_ _envelope_ _table_ _with_ _U_ 1 _[′]_ _,_ 2 [=] [2] _[−]_ [16] _[and]_ _[the]_ _[other]_

_entries_

_s\t_ 2 3 4 5 6 7
1 _._ 333340 _._ 500010
2 _._ 707108 _._ 333337 _._ 353560
3 _._ 923880 _._ 577352 _._ 461943
4 _._ 980786 _._ 883638 _._ 604555
5 _._ 995185 _._ 970239 _._ 867542
6 _._ 998796 _._ 992518 _._ 965743 _._ 864601
7 _._ 868067
8 _._ 874299



_Then_ Φ _t_ (( _b_ + _β_ ) _/_ 2 _[s]_ ) _≤_ _U_ _[′]_



_Then_ Φ _t_ (( _b_ + _β_ ) _/_ 2 _[s]_ ) _≤_ _Us,t_ _[′]_ _[for]_ _[every]_ [(] _[s, t]_ [)] _[in]_ _[U]_ _[′][,]_ _[every]_ _[odd]_ _[b]_ _[and]_ _[every]_ _[real]_ _[|][β][|]_ _[≤]_ [10] _[−]_ [6] _[.]_ _[Put]_

_δc,o_ _[′]_ [= min] _[{][a][c,o]_ [[] _[U]_ _[′]_ []] _[/]_ [(] _[c][ −]_ [1)] _[,]_ [ 1] _[ −]_ [2] _[−]_ [16] _[}][;]_ _[then]_ [Φ][cap] _c_ (( _b_ + _β_ ) _/_ 2 _[o]_ ) _≤_ 1 _−_ _δc,o_ _[′]_ _[for]_ [3] _[ ≤]_ _[c][ ≤]_ [16] _[,]_ [1] _[ ≤]_ _[o][ ≤]_ _[c][.]_

_Proof._ For (1 _,_ 2), Φ2(( _b_ + _β_ ) _/_ 2) = _|_ sin( _πβ/_ 2) _|_ _≤_ [11] 7 _[·]_ [ 10] _[−]_ [6] _[<]_ [2] _[−]_ [16][.] [For] [the] [other] [pairs] [let] _[f]_ [=]

Φ [2][;] [then] _[|][f]_ _[′][|]_ _[≤]_ 4 [2] _π_ - [(2] _[j]_ _[−]_ [2] _[i]_ [)] _[<]_ _[L][s,t]_ [=] 13 [2] - [(2] _[j]_ _[−]_ [2] _[i]_ [),] [so] _[f]_ [((] _[b]_ [+] _[β]_ [)] _[/]_ [2] _[s]_ [)] _[≤]_ _[f]_ [(] _[b/]_ [2] _[s]_ [)] [+]



_c,o_ _[′]_ [= min] _[{][a][c,o]_ [[] _[U]_ _[′]_ []] _[/]_ [(] _[c][ −]_ [1)] _[,]_ [ 1] _[ −]_ [2] _[−]_ [16] _[}][;]_ _[then]_ [Φ][cap] _c_




[cap] _c_ (( _b_ + _β_ ) _/_ 2 _[o]_ ) _≤_ 1 _−_ _δ_ _[′]_



_c,o_ _[for]_ [3] _[ ≤]_ _[c][ ≤]_ [16] _[,]_ [1] _[ ≤]_ _[o][ ≤]_ _[c][.]_



_Proof._ For (1 _,_ 2), Φ2(( _b_ + _β_ ) _/_ 2) = _|_ sin( _πβ/_ 2) _|_ _≤_ [11]



Φ [2] _t_ [;] [then] _[|][f]_ _[′][|]_ _[≤]_ 4 _t_ [2] _π_ - _i<j<t_ [(2] _[j]_ _[−]_ [2] _[i]_ [)] _[<]_ _[L][s,t]_ [=] 13 _t_ [2] - _i<j<t_ [(2] _[j]_ _[−]_ [2] _[i]_ [),] [so] _[f]_ [((] _[b]_ [+] _[β]_ [)] _[/]_ [2] _[s]_ [)] _[≤]_ _[f]_ [(] _[b/]_ [2] _[s]_ [)] [+]

_Ls,t_ 10 _[−]_ [6] _/_ 2 _[s]_ . Bounding _f_ at the finitely many centres _b/_ 2 _[s]_, 1 _≤_ _b_ _<_ 2 _[s]_ odd, by the cosine bounds
of Lemma 12.9(2), the 20 exact comparisons with ( _U_ _[′]_ [)][2] [hold;] [the] [smallest] [margin] [is] [at] [(2] _[,]_ [ 4),]




[2] _t_ [;] [then] _[|][f]_ _[′][|]_ _[≤]_ 4 _t_ [2] _π_




- _i<j<t_ [(2] _[j]_ _[−]_ [2] _[i]_ [)] _[<]_ _[L][s,t]_ [=] 13 _t_ [2]



of Lemma 12.9(2), the 20 exact comparisons with ( _Us,t_ _[′]_ [)][2] [hold;] [the] [smallest] [margin] [is] [at] [(2] _[,]_ [ 4),]

where _f_ ( [1] [)] [=] [1] [and] [1] [+] [13] _[·]_ [23] _·_ [10] _[−]_ [6] _<_ 0 _._ 353560 [2] . The second claim follows from Lemma 12.7, as



where _f_ ( [1] [=] [1] [1] [13] _[·]_ [23] _·_ [10] _[−]_ [6] _<_ 0 _._ 353560 [2] . The second claim follows from Lemma 12.7, as

4 [)] 8 [and] 8 [+] 16 4
Φ [cap] _c_ = 2 _[−]_ [16] when Φ _c−_ 1 _<_ 2 _[−]_ [16] . 

**Lemma** **13.11** (Rows and residues) **.** _Let_ _l ≥_ 2 _and_ _put_ R _l_ ( _r_ ) = R( _r −_ 1 _, l_ ) _for_ _r_ _≥_ 1 _,_ _so_ R _l_ (1) = 0 _,_
R _l_ ( _r_ ) = - _l−_ 1 �2 _−l_ _for_ _r_ _≥_ 2 _and_ - _r_ [R] _[l]_ [(] _[r]_ [) =] [1] _[.]_




[cap] _c_ = 2 _[−]_ [16] when Φ _c−_ 1 _<_ 2 _[−]_ [16] . 


�2 _lr−−_ 13�2 _−l_ _for_ _r_ _≥_ 2 _and_ - _r_ [R] _[l]_ [(] _[r]_ [) =] [1] 4



4 _[.]_


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 51


(1) _If_ _ω_ _≥_ 680 _and_ _ω −_ 127 _≤_ _l_ _≤_ _ω,_ _then_ [�] _r>⌊_ 9 _ω/_ 32 _⌋_ [R] _[l]_ [(] _[r]_ [)] _[≤]_ _[e][−]_ [2] _[ω/]_ [289] _[,]_ _[which]_ _[is]_ _[at]_ _[most]_ [37] _[/ω]_

_for_ _ω_ _≥_ 1129 _._
(2) 9 [2][14] _≡_ 1 (mod 2 [17] ) _,_ _and_ _every_ _odd_ _M_ _is_ _≡_ 9 _[a]_ _s_ (mod 2 [17] ) _for_ _some_ 0 _≤_ _a_ _<_ 2 [14] _and_



_s ∈{_ 1 _,_ 3 _,_ 5 _,_ 7 _},_ _s ≡_ _M_ (mod 8) _._
(3) _For_ _L_ = 2 [14] _and_ f : N _→_ [0 _,_ 1] _of_ _period_ _L,_ [�]



(3) _For_ _L_ = 2 [14] _and_ f : N _→_ [0 _,_ 1] _of_ _period_ _L,_ [�] _r_ [R] _[l]_ [(] _[r]_ [)][f][(] _[r]_ [)] _[ ≥]_ 41 _L_ - _a<L_ [f][(] _[a]_ [)] _[ −]_ [8192] _[e][−]_ [(] _[l][−]_ [1)] _[/]_ [2][29] _[.]_

(4) _Let_ f : N _→_ [0 _,_ 1] _have_ _period_ _L ≥_ 1 _,_ _mean_ _µ,_ _and_ range _D_ = max _k≤L Q_ ( _k_ ) _−_ min _k≤L Q_ ( _k_ ) _,_



_j<k_ [(][f][(] _[j]_ [)] _[ −]_ _[µ]_ [)] _[.]_ _[Then]_ _[|]_ [ �] _[u]_ _k_ = [+] _u_ _[t][−]_ [1]



_Q_ ( _k_ ) = [�]



_k_ = _u_ f( _k_ ) _−_ _tµ| ≤_ _D_ _for_ _all_ _u, t ∈_ N _,_ _and_ _for_ _a ∈_ N _,_






_r≥_ 1



_D_

R _l_ ( _r_ )f( _r_ + _a_ ) _≥_ _[µ]_ 4 _[−]_ ~~�~~ 2(3 _l −_ 1) _[.]_



_If_ _moreover_ _N_ _≥_ 1 _,_ d _≥_ _N_ _,_ _Z_ _⊆_ Z _has_ _pairwise_ _distances_ _at_ _least_ d _and_ _V_ = _{ζ_ + _i_ : _ζ_ _∈_

_Z,_ 0 _≤_ _i < N_ _},_ _then_




- 1 [1]

~~�~~ 2(3 _l −_ 1) [+] 4d






_r∈V_



�� _[−]_ [2]

R _l_ ( _r_ )f( _r_ + _a_ ) _≤_ ( _µN_ + _D_ ) 1 + _[N]_

d




_._



_Proof._ (1) The omitted part is at most [1]



_Proof._ (1) The omitted part is at most _[≥]_ [2] _[ ⌊]_ [9] _[ω/]_ [32] _[⌋−]_ [1)] [for] _[X]_ [binomial] [with] [parameters]

2 [P][(] _[X]_
_l_ _−_ 1 _,_ [1] [;] [the] [threshold] [exceeds] [the] [mean] [by] [at] [least] _ω_ _[−]_ [5] _[≥]_ _ω_ [,] [and] [Hoeffding’s] [inequality]



_l_ _−_ 1 _,_ [1] [the] [threshold] [exceeds] [the] [mean] [by] [at] [least] _ω_ _ω_ [and] [Hoeffding’s] [inequality]

2 [;] 16 _[−]_ 2 [5] _[≥]_ 17 [,]
(Lemma 10.11) gives 2 _e_ _[−]_ [2] _[ω/]_ [289] . Then _e_ _[y]_ _≥_ _y_ [2] _/_ 2 gives the second bound. (2) By induction, 2 _[j]_ [+3]

exactly divides 9 [2] _[j]_ _−_ 1; so 9 has order 2 [14] modulo 2 [17], and its powers times _s_ are the 2 [14] residues
_≡_ _s_ (mod 8). (3) _r_ _≡_ _a_ (mod _L_ ) if and only if 2 _r −_ 3 _≡_ 2 _a −_ 3 (mod 2 _L_ ), so the mass of a class
is [1] _[≡]_ [2] _[a][ −]_ [3] [(mod] [2][15][)),] [and] [by] [orthogonality] [of] [the] [characters] [of] [Z] _[/]_ [2][15] [and] _[|]_ [ cos(] _[πk/m]_ [)] _[| ≤]_

[P][(] _[X]_



is [1] _[≡]_ [2] _[a][ −]_ [3] [(mod] [2][15][)),] [and] [by] [orthogonality] [of] [the] [characters] [of] [Z] _[/]_ [2][15] [and] _[|]_ [ cos(] _[πk/m]_ [)] _[| ≤]_

2 [P][(] _[X]_
cos( _π/m_ ) _≤_ _e_ _[−]_ [2] _[/m]_ [2] this is within [1] _[e][−]_ [(] _[l][−]_ [1)] _[/]_ [2][29] [of 1] _[/]_ [(4] _[L]_ [);] [sum over the classes.] [(4)] _[ Q]_ [(] _[k]_ [ +] _[L]_ [) =] _[ Q]_ [(] _[k]_ [),]



cos( _π/m_ ) _≤_ _e_ _[−]_ [2] _[/m]_ [2] this is within [1] [of 1] _[/]_ [(4] _[L]_ [);] [sum over the classes.] [(4)] _[ Q]_ [(] _[k]_ [ +] _[L]_ [) =] _[ Q]_ [(] _[k]_ [),]

2 _[e][−]_ [(] _[l][−]_ [1)] _[/]_ [2][29]
so the interval sum is _Q_ ( _u_ + _t_ ) _−_ _Q_ ( _u_ ). The binomial coefficients are unimodal, so every level
set _{_ R _l_ _≥_ v _}_, v _>_ 0, is an interval of integers, and R _l_ = [�] _i_ [(][v] _[i]_ _[−]_ [v] _[i][−]_ [1][)] **[1]** _[I]_ _i_ [over] [the] [distinct] [values]



set _{_ R _l_ _≥_ v _}_, v _>_ 0, is an interval of integers, and R _l_ = [�] _i_ [(][v] _[i]_ _[−]_ [v] _[i][−]_ [1][)] **[1]** _[I]_ _i_ [over] [the] [distinct] [values]

0 = v0 _<_ v1 _<_ _· · ·_ ; here [�] _i_ [(][v] _[i]_ _[−]_ [v] _[i][−]_ [1][)] _[|][I][i][|]_ [=] [1] 4 [and] [�] _i_ [(][v] _[i]_ _[−]_ [v] _[i][−]_ [1][)] [=] [max][ R] _[l]_ _[≤]_ [(2(3] _[l]_ _[−]_ [1))] _[−]_ [1] _[/]_ [2]

(Lemma 10.11). Apply the interval bound on each _Ii_ . For the second inequality, an interval of _k_

integers meets at most 1 + ( _k_ + _N_ _−_ 2) _/_ d of the blocks of _V_, and each intersection carries at most
_µN_ + _D_ . 

For the cost tables, the retained factors along the final hold are bounded as follows. For _h_ _≥_ 1
and real _X_ define, by downward recursion, the _future_ _cost_ cf _h_ ( _X_ ) = 1 for _h ≥_ 15 and, for _h ≤_ 14,




[1] 4 [and] [�] _i_ [(][v] _[i]_ _[−]_ [v] _[i][−]_ [1][)] [=] [max][ R] _[l]_ _[≤]_ [(2(3] _[l]_ _[−]_ [1))] _[−]_ [1] _[/]_ [2]




- _X_
2 _[h]_ [+] _[d]_



�cf _h_ + _d_ (9 _X_ ) _d_ _∈{/_ 4 _,_ 5 _},_ _h_ + _d ≤_ 15 _,_
1 otherwise,




_,_



cf _h_ ( _X_ ) = 1 _−_



17 _−h_



_d_ =2




  
q( _d_ ) 1 _−_ Φ [cap] _d_





_·_



with Lipschitz constant L _h_ = 2 _[−][h]_ [ �][17] _d_ =3 _[−][h]_




[17] _d_ =3 _[−][h]_ [q][(] _[d]_ [)] _[ℓ][d]_ [2] _[−][d]_ [+9][ �]




[cap] _c_ ( _X/_ 2 _[o]_ )cf _o_ (9 _X_ ) otherwise. Let cf [+] _h_



with Lipschitz constant L _h_ = 2 _[h]_ [ �] _d_ =3 [q][(] _[d]_ [)] _[ℓ][d]_ [2] _[d]_ [+9][ �] _d/∈{_ 4 _,_ 5 _}, d≤_ 15 _−h_ [q][(] _[d]_ [)][L] _[h]_ [+] _[d]_ [(][L] _[h]_ [= 0 for] _[ h][ ≥]_ [15);]

put xc _c,o_ ( _X_ ) = Φ [cap] _c_ ( _X/_ 2 _[o]_ ) for _c ∈{_ 4 _,_ 5 _}_ and xc _c,o_ ( _X_ ) = Φ [cap] _c_ ( _X/_ 2 _[o]_ )cf _o_ (9 _X_ ) otherwise. Let cf [+][(] _[X]_ [)]




[cap] _c_ ( _X/_ 2 _[o]_ ) for _c ∈{_ 4 _,_ 5 _}_ and xc _c,o_ ( _X_ ) = Φ [cap] _c_



put xc _c,o_ ( _X_ ) = Φ _c_ ( _X/_ 2 ) for _c ∈{_ 4 _,_ 5 _}_ and xc _c,o_ ( _X_ ) = Φ _c_ ( _X/_ 2 )cf _o_ (9 _X_ ) otherwise. Let cf _h_ [(] _[X]_ [)]

be defined by the same recursion for integers _X_ with Φ [cap] replaced by _U_ (Lemma 12.9(2), cosine
bounds rounded up on the mesh 10 _[−]_ [18] ) and each value rounded up on the mesh 10 _[−]_ [8] . For 2 _≤_ _c ≤_ 16,
1 _≤_ _o_ _≤_ _c_ and odd _m_, the _cost_ _table_ ct _c,o_ ( _m_ ) is the least of: 1; if _c_ _≥_ 3, 1 _−_ _δc,o_ _[′]_ [and] _[U]_ _[c]_ [(] _[m/]_ [2] _[o]_ [) +]
�108 _·_ 10 _−_ 6 _ℓc_ 2 _−o_ - 10 _−_ 8; and, if _c_ _∈{/_ 4 _,_ 5 _}_, �10 [8] _U_ _c_ ( _m/_ 2 _[o]_ )cf [+] _o_ [(9] _[m]_ [)] - 10 _[−]_ [8] + �102( _ℓc_ 2 _−o_ + 9L _o_ )� 10 _−_ 8.

All arguments of _U_ are multiples of 2 _[−]_ [17], so ct _c,o_ ( _m_ ) depends only on _m_ mod 2 [17] . For _s ∈{_ 1 _,_ 3 _,_ 5 _,_ 7 _}_
let _µc,o,s_ and rg _c,o,s_ be the mean and the range, in the sense of Lemma 13.11(4), of the sequence
_k_ _�→_ ct _c,o_ (9 _[k]_ _s_ ) of period 2 [14], and put




- 10 _[−]_ [8] + �102( _ℓc_ 2 _−o_ + 9L _o_ )� 10 _−_ 8.



S [h] _s_ [=]



16



_c_ =2



16



_c_ =2



q( _c_ )



_c_



_o_ =1



(1 _−_ _µc,o,s_ ) _,_ D [h] _s_ [=]



q( _c_ )



_c_



_o_ =1



rg _c,o,s._



**Lemma** **13.12** (Cost of an early crossing) **.**


52 KENNY LAU


(1) _Let_ _e_ _be_ _black_ _with_ _ω_ = gap( _e_ ) _≥_ 224 _,_ _let_ _e_ ˆ = ( _j_ ( _e_ ) _, l∗_ ( _e_ )) _and_ _N_ = 3 _[n]_ _ϑ_ (ˆ _e_ ) _,_ _and_ _let_ _M_ 0 _be_

_odd_ _with_ 2 [17] _|_ 3 _[n]_ _M_ 0 + _N_ _._ _For_ 2 _≤_ _c ≤_ 16 _,_ 1 _≤_ _o ≤_ _c_ _and_ 1 _≤_ _r_ _≤⌊_ 9 _ω/_ 32 _⌋,_




   - q( **f** ) _e_ _[−][z]_ [ Rw(] _[e,]_ **[f]** [;] _[|]_ **[f]** _[|]_ [)] _≤_ q( _c_ )R( _r −_ 1 _, ω_ + _o −_ _c_ ) ct _c,o_ (9 _[r]_ _M_ 0) _._

**f** _∈Xω_ ( _c,o,r_ )


(2) _The_ _aggregates_ _are_



(S [h]




[h] _s_ _[,]_ [ D][h] _s_



_s_ [) =]









- 149160843578876007 [90751350494755481] - _,_ _s ∈{_ 1 _,_ 7 _},_
53687091200000000 _[,]_ 21474836480000000

- 319022353342658719 [258514465939645767] - _,_ _s ∈{_ 3 _,_ 5 _}._
107374182400000000 _[,]_ 53687091200000000







_Proof._ (1) By Lemma 9.14(c), _N_ is odd and _|ϑ_ (ˆ _e_ ) _| ≤_ _ε_ 2 _[−][ω]_ . Residue transport as in Lemma 12.13(1)
gives _ϑ_ ( _j_ ( _e_ )+ _s_ _[′]_ _, l∗_ ( _e_ )+ _h_ ) _≡_ 9 _[s][′]_ ( _M_ 0 + _ϑ_ (ˆ _e_ )) _/_ 2 _[h]_ for _s_ _[′]_ _≥_ 0, 0 _≤_ _h ≤_ 17. Put _x_ = 9 _[r]_ ( _M_ 0 + _ϑ_ (ˆ _e_ )); then
_|_ 9 _[r]_ _ϑ_ (ˆ _e_ ) _| ≤_ 2 [16] _[r/]_ [5] _ε_ 2 _[−][ω]_ _<_ 2 _[−][ω/]_ [10] _<_ 10 _[−]_ [6] . By Lemma 12.5(2), a list of _Xω_ ( _c, o, r_ ) has raw word **a** _c_ **s** .
The crossing point _e_ +( _r, ω_ + _o_ ) and the points of the next raw letters **s** 1 _,_ **s** 2 _, . . ._ up to height 15 above
_l∗_ ( _e_ ) (at most seven of them, as raw letters are at least 2) lie within raw index _⌊_ 9 _ω/_ 32 _⌋_ +7 _≤_ _fω_ of _e_,
hence have _j_ _≤_ _J_ (Lemma 9.14). Their factors are therefore at most Φ [cap] ( _x/_ 2 _[o]_ ), Φ [cap] **s** [(9] _[x/]_ [2] _[o]_ [+] **[s]** [1][), . . .,]




[cap] _c_ ( _x/_ 2 _[o]_ ), Φ [cap] **s** 1



hence have _j_ _≤_ _J_ (Lemma 9.14). Their factors are therefore at most Φ [cap] _c_ ( _x/_ 2 _[o]_ ), Φ [cap] **s** 1 [(9] _[x/]_ [2] _[o]_ [+] **[s]** [1][), . . .,]

the last retained one being at height at most 17. Discarding the other rewards and summing over **s**
with the hold-word masses gives, by induction on the height, at most q( _c_ )R( _r −_ 1 _, ω_ + _o_ _−_ _c_ )xc _c,o_ ( _x_ ).
It remains to show xc _c,o_ ( _m_ + _β_ ) _≤_ ct _c,o_ ( _m_ ) for _m_ = 9 _[r]_ _M_ 0 and _|β|_ _≤_ 10 _[−]_ [6] . The value 1 and the
packet value hold by Lemma 13.10; the direct value by Lemma 12.9(1),(2); and the joint value
because xc _c,o_ is a product of two [0 _,_ 1]-valued factors with Lipschitz constants _ℓc_ 2 _[−][o]_ and 9L _o_ (by
induction, as in Lemma 12.13(4)), and cf _h_ _≤_ cf [+] _h_ [(by] [induction).]



induction, as in Lemma 12.13(4)), and cf _h_ _≤_ cf _h_ [(by] [induction).]

(2) This is a finite computation in exact rational arithmetic. The cosine bounds are needed only at
the 2 [16] +1 turns _j/_ 2 [17], 0 _≤_ _j_ _≤_ 2 [16] ; the arrays cf [+] _h_ [, 14] _[ ≥]_ _[h][ ≥]_ [1, on the 2][16] [odd residues modulo 2][17]

are computed in decreasing order of _h_ ; then the 135 tables ct _c,o_ on the odd residues (131050 distinct
direct values and 8126464 distinct joint values), and the 540 orbit sequences ct _c,o_ (9 _[k]_ _s_ mod 2 [17] ),
_k_ _<_ 2 [14], which give _µc,o,s_, rg _c,o,s_ and the four pairs displayed. 

**Lemma** **13.13** (Paid mass of a long first passage) **.** _Let_ _e_ _be_ _black_ _and_ _ω_ = gap( _e_ ) _._ _If_ _ω_ _≥_ 2 [34] _,_ _then_

- _x_ [F][�] _[e]_ [(] _[x]_ [)] _[ <]_ [ q][mass] [=] 125000 [38177] _[.]_ _[If]_ _[ω]_ _[≥]_ [4096] _[,]_ _[then]_ [�] _x_ [F][�] _[e]_ [(] _[x]_ [)] _[ < b][∗]_ _[(Definition]_ _[A.2).]_




[+] _h_ [, 14] _[ ≥]_ _[h][ ≥]_ [1, on the 2][16] [odd residues modulo 2][17]



**Lemma** **13.13** (Paid mass of a long first passage) **.** _Let_ _e_ _be_ _black_ _and_ _ω_ = gap( _e_ ) _._ _If_ _ω_ _≥_ 2 [34] _,_ _then_

- _x_ [F][�] _[e]_ [(] _[x]_ [)] _[ <]_ [ q][mass] [=] 125000 [38177] _[.]_ _[If]_ _[ω]_ _[≥]_ [4096] _[,]_ _[then]_ [�] _x_ [F][�] _[e]_ [(] _[x]_ [)] _[ < b][∗]_ _[(Definition]_ _[A.2).]_

_Proof._ Choose _M_ 0 as in Lemma 13.12(1) and _s, a_ with _M_ 0 _≡_ 9 _[a]_ _s_ (mod 2 [17] ) (Lemma 13.11(2)), and
put _r_ ¯ = _⌊_ 9 _ω/_ 32 _⌋_ . By Lemma 12.5, the classes _Xω_ ( _c, o, r_ ) partition Π _ω_ with masses q( _c_ )R( _r −_ 1 _, ω_ +

_o −_ _c_ ) of total 1. Bounding the discount by 1 outside 2 _≤_ _c_ _≤_ 16, _r_ _≤_ _r_ ¯, and by Lemma 13.12(1)
there,



_r_ ¯



_r_ =1



_c_



_o_ =1






_x_



F� _e_ ( _x_ ) _≤_ 1 _−_



16

- q( _c_ )


_c_ =2



R( _r −_ 1 _, lc,o_ )�1 _−_ ct _c,o_ (9 _r_ + _as_ )� _,_ _lc,o_ = _ω_ + _o −_ _c._



Each row _l_ = _lc,o_ lies in [ _ω_ _−_ 15 _, ω_ ]. If _ω_ _≥_ 2 [34], Lemma 13.11(3),(1) bound each inner sum
below by [1] [(1] _[ −]_ _[µ][c,o,s]_ [)] _[ −]_ _[E]_ [with] _[E]_ [=] [8192(] [3] [)][31][ + 37] _[/]_ [2][34] [(as] _[e][−]_ [(] _[l][−]_ [1)] _[/]_ [2][29] _[≤]_ _[e][−]_ [31] _[<]_ [(] [3] [)][31][),] [so,] [with]



below by [1] [with] _[E]_ [=] [8192(] [3] [(as] _[e][−]_ [(] _[l][−]_ [1)] _[/]_ [2][29] _[≤]_ _[e][−]_ [31] _[<]_ [(] [3] [so,] [with]

4 [(1] _[ −]_ _[µ][c,o,s]_ [)] _[ −]_ _[E]_ 8 [)][31][ + 37] _[/]_ [2][34] 8 [)][31][),]
�16 _c_ =2 _[c]_ [ q][(] _[c]_ [) =] 16384 [65459] _[≤]_ [4,]



16384 _[≤]_ [4,]

   


F� _e_ ( _x_ ) _≤_ 1 _−_ [S] _s_ [h] _[<]_ [38177]
4 [+ 4] _[E]_ 125000



_x_



by Lemma 13.12(2) and exact arithmetic. If _ω_ _≥_ 4096, Lemma 13.11(4) (with f( _k_ ) = 1 _−_ ct _c,o_ (9 _[k]_ _s_ ),
of mean 1 _−_ _µc,o,s_ and range rg _c,o,s_ ) and (1) give instead






_x_



F� _e_ ( _x_ ) _≤_ 1 _−_ [S] _s_ [h] ~~�~~ D [h] _s_ [65459] _[≤]_ [1] _[ −]_ [S] _s_ [h] [D] _s_ [h] 65459 _[,]_
4 [+] 2(3 _ω −_ 46) [+] 16384 _[e][−]_ [2] _[ω/]_ [289] 4 [+] 156 [+] 16384 _·_ 2 [40]



using 2(3 _ω −_ 46) _≥_ 156 [2] and _e_ [28] _>_ 2 [40] ; the right side is 0 _._ 33250 _. . ._ for _s_ _∈{_ 1 _,_ 7 _}_ and 0 _._ 28808 _. . ._
for _s ∈{_ 3 _,_ 5 _}_, both below _b∗_ . 

EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 53


13.6. **Deviations,** **the initial filter and the packing estimate.** Outside a small deviation event
the first passage and the next holds stay close to their typical displacements, so a visit to a large
triangle pins the column of the first passage near an anchor (Lemma 13.17), and the anchors are
sparse. The allowances below are affine in the number _v_ of holds; their slopes are chosen so that the
generating functions of Lemma 13.15(3) control the deviations along the whole schedule at once.



**Definition** **13.14** (Case 3 allowances) **.** For each index the allowances are _X_ [o]



_ι_ [l][(] _[v]_ [) =] _[ X]_ _ι_ [l]



_ι_ [l][(0)+] _[s]_ [v] _ι_



**Definition** **13.14** (Case 3 allowances) **.** For each index the allowances are _Xι_ [,] _[ X]_ _ι_ [(] _[v]_ [) =] _[ X]_ _ι_ [(0)+] _[s]_ _ι_ _[v]_ [,]

_X_ [d][(] _[v]_ [) =] _[ X]_ [d][(0) +] _[ s]_ [d] _[v/]_ [4] [and] _[W][ι]_ [(] _[v]_ [) =] _[ X]_ [o] [+] _[ X]_ [l][(] _[v]_ [),] [with] [the] [following] [constants:]



_ι_ [d][(] _[v]_ [) =] _[ X]_ _ι_ [d]



_ι_ [d][(0) +] _[ s]_ _ι_ [d]




[d] _ι_ _[v/]_ [4] [and] _[W][ι]_ [(] _[v]_ [) =] _[ X]_ _ι_ [o]



_ι_ [o] [+] _[ X]_ _ι_ [l]



_ι_ [o][,] _[ X]_ _ι_ [l]



_ι_ [(] _[v]_ [),] [with] [the] [following] [constants:]



_ι_ _X_ [o]



_ι_ [o] _Xι_ [l]



_ι_ [l][(0)] _s_ [v] _ι_




[v] _ι_ _yι_ [v]



_ι_ [v] _Xι_ [d]



_ι_ [d][(0)] _s_ [d] _ι_



_ι_ _ι_ _ι_ _ι_ _ι_ _ι_

- 194 1503 6579 169 131 257
500 168 2000
b 182 1174 1653 144 102 383
125 143 2500
_ι_ _b_ [d] _H_ [pk] _y_ [cl] _v_ [cl]




[d] _ι_ _Hι_ [pk]



_ι_ [pk] _yι_ [cl]



_ι_ [cl] _vι_ [cl]



_ι_ _ι_ _ι_ _ι_

                 - 51 35 8191 1279
50 8192 100
b 43 33 255 25
42 256 2
The common constants are _b_ an = [12500000000] [,] [q][pack] [=]



The common constants are _b_ an = [12500000000] 8664339757 [,] [q][pack] [=] [1527079] 5000000 [and] [Γ][pk] [=] [2113] 500 [.] [For] [0] _[≤]_ _[i]_ _[<]_ _[r][ι]_

put A _i_ = _b_ an _Si_ _−_ _Wι_ ( _pi_ ) _−_ 1, B _i_ = 2 _Xι_ [d][(] _[p][i]_ [) +] [8] _[W][ι]_ [(] _[p][i]_ [) + 1,] [C] _[i]_ [=] [127] [(2] _[X]_ _ι_ [d][(] _[p][i]_ [) + 1) +] _[ W][ι]_ [(] _[p][i]_ [)] [and]



put A _i_ = _b_ an _Si_ _−_ _Wι_ ( _pi_ ) _−_ 1, B _i_ = 2 _Xι_ [d][(] _[p][i]_ [) +] 25 [8] _[W][ι]_ [(] _[p][i]_ [) + 1,] [C] _[i]_ [=] [127] 40 [(2] _[X]_ _ι_ [d][(] _[p][i]_ [) + 1) +] _[ W][ι]_ [(] _[p][i]_ [)] [and]

r _i_ = [127] [(][B] _[i]_ [ +] _[ H]_ _ι_ [pk][)] _[/]_ [A] _[i]_ [.]



40 [(][B] _[i]_ [ +] _[ H]_ _ι_ [pk][)] _[/]_ [A] _[i]_ [.]



_ι_ [d][(] _[p][i]_ [) +] 25 [8]



**Lemma** **13.15** (Gates for the allowances) **.**



(1) _If_ _v_ _< Vι_ _and_ _ω_ _≥_ Ω _ι,_ _then_ 32 _ω_ [+] _[ X]_ _ι_ [d][(] _[v]_ [) +] [1] 4



(1) _If_ _v_ _< Vι_ _and_ _ω_ _≥_ Ω _ι,_ _then_ 32 _ω_ [+] _[ X]_ _ι_ [d][(] _[v]_ [) +] [1] 4 _[X]_ _ι_ [l][(] _[v]_ [) +] _[ λW][ι]_ [(] _[v]_ [) + 1] _[ ≤]_ _[ωλ]_ [0] _[.]_

(2) _For_ 0 _≤_ _i < rι,_ A _i_ _>_ 0 _and_ B _i_ + _Hι_ [pk] _≤_ [5] [A] _[i][.]_



_ι_ [pk] _≤_ [5]



(2) _For_ 0 _≤_ _i < rι,_ A _i_ _>_ 0 _and_ B _i_ + _Hι_ _≤_ 16 [A] _[i][.]_

(3) V( _y_ [cl][)] _[<]_ [(] _[y]_ [cl][)] _[v]_ _ι_ [cl] _,_ G(1 _, y_ [v][)] _[<]_ [(] _[y]_ [v][)] _[s]_ _ι_ [v] _,_ _and_ G(( _b_




[d] _ι_ [)][4] _[ς]_ _[,]_ [ (] _[b]_ _ι_ [d]



_ι_ [cl][)] _[v]_ _ι_ [cl]



_ι_ [v][)] _[<]_ [(] _[y]_ _ι_ [v]




[d] _ι_ [)] _[s]_ _ι_ [d]



_ι_ [v][)] _[s]_ _ι_ [v]




[d] _ι_ [)] _[−][ς]_ [)] _[<]_ [(] _[b]_ [d] _ι_



_ι_ _for_ _ς_ = _±_ 1 _;_ _and_ _v_ [cl]



_ι_ [cl][)] _[<]_ [(] _[y]_ _ι_ [cl]



_ι_ _,_ G(1 _, y_ [v]



_ι,_ _and_ G(( _b_ [d]



(3) V( _yι_ [)] _[<]_ [(] _[y]_ _ι_ [)] _ι_ _,_ G(1 _, yι_ [)] _[<]_ [(] _[y]_ _ι_ [)] _ι,_ _and_ G(( _bι_ [)] _[,]_ [ (] _[b]_ _ι_ [)] [)] _[<]_ [(] _[b]_ _ι_ [)] _ι_ _for_ _ς_ = _±_ 1 _;_ _and_ _vι_ _[α][ι]_ _[>]_

13
9 _[.]_
(4) _b_ an _<_ 1 _/_ log 2 _._



_Proof._ (1) The allowances increase with _v_, _λ <_ 25 [8] [and] _[ λ]_ [0] _[≥]_ 16 [1] [, so the left side is at most] 32 _[ω]_ [+8] _[V][ι]_ _[≤]_

364 _ω_ [provided] _[X]_ _ι_ [d][(] _[V]_ [ )] [+] [1] 4 _[X]_ _ι_ [l][(] _[V]_ [ )] [+] 258 _[W][ι]_ [(] _[V]_ [ )] [+] [1] _[≤]_ [8] _[V]_ [at] _[V]_ [=] _[V][ι]_ [;] [this] [affine] [inequality] [holds] [as]



_Proof._ (1) The allowances increase with _v_, _λ <_ [8]



364 _ω_ [provided] _[X]_ _ι_ [d][(] _[V]_ [ )] [+] [1] 4 _[X]_ _ι_ [l][(] _[V]_ [ )] [+] 258 _[W][ι]_ [(] _[V]_ [ )] [+] [1] _[≤]_ [8] _[V]_ [at] _[V]_ [=] _[V][ι]_ [;] [this] [affine] [inequality] [holds] [as]

_Vι_ _≥_ 2 [18], and Ω _ι_ _≥_ 512 _Vι_ (Lemma A.4); so the left side is at most 16 _ω_ _[≤]_ _[ωλ]_ [0][.] [(2)] [is] [an] [exact]
evaluation at the _rι_ schedule positions. (3) By Lemma 10.8(4) these generating functions are
explicit rationals: V( [8191] [)] [=] 6187886789300271379243896831 [,] [V][(] [255] [)] [=] 178454632614069375 [,] [G][(1] _[,]_ [169] [)] [=]



explicit rationals: V( [8191] [=] 6187886789300271379243896831 [V][(] [255] [=] 178454632614069375 [G][(1] _[,]_ [169] [=]

8192 [)] 6197558195857188412641546239 [,] 256 [)] 187461831868810367 [,] 168 [)]
9577713826824949 [G][(1] _[,]_ [144] [=] [97132784504832] [and] [G] [at] [the] [four] [drift-free] [points] [is] [106892500] [393435063]
8858255458075381 [,] 143 [)] 88581797925983 [,] 106627249 [,] 392435263
( _ι_ = o), [45463572] [,] [164732957] [(] _[ι]_ [ = b).] [Raising] [to] [the] [denominators] [of] [the] [exponents] [turns] [each] [claim]



( _ι_ = o), [45463572] [164732957] [Raising] [to] [the] [denominators] [of] [the] [exponents] [turns] [each] [claim]

45304601 [,] 164140421 [(] _[ι]_ [ = b).]
into an exact integer comparison. Finally [1279] _[·]_ 113 _[−]_ [13] [=] 743 [and] [25] _[·]_ 3 _[−]_ [13] [=] 1 [.] [(4)]



into an exact integer comparison. Finally [1279] 113 743 [25] 3 1 [(4)]

100 _[·]_ 1000 _[−]_ [13] 9 [=] 900000 [and] 2 _[·]_ 25 _[−]_ [13] 9 [=] 18 [.]

- _j≤_ 25 _[x][j][/j]_ [!] _[ >]_ [ 2] [at] _[x]_ [ = 1] _[/b]_ [an][,] [so] _[e]_ [1] _[/b]_ [an] _[>]_ [ 2.] 
For _ω_ _∈_ N and _v_ _≤_ _J_, the _deviation_ _event_ Dev _ω,v_ is the set of atoms ( _x,_ **b** ) with _l_ ( _x_ ) _−_ _ω_ _≥_ _Xι_ [o][,]

or _|j_ ( _x_ ) _−_ _ω/_ 4 _| ≥_ _ω/_ 32, or [�] _k≤v_ _[l]_ [(pt(] _[b][k]_ [))] _[ ≥]_ _[X]_ _ι_ [l][(] _[v]_ [),] [or] [max][1] _[≤][u][≤][v]_ _[|]_ [ �] _k≤u_ [(4] _[j][ −]_ _[l]_ [)(pt(] _[b][k]_ [))] _[| ≥]_ [4] _[X]_ _ι_ [d][(] _[v]_ [).]



For _ω_ _∈_ N and _v_ _≤_ _J_, the _deviation_ _event_ Dev _ω,v_ is the set of atoms ( _x,_ **b** ) with _l_ ( _x_ ) _−_ _ω_ _≥_ _Xι_ [o]



_k≤v_ _[l]_ [(pt(] _[b][k]_ [))] _[ ≥]_ _[X]_ _ι_ [l]



_k≤u_ [(4] _[j][ −]_ _[l]_ [)(pt(] _[b][k]_ [))] _[| ≥]_ [4] _[X]_ _ι_ [d]



_ι_ [l][(] _[v]_ [),] [or] [max][1] _[≤][u][≤][v]_ _[|]_ [ �]



or _|j_ ( _x_ ) _−_ _ω/_ 4 _| ≥_ _ω/_ 32, or [�] _k≤v_ _[l]_ [(pt(] _[b]_ [))] _[ ≥]_ _[X]_ _ι_ [(] _[v]_ [),] [or] [max][1] _[≤][u][≤][v]_ _[|]_ [ �] _k≤u_ [(4] _[j][ −]_ _[l]_ [)(pt(] _[b]_ [))] _[| ≥]_ [4] _[X]_ _ι_ [(] _[v]_ [).]

The _fresh_ _deviation_ _event_ Dev [fr] is the set of atoms for which some 1 _≤_ _u_ _≤_ min( _Vι_ _−_ 1 _, J_ ) has

- _k≤u_ _[l]_ [(pt(] _[b][k]_ [))] _[≥]_ _[X]_ _ι_ [l][(] _[u]_ [)] [or] _[|]_ [ �] _k≤u_ [(4] _[j]_ _[−]_ _[l]_ [)(pt(] _[b][k]_ [))] _[|]_ _[≥]_ [4] _[X]_ _ι_ [d][(] _[u]_ [).] [For] _[p]_ _[∈P]_ [and] [real] [S][,] [the] _[large-]_



_k≤u_ [(4] _[j]_ _[−]_ _[l]_ [)(pt(] _[b][k]_ [))] _[|]_ _[≥]_ [4] _[X]_ _ι_ [d]




- _k≤u_ _[l]_ [(pt(] _[b][k]_ [))] _[≥]_ _[X]_ _ι_ [l][(] _[u]_ [)] [or] _[|]_ [ �] _k≤u_ [(4] _[j]_ _[−]_ _[l]_ [)(pt(] _[b][k]_ [))] _[|]_ _[≥]_ [4] _[X]_ _ι_ [d][(] _[u]_ [).] [For] _[p]_ _[∈P]_ [and] [real] [S][,] [the] _[large-]_

_triangle_ _event_ Big _[p]_ [is] [the] [set] [of] [atoms] [with] _[y][p]_ [(] _[a]_ [)] _[ ∈]_ [∆for] [some] _[u][ ≤]_ _[v]_ [and] [∆] _[∈]_ [T] [with] _[S]_ ∆ _[≥]_ [S][.]



_ι_ [l][(] _[u]_ [)] [or] _[|]_ [ �]



_u_ _[p]_ [(] _[a]_ [)] _[ ∈]_ [∆for] [some] _[u][ ≤]_ _[v]_ [and] [∆] _[∈]_ [T] [with] _[S]_ ∆ _[≥]_ [S][.]




_[p]_ _v,_ S [is] [the] [set] [of] [atoms] [with] _[y]_ _u_ _[p]_



**Lemma** **13.16** (Mass of the deviation events) **.** _Let_ _p_ _∈P_ _and_ _ω_ _∈_ N _._ _If_ _ω_ _≥_ 2 [32] _,_ _the_ _atoms_ _with_
_l_ ( _x_ ) _−_ _ω_ _≥_ _X_ [o] _[or]_ _[|][j]_ [(] _[x]_ [)] _[ −]_ _[ω/]_ [4] _[|]_ _[≥]_ _[ω/]_ [32] _[have]_ [P] _[p,ω][-mass]_ _[at]_ _[most]_ [9(] [25] [)] _[X]_ _ι_ [o] + (2 _ω_ ) _[−]_ [1] _[/]_ [2] _._ _For_ _every_ _ω,_



_l_ ( _x_ ) _−_ _ω_ _≥_ _Xι_ [o] _[or]_ _[|][j]_ [(] _[x]_ [)] _[ −]_ _[ω/]_ [4] _[|]_ _[≥]_ _[ω/]_ [32] _[have]_ [P] _[p,ω][-mass]_ _[at]_ _[most]_ [9(] [25] 27 [)] _[X]_ _ι_ [o] + (2 _ω_ ) _[−]_ [1] _[/]_ [2] _._ _For_ _every_ _ω,_

P _p,ω_ (Dev [fr] ) _≤_ ( _yι_ [v][)] _[−][X]_ _ι_ [l][(0)] + 2( _b_ [d] _ι_ [)] _[−]_ [4] _[X]_ _ι_ [d][(0)] _._


_Proof._ The first-passage overshoot tail (Lemma 10.10, valid for _ω_ _≥_ 64) bounds the first condition
by 9( [25] _ι_ . The horizontal tail of the first passage (Lemma 10.14, with _u_ = _ω/_ 32 _≥_ 2) bounds the

27 [)] _[X]_ [o]
second by 4 _e_ _[−]_ [(] _[ω/]_ [32)][2] _[/]_ [(2(] _[ω][−]_ [4))] + 2 _e_ _[−][ω/]_ [8192] _≤_ 6 _e_ _[−][ω/]_ [8192], and with _x_ = _ω/_ 8192 _≥_ 2 [19], _e_ [2] _[x]_ _≥_ 2 _x_ [2] _≥_
2 [20] _x >_ 72 _·_ 8192 _x_, that is, 36 _e_ _[−]_ [2] _[x]_ _<_ (2 _ω_ ) _[−]_ [1] .



_ι_ [o] _[or]_ _[|][j]_ [(] _[x]_ [)] _[ −]_ _[ω/]_ [4] _[|]_ _[≥]_ _[ω/]_ [32] _[have]_ [P] _[p,ω][-mass]_ _[at]_ _[most]_ [9(] [25] 27



_ι_ [l][(0)] + 2( _b_ [d]



_ι_ [(0)] _._



_ι_ [v][)] _[−][X]_ _ι_ [l]




[d] _ι_ [)] _[−]_ [4] _[X]_ _ι_ [d]



_Proof._ The first-passage overshoot tail (Lemma 10.10, valid for _ω_ _≥_ 64) bounds the first condition
by 9( [25] [)] _[X]_ _ι_ [o] . The horizontal tail of the first passage (Lemma 10.14, with _u_ = _ω/_ 32 _≥_ 2) bounds the


54 KENNY LAU



For the second claim we use an _affine_ _barrier_ : for reals _X, y_ _>_ 0, _T_ _>_ 0, Λ _≥_ G( _X, y_ ) and _N_ _∈_ N,
the _η_ _[⊗][N]_ -mass of the **h** _∈P_ _[N]_ with _X_ _[j]_ [(] **[h]** [1][+] _[···]_ [+] **[h]** _[u]_ [)] _y_ _[l]_ [(] **[h]** [1][+] _[···]_ [+] **[h]** _[u]_ [)] _≥_ _T_ Λ _[u]_ for some _u_ _≤_ _N_ is at most
1 _/T_ . Indeed, split by the least such _u_ ; on that event the weight _X_ _[j]_ _y_ _[l]_ _/_ ( _T_ G _[u]_ ) of the first _u_ points
is at least 1, and the tilted measures _η_ _[⊗][u]_ ( **h** ) _X_ _[j]_ _y_ _[l]_ _/_ G( _X, y_ ) _[u]_ of these disjoint events, extended to _N_
points, sum to at most 1. By (13.1) the event depends only on the first min( _Vι −_ 1 _, J_ ) hold points.
For the vertical part, _l_ _≥_ _Xι_ [l][(] _[u]_ [)] [if] [and] [only] [if] [(] _[y]_ [v][)] _[l]_ _[≥]_ [(] _[y]_ [v][)] _[X]_ [l][(0)][((] _[y]_ [v][)] _[s]_ [v][)] _[u]_ [;] [apply] [the] [barrier] [with]

_X_ = 1, _T_ = ( _y_ [v] ) _[X]_ [l][(0)] and Lemma 13.15(3). For the drift-free part, _ς_ (4 _j −_ _l_ ) _≥_ 4 _Xι_ [d][(] _[u]_ [)] [if] [and] [only]

if (( _b_ [d] ) [4] _[ς]_ ) _[j]_ (( _b_ [d] ) _[−][ς]_ ) _[l]_ _≥_ ( _b_ [d] ) [4] _[X]_ [d][(0)] (( _b_ [d] ) _[s]_ [d] ) _[u]_ ; apply the barrier for _ς_ = _±_ 1. 

For _p ∈_ ∆ _∈_ T, _v_ _∈_ N and real S, the _anchor_ _columns_ are



_ι_ [l][(] _[v]_ [) +] _[ X]_ _ι_ [d]



_ι_ [(] _[v]_ [)]



_Kv,_ S =




- _ζ −_ _j_ ( _p_ ) + _i_ : _ζ_ _∈_ Anc(∆ _,_ S _, Wι_ ( _v_ )) _,_ _−Xι_ d [(] _[v]_ [)] _[ −]_ [1] 4




[1] 4 _[X]_ _ι_ [l][(] _[v]_ [)] _[ < i < λX]_ _ι_ [o]



_ι_ [o] [+] _[ λ]_ [0] _[X]_ _ι_ [l]




- _._



**Lemma** **13.17** (Outside the deviation event, large triangles sit at anchors) **.** _Let_ _p_ _∈_ ∆ _∈_ T _,_
_ω_ = gap( _p_ ) _,_ _v_ _≤_ _J_ _and_ S _real,_ _and_ _assume_ 32 _ω_ [+] _[ X]_ _ι_ [d][(] _[v]_ [) +] [1] 4 _[X]_ _ι_ [l][(] _[v]_ [) +] _[ λW][ι]_ [(] _[v]_ [) + 1] _[ ≤]_ _[ωλ]_ [0] _[.]_ _[If]_ _[an]_ _[atom]_



_ω_ = gap( _p_ ) _,_ _v_ _≤_ _J_ _and_ S _real,_ _and_ _assume_ 32 _ω_ [+] _[ X]_ _ι_ [d][(] _[v]_ [) +] [1] 4 _[X]_ _ι_ [l][(] _[v]_ [) +] _[ λW][ι]_ [(] _[v]_ [) + 1] _[ ≤]_ _[ωλ]_ [0] _[.]_ _[If]_ _[an]_ _[atom]_

_a_ = ( _x,_ **b** ) _of_ _positive_ P _p,ω-mass_ _lies_ _in_ Big _[p]_ _[but]_ _[not]_ _[in]_ [Dev] _[ω,v][,]_ _[then]_ _[j]_ [(] _[x]_ [)] _[ ∈K][v,]_ [S] _[.]_



_v,_ S _[but]_ _[not]_ _[in]_ [Dev] _[ω,v][,]_ _[then]_ _[j]_ [(] _[x]_ [)] _[ ∈K][v,]_ [S] _[.]_



_Proof._ We follow [9, (7.63)–(7.66)]. Choose _u_ _≤_ _v_ and ∆ _[′]_ with _S_ ∆ _′_ _≥_ S and ( _j, l_ ) = _yu_ _[p]_



_Proof._ We follow [9, (7.63)–(7.66)]. Choose _u_ _≤_ _v_ and ∆ with _S_ ∆ _′_ _≥_ S and ( _j, l_ ) = _yu_ _[p]_ [(] _[a]_ [)] _[∈]_

∆ _[′]_ ; put j _u_ = [�] _k≤u_ _[j]_ [(pt(] _[b][k]_ [))] [and] [l] _[u]_ [=] [�] _k≤u_ _[l]_ [(pt(] _[b][k]_ [)).] Outside Dev _ω,v_, 0 _<_ _l_ ( _x_ ) _−_ _ω_ _<_ _X_ [o],



∆ _[′]_ ; put j _u_ = [�] _k≤u_ _[j]_ [(pt(] _[b][k]_ [))] [and] [l] _[u]_ [=] [�] _k≤u_ _[l]_ [(pt(] _[b][k]_ [)).] Outside Dev _ω,v_, 0 _<_ _l_ ( _x_ ) _−_ _ω_ _<_ _X_ [o],

0 _≤_ l _u_ _<_ _X_ [l] ( _v_ ), _|j_ ( _x_ ) _−_ _ω/_ 4 _|_ _<_ _ω/_ 32 and _|_ j _u_ _−_ l _u/_ 4 _|_ _<_ _X_ [d] ( _v_ ). Hence 0 _<_ _l_ _−_ _l_ ∆ _<_ _W_ ( _v_ ) and
_|j −_ ( _j_ ( _p_ ) + _ω/_ 4) _| < Y_ = _[ω]_ [+] _[ X]_ [d][(] _[v]_ [) +] [1] _[X]_ [l][(] _[v]_ [),] [so] [∆] _[′]_ [= ∆,] [and] [Lemma] [13.7] [gives] [tip] _[′]_ _[≥]_ _[l]_ [∆][;] [also]



_k≤u_ _[j]_ [(pt(] _[b][k]_ [))] [and] [l] _[u]_ [=] [�]



_|j −_ ( _j_ ( _p_ ) + _ω/_ 4) _| < Y_ = 32 _[ω]_ [+] _[ X]_ [d][(] _[v]_ [) +] [1] 4 _[X]_ [l][(] _[v]_ [),] [so] [∆] _[′]_ [= ∆,] [and] [Lemma] [13.7] [gives] [tip][∆] _[′]_ _[≥]_ _[l]_ [∆][;] [also]

tip∆ _′_ _≤_ _l_ _<_ _l_ ∆ + _W_ ( _v_ ), so _ζ_ = _j_ ∆ _′_ is an anchor. Lemma 13.6 gives 0 _≤_ _j −_ _ζ_ _≤_ _λ_ (( _l_ ( _x_ ) _−_ _ω_ ) + l _u_ ).
With _i_ = _j_ ( _x_ ) + _j_ ( _p_ ) _−_ _ζ_ = ( _j −_ _ζ_ ) _−_ j _u_, _i > −X_ [d] ( _v_ ) _−_ [1] _[X]_ [l][(] _[v]_ [)] [and] _[i < λX]_ [o][ +] _[ λ]_ [0] _[X]_ [l][(] _[v]_ [) +] _[ X]_ [d][(] _[v]_ [),] [as]



With _i_ = _j_ ( _x_ ) + _j_ ( _p_ ) _−_ _ζ_ = ( _j −_ _ζ_ ) _−_ j _u_, _i > −X_ [d] ( _v_ ) _−_ 4 [1] _[X]_ [l][(] _[v]_ [)] [and] _[i < λX]_ [o][ +] _[ λ]_ [0] _[X]_ [l][(] _[v]_ [) +] _[ X]_ [d][(] _[v]_ [),] [as]

_λ_ = [1] [+] _[ λ]_ [0][.] 



                          4 [+] _[ λ]_ [0][.]



Packing needs a filter on the first passage: its crossing letter is at most 128, its crossing index
at most _⌊_ 9 _ω/_ 32 _⌋_, and its final hold has at most _Hι_ [pk] raw letters after the crossing. Let _Bω_ [in] [be] [the]

set of **f** _∈_ Π _ω_ violating this, and for a black _e_ let F [gd] _e_ be F [�] _e_ with the sum restricted to Π _ω \ Bω_ [in][.]



_ι_ [pk] raw letters after the crossing. Let _Bω_ [in]




[gd] _e_ be F [�] _e_ with the sum restricted to Π _ω \ Bω_ [in]



_ω_ [.]



**Lemma** **13.18** (The filtered first passage) **.** _Let_ _ω_ _≥_ 12500000 _._



(1) _The_ _lists_ _of_ _Bω_ [in] _[have]_ _[total]_ _[mass]_ _[at]_ _[most]_ [(] 16 [11] [)] _[H]_ _ι_ + [2161] 2 [127] [+] [148] _ω_ _[.]_

(2) _Let_ _e_ _be_ _black_ _with_ gap( _e_ ) = _ω_ _≥_ 2 [34] _,_ n _∈_ N _,_ B _>_ n _and_ d _≥_ B + _H_ [pk]



_ω_ [in] _[have]_ _[total]_ _[mass]_ _[at]_ _[most]_ [(] 16 [11]



(1) _The_ _lists_ _of_ _B_ [in]




[11] _ι_ + [2161]

16 [)] _[H]_ [pk] 2 [127]



_Let_ _e_ _be_ _black_ _with_ gap( _e_ ) = _ω_ _≥_ 2 [34] _,_ n _∈_ N _,_ B _>_ n _and_ d _≥_ B + _Hι_ [pk] _real,_ _Z_ _⊆_ Z _with_

_pairwise_ _distances_ _at_ _least_ d _,_ _and_ _U_ = _{ζ_ + _i_ : _ζ_ _∈_ _Z,_ 0 _≤_ _i <_ n _}._ _Then,_ _with_ _H_ = _H_ [pk] _[,]_



_ι_ _[,]_




[49] [(4][q][pack][(][B][ +] _[ H]_ [) + Γ] ~~_√_~~ [pk][)(1 + (][B][ +] _[ H]_ [)] _[/]_ [d][)] _._

120 _[·]_ _ω_






_r∈U_






_ℓ_




[gd] _e_ [(] _[r, ℓ]_ [)] _[ ≤]_ [q][pack][(][B][ +] _[ H]_ [) + Γ][pk] _[/]_ [4]



F [gd]




[) + Γ][pk] _[/]_ [4]

+ [49]
d 120



_Proof._ (1) By Lemma 12.5(2), the long final holds have mass at most ( [11]



_Proof._ (1) By Lemma 12.5(2), the long final holds have mass at most ( [11] For _c_ _>_ 128,

16 [)] _[H]_ [.]

- _o≤c_ - _r_ [R][(] _[r][ −]_ [1] _[, ω]_ [ +] _[ o][ −]_ _[c]_ [)] _[≤]_ [1 +] 4 _[c]_ [,] [and] [�] _c>_ 128 [q][(] _[c]_ [)(1 +] 4 _[c]_ [)] [=] [128][2] 4 [+7] _·_ 2 [128] _[·]_ [128+8] = [2161] 2 [127] [,] [by] [the] [closed]




- _r_ [R][(] _[r][ −]_ [1] _[, ω]_ [ +] _[ o][ −]_ _[c]_ [)] _[≤]_ [1 +] 4 _[c]_



4 _[c]_ [,] [and] [�] _c>_ 128 [q][(] _[c]_ [)(1 +] 4 _[c]_




- _o≤c_ - _r_ [R][(] _[r][ −]_ [1] _[, ω]_ [ +] _[ o][ −]_ _[c]_ [)] _[≤]_ [1 +] 4 [,] [and] [�] _c>_ 128 [q][(] _[c]_ [)(1 +] 4 [)] [=] 4 _·_ 2 [128] = 2 [127] [,] [by] [the] [closed]

forms [�] _c>k_ [q][(] _[c]_ [)] [=] [(] _[k]_ [+ 1)2] _[−][k]_ [and] [�] _c>k_ _[c]_ [ q][(] _[c]_ [)] [=] [(] _[k]_ [2] [+ 3] _[k]_ [+ 4)2] _[−][k]_ [.] [For] _[c]_ _[≤]_ [128] [the] [rows] [lie] [in]



forms [�] _c>k_ [q][(] _[c]_ [)] [=] [(] _[k]_ [+ 1)2] _[−][k]_ [and] [�] _c>k_ _[c]_ [ q][(] _[c]_ [)] [=] [(] _[k]_ [2] [+ 3] _[k]_ [+ 4)2] _[−][k]_ [.] [For] _[c]_ _[≤]_ [128] [the] [rows] [lie] [in]

[ _ω −_ 127 _, ω_ ], and Lemma 13.11(1) and [�] _c_ _[c]_ [ q][(] _[c]_ [) = 4] [give] [148] _[/ω]_ [.]



_c>k_ [q][(] _[c]_ [)] [=] [(] _[k]_ [+ 1)2] _[−][k]_ [and] [�]




_[c]_ [=] [128][2][+7] _[·]_ [128+8] = [2161]

4 [)] 4 _·_ 2 [128] 2 [127]




[ _ω −_ 127 _, ω_ ], and Lemma 13.11(1) and [�] _c_ _[c]_ [ q][(] _[c]_ [) = 4] [give] [148] _[/ω]_ [.]

(2) We may assume n _≥_ 1. A list counted on the left lies in a class _Xω_ ( _c, o, r_ ) with _c_ _≤_ 128,
_r_ _≤⌊_ 9 _ω/_ 32 _⌋_ and raw length in [ _r, r_ + _H_ ]; its raw length is its column, so _r_ lies in _V_ = _{ζ_ _[′]_ + _i_ :
_ζ_ _[′]_ _∈_ _Z_ _−_ _H,_ 0 _≤_ _i < N_ _}_, _N_ = n + _H_ _<_ B + _H_ _≤_ d. With _M_ 0 _, s, a_ as in the proof of Lemma 13.13,
Lemma 13.12(1) for _c_ _≤_ 16 and the trivial bound for 17 _≤_ _c_ _≤_ 128 reduce the left side to rows,
and Lemma 13.11(4) (with f _≡_ 1 for _c_ _≥_ 17) bounds the row of ( _c, o_ ) by q( _c_ ) _ϱ_ ( _µc,o,sN_ + rg _c,o,s_ ),
where _ϱ_ = 49 _[N]_ _[−]_ [2] 1 [since] [(2(3] _[l][ −]_ [1))] _[−]_ [1] _[/]_ [2] _[≤]_ 49 _[l]_ _[≥]_ _[ω]_ _[−]_ [127.] [Summing,] [the]
120 ~~_[√]_~~ _ω_ [(1 +] d [) +] 4d [,] 120 ~~_[√]_~~ _ω_ [for]



left side is at most _ϱ_ ((4 _−_ S [h]




[h] _s_ [)] _[N]_ [+] [D][h] _s_




[h] _s_ [).] By Lemma 13.12(2), S [h] _s_




[h] _s_ _[−]_ [4] [+] [4][q][pack] _[>]_ [0] [and] [D][h] _s_



left side is at most _ϱ_ ((4 _−_ S [h] _s_ [)] _[N]_ [+] [D][h] _s_ [).] By Lemma 13.12(2), S [h] _s_ _[−]_ [4] [+] [4][q][pack] _[>]_ [0] [and] [D][h] _s_ _[−]_

( _H_ + 1)(S [h] _[−]_ [4] [+] [4][q][pack][)] _[<]_ [Γ][pk] [for] [both] [values] [of] _[H]_ [(exact] [comparisons),] [so] [for] _[N]_ _[≥]_ _[H]_ [+] [1,]



( _H_ + 1)(S [h] _s_ _[−]_ [4] [+] [4][q][pack][)] _[<]_ [Γ][pk] [for] [both] [values] [of] _[H]_ [(exact] [comparisons),] [so] [for] _[N]_ _[≥]_ _[H]_ [+] [1,]

(4 _−_ S [h][)] _[N]_ [+][ D][h] _[≤]_ [4][q][pack] _[N]_ [+ Γ][pk] _[≤]_ [4][q][pack][(][B][ +] _[ H]_ [) + Γ][pk][.] [Expanding] _[ϱ]_ [gives] [the] [claim.] 



[h] _s_ [)] _[N]_ [+][ D][h] _s_




[h] _s_ _[≤]_ [4][q][pack] _[N]_ [+ Γ][pk] _[≤]_ [4][q][pack][(][B][ +] _[ H]_ [) + Γ][pk][.] [Expanding] _[ϱ]_ [gives] [the] [claim.] 

EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 55


**Lemma** **13.19** (Filtered mass of the anchor columns) **.** _Let_ _p ∈_ ∆ _∈_ T _be_ _black_ _with_ _ω_ = gap( _p_ ) _≥_
2 [34] _,_ 0 _≤_ _i < rι,_ _v_ = _pi_ _and_ S = _Si._ _Then_



_ι_ [) + Γ][pk][)(1 +][ r] _[i]_ [)]

+ [49] [(4][q][pack][(][B] _[i]_ [ +] _[ H]_ ~~_√_~~ [pk] _._

120 _[·]_ _ω_






_r∈Kv,_ S






_ℓ_




[gd] _p_ [(] _[r, ℓ]_ [)] _[ ≤]_ [q][pack][C] _[i]_ [+] [127] 40



F [gd]



40 [(] _[H]_ _ι_ [pk][q][pack] [+ Γ][pk] _[/]_ [4)]
A _i_



_Proof._ The range of _i_ in the definition of _Kv,_ S is an open interval of length 2 _X_ [d] ( _v_ ) + _λW_ ( _v_ ), so
_Kv,_ S is a union of blocks of n _<_ B := 2 _X_ [d] ( _v_ ) + _λW_ ( _v_ ) + 1 _≤_ B _i_ consecutive integers starting at
points of pairwise distance greater than d = _λ_ A _i_ (Lemma 13.8, with A _i_ _>_ 0 by Lemma 13.15(2)).
As _λ ≥_ [5] [,] [B][ +] _[ H]_ _[≤]_ [B] _[i]_ [ +] _[ H]_ _[≤]_ [5] [A] _[i]_ _[≤]_ [d][.] [Apply] [Lemma] [13.18(2),] [and] [use] [(][B][ +] _[ H]_ [)] _[/λ][ ≤]_ [C] _[i]_ [ +] [127] _[H]_



As _λ ≥_ 16 [5] [,] [B][ +] _[ H]_ _[≤]_ [B] _[i]_ [ +] _[ H]_ _[≤]_ 16 [5] [A] _[i]_ _[≤]_ [d][.] [Apply] [Lemma] [13.18(2),] [and] [use] [(][B][ +] _[ H]_ [)] _[/λ][ ≤]_ [C] _[i]_ [ +] [127] 40 _[H]_

and (B + _H_ ) _/_ ( _λ_ A _i_ ) _≤_ r _i_, as 1 _/λ <_ [127] 40 [.] 

13.7. **Stopped** **stages** **for** **the** **bootstrap** **index.** For _ι_ = b the trace factors of the last two
schedule intervals are replaced by the mass of _stopped_ _stages_ . From a black point, a stage follows
complete entries until either one departure from a point of gap at least 4096 has completed its
entry, or 5 departures from smaller gaps have. An entry from a gap of at least 4096 has paid mass
less than _b∗_ (Lemma 13.13, via (12.4)), every entry has paid mass at most 10077 [,] [and] [(] 100 [77] [)][5] _[< b][∗]_ [,] [so]
a stage has mass at most _b∗_ .


**Definition** **13.20** (Stopped stages) **.** For _k_ _∈_ N and 1 _≤_ _t_ _≤_ 5 let nx( _k, t_ ; _ω_ ) = ( _k_ _−_ 1 _,_ 5) if
_ω_ _≥_ 4096 or _t_ = 1, and nx( _k, t_ ; _ω_ ) = ( _k, t −_ 1) otherwise. For black _v_ define _M_ 0 _,t_ ( _v_ ) = 1 and,
for _k_ _≥_ 1, _Mk,t_ ( _v_ ) = [�] **w** _∈E_ ( _v_ ) [q] _[v]_ [(] **[w]** [)] _[M]_ nx( _k,t_ ;gap( _v_ )) [(] _[v]_ **[w]** [).] For a complete path with trace times




                 40 [.]



for _k_ _≥_ 1, _Mk,t_ ( _v_ ) = [�] **w** _∈E_ ( _v_ ) [q] _[v]_ [(] **[w]** [)] _[M]_ nx( _k,t_ ;gap( _v_ )) [(] _[v]_ **[w]** [).] For a complete path with trace times

_u_ 1 _<_ _· · ·_ _<_ _uν_ define the _stage_ _end_ se0 _,t_ ( _i_ ) = _i_ and, for _k_ _≥_ 1, se _k,t_ ( _i_ ) = _∞_ if _i_ _>_ _ν_ and

se _k,t_ ( _i_ ) = senx( _k,t_ ;gap(y _ui_ ))( _i_ + 1) otherwise; and put _Zk_ [st][(¯] _[o,]_ **[ b]** [)] [=] _[e][−][z]_ [ Rw(¯] _[o,]_ **[b]** [;] _[u]_ [se] _[k,]_ [5(1)][)] [if] [se] _[k,]_ [5][(1)] _[≤]_ _[ν]_ [,]

and 0 otherwise.



se _k,t_ ( _i_ ) = senx( _k,t_ ;gap(y _ui_ ))( _i_ + 1) otherwise; and put _Zk_ [st]



**Lemma** **13.21** (Mass of stopped stages) **.**



(1) _For_ _black_ _v_ _and_ _k_ _∈_ N _,_ _Mk,_ 5( _v_ ) _≤_ _b_ _[k]_ _∗_



(1) _For_ _black_ _v_ _and_ _k_ _∈_ N _,_ _Mk,_ 5( _v_ ) _≤_ _b∗_ _[.]_

(2) _For_ _o_ ¯ _∈P_ _and_ _L_ _with_ _j_ (¯ _o_ ) + _L > J,_ [�]



_k_ [st][(¯] _[o,]_ **[ b]** [)] _[ ≤]_ _[b]_ _∗_ _[k]_



**b** _∈_ B _[L]_ [ q][(] **[b]** [)] _[Z]_ _k_ [st]



(2) _For_ _o_ ¯ _∈P_ _and_ _L_ _with_ _j_ (¯ _o_ ) + _L > J,_ [�] **b** _∈_ B _[L]_ [ q][(] **[b]** [)] _[Z]_ _k_ [(¯] _[o,]_ **[ b]** [)] _[ ≤]_ _[b]_ _∗_ _[.]_

(3) _In_ _the_ _setting_ _of_ _Lemma_ _13.4,_ _if_ _every_ _atom_ _of_ _S_ _satisfies_ se _k,_ 5(1) _≤_ _ν_ _and_ _u_ se _k,_ 5(1) _≤_ _Pι −_ 1



100 [77] [)] _[k]_ _[may]_ _[be]_ _[replaced]_ _[by]_ _[b][k]_ _∗_ _[.]_



_for_ _its_ _fresh_ _path,_ _the_ _factor_ ( [77]



_Proof._ (1) We show _Mk,t_ _≤_ max( _b∗,_ ( 100 [77] [)] _[t]_ [)] _[b]_ _∗_ _[k][−]_ [1] for _k_ _≥_ 1. If gap( _v_ ) _≥_ 4096, then K **1** ( _v_ ) _≤_

_S_ ( _v_ ) = [�] _x_ [F][�] _[v]_ [(] _[x]_ [)] _[<]_ _[b][∗]_ [by] [(12.4)] [and] [Lemma] [13.13;] [otherwise] [K] **[1]** [(] _[v]_ [)] _[≤]_ 10077 [(Proposition] [12.15).]



_Proof._ (1) We show _Mk,t_ _≤_ max( _b∗,_ ( [77]



_S_ ( _v_ ) = [�] _x_ [F][�] _[v]_ [(] _[x]_ [)] _[<]_ _[b][∗]_ [by] [(12.4)] [and] [Lemma] [13.13;] [otherwise] [K] **[1]** [(] _[v]_ [)] _[≤]_ 10077 [(Proposition] [12.15).]

Induction on ( _k, t_ ) in the lexicographic order gives the claim, and ( [77] [)][5] [=] [2706784157][10] _< b∗_ . (2) As



Induction on ( _k, t_ ) in the lexicographic order gives the claim, and ( 100 [77] [)][5] [=] [2706784157] 10 [10] _< b∗_ . (2) As

in Lemma 12.16: the stage end indices shift with the trace times under the restart of Lemma 12.4,
so from a black origin the sum equals _Mk,_ 5( _v_ ) (induction on ( _k, t_ )), and from any origin it is at
most Br(¯ _o_ ) max _v Mk,_ 5( _v_ ). (3) follows from (2) as Lemma 13.4 follows from Lemma 12.16. 

**Lemma** **13.22** (Stages are completed on schedule) **.** _Let_ _ι_ = b _and_ _h_ [st] = 1024+ _T_ b +1 = 1193 _,_ _and_
_put_ t0 = _p_ 0 = 169 _and_ t _s_ +1 = max(t _s_ +5 _h_ [st] _,_ gb(t _s_ +4 _h_ [st] )) _;_ _then_ (t0 _,_ t1 _,_ t2) = (169 _,_ 503672 _,_ 63696221) _._
_Let_ _p, m, a_ _be_ _as_ _in_ _Lemma_ _13.3_ _with_ _a_ _∈/_ Clr _,_ _let_ _k_ _∈{_ 1 _,_ 2 _},_ _and_ _suppose_ _that_ _a_ _has_ _no_ _oversize_ _hit_
_at_ _a_ _time_ _u ≤_ _pk._ _Then_ se _k,_ 5(1) _≤_ _ν_ _and_ _u_ se _k,_ 5(1) _≤_ t _k_ _≤_ _pk_ +1 _._


_Proof._ The values follow from _p_ 0 = 169, _p_ 1 = 15486, _p_ 2 = 514217, _p_ 3 = 63701994 (Lemma A.4),
gb(4941) = 4941+498562+169 and gb(508444) = 508444+63187608+169. If _ui_ is a hit of gap less
than 4096 with _ui_ + _h_ [st] _≤_ _P_ b _−_ 1, then a next trace time exists with _ui_ +1 _≤_ _ui_ + _h_ [st] : after 1024 holds
the path lies at least 4096 above y _ui_, hence above _l∗_ (y _ui_ ) (Lemma 12.2(3)), and Lemma 13.3(1) gives
a hit in the next _T_ b +1 times. If the gap is at least 4096, _ui_ _≤_ _pk_ and gb( _ui_ ) _≤_ _P_ b _−_ 1, Lemma 13.3(2)
gives _ui_ +1 _≤_ gb( _ui_ ). By induction on _s ≤_ _k_, the _s_ th stage ends at a trace time at most t _s_ : within a
stage at most four small-gap steps occur before the last one, each adding at most _h_ [st], and the last
step adds at most _h_ [st] or ends by gb of a time at most t _s_ +4 _h_ [st] . The departures of the _s_ th stage occur


56 KENNY LAU


by time t _s−_ 1 + 4 _h_ [st], which is at most _pk_ because t0 + 4 _h_ [st] = 4941 _≤_ _p_ 1 and t1 + 4 _h_ [st] = 508444 _≤_ _p_ 2;
and t1 = 503672 _≤_ _p_ 2, t2 = 63696221 _≤_ _p_ 3 = _P_ b _−_ 1. 

13.8. **The** **assembly.**


**Definition** **13.23** (Case 3 error) **.** Put e _i_ = e _i_ ( _ι_ ) and _H_ = _Hι_ [pk][,] [and]



qpackC _i_ + [127] 40 [(] _[H]_ [q][pack] [+ Γ][pk] _[/]_ [4)]

e _i_

A _i_



Π [ad] _ι_ =






_i<rι_



_,_




- _H_
+ [2161] [148]

[+]
2 [127] Ω _ι_




- _H_
+ [2161]



_ι_ [sq] = Ω _[−]_ _ι_ [1] _[/]_ [2]






_i<rι_



_E_ [sq]



_ι_



�4qpack(B _i_ + _H_ ) + Γpk�(1 + r _i_ ) + 1� _,_



e _i_



_,_ _E_ [dv]



_ι_ [dv] = ( _yι_ [v]




- 49

120


- _Xι_ [o]
+




- 11

16



_ι_ [(0)] _,_



_ι_

[d] _ι_ [)] _[−]_ [4] _[X]_ [d]



_E_ [in]




- 25

27



_ι_ [l][(0)] + 2( _b_ [d]



_ι_

_ι_ [v][)] _[−][X]_ [l]



_ι_ [= 9]




[cl] _i_ [)] _[,]_



_Eι_ [cl] [=]



_rι_



_i_ =0



_i_
_P_ 80( _t_ [cl]



_n_ [cl]



_j≤_ 80 _[t][j][/j]_ [!,] _[t]_ [cl] _i_



_ι_ [cl] _[h][ι]_ [(] _[p][i]_ [)] _[ −]_ [13] 9



where _P_ 80( _t_ ) = [�] _j≤_ 80 _[t][j][/j]_ [!,] _[t]_ [cl] _i_ [= (1] _[ −]_ _[y]_ _ι_ [cl][)(] _[v]_ _ι_ [cl] _[h][ι]_ [(] _[p][i]_ [)] _[ −]_ [13] 9 _[S][i]_ [)] _[ >]_ [ 0] [and] _[n]_ [cl] _i_ [= max(0] _[,]_ [ min(] _[p][i][, P][ι][ −]_ [1] _[ −]_

_hι_ ( _pi_ )) _−_ _pi−_ 1) ( _p−_ 1 = _−_ 1). The _Case_ _3_ _error_ is



where _P_ 80( _t_ ) = [�]




[cl] _i_ [= (1] _[ −]_ _[y]_ _ι_ [cl]



_ι_ [cl][)(] _[v]_ _ι_ [cl]



_Eι_ = Π [ad] _ι_




[ad] _ι_ + qmasse _rι_ + _Eι_ [sq]



_ι_ [sq] [+] _[ E]_ _ι_ [in]



_ι_ [in] [+][ q][mass][(] _[E]_ _ι_ [dv]



_ι_ [dv] + _Eι_ [cl]



_ι_ [)] _[.]_



**Lemma** **13.24** (Case 3 low-reward bound) **.** _Let_ _p_ _∈_ ∆ _∈_ T _,_ _ω_ = gap( _p_ ) _>_ s _ιm,_ _m_ _≥_ _D_ sc( _ι_ ) _,_
_j_ ( _p_ ) + _m_ = _J_ _and_ _Pι_ _≤_ _J._ _Then_







P� _p_ ( _a_ ) _e_ _[−][z]_ [ Rw] _Pι_ _[p]_ _−_ 1 [(] _[a]_ [)] _≤Eι._



_a∈_ Low _[p]_ _\_ Bad _[p]_ _m_


_Proof._ By Lemma A.6(2), s _ιm_ _≥_ Ω _ι_, so _ω_ _≥_ Ω _ι_ _≥_ max(2 [34] _,_ 512 _Vι_ ) (Lemma A.4). Rewards are
nonnegative, so all discounts lie in (0 _,_ 1]. Write _X_ for the left side.

_Filter._ The part of _X_ carried by F [�] _p −_ F [gd] _p_ is at most ( 16 [11] [)] _[H]_ [+] [2161] 2 [127] [+] [148] Ω _ι_ [(Lemma] [13.18(1)).] [For]

the rest, [�] _x_ [F] _p_ [gd][(] _[x]_ [)] _[ <]_ [ q][mass] [(Lemma] [13.13)] [and] [F][gd] _p_ _[≤]_ [F] _[ω]_ [.]

_Deviations._ The atoms with _l_ ( _x_ ) _−_ _ω_ _≥_ _X_ [o] or _|j_ ( _x_ ) _−_ _ω/_ 4 _| ≥_ _ω/_ 32 contribute at most 9( [25]

27 [)] _[X]_ [o][ +]
(2 _ω_ ) _[−]_ [1] _[/]_ [2] (Lemma 13.16). Membership in Dev [fr] _∪_ Clr depends only on **b**, so these atoms contribute




[gd] _p_ is at most ( 16 [11]



_Filter._ The part of _X_ carried by F [�] _p −_ F [gd] _p_



_x_ [F] _p_ [gd]




[gd] _p_ [(] _[x]_ [)] _[ <]_ [ q][mass] [(Lemma] [13.13)] [and] [F][gd] _p_



rest, [�] _x_ [F] _p_ [gd][(] _[x]_ [)] _[ <]_ [ q][mass] [(Lemma] [13.13)] [and] [F][gd] _p_ _[≤]_ [F] _[ω]_ [.]

_Deviations._ The atoms with _l_ ( _x_ ) _−_ _ω_ _≥_ _X_ [o] or _|j_ ( _x_ ) _−_ _ω/_ 4 _| ≥_ _ω/_ 32 contribute at most 9( [25]



at most qmass( _Eι_ [dv]



_ι_ [dv] + _Eι_ [cl]



most qmass( _Eι_ + _Eι_ [)] [(Lemmas] [13.16] [and] [13.5).]

_The_ _remaining_ _atoms._ Let _L_ _[′]_ be the remaining atoms of positive mass. Split them into _L_ _[′]_



_The_ _remaining_ _atoms._ Let _L_ be the remaining atoms of positive mass. Split them into _L_ A [,]

those with no oversize hit at a time _u_ _≤_ _prι−_ 1, and, for _i_ _<_ _rι_, _L_ _[′]_ _i_ [,] [those] [whose] [first] [oversize] [hit]



those with no oversize hit at a time _u_ _≤_ _prι−_ 1, and, for _i_ _<_ _rι_, _Li_ [,] [those] [whose] [first] [oversize] [hit]

_u_ 0 has _pi−_ 1 _< u_ 0 _≤_ _pi_ . On _L_ _[′]_ A [,] [Lemma] [13.3(3)] [with] _[k]_ [=] _[ r][ι]_ [and] [Lemma] [13.4] [give] [the] [contribution]



_u_ 0 has _pi−_ 1 _< u_ 0 _≤_ _pi_ . On _L_ A [,] [Lemma] [13.3(3)] [with] _[k]_ [=] _[ r][ι]_ [and] [Lemma] [13.4] [give] [the] [contribution]

at most qmass( [77] [)] _[r][ι]_ [=] [q][mass][e] _[r][ι]_ [if] _[ι]_ [=] [o;] [if] _[ι]_ [=] [b,] [Lemmas] [13.22] [(with] _[k]_ [=] [2)] [and] [13.21(3)] [give]



at most qmass( 100 [77] [)] _[r][ι]_ [=] [q][mass][e] _[r][ι]_ [if] _[ι]_ [=] [o;] [if] _[ι]_ [=] [b,] [Lemmas] [13.22] [(with] _[k]_ [=] [2)] [and] [13.21(3)] [give]

qmass _b_ [2] _∗_ [=][ q][mass][e][3][.] [An atom of] _[ L][′]_ _i_ [lies in Big] _[p]_ [and outside Dev] _[ω,p]_ _i_ [(as] _[ p][i]_ _[< V][ι]_ [and the allowances]




_[′]_ _i_ [lies in Big] _p_ _[p]_




[2] _∗_ [=][ q][mass][e][3][.] [An atom of] _[ L][′]_



qmass _b∗_ [=][ q][mass][e][3][.] [An atom of] _[ L]_ _i_ [lies in Big] _pi,Si_ [and outside Dev] _[ω,p]_ _i_ [(as] _[ p][i]_ _[< V][ι]_ [and the allowances]

increase), and Lemma 13.15(1) gives the margin hypothesis of Lemma 13.17; so _j_ ( _x_ ) _∈Kpi,Si_ . Its
fresh path has _i_ + 1 trace times by time _pi_ (Lemma 13.3(3)), and, for _ι_ = b and _i_ = 2, one stage
by time _p_ 2 (Lemma 13.22, _k_ = 1). So Lemma 13.4 or Lemma 13.21(3), with _D_ = _Kpi,Si_ _×_ Z, and
Lemma 13.19 bound the contribution of _L_ _[′]_ _i_ [by] [e] _[i]_ [times] [the] [bound] [of] [Lemma] [13.19.] [Summing,] [and]

using (2 _ω_ ) _[−]_ [1] _[/]_ [2] _≤_ Ω _[−]_ _ι_ [1] _[/]_ [2] and _ω_ _[−]_ [1] _[/]_ [2] _≤_ Ω _[−]_ _ι_ [1] _[/]_ [2], gives _X_ _≤Eι_ . 

**Lemma** **13.25** (Outer horizontal tail) **.** _Let_ _p ∈P,_ _ω_ _∈_ N _,_ _and_ _let_ _m ≥_ _D_ bad( _ι_ ) _be_ _an_ _integer_ _with_
_Pι_ _≤_ _J_ _and_ _ω_ log 2 _≤_ _m_ log 9 _._ _Then_ _m_ _[A][ι]_ P _p,ω_ (Bad _[p]_ _m_ [)] _[ <]_ 80001 _[.]_




_[−]_ _ι_ [1] _[/]_ [2] and _ω_ _[−]_ [1] _[/]_ [2] _≤_ Ω _[−]_ _ι_ [1] _[/]_ [2]



_ι_, gives _X_ _≤Eι_ . 


**Lemma** **13.25** (Outer horizontal tail) **.** _Let_ _p ∈P,_ _ω_ _∈_ N _,_ _and_ _let_ _m ≥_ _D_ bad( _ι_ ) _be_ _an_ _integer_ _with_
_Pι_ _≤_ _J_ _and_ _ω_ log 2 _≤_ _m_ log 9 _._ _Then_ _m_ _[A][ι]_ P _p,ω_ (Bad _[p]_ _m_ [)] _[ <]_ 80001 _[.]_


_Proof._ As in [9, proof of (7.54)], we split the advance between the first passage and the next _Pι_
holds. Bad _[p]_ [is] [contained] [in] _[{][j]_ [(] _[x]_ [)] _[≥]_ [158499] _[m][} ∪{][j]_ [(pt] [(] **[b]** [))] _[≥]_ _m_ _[}]_ [,] [as] [317] [=] [158500] [.] [Since]



holds. Bad _[p]_ _m_ [is] [contained] [in] _[{][j]_ [(] _[x]_ [)] _[≥]_ [158499] 200000 _[m][} ∪{][j]_ [(pt] _[P]_ _ι_ [(] **[b]** [))] _[≥]_ 200000 _m_ _[}]_ [,] [as] [317] 400 [=] [158500] 200000 [.] [Since]

_ω_ _≤_ _m_ log 9 _/_ log 2 _<_ [158497] _[m]_ [,] [on the first event] _[ j]_ [(] _[x]_ [)] _[−]_ _[ω/]_ [4] _[ ≥]_ _[u]_ [ =] _[ m/]_ [100000] _[ >]_ [ 2,] [and Lemma 10.14]




_[p]_ _m_ [is] [contained] [in] _[{][j]_ [(] _[x]_ [)] _[≥]_ [158499] 200000



_ω_ _≤_ _m_ log 9 _/_ log 2 _<_ [on the first event] _[ j]_ [(] _[x]_ [)] _[−]_ _[ω/]_ [4] _[ ≥]_ _[u]_ [ =] _[ m/]_ [100000] _[ >]_ [ 2,] [and Lemma 10.14]

50000 _[m]_ [,]
bounds its mass by 4 _e_ _[−][u]_ [2] _[/]_ [(2(] _[ω][−]_ [4))] + 2 _e_ _[−][u/]_ [256] _≤_ 6 _e_ _[−][m/]_ [2][36] (or by 4 _e_ _[−][u/]_ [256] if _ω_ _≤_ 5), because


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 57


25600000 _<_ 2 [36] and 2( _ω_ _−_ 4) _·_ 10 [10] _<_ 63398800000 _m_ _≤_ 2 [36] _m_ . On the second, Lemma 10.9(3),
applied through (13.1) with threshold 10 _⌈m/_ 200000 _⌉_, gives _e_ _[P][ι][/]_ [2] _[−][m/]_ [3200000] . Now _m_ _≥_ _D_ bad( _ι_ ) =
2 [21] ( _Pι_ + 64), so _Pι/_ 2 _≤_ _m/_ 2 [22] _−_ 32, and _m_ _≥_ 2 [43] by Lemma A.6(1). With _x_ = _m/_ 2 [43] _≥_ 1,
log _m_ _<_ 43 + _x_ _−_ 1, so _Aι_ log _m_ _≤_ 25 [log] _[ m]_ _[<]_ [105] [+] [5] 2 _[x]_ _[≤]_ [128] _[x]_ _[−]_ [13] [=] _[m/]_ [2][36] _[−]_ [13;] [hence]
_m_ _[A][ι]_ 6 _e_ _[−][m/]_ [2][36] _<_ 6 _e_ _[−]_ [13] _<_ _e_ _[−]_ [10], and _m_ _[A][ι]_ _e_ _[P][ι][/]_ [2] _[−][m/]_ [3200000] _<_ _e_ _[m/]_ [2][36][+] _[m/]_ [2][22] _[−]_ [32] _[−][m/]_ [3200000] _<_ _e_ _[−]_ [32], as
2 _[−]_ [36] + 2 _[−]_ [22] _<_ 1 Finally _e_ [10] _>_ 2 _e_ [9] _>_ 16000 (Lemma A.1(4)), so the sum is less than
3200000 [.]
2 _e_ _[−]_ [10] _<_ 1 8000 [.]


**Lemma** **13.26** (Case 3 of the descent step) **.** _Let_ _m_ _be_ _an_ _integer_ _with_ _D∗_ ( _ι_ ) _≤_ _m_ _≤_ _J,_ _let_ _p_ _∈P_
_with_ _j_ ( _p_ ) + _m_ = _J,_ _and_ _suppose_ _p ∈_ ∆ _∈_ T _with_ gap( _p_ ) _>_ s _ιm._ _Then_ Q( _p_ ) _≤_ _m_ _[−][A][ι]_ Q _m−_ 1 _._



_Proof._ We follow [9, (7.52)–(7.56)], with [317]



_Proof._ We follow [9, (7.52)–(7.56)], with [in] [place] [of] [0] _[.]_ [9] _[m]_ [and] [an] [explicit] [error] [budget.] [Write]

400 _[m]_
_A_ = _Aι_ and _ω_ = gap( _p_ ). By Lemma A.6(2), _Pι_ _≤_ _m_ _≤_ _J_ . The right-end bound (9.2) and the
membership of _p_ give _ω_ log 2 _≤_ _S_ ∆ _−_ ( _j_ ( _p_ ) _−_ _j_ ∆) log 9 _<_ ( _J_ _−_ _j_ ( _p_ )) log 9 = _m_ log 9.

Lemma 13.9 with _L_ = _Pι_ gives Q( _p_ ) _≤_ [�] _a_ _Pι−_ 1 [(] _[a]_ [)] Q( _yP_ _[p]_ _ι_ [(] _[a]_ [)).] [For] [an] [atom] [of] [positive]

[P][�] _[p]_ [(] _[a]_ [)] _[e][−][z]_ [ Rw] _[p]_

mass, Adv( _a_ ) = _j_ ( _yP_ _[p]_ _ι_ [(] _[a]_ [))] _[ −]_ _[j]_ [(] _[p]_ [)] _[ ≥]_ [1] [and] _[j]_ [(] _[y]_ _P_ _[p]_ _ι_ [(] _[a]_ [)) +] _[ m]_ [ =] _[ J]_ [+ Adv(] _[a]_ [),] [so] [the] [boundary] [reduction]

(Lemma 11.16(1)) gives Q( _y_ _[p]_ [(] _[a]_ [))] _[ ≤]_ [max(] _[m]_ _[−]_ [Adv(] _[a]_ [)] _[,]_ [ 1)] _[−][A]_ [Q] _[m][−]_ [1][.] [This factor is at most] _[ m][A][ ·]_ _[m][−][A]_ [;]



_a_ [P][�] _[p]_ [(] _[a]_ [)] _[e][−][z]_ [ Rw] _[p]_



Lemma 13.9 with _L_ = _Pι_ gives Q( _p_ ) _≤_ [�]



_Pι−_ 1 [(] _[a]_ [)] Q( _y_ _[p]_



_P_ _[p]_ _ι_ [(] _[a]_ [))] _[ −]_ _[j]_ [(] _[p]_ [)] _[ ≥]_ [1] [and] _[j]_ [(] _[y]_ _P_ _[p]_



(Lemma 11.16(1)) gives Q( _yP_ _[p]_ _ι_ [(] _[a]_ [))] _[ ≤]_ [max(] _[m]_ _[−]_ [Adv(] _[a]_ [)] _[,]_ [ 1)] _[−][A]_ [Q] _[m][−]_ [1][.] [This factor is at most] _[ m][A][ ·]_ _[m][−][A]_ [;]

outside Bad _[p]_ [,] _[m][ −]_ [Adv(] _[a]_ [)] _[ >]_ 83 _[m]_ [,] [so] [it] [is] [less] [than] [(400] _[/]_ [83)] _[A][m][−][A]_ _[< c]_ [cont][(] _[ι]_ [)] _[m][−][A]_ [(Lemma] [A.9);]



outside Bad _[p]_ _m_ [,] _[m][ −]_ [Adv(] _[a]_ [)] _[ >]_ 40083 _[m]_ [,] [so] [it] [is] [less] [than] [(400] _[/]_ [83)] _[A][m][−][A]_ _[< c]_ [cont][(] _[ι]_ [)] _[m][−][A]_ [(Lemma] [A.9);]

outside Low _[p]_ as well, _e_ _[−][z]_ [ Rw] (400 _/_ 83) _[A]_ _<_ _e_ _[−][zT][ι]_ (400 _/_ 83) _[A]_ _<_ 1 _/PW_ ( _ι_ ) (Lemma A.9). Let _t_, _b_ and _l_
be the P [�] _p_ -masses of all atoms, of Bad _[p]_ _m_ [and] [of] [Low] _[p][ \]_ [ Bad] _[p]_ _m_ [,] [and] _[X]_ [the] [left] [side] [of] [Lemma] [13.24;]




_[p]_ _m_ [and] [of] [Low] _[p][ \]_ [ Bad] _[p]_



be the P [�] _p_ -masses of all atoms, of Bad _m_ [and] [of] [Low] [ Bad] _m_ [,] [and] _[X]_ [the] [left] [side] [of] [Lemma] [13.24;]

so _t <_ qmass (Lemma 13.13) and _X_ _≤_ _l_ . With _c_ = _c_ cont( _ι_ ) and _w_ = 1 _/PW_ ( _ι_ ) _∈_ (0 _,_ 1),



Q( _p_ ) _≤_ _m_ _[−][A]_ Q _m−_ 1




- _mAb_ + _cX_ + _w_ ( _t −_ _b −_ _l_ )� _≤_ _m−A_ Q _m−_ 1� _mAb_ + qmass _w_ + ( _c −_ _w_ ) _X_ - _._



Since P [�] _p_ _≤_ P _p,ω_, Lemma 13.25 gives _m_ _[A]_ _b_ _<_ 80001 [,] [and] [Lemma] [13.24] [gives] _[X]_ _[≤E][ι]_ [.] [So] [the] [bracket]
is less than



1 [q][mass]
8000 [+] _PW_ ( _ι_ ) [+]




- 1
_c_ cont( _ι_ ) _−_
_PW_ ( _ι_ )




_Eι,_



which is at most the error budget (A.2), less than 1 by Lemma A.9(3). 

14. The white and near-top cases and the Fourier bound


This section proves Cases 1 and 2 of the descent step (Section 11) for each index _ι_ _∈{_  - _,_ b _}_ :
the boundary point _p_ for _m_ is white, or black with gap( _p_ ) _≤_ s _ιm_ . With Case 3 (Lemma 13.26)
this gives the descent step beyond the threshold _D∗_ ( _ι_ ), from which (4.2) follows. As in Section 13,
Q _m_ is formed with an exponent _A_ stated in each lemma, and _χ_ = 250063 [and] _[z]_ [are] [the] [constants] [of]
Appendix A.1.


14.1. **Envelope** **factors.** To average the bound of Lemma 11.16(1) over the hold law, we dominate
max( _m −_ _r,_ 1) _[−][A]_ by _m_ _[−][A]_ times the _envelope_ _factor_ _e_ [t] _[m][r]_ (compare [9, (7.42)]), whose average is an
exponential moment; here, for an integer _m ≥_ 1 and _A ≥_ 0,

t _m_ = [4] _[A]_ [(1 + log] _[ m]_ [)] _._ (14.1)

_m_


**Lemma** **14.1** (Envelope bound) **.** _Let_ 0 _≤_ _A ≤_ [5] _[and]_ _[let]_ _[m][ ≥]_ [2] _[and]_ _[r]_ _[≥]_ [1] _[be]_ _[integers.]_ _[Then]_

2 _[,]_

max( _m −_ _r,_ 1) _[−][A]_ _≤_ _m_ _[−][A]_ _e_ [t] _[m][r]_ _,_ (14.2)


_and_ ( _m −_ _r_ ) _[−][A]_ _≤_ _m_ _[−][A]_ _e_ [2] _[Ar/m]_ _if_ 2 _r_ _≤_ _m._ _If_ _m ≥_ 2 [40] _,_ _then_ t _m_ _≤_ _χ/_ 32 _≤_ 1 _/_ 1024 _and_






_r≥_ 1



_ν_ 45( _r_ ) max( _m −_ _r,_ 1) _[−][A]_ _≤_ M45(t _m_ ) _m_ _[−][A]_ _≤_ _e_ _[χ/]_ [2] _m_ _[−][A]_ _._ (14.3)


58 KENNY LAU


_Proof._ If 2 _r_ _≤_ _m_, then (1 _−_ _r/m_ )(1 + 2 _r/m_ ) _≥_ 1 gives ( _m −_ _r_ ) _[−][A]_ _≤_ _m_ _[−][A]_ _e_ [2] _[Ar/m]_, and 2 _A/m ≤_ t _m_ .
If 2 _r_ _>_ _m_, then max( _m_ _−_ _r,_ 1) _[−][A]_ _≤_ 1 = _m_ _[−][A]_ _e_ _[A]_ [ log] _[ m]_ and _A_ log _m_ _≤_ t _mr_ . If _m_ _≥_ 2 [40], then
log _m_ _≤_ _[√]_ _m_ gives t _m_ _≤_ 8 _A/_ _[√]_ _m_ _≤_ _χ/_ 32, because (256 _A/χ_ ) [2] _≤_ (256 _·_ [5] 2 _[·]_ [2500] 63 [)][2] _[<]_ [2][30][;] [and]

_χ/_ 32 _<_ 1 _/_ 1024. Summing (14.2) against _ν_ 45 gives the first inequality of (14.3), and Lemma 10.8(2)
gives M45(t _m_ ) _≤_ _e_ [13][t] _[m][/]_ [4] _≤_ _e_ _[χ/]_ [2] . 

14.2. **The** **white** **case.** At a white boundary point the closing letter at _p_ carries the factor _e_ _[−][z]_,
which outweighs the cost _e_ _[χ/]_ [2] of averaging the envelope factor over one hold.


**Lemma** **14.2** (White boundary points) **.** _Let_ 0 _≤_ _A ≤_ [5] _[let]_ _[m][ ≥]_ [2][40] _[be]_ _[an]_ _[integer,]_ _[and]_ _[let]_ _[p][ ∈P]_

2 _[,]_
_be_ _white_ _with_ _j_ ( _p_ ) + _m_ = _J._ _Then_


Q( _p_ ) _≤_ _e_ _[−][z]_ [+] _[χ/]_ [2] _m_ _[−][A]_ Q _m−_ 1 _≤_ _m_ _[−][A]_ Q _m−_ 1 _._


_Proof._ We follow [9, (7.43)]. The second inequality holds as _χ/_ 2 = 63 _[z]_ [.] [By] [Lemma] [11.12(3)]
5000 _[<]_
and w( _p_ ) = _e_ _[−][z]_, Q( _p_ ) _≤_ _e_ _[−][z]_ [ �] _y_ _[η]_ [(] _[y]_ [)][Q][(] _[p]_ [+] _[y]_ [).] [Every] _[ y]_ _[∈P]_ [has] _[ j]_ [(] _[y]_ [)] _[ ≥]_ [1 and] _[ j]_ [(] _[p]_ [+] _[y]_ [)+] _[m]_ [ =] _[ J]_ [ +] _[j]_ [(] _[y]_ [),]

so Lemma 11.16(1) gives Q( _p_ + _y_ ) _≤_ max( _m −_ _j_ ( _y_ ) _,_ 1) _[−][A]_ Q _m−_ 1. Grouping by _r_ = _j_ ( _y_ ) with (10.2)
and using (14.3) gives the claim. 

14.3. **The** **near-top** **case.** Tao’s Case 2 halts the hold walk at its first passage over the top edge
and uses the reward of the exit points. We instead continue Q through the paid first passage and
one further hold. The first passage then has mass less than qmass at large gaps and at most 1 _−_ _d_ pass
at every gap, while its horizontal advance is about _ω/_ 4 _≤_ s _ιm/_ 4; so the loss ( _m/_ ( _m −_ advance)) _[A]_

of the boundary reduction is paid by the mass.


**Lemma** **14.3** (Black boundary points near the top) **.** _Let_ _ι_ _∈{_ - _,_ b _},_ _let_ 0 _≤_ _A_ _≤_ _Aι,_ _let_ _m_ _≥_ 2 [42]

_be_ _an_ _integer,_ _and_ _let_ _p_ _be_ _black_ _with_ _j_ ( _p_ ) + _m_ = _J_ _and_ _ω_ = gap( _p_ ) _≤_ s _ιm._ _Then_

Q( _p_ ) _≤_ [1999]

2000 _[m][−][A]_ [Q] _[m][−]_ [1] _[.]_



_a_ [P][�] _[p]_ [(] _[a]_ [)][Q][(] _[y]_ 1 _[p]_

_[p]_



_Proof._ Lemma 13.9 with _L_ = 1 gives Q( _p_ ) _≤_ [�]



_Proof._ Lemma 13.9 with _L_ = 1 gives Q( _p_ ) _≤_ [�] _a_ 1 [(] _[a]_ [)).] [For] [an] [atom] _[a]_ [ = (] _[x,]_ **[ b]** [)] [of] [positive]

[P][�] _[p]_ [(] _[a]_ [)][Q][(] _[y]_

mass put _R_ = _j_ ( _x_ ) _≥_ 1 and _U_ = _j_ (pt( _b_ [1] )) _≥_ 1; then _j_ ( _y_ 1 _[p]_ [(] _[a]_ [))+] _[m]_ [ =] _[ J]_ [ +] _[R]_ [+] _[U]_ [, and Lemma 11.16(1)]

gives Q( _p_ ) _≤_ _m_ _[−][A]_ Q _m−_ 1 _Z_ with



_m_
P� _p_ ( _a_ ) _θ_ ( _a_ ) _[A]_ _,_ _θ_ ( _a_ ) =
max( _m −_ _R −_ _U,_ 1) _[∈]_ [[1] _[, m]_ []] _[.]_



_Z_ =






_a_



Put _u_ = _m/_ 4096 and let _G_ be the set of atoms with _R ≤_ _ω/_ 4 + _u_ and _U_ _≤_ _u_ .

_The_ _exceptional_ _atoms._ By (13.1), the horizontal tail of the first passage (Lemma 10.14, with
_u ≥_ 2) bounds the P _p,ω_ -mass of _{R > ω/_ 4+ _u}_ by 4 _e_ _[−][u/]_ [256] if _ω_ _≤_ 5 and by 4 _e_ _[−][u]_ [2] _[/]_ [(2(] _[ω][−]_ [4))] +2 _e_ _[−][u/]_ [256]



otherwise; as 2( _ω_ _−_ 4) _≤_ 4 _m_, both are at most 6 _e_ _[−][m/]_ [2][26] . The mass of _{U_ _>_ _u}_ is ( [11]



otherwise; as 2( _ω_ _−_ 4) _≤_ 4 _m_, both are at most 6 _e_ _[−][m/]_ [2][26] . The mass of _{U_ _>_ _u}_ is ( [11]

16 [)] _[⌊][u][⌋]_ _[≤]_
1116 _[e][−]_ [5] _[u/]_ [16] _[<]_ [ 2] _[e][−][m/]_ [2][26][.] [As] [P][�] _[p]_ _[≤]_ [P] _[p,ω]_ [and] _[θ][A]_ _[≤]_ _[m]_ [3] [(] _[A][ι]_ _[<]_ [ 3),] [the] [contribution] [of] [the] [complement] [of]



_G_ to _Z_ is less than 8 _m_ [3] _e_ _[−][m/]_ [2][26] . With _x_ = _m/_ 2 [42] _≥_ 1, _e_ _[m/]_ [2][26] = _e_ [2][15] _[x]_ _e_ [2][15] _[x]_ _≥_ 2 [32768] _·_ [(2][15] _[x]_ [)][3]



_G_ to _Z_ is less than 8 _m_ _e_ . With _x_ = _m/_ 2 _≥_ 1, _e_ = _e_ _e_ _≥_ 2 _·_, so this

6
is less than 6 _·_ 2 [129] _[−]_ [45] _[−]_ [32768] _<_ 2 _[−]_ [100] .

_Large_ _gaps._ On _G_, _R_ + _U_ _≤_ _ω/_ 4 + _m/_ 2048 _≤_ ( [s] _[ι]_ 1 [so] _[θ]_ [(] _[a]_ [)] _[≤]_ [2048] _[/]_ [(2047] _[ −]_ [512][s] _[ι]_ [).] [If]

4 [+] 2048 [)] _[m]_ [,]
_ω_ _≥_ 2 [34], the total mass of P [�] _p_ is [�] _x_ [F][�] _[p]_ [(] _[x]_ [)] _[ <]_ [ q][mass] [=] 125000 [38177] [(Lemma] [13.13),] [and] [the] [contribution] [of]



_Large_ _gaps._ On _G_, _R_ + _U_ _≤_ _ω/_ 4 + _m/_ 2048 _≤_ ( [s] _[ι]_



_x_ [F][�] _[p]_ [(] _[x]_ [)] _[ <]_ [ q][mass] [=] 125000 [38177]



_ωG_ _≥_ is 2less, thanthe total1000999 mass [by] [Lemma] of P [�] _p_ is [A.7,][�] _x_ [since][F][�] _[p]_ [(] _[x]_ [)] _[A][ <][ ≤]_ [ q][mass] _[A][ι]_ [and][=] 125000 _[θ]_ _[≥]_ [1.][(Lemma] [13.13),] [and] [the] [contribution] [of]

_Small_ _gaps._ If _ω_ _<_ 2 [34], then _ω/_ 4 _<_ 2 [32] _≤_ _m/_ 1024, so on _G_, _R_ + _U_ _<_ 3 _m_ _[θ]_ [(] _[a]_ [)] _[ <]_ [2048] [The]
2048 [and] 2045 [.]
total mass of P [�] _p_ is at most 1 _−_ _d_ pass = [96338641] 10 [8] (Lemma 12.10), and the contribution of _G_ is less



total mass of P [�] _p_ is at most 1 _−_ _d_ pass = 10 [8] (Lemma 12.10), and the contribution of _G_ is less

than 10097 [by] [Lemma] [A.7.] [In] [both] [cases] _[Z]_ _[<]_ 1000 [999] [+ 2] _[−]_ [100] _[<]_ [1999] 2000 [,] [and] [Q] _[m][−]_ [1] _[≥]_ [0.] 

EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 59


14.4. **The** **descent** **step** **and** **the** **Fourier** **bound.**


**Proposition** **14.4** (Descent) **.** _Let_ _ι ∈{_ - _,_ b _}_ _and_ _form_ Q _m_ _with_ _A_ = _Aι._ _For_ _every_ _integer_ _m_ _with_
_D∗_ ( _ι_ ) _≤_ _m ≤_ _J,_ Q _m_ _≤_ Q _m−_ 1 _._


_Proof._ By Definition A.5, _m_ _≥_ _D_ sc( _ι_ ) and _m_ _≥_ _D_ bad( _ι_ ), which is at least 2 [43] by Lemma A.6(1).
By Lemma 11.16(2) it suffices to prove Q( _p_ ) _≤_ _m_ _[−][A][ι]_ Q _m−_ 1 for every _p ∈P_ with _j_ ( _p_ ) + _m_ = _J_ . Fix
such a point.

_Case_ _1._ _p_ is white. Apply Lemma 14.2.
Otherwise _p_ is black, because _j_ ( _p_ ) _≤_ _J_, so it lies in some ∆ _∈_ T by Proposition 9.13.
_Case_ _2._ gap( _p_ ) _≤_ s _ιm_ . Apply Lemma 14.3 with _A_ = _Aι_ .
_Case_ _3._ gap( _p_ ) _>_ s _ιm_ . Apply Lemma 13.26.  


**Lemma** **14.5** (An inverse moment of the first hold) **.** _For_ 1 _<_ _A_ _≤_ [5]



**Lemma** **14.5** (An inverse moment of the first hold) **.** _For_ 1 _<_ _A_ _≤_ [5] _[every]_ _[integer]_ _[J]_ _[≥]_ [2][24] _[,]_

2 _[and]_

- _r≥_ 1 _[ν]_ [45][(] _[r]_ [) max(] _[J]_ _[−]_ _[r,]_ [ 1)] _[−][A]_ _[≤]_ [(] _[J]_ _[−]_ 2 [7] [)] _[−][A][.]_

_Proof._ Put t = [32] _[A]_ 1 [For] _[r]_ _[≤]_ _[J/]_ [32,] _[−]_ [log(1] _[ −]_ _[r/J]_ [)] _[≤]_ [32] _[r]_ [so] [max(] _[J]_ _[−]_ _[r,]_ [ 1)] _[−][A]_ _[≤]_ _[J]_ _[−][A][e]_ [t] _[r]_ [,]

31 _J_ _[≤]_ 1024 [.] 31 _J_ [,]
and these terms sum to at most _J_ _[−][A]_ M45(t) _≤_ _J_ _[−][A]_ _e_ [104] _[A/]_ [(31] _[J]_ [)] (Lemma 10.8(2)). The te _√_ rms with
_r_ _>_ _J/_ 32 are at most ( [11] [)] _[⌊][J/]_ [32] _[⌋]_ _[≤]_ _[e][−][J/]_ [256][,] [and] _[J]_ [3] _[e][−][J/]_ [256] _[<]_ 1 [for] _[J]_ _[≥]_ [2][24][,] [as] [log] _[ J]_ _[≤]_ _J_ . Since




[7]

2 [)] _[−][A][.]_



_Proof._ Put t = [32] _[A]_



45 _√_

[11] [and] _[J]_ [3] _[e][−][J/]_ [256] _[<]_ 1 _[J]_ _[≥]_ [2][24][,] [as] [log] _[ J]_ _[≤]_

16 [)] _[⌊][J/]_ [32] _[⌋]_ _[≤]_ _[e][−][J/]_ [256][,] 8 _J_ [for]



_r_ _>_ _J/_ 32 are at most ( _[≤]_ _[e]_ [,] [and] _[J]_ _[e]_ _[<]_ _[J]_ _[≥]_ [2] [,] [as] [log] _[ J]_ _[≤]_ _J_ . Since

16 [)] 8 _J_ [for]

7 [9] [9] _[A]_ [1] _[e]_ [104] _[A/]_ [(31] _[J]_ [)][ +] [1] _[≤]_ [(1] _[ −]_ [7] 2 _[−]_ [104] 31 [=] 62 [and] 62 _[>]_ 8 [,] 8 _J_ _[< e]_ [7] _[A/]_ [(2] _[J]_ [)] 2 _J_ [)] _[−][A]_ [.]

**Theorem** **14.6** (The Fourier bound) **.** _For_ _each_ _ι ∈{_ - _,_ b _},_ _every_ _integer_ _n ≥_ 1 _and_ _every_ _frequency_
_ξ_ _∈_ _Gn_ _prime_ _to_ 3 _,_



_|µ_ - _n_ ( _ξ_ ) _| ≤_




- _DF_ ( _ι_ )
_n_




- _Aι_
_._



_This_ _is_ (4.2) _._



_Proof._ Write _A_ = _Aι_, _D∗_ = _D∗_ ( _ι_ ) and _DF_ = _DF_ ( _ι_ ) = 2 _D∗_ + 6, so 1 _<_ _A_ _≤_ [5]



_Proof._ Write _A_ = _Aι_, _D∗_ = _D∗_ ( _ι_ ) and _DF_ = _DF_ ( _ι_ ) = 2 _D∗_ + 6, so 1 _<_ _A_ _≤_ [5] 2 [and] _[D][∗]_ _[≥]_ [2][43][.] [If]

_n_ _≤_ _DF_, then _|µ_ - _n_ ( _ξ_ ) _|_ _≤_ 1 _≤_ ( _DF /n_ ) _[A]_ . Let _n_ _>_ _DF_, so _J_ _≥_ ( _n −_ 1) _/_ 2 _>_ _D∗_ + [5] 2 [and] _[J]_ _[≥]_ _[D][∗]_ [+ 3.]



_n_ _≤_ _DF_, then _|µ_ - _n_ ( _ξ_ ) _|_ _≤_ 1 _≤_ ( _DF /n_ ) _[A]_ . Let _n_ _>_ _DF_, so _J_ _≥_ ( _n −_ 1) _/_ 2 _>_ _D∗_ + 2 [and] _[J]_ _[≥]_ _[D][∗]_ [+ 3.]

Form Q and Q _m_ for ( _n, ξ_ ) with the exponent _A_ . Then Q _m_ _≤_ ( _D∗_ _−_ 1) _[A]_ for 0 _≤_ _m ≤_ _J_, by induction
on _m_ : for _m ≤_ _D∗_ _−_ 1 by Lemma 11.15(1), and for _m ≥_ _D∗_ by Proposition 14.4. So Lemma 11.15(2)
with _m_ = _J_ gives Q( _y_ ) _≤_ ( _D∗_ _−_ 1) _[A]_ _dJ_ ( _y_ ) _[−][A]_ for every _y_ _∈P_, where _dJ_ ( _y_ ) = max( _J_ _−_ _j_ ( _y_ ) _,_ 1). By
Proposition 11.13, grouping by _r_ = _j_ ( _y_ ) with (10.2), and Lemma 14.5,




- _D∗_ _−_ 1
_J_ _−_ 7 _/_ 2




- _A_
_._



_η_ ( _y_ )Q( _y_ ) _≤_ ( _D∗_ _−_ 1) _[A]_ [ �]

_r≥_ 1



_ν_ 45( _r_ ) max( _J_ _−_ _r,_ 1) _[−][A]_ _≤_



_|µ_ - _n_ ( _ξ_ ) _| ≤_






_y_



Finally _n_ _≤_ 2 _J_ + 1 gives _DF_ ( _J_ _−_ [7] 2 [)] _[−]_ _[n]_ [(] _[D][∗]_ _[−]_ [1)] _[≥]_ [(2] _[D][∗]_ [+] [6)(] _[J]_ _[−]_ [7] 2 [)] _[−]_ [(2] _[J]_ [+] [1)(] _[D][∗]_ _[−]_ [1)] [=]

8( _J_ _−_ _D∗_ ) _−_ 20 _≥_ 4, so _J_ _[D]_ _−_ _[∗]_ 7 _[−]_ _/_ [1] 2 _[<]_ _[D]_ _n_ _[F]_ [.] 


Finally _n_ _≤_ 2 _J_ + 1 gives _DF_ ( _J_ _−_ [7]




_[F]_  
_n_ [.]



15. Estimates for the first-crossing families


This section proves the facts about scales and first-crossing families used in Sections 5–8: the
growth of scales and levels (Lemma 15.1), prefix-disjointness (Lemma 15.2), the deficit of the
first block family (Lemma 15.8), the deficits of the first-crossing families at every shift and their
mask failure (Lemma 15.7), and the decay and the products of the deficits of the block families
(Lemmas 15.9 and 15.10).


15.1. **Scales** **and** **levels.** The deficit bounds need linear and geometric growth of the scales, the
selector needs _δ_ 29, and propagation needs the levels _kj_ = _⌊δj/_ 4 _⌋_ to reach the mixing gate _n_ 0 = 2 [80]

of Proposition 4.1.


**Lemma** **15.1** (Scales and levels) **.**

(1) _For_ _all_ _i, j_ _∈_ N _,_ _g_ _[j]_ _δi_ _≤_ _δi_ + _j,_ _δj_ _≥_ 16544 + 166 _j_ _and_ 16544 _g_ _[j]_ _≤_ _δj_ _<_ 16644 _g_ _[j]_ _._ _Moreover_

_δ_ 29 = 22095 _._


60 KENNY LAU


(2) _For_ _every_ _j_ _∈_ N _,_ _kj_ _≥_ 2 [12] _g_ _[j]_ _;_ _for_ _j_ _≥_ 9853 _,_ _kj_ _≥_ max( _n_ 0 _,_ 2 [12] _g_ _[j]_ ) _._



_Proof._ For (1), _eδ_ = _⌈δ/_ 100 _⌉_ satisfies _δ/_ 100 _≤_ _eδ_ _≤_ ( _δ_ + 99) _/_ 100, and _eδ_ _≥_ 166 for _δ_ _≥_ 16544.
Hence _δm_ +1 _≥_ _gδm_ and _δm_ +1 _≥_ _δm_ +166 for every _m_, and induction gives the first two bounds and,
with _δ_ 0 = 16544, the lower bound 16544 _g_ _[j]_ . For the upper bound, _δj_ + 100 _≤_ 16644 _g_ _[j]_ by induction:
it is an equality at _j_ = 0, and _δj_ +1 + 100 _≤_ _δj_ + ( _δj_ + 99) _/_ 100 + 100 _<_ _g_ ( _δj_ + 100). Running the
integer recurrence 29 steps from 16544 gives _δ_ 29.



For (2), _kj_ _> δj/_ 4 _−_ 1 _≥_ 4136 _g_ _[j]_ _−_ 1 _≥_ 2 [12] _g_ _[j]_ as _g_ _[j]_ _≥_ 1. The integer comparison 101 [70] _>_ 2 _·_ 100 [70]



gives _g_ [70] _>_ 2, so for _j_ _≥_ 9853 _≥_ 70 _·_ 140, 2 [12] _g_ _[j]_ _≥_ 2 [12] _g_ [9800] _>_ 2 [152] _> n_ 0. 


15.2. **The** **line** **and** **the** **families.** The transfer of Section 4 needs finite prefix-disjoint families;
the first lemma shows that the first-crossing families are such.


**Lemma** **15.2** (Structure of the families) **.** _Let_ _δ_ _≥_ 256 _,_ _u_ _and_ _R_ _≥_ 0 _be_ _integers._ _The_ _line_ _is_
_nondecreasing:_ _Hδ,u_ ( _d_ ) _≤_ _Hδ,u_ ( _d_ + 1) _for_ _integers_ _d_ _≥_ 0 _._ _The_ _family_ FC _u_ ( _δ, R_ ) _is_ _finite_ _and_
_prefix-disjoint,_ _hence_ _so_ _is_ _each_ _of_ _its_ _subfamilies,_ _in_ _particular_ FC( _δ, R_ ) _⊆_ FC _rδ_ ( _δ, R_ ) _._


_Proof._ The line is nondecreasing since _B_ 0 and ( _d −_ _δ_ )+ are nondecreasing and ( _δ −_ _d_ )+ is nonincreasing in _d_ . Words of FC _u_ ( _δ, R_ ) have length at most _d_ [hi] [and letters at most max] _≤_ [hi] _[H][δ,u]_ [(] _[d]_ [)+] _[R]_ [,]



creasing in _d_ . Words of FC _u_ ( _δ, R_ ) have length at most _dδ_ [and letters at most max] _d≤d_ [hi] _δ_ _[H][δ,u]_ [(] _[d]_ [)+] _[R]_ [,]

so the family is finite. Suppose _w_ _∈_ FC _u_ ( _δ, R_ ) of length _d_ is a proper prefix of _w_ _[′]_ _∈_ FC _u_ ( _δ, R_ ).
Since _d_ [lo] _[<]_ _[d]_ _[<]_ _[|][w][′][|]_ [,] [the] [definition] [for] _[w][′]_ [gives] [deg(] _[w]_ [)] [=] [deg] [(] _[w][′]_ [)] _[<]_ _[H][δ,u]_ [(] _[d]_ [),] [while] [the] [definition]



_δ_ [and letters at most max] _d≤d_ [hi]



Since _d_ [lo] _δ_ _[<]_ _[d]_ _[<]_ _[|][w][′][|]_ [,] [the] [definition] [for] _[w][′]_ [gives] [deg(] _[w]_ [)] [=] [deg] _d_ [(] _[w][′]_ [)] _[<]_ _[H][δ,u]_ [(] _[d]_ [),] [while] [the] [definition]

for _w_ gives deg( _w_ ) _≥_ _Hδ,u_ ( _d_ ). 


All deficit estimates below rest on one decomposition of the random word _W_ = ( _a_ 1 _, a_ 2 _, . . ._ ) of
Section 3 and its partial degrees deg _i_ ( _W_ ). For integers _δ_ _≥_ 256 and _u_, provided deg _d_ lo _[<]_

[(] _[W]_ [)]



lo _[<]_

_δ_ [(] _[W]_ [)]




[lo] _δ_ [)] [and] [some] _[d]_ [with] _[d]_ [lo] _δ_



_Hδ,u_ ( _d_ [lo] _δ_




[lo] _δ_ _[< d][ ≤]_ _[d]_ _δ_ [hi]



_Hδ,u_ ( _d_ [lo] _δ_ [)] [and] [some] _[d]_ [with] _[d]_ [lo] _δ_ _[< d][ ≤]_ _[d]_ _δ_ [hi] [satisfies] [deg] _d_ [(] _[W]_ [)] _[ ≥]_ _[H][δ,u]_ [(] _[d]_ [),] [call] [the] [least] [such] _[d]_ [the] [first]

crossing _d_ [ˆ] of _W_ . Then for every _R_ _∈_ N and every length _d_, _W≤d_ _∈_ FC _u_ ( _δ, R_ ) if and only if _d_ = _d_ [ˆ]
and deg ˆ _d_ ( _W_ ) _≤_ _Hδ,u_ ( _d_ [ˆ] ) + _R_ .




[lo] _δ_ _[< d][′]_ _[≤]_ _[d][′′]_ _[≤]_ _[d]_ [hi] _δ_



**Lemma** **15.3** (Covering the deficit) **.** _Let_ _δ_ _≥_ 256 _,_ _u,_ _R ≥_ 0 _be_ _integers,_ _and_ _let_ _d_ [lo]



**Lemma** **15.3** (Covering the deficit) **.** _Let_ _δ_ _≥_ 256 _,_ _u,_ _R ≥_ 0 _be_ _integers,_ _and_ _let_ _dδ_ _[< d]_ _[≤]_ _[d]_ _[≤]_ _[d]_ _δ_ _[.]_

_Let_ _V_ _consist_ _of_ _the_ _words_ _of_ FC _u_ ( _δ, R_ ) _with_ _length_ _in_ [ _d_ _[′]_ _, d_ _[′′]_ ] _._ _Then_



1 _−_ mass( _V_ ) _≤_ P(deg _i_ ( _W_ ) _≥_ _Hδ,u_ ( _i_ ) _for_ _some_ _d_ [lo] _δ_ _[≤]_ _[i < d][′]_ [) +][ P][(deg] _d_ _[′′]_ [(] _[W]_ [)] _[ < H][δ,u]_ [(] _[d][′′]_ [)) + 2] _[−]_ [(] _[R]_ [+1)] _[.]_



_Proof._ We follow [7, proof of (3.6)]. As _V_ is prefix-disjoint, the events that _W_ begins with _w_ _∈V_
are disjoint (Section 4), so mass( _V_ ) is the probability that some prefix of _W_ lies in _V_ . If neither of
the first two events occurs, the first crossing exists and lies in [ _d_ _[′]_ _, d_ _[′′]_ ], so _W_ has a prefix in _V_ unless
the event _O_ occurs that deg ˆ _d_ ( _W_ ) _> Hδ,u_ ( _d_ [ˆ] )+ _R_ . Fix _d_ [lo] _δ_ _[< d][ ≤]_ _[d]_ _δ_ [hi] [and a word (] _[a]_ [1] _[, . . ., a][d][−]_ [1][) whose]




[lo] _δ_ _[< d][ ≤]_ _[d]_ _δ_ [hi]



the event _O_ occurs that deg ˆ _d_ ( _W_ ) _> Hδ,u_ _d_ )+ _R_ . Fix _dδ_ _[< d][ ≤]_ _[d]_ _δ_ [and a word (] _[a]_ [1] _[, . . ., a][d][−]_ [1][) whose]

partial degrees at lengths _d_ [lo] _[, . . ., d][ −]_ [1] [lie] [below] [the] [line;] [its] [degree] _[l]_ [satisfies] _[l]_ _[<]_ _[H][δ,u]_ [(] _[d][ −]_ [1)] _[≤]_



partial degrees at lengths _d_ [lo] _δ_ _[, . . ., d][ −]_ [1] [lie] [below] [the] [line;] [its] [degree] _[l]_ [satisfies] _[l]_ _[<]_ _[H][δ,u]_ [(] _[d][ −]_ [1)] _[≤]_

_Hδ,u_ ( _d_ ) by Lemma 15.2. Given that _W_ begins with this word, _d_ [ˆ] = _d_ is the event _ad_ _≥_ _Hδ,u_ ( _d_ ) _−l ≥_ 1,
and _O_ adds _ad_ _≥_ _Hδ,u_ ( _d_ ) _−l_ + _R_ +1. For the geometric law, P( _a_ 1 _≥_ _c_ + _R_ +1) = 2 _[−]_ [(] _[R]_ [+1)] P( _a_ 1 _≥_ _c_ ) for
_c ≥_ 1. Summing over the disjoint pairs ( _d,_ prefix) gives P( _O_ ) = 2 _[−]_ [(] _[R]_ [+1)] P( _d_ [ˆ] exists) _≤_ 2 _[−]_ [(] _[R]_ [+1)] . 


15.3. **Tail** **bounds** **for** **partial** **degrees.** The two events of Lemma 15.3 are deviations of a partial
degree from twice its length. The sub-Gaussian form of the next lemma serves all scales; its exact
form, with an explicit tilt, gives the sharper bound needed for the first block (Lemma 15.8).


**Lemma** **15.4** (Maximal inequality) **.** _Let_ _d ≥_ 1 _be_ _an_ _integer_ _and_ _x >_ 0 _real._


(1) _If_ 4 _x/_ (9 _d_ ) _≤_ 1 _/_ 32 _,_ _then_



P




- max _≤_ _e_ _[−]_ [2] _[x]_ [2] _[/]_ [(9] _[d]_ [)] _,_ P(deg _d_ ( _W_ ) _−_ 2 _d ≤−x_ ) _≤_ _e_ _[−]_ [2] _[x]_ [2] _[/]_ [(9] _[d]_ [)] _._
1 _≤i≤d_ [(deg] _[i]_ [(] _[W]_ [)] _[ −]_ [2] _[i]_ [)] _[ ≥]_ _[x]_


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 61


(2) _If_ 0 _< θ_ _<_ 1 _,_ _then_




- max _≤_ [(1 +] _[ θ]_ [)] _[−][x]_
1 _≤i≤d_ [(deg] _[i]_ [(] _[W]_ [)] _[ −]_ [2] _[i]_ [)] _[ ≥]_ _[x]_ (1 _−_ _θ_ [2] ) _[d]_




_[.]_
(1 _−_ _θ_ [2] ) _[d]_



P




[(1 +] _[ θ]_ [)] _[−][x]_ _[,]_ P(deg _d_ ( _W_ ) _−_ 2 _d ≤−x_ ) _≤_ [(1] _[ −]_ _[θ]_ [)] _[x]_

(1 _−_ _θ_ [2] ) _[d]_ (1 _−_ _θ_ [2] )



_Proof._ For 0 _<_ _y_ _<_ 2 the geometric series gives E _y_ _[a]_ [1] _[−]_ [2] = 1 _/_ ( _y_ (2 _−_ _y_ )) _≥_ 1. If _y_ _≥_ 1, the
process ( _y_ [deg] _[i]_ [(] _[W]_ [)] _[−]_ [2] _[i]_ ) _i≤d_ is therefore a nonnegative submartingale, and Doob’s maximal inequality

[2, Theorem 4.4.2] gives _y_ _[x]_ P(max _i≤d_ (deg _i_ ( _W_ ) _−_ 2 _i_ ) _≥_ _x_ ) _≤_ E _y_ [deg] _[d]_ [(] _[W]_ [)] _[−]_ [2] _[d]_ = ( _y_ (2 _−_ _y_ )) _[−][d]_ . If _y_ _≤_ 1,
Markov’s inequality gives P(deg _d_ ( _W_ ) _−_ 2 _d ≤−x_ ) _≤_ _y_ _[x]_ ( _y_ (2 _−_ _y_ )) _[−][d]_ . Part (2) is the case _y_ = 1 _± θ_ .
For (1) take _y_ = _e_ _[±]_ [t] with t = 4 _x/_ (9 _d_ ): then ( _y_ (2 _−_ _y_ )) _[−]_ [1] = Mgeo( _±_ t) _≤_ _e_ [9][t][2] _[/]_ [8] by Lemma 4.2, and

_−_ t _x_ + 9 _d_ t [2] _/_ 8 = _−_ 2 _x_ [2] _/_ (9 _d_ ). 

15.4. **Deficits** **of** **first-crossing** **families.** Lemma 15.3 is applied to the block families through
central length ranges (Lemmas 15.5, 15.6 and 15.8) and to every shift 0 _≤_ _u ≤_ 2 _rδ_, as the terminal
extension needs (Lemma 15.7).


**Lemma** **15.5** (Central length ranges) **.** _Let_ _δ_ _≥_ 256 _,_ _R ≥_ 0 _and_ _y_ _be_ _integers_ _with_ 1000 _≤_ _y_ _≤_ _δ/_ 8 _,_
_and_ _let_ _Vy_ _consist_ _of_ _the_ _words_ _of_ FC _rδ_ ( _δ, R_ ) _with_ _length_ _in_ [ _δ −_ _y, δ_ + _y_ ] _._ _Then_




         1 _−_ mass( _Vy_ ) _≤_ 2 exp _−_ [2(207] _[y/]_ [500)][2]

9( _δ_ + _y_ )




+ 2 _[−]_ [(] _[R]_ [+1)] _._



_Proof._ Put _x_ = 207 _y/_ 500. Since _y_ _≤_ _δ/_ 8 _<_ 3 _δ/_ 5 _−_ 1 _≤_ _ℓδ_, Lemma 15.3 applies with _d_ _[′]_ = _δ −_ _y_,
_d_ _[′′]_ = _δ_ + _y_ . The shift cancels: _Hδ,rδ_ ( _i_ ) = 2 _δ_ + _B_ 0(( _i −_ _δ_ )+) _−_ _B_ 0(( _δ −_ _i_ )+). If _d_ [lo] _δ_ _[≤]_ _[i]_ _[<]_ _[δ][ −]_ _[y]_ [and]

deg _i_ ( _W_ ) _≥_ _Hδ,rδ_ ( _i_ ), then



deg _i_ ( _W_ ) _−_ 2 _i ≥_ 2( _δ −_ _i_ ) _−_ _B_ 0( _δ −_ _i_ ) _>_ (2 _−_ log2 3)( _δ −_ _i_ ) _−_ 1 _>_ 200 [83] _[y][ −]_ [1] _[ ≥]_ _[x,]_



by _B_ 0( _n_ ) _< n_ log2 3+1 (Section 5), 2 _−_ log2 3 _>_ 200 [83] [(Lemma A.1(1)) and (] 200 [83] _[−]_ 500 [207] [)] _[y]_ [=] _[ y/]_ [1000] _[ ≥]_ [1.]

If deg _δ_ + _y_ ( _W_ ) _<_ _Hδ,rδ_ ( _δ_ + _y_ ) = 2 _δ_ + _B_ 0( _y_ ), then deg _δ_ + _y_ ( _W_ ) _−_ 2( _δ_ + _y_ ) _<_ _B_ 0( _y_ ) _−_ 2 _y_ _<_ 1 _−_ (2 _−_
log2 3) _y_ _<_ _−x_ . Also 4 _x/_ (9( _δ_ + _y_ )) _≤_ 94 _·_ 500 _·_ 207 _·_ 8 _[<]_ 321 [.] [Lemma] [15.4(1)] [with] _[d]_ [=] _[δ]_ [ +] _[ y]_ [bounds] [the] [two]
events of Lemma 15.3 by _e_ _[−]_ [2] _[x]_ [2] _[/]_ [(9(] _[δ]_ [+] _[y]_ [))] each. 

**Lemma** **15.6** (Deficit of the block families) **.** _Let_ _δ_ _≥_ 16544 _and_ _R ≥_ 0 _be_ _integers._ _Then_




           -            1 _−_ mass(FC( _δ, R_ )) _≤_ 2 exp _−_ [529] + 2 _δ_ _[−]_ [3] _[/]_ [2] + 2 _[−]_ [(] _[R]_ [+1)] _._

[(] _[δ][ −]_ [14)]
10 [6]



_Proof._ Put _y_ sq = - ~~�~~ 32 _δ ⌈_ log2 _δ⌉_ �, _y_ lin = _⌊δ/_ 8 _⌋_ and _y_ = min( _y_ sq _, y_ lin). As _⌊_ 3 _δ/_ 5 _⌋−_ 1 _>_ _δ/_ 8 _≥_ _y_ lin,

_y_ _≤_ _ℓ_ [c][,] [so] [FC(] _[δ, R]_ [)] [=] _[V][ℓ]_ [c] _[⊇V][y]_ [in] [the] [notation] [of] [Lemma] [15.5.] Also _y_ lin _≥_ 2068 and _y_ [2] _[≥]_



_Proof._ Put _y_ sq =




[c] _δ_ _[⊇V][y]_ [in] [the] [notation] [of] [Lemma] [15.5.] Also _y_ lin _≥_ 2068 and _y_ [2]



_y_ _≤_ _ℓ_ [c] _δ_ [,] [so] [FC(] _[δ, R]_ [)] [=] _[V][ℓ]_ [c] _δ_ _[⊇V][y]_ [in] [the] [notation] [of] [Lemma] [15.5.] Also _y_ lin _≥_ 2068 and _y_ sq [2] _[≥]_

32 _·_ 16544 _·_ 15 _>_ 1000 [2], so 1000 _≤_ _y_ _≤_ _δ/_ 8, and Lemma 15.5 gives 1 _−_ mass(FC( _δ, R_ )) _≤_ 2 _e_ _[−]_ [x] +2 _[−]_ [(] _[R]_ [+1)]




[c] _δ_ [,] [so] [FC(] _[δ, R]_ [)] [=] _[V][ℓ]_ [c]



with x = _c_ w _y_ [2] _/_ ( _δ_ + _y_ ) and _c_ w = 2(207 _/_ 500) [2] _/_ 9 = 4761 _/_ 125000.

_Case_ _y_ lin _≤_ _y_ sq _._ Then _y_ = _y_ lin _≥_ ( _δ −_ 7) _/_ 8. As x increases with _y_ _>_ 0,



x _≥_ _c_ w



( _δ −_ 7) [2] [529]

[(] _[δ][ −]_ [14)] _[,]_
8(9 _δ −_ 7) _[≥]_ _[c]_ 72 [w] [(] _[δ][ −]_ [14) =] 10 [6]



since 9( _δ −_ 7) [2] _−_ ( _δ −_ 14)(9 _δ −_ 7) = 7 _δ_ + 343 _>_ 0.



_Case_ _y_ sq _<_ _y_ lin _._ Then _δ_ + _y_ _≤_ 9 _δ/_ 8 and _y_ [2] _≥_ 32 _δ_ log2 _δ_, so x _≥_ [256] 9 _[c]_ [w]



9 _[c]_ [w] log2 _δ_ _≥_ [3] 2



_Case_ _y_ sq _<_ _y_ lin _._ Then _δ_ + _y_ _≤_ 9 _δ/_ 8 and _y_ _≥_ 32 _δ_ log2 _δ_, so x _≥_ 9 [w] log2 _δ_ _≥_ 2 [log] _[ δ]_ [,] [because]

256 _c_ w = [16928] [3] [347] [3] [(Lemma] [A.1(3)).] [Hence] [2] _[e][−]_ [x] _[≤]_ [2] _[δ][−]_ [3] _[/]_ [2][.] 9 15625 _[>]_ 2 _[·]_ 500 _[>]_ 2 [log 2]

**Lemma** **15.7** (First-crossing families and the mask) **.** _Let_ _δ_ _≥_ 256 _,_ _R_ _≥_ 0 _and_ 0 _≤_ _u_ _≤_ 2 _rδ_ _be_
_integers._ _Then_

1 _−_ mass(FC _u_ ( _δ, R_ )) _≤_ 2 [116] _δ_ _[−]_ [6] + 2 _[−]_ [(] _[R]_ [+1)] _,_

mass( _{w_ _∈_ FC _u_ ( _δ, R_ ) : 2 _|w| > Hδ,u_ ( _|w|_ ) + _⌊δ/_ 8 _⌋}_ ) _≤_ 2 [113] _δ_ _[−]_ [6] ;


_the_ _words_ _of_ _the_ _second_ _set_ _are_ _those_ _failing_ _the_ _mask_ (5.9) _at_ _scale_ _δ_ _and_ _shift_ _u._




[16928] [3] [347] [3] [(Lemma] [A.1(3)).] [Hence] [2] _[e][−]_ [x] _[≤]_ [2] _[δ][−]_ [3] _[/]_ [2][.] 
15625 _[>]_ 2 _[·]_ 500 _[>]_ 2 [log 2]


62 KENNY LAU



_Proof._ We follow [7, proofs of Proposition 5.2 and Lemma 5.1], with smaller constants. Apply
Lemma 15.3 with _d_ _[′]_ = _d_ [lo] [+ 1,] _[d][′′]_ [=] _[d]_ [hi][.] [From] _[δ]_ _[−]_ _[d]_ [lo] [=] _[d]_ [hi] _[−]_ _[δ]_ [=] _[ℓ][δ]_ [,] [the] [definition] [of] _[r][δ]_ [and]




[lo] _δ_ [+ 1,] _[d][′′]_ [=] _[d]_ [hi] _δ_




[lo] _δ_ [=] _[d]_ [hi] _δ_




[hi] _δ_ [.] [From] _[δ]_ _[−]_ _[d]_ [lo] _δ_



Lemma 15.3 with _d_ = _d_ [lo] _δ_ [+ 1,] _[d]_ [=] _[d]_ [hi] _δ_ [.] [From] _[δ]_ _[−]_ _[d]_ [lo] _δ_ [=] _[d]_ [hi] _δ_ _[−]_ _[δ]_ [=] _[ℓ][δ]_ [,] [the] [definition] [of] _[r][δ]_ [and]

0 _≤_ _u ≤_ 2 _rδ_,
_Hδ,u_ ( _d_ [lo] _δ_ [)] _[ ≥]_ [2] _[d]_ _δ_ [lo] [+ 2] _[e][δ][,]_ _Hδ,u_ ( _d_ [hi] _δ_ [)] _[ ≤]_ [2] _[d]_ _δ_ [hi] _[−]_ [2] _[e][δ][.]_




[lo] _δ_ [+ 2] _[e][δ][,]_ _Hδ,u_ ( _d_ [hi] _δ_




[lo] _δ_ [)] _[ ≥]_ [2] _[d]_ _δ_ [lo]




[hi] _δ_ [)] _[ ≤]_ [2] _[d]_ _δ_ [hi]



_δ_ _[−]_ [2] _[e][δ][.]_



So both events of Lemma 15.3 lie in _{|_ deg _i_ ( _W_ ) _−_ 2 _i|_ _≥_ 2 _eδ}_ for _i_ = _d_ [lo] _δ_




[lo] _δ_ [and] _[i]_ [=] _[d]_ [hi] _δ_



So both events of Lemma 15.3 lie in _{|_ deg _i_ ( _W_ ) _−_ 2 _i|_ _≥_ 2 _eδ}_ for _i_ = _dδ_ [and] _[i]_ [=] _[d]_ _δ_ [,] [respectively.]

As _eδ_ _≥_ _δ/_ 100 and _i_ _≤_ 2 _δ_, the exponent in (4.6) is at least _δ/_ 160000. The bound _e_ _[−][δ/]_ [160000] _≤_
6! ( _δ/_ 160000) _[−]_ [6] then gives 1 _−_ mass(FC _u_ ( _δ, R_ )) _≤_ 4 _·_ 6! _·_ 160000 [6] _δ_ _[−]_ [6] +2 _[−]_ [(] _[R]_ [+1)], with 4 _·_ 6! _·_ 160000 [6] _<_
2 [116] .
For the mask, let _V_ be the set of failing words; it is prefix-disjoint. If _w_ _∈V_ has length _d_, its prefix
of length _d−_ 1 _≥_ _d_ [lo] [has degree at most] _[ H][δ,u]_ [(] _[d][−]_ [1)] _[−]_ [1] _[ ≤]_ _[H][δ,u]_ [(] _[d]_ [)] _[−]_ [1] _[ ≤]_ [2] _[d][−⌊][δ/]_ [8] _[⌋−]_ [2, so deg] [(] _[W]_ [)] _[−]_




[lo] _δ_ [has degree at most] _[ H][δ,u]_ [(] _[d][−]_ [1)] _[−]_ [1] _[ ≤]_ _[H][δ,u]_ [(] _[d]_ [)] _[−]_ [1] _[ ≤]_ [2] _[d][−⌊][δ/]_ [8] _[⌋−]_ [2, so deg] _d−_ 1 [(] _[W]_ [)] _[−]_



_δ_ _[−]_ [1]
2( _d−_ 1) _≤−⌊δ/_ 8 _⌋≤−δ/_ 16 if _W_ begins with _w_ . Hence mass( _V_ ) _≤_ [�] _[d]_ [hi]
_i_ = _d_ [lo]




[lo] _δ_ [P][(] _[|]_ [ deg] _[i]_ [(] _[W]_ [)] _[−]_ [2] _[i][| ≥]_ _[δ/]_ [16).]



There are at most 2 _δ_ terms, each at most 2 _e_ _[−][δ/]_ [16384] by (4.6), and _e_ _[−][δ/]_ [16384] _≤_ 7! ( _δ/_ 16384) _[−]_ [7] gives
mass( _V_ ) _≤_ 4 _·_ 7! _·_ 16384 [7] _δ_ _[−]_ [6] _<_ 2 [113] _δ_ _[−]_ [6] . 


The average at generation _j_ 0 (Section 6) needs the first block family far more precisely than
Lemma 15.6 gives; the exact tilts of Lemma 15.4(2) provide it.


**Lemma** **15.8** (The first block family) **.** 1 _−_ mass(FC( _δ_ 0 _, R_ 0)) _<_ 1 _/_ 20000000 _._


_Proof._ Here _δ_ = _δ_ 0 = 16544 and _R_ 0 = 29, so _ℓδ_ = 9926, _d_ [lo] _δ_ = 6618 and _⌈_ log2 _δ⌉_ = 15; as

2817 [2] _<_ 32 _·_ 16544 _·_ 15 _≤_ 2818 [2], _ℓ_ [c] _δ_ [= 2818,] [and] [FC(] _[δ,]_ [ 29)] [consists] [of] [the] [words] [of] [FC] _[r]_ _δ_ [(] _[δ,]_ [ 29)] [with]
length in [13726 _,_ 19362]. Apply Lemma 15.3 with _d_ _[′]_ = 13726 and _d_ _[′′]_ = 19362; the shift cancels as
in the proof of Lemma 15.5.

If 6618 _≤_ _i_ _<_ 13726 and deg _i_ ( _W_ ) _≥_ _Hδ,rδ_ ( _i_ ), then _m_ = _δ_ _−_ _i_ _≥_ 2819 and deg _i_ ( _W_ ) _−_ 2 _i_ _≥_
2 _m −_ _B_ 0( _m_ ) _>_ 200 [83] _[m][ −]_ [1] _[ >]_ [ 1168,] [so] [the] [integer] [deg] _[i]_ [(] _[W]_ [)] _[ −]_ [2] _[i]_ [is] [at] [least] [1169.] [Lemma] [15.4(2)] [with]
_d_ = 13725 and _θ_ = [1] [,] [and] [1 +] _[ s][ ≤]_ _[e][s]_ [,] [bound] [the] [first] [event] [of] [Lemma] [15.3] [by]



= [1] [and] [1 +] _[ s][ ≤]_ _[e][s]_ [,] [bound] [the] [first] [event] [of] [Lemma] [15.3] [by]

24 [,]

- 24 �1169� 576 �13725 - 
_≤_ exp _−_ [1169] + [13725] = _e_ _[−]_ [13162] _[/]_ [575] _< e_

25 575 25 575



575



�1169� 576

575





_−_ [1169]



�13725
_≤_ exp



+ [13725]
25 575




= _e_ _[−]_ [13162] _[/]_ [575] _< e_ _[−]_ [22] _._



If deg19362( _W_ ) _<_ _Hδ,rδ_ (19362) = 2 _δ_ + _B_ 0(2818), then deg19362( _W_ ) _−_ 2 _·_ 19362 _≤_ _B_ 0(2818) _−_ 5637,
and _B_ 0(2818) _−_ 5636 _<_ 1 _−_ [83] _[·]_ [2818] _[ <][ −]_ [1168,] [so deg][19362][(] _[W]_ [)] _[−]_ [2] _[·]_ [19362] _[ ≤−]_ [1170.] [Lemma 15.4(2)]



and _B_ 0(2818) _−_ 5636 _<_ 1 _−_ 200 _[·]_ [2818] _[ <][ −]_ [1168,] [so deg][19362][(] _[W]_ [)] _[−]_ [2] _[·]_ [19362] _[ ≤−]_ [1170.] [Lemma 15.4(2)]

with _d_ = 19362 and _θ_ = [1] [bounds] [the] [second] [event] [by]



and _θ_ = [the] [second] [event] [by]

32 [bounds]

- 31 �1170� 1024 �19362 
_≤_ exp _−_ [1170] +

32 1023 32



1023



�1170� 1024

1023





_−_ [1170]



�19362
_≤_ exp



+ [19362]
32 1023




= _e_ _[−]_ [96221] _[/]_ [5456] _< e_ _[−]_ [35] _[/]_ [2] _._



By Lemma A.1(4) with _k_ = 60 and _k_ = 50, _e_ [22] _>_ 3 _·_ 10 [9] and _e_ [35] _[/]_ [2] _>_ 39 _·_ 10 [6], and 3 _·_ 101 [9] [+] 39 _·_ 110 [6] [+2] _[−]_ [30] [=]
2200586851 1   81788928000000000 _[<]_ 20000000 [.]


15.5. **Deficits** **along** **the** **scale** **sequence.** At the scales _δj_, Lemma 15.6 gives the decay of the
block deficits used for propagation and the lower bound on products of block masses used in
Lemma 6.6. The cap terms satisfy


2 _[−]_ [(] _[R][j]_ [+1)] _≤_ 2 _[−]_ [29] 2 _[−][j/]_ [56] ( _j_ _∈_ N) _,_ (15.1)


since _Rj_ + 1 = 30 + _⌊j/_ 56 _⌋≥_ 29 + ( _j_ + 1) _/_ 56.


**Lemma** **15.9** (Decay of the block deficits) **.** _For_ _every_ _j_ _∈_ N _,_ 1 _−_ mass(FC( _δj, Rj_ )) _≤_ [1] 2 _[g][−]_ [3] _[j/]_ [2] [+]

2 _[−]_ [29] 2 _[−][j/]_ [56] _._


_Proof._ Put _c_ = 529 _/_ 10 [6] . By Lemma 15.1, _δj_ _−_ 14 _≥_ 16530 + 166 _j_, and 166 _c_ _>_ 2003 _[≥]_ 2 [3] [log] _[ g]_ [as]
log _g_ _<_ 1001 [;] [with] _[e]_ [16530] _[c]_ _[≥]_ [1 + 16530] _[c >]_ [ 8] [this] [gives] [2] _[e][−][c]_ [(] _[δ][j]_ _[−]_ [14)] _[≤]_ 4 [1] _[g][−]_ [3] _[j/]_ [2][.] [Also] _[δ][j]_ _[≥]_ [16544] _[g][j]_ [gives]



2 _δj_ _[−]_ [3] _[/]_ [2] _≤_ 2 _·_ 16544 _[−]_ [3] _[/]_ [2] _g_ _[−]_ [3] _[j/]_ [2] _≤_ [1] 4




[1] [Lemma] [15.6] [and] [(15.1)] [conclude.] 
4 _[g][−]_ [3] _[j/]_ [2][.]


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 63


**Lemma** **15.10** (Products of block masses) **.** _For_ _all_ _integers_ 0 _≤_ _j_ 1 _≤_ _j_ 2 _,_




 

_j_ 1 _≤j<j_ 2



mass(FC( _δj, Rj_ )) _>_ [199]

200 _[.]_



_Proof._ All factors lie in [0 _,_ 1] (Lemma 15.2), so the product is at least 1 _−_ [�] _j≥_ 0 [(1] _[−]_ [mass(FC(] _[δ][j][, R][j]_ [))).]

We bound the three sums arising from Lemma 15.6. With _c_ = 529 _/_ 10 [6], _δj_ _−_ 14 _≥_ 16530 + 166 _j_



_Proof._ All factors lie in [0 _,_ 1] (Lemma 15.2), so the product is at least 1 _−_ [�]



gives [�] _j_ [2] _[e][−][c]_ [(] _[δ][j]_ _[−]_ [14)] _[≤]_ [2] _[e][−]_ [16530] _[c][/]_ [(1] _[ −]_ _[e][−]_ [166] _[c]_ [),] [where] [1] _[ −]_ _[e][−]_ [166] _[c]_ _[≥]_ [166] _[c][ −]_ [(166] _[c]_ [)][2] _[/]_ [2] _[>]_ 100083 [and]

_e_ [16530] _[c]_ _>_ 6275 (Lemma A.1(4) with _k_ = 40). Next _δj_ _≥_ 16544 _g_ _[j]_, 16544 [3] _≥_ 2127000 [2] and 1 _−_
_g_ _[−]_ [3] _[/]_ [2] _≥_ 1 _−_ _g_ _[−]_ [1] = 1011 [give] [�] _j_ [2] _[δ]_ _j_ _[−]_ [3] _[/]_ [2] _≤_ 2127000202 [.] Each value of _⌊j/_ 56 _⌋_ occurs 56 times, so



gives [�]



_g_ _[−]_ [3] _[/]_ [2] _≥_ 1 _−_ _g_ _[−]_ [1] = 1011 [give] [�] _j_ [2] _[δ]_ _j_ _≤_ 2127000202 [.] Each value of _⌊j/_ 56 _⌋_ occurs 56 times, so

- _j_ [2] _[−]_ [(] _[R][j]_ [+1)] _[≤]_ [56] _[ ·]_ [ 2] _[−]_ [29][.] [Finally]


2 202 1

[1000] + [56]                          
_[<]_
6275 _[·]_ 83 2127000 [+] 2 [29] 200 _[.]_


16. Sources and the histogram estimate


This section proves the spread of the sources (Lemma 16.1), used in Lemmas 6.10 and 6.8, and
the histogram estimate (5.8) (Proposition 16.5) used in Section 6. The arguments are those of [7,
proof of Proposition 3.1], made explicit.


16.1. **Sources.**


**Lemma** **16.1** (Spread of the sources) **.** _Let_ _t ≥_ 16 [16544] _be_ _odd_ _and_ _j_ _∈_ N _._ _For_ _all_ _w, w_ _[′]_ _∈_ _Lj,_


_sw′_ _≤_ 2 _[R]_ [Σ] _sw._



_Proof._ Multiplying the bounds of Lemma 5.3 over _i_ _<_ _j_, starting from _sw<_ 0 = _sw′_



_Proof._ Multiplying the bounds of Lemma 5.3 over _i_ _<_ _j_, starting from _sw<_ 0 = _sw<′_ 0 [=] _[t]_ [,] [gives]

_sw_ _≥_ _t_ [�] _i<j_ 14 [(4] _[/]_ [3)] _[δ][i]_ [and] _[s][w][′]_ _[≤]_ _[t]_ [ �] _i<j_ [2] _[R][i]_ [+1][(4] _[/]_ [3)] _[δ][i]_ [.] [Divide.] 


_i<j_



14 [(4] _[/]_ [3)] _[δ][i]_ [and] _[s][w][′]_ _[≤]_ _[t]_ [ �] _i<j_ [2] _[R][i]_ [+1][(4] _[/]_ [3)] _[δ][i]_ [.] [Divide.] 


16.2. **Offsets** **of** **selected** **words.** The selector pins down the offset of every selected word of at
least 29 blocks; this places the sources of the words of one length and degree in a short interval
(Lemma 16.3).


**Lemma** **16.2** (Offsets of selected words) **.** _Let_ _j_ _≥_ 29 _and_ _w_ = _v_ 0 _· · · vj−_ 1 _∈_ _L_ [¯] _j._ _Then_ 0 _<_ off( _w_ ) _≤_

3
4 [+ 2] _[−]_ [8] _[.]_


_Proof._ For 29 _≤_ _i ≤_ _j_ put - _i_ = off( _vi · · · vj−_ 1), so - _j_ = 0 and - _i_ = off( _vi_ ) + wt( _vi_ )o _i_ +1 _≥_ 0 for _i < j_
by (3.2). By Lemma 5.2, off( _vi_ ) _<_ 2 _[δ][i]_ and wt( _vi_ ) _<_ 16 _[−][e][δi]_ . If - _i_ +1 _≤_ 2 _[δ][i]_ [+1][+1], then, as _eδi_ _≥_ 1 and
_δi_ +1 = _δi_ + _eδi_,

          - _i_ _≤_ 2 _[δ][i]_ + 16 _[−][e][δi]_ _·_ 2 _[δ][i]_ [+] _[e][δi]_ [+1] = 2 _[δ][i]_ + 2 _[δ][i]_ [+1] _[−]_ [3] _[e][δi]_ _≤_ 2 _[δ][i]_ [+1] _._


Downward induction from _i_ = _j_ gives 0 _≤_ o29 _≤_ 2 _[δ]_ [29][+1] . By (3.2),



off( _w_ ) = off( _v_ 0) +




- wt( _w<i_ ) off( _vi_ ) + wt( _w<_ 29)o29 _,_

0 _<i<_ 29



with all terms nonnegative and the first positive. Since [�] _l<i_ _[e][δ]_ _l_ [=] _[δ][i]_ _[−]_ _[δ]_ [0] _[≥]_ [166] _[i]_ [(Lemma] [15.1),]

wt( _w<i_ ) _<_ 16 _[−]_ [166] _[i]_ . With (5.5), the middle sum is at most [�] _i≥_ 1 [2][600] _[−]_ [664] _[i]_ _[<]_ [ 2] _[−]_ [63][, and, as] _[ δ]_ [29] _[ −]_ _[δ]_ [0] [=]



with all terms nonnegative and the first positive. Since [�]



wt( _w<i_ ) _<_ 16 _[−]_ [166] _[i]_ . With (5.5), the middle sum is at most [�] _i≥_ 1 [2][600] _[−]_ [664] _[i]_ _[<]_ [ 2] _[−]_ [63][, and, as] _[ δ]_ [29] _[ −]_ _[δ]_ [0] [=]

5551, the last term is less than 16 _[−]_ [5551] 2 [22096] = 2 _[−]_ [108] . Hence off( _w_ ) _<_ [3] 4 [+ 2] _[−]_ [62][.]


64 KENNY LAU


16.3. **The** **histogram** **estimate.** The histogram estimate (5.8) follows from a uniform bound on
the _histogram_ of _Lj_ = _Lj_ ( _t_ ) at level _q_, defined for a positive odd integer _t_, integers _j, q_ _≥_ 0 and
_y_ _∈_ _Gq_ by



Ξ _j,q_ ( _t_ ; _y_ ) =




 - wt( _w_ ) _._


_w∈Lj_

[ _sw_ ] _q_ = _y_



It is bounded by splitting according to the length and the degree of _w_ . Words with the same
pair share their weight, their sources are distinct, and by Lemma 16.2 those sources lie in a short
interval.


**Lemma** **16.3** (Words of one length and degree) **.** _Let_ _t_ _be_ _a_ _positive_ _odd_ _integer,_ _j_ _≥_ 9853 _,_ 0 _≤_ _q_ _≤_
2 _δj,_ _y_ _∈_ _Gq,_ _and_ _d, l ∈_ Z _._ _Then_



3 _[q]_ - wt( _w_ ) _<_ [97]

128 _[.]_

_w∈Lj_ _,_ _|w|_ = _d,_ deg( _w_ )= _l_

[ _sw_ ] _q_ = _y_



_Proof._ All words _w_ in the sum have the same weight wt( _w_ ) = 3 _[d]_ _·_ 2 _[−][l]_, and _t_ = wt( _w_ ) _sw_ + off( _w_ )
by (3.1). Lemma 16.2 places _sw_ = ( _t −_ off( _w_ )) _/_ wt( _w_ ) in an interval of length ( [3] [+ 2] _[−]_ [8][) wt(] _[w]_ [)] _[−]_ [1][.]



by (3.1). Lemma 16.2 places _sw_ = ( _t −_ off( _w_ )) _/_ wt( _w_ ) in an interval of length ( [3] 4 [+ 2] _[−]_ [8][) wt(] _[w]_ [)] _[−]_ [1][.]

A word valid at _t_ is determined by its length and its source (proof of Lemma 3.3), so the sources
in the sum are distinct integers congruent to _y_ modulo 3 _[q]_ in this interval; there are at most
( [3] [of] [them.] [The] [left] [side] [is] [therefore] [at] [most] [3]

4 [+ 2] _[−]_ [8][) wt(] _[w]_ [)] _[−]_ [1][3] _[−][q]_ [ + 1] 4 [+ 2] _[−]_ [8][ + 3] _[q]_ [ wt(] _[w]_ [).]
By Lemma 5.2, wt( _vi_ ) _<_ 16 _[−][e][δi]_ for every block _vi_ of _w_, and [�] _i<j_ _[e][δ]_ _i_ [=] _[δ][j]_ _[−]_ _[δ]_ [0][,] [so] [wt(] _[w]_ [)] _[<]_

16 [16544] _[−][δ][j]_ . With 3 _[q]_ _≤_ 9 _[δ][j]_ and 16 _·_ 9 [5] _<_ 16 [5],




[3] [of] [them.] [The] [left] [side] [is] [therefore] [at] [most] [3]

4 [+ 2] _[−]_ [8][) wt(] _[w]_ [)] _[−]_ [1][3] _[−][q]_ [ + 1] 4 [+ 2] _[−]_ [8][ + 3] _[q]_ [ wt(] _[w]_ [).]
By Lemma 5.2, wt( _vi_ ) _<_ 16 _[−][e][δi]_ for every block _vi_ of _w_, and [�] _i<j_ _[e][δ]_ _i_ [=] _[δ][j]_ _[−]_ _[δ]_ [0][,] [so]



3 _[q]_ wt( _w_ ) _<_ 2 [66176] (9 _/_ 16) _[δ][j]_ _≤_ 2 [66176] _[−]_ [4] _[⌊][δ][j]_ _[/]_ [5] _[⌋]_ _≤_ 2 _[−]_ [1255536] _,_

using _δj_ _≥_ 16544 + 166 _·_ 9853 = 1652142 (Lemma 15.1). Since 4 [3] [+ 2] _[−]_ [8] [+ 2] _[−]_ [8] [=] 12897 [,] [the] [lemma]

follows. 


**Lemma** **16.4** (Lengths and degrees of words) **.** _Let_ _t_ _be_ _a_ _positive_ _odd_ _integer_ _and_ _j_ _≥_ 9853 _._



(1) _The_ _lengths_ _|w|,_ _w_ _∈_ _Lj,_ _take_ _at_ _most_ 2 [�] _i<j_ _[ℓ]_ _δ_ [c] _i_ [+ 1] _[ <]_ [ 37170] _[√][j g][j/]_ [2] _[values.]_

(2) _For_ _each_ _length,_ _the_ _degrees_ deg( _w_ ) _,_ _w_ _∈_ _Lj,_ _take_ _fewer_ _than_ _R_ Σ _values._



_i<j_ _[ℓ]_ _δ_ [c]



(1) _The_ _lengths_ _|w|,_ _w_ _∈_ _Lj,_ _take_ _at_ _most_ 2 [�]



_Proof._ For (1), every block _vi_ of _w_ has length in [ _δi −_ _ℓ_ [c] _δ_



_Proof._ For (1), every block _vi_ of _w_ has length in [ _δi −_ _ℓ_ [c] _δi_ _[, δ][i]_ [ +] _[ ℓ]_ _δ_ [c] _i_ []] [by] [the] [length] [restriction,] [so] _[|][w][|]_ [is]

one of the 2 [�] _i<j_ _[ℓ]_ _δ_ [c] _i_ [+ 1] [integers] [within] [�] _i<j_ _[ℓ]_ _δ_ [c] _i_ [of] [�] _i<j_ _[δ][i]_ [.] [By] [Lemma] [15.1,] _[δ][i]_ _[<]_ [ 16644] _[g][i]_ _[<]_ [ 2][15] _[g][i]_ [,]



one of the 2 [�] _i<j_ _[ℓ]_ _δ_ [c] _i_ [+ 1] [integers] [within] [�] _i<j_ _[ℓ]_ _δ_ [c] _i_ [of] [�] _i<j_ _[δ][i]_ [.] [By] [Lemma] [15.1,] _[δ][i]_ _[<]_ [ 16644] _[g][i]_ _[<]_ [ 2][15] _[g][i]_ [,]

so log2 _δi_ _<_ 15 + _i/_ 69 (as log2 _g_ _<_ 1 _/_ 69), and for _i_ _<_ _j_, _⌈_ log2 _δi⌉_ _<_ 16 + _j/_ 69 _≤_ _j/_ 62 because
7 _j_ _≥_ 68448. With 32 _·_ 16644 _·_ 10 [4] _≤_ 62 _·_ 9269 [2],




[c] _δi_ _[, δ][i]_ [ +] _[ ℓ]_ _δ_ [c]



_i<j_ _[ℓ]_ _δ_ [c]



_i<j_ _[ℓ]_ _δ_ [c]




[c] _δi_ [+ 1] [integers] [within] [�]




[c] _δi_ [of] [�]



_ℓ_ [c] _δi_ _[<]_




32 _δi ⌈_ log2 _δi⌉_ + 1 _<_ [9269]  - _j g_ _[i/]_ [2] + 1 ( _i < j_ ) _._
100



The integer comparison 100 _·_ 403 [2] _<_ 101 _·_ 401 [2] gives _g_ [1] _[/]_ [2] _−_ 1 _>_ 2 _/_ 401, hence [�]



_i<j_ _[g][i/]_ [2] _[<]_ [401] 2



The integer comparison 100 _·_ 403 [2] _<_ 101 _·_ 401 [2] gives _g_ [1] _[/]_ [2] _−_ 1 _>_ 2 _/_ 401, hence [�] _i<j_ _[g][i/]_ [2] _[<]_ [401] 2 _[g][j/]_ [2][.]

The binomial theorem gives _g_ _[j]_ _≥_ - _j_ �100 _−_ 4 _≥_ 49 _j_, as ( _j_ _−_ 1)( _j_ _−_ 2)( _j_ _−_ 3) _≥_ 24 _·_ 49 _·_ 108; thus



The binomial theorem gives _g_ _[j]_ _≥_ - _j_ �100 _−_ 4 _≥_ 49 _j_, as ( _j_ _−_ 1)( _j_ _−_ 2)( _j_ _−_ 3) _≥_ 24 _·_ 49 _·_ 108; thus

_√_ 4
2 _j_ + 1 _≤_ 3 _j_ _≤_ [3] _j gj/_ 2, and
7



2 

_i<j_



_ℓ_ [c] _δi_ [+ 1] _[ <]_




- 3716869
+ [3]
100 7



�� _j g_ _[j/]_ [2] _<_ 37170� _j g_ _[j/]_ [2] _._



For (2), the inequalities _Hδ,rδ_ ( _|v|_ ) _≤_ deg( _v_ ) _≤_ _Hδ,rδ_ ( _|v|_ ) + _R_ for _v_ _∈_ FC( _δ, R_ ) and (5.2) give


2 _δ_ + ( _|v| −_ _δ_ ) log2 3 _−_ 1 _<_ deg( _v_ ) _<_ 2 _δ_ + ( _|v| −_ _δ_ ) log2 3 + 1 + _R._



Summing over the blocks _vi_ _∈_ FC( _δi, Ri_ ) of _w_, with [�]



Summing over the blocks _vi_ _∈_ FC( _δi, Ri_ ) of _w_, with [�] _i_ _[|][v][i][|]_ [ =] _[ d]_ [,] [places] [deg(] _[w]_ [)] [in] [an] [open] [interval,]

depending only on _d_, of integer length [�] _i<j_ [(] _[R][i]_ [ + 2)] _[ < R]_ [Σ][;] [it] [contains] [fewer] [than] _[R]_ [Σ] [integers.] 


_i<j_ [(] _[R][i]_ [ + 2)] _[ < R]_ [Σ][;] [it] [contains] [fewer] [than] _[R]_ [Σ] [integers.] 

EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 65


**Proposition** **16.5** (Histogram estimate) **.** _Let_ _t_ _be_ _a_ _positive_ _odd_ _integer,_ _j_ _≥_ 9853 _and_ 0 _≤_ _q_ _≤_ 2 _δj._
_Then_

3 _[q]_ Ξ _j,q_ ( _t_ ; _y_ ) _<_ 344 _j_ [5] _[/]_ [2] _g_ _[j/]_ [2] ( _y_ _∈_ _Gq_ ) _._
_Consequently_ (5.8) _holds_ _for_ _every_ _f_ : _Gq_ _→_ R _and_ _every_ _subset_ _of_ _Lj._


_Proof._ Split the sum defining Ξ _j,q_ ( _t_ ; _y_ ) according to the pair ( _|w|,_ deg( _w_ )). By Lemma 16.4 and
(5.1), fewer than 37170 _[√]_ _j g_ _[j/]_ [2] _· j_ [2] _/_ 82 pairs occur, and by Lemma 16.3 each contributes less than

12897 [3] _[−][q]_ [;] [and] [97] 128 _[·]_ [37170] _·_ 82 [=] [1802745] 5248 _<_ 344. For (5.8), group a subset of _Lj_ by the residue _y_ = [ _sw_ ] _q_ ; since
weights are nonnegative,






_w_



wt( _w_ ) _|f_ ( _sw_ ) _| ≤_






_y∈Gq_



Ξ _j,q_ ( _t_ ; _y_ ) _|f_ ( _y_ ) _| ≤_ max
_y_



�3 _q_ Ξ _j,q_ ( _t_ ; _y_ )� _⟨|f_ _|⟩q._ 


Appendix A. Numerical constants and finite checks


This appendix defines the constants of the Fourier argument for both indices _ι_ _∈{_  - _,_ b _}_ and
records the finite computations behind the numerical claims. Apart from the standard values
stated in Lemma A.1, every claim is an exact computation: finite decimals denote exact rational
numbers, all integer arithmetic is exact, a ceiling _⌈x/y⌉_ of a quotient of positive integers is evaluated
as _⌊_ ( _x_ + _y −_ 1) _/y⌋_, and a value written with “ _. . ._ ” is a truncation shown for orientation only.


**Lemma** **A.1** (Elementary bounds) **.**

(1) log2 3 _<_ 317 _/_ 200 _._
(2) _For_ _real_ _y_ _≥_ 1 _and_ _integer_ _N_ _≥_ 1 _,_ _with_ _r_ = ( _y −_ 1) _/_ ( _y_ + 1) _,_



_N_ _−_ 1



_j_ =0



_r_ [2] _[j]_ [+1] 2 _r_ [2] _[N]_ [+1]

2 _j_ + 1 [+] (2 _N_ + 1)(1



_r_ [2] _[j]_ [+1]



(A.1)
(2 _N_ + 1)(1 _−_ _r_ [2] ) _[.]_



2



_N_ _−_ 1



_j_ =0



_r_ [2] _[j]_ [+1]

_[≤]_ [2]
2 _j_ + 1 _[≤]_ [log] _[ y]_



(3) 693147180 _/_ 10 [9] _<_ log 2 _<_ 347 _/_ 500 _and_ log(4 _/_ 3) _>_ 287682 _/_ 10 [6] _._
(4) _For_ _real_ _x ≥_ 0 _and_ _k_ _∈_ N _,_ [�] _j_ _[k]_ =0 _[x][j][/j]_ [!] _[ ≤]_ _[e][x][.]_ _[In]_ _[particular]_ _[e]_ [9] _[>]_ [ 8000] _[.]_



_Proof._ Parts (1) and (3), and the numerical claim in (4), follow from the standard values log2 3 =
1 _._ 58496 _. . ._, log 2 = 0 _._ 6931471805 _. . ._, log(4 _/_ 3) = 0 _._ 2876820724 _. . ._ and _e_ [9] = 8103 _._ 08 _. . ._ . Part (2)
is the series log _y_ = 2 [�] _j≥_ 0 _[r]_ [2] _[j]_ [+1] _[/]_ [(2] _[j]_ [+ 1),] [valid] [as] [0] _[≤]_ _[r]_ _[<]_ [1] [and] [(1 +] _[ r]_ [)] _[/]_ [(1] _[ −]_ _[r]_ [)] [=] _[y]_ [;] [its] [tail]

after _N_ terms lies between 0 and 2 _N_ 2+1 - _k≥_ 0 _[r]_ [2] _[N]_ [+1+2] _[k]_ [=] (2 _N_ 2+1)(1 _r_ [2] _[N]_ [+1] _−r_ [2] ) [.] [Part] [(4)] [holds] [because] [the]
exponential series has nonnegative terms. 

A.1. **The** **Fourier** **parameters** **and** **the** **threshold** _D∗_ **.** The Fourier bound (4.2) is proved twice
by one argument, for the original index - and the bootstrap index b; the two parameter sets differ
in the constants of Table 1. This subsection defines them, the trace schedule built from them and
the threshold _D∗_ ( _ι_ ) above which the descent step holds, and proves their numerical properties.


**Definition** **A.2** (Fourier parameters) **.** The constants common to both indices are



_ε_ = [37037]



_z_ = [133]

_[,]_
10 [6] 3125




[133] _κ_ = [3187]

3125 _[,]_ 20000




[3187] _χ_ = 63 _b∗_ = [333407]

20000 _[,]_ 2500 _[,]_ 10 [6]



_,_ _ℓ_ cont = [157263]
10 [6] 100000



100000 _[.]_



The constants depending on _ι_ are listed in Table 1, where _Vι_ is defined in Definition A.3. The size
factors are



( _K_ 0( _ι_ ) _, . . ., Krι_ ( _ι_ )) =



�(4638 _,_ 1622 _,_ 1253 _,_ 971 _,_ 754 _,_ 587 _,_ 458 _,_ 359 _,_ 292 _,_ 2 [30] _,_ 2 [30] ) _,_ _ι_ = o _,_
(718 _,_ 268 _,_ 1024 _,_ 2 [30] ) _,_ _ι_ = b _._



**Definition** **A.3** (Trace schedule) **.** The _schedule_ _positions_ are _p_ 0 = _p_ 0( _ι_ ) and


_pi_ +1 = _pi_ + _⌈αιSi⌉_ + _Hι_ + _Tι_ + 1 _,_ _Si_ = _Ki_ ( _ι_ )( _pi_ + 1) (0 _≤_ _i < rι_ ) _,_


with _Srι_ = _Krι_ ( _ι_ )( _prι_ + 1). Put _Pι_ = _prι_ + 1 and _Vι_ = _prι−_ 1 + 1.


66 KENNY LAU


Table 1. The constants of the two Fourier parameter sets.



quantity _ι_ = o _ι_ = b
exponent _Aι_ ; _aι_ = _Aι −_ [1] 21193 [;] [18693] 17 [;]



exponent _Aι_ ; _aι_ = _Aι −_ 4 [1] 2119310000 [;] 10000 [18693] 1710 [;] [29] 20

Case-2 split s _ι_ 32 2
reward bound _Tι_ ; first position _p_ 0( _ι_ ) = _Tι_ + 1 192; 193 168; 169
schedule length _rι_ 10 3
window height _Hι_ ; slope _αι_ 10100; 1000113 500; 253
event coefficients e _i_ ( _ι_ ), 0 _≤_ _i ≤_ _rι_ ( [77] [)] _[i]_ 1 _,_ [77] _[, b][∗]_



event coefficients e _i_ ( _ι_ ), 0 _≤_ _i ≤_ _rι_ ( 100 [77] [)] _[i]_ 1 _,_ 100 [77] _[, b][∗][, b]_ _∗_ [2]

far-gap scale _R_ Ω( _ι_ ) _⌈_ 1231 _V_ - _/_ 4 _⌉_ 45 _V_ b
far-gap threshold Ω _ι_ _R_ Ω(o) [2] _R_ Ω(b) [2]



continuation factor _c_ cont( _ι_ ) 14009206687631500000000000 7245014059500000000
prefactor bound: log2 _BF_ ( _ι_ ) _<_ 325 _._ 7939550288 88 _._ 1188851177


**Lemma** **A.4** (The trace schedule) **.** _The_ _positions_ _are_


_i_ _pi,_ _ι_ = o _pi,_ _ι_ = b
0 193 169
1 112161 15486
2 20680179 514217
3 2948776479 63701994
4 326497388488
5 28144727892821
6 1895012673761891
7 99969498591645143
8 4155432147958923993
9 141268071302011590393
10 17140454471732661035095372255


_so_ 2 [18] _≤_ _Vι_ _< Pι_ _<_ 2 [94] _and_ _Pι_ _≥_ 2 [22] _._ _Moreover_


_R_ Ω(o) = 43475248943194066943754 _,_ _R_ Ω(b) = 23139810 _,_
Ωo = 1890097270672696834631662319882702018199612516 _,_ Ωb = 535450806836100;

_both_ Ω _ι_ _are_ _divisible_ _by_ 6 _,_ _and_ Ω _ι_ _≥_ max(2 [34] _,_ 512 _Vι_ ) _._


_Proof._ The table is the recurrence evaluated in integer arithmetic; it gives _Vι_, _Pι_ and _R_ Ω( _ι_ ) (for
o, 1231 _V_ - = 4 _·_ 43475248943194066943753 + 2), and the bounds are integer comparisons. Finally
_R_ Ω( _ι_ ) _≥_ _Vι_ _≥_ 2 [18] gives Ω _ι_ _≥_ 2 [18] _R_ Ω( _ι_ ) _≥_ max(2 [34] _,_ 512 _Vι_ ). 

**Definition** **A.5** (Thresholds) **.** For _ι ∈{_ - _,_ b _}_ put

_D_ bad( _ι_ ) = 2 [21] ( _Pι_ + 64) _,_ _D_ sc( _ι_ ) = 2 + _Pι_ + _⌈_ Ω _ι/_ s _ι⌉_ _,_ _D∗_ ( _ι_ ) = max( _D_ bad( _ι_ ) _, D_ sc( _ι_ )) _,_

the _Fourier_ _threshold_ _DF_ ( _ι_ ) = 2 _D∗_ ( _ι_ ) + 6, and _BF_ ( _ι_ ) = ( [15] 2 _[D][F]_ [ (] _[ι]_ [))] _[A][ι]_ [.]

Case 3 of the descent step needs _m ≥_ _D_ bad( _ι_ ) for its bad advance and _m ≥_ _D_ sc( _ι_ ) for its horizon
_Pι_ and its gaps _ω_ _>_ s _ιm ≥_ Ω _ι_ (Section 13); the near-top case needs _m ≥_ 2 [42] .


**Lemma** **A.6** (The thresholds) **.**

(1) _D∗_ ( _ι_ ) = _D_ sc( _ι_ ) _≥_ 2 [47] _and_ _D_ bad( _ι_ ) _≥_ 2 [43] _,_ _with_ _D_ bad(o) _<_ 2 [116] _,_ _D_ bad(b) = 133592900435968

_and_


_D_ sc(o) = 1260064847115131240228229351654462380561780602 _,_ _D_ sc(b) = 267725467120047 _._


_Hence_


_DF_ (o) = 2520129694230262480456458703308924761123561210 _,_ _DF_ (b) = 535450934240100 _._


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 67


(2) _Every_ _real_ _m ≥_ _D_ sc( _ι_ ) _satisfies_ _Pι_ _≤_ _m_ _and_ s _ιm ≥_ Ω _ι._
(3) _The_ _prefactors_ _satisfy_


325 _._ 7939550287 _<_ log2 _BF_ (o) _<_ 325 _._ 7939550288 _,_ 88 _._ 1188851176 _<_ log2 _BF_ (b) _<_ 88 _._ 1188851177 _._

_In_ _particular_ _BF_ (o) _<_ 2 [349] _._


_Proof._ For (1), Ω _ι/_ s _ι_ is an integer, so _D_ sc( _ι_ ) = 2 + _Pι_ + 2Ω _ι/_ 3 for - and 2 + _Pι_ + Ω _ι/_ 2 for b; the
values and the comparisons are integer computations from Lemma A.4, and _D_ bad( _ι_ ) _≥_ 2 [21] _Pι_ _≥_ 2 [43] .
Part (2) follows from _D_ sc( _ι_ ) _≥_ _Pι_ and _D_ sc( _ι_ ) _≥_ Ω _ι/_ s _ι_ . For (3), write [15] 2 _[D][F]_ [ (] _[ι]_ [)] [=] [2] _[e][u]_ [with] _[e]_ _[∈]_ [N]

and 1 _≤_ _u <_ 2 ( _e_ = 153 for o, _e_ = 51 for b). Then log2 _BF_ ( _ι_ ) = _Aι_ ( _e_ log 2 + log _u_ ) _/_ log 2, and (A.1)
with _N_ = 80 for log 2 and log _u_, the lower bounds in the numerator and the upper bound for log 2
in the denominator (and conversely), gives rational enclosures of width below 10 _[−]_ [20] that lie in the
stated intervals. 

The near-top case (Section 14) bounds the paid mass of a first passage over the top edge, times
an inverse power of the remaining distance to the horizon; it closes by four integer comparisons.


**Lemma** **A.7** (Numerical facts for Case 2) **.** _The_ _following_ _integer_ _comparisons_ _hold:_


(38177 _·_ 1000) [10000] 2048 [21193] _<_ (125000 _·_ 999) [10000] 1279 [21193] _,_


96338641 [10000] 2048 [21193] _<_ (97 _·_ 10 [6] ) [10000] 2045 [21193] _,_


(38177 _·_ 1000) [10] 2048 [17] _<_ (125000 _·_ 999) [10] 1023 [17] _,_ 96338641 [10] 2048 [17] _<_ (97 _·_ 10 [6] ) [10] 2045 [17] _._


_Equivalently,_ _with_ _fι_ = (2047 _−_ 512s _ι_ ) _/_ 2048 _,_ _that_ _is_ _f_ - = 2048 [1279] _[and]_ _[f]_ [b] [=] [1023] 2048 _[,]_ _[and]_ _[b][s]_ [=] [2045] 2048 _[,]_



38177
125000 _[f]_ _ι_ _[−][A][ι]_ _<_ 1000 [999]



1000 [999] _[,]_ 9633864110 [8] _b_ _[−]_ _s_ _[A][ι]_ _<_ 100 [97]



100 _[.]_



_Proof._ Raise the second set of inequalities to the power 10000 (for o) or 10 (for b) and clear
denominators. 

A.2. **The** **error** **budget.** This subsection defines the error budget (A.2) of Case 3 and shows that
it is less than 1 for both indices. It bounds the Case 3 error _Eι_ of Definition 13.23 after rounding
each of its pieces upward.



**Definition** **A.8** (Error budget) **.** Put _xW_ ( _ι_ ) = _zTι −_ _Aιℓ_ cont and _PW_ ( _ι_ ) = [�] _j_ [20]



**Definition** **A.8** (Error budget) **.** Put _xW_ ( _ι_ ) = _zTι −_ _Aιℓ_ cont and _PW_ ( _ι_ ) = [�] _j_ [20] =0 _[x][W]_ [(] _[ι]_ [)] _[j][/j]_ [!.] [With]

the notation of Definition 13.23, let Π [+] _ι_ [be] [Π][ad] _ι_ with each of its _rι_ terms rounded up to a multiple

of 10 _[−]_ [16], let _Eι_ [cl] _[,]_ [+] be _Eι_ [cl] [with] [each] [of] [its] [terms] [rounded] [up] [to] [a] [multiple] [of] [10] _[−]_ [24][,] [and] [let] _[U]_ _ι_ [o][,] _[U]_ _ι_ [v][,]

_U_ [d] [be] [9(] [25] [)] _[X]_ _ι_ [o], ( _y_ [v][)] _[−][X]_ _ι_ [l][(0)] and 2( _b_ [d][)] _[−]_ [4] _[X]_ _ι_ [d][(0)] rounded up to multiples of 10 _[−]_ [20] . The _error_ _budget_ is



_ι_ [o][,] _[U]_ _ι_ [v]



_ι_ [cl] _[,]_ [+] be _Eι_ [cl]




[d] _ι_ [)] _[−]_ [4] _[X]_ _ι_ [d]




[+] _ι_ [be] [Π][ad] _ι_



_ι_ [d][(0)] rounded up to multiples of 10 _[−]_ [20] . The _error_ _budget_ is




[25] 27 [)] _[X]_ _ι_ [o], ( _yι_ [v]



_ι_ [cl] [with] [each] [of] [its] [terms] [rounded] [up] [to] [a] [multiple] [of] [10] _[−]_ [24][,] [and] [let] _[U]_ _ι_ [o]



_ι_ [l][(0)] and 2( _b_ [d]



_ι_ [d] [be] [9(] [25] 27



_ι_ [v][)] _[−][X]_ _ι_ [l]



1
_Bι_ = [q][mass]
8000 [+] _PW_ ( _ι_ ) [+]




- 1
_c_ cont( _ι_ ) _−_
_PW_ ( _ι_ )




_Eι_ [+] _[,]_ (A.2)



where




- _Hι_ [pk]
+ [2161] [148]

[+]
2 [127] Ω _ι_



_E_ [+]



_ι_ [+] [= Π] _ι_ [+]




[+] _ι_ [+][ q][mass][e] _[r]_ _ι_ [(] _[ι]_ [) +] _[ E]_ _ι_ [sq]



_ι_ [sq] [+] _[ U]_ _ι_ [o]



_ι_ [+]



_ι_ [d] [+] _[ E]_ _ι_ [cl] _[,]_ [+]



_ι_




- 11

16



+ qmass




- _Uι_ v [+] _[ U]_ _ι_ [d]




- _≥Eι._



In order, the terms of _Bι_ pay for the bad advance, the paid mass outside the low-reward event,
and, through the continuation factor, the packing, the trace survival, the square-root deviations,
the overshoot deviation, the common initial exception, and the vertical and drift-free deviations
and the clearing of the paid mass.


**Lemma** **A.9** (The budget closes) **.** _For_ _both_ _indices:_

(1) (400 _/_ 83) _[A][ι]_ _< c_ cont( _ι_ ) _and_ _e_ _[−][zT][ι]_ (400 _/_ 83) _[A][ι]_ _<_ 1 _/PW_ ( _ι_ ) _<_ 1 _._


68 KENNY LAU


(2) _The_ _rounded_ _quantities_ _are_




[+] - [=] [117855141445251]

[16]




[+] b [=] [172936863842033]

[16]



_,_
10 [16]



Π [+]



10 [16] _,_ Π [+] b




- [cl] _[,]_ [+] = [25092942460067403877]



b [cl] _[,]_ [+] = [12788][24]




_[,]_
10 [24]



_E_ [cl] _[,]_ [+]



10 [24] _,_ _E_ b [cl] _[,]_ [+]



10 [20] ( _U_ - [o] _[, U]_ - [v]

10 [20] ( _U_ b [o] _[, U]_ b [v]




 - [v] _[, U]_ - [d]



b [) = (743222777209534] _[,]_ [27986092430721741] _[,]_ [13539748627993287)] _[.]_




 - [) = (295143990568991] _[,]_ [13370061336019939] _[,]_ [6230745211954701)] _[,]_



b [v] _[, U]_ b [d]



(3) 0 _._ 019300993707926 _<_ 1 _−B_   - _<_ 0 _._ 019300993707927 _and_ 0 _._ 002435391461730 _<_ 1 _−B_ b _<_

0 _._ 002435391461731 _._ _In_ _particular_ _Bι_ _<_ 1 _._


_Proof._ For (1), raising to the power 10000 (for o) or 10 (for b) turns the first claim into an integer
comparison, for 
400 [21193] _·_ 500000000000 [10000] _<_ 83 [21193] _·_ 14009206687631 [10000] _._


Lemma A.1(4) with _k_ = 20 gives _e_ _[ℓ]_ [cont] _≥_ 4 _._ 819306 _. . ._ _>_ 400 _/_ 83 = 4 _._ 819277 _. . ._, so (400 _/_ 83) _[A][ι]_ _<_
_e_ _[A][ι][ℓ]_ [cont] ; and _xW_ (o) = [4838645241][9] _>_ 0, _xW_ (b) = [4476609][6] _>_ 0 give 1 _<_ _PW_ ( _ι_ ) _≤_ _e_ _[x][W]_ [ (] _[ι]_ [)], whence the



10 [9] _>_ 0, _xW_ (b) = [4476609] 10 [6]



_e_ _[A][ι][ℓ]_ [cont] ; and _xW_ (o) = [4838645241] 10 [9] _>_ 0, _xW_ (b) = [4476609] 10 [6] _>_ 0 give 1 _<_ _PW_ ( _ι_ ) _≤_ _e_ _[x][W]_ [ (] _[ι]_ [)], whence the

second claim. Part (2) is Definition 13.23 evaluated with Lemma A.4 in rational arithmetic; for
instance _U_ [o] [is] [checked] [by] [9] _[ ·]_ [ 25][194] _[ ·]_ [ 10][20] _[≤]_ [295143990568991] _[ ·]_ [ 27][194] _[<]_ [ 9] _[ ·]_ [ 25][194] _[ ·]_ [ 10][20][ + 27][194][.] [In] _[E]_ [cl]




- [o] [is] [checked] [by] [9] _[ ·]_ [ 25][194] _[ ·]_ [ 10][20] _[≤]_ [295143990568991] _[ ·]_ [ 27][194] _[<]_ [ 9] _[ ·]_ [ 25][194] _[ ·]_ [ 10][20][ + 27][194][.] [In] _[E]_ _ι_ [cl]




      - _ι_

the counts _n_ [cl] [vanish,] [and] [all] [other] [terms] [except] [those] [with] _[i]_ _[≤]_ [1] [(for] [o)] [and] _[i]_ [=] [0] [(for] [b)] [round]



the counts _n_ [cl] _rι_ [vanish,] [and] [all] [other] [terms] [except] [those] [with] _[i]_ _[≤]_ [1] [(for] [o)] [and] _[i]_ [=] [0] [(for] [b)] [round]

to 10 _[−]_ [24] . For (3), _Bι_ is an explicit rational number; in it _PW_ (o) = 126 _._ 298 _. . ._, _E_ - [sq] [= 0] _[.]_ [000686] _[ . . .]_ [,]



to 10 . For (3), _Bι_ is an explicit rational number; in it _PW_ (o) = 126 _._ 298 _. . ._, _E_ - [= 0] _[.]_ [000686] _[ . . .]_ [,]

_PW_ (b) = 87 _._ 935 _. . ._ and _E_ b [sq] [= 0] _[.]_ [01726] _[ . . .]_ [,] [and] [the] [stated] [bounds] [are] [rational] [comparisons.] 

A.3. **The** **joint-law** **tables.** The average at generation 9853 (Section 6) bounds below the joint
law of the offset of the random word and the residue modulo 3 [8] of the offset of its first eight letters
by exact integer tables, and combines it with Lemmas 15.8 and 15.10. This subsection records the
tables and the final comparison.

The _offset_ _grid_ is _ξk_ = _nk/_ 512 for 0 _≤_ _k_ _≤_ 6198, with _nk_ = _k_ for _k_ _≤_ 4096 and _n_ 4096+ _m_ =
�4096(65 _/_ 64) _[m]_ + [1] 2 - for 1 _≤_ _m_ _≤_ 2102; it increases, and _ξ_ 384 = [3] 4 [.] [For] _[y]_ _[≥]_ [0] [let] [ix(] _[y]_ [)] [be] [the]



b [= 0] _[.]_ [01726] _[ . . .]_ [,] [and] [the] [stated] [bounds] [are] [rational] [comparisons.] 



- for 1 _≤_ _m_ _≤_ 2102; it increases, and _ξ_ 384 = [3]



4096(65 _/_ 64) _[m]_ + 2 for 1 _≤_ _m_ _≤_ 2102; it increases, and _ξ_ 384 = 4 [.] [For] _[y]_ _[≥]_ [0] [let] [ix(] _[y]_ [)] [be] [the]

largest _k_ _≤_ 6198 with _ξk_ _≤_ _y_ ; put _yk,a_ = (2 _[a]_ _ξk −_ 1) _/_ 3 and _F_ _[−]_ ( _x_ ) = max(0 _,_ 1 _−_ 7 _/_ ( _x_ + 2)), a lower
bound for _FD,_ 0(0 _, x_ ), every _D_, by Lemma 4.3. For a table T = (T( _k_ )) _k≤_ 6198 of integers let _c_ T( _k, a_ )
be 0 if _yk,a_ _<_ 0, �2 _−a_ �262 _F −_ ( _yk,a_ )�� if _yk,a_ _>_ _ξ_ 6198, and _⌊_ 2 _−a_ T(ix( _yk,a_ )) _⌋_ otherwise. For tables



be 0 if _yk,a_ _<_ 0, �2 _−a_ �262 _F −_ ( _yk,a_ )�� if _yk,a_ _>_ _ξ_ 6198, and _⌊_ 2 _−a_ T(ix( _yk,a_ )) _⌋_ otherwise. For tables

_Yq_ ( _r, k_ ), 1 _≤_ _q_ _≤_ 8, _r_ _∈_ _Gq_, _k_ _≤_ 6198, and 1 _≤_ _a_ _≤_ 60 let _c_ [jt] _q_ [(] _[r, k, a]_ [)] [be] [0] [unless] [3] _[|]_ [2] _[a][r][ −]_ [1] [(with]

                             -                             0 _≤_ _r_ _<_ 3 _[q]_ ); otherwise it is _cY_ 0( _k, a_ ) if _q_ = 1, and for _q_ _≥_ 2 it is 2 _[−][a]_ _Yq−_ 1( [2] _[a][r]_ 3 _[−]_ [1] mod 3 _[q][−]_ [1] _,_ ix( _yk,a_ ))




[jt] _q_ [(] _[r, k, a]_ [)] [be] [0] [unless] [3] _[|]_ [2] _[a][r][ −]_ [1] [(with]




                             0 _≤_ _r_ _<_ 3 _[q]_ ); otherwise it is _cY_ 0( _k, a_ ) if _q_ = 1, and for _q_ _≥_ 2 it is 2 _[−][a]_ _Yq−_ 1( [2] _[a][r]_ 3 _[−]_ [1] mod 3 _[q][−]_ [1] _,_ ix( _yk,a_ ))



if 0 _≤_ _yk,a_ _≤_ _ξ_ 6198 and 0 otherwise.


**Lemma** **A.10** (The joint-law tables) **.** _There_ _are_ _integer_ _tables_ _Y_ 0 _, . . ., Y_ 8 _with_



��2 [62] _F_ _[−]_ ( _ξk_ )� _,_



60



_a_ =1




    
_cY_ 0( _k, a_ ) _,_



_Y_ 0(0) _≤_ _Y_ 0(1) _≤· · · ≤_ _Y_ 0(6198) _≤_



�2 [62] _F_ _[−]_ ( _ξ_ 6198)� _,_ _Y_ 0( _k_ ) _≤_ max



_Yq_ ( _r, k_ ) _≤_



60



_a_ =1



_c_ [jt] _q_ [(] _[r, k, a]_ [)] (1 _≤_ _q_ _≤_ 8) _,_ _Y_ 8(6275 _,_ 384) = 617014680840434 _._



_Moreover,_ _with_ m8 _as_ _in_ _Lemma_ _6.6,_ 6561m8 _−_ [13] 15 _[−]_ [2] _[−]_ [28] _[>]_ [ 0] _[.]_ [0064] _[.]_


_Proof._ The table _Y_ 0 is the stationary point, reached after 724 sweeps, of the iteration



_l≤k_ [max]



60



_a_ =1




    
_c_ ( _s_ ) ;
_Y_ 0 [(] _[l, a]_ [)]



_Y_ 0 [(0)] ( _k_ ) =



�2 [62] _F_ _[−]_ ( _ξk_ )� _,_ _Y_ 0 [(] _[s]_ [+1)]



0 ( _k_ ) = max




- _Y_ 0 [(] _[s]_ [)] ( _l_ ) _,_




- _Y_ [(] _[s]_ [)]



its entries include _Y_ 0(384) = 997765252056324269 and _Y_ 0(6198) = 4611686018427359570, which is
�262 _F −_ ( _ξ_ 6198)�. For _q_ _≥_ 1 the table _Yq_ vanishes outside the reachable pairs: _Y_ 8 = _{_ (6275 _,_ 384) _}_,


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 69



and _Yq−_ 1 consists of the pairs ( [2] _[a][r][−]_ [1]



and _Yq−_ 1 consists of the pairs ( [2] _[r]_ 3 _[−]_ [1] mod 3 _[q][−]_ [1] _,_ ix( _yk,a_ )) with ( _r, k_ ) _∈Yq_, _a_ _≤_ 60, 3 _|_ 2 _[a]_ _r_ _−_ 1

and 0 _≤_ _yk,a_ _≤_ _ξ_ 6198. On _Yq_, _Yq_ ( _r, k_ ) is the sum in its defining inequality, computed for _q_ =
1 _, . . .,_ 8 in turn. The sets _Y_ 8 _, . . ., Y_ 1 have 1 _,_ 26 _,_ 243 _,_ 1564 _,_ 5830 _,_ 9719 _,_ 8465 _,_ 4568 elements, of which
1 _,_ 16 _,_ 145 _,_ 907 _,_ 3502 _,_ 6076 _,_ 5504 _,_ 3043 carry a nonzero value. All quantities are integers: with _p_ =
2 _[a]_ _nk_ _−_ 512, _yk,a_ _<_ 0 means _p_ _<_ 0, _yk,a_ _>_ _ξ_ 6198 means _p_ _>_ 3 _n_ 6198, ix( _yk,a_ ) is the largest _k_ _[′]_

           - 62           -           - 62           
with 3 _nk′_ _≤_ _p_, and 2 _F −_ ( _x_ ) = 2 ( _n −_ 2560) _/_ ( _n_ + 1024) for _x_ = _n/_ 512 _≥_ 5. The defining

inequalities are checked entry by entry; how the tables are produced plays no role. The last claim
is a rational comparison; the difference is 0 _._ 006438 _. . ._ . 


with 3 _nk′_ _≤_ _p_, and



A.4. **Reproducing** **the** **finite** **checks.** Every finite claim above is an integer or rational computation that a reader can repeat in any language with exact integers, in the following order.

(1) _Scales._ Iterate _δj_ +1 = _δj_ + _⌈δj/_ 100 _⌉_ from 16544; this gives _δ_ 29.
(2) _Fourier schedules and thresholds._ For each index, iterate the schedule of Definition A.3 from

the constants of Table 1, then form _R_ Ω( _ι_ ), Ω _ι_, _D_ bad( _ι_ ), _D_ sc( _ι_ ), _D∗_ ( _ι_ ) and _DF_ ( _ι_ ); compare
with Lemmas A.4 and A.6.
(3) _Logarithms._ Evaluate the two sides of (A.1) with _N_ = 80 as rationals for Lemma A.6(3),

and bound exponentials below by the partial sums of Lemma A.1(4).
(4) _Budgets._ Evaluate Definition 13.23 and (A.2) with the stated upward roundings at 10 _[−]_ [16],

10 _[−]_ [20] and 10 _[−]_ [24], and compare 1 _−Bι_ with the bounds of Lemma A.9.
(5) _Powers._ Check the integer comparisons of Lemmas A.7 and A.9(1) directly; the largest

involve integers of fewer than 600000 bits.
(6) _Tables._ Compute the grid, the stationary table _Y_ 0 and the tables _Yq_ on the reachable sets

as described in the proof of Lemma A.10, then check every defining inequality.


Appendix B. Extracting tower bounds from Mazur’s constants



This appendix proves (1.1): Mazur’s theorem holds with ( _X_ 0 _, c_ ) = ( _DM_ _, D_ _[−]_ [1]



2 [2][22222173]



_M_ [),] [where] _[D][M]_ [=]



2 . Mazur proves it with the density constant _c_ M and cutoff _X_ M defined in [7, Section 8];

we show 1 _/c_ M _<_ _DM_ and _X_ M _<_ _DM_, using only their arithmetic definitions, and neither modify
Mazur’s construction nor verify its analytic inputs.

Mazur’s quantities carry the subscript M: his _E∗_, _T∗_, _R∗_ _−_ 1, _g_, _P∗_, _D_ sc, _D_ exp, _D∗_ and _C_ of [7,
§8.1] are _a_ M, _T_ M, _r_ M, gM, pM, _D_ sc _,_ M, _D_ exp _,_ M, _D∗,_ M and _C_ M, and his _b_, _F_, _N_, _Nt_, _β_ ( _j_ ), _q_, _M_, _m_, _J_,
_E_ ( _j_ ), _B_, _c_ and _X_ 0 of [7, (8.1)–(8.6)] are _b_ 0 _,_ M, _F_ M, _N∗,_ M, _N_ t _,_ M, _bj,_ M, _q∗,_ M, _M_ M, _m∗,_ M, _J∗,_ M, l _j,_ M,
_B_ ht _,_ M, _c_ M and _X_ M. His density constant and cutoff play the roles of the internal density _c_ int and
internal cutoff _X_ int. Symbols without the subscript keep their meaning here.

Write _a_ M = 2 [170], _T_ M = 64090 2 [3] _[a]_ [M], and

_r_ M = 64090 2 [4] _[a]_ [M] + 24586 2 _[a]_ [M] _,_

pM = g _[◦]_ M _[r]_ [M][(] _[T]_ [M][)] _[,]_ gM( _u_ ) = _u_ + 10 _·_ 2 [98304] ( _u_ + 1) [3] + 1 + _T_ M _._

For _u_ _≥_ _T_ M, _u_ [3] _<_ gM( _u_ ) _<_ 2 [100000] _u_ [3] . Iterating the logarithmic inequality and summing the
geometric series gives

3 _[r]_ [M] _<_ log2 pM _<_ 3 _[r]_ [M] (log2 _T_ M + 50000) _<_ 4 _a_ M 3 _[r]_ [M] _._ (B.1)



The last inequality uses log2 64090 _<_ 16 and _a_ M _>_ 50016.



Let _C_ M = 2(640 _·_ 6409 _· D∗,_ M) [6409] + 2 + 2 [481] be Mazur’s mixing constant, where _D∗,_ M is the
maximum of his thresholds. By (B.1), log2 pM _>_ 3 _[r]_ [M] _>_ 2 [4] _[a]_ [M] . His thresholds other than _D_ sc _,_ M and
_D_ exp _,_ M are less than 2 [6] _[a]_ [M][+42] + 2 [39] pM _<_ p [2] M [.] [The] [degree-nine] [term] [of] _[D]_ [sc] _[,]_ [M] [is] [at] [most] [2][294921][p][9] M [,]



_D_ exp _,_ M are less than 2 [M] + 2 pM _<_ pM [.] [The] [degree-nine] [term] [of] _[D]_ [sc] _[,]_ [M] [is] [at] [most] [2] [p] M [,]

so p [10] _[≤]_ _[D]_ [sc] _[,]_ [M] _[<]_ [ p][10] [+ 2][294922][p][9] _[<]_ [ p][11][,] [and]




[10] M _[≤]_ _[D]_ [sc] _[,]_ [M] _[<]_ [ p][10] M




[10] M [+ 2][294922][p][9]




[9] M _[<]_ [ p] M [11]




[2] M [.] [The] [degree-nine] [term] [of] _[D]_ [sc] _[,]_ [M] [is] [at] [most] [2][294921][p][9]



M [,] [and]



log2 _D_ exp _,_ M = 8192 _·_ 6409 2 [3] _[a]_ [M] _<_ 2 [3] _[a]_ [M][+26] _<_ 2 _[r]_ [M] _<_ 3 _[r]_ [M] _<_ log2 pM _._


70 KENNY LAU



Hence p [10] M _[≤]_ _[D][∗][,]_ [M] _[<]_ [p][11] M [.] [As] [640] _[ ·]_ [ 6409] _[<]_ [2][22] [and] [6409] _[ ·]_ [ 11] _[<]_ [2][17][,] [it] [follows] [that] [64090 log] 2 [p][M] _[<]_

log2 _C_ M _<_ 2 + 6409(22 + 11 log2 pM) _<_ 2 [17] log2 pM, and (B.1) gives



Hence p [10]




[10] M _[≤]_ _[D][∗][,]_ [M] _[<]_ [p][11] M



3 _[r]_ [M] _<_ log2 _C_ M _<_ 2 [20] _a_ M 3 _[r]_ [M] _,_ log2 _C_ M _>_ 4 _·_ 2 [80] + 1000 _._ (B.2)

Put _b_ 0 _,_ M = 2 [80] . The next parameters [7, (8.1)–(8.2)] are

_F_ M = 2 [467] _b_ 0 _,_ M _·_ 16 _[b]_ [0] _[,]_ [M] ( _C_ M+1) _,_ _N∗,_ M = 20000( _⌈_ log2 _F_ M _⌉_ +64) _,_ _N_ t _,_ M = 20000( _⌈_ log2(21 _F_ M) _⌉_ +96) _._


Since log2 _F_ M = 547 + 4 _b_ 0 _,_ M + log2( _C_ M + 1),

20000 log2 _C_ M _≤_ _N∗,_ M _<_ 40000 log2 _C_ M _,_ _N_ t _,_ M _<_ 40000 log2 _C_ M _._

The recurrence _bj_ +1 _,_ M = _bj,_ M + _⌊bj,_ M _/_ 100 _⌋_ gives _bj,_ M _≤_ 2 [80+] _[j]_ . Unfolding the definition [7, (8.3)–
(8.4)] of _q∗,_ M yields




 

_i<N∗,_ M



( _bi,_ M + _⌊_ 3 _bi,_ M _/_ 5 _⌋_ ) _,_ _N∗,_ M _≤_ _q∗,_ M _≤_ (2 _N∗,_ M + 1) _bN∗,_ M _,_ M _._



_q∗,_ M =




- _bN∗,_ M _,_ M _/_ 4 +



Consequently log2 _q∗,_ M _<_ 2 _N∗,_ M _<_ 100000 log2 _C_ M. Write

_M_ M = 4 [2] _[b]_ [0] _[,]_ [M][+1+3] _[q][∗][,]_ [M] _,_ log2 _M_ M = 4 _b_ 0 _,_ M + 2 + 2 _·_ 3 _[q][∗][,]_ [M] _,_ _m∗,_ M =


Then




(88 _M_ M _C_ M) [1] _[/]_ [6][�]



+ 1 _._



1000 log2 _C_ M _<_ log2 _M_ M _<_ 3 _·_ 3 _[q][∗][,]_ [M] _,_ _m∗,_ M _≤_ 100 _M_ M _C_ M _,_ log2 _m∗,_ M _<_ 2 log2 _M_ M _._ (B.3)


B.1. **Mazur’s** **density** **constant.** We bound the iterated logarithms of 1 _/c_ M. By [7, (8.6)], _c_ M =
3 _/_ (256 _M_ M _·_ 2 _[m][∗][,]_ [M] ). Thus log2(1 _/c_ M) = _m∗,_ M + log2 _M_ M + 8 _−_ log2 3 _<_ 128 _M_ M _C_ M. We obtain



log _[◦]_ [2]




_[◦]_ 2 [2][(1] _[/c]_ [M][)] _[ <]_ [ 2 log] 2 _[M]_ [M] _[,]_ log _[◦]_ 2 [3]



2 [(1] _[/c]_ [M][)] _[ <]_ [ 2] _[q][∗][,]_ [M] _[,]_



log _[◦]_ 2 [4][(1] _[/c]_ [M][)] _[ <]_ [ 1 + log] 2 _[q][∗][,]_ [M] _[<]_ [ 100001 log] 2 _[C]_ [M] _[.]_



Here log2(2 log2 _M_ M) _<_ log2 6 + _q∗,_ M log2 3 _<_ 2 _q∗,_ M, since _q∗,_ M _≥_ _N∗,_ M _>_ 100. Taking another
logarithm and using (B.2) gives

log _[◦]_ 2 [5][(1] _[/c]_ [M][)] _[ <]_ [ log] 2 _[◦]_ [2][(] _[C]_ [M][) + 17] _[ < r]_ [M] [log] 2 [3 + 207] _[.]_ (B.4)


B.2. **Mazur’s** **cutoff.** We bound the iterated logarithms of _X_ M in the same way. Mazur defines

[7, (8.4)–(8.6)]



_J∗,_ M = max




- _N∗,_ M + _N_ t _,_ M _,_ 200( _⌈_ log2 _m∗,_ M _⌉−_ 78)+ _,_ 20 _·_ 109� _,_



l0 _,_ M = 0 _,_ l _j_ +1 _,_ M = l _j,_ M + 17 + _⌊j/_ 100 _⌋_ + 2 _bj,_ M _−⌊_ 19 _bj,_ M _/_ 12 _⌋_ _,_



_B_ ht _,_ M = l _J∗,_ M _,_ M +




- 2 _bJ∗,_ M _,_ M _/_ 3 _,_



and _X_ M = 32(2 _[B]_ [ht] _[,]_ [M] _M_ M + 1). Equations (B.2)–(B.3) imply _J∗,_ M _<_ 1000 log2 _M_ M. Using monotonicity of _j_ _�→_ _bj,_ M and the upper bound 2 _bj,_ M for the last two terms of the recurrence,

_B_ ht _,_ M _≤_ 4( _J∗,_ M + 17) [2] _bJ∗,_ M _,_ M _,_


log2 _B_ ht _,_ M _≤_ 82 + 2 log2( _J∗,_ M + 17) + _J∗,_ M _<_ 4 _J∗,_ M _<_ 4000 log2 _M_ M _._

For _X_ M this gives

log2( _X_ M) _<_ 16 + _B_ ht _,_ M + log2 _M_ M _<_ 2 [4096 log][2] _[ M]_ [M] _,_ log _[◦]_ 2 [2][(] _[X]_ [M][)] _[ <]_ [ 4096 log] 2 _[M]_ [M] _[,]_

log _[◦]_ 2 [3][(] _[X]_ [M][)] _[ <]_ [ 12 + log] 2 _[◦]_ [2][(] _[M]_ [M][)] _[ <]_ [ 2] _[q][∗][,]_ [M] _[.]_

The last inequality uses log2 _M_ M _<_ 3 _·_ 3 _[q][∗][,]_ [M], log2 3 _<_ 8 _/_ 5, and _q∗,_ M _>_ 100. Hence log _[◦]_ 2 [4][(] _[X]_ [M][)] _[<]_

100001 log2 _C_ M, and the same fifth-logarithm bound (B.4) holds for _X_ M.


EXPLICIT POSITIVE LOWER DENSITY FOR THE COLLATZ CONJECTURE 71


B.3. **Counting** **the** **iterated** **logarithms.** It remains to count the logarithms. For either _Y_ =
1 _/c_ M or _Y_ = _X_ M, the preceding bounds give

log _[◦]_ 2 [5][(] _[Y]_ [ )] _[ <]_ [ 2] _[r]_ [M] [+ 207] _[ <]_ [ 2][4] _[a]_ [M][+17] _[.]_



Indeed 2 _r_ M = 128180 2 [4] _[a]_ [M] +49172 2 _[a]_ [M], and 49172 2 _[a]_ [M] +207 _<_ 2892 2 [4] _[a]_ [M], where 128180+2892 = 2 [17] .
Therefore




_[◦]_ 2 [6][(] _[Y]_ [ )] _[ <]_ [ 4] _[a]_ [M] [+ 17 = 2][172][ + 17] _[ <]_ [ 2][173] _[,]_ log _[◦]_ 2 [7]



log _[◦]_ [6]



log2 [(] _[Y]_ [ )] _[ <]_ [ 4] _[a]_ [M] [+ 17 = 2] _[ <]_ [ 2] _[,]_ log2 [(] _[Y]_ [ )] _[ <]_ [ 173] _[.]_

Since _Y_ _>_ _M_ M and _q∗,_ M _>_ 100, the iterated logarithms log _[◦]_ 2 _[i]_ [(] _[Y]_ [ )] [with] _[i]_ _[≤]_



Since _Y_ _>_ _M_ M and _q∗,_ M _>_ 100, the iterated logarithms log2 [(] _[Y]_ [ )] [with] _[i]_ _[≤]_ [6] [are] [positive,] [so]

exponentiating seven times gives 1 _/c_ M _< DM_ and _X_ M _< DM_ . A larger cutoff and a smaller density
constant preserve Mazur’s theorem, so it holds with the cutoff _DM_ _> X_ M and the density constant
1 _/DM_ _< c_ M. This proves (1.1).



Appendix C. AxiomProver Lean certificate


This paper was written using human-AI collaboration with AxiomProver. AxiomProver is an
AI system for mathematical research through formal proof, currently under development at Axiom
Math.

The explicit positive lower density established in Theorem 1.3, which is the main result in
this paper, has been formalized with AxiomProver in Lean. The repository contains the formal
statements, proofs, and instructions for checking the certificate:

```
        https://github.com/AxiomMath/CollatzPositiveDensity

```

The human-written challenge file gives the definitions and hypotheses. The solution proves the
stated targets. The repository reports successful verification with the Lean comparator.


Appendix D. AI declaration


This project was born out of our goal to formalize Mazur’s paper, with the intent of improving
the estimates. With this stated goal, AxiomProver autonomously produced the mathematics in this
paper and formalized it in Lean. Although this paper was written with AI assistance, the human
author is accountable for the statements and conclusions in the introduction, and summarized the
main argument in Section 2 to facilitate human understanding.


References


[1] S. Boucheron, G. Lugosi, and P. Massart, _Concentration_ _inequalities:_ _a_ _nonasymptotic_ _theory_ _of_ _independence_,

Oxford University Press, Oxford, 2013.

[2] R. Durrett, _Probability:_ _theory_ _and_ _examples_, 5th ed., Cambridge University Press, Cambridge, 2019.

[3] W. Feller, _An_ _introduction_ _to_ _probability_ _theory_ _and_ _its_ _applications_, Vol. I, 3rd ed., Wiley, New York, 1968.

[4] W. Hoeffding, _Probability_ _inequalities_ _for_ _sums_ _of_ _bounded_ _random_ _variables_, J. Amer. Statist. Assoc. **58** (1963),

no. 301, 13–30. [doi:10.1080/01621459.1963.10500830.](https://doi.org/10.1080/01621459.1963.10500830)

[5] I. Krasikov and J. C. Lagarias, _Bounds_ _for_ _the_ 3 _x_ + 1 _problem_ _using_ _difference_ _inequalities_, Acta Arith. **109**

(2003), no. 3, 237–258. [doi:10.4064/aa109-3-4.](https://doi.org/10.4064/aa109-3-4)

[6] L. Mazur, _Positive_ _lower_ _density_ _of_ _Collatz_ _predecessors_, manuscript, version 1.0, September 6, 2026.

`[https://proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf](https://proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf)` .

[7] L. Mazur, _Explicit_ _positive-density_ _Collatz_ _convergence_ _in_ _logarithmic_ _time_, manuscript, version 2.1, September

6, 2026. `[https://proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive](https://proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf)`
`[_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf](https://proofatlas.ai/papers/positive-density-log-time-collatz/Mazur_Explicit_Positive_Density_Collatz_Convergence_in_Logarithmic_Time_v2.pdf)` .

[8] I. A. Shaik, _Positive_ _density_ _of_ _Collatz_ _convergence_ _at_ _every_ _rate_ _above_ 3 _/_ log(4 _/_ 3), preprint, version 1.0.0,

September 21, 2026. [doi:10.5281/zenodo.22871622.](https://doi.org/10.5281/zenodo.22871622)

[9] T. Tao, _Almost_ _all_ _orbits_ _of_ _the_ _Collatz_ _map_ _attain_ _almost_ _bounded_ _values_, Forum Math. Pi **10** (2022), e12.

[doi:10.1017/fmp.2022.8.](https://doi.org/10.1017/fmp.2022.8) Cited by the numbering of the corrected version [arXiv:1909.03562v7](https://arxiv.org/abs/1909.03562v7) (2026), whose
Section 6 is the form used here.


Axiom Math, 124 University Avenue, Palo Alto, CA 94301

_Email_ _address_ : `kenny@axiommath.ai`


