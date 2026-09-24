# **Constructing Infinite Words** **of Intermediate Complexity**

Julien Cassaigne


Institut de Math´ematiques de Luminy

CNRS UPR 9016 / FRUMAM
Case 907, 163 avenue de Luminy

F-13288 Marseille cedex 9


**Abstract.** We present two constructions of infinite words with a complexity function that grows faster than any polynomial, but slower than
any exponential. The first one is rather simple but produces a word which
is not uniformly recurrent. The second construction, more involved, produces uniformly recurrent words and allows to choose the growth of the
complexity function in a large family.


**1** **Introduction**


Let _A_ be a finite alphabet, and **u** _∈_ _A_ [N] an infinite word on _A_ with indices
in N. A factor of **u** is a finite word that occurs as a block of consecutive letters
in **u** . The structure of the language _F_ ( **u** ) of all factors of **u** plays an essential
role in the combinatorial and dynamical properties of **u**, and in particular the
rate of growth of the associated complexity function _p_ **u** : N _→_ N, where _p_ **u** ( _n_ ) is
the number of factors of **u** of length _n_ (this function was introduced in [6], but
already appears under the name block growth in [10]; see also [1]).

The complexity function of an infinite word is a nondecreasing function which
obviously satisfies the inequality 1 _≤_ _p_ **u** ( _n_ ) _≤_ # _A_ _[n]_ . Moreover, its logarithm is
sub-additive, i.e., _p_ **u** ( _m_ + _n_ ) _≤_ _p_ **u** ( _m_ ) _p_ **u** ( _n_ ) for all _m_ and _n_ in N. Not all such
functions can be obtained as complexity functions, however, and characterizing
the set of possible complexity functions is a challenging and probably very
difficult problem. Only partial results in this direction are known currently,
either explicit constructions of sequences having certain particular complexity
functions [1,4], or classes of functions that cannot be complexity functions [3].

The complexity function of numerous infinite words has been computed,
many of which have low complexity, i.e., _p_ **u** ( _n_ ) grows at most as a polynomial
function of _n_ . This is in particular the case of Sturmian words [9, Chapter 2], of
fixed points of substitutions [6,11], of codings of dynamical systems like interval
exchanges and billiards [8], etc., see [1,9] for more examples. Other infinite words
have high complexity, i.e., _p_ **u** ( _n_ ) grows exponentially; for instance, words of
topological entropy _h_ for any _h_ _>_ 0 can be constructed [7] (the topological
entropy is the limit _h_ top( **u** ) = _√_ lim _n→∞_ ln _p_ **u** ( _n_ ) _/n_ ). Another construction [2]
yields a word of complexity _n_ ( 2) _[n]_ up to a bounded factor.



_√_



2) _[n]_ up to a bounded factor.



M. Ito and M. Toyama (Eds.): DLT 2002, LNCS 2450, pp. 173–184, 2003.

_⃝_ c Springer-Verlag Berlin Heidelberg 2003


174 Julien Cassaigne



However, not many examples are known which have intermediate complexity,
i.e., for which _h_ top( **u** ) = 0 but ln _p_ **u** ( _n_ ) _/_ ln _n_ is unbounded. Our purpose is to
construct such exa ~~_√_~~ mples. A typical intermediate complexity fu ~~_√_~~ nction would for
instance grow as 2 _n_ . We were not able to achieve _p_ **u** ( _n_ ) _∼_ 2 _n_, so instead we



~~_√_~~ ~~_√_~~

instance grow as 2 _n_ . We were not able to achieve _p_ **u** ( _n_ ) _∼_ 2 _n_, so instead we

will take a weaker notion of growth rate and require only that log _p_ **u** ( _n_ ) _∼_ _[√]_ _n_ .

In the sequel, we shall denote by ln( _t_ ) the natural logarithm of _t_, and by
log( _t_ ) its logarithm in base 2. Most words considered here are on the alphabet
_A_ 2 = _{_ 0 _,_ 1 _}_ .


**2** **First** **Construction**


It is easy to construct a language that contains exactly 2 _[k]_ words of length _k_ [2] .
For instance, let _Q_ be the set of all words of the form


_x_ 1 _x_ 200 _x_ 30000 _x_ 4000000 _. . . xk_ 0 [2] _[k][−]_ [2]



~~_√_~~
_n_ . We were not able to achieve _p_ **u** ( _n_ ) _∼_ 2



where _x_ 1 _x_ 2 _. . . xk_ is any word in _A_ _[k]_ 2 [.] [However,] [this] [language] [is] [not] [the] [language]

of factors of an infinite word. By concatenating all these words in a certain order,
we can obtain an infinite word with a complexity at least equal to 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_, but we
have no guarantee that the complexity is not much higher due to new factors
that appear when concatenating elements of _Q_ . It is nevertheless possible to
control these new factors.

Let **c** = _c_ 0 _c_ 1 _c_ 2 _. . ._ be a binary infinite word on _A_ 2 of maximal complexity,
i.e., _p_ **c** ( _n_ ) = 2 _[n]_ for all _n_, for instance the binary Champernowne word [5]:


**c** = 1 _._ 10 _._ 11 _._ 100 _._ 101 _._ 110 _._ 111 _._ 1000 _._ 1001 _._ 1010 _._ 1011 _._ 1100 _._ 1101 _._ 1110 _._ 1111 _. . ._ _._


Consider the family of finite words ( _qk_ ) defined as follows:


_qk_ = _ck−_ 1 _ck−_ 200 _ck−_ 30000 _. . . c_ 00 [2] _[k][−]_ [2]


so that _|qk|_ = _k_ [2], and the infinite word **u** = _q_ 1 _q_ 2 _q_ 3 _. . ._ obtained by concatenating
them in order,


**u** = 1 _._ 1100 _._ 010010000 _._ 1000100001000000 _._ 1100000001000000100000000 _. . ._ _._


**Theorem** **1.** The complexity function of the infinite word **u** defined above satisfies

2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ _≤_ _p_ **u** ( _n_ ) _≤_ _n_ [2] 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_

for all _n ≥_ 1, and consequently log _p_ **u** ( _n_ ) _∼_ _[√]_ _n_ .


Proof. First, let us check that _Q_ _⊆_ _F_ ( **u** ), which implies the lower bound on
_p_ **u** ( _n_ ). Let _x_ = _x_ 1 _x_ 2 _. . . xk_ be any word in _A_ _[k]_ 2 [.] [Let] _[x]_ [˜] [=] _[x][k][x][k][−]_ [1] _[. . . x]_ [2] _[x]_ [1] [be] [the]

mirror image (also called retrograde) of _x_ . Then _x_ ˜ occurs at some position _j_ in **c**,
since **c** has maximal complexity, i.e., _cj_ = _xk_, _cj_ +1 = _xk−_ 1, ..., _cj_ + _k−_ 1 = _x_ 1. Then


Constructing Infinite Words of Intermediate Complexity 175


_x_ 1 _x_ 200 _x_ 30000 _x_ 4000000 _. . . xk_ 0 [2] _[k][−]_ [2] is a prefix of _qj_ + _k_ : every element of _Q_ is a
prefix of some _qi_, therefore a factor of **u** .

We now have to establish the upper bound. First observe that when 1 _≤_ _n ≤_
10,
_p_ **u** ( _n_ ) _≤_ 2 _[n]_ _≤_ _n_ [2] 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_


so that we can assume that _n ≥_ 11. Let us denote by _ak_ the length of the prefix
_q_ 1 _q_ 2 _. . . qk_, namely _ak_ = _|q_ 1 _q_ 2 _. . . qk|_ = _k_ ( _k_ +1)(2 _k_ +1) _/_ 6. Let _w_ be any factor of
length _n_ of **u**, and consider the position _j_ of its first occurrence in **u** . We discuss
on how the first occurrence of _w_ intersects the factorisation of **u** by the _qi_ ’s:
three cases are possible.


Case 1. First, if for some _k_ _≥_ 1 one has _j_ _≤_ _ak−_ 1 _<_ _ak_ _≤_ _j_ + _n_, i.e., if some _qk_

occurs entirely inside _w_, then _n_ _≥|qk|_ = _k_ [2] and _j_ _≤_ _ak−_ 1 _≤_ _k_ [3] _/_ 3 _≤_
_n_ [3] _[/]_ [2] _/_ 3. Since _w_ is entirely determined by _n_ and _j_, the number of such
factors for fixed _n_ is at most _n_ [3] _[/]_ [2] _/_ 3 + 1.
Case 2. Assume now that for some _k_ _≥_ 1 one has _ak−_ 1 _< j_ _< ak_ _< j_ + _n < ak_ +1,

i.e., that the first occurrence of _w_ is across the boundary between _qk_ and
_qk_ +1. Then we can write _w_ = _w_ 1 _w_ 2, where _w_ 1 is a non-empty suffix of _qk_
and _w_ 2 is a non-empty prefix of _qk_ +1. There are two subcases.
Case 2a. If _k_ _≤_ ( _n_ + 1) _/_ 2, then _j_ _< ak_ _≤_ ( _n_ + 1)( _n_ + 2)( _n_ + 3) _/_ 24. As in case

1, since _w_ is entirely determined by _n_ and _j_, the number of such
factors is at most ( _n_ + 3) [3] _/_ 24.
Case 2b. If _k_ _>_ ( _n_ + 1) _/_ 2, then _qk_ ends in 0 [2] _[k][−]_ [2], and 2 _k −_ 2 _≥_ _n_, therefore

_w_ 1 = 0 _[h]_ for some _h_ . The word _w_ 2 is a prefix of length _n −_ _h_ of
some element of _Q_, and for fixed _n −_ _h_ there are exactly 2 _[⌈]_ ~~_[√]_~~ _[n][−][h][⌉]_

possibilities for such a prefix. As 0 _<_ _h_ _<_ _n_, there are altogether
less than _n_ 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ possibilities for _w_ .
Case 3. Finally, if one has _ak_ _≤_ _j_ _< j_ + _n ≤_ _ak_ +1 for some _k_ _≥_ 1, i.e., if _w_ occurs

inside some _qk_, there are again two subcases.
Case 3a. If _w_ contains at most one 1, then _w_ = 0 _[n]_ or _w_ = 0 _[h]_ 10 _[n][−][h][−]_ [1], which

makes _n_ + 1 possibilities.
Case 3b. If _w_ contains at least two 1’s, then it can be written as


_w_ = 0 _[h]_ _ck−i−_ 10 [2] _[i]_ _ck−i−_ 20 [2] _[i]_ [+2] _. . . ck−i−l_ 0 _[h]_


with 1 _≤_ _i_ + 1 _< i_ + _l ≤_ _k_, and


_n_ = _h_ + (2 _i_ + 1) + (2 _i_ + 3) + _· · ·_ + (2 _i_ + 2 _l −_ 3) + 1 + _h_ _[′]_

= _h_ + 2 _i_ ( _l −_ 1) + ( _l −_ 1) [2] + 1 + _h_ _[′]_ _>_ ( _l −_ 1) [2] _,_

hence _l_ _≤⌈_ _[√]_ _n⌉_, and also 0 _≤_ _h_ _<_ _n_ and 0 _≤_ _i_ _≤_ ( _n −_ 2) _/_ 2. As
_w_ is completely determined by the choice of _h_, _i_, and by the word
_ck−i−_ 1 _ck−i−_ 2 _. . . ck−i−l_, there are at most ( _n_ [2] _/_ 2)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ possibilities
for _w_ .


176 Julien Cassaigne


Summing all these bounds, we get

_p_ **u** ( _n_ ) _≤_ _n_ [3] _[/]_ [2] _/_ 3 + 1 + ( _n_ + 3) [3] _/_ 24 + _n_ 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ + _n_ + 1 + ( _n_ [2] _/_ 2)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_

_≤_ _n_ [2] 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ for _n ≥_ 11

since _n_ [3] _[/]_ [2] _/_ 3+1+ _n_ +1 _≤_ ( _n_ [2] _/_ 8)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_, ( _n_ +3) [3] _/_ 24 _≤_ ( _n_ [2] _/_ 8)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_, and _n_ 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ _≤_
( _n_ [2] _/_ 4)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ when _n ≥_ 11.


The construction in Theorem 1 has one major drawback: it is often desired,
especially for applications in ergodic theory, to have recurrent words (where every
factor occurs infinitely often), and preferably uniformly recurrent words (where
every factor occurs infinitely often with bounded gaps; the symbolic dynamical
systems generated by such words are also called minimal [9, Chapter 1]). Unfortunately, the infinite word **u** is not uniformly recurrent, and not even recurrent.


**Proposition** **1.** The infinite word **u** contains infinitely many factors of the form
10 _[h]_ 11, and each of them occurs only once.


Proof. Let _j_ be the smallest index such that _cj_ = 1. Then _q_ 1 _q_ 2 _. . . qj_ = 0 _[a][j]_, and
for any _k_ _> j_, _qk_ ends in 10 [2(] _[j]_ [+1)] _[k][−][j]_ [2] _[−]_ [2] _[j][−]_ [2] . By construction, 11 can only occur
at the beginning of some _qk_, and it does occur at the beginning of infinitely many
of them. Thus at each of these _qk_ ’s there is an occurrence of 10 [2(] _[j]_ [+1)] _[k][−][j]_ [2] _[−]_ [4] _[j][−]_ [2] 11,
and this word occurs nowhere else.


It is however possible, with a little modification of the construction, to ensure
recurrence. Uniform recurrence is much more difficult to achieve, since it forbids
the use of spacer blocks like 0 _[h]_ : we shall see how to overcome this problem in
the next section.

Let us first define a recurrent infinite word **v** on the infinite alphabet N.
This word, sometimes called the Infinibonacci word, or dyadic valuation word,
is a very useful tool to construct infinite words with various properties. Define
first a sequence of finite words _zj_ on N (known as Zimin words or sesquipowers

[9, Chapters 3 and 4]) by _z_ 1 = 0 and _zj_ +1 = _zjjzj_ . Then **v** is the limit of
the sequence of words ( _zj_ ). Alternatively, **v** = _v_ 1 _v_ 2 _v_ 3 _. . ._ where _vn_ is the dyadic
valuation of _n_, i.e., the largest integer _h_ such that 2 _[h]_ divides _n_ . A prefix of **v** is
as follows:


**v** = 01020103010201040102010301020105010201030102010401020103 _. . ._ _._


Let now **u** _[′]_ = _q_ 1 _q_ 2 _q_ 1 _q_ 3 _q_ 1 _q_ 2 _q_ 1 _q_ 4 _q_ 1 _q_ 2 _q_ 1 _. . ._ be the image of **v** under the substitution _ψ_ that maps _j_ to _qj_ +1, where _qj_ +1 is defined as before:


**u** _[′]_ = 1 _._ 1100 _._ 1 _._ 010010000 _._ 1 _._ 1100 _._ 1 _._ 1000100001000000 _._ 1 _._ 1100 _._ 1 _. . ._ _._



**Theorem** **2.** The infinite word **u** _[′]_ defined above is recurrent, and its complexity
function satisfies



2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ _≤_ _p_ **u** ( _n_ ) _≤_ _n_ [2] 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_



for all _n ≥_ 1, and consequently log _p_ **u** ( _n_ ) _∼_ _[√]_ _n_ .


Constructing Infinite Words of Intermediate Complexity 177


Proof. The proof is very similar to that of Theorem 1. The lower bound is proved
by exactly the same argument. For the upper bound, we can again assume that
_n ≥_ 11.

Let _w_ be any factor of length _n_ of **u** _[′]_ . We discuss again on how _w_ intersects
the factorisation of **u** _[′]_ by the _qi_ ’s. This time, instead of the position of the first
occurrence of _w_ in **u** _[′]_, consider _k_, the smallest integer such that _w_ is a factor
of _ψ_ ( _zk_ ). By hypothesis, _w_ is not a factor of _ψ_ ( _zk−_ 1) so it intersects _qk_ (recall
that _ψ_ ( _zk_ ) = _ψ_ ( _zk−_ 1) _ψ_ ( _k −_ 1) _ψ_ ( _zk−_ 1) = _ψ_ ( _zk−_ 1) _qkψ_ ( _zk−_ 1)). There are now four
cases.


Case 1. Assume first that _w_ = _w_ 1 _qkw_ 2, where _w_ 1 is a suffix of _ψ_ ( _zk−_ 1) and _w_ 2 is a

prefix of _ψ_ ( _zk−_ 1). Then _w_ 1 and _w_ 2 are entirely defined by their length,
since _ψ_ ( _zk−_ 1) is both a prefix and a suffix of _ψ_ ( _zj_ ) for all _j_ _≥_ _k_ _−_ 1
(actually, _w_ 2 is a prefix of **u** _[′]_, and _w_ 1 a suffix of the leftward infinite
word _ψ_ (˜ **v** )). So _w_ itself is entirely defined by _h_ = _|w_ 1 _|_ and _k_ (from
which _|w_ 2 _|_ can be deduced). As in case 1 of the proof of Theorem 1,
we have _n_ _≥|qk|_ = _k_ [2], so 1 _≤_ _k_ _≤_ _[√]_ _n_, and 0 _≤_ _h_ _<_ _n_, therefore the
number of possibilities for _w_ is at most _n_ [3] _[/]_ [2] .
Case 2. Assume now that _w_ occurs as a factor of _qkψ_ ( _zk−_ 1), without being a

factor of _qk_ . Then _w_ = _w_ 1 _w_ 2, where _w_ 1 is a suffix of _qk_ and _w_ 2 is a prefix
of _ψ_ ( _zk−_ 1). The factor _w_ is entirely determined by _k_ and _h_ = _|w_ 2 _|_, with
0 _< h < n_ . There are two subcases.
Case 2a. If _k_ _≤_ ( _n_ +1) _/_ 2, then the number of possibilities is at most _n_ ( _n_ +1) _/_ 2.
Case 2b. If _k_ _>_ ( _n_ + 1) _/_ 2, then _qk_ ends in 0 [2] _[k][−]_ [2], and 2 _k −_ 2 _≥_ _n_, therefore

_w_ 1 = 0 _[n][−][h]_ . Then _w_ is entirely determined by _h_ and there are at
most _n_ such factors.
Case 3. Assume now that _w_ occurs as a factor of _ψ_ ( _zk−_ 1) _qk_, without being a

factor of _qk_ . Then _w_ = _w_ 1 _w_ 2, where _w_ 1 is a suffix of _ψ_ ( _zk−_ 1) and _w_ 2 is
a prefix of _qk_ . The factor _w_ is entirely determined by _w_ 2 and _h_ = _|w_ 1 _|_,
with 0 _<_ _h_ _<_ _n_ . As in case 2b of the proof of Theorem 1, we have less
than _n_ 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ possibilities for _w_ .
Case 4. Finally, if _w_ is a factor of _qk_, then as in case 3 of the proof of Theorem 1,

the number of possibilities is bounded by _n_ + 1 + ( _n_ [2] _/_ 2)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ .


Summing all these bounds, we get

_p_ **u** ( _n_ ) _≤_ _n_ [3] _[/]_ [2] + _n_ ( _n_ + 1) _/_ 2 + _n_ + _n_ 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ + _n_ + 1 + ( _n_ [2] _/_ 2)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_

_≤_ _n_ [2] 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ for _n ≥_ 11

since _n_ [3] _[/]_ [2] + _n_ ( _n_ + 1) _/_ 2 + _n_ + _n_ + 1 _≤_ ( _n_ [2] _/_ 4)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ and _n_ 2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_ _≤_ ( _n_ [2] _/_ 4)2 _[⌈]_ ~~_[√]_~~ _[n][⌉]_

when _n ≥_ 11.


**3** **Second** **Construction**


To get uniformly recurrent words, we need a new construction without arbitrarily long spacer blocks 0 _[h]_ . Instead, we will use prefixes of the infinite word


178 Julien Cassaigne


itself, which will be constructed in a doubly recursive way, again based on the
Infinibonacci word.

Also, we will choose a more general setting and construct not just one
complexity function of intermediate growth, but a whole family of such functions.

For simplicity, we shall use the notation _f_ ( _t_ ) _≫_ _g_ ( _t_ ), or _g_ ( _t_ ) _≪_ _f_ ( _t_ ), meaning
that _g_ ( _t_ ) _/f_ ( _t_ ) tends to 0 when _t_ tends to + _∞_ .


**Theorem** **3.** Let _ϕ_ : R [+] _→_ R [+] be a function such that

(i) _ϕ_ ( _t_ ) _≫_ log _t_ ;
(ii) _ϕ_ is differentiable, except possibly at 0;
(iii) _ϕ_ _[′]_ ( _t_ ) _≪_ _t_ _[−][β]_ for some positive constant _β_ ;

(iv) _ϕ_ _[′]_ is decreasing.


Then there exists a uniformly recurrent infinite word **u** _∈_ _A_ [N] 2 [such] [that]


log _p_ **u** ( _n_ ) _∼_ _ϕ_ ( _n_ ) _._


In particular, _ϕ_ ( _n_ ) can be taken equal to _n_ _[α]_ for any _α_ with 0 _<_ _α_ _<_ 1,
which includes the case _ϕ_ ( _n_ ) = _[√]_ _n_ . This construction can also be used with
slower growing functions like _ϕ_ ( _n_ ) = (log( _n_ + 3)) [2] . More exotic functions are
also possible, for instance _ϕ_ ( _n_ ) = ( _n_ + 10) [1] _[/]_ [2+cos(ln(ln(] _[n]_ [+10)))] _[/]_ [4], which oscillates
very slowly between _n_ [1] _[/]_ [4] and _n_ [3] _[/]_ [4] .

Proof. Without loss of generality, we can assume that _ϕ_ (0) = 0, _ϕ_ (1) = 1, and
_ϕ_ ( _t_ ) _>_ log _t_ for all _t_ _>_ 0. Note that _ϕ_ is increasing and continuous, so that its
inverse function _ϕ_ _[−]_ [1] is well-defined.

We define inductively the substitution _ψ_ : N _[∗]_ _→_ _A_ _[∗]_ 2 [and] [the] [family] [(] _[x][k]_ [)] _[k][∈]_ [N]

of prefixes of the dyadic valuation word **v** (see Section 2) as follows:


**–** _ψ_ (0) = 0, _ψ_ (1) = 1;

**–** _xk_ is the longest prefix of **v** such that


_|ψ_ ( _xk_ ) _| ≤_ max( _ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ) _−_ 1 _,_ 0) ;


**–** for all _j_ _≥_ 1, _ψ_ (2 _j_ ) = _ψ_ ( _x⌊_ log _j⌋_ )0 _ψ_ ( _j_ ) and _ψ_ (2 _j_ + 1) = _ψ_ ( _x⌊_ log _j⌋_ )1 _ψ_ ( _j_ ).


Let then **u** = _ψ_ ( **v** ). We have to prove that this indeed defines an infinite word **u**
(see Lemma 1 below), and that **u** has the desired properties (see Lemmas 4 and 7
below).


**Lemma** **1.** The infinite word **u** is well-defined.


Proof. We have to check that the inductive definition is correct. To determine _xk_,
we need to be able to compute the length of the image under _ψ_ of long enough
prefixes of **v** . Obviously, the constructed substitution _ψ_ will be non-erasing (the
image of a letter is never the empty word), so that _|ψ_ ( _zi_ ) _| ≥|zi|_ = 2 _[i]_ _−_ 1. Since we
assumed that _ϕ_ ( _t_ ) _>_ log _t_, we have _ϕ_ _[−]_ [1] ( _k_ +1) _−ϕ_ _[−]_ [1] ( _k_ ) _−_ 1 _<_ 2 _[k]_ [+1] _−_ 1 _≤|ψ_ ( _zk_ +1) _|_ .
Therefore _xk_ can only be a proper prefix of _zk_ +1, and to determine it exactly we
need only the lengths of the images of letters occurring in _zk_ +1, that is up to _k_ .
In particular, _x_ 0 and _x_ 1 are readily defined.


Constructing Infinite Words of Intermediate Complexity 179


Now, assume that, for some _j_ _≥_ 1, _ψ_ ( _i_ ) is known for _i_ _<_ 2 _j_ . We can then
compute _ψ_ ( _x⌊_ log _j⌋_ ) (since _⌊_ log _j⌋_ _<_ 2 _j_ ), and we know _ψ_ ( _j_ ), therefore we can
compute _ψ_ (2 _j_ ) and _ψ_ (2 _j_ + 1).


**Lemma** **2.** The sequence ( _|xk|_ ) is nondecreasing and tends to infinity.

Proof. Let _bk_ = _ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ) _−_ 1. It can also be written as



_k_ +1



1

_[.]_
_ϕ_ _[′]_ ( _ϕ_ _[−]_ [1] ( _t_ )) _[dt]_



_bk_ = _−_ 1 +



_k_



As _ϕ_ _[′]_ is decreasing and tends to 0, _ϕ_ is increasing and so is _ϕ_ 1 _[◦]_ _[ϕ][−]_ [1][.] [Therefore]
the sequence ( _bk_ ) is increasing, so that by construction _xk_ is a prefix of _xk_ +1
and thus ( _|xk|_ ) is nondecreasing. Note that as _b_ 0 = 0, _bk_ is never negative and
max( _bk,_ 0) = _bk_ .

The assumption _ϕ_ _[′]_ ( _t_ ) _≪_ _t_ _[−][β]_ implies that _ϕ_ ( _t_ ) _≪_ _t_ [1] _[−][β]_ _≪_ _t_ . If ( _bk_ ) were
bounded by a constant _C_, then for all _k_ we would have



_ϕ_ _[−]_ [1] ( _k_ ) =



_k−_ 1


_i_ =0



( _bi_ + 1) _≤_ _k_ ( _C_ + 1) _,_



and consequently _ϕ_ ( _k_ ( _C_ + 1)) _≥_ _k_, in contradiction with _ϕ_ ( _t_ ) _≪_ _t_ . Therefore
( _bk_ ) tends to infinity, and so does ( _|xk|_ ).


**Lemma** **3.** The sequence ( _|ψ_ ( _j_ ) _|_ ) is nondecreasing. Moreover, for _j_ _≥_ 1, _|ψ_ ( _j_ ) _|_
depends only on _⌊_ log _j⌋_ and


1 + _ϕ_ _[−]_ [1] ( _⌊_ log _j⌋_ ) _−⌊_ log _j⌋_ (1 + _ϕ_ _[−]_ [1] ( _⌊_ log _⌊_ log _j⌋⌋_ )) _≤|ψ_ ( _j_ ) _| ≤_ 1 + _ϕ_ _[−]_ [1] ( _⌊_ log _j⌋_ ) _._


Proof. By construction, for all _j_ _≥_ 1 we have _|ψ_ (2 _j_ ) _|_ = _|ψ_ (2 _j_ + 1) _|_ _>_ _|ψ_ ( _j_ ) _|_ .
By induction on _k_ _∈_ N, we deduce that _|ψ_ ( _j_ ) _|_ is constant for _j_ between 2 _[k]_ and
2 _[k]_ [+1] _−_ 1, and that the sequence ( _|ψ_ (2 _[k]_ ) _|_ ) is strictly increasing. More precisely,
_|ψ_ (2 _[k]_ [+1] ) _| −|ψ_ (2 _[k]_ ) _|_ = _|ψ_ ( _xk_ ) _|_ + 1 _≤_ _ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ), hence _|ψ_ ( _j_ ) _|_ _≤_ 1 +
_ϕ_ _[−]_ [1] ( _⌊_ log _j⌋_ ).

Let _a_ be the letter that follows _xk_ in **v** . By definition of _xk_, _|ψ_ ( _xka_ ) _|_ _>_
_ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ) _−_ 1. As _xk_ is a proper prefix of _zk_ +1 (see the proof of
Lemma 1), _a_ is at most _k_ so _|ψ_ ( _a_ ) _| ≤_ 1 + _ϕ_ _[−]_ [1] ( _⌊_ log _k⌋_ ). Then


_|ψ_ ( _xk_ ) _|_ = _|ψ_ ( _xka_ ) _| −|ψ_ ( _a_ ) _|_

_≥_ _ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ) _−_ 1 _−_ (1 + _ϕ_ _[−]_ [1] ( _⌊_ log _k⌋_ )) _._


Summing, we get


_k−_ 1



_|ψ_ (2 _[k]_ ) _|_ = 1 +



( _|ψ_ ( _xh_ ) _|_ + 1)



_h_ =0

_≥_ 1 + _ϕ_ _[−]_ [1] ( _k_ ) _−_ _k_ (1 + _ϕ_ _[−]_ [1] ( _⌊_ log _k⌋_ )) _,_


hence the lower bound on _|ψ_ ( _j_ ) _|_ .


180 Julien Cassaigne


**Lemma** **4.** The infinite word **u** is uniformly recurrent.


Proof. Let _w_ be a factor of **u** . We want to prove that _w_ occurs in **u** with bounded
gaps.

By Lemma 2, there exists an index _k_ 0 such that the prefix _ψ_ ( _xk_ 0) of **u** is
long enough to contain the first occurrence of _w_ . Let _j_ 0 = 2 _[k]_ [0][+1] . Then, for all
_j_ _≥_ _j_ 0, _ψ_ ( _xk_ 0) is a prefix of _ψ_ ( _x⌊_ log _j⌋−_ 1), which in turn, by construction of _ψ_, is
a prefix of _ψ_ ( _j_ ). So _w_ is a factor of _ψ_ ( _j_ ) for all _j_ _≥_ _j_ 0.

Let now _L_ = _|ψ_ ( _j_ 0 _zj_ 0 _j_ 0) _|_ . We claim that every factor of **u** of length _L_ contains
an occurrence of _w_ . Let _y_ be such a factor, and consider the first occurrence of _y_
in **u** . Two cases are possible:


Case 1. The first occurrence of _y_ intersects at least two images of letters. Then

_y_ = _sψ_ ( _r_ ) _p_, where _s_ is a suffix of _ψ_ ( _j_ 1), _p_ is a prefix of _ψ_ ( _j_ 2), _j_ 1 and _j_ 2
are two letters, and _j_ 1 _rj_ 2 is a factor of **v** . Since _|y|_ = _L_, at least one of
the following three inequalities holds:
Case 1a. _|s| ≥|ψ_ ( _j_ 0) _|_ . Then, by Lemma 3, _j_ 1 _≥_ _j_ 0. Let _h_ be the largest integer

such that _j_ 1 _≥_ 2 _[h]_ _j_ 0, and _j_ = _⌊_ 2 _[−][h]_ _j_ 1 _⌋_, so that _|ψ_ ( _j_ ) _|_ = _|ψ_ ( _j_ 0) _|_ . Both
_s_ and _ψ_ ( _j_ ) are suffixes of _ψ_ ( _j_ 1), and _s_ is longer, so _ψ_ ( _j_ ) is a suffix
of _s_ . As _ψ_ ( _j_ ) contains _w_, so does _y_ .
Case 1b. _|p|_ _≥|ψ_ ( _j_ 0) _|_ . Then, by Lemma 3, _j_ 2 _≥_ _j_ 0. Both _p_ and _ψ_ ( _xk_ 0) are

prefixes of _ψ_ ( _j_ 2), and _p_ is longer, so _ψ_ ( _xk_ 0) is a prefix of _p_ . As _ψ_ ( _xk_ 0)
contains _w_, so does _y_ .
Case 1c. _|ψ_ ( _r_ ) _| > |ψ_ ( _zj_ 0) _|_ . Then _r_ cannot be a factor of _zj_ 0, so it must contain

some letter _j_ _≥_ _j_ 0 (indeed, all factors of **v** that do not contain any
letter larger than or equal to _j_ 0 are factors of _zj_ 0). Then _y_ contains
_ψ_ ( _r_ ) which contains _ψ_ ( _j_ ) which in turn contains _w_ .
Case 2. The first occurrence of _y_ is inside some _ψ_ ( _j_ ). Recall that


_ψ_ ( _j_ ) = _ψ_ ( _x⌊_ log _j⌋−_ 1) _eψ_ ( _⌊j/_ 2 _⌋_ )


where _e_ = _j_ mod 2 _∈_ _A_ 2. Since this is the first occurrence of _y_, it is
neither inside _ψ_ ( _x⌊_ log _j⌋−_ 1), nor inside _ψ_ ( _⌊j/_ 2 _⌋_ ), as both have already
occurred before. So _y_ can be written as _y_ = _sψ_ ( _r_ ) _ep_, where _s_ is a suffix
of _ψ_ ( _j_ 1) for some letter _j_ 1, _p_ is a prefix of _ψ_ ( _⌊j/_ 2 _⌋_ ), and _j_ 1 _r_ is a suffix of
_x⌊_ log _j⌋−_ 1. Since _|y|_ = _L_, at least one of the following three inequalities
hold:
Case 2a. _|s| ≥|ψ_ ( _j_ 0) _|_ . Then, as in case 1a above, _w_ occurs in _y_ .
Case 2b. _|p| ≥|ψ_ ( _j_ 0) _|_ . Then, as in case 1b above (with _j_ 2 = _⌊j/_ 2 _⌋_ ), _w_ occurs

in _y_ .
Case 2c. _|ψ_ ( _r_ ) _| > |ψ_ ( _zj_ 0) _|_ . Then, as in case 1c above, _w_ occurs in _y_ .


In all cases, we have found an occurrence of _w_ in _y_ .


For all _n ∈_ N, define the quantities


_k_ ( _n_ ) = min _{k_ : _|ψ_ (2 _[k]_ ) _| ≥_ _n}_


and



Constructing Infinite Words of Intermediate Complexity 181


_m_ ( _n_ ) = min _{k_ : _|ψ_ ( _xk−_ 1) _| ≥_ _n}_ _._



**Lemma** **5.** The functions _k_ ( _n_ ) and _m_ ( _n_ ) satisfy the following relations: _k_ ( _n_ ) _∼_
_ϕ_ ( _n_ ) and _m_ ( _n_ ) _≪_ _n_ _[α]_ for some _α >_ 0.


Proof. Observe first that _|ψ_ (2 _[k]_ ) _|_ _≥_ _k_ + 1, and thus _k_ ( _n_ ) _≤_ _n −_ 1. Applying
Lemma 3 successively to _j_ = 2 _[k]_ [(] _[n]_ [)] and _j_ = 2 _[k]_ [(] _[n]_ [)] _[−]_ [1], we get


_n ≤|ψ_ (2 _[k]_ [(] _[n]_ [)] ) _| ≤_ 1 + _ϕ_ _[−]_ [1] ( _k_ ( _n_ ))


and


1+ _ϕ_ _[−]_ [1] ( _k_ ( _n_ ) _−_ 1) _−_ ( _k_ ( _n_ ) _−_ 1)(1+ _ϕ_ _[−]_ [1] ( _⌊_ log( _k_ ( _n_ ) _−_ 1) _⌋_ )) _≤|ψ_ (2 _[k]_ [(] _[n]_ [)] _[−]_ [1] ) _| ≤_ _n_ _−_ 1 _._


The first line yields _k_ ( _n_ ) _≥_ _ϕ_ ( _n −_ 1), which is equivalent to _ϕ_ ( _n_ ) since _ϕ_ _[′]_ ( _t_ ) _≪_
_ϕ_ ( _t_ ). The second one yields



_k_ ( _n_ ) _−_ 1 _≤_ _ϕ_


_≤_ _ϕ_



_n −_ 2 + ( _k_ ( _n_ ) _−_ 1)(1 + _ϕ_ _[−]_ [1] ( _⌊_ log( _k_ ( _n_ ) _−_ 1) _⌋_ ))



_n_ + _k_ ( _n_ )(1 + _ϕ_ _[−]_ [1] (log _n_ ))



_._



Condition (iv), i.e., the concavity of _ϕ_, allows to replace _ϕ_ with its order one
expansion at _n_ :


_k_ ( _n_ ) _−_ 1 _≤_ _ϕ_ ( _n_ ) + _ϕ_ _[′]_ ( _n_ ) _k_ ( _n_ )(1 + _ϕ_ _[−]_ [1] (log _n_ )) _._


By condition (iii), _ϕ_ _[′]_ ( _n_ ) _≪_ _n_ _[−][β]_, and by condition (i), _ϕ_ _[−]_ [1] (log _n_ ) _≪_ _n_ _[η]_ for any
_η_ _>_ 0, so the order one term is neglectable with respect to _k_ ( _n_ ), and we conclude
that _k_ ( _n_ ) _∼_ _ϕ_ ( _n_ ).

In the proof of Lemma 3, we saw that


_|ψ_ ( _xk_ ) _| ≥_ _ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ) _−_ 1 _−_ (1 + _ϕ_ _[−]_ [1] ( _⌊_ log _k⌋_ )) _._


A small computation using condition (iii) and the integral formula in the proof
of Lemma 2 shows that _ϕ_ _[−]_ [1] ( _k_ + 1) _−_ _ϕ_ _[−]_ [1] ( _k_ ) _≫_ ( _ϕ_ _[−]_ [1] ( _k_ )) _[β]_ _≫_ _k_ _[β]_ . Then


_k_ _[β]_ _≪|ψ_ ( _xk_ ) _|_ + 2 + _ϕ_ _[−]_ [1] ( _⌊_ log _k⌋_ ) _._


Let now _k_ = _m_ ( _n_ ) _−_ 2, so that _|ψ_ ( _xk_ ) _| ≤_ _n −_ 1. We get


( _m_ ( _n_ ) _−_ 2) _[β]_ _≪_ _n_ + 1 + _ϕ_ _[−]_ [1] ( _⌊_ log( _m_ ( _n_ ) _−_ 2) _⌋_ )


where the term _ϕ_ _[−]_ [1] ( _⌊_ log( _m_ ( _n_ ) _−_ 2) _⌋_ ) is neglectable in front of _m_ ( _n_ ) by condition (i), so _m_ ( _n_ ) _≪_ _n_ [1] _[/β]_ .


For _n_ _∈_ N, let _π_ ( _n_ ) be the total number of words of length _n_ which are
prefixes of _ψ_ ( _j_ ) for some _j_, and similarly _σ_ ( _n_ ) be the total number of words of
length _n_ which are suffixes of _ψ_ ( _j_ ) for some _j_ .


182 Julien Cassaigne


**Lemma** **6.** The functions _π_ ( _n_ ) and _σ_ ( _n_ ) satisfy the following relations: _σ_ ( _n_ ) =
2 _[k]_ [(] _[n]_ [)] and _π_ ( _n_ ) _≤_ 1 + _m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] .


Proof. If _w_ is a suffix of length _n_ of _ψ_ ( _j_ ), then _j_ _≥_ 2 _[k]_ [(] _[n]_ [)] (otherwise _ψ_ ( _j_ ) would
be too short). Let _j_ _[′]_ = _⌊_ 2 _[k]_ [(] _[n]_ [)] _[−⌊]_ [log] _[ j][⌋]_ _j⌋_, so that 2 _[k]_ [(] _[n]_ [)] _≤_ _j_ _[′]_ _<_ 2 _[k]_ [(] _[n]_ [)+1] and _ψ_ ( _j_ _[′]_ ) is
a suffix of _ψ_ ( _j_ ). Then _w_ is the suffix of length _n_ of _ψ_ ( _j_ _[′]_ ), and all these suffixes
are different, so there are exactly 2 _[k]_ [(] _[n]_ [)] possibilities for _w_ .

If _w_ is a prefix of length _n_ of _ψ_ ( _j_ ), then _j_ _≥_ 2 _[k]_ [(] _[n]_ [)] as above. On the other
hand, if _j_ _≥_ 2 _[m]_ [(] _[n]_ [)], then _|ψ_ ( _x⌊_ log _j⌋−_ 1) _|_ _≥_ _n_ and _w_ is a prefix of _ψ_ ( _x⌊_ log _j⌋−_ 1),
hence of **u**, so it is uniquely defined. If 2 _[k]_ [(] _[n]_ [)] _≤_ _j_ _<_ 2 _[m]_ [(] _[n]_ [)], then _w_ is a prefix of
_ψ_ ( _xk_ ) _e_ 1 _ψ_ ( _xk−_ 1) _e_ 2 _. . . ψ_ ( _xk−h_ +1) _ehψ_ ( _xk−h_ ), where _k_ = _⌊_ log _j⌋−_ 1 _<_ _m_ ( _n_ ) _−_ 1,
_h_ is the largest integer such that _|ψ_ ( _xk_ ) _e_ 1 _ψ_ ( _xk−_ 1) _e_ 2 _. . . ψ_ ( _xk−h_ +1) _eh|_ _≤_ _n_, and
_e_ 1 _e_ 2 _. . . eh_ _∈_ _A_ _[h]_ 2 [. The integer] _[ h]_ [ is at most] _[ k]_ [ +1, with in that case the convention]



_e_ 1 _e_ 2 _. . . eh_ _∈_ _A_ 2 [. The integer] _[ h]_ [ is at most] _[ k]_ [ +1, with in that case the convention]

_x−_ 1 = 1. By Lemma 2,


_|ψ_ ( _xk_ ) _e_ 1 _ψ_ ( _xk−_ 1) _e_ 2 _. . . ψ_ ( _xk−h_ +1) _eh| ≥|ψ_ ( _xh−_ 1) _e_ 1 _ψ_ ( _xh−_ 2) _e_ 2 _. . . ψ_ ( _x_ 0) _eh|_

= _|ψ_ (2 _[h]_ ) _| −_ 1 _,_


so _|ψ_ (2 _[h]_ ) _| ≤_ _n_ + 1, which implies that _h < k_ ( _n_ + 2). Since _w_ is entirely defined
by _k_ and _e_ 1 _e_ 2 _. . . eh_, there are at most _m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] possibilities for such a _w_ .


**Lemma** **7.** The complexity function of **u** satisfies log _p_ **u** ( _n_ ) _∼_ _ϕ_ ( _n_ ).


Proof. A lower bound is given by Lemmas 5 and 6: obviously _p_ ( _n_ ) _≥_ _σ_ ( _n_ ) and
log _σ_ ( _n_ ) = _k_ ( _n_ ) _∼_ _ϕ_ ( _n_ ).

Let _w_ be a factor of length _n_ _≥_ 2 of **u** . As in the proof of Theorem 2, we
consider _j_, the smallest integer such that _w_ is a factor of _ψ_ ( _zj_ +1). By hypothesis,
_w_ is not a factor of _ψ_ ( _zj_ ) so it intersects _ψ_ ( _j_ ). There are four cases, partly similar
to the four cases of Theorem 2:


Case 1. Assume first that _w_ = _w_ 1 _ψ_ ( _j_ ) _w_ 2, where _w_ 1 is a suffix of _ψ_ ( _zj_ ) and _w_ 2 is

a prefix of _ψ_ ( _zj_ ). Then _w_ 1 and _w_ 2 are entirely defined by their length,
and _w_ itself is entirely defined by _h_ = _|w_ 1 _|_ and _j_ . As _|ψ_ ( _j_ ) _| ≤_ _n_, we have
_j_ _<_ 2 _[k]_ [(] _[n]_ [+1)], so the number of possibilities for _w_ is at most _n_ 2 _[k]_ [(] _[n]_ [+1)] .
Case 2. Assume now that _w_ occurs as a factor of _ψ_ ( _jzj_ ), without being a factor

of _ψ_ ( _j_ ). Then _w_ = _w_ 1 _w_ 2, where _w_ 1 is a suffix of _ψ_ ( _j_ ) and _w_ 2 is a prefix of
_n_
_ψ_ ( _zj_ ). The factor _w_ is entirely determined by _w_ 1, so there are _h_ =1 _[σ]_ [(] _[h]_ [)]
possibilities. By Lemma 6, this is bounded by _n_ 2 _[k]_ [(] _[n]_ [)] .
Case 3. Assume now that _w_ occurs as a factor of _ψ_ ( _zjj_ ), without being a factor

of _ψ_ ( _j_ ). Then _w_ = _w_ 1 _w_ 2, where _w_ 1 is a suffix of _ψ_ ( _zj_ ) and _w_ 2 is a
prefix of _ψ_ ( _j_ ). The factor _w_ is entirely determined by _w_ 2, so there
_n_
are _h_ =1 _[π]_ [(] _[h]_ [)] [possibilities.] [By] [Lemma] [6,] [this] [is] [bounded] [by] _[n]_ [(1] [+]
_m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] ).
Case 4. Finally, if _w_ is a factor of _ψ_ ( _j_ ), necessarily (see case 2 in the proof of



Lemma 4) _w_ can be written as _w_ = _w_ 1 _ew_ 2, where _w_ 1 is a suffix of
_ψ_ ( _x⌊_ log _j⌋−_ 1), _e_ = _j_ mod 2 _∈_ _A_ 2, and _w_ 2 is a prefix of _ψ_ ( _⌊j/_ 2 _⌋_ ). We now
discuss on _j_ .


Constructing Infinite Words of Intermediate Complexity 183


Case 4a. If _j_ _≥_ 2 _[m]_ [(] _[n]_ [)+1], then _n_ _≤|ψ_ ( _x⌊_ log _j⌋−_ 2) _|_, and _w_ 2 is a prefix of



_ψ_ ( _x⌊_ log _j⌋−_ 2), hence also of **u**, so it is entirely determined by its
length. Let _j_ _[′]_ be the largest letter such that _ψ_ ( _j_ _[′]_ ) intersects _w_ 1
(viewed as a suffix of _ψ_ ( _x⌊_ log _j⌋−_ 1)): then there is a prefix _r_ of _zj_
such that _zj_ _j_ _[′]_ _r_ is a suffix of _x⌊_ log _j⌋−_ 1, _w_ 1 is a suffix of _ψ_ ( _zj_ _j_ _[′]_ _r_ ),
and _w_ 1 is not a suffix of _ψ_ ( _r_ ). There are again two subcases.
Case 4a1. _ψ_ ( _j_ _[′]_ _r_ ) is a proper suffix of _w_ 1. Then, as in case 1 above, _w_ 1 is

entirely defined by its length, _j_ _[′]_, and _|r|_ . As _|ψ_ ( _j_ _[′]_ ) _|_ _<_ _n_, we
have _j_ _[′]_ _<_ 2 _[k]_ [(] _[n]_ [)], so the number of possibilities for _w_ is at most
2 _n_ [2] 2 _[k]_ [(] _[n]_ [)] .
Case 4a2. _w_ 1 is a suffix of _ψ_ ( _j_ _[′]_ _r_ ). Then _w_ 1 = _w_ 3 _ψ_ ( _r_ ), where _w_ 3 is a suffix

of _ψ_ ( _j_ _[′]_ ), and _w_ is entirely defined by _w_ 3, _|r|_, and _e_ (from which
_|w_ 2 _|_ can be deduced). The number of possibilities is therefore at
most 2 _n_ [2] 2 _[k]_ [(] _[n]_ [)] .
Case 4b. If _j_ _<_ 2 _[m]_ [(] _[n]_ [)+1], then 1 _≤⌊_ log _j⌋≤_ _m_ ( _n_ ). Given its length, the word



_w_ 1 is entirely determined by _⌊_ log _j⌋_, so there are at most _m_ ( _n_ ) possibilities for it. There are _π_ ( _|w_ 2 _|_ ) possibilities for _w_ 2 given its length,
and by Lemma 6 this is bounded by 1 + _m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] . Consequently
the number of possibilities for _w_ is at most 2 _nm_ ( _n_ )(1+ _m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] ).


Summing all these bounds, we get


_p_ **u** ( _n_ ) _≤_ _n_ 2 _[k]_ [(] _[n]_ [+1)] + _n_ 2 _[k]_ [(] _[n]_ [)] + _n_ (1 + _m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] ) +

2 _n_ [2] 2 _[k]_ [(] _[n]_ [)] + 2 _n_ [2] 2 _[k]_ [(] _[n]_ [)] + 2 _nm_ ( _n_ )(1 + _m_ ( _n_ )2 _[k]_ [(] _[n]_ [+2)] )
_≤_ 12 _n_ [2] _m_ ( _n_ ) [2] 2 _[k]_ [(] _[n]_ [+2)] _._


By Lemma 5, _m_ ( _n_ ) [2] _≪_ _n_ [2] _[α]_ so log(12 _n_ [2] _m_ ( _n_ ) [2] ) grows logarithmically in _n_, which
is neglectable with respect to _ϕ_ ( _n_ ). It remains


log _p_ **u** ( _n_ ) _∼_ _k_ ( _n_ + 2) _∼_ _ϕ_ ( _n_ ) _._


Lemmas 1, 4, and 7 conclude the proof of Theorem 3.

Example. Let _ϕ_ ( _n_ ) = _[√]_ _n_ . Then _xk_ is the longest prefix of **v** such that _|ψ_ ( _xk_ ) _| ≤_
2 _k_ . The first values of _ψ_ ( _j_ ) and _xk_ are computed below:


**–** by definition, _ψ_ (0) = 0 and _ψ_ (1) = 1;

**–** _x_ 0 = _ε_, _ψ_ ( _x_ 0) = _ε_,

_x_ 1 = 01, _ψ_ ( _x_ 1) = 01;

**–** _ψ_ (2) = _ψ_ ( _x_ 0)0 _ψ_ (1) = 01,

_ψ_ (3) = _ψ_ ( _x_ 0)1 _ψ_ (1) = 11,
_ψ_ (4) = _ψ_ ( _x_ 1)0 _ψ_ (2) = 01001,
_ψ_ (5) = _ψ_ ( _x_ 1)1 _ψ_ (2) = 01101,
_ψ_ (6) = _ψ_ ( _x_ 1)0 _ψ_ (3) = 01011,
_ψ_ (7) = _ψ_ ( _x_ 1)1 _ψ_ (3) = 01111;

**–** _x_ 2 = 010, _ψ_ ( _x_ 2) = 010 (as _ψ_ (0102) = 01001 is too long),

_x_ 3 = 01020, _ψ_ ( _x_ 3) = 010010,


184 Julien Cassaigne


_x_ 4 = 0102010, _ψ_ ( _x_ 4) = 01001010,
_x_ 5 = 01020103, _ψ_ ( _x_ 5) = 0100101011,
_x_ 6 = 0102010301, _ψ_ ( _x_ 6) = 010010101101,
_x_ 7 = 01020103010, _ψ_ ( _x_ 7) = 0100101011010,
_x_ 8 = 0102010301020, _ψ_ ( _x_ 8) = 0100101011010010,
_x_ 9 = 010201030102010, _ψ_ ( _x_ 9) = 010010101101001010,
_x_ 10 = _x_ 11 = _x_ 9 (as _|ψ_ ( _x_ 94) _|_ = 23 is too long),
_x_ 12 = 01020103010201040, _ψ_ ( _x_ 12) = 010010101101001010010010,
etc. (the knowledge of _ψ_ (0) to _ψ_ (7) is enough to compute up to _x_ 181);

**–** _ψ_ (8) = _ψ_ ( _x_ 2)0 _ψ_ (4) = 010001001, etc.


Then the infinite word **u** = _ψ_ ( **v** ), which starts as follows:


**u** = 0 _._ 1 _._ 0 _._ 01 _._ 0 _._ 1 _._ 0 _._ 11 _._ 0 _._ 1 _._ 0 _._ 01 _._ 0 _._ 1 _._ 0 _._ 01001 _._ 0 _._ 1 _._ 0 _._ 01 _._ 0 _._ 1 _._ 0 _._ 11 _._ 0 _._ 1 _._ 0 _._ 01 _. . ._

is uniformly recurrent and log _p_ **u** ( _n_ ) _∼_ _[√]_ _n_ .


**References**


1. Jean-Paul Allouche, Sur la complexit´e des suites infinies, _Bull. Belg. Math. Soc._
**1** (1994), 133–143.
2. Georges Blanc and No¨elle Bleuzen-Guernalec, Production en temps r´eel
et complexit´e de structure de suites infinies, _RAIRO_ _Inf._ _Th´eor._ _Appl._ **23** (1989),
195–216.
3. Julien Cassaigne, Special factors of sequences with linear subword complexity,
in _Developments_ _in_ _Language_ _Theory_ _II_ _(DLT’95)_, pages 25–34, World Scientific,
1996.
4. Julien Cassaigne, Complexit´e et facteurs sp´eciaux, _Bull._ _Belg._ _Math._ _Soc._ **4**
(1997), 67–88.
5. David G. Champernowne, The construction of decimals normal in the scale of
ten, _J._ _London_ _Math._ _Soc._ **8** (1933), 254–260.
6. Andrzej Ehrenfeucht, K. P. Lee, and Grzegorz Rozenberg, Subword
complexities of various classes of deterministic developmental languages without
interaction, _Theoret._ _Comput._ _Sci._ **1** (1975), 59–75.
7. Christian Grillenberger, Constructions of strictly ergodic systems - I. Given
entropy, _Z._ _Wahr._ _verw._ _Geb._ **25** (1973), 323–334.
8. Pascal Hubert, Complexit´e des suites d´efinies par des billards rationnels, _Bull._
_Soc._ _Math._ _France_ **123** (1995), 257–270.
9. M. Lothaire, _Algebraic_ _Combinatorics_ _on_ _Words_, Cambridge University Press,
2002.
10. Marston Morse and Gustav A. Hedlund, Symbolic dynamics, _Amer. J. Math._
**60** (1938), 815–866.
11. Jean-Jacques Pansiot, Complexit´e des facteurs des mots infinis engendr´es par
morphismes it´er´es, in _ICALP_ _’84_, pages 380–389, _Lect._ _Notes_ _Comp._ _Sci._ **172**,
Springer-Verlag, 1984.


