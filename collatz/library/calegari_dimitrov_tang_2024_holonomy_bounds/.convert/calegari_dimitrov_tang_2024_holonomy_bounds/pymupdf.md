**THE** **LINEAR** **INDEPENDENCE** **OF** 1 **,** _ζ_ (2) **,** **AND** _L_ (2 _, χ−_ 3)


FRANK CALEGARI, VESSELIN DIMITROV, AND YUNQING TANG


Abstract. We prove the irrationality of the classical Dirichlet _L_ -value

_L_ (2 _, χ−_ 3) = 1 [1][2] _[−]_ 2 [1][2] [+] 4 [1][2] _[−]_ 5 [1][2] [+] 7 [1][2] _[−]_ 8 [1][2] [+] _[ . . . .]_

The argument applies a new kind of arithmetic holonomy bound to a wellknown construction of Zagier [Zag09]. In fact our work also establishes the
**Q** -linear independence of 1 _, ζ_ (2) and _L_ (2 _, χ−_ 3). We also give a number of
other applications of our method to other problems in irrationality.


Contents


1. Introduction 3
1.1. Dirichlet _L_ -values 3
1.2. Comparisons to the work of Ap´ery 5
1.3. The paths to Theorems A and C, and an outline of the paper 9
2. The main arithmetic holonomy bound 11
2.1. The algebraic case 11
2.2. Denominators 12
2.3. A preview of the various holonomy bounds 14
2.4. Variants of the Nevanlinna growth characteristic 15
2.5. Arithmetic holonomy bounds, basic form 16
2.6. Siegel’s _G_ -functions 17
2.7. Univalent holonomy bounds and an arithmetic characterization of the logarithm 19
2.8. Arithmetic characterizations beyond the logarithm 23
2.9. Overconvergence and univalent leaves 25
2.10. First irrationality proofs 27
2.11. The multivalent case: first new linear independence results 29
2.12. How we prove holonomy bounds 34
2.13. Refined methods 36
3. Filtered evaluation modules and Functional Transcendence 46
3.1. The evaluation module for Cartesian products 46
3.2. Functional bad approximability 50
3.3. Some explicit constructions of Hermite–Pad´e approximants 54
4. Concentration of measure 59
4.1. The Erd¨os–Tur´an bound 60
4.2. The large deviations bound 60
5. The cost of an integration 62
6. The fine holonomy bound 66
6.1. Horizontal integration 70
6.2. The auxiliary construction 72
6.3. The box principle step: proof of Lemma 6.2.6 75
6.4. Seeding 76
6.5. Equidistribution 77
6.6. Denominator arithmetic 81
6.7. Proof of Theorem 6.0.2 87
6.8. Completion of the proof of Theorem 2.8.4 87
7. Convexity in Bost’s slopes method 89


1


2 F. CALEGARI, V. DIMITROV, AND Y. TANG


7.1. Improvements from convexity 91
7.2. A brief review of Bost’s slopes method 94
7.3. The Bost–Charles bound 97
7.4. The convexity enhancement of the Bost–Charles bound 105
7.5. Binomial metrics: proof of Theorem 7.1.13 109
7.6. A further improvement 113
7.7. On bypassing the Kolchin–Shidlovsky type theorems from § 3.2 117
8. The finer holonomy bound with the Bost–Charles integral 122
8.1. Comparison of the Bost–Charles and the Rearrangement integrals 124
8.2. Proof of Theorem 8.0.1 129
8.3. The slopes method in Theorem 6.0.2 144
9. The relationship between _Y_ (2) and _Y_ 0(2) 146
10. Pure functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ and on **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_ 153
10.1. Five functions of type [1 _, . . ., n_ ] [2] on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ 153
10.2. Added integrations 156
10.3. The multiple polylogarithm ring 156
11. Zagier’s sequences **A** and **C** 159
11.1. Definitions and basic properties 159
11.2. The symmetrization of _H_ ( _x_ ) 164
12. Functional Linear Independence 164
12.1. Linear Independence of pure functions and Zagier functions 167
13. Proof of the linear independence of 1 _, ζ_ (2), and _L_ (2 _, χ−_ 3) 171
14. Products of two logarithms 174
14.1. Hadamard products and Ap´ery limits 176
14.2. The differential equation _L_ ( _GA_ ) = 0 179
14.3. Linear Independence of pure functions and functions arising from _G_ 184
14.4. Location of the singularities 186
14.5. The proof of Theorem C 187
15. Complements and further questions 189
15.1. Comparison to the Siegel–Bombieri–Chudnovsky theory 189
15.2. Integral holonomic modules 193
15.3. Quantitative aspects of linear independence 196
15.4. The structure ring 196
15.5. Algorithmic Questions 197
15.6. The Gelfond–Schnirelman topic 198
15.7. A historical note and acknowledgments 199
Appendix A. Choosing a contour 199
A.1. Preliminaries on Lunes 200
A.2. Gobbles 201
A.3. Slits 202
A.4. Combining multiple slits and lunes 203
A.5. A contour for the _L_ (2 _, χ−_ 3) problem 205
A.6. A contour for the logarithm problem 205
Appendix B. A dynamic box principle 206
B.1. Evaluation module 207
B.2. Box principle 208
B.3. Diophantine analysis of the lowest order coefficient 209
References 210


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 3


1. Introduction


1.1. **Dirichlet** _L_ **-values.** The values of the Riemann zeta function _ζ_ ( _k_ ) for positive
integers _k_, and more generally the Dirichlet _L_ -values



_L_ ( _k, χ_ ) =



_∞_



_n_ =1



_χ_ ( _n_ )

_n_ _[k]_



for quadratic characters _χ_, have long been a source of interest to mathematicians.
Suppose that _χ_ is a primitive quadratic character of conductor _D_, where we use
the convention that the sign of _D_ is the sign of _χ_ ( _−_ 1). Starting with work of
Euler [Eul1735] and Dirichlet [Dir1837] (or even far before that in the special case
of _D_ = _−_ 4 and _k_ = 1 [Roy90]), we know that, for positive integers _k_ :



_π_ _[k]_ _·_



_√_


_√_



(1.1.1)



_L_ ( _k, χ_ ) _∈_








_π_ _[k]_ _·_ _D ·_ **Q** _[×]_ _,_ _k_ even and _χ_ ( _−_ 1) = 1 _,_

_√_

_π_ _[k]_ _·_ _−D ·_ **Q** _[×]_ _,_ _k_ odd and _χ_ ( _−_ 1) = _−_



_π_ _[k]_ _·_ _−D ·_ **Q** _[×]_ _,_ _k_ odd and _χ_ ( _−_ 1) = _−_ 1 _,_

_√_




_,_ _k_ = 1, _χ_ ( _−_ 1) = 1, and _D_ = 1 _._







_D_ log




_|_ **Q**



~~_×_~~
_|_ ∖ _{_ 1 _}_



Combined with Lindemann’s theorem [Lin1882] that _π_ is transcendental and Weierstrass’s extension [Wei1885] to the transcendence of the natural logarithms of algebraic numbers other than 0 or 1, one knows all of these values to be transcendental.
The remaining _L_ -values are far less well understood. Indeed, in the (approximately) last 140 years since [Wei1885] only a _single_ further explicit number _L_ ( _k, χ_ )
has been shown to be irrational, namely Ap´ery’s unexpected 1978 proof that _ζ_ (3)
is irrational [Ape79, vdP79, Coh78]. In this paper, we establish the irrationality
of a new _L_ -value _L_ ( _k, χ_ ); in some sense the “simplest” open case corresponding
to _k_ = 2 and the character _χ_ = _χ−_ 3 of smallest possible conductor:


**Theorem** **A.** _The_ _period_



_L_ (2 _, χ−_ 3) =



_∞_



_n_ =0




- 1 1
(3 _n_ + 1) [2] _[−]_ (3 _n_ + 2) [2]




= 0 _._ 7813024128964862968 _. . ._



_dxdy_   - 1
_y_ (1 + _x_ + _x_ [2] ) [=] _[ −]_ 0



=



��


1 _≥y≥x≥_ 0



log( _x_ ) _dx_
1 + _x_ + _x_ [2]



_is_ _irrational._ _More_ _generally,_ _the_ _three_ _periods_ 1 _, π_ [2] _, L_ (2 _, χ−_ 3) _are_ _linearly_ _indepen-_
_dent_ _over_ **Q** _._


The formula above exhibits _L_ (2 _, χ−_ 3) as a period in the sense of Kontsevich–
Zagier [KZ01]. There are a panoply of other more complicated expressions for
_L_ (2 _, χ−_ 3) as an integral, or an infinite sum, for example, the following sum of
hypergeometric type ([HPHP11, §3]):



_n_ [3]



_L_ (2 _, χ−_ 3) = [1]

27



_∞_



_n_ =1



(4 _−_ 15 _n_ )( _−_ 27) _[n]_




- _[,]_



�2 _n_ �2�3 _n_

_n_ _n_



or, more serendipitously, in terms of the sum of the inverse squares of the entries
greater than one in Pascal’s triangle [Sta23]:



_L_ (2 _, χ−_ 3) = _−_ [1]




 3 [+]



1

- _n_ �2 _[.]_

_m_



1

- _n_

_m_



_n>m>_ 0


4 F. CALEGARI, V. DIMITROV, AND Y. TANG



The constant 3 3 _L_ (2 _, χ−_ 3) _/_ 4 = Im(Li2( _e_ _[πi/]_ [3] )) = [3] 2 _[·]_ [Im(Li][2][(] _[e]_ [2] _[πi/]_ [3][)) = 1] _[.]_ [014941] _[ . . .]_

is the volume of the regular ideal hyperbolic tetrahedron (the one of the maximal
volume), and is also the volume of the non-compact hyperbolic manifold with minimal volume [Ada87] (the Gieseking manifold, whose orientable double cover is the
complement of the figure 8 knot [Thu97]). It is an open problem to show that
the volumes of hyperbolic 3-manifolds are not all rationally related (see [Thu82,
Problem 23], and [Mil82, Mil83]). While our result does not have any direct implications for this question, it is the first unconditional result to make contact with the
arithmetic nature of these volumes. Another appearance of _L_ (2 _, χ−_ 3) is in Smyth’s
formula [BZ20, Prop. 3.4]



The constant 3



_√_



_√_
3



3  - 1
4 _π_ _[L]_ [(2] _[, χ][−]_ [3][) =] _[ m]_ [(1 +] _[ x]_ [ +] _[ y]_ [) :=]




- 1

log _|_ 1 + _e_ [2] _[πis]_ + _e_ [2] _[πit]_ _| ds dt_ (1.1.2)
0



0



linking _L_ (2 _, χ−_ 3) to the _Mahler_ _measure_ of the simplest essentially bivariate polynomial 1 + _x_ + _y_, or equivalently in the language of Diophantine and Arakelov
geometry [Phi91, BGS94], to the canonical height of the subvariety 1 + _x_ + _y_ = 0
of the linear algebraic torus **G** [2] _m_ [.] [Unfortunately,] [while] [the] [nonvanishing] [Mahler]

measures of the integer univariate polynomials are all known to be transcendental
by the Hermite–Lindemann–Weierstrass theorem [Her1874, Lin1882, Wei1885], our
result has no direct bearing on the conjectured irrationality of any such canonical
heights! (We do, incidentally, also prove the irrationality of the Mahler measure of
the _rational_ coefficients bivariate polynomial (1+ _x_ + _y_ ) [4] _/_ 3, which is not a canonical
height. This is in Theorem 2.11.17.)



An immediate consequence of Theorem A is the irrationality of the following



values of the “trigamma” function _ψ_ 1( _z_ ) =



_∞_




_n_ =0



1
( _z_ + _n_ ) [2] [=] _[ ζ]_ [(2] _[, z]_ [):]



**Corollary** **B.** _The_ _following_ _numbers_ _are_ _irrational:_




_−_ 3)

+ [2] _[π]_ [2]
2 27



1 1 _L_ (2 _, χ−_ 3)

[1] [1]
1 [2] [+] 4 [2] [+] 7 [2] [+] 10 [2] [+] _[ . . .]_ [ =] 2



27 _[,]_



1 1

[1] [1] _[−]_ _[L]_ [(2] _[, χ][−]_ [3][)] + [2] _[π]_ [2]
2 [2] [+] 5 [2] [+] 8 [2] [+] 11 [2] [+] _[ . . .]_ [ =] 2 27 _[,]_



1 1 1 5 _L_ (2 _, χ−_ 3)

[1] + _[π]_ [2]
1 [2] [+] 7 [2] [+] 13 [2] [+] 19 [2] [+] _[ . . .]_ [ =] 8 18 _[,]_



1 1 1 1

_[−]_ [5] _[L]_ [(2] _[, χ][−]_ [3][)] + _[π]_ [2]
5 [2] [+] 11 [2] [+] 17 [2] [+] 23 [2] [+] _[ . . .]_ [ =] 8 18 _[.]_



Note that since _ψ_ 1( _x_ + 1) _−_ _ψ_ 1( _x_ ) + 1 _/x_ [2] = 0, it also follows from Theorem A
(together with the fact that _ψ_ 1(1) = _π_ [2] _/_ 6 and _ψ_ 1(1 _/_ 2) = _π_ [2] _/_ 2) that _ψ_ 1( _n/_ 6) is
irrational for any _n ∈_ **N** _>_ 0. These are the first new irrationality results for _ψ_ 1 since
Legendre’s proof in 1794 [Leg1794] that _π_ [2] is irrational!

As another application of what turns out to be exactly the same argument, we
also prove the following irrationality result for certain products of two logarithms
(see Theorem 14.0.1 in § 14).



1
��� _<_ 10 [6] _[.]_ _[Then]_



**Theorem** **C.** _Let_ _m, n ∈_ **Z** ∖ _{−_ 1 _,_ 0 _}_ _be_ _integers_ _such_ _that_



��� _mn_ _[−]_ [1]




log




1 + [1]
_n_







log




1 + [1]
_m_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 5


_is_ _irrational._ _Moreover,_ _for_ _m_ = _n,_ _the_ _following_ _are_ _linearly_ _independent_ _over_ **Q** _:_




1 + [1]
_n_




_,_ log




1 + [1]
_m_




log




1 + [1]
_n_




_._



1 _,_ log




1 + [1]
_m_




_,_ log



1.2. **Comparisons** **to** **the** **work** **of** **Ap´ery.** Ap´ery’s proof [vdP79] consisted of
finding an explicit sequence of rational approximations which converged “sufficiently
quickly” to _ζ_ (3) to prove that _ζ_ (3) is irrational. Ever since Ap´ery’s result, considerable effort has been expended in searching for analogous sequences which demonstrate the irrationality of other _L_ -values _L_ ( _k, χ_ ) beyond those of the form (1.1.1).
Unfortunately, despite enormous efforts, no such sequences have ever been found. [1]

In particular, in this paper, we do _not_ find (directly) any new convergent sequences
to _L_ (2 _, χ−_ 3). Instead, we show how one can exploit the arithmetic nature of _known_
approximations (found by Ap´ery and others) in a more subtle way using both
methods from transcendental number theory and complex analysis.

In order to introduce our main idea, we begin with an exposition and then a
reformulation of some of the key features of Ap´ery’s proof. The first remark to
make is that Ap´ery’s proof uses very little number theory; indeed the only number
theoretic input is a (weak form) of the prime number theorem and the following
elementary lemma:


**Lemma** **1.2.1.** _If_ _there_ _is_ _a_ _δ_ _>_ 0 _and_ _a_ _sequence_ _of_ _rational_ _numbers_ _pn/qn_ = _β_
_with_ _qn_ _→∞_ _such_ _that_



_pn_
_β −_
���� _qn_



1
_<_
���� _qn_ [1+] _[δ]_



_n_ = 1 _,_ 2 _, . . .,_



_then_ _β_ _is_ _irrational._



This lemma is true even with the weaker hypothesis that _|β −_ _pn/qn|_ = _o_ (1 _/qn_ ).
Ap´ery writes down a pair of power series _A_ ( _x_ ) _, B_ ( _x_ ) _∈_ **Q** _x_ and the linear combination - 


_x_ _[n]_ ( _bn −_ _ζ_ (3) _an_ ) _._



_P_ ( _x_ ) = _B_ ( _x_ ) _−_ _ζ_ (3) _A_ ( _x_ ) =



_∞_




_n_ =0

The coefficients _an_ and _bn_ are rational numbers, and more precisely:


_an_ _∈_ **Z** _,_ [1 _,_ 2 _,_ 3 _, . . ., n_ ] [3] _bn_ _∈_ **Z** _._


Here and throughout our paper, we follow the conventional notation [1 _,_ 2 _, . . ., n_ ]
for the lowest common multiple of the first _n_ integers. The prime number theorem
determines the growth rate of these denominators:


log[1 _,_ 2 _,_ 3 _, . . ., n_ ] = _n_ + _o_ ( _n_ ) _._


At the same time, Ap´ery proves that _A_ ( _x_ ) (and _B_ ( _x_ )) have radius of conver
_√_ _√_

gence ( 2 _−_ 1) [4] whereas _P_ ( _x_ ) has radius of convergence exactly ( 2 + 1) [4] . Now



_√_



_√_
2 _−_ 1) [4] whereas _P_ ( _x_ ) has radius of convergence exactly (



gence ( 2 _−_ 1) [4] whereas _P_ ( _x_ ) has radius of convergence exactly ( 2 + 1) [4] . Now

one exploits the inequality



_√_
4 log(



2 + 1) _>_ 3 (1.2.2)



1One significant step which is not directly related to the irrationality of specific _L_ -values is the
theorem of Ball and Rivoal [Riv00, BR01] that infinitely many odd zeta values are irrational. One
refinement by Zudilin [Zud01] proves that at least one of the values _ζ_ (5), _ζ_ (7), _ζ_ (9) and _ζ_ (11) is
irrational.


6 F. CALEGARI, V. DIMITROV, AND Y. TANG


to deduce, by Lemma 1.2.1 with _pn/qn_ = _bn/an_ and



_√_



2 + 1) _−_ 3

[4 log(] ~~_√_~~

4 log( 2 + 1) + 3



_δ_ = [4 log(]



2 + 1) + 3 _[,]_



that _ζ_ (3) _∈/_ **Q** .

There are a number of other situations where one can construct functions _A_ ( _x_ ),
_B_ ( _x_ ) of a similar flavour so that a particular linear combination _P_ ( _x_ ) = _B_ ( _x_ ) _−_
_ηA_ ( _x_ ) has extra convergence properties, and where _η_ = _L_ ( _k, χ_ ) turns out to be
the unique complex number characterized in this way. But the analogous inequality (1.2.2) always seems to fail, [2] and one can draw no consequences about the
arithmetic of the corresponding _L_ -value. (For one particularly interesting study of
sequences of the form considered by Ap´ery, see [Zag09]. In our proof of Theorem A,
we will make a central use of some of the sequences (re-)discovered by Zagier in his
search.)

The starting point of our investigation is that, even when the analogue of (1.2.2)
fails as it usually does, the functions _P_ ( _x_ ) arising in these constructions have more
structure which has not previously been exploited. Ap´ery’s functions _A_ ( _x_ ) and _B_ ( _x_ )
turn out to satisfy a linear ordinary differential equation (ODE) with coefficients

_√_

in **Z** [ _x_ ] which only has (regular) singular points at _x_ = 0, _∞_, and ( 2 _±_ 1) [4] . The



_√_



in **Z** [ _x_ ] which only has (regular) singular points at _x_ = 0, _∞_, and ( 2 _±_ 1) [4] . The

function _P_ ( _x_ ) arises as the unique (up to scalar) linear combination of the two
dimensional space of solutions to this ODE which are holomorphic at 0 with the

_√_

additional property that it is also holomorphic at ( 2 _−_ 1) [4] . This implies that _P_ ( _x_ ),



_√_



additional property that it is also holomorphic at ( 2 _−_ 1) [4] . This implies that _P_ ( _x_ ),

_√_

for example, is not merely holomorphic on the disc of radius ( 2+1) [4], but extends



_√_



for example, is not merely holomorphic on the disc of radius ( 2+1) [4], but extends

_√_

to a holomorphic function on all of **C** ∖ [( 2 + 1) [4] _, ∞_ ), or (more relevantly for our



_√_



to a holomorphic function on all of **C** ∖ [( 2 + 1) [4] _, ∞_ ), or (more relevantly for our

ultimate purposes, but less important for the introduction) to a function on the
universal cover of



_√_



_√_
2 _−_ 1) [4] _,_ (



2 + 1) [4] _, ∞}_



**P** [1] ∖ _{_ 0 _,_ (



_√_



which is holomorphic at _x_ = 0 and overconverges beyond the first singularity ( 2 _−_

_√_
1) [4] . All Ap´ery uses is that _P_ ( _x_ ) is holomorphic on the disc of radius ( 2 + 1) [4] .



which is holomorphic at _x_ = 0 and overconverges beyond the first singularity (



1) [4] . All Ap´ery uses is that _P_ ( _x_ ) is holomorphic on the disc of radius ( 2 + 1) [4] .

Now imagine an analogous situation where _A_ ( _x_ ) and _B_ ( _x_ ) are holomorphic
(at _x_ = 0) solutions to an ODE [3] with regular singular points at 0, _∞_ and a pair
of real numbers 0 _<_ _α_ _<_ _β_, and _P_ ( _x_ ) = _A_ ( _x_ ) _−_ _ηB_ ( _x_ ) is a linear combination
which is also holomorphic at _α_, but whose analytic continuation has a singularity
at _β_ and does not analytically continue to a meromorphic function at _x_ = _β_ . But
now suppose - taking into account the denominators of _an_ and _bn_ - that the
constant _β_ is not large enough to imply that the corresponding convergents _pn/qn_
satisfy Lemma 1.2.1. Is there a way to exploit the fact that not only is _P_ ( _x_ ) a
holomorphic function on the disc of radius _β_, but also extends to a holomorphic
function on **C** ∖ [ _β, ∞_ ) and on the universal cover of **P** [1] ∖ _{_ 0 _, α, β, ∞}_ ?

To make things simpler (too simple, in fact  - we will return to the issue of
the necessity of denominators), let us momentarily suppose that the _an_ and _bn_ are
actually integers. To run Ap´ery’s proof scheme via Lemma 1.2.1, it then would
have sufficed that _β_ _>_ 1. Lemma 1.2.1 in this case has the following alternate
formulation:


2except in one notable example found by Ap´ery himself with _η_ = _ζ_ (2).
3By this we mean: a _linear_ ODE over **Q** ( _x_ ), as always in this paper.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 7


**Lemma** **1.2.3** (Simple Lemma) **.** _An_ _integer_ _power_ _series_ _in_ **Z** _x_ _that_ _defines_ _a_
_holomorphic_ _function_ _on_ _the_ _disc_ _|x| < R_ _of_ _a_ _radius_ _R >_ 1 _is_ _a_ - _polynomial._ 

In our running example, if _β_ _<_ 1, we can deduce nothing from Lemma 1.2.3,
but we can still derive that _P_ ( _x_ ) is holomorphic on **C** ∖ [ _β, ∞_ ). There is an entire
subject devoted to more subtle extensions of Lemma 1.2.3, beginning with the
Theorem of Borel–P´olya [Ami75, Chapter 5], which allows one to make conclusions
about _P_ ( _x_ ) _∈_ **Z** _x_ from weaker analytic hypotheses than simply converging on
a disc of sufficiently� - large radius. We recall (a special case of) this theorem now.
If Ω _⊂_ **C** is a simply connected open region containing 0, then, from the Riemann
mapping theorem, there exists a biholomorphic map _φ_ : **D** _→_ Ωwith _φ_ (0) = 0.
The map _φ_ is unique up to biholomorphisms of the unit disc fixing 0, which are all
given by rotations. In particular, the invariant _|φ_ _[′]_ (0) _|_ does not depend on the choice
of _φ_, and (by definition) is equal to the conformal radius _ρ_ (Ω _,_ 0) of Ωat 0. The
conformal radius of the disc **D** _R_ = _D_ (0 _, R_ ) is equal to _R_ (via the map _φ_ ( _z_ ) = _Rz_ ),
but the conformal radius of any other Ωis strictly larger than the radius of the
largest disc contained in Ωand centered at _z_ = 0. We have:


**Theorem** **1.2.4** (Borel–P´olya, [P´ol1923]) **.** _A_ _power_ _series_ _P_ ( _x_ ) _∈_ **Z** _x_ _that_ _con-_
_tinues_ _analytically_ _to_ _a_ _simply_ _connected_ _open_ _region_ 0 _∈_ Ω _⊂_ **C** - _of_ - _conformal_
_radius_ _ρ_ (Ω _,_ 0) = _|φ_ _[′]_ (0) _| >_ 1 _is_ _necessarily_ _a_ _rational_ _function:_ _P_ ( _x_ ) _∈_ **Q** ( _x_ ) _._


For example, the biholomorphic map


4 _βz_
_φ_ : **D** _→_ **C** ∖ [ _β, ∞_ ) _,_ _z_ _�→_
(1 + _z_ ) [2]


shows that **C** ∖ [ _β, ∞_ ) has conformal radius _|φ_ _[′]_ (0) _|_ = 4 _β_ . It follows from Theorem 1.2.4 in our imagined example above that _P_ ( _x_ ) is a rational function as soon
as 4 _β_ _>_ 1, contradicting the assumption that _P_ ( _x_ ) was not meromorphic at _β_,
and implying that _η_ is irrational. This is already clearly an improvement on the
condition that _β_ _>_ 1. (The basic idea for this special case of P´olya’s theorem is
sketched in Remark 1.2.5 at the end of this introduction.)

Even beyond Theorem 1.2.4 (as we shall discuss in Section 2 below), there are
algebraicity theorems of Andr´e and others with even weaker hypotheses that allow
one to deduce that _P_ ( _x_ ) is algebraic over **Q** ( _x_ ) (see [And04, And89] and [CDT21]),
which can often be ruled out directly in practice for any particular _P_ ( _x_ ).

The main thrust of our paper is in adapting and honing up the methods of Borel,
P´olya, and Andr´e to fit into the Ap´ery irrationality proofs context. The algebraicity
criteria as such do not apply, because the power series _A_ ( _x_ ) and _B_ ( _x_ ) of relevance
to Ap´ery style proofs never (both) have integral coefficients. And indeed, when
one introduces denominators (even of some controlled flavour), it turns out that
algebraicity is no longer the right property to consider. To begin with, a theorem
of Eisenstein [BG06, §11.4] states that the power series expansion of any algebraic
functionthe pointinof **Q** view( _x_ ) _∩_ of **Q** the� _x_ - varioushas **Z** [1 _/S_ proofs] coefficientsof Borel’sfortheoremsome _S_ (and _∈_ **N** its _>_ 0.variations),But from
if _P_ ( _x_ ) _∈_ **Z** _x_, then so too are all of its powers; but if _P_ ( _x_ ) has denominators,
then the powers� - of _P_ ( _x_ ) typically have _worse_ denominators. An example to keep
in mind is




_−_ log(1 _−_ _x_ ) =



_∞_




_n_ =1



_x_ _[n]_

_n_ _[.]_


8 F. CALEGARI, V. DIMITROV, AND Y. TANG


This function has the property that multiplication by [1 _,_ 2 _,_ 3 _, . . ., n_ ] (of order _e_ _[n]_ )
simultaneously clears the denominators of the first _n_ coefficients. But in order to
clear the denominators of the first _n_ coefficients of log _[m]_ (1 _−_ _x_ ), one has to multiply
by a denominator of order




1 + [1] [1]
2 [+] _[ . . .]_ [ +] _m_




- + _o_ ( _n_ ) _._




[1 _,_ 2 _, . . ., n_ ] _×_ [1 _, . . ., n/_ 2] _×· · ·×_ [1 _, . . ., n/m_ ] = exp




_n_



Here and throughout the paper by [1 _,_ 2 _,_ 3 _, . . ., bn_ ] for _b_ _∈_ **R** _[>]_ [0] we mean by abuse
of notation [1 _,_ 2 _,_ 3 _, . . ., ⌊bn⌋_ ]. On the other hand, _differentiation_ does preserve the
property of controlled denominator growth. Hence, instead of an algebraicity theorem, one should expect an _arithmetic_ _holonomy_ bound, where one bounds the
dimension of a **Q** ( _x_ )-vector space generated by functions with certain denominator
growth and analytic properties, and which is closed under differentiation. This in
particular implies that, in the appropriate generalization of the Borel–P´olya conditions, the _solutions_ - a precise formulation is given by Corollary 2.6.1, to be
discussed in detail in the next section - are _G_ -functions in the sense of Siegel
(see [Zan14] and [DGS94, §VIII.1], see also Definition 15.1.1). Moreover, one can
hope to give a - good enough - explicit bound on the order of the _G_ -function
(that is, the rank of the **Q** ( _x_ )-module generated by _G_ and its derivatives), which

- in a given situation - contradicts the structure of some explicit approximation
function _P_ ( _x_ ) = _B_ ( _x_ ) _−_ _ηA_ ( _x_ ). When this is achieved, the ultimate contradiction
is in the supposition that _P_ ( _x_ ) _∈_ **Q** _x_, that is that _η_ _∈_ **Q** .

These arithmetic holonomy bounds are ultimately the main concern of this paper,�  and we take up a detailed introduction to them in our next section § 2.



**Remark** **1.2.5.** In a very special case, a hint in this direction has been previously proposed (although without any application to a new irrationality proof) by
Zudilin [Zud17], who isolated a condition on the linear forms _cn_ = _bn −_ _ηan_ which
implies an analytic continuation of the generating function _P_ ( _x_ ) = [�] _n_ _[∞]_ =0 _[c][n][x][n]_ [to a]

slit plane **C** ∖[ _β, ∞_ ). Whereas Ap´ery’s use of the convergence radius focused on the
decay rate _β_ _[−][n]_ [+] _[o]_ [(] _[n]_ [)] of the coefficients _cn_, Zudilin highlights the improved decay rate
(4 _β_ ) _[−][n]_ [2][+] _[o]_ [(] _[n]_ [2][)] of the sequence of _Hankel_ _determinants_ det( _ci_ + _j_ ) _[n]_ _i,j_ =0 [;] [this] [is] [indeed]

a well-known consequence [P´ol28, Pom69] of the analyticity of _P_ ( _x_ ) on **C** ∖ [ _β, ∞_ ).
The latter is in fact closely linked to the proof of Theorem 1.2.4 in this particular
case of Ω= **C** ∖ [ _β, ∞_ ) with _β_ _>_ 1 _/_ 4: if all _cn_ _∈_ **Z**, the Hankel determinants are
also rational integers, therefore they vanish from some point onward if they decay
at an exponential rate smaller than one, and finally this means _P_ ( _x_ ) _∈_ **Q** ( _x_ ) by
the rationality criterion of Kronecker. Quantifying the denominator of the Hankel
determinant in the case _cn_ _∈_ **Q** leads as well to Zudilin’s determinantal criterion
for _η_ _∈/_ **Q** . See § 2.7.7 for a precise formulation and a generalization. _△_


**Remark** **1.2.6** (A remark on exposition) **.** We take the point of view that the
readership of this paper might include mathematicians not familiar with either the
details of our previous paper [CDT21] or the methods of Diophantine analysis more
broadly. At the risk of interrupting the flow of the exposition, we have included
a number of expositional asides denoted by “basic remarks” throughout the paper
which are intended to help orient the reader less familiar with this material; the
expert should feel free to skip over these.


**Remark** **1.2.7** (A remark on notation) **.** We shall use **N** = _{_ 0 _,_ 1 _,_ 2 _, . . .}_ to denote
the natural numbers with zero, and **N** _>_ 0 to denote the positive integers. Depending


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 9


on the context, **P** [1] will signify either a scheme isomorphic to Proj **Z** [ _T_ 0 _, T_ 1] (the
projective line over **Z** ), or the complex manifold **P** [1] ( **C** ) of its **C** -valued points
(the Riemann sphere with coordinate _z_ := _T_ 0 _/T_ 1, elsewhere commonly denoted **C** [�]
or **CP** [1] ). A similar ambiguity is adopted for the modular stacks _Y_ 0(2) and _Y_ (2).
The complex disc _D_ (0 _, R_ ) of radius _R_ _∈_ (0 _, ∞_ ] in the relevant coordinate (always
clear by the context, but most frequently denoted _z_ ) will be denoted by **D** _R_, and
we shall write **D** := **D** 1 for the unit radius disc and **D** for its closure in **C** . The
unit circle _∂_ **D** = _{e_ [2] _[πiθ]_ : _θ_ _∈_ [0 _,_ 1] _}_ is denoted **T** and its uniform measure _dθ_ is
denoted _µ_ Haar. For a connected complex manifold _M_, we shall denote by _O_ ( _M_ ) and
_M_ ( _M_ ), respectively, the ring of holomorphic functions the field of meromorphic
functions on _M_ . The notation _O_ ( **D** ) and _M_ ( **D** ) is used for the corresponding
functions on some unspecified open neighborhood of the closed unit disc **D** _⊂_ **C** .
Throughout our paper, we will usually write _q_ := _e_ _[πiτ]_ for _τ_ belonging to the upper
half plane **H**, although we will occasionally write _q_ = _e_ [2] _[πiτ]_ . (As noted in [CDT21],
this is forced upon us by historical convention, but we always use the first choice
unless explicitly stated otherwise.) By a mild and harmless notational abuse, the
_modular_ _lambda_ _function_



_∞_



_n_ =1




- 1 + _q_ 2 _n_

1 + _q_ [2] _[n][−]_ [1]



�4

_q_ _[n]_ [2] _[/]_ [4]


�4 = 16 _q_



�8
: **H** _→_ **C** ∖ _{_ 0 _,_ 1 _},_ _{q_ = 0 _} �→_ 0



_λ_ ( _q_ ) :=



��


_n∈_ 1+2 **Z**





 

_n∈_ 2 **Z**



_q_ _[n]_ [2] _[/]_ [4]



(1.2.8)
will be written in the cusp-filling coordinate _q_ _∈_ **D** := _{|q|_ _<_ 1 _}_ rather than
_τ_ = log( _q_ ) _/_ ( _πi_ ). The letter _e_ is generally reserved for the Euler constant _e_ _≈_
2 _._ 718281. Finally, we admit a minor notational abuse by adopting the convention
of writing _X_ ∖ _{A, B}_ := _X_ ∖ ( _A ∪_ _B_ ) for any subsets _A_ and _B_ of a set _X_ .


1.3. **The** **paths** **to** **Theorems** **A** **and** **C,** **and** **an** **outline** **of** **the** **paper.** The
following leitfaden (Figure 1.3.0) gives in summary the logical structure of our
paper. Here the pair of dotted lines indicates that there are two alternate paths
to Theorems A and C, either through § 6 (by multivariable methods, based on
measure concentration) or § 7 (by single variable methods, based on some Arakelov
theory and Bost’s inequality on evaluation heights). We also omit § B, which is
most closely related (though there is no dependency in either direction) to § 7.
There could be some (modest) economy if we restricted ourselves to the shortest
possible proof of Theorem A. However, with a view to both future developments
and applications, we felt it was better to include all these new ideas. In many
ways this reflects our experience with our previous paper [CDT21] which included
three proofs of the main holonomicity theorem [CDT21, Theorem 2.0.1]. One of the
referees of that paper recommended removing one particular proof of this theorem
whose ideas subsequently proved essential for the advances in this paper.


We now very briefly outline the paper. Section § 2 is mainly introductory, although §§ 2.5–2.11 present a basic form of our main results (which will not be
proved until § 6) together with some applications, and §§ 2.12–2.13 outlines our
approach to proving holonomy bounds, which is followed up in precise detail in § 3,


10 F. CALEGARI, V. DIMITROV, AND Y. TANG





§ 11



Theorem 2.5.1


§§ 2.7, 2.8, 2.10, 2.11



Theorem 7.0.1 Theorem 6.0.2 Theorem 7.1.6 § 12



§ A



Figure 1.3.0. Leitfaden: paths to Theorems A and C


with elements of functional transcendence theory. In § 3, we also include some
further exposition of related material in its proper historical context, intended to
help place our ideas into a broader context. In § 4, we collect some basic facts
concerning large deviations and the concentration of measure phenomenon in high
dimensions. In § 5, we introduce the idea (possibly counterintuitive in light of
the discussions in § 2) that it can sometimes be useful to integrate our putative
functions despite introducing new denominators. Also included are some technical
computations related to extra denominators arising from integrations, which follow
from the prime number theorem. In § 6, we prove our first main holonomy bound
Theorem 6.0.2. In § 7, based on the work of Bost and Charles [BC22], we prove our
second main holonomy bound (or more precisely, several closely related bounds)
using Bost’s slopes method framework. In particular, Theorem 7.0.1 is essentially
the bound of Bost–Charles in [BC22] incorporated with our treatment of denominators in § 6; Theorem 7.1.6 is a further improvement of Theorem 7.0.1 using the
convexity property of a growth characteristic function which is closely related to
the Bost–Charles bound and behaves similarly to a Nevanlinna characteristic function. In § 8, we unify our methods from §§ 6–7 and obtain, with an eye to future
applications, the sharpest holonomy bound in our paper. In sections §§ 9–12 we
return to a discussion of specific _templates_ (situations in which the denominator
types and singularities are fixed) in order to prepare for the application of our holonomy bounds to our main irrationality results. In § 9, we use the map of modular
curves _Y_ (2) _→_ _Y_ 0(2) to relate two templates over **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ and **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_,
respectively. In § 10, we discuss some _G_ -functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ with simple
denominator types (most of them well-known, but also one which was surprising
to us), and in § 11 we introduce certain local systems arising in [Zag09] which,
contingent on a hypothetical linear dependence of 1, _π_ [2], and _L_ (2 _, χ−_ 3), give rise
to more _G_ -functions. § 12 is concerned with proving the linear independence of all
these functions over **C** ( _x_ ). In §§ 13 and 14 we give the proofs of Theorems A and C
respectively, using some explicit computations which are explained in detail in § A.
(For a proof of Theorem C only, a number of subsections, including all of § 11, can


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 11


also be omitted.) Finally, the short § B is intended as a showcase of the basic proof
scheme, and can serve most particularly as an introduction to § 7.


2. The main arithmetic holonomy bound


We begin with a discussion of the dimension bounds in their simplest case.


2.1. **The** **algebraic** **case.** Our solution [CDT21] of the “unbounded denominators” conjecture was based on the following dimension upper estimate on a certain
**Q** ( _x_ )-linear space of algebraic functions. We called this type of result an _arithmetic_
_holonomy_ _bound_, and while our reason for this name remained obscure in [CDT21],
we hope it should be vindicated by our present paper where we treat more general
holonomic functions whose analytic continuations generate an infinite and nonsolvable monodromy group. Given a holomorphic mapping _φ_ : **D** _→_ **C** on some
neighborhood of the closed unit disc **D** _⊂_ **C** and taking _φ_ (0) = 0 with _|φ_ _[′]_ (0) _| >_ 1,
we established [CDT21, Theorem 2.1] the dimension upper bound



log [+] _|φ| µ_ Haar

(2.1.1)
log _|φ_ _[′]_ (0) _|_



dim **Q** ( _x_ ) _H_ ( _φ_ ) _≤_ _e ·_






**T**



on the **Q** ( _x_ )-linear span _H_ ( _φ_ ) of the **Z** _x_ formal power series _f_ ( _x_ ) whose pullback
_f_ ( _φ_ ( _z_ )) also converges on a neighborhood of� - **D** . Here **T** is the unit circle, log [+] _|x|_ is
defined to be max(0 _,_ log _|x|_ ), and _µ_ Haar is just the usual Haar measure on **T**, so that
the integral in the numerator can equally be written as �01 [max] �0 _,_ log _|φ_ ( _e_ [2] _[πit]_ ) _|_ - _dt_ .



on the **Q** ( _x_ )-linear span _H_ ( _φ_ ) of the **Z** _x_ formal power series _f_ ( _x_ ) whose pullback
_f_ ( _φ_ ( _z_ )) also converges on a neighborhood of� - **D** . Here **T** is the unit circle, log [+] _|x|_ is
defined to be max(0 _,_ log _|x|_ ), and _µ_ Haar is just the usual Haar measure on **T**, so that
the integral in the numerator can equally be written as �01 [max] �0 _,_ log _|φ_ ( _e_ [2] _[πit]_ ) _|_ - _dt_ .


**Basic Remark 2.1.2.** Suppose that _f_ ( _x_ ) is a power series which extends to a holomorphic function on a domain Ω _⊂_ **C** containing the origin, of conformal mapping
radius _ρ_ (Ω _,_ 0) _>_ 1. (See the beginning of § 2.7 for a precise definition of conformal mapping radius.) By definition, there consequently exists a biholomorphic
map _φ_ : **D** _→_ Ωwith _φ_ (0) = 0 and _|φ_ _[′]_ (0) _|_ = _ρ_ (Ω _,_ 0) _>_ 1. In turn, the holomorphy of _f_ ( _x_ ) on Ωmeans exactly that the pulled back power series _f_ ( _φ_ ( _z_ )) _∈_ **C** _z_
converges on **D** . The bound (2.1.1) then implies that the **Q** ( _x_ )-vector space gener-� ated by _f_ ( _x_ ) _∈_ **Z** _x_ _and_ _its_ _powers_ is finite dimensional (since the powers of _f_ ( _x_ )
also lie in _H_ ( _φ_ )),�and� thus _f_ ( _x_ ) is algebraic (of some explicitly bounded degree).
However, under these assumptions, one can already deduce the _rationality_ of _f_ ( _x_ )
from the Borel–P´olya Theorem 1.2.4. So the bound (2.1.1) is more interesting
when _φ_ is _not_ univalent. (We will eventually find that the Borel–P´olya theorem
too will be completely subsumed into holonomy bounds finer than (2.1.1), such as
the bound (2.2.4) below, which is due to Bost and Charles [BC22], and ultimately
our main new holonomy bound (2.5.4) in this paper.)

A non-univalent example is as follows. Suppose that _f_ ( _x_ ) _∈_ **Z** _x_ can be analytically continued on any path from 0 in **C** avoiding both 0 and�some� fixed real
number _α_ _>_ 0. For example, take _f_ ( _x_ ) = (1 _−_ 4 _x_ ) _[−]_ [1] _[/]_ [2] = [��][2] _n_ _[n]_ - _x_ _[n]_, and _α_ = 1 _/_ 4.



number _α_ _>_ 0. For example, take _f_ ( _x_ ) = (1 _−_ 4 _x_ ) _[−]_ [1] _[/]_ [2] = [��][2] _n_ _[n]_ - _x_ _[n]_, and _α_ = 1 _/_ 4.

Then one can take _φ_ to be any holomorphic function with _φ_ (0) = 0 but which has
no other preimages of either 0 or _α_ . One such function is


_φ_ ( _z_ ) = _αλ_ ( _z_ )


where _λ_ is the modular _λ_ function as given in (1.2.8). In this case, we have _|φ_ _[′]_ (0) _|_ =
16 _α_ . Hence, if _α_ _>_ 1 _/_ 16, we deduce that _f_ ( _x_ ) is algebraic (with some degree
explicitly bounded by (2.1.1) over **Q** ( _x_ )). This example is already due to Andr´e.



_n_


12 F. CALEGARI, V. DIMITROV, AND Y. TANG


The paper [CDT21] is concerned with the case when _α_ = 1 _/_ 16, where there are
infinitely many **Q** ( _x_ )-linearly independent algebraic examples including




_x_ _[n]_ =




1 + ~~_[√]_~~ 1 _−_ 16 _x_
;
2 _−_ 32 _x_



_f_ ( _x_ ) =



_∞_



_n_ =0



�4 _n_

2 _n_



but also the algebraicity fails without any additional hypothesis, as can be seen
from the hypergeometric example _f_ ( _x_ ) = [�] _n_ _[∞]_ =0 �2 _nn_ �2 _xn_, a case used in [And96]



from the hypergeometric example _f_ ( _x_ ) = [�] _n_ _[∞]_ =0 �2 _nn_ �2 _xn_, a case used in [And96]

and further discussed in [And04, Appendix A]. We refer any further discussion of
the algebraic case to [CDT21]. _△_


2.2. **Denominators.** For linear independence proofs, as suggested by the examples
in § 1, we need holonomy bounds on functions in **Q** _x_ rather than **Z** _x_ . Indeed,
the holonomic coefficients of interest — such as _η_ = _L_ - (2� _, χ−_ 3) as our primary focus� here - are conjecturally transcendental, and so any realization as numbers in a
period matrix must necessarily involve a local system with an infinite global monodromy group. On the other hand, if _P_ ( _x_ ) _∈_ **Z** _x_ lies in a holonomic module _H_ ( _φ_ )
attached to some _φ_ : **D** _→_ **C** with _φ_ (0) = 0 and� - _|φ_ _[′]_ (0) _|_ _>_ 1, then (as noted previously) it would follow that _P_ ( _x_ ) is algebraic. The _Grothendieck–Katz_ _p-curvature_
_conjecture_ [Kat72, And04] (proved by Katz in many of the cases that are of geometric origin) informally equates the infinitude of the global monodromy group of an
integrable connection with the nonvanishing of the _p-curvature operator_ - the local
obstruction to integrability modulo _p_ - for a positive density of the primes _p_ . But
we remind the reader that, even for an irreducible linear homogeneous ODE, a single **Z** [1 _/S_ ] _x_ solution does not imply vanishing of the _p_ -curvatures; rather, a _basis_
of **Z** [1 _/S_ ] _x_ - [1] _[/h]_ - solutions does. As an example, the function _A_ ( _x_ ) _∈_ **Z** _x_ in Ap´ery’s
argument�(discussed� in § 1) has integral coefficients but is not algebraic.� - To square
this example with the remarks about _P_ ( _x_ ) above, remember that the holonomy
bounds are never being applied to _A_ ( _x_ ) _∈_ **Z** _x_ itself, but rather to a (supposed
for the contradiction!) **Q** -linear combination� _P_ �( _x_ ) = _B_ ( _x_ ) _−_ _ηA_ ( _x_ ) of _A_ ( _x_ ) and
some other solution _B_ ( _x_ ) _∈_ **Q** _x_ of the same ODE. This second solution _B_ ( _x_ ) does
indeed have denominators involving� - infinitely many primes.

From [FR17], we have a conjectural [4] understanding of the denominator types
of Taylor series _P_ ( _x_ ) = _anx_ _[n]_ _∈_ **Q** _x_ arising from _G_ -functions: there should

[�]
exist _A ∈_ **N** _>_ 0, _b ∈_ **Q** _>_ 0, and _σ_ _∈_ **N** such� - that



_n_ =0



�2 _n_
_n_



2.2. **Denominators.** For linear independence proofs, as suggested by the examples
in § 1, we need holonomy bounds on functions in **Q** _x_ rather than **Z** _x_ . Indeed,
the holonomic coefficients of interest — such as _η_ = _L_ - (2� _, χ−_ 3) as our primary focus� here - are conjecturally transcendental, and so any realization as numbers in a
period matrix must necessarily involve a local system with an infinite global monodromy group. On the other hand, if _P_ ( _x_ ) _∈_ **Z** _x_ lies in a holonomic module _H_ ( _φ_ )
attached to some _φ_ : **D** _→_ **C** with _φ_ (0) = 0 and� - _|φ_ _[′]_ (0) _|_ _>_ 1, then (as noted previously) it would follow that _P_ ( _x_ ) is algebraic. The _Grothendieck–Katz_ _p-curvature_
_conjecture_ [Kat72, And04] (proved by Katz in many of the cases that are of geometric origin) informally equates the infinitude of the global monodromy group of an
integrable connection with the nonvanishing of the _p-curvature operator_ - the local
obstruction to integrability modulo _p_ - for a positive density of the primes _p_ . But
we remind the reader that, even for an irreducible linear homogeneous ODE, a single **Z** [1 _/S_ ] _x_ solution does not imply vanishing of the _p_ -curvatures; rather, a _basis_
of **Z** [1 _/S_ ] _x_ - [1] _[/h]_ - solutions does. As an example, the function _A_ ( _x_ ) _∈_ **Z** _x_ in Ap´ery’s
argument�(discussed� in § 1) has integral coefficients but is not algebraic.� - To square
this example with the remarks about _P_ ( _x_ ) above, remember that the holonomy
bounds are never being applied to _A_ ( _x_ ) _∈_ **Z** _x_ itself, but rather to a (supposed
for the contradiction!) **Q** -linear combination� _P_ �( _x_ ) = _B_ ( _x_ ) _−_ _ηA_ ( _x_ ) of _A_ ( _x_ ) and
some other solution _B_ ( _x_ ) _∈_ **Q** _x_ of the same ODE. This second solution _B_ ( _x_ ) does
indeed have denominators involving� - infinitely many primes.



_anA_ _[n]_ [+1] [1 _, . . ., bn_ ] _[σ]_ _∈_ **Z** _∀n ∈_ **N** ; (2.2.1)


here and throughout our paper (as noted previously in the introduction), [1 _, . . ., n_ ]
is used to denote the lowest common multiple of the first _⌊n⌋_ positive integers.

The most basic example is the _G_ -function log(1 _−_ _x_ ). It has the type (2.2.1)
with _A_ = 1, _b_ = 1, and _σ_ = 1, but that form can in this case clearly be improved:
only an _n_ is needed out of the [1 _, . . ., n_ ] clearance, in reflection of the fact that



log(1 _−_ _x_ ) =




- _dx_
_x −_ 1



4This is an unconditional theorem for the case of _G_ -functions that “arise from geometry,” based
on the existence of an _F_ -crystal structure at all but the finitely many primes of bad reduction,
cf. [And89, § V app.]. One can also be more precise: if _L_ ( _f_ ) = 0 for some nonzero _r_ [th] -order
Fuchsian operator having for _x_ = 0 local exponents rational numbers with denominators dividing _b_,
then the denominators form of _f_ may be taken as _A_ _[n]_ [+1] [1 _, . . ., bn_ + _b_ 0] _[r][−]_ [1] for some _A_ _∈_ **N** _>_ 0
and _b_ 0 _∈_ **Z** .


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 13


is an integral of an algebraic function. It turns out, cf. § 5, that it will ultimately
be important to exploit such refinements from integrals. In any case, the necessity
of at least the [1 _, . . ., bn_ ] denominators forces us to venture outside of the proper [5]

scope of the theory of formal-analytic arithmetic surfaces [Bos20, BC22].

With the presence of denominators, for given holomorphic _φ_ : **D** _→_ **C** and
parameters _b_ _∈_ **Q** _≥_ 0 and _σ_ _∈_ **N**, we define the _holonomic_ _module_ _H_ ( _φ_ ; _b_ ; _σ_ ) to be
the **Q** ( _x_ )-linear span of all the formal functions of the form



_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** _∀n ∈_ **N** (2.2.2)

[1 _, . . ., bn_ ] _[σ]_ _[∈]_ **[Q]** [�] _[x]_ [�] _[,]_



whose _φ_ -pullbacks _f_ ( _φ_ ( _z_ )) converge on **D** . The proofs in [CDT21, § 2] extend
routinely to establish a first result in this direction:







log [+] _|φ| µ_ Haar



dim **Q** ( _x_ ) _H_ ( _φ_ ; _b_ ; _σ_ ) _≤_ _e ·_



**T** _,_ (2.2.3)

log _|φ_ _[′]_ (0) _| −_ _τ_



where _τ_ := _bσ_ and we now assume that _φ_ has the _conformal_ _size_ _|φ_ _[′]_ (0) _| > e_ _[τ]_ .

Unfortunately, the holonomy bound (2.2.3), which worked nicely in the asymptotic framework of [CDT21] where the absolute numerical coefficient was immaterial, is now far too crude to prove the irrationality of _L_ (2 _, χ−_ 3). It is then of interest
to know the least possible value that may take the place of the constant _e_ in the
bound (2.2.3). Progress was made by Bost and Charles [BC22, Corollary 8.3.5]
who, in the original _σ_ = 0 case of [CDT21], established the finer bound by


��

**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._ (2.2.4)

log _|φ_ _[′]_ (0) _|_


In 2023, in response to our question about a similar dimension bound for the general holonomic modules _H_ ( _φ_ ; _b_ ; _σ_ ), Charles explained to us how their proof can be
directly generalized to obtain


��



dim **Q** ( _x_ ) _H_ ( _φ_ ; _b_ ; _σ_ ) _≤_



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._ (2.2.5)

log _|φ_ _[′]_ (0) _| −_ _bσ_



This in particular implies (see, for example, Corollary 8.1.14) that the coefficient
_e_ in (2.1.1) and (2.2.3) can be taken down to the better constant 2. Bost and
Charles’s work has been a major stimulus for our exploration of the applications to
irrationality. Inspired by [BC22], but going outside of their framework of formalanalytic arithmetic surfaces and incorporating an idea of Perelli and Zannier [PZ84],
we prove in § B the reduction _e_ ⇝ 2 in (2.2.3). In § 7, we carry this further based
on some of Bost and Charles’s results from [BC22] re-interpreted for analytic purposes into Bost’s prior method of evaluation heights, in order to generalize (2.2.4)
and (2.2.5) to incorporate a refined denominator term; see Theorem 2.5.1 for a
special case of our bounds from § 7. Our companion treatise [CDT24] of the irrationality of the 2-adic zeta value _ζ_ 2(5) explores these bounds in a wider context.


5A natural framework would be the construction and comparison of integrable connections
over formal-analytic arithmetic varieties and their algebraizations. We do not attempt to get into
such a concept in the present paper, apart from raising one specific finiteness problem in § 15.2,
but we do hope to turn to it on another occasion.


14 F. CALEGARI, V. DIMITROV, AND Y. TANG


2.3. **A** **preview** **of** **the** **various** **holonomy** **bounds.** The core of our present
paper consists of refined holonomy bounds that improve (2.2.5) and unify the proof
methods behind (2.2.3) and (2.2.4). One aspect of these bounds is to improve the
_τ_ = _bσ_ term in (2.2.3); here the high-dimensional methods ultimately yield a more
precise information, although the difference is invisible to all our applications in this
paper. The other aspect is to carry out a more refined complex analytic estimate
(see § 2.13.10 and § 2.13.13 for a summary of ideas) to further improve the double
integral in (2.2.4); here the improvements are the same in the single variable as in
the high-dimensional treatments. One technical novelty is a probabilistic input from
large deviations theory which accommodates the _e_ ⇝ 2 lowering in (2.1.1) even in
the elementary multivariable framework of our original analysis in [CDT21, § 2].
This is established through a Diophantine approximation argument in _d_ auxiliary
variables, and the point of achieving the _e_ ⇝ 2 coefficient improvement in precisely
this way is that the high-dimensional geometric features of the _d →∞_ asymptotic
make an additional room for further independent improvements. The sharpest
holonomy bound (Theorem 8.0.1) that we have in this paper is a product of the
measure concentration feature in the high-dimensional evaluation module.

For the applications in this paper, including Theorems A and C, the finest improvement concerning the general denominators does not make a difference. We
have two general simplified lines to these theorems. One is via Theorem 6.0.2 using
the high-dimensional techniques in a basic Siegel lemma framework, but another
is via Theorem 7.0.1 and alternatively Theorem 7.1.13 using single variable methods. (See § 1.3 for more details on the dependencies between different sections of
this paper, and the various paths to Theorems A and C.) For the application to
Theorem A, Theorem 7.0.1 gives the weakest passable bound (sufficient by only a
narrow margin) compared to these two other theorems; while its “convexity refinement,” Theorem 7.1.10, gives a stronger bound than either of them. The proof of
Theorem 7.0.1 is a direct combination of the work of Bost and Charles, together
with our improvement of the _τ_ = _bσ_ term in a relatively simple setting (see Theorem 2.5.1; this simple setting allows us to get the optimal improvement of _τ_ even
without a high dimensional method), and a computation in § 5 to accommodate
added powers of _n_ in the denominator types (7.0.1).

To get the stronger bounds that handle Theorem A by a more comfortable
margin, we use more refined complex analytic estimates to prove Theorems 6.0.2
and 7.1.6. In the case of the former, the large deviations input is used not only
to reach the improvement of the denominators rate term _τ_, but also to obtain a
replacement of the Bost–Charles double integral by a more elementary _rearrange-_
_ment_ _integral_ [6] which we introduce in § 2.4; the proofs here are fully independent
of [BC22]. On the other hand, based on [BC22] and Theorem 7.0.1, we undertake
a closer study of the optimal archimedean estimates for the heights of the evaluation maps in Bost’s slopes framework, and employ these improvements to prove
Theorem 7.1.6. This is what we dub the _improvement_ _from_ _convexity_, a choice
of terminology that refers to a classical theorem in the value distribution theory


6A _rearrangement_ _integral_ here refers to a more general set of functions than the log _|φ|_ in
the integrand of �01 [2] _[t][ ·]_ [ (log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [.] [The] [latter,] [as] [we] [will] [see] [in] [§] [8.1][,] [is] [larger] [than] [the]

Bost–Charles double integral. In general, we replace the _φ_ inside this integrand by a piecewise
weighted combination of the functions _z_ _�→_ _φ_ ( _rz_ ), using a suitable set of radii _r_ that facilitate our
refined complex analytic estimate.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 15


of meromorphic functions: the Nevanlinna characteristic _T_ ( _r, φ_ ) of a meromorphic
function _φ_ is a convex increasing function of log _r_ . Further, if we choose a certain
heuristically optimal Hermitian structure on the evaluation module of auxiliary
polynomials, the argument of Theorem 7.1.6 leads to a heuristically optimal bound
which we formulate as Theorem 7.6.4, still using single variable methods. In the
basic denominators capping such as we introduce already in Theorem 2.5.1 further
down in this introduction, Theorem 7.6.4 is the same as Theorem 8.0.1 (cf. Remark 8.0.6), and we expect (cf. Remark 7.6.7) both to give a stronger bound than
Theorem 6.0.2.


We proceed now to describe some of these basic improvements, and then state a
first form of our new holonomy bounds.



2.4. **Variants** **of** **the** **Nevanlinna** **growth** **characteristic.** From the starting
bound (2.2.3), on further pursuing [CDT21, Remark 2.3.3], the multiple variables
naturally improve Nevanlinna’s growth characteristic term - 1 [log][+] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|][ dt]_ [to]



naturally improve Nevanlinna’s growth characteristic term �01 [log][+] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|][ dt]_ [to]

the manifestly smaller _rearrangement_ _integral_ - 1 _[t]_ _[·]_ [(log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [;] [here] [and]



the manifestly smaller _rearrangement_ _integral_ �01 _[t]_ _[·]_ [(log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [;] [here] [and]

throughout our paper, we follow the classical analysis custom to designate by



_g_ _[∗]_ ( _t_ ) := inf



_s∈_ **R**







inf [:] _[g]_ [(] _[x]_ [)] _[ > s]_ [)] _[ ≤]_ _[t][}]_ [ =] [inf]

_s∈_ **R** _[{]_ **[P]** [ (] _[x][ ∈]_ [(0] _[,]_ [ 1)] _s∈_ **R**



�� 1

_χg−_ 1([ _s,∞_ )) _dt ≤_ _t_
0



(2.4.1)
the _increasing_ _rearrangement_ of a measurable function _g_ : (0 _,_ 1) _→_ **R** . (See Basic
Remark 2.4.4.) This is the unique [7] nondecreasing measurable function that has the
same distribution function as _g_ . We thus have




- 1



1 - 1

2 _t · g_ _[∗]_ ( _t_ ) _dt_ =
0 0




- 1

max( _g_ ( _s_ ) _, g_ ( _t_ )) _ds dt,_ (2.4.2)
0



0



inviting a comparison to the Bost–Charles double integral term from (2.2.4). We
will see in § 8.1 that the latter is always, and in practice only slightly, smaller than
the former.

It is, however, the left-hand side of (2.4.2) that arises naturally in the probabilistic character of our new argument. For our discussion here it suffices to note
the trivial inequality

- 1 - 1 - 1 - 1



1 - 1

2 _t·g_ _[∗]_ ( _t_ ) _dt ≤_
0 0



1 - 1

2 max( _g_ _[∗]_ ( _t_ ) _,_ 0) _dt_ =
0 0



1 - 1

2 max( _g_ ( _t_ ) _,_ 0) _[∗]_ _dt_ = 2
0 0



max( _g_ ( _t_ ) _,_ 0) _dt_
0



(2.4.3)
for any measurable function _g_, and so in particular this recovers the _e_ ⇝ 2 coefficient
reduction from a genuinely high-dimensional perspective following [CDT21, § 2]
which is in some sense an approach “orthogonal” to the single variable analyses of
either [BC22] or § 7. (These latter approaches have an Arakelovian character, and
carry their own and different refinement of the Nevanlinna growth characteristic,
which in § 7.1.1 we dub the _Bost–Charles_ _characteristic_ .) Now the point is that
the _d_ _→∞_ argument further allows for an analogous “denominator increasing
rearrangements” improvement of the term _τ_ = _bσ_ in the extension (2.2.3) to **Q** _x_
functions. Some such improvement is essential for all our proofs of Theorems� A�
and C. We also do give a single variable treatment in § 7 of the main results of § 6.


7Up to functions vanishing outside of a set of measure zero. Some authors prefer to use the
term _nondecreasing_ _rearrangement_ _function_ .


16 F. CALEGARI, V. DIMITROV, AND Y. TANG


The high dimensional method, on the other hand, leads to an even more precise
bound in the denominators aspect, a refinement that could be useful in further
developments or applications of our method.


**Basic** **Remark** **2.4.4.** A basic way to understand the definition of _g_ _[∗]_ ( _t_ ) in equation (2.4.1) is as follows. Assume that _g_ ( _t_ ) is a continuous (and hence bounded)
function on [0 _,_ 1]. If _g_ ( _t_ ) is monotonically increasing, then _g_ _[∗]_ ( _t_ ) = _g_ ( _t_ ). For _g_ ( _t_ ) arbitrary, let _gn_ ( _t_ ) for _n ≥_ 1 denote the piecewise constant step function which takes
the value _g_ ( _k/n_ ) on the interval _Ik_ = [( _k −_ 1) _/n, k/n_ ) for _k_ = 1 _, . . ., n_ (extending
the final interval _In_ to include 1). The functions _gn_ ( _t_ ) converge uniformly to _g_ ( _t_ )
as _n_ _→∞_ . Now let _gn_ _[∗]_ [(] _[t]_ [)] [denote] [the] [step] [function] [which] [is] [also] [constant] [in] [the] _[n]_

intervals _I_ 1, _. . ._, _In_, except now taking the _n_ respective values


_{g_ (1 _/n_ ) _, g_ (2 _/n_ ) _, g_ (3 _/n_ ) _, . . . g_ ( _n/n_ ) _}_



_rearranged_ in _increasing_ _order_ (hence the name). Then _g_ _[∗]_



_rearranged_ in _increasing_ _order_ (hence the name). Then _gn_ [(] _[t]_ [)] [is] [the] [increasing]

rearrangement of _gn_ ( _t_ ), and the functions _gn_ _[∗]_ [(] _[t]_ [)] [converge] [uniformly] [to] _[g][∗]_ [(] _[t]_ [).] _△_


2.5. **Arithmetic** **holonomy** **bounds,** **basic** **form.** Our first main result is the
following simultaneous strengthening of all the _holonomy_ _bounds_ or arithmetic rationality or algebraicity criteria that we have explicitly stated so far.



_n_ _[∗]_ [(] _[t]_ [)] [converge] [uniformly] [to] _[g][∗]_ [(] _[t]_ [).] _△_



**Theorem** **2.5.1.** _Consider_ _two_ _positive_ _integers_ _m, r_ _∈_ **N** _>_ 0 _and_ _an_ _m × r_ _rect-_
_angular_ _array_ _of_ _nonnegative_ _real_ _numbers_ **b** := - _bi,j_ �1 _≤i≤m,_ 1 _≤j≤r_ _[,]_ _[all]_ _[of]_ _[whose]_

_columns_ _are_ _of_ _the_ _form:_




- _bi,j_







0 = _b_ 1 _,j_ = _· · ·_ = _buj_ _,j_ _< buj_ +1 _,j_ = _· · ·_ = _bm,j_ =: _bj,_ _∀j_ = 1 _, . . ., r,_


_for_ _some_ _uj_ _∈{_ 0 _,_ 1 _, . . ., m}._ _Let_


_σi_ := _bi,_ 1 + _. . ._ + _bi,r,_ _i_ = 1 _, . . ., m_


_be_ _the_ _i-th_ _row_ _sum,_ _and_ _define_



1
_τ_ ( **b** ) :=
_m_ [2]



_m_




_i_ =1



(2 _i −_ 1) _σi_ = _σm −_ [1]



_r_



_j_ =1



_u_ [2] _j_ _[b][j]_ _[∈]_ [[0] _[, σ][m]_ []] _[.]_ (2.5.2)



_m_ [2]



_Further,_ _consider_ _a_ _holomorphic_ _mapping_ _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _with_ _derivative_ _(con-_
_formal_ _size)_ _satisfying_ _|φ_ _[′]_ (0) _| > e_ _[σ][m]_ _._

_formalSupposefunctionsthere_ _existswith_ _denominatoran_ _m-tuple_ _ftypes_ 1 _, . . ., fofmthe∈_ _form_ **Q** - _x_ - _of_ **Q** ( _x_ ) _-linearly_ _independent_



_fi_ ( _x_ ) =



_∞_



_n_ =0



_ai,n_



_x_ _[n]_

_ai,n_ _∈_ **Z** _,_ (2.5.3)

[1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] _[,]_



_suchall_ _i_ = 1 _that, . . ., mfi_ ( _φ_ ( _z._ )) _Then∈_ **C** _we_ - _z_ - _haveis_ _thethegermboundof_ _a_ _meromorphic_ _function_ _on_ _|z|_ _<_ 1 _,_ _for_


��



_m ≤_



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._ (2.5.4)

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** )



_If,_ _moreover,_ _all_ _functions_ _fi_ _are_ a priori _assumed_ _to_ _be_ _holonomic,_ _the_ _condition_
_|φ_ _[′]_ (0) _| > e_ _[σ][m]_ _can_ _be_ _relaxed_ _to_ _|φ_ _[′]_ (0) _| > e_ _[τ]_ [(] **[b]** [)] _._


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 17


With elementary methods based on the phenomenon of measure concentration in
high dimensions, we prove directly in § 6 the following variant using the increasing
rearrangement function:




- 1



_._
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** )



_m ≤_



��

**T** [2] [log (max(] _[|][φ]_ [(] _[z]_ [)] _[|][, φ]_ [(] _[w]_ [)] _[|]_ [)] _[µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] =

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** )



2 _t ·_ (log _|φ_ ( _e_ [2] _[πit]_ )) _[∗]_ _dt_
0



(2.5.5)
To highlight the similarity of _τ_ ( **b** ) with the increasing rearrangement function
that emerges from a simple probabilistic consideration, let us note (writing _σ_ 0 := 0)
that the weighted average in (2.5.2) can be expressed in a form rather similar
to (2.4.2):







_dt._ (2.5.6)




   - 1
2 _t dt_ = 2 _t ·_

0




- _m_

 


_i_ =1



_τ_ ( **b** ) =



_m_



_i_ =1



_σi_




- _i/m_


( _i−_ 1) _/m_



( _σi −_ _σi−_ 1) _χ_ [0 _,i/m_ ]( _t_ )



Noting the monotonicity of the step function [�] _i_ _[m]_



Noting the monotonicity of the step function [�] _i_ =1 [(] _[σ][i][−][σ][i][−]_ [1][)] _[χ]_ [[0] _[,i/m]_ []][(] _[t]_ [), our require-]

ment that **b** is column-wise nondecreasing serves as the counterpart for denominators of the increasing rearrangement function (log _|φ|_ ) _[∗]_ . As remarked above, we
will see in § 8.1 that the Bost–Charles integral in (2.5.4) can be tightly majorized
by - 1 [2] _[t]_ _[·]_ [(log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [,] [with] [the] [effect] [that] [the] [bound] [(][2.5.4][)] [implies] [the]



by �01 [2] _[t]_ _[·]_ [(log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [,] [with] [the] [effect] [that] [the] [bound] [(][2.5.4][)] [implies] [the]

bound (2.5.5). For either of the rearrangement integrals (2.5.5) and (2.5.6), the integration weight 2 _t_ arises as the cumulative distribution function of ([0 _,_ 1] _, µ_ Lebesgue).
One mechanism for both these improvements over (2.2.3) is held by the concentration of measure phenomenon § 4; it is explained in § 6.1.

For the rather rudimentary shape of the denominator type form (2.5.3) in our
statement of Theorem 2.5.1, a single variable proof is nevertheless also possible, as
we discover with the slopes method in § 7.3. In that context, both the denominators
rate term _τ_ ( **b** ) and the Bost–Charles double integral term in (2.5.4) emerge from
the computation of the covolume of the Euclidean lattice of auxiliary polynomial
functions chosen in the usual Diophantine analysis proof scheme: the former as the
minimizer of a multivariable quadratic form arising from a basic template sought for
the integral structure, and the latter as the “infinite part” based on a combination
(due to Bost and Charles [BC22, § 5]) of the Poincar´e–Lelong formula in complex
analysis and the arithmetic Hilbert–Samuel formula in Arakelov theory.


2.6. **Siegel’s** _G_ **-functions.** As discussed above, Theorem 2.5.1 has a crude qualitative corollary which we may read as an arithmetic holonomicity criterion. It is
due to Andr´e [And89, § VIII 1.6] (where the set of places _V_ in _loc._ _cit._ must be
assumed to be finite); in a slightly different context, the first holonomicity result
of such a kind is probably the one discovered by Perelli and Zannier [PZ84, Thm.
1 B].


**Corollary** **2.6.1.** _If_ _a_ _formal_ _function_ _f_ _∈_ **Q** _x_ _has_ _rational_ _coefficients_ _of_ _the_
_form_ - 


_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** (2.6.2)

[1 _, . . ., b_ 1 _n_ ] _· · ·_ [1 _, . . ., brn_ ] _[,]_



_and_ _admits_ _an_ _analytic_ _mapping_ _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _with_ _conformal_ _size_ _|φ_ _[′]_ (0) _|_ _>_
_e_ _[b]_ [1][+] _[...]_ [+] _[b][r]_ _and_ _such_ _that_ _the_ _composite_ _function_ _germ_ _f_ ( _φ_ ( _z_ )) _∈_ **C** _z_ _is_ _the_ _germ_ _of_

                                   -                                    

18 F. CALEGARI, V. DIMITROV, AND Y. TANG


_a_ _meromorphic_ _function_ _on_ **D** _,_ _then_ _f_ ( _x_ ) _is_ _a_ holonomic function _:_ _there_ _exists_ _a_
_nonzero_ _linear_ _differential_ _operator_ _L_ _with_ **Q** [ _x_ ] _-coefficients_ _that_ _satisfies_ _L_ ( _f_ ) = 0 _._


In this paper, we will exhibit and exploit such _f_ _∈_ **Q** _x_ whose holonomicity can
be recognized by this criterion. The special form of the� denominators� (2.6.2) then
situates us more specifically into the context of Siegel’s theory of _G_ -functions; in
particular, see Remark 3.2.12 for a discussion, the linear differential operator _L_ can
_a_ _posteriori_ be taken to be of the Fuchsian class with only regular singular points
and with rational exponents [DGS94, III 6.1, VII 2.1, and VIII 1.5]. A major open
question, which is closely related to the discussion of § 15.2 with implications to
irrationality proofs and effective Siegel integral points problems, is to control the
possible _apparent_ singularities of the linear differential operator _L_ in a minimalorder _inhomogeneous_ ODE _L_ ( _f_ ) _∈_ **Q** [ _x_ ].


**Basic** **Remark** **2.6.3.** A simplest example is _f_ ( _x_ ) = log(1 _−x_ ), with type given by
( _b_ 1 _, . . ., br_ ) = (1) and minimal differential operator _L_ := (1 _−_ _x_ )( _d/dx_ ) [2] _−_ ( _d/dx_ ),
varying holonomically on the domain Ω= **C** ∖ _{_ 1 _}_ to define a rank-2 local system



Span **C**



�1 _,_ log(1 _−_ _x_ )�



on Ωwith monodromy the infinite cyclic group generated by the unipotent matrix




_._



_T_ :=




- 1 0

_−_ 2 _πi_ 1



This expresses the fact that the analytic continuation process _T_ - the _local_ _mon-_
_odromy_ _operator_ - for log(1 _−_ _x_ ) under the counterclockwise direction along a
simple closed loop encircling the singularity _{_ 1 _}_ leaves _f_ 1 := 1 invariant but adds
to _f_ 2 := log(1 _−_ _x_ ) the _period_ _−_ 2 _πi_ times _f_ 1:


_T_ _[k]_ (log(1 _−_ _x_ )) = log(1 _−_ _x_ ) _−_ 2 _πik,_ _T_ _[k]_ (1) = 1 _._


This holonomic example is furthermore recognized as a case of the holonomicity
criterion Corollary 2.6.1, for instance with the multivalent choice _φ_ ( _z_ ) := 1 _−_ _e_ _[−][Rz]_

for any _R > e_, or the multivalent choice _φ_ ( _z_ ) := _λ_ ( _z_ ) with _|φ_ _[′]_ (0) _|_ = 16 _> e_, or the
univalent choice _φ_ ( _z_ ) := 4 _z/_ (1 + _z_ ) [2] with _|φ_ _[′]_ (0) _|_ = 4 _> e_ .

In Theorem 2.5.1, the denominators type is captured by the 2 _×_ 1 matrix **b** =
(0 _,_ 1) [t], with _τ_ ( **b** ) = (1 _·_ 0 + 3 _·_ 1) _/_ 2 [2] = 3 _/_ 4. For the choice _φ_ ( _z_ ) := 4 _z/_ (1 + _z_ ) [2],
the holonomy quotient is log 4 _/_ (log 4 _−_ 3 _/_ 4) _≈_ 2 _._ 1787, an upper bound on the
dimension _m_ = 2 of this local system. _△_


In § 11, we will make a thorough study of Zagier’s holonomic functions [Zag09]
that endow the numbers _ζ_ (2) and _L_ (2 _, χ−_ 3) similarly as periods in a much more
complicated local system spread over the domain Ω= **C** ∖ _{_ 0 _,_ 1 _/_ 9 _,_ 1 _}_ _[∼]_ = **H** _/_ Γ0(6).
For this local system, which emerged from analyzing the form of the recursion
from Ap´ery’s _ζ_ (2) irrationality proof [Ape79, Coh78, vdP79] and is based on the
theory of Eichler integrals, we will now have the main integrality type _x_ _[n]_ _/_ [1 _, . . ., n_ ] [2] .
We will then reduce the **Q** -linear independence problem of 1 _, ζ_ (2) _, L_ (2 _, χ−_ 3) to
a Diophantine analysis problem on the nonexistence of a _G_ -function of the type
_x_ _[n]_ _/_ [1 _, . . ., n_ ] [2] and with certain analytic properties: specifically, our task becomes
to prove that Zagier’s local system cannot contain a nonzero **Q** _x_ element which
is regular - _overconvergent_ - at the singularities _{_ 0 _,_ 1 _/_ 9 _}_ . - 

THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 19


A direct application of (2.5.4), see § 2.11 further down in this section, suffices
for proving the irrationality of the mixed period



_L_ (2 _, χ−_ 3) _−_ _π_ [log 3] ~~_√_~~



~~_√_~~
3



3 [=] _[ L]_ [(2] _[, χ][−]_ [3][)] _[ −]_ _[L]_ [(1] _[, χ][−]_ [3][) log 3] _[.]_



(Another irrationality result for a mixed period is Beukers’s proof [Beu87, Thm 4]

_√_ _√_

using modular forms that _ζ_ (3) _−_ 5 5 _L_ (3 _, χ_ 5) _∈/_ **Q** ( 5).) For the irrationality proof

of the pure _L_ (2 _, χ−_ 3), as discussed in § 2.3, we need an even finer result than this to
also take into account the integrals of the functions. These more elaborate versions
of Theorem 2.5.1 (including Theorems 6.0.2, 7.0.1, 7.1.6, and 7.1.13) are deferred to
§ 6 and § 7 below where they are proved. The particular application to Theorem A
is fairly delicate, and among the many local systems generating _ζ_ (2) and _L_ (2 _, χ−_ 3)
among their holonomic coefficients, the choice that ends up working for us is highly
reducible (although with nonsolvable monodromy) and involves integrations that
lead to denominators essentially [8] of the form _n_ [1 _, . . .,_ 2 _n_ ] [2] .



_√_



_√_
5 _L_ (3 _, χ_ 5) _∈/_ **Q** (



2.7. **Univalent** **holonomy** **bounds** **and** **an** **arithmetic** **characterization** **of**
**the** **logarithm.** We now consider the specialization of Theorem 2.5.1 to the setting where the map _φ_ is univalent. We remark that although, for general _φ_, we
have various improvements of Theorem 2.5.1, such as Theorems 7.1.6 and 7.6.4
(assuming **e** in _loc._ _cit._ is **0** ), in the case of univalent _φ_, all these reduce to the
same Theorem 2.7.1 below.

For Ω _⊂_ **C** a contractible domain containing 0, the Riemann mapping theorem

_≃_

supplies a biholomorphic map _φ_ : **D** _−→_ Ωwith _φ_ (0) = 0, which by Schwarz’s

lemma is uniquely defined up to pre-composing by a circle rotation. That makes
the absolute value _|φ_ _[′]_ (0) _|_ _∈_ (0 _, ∞_ ] well-defined; we denote it by _ρ_ (Ω _,_ 0) and call
it _the_ _conformal_ _mapping_ _radius_ _of_ _the_ _pointed_ _contractible_ _domain_ (Ω _,_ 0). The
holomorphic mapping _φ_ : **D** _→_ **C** is said to be _univalent_ if it is biholomorphic onto
its image, or equivalently, if _φ_ : **D** _�→_ **C** is injective.


**Theorem** **2.7.1** (Univalent holonomy bound) **.** _Under_ _the_ _notations_ _and_ _assump-_
_tions_ _of_ _Theorem_ _2.5.1,_ _consider_ Ω _⊂_ **C** _a_ _contractible_ _domain_ _with_ 0 _∈_ Ω _and_
_having_ _a_ _conformal_ _mapping_ _radius_ _ρ_ (Ω _,_ 0) _>_ _e_ _[τ]_ [(] **[b]** [)] _._ _For_ _any_ _m-tuple_ _of_ **Q** ( _x_ ) _-_
_linearly_ _independent_ _formal_ _functions_ _of_ _the_ _type_ (2.5.3) _and_ _meromorphic_ _in_ Ω _,_
_the_ _following_ _holonomy_ _bound_ _holds:_


log _ρ_ (Ω _,_ 0)
_m ≤_
log _ρ_ (Ω _,_ 0) _−_ _τ_ ( **b** ) _[.]_


_Proof._ This follows directly from Theorem 2.5.1. The point to observe is that the
Bost–Charles double integral term satisfies the inequality

��

**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ ≥]_ [log] _[ |][φ][′]_ [(0)] _[|][,]_

_with_ _equality_ _if_ _and_ _only_ _if_ _φ_ : **D** _�→_ **C** _is_ _univalent_ _on_ _the_ _open_ _disc_ . To see this,
simply observe that the univalence is equivalent to having the bivariate holomorphic
function



_φ_ ( _z_ ) _−_ _φ_ ( _w_ )



= _φ_ _[′]_ (0) + _O_ ( _|z|_ + _|w|_ ) _∈O_ ( **D** [2] )
_z −_ _w_



8More precisely, of the form _n_ [1 _, . . .,_ 2 _n_ + 3]2, but this can more or less be treated as having
the shape _n_ [1 _, . . .,_ 2 _n_ ] [2], by Remark 6.0.12.


20 F. CALEGARI, V. DIMITROV, AND Y. TANG


to be nonvanishing throughout the unit polydisc. Hence the function



: **D** 2 _→_ **R** _∪{−∞}_
����



_G_ ( _z, w_ ) := log



_φ_ ( _z_ ) _−_ _φ_ ( _w_ )
���� _z −_ _w_



is plurisubharmonic, and harmonic if and only if _φ_ is univalent. Both claims now
follow upon remarking that _G_ (0 _,_ 0) = log _|φ_ _[′]_ (0) _|_ while

�� ��



**T** [2] _[ G]_ [(] _[z, w]_ [)] _[ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [) =]



**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[,]_



1     **T** [2][ log] _|z−w|_ _[µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [) = 0.]



by the basic integral



��



We note the following application of Theorem 2.7.1 to the logarithm function,
which is the example of Basic Remark 2.6.3.

**Theorem** **2.7.2.** _Suppose_ _f_ ( _x_ ) = [�] _n_ _[∞]_ =0 _[a][n][x][n]_ _[∈]_ **[Q]** [�] _[x]_ [�] _[is]_ _[a]_ _[power]_ _[series]_ _[such]_ _[that:]_

_(1)_ [1 _, . . ., n_ ] _an_ _∈_ **Z** _for_ _all_ _n ∈_ **N** _._
_(2)_ _f_ ( _x_ ) _is_ _holomorphic_ _on_ **C** ∖ [1 _, ∞_ ) _._

_Then_

_f_ ( _x_ ) = _Q_ 0( _x_ ) + _Q_ 1( _x_ ) log(1 _−_ _x_ )




_⊂_ **Q** ( _x_ ) _._



_for_ _some_ _rational_ _functions_ _Q_ 0 _, Q_ 1 _∈_ **Q**




- 1
_x,_
1 _−_ _x_



We view Theorem 2.7.2 as an _arithmetic_ _characterization_ of the logarithm function.


_Proof._ We consider the contractible domain Ω:= **C** ∖ [1 _, ∞_ ), of conformal mapping radius _ρ_ (Ω _,_ 0) = 4 with the Riemann map _φ_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2] . Applying
Theorem 2.7.1 with _m_ = 3 _, r_ = 1, and **b** = (0 _,_ 1 _,_ 1) [t] with _τ_ ( **b** ) = 8 _/_ 9, the numerology

log 4
(2.7.3)
log 4 _−_ 8 _/_ 9 [= 2] _[.]_ [787050] _[ . . . <]_ [ 3]


proves that there is no third such function **Q** ( _x_ )-linearly independent from the two
known examples _f_ 1 = 1 and _f_ 2 = log(1 _−_ _x_ ) for the type (2.6.2) with ( _b_ 1 _, . . ., br_ ) =
(1) and analytic on Ω= **C** ∖ [1 _, ∞_ ). This means that all such examples are of the
form _Q_ 0( _x_ ) + _Q_ 1( _x_ ) log(1 _−_ _x_ ) with _Q_ 0( _x_ ) _, Q_ 1( _x_ ) _∈_ **Q** ( _x_ ).

At this point, we know that _f_ ( _x_ ) is regular (holomorphic) on **C** ∖ �[1 _, ∞_ ) _∩_ **Q** ~~�~~,

and that every point _x_ = 1 in **C** is at worst a meromorphic pole of _f_ ( _x_ ). It remains
to prove two things:



At this point, we know that _f_ ( _x_ ) is regular (holomorphic) on **C** ∖



�[1 _, ∞_ ) _∩_ **Q**



(i) _Q_ 0( _x_ ) and _Q_ 1( _x_ ) are from the subring **Q**




- _x,_ _x_ [1] _[,]_ 1 _−_ 1 _x_ - of **Q** ( _x_ ).



(ii) It is impossible to have _Q_ 0( _x_ ) _, Q_ 1( _x_ ) _∈_ **Q** [ _x,_ 1 _/x_ ] without having both

_Q_ 0( _x_ ) _, Q_ 1( _x_ ) _∈_ **Q** [ _x_ ].
Indeed, (ii) gives what we want assuming (i) and upon changing _f_ ( _x_ ) to (1 _−x_ ) _[k]_ _f_ ( _x_ )
with a sufficiently high power _k_ _∈_ **N** to clear the (1 _−_ _x_ ) denominators from _Q_ 0( _x_ )
and _Q_ 1( _x_ ).

We first prove (ii). Suppose _Q_ 0( _x_ ) and _Q_ 1( _x_ ) are not both in **Q** [ _x_ ]. If


_Q_ 1( _x_ ) _∈_ **Q** [ _x_ ] _⊂_ (1 _/x_ ) **Q** [ _x_ ] _,_


then _Q_ 1( _x_ ) log(1 _−x_ ) is holomorphic at _x_ = 0, but then _Q_ 0( _x_ ) = _f_ ( _x_ ) _−Q_ 1( _x_ ) log(1 _−_
_x_ ) is also holomorphic at _x_ = 0 and then _Q_ 0( _x_ ) _∈_ **Q** [ _x_ ]. Hence we may assume
that _Q_ 1( _x_ ) _∈_ **Q** [ _x,_ 1 _/x_ ]∖ **Q** [ _x_ ]. After multiplying _f_ ( _x_ ) by the correct power of _x_ and


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 21



a suitably divisible positive integer, we may assume that _Q_ 1( _x_ ) _∈_




- **Z** [ _x_ ] + **Z** _· x_ _[−]_ [1][�]



1 ∖

**Z** [ _x_ ] and _Q_ 0( _x_ ) (which is now holomorphic by the argument above) lies in **Z** [ _x,_ 1 _/x_ ]
and hence also in **Z** [ _x_ ], and still with the denominator property (1) in place. In
turn, upon subtracting from _f_ ( _x_ ) a suitable element of **Z** [ _x_ ] + log(1 _−_ _x_ ) **Z** [ _x_ ], we
are left with analyzing the case

_f_ ( _x_ ) = _[q]_ [1][ log(1] _[ −]_ _[x]_ [)]

_x_
with _q_ 1 _∈_ **Z** ∖ 0. But then the _x_ _[p][−]_ [1] coefficient of _f_ ( _x_ ) is equal to _q_ 1 _/p_, which,
when _p_ _>_ _|q_ 1 _|_ is a prime, is not of the required form (1). This completes the
reduction step (ii).



_f_ ( _x_ ) = _[q]_ [1][ log(1] _[ −]_ _[x]_ [)]



We now consider (i). Suppose for contradiction that the rational functions _Q_ 0( _x_ )



and _Q_ 1( _x_ ) are not from the subring **Q**


have a pole _α ∈_ **Q** ∖ _{_ 0 _,_ 1 _}_ .




- _x,_ _x_ [1] _[,]_ 1 _−_ 1 _x_ �; then at least one of them will



Fix a complex embedding **Q** _�→_ **C**, and consider firstly the case that _α_ _∈/_ (1 _, ∞_ )
for at least one of the poles of _Q_ 0( _x_ ) or _Q_ 1( _x_ ). In that case, our assumption that
_f_ ( _x_ ) is holomorphic at _α_ implies that


_V_ ( _x_ )
_Q_ 0( _x_ ) = _Q_ 1( _x_ ) = _[−][U]_ [(] _[x]_ [)]
( _x −_ _α_ ) _[k]_ _[,]_ ( _x −_ _α_ ) _[k]_


with some _positive_ integer _k_ _∈_ **N** _>_ 0 and some rational functions _U, V_ _∈_ **Q** ( _x_ )
regular and nonzero at _x_ = _α_ . Setting _x_ = _α_ in the equation


( _x −_ _α_ ) _[k]_ _f_ ( _x_ ) = _V_ ( _x_ ) _−_ _U_ ( _x_ ) log(1 _−_ _x_ )


yields a nontrivial vanishing combination _V_ ( _α_ ) _−_ _U_ ( _α_ ) log(1 _−_ _α_ ) = 0 with nonzero

~~_×_~~

algebraic number coefficients _U_ ( _α_ ) _, V_ ( _α_ ) _∈_ **Q** . But this contradicts the Hermite–

Lindemann–Weierstrass theorem on transcendental values of the function log(1 _−x_ )
on **Q** ∖ _{_ 0 _,_ 1 _}_ .

It remains to handle the case that _all_ poles _α_ = 0 _,_ 1 _, ∞_ of _Q_ 0 and _Q_ 1 belong
to _α_ _∈_ (1 _, ∞_ ) _∩_ **Q**, and that this set of poles is nonempty. Here, our _f_ _∈O_ ( **C** ∖

[1 _, ∞_ )) holomorphy condition does not rule out a meromorphic pole at _x_ = _α_,
and we need a different argument. As the set of poles in consideration is stable
under Gal( **Q** _/_ **Q** ), our assumption implies that all Galois conjugates of _α_ lie in
(1 _, ∞_ ) _∩_ **Q** . We then deduce from the product formula that there is a prime _p_ and
a choice of a pole _α_ _∈_ **Q** _∩_ **C** _p_ lying within the open disc _|x|p_ _<_ 1. Then we get
the same contradiction _p_ -adically, upon citing [9] Mahler’s theorem [Mah19a] on the
transcendence of all convergent values of the _p_ -adic exponential function at nonzero
algebraic arguments; which is equivalent to the transcendence of all values of the
_p_ -adic logarithm function log(1 _−_ _x_ ) at the algebraic points of the punctured open
unit disc 0 _< |x|p_ _<_ 1. 

**Remark** **2.7.4.** Theorem 2.7.2 and its proof also holds with, for example, (1)
relaxed to the form

             -             - 1             -             1 _, . . .,_ 1 + _n_ ;
100




_n_




;



9The _p_ -adic counterpart of the full Hermite–Lindemann–Weierstrass theorem on the algebraic
independence of special values of the exponential function is a well-known and still-unresolved
conjecture. We refer to Nesterenko’s work [Nes08], for partial results, and [Nes19, § 2.4], for an
overview of the subject and an introduction to Mahler’s argument.


22 F. CALEGARI, V. DIMITROV, AND Y. TANG


but then with the weaker conclusion _Q_ 0 _, Q_ 1 _∈_ **Q** [ _x,_ 1 _/x,_ 1 _/_ (1 _−_ _x_ )] from step (i)
alone, where indeed 1 _/x_ can no longer be removed, as instanced by the function _f_ ( _x_ ) = 100! _·_ log(1 _−_ _x_ ) _/x_ . Here the constant 1 + 1 _/_ 100 could equally be
replaced by any element of (1 _,_ (3 log 2) _/_ 2) = (1 _,_ 1 _._ 03972 _. . ._ ). _△_


**Remark 2.7.5.** In the conclusion of Theorem 2.7.2, we can completely characterize
the possible _Qi_ ( _x_ ). Namely, _f_ ( _x_ ) = _Q_ 0( _x_ ) + _Q_ 1( _x_ ) log(1 _−_ _x_ ) has the required form
if and only if the following two conditions hold:


(1) _Q_ 1( _x_ ) _∈_ **Z** [ _x,_ 1 _/_ (1 _−_ _x_ )].
(2) _Q_ 0( _x_ ) lies in the **Z** [ _x,_ 1 _/_ (1 _−x_ )]-module generated by _x_ _[n]_ _/_ [1 _, . . ., n_ ] for each _n_

  - equivalently, generated by _x_ _[q]_ _/q_ for each prime power _q_ .


This gives the full description by generators and relations of the (infinite) **Z** [ _x,_ 1 _/_ (1 _−_
_x_ )]-module of solutions in Theorem 2.7.2.

It is plain that these conditions yield the requirements of Theorem 2.7.2. To
prove the converse, consider an _f_ ( _x_ ) = _Q_ 0( _x_ )+ _Q_ 1( _x_ ) log(1 _−x_ ) in the theorem. The
conclusion for _Q_ 0( _x_ ) is clear once we establish the conclusion for _Q_ 1( _x_ ). Without
loss of generality (after multiplying by a power of (1 _−_ _x_ )), it suffices to show that
if _Qi_ ( _x_ ) _∈_ **Q** [ _x_ ], then _Q_ 1( _x_ ) _∈_ **Z** [ _x_ ]. If _Q_ 1( _x_ ) _∈/_ **Z** [ _x_ ], then there exists a prime _p_
and a monomial _q_ 1 _,mx_ _[m]_ of _Q_ 1( _x_ ) such that the _p_ -adic valuation val _p_ ( _q_ 1 _,m_ ) _<_ 0 is
negative and minimal amongst the _p_ -adic valuations of all coefficients of _Q_ 1( _x_ ). But
now, if _p_ _[r]_ _>_ deg( _Q_ 0( _x_ )) _,_ deg( _Q_ 1( _x_ )), it is easy to check that the _p_ -adic valuation
of [1 _,_ 2 _, . . ., n_ ] _an_ is negative for _n_ = _p_ _[r]_ + _m_ and _an_ the coefficient of _x_ _[n]_ in _f_ ( _x_ ). _△_


**Remark** **2.7.6.** The resort to the Hermite–Lindemann–Weierstrass theorem and
Mahler’s (partial) _p_ -adic analog is not accidental in the proof of Theorem 2.7.2. In
fact, reversing the logic at least in part, the statement of the theorem implies, for
example, the irrationality of log(1 _−_ 1 _/n_ ) for all integers _n_ _∈_ **Z** ∖ _{_ 1 _}_ ; for if this
(archimedean) logarithm took a rational value _p/q_, then



_f_ ( _x_ ) := _[q]_ [ log(1] _[ −]_ _[x]_ [)] _[ −]_ _[p]_



_∈_ **Q** _x_ _∩O_ ( **C** ∖ [1 _, ∞_ ))
1 _−_ _nx_ - 



_[ −]_ _[x]_ [)] _[ −]_ _[p]_

= _q_ [log(1] _[ −]_ _[x]_ [)] _[ −]_ [log(1] _[ −]_ [1] _[/n]_ [)]
1 _−_ _nx_ 1 _−_ _nx_



would meet the integrality and holomorphy constraints in Theorem 2.7.2, but the rational functions _Q_ 0( _x_ ) _, Q_ 1( _x_ ) _∈_ **Q** ( _x_ ) in the expression _f_ ( _x_ ) = _Q_ 0( _x_ )+ _Q_ 1( _x_ ) log(1 _−_

_x_ ) would be singular at _x_ = 1 _/n_, and thus definitely not from the ring **Q** - _x,_ 1 _−_ 1 _x_ �.

We shall return to this type of issue in § 15.2. _△_


2.7.7. _Theorem_ _2.7.1_ _as_ _a_ _refinement_ _of_ _the_ _Borel–P´olya–Zudilin_ _rationality_ _cri-_
_terion._ We make three remarks about Theorem 2.7.1. First, in the discussion in
Basic Remark 2.1.2 we do indeed recover the more precise rationality statement in
the original Borel–P´olya theorem, for we can have _τ_ ( **b** ) = _τ_ ( **0** ) = 0 in that setting.
Second, on a given simply connected domain Ω _∋_ 0 of the complex plane with conformal mapping radius _ρ_ (Ω _,_ 0) _>_ 1, all transcendental **Q** _x_ formal function germs
with a denominator type of the form - 


_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** _,_ (2.7.8)

[1 _, . . ., b_ 1 _n_ ] _· · ·_ [1 _, . . ., brn_ ] _[,]_



must meet a denominator type gap


_b_ 1 + _. . ._ + _br_ _≥_ (2 _/_ 3) log _ρ_ (Ω _,_ 0) _._ (2.7.9)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 23


If there are at least _m_ _≥_ 2 such **Q** ( _x_ )-linearly independent functions, the coefficient 2 _/_ 3 in (2.7.9) improves to _m/_ ( _m_ + 1).

Finally, in the most basic situation of all taking Ωto be a round disc _|x|_ _<_ _R_
of a radius _R_ _>_ _e_ _[σ]_ centered at 0 (as considered by Ap´ery, except that now like Borel - we assume meromorphy rather than holomorphy), we explain how
Theorem 2.7.1 implies that _f_ ( _x_ ) _∈_ **Q** ( _x_ ). Applying Theorem 2.7.1 directly, we
deduce to start with that the corresponding **Q** ( _x_ )-vector space _H_ generated by such
functions is finite dimensional, and in particular consists of holonomic functions.
However, if _f_ ( _x_ ) = _anx_ _[n]_ _∈_ **Q** _x_ is meromorphic on Ω, then, with _ζ_ = _e_ [2] _[πi/m]_,

[�]
so are the twists - 


1

_m_



_m−_ 1



_i_ =0



_f_ ( _ζ_ _[i]_ _x_ ) _ζ_ _[−][ik]_ =




- _amn_ + _kx_ _[nm]_ [+] _[k]_ _,_



and those have the same denominator type as _f_ ( _x_ ). It follows that _H_ is preserved
by _x_ _�→_ _ζx_ for any _m_ . The (non-apparent) singularities of the corresponding differential equation cannot be invariant under all these rational rotations unless they
are a subset of _{_ 0 _, ∞}_ . But this implies that any such _f_ ( _x_ ) must be meromorphic on **C**, and (after clearing denominators) we may apply Theorem 2.7.1 again,
taking now _R_ to be arbitrarily large, to deduce that dim **Q** ( _x_ ) _H_ = 1. (Note that
there do exist finite-dimensional **Q** ( _x_ )-vector spaces of dimension greater than 1
which are generated by **Z** _x_ holomorphic functions on **D** and are invariant under _x �→_ _ζx_ for all rational �rotations;� for example, the **Q** ( _x_ )-vector space generated
by 1 and _f_ ( _x_ ) = [�] _x_ _[n]_ [!] . The latter, of course, is non-holonomic.)

We can summarize the three remarks by the following refinement of the Borel–
P´olya rationality criterion, and also of Zudilin’s determinantal criterion [Zud17].


**Theorem 2.7.10.** _Consider a contractible open domain_ Ω _∋_ 0 _in the complex plane_
_and_ _a_ _formal_ _power_ _series_ _of_ _the_ _arithmetic_ _type_



_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** _,_ _∀n ∈_ **N** _,_ (2.7.11)

[1 _, . . ., b_ 1 _n_ ] _· · ·_ [1 _, . . ., brn_ ] _[,]_



_which_ _is_ _the_ _x_ = 0 _germ_ _of_ _a_ _meromorphic_ _function_ _on_ Ω _._ _Suppose_ _that_ _either_


_(i)_ Ω _is_ _a_ _round_ _disc_ _|x| < R_ _of_ _a_ _radius_ _R >_ exp( _b_ 1 + _. . ._ + _br_ ) _;_ _or_ _else_ _that_
_(ii)_ _the_ _conformal_ _mapping_ _radius_ _ρ_ (Ω _,_ 0) _of_ Ω _at_ _the_ _origin_ _exceeds_



exp




- 3 _._
2 [(] _[b]_ [1][ +] _[ . . .]_ [ +] _[ b][r]_ [)]



_Then_ _f_ ( _x_ ) _∈_ **Q** ( _x_ ) _is_ _the_ _Taylor_ _expansion_ _of_ _a_ _rational_ _function._ 

2.8. **Arithmetic** **characterizations** **beyond** **the** **logarithm.** In light of Theorem 2.7.2, it is natural to inquire of arithmetic characterizations of other basic
transcendental functions in terms of their domains of analyticity and the arithmetic
behavior of their power series. In view of Bely˘ı’s theorem [BG06, § 12.3], a natural
place to start is (as in Theorem 2.7.2) with power series that can be analytically
continued as _multivalued_ holomorphic functions along all paths in **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ .
Going further than the denominator type [1 _, . . ., n_ ] of Theorem 2.7.2 requires to use
a multivalent map _φ_, but there is still a local univalence input, discussed in § 2.9
and formalized in § 9.0.12 and Corollary 9.0.19, which is essential for our approach
to irrationality proofs.


24 F. CALEGARI, V. DIMITROV, AND Y. TANG


In any case, if _τ_ = _τ_ ( **b** ), a necessary condition for our methods to have any
hope of applying is that _|φ_ _[′]_ (0) _|_ _>_ _e_ _[τ]_ . A theorem of Carath´eodory [Car54, (412.8)
on page 198] shows that _|φ_ _[′]_ (0) _|_ _≤_ 16 for all holomorphic maps _φ_ : **D** _→_ **C** ∖ _{_ 1 _}_
subject to _φ_ _[−]_ [1] (0) = _{_ 0 _}_, with equality holding if and only if _φ_ ( _z_ ) = _λ_ ( _cz_ ) with
_|c|_ = 1. Hence, in this setting, it is necessary that _λ_ _[′]_ (0) = 16 _>_ _e_ _[τ]_ (see § 2.9 for
details on why the specific assumptions in Carath´eodory’s theorem is relevant). This
necessary condition is certainly met by _τ_ = 2. In particular, Corollary 2.6.1 implies
that the **Q** ( _x_ )-vector space of type [1 _, . . ., n_ ] [2] functions holonomic on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_
is finite dimensional. As we shall explain below, our method of proof for both
Theorems A and C can be summarized as making a sufficient way towards the
determination of that finite-dimensional space.


**Conjecture** **2.8.1.** _The_ _following_ _conditions_ _on_ _a_ _formal_ _power_ _series_ _f_ ( _x_ ) =

- _∞n_ =0 _[a][n][x][n]_ _[∈]_ **[Q]** [�] _[x]_ [�] _[convergent]_ _[in]_ _[|][x][|][ <]_ [ 1] _[are]_ _[equivalent:]_

_(1)_ _f_ ( _x_ ) _is analytically continuable as a holomorphic function to_ **C** ∖[1 _, ∞_ ) _, and_

_furthermore_ as a meromorphic function _along_ _all_ _paths_ _in_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞};_
_and_ _there_ _is_ _an_ _M_ _∈_ **N** _>_ 0 _such_ _that_ [1 _, . . ., n_ ] [2] _an_ _∈_ _M_ _[−]_ [1] **Z** _for_ _all_ _n ∈_ **N** _._




_⊂_ **Q** ( _x_ ) _with_



_(2)_ _There_ _are_ _rational_ _functions_ _Q_ 0 _, . . ., Q_ 4 _∈_ **Q**




- 1
_x,_
1 _−_ _x_



_f_ ( _x_ ) = _Q_ 0( _x_ ) + _Q_ 1( _x_ ) log(1 _−_ _x_ ) + _Q_ 2( _x_ ) log [2] (1 _−_ _x_ ) + _Q_ 3( _x_ )Li2( _x_ )



+ ~~_√_~~ _[Q]_ [4][(] _[x]_ [)]
1 _−_ _x_




- _x_


0



log (1 _−_ _t_ )

_dt._
_t_ ~~_[√]_~~ 1 _−_ _t_



Here, Li2( _x_ ) := _−_ �0 _x_ [log(1] _[−]_ _[t]_ [)] _[ d]_ [ log] _[ t]_ [ =][ �] _n_ _[∞]_ =1 _[x][n][/n]_ [2] [is the standard dilogarithm]

function branch, and the hypothetical solution space is discussed in more depth
in § 10.1. One should compare this conjecture to Theorem 2.7.2. In either case,
one may consider a bipartite approach. The first part is to devise a setup in
Theorem 2.5.1 that proves the finite-dimensionality of the **Q** ( _x_ )-vector space of
such functions; the second part is to give a bound for this space which coincides
with the number of known functions. The fact that 16 _>_ _e_ (respectively 16 _>_ _e_ [2] )
establishes the first claim in either case. In the second case, however, the best bound
on the dimension we can currently establish is 9 rather than 5 (see Remark A.5.2
and Equation A.5.3). Ruling any possible further functions out remains a difficult
problem currently beyond the reach of our methods in this paper.


**Remark** **2.8.2.** Similarly to Remark 2.7.6, the **Q** [ _x,_ 1 _/_ (1 _−_ _x_ )] refinement contains, like a hidden particular clause in this form of Conjecture 2.8.1, the **Q** -linear
independence of the _x_ = 1 _/n_ special values of the five functions 1, log(1 _−_ _x_ ),
log [2] (1 _−_ _x_ ), Li2( _x_ ), and ~~_√_~~ 11 _−x_ �0 _x_ log(1 _t_ ~~_[√]_~~ 1 _−−tt_ ) _[dt]_ [in] [the] [statement] [of] [the] [conjecture,] [for]




- _x_ log(1 _−t_ )
0 _t_ ~~_[√]_~~ 1 _−t_



log (1 _−_ _x_ ), Li2( _x_ ), and ~~_√_~~ 1 _−x_ 0 _t_ ~~_[√]_~~ 1 _−t_ _[dt]_ [in] [the] [statement] [of] [the] [conjecture,] [for]

every _n_ _∈_ **Z** ∖ _{_ 0 _,_ 1 _}_ . If for example Li2(1 _/n_ ) _∈_ **Q**, then the point is that the
function



_f_ ( _x_ ) := [Li][2][(] _[x]_ [)] _[ −]_ [Li][2][(1] _[/n]_ [)]



_∈O_ ( **C** ∖ [1 _, ∞_ )) _∩_ **Q** _x_
1 _−_ _nx_ - 


meets all the conditions in (1) of the conjecture, but it is manifestly not contained
in the solution **Q** [ _x,_ 1 _/_ (1 _−_ _x_ )]-module prescribed by (2).

For all _|n|_ _≥_ _N_ 0, where _N_ 0 is some (large, explicitly computable) number, the
**Q** -linear independence of the _x_ = 1 _/n_ special values of those five functions follows
as a very particular case of the general Theorem 15.1.3 from the theory of special
values of _G_ -functions. For the dilogarithm function, the first such result was proved


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 25


already by Maier [Mai27, § 8], in a work that foreshadowed (and directly inspired)
Siegel’s 1929 paper [Zan14]. The irrationality Li2(1 _/n_ ) _∈/_ **Q** has at present only
been proved [Hat93, RV05, RV19] for _n_ _∈{−/_ 4 _, −_ 3 _, −_ 2 _,_ 2 _,_ 3 _,_ 4 _,_ 5 _}_ . The issue is
discussed further in § 15.2. _△_


In the main spirit of our paper, one could even ask for variations of Conjecture 2.8.1 that allow for further (possible) singularities in the convergence disc
_|x| <_ 1 of the original branch _f_ ( _x_ ), for example:


**Question** **2.8.3.** _Do_ _the_ _conclusions_ _of_ _Conjecture_ _2.8.1_ _still_ _hold_ _if_ _the_ _meromor-_
_phic_ _continuability_ _on_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ _in_ _condition_ (1) _is_ _relaxed_ _to_ _a_ _meromorphic_
_continuability_ _on_ **P** [1] ∖ _{_ 0 _, δ,_ 1 _, ∞},_ _for_ _some_ _δ_ _∈_ [ _−_ 1 _/_ 2 _,_ 1 _/_ 2] _?_

_In_ _particular,_ _for_ _a_ _power_ _series_ _f_ ( _x_ ) _∈_ **Q** _x_ _convergent_ _on_ _|x|_ _<_ 1 _and_ _defin-_
_ing_ _holonomic_ _functions_ _on_ **P** [1] ∖ _{_ 0 _, δ,_ 1 _, ∞}_ - _of_ - _the_ _denominators_ _type_ _condition_
_an_ [1 _, . . ., n_ ] [2] _∈_ **Z** _,_ _where_ _δ_ _∈_ [ _−_ 1 _/_ 2 _,_ 1 _/_ 2] _is_ _an_ _arbitrary_ _fourth_ _puncture,_ _does_ _f_ ( _x_ )
_automatically_ _extend_ _through_ _that_ _fourth_ _puncture_ _x_ = _δ_ _to_ _define_ _a_ _holonomic_
_function_ _on_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}?_


While these questions seem rather awkward for our method of rational holonomy
bounds as developed in this paper, we are able to fully resolves a sub-problem
intermediate in difficulty between Theorem 2.7.2 and Conjecture 2.8.1, namely when
the denominator type has the form [1 _,_ 2 _, . . ., n_ ][1 _,_ 2 _, . . ., n/_ 2], that is “a case of
_τ_ = 3 _/_ 2” where the first new function after log(1 _−x_ ) pops out, namely, the function
log [2] (1 _−_ _x_ ). Here Conjecture 2.8.1 becomes the _δ_ = 0 case of the following theorem,
responding affirmatively to Question 2.8.3 for the subcase of [1 _, . . ., n_ ][1 _, . . ., n/_ 2]
types:

**Theorem 2.8.4.** _Suppose f_ ( _x_ ) = [�] _n_ _[∞]_ =0 _[a][n][x][n]_ _[∈]_ **[Q]** [�] _[x]_ [�] _[has]_ [ [1] _[, . . ., n]_ [][1] _[, . . ., n/]_ [2]] _[a][n]_ _[∈]_

**Z** _for_ _all_ _n ∈_ **N** _,_ _is_ _holomorphic_ _in_ **C** ∖ [1 _, ∞_ ) _,_ _and_ _is_ _analytically_ _continuable_ _as_ _a_
_meromorphic_ _function_ _along_ _all_ _paths_ _in_ **P** [1] ∖ _{_ 0 _, δ,_ 1 _, ∞},_ _for_ _some_ _δ_ _∈_ ( _−∞,_ 1) _._

_Then_

_f_ ( _x_ ) = _Q_ 0( _x_ ) + _Q_ 1( _x_ ) log(1 _−_ _x_ ) + _Q_ 2( _x_ ) log [2] (1 _−_ _x_ ) (2.8.5)

_for_ _some_ _rational_ _functions_ _of_ _the_ _form_ _Q_ 0 _, Q_ 1 _, Q_ 2 _∈_ **Q** - _x,_ 1 _−_ 1 _x_ - _⊂_ **Q** ( _x_ ) _._

_In_ _particular,_



( _∗_ )



_f_ ( _x_ ) _continues_ _analytically_ _as_ _a_ _meromorphic_ _function_


_along_ _all_ _paths_ _in_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}._



Some immediate applications of part ( _∗_ ) of Theorem 2.8.4 to **Q** -linear independence proofs are treated in § 2.11.12 further down in this introduction, as a
proof-of-concept for our method. It is there that ( _∗_ ) is proved, as an application
of Theorem 2.5.1. To conclude the full Theorem 2.8.4 requires a subtler holonomy
bound and it is carried out in § 6.8.


2.9. **Overconvergence** **and** **univalent** **leaves.** We now turn to the basic mechanism for irrationality proofs by extending the method of Ap´ery limits. We will
follow this in § 2.10 with some explicit examples, and in § 2.11 with a proof-ofconcept application to some new **Q** -linear independence proofs.

Consider Σ _⊂_ **D** _R_ := _{x_ _∈_ **C** : _|x|_ _<_ _R}_ a discrete subset of the open complex
disc of radius _R ∈_ (0 _, ∞_ ] (possibly including the disc center _x_ = 0), and _f_ ( _x_ ) _∈_ **C** _x_
a holomorphic function germ at the center point that continues analytically as� a�


26 F. CALEGARI, V. DIMITROV, AND Y. TANG



holomorphic function along all paths in **D** _R_ ∖ Σ. Let us define the subset Σ [+]



holomorphic function along all paths in **D** _R_ ∖ Σ. Let us define the subset Σ _f_ _[⊂]_ [Σ,]

to necessarily include 0 if 0 _∈_ Σ, to consist of those _β_ _∈_ Σ for which the radial
analytic continuation of _f_ ( _x_ ) _∈_ **C** _x_ from _x_ = 0 towards _x_ = _β_ remains bounded.
We say that the power series _f_ ( _x_ ) is� _overconvergent_ - at Σ [+] _f_ [and] _[ extends to]_ **[ D]** _[R]_ [∖][Σ] _[ as]_

_a_ _multivalued_ _holomorphic_ _function_ . Then the radius of convergence of the initial
power series germ _f_ ( _x_ ) _∈_ **C** _x_ is equal to min _β∈_ ( _{R}∪_ Σ)∖Σ+ _f_ _[|][β][|]_ [.] [The] [following]

                -                 


power series germ _f_ ( _x_ ) _∈_ **C** _x_ is equal to min _β∈_ ( _{R}∪_ Σ)∖Σ+ _f_ _[|][β][|]_ [.] [The] [following]

                -                 
trivial lemma is crucial for our approach to Theorems A and C; we note that this
type of statement on compatibility with integrations becomes completely false if we
replace _holomorphic_ by _meromorphic_ everywhere in the previous paragraph.



**Lemma** **2.9.1.** _There_ _is_ _an_ _equality_ Σ [+] �0 _x_ _[f]_ [(] _[t]_ [)] _[ dt]_ [= Σ] _f_ [+] _[.]_



Given now a holomorphic mapping _φ_ : **D** _→_ **D** _R_ with _φ_ (0) = 0, we can apply
the same notion to the pulled-back power series _f_ ( _φ_ ( _z_ )) _∈_ **C** _z_, which is a _z_ = 0
holomorphic function germ that extends to **D** ∖ _φ_ _[−]_ [1] (Σ) as a multivalued� - holomorphic function. In general, there is no relationship between the overconvergence sets
Σ [+] _[⊂]_ [Σ] _[ ⊂]_ **[D]** _[R]_ [and] - _φ_ _[−]_ [1] (Σ)�+ _[⊂]_ _[φ][−]_ [1][(Σ)] _[ ⊂]_ **[D]** [for] _[f]_ [and] _[φ][∗][f]_ [.]



Σ [+] _f_ _[⊂]_ [Σ] _[ ⊂]_ **[D]** _[R]_ [and] - _φ_ _[−]_ [1] (Σ)�+ _φ_ _[∗]_ _f_ _[⊂]_ _[φ][−]_ [1][(Σ)] _[ ⊂]_ **[D]** [for] _[f]_ [and] _[φ][∗][f]_ [.]

But suppose there is a contractible open neighborhood 0 _∈_ Ω _∈_ **D** on which

_≃_

_φ|_ Ω : Ω _−→_ _φ_ (Ω) is univalent and, therefore, a conformal isomorphism onto the



_f_ _[⊂]_ [Σ] _[ ⊂]_ **[D]** _[R]_ [and]




- _φ_ _[−]_ [1] (Σ)



_≃_

_φ|_ Ω : Ω _−→_ _φ_ (Ω) is univalent and, therefore, a conformal isomorphism onto the

image open neighborhood _φ_ ( _U_ ) _∋_ 0. Assume furthermore that _φ_ _[−]_ [1] (0) = _{_ 0 _}_ and
that each point in _φ_ (Ω) _∩_ Σ [+] _f_ [has] [exactly] [one] [pre-image] [under] [the] [analytic] [map] _[φ]_ [,]

that is:



_φ_ _[−]_ [1][ �]




_⊂_ Ω _._



_φ_ (Ω) _∩_ Σ [+] _f_



_φ_ (Ω) _∩_ Σ [+]



Then, in particular, _f_ ( _φ_ ( _z_ )) is holomorphic on at least Ω:




- _φ_ _[−]_ [1] (Σ) _∩_ Ω



�+
_φ_ _[∗]_ _f_ [=] _[ φ][−]_ [1][ �]



Σ [+] _f_



Σ [+]




_∩_ Ω= _φ_ _[−]_ [1][ �]



Σ [+] _f_ _[∩]_ _[φ]_ [(Ω)]



Σ [+]




_._ (2.9.2)



This is the univalence input we alluded to. If now, in addition, _φ_ ( **D** ) _∩_ Σ =
Σ [+] _f_ _[∩]_ _[φ]_ [(Ω), it follows at once that the multivalued holomorphic function] _[ f]_ [(] _[φ]_ [(] _[z]_ [)) on]



**D** ∖ _φ_ _[−]_ [1] (Σ) = **D** ∖ _φ_ _[−]_ [1][ �]



Σ [+] _f_ _[∩]_ _[φ]_ [(Ω)]




- _φ_ _[−]_ [1] (Σ) _∩_ Ω



�+ [in] [fact] [a] [(single-]
_φ_ _[∗]_ _f_ [is]




= **D** ∖



valued) holomorphic function on the whole disc **D**, that is a convergent power series
on that disc.

We summarize the basic property that we just proved:


**Proposition** **2.9.3.** _Let_ _f_ _∈_ **C** _x_ _be_ _a_ _holomorphic_ _function_ _germ_ _which_ _extends_
_as_ _a_ _multivalued_ _holomorphic_ _function_ - - _on_ _the_ _Riemann_ _surface_ **P** [1] ∖ Σ _,_ _for_ _some_
_finite_ _set_ _of_ _punctures_ Σ _on_ _the_ _Riemann_ _sphere._ _Consider_ _a_ _disjoint_ _partition_
Σ = Σ [0] _⊔_ Σ [1] _,_ _a_ _holomorphic_ _map_ _φ_ : **D** _→_ **P** [1] ∖ Σ [1] _that_ _takes_ _φ_ (0) = 0 _,_ _and_
_a_ _contractible_ _open_ _neighborhood_ 0 _∈_ Ω _⊂_ **D** _on_ _which_ _φ_ _restricts_ _as_ _a_ _univalent_

_≃_

_map_ _(equivalently:_ _φ|_ Ω : Ω _−→_ _φ_ (Ω) _is_ _a_ _conformal_ _isomorphism)._ _We_ _assume_ _that_



_≃_

_map_ _(equivalently:_ _φ|_ Ω : Ω _−→_ _φ_ (Ω) _is_ _a_ _conformal_ _isomorphism)._ _We_ _assume_ _that_

_φ_ _[−]_ [1][ �] Σ [0][�] _⊂_ Ω _and_ _that_ _f_ _∈O_ ( _φ_ (Ω)) _is_ _holomorphic_ _on_ _φ_ (Ω) _._



Σ [0][�]




[1][ �] Σ [0][�] _⊂_ Ω _and_ _that_ _f_ _∈O_ ( _φ_ (Ω)) _is_ _holomorphic_ _on_ _φ_ (Ω) _._

_Then,_ _the_ _pulled-back_ _germ_ _f_ ( _φ_ ( _z_ )) _∈_ **C** _z_ _converges_ _on_ _the_ _full_ _disc_ **D** _._

                      -                       


**Remark** **2.9.4.** The assumptions on the triple ( _φ,_ Ω _,_ Σ) in Proposition 2.9.3 can
alternatively, and slightly more succinctly, be summarized by having a holomorphic mapping _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) that restricts univalently on the contractible
open neighborhood Ω _∋_ 0, and such that _φ_ _[−]_ [1] (Σ) _⊂_ Ωfor the finite puncture set Σ.
We chose the formulation with Σ = Σ [0] _⊔_ Σ [1] to highlight the practical presence of
universal maps _φ_ when the singularity type (Σ [0] _,_ Σ [1] ) is given but the open neighborhood Ω _∋_ 0 is kept unspecified.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 27


2.9.5. _The_ _modular_ _lambda_ _map._ In this general context, the significance of the
modular lambda map (1.2.8) is in the observation that _φ_ ( _z_ ) := _λ_ ( _z_ ) is the universal
map in Proposition 2.9.3 for the case Σ [0] = _{_ 0 _}_ and Σ [1] = _{_ 1 _, ∞}_ (upon keeping fluid
the choice of an unspecified open neighborhood Ω _∋_ 0). Its derivative _λ_ _[′]_ (0) = 16
therefore maximizes the conformal size of any such map. This can be considered
(see Remark 2.11.3 for a direct connection) as the multivalent analog of the role
of the domain Ω= **C** ∖ [1 _, ∞_ ) and the Koebe map _φ_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2] in the
proof of Theorem 2.7.2. Concretely, if _f_ ( _x_ ) _∈_ **C** _x_ continues analytically along
all paths as a holomorphic function on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ - - (an example is any balanced
hypergeometric series), then _f_ ( _λ_ ( _z_ )) _∈_ **C** _z_ converges on the open unit disc _z_ _∈_ **D** .
A basic illustration is the classic Jacobi formula� 


�2



_∞_



_n_ =0




- _n_
=




- _∞_

 

_n_ =0



_q_ _[n]_ [2]



�2 _n_

_n_



�2 � _λ_ ( _q_ )

16



_,_



where the holonomicity in _x_ = _λ_ ( _q_ ) is an expression of the Picard–Fuchs ODE for
the de Rham cohomology of the Legendre elliptic curve over


_Y_ (2) **C** = Spec **C** [ _x,_ 1 _/x,_ 1 _/_ (1 _−_ _x_ )] _._


Our proof of Theorem A will involve a similar expression § 11.1 of the Picard–Fuchs
ODE over the modular curve

_Y_ 0(6) **C** = Spec _[∼]_ **C** [ _x,_ 1 _/x,_ 1 _/_ (1 _−_ _x_ ) _,_ 1 _/_ (1 _−_ 9 _x_ )] _,_


in which _ζ_ (2) and _L_ (2 _, χ−_ 3) emerge as the Eichler periods.


2.10. **First** **irrationality** **proofs.** In Remark 2.8.2 on Conjecture 2.8.1, we observed that the prescribed **Q** [ _x,_ 1 _/_ (1 _−_ _x_ )]-module has direct irrationality implications on special values at points of the form _x_ = 1 _/n_ . However, the method of
our present paper only addresses **Q** ( _x_ )-vector spaces in the framework of Theorem 2.5.1, but not their integral structures over finitely generated **Q** -algebras intermediate between **Q** [ _x_ ] and **Q** ( _x_ ). We now explain how even the cruder **Q** ( _x_ )-form
of Conjecture 2.8.1 (as enhanced by Question 2.8.3) casts a method for establishing
irrationality proofs. These are now in the form of Ap´ery limits, as opposed to the
straight special values of the functions in the relevant holonomic module.

The following expands upon what we have already discussed in the introduction.
The ideal situation is as follows. Given an interesting period _η_, one writes down a
holonomic function _f_ ( _x_ ) with coefficients in **Q** ( _η_ ). Assuming for the contradiction
that _η_ _∈_ **Q** and hence _f_ ( _x_ ) _∈_ **Q** _x_, this function (together with its derivatives)
provides a space of holonomic functions� - of some explicit denominator type and
dimension over **Q** ( _x_ ). In addition, depending on the circumstances, there will
also exist other known functions in this space. Considerations of monodromy (or
otherwise) typically allow one to show that this space of known functions is **Q** ( _x_ )
(and even **C** ( _x_ ))-linearly independent from the functions coming from _f_ ( _x_ ). If the
lower bound coming from the span of such functions exceeds the upper bounds from
our theorem, we obtain the desired irrationality of _η_ .

Consider, for instance, our task to establish the **Q** -linear dependence 1 _, ζ_ (2), and
_L_ (2 _, χ−_ 3). The ideal scenario would be to use a putative **Q** -linear dependence to
write down such an _f_ ( _x_ ) with denominators of type _τ_ = [1 _,_ 2 _, . . ., n_ ] [2] which extends holomorphically along all paths in **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_, but such that _f_ ( _x_ ) is _not_
in the **Q** ( _x_ )-vector space generated by the five functions in Conjecture 2.8.1. Then


28 F. CALEGARI, V. DIMITROV, AND Y. TANG


Conjecture 2.8.1 would immediately give a contradiction. This is not possible, but
clearly we can get away with something weaker. As mentioned, we _can_ prove a
bound of 9 on the dimension of such functions. Now such a bound would still be
sufficient as long as the span of _f_ ( _x_ ) and its derivatives were linearly independent
from these five functions and gave a complementary **Q** ( _x_ )-vector space of dimension
at least 5. In practice, even this fails in two respects. First, the function _f_ ( _x_ ) we
construct only generates a holonomic module of dimension 4. Second, the function _f_ ( _x_ ) has additional singularities at paths in **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ to both _δ_ = 1 _/_ 9
and _δ_ = _−_ 1 _/_ 8. It turns out that we can still bound the space of functions by 9 with
these additional singularities, but the numerology still falls _just_ short of our desired
application. Instead, we have to additionally also include _integrations_ of these (and
other) functions into our story, and this is how we ultimately achieve the proof of
Theorem A, which is perhaps the most subtle of our applications. It seems useful,
however, to give examples where the approach as described above works directly,
first by reproving the (known by Lambert in 1761!) irrationality of log 3, and then
(in Theorem 2.11.17) to devising a new irrationality result.


**Basic** **Remark** **2.10.1.** Turning now to the main style of applications of holonomy bounds to irrationality proofs, the following is a simple example due to
Zudilin [Zud17, § 3], in which case (ii), but not case (i) of Theorem 2.7.10 provides
an irrationality proof of the period log 3 out of the consideration of the integrals



1
_f_ ( _x_ ) := ~~_√_~~

1 _−_ 4 _x_ + _x_ [2]




- _x_


~~_√_~~
2 _−_ 3



_dt_
~~_√_~~

1 _−_ 4 _t_ + _t_ [2]



(2.10.2)



= [1]

2



_∞_



_n_ =0



( _bn −_ _an_ log 3) _·_ _[x]_ 2 _[n][n]_ _[,]_ _an_ _∈_ **Z** _,_ [1 _, . . ., n_ ] _bn_ _∈_ **Z** _,_ _∀n ∈_ **N** _._



( _bn −_ _an_ log 3) _·_ _[x][n]_



For the second line, we use the binomial expansion of (1 _−_ 4 _x_ + _x_ [2] ) _[−]_ [1] _[/]_ [2] _∈_ **Z** _x/_ 2 and

_√_ _√_

the fact that _−_ log �2 _−_ _x_ + 1 _−_ 4 _x_ + _x_ [2][�] is an explicit primitive of 1 _/_ 1 _−_ - 4 _x_ - + _x_ [2]



_√_
�2 _−_ _x_ +



_√_



1 _−_ 4 _x_ + _x_ [2][�] is an explicit primitive of 1 _/_



the fact that _−_ log �2 _−_ _x_ + 1 _−_ 4 _x_ + _x_ [2][�] is an explicit primitive of 1 _/_ 1 _−_ 4 _x_ + _x_ [2] .

Of course, _f_ ( _x_ ) is not a _G_ -function as it has transcendental coefficients from
involving log 3; rather, it is a **C** -linear combination of two _G_ -functions on **P** [1] ∖ _{_ 2 _±_
_√_



3 _, ∞}_, and log 3 _∈_ **C** gets characterized as the unique (holonomic) coefficient in
such a combination to give a branch regular (holomorphic) at the smaller singularity

_√_

_x_ = 2 _−_ 3. (This is rather transparently revealed by the fact that both factors

_√_

in (2.10.2) switch sign after a simple loop going around that singularity _x_ = 2 _−_ 3,

_√_

and thus their product has no monodromy at _x_ = 2 _−_ 3.)

But we can turn this around and get an irrationality proof of log 3 _∈/_ **Q** as an
application of Theorem 2.7.10 (and, hence, ultimately of the univalent holonomy
bound). Proving log 3 _∈/_ **Q** means precisely proving that _f_ (2 _x_ ) _∈/_ **Q** _x_ . Suppose
not. Then _f_ (2 _x_ ) _∈_ **Q** _x_ has, upon clearing a fixed positive integer �denominator,�
visibly the type (2.7.11� )�with _r_ = 1 and ( _b_ 1 _, . . ., br_ ) = (1). At the same time, by
construction we have _f_ (2 _x_ ) holomorphic on the domain



_√_



_√_



_√_







_x ∈_ Ω:= **C** ∖


of Riemann mapping radius




- _√_
2 +



3
_, ∞_
2



_√_



_ρ_ (Ω _,_ 0) = 2(2 +



3) = 7 _._ 4641 _. . . >_ 4 _._ 481689 _. . ._ = _e_ [3] _[/]_ [2] _._


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 29



Theorem 2.7.10 (ii) proves that every such function _f_ (2 _x_ ) has to be a rational
function. Obviously, the putative function from (2.10.2) (which would only have
existed had log 3 been a rational number) is not rational, and so contrapositively
this argument gives a proof of the irrationality of log 3.

_√_

And yet, as 2 + 3 = 3 _._ 73205 _. . ._ _<_ 5 _._ 43656 _. . ._ = 2 _e_, the 2 _[n]_ [1 _, . . ., n_ ] denomi
nators growth rate _√_ in these approximations log 3 _≈_ _bn/an_ exceeds the reciprocal of
the decay rate 2 _−_ 3 of the error _|_ log 3 _−_ _bn/an|_ of the approximations. In other

words, case (ii) applies in the theorem, whereas case (i) does not. Thus we find
an irrationality proof, by _G_ -function methods, without actually constructing any
rapidly convergent explicit ( _holonomic_ ) rational approximants. (A more complicated construction [Sal07, Sor16] to pass the latter requirement is known in the
case of log 3, but not for say log _p_ where _p_ is any sufficiently big prime.)

As we will see, the usefulness of Theorem 2.5.1 lies in the possibility of using

- instead of domains Ω _⊂_ **C** as on this example - _multivalent_ mappings such
as _φ_ ( _z_ ) := _λ_ ( _z_ ), a holomorphic function on **D** whose derivative _|φ_ _[′]_ (0) _|_ = 16 _>_
_e_ [2] fortuitously exceeds the growth rate of the [1 _, . . ., n_ ] [2] layer of denominators
common to several linear independence problems of interest here (including the
case of Theorems A and C), and which applies to the holonomic functions on
**P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ . _△_


2.11. **The** **multivalent** **case:** **first** **new** **linear** **independence** **results.** In this
section, we prove half of Theorem 2.8.4 - namely, part ( _∗_ ) - using a multivalent
map _φ_ in Theorem 2.5.1, and derive as a consequence a first **Q** -linear independence
proof which, unlike with Basic Remark 2.10.1 to which it is otherwise entirely similar, is actually a new result. The second half of Theorem 2.8.4, which is irrelevant
to this application, will be proved in § 6.8.

A key point to observe is that we shall definitely need a multivalent choice for _φ_ .


**Basic** **Remark** **2.11.1.** Koebe’s quarter theorem states that _|φ_ _[′]_ (0) _|_ _≤_ 4 for all
univalent holomorphic maps of pointed domains _φ_ : ( **D** _,_ 0) _→_ ( **C** ∖ _{_ 1 _},_ 0), and that
equality holds if and only if _φ_ ( _z_ ) = _G_ ( _cz_ ) with _|c|_ = 1, where



And yet, as 2 +



_√_



_√_



�2



4 _z_
_G_ ( _z_ ) := (1 + _z_ ) [2] [= 1] _[ −]_




- 1 _−_ _z_

1 + _z_



is _Koebe’s_ _extremal_ _function_, the Riemann uniformization map at the origin of the
slit complex plane **C** ∖ [1 _, ∞_ ). In particular, if we restrict _φ_ to univalent maps in
Theorem 2.5.1 then we cannot hope to prove Theorem 2.8.4 since then


_|φ_ _[′]_ (0) _| ≤_ 4 _<_ 4 _._ 481689 _. . ._ = _e_ [3] _[/]_ [2] _._


The Koebe map is 1 : 1 on the open unit disc but it extends to a 2 : 1 rational
map **C** ∖ _{±_ 1 _}_ _→_ **C** ∖ _{_ 1 _}_ . Pre-composing this quadratic rational map with the
Riemann uniformization map **D** _→_ **C** ∖ (( _−∞, −_ 1] _∪_ [1 _, ∞_ )), which is simply the
map ~~�~~ _G_ ( _z_ [2] ) = 2 _z/_ (1 + _z_ [2] ), we end up with the bivalent map



�4
_._



(1 + _z_ ) [4] [= 1] _[ −]_



_φ_ : **D** _→_ **C** ∖ _{_ 1 _},_ _φ_ ( _z_ ) := _G_



��
_G_ ( _z_ [2] )




= [8(] _[z]_ [ +] _[ z]_ [3][)]




- 1 _−_ _z_

1 + _z_



(2.11.2)
In the present section, analogously to the role of Koebe’s univalent map for the proof
of Theorem 2.7.2, we make a use of the basic properties of the bivalent map (2.11.2).

_≃_

This map bijects ( _−_ 1 _,_ 1) _−→_ ( _−∞,_ 1) and is bivalent on **D** ∖ ( _−_ 1 _,_ 1), taking either


30 F. CALEGARI, V. DIMITROV, AND Y. TANG


of the two connected halves conformally isomorphically onto **C** ∖ ( _−∞,_ 1]. This
shows in particular that the case _φ_ : ( **D** _,_ 0) _→_ ( **C** ∖ _{_ 1 _},_ 0) in Proposition 2.9.3
with Σ [1] = _{_ 1 _, ∞}_ and an _arbitrary_ Σ [0] _⊂_ ( _−∞,_ 1) can have a derivative as big as
_|φ_ _[′]_ (0) _|_ = 8. _△_


The continuation of this construction explains the central role of the modular
lambda map in our paper:


**Remark** **2.11.3.** We can repeat the process of getting from _G_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2]

to _G_ - ~~�~~ _G_ ( _z_ [2] )� = 8( _z_ + _z_ [3] ) _/_ (1 + _z_ ) [4] by post-composing next with the Riemann


map of the complement in **C** of the union of the four normal external rays out
from the fourth roots of unity _z_ = _±i_ (the points that give additional zeros of the
map (2.11.2), that we want to avoid having for Σ [0] = _{_ 0 _}_ ) and _z_ = _±_ 1 (which give
values 1 and _∞_ for (2.11.2), which we want to avoid having for Σ [1] = _{_ 1 _, ∞}_ ). But
the Riemann map of this **Z** _/_ 4-rotationally symmetrically slit region is just [�] 4 _G_ ( _z_ [4] ).
The result is the quadrivalent map



to _G_




- ~~�~~ _G_ ( _z_ [2] )




- [�]



= [8]



_√_

2 �1 + _z_ [2][�][2] _[ √]_ 1 + _z_ [4]

- _√_ _√_ �4
_z_ 2 + 1 + _z_ [4]



_√_



_√_



_√_
2 +



_φ_ : **D** _→_ **C** ∖ _{_ 1 _},_ _φ_ ( _z_ ) := _G_




- ~~�~~

_G_




- ~~�~~ _G_ ( _z_ [4] )� [�]



�4 _,_
1 + _z_ [4]



(2.11.4)

_√_

which has the bigger derivative _φ_ _[′]_ (0) = 8 2 while still serving in Proposition 2.9.3

for the case Σ [0] = _{_ 0 _}_ and Σ [1] = _{_ 1 _, ∞}_ .

Continuing these iterations, we find that the nesting with _n_ square roots








- ~~�~~ _· · · G_ ( _z_ [2] _[n]_ )� [�]  (2.11.5)



_φn_ : **D** _→_ **C** ∖ _{_ 1 _},_ _φn_ ( _z_ ) := _G_








~~�~~

�� _G_




- ~~�~~

_G_



continues to serve in the Σ [0] = _{_ 0 _},_ Σ [1] = _{_ 1 _, ∞}_ case of (2.9.3), while having the
derivative

_φ_ _[′]_ _n_ [(0) = 4][1+] [1] 2 [+] [1] 4 [+] _[...]_ [+] 2 [1] ~~_[n]_~~ = 16 [1] _[−]_ [2] _[−][n][−]_ [1] _._ (2.11.6)

This constructs a sequence of 2-solvable algebraic power series _φ_ 0( _q_ ) _, φ_ 1( _q_ ) _, φ_ 2( _q_ ) _, . . ._
wise,in **C** - _q_ as� starting with the Koebe mapwell as locally uniformly on _φq_ 0( _∈q_ ) = 4 **D**, to _q/_ (1+the _q_ modular) [2] and converging coefficients-lambda map (1.2.8).
The latter fact was known in essence to Landen, Legendre, and Gauss [BB98, § 1]




_[′]_ _n_ [(0) = 4][1+] [1] 2



_φ_ _[′]_




- _a_ + _b_




 
_ab_ . _△_



in the form of the _arithmetic-geometric_ _mean_ _iteration_ ( _a, b_ ) ⇝


We base our proof of Theorem 2.8.4 on the bivalent example



_√_

+ _b_

2 _[,]_



_φ_ ( _z_ ) := _G_



�� _G_ ( _z_ [2] ) = 8( _z_ + _z_ [3] ) _/_ (1 + _z_ ) [4]



from Basic Remark 2.11.1. Crucially, the restriction to **D** of this rational map has

_≃_

the fairly big derivative _φ_ _[′]_ (0) = 8 all the while inducing a bijection ( _−_ 1 _,_ 1) _−→_



_≃_

the fairly big derivative _φ_ _[′]_ (0) = 8 all the while inducing a bijection ( _−_ 1 _,_ 1) _−→_

_≃_

( _−∞,_ 1) and conformal isomorphisms **D** _∩{_ im( _z_ ) _>_ 0 _}_ _−→_ **C** ∖ ( _−∞,_ 1] and **D** _∩_



_≃_

( _−∞,_ 1) and conformal isomorphisms **D** _∩{_ im( _z_ ) _>_ 0 _}_ _−→_ **C** ∖ ( _−∞,_ 1] and **D** _∩_

_≃_

_{_ im( _z_ ) _<_ 0 _}_ _−→_ **C** ∖ ( _−∞,_ 1].



_≃_

_{_ im( _z_ ) _<_ 0 _}_ _−→_ **C** ∖ ( _−∞,_ 1].

The rationality of this basic function also allows for an explicit formula of the
double integral occurring in the holonomy bound (2.5.4).



**Lemma** **2.11.7.** _The_ _Bost–Charles_ _double_ _integral_ _of_ _the_ _map_


_φ_ ( _z_ ) := 8( _z_ + _z_ [3] ) _/_ (1 + _z_ ) [4]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 31



_has_ _the_ _following_ _explicit_ _evaluation:_

��




[4] _[G]_
**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [) = log 8 +] _π_



(2.11.8)
_π_ _[,]_



_where_ _G_ := _L_ (2 _, χ−_ 4) _is_ _the_ _Catalan_ _constant._


_Proof._ This time, to compare with the proof of the univalent case of Theorem 2.7.1,
we have the factorization



_φ_ ( _z_ ) _−_ _φ_ ( _w_ )



) _−_ _φ_ ( _w_ )

= 8 [(1] _[ −]_ _[zw]_ [)(1 +] _[ ix][ −]_ _[iy][ −]_ _[xy]_ [)(1] _[ −]_ _[ix]_ [ +] _[ iy][ −]_ _[xy]_ [)]
_z −_ _w_ (1 + _z_ ) [4] (1 + _w_ ) [4]



_,_ (2.11.9)
(1 + _z_ ) [4] (1 + _w_ ) [4]



which does have zeros on the unit polydisc **D** [2] : the Bost–Charles _overflow_ [BC22,
§ 5] is positive, and it equals the Mahler measure



_m_



�1 + _x_ [2] + _y_ [2] _−_ 4 _xy_ + _x_ [2] _y_ [2][�] = _m_ (1 + _ix −_ _iy −_ _xy_ ) + _m_ (1 _−_ _ix_ + _iy −_ _xy_ )


= 2 _m_ (1 + _x_ + _y −_ _xy_ ) = 4 _G/π,_



where the two integrals make the respective unimodular change of variables ( _x, y_ ) ⇝
( _±ix, ∓iy_ ), and the last evaluation is due to Smyth [Boy98]. 

We will divide the proof of Theorem 2.8.4 into two parts: property ( _∗_ ) in our
statement of the theorem, regarding the meromorphic extendability through _δ_ in all
analytic continuations; and the derivation of the full form (2.8.5) granting ( _∗_ ). We
now prove the first part — property ( _∗_ ) — and derive from it a showcase application
in § 2.11.12 to **Q** -linear independence. The second part is subtler and will be proved
in § 6.8 based on the refined holonomy bound Theorem 6.0.2.


_Proof_ _of_ _part_ ( _∗_ ) _in_ _Theorem_ _2.8.4._ Suppose to the contrary that there exists a
_δ_ _∈_ ( _−∞,_ 1) ∖ _{_ 0 _}_ such that _f_ ( _x_ ) converges on _|x|_ _<_ 1 while having analytic
continuations along all paths in **P** [1] ∖ _{_ 0 _, δ,_ 1 _, ∞}_ and with eventually a nontrivial
local monodromy around _x_ = _δ_ . Consider the M¨obius involution _x_ _�→_ _x/_ ( _x −_ 1)
that fixes the origin of the expansions, preserves the [1 _, . . ., n_ ][1 _, . . ., n/_ 2] denominators type, exchanges the punctures 1 _↔∞_, and maps _δ_ _↔_ _δ/_ ( _δ_ _−_ 1) to a
different puncture (since _δ_ = 2), which is also in ( _−∞,_ 1). Then the formal power
series _f_ - _x/_ ( _x −_ 1)� _∈_ **Q** _x_ has similar properties to _f_ ( _x_ ), except now for having



series _f_ - _x/_ ( _x −_ 1)� _∈_ **Q** _x_ has similar properties to _f_ ( _x_ ), except now for having

meromorphic continuations� - along all paths in **P** [1] ∖ �0 _, δ/_ ( _δ_ _−_ 1) _,_ 1 _, ∞_ - and with




- _x/_ ( _x −_ 1)



meromorphic continuations along all paths in **P** [1] ∖ �0 _, δ/_ ( _δ_ _−_ 1) _,_ 1 _, ∞_ - and with

eventually a nontrivial local monodromy around _x_ = _δ/_ ( _δ −_ 1). As _δ_ = _δ/_ ( _δ −_ 1),
it follows at once that the following five functions, all of the [1 _, . . ., n_ ][1 _, . . ., n/_ 2]
denominator type, are **C** ( _x_ )-linearly independent:



1 _,_ log(1 _−_ _x_ ) _,_ log [2] (1 _−_ _x_ ) _,_ _f_ ( _x_ ) _,_ _f_


We use Theorem 2.5.1 with the 5 _×_ 2 array




- _x_
_x −_ 1


�t
_,_




_._ (2.11.10)



**b** :=




- 0 1 1 1 1
0 0 21 12 21



corresponding to the denominator types in the ordered list (2.11.10). We calculate



_τ_ ( **b** ) = [1] _[ ·]_ [ 0 + 3] _[ ·]_ [ 1 + (5 + 7 + 9)] _[ ·]_ [ (3] _[/]_ [2)]



(2.11.11)
50 [= 1] _[.]_ [38] _[.]_




_[ ·]_ [ (3] _[/]_ [2)]

= [69]
5 [2] 50



For the map _φ_, we select

_φ_ ( _z_ ) := [8(] _[z]_ [ +] _[ z]_ [3][)]

(1 + _z_ ) [4] [= 8] _[z][ −]_ [32] _[z]_ [2][ + 88] _[z]_ [3] _[ −]_ [192] _[z]_ [4][ +] _[ . . .,]_


32 F. CALEGARI, V. DIMITROV, AND Y. TANG


whose basic implications we discussed in Basic Remark 2.11.1. This map meets the
criteria in Proposition 2.9.3 for Σ [1] := _{_ 1 _, ∞}_ and Σ [0] := _{_ 0 _, δ, δ/_ ( _δ −_ 1) _} ⊂_ ( _−∞,_ 1),
and with _f_ ( _x_ ) replaced by _Q_ ( _x_ ) _f_ ( _x_ ) for a suitable non-zero polynomial _Q ∈_ **C** [ _x_ ] ∖
_{_ 0 _}_ such that _Q_ ( _x_ ) _f_ ( _x_ ) and _Q_ ( _x_ ) _f_ ( _x/_ ( _x_ _−_ 1)) are _holomorphic_ (rather than merely
meromorphic) under analytic continuation along the _φ∗_ -images of all paths in **D** ∖
_{_ 0 _}_ . For the **Q** ( _x_ )-linear span _H_ of the five functions (2.11.10), Proposition 2.9.3
thus gives _φ_ _[∗]_ _H ⊂M_ ( **D** ), supplying the analyticity hypotheses for Theorem 2.5.1.

By Lemma 2.11.7, the holonomy bound (2.5.4) becomes

5 = _m ≤_ [log 8 + (4] _[G/π]_ [)]
log 8 _−_ 69 _/_ 50 [= 4] _[.]_ [640395] _[ . . .,]_


a contradiction. 

2.11.12. _Some mixed periods._ We give an application to irrationality of the theorem
we just proved.


**Lemma** **2.11.13.** _Define_



1
_HA_ ( _x_ ) := ~~_√_~~ _∈_ **Z** _x_ _,_
1 _−_ 4 _x_      -      


1
_HB_ ( _x_ ) := ~~_√_~~
1 _−_ 4 _x_

1
_HC_ ( _x_ ) := ~~_√_~~
1 _−_ 4 _x_

1
_HD_ ( _x_ ) := ~~_√_~~
1 _−_ 4 _x_




- _x_



0

- _x_


0

- _x_


0



1 1
~~_√_~~ _dt ∈_ **Q** _x_ _,_
1 _−_ _t_ 1 _−_ 4 _t_ - 
log(1 _−_ _t_ )

_t_ ~~_[√]_~~ 1 _−_ 4 _t_ _[dt][ ∈]_ **[Q]** [�] _[x]_ [�] _[,]_

log(1 _−_ _t_ ) 1

~~_√_~~ _dt ∈_ **Q** _x_ _._
1 _−_ _t_ 1 _−_ 4 _t_  -  


_Then_ _HA_ ( _x_ ) _,_ _HB_ ( _x_ ) _,_ _HC_ ( _x_ ) _,_ _and_ _HD_ ( _x_ ) _have_ _|x|_ _<_ 1 _/_ 4 _for_ _the_ _convergence_
_disc_ _of_ _their_ _Taylor_ _series,_ _and_ _continue_ _as_ _holomorphic_ _functions_ _along_ _all_ _paths_
_in_ **P** [1] ∖ _{_ 0 _,_ 1 _/_ 4 _,_ 1 _, ∞}._ _They_ _have_ _the_ _respective_ _denominator_ _types_ 1 _,_ _for_ _HA;_

[1 _,_ 2 _, . . ., n_ ] _,_ _for_ _HB_ _and_ [1 _,_ 2 _, . . ., n_ ][1 _,_ 2 _, . . ., n/_ 2] _,_ _for_ _HC_ _and_ _HD._ _A_ _simple_ _coun-_
_terclockwise_ _loop_ _encircling_ _the_ _singularity_ _x_ = 1 _/_ 4 _induces_ _the_ _following_ _unipotent_
_local_ _monodromy_ _operator:_


_T_ ( _HA_ ) = _−_ _HA_ = _HA −_ 2 _HA,_

_T_ ( _HB_ ) = _HB_ _−_ 2 _L_ (1 _, χ−_ 3) _HA,_



_T_ ( _HC_ ) = _HC_ + _[π]_ [2]

9 _[H][A][,]_

_T_ ( _HD_ ) = _HD −_ 2 ( _L_ (1 _, χ−_ 3) log 3 _−_ _L_ (2 _, χ−_ 3)) _HA._



(2.11.14)



_We_ _also_ _have_



_π_
_L_ (1 _, χ−_ 3) = ~~_√_~~ (2.11.15)
3 3 _[.]_



_Proof._ All are straightforward; we indicate the computation of the _x_ = 1 _/_ 4 local
monodromy operator _T_ . The first equation, _T_ ( _HA_ ) = _−HA_, is evident as the analytic continuation must be the unique algebraic conjugate. The equation for _T_ ( _HB_ )
follows from (2.11.15) and the closed form integration evaluation (and integration

_√_

by parts using arctan(1 _/_ 3) = _π/_ 6)



_√_



3) = _π/_ 6)



_π_
_HB_ ( _x_ ) = ~~_√_~~
3



~~_√_~~
3 _[H][A]_ [(] _[x]_ [)] _[ −]_ [2] 3



arctan ~~�~~ 1 _−_ 34 _x_

~~_√_~~ _,_ (2.11.16)
1 _−_ 4 _x_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 33


where the second term is regular at _x_ = 1 _/_ 4. In general, just like in Basic Remark 2.10.1, for any meromorphic function _f_ ( _x_ ) around _x_ = 1 _/_ 4 we have the
meromorphy of ~~_√_~~ 1 _−_ 1 4 _x_ �1 _x/_ 4 ~~_√_~~ _f_ 1( _−t_ )4 _t dt_ near _x_ = 1 _/_ 4 (with both factors switching

signs under the monodromy operator _T_ ). Consequently, the _x_ = 1 _/_ 4 monodromy
operator _T_ acts by


_T_ ( _HA_ ) = _−HA_ = _HA −_ 2 _HA,_



_T_ ( _HB_ ) = _HB_ _−_ 2 _HA_


_T_ ( _HC_ ) = _HC_ _−_ 2 _HA_


_T_ ( _HD_ ) = _HD −_ 2 _HA_




- 1 _/_ 4


0

- 1 _/_ 4


0

- 1 _/_ 4


0



1 1
~~_√_~~ _dt,_
1 _−_ _t_ 1 _−_ 4 _t_


log(1 _−_ _t_ )

_t_ ~~_[√]_~~ 1 _−_ 4 _t_ _[dt,]_


log(1 _−_ _t_ ) 1

~~_√_~~ _dt._
1 _−_ _t_ 1 _−_ 4 _t_



Fairly straightforward integrations reveal the holonomic coefficients




        - 1 _/_ 4


0


reaffirming (2.11.16), and



1 1 _π_
~~_√_~~ _dt_ = ~~_√_~~
1 _−_ _t_ 1 _−_ 4 _t_ 3



3 [=] _[ L]_ [(1] _[, χ][−]_ [3][)] _[,]_




- 1 _/_ 4


0



log(1 _−_ _t_ )

_t_ ~~_[√]_~~ 1 _−_ 4 _t_ _[dt]_ [ =] _[ −]_ _[π]_ 18 [2]



log(1 _−_ _t_ )



18 _[.]_



Lastly, an only slightly more involved integration - or a computing package leads to the evaluation of








- log(1 _−_ _x_ ) 1
~~_√_~~
1 _−_ _x_ 1 _−_ 4 _x dx_






as




~~�~~ 1 _−_ 4 _x_

3



_V_ ( _x_ ) :=






arctan




4(1 _−_ _x_ )
log �1 + ~~�~~ 1 _−_ 34 _x_ �2




_−_ ~~_√_~~ [2] _[i]_

3






arctan





- 1 _−_ 4 _x_

_−_ _i_
3
























- 4 _x_ 3 _−_ 1 _−_ 1

- 4 _x_ 3 _−_ 1 + 1






 _,_



+ ~~_√_~~ [2] _[i]_

3






Li2



whereupon the familiar formulas

arctan ~~_√_~~ [1] _[π]_

3 [=] 6 _[,]_

_π_
_L_ (1 _, χ−_ 3) = ~~_√_~~
3



3 _[,]_



Li2( _−_ 1) = _−_ _[π]_ [2]

12 _[,]_



_√_

3
2 _[L]_ [(2] _[, χ][−]_ [3][)]



= _−_ _[π]_ [2]

18 [+] _[ i]_



Li2




_e_ [2] _[πi/]_ [3][�]



straightforwardly evaluate the requisite holonomic coefficient




- 1 _/_ 4


0



log(1 _−_ _t_ ) 1

~~_√_~~ _dt_ = _V_ (1 _/_ 4) _−_ _V_ (0) = _L_ (1 _, χ−_ 3) log 3 _−_ _L_ (2 _, χ−_ 3) _._
1 _−_ _t_ 1 _−_ 4 _t_


34 F. CALEGARI, V. DIMITROV, AND Y. TANG


The lemma follows from these integral evaluations. The special value (2.11.15),
which we used in the preceding derivation, is none other than the Dirichlet class
number formula for the complex quadratic field **Q** ( _[√]_ _−_ 3). 

From part ( _∗_ ) that we already proved in Theorem 2.8.4 (assuming Theorem 2.5.1,
whose treatment is in § 7), we can thus readily derive a **Q** -linear independence
result out of the circumstance that the _x_ = 1 _/_ 4 local monodromy operator _T_
simultaneously transforms _HA, HB, HC_, and _HD_ by a scalar multiple of the common
function _HA_ . The linear independence thus sifting through is for the holonomic
coefficients in these monodromies:


**Theorem** **2.11.17.** _The_ _four_ _periods_



_π_
1 _,_ ~~_√_~~



_π_ [2] _,_ 3 _L_ (2 _, χ−_ 3) _−_ ~~_√_~~ _[π]_
3 _[,]_



3 [log 3]



_are_ **Q** _-linearly_ _independent._

_In_ _particular,_ _the_ _Mahler_ _measure_



(1 + _e_ [2] _[πis]_ + _e_ [2] _[πit]_ ) [4]
���� 3




 - (1 + _x_ + _y_ )4

_m_

3




=




- 1 - 1

log

0 0



_ds dt_ _∈/_ **Q** (2.11.18)
����



_is_ _irrational._


_Proof._ By Lemma 2.11.13, a **C** -linear combination


_f_ ( _x_ ) = _aHA_ ( _x_ ) + _bHB_ ( _x_ ) + _cHC_ ( _x_ ) + _dHD_ ( _x_ ) (2.11.19)


overconverges at the singularity _x_ = 1 _/_ 4 if and only if




    - _π_
~~_√_~~

3 _[−]_ _[c]_ _[π]_ 18 [2] [+] _[ d]_ 3




      = 0 _._
3 [log 3] _[ −]_ _[L]_ [(2] _[, χ][−]_ [3][)]



_a_ + _b_ ~~_√_~~ _[π]_

3



_a_ + _b_ ~~_√_~~ _[π]_



If this relation held with some nonzero integer vector ( _a, b, c, d_ ) _∈_ **Z** [4] ∖ _{_ (0 _,_ 0 _,_ 0 _,_ 0) _}_,
the combination (2.11.19) would have had all the requirements of Theorem 2.8.4
with _δ_ := 1 _/_ 4. Yet, clearly, _f_ ( _x_ ) does not vary holonomically on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_,
only on **P** [1] ∖ _{_ 0 _, δ,_ 1 _, ∞}_ = **P** [1] ∖ _{_ 0 _,_ 1 _/_ 4 _,_ 1 _, ∞}_ .

The irrationality of the Mahler measure (2.11.18) follows immediately by Smyth’s
formula (1.1.2), which we can rewrite as



_√_



_m_




- (1 + _x_ + _y_ )4


3




= 4 _m_ (1 + _x_ + _y_ ) _−_ log 3



= [3]



3
_π_ _[L]_ [(2] _[, χ][−]_ [3][)] _[ −]_ [log 3 =]



3 _L_ (2 _, χ−_ 2) _−_ ~~_√_~~ _π_



_π_



3 [log 3]



~~_√_~~ _._

- 3



This concludes the proof assuming Theorem 2.5.1, which we already proved to
imply the requisite part ( _∗_ ) of Theorem 2.8.4.

Theorem 2.5.1 will be proved in § 7, and the full Theorem 2.8.4 (which we did
not need in the preceding argument) will be completed in § 6.8. 

2.12. **How** **we** **prove** **holonomy** **bounds.** We distinguish three principal steps:

(i) Setting up an auxiliary polynomials module ( _Q_ 1 _, . . ., Qm_ ), by which we



consider auxiliary functions such as _F_ := [�] _i_ _[m]_



consider auxiliary functions such as _F_ := [�] _i_ =1 _[Q][i][f][i]_ [or] [its] [multivariable]

generalizations.
(ii) Arranging a Dirichlet box principle or Thue–Siegel lemma for the unknown



coefficients of the auxiliary polynomials _Qi_ to have the associated function _F_ vanish to a high order at _x_ = 0.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 35


(iii) Performing a Diophantine analysis of the lowest order coefficient of the

auxiliary function _F_ .

In especially favorable circumstances such as Hermite’s approximants to the exponential function [Her1874, Her1893] or the ensuing approximants to the logarithm
and binomial functions [Chu79, Chu83b], step (ii) is replaced by an explicit construction of the requisite polynomials _Qi_ . Some simplest examples are discussed
in § 3.3. Such constructions, in the rare occasions that they are possible, usually
lead to stronger quantitative results than (ii). For our intricate applications, however, as well as for the abstract theorems, some form of the Dirichlet box principle
is essential.

The simplest arrangement, which already obtains _some_ (rather poor) holonomy
bound on the maximal number _m_ of **Q** ( _x_ )-linearly independent functions, is the
following. A commonly used corollary of Siegel’s lemma [BG06, Lemma 2.9.1] states
that for a linear homogeneous system of _M_ linear equations in which the coefficients
are rational integers of absolute values bounded exponentially in a parameter _α_,
while the number _N_ of free variables is no less than twice the number of equations to
be solved ( _N_ _≥_ 2 _M_ ), there exist solutions whose components are rational integers,
not all zero, and with absolute values bounded exponentially in max ( _α,_ log _N_ ).
(Cramer’s formula constructs explicitly a nonzero solution of the linear system as
soon as the number of free variables strictly exceeds the number of equations; but
the determinantal expression of this solution gives in general a bound which is
exponential in _Mα_ rather than _α_ ; in our setting with _M_ _≍_ _α_, this means that the
Cramer solution is bounded exponentially in _α_ [2] rather than _α_ . For Hermite–Pad´e
approximants to holonomic functions this is not a methodological limitation but
actually the correct size in a majority of naturally occurring cases; cf. [BC97b] for
a complete study of the algebraic case.)

Following Thue [Thu77, § 11], we can improve the upper bound on the solution
of the linear system, from exponential in _α_ to asymptotically subexponential in _α_,
by using _N_ = (1 + _C_ ) _M_ free variables for a large constant _C_ . Siegel’s lemma
then supplies nontrivial solutions in rational integers bounded in magnitude by
exp - _O_ ( _α/C_ ) �; this becomes subexponential in the asymptotic where _C_ _→∞_



exp - _O_ ( _α/C_ ) �; this becomes subexponential in the asymptotic where _C_ _→∞_

after _α_ _→∞_ . Hence, if we have a **Q** ( _x_ )-linearly independent set _f_ 1 _, . . ., fm_ with
denominators of the type _A_ _[n]_ [+1] [1 _, . . ., bn_ ] _[σ]_ and with _m_ sufficiently big with regard to
_A, b, σ_, and the smallest convergence radius of an _fi_ ( _x_ ) (this is ultimately handled
in Lemma 6.2.6, in a high-dimensional setting that we will need for proving our
refined bounds), Siegel’s lemma guarantees the existence of a _nonzero_ auxiliary
function




- _O_ ( _α/C_ )



_F_ ( _x_ ) :=



_m_



_i_ =1



_Qi_ ( _x_ ) _fi_ ( _x_ ) = _βx_ _[n]_ + _O_ ( _x_ _[n]_ [+1] ) _∈_ **Q** - _x_ - _,_ _β_ _∈_ **Q** _[×]_



that vanishes to some high order _n_ at _x_ = 0, all the while involving integer polynomials _Qi_ _∈_ **Z** [ _x_ ] whose degrees and coefficients, taken on the logarithmic scale, [10]

are smaller than an arbitrary desired linear rate _cn_ in the vanishing order _n_ .

But the meaning of “an arbitrary desired linear rate _cn_ ” is that an arbitrarily
small _c_ _>_ 0 is attainable when the number _m_ of independent functions _fi_ ( _x_ ) is
supposed correspondingly large: giving a combined number of as many as _N_ =


10This means that all these polynomials have degrees smaller than _cn_ and rational integer
coefficients with absolute values _≪_ _e_ _[cn]_ .


36 F. CALEGARI, V. DIMITROV, AND Y. TANG


_mD_ undetermined coefficients for the auxiliary polynomial _m_ -tuple ( _Q_ 1 _, . . ., Qm_ ) _∈_
**Z** [ _x_ ] _[⊕]_ deg _[m]_ _<D_ [.] [Making] [this] [quantitative] [will] [ultimately] [read] [into] [holonomy] [bounds]

such as (2.5.4). To explain where those derive from, observe that if the functions
_fi_ ( _x_ ) are of the denominator type [1 _, . . ., b_ 1 _n_ ] _· · ·_ [1 _, . . ., brn_ ], then since the auxiliary
_Qi_ ( _x_ ) have integer coefficients, the lowest order coefficient _β_ _∈_ **Q** _[×]_ is some _nonzero_
rational number of this denominator, hence


1
_|β| ≥_ (2.12.1)

[1 _, . . ., b_ 1 _n_ ] _· · ·_ [1 _, . . ., brn_ ] _[.]_


By the prime number theorem, this gives a Diophantine lower bound by


_e_ _[−]_ [(] _[b]_ [1][+] _[...]_ [+] _[b][r]_ [)] _[n]_ [+] _[o]_ [(] _[n]_ [)]


on that leading coefficient. Now suppose we have a holomorphic mapping _φ_ :
holomorphic( **D** _,_ 0) _→_ ( **C** _,_ ( 0) _convergent_ of derivative) in a _|φ_ neighborhood _[′]_ (0) _|_ _>_ _e_ _[b]_ [1][+] _[...]_ [+] of _[b][r]_ theandclosedturningunitalldisc _fi_ ( _φz_ ( _∈z_ )) **D** _∈_ . Then **C** - _z_ _G_ ( _z_ ) := _z_ _[−][n]_ _F_ ( _φ_ ( _z_ )) = _φ_ _[′]_ (0) _[n]_ _β_ + _O_ ( _z_ ) is a holomorphic function in a neighborhood
of the closed unit disc, but taking an exponentially large value



_r_

- _bh_


_h_ =1




   
_n_ + _o_ ( _n_ )



(2.12.2)







_|G_ (0) _|_ = _|φ_ _[′]_ (0) _|_ _[n]_ _|β| ≥_ exp



��

log _|φ_ _[′]_ (0) _| −_



at the center _z_ = 0 of that disc. Yet, since by construction the degrees of the
polynomials _Qi_ ( _x_ ) are smaller than _cn_ while their coefficients are smaller than _e_ _[cn]_,
we know in this construction that on the unit circle **T** the holomorphic function _G_ ( _z_ )
has the pointwise upper bound




_c_




max



**T** [log] _[ |][φ][|]_




- ��

_· n_ _._ (2.12.3)




_O_



sup

**T**



_|G| ≤_ exp



Since we can make the coefficient _c_ _>_ 0 arbitrarily small upon assuming _m_ to be
correspondingly big, but the maximum principle for holomorphic functions restrains
the left-hand side of (2.12.2) to be not greater than the left-hand side of (2.12.3),
our assumption of the positive rate in the lower bound (2.12.2) sets an upper limitation on the maximal number _m_ of our **Q** ( _x_ )-linearly independent functions _fi_ ( _x_ ).
This dimension bound only depends on the holomorphic mapping _φ_ and on the
positive difference log _|φ_ _[′]_ (0) _| −_ [�] _[r]_ _h_ =1 _[b][h]_ [that] [occurred] [through] [(][2.12.2][).] [We] [call] [it]

an _arithmetic_ _holonomy_ _bound_ due to the Diophantine way it was proved.

For simplicity of this sketch, we assumed the _fi_ ( _φ_ ( _z_ )) to be holomorphic rather
than meromorphic functions on a neighborhood of the closed unit disc. The general
meromorphic case is handled in exactly the same way just by changing the definition
of the holomorphic function _G_ ( _z_ ) to _G_ ( _z_ ) := _h_ ( _z_ ) _z_ _[−][n]_ _F_ ( _φ_ ( _z_ )), where _h_ _∈O_ ( **D** ) is
a holomorphic function on a neighborhood of the closed unit disc that has _h_ (0) = 1
and all _h_ ( _z_ ) _fi_ ( _φ_ ( _z_ )) simultaneously holomorphic on that disc.

In particular, this sketch proves Andr´e’s holonomicity criterion (Corollary 2.6.1),
for by the chain rule, the **Q** ( _x_ )-linear span of all _f_ ( _x_ ) in Corollary 2.6.1 is closed
under the derivation _d/dx_ . This is how holonomy arises out of finiteness theorems.


2.13. **Refined** **methods.** This subsection is a deeper and more technical introduction than the rest of § 2, and it serves as a more detailed summary of the ideas
in the proofs of our holonomy bounds. It is not strictly required for the logic of
these proofs. The reader might therefore opt to skip any part in the following, and
refer back as needed later.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 37


The rudimentary proof method we just described in § 2.12 is completely standard in the subject of Diophantine analysis. It is referred to as Gelfond’s method
in the works of D`ebes [D`eb86] and Andr´e [And89, § VIII.3], and found its first
applications to arithmetic algebraization in the trailblazing work [CC85b, CC85c]
of David and Gregory Chudnovsky. Our Appendix B refines these ideas through
the prism of Perelli and Zannier’s work [PZ84] to re-derive the bound (2.2.3) in our
context, including the _e_ ⇝ 2 coefficient reduction by a single-variable analysis. As
mentioned in § 2.3, for our applications to irrationality, we have two alternative
lines of holonomy bounds: one via high-dimensional techniques (Theorem 6.0.2,
which implies (2.5.5)), and the other via the single variable slopes method (Theorem 7.0.1, which implies Theorem 2.5.1, and its strengthening Theorem 7.1.6). We
now discuss what can be improved in the preceding scheme to obtain these two
lines of refined results separately. We begin with the ideas of the proof of Theorem 6.0.2, based on Diophantine approximation in several variables. The basic idea
can be summarized by saying that our multivariable evaluation module will lose
none of the simplicity of the essentially one-dimensional features similar to § B, yet
it also has all the added flexibility of the Law of Large Numbers inherent in any
Diophantine approximation scheme with _d →∞_ variables.


2.13.1. _The_ _possible_ _vanishing_ _orders._ We can formulate step (i) of the preceding
scheme differently. We do this just as easily in a multivariable framework with **x** :=
( _x_ 1 _, . . ., xd_ ), which as we will see is ultimately advantageous for the proofs upon
working with the _d_ -th Cartesian power of the single-variable evaluation module.
Given

_•_ bea **Q** indexed( **x** )-linearlyby aindependentfinite set _I_ whichset _{f_ **i** for( **x** ) _}_ our **i** _∈I_ purposesof **Q**   - **x**   - formalwill bepowertaken series,a subsetto
_I_ _⊂{_ 1 _, . . ., m}_ _[d]_,

_•_ and a bounded Lebesgue-measurable subset Ω _⊂_ [0 _, ∞_ ) _[d]_,

we can express the preceding argument by introducing a parameter _D_ and taking
( _Q_ 1 _, . . ., Qm_ ), or ( _Q_ **i** ) **i** _∈I_ in this generality, to range from the _auxiliary_ _polynomials_
_module_



_ED,_ _[I]_ Ω [:= Span] **Z**




- **x** **[k]** : **k** _∈_ ( _D ·_ Ω) _∩_ **Z** _[d]_ [�] _[⊕][I]_ _,_



a free **Z** -module of rank _R_ _[I]_



a free **Z** -module of rank _RD,_ _[I]_ Ω [= (1 +] _[ o]_ [(1))(#] _[I]_ [) vol(Ω)] _[D][d]_ [.] [For] [the] [original] [case] [of]

_d_ = 1, _I_ = _{_ 1 _, . . ., m}_, and Ω= [0 _,_ 1), we simplify the notation to _ED_ = **Z** [ _x_ ] _[⊕]_ _<D_ _[m]_ [,]



_d_ = 1, _I_ = _{_ 1 _, . . ., m}_, and Ω= [0 _,_ 1), we simplify the notation to _ED_ = **Z** [ _x_ ] _<D_ [,]

of rank _RD,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ = _mD_ .

The **Q** ( **x** )-linear independence condition on the _f_ **i** ( **x** ) means exactly that, for
all _D_ and Ω, the _evaluation_ _homomorphism_



_ψD_ : _ED,_ _[I]_ Ω _[�][→]_ **[Q]** [�] **[x]** [�] _[,]_ ( _Q_ **i** ) **i** _∈I_ _�→_






**i** _∈I_



_Q_ **i** _f_ **i** _∈_ **Q** - **x** - _,_



is injective. (We drop Ωand _I_ from the notation of _ψD_, as they will ultimately be
considered fixed throughout the procedure, whereas _D_ will be the first asymptotic
parameter to be let _→∞_ .)

In the outline § 2.12, we considered some power series _F_ ( _x_ ) = _βx_ _[n]_ + _O_ ( _x_ _[n]_ [+1] )
from the range of this evaluation map (for _d_ = 1) that vanished at _x_ = 0 to the exact
order _n_ . But the possible leading order exponents **n** _∈_ **N** _[d]_ in any _F_ = [�] **i** _[Q]_ **[i]** _[f]_ **[i]** _[∈]_



order _n_ . But the possible leading order exponents **n** _∈_ **N** _[d]_ in any _F_ = [�] **i** _[Q]_ **[i]** _[f]_ **[i]** _[∈]_

_ED,_ _[I]_ Ω [take up exactly] _[ R]_ _D,_ _[I]_ Ω [= dim] **[Q]** [(] _[E]_ _D,_ _[I]_ Ω _[⊗]_ **[Q]** [) possibilities that depend only on the]

evaluation module ( _ED, ψD_ ), and not on the specific element ( _Q_ **i** ) _∈_ _E_ _[I]_ [.] [These]



_D,_ _[I]_ Ω [take up exactly] _[ R][I]_



_D,_ _[I]_ Ω [= dim] **[Q]** [(] _[E][I]_



_D,_ Ω [.] [These]


38 F. CALEGARI, V. DIMITROV, AND Y. TANG


_(vanishing)_ _filtration_ _jumps_ [11] form a size- _RD,_ _[I]_ Ω [subset] [of] **[N]** _[d]_ [,] [which] [we] [formally]

define in § 3.1.3.

For our final results in this paper, we ultimately only consider single variable
ODEs. The high-dimensional modules _ED,_ _[I]_ Ω [arise] [from] [involving] [the] _[d]_ [-fold] [Carte-]

sian power



_ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[d][}][d]_ = _ED × · · · × ED,_ _f_ **i** ( **x** ) :=



_d_



_s_ =1



_fis_ ( _xs_ ) _,_ of rank ( _mD_ ) _[d]_ _,_ (2.13.2)



of the univariate module _ED_ = _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ generated by the functions _f_ 1 _, . . ., fm_ _∈_

**Q** _x_ of Theorem 2.5.1, and their suitable submodules — this is the idea of measure
concentration in the� - _d →∞_ limit — given by restriction to statistically preponderant subsets Ω _⊂_ [0 _,_ 1) _[d]_ and _I_ _⊂{_ 1 _, . . ., m}_ _[d]_ .

A basic idea for our new developments here over the results in [CDT21, § 2]
is a simple lemma (Corollary 3.1.11) about the commutation in the formations of
Cartesian products of evaluation modules and the sets of vanishing filtration jumps.
Concretely, the ( _mD_ ) _[d]_ filtration jumps of the evaluation module (2.13.2) are at a
Cartesian power set of the form _S_ _[d]_ for some _S_ _⊂_ **N** with # _S_ = _mD_ .


2.13.3. _Methods from differential algebra and functional bad approximability._ In our
proofs of the general holonomy bounds, we use a more precise information on the
vanishing filtration jumps. This takes on the role of the “zero estimates” in the
traditional transcendence theory proofs. In our context, the latter can be seen as
functional analogs of the Schmidt Subspace theorem on bad approximability. (See,
indeed, [Wan04] for the case of algebraic functions.) Easier but cruder versions analogous rather to Liouville’s Diophantine inequality for differential algebra — include the prototypical Shidlovsky lemma [Shi89, § 3.5, Lemma 8] from the historical
proof [Shi59] of the Siegel–Shidlovsky theorem on special values of _E_ -functions, with
its multitude of effectively computable variations [Chu80, § 11], [BB85, BCY04],

[Ber12, § 2] available in the literature. The general bad approximability theorem
was known as Kolchin’s problem ([Kol59], see Problem 3.2.7), before it was proven
independently by David and Gregory Chudnovsky [CC83] and Osgood [Osg85], for
the essential case of holonomic _f_ 1 _, . . ., fm_ . Its statement amounts to saying that
the vanishing filtration jumps set _S_ is close to the generic jumps _{_ 0 _,_ 1 _, . . ., mD_ _−_ 1 _}_,
in the sense that



_S_ _⊂_



�0 _,_ 1 _, . . ., mD_ + _of_ 1 _,...,fm_ ( _D_ )� _,_ # _S_ = _mD._



In an asymptotic sense, this almost determines the vanishing filtration jumps for
all the holonomic evaluation modules of relevance to our paper: those being the
modules _ED,_ _[I]_ Ω [with Ω] _[⊂]_ [[0] _[,]_ [ 1)] _[d]_ [ of vol(Ω) = 1] _[−][o][d][→∞]_ [(1);] _[ I]_ _[⊂{]_ [1] _[, . . ., m][}][d]_ [ with #] _[I]_ [=]

_m_ _[d]_ _−_ _od→∞_ ( _m_ _[d]_ ), and holonomic _f_ 1 _, . . ., fm_ . These improvements are discussed
in § 3.2.

Technically, for the qualitative linear independence proofs of Theorem A and
Theorem C (up to replacing the numerical threshold 10 _[−]_ [6] by a smaller absolute
constant), it is actually possible to avoid all recourse to this differential algebra
material § 3.2. It is however an unnecessarily convoluted route to insist on; moreover, some version of the theorems collected in § 3.2 is indispensable in pursuing


11They may as well be termed the _successive_ _minima_ of the evaluation module, as in [Ber99]
taking an inspiration from the Weierstrass gaps on algebraic curves.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 39


any quantitative refinements to Diophantine measures of linear independence. We
choose to use functional bad approximability in our main proofs as well, for the
holonomy bounds in §§ 6–8, as that allows for cleaner arguments, and is actually (as
far as we are aware) necessary for most of the general - qualitative! - holonomy
bounds in the clean structural form in which we have stated them. We do observe,
however, that such structural necessities do not concern the main _|φ_ _[′]_ (0) _| > e_ _[σ][m]_ case
of Theorem 2.5.1 itself, which does admit clean proofs not relying on any functional
bad approximability theorems. (Remark 6.0.16 shows that the _|φ_ _[′]_ (0) _| > e_ _[τ]_ [(] **[b]** [)] case
_must_ make some special use of the ODE.) All this is discussed in § 7.7. The reader
may compare the situation with the simpler § B, where no special information on
the vanishing filtration jumps is relevant to the proof of the qualitative holonomy
bound (B.0.1).



2.13.4. _Multiple_ _variables_ _unlock_ _the_ _Law_ _of_ _Large_ _Numbers._ We next discuss how,
in the _d_ _→∞_ asymptotic modeled by independent and identically distributed
random variables, we can exploit the full-measure subsets Ω _⊂_ [0 _,_ 1) _[d]_ and _I_ _⊂_
_{_ 1 _, . . ., m}_ _[d]_ . Historically, Diophantine approximation by multiple variables was
the key to refining Liouville’s bad approximability theorem _|α −_ _p/q| ≫_ _q_ _[−]_ [[] **[Q]** [(] _[α]_ [):] **[Q]** []]



to Roth’s “best-possible” bad approximability measure _|α −_ _p/q|_ _≫ε_ _q_ _[−]_ [2] _[−][ε]_ (when
the target _α_ is algebraic and irrational). The purpose of the scheme [12] is to make
the maximum use of the free parameters count in the application of Siegel’s lemma.
Having a multivariable auxiliary function _F_ ( _x_ 1 _, . . ., xd_ ) vanish to a high ( _D_ 1 _, . . ., Dd_ )weighted order _≥_ _ξd_ at a point (0 _, . . .,_ 0) means to vanish all monomials **x** **[n]** :=
_x_ _[n]_ [1] _[· · ·][ x][n][d]_ with _n_ 1 _/D_ 1 + _. . ._ + _nd/Dd_ _≥_ _ξd_ . But as _d_ _→∞_ and _Di_ _→∞_ with



_x_ _[n]_ 1 [1] _[· · ·][ x]_ _d_ _[n][d]_ with _n_ 1 _/D_ 1 + _. . ._ + _nd/Dd_ _≥_ _ξd_ . But as _d_ _→∞_ and _Di_ _→∞_ with

_ti_ := _ni/Di_ _∈_ [0 _,_ 1], the Law of Large Numbers (in Chernoff’s form) for the
sum [�] _i_ _[d]_ =1 _[t][i]_ _[≈]_ _[d/]_ [2] [of] _[d]_ _[→∞]_ [uniform] [and] [identically] [distributed] [random] [vari-]



sum [�] _i_ =1 _[t][i]_ _[≈]_ _[d/]_ [2] [of] _[d]_ _[→∞]_ [uniform] [and] [identically] [distributed] [random] [vari-]

ables _ti_ _∈_ [0 _,_ 1] shows that, with an 1 _−_ exp( _O_ ( _−dε_ [2] )) probability, _ξ_ = 21 _[−]_ _[ε]_
is the correct reasonable weighted vanishing order to attain by the parameter
count in the Thue–Siegel lemma. (To contrast, the single variable construction
only reaches the Liouville-strength vanishing order coefficient _ξ_ = 1 _/_ [ **Q** ( _α_ ) : **Q** ],
and the two-variables construction only reaches a vanishing order coefficient of
about _ξ_ = 1 _/_ (2 ~~�~~ [ **Q** ( _α_ ) : **Q** ]), giving the exponent in Siegel’s sub-Liouville theo


about _ξ_ = 1 _/_ (2 ~~�~~ [ **Q** ( _α_ ) : **Q** ]), giving the exponent in Siegel’s sub-Liouville theo
rem [Sie1921].)

Further work of Wirsing [Wir71, see § 4.2], aimed at correcting Roth’s Corrigendum in [Rot55] regarding approximation of an algebraic number target by
algebraic number approximants of a fixed degree over **Q**, pivoted around a refinement of the above Law of Large numbers, the _measure_ _concentration_ _property_ _of_
_the_ _high-dimensional_ _hypercube_ [0 _,_ 1] _[d]_, which states that not only [1] - _d_ _[t][i]_ [con-]



_the_ _high-dimensional_ _hypercube_ [0 _,_ 1] _[d]_, which states that not only _d_ [1] - _di_ =1 _[t][i]_ [con-]

verges in probability to the expectation **E** [ _t_ ] = - 1 _[t dt]_ [=] [1] [as] _[d]_ _[→∞]_ [,] [but] [further]



_d_



verges in probability to the expectation **E** [ _t_ ] = �01 _[t dt]_ [=] [1] 2 [as] _[d]_ _[→∞]_ [,] [but] [further]

and more precisely, that with high asymptotic probability as _d_ _→∞_, the random
vector ( _t_ 1 _, . . ., td_ ) _∈_ [0 _,_ 1] _[d]_ has uniformly distributed components. This has a precise meaning in our Theorem 4.2.1 below refining [Wir71, Lemma 13]: the _ε_ -high
discrepancy set (see Definition 4.1.1)



1     ( _b −_ _a_ ) _−_ [:] _[t][i]_ _[∈]_ _[I][}]_ _≥_ _ε_
��� _d_ [#] _[{][i]_ ���



_Bε_ _[d]_ [:=]




**t** _∈_ [0 _,_ 1) _[d]_ : _∃_ [ _a, b_ ) _⊂_ [0 _,_ 1) _,_



12Found by Siegel, and attempted with partial success by Schneider [Sch36] prior to Roth’s
work [Rot55].


40 F. CALEGARI, V. DIMITROV, AND Y. TANG



has _d_ -dimensional Lebesgue measure vol( _Bε_ _[d]_ [)] _[≤]_ [100 exp] - _−ε_ [4] _d/_ 300�. This is ulti
mately the statistical property behind the rearrangement integral in our bound



has _d_ -dimensional Lebesgue measure vol( _B_ _[d]_



_ε_ _[d]_ [)] _[≤]_ [100 exp]




- _−ε_ [4] _d/_ 300



_m ≤_




- 1
0 [2] _[t][ ·]_ [ (log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_
(2.13.5)
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** )



discussed in § 2.4; this bound is a special case of Theorem 6.0.2 with **e** = **0** _, l_ =
0 _, φ_ 0 = _φ_ .
We review in § 4 the topic of measure concentration and large statistical deviations. These ideas are used not only to sift through the subsets Ω _⊂_ [0 _,_ 1) _[d]_ and
_I_ _⊂{_ 1 _, . . ., m}_ _[d]_ in the make-up of the evaluation module _ED,_ _[I]_ Ω [, but also to usefully]

limit the shape of the monomials **x** **[n]** from the leading order jet of the _d_ -variate auxiliary function _F_ _∈_ [�] **i** _[Q]_ **[i]** _[f]_ **[i]** _[∈]_ **[Q]** [�] **[x]** [�] [∖] _[{]_ [0] _[}]_ [.] [The] [former] [leads] [to] [the] [rearrangement]

integral; the latter two lead, in particular, to the refined denominators rate _τ_ ( **b** ).
We discuss in § 2.13.6 the mechanism for both these improvements. As we have
mentioned in § 2.3, for the case of basic denominator types as in Theorem 2.5.1
(as well as in all the other holonomy bounds in §§ 6–7), the exact same denominator saving comes through also by the single variable method (hence no measure
concentration) of § 7; while the best general denominator term comes through in
Theorem 8.0.1, again by measure concentration. Although the proofs of Theorems 6.0.2 and 8.0.1 are described in different languages (one via the Thue–Siegel
Lemma, the other via Bost’s slopes method), the ideas on treating denominators
behind both proofs are the same, as is the scope for the further improvements in
the denominators aspect.

In all three proofs of our holonomy bounds in [CDT21, § 2], we used _d_ _→∞_
for its automatic improvement of the Dirichlet exponent - namely, if _M_ is the
number of equations and _N_ is the number of parameters, then _M/N_ = _od→∞_ (1),
and hence the Dirichlet exponent _M/_ ( _N_ _−_ _M_ ) is also _od→∞_ (1). In this paper, this
aspect is shown again in (6.3.4), but for this particular point, _d →∞_ is used only
as a methodological feature of working with the most traditional form of the Thue–
Siegel lemma. (Appendix B explains how we could bypass the auxiliary coefficients
size while sticking to the single variable module _ED_, in a form similar to the slopes
method treatment in § 7.) The input from measure concentration is by far the more
essential use of the high dimensions.

The fine improvements in the numerator and denominator of the fraction (2.2.3)
are however only relevant insofar that they also come with an _e_ ⇝ 2 overall coefficient reduction. We discuss next how this is achieved by exploiting, in the Dirichlet
box principle, Lemma 3.1.11 on the Cartesian power structure of the vanishing filtration jumps, in the sense described in § 2.13.1. This point will also clarify the
employment of the functional bad approximability results that we mentioned in
§ 2.13.3.



2.13.6. _The_ _high-dimensional_ _parameter_ _count._ At the outset, to have an auxiliary
function _F_ := [�] _Q_ **i** _f_ **i** in the range of the general evaluation module ( _E_ Ω _[I]_ _,D_ _[, ψ][D]_ [)]



function _F_ := [�] _Q_ **i** _f_ **i** in the range of the general evaluation module ( _E_ Ω _,D_ _[, ψ][D]_ [)]

to vanish to an order at least _α_ at **x** = **0**, involves solving - _α_ + _d_ - _∼_ _α_ _[d]_ _/d_ ! linear




- _α_ + _d_
_d_



to vanish to an order at least _α_ at **x** = **0**, involves solving - _α_ + _d_ _d_ - _∼_ _α_ _[d]_ _/d_ ! linear

equations in the _∼_ vol(Ω)( _mD_ ) _[d]_ unknown coefficients of the polynomials _Q_ **i** . By
Stirling’s asymptotic _d_ ! = _d_ _[d]_ _/e_ _[d][−][o]_ [(] _[d]_ [)], the maximal attainable vanishing order in
the high-dimensional asymptotic _d_ _→∞_ appears to be _α_ _∼_ _mdD/e_ . This was
why in [CDT21, § 2] we have the coefficient _e_ in the holonomy bound that we
established there with the hypercube choice Ω:= [0 _,_ 1) _[d]_ . Had we used instead the


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 41


simplex choice


Ω:= _{_ ( _t_ 1 _, . . ., td_ ) _∈_ [0 _,_ 1] : _t_ 1 + _. . ._ + _td_ _<_ 1 _},_ vol(Ω) = 1 _/d_ ! _,_



we would have entertained an asymptotic vanishing order as high as _α_ _∼_ _mD_
(without the number _e_ entering in as a coefficient); but in this case the functions
_Q_ **i** ( _φ_ ( _z_ 1) _, . . ., φ_ ( _zd_ )) would be far too big on the unit polycircle **z** = ( _z_ 1 _, . . ., zd_ ) _∈_
**T** _[d]_ . In such an approach, we would have only obtained an inadequately big holonomy bound with (in the context) an exponentially larger numerator such as
sup **T** log _|φ|_, instead of the Nevanlinna growth characteristic _T_ ( _φ_ ) = - **T** [log][+] _[ |][φ][|][ µ]_



sup **T** log _|φ|_, instead of the Nevanlinna growth characteristic _T_ ( _φ_ ) = - **T** [log][+] _[ |][φ][|][ µ]_ [Haar][.]

In the present paper, for a similar reason, we still use the hypercube shape Ω=

[0 _,_ 1) _[d]_, or more precisely, its measure-concentrated subsets Ω= _P_ _[d]_ [:= [0] _[,]_ [ 1)] _[d]_ [ ∖] _[B][d]_







_ϵ_ _[d]_ [:= [0] _[,]_ [ 1)] _[d]_ [ ∖] _[B]_ _ϵ_ _[d]_



_ϵ_ _ϵ_

for the auxiliary monomials exponents range. As we discussed above, we do rely on
these statistically preponderant parts of the high-dimensional hypercube in order to
get the refined growth integral (2.4.2); moreover, we will explain how we use these
statistics to control the shape of lowest order terms in Siegel Lemma construction in
order to obtain the denominators counterpart (2.5.6) of the refined growth integral.

The Cartesian power situation is special for enforcing, as discussed in § 2.13.1,
a Cartesian power structure (Corollary 3.1.11) on the vanishing filtration jumps
vectors _⊂_ **N** _[d]_ of _E_ [0 _,_ 1) _d,D_ . These are in turn brought to exploit a certain automatic
vanishing of many of the coefficients of the sought-for auxiliary function _F_ . The
simplest instance of this automatic vanishing is showcased in § B.2. Instead of
directly solving for the vanishing of all the low-degree monomials of _F_ (which we
definitely need for the maximum modulus principle step when we carry out the
higher-dimensional extension of step (iii) of § 2.12), we set up the Thue–Siegel
lemma differently by focusing on the _mD_ filtration jumps


0 _≤_ _u_ (1) _< u_ (2) _< · · · < u_ ( _mD_ )


of the single-variable evaluation module _ED_ . In the single-variable situation the
procedure simply reduces to setting to zero the _x_ _[u]_ [(] _[p]_ [)] coefficient _βu_ ( _p_ ) = 0 of _F_ ( _x_ )
for _p_ = 1 _, . . ., mD_ . In general, for any subset _T_ _⊂_ [0 _, mD_ ] _[d]_, we write



_u_ ( _T_ ) :=



�( _u_ ( _s_ 1) _, . . ., u_ ( _sd_ )) : ( _s_ 1 _, . . ., sd_ ) _∈_ _T_ _∩_ **N** _[d]_ _>_ 0




- _._



_D,_ _[I]_ Ω _[⊂]_ _[E]_ _D,_ _[{]_ [1] _[,...,mD]_ [0 _,_ 1) _[d]_ _[}][d]_



Then, in the measure-concentrated submodule _E_ _[I]_



with vol(Ω) _>_
_D,_ [0 _,_ 1) _[d]_



1 _−_ 100 exp - _−ϵ_ [4] _d/_ 300�, we use our ( _mD_ ) _[d][−][o]_ [(] _[d]_ [)] degrees of freedom in the auxiliary

polynomials coefficients to construct a nonzero _F_ ( **x** ) = [�] **i** _[Q]_ **[i]** [(] **[x]** [)] _[f]_ **[i]** [(] **[x]** [)] [=] [�] _[β]_ **[n][x][n]**



1 _−_ 100 exp - _−ϵ_ [4] _d/_ 300



**i** _[Q]_ **[i]** [(] **[x]** [)] _[f]_ **[i]** [(] **[x]** [)] [=] [�] _[β]_ **[n][x][n]**



with all auxiliary polynomials _Q_ **i** having integer coefficients bounded by _e_ _[ϵdD]_ in
absolute value, and in which (with a sufficiently small _δ_ _∈_ (0 _, ϵ_ ))



_β_ **n** = 0 for all **n** _∈_ _u_ �[0 _,_ ( _m −_ _δ_ ) _D_ ] _[d]_ [�]



�( _m_ + _δ_ ) _D · B_ _[d]_



_∪_ _u_



_ϵ_




- _,_ (2.13.7)



provided _δ_ _∈_ (0 _, ϵ_ ) is small enough to have ( _m_ _−_ _δ_ ) _/_ ( _m_ + _δ_ ) _>_ exp - _−ϵ_ [4] _/_ 400�.

For Theorem 2.5.1 when _|φ_ _[′]_ (0) _|_ _>_ _e_ _[σ][m]_, and for some further forms of our bounds
that are discussed in § 7.7 (which do cover, in particular, the ultimate application
to Theorem A), it is technically possible to devise a proof directly out of this
construction, and without appeal to the ideas of § 2.13.3.



provided _δ_ _∈_ (0 _, ϵ_ ) is small enough to have ( _m_ _−_ _δ_ ) _/_ ( _m_ + _δ_ ) _>_ exp




- _−ϵ_ [4] _/_ 400



In any event, for our practical purposes in this paper, if the reader would like
to further simplify the essential mental picture, it would be very reasonable to
imagine at this point that the filtration jumps are as simple as possible, namely
given by _u_ ( _i_ ) = _i_ _−_ 1. Such is for example the case with the classical Hermite–Pad´e
systems that we discuss in § 3.3. The tenor of the functional bad approximability


42 F. CALEGARI, V. DIMITROV, AND Y. TANG


theorems of § 3.2 is that, for the purposes of many applications including ours, such
an assumption is not far from being satisfied: the Chudnovsky–Osgood theorem,
as we formulated in § 2.13.3, can be stated as the upper bound _u_ ( _mD_ ) _≤_ ( _m_ +
_ε_ ) _D_ + _C_ ( _ε_ ), which is at most ( _m_ + _ϵ_ ) _D_ for _D_ _≫_ 1 if we assume _ε_ _<_ _δ_ _<_ _ϵ_ .
We observe as a statistical effect that the difference between _u_ ( _i_ ) and its lower
bound _i_ _−_ 1 becomes negligible in the asymptotic analysis of _D_ _→∞_ followed
by _ϵ →_ 0. Our gateway to the functional bad approximability theorems is through
Andr´e’s holonomicity criterion (Corollary 2.6.1; unless, as in the applications, the
_fi_ are _a_ _priori_ given holonomic), whose proof was outlined in § 2.12 and laid out
in full in § B. With the Chudnovsky–Osgood theorem, the previous construction
reduces simply to attaining

_β_ **n** = 0 for all **n** _∈_ [0 _,_ ( _m −_ _δ_ ) _D_ ] _[d]_ _∪_ ( _m_ + _δ_ ) _D · Bϵ_ _[d][.]_ (2.13.8)


Whichever the approach, the routine for step (iii) of 2.12 is to examine the
possibilities for a lowest-order nonzero coefficient _β_ := _β_ **n** = 0. On the one hand,
as we discussed above, the Cartesian structure restrains **n** to be of the form


**n** = ( _u_ ( _p_ 1) _, u_ ( _p_ 2) _, . . ., u_ ( _pd_ )) _,_ for some _p_ 1 _, . . ., pd_ _∈{_ 1 _, . . ., mD}._



Since our Thue–Siegel lemma construction disposed of all the multi-indices ( _p_ 1 _, . . ., pd_ )
in ( _mD_ + _δ_ ) _· Bϵ_ _[d]_ [lying] [in] [the] _[ϵ]_ [-high] [discrepancy] [part] [of] [the] [hypercube,] [the] [above]

tuple ( _p_ 1 _, . . ., pd_ ) must belong to the complementary part ( _mD_ + _δ_ ) _· Pϵ_ _[d]_ [of] [the]

statistically typical points. Heuristically speaking, the components _nj_ = _u_ ( _pj_ ) of
each lowest-order exponent vector **n** in the Taylor series of _F_ _∈_ **Q** **x** ∖ _{_ 0 _}_ are
close - as _d →∞_ followed by _ϵ →_ 0 - to some ordering of the set - 

_{u_ ( _⌊mD/d⌋_ ) _, u_ ( _⌊_ 2 _mD/d⌋_ ) _, . . ., u_ ( _⌊dmD/d⌋_ ) _} ._


In particular, the vanishing order in this auxiliary construction satisfies



ord **x** = **0** _F_ = _|_ **n** _|_ = (1 + _o_ (1))


_≥_ (1 + _o_ (1))



_d_



_j_ =1


_d_



_j_ =1



_u_ ( _⌊jmD/d⌋_ )


_jmD/d_ = (1 + _o_ (1)) _mdD/_ 2 _,_



a notable improvement of the asymptotic vanishing order parameter _α_ _∼_ _mdD/e_
in [CDT21, § 2].

This heuristic lower estimate does indeed match the accurate asymptotic formula from using the Chudnovsky–Osgood theorem and (2.13.8). The one (fundamentally minor) technical point in arguing directly from (2.13.7), for the reader
who may desire additionally here to forsake the theorems in § 3.2, is that for the discrepancy theory purposes of our proofs - the uniform distribution
_{p_ 1 _, . . ., pd} ≈{⌊mD/d⌋, ⌊_ 2 _mD/d⌋, . . ., ⌊dmD/d⌋}_ does not preserve the _≈_ relation
upon applying _u_ to both sides. This is however irrelevant to the above outline; all
that matters is that the facts that _u_ ( _i_ ) _≥_ _i −_ 1 and that ( _p_ 1 _, . . ., pd_ ) has asymptotically uniformly distributed components by themselves imply _|_ **n** _| ≥_ (1+ _o_ (1)) _mdD/_ 2.


2.13.9. _Effects_ _on_ _denominators._ We now discuss how to obtain the refined denominators saving in Theorem 6.0.2, and by extension, in Theorem 8.0.1. To illustrate
the idea, we use the construction (2.13.8) contingent upon the Chudnovsky–Osgood
theorem, and we consider the lexicographically minimal term _β_ **x** **[n]** in _F_ ( **x** ) among


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 43


all the terms of the minimal total degree _n_ = _|_ **n** _|_ . Thus **n** _∈_ ( _m_ + _δ_ ) _D · Pϵ_ _[d]_ [,] [and]

_F_ is a **Q** [ **x** ]-linear combination of _f_ **i**, where every **i** _∈_ _I_ is _balanced_, namely each
_i_ 0 _∈{_ 1 _, . . ., m}_ occurs about _d/m_ times among all _ij,_ 1 _≤_ _j_ _≤_ _d_ . The denominator
of the nonzero rational number _β_ _∈_ **Q** _[×]_ divides the lowest common multiple of the
denominators of the **x** **[n]** terms in all formal functions from the modules **Q** [ **x** ] _f_ **i**, as
**i** _∈_ _I_ ranges over the balanced multi-index sets. The particular form of the denominators assumed in Theorem 2.5.1 - with the types of _f_ 1 _, . . ., fm_ being “from best
to worst” in this order — implies that said lowest common multiple formally agrees
asymptotically with the **x** **[n]** coefficient of _f_ **i** 0, where **i** 0 is a balanced multi-index
arranged in nondecreasing order. This observation yields our denominator saving
term _τ_ ( **b** ) as a “finite rearrangement integral” (2.5.6). In general, there is not a
single particular **i** to make the asymptotic denominator of _β_ ; this “collective **i** 0”
is rather the formal effect of working only with the balanced **i**, which - as another effect of the measure concentration [13] advantage of _d →∞_ - are statistically
preponderant in _{_ 1 _, . . ., m}_ _[d]_ .


2.13.10. _Complex-analytic_ _tools._ The maximum principle can be replaced by the
Poisson–Jensen formula (§ 8.2.11 or [CDT21, § 2.4]) or enhanced by seeking the
optimal quotient representation _φ_ = _v/u_ by holomorphic functions _v, u_ _∈O_ ( **D** )
with _u_ (0) = 1 (§ B.3 and [CDT21, § 2.3]). But in the _d_ _→∞_ asymptotic we
discussed in § 2.13.6, a better holomorphic dampener than _u_ ( _z_ 1) _[D]_ _· · · u_ ( _zd_ ) _[D]_ to
use in the multivariable analytic function _F_ ( _φ_ ( _z_ 1) _, . . ., φ_ ( _zd_ )) would be to take a
suitable power of the discriminant polynomial [�] 1 _≤i<j≤d_ [(] _[z][i]_ _[−]_ _[z][j]_ [),] [which] [is] [very]

small on the part of the torus **z** = ( _z_ 1 _, . . ., zd_ ) _∈_ **T** _[d]_ where the set _{z_ 1 _, . . ., zd}_ has
a non-small discrepancy from the uniform measure _µ_ Haar of the circle **T** . This was
the _ad_ _hoc_ method in [CDT21, § 2.5], which fits here the most naturally into the
cross-variables integration scheme stemming from § 2.13.6, ultimately leading into
the bound (2.13.5). This is our treatment in § 6.5. In § 8.2.11, we give a second
treatment based on the Poisson–Jensen formula.

The further refinements that we mentioned in § 2.3 are based on the following
idea. If we consider another holomorphic mapping _ψ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) also having
all _ψ_ _[∗]_ _fi_ _∈M_ ( **D** ), we may replace a subset of the _φ_ ( _zj_ ) in _F_ ( _φ_ ( _z_ 1) _, . . ., φ_ ( _zd_ )) by
_ψ_ ( _zj_ ), and carry out a similar analysis thus using the combined analytic maps _φ_
and _ψ_ . To use _φ_ for _j_ _∈_ _S_ 1 and _ψ_ for _j_ _∈_ _S_ 2, for some partitioning _{_ 1 _, . . ., d}_ =
_S_ 1 _⊔_ _S_ 2 of the indexing set into proportionally large subsets _S_ 1 and _S_ 2, observe that
upon taking our holomorphic dampener to be a suitable power of




 - ( _zi −_ _zj_ )

1 _≤i<j≤d,i,j∈S_ 1




 - ( _zi −_ _zj_ ) _,_

1 _≤i<j≤d,i,j∈S_ 2



the main contribution to the growth of the auxiliary function pullback on **T** _[d]_ comes
from the part of the torus **z** _∈_ **T** _[d]_ where _both_ sequences ( _zj_ ) _j∈S_ 1 and ( _zj_ ) _j∈S_ 2 have a
small discrepancy from the uniform distribution on the circle **T** . The point is that,
when we estimate the leading-order **x** **[n]** coefficient _β_ by the analytic method, only
the variables indexed by _j_ _∈_ _S_ 1 use _φ_ while the variables indexed by _j_ _∈_ _S_ 2 use _ψ_ .
We select the partition so as to minimize the upper bound from maximum principle
over **z** _∈_ **T** _[d]_ . For a given _φ_, we may certainly take our second (or, repeating the
procedure, our “next”) map to be _ψ_ ( _z_ ) := _φ_ ( _rz_ ) for an arbitrary 0 _< r_ _<_ 1. As far


13Here basically amounting to the maximality of the central multinomial coefficients, cf.
Lemma 6.2.4.


44 F. CALEGARI, V. DIMITROV, AND Y. TANG


as _φ_ is not univalent, we prove that depending on the size of _nj_, one may choose
for the variable _zj_ a certain optimal radius _r_ = _r_ ( _nj_ ) _∈_ (0 _,_ 1) to obtain a strictly
better estimate. This is the idea behind the improvement from the bound (2.13.5)
to the full Theorem 6.0.2.


2.13.11. _A dynamic box principle or a finer Geometry of Numbers._ The basic sketch
given in § 2.12 was grounded in a “static” Thue–Siegel lemma construction: finding a nonzero auxiliary function _F_ _∈_ _ED_, then arguing “by extrapolation” from
putting together the arithmetic and the analytic properties of the lowest-order
nonzero coefficient _β_ _∈_ **Q** _[×]_ . This simple-minded procedure is insufficient for obtaining the original holonomy bound (2.1.1) by a single-variable analysis, because
in the Thue–Siegel lemma of § 2.12 it is impossible to attain a small Dirichlet exponent _M/_ ( _N −_ _M_ ) _< c_ all the while having a near-maximal vanishing order _M_ _≈_ _N_ .
In [CDT21, § 2] we exploited the decaying Dirichlet exponent under _d_ _→∞_ (in
the present paper, this is the step (6.3.4)), making the issue go away in the highdimensional analysis. As the Bost–Charles work [BC22] made it abundantly clear,
it is possible to prove (2.2.3), even with the coefficient reduction _e_ ⇝ 2, by onedimensional methods once the rudimentary Thue–Siegel lemma is replaced by a
sufficiently precise arrangement of the pigeonhole or Minkowski arguments. Our
Appendix § B gives an essentially elementary such proof based on the dynamic box
principle technique of Perelli and Zannier [PZ84, Lemma 1]. This may be also read
as an introduction to Bost’s slopes method framework, whose idea is very similar
but cast into the language of Hermitian vector bundles over Spec **Z**, and which is
the content of § 7. _△_


We now discuss the more specific ideas for the proofs of Theorems 7.0.1, 7.1.6,
and 7.1.13 via Bost’s method of slopes. Common ingredients (with the simplification applied to a single variable situation) are §§ 2.13.3 and 2.13.10.


2.13.12. _Bost’s slopes method with ingredients from Bost–Charles_ [BC22] _._ We adapt
the notation from § 2.13.1 to consider a filtered **Z** -module _ED_ and an evaluation
homomorphism _ψD_ . (In the bulk of § 7, we opt to rather work with _x_ [1] _[−][D]_ _ED_ as
that allows for a more natural identification with the global sections of a certain
ample line bundle; for simplicity here, we stick to the positive degree monomials,
like we do in one of our more elementary slopes method variations in § 7.5.) We
let _E_ [(] _[n]_ [)] _⊂_ _ED_ to denote the _n_ [th] vanishing order filtration, namely the submodule



let _ED_ [(] _[n]_ [)] _⊂_ _ED_ to denote the _n_ [th] vanishing order filtration, namely the submodule

consisting of those elements whose image under _ψD_ vanishes to order at least _n_
at _x_ = 0. The evaluation homomorphism _ψD_ : _ED_ _�→_ **Q** - _x_ - then induces a set
of _monomorphisms_ _ψD_ [(] _[n]_ [)] on the graded quotients. Once one endows _ED_ with a

Euclidean lattice structure, one can define an _arithmetic_ _degree_ of the underlying
Hermitian vector bundle _ED_, and the _heights_ of the evaluation maps _ψD_ [(] _[n]_ [)][.] [(Doing]

this involves fixing a lattice of **Q** _x_ and endowing it with a pro-Euclidean struc
                  -                   ture. This then defines the local and global heights of _ψD_ [(] _[n]_ [)] [following [][Bos20][,][ §][ 1.4.3].]

We stick to the natural lattice choice, namely **Z** _x_ with pro-Euclidean structure
induced from using _{x_ _[n]_ _}_ _[N]_ _n_ =0 _[−]_ [1] [for] [an] [orthonormal] - [basis] - [of] [each] [finite-dimensional]

quotient **R** _x_ - _x_ _[N]_ **R** _x_ of **R** _x_ .)

      -       -       -       -       -       


quotient **R** _x_ - _x_ _[N]_ **R** _x_ of **R** _x_ .)

Bost’s slopes�  - inequality�  - (7.2.14�  - ) provides an upper bound on the arithmetic
degree of _ED_ in terms of the heights of the evaluation maps _ψD_ [(] _[n]_ [)][.] In [Bos01,



degree of _ED_ in terms of the heights of the evaluation maps _ψD_ [.] In [Bos01,

Bos04], Bost proved various algebraicity criteria in arithmetic-geometric settings


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 45


similar to § 2.1. His methods combined a crude version of the global arithmetic
Hilbert–Samuel formula, used as a lower bound on the arithmetic degree of _ED_, with
local complex and _p_ -adic analysis tools, employed to devise place-by-place upper
bounds on all the local heights of all the evaluation maps _ψD_ [(] _[n]_ [)][.] [The] [algebraization]

results then sift out from the slopes inequality under the _D_ _→∞_ asymptotic. The
recent work of Bost and Charles [BC22] is written (in part) under the framework of
Bost’s theory [Bos20] of theta invariants of infinite-dimensional Hermitian vector
bundles over arithmetic curves, but one can certainly interpret the arguments in
the language of the more rudimentary slopes method. We stick to the latter choice
because the convexity enhancements in § 7.1 seem to be more of an analytic than
a geometric nature, and we do not attempt here to include these into the theory of
the theta invariant.

The main ingredients of the proofs of the bounds (2.2.4) and (2.2.5) are the
arithmetic Hilbert–Samuel formula for the exact asymptotic arithmetic degree of
_ED_, and a choice of the Euclidean structure giving rise to _ED_ based upon optimizing
the complex analysis of the archimedean local heights of _ψD_ [(] _[n]_ [)][.] [The] [latter] [relies]

on the standard tools of the subject: the Poincar´e–Lelong and Poisson–Jensen
formulas. One technical point in Bost and Charles’s theory [BC22, § 4], needed
for carrying out the arithmetic intersection number computations, is to extend the
scope of the classical Arakelov theory to allow for Green functions and Hermitian
metrics that are not necessarily smooth but have, in Bost and Charles’s terminology,
a _C_ [b∆] regularity: a condition [BC22, Def. 4.1.1] related to using continuous Green
functions locally of bounded variation. We use this framework in §§ 7, 8.



2.13.13. _Varia._ To prove Theorem 7.0.1, we use the same Euclidean norm on _ED_ _⊗_ **Z**
**R** as alluded to in the final paragraph of § 2.13.12; and we adapt the same complex
analytic estimates on the archimedean local heights of _ψD_ [(] _[n]_ [)][.] [On] [the] [other] [hand,]

based on the denominator type (7.0.1), we choose a new **Z** -sublattice of _ED_ _⊗_ **Z Q**
to optimize the comparison between the arithmetic degree of _ED_ and the combined
non-archimedean heights of all the evaluation maps _ψD_ [(] _[n]_ [)] involved in the slopes

inequality (7.2.14). The latter brings out the vanishing filtration jumps sets § 2.13.1
of the evaluation module, and this is where the theorems from § 3.2 (as summarized
by § 2.13.3) are used in this method also.

The extra input for Theorem 7.1.6 rests on the idea of § 2.13.10 with the
multiple holomorphic maps _φ, ψ, . . ._ for devising sharper estimates on the various archimedean local evaluation heights _h∞_ ( _ψD_ [(] _[n]_ [)][)] [in] [accordance] [with] [the] [range]

of _n/D_ . We stick to the choice _ψ_ ( _z_ ) = _φ_ ( _rz_ ) derived from a single holomorphic
ambience _φ_ : **D** _→_ **C**, where the convexity property in log _r_ for various Nevanlinnastyle growth characteristic functions implies that, in the multivalent case, there is
always some improvement from every single intermediate radius _r_ _∈_ (0 _,_ 1]. Ultimately this leads to the limiting form in Theorem 7.1.10, where the total convexity
saving is presented as a _dr/r_ integral over _r_ _∈_ [0 _,_ 1] of the square of an analog of
the Ahlfors–Shimizu covering area function. Such a principle applies to a number
of variations of the Nevanlinna characteristic of a meromorphic map that could
be used for the principal term of the holonomy bounds, including the traditional
Ahlfors–Shimizu characteristic figuring in [BC22, Prop. 5.4.5]; more significantly
for us (see Ex. 8.1.16 for an illustrative comparison), it holds for the Bost–Charles


46 F. CALEGARI, V. DIMITROV, AND Y. TANG


characteristic that we define in § 7.1.2 (sticking for simplicity to the most basic case
that we use of a holomorphic mapping **D** _→_ **C** ).

We remark on the other hand that once we involve this new improvement on the
archimedean local evaluation height bounds from using a finite set of intermediate
radii _r_, Bost and Charles’s choice of Euclidean norm on _ED_ _⊗_ **Z** **R** is no longer
the optimal in general (unless _φ_ is univalent). We propose in Theorem 7.6.4 a
heuristically optimal choice (see Remark 7.6.7) for the Euclidean norm. _△_


3. Filtered evaluation modules and Functional Transcendence


In this section, we develop the structure of the vanishing filtration jumps of
the multivariable evaluation modules of auxiliary polynomial functions that we
described in § 2.13.1. Their formalism and the basic facts are collected in § 3.1,
where we prove the commutativity in the formation of Cartesian products and
vanishing filtration jump exponent vectors of the evaluation modules. In § 3.2, we
survey some of the literature on the classical Shidlovsky lemma from the historical
proof [Shi59] of the Siegel–Shidlovsky theorem on special values of _E_ -functions, and
the deeper work of Chudnovsky and Osgood on the functional Schmidt subspace
theorem - _Kolchin’s_ _problem_ - in differential algebra. This finer information
simplifies the statements and proofs of our arithmetic holonomy bounds, and it is
furthermore indispensable for any refinements to quantitative linear independence
measures and Diophantine inequalities. We do nevertheless remark that, following
indications in § 7.7, one could in principle dispense with the differential algebra
theorems for the particular _qualitative_ linear independence proofs in this paper.
Finally, just to give a sense of completeness and a proper historical context, we
collect in § 3.3 some of the most basic examples of perfect Pad´e approximants to
holonomic functions, which can be considered as a prototype and an introduction
to the functional bad approximability theorems collected in § 3.2.


3.1. **The** **evaluation** **module** **for** **Cartesian** **products.** We formalize the discussion of § 2.13.1.


3.1.1. _Evaluation_ _module._ Consider a bounded Lebesgue-measurable subset Ω _⊂_

[0 _, ∞_ ) _[d]_ and a finite indexing set _I_ . In practice we will think of _I_ as a subset of
_{_ 1 _, . . ., m}_ _[d]_, and so we will use the boldface notation for the index elements **i** _∈_ _I_ .
We fix for the time being an _I_ -tuple of **Q** ( **x** )-linearly independent formal power
series

_f_ **i** ( **x** ) _∈_ **Q**         - **x**         - _,_ **x** := ( _x_ 1 _, . . ., xd_ ) _,_ **i** _∈_ _I._
_The_ _finite-rank_ _free_ **Z** _-modules_ _in_ _the_ _following_ _will_ _all_ _depend_ _on_ _the_ _given_ _function_
_f_ **i** _,_ _which_ _will_ _be_ _considered_ _as_ _fixed_ _and_ _dropped_ _from_ _the_ _notation._


**Definition** **3.1.2.** The _evaluation_ _module_ ( _ED,_ _[I]_ Ω _[, ψ][D]_ [)] [defined] [by] [the] [data]


(( _f_ **i** ) _i∈I_ ; _D_ ; Ω)



is a pair of a finite-rank free **Z** -module _E_ _[I]_



is a pair of a finite-rank free **Z** -module _ED,_ Ω [together] [with] [a] **[Z]** [-module] [homomor-]

phism _ψD_ : _ED,_ _[I]_ Ω _[→]_ **[Q]** **[x]** [, constructed as follows.] [For] _[ E]_ _D,_ _[I]_ Ω [, take the] **[ Z]** [-linear span]



_D,_ _[I]_ Ω _[→]_ **[Q]** [�] **[x]** [�][, constructed as follows.] [For] _[ E][I]_

**[k]** [(] **[i]** [)]



phism _ψD_ : _ED,_ Ω _[→]_ **[Q]** [�] **[x]** [�][, constructed as follows.] [For] _[ E]_ _D,_ Ω [, take the] **[ Z]** [-linear span]

of all _I_ -tuples of monomials **x** **[k]** [(] **[i]** [)] with **k** ( **i** ) _∈_ ( _D ·_ Ω) _∩_ **Z** _[d]_ for all **i** _∈_ _I_ . For _ψD_, we
take the Taylor series development map **Z** -linearly generated on the basis by the
Taylor expansion of **x** **[k]** [(] **[i]** [)] _f_ **i** ( **x** ):



_ψD_ : _ED,_ _[I]_ Ω _[⊗]_ **[Z]** **[Q]** _[ �][→]_ **[Q]** [�] **[x]** [�] _[,]_ **x** **[k]** [(] **[i]** [)] _�→_ **x** **[k]** [(] **[i]** [)] _f_ **i** ( **x** ) _∈_ **Q** - **x** - _._


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 47



The evaluation map _ψD_ is an _injective_ homomorphism, precisely by the **Q** ( **x** )linear independence we assumed on the _I_ -tuple _f_ **i** ( **x** ) _∈_ **Q** - **x** �.

3.1.3. _Evaluation_ _filtration._ Consider the filtration of the infinite-dimensional **Q** obtainedvector spaceby **Q** firstly� **x** - of formal power series ingrading the monomial _d_ basis commuting variables **x** **[n]** by the total degree **x** := ( _x|_ **n** 1 _|, . . ., x_ := _n_ 1 _d_ +),
_. . ._ + _nd_, and then filtering the - _n_ + _d−_ 1�-dimensional **Q** -vector space homogeneous




- _n_ + _d−_ 1
_d−_ 1



_. . ._ + _nd_, and then filtering the - _n_ + _d−d−_ 1 1�-dimensional **Q** -vector space homogeneous

piece of degree- _n_ elements by the lexicographical ordering of the exponents **n** =
( _n_ 1 _, . . ., nd_ ) with _|_ **n** _|_ = _n_ :


**m** _≺_ **n** _⇐⇒_ either _|_ **m** _| < |_ **n** _|_, or _|_ **m** _|_ = _|_ **n** _|_ and **m** precedes **n** lexicographically _._


We denote the successor function of this total ordering by **n** _�→_ **n** [+] . The resulting
filtration on



**Q** **x** =: _F_ =

 -  



 

**n** _∈_ **N** _[d]_ _, ≺_



_F_ [(] **[n]** [)]



is split and _maximal_ : the successor quotient **Q** -vector spaces _F_ [(] **[n]** [)] _/F_ [(] **[n]** [+][)] _[∼]_ = **Q** are
one-dimensional with basis the class of the unique monomial **x** **[n]** in _F_ [(] **[n]** [)] ∖ _F_ [(] **[n]** [+][)] .
Using the monomorphism _ψD_ : _ED,_ _[I]_ Ω _[�][→]_ _[F]_ [,] [the] [(] **[N]** _[d][,][ ≺]_ [)-filtration] [on] _[F]_ [induces] [an]



Using the monomorphism _ψD_ : _ED,_ _[I]_ Ω _[�][→]_ _[F]_ [,] [the] [(] **[N]** _[d][,][ ≺]_ [)-filtration] [on] _[F]_ [induces] [an]

( **N** _[d]_ _, ≺_ )-filtration on the **Q** -vector space _E_ _[I]_ _[⊗]_ **[Z][ Q]** [:]



_D,_ _[I]_ Ω _[⊗]_ **[Z][ Q]** [:]



_⊂_ _ED,_ _[I]_ Ω _[⊗]_ **[Z]** **[Q]** _[.]_



_E_ _[I,]_ [(] **[n]** [)]



_D_



_D,_ _[I,]_ [(] Ω **[n]** [)] [:=] _[ ψ]_ _D_ _[−]_ [1]




- _F_ [(] **[n]** [)][�]



The monomorphism _ψD_ : _ED,_ _[I]_ Ω _[�][→]_ _[F]_ [induces] [a] _[monomorphism]_ [on] [the] [graded]

successive quotients:



_ψ_ [(] **[n]** [)]



_D_ [(] **[n]** [)] : _ED,_ _[I,]_ [(] Ω **[n]** [)]



_D,_ _[I,]_ [(] Ω **[n]** [)] _[/E]_ _D,_ _[I,]_ [(] Ω **[n]** [+][)]



_D,_ _[I,]_ [(] Ω **[n]** [)] _�→_ _F_ [(] **[n]** [)] _/F_ [(] **[n]** [+][)] _._



and since the codomain of this monomorphism is the one-dimensional **Q** -vector
space _F_ [(] **[n]** [)] _/F_ [(] **[n]** [+][)], it follows that



_D,_ Ω



_∀_ **n** _∈_ **N** _[d]_ _,_ dim **Q**




_E_ _[I,]_ [(] **[n]** [)]



_D,_ _[I,]_ [(] Ω **[n]** [)] _[/E]_ _D,_ _[I,]_ [(] Ω **[n]** [+][)]




_∈{_ 0 _,_ 1 _}._ (3.1.4)



The sum of all those _{_ 0 _,_ 1 _}_ dimensions equals dim **Q** ( _E_ _[I]_



_D,_ _[I]_ Ω _[⊗]_ **[Q]** [)] [=] [rank (] _[E][I]_



The sum of all those _{_ 0 _,_ 1 _}_ dimensions equals dim **Q** ( _ED,_ Ω _[⊗]_ **[Q]** [)] [=] [rank (] _[E]_ _D,_ Ω [).] [It]

follows that the _vanishing_ _filtration_ _jumps_ set



_D,_ Ω




_E_ _[I,]_ [(] **[n]** [)]



_D,_ _[I,]_ [(] Ω **[n]** [)] _[/E]_ _D,_ _[I,]_ [(] Ω **[n]** [+][)]



_VD,_ _[I]_ Ω [:=]




**n** _∈_ **N** _[d]_ : dim **Q**




- = 1 _⊂_ **N** _[d]_




= 1



satisfies



_D,_ _[I,]_ [(] Ω **[n]** [)] [for] **[n]** _[∈V][/]_ _[I]_



_D,_ Ω _[.]_ (3.1.5)



# _V_ _[I]_



_D,_ _[I]_ Ω [= rank(] _[E][I]_



_D,_ _[I]_ Ω [)] _[,]_ and _ED,_ _[I,]_ [(] Ω **[n]** [+][)]



_D,_ _[I,]_ [(] Ω **[n]** [)] = _ED,_ _[I,]_ [(] Ω **[n]** [)]



The _≺_ filtration also shows that **n** _∈V_ _[I]_



The _≺_ filtration also shows that **n** _∈VD,_ Ω [are] [exactly] [the] [exponents] [that] [occur] [in]

the monomials **x** **[n]** in the leading order jet _|_ **n** _|_ = ord **x** = **0** ( _F_ ) of some nonzero element
_F_ _∈_ _ψD_ - _E_ _[I]_ [)] - ∖ _{_ 0 _}_ .



_ψD_ - _ED,_ _[I]_ Ω [)] - ∖ _{_ 0 _}_ .

We have proved:




- _E_ _[I]_



_D,_ Ω [)]



**Lemma** **3.1.6.** _Under_ _the_ _total_ _ordering_ ( **N** _[d]_ _, ≺_ ) _and_ _the_ _above_ _premise_ _of_ _the_
**Q** ( **x** ) _-linear independence of the power series_ ( _f_ **i** ) **i** _∈I_ _, there are precisely_ rank ( _ED,_ _[I]_ Ω [)]

_exponent vectors_ **n** _∈_ **N** _[d]_ _for which there exists a nonzero element G ∈_ _ψD_ - _E_ _[I]_ [)] - _⊂_



_exponent vectors_ **n** _∈_ **N** _[d]_ _for which there exists a nonzero element G ∈_ _ψD_ - _ED,_ _[I]_ Ω [)] - _⊂_

**Q** **x** _whose_ _≺-minimal_ _exponent_ _monomial_ _is_ _c_ **x** **[n]** _for_ _some_ _nonzero_ _c ∈_ **Q** _[×]_ _._

 - _Furthermore,_  - _for_ _any_ _G_ _∈_ _ψD_  - _ED,_ _[I]_ Ω [)]  - ∖ _{_ 0 _}_ _of_ **x** = **0** _vanishing_ _order_ _n,_ _and_

_for_ _any_ _nonzero_ _monomial_ _c_ **x** **[n]** _in_ _G_ _of_ _the_ _minimal_ _degree_ _|_ **n** _|_ = _n,_ _there_ _exists_ _an_
_F_ _∈_ _ψD_ - _E_ _[I]_ [)] - _with_ _≺-minimal_ _monomial_ **x** **[n]** _._




- _E_ _[I]_



_D,_ Ω [)]



_Furthermore,_ _for_ _any_ _G_ _∈_ _ψD_




- _E_ _[I]_



_D,_ Ω [)]




- _E_ _[I]_




- _with_ _≺-minimal_ _monomial_ **x** **[n]** _._



_D,_ Ω [)]


48 F. CALEGARI, V. DIMITROV, AND Y. TANG


3.1.7. _Cartesian products._ Consider two bounded Lebesgue-measurable subsets Ω1 _⊂_

[0 _, ∞_ ) _[d]_ [1] and Ω2 _⊂_ [0 _, ∞_ ) _[d]_ [2], a positive integer _D_ _∈_ **N** _>_ 0, two respective index
sets _I_ 1 and _I_ 2 as above, and for each _h_ _∈{_ 1 _,_ 2 _}_, two respective _Ih_ -tuples of



**Q**




_x_ [(] 1 _[h]_ [)] _[, . . ., x]_ _d_ [(] _[h]_ _h_ [)]




-linearly independent formal power series _{f_ **i** _}_ **i** _∈I_ 1 _, {g_ **j** _}_ **j** _∈I_ 2. These



respective data sets define two evaluation modules _ψ_ [(] _[h]_ [)]



_D_ [(] _[h]_ [)] : _ED,_ _[I][h]_



respective data sets define two evaluation modules _ψD_ : _ED,_ _[I][h]_ Ω _h_ _[�][→]_ **[Q]** [�] **[x]** [(] _[h]_ [)][�][,] [as]

well as a ( _d_ 1 + _d_ 2)-variable evaluation module _ED,_ _[I]_ [1] _[×]_ Ω _[I]_ [2] _×_ Ω [,] [the] _[Cartesian]_ _[product]_ [,]



well as a ( _d_ 1 + _d_ 2)-variable evaluation module _ED,_ [1] Ω1 [2] _×_ Ω2 [,] [the] _[Cartesian]_ _[product]_ [,]

defined by the **Q** ( **x** [(1)] _,_ **x** [(2)] )-linearly independent ( _I_ 1 _× I_ 2)-tuple of formal power
series _f_ **i** ( **x** ) _g_ **j** ( **y** ). There is hence a tautological **Z** -module isomorphism



_E_ _[I]_ [1]



_D,_ _[I]_ [1] Ω1 _[×][ E]_ _D,_ _[I]_ [2]



_D,_ Ω2



_≃_
_−→_ _E_ _[I]_ [1] _[×][I]_ [2]




[1] [2]

_D,_ Ω1 _×_ Ω2 _[,]_



1 2 1 2 (3.1.8)

( _f_ **i** ( **x** ) _, g_ **j** ( **y** )) **i** _∈I_ 1 _,_ **j** _∈I_ 2 _�→_ ( _f_ **i** ( **x** ) _g_ **j** ( **y** ))( **i** _,_ **j** ) _∈I_ 1 _×I_ 2 _,_



under which the evaluation map _ψD_ : _ED,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2] _×_ Ω2 _[�][→]_ **[Q]** [�] **[x]** [(1)] _[,]_ **[ x]** [(2)][�] [of] [the] [product]

commutes with the product of the evaluation maps



( _ψ_ [(1)]



_D_ [(1)] _[, ψ]_ _D_ [(2)]



_D_ [(2)][) :] _[ E]_ _D,_ _[I]_ [1]



_D,_ _[I]_ [1] Ω1 _[×][ E]_ _D,_ _[I]_ [2]



_D,_ _[I]_ [2] Ω2 _[�][→]_ **[Q]** [�] **[x]** [(1)] _[,]_ **[ x]** [(2)][�] _[.]_



In combination with Lemma 3.1.6, this remarks leads to the following key result,
which we can most succinctly express by saying that the formation of Cartesian
products of evaluation modules commutes with the formation of their vanishing
filtration jumps.



**Lemma** **3.1.9.** _Fix_ _the_ **Q** ( **x** [(1)] ) _-linearly_ _independent_ _I_ 1 _-tuple_




- _f_ **i** ( **x** [(1)] )







**Lemma** **3.1.9.** _Fix_ _the_ **Q** ( **x** ) _-linearly_ _independent_ _I_ 1 _-tuple_ _f_ **i** ( **x** ) **i** _∈I_ 1 _[and]_

_the_ **Q** ( **x** [(2)] ) _-linearly_ _independent_ _I_ 2 _-tuple_ - _g_ **j** ( **x** [(2)] )� **j** _∈I_ 2 _[.]_ _[Under]_ _[the]_ _[notation]_ _[and]_

_premises_ _of_ _the_ _current_ _§_ _3.1,_ _the_ _vanishing_ _filtration_ _jumps_ _of_ _the_ _associated_ _eval-_
_uation_ _modules_ _satisfy_




- _g_ **j** ( **x** [(2)] )







_V_ _[I]_ [1] _[×][I]_ [2]



_D,_ _[I]_ [1] Ω1 _[× V]_ _D,_ _[I]_ [2]



_D,_ [2] Ω2 _[,]_ (3.1.10)



_D,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2] _×_ Ω2 [=] _[ V]_ _D,_ _[I]_ [1]



_as_ _subsets_ _of_ **N** _[d]_ [1][+] _[d]_ [2] = **N** _[d]_ [1] _×_ **N** _[d]_ [2] _._


In view of the importance of this basic lemma for the sequel, we give two proofs.


_First_ _proof_ _of_ _Lemma_ _3.1.9._ By (3.1.5) and (3.1.8), the two sets in the asserted
equality (3.1.10) are finite and of the same cardinality



rank ( _E_ _[I]_ [2] _[×][I]_ [2]



_D,_ _[I]_ [1] Ω1 [) rank (] _[E]_ _D,_ _[I]_ [2]



_D,_ _[I]_ [2] _[×]_ Ω _[I]_ 1 [2] _×_ Ω2 [) = rank (] _[E]_ _D,_ _[I]_ [1]




[2]

_D,_ Ω2 [)] _[.]_



It therefore suffices to prove that one of these sets is contained by the other. But



_V_ _[I]_ [1]



_D,_ _[I]_ [1] Ω1 _[× V]_ _D,_ _[I]_ [2]



_D,_ _[I]_ [2] Ω2 _[⊆V]_ _D,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2]



_D,_ Ω1 _×_ Ω2



is made clear by the following product construction. For any pair **n** 1 _∈VD,_ _[I]_ [1]



and **n** 2 _∈V_ _[I]_ [2]



_D,_ _[I]_ [1] Ω1 _[⊂]_ **[N]** _[d]_ [1]



_D,_ _[I]_ [2] Ω2 _[⊂]_ **[N]** _[d]_ [2][,] [there] [exist] [by] [definition] [two] [auxiliary] [function] [evaluations]



_G_ 1( **x** [(1)] ) _∈_ _ψD_




_E_ _[I]_ [1]



_D,_ Ω1




_⊂_ **Q** - **x** [(1)] - and _G_ 2( **x** [(2)] ) _∈_ _ψD_




_E_ _[I]_ [2]



_D,_ Ω2




_⊂_ **Q** **x** [(2)] such

    -     


that **n** 1 is the _≺_ -minimal exponent in _G_ 1( **x** [(1)] ) = _c_ 1 _·_ ( **x** [(1)] ) **[n]** [1] + _. . ._ among the totally
ordered exponent set ( **N** _[d]_ [1] _, ≺_ ), and **n** 2 is the _≺_ -minimal exponent in _G_ 2( **x** [(2)] ) =
_c_ 2 _·_ ( **x** [(2)] ) **[n]** [2] + _. . ._ among the totally ordered exponent set ( **N** _[d]_ [2] _, ≺_ ). Consider then
the product

_G_ ( **x** [(1)] _,_ **x** [(2)] ) := _G_ 1( **x** [(1)] ) _G_ 2( **x** [(2)] ) _∈_ **Q**     - **x** [(1)] _,_ **x** [(2)]     - _._
By construction of the Cartesian product, we see that _G_ belongs to the evaluation

    -    
range _ψD_ _E_ _[I]_ [2] _[×][I]_ [2] . It has the nonzero coefficient _c_ 1 _c_ 2 _∈_ **Q** _[×]_ in the multidegree




_E_ _[I]_ [2] _[×][I]_ [2]



_D,_ Ω1 _×_ Ω2




. It has the nonzero coefficient _c_ 1 _c_ 2 _∈_ **Q** _[×]_ in the multidegree


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 49



( **n** 1 _,_ **n** 2) _∈_ **N** _[d]_ [1] _×_ **N** _[d]_ [2] = **N** _[d]_ [1][+] _[d]_ [2] . We claim that for the ( **N** _[d]_ [1][+] _[d]_ [2] _, ≺_ ) total ordering
of the exponents, this is the minimal multidegree in _G_ . It is certainly of the minimal
possible vanishing order _|_ **n** 1 _|_ + _|_ **n** 2 _|_, for by definition of _≺_ the factor power series _G_ 1
and _G_ 2 have respective vanishing orders _|_ **n** 1 _|_ and _|_ **n** 2 _|_ . Now the monomial degrees
( **u** _,_ **v** ) in _G_ having the minimal possible order _|_ **u** _|_ + _|_ **v** _|_ = _|_ **n** 1 _|_ + _|_ **n** 2 _|_ have, by
_|_ **u** _| ≥|_ **n** 1 _|_ and _|_ **v** _| ≥|_ **n** 2 _|_, partial degrees _|_ **u** _|_ = _|_ **n1** _|_ and _|_ **v** _|_ = _|_ **n2** _|_ . We have **n** 1 _⪯_ **u**
and **n** 2 _⪯_ **v** . By the definition of the lexicographical ordering, if ( **u** _,_ **v** ) = ( **n** 1 _,_ **n** 2),
it follows that ( **n** 1 _,_ **n** 2) _≺_ ( **u** _,_ **v** ). Hence, through the example of _G_ ( **x** [(1)] _,_ **x** [(2)] ) =
_c_ 1 _c_ 2 _·_ ( **x** [(1)] ) **[n]** [1] ( **x** [(2)] ) **[n]** [2] + _. . ._, we have found that ( **n** 1 _,_ **n** 2) _∈VD,_ _[I]_ [1] _[×]_ Ω _[I]_ [2] _×_ Ω [,] [and] [in] [this]



_c_ 1 _c_ 2 _·_ ( **x** ) [1] ( **x** ) [2] + _. . ._, we have found that ( **n** 1 _,_ **n** 2) _∈VD,_ [1] Ω1 [2] _×_ Ω2 [,] [and] [in] [this]

way we have proved the requisite inclusion _V_ _[I]_ [1] _[× V]_ _[I]_ [2] _[⊆V]_ _[I]_ [1] _[×][I]_ [2] [.] 


_D,_ _[I]_ [2] Ω2 _[⊆V]_ _D,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2] _×_



_D,_ _[I]_ [1] Ω1 _[× V]_ _D,_ _[I]_ [2]




[1] [2]   
_D,_ Ω1 _×_ Ω2 [.]



_Second_ _proof_ _of_ _Lemma_ _3.1.9._ We can also directly see the reverse inclusion,



_V_ _[I]_ [1] _[×][I]_ [2]



_D,_ _[I]_ [1] Ω1 _[× V]_ _D,_ _[I]_ [2]




[2]

_D,_ Ω2 _[.]_



_D,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2] _×_ Ω2 _[⊆V]_ _D,_ _[I]_ [1]



Let







_F_ ( **x** [(1)] _,_ **x** [(2)] ) =




 

**i** _∈I_ 1 _,_ **j** _∈I_ 2



_Q_ **i** _,_ **j** ( **x** [(1)] _,_ **x** [(2)] ) _f_ **i** ( **x** [(1)] ) _g_ **j** ( **x** [(2)] ) _∈_ _ψD_




_ED,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2] _×_ Ω2




_E_ _[I]_ [1] _[×][I]_ [2]



be an arbitrary auxiliary function evaluation of the Cartesian product module, with
( **N** _[d]_ [1][+] _[d]_ [2] _, ≺_ ) minimal monomial _β ·_ ( **x** [(1)] ) **[n]** [1] ( **x** [(2)] ) **[n]** [2] . Then



1
**n** 2!



_∂_ _[|]_ **[n]** [2] _[|]_

( _∂_ **x** [(2)] ) **[n]** [2]



��� **x** [(2)] = **0**




- _F_ ( **x** [(1)] _,_ **x** [(2)] ) = _β ·_ ( **x** [(1)] ) **[n]** [1] + _. . ._




_F_ ( **x** [(1)] _,_ **x** [(2)] )




- _≺_ -higher terms� _,_



for the monomials of this specialization are exactly the _γ_ _·_ ( **x** [(1)] ) **[k]** such that _γ_ _·_
( **x** [(1)] ) **[k]** ( **x** [(2)] ) **[n]** [2] are monomials from _F_ ( **x** [(1)] _,_ **x** [(2)] ). In this way, **n** 1 _∈VD,_ _[I]_ [1] Ω [.] [Sim-]



( **x** ) ( **x** ) [2] are monomials from _F_ ( **x** _,_ **x** ). In this way, **n** 1 _∈VD,_ [1] Ω1 [.] [Sim-]

ilarly, **n** 2 _∈VD,_ _[I]_ [2] Ω [,] [and] [the] [requisite] [inclusion] _[V]_ _D,_ _[I]_ [1] _[×]_ Ω _[I]_ [2] _×_ Ω _[⊆V]_ _D,_ _[I]_ [1] Ω _[×]_ _[V]_ _D,_ _[I]_ [2] Ω [is]



_D,_ _[I]_ [2] Ω2 [,] [and] [the] [requisite] [inclusion] _[V]_ _D,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2]



_D,_ _[I]_ [1] Ω1 _[×]_ _[V]_ _D,_ _[I]_ [2]



_D,_ _[I]_ [1] _[×]_ Ω _[I]_ 1 [2] _×_ Ω2 _[⊆V]_ _D,_ _[I]_ [1]



ilarly, **n** 2 _∈VD,_ [2] Ω2 [,] [and] [the] [requisite] [inclusion] _[V]_ _D,_ [1] Ω1 [2] _×_ Ω2 _[⊆V]_ _D,_ [1] Ω1 _[×]_ _[V]_ _D,_ [2] Ω2 [is]

proved. 


We record the main corollary we will use.


**Corollary** **3.1.11.** _Consider a positive integer D_ _∈_ **N** _>_ 0 _and an m-tuple f_ 1 _, . . ., fm_
_in_ **C** _x_ _of_ **C** ( _x_ ) _-linearly_ _independent_ _formal_ _power_ _series._ _For_ _these_ _data,_ _there_
_exists_ - _a_ - _sequence_

0 _≤_ _u_ (1) _< · · · < u_ ( _mD_ )


_of_ _mD_ _non-negative_ _integers_ _such_ _that_ _the_ _following_ _holds_ _for_ _every_ _d_ = 1 _,_ 2 _,_ 3 _, . . .:_

_In_ _every_ _nonzero_ _formal_ _power_ _series_ _of_ _the_ _shape_



_F_ ( **x** ) :=




 

**i** _∈{_ 1 _,...,m}_ _[d]_



_Q_ **i** ( **x** ) _fi_ 1( _x_ 1) _· · · fid_ ( _xd_ ) _∈_ **C** - _x_ 1 _, . . ., xd_ - ∖ _{_ 0 _},_



_where Q_ **i** ( _x_ 1 _, . . ., xd_ ) _∈_ **C** [ _x_ 1 _, . . ., xd_ ] _are polynomials having all their partial degrees_
deg _xj Q_ **i** _<_ _D,_ _all_ _monomials_ _β_ **x** **[n]** _with_ _minimal_ _total_ _degree_ _|_ **n** _|_ = _n_ 1 + _. . ._ + _nd_
_have_



**n** _∈_



�0 _≤_ _u_ (1) _< · · · < u_ ( _mD_ )� _d_ _⊂_ **N** _d._



_Proof._ Take the evaluation module _ψD_ : _E_ _[{]_ [1] _[,...,m][}]_



_D,_ [0 _,_ 1) _�→_ **Q** - _x_ - defined� by the� **Q** ( _x_ )



                       -                        
linearly independent power series _f_ 1 _, . . ., f∈_ **Q** - _x_ �. Clearly, rank _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ = _mD_ .

We define
�0 _≤_ _u_ (1) _< · · · < u_ ( _mD_ )� = _V_ _[{]_ [1] _[,...,m][}]_ _⊂_ **N**



linearly independent power series _f_ 1 _, . . ., f∈_ **Q** - _x_ �. Clearly, rank




_E_ _[{]_ [1] _[,...,m][}]_



_D,_ [0 _,_ 1)



_D,_ [0 _,_ 1) _⊂_ **N**


50 F. CALEGARI, V. DIMITROV, AND Y. TANG



to be the vanishing filtration jumps for this single-variable evaluation module. By
Lemma 3.1.9, it then follows for each _d_ = 1 _,_ 2 _,_ 3 _, . . ._ that the Cartesian _d_ -th power

       -        
evaluation module _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[d][}][d][, ψ][D]_ defined by the **Q** ( _x_ 1 _, . . ., xd_ )-linearly indepen
dent formal power series _f_ **i** ( _ξ_ ) := _fi_ 1( _x_ 1) _· · · fid_ ( _xd_ ) has vanishing filtration jumps
at exactly the _d_ -th Cartesian power set




_E_ _[{]_ [1] _[,...,m][}][d]_

_[d]_



_D,_ [0 _,_ 1) _[d]_ _[, ψ][D]_




defined by the **Q** ( _x_ 1 _, . . ., xd_ )-linearly indepen


_V_ _[{]_ [1] _[,...,m][}][d]_ =

_D,_ [0 _,_ 1) _[d]_



�0 _≤_ _u_ (1) _< · · · < u_ ( _mD_ )� _d_ _⊂_ **N** _d._



The result now follows by Lemma 3.1.6. 

3.2.are holonomic, it turns out possible to almost completely determine the **Functional** **bad** **approximability.** When the functions _f_ 1 _, . . ., f mDm_ vanish- _∈_ **Q** - _x_ ing filtration jumps of the ensuing univariate evaluation module _ED_ := _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ [.]

This is the content of the Chudnovsky–Osgood theorem 3.2.13, which can be seen
as a functional analog for holonomic functions of the Roth–Schmidt bad approximability theorem. The roots of all of this are in Hermite’s memoir (discussion
in § 3.3 below) on the exponential function and the transcendence of the number _e_ .


**Basic** **Remark** **3.2.1.** For the system _{f_ 1 _, . . ., fm}_ = _{e_ _[α]_ [1] _[x]_ _, . . ., e_ _[α][m][x]_ _}_ of pairwise
distinct exponential functions, Hermite [Her1893], in a letter published in 1893
(after having published similar formulas already in [Her1874]), found the explicit
**C** [ _x_ ]-linear combination of the maximal _x_ = 0 vanishing order for an arbitrary
degree vector ( _D_ 1 _, . . ., Dm_ ) _∈_ **N** _[m]_ :



_m_



_i_ =1






_|z|_ = _R_



_e_ _[xz]_ _µ_ Haar( _z_ )
( _z −_ _α_ 1) _[D]_ [1][+1] _· · ·_ ( _z −_ _αm_ ) _[D][m]_ [+1] [=:]



_Pi_ ( _x_ ) _e_ _[α][i][x]_ _,_ _R >_ max _|αi|,_

_i_



1
= _i_ =1 [(] _[D][i]_ [+1)] + _O_
( _D_ 1 + _. . ._ + _Dm_ + _m_ )! _[x][−]_ [1+][�] _[m]_




- - _m_
_x_ _i_ =1 [(] _[D][i]_ [+1)][�]



_,_



(3.2.2)
This follows upon unfolding the residue calculus of the complex contour integral
and finding the thus-explicitable polynomials _P_ 1 _, . . ., Pm_ to have the _exact_ degrees
deg _Pi_ = _Di_ . The right-hand side of (3.2.2) follows by _Di_ partial integrations
upon computing the integrand residues at the poles _z_ = _α_ 1 _, . . ., αm_ in the bounded
component of **C** ∖ _{|z|_ = _R}_ ; on the other hand, the _x_ = 0 exact vanishing order
development (3.2.2) follows by computing the residue at the unique pole _z_ = _∞_
in the complementary component. Having for these particular polynomials - the
so-called _type_ _I_ _Hermite–Pad´e_ _approximants_ - the exact degrees deg _Pi_ = _Di_
(which can furthermore be taken completely arbitrary), and this exact vanishing
order (3.2.2), proves by an argument similar to the proof of Lemma 3.1.6 that for
_arbitrary_ polynomials _Q_ 1 _, . . ., Qm_ _∈_ **C** [ _x_ ], the strongest possible form of (rational)
functional bad approximability is in place:



ord _x_ =0 ( _Q_ 1 _f_ 1 + _. . ._ + _Qmfm_ ) _≤_



_m_



_i_ =1



(deg _Qi_ + 1) _−_ 1 _._ (3.2.3)



Mahler [Mah68] termed such systems _perfect_, and found a few other examples (incidentally obtainable from Hermite’s formula by a substitution and a limit [Chu83b,
page 331]), including the binomial system


_{_ (1 _−_ _x_ ) _[α]_ [1] _, . . .,_ (1 _−_ _x_ ) _[α][m]_ _},_ when all _αi −_ _αj_ _∈/_ **Z** _,_ (3.2.4)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 51


and, under the additional constraint [14] _D_ 1 _≤_ _D_ 2 _≤· · ·_ _≤_ _Dm_, the logarithm system [Mah19b, Jag64]

_{_ 1 _,_ log(1 _−_ _x_ ) _,_ log [2] (1 _−_ _x_ ) _, . . .,_ log _[m][−]_ [1] (1 _−_ _x_ ) _}._ (3.2.5)


In [Mah53], Mahler used the explicit linear forms for the system (3.2.5) to prove
the explicit inequality _|π −_ _p/q|_ _>_ _q_ _[−]_ [42] for all positive integers _p, q_ _≥_ 2. Gregory
Chudnovsky [Chu79, Chu83b, Chu83a] has used (like Thue, Siegel, and Baker before him, cf. § 3.3.3) the systems (3.2.4) and (3.2.5) to derive excellent effective
irrationality exponents for suitable roots [�] _n_ _b/a_ from rational numbers, as well as

for logarithms of rational numbers. A fairly general class of perfect systems are
the _Angelesco–Nikishin_ _systems_ [Ang1919, Nik80, Sor96, NS91] in the theory of
the Cauchy transform and orthogonal polynomials; their perfection was proven
in full generality by Fidalgo Prieto and L´opez-Lagomasino [FPLL11a, FPLL11b].
The fact that the Pad´e approximants to the polylogarithm system _{f_ 1 _, . . ., fm}_ =
_{_ 1 _,_ Li1 _,_ Li2 _, . . .,_ Li _m−_ 1 _}_ turn out to be Angelesco–Nikishin systems was at the root [15]

of Ball and Rivoal’s work [Riv00, BR01] on the arithmetic of zeta values.

In the particular case _D_ 1 = _· · ·_ = _Dm_ = _D_ _−_ 1, we can equivalently express
the functional bad approximability property (3.2.3) into the framework of § 3.1: it
precisely means that the evaluation module _ED_ has the vanishing filtration jumps
set



_V_ _[{]_ [1] _[,...,m][}]_



_D,_ [0 _,_ 1) = _{_ 0 _,_ 1 _, . . ., mD −_ 1 _}._ (3.2.6)




_△_


In differential algebra, as we briefly indicated in § 2.13.3, Kolchin [Kol59] proved
an analog of Liouville’s Diophantine inequality, and asked [16] for an analog of the
fundamental theorem on algebraic numbers that Roth had proved four years prior:


**Problem** **3.2.7** (Kolchin’s Problem) **.** _Given_ _a_ _non-rational_ _formal_ _power_ _series_
_solution_ _f_ _∈_ **C** _x_ ∖ **C** ( _x_ ) _of_ _some_ _linear_ _ODE_ _L_ ( _f_ ) = 0 _over_ **C** ( _x_ ) _,_ _to_ _prove_ _that_
(2+ _ε_ ) max(deg� _P,_ - deg _Q_ )+ _Oε,f_ (1) _is_ _the_ _highest_ _x_ = 0 _vanishing_ _order_ _possible_ _for_
_the_ _error_ _f_ ( _x_ ) _−_ _P_ ( _x_ ) _/Q_ ( _x_ ) _in_ _any_ _rational_ _function_ _approximation._


In fact, Kolchin’s setup was more general and not limited to linear ODEs; he
worked in an arbitrary nontrivial valued differential field, and his Liouville inequality [Kol59, § 5] thus also applied to arbitrary (nonlinear) ODEs over **C** ( _x_ ). The first
such result, weaker than Kolchin’s, appears to be Maillet’s [Mai1906, page 266].

In terms of our evaluation modules in § 3.1, Kolchin’s Liouville-type result for the
case of a formal power series solution to an _r_ [th] order linear ODE _L_ ( _f_ ) = 0 can be
expressed by saying that the 2 _D_ vanishing filtration jumps in the module defined by
_{f_ 1 _, f_ 2 _}_ = _{_ 1 _, f_ _}_ are contained by _{_ 0 _,_ 1 _, . . ., rD_ + _OL_ (1) _}_ . His (implicit) Roth-type
conjecture is that they should in fact be contained by _{_ 0 _,_ 1 _, . . .,_ (2 + _ε_ ) _D_ + _Oε,L_ (1) _}_
for every _ε >_ 0.

Independently in the same year, Shidlovsky [Shi59] (see also [Shi89, § 3.5, Lemma 8],

[Lan66, § VII.3], or [Mah76, § 4]) discovered a more accurate form of the functional


14Sometimes termed _weak_ _perfection_ .
15As a starting or inspiration point, even though they ultimately devised a different (but
related) function system, see [FR03, Th´eor`eme 1] or [Fis04, § 2.4].

16From [Kol59]: “It remains to make the obvious remark, in view of the deep Thue–Siegel–
Roth improvement of Liouville’s theorem (see K. F. Roth, Mathematika vol. 2 (1955) pp. 1–20),
that it would be desirable to obtain a similar improvement in the present theorem.”


52 F. CALEGARI, V. DIMITROV, AND Y. TANG


Liouville inequality in the case of linear ODEs over **C** ( _x_ ), and used it to complete
the main results of Siegel’s algebraic independence theory [Zan14, Sie49] for special
values of _E_ -functions. We reformulate Shidlovsky’s lemma into our language of the
vanishing filtration jumps.


**Theorem** **3.2.8** (Shidlovsky) **.** _For_ _the_ _case_ _of_ _a_ _system_ _{f_ 1 _, . . ., fm}_ _whose_ **Q** ( _x_ ) _-_
_linear_ _span_ _is_ _m-dimensional_ _and_ _closed_ _under_ _the_ _derivation_ _d/dx,_ _there_ _exists_ _a_
_constant_ _C_ = _C_ ( _f_ 1 _, . . ., fm_ ) _such_ _that,_ _for_ _every_ _D_ _∈_ **N** _>_ 0 _,_ _the_ _vanishing_ _filtration_
_jumps_ _of_ _the_ _evaluation_ _module_ _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ _satisfy_



_V_ _[{]_ [1] _[,...,m][}]_



_D,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ _⊆{_ 0 _,_ 1 _, . . ., mD_ + _C},_ # _VD,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_



_D,_ [0 _,_ 1) = _mD._ (3.2.9)



Although Shidlovsky’s original work did not supply an effective procedure to
compute the constant _C_ out of the rank- _m_ first-order linear differential system
**y** _[′]_ = _A_ **y** that has **y** = ( _f_ 1 _, . . ., fm_ ) [t] as a solution, such theorems were eventually
obtained, firstly by Chudnovsky [Chu80, Corollary 11.3.10] in the Fuchsian case
(which is certainly the case we are concerned with, see Remark 3.2.12 below), and
then eventually in the general case by Bertrand, Beukers, Chirskii, and Yebbou,
see [BB85] as complemented by [BCY04, § 3]. A far-reaching generalization of
Shidlovsky’s lemma is in Bertrand [Ber12, Th´eor`eme 2].

We state only a crude version of Chudnovsky’s result on the Fuchsian case. A
brief treatment of this explicit zero estimate is also sketched in Andr´e’s book [And04,
§ III, Appendix].

( **Theorem 3.2.10** _x_ **Q** _x_ ) _[m]_ _of_ **Q** ( _x_ ) (Chudnovsky) _-linearly_ _independent_ **.** _Suppose the systemformal_ _power_ **f** _series_ := _{farises_ 1 _, . . ., fasm} ∈the_ **Q** _full_ - _xcom-_ - _[m]_ ∖
_ponent_ - - _vector_ _of_ _some_ _solution_ **y** = **f** [t] _to_ _a_ _Fuchsian_ _first-order_ _linear_ _differential_
_system_ **y** _[′]_ = _A_ **y** _,_ _where_ _A_ _∈_ _Mm×m_ ( **Q** ( _x_ )) _._ _Let_ _S_ _⊂_ **P** [1] _be_ _the_ _set_ _of_ _poles_ _in_ _the_
_matrix_ _of_ _rational_ _functions_ _A,_ _and_ _define_ _h_ := [�] _s∈S_ _[ε][s][,]_ _[where]_ _[ε][s]_ _[is]_ _[the]_ _[negative]_

_of_ _the_ _smallest_ _real_ _part_ _of_ _any_ _exponent_ _that_ _occurs_ _in_ _the_ _asymptotic_ _development_
_of_ _any_ _one_ _of_ _the_ _functions_ _fi_ ( _x_ ) _at_ _the_ _regular_ _singular_ _point_ _x_ = _s_ _of_ _the_ _Fuchsian_
_ODE._

_Then,_ _for_ _all_ _D_ _∈_ **N** _>_ 0 _,_ _the_ _mD_ _vanishing_ _filtration_ _jumps_ _of_ _the_ _evaluation_
_module_ _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ _are_ _contained_ _by_ _the_ _set_




; # _VD,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ = _mD._



_VD,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ _⊆_




- - _m_ 0 _,_ 1 _,_ 2 _, . . ., mD_ + (# _S −_ 2) + _mh_
2



(3.2.11)


**Remark** **3.2.12.** Thanks to the work on the global nilpotence property by David
and Gregory Chudnovsky [CC85a], [DGS94, § VIII], [And89, § VI], [DV01] and
the theorem of Honda and Katz [DGS94, § III.6], [And89, § IV.5.3], the holonomic
power series in all our (abstract) theorems in this paper are automatically of the
Fuchsian class: they have only regular singular points (with rational exponents).
Hence Theorem 3.2.10 applies to them as an explicit Shidlovsky bound. For the
proofs of Theorem 2.5.1 and all its generalizations, this theorem is already sufficient
under the supplemental assumption - which is satisfied in all the applications
we could conceive of - that the **Q** ( _x_ )-linear span of _f_ 1 _, . . ., fm_ is closed under
the derivation _d/dx_ . This remark could also have a significance for the project
of refining our qualitative linear independence results to quantitative measures of
linear independence.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 53


At the same time, the proof of the Chudnovskys’s theorem (namely: of Galoˇckin’s
canceling factorials property and the global nilpotence of an integrable connection that admits at least one _G_ -series formal solution with **C** ( _x_ )-linearly independent components) _itself_ relies on a suitable qualitative Shidlovsky lemma [DGS94,
Prop. VIII.2.3], [CC85a, Theorem 3.1, Lemma 8.3], [And89, § VI.2] in the dual form
for simultaneous - that is now _type_ _II_ _Hermite–Pad´e_ - functional rational approximants _fi_ _≈_ _Pi/Q_, 1 _≤_ _i ≤_ _m_, selected to have integer coefficients of controlled
size as provided by the Thue–Siegel lemma. _△_


All these theorems also embed as very special cases into the broader subject
of zero multiplicity estimates for functions satisfying a possibly nonlinear algebraic differential system. This path was opened up by the groundbreaking works of
Nesterenko [Nes88] and Brownawell–Masser [BM80]. We refer to Binyamini [Bin16]
for a survey, a modern treatment, and refinements of a large portion of the literature on this rather vast topic; and to [Nes96, NP01] for applications to algebraic
independence. In the special context of linear ODEs, the separate streams opened
up by Kolchin and Shidlovsky converged in the early 1980s with the resolution
of Problem 3.2.7, independently by David and Gregory Chudnovsky [CC83] and
Osgood [Osg85].


**Theorem** **3.2.13** (Chudnovsky, Osgood) **.** _Consider_ _an_ _arbitrary_ _set_ _{f_ 1 _, . . ., fm}_
_of_ _holonomic_ _functions_ _in_ **Q** _x_ _._ _That_ _is,_ _our_ _only_ _assumption_ _now_ _is_ _that_ _each_
_of_ _the_ _formal_ _power_ _series_ _f_ - _i_ (� _x_ ) _separately_ _satisfies_ _some_ _nonzero_ _linear_ _ODE_
_Li_ ( _fi_ ) = 0 _._ _For an arbitrary ε >_ 0 _, there exists a constant C_ ( _ε_ ) = _C_ ( _ε_ ; _L_ 1 _, . . ., Lm_ ) _,_
_effectively computable from the arguments in_ [CC83, § 2] _, such that for all D_ _∈_ **N** _>_ 0 _,_
_the_ _vanishing_ _filtration_ _jumps_ _of_ _the_ _evaluation_ _module_ _ED_ = _ED,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ _satisfy_



_VD,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ _⊆_



�0 _,_ 1 _,_ 2 _, . . .,_ ( _m_ + _ε_ ) _D_ + _C_ ( _ε_ )� _,_ # _VD,_ _[{]_ [1] _[,...,m]_ [0 _,_ 1) _[}]_ = _mD._



In conjunction with Corollary 3.1.11, these theorems can be summarized into
the following proposition.

_power_ **Lemma** _series:_ **3.2.14.** _thereLetexistf_ 1 _, . . ., fnonzerom_ _∈linear_ **C** - _x_ - _differentialbe_ **C** ( _x_ ) _-linearlyoperatorsindependentLi_ _over_ **Q** holonomic( _x_ ) _with_
_Li_ ( _fi_ ) = 0 _._ _Then,_ _for_ _every_ _ε_ _>_ 0 _,_ _there_ _exists_ _a_ _constant_ _C_ ( _ε_ ) _∈_ **R** _,_ _in_ _principle_
_effectively_ _computable_ _from_ _the_ _datum_ ( _ε_ ; _L_ 1 _, . . ., Lm_ ) _alone,_ _such_ _that_ _the_ _following_
_is_ _true._

_We_ _consider_ _an_ _arbitrary_ _positive_ _integer_ _d ∈_ **N** _>_ 0 _,_ _and_ _write_



**x** := ( _x_ 1 _, . . ., xd_ ) _,_ _f_ **i** ( **x** ) :=



_d_



_s_ =1



_fis_ ( _xs_ ) _for_ **i** := ( _i_ 1 _, . . ., id_ ) _∈{_ 1 _, . . ., m}_ _[d]_ _._



_Consider_ _further_ _an_ _arbitrary_ _positive_ _integer_ _D_ _∈_ **N** _>_ 0 _and,_ _over_ **i** _∈{_ 1 _, . . ., m}_ _[d]_ _,_
_an_ _arbitrary_ _set_ _of_ _polynomials_


_Q_ **i** ( **x** ) _∈_ **C** [ _x_ 1 _, . . ., xd_ ] _with_ deg _xj Q_ **i** _< D_ _for_ _all_ _j_ _∈{_ 1 _, . . ., d}_ _and_ **i** _∈{_ 1 _, . . ., m}_ _[d]_ _._


_Then,_ _in_ _the_ _nonzero_ _formal_ _power_ _series_



_F_ ( **x** ) :=




 
**i** _∈{_ 1 _,...,m}_ _[d]_ _Q_ **i** ( **x** ) _f_ **i** ( **x** ) _∈_ **C** - _x_ 1 _, . . ., xd_ - ∖ _{_ 0 _},_


54 F. CALEGARI, V. DIMITROV, AND Y. TANG


_every_ _lowest-order_ _nonzero_ _monomial_ _term_ _β_ **x** **[n]** _in_ _F_ ( **x** ) _has_ _necessarily_ _an_ _expo-_
_nent_ _vector_ **n** = ( _n_ 1 _, . . ., nd_ ) _,_ _all_ _of_ _whose_ _components_ _satisfy_


_nj_ _≤_ ( _m_ + _ε_ ) _D_ + _C_ ( _ε_ ) _._


_If_ _moreover_ _the_ **Q** ( _x_ ) _-linear_ _span_ _of_ _f_ 1 _, . . ., fm_ _is_ _closed_ _under_ _the_ _derivation_ _d/dx,_
_then_ _ε_ = 0 _could_ _be_ _taken._


**Remark** **3.2.15.** David and Gregory Chudnovsky conjecture [CC83, page 5161]
that _ε_ = 0 could be taken in Theorem 3.2.13, and therefore - as a consequence

- also in Lemma 3.2.14. However, this conjecture remains unproved even for the
case [Wan04] of algebraic functions. _△_


_At_ _this_ _point,_ _for_ _the_ _logic_ _of_ _the_ _proofs,_ _the_ _reader_ _may_ _skip_ _directly_ _ahead_
_to_ _§_ _4._ _The_ _remainder_ _of_ _§_ _3_ _collects_ _some_ _examples,_ _placed_ _in_ _their_ _historical_
_context,_ _behind_ _the_ _theorems_ _that_ _we_ _borrowed_ _without_ _proof_ _in_ _§_ _3.2._


3.3. **Some** **explicit** **constructions** **of** **Hermite–Pad´e** **approximants.** For the
rest of § 3, we collect a few simplest and most fundamental illustrating examples, aiming at a modest attempt at sketching the historical seeds of some of the
basic ideas in the proofs of the theorems on functional bad approximability that
we collected in § 3.2, but also of the broader concept of holonomy bounds and
the way we use them in our present paper. A quintessential illustrating example for the key point in the proofs of Shidlovsky type theorems on functional bad
approximability can be taken as the explicit (in the simple case outlined here)
determinantal identity (3.3.6) from the theory of the hypergeometric ODE. The
number-theoretic relevance of such identities was found by Thue when he created
the subject of non-effective Diophantine approximation. Our approach here to
Ap´ery limits has perhaps some faint similarity to Thue’s paradigm with its organic ineffectivity; the proofs that we have of the explicit holonomy bounds of
Theorem 2.5.1 do not [17] contain, even in principle, any effective procedure for
the far more elusive problem of outputting a set of **Q** ( _x_ )-vector space generators for the finite-dimensional holonomic module _H_ ( _b_ 1 _, . . ., br_ ; _φ_ ) attached to a
given holomorphic mapping _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) paired up to a given denominators type [�] _i_ _[r]_ =1 [[1] _[, . . ., b][i][n]_ []] [subject] [to] _[|][φ][′]_ [(0)] _[|]_ _[>]_ _[e][b]_ [1][+] _[...]_ [+] _[b][r]_ [.] Yet, when favored

by the presence of suitable anchors (such as we have in § 10) and levers (such
as we have in § 9, § 12.1 and § 14.2), the Diophantine repellency principles can
occasionally be turned around into true Diophantine inequalities and linear independence proofs. With Thue’s method, it took over seventy years until a fairly
general-scope theory, on a scale comparable to the Gelfond–Baker method of linear
forms in logarithms, started to emerge at the hands of Bombieri and his coauthors [Bom82, BM83, Bom93, BC97a].

But we should probably begin this discussion by delving a bit into our subject’s
proper origin: the work of Hermite by which he proved the transcendence of _e_ .


17Except in the case **b** = **0** of integer coefficients. In that very special case, even a much more
precise integral finiteness counterpart is contained in the work of Bost and Charles [BC22, § 9.1],
in an implicitly effective form.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 55


3.3.1. _Hermite_ _approximations._ The memoir [Her1874] on the exponential function was based on the explicit Hermite–Pad´e approximants to the functions 1, _e_ _[x]_,
_e_ [2] _[x]_ _, . . ._, _e_ _[rx]_ in order to prove the transcendence of _e_ by specializing _x_ := 1. For
_r_ = 1 the formula is




- _−n_ _−m −_ _n_ [;] _[ −][x]_



1 _[F]_ 1




- _−m_ _−m −_ _n_ [;] _[ x]_ _−_ _e_ _[x]_ _·_ 1 _F_ 1




[�] 0 [1] _[e][−][tx][t][m]_ [(] _[t][ −]_ [1)] _[n]_ _[dt]_
= _−_ _[e][x]_ _x_ _[m]_ [+] _[n]_ [+1]

( _m_ + _n_ )!



(3.3.2)



_m_ ! _n_ !
= ( _−_ 1) _[n][−]_ [1]
( _m_ + _n_ )!( _m_ + _n_ + 1)! _[x][m]_ [+] _[n]_ [+1][ +] _[ O]_ [(] _[x][m]_ [+] _[n]_ [+2][)]


for the unique (up to scalar multiple) combination _B_ ( _x_ ) _−_ _e_ _[x]_ _A_ ( _x_ ) with deg _A_ _≤_
_n,_ deg _B_ _≤_ _m_ that vanishes at _x_ = 0 to order at least _m_ + _n_ + 1. As we can see
from the explicit formula, the vanishing order is in fact exactly equal to _m_ + _n_ + 1.
The existence of such a regular array of formulas further proves that for _any_ pair
_A_ ( _x_ ) _, B_ ( _x_ ) of nonzero polynomials of degrees _n_ = deg _A_ and _m_ = deg _B_, the combination _B_ ( _x_ ) _−_ _e_ _[x]_ _A_ ( _x_ ) has _x_ = 0 vanishing order at most _m_ + _n_ + 1, with equality
if and only if the form _B_ ( _x_ ) _−_ _e_ _[x]_ _A_ ( _x_ ) is a scalar multiple of (3.3.2). This means
that the holonomic function _e_ _[x]_ is very badly approximable by rational functions.
Hermite’s philosophy, which was later taken up by Siegel who started his 1929
paper [Zan14] in exactly the same way as Hermite [Her1874] - outlining an analogy between numbers, to be approximated in the archimedean absolute value, and
functions, to be expanded in power series and approximated in terms of the _x_ = 0
vanishing order, - was that the functional formulas could be specialized at algebraic arguments to yield a full set of small linear forms with integer coefficients in
the numbers (the special values) of interest; which in turn can often be used to
prove the **Q** -linear independence of those numbers. The bad approximability property serves as the sieve for expressing and recognizing a full (linearly independent)
set of linear forms, both in the holonomic functions and in their special values, once
these are constructed to be reasonably small: as in the functional formula (3.3.2)
and its specializations at the algebraic arguments. In Hermite’s method, the functional bad approximability of _e_ _[x]_ (suitably generalized to include all the powers
~~_×_~~
1 _, e_ _[x]_ _, e_ [2] _[x]_ _, . . ., e_ _[rx]_ ), _via_ identities such as (3.3.2), can be specialized at _x_ := _α ∈_ **Q**

to derive the Hermite–Lindemann–Weierstrass theorem on the transcendence, and
furthermore the bad approximability, of the special value _e_ _[α]_ .

The content of Shidlovsky’s lemma 3.2.8 and the Chudnovsky–Osgood theorem 3.2.13 can approximately be described as the statement that a property (only
very slightly relaxed) of bad approximability by rational functions is in place for
any set of holonomic functions. We illustrate this on the most classical cases of
perfect systems.


3.3.3. _The_ _Hermite–Pad´e_ _approximants_ _to_ (1 _−_ _x_ ) _[ν]_ _._ We have the hypergeometric
polynomials identity of Jacobi [Jac1859, § 8] to describe explicitly the Pad´e table
for the binomial function (cf. [Zan14, page 75], or Siegel’s introductory paper for


56 F. CALEGARI, V. DIMITROV, AND Y. TANG


Thue’s Selected Works volume [Thu77, § 2]):



2 _[F]_ 1




- _−ν −_ _n_ _−_ _m_ _−m −_ _n_ ; _x_ _−_ (1 _−_ _x_ ) _[ν]_ _·_ 2 _F_ 1




- _ν −_ _m_ _−_ _n_ ; _x_
_−m −_ _n_




- _ν −_ _m_ _−_ _n_
; _x_
_−m −_ _n_



(3.3.4)








- _−ν_ + _n_ + 1 _m_ + 1 ; _x_ _x_ _[m]_ [+] _[n]_ [+1]
_m_ + _n_ + 2




- _−ν_ + _n_ + 1 _m_ + 1
; _x_
_m_ + _n_ + 2



= ( _−_ 1) _[n]_


= ( _−_ 1) _[n]_




- _m_ + _ν_
_m_ + _n_ +1




- _m_ + _n_
_n_




- _m_ + _n_
_n_




- 2 _[F]_ 1




- _m_ + _ν_
_m_ + _n_ +1







_x_ _[m]_ [+] _[n]_ [+1] + _O_ ( _x_ _[m]_ [+] _[n]_ [+2] ) _,_




proved for instance by verifying that all three terms satisfy the second-order Gauss
hypergeometric equation with parameters _α_ = _−ν −_ _n, β_ = _−m, γ_ = _−m −_ _n_, and
are therefore **C** -linearly dependent (the argument is also in [Sie37, Hilfssatz 1]). In
this identity, the hypergeometric series on the left-hand side (3.3.4) terminate to
polynomials of degrees _m_ and _n_, and so they give precisely the [ _m/n_ ] Hermite–Pad´e
approximant _Bm,n_ ( _x_ ) _−_ (1 _−_ _x_ ) _[ν]_ _Am,n_ ( _x_ ) to the binomial function (1 _−_ _x_ ) _[ν]_, for any
_ν_ _∈_ **C** ∖ **Z** . As the _x_ _[m]_ [+] _[n]_ [+1] coefficient in the formula (3.3.4) is nonzero, we see here
another explicit example of a bad approximability by rational functions.

Now with _ν_ _∈_ **Q**, a standard game of Diophantine approximation, both in ineffective (the original and simplest proof of Thue’s theorem for the special case of _r_ -th
roots from rational numbers) and, in favorable rare circumstances, effective works
(Thue, Siegel, Baker, and Gregory Chudnovsky [Chu83b]), is to take the diagonal

[ _n/n_ ] of the Pad´e table, specialize _x_ to some rational number _ξ_ _∈_ (0 _,_ 1) _∩_ **Q**, and
exploit the ensuing small linear forms whose generating function



_∞_



_n_ =0




- _Bn,n_ ( _ξ_ ) _−_ (1 _−_ _ξ_ ) _[ν]_ _An,n_ ( _ξ_ )� _z_ _[n]_









_−_ (1 _−_ _ξ_ ) _[ν]_




  - _ν −_ _n_ _−_ _n_

2 _[F]_ 1 _−_ 2 _n_ ; _ξ_



��
_z_ _[n]_



(3.3.5)



=


_∈_



_∞_



_n_ =0

_∞_



_n_ =0



(den( _ν_ )den( _ξ_ )) [2] _[n]_ [�][2] _n_ _[n]_



2 _[F]_ 1




- _−ν −_ _n_ _−_ _n_
; _ξ_

_−_ 2 _n_



_z_ _[n]_



_∞_
**Z** + (1 _−_ _ξ_ ) _[ν]_ 

_n_ =0



_z_ _[n]_



**Z**




(den( _ν_ )den( _ξ_ )) [2] _[n]_ [�][2] _n_ _[n]_



is holonomic on **C** ∖



�� 1 _±_ ~~_[√]_~~ 21 _−ξ_ - _−_ 2 [�] and overconvergent at the smaller of these




- 1 _−_ ~~_[√]_~~ 21 _−ξ_ - _−_ 2,



singularities




- 1+ ~~_[√]_~~ 1 _−ξ_ - _−_ 2
2 ; so the convergence disc of (3.3.5) is _|z| <_



the distance to the next singularity. Baker [Bak64] famously used the _{_ 2 _,_ 3 _, ∞}_ -adic
properties of (3.3.5) with the choice _ν_ := _−_ 1 _/_ 3 and _ξ_ := 3 _/_ 128 - so (1 _−_ _ξ_ ) _[ν]_ =

_[√]_ 3 _√_

(8 _/_ 5) 2, and the 3-adic convergence _√_ radius is 1 _/_ 3, thanks to _|ξ|_ 3 = _|_ 3 _/_ 128 _|_ 3 =

1 _/_ 3, rather than the “generic” 1 _/_ 3 3, - to derive the explicit sub-Liouville in
_[√]_ 3

equality _|_ 2 _−_ _p/q|_ _>_ 10 _[−]_ [6] _q_ _[−]_ [2] _[.]_ [995] . (Baker’s analysis is synthesized by [Chu83b,




_[√]_ 3 _√_
2, and the 3-adic convergence radius is 1 _/_




_[√]_ 3

equality _|_ 2 _−_ _p/q|_ _>_ 10 _[−]_ [6] _q_ _[−]_ [2] _[.]_ [995] . (Baker’s analysis is synthesized by [Chu83b,

Theorem 3.5], following which Chudnovsky sets forth to compute the exact denominators asymptotic to refine the crude 4 _[n]_ from �2 _n_ �, and thus improve Baker’s



�2 _n_
_n_



nominators asymptotic to refine the crude 4 _[n]_ from �2 _nn_ �, and thus improve Baker’s

effective irrationality measure to 2 _._ 43; see also [Chu79].)

For the general cubic (or higher) root [�] _r_ _a/b_, this analysis stands no chance

for a sub-Liouville effective irrationality measure (unless _b_ is much bigger than _a_ ).
But Thue [Thu77, § 9], in his groundbreaking paper _Bemerkungen_ _¨uber_ _gewisse_
_N¨aherungsbr¨uche_ _algebraischer_ _Zahlen_ written in 1907, proved the ineffective irrationality measure 1+ _r/_ 2+ _ϵ_ by — in effect — observing that one excellent rational



For the general cubic (or higher) root [�] _r_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 57


approximant _p/q_ _≈_ [�] _r_ _a/b_ _∈_ **Q** _[×]_ _∩_ (0 _,_ 1) yields the infinite set of fair rational ap
proximants

_pBn,n_ (1 _−_ _aq_ _[r]_ _/bp_ _[r]_ )             - _r_ _a_
_qAn,n_ (1 _−_ _aq_ _[r]_ _/bp_ _[r]_ ) _[≈]_ _b_ _[,]_

and that these form a fairly dense net of fair approximants, thus precluding - by
the gap principle - the existence of a second excellent _p_ _[′]_ _/q_ _[′]_ _≈_ ~~[�]~~ _r_ _a/b_ . For that

Thue used the _x_ := 1 _−_ _aq_ _[r]_ _/bp_ _[r]_ specialization in the polynomial identity (cf. [Sie37,
Hilfssatz 2], or [AR80, Lemma 2] for an axiomatization)


( _n_ !) [2]
_An,n_ ( _x_ ) _Bn_ +1 _,n_ +1( _x_ ) _−_ _An_ +1 _,n_ +1( _x_ ) _Bn,n_ ( _x_ ) = ( _−_ 1) _[n][−]_ [1]

(2 _n_ )!(2 _n_ + 1)! _[x]_ [2] _[n]_ [+1] _[,]_

(3.3.6)
with the nonvanishing determinant proving at once the requisite non-equality

_pBn_ +1 _,n_ +1 (1 _−_ _aq_ _[r]_ _/bp_ _[r]_ ) _[pB][n,n]_ [ (1] _[ −]_ _[aq][r][/bp][r]_ [)] for all _n_ = 0 _,_ 1 _,_ 2 _, . . . ._
_qAn_ +1 _,n_ +1 (1 _−_ _aq_ _[r]_ _/bp_ _[r]_ ) [=] _qAn,n_ (1 _−_ _aq_ _[r]_ _/bp_ _[r]_ ) _[,]_


For arbitrary algebraic targets _α_ _∈_ **Q** (other than _r_ -th roots or cubic irrationalities), where Thue could not rely on the explicit Hermite–Pad´e approximants to
the binomial functions (1 _−_ _x_ ) _[ν]_, he instead employed [Thu77, § 11] the Dirichlet
box principle, in a flash of insight in the 1908 paper _Om_ _en_ _generel_ _i_ _store_ _hele_ _tal_
_uløsbar ligning_, to derive the existence of similar (but vaguer) polynomial identities.
His key discovery was that the inexplicit polynomial identities found nonconstructively by the Dirichlet box principle worked, _grosso_ _modo_, in essentially the same
way as in the explicit special case of (3.3.4) and (3.3.6). In particular, Thue used a
Wronskian determinant to replace the explicit determinant (3.3.6), now evaluating
to some nonzero degree-2 _n_ +1 polynomial of the form _x_ [(2] _[−][η]_ [)] _[n]_ _V_ ( _x_ ), with small coefficients, for a suitably small parameter _η_ _>_ 0. As deg _V_ _≤_ _ηn_ +1 — or alternatively,
as Thue argued, since the coefficients of _V_ are small, - the polynomial _V_ ( _x_ ) has
forcibly a low order of vanishing at the point _x_ = 1 _−_ _aq_ _[r]_ _/bp_ _[r]_ . Then Thue runs the
construction after taking the corresponding derivative of his auxiliary polynomials.
(See also Zannier [Zan09, § 2] or Masser [Mas16, § 12] for a detailed treatment and
a discussion of nuances.)

Shidlovsky’s lemma is a different generalization of Thue’s Wronskian argument,
whose proofs can still roughly be summarized by a (higher rank) determinantal
identity akin to (3.3.6) (of which the latter is strictly speaking a particular and
representative case) remaining “almost in the monomial form.” It includes Theorems 3.2.8 and 3.2.10, and their multiple variations such as [Bom81, § 3] from the
proof of Bombieri’s _G_ -functions theorem that we discuss in § 15.1, and [DGS94,
Prop. VIII.2.3], [CC85a, Theorem 3.1, Lemma 8.3] from the proof of the Chudnovskys’s fundamental theorem that we mentioned in Remark 3.2.12.


3.3.7. _The_ _Hermite–Pad´e_ _approximants_ _to_ log(1 _−_ _x_ ) _._ We have [Jac1859, § 8] (see
also Feldman–Nesterenko [PS98, ch. 2, § 3.2], Jager [Jag64], and Chu [Chu05] for
various generalizations)



(3.3.8)



_n_



_k_ =0




- _n_

_k_



�2
(1 _−_ _x_ ) _[k]_



2



_n_



_k_ =0




- _n_ �2

( _Hn−k −_ _Hk_ ) (1 _−_ _x_ ) _[k]_ + log(1 _−_ _x_ )

_k_



�2 _n_
_n_



= _x_ [2] _[n]_ [+1]




- 1


0



_t_ _[n]_ ( _t −_ 1) _[n]_ _x_ [2] _[n]_ [+1]

( _tx −_ 1) _[n]_ [+1] _[dt]_ [ =] _[ −]_ (2 _n_ + 1)



_t_ _[n]_ ( _t −_ 1) _[n]_



(2 _n_ + 1)



+ _O_ ( _x_ [2] _[n]_ [+2] ) _,_



58 F. CALEGARI, V. DIMITROV, AND Y. TANG


where _Hr_ := [�] _k_ _[r]_ =1 [1] _[/k]_ [are] [the] [harmonic] [numbers.]


**Remark** **3.3.9.** In terms of the general Meijer _G_ function




_[a][j]_ [+] _[ s]_ [)] _[ds]_

_j_ _[p]_ = _n_ +1 [Γ(] _[a][j]_ _[−]_ _[s]_ [)] _[ z][s]_ 2



2 _πi_ _[,]_




 - _j_ =1 [Γ(] _[b][j]_ _[−]_ _[s]_ [)] [�] _j_ =1 [Γ(1] _[ −]_ _[a][j]_ [+] _[ s]_ [)]

- _qj_ = _m_ +1 [Γ(1] _[ −]_ _[b][j]_ [+] _[ s]_ [)][ �] _[p]_ _j_ = _n_ +1 [Γ(] _[a][j]_ _[−]_




- _mj_ =1 [Γ(] _[b][j]_ _[−]_ _[s]_ [)] [�] _j_ _[n]_






_ℜ_ ( _s_ )= _σ_



_G_ _[m,n]_ _p,q_




- _a_ 1 _···_ _ap_
_b_ 1 _···_ _bq_




 �� _z_ =



the remainder term in (3.3.8) can be expressed also as _−_ ( _n_ !) [2] _G_ [2] 2 _[,]_ _,_ [0] 2 - _n_ +10 _n_ +10 �� 1 _−_ _x_ �.

This general definition as a Barnes integral is valid under the assumption that all
poles of all Γ( _bj_ _−_ _s_ ) are on the right of the integration line _ℜ_ ( _s_ ) = _σ_, while all
poles of all Γ(1 _−_ _aj_ + _s_ ) are on the left of that line. _△_



Here,


_n_

 

_k_ =0




- _n_

_k_



�2
(1 _−_ _x_ ) _[k]_ = 2 _F_ 1




- _−n_ _−_ _n_ ; 1 _−_ _x_ = _x_ _[n]_ _Pn_
1




- _−n_ _−_ _n_
; 1 _−_ _x_
1




- 2 _−_ _x_

_x_




_,_



(3.3.10)




- _n_
( _x_ [2] _−_ 1) _[n]_



1
_Pn_ ( _x_ ) :=
2 _[n]_ _n_ !




- _d_

_dx_



in terms of the Legendre polynomials _Pn_ ( _x_ ): the complete orthogonal system on

[ _−_ 1 _,_ 1] under the Lebesgue measure and the normalization _Pn_ (1) = 1. Their generating series



1
~~_√_~~ 1 _−_ 2 _xz_ + _z_ [2] [=]



_∞_



_n_ =0



_Pn_ ( _x_ ) _z_ _[n]_ (3.3.11)



is precisely the function whose integrality properties — namely: that _Pn_ is integervalued on the odd integers, amounting to the **Z** [ _x_ ] polynomials (2 _x_ ) _[n]_ _Pn_ (1 _/x_ ) in § 3.3.13
below - we exploit in § 14.

If like in § 3.3.3 we multiply (3.3.8) by _z_ _[n]_ and sum the generating series over
_n ∈_ **N**, the resulting



**Q** [ _x_ ] _z_ + log(1 _−_ _x_ ) **Z** [ _x_ ] _z_

                 -                  -                  -                  
function is holonomic in _z_ and has its **Z** [ _x_ ] _z_ and **Q** [ _x_ ] _z_ components satisfy the
homogeneous and inhomogeneous first-order� �ODEs - 


( _−_ 1 + 4 _z −_ 2 _xz −_ _x_ [2] _z_ [2] ) _Y_ _[′]_ ( _z_ ) + (2 _−_ _x −_ _x_ [2] _z_ ) _Y_ ( _z_ ) = 0


and

( _−_ 1 + 4 _z −_ 2 _xz −_ _x_ [2] _z_ [2] ) _Y_ _[′]_ ( _z_ ) + (2 _−_ _x −_ _x_ [2] _z_ ) _Y_ ( _z_ ) = _−x,_


respectively. These are holonomic functions on



(3.3.12)



**C** ∖ _{p−_ ( _x_ ) _, p_ +( _x_ ) _},_ _p±_ ( _x_ ) :=



_√_

- 1 _±_ 1 _−_ _x_

_x_



2

_,_



where these singularities can be also directly obtained from (3.3.10) and (3.3.11).

Specializing _x_ = 1 _/n_ and _y_ = 1 _/m_, we have


_p−_ (1 _/n_ ) _p_ +(1 _/m_ ) _/|mn|_ = 1 + _o|m/n|→_ 1(1) _._


This asymptotic is related to the analyticity mechanism with Hadamard products
in § 14.1, and could be also used there as an alternative, but ultimately equivalent
given § 3.3.13 just below, proof of Theorem C.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 59


3.3.13. _The_ _Hermite–Pad´e_ _approximants_ _to_ log - 11+ _−xx_ - _._ The change of variables

_x �→_ 2 _x/_ (1 + _x_ ) in (3.3.8) rewrites the formula thus:




- 1 _−_ _x_

1 + _x_



�2
( _Hn−k −_ _Hk_ ) (1 _−_ _x_ ) _[k]_ (1 + _x_ ) _[n][−][k]_ + log




(2 _x_ ) _[n]_ _Pn_ (1 _/x_ )



2



_n_



_k_ =0




- _n_

_k_



�2 _n_
_n_



= ( _x_ + _x_ [2] ) [2] _[n]_ [+1]




- 1


0



_t_ _[n]_ ( _t −_ 1) _[n]_ _x_ [2] _[n]_ [+1]

(2 _tx −_ 1 _−_ _x_ ) _[n]_ [+1] _[dt]_ [ =] _[ −]_ (2 _n_ + 1)



_t_ _[n]_ ( _t −_ 1) _[n]_



(2 _n_ + 1)



+ _O_ ( _x_ [2] _[n]_ [+2] ) _._




In § 14 we use the generating functions of these formulas specialized to _x_ := 1 _/a_
with _a_ a large odd integer.


4. Concentration of measure


If we randomly and independently sample a very large number _n−_ 1 of uniformly
distributed points of the segment [0 _,_ 1], the _n_ spacings that remain will be almost
surely close to some ordering of the set _{_ log( _n/j_ ) _/n_ : 1 _≤_ _j_ _≤_ _n}_, while the _n −_ 1
sample points themselves will be almost surely close to some ordering of the set
_{j/n_ : 1 _≤_ _j_ _<_ _n}_ . These facts are simplest expressions of the Law of Large
Numbers in statistics, with the precise quantitative decay rates being captured by
the _concentration_ _of_ _measure_ _phenomenon_ of Dvoretzky and Milman [MS86, Mil92,
Led01] for the high-dimensional _ℓ_ _[r]_ -ball, in the respective cases _r_ = 1 and _r_ = _∞_ . A
popular expression of the measure concentration principle, due to Gromov [Gro07,
§ 3 2 [1] _[.]_ [20],] [is] [to] [say] [that] [the] _[observable]_ _[diameter]_ [of] [the] [unit] [volume] _[ℓ][r]_ [-ball] [in] [the]

asymptotic of high dimension _n_ is on the order of only ~~_√_~~ 1 = _o_ (1), in contrast to
_n_
its diameter as a metric space which is on the order of _[√]_ _n_ . It is the observable
and not the metric properties that are relevant to the various auxiliary polynomial
constructions undertaken in Diophantine approximation.

These specific distributions (and the finer statistics) are best expressed by the
fact [BGMN05, Theorem 1] (going back [18] to Emile [´] Borel [Bor1914, § V] for the
_r_ = 2 case of the Euclidean ball; see also [SZ90, Lemma 1] or [RR91, § 3]) that the
normalized volume measure of the _n_ -dimensional _ℓ_ _[r]_ ball is generated stochastically
by the random vector




_X_ 1 _Xn_

_[, . . .,]_
( _|X_ 1 _|_ _[r]_ + _. . ._ + _|Xn|_ _[r]_ + _Z_ ) [1] _[/r]_ ( _|X_ 1 _|_ _[r]_ + _. . ._ + _|Xn|_ _[r]_ + _Z_ ) [1] _[/r]_







_,_



where _X_ 1 _, . . ., Xn_ are independent and identically distributed random variables
with probability density function 2Γ(1+11 _/r_ ) _[e][−|][t][|][r]_ [,] [and] _[Z]_ [is] [a] [jointly] [independent]
random variable with the exponential density function _e_ _[−][t]_ _· χ_ [0 _,∞_ )( _t_ ). Moreover,
the concentration function is Gaussian. These features are general, while for our
purposes here, only the simplest statement with the _ℓ_ _[∞]_ -ball is used. In this _r_ _→∞_
limiting case, one additional (but only technical) simplification is that the random
vector components in the stochastic generation of _µ_ [ _−_ 1 _,_ 1] _n_ are independent rather
than merely asymptotically independent.

In the multivariable auxiliary Diophantine constructions §§ 6 and 8, we will
use measure concentration ideas as described in § 2.13.4. One aspect of this is


18The classic theorem relating the normal distribution to the Euclidean sphere is popularly
ascribed to Poincar´e in 1912, but see [DF87, § 6] for a scrupulous historical research, and a
discussion of a broader context.


60 F. CALEGARI, V. DIMITROV, AND Y. TANG


to constrict the component sets _{kj}_ of the high-dimensional exponent vectors **k**
in all the monomials **x** **[k]** occurring in the auxiliary polynomial constructions from
the evaluation modules that we introduced in § 2.13.1 and studied in § 3.1. This
type of application is among the most standard in Diophantine approximation,
after the classic works of Roth [BG06, § 6.3.5] and Schmidt [19] [BG06, § 7.5.15], and
especially Wirsing [Wir71, § 4.2] (see also [Sto74, Theorem 7.2.1] for two alternative
and more detailed treatments of the relevant material from Wirsing’s argument).
Methodologically our high-dimensional Diophantine analysis in § 6 is rather similar
to the multivariable auxiliary polynomial constructions that Wirsing used in the
proof of his theorem on the bad approximability of a fixed algebraic target by
algebraic approximants of a given degree.


4.1. **The Erd¨os–Tur´an bound.** Recall the definition of the box discrepancy function on the hypercube; cf [CDT21, § 2.5.3].


**Definition** **4.1.1.** The (normalized, box) **discrepancy** **function** _D_ : [0 _,_ 1] _[n]_ _→_
(0 _,_ 1] is the supremum over all closed intervals _I_ = [ _a, b_ ] _⊂_ [0 _,_ 1] of the defect
between the length _µ_ Lebesgue( _I_ ) = _b −_ _a_ of _I_ and the proportion of points falling
inside _I_ :



1
_µ_ Lebesgue( _I_ ) _−_ [:] _[t][i]_ _[∈]_ _[I][}]_
���� _n_ [#] _[{][i]_



_D_ ( _t_ 1 _, . . ., tn_ ) := sup
_I⊂_ [0 _,_ 1)



_._
����



_≃_
With the identification [0 _,_ 1) _[n]_ _−→_ **T** _[n]_ induced from _e_ ( _t_ ) := exp(2 _πit_ ), harmonic
analysis on the circle supplies a basic way to upper-bound the discrepancy function.
The Erd¨os–Tur´an inequality states [DT97, Theorem 1.14]



_K_



_k_ =1



1

_k_



����







_e_ ( _kt_ 1) + _. . ._ + _e_ ( _ktn_ )
���� _n_



_D_ ( _t_ 1 _, . . ., tn_ ) _≤_ 3




1
_K_ + 1 [+]



_∀K_ _∈_ **N** _,_ (4.1.2)



in terms of the character sums on the group **T** .


4.2. **The** **large** **deviations** **bound.** The following estimate will be critical.


**Theorem** **4.2.1.** _There_ _exist_ _two_ _absolute_ _constants_ _C, c_ _∈_ **R** _such_ _that_ _for_ _any_
_ε >_ 0 _and_ _any_ _n ∈_ **N** _,_ _the_ _set_

_Bε_ _[n]_ [:=] _[ {]_ **[t]** _[ ∈]_ [[0] _[,]_ [ 1]] _[n]_ [:] _[D]_ [(] **[t]** [)] _[ ≥]_ _[ε][}]_

_has_ _n-dimensional_ _Lebesgue_ _measure_ _smaller_ _than_ _Ce_ _[−][cε]_ [4] _[n]_ _._


For instance, the proof will show that we can take _c_ = 1 _/_ 300 and _C_ = 100 in
this theorem.


19In the proof of Schmidt’s Subspace theorem, the “ _d_ + 1” exponent for the bad approximability in projective space **P** _[d]_ receives a probabilistic explanation as the reciprocal of the equal
expectations of the individual coordinates of a point _ξ_ taken at random from the surface boundary of the _d_ +1-dimensional standard simplex. The concentration property, used for the parameter
count at the auxiliary polynomial construction in the Thue–Siegel lemma, states precisely that all
the column sums in a tall _n ×_ ( _d_ + 1) matrix made of _n_ _→∞_ such independent and identically
distributed random rows _ξ_ converge in probability to the expectation _n/_ ( _d_ + 1), at an asymptotic
rate exponential in _−n_ . See [FW94, § 3, _Example_ _1_ ] for a broader context of Harder–Narasimhan
filtrations on graded algebras of auxiliary functions. The work of Faltings and W¨ustholz made a
deeper use of probability measures which, in combination with the Faltings product theorem for
directly treating the nonvanishing of the auxiliary construction at the special point, ultimately
eliminates the difficult geometry of numbers part from Schmidt’s proof.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 61


**Remark** **4.2.2.** The existence of an exponential (in the negative of the dimension)
asymptotic decay rate is a hallmark of basic concepts of entropy in the theory of
large deviations [Ell06]. The specific rate estimate worked out in Theorem 4.2.1 is of
no consequence for our purposes, but its existence is used crucially in §§ 6, 8. An alternative path to Theorem 4.2.1, not using harmonic analysis and the Erd¨os–Tur´an
bound (and with different, indeed better numerical constants _c, C_ ), but instead
taking for base the rudimentary Chebyshev estimate [Wir71, Lemma 12], can be
derived from the bound _≤_ _e_ _[−][πr]_ [2] on the concentration function [Led01, Prop. 2.8] for
the uniform measure on [0 _,_ 1] _[n]_ . In Ledoux’s book, the latter concentration inequality is obtained as a consequence [Led01, Cor. 2.6] under a contraction of the sharp
estimate _≤_ _e_ _[−][r]_ [2] _[/]_ [2] for the concentration function of the canonical Gaussian measure
on **R** _[n]_ . The latter, in turn, is traditionally a consequence of L´evy’s isoperimetric
inequality on the Euclidean sphere [Led01, Theorem 2.3]. _△_


Our proof of Theorem 4.2.1 will be based on the most standard form of Hoeffding’s concentration inequality [Hoe63]. For the sum of independent random variables _X_ 1 _, . . ., Xn_ taking values in the interval [ _−_ 1 _,_ 1], Hoeffding’s inequality [BLM13,
Theorem 2.8] bounds the large deviation tail probability exponentially by




                 
**P** _X_ 1 + _. . ._ + _Xn −_ **E** [ _X_ 1 + _. . ._ + _Xn_ ] _≥_ _εn_ _≤_ 2 _e_ _[−][ε]_ [2] _[n/]_ [2] _._ (4.2.3)

���� ���



On changing _ε_ to _ε/_ 2 and using the triangle inequality and the subadditivity of
probability, we can apply this to the real and imaginary parts of **T** -valued independent random variables _Z_ 1 _, . . ., Zn_ to get the following variant:


**Lemma** **4.2.4** (Hoeffding) **.** _The_ _sum_ _of_ _independent_ _random_ _variables_ _Z_ 1 _, . . ., Zn_
_taking_ _values_ _in_ _the_ _complex_ _unit_ _circle_ **T** _has_ _the_ _tail_ _probability_ _large_ _deviations_
_bound_




                
**P** _Z_ 1 + _. . ._ + _Zn −_ **E** [ _Z_ 1 + _. . ._ + _Zn_ ] _≥_ _εn_ _≤_ 4 _e_ _[−][ε]_ [2] _[n/]_ [8] _._ (4.2.5)

���� ���



_Proof_ _of_ _Theorem_ _4.2.1._ In combination with the Erd¨os–Tur´an bound, we derive a
proof of the theorem, with the following explicit estimate. Take _Z_ 1 _, . . ., Zn_ to be
independent and uniformly distributed points of the circle **T** . Then **E** [ _Z_ 1 _[k]_ [+] _[ . . .]_ [ +]

_Zn_ _[k]_ [] = 0] [for] [all] _[k]_ [= 1] _[,]_ [ 2] _[, . . .]_ [,] [giving] [uniformly] [by] [Hoeffding’s] [bound] [(][4.2.5][)]




  _≥_ _ε_ _≤_ 4 _e_ _[−][ε]_ [2] _[k]_ [2] _[n/]_ [8] _._ (4.2.6)
����




 - 1

**P**

_k_



_Z_ 1 _[k]_ [+] _[ . . .]_ [ +] _[ Z]_ _n_ _[k]_
���� _n_



It follows that for every _K_ _∈_ **N** and _ε >_ 0 the probability



_K_



_k_ =1



1

_k_




     
3
_≥_
���� _K_ + 1 [+ 3] _[Kε]_



_Z_ 1 _[k]_ [+] _[ . . .]_ [ +] _[ Z]_ _n_ _[k]_
���� _n_



**P**




3
_K_ + 1 [+ 3]



_≤_ 4 _Ke_ _[−][ε]_ [2] _[n/]_ [8] _._



If we firstly change _ε_ to ( _ε/_ 6) [2] and then select _K_ := _⌊_ 6 _/ε⌋_, we derive




3
_K_ + 1 [+ 3]



_K_



_k_ =1



1

_k_




   
_≤_ min 1 _,_ (24 _/ε_ ) _e_ _[−][ε]_ [4] _[n/]_ [288][�] _._



_≥_ _ε_
����



��



_Z_ 1 _[k]_ [+] _[ . . .]_ [ +] _[ Z]_ _n_ _[k]_
���� _n_



inf
_K∈_ **N**





**P**



(4.2.7)
By the Erd¨os–Tur´an inequality (4.1.2), the left-hand side of (4.2.7) is an upper
bound on our requisite vol( _Bε_ _[n]_ [)] [=] [vol(] _[{][D]_ [(] **[t]** [)] _[≥]_ _[ε][}]_ [).] [The] [right-hand] [side] [of] [(][4.2.7][)]

is majorized by 100 _e_ _[−][ε]_ [4] _[n/]_ [300] for all _n ≥_ 1 and all _ε >_ 0. 

62 F. CALEGARI, V. DIMITROV, AND Y. TANG


5. The cost of an integration


The basic idea of our solution [CDT21] of the unbounded denominators conjecture is that we can get useful holonomy bounds on certain **Q** ( _x_ )-linear spaces
of algebraic functions that come from a supposed **Z** _q_ modular function _f_ ( _τ_ ) on
a noncongruence subgroup of SL2( **Z** ), expanded formally� - in the modular function
_x_ = _λ/_ 16 via the equality of rings **Z** _q_ = **Z** _x_ . In that setting, the key point
was in getting an asymptotically tight� �holonomy� - bound which only runs into a
contradiction upon successively including more and more functions with the transformation _f_ ( _τ_ ) ⇝ _f_ ( _pτ_ ) for a range of primes _p_, and finding that the increase in
the dimension of **Z** _q_ modular functions is more than the increase in the holonomy
bound, unless _f_ ( _τ_ )�was� congruence to begin with.

In our present paper, we have a somewhat analogous scheme where the role of
the transformation _f_ ( _τ_ ) ⇝ _f_ ( _pτ_ ) is taken up by an integration _f_ ( _x_ ) ⇝ - ( _f_ ( _x_ ) _−_

_f_ (0)) _[dx]_ _x_ [.] [Here] [it] [is] [more] [of] [a] [gamble] [whether] [or] [not] [the] [increase] [in] [the] [dimension]

(which we compute in § 12 and § 14.3 for our main application to Theorems A and C)
turns out enough of a compensation for the increase in the bound (which comes
entirely through the added denominators, and is handled in the present section by
a prime number theorem estimate). We find it astonishing that the integrations
gamble succeeds as a crucial ingredient for both of our main applications in the
present paper: Theorem A on the **Q** -linear independence of 1 _, ζ_ (2), and _L_ (2 _, χ−_ 3),
and Theorem C on the irrationality of certain products of two logarithms.

This section establishes some preparatory Lemmas which will be used to compute the added denominator cost for including such integrations into the setup of
Theorem 2.5.1. The upshot will be the integration cost function of Definition 6.0.1
of the next section, and our main result Theorem 6.0.2 where this function is used
to define an added denominators term _τ_ _[♯]_ to the _τ_ ( **b** ) of Theorem 2.5.1.

The following lemma is a direct consequence of the prime number theorem.


**Lemma** **5.0.1.**

_(1)_ _If_ _k_ _∼_ _γn_ _for_ _a_ _fixed_ _γ_ _∈_ (0 _,_ 1] _,_ _the_ _lowest_ _common_ _multiple_ _Ln,k_ _of_ _the_

_consecutive_ _integers_ _n −_ _k, n −_ _k_ + 1 _, . . ., n_ _is_ _asymptotic_ _under_ _n →∞_ _to_











_⌊_ 1 _/γ⌋−_ 1

 






1

_h_







_n_
 _k_ + _⌊_ 1 _/γ⌋_ [+] _[ o]_ [(] _[n]_ [)]  _._



exp







_h_ =1



_This_ _bound_ _is_ _uniform_ _for_ _all_ _γ_ _≥_ _γ_ 0 _,_ _where_ _γ_ 0 _>_ 0 _is_ _a_ _fixed_ _constant,_ _in_
_the_ _following_ _sense,_ _for_ _any_ _ϵ_ _>_ 0 _,_ _there_ _exists_ _N_ = _N_ ( _γ_ 0 _, ϵ_ ) _such_ _that_ _for_
_all_ _n ≥_ _N_ _and_ _γ_ _≥_ _γ_ 0 _,_ _the_ _error_ _term_ _is_ _at_ _most_ _ϵn._
_(2)_ _If_ _k_ = _o_ ( _n_ ) _,_ _then_ _the_ _lowest_ _common_ _multiple_ _Ln,k_ _of_ _the_ _consecutive_ _inte-_

_gers_ _n −_ _k, n −_ _k_ + 1 _, . . ., n_ _is_ exp( _o_ ( _n_ )) _._ _Moreover,_ _as_ _n →∞,_ _we_ _have_ _for_
_all_ 0 _≤_ _k_ _≤_ _n,_















_n_
 _k_ + _⌊_ 1 _/γ⌋_ [+] _[ o]_ [(] _[n]_ [)]  _,_



_Ln,k_ _≤_ exp











_⌊_ 1 _/γ⌋−_ 1

 

_h_ =1



1

_h_



_where_ _γ_ = _k/n_ _and_ _and_ _if_ _k_ = 0 _, γ_ = 0 _,_ _the_ _above_ _formula_ _is_ _to_ _be_ _inter-_
_preted_ _as_ exp( _o_ ( _n_ )) _._ _The_ _error_ _term_ _o_ ( _n_ ) _in_ _this_ _upper_ _bound_ _is_ _uniform._


**Basic** **Remark** **5.0.2.** If _k_ _≥_ _n/_ 2, then [1 _,_ 2 _, . . ., n_ ] = [( _n −_ _k_ ) _, . . ., n_ ], because
if _p ≤_ _n_ then some multiple of _p_ lies in [ _n/_ 2 _, n_ ]. Hence _Ln,k_ does not depend on _k_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 63


within this range. With _γ_ = _k/n_ and _n_ _→∞_, the exponent in this inequality in
terms of _γ_ as a multiple of _n_ is given in Figure 5.0.3. _△_


Figure 5.0.3. The bound for log( _Ln,k_ ) _/n_ as a function of _γ_ = _k/n_
with _n →∞_ .


_Proof_ _of_ _Lemma_ _5.0.1._ We begin with part (1). By the prime number theorem, the
main term in [1 _, . . ., n_ ] (after taking log) is given by [�] _p≤n_ [log] _[ p]_ [(i.e.,] [we] [may] [just]

count primes without counting multiplicities). The error term here is independent
of _γ_ . Thus the exponential asymptotic rate of [ _n −_ _k, . . ., n_ ] is given by counting
how many of the primes _p_ _≤_ _n_ divide at least one among _n −_ _k, . . ., n_ . The only
primes _p ≤_ _n_ not occurring in this count are those that admit an _a ∈_ **N** _>_ 0 such that
_ap < n −_ _k_ and ( _a_ + 1) _p > n_ . Given such an _a_, the primes _p_ in question are exactly
the primes from the interval ( _n/_ ( _a_ + 1) _,_ ( _n −_ _k_ ) _/a_ ). This is a non-empty interval if
and only if _a_ + 1 _<_ 1 _/γ_ ; in which case its length equals _n_ ((1 _−_ _γ_ ) _/a −_ 1 _/_ ( _a_ + 1)).
Hence, log [ _n −_ _k, . . ., n_ ] amounts to







 + _o_ ( _n_ )



_n_






1 _−_



_⌊_ 1 _/γ⌋−_ 1

 


((1 _−_ _γ_ ) _/a −_ 1 _/_ ( _a_ + 1))



_a_ =1


 _⌊_ 1 _/γ⌋−_ 1

 


_a_ =1



 + 1 _/_ ( _⌊_ 1 _/γ⌋_ )











= _n_






 _γ_



1 _/a_



 + _o_ ( _n_ ) _._



Note that from our assumption _γ_ _≥_ _γ_ 0, the above sum is a finite sum with a uniform
upper bound on its number of terms. Also, the error term from the prime number
theorem is uniformly controlled as it is only being applied to intervals whose lengths
and endpoints are controlled uniformly in _n_ .

We now consider case (2) of Lemma 5.0.1. The precise formulation of the first
assertion is that for any _ϵ_ _>_ 0, there exist _N_ = _N_ ( _ϵ_ ) and _δ_ = _δ_ ( _ϵ_ ) such that for
all _n_ _>_ _N_ and all _k_ _<_ _δn_, we have _Ln,k_ _<_ _ϵn_ . This is a consequence of (1). More
precisely, for _δ_ _<_ 1 _/_ 2 by definition, for all _k_ _< δn_, we have















_._




_Ln,k_ _≤_ _Ln,δn_ = exp


_≤_ exp



�� _δ_ (1 + log(1 _/δ_ )) + (1 _/δ −_ 1) _[−]_ [1][�]



_⌊_ 1 _/δ⌋−_ 1

 

_h_ =1







1

_h_



_n_
 _δn_ + _⌊_ 1 _/δ⌋_ [+] _[ o][δ]_ [(] _[n]_ [)] 



_n_
 _δn_ + _⌊_ 1 _/δ⌋_ [+] _[ o][δ]_ [(] _[n]_ [)]



_n_ + _oδ_ ( _n_ )


64 F. CALEGARI, V. DIMITROV, AND Y. TANG


Note that lim _δ→_ 0 _δ_ (1 + log(1 _/δ_ )) + (1 _/δ_ _−_ 1) _[−]_ [1] = 0; we pick a _δ_ = _δ_ ( _ϵ_ ) with
_δ_ (1 + log(1 _/δ_ )) + (1 _/δ −_ 1) _[−]_ [1] _< ϵ/_ 2. For this _δ_, by (1), there exists _N_ = _N_ ( _δ, ϵ_ ) =
_N_ ( _ϵ_ ) such that for _n > N_, the error term _oδ_ ( _n_ ) _<_ ( _ϵ/_ 2) _n_ . Then for all _n > N_ and
_k_ _< δn_, we have _Ln,k_ _< ϵn_ .

The precise formulation of the second assertion is that for any _ϵ >_ 0, there exists
_N_ = _N_ ( _ϵ_ ) such that for all _n > N_ and all 0 _≤_ _k_ _≤_ _n_, we have



1

_h_





_n_
 _k_ + _⌊_ 1 _/γ⌋_ [+] _[ ϵn.]_



log _Ln,k_ _≤_










_⌊_ 1 _/γ⌋−_ 1

 

_h_ =1



Note that from the proof of the first assertion above, there exists _δ_ = _δ_ ( _ϵ_ ) such
that the above inequality holds for all _n > N_ 1( _ϵ_ ) and _k_ _< δn_ . Moreover, from part
(1) with _γ_ 0 = _δ_, the above inequality holds for all _n_ _>_ _N_ 2( _δ, ϵ_ ) = _N_ 2( _ϵ_ ). Thus the
desired bound holds for all _n >_ max _{N_ 1( _ϵ_ ) _, N_ 2( _ϵ_ ) _}_ . 

The following is a variant of the above lemma.


**Lemma** **5.0.4.**



_(1)_ _Fix_ _γ_ 0 _≤_ _γ_ _[′]_



_Fix_ _γ_ 0 _≤_ _γ_ 0 _[′]_ _[∈]_ [(0] _[,]_ [ 1)] _[.]_ _[For]_ _[k, l]_ _[≤]_ _[n]_ _[such]_ _[that]_ _[γ]_ [0] _[≤]_ _[k/n]_ _[and]_ _[γ]_ [0] _[≤]_ _[l/n]_ _[≤]_ _[γ]_ 0 _[′]_ _[,]_

_the logarithm of the product L_ _[≥][l]_ _[of the primes][ p > l][ that have some multiple]_



_the logarithm of the product Ln,k_ _[of the primes][ p > l][ that have some multiple]_

_in_ _the_ _interval_ [ _n −_ _k, n_ ] _is_ _asymptotic_ _—_ _as_ _n →∞_ _uniformly_ _with_ _respect_
_to_ _k, l_ _—_ _to_

 



1 _/h_







�+
+ _o_ ( _n_ ) _,_



 +



 _k_



_⌊_ ( _n−k_ ) _/_ max( _k,l_ ) _⌋_

 



- _n_
_⌊_ ( _n_ + ( _l −_ _k_ ) [+] ) _/_ max( _k, l_ ) _⌋_ _[−]_ _[l]_



_h_ =1



_where_ _α_ [+] := max(0 _, α_ ) _and_ _the_ _convention_ _being_ _that_ [�] _h_ _[b]_ = _a_ _[is]_ _[over]_ _[all]_

_integers_ _in_ _the_ _range_ _a ≤_ _h ≤_ _b,_ _and_ _the_ _empty_ _sum_ _is_ _zero._
_(2)_ _Moreover,_ _as_ _n →∞,_ _for_ _all_ 0 _≤_ _k, l ≤_ _n,_ _we_ _have_



_⌊_ ( _n−k_ ) _/_ max( _k,l_ ) _⌋_

 

_h_ =1




- _n_
_⌊_ ( _n_ + ( _l −_ _k_ ) [+] ) _/_ max( _k, l_ ) _⌋_ _[−]_ _[l]_






 +



�+
+ _o_ ( _n_ ) _,_



log _L_ _[≥]_ _n,k_ _[l]_ _[≤]_






 _k_



1 _/h_



_where_ _the_ _error_ _term_ _is_ _uniform_ _with_ _respect_ _to_ _all_ _k, l._

_(If_ _k_ = _l_ = 0 _,_ _the_ _right-hand_ _side_ _of_ _the_ _above_ _bound_ _is_ _to_ _be_ _interpreted_
_as_ _o_ ( _n_ ) _.)_


_Proof._ We begin with part (1). As in the proof of Lemma 5.0.1, the primes _p_ _≤_
_n_ that do not have any multiples among _n_ _−_ _k, . . ., n_ are the ones that lie in
_∪a_ _[⌊][n/k]_ =1 _[⌋−]_ [1] ( _n/_ ( _a_ + 1) _,_ ( _n −_ _k_ ) _/a_ ). The new assumption here that _p_ _>_ _l_ implies that

_a <_ ( _n −_ _k_ ) _/l_, and hence that




_∪_ _[⌊]_ [(] _[n][−][k]_ [)] _[/k][⌋]_




_∩_ ( _l, n_ ]



_a_ =1 ( _n/_ ( _a_ + 1) _,_ ( _n −_ _k_ ) _/a_ )




_∪_ (max( _n/_ ( _h_ 0 + 1) _, l_ ) _,_ ( _n −_ _k_ ) _/h_ 0) _,_



=




_∪_ _[h]_ [0] _[−]_ [1]




[0]

_a_ =1 [(] _[n/]_ [(] _[a]_ [ + 1)] _[,]_ [ (] _[n][ −]_ _[k]_ [)] _[/a]_ [)]



where _h_ 0 = _⌊_ ( _n −_ _k_ ) _/_ max( _k, l_ ) _⌋_ .


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 65


By the prime number theorem, our asymptotic is given by




- _h_ 0

 


+ _o_ ( _n_ )



_n −_ _l −_




                 
(( _n −_ _k_ ) _/a −_ _n/_ ( _a_ + 1)) _−_ (max( _n/_ ( _h_ 0 + 1) _, l_ ) _−_ _n/_ ( _h_ 0 + 1))



_a_ =1


+ max( _n/_ ( _h_ 0 + 1) _, l_ ) _−_ _l_ + _o_ ( _n_ ) = _k_




- _h_ 0

 

_a_ =1




 
1 _/a_



+ ( _n/_ ( _h_ 0 + 1) _−_ _l_ ) [+] + _o_ ( _n_ )



= _k_




- _h_ 0

 

_a_ =1




 
1 _/a_



_n_ _n_
and _n/_ ( _h_ 0 + 1) =
_⌊_ ( _n −_ _k_ ) _/_ max( _k, l_ ) _⌋_ + 1 [=] _⌊_ ( _n_ + ( _l −_ _k_ ) [+] ) _/_ max( _k, l_ ) _⌋_ [.]

The precise formulation of the second assertion (2) is that for any _ϵ_ _>_ 0, there
exists _N_ = _N_ ( _ϵ_ ) such that for all _n > N_ and all 0 _≤_ _k, l ≤_ _n_, we have




- _n_
_⌊_ ( _n_ + ( _l −_ _k_ ) [+] ) _/_ max( _k, l_ ) _⌋_ _[−]_ _[l]_



�+
+ _ϵn._



log _L_ _[≥]_ _n,k_ _[l]_ _[≤]_



 _⌊_ ( _n−k_ ) _/_ max( _k,l_ ) _⌋_

 _k_ 

_h_ =1



1 _/h_






 +



By Lemma 5.0.1 (2), there exists _δ_ = _δ_ ( _ϵ_ ) such that for all _n_ _>_ _N_ 1( _ϵ_ ) and all
_k_ _≤_ _δn_, we have

log _L_ _[≥]_ _n,k_ _[l]_ _[≤]_ [log] _[ L][n,k]_ _[< ϵn.]_


Therefore, we now assume _k_ _>_ _δn_ . For _l_ _<_ min _{δ, ϵ/_ 2 _}n_ _<_ _k_, by Lemma 5.0.1(1),
we have that for _n > N_ 2( _δ, ϵ/_ 2) = _N_ 2( _ϵ_ ),



_⌊_ ( _n−k_ ) _/k⌋_

 - 1 _/h_


_h_ =1


_⌊_ ( _n−k_ ) _/k⌋_

 - 1 _/h_


_h_ =1






 +





_n_
 + _⌊n/k⌋_ [+ (] _[ϵ/]_ [2)] _[n]_



log _L_ _[≥]_ _n,k_ _[l]_ _[≤]_ [log] _[ L][n,k]_ _[≤]_


_≤_






 _k_





 _k_




- _n_
_⌊n/k⌋_ _[−]_ _[l]_



�+
+ _ϵn,_



which is the desired bound as max( _k, l_ ) = _k_ in this case. For _l_ _>_ (1 _−_ _δ/_ 2) _n_, by
definition, we have log _L_ _[≥]_ _n,k_ _[l]_ _[≤]_ [log] _[ L]_ _n,k_ _[≥]_ [(1] _[−][δ/]_ [2)] _[n]_ . Applying (1) to _γ_ 0 = _δ, γ_ 0 _[′]_ [= 1] _[ −]_ _[δ/]_ [2,]

we have that there exists _N_ 3 = _N_ 3( _δ_ ) = _N_ 3( _ϵ_ ) such that for all _n > N_ 3, we have




_[≥]_ _n,k_ _[l]_ _[≤]_ [log] _[ L]_ _n,k_ _[≥]_ [(1] _[−][δ/]_ [2)] _[n]_




[(1] _[δ/]_ [2)] _[n]_

_n,k_ . Applying (1) to _γ_ 0 = _δ, γ_ _[′]_



_⌊_ ( _n−k_ ) _/_ max( _k,_ (1 _−δ/_ 2) _n_ ) _⌋_

  

_h_ =1



log _L_ _[≥]_ _n,k_ [(1] _[−][δ/]_ [2)] _[n]_ _≤_






 _k_



1 _/h_










�+
+ ( _ϵ/_ 2) _n._



+




- _n_
_⌊_ ( _n_ + ((1 _−_ _δ/_ 2) _n −_ _k_ ) [+] ) _/_ max( _k,_ (1 _−_ _δ/_ 2) _n_ ) _⌋_ _[−]_ [(1] _[ −]_ _[δ/]_ [2)] _[n]_



Note that the first term is 0 since _n_ _−_ _k_ _<_ (1 _−_ _δ/_ 2) _n_ and the second term _≤_
_n −_ ((1 _−_ _δ/_ 2) _n ≤_ ( _δ/_ 2) _n_ . For the above proof, we may shrink _δ_ to make it _< ϵ_ and
then the above discussion shows that for all _l_ _≥_ (1 _−_ _δ/_ 2) _n_, we have the desired
bound

log _L_ _[≥]_ _n,k_ _[l]_ _[≤]_ [log] _[ L][n,k]_ _[≤]_ _[ϵn.]_


Now we only remain to consider _k_ _≥_ _δn_ and min _{δ, ϵ/_ 2 _}n_ _≤_ _l_ _<_ (1 _−_ _δ/_ 2) _n_ and
this case follows from (1). 

66 F. CALEGARI, V. DIMITROV, AND Y. TANG


6. The fine holonomy bound


In this section, we arrive at our first main holonomy bound (Theorem 6.0.2),
which we prove by revisiting the method in [CDT21, § 2.5] and enhancing it by the
(standard) results of § 3 and § 4. This elementary treatment of our bound suffices
for the proof of Theorems A and C and for all our other applications in this paper.
Later, in § 7 and § 8, we will prove other holonomy bounds, some of which involve
a Bost–Charles double integral that is theoretically smaller than the rearrangement
integral in (6.0.15); however, we will find in Remark 8.1.17 and § 8.3 the difference
to be negligibly small in practice. For our default treatment we have opted to
highlight the increasing rearrangement feature which occurs, under a probabilistic
interpretation, simultaneously in the top and bottom quantities in the holonomy
quotient (6.0.10).

In order to state our holonomy bound, we first define (following Lemma 5.0.4) a
function to measure up the additional contributions to the coefficient denominators
in our multivariable evaluation module under including the _integrals_ of our original
set of functions, as discussed in § 5. (In the statement of Theorem 6.0.2, these will
be the functions _fi_ of the form (6.0.9) with _ei_ _>_ 0.)


**Definition** **6.0.1.** For 0 _≤_ max _{u,_ 1 _} ≤_ _v_ and _w_ _≤_ _v_, set






 _[dt]_




- _v_


max _{u,_ 1 _}_



 _⌊_ ( _t−_ 1) _/_ max(1 _,w_ ) _⌋_
 - 1 _/h_







_Iu_ _[v]_ [(] _[w]_ [) :=]




- 1

max _{t −_ _w,_ 0 _} dt_ +

min _{u,_ 1 _}_



_h_ =1



+




- _v_

max

max _{u,_ 1 _}_




- _t_ 
_dt._

_⌊_ ( _t_ + max(0 _, w −_ 1)) _/_ max(1 _, w_ ) _⌋_ _[−]_ _[w,]_ [ 0]



We now have:


**Theorem** **6.0.2.** _Consider_ _two_ _positive_ _integers_ _m, r_ _∈_ **N** _>_ 0 _,_ _a_ _nonnegative_ _integer_
_vector_ **e** := ( _e_ 1 _, . . ., em_ ) _∈_ **N** _[m]_ _,_ _and_ _an_ _m × r_ _rectangular_ _array_ _of_ _nonnegative_ _real_
_numbers_



1 _≤i≤m,_ 1 _≤j≤r_ _[,]_



**b** :=




- _bi,j_ 


_all_ _of_ _whose_ _columns_ _have_ _the_ _form_


0 = _b_ 1 _,j_ = _· · ·_ = _buj_ _,j_ _< buj_ +1 _,j_ = _· · ·_ = _bm,j_ =: _bj,_ _∀j_ = 1 _, . . ., r,_ (6.0.3)


_for_ _some_ _uj_ _∈{_ 0 _,_ 1 _, . . ., m}_ _depending_ _on_ _the_ _column._ _Let_


_σi_ := _bi,_ 1 + _. . ._ + _bi,r,_ _i_ = 1 _, . . ., m_


_be_ _the_ _i-th_ _row_ _sum,_ _and_ _define_



1
_τ_ _[♭]_ ( **b** ) :=
_m_ [2]



_m_




_i_ =1



(2 _i −_ 1) _σi_ = _σm −_ [1]



_r_



_j_ =1



_u_ [2] _j_ _[b][j]_ _[∈]_ [[0] _[, σ][m]_ []] _[.]_ (6.0.4)



_m_ [2]



_and,_ _with_ _Iξ_ _[m]_ [(] _[ξ]_ [)] _[as]_ _[in]_ _[Definition]_ _[6.0.1][,]_


          



_I_ _[m]_







_τ_ _[♯]_ ( **e** ) := (2 _/m_ [2] ) min

_ξ∈_ [0 _,m_ ]


_Define,_ _finally,_



_ξ_



_m_



_i_ =1



_ei_ +




max
1 _≤i≤m_ _[e][i]_



_ξ_ [(] _[ξ]_ [)]



_._ (6.0.5)



_τ_ ( **b** ; **e** ) := _τ_ _[♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ) _._ (6.0.6)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 67


_Consider_ _a_ _sequence_ _of_ _holomorphic_ _mappings_ _φ_ 0 _, . . ., φl_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _with_
_derivatives_ _(_ conformal sizes _)_ _satisfying_



_|φ_ _[′]_




_[′]_ 0 [(0)] _[|][ <][ |][φ][′]_ 1 [(0)] _[|][ <][ · · ·][ <][ |][φ][′]_ _l_ [(0)] _[|]_ _and_ _|φ_ _[′]_ _l_




_[′]_ _l_ [(0)] _[|][ > e]_ [max(] _[σ][m][,τ]_ [(] **[b]** [;] **[e]** [))] _[.]_ (6.0.7)



_Accordingly,_ _partition_ _the_ _segment_ [0 _, m_ ] _by_ _introducing_ _the_ _division_ _point_ _parame-_
_ters_

0 = _γ_ 0 _< · · · < γl_ _< γl_ +1 = _m,_
_and_ _use_ _these_ _choices_ _to_ _define_ _an_ _L_ [1] _function_ _by_ _piecewise_ _patching_ _the_ _functions_
log _|φk|_ _on_ _the_ _circle_ **T** _according_ _to_ _the_ _linear_ _scaling_ _of_ [0 _,_ 1) _to_ [ _γk/m, γk_ +1 _/m_ ) _:_

_g_ _**φ**_ _,_ _**γ**_ : [0 _,_ 1) _→_ **R** _∪{−∞},_



(6.0.8)
_on_ _t ∈_ [ _γk/m, γk_ +1 _/m_ ) _._
�����



_g_ _**φ**_ _,_ _**γ**_ ( _t_ ) := log



_φk_
����




- _e_ 2 _πi_ _γkmt_ +1 _−−γkγk_




_e_



_Iffunctionsthere_ _existswith_ _andenominatorm-tuple_ _f_ 1 _types, . . ., fofmthe∈_ **Q** _form_ - _x_ - _of_ **Q** ( _x_ ) _-linearly_ _independent_ _formal_



_fi_ ( _x_ ) = _ai,_ 0 +



_∞_



_n_ =1



_ai,n_



_x_ _[n]_

_ai,n_ _∈_ **Z** _,_ (6.0.9)
_n_ _[e][i]_ [1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] _[,]_



_x_ _[n]_



_allsuchpairsthati_ = 1 _fi_ ( _φ, . . ., mk_ ( _z_ )) _∈and_ **C** - _zk_ - = 0 _is_ _the, . . ., lgerm,_ _thenof_ _a_ _meromorphic_ _function_ _on_ _|z|_ _<_ 1 _for_




- 1



_|φk_ [(0)] _[|]_

_|φ_ _[′]_ [(0)]




_[′]_ _k−_ 1 [(0)] _[|]_



_m_



_l_



_k_ =1



_γ_ [2]



_|φ_ _[′]_
_k_ [2] [log]

_[′]_



_m ≤_



2 _t · g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt]_ [ +] [1]
0 _m_



log _|φ_ _[′]_ _l_ [(0)] _[| −]_ _[τ]_ [(] **[b]** [;] **[ e]** [)]



(6.0.10)



_k_ [2] [log] _|φ_ _[′]_ _k_

_[′]_




- 1



max ( _g_ _**φ**_ _,_ _**γ**_ ( _s_ ) _, g_ _**φ**_ _,_ _**γ**_ ( _t_ )) _ds dt_ + [1]
0 _m_



_._

_[′]_ _l_ [(0)] _[| −]_ _[τ]_ [(] **[b]** [;] **[ e]** [)]



_l_




_|φk_ [(0)] _[|]_

_|φ_ _[′]_ [(0)]




_[′]_ _k−_ 1 [(0)] _[|]_



_m_



_k_ =1



_γ_ [2]



=




- 1


0



log _|φ_ _[′]_



_If_ _moreover_ _all_ _functions_ _fi_ _are_ a priori _assumed_ _to_ _be_ _holonomic,_ _the_ _assumption_
_|φ_ _[′]_ _l_ [(0)] _[|][ > e]_ [max(] _[σ][m][,τ]_ [(] **[b]** [;] **[e]** [))] _[on][ φ][l]_ _[in equation]_ [(][6.0.7][)] _[ can be relaxed to][ |][φ][′]_ _l_ [(0)] _[|][ > e][τ]_ [(] **[b]** [;] **[e]** [)] _[.]_

Here, in _g_ _[∗]_, we use the notation from (2.4.1) of the _increasing_ _rearrangement_
_function_ of _g_ . This is why we will often refer to quantities like - 1 [2] _[t][ ·][ g][∗]_ [(] _[t]_ [)] _[ dt]_ [=]




_[′]_ _l_ [(0)] _[|][ > e]_ [max(] _[σ][m][,τ]_ [(] **[b]** [;] **[e]** [))] _[on][ φ][l]_ _[in equation]_ [(][6.0.7][)] _[ can be relaxed to][ |][φ][′]_ _l_




_[′]_ _l_ [(0)] _[|][ > e][τ]_ [(] **[b]** [;] **[e]** [)] _[.]_



_function_ of _g_ . This is why we will often refer to quantities like �01 [2] _[t][ ·][ g][∗]_ [(] _[t]_ [)] _[ dt]_ [=]

��




[0 _,_ 1] [2][ max (] _[|][g]_ [(] _[s]_ [)] _[|][,][ |][g]_ [(] _[t]_ [)] _[|]_ [)] _[ds dt]_ [as] [to] _[rearrangement]_ _[integrals]_ [.]



**Remark** **6.0.11** (Musical Notation) **.** In the notation of Theorem 2.5.1, we have
_τ_ ( **b** ) = _τ_ _[♭]_ ( **b** ) = _τ_ ( **b** ; **0** ). Our reason for the musical notation is to think of _τ_ =
_τ_ _[♭]_ ( **b** ) as the main reduction (flattening) of cruder values such as the value _τ_ = _σm_
from [CDT24] when we remove the powers _n_ **[e]** from (7.0.1), and of _τ_ _[♯]_ ( **e** ) as the extra
term from adding those integrations to the original list of functions. _△_


**Remark** **6.0.12.** In Theorem 6.0.2 (and all the other similar theorems that we
prove), we may formally relax the denominator type (6.0.9) to allow for the looser
form:

_n_ _[e][i]_ [1 _, . . ., bi,_ 1 _· n_ + _ci,_ 1] _· · ·_ [1 _, . . ., bi,r · n_ + _ci,r_ ] _,_ (6.0.13)
for any fixed set of integers _ci,j_ . This follows upon applying the original statement
of our theorem where all the nonzero _bi,j_ are changed to _bi,j_ + _ε_, for some sufficiently
small positive number _ε_ _>_ 0. This subsumes the denominator type (6.0.13) for all
but finitely many _n_, and any finite initial string of coefficients can be made to have


68 F. CALEGARI, V. DIMITROV, AND Y. TANG


any given denominator type by scaling. Then one takes the limit _ε_ _→_ 0, after
noting that the bounds always depend continuously on the _bi,j_ . _△_


As the special case _l_ = 0 of a single analytic map _φ_, we record the extension of
the bound (2.5.5):


**Corollary** **6.0.14.** _Assume the same conditions and notation as in Theorem 6.0.2,_
_but_ _consider_ _more_ _simply_ _a_ _single_ _holomorphic_ _mapping_ _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _satis-_
_fying_ _|φ_ _[′]_ (0) _| > e_ _[τ]_ [(] **[b]** [;] **[e]** [)] _and_ _such_ _that_ _the_ _pullbacks_ _φ_ _[∗]_ _fi_ _are_ _meromorphic_ _functions_
_on_ _the_ _open_ _unit_ _disc,_ _that_ _is,_ _φ_ _[∗]_ _fi_ _∈M_ ( **D** ) _._ _If_ _either_ _|φ_ _[′]_ (0) _|_ _>_ _e_ _[σ][m]_ _,_ _or_ _if_ _all_
_functions_ _fi_ _are_ _holonomic,_ _then_




- 1



_._
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



_m ≤_



��

**T** [2] [log (max(] _[|][φ]_ [(] _[z]_ [)] _[|][, φ]_ [(] _[w]_ [)] _[|]_ [)] _[µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] =

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



2 _t ·_ (log _|φ_ ( _e_ [2] _[πit]_ ) _|_ ) _[∗]_ _dt_
0



(6.0.15)


**Remark** **6.0.16.** The _a_ _priori_ holonomicity cannot be dropped if we only assume
_|φ_ _[′]_ (0) _|_ _>_ _e_ _[τ]_ [(] **[b]** [;] **[e]** [)] . More precisely, for any given datum ( **b** ; _φ_ ) in the statement of
Corollary 6.0.14 (the case of a single map _φ_ in Theorem 6.0.2), _except_ now with
assuming the opposite inequality _|φ_ _[′]_ (0) _|_ _≤_ _e_ _[σ][m]_, a simple inductive construction
demonstrates the following. If there is at least one _m_ -tuple of **Q** ( _x_ )-linearly independent formal functions _{fi}_ obeying the arithmetic and analytic conditions of
the datum ( **b** ; _φ_ ), then there are continuum-many such _m_ -tuples; this in particular
implies non-holonomic such functions.

To see the claim, upon keeping fixed _f_ 1 _, . . ., fm−_ 1, it suffices to show that _fm_ _∈_
**Q** with� _x_ - _e_ has _m_ = 0, under which the pulled back power seriescontinuum-many valid coefficient options _am,•cn∈z_ _[n]_ **Z** :=in _f_ the _m_ ( _φ_ form( _z_ )) _∈_ (6.0.9 **C** _z_ )

[�]
has sub-exponentially small coefficients _|cn|_ = exp( _o_ ( _n_ )). (Compare with [BC22� �,
§ 6.4.2], [P´ol1923, § 6], or [Rob68, § 5].) We show that each successive coefficient _am,n_ _∈_ **Z** has at least two valid options after all the preceding coefficients _am,_ 0,
_. . ._, _am,n−_ 1 have already been selected. This follows upon recursively expressing
_cn_ = _µnam,n −_ _Pn_ ( _am,_ 0 _, . . ., am,n−_ 1) with coefficient



_h_
_µn_ := _φ_ _[′]_ (0) _[n]_ [�] �[1 _, . . ., bm,i · n_ ]



_i_ =1

of sub-exponential growth by the prime number theorem, and _Pn_ _∈_ **C** [ _x_ 0 _, . . ., xn−_ 1]
polynomials that depend on the map _φ_ . This gives the two distinct valid options
_am,n_ _∈{⌊Pn_ ( _**a**_ _m,<n_ ) _/µn⌋, ⌊Pn_ ( _**a**_ _m,<n_ ) _/µn⌋_ + 1 _}_, and altogether a construction of
a set of _fm_ _∈_ **Q** - _x_ - with cardinality 2 [#] **[N]** = # **R** . _△_

An essential technical feature in this section, and ultimately in the proofs of both
Theorems A and C, is the term _τ_ _[♯]_ accommodating added integrals to the principal
denominators shape of Theorem 2.5.1. We describe this feature on a few examples.


**Basic** **Remark** **6.0.17.** To revisit the simplest example from Basic Remark 2.6.3,
let us compute the quantity _τ_ ( **b** ; **e** ) with

**b** = (0 _,_ 0) [t] _,_ **e** = (0 _,_ 1) _._


Clearly _τ_ _[♭]_ ( **b** ) = 0, and we easily compute that




= [3]

4 _[,]_



_τ_ _[♯]_ ( **e** ) = [1]

2 _ξ_ [min] _∈_ [0 _,_ 2]




- 3 + ( _ξ −_ 1)2


2


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 69


attained at the midpoint _ξ_ = 1. Hence we find the same value _τ_ ( **b** _,_ **e** ) = _τ_ _[♭]_ ( **b** ) +
_τ_ _[♯]_ ( **e** ) = 3 _/_ 4 as when we use the cruder scheme


**b** = (0 _,_ 1) [t] _,_ **e** = (0 _,_ 0) _,_ _τ_ _[♭]_ ( **b** ) = 3 _/_ 4 _,_ _τ_ _[♯]_ ( **e** ) = 0 _,_


and no improvement is made over § 2.5 in this example.

In a moment, we will revisit and refine the Diophantine approximation framework of [CDT21, § 2.1]. In that framework on our running example, we have auxiliary functions (replicated to many variables) of the form _P_ ( _x_ ) + _Q_ ( _x_ ) log(1 _−_ _x_ ),
where _P, Q_ _∈_ **Z** [ _x_ ] are polynomials of degrees less than _D_ . By the discussion
in § 3.3.7, the lowest order monomial _βx_ _[n]_ of any such function is necessarily in degree _n ≤_ 2 _D −_ 1, where the equality is attained uniquely by the Hermite–Pad´e approximants which are essentially given by Legendre polynomials. Our proof scheme
combines an analytic upper bound on the coefficient _β_ _∈_ **Q** _[×]_ with the arithmetic
lower bound _|β|_ _≥_ 1 _/_ den( _β_ ) by the reciprocal of the denominator of the nonzero
rational number _β_ . We can directly see why in this case the finer denominators
of log(1 _−_ _x_ ) = _−_ [�] _[∞]_ _k_ =1 _[x][k][/k]_ [do] [not] [give] [any] [extra] [help] [in] [the] [arithmetic] [lower]

bound _|β|_ _≥_ 1 _/_ den( _β_ ). The denominator of the _x_ _[n]_ coefficient _β_ _∈_ **Q** is estimated
by the lowest common multiple of all integers from the interval [ _n−D, n_ ] _⊃_ [ _n/_ 2 _, n_ ].
As [ _n/_ 2 _, . . ., n_ ] = [1 _, . . ., n_ ] (for every integer _k_ _∈_ [1 _, n_ ] has a unique 2-power multiple fitting into ( _n/_ 2 _, n_ ]), this in the situation is equal to the lowest common
multiple [1 _, . . ., n_ ] of the full initial string of integers: the estimate that we get
from using [1 _, . . ., k_ ] instead of _k_ as the coefficients denominators in the function
_f_ ( _x_ ) = log(1 _−_ _x_ ). We also see that the finer denominators are expected to make
a difference once we have at least _m_ _≥_ 3 functions, as already [2 _n/_ 3 _, . . ., n_ ] is
substantially smaller than [1 _, . . ., n_ ]. (See also Basic Remark 5.0.2.) _△_


**Remark** **6.0.18.** Using a refined pair **b** _∈_ _Mm×r_ ( **N** ) with an **e** _∈_ **N** _[m]_ instead
of a crude concatenation with **e** ⇝ **0** may not always give an improvement in the
estimate of Theorem 6.0.2. Consider the case _m_ = 3 with the situation with the
proof of Theorem 2.7.2, but with the finer types


**b** = (0 _,_ 0 _,_ 1) [t] _,_ **e** = (0 _,_ 1 _,_ 0) _,_


giving a template of three functions with denominator types




_[n]_ _x_ _[n]_

_n_ _[,]_ [1



_x_ _[n]_
_x_ _[n]_ _,_



(6.0.19)

[1 _, . . ., n_ ] _[.]_



This choice for the array ( **b** ; **e** ) has _τ_ _[♭]_ ( **b** ) = _τ_ _[♯]_ ( **e** ) = 5 _/_ 9, with the latter reaching
the minimum over the whole interval _ξ_ _∈_ [3 _/_ 2 _,_ 2]. But the type (6.0.19) is also
covered by the cruder choice


**b** 0 := (0 _,_ 1 _,_ 1) [t] _,_ **e** 0 = (0 _,_ 0 _,_ 0) _,_


that we made for the proof of Theorem 2.7.2, and this basic choice gives in this case
the better value _τ_ ( **b** 0; **e** 0) = _τ_ ( **b** 0) = 8 _/_ 9 than _τ_ ( **b** ; **e** ) = 10 _/_ 9. The reason for this is
in how the denominators in the leading order coefficients of the auxiliary functions
end up getting estimated in the proof of Theorem 6.0.2; the rate _τ_ _[♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** )
serves as an upper bound, and that upper bound estimation turns out to be strict
and lossful in the example at hand. We do not know whether or not the upper
bound is an equality in the _m_ = 14 case that we ultimately devise for the proof
of Theorem A, but we expect it to be a fairly sharp denominator estimate, and
possibly an equality. _△_


70 F. CALEGARI, V. DIMITROV, AND Y. TANG


**Example 6.0.20.** We give one final example, which we will use in § 6.8 to complete
the proof of Theorem 2.8.4. For the case



0 0
0 2
0 2
1 2






 **e** = (0 _,_ 0 _,_ 1 _,_ 0)
 _[,]_



**b** =












relevant to a set of four functions with denominator types



_x_ _[n]_
_x_ _[n]_ _,_



_x_ _[n]_ _x_ _[n]_

_n_ [1 _, . . .,_ 2 _n_ ] _[,]_ [1 _, . . ., n_ ][1



_x_ _[n]_ _x_ _[n]_

[1 _, . . .,_ 2 _n_ ] _[,]_ _n_ [1



(6.0.21)

[1 _, . . ., n_ ][1 _, . . .,_ 2 _n_ ] _[,]_



we have



_τ_ _[♭]_ ( **b** ) = [37]




[37] _τ_ _[♯]_ ( **e** ) = [7]

16 _[,]_




[7] _τ_ ( **b** ; **e** ) = [21]

16 _[,]_ 8



8 [= 2] _[.]_ [625] _[,]_



with the 7 _/_ 16 value being attained on the identical interval minimizer _ξ_ _∈_ [2 _,_ 3].

But even the intermediate crude choice



0 0
0 2
1 2
1 2






 **e** 0 = (0 _,_ 0 _,_ 0 _,_ 0) _,_
 _[,]_



**b** 0 =












that minimally covers the types (6.0.21) within the framework of Theorem 2.5.1
highlighted for the introduction, already gives

_τ_ ( **b** 0; **e** 0) = _τ_ ( **b** 0) = [1] [21]

16 [(1] _[ ·]_ [ 0 + 3] _[ ·]_ [ 2 + 5] _[ ·]_ [ 3 + 7] _[ ·]_ [ 3) =] 8 [= 2] _[.]_ [625] _[.]_

In this case the value is the same, similarly to the situation in Basic Remark 6.0.17.

_△_


In contrast to the examples above, exploiting a refined pair ( **b** ; **e** ) does often
lead to strictly better results than are possible by capping up to some cruder **e** = **0**
scheme. This is in particular true for the proof Theorem A laid out in § 13. There
we have a local system of rank _m_ = 14 with added integrals, meaning _ei_ = 1
for six of the indices, and _ei_ = 0 for the remaining eight indices. Such a vector
has _τ_ [#] ( **e** ) = 27 _/_ 80 after a simple computation (13.0.5). Overall the fine _τ_ ( **b** ; **e** ) used
computes to 191 _/_ 49 + 27 _/_ 80 = 16603 _/_ 3920 = 4 _._ 235459 _. . ._ . But with **e** = **0** types
in this example we do not get a better estimate than the rather poor 865 _/_ 196 =
4 _._ 413265 _. . ._ of Remark 13.0.7.


6.1. **Horizontal** **integration.** Our proof scheme follows precisely the _d_ _→∞_
asymptotic method that we originally devised for our first solution [CDT21, route
§ 2.5] of the unbounded denominators conjecture. This was the idea that we dubbed
a _cross-variables_ _integration_, where the given single-variable functions _fi_ ( _x_ ) were
replicated in _d_ _→∞_ splitting variables to form, using the Dirichlet box principle,
a nonzero auxiliary function



_F_ ( _x_ 1 _, . . ., xd_ ) :=




 

**i** _∈{_ 1 _,...,m}_ _[d]_

**k** _∈_ [0 _,D_ ] _[d]_ _∩_ **Z** _[d]_



_c_ **i** _,_ **k** _x_ _[k]_ 1 [1] _[· · ·][ x]_ _d_ _[k][d]_ _[f][i]_ [1][(] _[x]_ [1][)] _[ · · ·][ f][i]_ _d_ [(] _[x][d]_ [)] _[ ∈]_ **[Q]** [�] _[x]_ [1] _[, . . ., x][d]_ [�][∖] _[{]_ [0] _[}][,]_



(6.1.1)
with integer coefficients _c_ **i** _,_ **k** _∈_ **Z** of sub-exponential asymptotic size


_|c_ **i** _,_ **k** _|_ = exp ( _od→∞_ ( _dD_ )) _,_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 71



but yet with _F_ ( _x_ 1 _, . . ., xd_ ) vanishing to almost the highest conceivable order _α_
at **x** = **0** . Curiously enough, in this scheme the Nevanlinna characteristic growth
term - [log][+] _[ |][φ][|][ µ]_ [Haar] [arose] [not] [as] [a] [circle] [integral] _[per]_ _[se]_ [(although] [the] [latter] [is]



term - **T** [log][+] _[ |][φ][|][ µ]_ [Haar] [arose] [not] [as] [a] [circle] [integral] _[per]_ _[se]_ [(although] [the] [latter] [is]

also possible, by either [CDT21, § 2.3 or § 2.4], or by our discussion based [BC22]
and [CDT24] in § 7 below); but rather - by the standard Large Deviations bound
mandating [20] that the low discrepancy set _D_ ( **z** ) _<_ _ϵ_ on the high-dimensional torus
**T** _[d]_ has measure at least 1 _−_ _Ce_ _[−][cϵ]_ [4] _[d]_ once _d_ _≥_ _d_ 0( _ϵ_ ) - from the preponderant
growth rate of the pulled-back monomials _φ_ ( _z_ 1) _[k]_ [1] _· · · φ_ ( _zd_ ) _[k][d]_ . This is why we would
describe such an approach as doing an integration in a cross-variables way, or “horizontally” if one pictures the dimension _versus_ degree _versus_ **T** (the complex analysis
in any one fixed variable) aspects in the Diophantine approximation construction.

One of the main findings of the present paper is a certain combination of § 3
and § 4 which allows to actually improve the meaning here of the “highest conceivable vanishing order” _α_ in (6.1.1). In the more rudimentary treatment in [CDT21,
§ 2], we had only _α_ = _mdD/e−od→∞_ ( _dD_ ) in the parameter count for the number of
linear equations to be solved in the unknown variables _c_ **i** _,_ **k** ; this owes to the _e_ _[d]_ : 1
asymptotic volumes ratio for a standard high-dimensional simplex to its largest
embedded subcube. We now explain how Corollary 3.1.11, on the commutativity
with Cartesian products of the formation of the vanishing filtration jumps sets, and
the measure concentration material § 4 work together to improve this vanishing
order to _α_ = _mdD/_ 2 _−_ _od→∞_ ( _dD_ ). For simplicity, since we will anyway need this
later on for the general form of Theorem 6.0.2, we assume the strongest form of the
Cartesian power structure (based on the holonomicity of the _fi_ ): Lemma 3.2.14,
stemming from the Chudnovsky–Osgood theorem coupled to Corollary 3.1.11.







6.1.2. _The_ _Thue–Shidlovsky_ _idea._ This Lemma 3.2.14 ensures that the nonzero
power series (6.1.1) has to posses a nonzero monomial _β_ **x** **[n]** = _β x_ _[n]_ [1] _[· · ·][ x][n][d]_ with



power series (6.1.1) has to posses a nonzero monomial _β_ **x** **[n]** = _β x_ _[n]_ 1 [1] _[· · ·][ x]_ _d_ _[n][d]_ with

**n** = ( _n_ 1 _, . . ., nd_ ) _∈_ [0 _,_ ( _m_ + _δ_ ) _D_ ] _[d]_, for any _δ_ _>_ 0 and _d_, once _D_ _≫δ,d_ 1. Therefore, in the linear system to solve for the total vanishing order in the Thue–Siegel
lemma, we need not be concerned with the broad simplex region _|_ **n** _|_ _<_ _α_, but
instead we can simply vanish the coefficients of **x** **[n]** for all **n** ranging over the hypercube [0 _,_ ( _m −_ _δ_ ) _D_ ] _[d]_ (clearly, this is the hypercube of the maximal conceivable
size in the parameter count), as well as for all **n** outside of the low discrepancy
part of the slightly bigger hypercube [0 _,_ ( _m_ + _δ_ ) _D_ ] _[d]_ (allowing us to also use the
measure concentration for the component set of the vector **n** ). It is essential here
for the application of Theorem 4.2.1 to take _δ_ _>_ 0 sufficiently small in terms of
the discrepancy parameter _ϵ_ ; then the parameter count goes through. (This step is
contained in Lemma 6.2.6.) The upshot is that in this construction, as _ϵ →_ 0 (eventually: after _D_ _→∞, d →∞, δ_ _→_ 0), all the lowest order monomials _β · x_ _[n]_ [1] _[· · ·][ x][n][d]_



tually: after _D_ _→∞, d →∞, δ_ _→_ 0), all the lowest order monomials _β · x_ _[n]_ 1 [1] _[· · ·][ x]_ _d_ _[n][d]_

in _F_ ( _x_ 1 _, . . ., xd_ ) have their exponent vectors ( _n_ 1 _, . . ., nd_ ) asymptotically close to
some ordering of the set _{jmD/d_ : 0 _≤_ _j_ _<_ _d}_ . In particular, the total vanishing
order is indeed close to _mdD/_ 2.

It is this improvement over the _mdD/e_ of [CDT21, Lemma 2.1.2] that recovers the _e_ ⇝ 2 coefficient refinement under the elementary asymptotic framework
of [CDT21, § 2]. At this point, the Thue–Shidlovsky argument further supplies


20This is just a restatement of Theorem 4.2.1 which we treated in detail in § 4. Indeed, the
exponential function establishes an isomorphism of the measure spaces ([0 _,_ 1] _[d]_ _, µ_ Lebesgue) and
( **T** _[d]_ _, µ_ Haar), under which the box discrepancy functions correspond.


72 F. CALEGARI, V. DIMITROV, AND Y. TANG


two similar, and equally crucial, improvements on both the top and bottom of the
fraction (2.2.3).

We next introduce these two improvements in turn, showcasing to the case of
Corollary 6.0.14 for simplicity, following which we start on the proof of the general
Theorem 6.0.2.



6.1.3. _The_ _archimedean_ _sharpening._ Firstly, this asymptotic scheme allows by elementary methods to improve the - [log][+] _[ |][φ][|][ µ]_ [Haar] [integral] [to] [the] [strictly] [smaller]



mentary methods to improve the - **T** [log][+] _[ |][φ][|][ µ]_ [Haar] [integral] [to] [the] [strictly] [smaller]

quantity - 1 _[t][ ·]_ [ (log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [.] [We] [have] [remarked] [already] [in] [[][CDT21][,] [§] [2.3.3]]







quantity �01 _[t][ ·]_ [ (log] _[ |][φ]_ [(] _[e]_ [2] _[πit]_ [)] _[|]_ [)] _[∗]_ _[dt]_ [.] [We] [have] [remarked] [already] [in] [[][CDT21][,] [§] [2.3.3]]

that some improvement in the holonomy bound can be made by exploiting that, by
Theorem 4.2.1 again, the monomials exponents **k** in (6.1.1) can be constricted to
the low discrepancy part of the hypercube [0 _, D_ ] _[d]_ . In concrete heuristic terms, this
means that as _d →∞_, the exponents vectors ( _k_ 1 _, . . ., kd_ ) in (6.1.1) can be considered as being close to some ordering of the set _{jD/d_ : 0 _≤_ _j_ _<_ _d}_ . In this way,
upon noting that the largest value of �� _φ_ ( _z_ 1) _k_ 1 _· · · φ_ ( _zd_ ) _kd_ �� over all these orderings



upon noting that the largest value of �� _φ_ ( _z_ 1) _k_ 1 _· · · φ_ ( _zd_ ) _kd_ �� over all these orderings

occurs when ( _k_ 1 _, . . ., kd_ ) is arranged in the same way as ( _|φ_ ( _z_ 1) _|, . . ., |φ_ ( _zd_ ) _|_ ), we
find the rearrangement integral




- 1



_t_ (log _|φ|_ ) _[∗]_ ( _t_ ) _dt_ = [1]
0 2



2



��

_[µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] (6.1.4)
**T** [2][ log (max(] _[|][φ]_ [(] _[z]_ [)] _[|][,][ |][φ]_ [(] _[w]_ [)] _[|]_ [))]



precisely in the refined preponderant growth rate based on the uniform distribution
of not only the torus points **z** _∈_ **T** _[d]_, but also of the monomials exponent vector **k** .
An illustration of the saving thus made is in the explicit example of Figure 8.1.15.


6.1.5. _The_ _arithmetic_ _sharpening._ To the uniform distribution of the leading order
jet exponents **n** of _F_ ( _x_ 1 _, . . ., xd_ ), we can add yet another elementary application of
the Law of Large Numbers: without changing (broadly speaking) the asymptotic
size of the parameter count, we can insist that the _m_ function species occur with
equal frequency 1 _/m_ in all the split-variable products _fi_ 1( _x_ 1) _· · · fid_ ( _xd_ ) in the make
up of (6.1.1). In other words, we can assume that _d_ _≡_ 0 mod _m_ and that the
summation multi-index **i** in (6.1.1) is constricted to have each index _i_ 0 _∈{_ 1 _, . . ., m}_
arise _d/m_ times as a component of **i** . This permits us to integrate over the _m_
different denominator types of our _m_ function species, under our condition on the
denominators cap array **b**, and we find precisely (2.5.6) as the counterpart of (2.4.2).


6.2. **The** **auxiliary** **construction.** We start here the proof of Theorem 6.0.2.
In the case that all _fi_ are _a_ _priori_ holonomic functions, we have the following
improvement on [CDT21, Lemma 2.1.2].

For _d ∈_ **N** _>_ 0 and _ϵ ∈_ (0 _,_ 1], we denote by



_Pϵ_ _[d]_ [:=]




- **t** _∈_ [0 _,_ 1] _[d]_ : _D_ ( **t** ) _< ϵ_ - _⊂_ [0 _,_ 1] _[d]_ (6.2.1)



the _ϵ_ -discrepancy part of the _d_ -dimensional hypercube, with _D_ : [0 _,_ 1] _[d]_ _→_ [0 _,_ 1]
being the normalized discrepancy function of Definition 4.1.1. The image of this
set under the analytic isomorphism exp : [0 _,_ 1) _[d]_ _→_ **T** _[d]_ _,_ **t** _�→_ _e_ [2] _[πi]_ **[t]** will be denoted
by _Tϵ_ _[d]_ _[⊂]_ **[T]** _[d]_ [.] [In] [these] [notations,] [a] [cruder] [form] [of] [Theorem] [4.2.1] [can] [be] [restated] [as]

the double limits



_ε_

_d_ [lim] _→∞_ _[µ]_ [Lebesgue][(] _[P][ d]_



_ε_

_d_ [lim] _→∞_ _[µ]_ [Haar][(] _[T][ d]_



lim
_ε→_ 0 _d_ [lim] _→∞_




_[ d]_ _ε_ [) = 1] _[,]_ lim

_ε→_ 0 _d_ [lim] _→∞_




_[ d]_ _ε_ [) = 1] _[.]_ (6.2.2)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 73


In the following, we fix an _m ∈_ **N** _>_ 0 and restrict the asymptotic parameter _d ∈_ **N** _>_ 0
to the integers _≡_ 0 mod _m_ . For the plan outlined in § 6.1.5, we restrict the multiindex **i** in (6.1.1) to the equidistributed set


_Vm_ _[d]_ [:=] _[ {]_ **[i]** [:] _[∀][i][ ∈{]_ [1] _[, . . ., m][}][,]_ [#] _[{][h][ ∈{]_ [1] _[, . . ., d][}]_ [:] _[i][h]_ [=] _[ i][}]_ [ =] _[ d/m][} ⊂{]_ [1] _[, . . ., m][}][d][.]_

(6.2.3)
This set still has the asymptotically full size _m_ _[d][−][o]_ [(] _[d]_ [)] :


**Lemma** **6.2.4.** _Under_ _our_ _standing_ _assumption_ _d ≡_ 0 mod _m,_ _we_ _have_




- 
_> m_ _[d]_ [��] _[d]_ [ +] _[ m][ −]_ [1] _._ (6.2.5)

_m −_ 1



# _Vm_ _[d]_ [=]



# _V_ _[d]_




- _d_
_d_ _[d]_
_m_ _[, . . .,]_ _m_




- _d_
_d_ _[d]_
_m_ _[, . . .,]_ _m_



_Proof._ The _m_ -fold expansion


_m_ _[d]_ = (1 + _. . ._ + 1) _[d]_ =






**j** _∈_ **N** _[m]_

_|_ **j** _|_ = _m_




- _d_ _j_ 1 _, . . ., jm_



has - _d_ + _mm−−_ 1 1� terms, the maximal of which is the central multinomial coefficient with

_j_ 1 = _· · ·_ = _jm_ = _d/m_ . 


has




- _d_ + _m−_ 1
_m−_ 1



Our Thue–Siegel construction (step (ii) of the general outline from § 2.12) is the
following.

_Assume_ **Lemma** _that_ **6.2.6.** _eachSupposefi_ ( _x_ ) _haswedenominatorshave_ _m_ holonomic _of_ _the_ _crudepower_ _typeseries_ _f_ 1 _, . . ., fm_ _∈_ **Q** - _x_ - _._



_fi_ ( _x_ ) =



_∞_



_n_ =0



_ai,n_



_x_ _[n]_

_for_ _some_ _A ∈_ **N** _>_ 0 _,_ _B, σ_ _∈_ **N** (6.2.7)
_A_ _[n]_ [+1] [1 _, . . ., Bn_ ] _[σ]_ _[,]_



_and_ _converges_ _on_ _a_ _complex_ _disc_ _|x| < ρ,_ _for_ _some_ _ρ ∈_ (0 _,_ 1) _._

_There_ _exists_ _a_ _function_


_d_ 0 : **N** [3] _×_ (0 _,_ 1) _×_ (0 _,_ 1) _→_ **N**


_such_ _that_ _the_ _following_ _holds._

_For each ϵ ∈_ (0 _,_ 1) _, there is a δ_ = _δ_ ( _ϵ_ ) _∈_ (0 _, ϵ_ ) _, such that for all d ≥_ _d_ 0( _A, B, σ, ρ_ ; _ϵ_ )
_with d ≡_ 0 mod _m,_ _there exists asymptotically for D_ _→∞_ _a nonzero d-variate for-_
_mal_ _function_ _F_ ( **x** ) _of_ _the_ (6.1.1) _form_



_c_ **i** _,_ **k x** **[k]**



_d_



_s_ =1



_fis_ ( _xs_ ) _∈_ **Q** - **x** - ∖ _{_ 0 _},_ (6.2.8)



_F_ ( **x** ) =







**i** _∈V_ _[d]_



_m_
**k** _/D∈P_ _[d]_



_ϵ_ _[d][∩]_ **[Z]** _[d]_



_with_ _c_ **i** _,_ **k** _∈_ **Z** _integers,_ _all_ _bounded_ _in_ _absolute_ _value_ _by_ _|c_ **i** _,_ **k** _| < e_ _[ϵdD]_ _,_ _and_ _such_ _that_
_the_ _power_ _series_ _expansion_ _F_ ( **x** ) = _b_ **nx** **[n]** _of_ (6.2.8) _obeys_ _the_ _following_ _main_

[�]
_requirement:_



(6.2.9)
_ϵ_ _[d][.]_



( _⋆_ )



_All_ _the_ _minimal_ _order_ _monomials_ _β_ **n x** **[n]** _in_ (6.2.8)



_have_ _an_ _exponent_ _vector_ **n** _satisfying_ **n** _/_ (( _m_ + _δ_ ) _D_ ) _∈_ _P_ _[d]_



Note that ( _⋆_ ) implies in particular that _β_ **n** = 0 for at least one such **n** in the set
(( _m_ + _δ_ ) _D_ ) _Pϵ_ _[d]_ _[∩]_ **[Z]** _[d]_ [.]


74 F. CALEGARI, V. DIMITROV, AND Y. TANG


Before we proceed with the proof, we collect some consequences of our condition ( _⋆_ ). In the following, we will consider _ϵ ∈_ (0 _,_ 1 _/_ 4] which in the end will be let
to approach zero. Throughout this § 6, we will write


_α_ := _mdD/_ 2 _._ (6.2.10)


This notation reflects a related use of _α_ as a vanishing parameter in [CDT21, § 2], see
for example [CDT21, Lemma 2.1.2(1)]. In that previous paper, we (asymptotically)
took _α_ to be (of order) _mdD/e ∼_ _m_ ( _d_ !) [1] _[/d]_ _D_, which here we improve to _mdD/_ 2.


**Corollary** **6.2.11.** _In_ _Lemma_ _6.2.6,_ _we_ _have_


ord **x** = **0** _F_ ( **x** ) _∈_ [(1 _−_ 2 _ϵ_ ) _α,_ (1 + 2 _ϵ_ ) [2] _α_ ] _._ (6.2.12)

_Every_ _multi-index_ **k** = ( _k_ 1 _, . . ., kd_ ) _in_ (6.2.8) _has_ max _[d]_ _j_ =1 _[k][j]_ _[≤]_ _md_ 2 _α_ _[and]_ _[admits]_ _[a]_

_permutation_ _ψ_ = _ψ_ **k** _of_ _{_ 1 _, . . ., d}_ _such_ _that_ _kψ_ (1) _≤· · · ≤_ _kψ_ ( _d_ ) _and_

_md_ 2 _αj_ [2] _[−]_ [2] _[ϵα/]_ [(] _[md]_ [)] _[ ≤]_ _[k][ψ]_ [(] _[j]_ [)] _[≤]_ [(1+] _[ϵ]_ [)] _md_ [2] _[αj]_ [2] [+4] _[ϵα/]_ [(] _[md]_ [)] _[,]_ _∀j_ _∈{_ 1 _, . . ., d}._ (6.2.13)

_Further,_ _every_ _exponent_ **n** = ( _n_ 1 _, . . ., nd_ ) _of_ _minimal_ _total_ _order_


_n_ := _|_ **n** _|_ = ord **x** = **0** _F_ ( **x** )


_in_ _the_ _Taylor_ _series_ _of_ _F_ ( **x** ) _∈_ **Q** **x** _has_ _a_ _permutation_ _π_ _of_ _{_ 1 _, . . ., d}_ _such_ _that_
_nπ_ (1) _≤· · · ≤_ _nπ_ ( _d_ ) _and_ - 
2 _αj/d_ [2] _−_ 2 _ϵα/d ≤_ _nπ_ ( _j_ ) _≤_ (1 + _ϵ_ )2 _αj/d_ [2] + 4 _ϵα/d,_ _∀j_ _∈{_ 1 _, . . ., d},_ (6.2.14)


_and_ _for_ _all_ _u, v_ _∈_ [0 _,_ 1] _with_ _u ≤_ _v_ _it_ _satisfies_



(1 _−_ 2 _ϵ_ )( _v_ [2] _−_ _u_ [2] ) _α ≤_




 - _nπ_ ( _j_ ) _≤_ (1 + 2 _ϵ_ ) [2] ( _v_ [2] _−_ _u_ [2] ) _α._ (6.2.15)


_ud≤j<vd_



_Proof._ The partial degrees bound (6.2.13) is tautologically a rewriting of our definition (6.2.10), but it is used to organize the analysis around the leading asymptotic
parameter _α_ . The estimate (6.2.12) follows from (6.2.9) upon noting that the expected value **E** [ _t ∈_ [0 _,_ 1]] = �01 _[t dt]_ [ = 1] _[/]_ [2,] [which] [by] [the] [Koksma–Hlawka] [inequality]

or an elementary bit of computation shows the implication



**t** _∈_ _Pϵ_ _[d]_ = _⇒_



_d_

- _tj_ _∈_ [ _d/_ 2 _−_ _ϵd, d/_ 2 + _ϵd_ ] _._ (6.2.16)


_j_ =1



In detail, the upper bound in (6.2.12) is by the chain of trivial estimates _|_ **n** _| ≤_ ( _m_ +
_δ_ ) _D_ ( _d/_ 2+ _ϵd_ ) _≤_ (1+ _ϵ_ ) _mD_ ( _d/_ 2+ _ϵd_ ) _<_ (1+2 _ϵ_ ) _mD_ ( _d/_ 2+ _ϵd_ ) = (1+2 _ϵ_ )(2 _α/d_ )( _d/_ 2+
_ϵd_ ) = (1 + 2 _ϵ_ ) [2] _α_ implied by (6.2.16) for all the nonzero monomials _β_ **nx** **[n]** (which
form a nonempty set!) in ( _⋆_ ). The lower bound is similar with using _|_ **n** _|_ _≥_ ( _m_ +
_δ_ ) _D_ ( _d/_ 2 _−_ _ϵd_ ) _>_ _mD_ ( _d/_ 2 _−_ _ϵd_ ) = (2 _α/d_ )( _d/_ 2 _−_ _ϵd_ ) = (1 _−_ 2 _ϵ_ ) _α_ from (6.2.16) for
all nonzero monomials _β_ **nx** **[n]** in ( _⋆_ ), and the proof of (6.2.15) is the same.

For an arbitrary **n** from the leading order _|_ **n** _|_ = ord **x** = **0** _F_ ( **x** ) jet ( _⋆_ ), take a
permutation _π_ with _nπ_ (1) _≤_ _nπ_ (2) _≤· · ·_ _≤_ _nπ_ ( _d_ ). For the lower bound in (6.2.14),
remark that the interval [0 _, nπ_ ( _j_ )] contains at least the _j_ elements _nπ_ (1) _, . . ., nπ_ ( _j_ )
of the component set _{nj}_ . As **n** _∈_ (( _m_ + _δ_ ) _D_ ) _Pϵ_ _[d]_ [,] [the] [definition] [of] [discrepancy]

mandates that the interval [0 _, nπ_ ( _j_ )] = (( _m_ + _δ_ ) _D_ ) _·_ �0 _, nπ_ ( _j_ ) _/_ (( _m_ + _δ_ ) _D_ )� contains

at most

_nπ_ ( _j_ ) _d/_ (( _m_ + _δ_ ) _D_ ) + _ϵd < nπ_ ( _j_ ) _d/_ ( _mD_ ) + _ϵd_ = _nπ_ ( _j_ ) _d_ [2] _/_ (2 _α_ ) + _ϵd_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 75


of the components of **n** . Hence

_j_ _≤_ _nπ_ ( _j_ ) _d_ [2] _/_ (2 _α_ ) + _ϵd,_


giving the claimed lower bound on _nπ_ ( _j_ ).

For the upper bound in (6.2.14), the interval




- _nπ_ ( _j_ ) _,_ (( _m_ + _δ_ ) _D_ )� = (( _m_ + _δ_ ) _D_ ) _·_




- _nπ_ ( _j_ ) _/_ (( _m_ + _δ_ ) _D_ ) _,_ 1�



contains at least the _d −_ _j_ + 1 elements _nπ_ ( _j_ ) _, . . ., nπ_ ( _d_ ) of the component set _{nj}_
of our **n** _∈_ (( _m_ + _δ_ ) _D_ ) _Pϵ_ _[d]_ [.] [Thus,] [as] [before,]



_d −_ _j_ + 1 _≤_ _d ·_ �1 _−_ _nπ_ ( _j_ ) _/_ (( _m_ + _δ_ ) _D_ )� + _ϵd_



_≤_ _d −_ _nπ_ ( _j_ ) _d/_ ((1 + _ϵ_ ) _mD_ ) + _ϵd_ = _d −_ _nπ_ ( _j_ )(1 + _ϵ_ ) _[−]_ [1] _d_ [2] _/_ (2 _α_ ) + _ϵd_


completing the proof of (6.2.14). Finally, the bounds (6.2.13) follow by the same
proof. 

6.3. **The** **box** **principle** **step:** **proof** **of** **Lemma** **6.2.6.** Our proof combines the
classical Thue–Siegel lemma [BG06, Lemma 2.9.1] and Lemma 3.2.14 on the functional bad approximability combined with the product structure of the vanishing
filtration jumps, following the plan we laid out in § 6.1.2.


_Proof_ _of_ _Lemma_ _6.2.6._ The first parameter to consider is the _ϵ_ that we use to measure the discrepancy from _µ_ Lebesgue _,_ [0 _,_ 1) or _µ_ Haar; this will be the last parameter
which we let approach 0 in the proof. Then, in terms of the exponential decay rate
function _κ_ ( _ϵ_ ) := _ϵ_ [4] _/_ 300 _>_ 0 in Theorem 4.2.1, we take any _δ_ _∈_ (0 _, ϵ_ ) small enough
to have
_m −_ _δ_

[=] _[ e][−][ϵ]_ [4] _[/]_ [300] _[.]_ (6.3.1)
_m_ + _δ_ _[> e][−][κ]_ [(] _[ϵ]_ [)]

We then set up a linear system of _M_ _≤_ 2 (( _m −_ _δ_ ) _D_ ) _[d]_ linear equations in the _N_ =
( _m −_ _od→∞_ (1)) _D_ ) _[d]_ unknown coefficients _c_ **i** _,_ **k** in the function template form (6.2.8),
by requiring that in the Taylor series expansion






**n** _∈_ **N** _[d]_



_c_ **i** _,_ **k x** **[k]**



_d_

- _fis_ ( _xs_ ) =


_s_ =1



_β_ **n x** **[n]** _,_ (6.3.2)



_F_ ( **x** ) =







**i** _∈V_ _[d]_



_m_
**k** _/D∈P_ _[d]_



_ϵ_ _[d][∩]_ **[Z]** _[d]_



all coefficients _β_ **n** vanish whenever either max _[d]_ _j_




_[d]_ _j_ =1 _[n][j]_ _[≤]_ [(] _[m][−][δ]_ [)] _[D]_ [ or] **[ n]** _[∈][/]_ [(] _[m]_ [+] _[δ]_ [)] _[D][·][P][ d]_ _ϵ_



all coefficients _β_ **n** vanish whenever either max _j_ =1 _[n][j]_ _[≤]_ [(] _[m][−][δ]_ [)] _[D]_ [ or] **[ n]** _[∈][/]_ [(] _[m]_ [+] _[δ]_ [)] _[D][·][P][ d]_ _ϵ_ [.]

Once the dimension _d_ _≫ϵ,δ_ 1 is sufficiently big, Theorem 4.2.1 and Lemma 6.2.4
show that the number _N_ of free parameters _c_ **i** _,_ **k** in our linear system will exceed
the quantity

_N_ _>_ �( _m −_ _δ/_ 2) _D_      - _d_ _>_ 2�( _m −_ _δ_ ) _D_      - _d_ _≥_ _M._ (6.3.3)


In the Siegel lemma, this gives a _Dirichlet_ _exponent_



_N_ _>_



�( _m −_ _δ/_ 2) _D_




- _d_ _>_ 2�( _m −_ _δ_ ) _D_



_M_ 1
_N_ _−_ _M_ _[<]_ - _m−δ/_



= _od→∞_ (1) _._ (6.3.4)



1 - _m−δ/_ 2
2 _[·]_ _m−δ_




- _d_

_−_ 1



_m−δ_



For the height of our linear system, a simple estimate based on the prime number
theorem shows that the system can be expressed into the form **A** _·_ **y** = 0, to be
solved nontrivially for an integer vector **y** _∈_ **Z** _[N]_ of a small height, with some
_M_ _×_ _N_ integer matrix **A** _∈_ M _M_ _×N_ ( **Z** ) whose entries are bounded in absolute
value by _C_ 0( _A, B, σ, ρ_ ) _[α]_ . Here, _C_ 0( _A, B, σ, ρ_ ) is a simple computable function,
immaterial to us, in the parameters _A, B, σ, ρ_ that we assume for the form (6.2.7)


76 F. CALEGARI, V. DIMITROV, AND Y. TANG


of the functions _fi_ ( _x_ ) (archimedeanly convergent on _|x| < ρ_ ). At this point (6.3.4)
and [BG06, Lemma 2.9.1] prove that, once _d ≫ϵ,δ_ 1 and then _D_ _≫d_ 1, there exists
a nonzero formal function _F_ ( **x** ) _∈_ **Q** **x** ∖ _{_ 0 _}_ of the form (6.3.2), in which all
coefficients _c_ **i** _,_ **j** _∈_ **Z** on the left-hand side� �are rational integers smaller than _e_ _[ϵdD]_ in
absolute value, and having on the right-hand side the vanishing of all _β_ **n** = 0 with
**n** _∈/_ ( _m_ + _δ_ ) _D · Pϵ_ _[d]_ [,] [as] [well] [as] [for] [all] **[n]** _[∈][/]_ [[0] _[,]_ [ (] _[m][ −]_ _[δ]_ [)] _[D]_ []] _[d]_ [.]

The desired property ( _⋆_ ) (see Equation 6.2.9) now follows by Lemma 3.2.14,
applied with _ε_ := _δ/_ 2, after noting our assumption that _f_ 1 _, . . ., fm_ are holonomic
functions. 


The condition in Lemma 6.2.6 that all _fi_ are holonomic functions is met by
the hypotheses in Theorem 6.0.2 currently under proof. Indeed, an _a_ _priori_ holonomicity is either directly an assumption, or else the stronger positivity condition (6.0.7) is imposed. By Andr´e’s holonomicity criterion (Corollary 2.6.1, also
outlined in § 2.12, and completely proved in the self-contained § B), upon applying
to _fi_ ( _x_ ) the differential operator - _x_ _[d]_ - _ei_ to remove the extra _nei_ terms from the



to _fi_ ( _x_ ) the differential operator - _x_ _dx_ _[d]_ - _ei_ to remove the extra _nei_ terms from the

denominators of (6.0.9) (and observing that, thanks to the chain rule, the _d/dx_
derivation preserves the meromorphicity condition _φ_ _[∗]_ _l_ _[f][i]_ _[∈M]_ [(] **[D]** [)),] [the] [condition]

log _|φ_ _[′]_ _l_ [(0)] _[|][ > σ][m]_ _[≥]_ _[b][i,]_ [1][ +] _[ . . .]_ [ +] _[ b][i,r]_ [by] [itself] [forces] _[f][i]_ [to] [be] [a] [holonomic] [function.]

This places us into a position to apply Lemma 6.2.6. In the following, we will
fix an “auxiliary function” _F_ ( **x** ) _∈_ **Q** **x** ∖ _{_ 0 _}_ supplied by that lemma, and write
_δ_ := _δ_ ( _ϵ_ ) for the _δ_ _∈_ (0 _, ϵ_ ) under the �thesis� of the lemma. At the end of the proof
we will let, in this order, _D_ _→∞_, _d →∞_, and _ϵ →_ 0, remembering that the latter
also in particular makes _δ_ _→_ 0.




- _x_ _[d]_



_dx_



6.4. **Seeding.** Consider now a nonzero minimal order monomial _β_ **x** **[n]** in _F_ ( **x** ).
Thus _β_ := _β_ **n** _∈_ **Q** _[×]_ is a nonzero rational number of a certain denominator cap
inherited from (6.0.9), that we will study in § 6.6 below, and the exponent **n** =
( _n_ 1 _, . . ., nd_ ) _∈_ (( _m_ + _δ_ ) _D_ ) _Pϵ_ _[d]_ [with] _[δ]_ _[<]_ _[ϵ]_ [has] _[n]_ [:=] _[|]_ **[n]** _[|]_ [=] _[n]_ [1] [+] _[ . . .]_ [ +] _[ n][d]_ _[∈]_ [[(1] _[ −]_

2 _ϵ_ ) _α,_ (1+2 _ϵ_ ) [2] _α_ ] by Corollary 6.2.11. _Until_ _the_ _end_ _of_ _the_ _proof,_ _we_ _fix_ _this_ _minimal_
_order_ _exponent_ **n** _,_ _and_ _then_ _upon_ _relabeling_ _the_ _variables_ _x_ 1 _, . . ., xd,_ _we_ _may_ _and_
_will_ _assume_ _that_ _n_ 1 _≤_ _n_ 2 _≤· · · ≤_ _nd._



We turn now to the piece of the argument  - which we omitted from the introductory sketch § 6.1 (but we briefly described in § 2.13.10 of our general introduction), — needed to get the stronger bound (6.0.8) in place of the more basic special
case (6.0.15). The idea is to partition the indexing set _{_ 1 _, . . ., d}_ into _l_ +1 groups so
as to use the map _φk_ in the analytic variable _zj_ for the case _γk/m ≤_ _j/d < γk_ +1 _/m_,
for _k_ = 0 _, . . ., l_, with the understanding that _γl_ +1 _/m_ = 1 and equality is meant on
the right-hand side condition for _k_ = _l_ . Let Φ : **D** _d_ _→_ **C** _d_ be the diagonal map thus

defined from using _φk_ ( _zj_ ) for its _j_ [th] coordinate function, where _k_ = _k_ ( _j_ ) _∈{_ 0 _, . . ., l}_
is uniquely determined by _j_ _∈{⌈γkd/m⌉, . . ., ⌈γk_ +1 _d/m⌉−_ 1 _}_ (and _k_ = _l_ for _j_ = _d_ ).
This is a holomorphic mapping with Φ( **0** ) = **0**, and — clearing a common holomorphic denominator for the meromorphic functions _fi_ ( _φk_ ( _z_ )), 1 _≤_ _i_ _≤_ _m_, 0 _≤_ _k_ _≤_ _l_,

- there is a holomorphic function _h ∈O_ ( **D** ) with _h_ (0) = 1 and



(6.4.1)



_G_ ( **z** ) := _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _·_ (Φ _[∗]_ _F_ )( **z** ) _∈O_




- _d_ [�]
**D**


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 77


holomorphic on some neighborhood of the closed unit polydisc. By construction,
the **z** **[n]** coefficient of _G_ ( **z** ) equals [21]



_dγk_

_m_ _[≤][j<]_







_nj_







 _,_ (6.4.2)





[ **z** **[n]** ] _{G_ ( **z** ) _}_ = _β ·_ exp





_l_

 



_k_ =0











_′_




 log _φ_ _[′]_




_k_ [(0)]



_dγk_ +1

_m_



where the dash in the inner summation is to remind us that for _k_ = _l_ the term
_j_ = _d_ is supposed to also be included into the sum. By Lemma 6.2.11, the inner
sum over _j_ satisfies



_nj_ _≤_ (1 + 2 _ϵ_ ) [2] ( _γk_ [2]



_k_ [2] +1 _[−]_ _[γ]_ _k_ [2]



_k_ [2][)] _[α]_



(1 _−_ 2 _ϵ_ )( _γ_ [2]



_k_ [2] +1 _[−]_ _[γ]_ _k_ [2]



_k_ [2][)] _[α]_



_m_ [2] _[≤]_



_m_ [2] _[.]_ (6.4.3)







_dγk_

_m_ _[≤][j<]_



_dγk_



_dγk_ +1

_m_



6.5. **Equidistribution.** There are at least two ways [CDT21, § 2.4 or § 2.5] to
handle the archimedean growth term in a manner compatible with our finer analysis. The Vandermondian damping factors of [CDT21, § 2.5] are based directly
on the Cauchy formula, and are more in line with the cross-variables integration
technique that we exploit to carry out § 6.1.3 and § 6.1.5. The Poisson–Jensen
method [CDT21, § 2.4] is based on a lexicographical induction lemma [CDT21,
Lemma 2.4.1] suggested to us by Andr´e; this approach is closer in spirit to our
treatment in § 8. The third proof [CDT21, § 2.3] of our original holonomicity theorem for the solution of the unbounded denominators conjecture does not seem to
apply to the present refinement.

Our choice hence will be to stick to the Vandermondians method for the details
of the current section (nevertheless referring to [CDT21, § 2.5.1] for some of basic
and well-known facts of potential theory).


6.5.1. _Vandermondians._ To set up our damping factor, we collect here some basic
facts from the logarithmic potential theory in the complex plane. Given (a block
of) variables **z** = ( _z_ 1 _, . . ., zd_ ), we define



1 _z_ 1 _z_ 1 [2]







1 [2] _· · ·_ _z_ 1 _[d][−]_ [1]

2 [2] _· · ·_ _z_ 2 _[d][−]_ [1]



_d_ [2] _· · ·_ _zd_ _[d][−]_ [1]







1 1 1

1 _z_ 2 _z_ 2 [2] _· · ·_ _z_ 2 _[d]_

... ... ... _· · ·_ ...
1 _zd_ _z_ [2] _· · ·_ _z_ _[d]_



_V_ ( **z** ) :=






_i<j_



( _zi −_ _zj_ ) = det






_∈_ **Z** [ _z_ 1 _, . . ., zd_ ] ∖ _{_ 0 _}._ (6.5.2)




_d_



As in [CDT21, § 2.5.1], we note:


**Lemma 6.5.3** (Fekete) **.** _The supremum of |V_ ( **z** ) _|_ = [�] 1 _≤i<j≤d_ _[|][z][i][−][z][j][|][ over the unit]_

_polycircle_ **z** _∈_ **T** _[d]_ _is_ _equal_ _to_ _d_ _[d/]_ [2] _,_ _with_ _equality_ _if_ _and_ _only_ _if_ _the_ _points_ _z_ 1 _, . . ., zd_
_are_ _the_ _vertices_ _of_ _a_ _regular_ _d-gon._


**Lemma** **6.5.4** (Bilu) **.** _There_ _are_ _functions_ _c_ ( _ε_ ) _>_ 0 _and_ _d_ 0( _ε_ ) _∈_ **R** _such_ _that,_ _for_
_every_ _ε ∈_ (0 _,_ 1] _,_ _if_ _d ≥_ _d_ 0( _ε_ ) _and_ **z** = ( _z_ 1 _, . . ., zd_ ) _∈_ **T** _[d]_ _is_ _a_ _d-tuple_ _with_ _discrepancy_
_D_ ( **z** ) _≥_ _ε,_ _then_



_|V_ ( **z** ) _|_ =




 - _|zi −_ _zj| < e_ _[−][c]_ [(] _[ε]_ [)] _[d]_ [2] _._ (6.5.5)


1 _≤i<j≤d_



21Formally exponentiating the additive notation, choosing any branch for the logarithm.


78 F. CALEGARI, V. DIMITROV, AND Y. TANG


_Proof._ See the proof in [CDT21, Lemma 2.5.8], which in turn is closely based
on Bombieri and Gubler’s treatment [BG06, page 103] of Bilu’s equidistribution
theorem for points of small canonical height on linear algebraic tori. 

_At_ _this_ _point,_ _we_ _fix_ _an_ _ϵ >_ 0 _and_ _a_ _δ_ _∈_ (0 _, ϵ_ ) _until_ _the_ _end_ _of_ _the_ _proof,_ _and_ _we_
_assume_ _d ≥_ _d_ 0( _ϵ, δ_ ) _._



6.5.6. _Holomorphic dampener._ We suppose now the _{_ 1 _, . . ., d}_ partitioning into _l_ +1
consecutive blocks from § 6.4, and we write **z** = - **z** [(0)] _, . . .,_ **z** [(] _[l]_ [)][�] for the corresponding

variable blocks. Explicitly, **z** [(] _[k]_ [)] enlists, in increasing labels, the variables _zj_ where
_γkd/m_ _≤_ _j_ _<_ _γk_ +1 _d/m_, and the end term _j_ = _d_ is assumed to be included in
the case _k_ = _l_ . Following [CDT21, § 2.5.14], we will dampen the integrand in the
Cauchy integral formula for the coefficient (6.4.2) by using the following choice of
multivariable holomorphic multiplier:



_W_ ( **z** ) :=



_l_

- _V_


_k_ =0




**z** [(] _[k]_ [)][�] _[M]_



_∈_ **Z** [ **z** ] ∖ _{_ 0 _},_ (6.5.7)



where _M_ is a large integer parameter to be selected in the proof.



6.5.8. _Cross-integration._ The idea for the cross-integration is simple. Consider **z** _∈_
**T** _[d]_ on the high-dimensional unit torus. If one of our _k_ _∈{_ 0 _, . . ., l}_ blocks has
discrepancy _D_ - **z** [(] _[k]_ [)][�] _≥_ _ϵ_ _>_ 0, Lemma 6.5.4 tells us that the corresponding term

_V_ - **z** [(] _[k]_ [)][�] in (6.5.7) is uniformly [22] exponentially small in _−d_ [2] . This, in combination




- **z** [(] _[k]_ [)][�]



_V_ - **z** [(] _[k]_ [)][�] in (6.5.7) is uniformly [22] exponentially small in _−d_ [2] . This, in combination

with Lemma 6.5.3 used as a uniform upper bound on the other factors _V_ - **z** [(] _[q]_ [)][�] for

_q_ _∈{_ 0 _, . . ., l}_ ∖ _{k}_, entails that the overall damping factor _W_ ( **z** ) decays at the
exponential rate _−Md_ [2], uniformly in _d_ _∈_ **N** _>_ 0 and - **z** [(] _[q]_ [)] : _q_ _∈{_ 0 _, . . ., l}_ ∖ _{k}_ �.




- **z** [(] _[k]_ [)][�]




- **z** [(] _[q]_ [)][�]




- **z** [(] _[q]_ [)] : _q_ _∈{_ 0 _, . . ., l}_ ∖ _{k}_



exponential rate _−Md_ [2], uniformly in _d_ _∈_ **N** _>_ 0 and - **z** [(] _[q]_ [)] : _q_ _∈{_ 0 _, . . ., l}_ ∖ _{k}_ �.

This proves that



sup _{|W_ ( **z** ) _|} < e_ _[−][c][′]_ [(] _[ϵ]_ [)] _[Md]_ [2] _,_ (6.5.9)
**z** _∈_ **T** _[d]_

_∃k_ : _D_ ( **z** [(] _[k]_ [)] ) _≥ϵ_



with some function _c_ _[′]_ ( _ϵ_ ) _>_ 0 depending on _ϵ_ but not on _d_ .

In addition, momentarily using _d_ = _d_ 0 + _. . ._ + _dl_ to denote the partition of the
variable slot cardinalities, Lemma 6.5.3 also implies the uniform exp( _o_ ( _Md_ [2] )) upper
bound



_l_

sup **z** _∈_ **T** _[d][ |][W]_ [(] **[z]** [)] _[| ≤]_ _k_ =0



_d_ _[Md]_ _k_ _[k][/]_ [2] _≤_ _d_ _[Md/]_ [2] _._ (6.5.10)



The effect of using a multiplier with (6.5.9) and (6.5.10) is roughly the following. Since the monomial exponent vectors **k** in the make up of _G_ via (6.2.8) have
asymptotically uniformly distributed components _{kj} ⊂_ [0 _, D_ ], the rearrangement
inequality brings out the function (6.0.8) and entails in the limit for the product
_W_ ( **z** ) _G_ ( **z** ) to sift out the mean growth rate




- 1



_t ·_ ( _g_ _**φ**_ _,_ _**γ**_ ) _[∗]_ ( _t_ ) _dt_
0







exp




_D_



as a uniform **z** _∈_ **T** _[d]_ supremum. We will make this into a precise argument below.


22As a function of _d ∈_ **N** _>_ 0, but for the fixed _ϵ >_ 0.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 79


With this plan in mind, we turn to step (iii) of the general outline from § 2.12.
We study analytically the coefficient _β_ _∈_ **Q** _[×]_ of **x** **[n]** in _F_ ( **x** ). To approach it, we
express (6.4.2) by a Cauchy integral:















_nj_







 log _φ_ _[′]_ _k_



_′_









_β ·_ exp











_l_




_k_ [(0)]



_k_ =0


= [ **z** **[n]** ] _{G_ ( **z** ) _}_



(6.5.11)



_dγk_

_m_ _[≤][j<]_



_dγk_



_dγk_ +1

_m_


_{W_ ( **z** ) _G_ ( **z** ) _}_



=


=




_z_ 1 _[n]_ [1][+] _[M]_ _· · · zd_ _[n][d]_ [+] _[dM]_






**T** _[d]_



_z_ _[n]_ [1][+] _[M]_



1 _[n]_ [1][+] _[M]_ _z_ 2 _[n]_ [2][+2] _[M]_



_W_ ( **z** ) _G_ ( **z** )



_µ_ Haar( **z** ) _._



2 _[n]_ [2][+2] _[M]_ _· · · zd_ _[n][d]_ [+] _[dM]_



Consequently, estimating the latter integrand pointwise by the supremum, we derive
an analytic upper bound on the nonzero rational number _β_ _∈_ **Q** _[×]_ :























_dγk_

_m_ _[≤][j<]_



_nj_



 log _|φ_ _[′]_




_|β| ≤_ exp


_≤_ exp



sup
 **T** _[d]_ _[{]_ [log] _[ |][WG][|} −]_






sup
 **T** _[d]_ _[{]_ [log] _[ |][W]_ [(] **[z]** [)] _[F]_ [(Φ(] **[z]** [))] _[|} −]_



_l_



_k_ =0







_k_ [(0)] _[|]_












_dγk_ +1

_m_










_dγk_ _dγk_ +1

_m_ _[≤][j<]_ _m_







_nj_



_l_



_k_ =0







 log _|φ_ _[′]_




_k_ [(0)] _[|]_ [ +] _[ O][h]_ [(1)]



 _._




(6.5.12)
Here, since _|φ_ _[′]_ _l_ [(0)] _[|][ >]_ [ 1 and this is an upper bound, we have legitimately removed the]

dash proviso in the inner summation over _j_ . We further rework (6.5.12) using (6.4.3)
and apply an Abel summation to obtain (recalling for the boundary terms that
_γl_ +1 = _m_ and _γ_ 0 = 0), the following bound on log _|β|_ :



_k_ [2] +1 _[−]_ _[γ]_ _k_ [2]



sup

**T** _[d]_ _[{]_ [log] _[ |][W]_ [(] **[z]** [)] _[F]_ [(Φ(] **[z]** [)))] _[|} −]_ _m_ _[α]_ [2]



_l_




_k_ [2][) log] _[ |][φ][′]_



_k_ [(0)] _[|]_ [ +] _[ O]_ [(] _[ϵα]_ [)]



_≤_ sup



_m_ [2]



_k_ =0



( _γ_ [2]



_l_



_k_ =1



_l_

**T** _[d]_ _[{]_ [log] _[ |][W]_ [(] **[z]** [)] _[F]_ [(Φ(] **[z]** [)))] _[|} −]_ _[α]_ [ log] _[ |][φ][′]_



_|φk_ [(0)] _[|]_

_|φ_ _[′]_ [(0)]




_[′]_ _k−_ 1 [(0)] _[|]_ [+] _[ O]_ [(] _[ϵα]_ [)] _[.]_



= sup




_[′]_ _l_ [(0)] _[|]_ [ +] _[α]_



_m_ [2]



_γ_ [2]



_|φ_ _[′]_
_k_ [2] [log]

_[′]_



(6.5.13)
At this point we follow [CDT21, § 2.5.14] to upper-estimate the supremum term
in (6.5.13). From (6.2.8), the triangle inequality yields as a pointwise upper bound
over **z** _∈_ **T** _[d]_ :








log _|F_ (Φ( **z** )) _| ≤_ max
**k** _/D∈Pϵ_ _[d][∩]_ **[Z]** _[d]_





_d_

�



 _j_ =1



_kj_ log _|_ Φ _j_ ( _zj_ ) _|_



(6.5.14)
 [+] _[ O]_ [(] _[ϵα]_ [) +] _[ o]_ [(] _[α]_ [)] _[,]_



where the splicing notation for the univariate components of the multivariable map
(which we defined in § 6.4 above)


Φ( **z** ) =: (Φ1( _z_ 1) _, . . .,_ Φ _d_ ( _zd_ ))


uses Φ _j_ ( _zj_ ) := _φk_ ( _zj_ ) for the unique _k_ = _k_ ( _j_ ) _∈{_ 0 _, . . ., l}_ determined by the _**γ**_ rule
spelled out in § 6.4.


80 F. CALEGARI, V. DIMITROV, AND Y. TANG



6.5.15. _The_ _numerical_ _integration._ Upon infinitesimally scaling down _z_ _�→_ (1 _−_ _ε_ ) _z_
the coordinate of the unit disc **D**, and taking the _ε_ _→_ 0 limit at the very end, we
may and do assume that none of the holomorphic functions _φ_ 0 _, . . ., φl_ _∈O_ ( **D** ) have
any zeros lying on the unit circle **T** .

For ease of notation later, we define _T_ _**γ**_ _[d]_ _,ϵ_ [:=] _[{]_ **[z]** _[∈]_ **[T]** _[d]_ [:] _[∀][k, D]_ [(] **[z]** [(] _[k]_ [)][)] _[<]_ _[ϵ][}]_ [.] [We]

denote _d_ [(] _[k]_ [)] := _⌈γk_ +1 _d/m⌉−⌈γkd/m⌉_ the length of the **z** [(] _[k]_ [)] variable block, and we
write **z** =: _e_ [2] _[πi]_ **[s]** in block form **z** = ( **z** [(0)] _, . . .,_ **z** [(] _[l]_ [)] ), so that **z** _∈_ _T_ _**γ**_ _[d]_ _,ϵ_ [is] [tantamount] [to]

having _D_ ( **s** [(] _[k]_ [)] ) _<_ _ϵ_ for every _k_ = 0 _, . . ., l_ . Given a vector **w** = ( _w_ 1 _, . . ., wd_ ) _∈_ **R** _[d]_,
let us admit a slight abuse of notation and denote by **w** _[∗]_ =: ( _w_ _[∗][, . . ., w][∗]_ [)] [the]



For ease of notation later, we define _T_ _[d]_



let us admit a slight abuse of notation and denote by **w** _[∗]_ =: ( _w_ 1 _[∗][, . . ., w]_ _d_ _[∗]_ [)] [the]

_increasing_ [23] _rearrangement_ _vector_ of the component set of **w** . By Corollary 6.2.11,
the running condition **k** _/D_ _∈_ _P_ _[d]_ [implies]



_ϵ_ [implies]



_j_ _[∗]_ [=] _[ D]_ [(] _[j/d]_ [) +] _[ O]_ [(] _[ϵD]_ [) = (2] _[j/d]_ [2][)] _[α]_



_k_ _[∗]_



_j_ = 1 _, . . ., d._ (6.5.16)
_m_ [+] _[ O]_ [ (] _[ϵα/d]_ [)] _[,]_



Similarly, for **s** [(] _[k]_ [)] _∈_ [0 _,_ 1) _[d]_ [(] _[k]_ [)] with _D_ ( **s** [(] _[k]_ [)] ) _< ϵ_, the increasing rearrangement ( **s** [(] _[k]_ [))] ) _[∗]_

has components

( _s_ [(] _[k]_ [)] ) _[∗]_ _ℓ_ [=] _[ ℓ/d]_ [(] _[k]_ [)][ +] _[ O]_ [(] _[ϵ]_ [)] _[,]_ _ℓ_ = 1 _, . . ., d_ [(] _[k]_ [)] _._ (6.5.17)


Since all the coordinate functions log _|_ Φ _j|_ = log _|φk_ ( _j_ ) _|_ : **T** _→_ **R** are of bounded
variation, Koksma’s inequality (see, for instance, [CDT21, § 2.5.1] for a discussion
and further references) implies that for _j_ _∈_ [ _⌈γkd/m⌉, ⌈γk_ +1 _d/m⌉_ ),

log _|_ Φ _j_ ( _e_ [2] _[πi]_ [(] _[s]_ [(] _[k]_ [)][)] _ℓ_ _[∗]_ ) _|_ = log _|φk_ ( _e_ [2] _[πiℓ/d]_ [(] _[k]_ [)] ) _|_ + _O_ ( _ϵ_ ) _._


Thus, by Koksma’s inequality again, we arrive at the definition of the function (6.0.8):




       
_g_ _**φ**_ _,_ _**γ**_ ( _j/d_ ) = log _φk_ _e_ [2] _[πi]_ [(] _[j][−]_ [�] _h_ _[k][−]_ =0 [1] _[d]_ [(] _[h]_ [)][)] _[/d]_ [(] _[k]_ [)][���] + _O_ (1 _/d_ ) _._

���                                


The increasing rearrangement notation then reads:




- _∗_


_j_



_/d_ [(] _[k]_ [(] _[j]_ [))][���]
��



+ _O_ (1 _/d_ ) _,_ (6.5.18)



_g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[j/d]_ [) =]




log _φk_ ( _j_ )

����




_e_




 2 _πi_ _j−_ [�] _[k]_ [(] _[j]_ [)] _[−]_ [1]




_[k]_ _h_ [(] =0 _[j]_ [)] _[−]_ [1] _d_ [(] _[h]_ [)][�]



where the index _k_ = _k_ ( _j_ ) _∈{_ 0 _, . . ., l}_ is determined by the rule of § 6.4, which at
these arguments reads: _j/d ∈_ [ _γk/m, γk_ +1 _/m_ ).

In summary, we have proved that



(Φ _j_ ( _zj_ )) _[∗]_



_**φ**_ _,_ _**γ**_ [(] _[j/d]_ [) +] _[ O]_ [(] _[ϵ]_ [) +] _[ O]_ [(1] _[/d]_ [)] _[.]_




_[∗]_ _j_ [=] _[ g][∗]_



Koksma’s inequality and the rearrangement inequality now yield a numerical integration estimate:



**t** _∈_ _P_ _[d]_



_ϵ_ _[d][,]_ _[t]_ [1] _[≤· · · ≤]_ _[t][d][,]_ **z** _∈_ _T_ _**γ**_ _[d]_



_**γ**_ _,ϵ_ _[< ϵ]_ [ =] _[⇒]_



_d_



_j_ =1



_d_




_j_ =1



_**φ**_ _,_ _**γ**_ [(] _[j/d]_ [) +] _[ O]_ [(] _[ϵd]_ [) +] _[ O]_ [(1)] _[.]_



2 _tj_ _·_ log _|_ Φ _j_ ( _zj_ ) _| ≤_



(2 _j/d_ ) _g_ _[∗]_



Therefore (6.5.14) and (6.5.19) imply the following upper estimate:







 _d_

 


_j_ =1




- _α_

_d_



(6.5.19)


+ _o_ ( _α_ ) _._


(6.5.20)



_m_ [+] _[ O]_ [(] _[ϵα]_ [) +] _[ O]_



sup
**z** _∈T_ _**γ**_ _[d]_ _,ϵ_



_{_ log _|F_ (Φ( **z** )) _|} ≤_ [1]

_d_



2( _j/d_ ) _· g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[j/d]_ [)]



 _[α]_



23Or rather, nondecreasing.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 81


At this point, Koksma’s inequality applies yet again to prove the following estimate,
uniformly on the well-distributed part _T_ _**γ**_ _[d]_ _,ϵ_ _[⊂]_ **[T]** _[d]_ [:]




- 1

2 _t · g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt]_ [ +] _[ O]_ [(] _[ϵα]_ [) +] _[ O]_
0




- _α_ 
+ _o_ ( _α_ ) _._ (6.5.21)

_d_



sup
**z** _∈T_ _**γ**_ _[d]_ _,ϵ_



_{_ log _|F_ (Φ( **z** )) _|} ≤_ _[α]_

_m_ _[·]_



_{_ log _|F_ (Φ( **z** )) _|} ≤_ _[α]_



6.5.22. _Noise_ _canceling._ To handle the complementary (badly distributed) part of
the integration torus **T** _[d]_, we select the “sufficiently big” exponent _M_ of the damping
Vandermondian:



_α_ 
_,_ (6.5.23)

_d_ [2]



_M_ :=




- sup **T** log _|_ Φ _|_
_c_ _[′]_ ( _ϵ_ )



where _c_ ( _ϵ_ ) is the function from (6.5.9), and we recall that we have assumed the
condition _d_ _≥_ _d_ 0( _ϵ_ ) in that lemma. On the poorly distributed part **T** _[d]_ ∖ _Tγ,ϵ_ _[d]_ [we]

get:



sup
**z** _∈_ **T** _[d]_ ∖ _T_ _**γ**_ _[d]_ _,ϵ_



_{_ log _|W_ ( **z** ) _F_ (Φ( **z** )) _|}_ = _O_ ( _ϵα_ ) + _o_ ( _α_ ) _._
(6.5.24)



Putting together (6.5.21), (6.5.24), and Lemma 6.5.3, we derive the uniform estimate




- log _d_ _α_ + _O_ ( _ϵα_ ) + _o_ ( _α_ ) _._
_d_

(6.5.25)




- 1

2 _t · g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt]_ [ +] _[ O][ϵ]_
0



sup
**z** _∈_ **T**



_{_ log _|W_ ( **z** ) _F_ (Φ( **z** )) _|} ≤_ _[α]_

_m_ _[·]_



6.5.26. _The_ _Cauchy_ _bound._ Our upper bound on the leading **x** **[n]** coefficient _β_ now
follows as the combination of (6.5.13) and (6.5.25)



(6.5.27)




_[′]_ _l_ [(0)] _[|]_ [ +] _[α]_



log _|β| ≤_ _[α]_

_m_ _[·]_




- 1



2 _t · g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt][ −]_ _[α]_ [ log] _[ |][φ]_ _l_ _[′]_
0



_m_ [2]



_k_ [(0)] _[|]_



_l_



_k_ =1



_γ_ [2]



_k_ [2] [log] _[ |][φ][′]_



+ _Oϵ_




- log _d_ _α_ + _O_ ( _ϵα_ ) + _o_ ( _α_ ) _._
_d_



This asymptotic inequality, upon taking the limits in the order _α →∞, d →∞_,
and _ϵ_ _→_ 0, already proves the special case **b** = **0** _,_ **e** = **0** of the theorem, whereby
_β_ _∈_ **Z** ∖ _{_ 0 _}_ is a nonzero rational integer and therefore at least one in magnitude.
To complete the general case, it remains to estimate the denominator of the leading
order coefficient _β_ _∈_ **Q** _[×]_ in _F_ ( **x** ).



6.6. **Denominator** **arithmetic.** This is a new aspect which we did not encounter
in [CDT21]. We consider all the possible combinations (6.2.8) with _c_ **i** _,_ **k** _∈_ **Z**, and in
those, we estimate prime-by-prime the worst possible denominator that may arise in
a leading order monomial coefficient _β_, under the premises of Lemma 6.2.6 and the
denominator types (6.0.9). We prove exp - _ατ_ _[♭]_ ( **b** ) + _o_ ( _α_ )� as the best-possible (ex


denominator types (6.0.9). We prove exp - _ατ_ _[♭]_ ( **b** ) + _o_ ( _α_ )� as the best-possible (ex
act) formula in the **e** = **0** case. For the general case with added integrals, the exact
denominator worst-case analysis seems subtle - especially if in the actual _m_ = 14
case in § 13 of our main application one tries to consider the finer denominators
we indicate by Remark 10.2.3; - but we provide a handy upper estimate which
turns out to be the quantity exp - _ατ_ _[♭]_ ( **b** ) + _ατ_ _[♯]_ ( **e** ) + _o_ ( _α_ )� = exp ( _ατ_ ( **b** ; **e** ) + _o_ ( _α_ ))




- _ατ_ _[♭]_ ( **b** ) + _o_ ( _α_ )



turns out to be the quantity exp - _ατ_ _[♭]_ ( **b** ) + _ατ_ _[♯]_ ( **e** ) + _o_ ( _α_ )� = exp ( _ατ_ ( **b** ; **e** ) + _o_ ( _α_ ))

of the statement of Theorem 6.0.2. We suspect our estimate to be pretty sharp in
the case that we use for the proof of Theorem A.




- _ατ_ _[♭]_ ( **b** ) + _ατ_ _[♯]_ ( **e** ) + _o_ ( _α_ )


82 F. CALEGARI, V. DIMITROV, AND Y. TANG



6.6.1. _A_ _preview_ _on_ _τ_ _[♯]_ _._ It is plain from the way these growth rates _τ_ _[♭]_ ( **b** ) and _τ_ _[♯]_ ( **e** )
are added up that we are separately estimating the extra denominators that the factors _n_ _[e][i]_ introduce from (6.0.9). The parameter _ξ_ _∈_ [0 _, m_ ] of the definition (6.0.6) of
_τ_ [#] ( **e** ) is used for the cutoff in Lemma 5.0.4 to decide for which primes _p_ to estimate
the added power of _p_ in den( _β_ ) based on the lemma, and for which primes to estimate it based, instead, directly on the remark that every product _fi_ 1( _x_ 1) _· · · fid_ ( _xd_ )
has only a limited number of factors involving “extra _n_ denominators” in (6.0.9):
namely, precisely ( [�] _[m]_ _i_ =1 _[e][i]_ [)] _[ d/m]_ [of] [the] _[d]_ [factors] [contribute,] [if] [we] [count] [with] [mul-]

tiplicities _n_ _[e][i]_ . For the primes _p_ _≤_ _ξD_, we use the latter trivial estimate; for the
range _p > ξD_, we estimate by Lemma 5.0.4 using that the leading _≺_ -order exponent
vector **n** is, upon relabeling the variables, close to ( _mD/d,_ 2 _mD/d, . . ., dmD/d_ ).

This means looking respectively into the left-hand side and the right-hand side
of the identity [�] **i** _,_ **k** _[c]_ **[i]** _[,]_ **[k][x][k]** _[f][i]_ 1 [(] _[x]_ [1][)] _[ · · ·][ f][i]_ _m_ [(] _[x][m]_ [) =][ �] **m** _[β]_ **[m][x][m]** [.] [In] [our] _[d][ →∞]_ [asymp-]



**i** _,_ **k** _[c]_ **[i]** _[,]_ **[k][x][k]** _[f][i]_ 1 [(] _[x]_ [1][)] _[ · · ·][ f][i]_ _m_ [(] _[x][m]_ [) =][ �]



of the identity [�] **i** _,_ **k** _[c]_ **[i]** _[,]_ **[k][x][k]** _[f][i]_ 1 [(] _[x]_ [1][)] _[ · · ·][ f][i]_ _m_ [(] _[x][m]_ [) =][ �] **m** _[β]_ **[m][x][m]** [.] [In] [our] _[d][ →∞]_ [asymp-]

totic, our _≺_ -leading exponent vector **n** _≈_ ( _mD/d,_ 2 _mD/d, . . ., dmD/d_ ) realizes once
again the cross-variables dimension, with an integration variable _t_ := _jm/d ∈_ [0 _, m_ ]
that leads up to the function max( _ei_ ) _· Iξ_ _[m]_ [(] _[ξ]_ [)] [of] [Definition] [6.0.1][.] [More] [precisely,]

recalling that we will take _ϵ →_ 0 in the end, which will automatically force _δ_ _→_ 0,
the latter emerges as the - _m_ + _δ_ Riemann integral of the



�0 _m_ + _δ_ Riemann integral of the



max _i_ ( _ei_ ) [max(1 _, tD −_ _D_ ) _, tD_ ]

log
_D_ gcd _{_ [1 _, . . ., ξD_ ] _,_ [max(1 _, tD −_ _D_ ) _, tD_ ] _}_ _[dt]_



estimates from Lemma 5.0.4. As this latter estimate goes “across the variables,”
it only “sees” the _n_ _[e][i]_ exponents through their common capping max _i_ ( _ei_ ), based
on the remark that, separately in every variable _xj_, all the terms [ _x_ _[n]_ _j_ []] _[ f][i]_ [(] _[x][j]_ [)] [have]

added denominators multiplying at most by _n_ [max] _[i]_ [(] _[e][i]_ [)] ; this has to be taken uniformly
in _i_ _∈{_ 1 _, . . ., m}_ (hence the maximum over _i_ ), as each given function species _fi_
will occur from some product of (6.2.8) at every single coordinate _xj_ . To leverage
that many of the _fi_ could have smaller added denominators _n_ _[e][i]_ than the common
_n_ [max] _[i]_ [(] _[e][i]_ [)] capping of this cross-variable denominator estimation, we use a balancing
parameter _ξ_ and directly estimate the primes _p ≤_ _ξD_ from the multiplicity density
( [�] _[m]_ _i_ =1 _[e][i]_ [)] _[ d/m]_ [of] [affected] [factors] [in] [each] [product] _[f][i]_ [1][(] _[x]_ [1][)] _[ · · ·][ f][i][m]_ [(] _[x][d]_ [),] [in] [which] [an]

extra _p_ _[e][i]_ denominator could possibly be hiding (this is a conservative estimate!).

We now execute both points _τ_ _[♭]_ ( **b** ) and _τ_ [#] ( **e** ) of this den( _β_ ) majorization program. In these denominator estimates, the essential point is that our _≺_ -minimal
exponent **n** _∈_ ( _m_ + _δ_ ) _D · Pϵ_ _[d]_ [in] _[F]_ [(] **[x]** [)] [has] [uniformly] [distributed] [components,] [but]

the corresponding information on **k** _∈_ _D ·_ _Pϵ_ _[d]_ [is now ignored.] [(It is conceivable that]

the latter could be also exploited to give a more precise bound; however, we were
unable to do that in our applications at hand.)

This is the exact opposite to the archimedean growth estimate in § 6.5.


6.6.2. _The_ _τ_ _[♭]_ ( **b** ) _piece._ Consider any of the lowest order exponent vectors


**n** = ( _n_ 1 _, . . ., nd_ ) _∈_ ( _m_ + _δ_ ) _D · Pϵ_ _[d][,]_


as given by Lemma 6.2.6. Recall that in § 6.4 we relabeled the coordinates to
assume - simply for a notational convenience - that our **n** has nondecreasing
components: _n_ 1 _≤· · · ≤_ _nd_ . Then, by Corollary 6.2.11, we have


_nj_ _≤_ (1 + _ϵ_ ) _mD_ ( _j/d_ ) + 2 _mϵD_

(6.6.3)
_≤_ _mD_ ( _j/d_ ) + 3 _mϵD,_ _j_ = 1 _, . . ., d._


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 83


We need to compute the lowest common denominator of all the nonzero rational
numbers _β_ _∈_ **Q** _[×]_ that may arise as the **x** **[n]** coefficient in any product


_x_ _[k]_ 1 [1] _[· · ·][ x][k]_ _d_ _[d]_ _[·][ g][π]_ [(1)][(] _[x]_ [1][)] _[ · · ·][ g][π]_ [(] _[d]_ [)][(] _[x][d]_ [)] _[ ∈]_ **[Q]** [�] **[x]** [�] (6.6.4)


with some arbitrary **k** _∈_ _D · Pϵ_ _[d]_ [,] [some] [arbitrary] [permutation] _[π]_ [of] _[{]_ [1] _[, . . ., d][}]_ [,] [and]

for each _i ∈{_ 1 _, . . ., m}_, some arbitrary formal functions



_g_ 1+( _i−_ 1) _d/m_ ( _x_ ) _, . . ., gid/m_ ( _x_ ) _∈_



_∞_



_n_ =0



_x_ _[n]_

(6.6.5)

[1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] **[Z]** _[.]_



This means nothing more nor less than the lowest common multiple of all products



_m_ _d/m_

- 

_i_ =1 _s_ =1



_r_



_h_ =1



�1 _, . . ., bi,h · nπ_ (( _i−_ 1) _d/m_ + _s_ )� _,_ _π_ _∈_ _Sd,_ (6.6.6)



as _π_ ranges over all permutations of _{_ 1 _, . . ., d}_ .

We handle (6.6.6) with a prime-by-prime determination of the maximizing valuation. The following simple lemma is where the special condition (6.0.3) on the
denominators shape matrix **b** is used, in all our theorems in §§ 6, 7.


**Lemma** **6.6.7.** _For_ _every_ _prime_ _p,_ _every_ _vector_ ( _c_ 1 _, . . ., cm_ ) _∈_ **N** _[m]_ _of_ _the_ _form_


0 = _c_ 1 = _· · ·_ = _cu_ _< cu_ +1 = _· · ·_ = _cm_ =: _c,_ (6.6.8)


_and_ _every_ _nondecreasing_ _sequence_ _n_ (1) _≤· · ·_ _≤_ _n_ ( _km_ ) _consisting_ _of_ _km_ _positive_
_integers,_ _the_ _following_ _equality_ _holds:_




        
[1 _, . . ., ci · n_ ( _π_ (( _i −_ 1) _k_ + _s_ ))]


       


max val _p_
_π∈Skm_


= val _p_




- _m_

 

_i_ =1


- _m_

 

_i_ =1



_k_



_s_ =1


_k_



_s_ =1




[1 _, . . ., ci · n_ (( _i −_ 1) _k_ + _s_ )]



(6.6.9)



_._



_In_ _other_ _words,_ _as_ _π_ _∈_ _Skm_ _ranges_ _through_ _all_ _permutations_ _of_ _{_ 1 _, . . ., km},_ _the_
_identity_ _permutation_ _π_ = id _maximizes_ _the_ _p-adic_ _valuation_ _in_ (6.6.9) _._


_Proof._ The condition (6.6.8) simplifies the requisite product (6.6.9) to



_m_



_i_ = _u_ +1



_k_



_s_ =1




[1 _, . . ., c · n_ ( _π_ (( _i −_ 1) _k_ + _s_ ))] _._ (6.6.10)



The lowest common multiple [1 _, . . ., N_ ] of the first _N_ positive integers has _p_ -adic
valuation equal to - log _N_ �, and so the quantity in (6.6.9) under maximization is




- log _N_
log _p_



valuation equal to - loglog _N p_ �, and so the quantity in (6.6.9) under maximization is

exactly equal to



_m_



_i_ = _u_ +1



_k_



_s_ =1




- log _c_ [log] _[ n]_ [ (] _[π]_ [ ((] _[i][ −]_ [1)] _[k]_ [ +] _[ s]_ [))]
log _p_ [+] log _p_




_._ (6.6.11)



From the _km_ positive integers _{n_ (1) _, . . ., n_ ( _km_ ) _}_, we have to pick _k_ ( _m −_ _u_ ) with
pairwise distinct indices to maximize the sum (6.6.11). Clearly this is maximized


84 F. CALEGARI, V. DIMITROV, AND Y. TANG


by picking the _k_ ( _m −_ _u_ ) largest available numbers _n_ ( _•_ ), so in particular our monotonicity assumption on _n_ ( _•_ ) gives that (6.6.11) is maximized by the identity permutation _π_ = id, with maximum



_km_

 

_j_ = _ku_ +1




- log _c_ 
[log] _[ n]_ [(] _[j]_ [)] _._         log _p_ [+] log _p_



Applying (6.6.3) on the nondecreasing sequence **n**, together with our condition (6.0.3) on the _m × r_ array, we find by Lemma 6.6.7 that as soon _D_ _≫ϵ_ 1, all
the lowest common multiple products (6.6.6) divide



_r_



_h_ =1



_m_



_i_ =1



_d/m_



_s_ =1



�1 _, . . ., bi,h ·_ �( _i −_ 1) _D_ + _smD/d_ - + _ϵBD_



�1 _, . . ., bi,h ·_ �( _i −_ 1) _D_ + _smD/d_




- _,_ (6.6.12)



where the constant _B_ := _m ·_ max _i,h{bi,h}_ .

By the prime number theorem, the lowest common multiple cap (6.6.12) evaluates in the _D_ _→∞_ asymptotic to



_m_



_i_ =1



�( _i −_ 1) _D_ + _smD/d_




- + _O_ ( _ϵD_ )





 






exp



 _m_

 


_i_ =1






_d/m_



_s_ =1



_r_



_h_ =1




 - _bi,h ·_











�( _i −_ 1) _/m_ + _s/d_




- + _O_ ( _ϵdD_ )



= exp


= exp


= exp




- _ατ_ _[♭]_ ( **b** ) + _O_ ( _ϵα_ ) + _od→∞,ϵ→_ 0( _α_ )� _,_



 _mD_



_d/m_



_s_ =1



_σi ·_



(6.6.13)




- _m_

_α_ 

_i_ =1




       
2 _t dt_ + _O_ ( _ϵα_ ) + _od→∞_ ( _α_ )



_σi_




- _i/m_


( _i−_ 1) _/m_



recalling our definition (6.2.10) of the vanishing order parameter _α_ = _mdD/_ 2.


**Remark** **6.6.14.** The statement of Lemma 6.6.7 ceases to be true if the condition (6.6.8) is relaxed to an arbitrary monotonic 0 _≤_ _c_ 1 _≤· · ·_ _≤_ _cm_ . Thus,
with _τ_ _[♭]_ ( **b** ) = _m_ 1 [2] - _mi_ =1 [(2] _[i][ −]_ [1)] _[σ][i]_ [as] [the] [definition] [in] [(][6.0.4][),] [the] [proof] [of] [the] [theo-]

rem would no longer hold if we relaxed the crude capping (6.0.3) of our denominator
types to an arbitrary matrix **b** having columns with nondecreasing components. _△_


**Remark** **6.6.15.** Unlike for the archimedean growth estimate in § 6.5.15, our
computation here ignored the uniform distribution constraint **k** _∈_ _D · Pϵ_ _[d]_ [inside] [the]

trivial estimate **k** _∈_ [0 _, D_ ] _[d]_ . This was how the growth rate _τ_ _[♭]_ was defined, not to
take account of the distribution of the exponents **k** of the auxiliary polynomials;
for this definition, it is an exact computation. In contrast, it was crucial for the
horizontal integration idea to exploit the uniformly distributed components of the
_≺_ -leading **x** = **0** exponent **n** _∈_ ( _m_ + _δ_ ) _D · Pϵ_ _[d]_ [.]

In principle (or in practice), upon calculating a denominator rate still more
involved than the term Den _N_ ( **b** _, ϵ, d, ε_ ) in Theorem 8.0.1, one could formulate a
version of Theorem 6.0.2 in which _τ_ ( **b** ; **e** ) is formally refined to a complicated limiting formula that does also takes account of the uniform components restriction on
the exponent vectors **k** _∈_ [0 _, D_ ] _[d]_ in the make-up of the auxiliary function (6.2.8);
and where denominator shapes still finer than our template form (7.0.1) could be


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 85


considered. The denominators in Remark 10.2.3, and similar forms involving products of binomial coefficients or products of primes from restricted intervals, are the
typical example to have in mind for prospective applications; for deeper studies and
more complicated examples, cf. [Vio04, RV96, Sor16, Zud14, DZ14]. In the situation of our application to our main Theorem A, we did not succeed in making any
(non-negligible) use of the uniformly distributed **k** for handling the more restricted
denominator types of Remark 10.2.3. _△_


6.6.16. _The_ _τ_ [#] ( **e** ) _piece._ To estimate the denominator surplus from the extra integration denominators _n_ **[e]**, we will separately (as an upper bound) multiply the
principal denominators cap (6.6.12) by the lowest common denominator of all the
possible **x** **[n]** coefficients _β_ _∈_ **Q** _[×]_ of all possible products


_x_ _[k]_ 1 [1] _[· · ·][ x]_ _d_ _[k][d]_ _[·][ g][π]_ [(1)][(] _[x]_ [1][)] _[ · · ·][ g][π]_ [(] _[d]_ [)][(] _[x][d]_ [)] _[ ∈]_ **[Q]** [�] **[x]** [�] _[,]_


across all possible **k** _∈_ _D · Pϵ_ _[d]_ [,] [some] [arbitrary] [permutation] _[π]_ _[∈]_ _[S][d]_ [,] [and,] [for] [each]

_i ∈{_ 1 _, . . ., m}_, arbitrary formal functions



_g_ 1+( _i−_ 1) _d/m_ ( _x_ ) _, . . ., gid/m_ ( _x_ ) _∈_



_∞_



_n_ =0



_x_ _[n]_

_n_ _[e][i]_ **[Z]** _[.]_ (6.6.17)



This multiplies separate local estimations of the highest possible power of a denominator at every prime _p_ . Consider _ξ_ _∈_ [0 _, m_ ] the parameter of the definition (6.0.5).
We estimate differently the cases _p ≤_ _ξD_ and _p > ξD_ . Firstly we collect two basic
standard facts, the first of which is a version of the prime number theorem, and the
second, an immediate consequence:


(a) _The_ _product_ _of_ _the_ _primes_ _p ≤_ _n_ _is_ _asymptotic_ _to_ exp( _n_ + _o_ ( _n_ )) _._


(b) _The_ _product_ _of_ _the_ _proper_ _prime_ _powers_ _p_ _[a]_ _≤_ _n, a_ _≥_ 2 _,_ _is_ _bounded_ _by_

exp ( _O_ ( _[√]_ _n_ ) = exp( _o_ ( _n_ )) _._


Together, they imply:


(c) _The_ _lowest_ _common_ _multiple_ [1 _, . . ., n_ ] = exp( _n_ + _o_ ( _n_ )) _._


These properties prove that for the **x** **[n]** coefficient denominator of the “generic”




- _m_
_i_ =1 _[e][i]_ [)] _[/m][⌋]_ _· x_ _[k]_ [1]




[1 _, . . ., ξD_ ] _[⌊][d]_ [(]




_[k]_ 1 [1] _[· · ·][ x]_ _d_ _[k][d]_ _[·][ g][π]_ [(1)][(] _[x]_ [1][)] _[ · · ·][ g][π]_ [(] _[d]_ [)][(] _[x][d]_ [)] _[ ∈]_ **[Q]** [�] **[x]** [�] _[,]_ (6.6.18)



we have:


(i) the totality of the primes _p_ _≤_ _ξD_ add only a negligible exp( _o_ ( _ξD_ )) =

exp( _o_ ( _α_ )) factor to the denominators of (6.6.18);
(ii) the clearing factor




- _m_

 

_i_ =1



_ei_








   
_/m_ + _o_ ( _α_ )


    



    - _m_
_i_ =1 _[e][i]_ [)] _[/m][⌋]_

[1 _, . . ., ξD_ ] _[⌊][d]_ [(] = exp


= exp





_ξdD_





_ξ_




- _m_

 

_i_ =1




 
_ei_




_·_ 2 _α/m_ [2] + _o_ ( _α_ )



_._



It is clear then that, up to an exp( _od→∞,ϵ→_ 0( _α_ )) factor, the lowest common denominator of all the **x** **[n]** coefficients of all the formal expressions (6.6.18), as the _hj_ ( _x_ )


86 F. CALEGARI, V. DIMITROV, AND Y. TANG



range over (6.6.17), **n** ranges over ( _m_ + _δ_ ) _D · P_ _[d]_



_ϵ_ _[d]_ [,] [and] **[k]** [ranges] [over] _[D][ ·][ P][ d]_ _ϵ_



range over (6.6.17), **n** ranges over ( _m_ + _δ_ ) _D · Pϵ_ [,] [and] **[k]** [ranges] [over] _[D][ ·][ P][ d]_ _ϵ_ [,] [is] [a]

divisor of the lowest common denominator of all formal expressions




[1 _, . . ., ξD_ ] _[∞]_



_ϵ_ _[d][,]_ **k** _∈_ _D · Pϵ_ _[d]_



_ϵ_ [;]



( _n_ 1 _−_ _k_ 1) [max] _[i]_ [(] _[e][i]_ [)] _· · ·_ ( _nd −_ _kd_ ) [max] _[i]_ [(] _[e][i]_ [)] _[,]_ **n** _∈_ ( _m_ + _δ_ ) _D · Pϵ_ _[d]_



and that, again up to an exp( _od→∞,ϵ→_ 0( _α_ )) factor, this is a divisor [24] of



_d_

- 

_j_ =1 primes _p>ξD_ :

_p_ divides some
positive integer in

[ _mD_ ( _j/d_ ) _−D,mD_ ( _j/d_ )]



_p_ [max] _[i]_ [(] _[e][i]_ [)] _._ (6.6.19)



By Lemma 5.0.4, if _m_ ( _j/d_ ) _>_ 1, the inner product in (6.6.19) is asymptotic to the
exponential of










_⌊_ ( _m_ ( _j/d_ ) _−_ 1) _/_ max(1 _,ξ_ ) _⌋_

 

_h_ =1



1 _/h_




max _ei_

_i_




_D_











_D_ max




- _m_ ( _j/d_ ) 
+ _o_ ( _D_ ) _._

_⌊_ ( _m_ ( _j/d_ ) + max(0 _, ξ −_ 1)) _/_ max(1 _, ξ_ ) _⌋_ _[−]_ _[ξ,]_ [ 0]



+




max _ei_

_i_



In the case _m_ ( _j/d_ ) _≤_ 1, the inner product in (6.6.19) is asymptotic to the exponential of

        -         max _ei_ _D_ max _{_ 0 _, m_ ( _j/d_ ) _−_ _ξ}_ + _o_ ( _D_ ) _._




_D_ max _{_ 0 _, m_ ( _j/d_ ) _−_ _ξ}_ + _o_ ( _D_ ) _._



_ei_
_i_



Hence, recollecting our Definition 6.0.1 of the integrated LCM cost function _Iu_ _[v]_ [(] _[w]_ [),]

we find that as _d_ _→∞_, so that the discrete variable _t_ := _m_ ( _j/d_ ) converges to
the continuous Lebesgue measure of the segment [0 _, m_ ], the horizontal integration
computes the asymptotic full denominator product (6.6.19) to the following, up to
an exp( _od→∞,ϵ→_ 0( _α_ )) factor:



(6.6.20)


 






exp


= exp




( _dD/m_ )


(2 _α/m_ [2] )




max _ei_

_i_




max




max _ei_

_i_




max




- 
_· Iξ_ _[m]_ [(] _[ξ]_ [) +] _[ o][d][→∞][,ϵ][→]_ [0][(] _[dD]_ [)]


- 
_i_ _· Iξ_ _[m]_ [(] _[ξ]_ [) +] _[ o][d][→∞][,ϵ][→]_ [0][(] _[α]_ [)] _._





_i_ _· Iξ_ _[m]_ [(] _[ξ]_ [) +] _[ o][d][→∞][,ϵ][→]_ [0][(] _[α]_ [)]



All in all, we obtain for any _ξ_ _∈_ [0 _, m_ ] the upper estimate



_m_



_i_ =1



_ei_ +




- 
_· Iξ_ _[m]_ [(] _[ξ]_ [)]



exp




- 
(2 _α/m_ [2] ) _·_ _ξ_




max
1 _≤i≤m_ _[e][i]_



+ _o_ ( _α_ ) + _od→∞,ϵ→_ 0( _α_ )



(6.6.21)
on the addition to the denominator from the _n_ **[e]** factors in (6.0.9) in any leading
order coefficient of our auxiliary function _F_ ( **x** ) in Lemma 6.2.6.

_Our_ _definition_ _of_ _the_ _rate_ exp  - _α · τ_ _[♯]_ ( **e** ) + _o_ ( _α_ )� _is_ _as_ _the_ _minimum_ _of_ _the_ _total_

_added_ _denominators_ _estimate_ (6.6.21) _over_ _the_ _parameter_ _ξ_ _∈_ [0 _, m_ ] _._



_Our_ _definition_ _of_ _the_ _rate_ exp




- _α · τ_ _[♯]_ ( **e** ) + _o_ ( _α_ )



24Even upon including all **k** _∈_ [0 _, D_ ] _d_, that is once again ignoring the **k** _∈_ _Pϵ d_ [constraint.]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 87


6.7. **Proof** **of** **Theorem** **6.0.2.** We combine the upper bound (6.5.27) on the
leading **x** **[n]** coefficient _β_ _∈_ **Q** _[×]_ with the added up upper estimates that we computed
in § 6.6.2 and § 6.6.16 on the denominator den( _β_ ) _∈_ **N** _>_ 0 of that coefficient. The
latter give:



log _|β| ≥−α ·_          - _τ_ _[♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** )� + _od→∞,ϵ→_ 0( _α_ ) _._ (6.7.1)


The former simplifies to:



log _|β| ≤_ _[α]_

_m_ _[·]_




- 1



2 _t · g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt][ −]_ _[α]_ [ log] _[ |][φ][′]_ _l_
0



(6.7.2)



_l_ [(0)] _[|]_



+ _[α]_

_m_ [2]



_l_



_k_ =1



_|φ_ _[′]_
_k_ [2] [log]

_[′]_



_γ_ [2]



_|φk_ [(0)] _[|]_

_|φ_ _[′]_ [(0)]




_[′]_ _k−_ 1 [(0)] _[|]_ [+] _[ o][d][→∞][,ϵ][→]_ [0][(] _[α]_ [)] _[.]_



The combination of (6.7.1) and (6.7.2) sifts out in the _α_ _→∞, d_ _→∞, ϵ_ _→_ 0
limit to



_|φk_ [(0)] _[|]_

_|φ_ _[′]_ [(0)]




- _l_
_k_ =1 _[γ]_ _k_ [2]



_|φ_ _[′]_
_k_ [2] [log] _|φ_ _[′]_



_m ≤_



�01 [2] _[t][ ·][ g]_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt]_ [ +] _m_ [1]



_,_ _**γ**_ _m_ _k_ =1 _k_ _|φ_ _[′]_ _k−_ 1 [(0)] _[|]_

log _|φ_ _[′]_ [(0)] _[| −]_ _[τ][ ♭]_ [(] **[b]** [)] _[ −]_ _[τ][ ♯]_ [(] **[e]** [)]



_,_ (6.7.3)

_[′]_ _l_ [(0)] _[| −]_ _[τ][ ♭]_ [(] **[b]** [)] _[ −]_ _[τ][ ♯]_ [(] **[e]** [)]



_m_



which is precisely our claimed holonomy bound. 

_At_ _this_ _point,_ _a_ _reader_ _primarily_ _interested_ _in_ _the_ _proof_ _of_ _Theorems_ _A_ _and_ _C_
_can_ _skip_ _directly_ _ahead_ _to_ _§_ _9_ _on_ _a_ _first_ _reading._


6.8. **Completion** **of** **the** **proof** **of** **Theorem** **2.8.4.** In § 2.11, by a direct application of Theorem 2.5.1, we already proved the property ( _∗_ ) in Theorem 2.8.4
towards the arithmetic characterization of the log [2] (1 _−_ _x_ ) function. This was the
case - the one of relevance to the sample application to **Q** -linear independence
proofs that we gave in § 2.11.12 - that the minimal order differential operator _L_
has an essential singularity at the “fourth puncture” _x_ = _δ_ from the statement of
the theorem. With the feature of the multiple maps _**φ**_ in Theorem 6.0.2, we can
now complete the proof of the full Theorem 2.8.4 by handling the case that _x_ = _δ_
is at most an apparent singularity of _L_ .


_Proof_ _of_ _Theorem_ _2.8.4._ From the discussion in § 2.11, as the setup of the theoremunder-proof implies that our type [1 _, . . ., n_ ][1 _, . . ., n/_ 2] formal function _f_ ( _x_ ) _∈_ **Q** _x_

                                           -                                            has a meromorphic pullback under _φ_ ( _z_ ) := [8(] (1+ _[z]_ [+] _z_ _[z]_ ) [3][4][)] [,] [where] [already] _[|][φ][′]_ [(0)] _[|]_ [=] [8] _[>]_

_τ_ = 3 _/_ 2, we certainly get the existence of a minimal-order nonzero linear differential
operator _L_ over **Q** ( _x_ ) satisfying _L_ ( _f_ ) = 0. It remained to cover the case that the
linear ODE _L_ ( _F_ ) = 0 has a full set of _meromorphic_ solutions in a neighborhood
of _x_ = _δ_ . Upon multiplying by a nonzero polynomial _Q ∈_ **C** [ _x_ ] ∖ _{_ 0 _}_ to clear up the
possible meromorphic poles, this is equivalent to the assumption that the holomorphic function germ _Q_ ( _x_ ) _f_ ( _x_ ) _∈_ **C** _x_ is analytically continuable as a _holomorphic_
function along all paths in **P** [1] ∖ _{_ 0� _,_ 1� _, ∞}_ . By Proposition 2.9.3, this condition in
turn furnishes a meromorphic pullback _φ_ _[∗]_ _f_ = ( _φ_ _[∗]_ ( _Qf_ )) _/φ_ _[∗]_ _Q_ _∈M_ ( **D** ) under all
holomorphic mappings _φ_ : **D** _→_ **C** ∖ _{_ 1 _}_ subject to _φ_ _[−]_ [1] (0) = _{_ 0 _}_ .

The reason that the previous argument breaks down in this case is that, in
the absence of the fourth singularity _δ_ _∈{/_ 0 _,_ 1 _,_ 2 _, ∞}_, there is no longer a reason
for the **Q** ( _x_ )-linear independence of _f_ ( _x/_ ( _x −_ 1)) from the four other functions
in (2.11.10), and we only have _m_ = 4 with the functions

_f_ 1( _x_ ) := 1 _,_ _f_ 2( _x_ ) := log(1 _−_ _x_ ) _,_ _f_ 3( _x_ ) := log [2] (1 _−_ _x_ ) _,_ _f_ 4( _x_ ) := _f_ ( _x_ ) _,_ (6.8.1)


88 F. CALEGARI, V. DIMITROV, AND Y. TANG



and the choice of denominators type given by [1] 2 **[b]** [0] [and] **[e]** [=] **[0]** [of] [Example] [6.0.20][.]

On the other hand, the absence of _δ_ spares us the trouble to have the analytic
mapping _φ_ to necessarily cover the value _δ_ only once, and we can take a completely
arbitrary _φ_ : **D** _→_ **C** ∖ _{_ 1 _}_ subject only to _φ_ _[−]_ [1] (0) = _{_ 0 _}_ .

Suppose for the contradiction that there exists a fourth **Q** ( _x_ )-linearly independent function _f_ ( _x_ ) in (6.8.1) still of the type [1 _, . . ., n/_ 2][1 _, . . ., n_ ], and therefore
completing the combined type 21 **[b]** [0] [from] [Example] [6.0.20][.] With _S_ = _T_ = _∅_
and _H_ taken as the four-dimensional **Q** ( _x_ )-linear span of (6.8.1), we use the symmetrization dictionary _φY_ (2) ⇝ _φY_ 0(2) described in Basic Remark 9.0.20 in the
section § 9 on the _y_ := _x_ + _x/_ ( _x −_ 1) = _x_ [2] _/_ ( _x −_ 1) descent, with technical details
given by Lemma 9.0.3 (on the algebraic and arithmetic sides) and Lemma 9.0.13
(on the analytic side). Explicitly, using the involution _w_ ( _x_ ) := _x/_ ( _x_ _−_ 1) and
the symmetrization coordinate _y_ := _x_ + _w_ ( _x_ ) = _xw_ ( _x_ ) = _x_ [2] _/_ ( _x_ _−_ 1), we have
for _H_ _[w]_ [=1] the four-dimensional **Q** ( _y_ )-vector space of the denominator type denoted **b** 0 in Example 6.0.20, with **e** = **0** (no added integrations), and spanned



~~_√_~~
_y_



_y_ �2

2, and the symmetrizations of _f_ ( _x_ ). In the



~~_√_~~
_y_



_y_ 
2 [,] arcsin



by 1,




~~�~~ _y_ (4 _−_ _y_ ) arcsin



notation of Basic Remark 9.0.20, where in particular _h_ = _λ_ [2] _/_ ( _λ_ _−_ 1) = _−_ 256 _q_ + _· · ·_
denotes a hauptmodul (9.0.1) of _Y_ 0(2) written out in the coordinate _q_ := _e_ [2] _[πiτ]_, we
select for our ambiance the analytic mapping


_φY_ 0(2) := _h ◦_ Gob(1 _/_ 2 _,_ 10 _,_ 3) _∈O_ ( **D** ) _,_ (6.8.2)


where Gob(1 _/_ 2 _,_ 10 _,_ 3) : **D** _�→_ **D** is the domain described in § A.2. Lemma A.2.2
computes _|_ Gob _[′]_ (1 _/_ 2 _,_ 10 _,_ 3)(0) _|_ = 198 _/_ 505 for the conformal radius of this domain,
giving




_[′]_ _Y_ 0(2) [(0)] _[|]_ [ = 256] _[ ·]_ [198]



_|φ_ _[′]_



(6.8.3)
505 [= exp (4] _[.]_ [608886] _[ . . .]_ [)]



for the conformal size of our ambient analytic map. It is usefully large in comparison
to the denominators growth rate _τ_ ( **b** 0) = 21 _/_ 8 = 2 _._ 625 from Example 6.0.20.

Here Corollary 9.0.19, as interpreted by Basic Remark 9.0.20 and once again
using a suitable polynomial multiplier _Q_ _∈_ **C** [ _y_ ] ∖ _{_ 0 _}_ to clear all the possible
meromorphic poles, proves that our choice (6.8.2) resolves analytically the fourdimensional holonomic **Q** ( _y_ )-module _H_ _[w]_ [=1] :


dim **Q** ( _y_ ) _H_ _[w]_ [=1] = 4 _,_ _φ_ _[∗]_ _Y_ 0(2) _[H][w]_ [=1] _[⊂M]_ [(] **[D]** [)] _[.]_ (6.8.4)


This is all conditional on the supposed falsity of the theorem under proof. It is to
this **Q** ( _y_ ) situation that we apply Theorem 6.0.2, with _m_ := 4 and the following
choices of the intermediate maps _φk_ and division parameters _γk_ :


_l_ := 2; _γ_ 1 := 3 _/_ 5 _, γ_ 2 := 2;




- _,_



_φ_ 0( _z_ ) := _φY_ 0(2)


_φ_ 1( _z_ ) := _φY_ 0(2)




- _e_ _[−]_ [5] _z_




_e_ _[−]_ [1] _[/]_ [2] _z_




_,_



(6.8.5)



_φ_ 2( _z_ ) := _φY_ 0(2)( _z_ ) _._


`Mathematica` then yields a holonomy quotient (6.0.10) of slightly under _<_ 3 _._ 9, which
is the desired contradiction to complete the proof of the **Q** ( _x_ )-linear independence
of the four original functions (6.8.1).


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 89



Finally, the integral refinement over **Q**  - _x,_ _x_ [1] _[,]_ 1 _−_ 1 _x_  - follows at this point from

the Hermite–Lindemann–Weierstrass and Mahler theorems in transcendence, exactly as in the proof of Theorem 2.7.2; and then the upgrade from **Q** - _x,_ [1] _[,]_ 1 


Finally, the integral refinement over **Q**




- _x,_ [1]




- _x,_ [1]




[1] 1 
_x_ _[,]_ 1 _−x_



to **Q**




- _x,_ 1 _−_ 1 _x_ - follows from our strict [1 _, . . ., n_ ][1 _, . . ., n/_ 2] denominators requirement



exactly as in point (ii) in the proof of Theorem 2.7.2. 

**Example** **6.8.6.** With _m_ = 3 and the true functions



_√_
_y_


2



1 _,_ ~~�~~ _y_ (4 _−_ _y_ ) arcsin



_√_
_y_  
arcsin
2 _[,]_



�2



now using the type


**b** =










0 0
0 2
1 2





 _,_ **e** = (0 _,_ 0 _,_ 0) _,_ _τ_ ( **b** ; **e** ) = [7] 3 _[,]_



a short numerical experimentation, which we have not attempted to make rigorous,
suggests that for _l_ = 2 (two division points) and maps of the form


_φY_ 0(2)( _z_ ) := _h_ (Gob( _r, e, f_ )( _δz_ )) _,_ _φk_ ( _z_ ) := _φY_ 0(2) ( _γkz_ ) _,_ _k_ = 0 _,_ 1 _,_ 2 _,_


the minimizing holonomy bound on the three functions should probably be attained
at (for example) about the choice


( _r, e, f_ ) _≈_ (0 _._ 55 _, ∞,_ 5); ( _γ_ 1 _, γ_ 2) _≈_ (0 _._ 19 _,_ 0 _._ 65) _,_




- _e_ _[−]_ [4] _[.]_ [3] _, e_ _[−]_ [0] _[.]_ [76][�]



( _r_ 0 _, r_ 1) _≈_



_,_ _δ_ _≈_ 0 _._ 77 _,_



with holonomy quotient value (6.0.10) being at _≈_ 3 _._ 239. _△_


7. Convexity in Bost’s slopes method


We begin with the following clean refinement of Theorem 2.5.1, which finally we
prove in this section by a single variable method based on [BC22, § 5]. This simple
result by itself suffices for our application to Theorems A and C, although (in the
case of the former) only by the narrowest of margins. The tenor of this section,
whose main results are stated in § 7.1 after a short introduction, is what we are
calling the _convexity_ _input_ that leads up to sharpened holonomy bounds. The improvements are usually fairly small, but they are significant enough to comfortably
pass the numerical margin in the requisite numeric in the proof of Theorem A, and
thereby make fully convincing the Arakelov theory path to the irrationality proof
of _L_ (2 _, χ−_ 3).


**Theorem 7.0.1.** _With the same standing assumptions of Theorem 6.0.2, consider a_
_holomorphic mapping φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _with derivative (conformal size) satisfying_
_the_ _condition_

log _|φ_ _[′]_ (0) _| >_ max _{σm, τ_ ( **b** ; **e** ) _}._ (7.0.2)

_Supposeformal_ _functionsthere_ _existswithandenominatorm-tuple_ _f_ 1 _types, . . ., fofm_ _the∈_ **Q** _form_ - _x_ - _of_ **Q** ( _x_ ) _-linearly_ _independent_



_fi_ ( _x_ ) = _ai,_ 0 +



_∞_



_n_ =1



_ai,n_



_x_ _[n]_

_ai,n_ _∈_ **Z** _,_
_n_ _[e][i]_ [1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] _[,]_



_x_ _[n]_


90 F. CALEGARI, V. DIMITROV, AND Y. TANG


_suchi_ = 1 _, . . ., mthat_ _fi_ ( _.φThen_ ( _z_ )) _∈_ **C** - _z_ - _is_ _the_ _germ_ _of_ _a_ _meromorphic_ _function_ _on_ _|z| <_ 1 _for_ _all_



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._ (7.0.3)

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



_m ≤_



_In_ _particular,_ _the_ _formal_ _functions_ _f_ 1 _, . . ., fm_ _are_ _holonomic._

_If_ _moreover_ _all_ _functions_ _fi_ _are_ a priori _assumed_ _to_ _be_ _holonomic,_ _the_ _condi-_
_tion_ (7.0.2) _can_ _be_ _relaxed_ _to_ _|φ_ _[′]_ (0) _| > e_ _[τ]_ [(] **[b]** [;] **[e]** [)] _._


When **e** = **0**, then (as previously noted after the statement of Theorem 6.0.2)
_τ_ ( **b** ; **e** ) coincides with the _τ_ ( **b** ) of Theorem 2.5.1. Hence Theorem 2.5.1 is an immediate corollary of Theorem 7.0.1.

As discussed in § 2.1, the **b** = **0**, **e** = **0** case of **Z** _x_ functions was established
by Bost and Charles [BC22, Corollary 8.3.5]. Charles� �explained to us that their
method can be modified to take denominators into account and obtain the following
weaker form [25] of (7.0.3) for a starting bound:



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._ (7.0.4)

log _|φ_ _[′]_ (0) _| −_ ( _σm_ + max1 _≤i≤m ei_ )



_m ≤_



The basic idea of Theorem 7.0.1 is to use the same archimedean estimate as in

[BC22], but incorporate into it a closer nonarchimedean evaluation height counterpart that, sufficiently for our purposes in the paper, improves the denominator
of the initial bound (7.0.4). Remarkably, despite two seemingly rather different
methods being used (the concentration of measure method exploiting multivariable
approximations in § 6, and a single variable evaluation heights scheme in the present
section), the final denominator term is exactly the same in both Theorems 6.0.2
and all the results in the present section. The measure concentration method is
nevertheless theoretically more precise in the general denominators aspect, even
though no difference is made to any case of relevance to this paper. In the next
section § 8, we formulate the most precise of our holonomy bounds by blending
together the measure concentration feature of § 6 with the Bost–Charles feature of
the present § 7.

For the present section and the next, we use Bost’s slopes inequality in Arakelov
theory. A practically equivalent framework would be the elementary dynamic box
principle of § B; we stick to the former choice for variety in our paper, and because
the archimedean evaluation height estimate requires in any event the appeal to
some relatively deep theorems in Arakelov theory. We hope that the elementary
evaluation heights arrangement in § B could nevertheless be helpful to some readers
as an introduction to the tenor of the more elaborate method (due to Bost) that
we take up here.

We also note that one can more intrinsically formulate the proof of (7.0.3) in
terms of Bost’s theta invariants _h_ [0] _θ_ [and] _[h]_ [1] _θ_ [as] [in] [[][Bos20][,] [BC22][].] [The] [latter] [pursue]

the concept of absolute dimension for the “space of global sections” of a (countably)
infinite-dimensional Hermitian vector bundle over an arithmetic curve, under the
traditional analogy between number fields and algebraic curves over finite ground
fields. We do not pursue this approach here as the subsequent “convexity improvements” of the archimedean growth term in (7.0.3) seem to be more of an analytic
than a geometric nature.


25Conditional, as always, on the positivity of the denominator.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 91



7.1. **Improvements** **from** **convexity.** In § B.3, the dynamic pigeonholing involves a certain upper bound (B.3.2) on the interval of possibilities for each Taylor coefficient of a power series _F_ ( _x_ ) = [�] _i_ _[m]_ =1 _[Q][i]_ [(] _[x]_ [)] _[f][i]_ [(] _[x]_ [)] _[∈]_ **[Q]** [�] _[x]_ [�] [in] [the] [range] [of]

the auxiliary evaluation map, given all previous coefficients of that power series.
This upper bound is the result of estimating a Cauchy contour integrand (B.3.1)
over **T** to express the _z_ _[n]_ coefficient of the _x_ = _φ_ ( _z_ ) pullback of an element of

  -  
_ψD_ _ED_ [(] _[n]_ [)] _⊂_ _x_ _[n]_ _·_ **Q** - _x_ �. As in Theorem 6.0.2, there is no particular reason to stick

to a single fixed analytic map _φ_ for each filtration layer _n_ in this set of analytic
estimates. Notably, depending on _n/D_, the ambient map _φ_, and the choice of Euclidean metric structure in the evaluation module _ED_ (cf. § 7.2 below), there is a
certain optimal choice of an intermediate radius _r_ = _r_ ( _n_ ) _∈_ (0 _,_ 1] for estimating this
_n-th_ _archimedean_ _evaluation_ _height_ analytically via the pullback by _x_ = _φ_ ( _r_ ( _n_ ) _z_ );
the only difference is that now, in the single-variable analysis, the integration procedure over _n/D_ is “vertical” along the vanishing order, rather than “horizontal”
across variables. The choice of _r_ ( _n_ ) has a geometric significance with convex hulls;
incidentally giving another nuance to the name _slopes_ _method_ . It aligns with the
well-known fact that the Nevanlinna growth characteristic, and various cognate
quantities, are convex increasing functions of the logarithm of the radius.



_ψD_




_E_ [(] _[n]_ [)]



_D_



In this section, we compute these optimal choices _r_ ( _n_ ) for two types of Euclidean
metrics in the evaluation module: the _Bost–Charles_ _metric_ from [BC22], and an
explicit family of _binomial_ _metric_ _weights_ _λt_ _[r]_ + _µt_ depending on three real parameters ( _r, λ, µ_ ), which are better amenable to numerical computation and still tend in
practice to return close-to-optimal bounds for the best triple ( _r, λ, µ_ ). With either
of these variations, the results of this section alone (which are independent of § 4
and § 6, see also § 1.3) lead to a proof of Theorems A and C. We spell them out
in § 7.1.1 and § 7.1.12 next, and prove them in § 7.4 and § 7.5 after preparations
in § 7.2. Along the way, the proof of the more basic Theorem 7.0.1 appears in § 7.3.
After that, in § 7.6, we discuss a further improvement that lines up with - and
theoretically [26] strengthens - Theorem 6.0.2 of the previous section.


7.1.1. _The_ _Bost–Charles_ _characteristic._ Inspired by [BC22, § 5], we introduce a
(doubled) Nevanlinna-type growth characteristic, sticking for simplicity to the case
of relevance here of _holomorphic_ (rather than meromorphic) disc maps **D** _→_ **C** .
Crucially for this approach, there turns out to be an interpretation of this growth
characteristic as an arithmetic intersection number in the Bost–Charles theory.


**Definition** **7.1.2.** For a nonconstant holomorphic [27] mapping _φ_ : **D** _→_ **C**, define
the _Bost–Charles_ _characteristic_ _function_


��
_T_ �( _·, φ_ ) : (0 _,_ 1] _→_ **R** _,_ _T_ �( _r, φ_ ) :=

**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[rw]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[.]_

(7.1.3)


As with the usual Nevanlinna and Ahlfors–Shimizu characteristics, see [Nev70,
§ 3.3.5] or [BG06, Remark 13.3.8], we have:


**Lemma** **7.1.4.** _The_ _Bost–Charles_ _characteristic_ _T_ _is_ _a_ _convex_ _increasing_ _function_

[�]
_of_ log _r._


26At least in all the cases that we encountered in practice; see Remark **??**
27In the general meromorphic case, which we will not consider here, a suitable polar counting
term would have to be added.


92 F. CALEGARI, V. DIMITROV, AND Y. TANG


_Proof._ The Poisson–Jensen formula allows the following rewriting of the double
continuous integral _T_ ( _r, φ_ ) as a single continuous integral of a discrete sum:

[�]




 

_u∈_ **D**
_φ_ ( _u_ )= _φ_ ( _z_ )




    _T_ �( _r, φ_ ) =

**T**






log _|φ_ ( _z_ ) _|_ +














_[r]_
log [+]

_u_



_µ_ Haar( _z_ ) _._ (7.1.5)



We have substituted here _u_ := _rw_ . The lemma now follows upon remarking that
the finite sum in the curly brackets is itself a convex increasing function of log _r_ for
each given _z_ _∈_ **T** . 

We give two essentially equivalent formulations for the main theorem of this
section.


**Theorem** **7.1.6.** _Assume_ _the_ _same_ _conditions_ _and_ _notation_ _as_ _in_ _Theorem_ _7.0.1._
_Let_

1 = _rl_ _> rl−_ 1 _> · · · > r_ 0 _>_ 0


_be_ _a_ _sequence_ _of_ _subradii,_ _and_ _consider_ _the_ slopes



_αk_ :=



_T_ �( _rk, φ_ ) _−_ _T_ �( _rk−_ 1 _, φ_ )
log _rk −_ log _rk−_ 1



_._ (7.1.7)



_Assume that αl_ _∈_ [0 _, m_ ] _._ _Then we have the following improvement over the bound_ (7.0.3) _:_



( _T_ [�] ( _rk,φ_ ) _−T_ [�] ( _rk−_ 1 _,φ_ ))



2



��



**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ −]_ _m_ [1]




- _l_
_k_ =1



_m ≤_



_m_ _k_ =1 log _rk−_ log _rk−_ 1 _._

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



_m_



(7.1.8)


By Lemma 7.1.4, the bound of Theorem 7.1.6 is only improved if one refines the
sequence of subradii, subject to the inequality _αl_ _≤_ _m_ on the slopes. Thus, in the
limit, we obtain a continuous version of this theorem (see Theorem 7.1.10 below).
In our experience, the extra numerical saving obtained in the limit is negligible
once one chooses just a few division points. Moreover, it seems more practical from
a computational standpoint to compute bounds on specific values of _T_ ( _r, φ_ ) rather

[�]
than integrals in terms of this function.

In order to formulate the continuous version of Theorem 7.1.6, we firstly introduce the following positive increasing function [28] of _r_ _∈_ (0 _,_ 1]:



_A_ �( _r, φ_ ) := _r_ _dr_ _[d]_



_T_ �( _r, φ_ ) _,_ (7.1.9)



whose notation mirrors the traditional covering spherical area function



��


_D_ (0 _,r_ )



_φ_ _[∗]_ _ω_ FS =: _r_ _[d]_

_dr_



_|φ_ _[′]_ _|_ [2]

(1 + _|φ|_ ) [2] _[dxdy]_ [=]




_◦_ 1
_A_ ( _r, φ_ ) :=
_π_



��


_D_ (0 _,r_ )




_◦_
_T_ ( _r, φ_ )



of the Ahlfors–Shimizu theory.


28This is, in fact, a continuous function. We will not use this, and we do not give a proof of
the _C_ [1] property of _T_ ( _r, φ_ ). For the abstract purpose (not used elsewhere in our paper, neither)

[�]
of making an _almost_ _everywhere_ sense of the _d/dr_ derivative in (7.1.9) and the _r_ _∈_ [0 _,_ 1] Riemann
integral in (7.1.11), it suffices to appeal to Lebesgue’s theorem that a monotone function [0 _,_ 1] _→_ **R**
is differentiable almost everywhere.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 93


Now by interpreting the numerator of equation (7.1.8) as a Riemann sum, in
the limit (under the assumption _A_ ( _r, φ_ ) _≤_ _A_ [�] (1 _, φ_ ) _≤_ _m_ for _r_ _≤_ 1) we obtain the

[�]
following:


**Theorem** **7.1.10.** _Assume_ _the_ _same_ _conditions_ _and_ _notation_ _as_ _in_ _Theorem_ _7.0.1._
_Assume_ _that_ _A_ (1 _, φ_ ) _≤_ _m._ _Then_

[�]



(7.1.11)



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ −]_ _m_ [1]




[)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ −]_ _m_ [1] �01 _[A]_ [�][(] _[r, φ]_ [)][2] _[dr]_ _r_

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



_m ≤_


=



_m_








[+] �01 _[dr]_ _r_ _[−]_ _m_ [1] �01 _[dr]_ _r_

_[A]_ [�][(] _[r, φ]_ [)] _[A]_ [�][(] _[r, φ]_ [)][2] _._

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



**T** [log] _[ |][φ][|][ µ]_ [Haar] [+]




- 1 _[dr]_
0 _r_ _[−]_ _m_ [1]

_[A]_ [�][(] _[r, φ]_ [)]



_m_



A further improvement is given in Theorem 7.6.4 by using a (heuristically speaking) optimal choice of the Euclidean metric in the evaluation module _ED_ .



7.1.12. _Binomial metrics._ As in Theorem 6.0.2, the set of analytic maps _φn_ used to
estimate the _n_ [th] archimedean evaluation height does not need to be of the particular
form _φn_ ( _z_ ) = _φ_ ( _r_ ( _n_ ) _z_ ). We include here one more elementary and fully explicit
bound using _l_ + 1 = 2 knots with _φ_ 0( _z_ ) = _Rz_ and _φ_ 1( _z_ ) = _φ_ ( _z_ ), but - unlike
with § 7.1.1 - taking a family of metrics independent of the map _φ_ . On the space
of real auxiliary polynomials _ED_ _⊗_ **Z** **R** = **R** [ _x_ ] _<D_, the metric can be described
as diagonalizing the monomials basis - _x_ _[k]_ [�] _[D][−]_ [1] [and] [giving] [the] [weights] _[∥][x][k][∥]_ [:=]




- _x_ _[k]_ [�] _[D][−]_ [1]



as diagonalizing the monomials basis - _x_ _[k]_ [�] [giving] [the] [weights] _[∥][x][k][∥]_ [:=]

_k_ =0 [and]
exp ( _λD_ ( _k/D_ ) _[r]_ + _µk_ ). The bound works out to the following explicit form, in
which the triple of _binomial_ _metric_ _weights_ _{r, λ, µ}_ is to be optimized. Unlike for
all our other holonomy bounds in this section § 7 and the next § 8, the proof of this
theorem does not require any of the results from [BC22].



**Theorem** **7.1.13.** _Assumptions_ _and_ _notation_ _as_ _in_ _Theorem_ _7.0.1._ _We_ _further_
_assumer_ _∈_ **R** _>_ 1 _that, λ ∈f_ **R** 1 _, . . ., f>_ 0 _, µ ∈m_ **R** _∈_ _,_ **Q** _set_ - _x_ - _are_ _all_ _convergent_ _on_ _the_ _complex_ _disc_ _|x| < R._ _For_



_,_ max _{_ ( _r −_ 1) _λ, x −_ _λ −_ _µ}_
( _r_ _[r]_ _λ_ ) [1] _[/]_ [(] _[r][−]_ [1)]




 - _r/_ ( _r−_ 1)







_,_



Γ( _x_ ; _r, λ, µ_ ) := min


      




( _r −_ 1)




- max _{_ 0 _, x −_ _µ}_



_T_ ( _φ_ ; _r, λ, µ_ ) :=



Γ(log _|φ_ ( _z_ ) _|_ ; _r, λ, µ_ ) _µ_ Haar( _z_ ) _,_



**T**

_λ_
_Tr,λ,µ_ ( _φ_ ) := _[µ]_
_r_ + 1 [+] 2 [+] _[ T]_ [(] _[φ]_ [;] _[ r, λ, µ]_ [)] _[,]_



_χ_ 0 := min




- - max _{_ 0 _,_ log _R −_ _µ}_ �1 _/_ ( _r−_ 1) [�]

1 _,_
_λr_



_._



_Suppose_ _that_ _µ ≤_ log _R <_ log _|φ_ _[′]_ (0) _|_ _and_

_χ_ 0 _≤_ _χ_ 1 := _[T]_ [(] _[φ]_ [;] _[ r, λ, µ]_ [)] _[ −]_ [Γ(log] _[ R]_ [;] _[ r, λ, µ]_ [)] _≤_ _m,_ _χ_ 0 _<_ 1 _._

log _|φ_ _[′]_ (0) _| −_ log _R_


_Then_



��




- 12 _[χ]_ 1 [2] [log] _[|][φ][′]_ _R_ [(0)] _[|]_ + _χ_ 0Γ(log _R_ ; _r, λ, µ_ ) _−_ _χ_ [2] 0



_._
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )




[2] 0 [(log] _[ R][ −]_ _[µ]_ [)] - 21 _[−]_ _r_ ( _r_ 1+1)



_m ≤_



2 _Tr,λ,µ_ ( _φ_ ) _−_ _m_ [2]



(7.1.14)


94 F. CALEGARI, V. DIMITROV, AND Y. TANG


The extra assumption in this theorem concerning the inequalities among log _R_,
_µ_, log _|φ_ _[′]_ (0) _|_, _m_, _χ_ 1, _χ_ 0 can be bypassed in the proof that follows to get, on a caseby-case basis, _some_ bound on _m_ in every case. We pick these particular conditions
as they are satisfied in our applications. See Example 7.5.9.

The function Γ( _x_ ; _r, λ, µ_ ) emerges as the _Legendre_ _transform_ [Ell06, § VI] of the
binomial metric weight function _λt_ _[r]_ + _µt_ . This basic explicit computation is the
content of our next lemma.


**Lemma** **7.1.15.** _For_ _arbitrary_ _r_ _∈_ **R** _>_ 1 _, λ ∈_ **R** _>_ 0 _, µ ∈_ **R** _,_ _and_ _x ∈_ **R** _,_ _we_ _have_


max
0 _≤t≤_ 1 _[{][tx][ −]_ _[λt][r][ −]_ _[µt][}]_ [ = Γ(] _[x]_ [;] _[ r, λ, µ]_ [)] _[.]_


_Therefore,_



_T_ ( _φ_ ; _r, λ, µ_ ) =






**T**



max _[µ]_ [Haar][(] _[z]_ [)] _[.]_
0 _≤t≤_ 1 _[{][t]_ [ log] _[ |][φ]_ [(] _[z]_ [)] _[| −]_ _[λt][r][ −]_ _[µt][}]_



_Proof._ The proof is a direct computation. Set _F_ ( _t_ ) := _xt_ _−_ _λt_ _[r]_ _−_ _µt_, regarding _x, λ_,
and _µ_ as fixed. Then _F_ _[′]_ ( _t_ ) = _x −_ _rλt_ _[r][−]_ [1] _−_ _µ_, and so _F_ admits a critical point in
_t ∈_ **R** _≥_ 0 if and only if _x −_ _µ ≥_ 0, in which case the unique such critical point is



_t_ 0 :=




- _x −_ _µ_ �1 _/_ ( _r−_ 1)

_._

_rλ_



Therefore


max
0 _≤t≤_ 1 _[F]_ [(] _[t]_ [) =]



 _F_ (1) = _x −_ _λ −_ _µ_ if _x −_ _µ ≥_ _λr_








if 0 _≤_ _x −_ _µ ≤_ _λr_
( _r_ _[r]_ _λ_ ) [1] _[/]_ [(] _[r][−]_ [1)]



_._



_F_ (0) = 0 if _x −_ _µ ≤_ 0



_F_ ( _t_ 0) = ( _r −_ 1) [(] _[x][−][r]_ _[µ]_ [)][1] _[r/][/]_ [(][(] _[r][r][−][−]_ [1)][1)]



This is why we defined Γ( _x_ ; _r, λ, µ_ ) the way we did in the statement of Theorem 7.1.13. 

7.2. **A** **brief** **review** **of** **Bost’s** **slopes** **method.** We review Bost’s slopes method
and related background material from Arakelov theory. The main references are

[Bos01, §§4.1, 4.2] and [Bos20, Chapter 1]. For simplicity, we only recall the theory
over **Q** as that is sufficient for our applications. Everything in this section holds
verbatim for any number field, see [CDT24] and Remark 8.2.42.


7.2.1. _Hermitian_ _vector_ _bundles_ _on_ Spec **Z** _._


**Definition** **7.2.2.** A _Euclidean_ _lattice_ is a pair _E_ = ( _E, ∥· ∥_ ) made of a finite rank
free **Z** -module _E_ and a Euclidean norm _∥· ∥_ on the vector space _E_ **R** . In other
words: _∥· ∥_ [2] is a positive definite quadratic form on _E_ **R** := _E ⊗_ **Z R** .


In Arakelov geometry, this coincides with the notion of a Hermitian vector bundle
on Spec **Z** . We thus use the notion of the _arithmetic_ _degree_ defined as the negative
of the logarithm of the covolume of the Euclidean lattice:



deg� _E_ := _−_ log covol( _E, ∥· ∥_ ) = _−_ [1]




- _r_
_i,j_ =1



2 [log] �� det - _⟨ei, ej⟩_



�� _._ (7.2.3)



Here, _r_ := rank _E_,



_⟨e, f_ _⟩_ := [1]

2 _[∥][e]_ [ +] _[ f]_ _[∥]_ [2] _[ −∥][e][∥]_ [2] _[ −∥][f]_ _[∥]_ [2]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 95


is the associated inner product giving the quadratic form _∥e∥_ = ~~�~~ _⟨e, e⟩_, and

_e_ 1 _, . . ., er_ is any **Z** -module basis of _E_ .



Let _M_ **Q** denote the equivalence classes ( _places_ ) of absolute values **Q** _→_ [0 _, ∞_ ).
At the place _v_ _∈_ _M_ **Q**, we select the representative absolute value _| · |v_ with the
usual normalizations: _| · |∞_ is the usual absolute value for the archimedean place
_∞∈_ _M_ **Q**, and _|p|p_ = 1 _/p_ for the _p_ -adic place _p_ _∈_ _M_ **Q** . Thus [�] _v∈M_ **Q** _[|][x][|][v]_ [=] [1] [for]

all _x ∈_ **Q** _[×]_ . Let _M_ **Q** [fin] [:=] _[ M]_ **[Q]** [ ∖] _[{∞}]_ [denote] [the] [set] [of] [all] [finite] [places] [of] **[Q]** [,] [which]

is identified with the set of rational primes.

Along with the quadratic form _∥·∥_ on _E_ **R**, it is convenient to consider the _p_ -adic
norms _∥· ∥p_ defined on _E_ **Q** _p_ by



���



_r_



_i_ =1



_ciei_




[max]
��� _p_ [:=] 1 _≤i≤r_ _[|][c][i][|][p][.]_



Note that _∥· ∥p_ is independent of the choice of the basis _e_ 1 _, . . ., er_ of _E_ : more
intrinsically, we have _p_ **[Z]** for the value group of _∥·_ _∥p_, with _∥w∥p_ = _p_ _[−][n]_ if and
only if _w_ _∈_ _E_ _⊗_ **Z** _p_ _[n]_ **Z** _p_ and _w_ _∈/_ _E_ _⊗_ **Z** _p_ _[n]_ [+1] **Z** _p_ . Thus the Euclidean structure
combines with the integral lattice structure _E_ of the **Q** -vector space _E_ **Q** := _E ⊗_ **Z Q**
to define an adelic metric ( _E_ **Q** _,_ ( _∥·∥v_ ) _v∈M_ **Q** ). Conversely, we can recover the lattice
_E_ _⊂_ _E_ **Q** _⊂_ _E_ **R** as the _w_ _∈_ _E_ **Q** defined by the simultaneous conditions _∥w∥p_ _≤_ 1 for
all primes _p_ .

In these notations, the arithmetic degree formula (7.2.3) takes the following
adelic form:



deg� _E_ = _−_ [1]




- _r_
_i,j_ =1



det    - _⟨vi, vj⟩_
2 [log] ���



_r_



_i_ =1




_−_ ���

_p∈M_ **Q** [fin]



log _∥vi∥p,_



where _{v_ 1 _, . . ., vr}_ is any **Q** -basis of _E_ **Q** .

Given two Euclidean lattices _E, F_, let _E_ _⊕_ _F_ denote _E_ _⊕_ _F_ equipped with the
norm given by the orthogonal direct sum of the norms on the subspaces _E_ **R** and
_F_ **R** . By definition, we have


deg (� _E ⊕_ _F_ ) = deg ( [�] _E_ ) + deg ( [�] _F_ ) _._ (7.2.4)


7.2.5. _Slopes_ _of_ _Euclidean_ _lattices_ _and_ _heights_ _of_ _morphisms._


**Definition** **7.2.6.** The _slope_ _µ_ ( _E_ ) of a Euclidean lattice _E_ = ( _E, ∥· ∥_ ) is defined

            as

_µ_ ( _E_ ) := deg� _E_

            - rank _E_ _[∈]_ **[R]** _[.]_


The _maximal_ _slope_ of _E_ is defined as


_µ_ �max( _E_ ) := 0⊊sup _F ⊆E_ _µ_ �( _F_ ) _,_


where _F_ runs through all nonzero **Z** -submodules of _E_ and _F_ denotes the induced
Euclidean lattice of _F_ equipped with the quadratic form obtained from restricting
_∥· ∥_ to _F_ **R** .


The following lemma follows from the definition.


96 F. CALEGARI, V. DIMITROV, AND Y. TANG


**Lemma** **7.2.7.** _Let_ _E, F_ _be_ _two_ _Euclidean_ _lattices._ _Let_ _E_ _⊗_ _F_ _denote_ _E_ _⊗_ **Z** _F_
_equipped_ _with_ _the_ _tensor_ _norm._ _Then_ _we_ _have_


_µ_ ( _E ⊗_ _F_ ) = _µ_ ( _E_ ) + _µ_ ( _F_ ) _._

           -            -            

_Proof._ See, for instance, [Che09, Lemma 2.3], which we briefly summarize here. By
definition of the arithmetic degree, we have deg ( _E_ ) = deg ( _∧_ [rank] _[ E]_ _E_ ), and for any

[�] [�]
two rank 1 Euclidean lattices _L_ 1 _, L_ 2, we have deg ( [�] _L_ 1 _⊗_ _L_ 2) = deg ( [�] _L_ 1) + deg ( [�] _L_ 2).
Note that

_∧_ [rank] _[ E][⊗][F]_ ( _E ⊗_ _F_ ) _[∼]_ = ( _∧_ [rank] _[ E]_ _E_ ) _[⊗]_ [rank] _[ F]_ _⊗_ ( _∧_ [rank] _[ F]_ _F_ ) _[⊗]_ [rank] _[ E]_ _._


Thus

deg (� _E ⊗_ _F_ ) = (rank _F_ ) deg ( [�] _E_ ) + (rank _E_ ) deg ( [�] _F_ ) _,_

completing the proof of the lemma. 

Consider two Euclidean lattices _E_ = ( _E, ∥·∥E_ ) and _F_ = ( _F, ∥·∥F_ ) and an _injective_
homomorphism _ψ_ : _E_ **Q** _�→_ _F_ **Q** . If _ψ_ sends the Euclidean lattice _E_ isometrically
into a sublattice of _F_, then _µ_ �( _E_ ) _≤_ _µ_ �max( _F_ ) by the definition of the maximal slope.
In general, the slope of the source lattice _E_ can be upper-estimated in terms of the
maximal slope of the range lattice _F_ and the _height_ of the homomorphism _ψ_ .


**Definition** **7.2.8.** The _local_ _v-adic_ _height_ (at a place _v_ _∈_ _M_ **Q** ) of the monomorphism _ψ_ is defined as the logarithm of the norm of the induced monomorphism




            - _E_ **Q** _v_ _, ∥· ∥E,v_             - _�→_             - _F_ **Q** _v_ _, ∥· ∥F,v_


of normed **Q** _v_ -vector spaces:



log _[∥][ψ]_ [(] _[e]_ [)] _[∥][F,v]_

_∥e∥E,v_



log _[∥][ψ]_ [(] _[e]_ [)] _[∥][F,v]_



= sup
_e∈E_ ∖ _{_ 0 _}_



_hv_ ( _ψ_ ) := sup
_e∈E_ **Q** _v_ ∖ _{_ 0 _}_






log _[∥][ψ]_ [(] _[e]_ [)] _[∥][F,v]_

_∥e∥E,v_



_._



The _global_ _height_ of _ψ_ is the sum of the local _v_ -adic heights over all places _v_ _∈_ _M_ **Q** :



_h_ ( _ψ_ ) :=






_v∈M_ **Q**



_hv_ ( _ψ_ ) _._



The tautological inequality _µ_ �( _E_ ) _≤_ _µ_ �max( _F_ ) for the isometric injections _E_ _�→_ _F_
then generalizes to arbitrary monomorphisms _ψ_ : _E_ **Q** _�→_ _F_ **Q**, in the following way.


**Lemma** **7.2.9** ([Bos01], Prop. 4.5) **.** _For_ _every_ _monomorphism_


_ψ_ : _E_ **Q** _�→_ _F_ **Q**


_of_ _the_ _induced_ **Q** _-vector_ _spaces_ _of_ _the_ _Euclidean_ _lattices_ _E_ _and_ _F_ _,_ _we_ _have_


_µ_ �( _E_ ) _≤_ _µ_ �max( _F_ ) + _h_ ( _ψ_ ) _._ (7.2.10)


7.2.11. _Bost’s_ _slopes_ _inequality._ For filtered Euclidean lattices, the slopes inequality (7.2.10) generalizes as follows. Let _F_ be a free **Z** -module, which we no longer
require to be of finite rank. We suppose that there is a filtration on _F_ **Q**



**Q** _[•]_ [:] _[F]_ **[Q]** [=] _[ F]_ [ (0)] **Q**



**Q** [(1)] _⊇_ _F_ **Q** [(2)]



_F_ _[•]_




[ (0)] **Q** _⊇_ _F_ **Q** [(1)]



**Q** _⊇· · ·_



**Q** _[•]_ [)] [:=] _[F]_ [ (] **Q** _[n]_ [)]



**Q** and such that



with finite-dimensional graded quotients Gr _n_ ( _F_ _[•]_




[ (] **Q** _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]




_[∞]_ _n_ =0 _[F]_ [ (] **Q** _[i]_ [)]



_∩_ _[∞]_



**Q** [=] _[ {]_ [0] _[}]_ [.]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 97


We consider _E, ψ_ as in § 7.2.5. In particular, the linear monomorphism _ψ_ :
_E_ **Q** _�→_ _F_ **Q** induces a filtration on _E_ :

_E_ _[•]_ : _E_ = _E_ [(0)] _⊇_ _E_ [(1)] _⊇· · ·_ _,_ where _E_ [(] _[n]_ [)] = _E ∩_ _ψ_ _[−]_ [1] ( _F_ **Q** [(] _[n]_ [)][)] _[.]_


Note that since _E_ is a finite rank free **Z** -module and _ψ_ is injective, we have that
Gr _n_ ( _E_ _[•]_ ) are finite rank free **Z** -modules and the above filtration stabilizes to _{_ 0 _}_
after finitely many steps. Moreover, the restriction of _∥· ∥E_ to _E_ [(] _[n]_ [)] gives _E_ [(] _[n]_ [)] a
Euclidean lattice structure and the corresponding quotient metric on _E_ [(] _[n]_ [)] _/E_ [(] _[n]_ [+1)]

equipped it with a Euclidean lattice structure _E_ [(] _[n]_ [)] _/E_ [(] _[n]_ [+1)] .

We also assume that each graded quotient piece Gr _n_ ( _F_ **Q** _[•]_ [)] [is] [endowed] [with] [a]

Euclidean lattice structure. More precisely, for each _n_, we have a Euclidean lattice



_G_ [(] _[n]_ [)] =




_G_ [(] _[n]_ [)] _, ∥· ∥G_ ( _n_ )




- _,_



where _G_ [(] _[n]_ [)] _⊂_ Gr _n_ ( _F_ [(] _[n]_ [)]




[(] **Q** _[n]_ [)] [= Gr] _[n]_ [(] _[F]_ [ (] **Q** _[n]_ [)]



**Q** [(] _[n]_ [)][)] [a] **[Z]** [-submodule] [such] [that] _[G]_ [(] **Q** _[n]_ [)]



_G_ _⊂_ Gr _n_ ( _F_ **Q** [)] [a] **[Z]** [-submodule] [such] [that] _[G]_ **Q** [= Gr] _[n]_ [(] _[F]_ **Q** [).]

The map _ψ_ induces a linear monomorphism between the graded quotients:



_ψ_ [(] _[n]_ [)]



**Q** [)] (7.2.12)



_D_ [(] _[n]_ [)] : Gr _n_ ( _E_ _[•]_ ) **Q** _�→_ Gr _n_ ( _F_ **Q** _[•]_



and its height _h_ ( _ψD_ [(] _[n]_ [)][) is defined using the above-mentioned Euclidean lattices struc-]

tures _E_ [(] _[n]_ [)] _/E_ [(] _[n]_ [+1)] and _G_ [(] _[n]_ [)] .


**Lemma** **7.2.13** ([Bos01], Prop. 4.6) **.** _In_ _this_ _situation,_




_._ (7.2.14)



deg (� _E_ ) _≤_



_∞_



_n_ =0



rank ( _E_ [(] _[n]_ [)] _/E_ [(] _[n]_ [+1)] )




_µ_ �max( _G_ [(] _[n]_ [)] ) + _h_ ( _ψD_ [(] _[n]_ [)][)]



_Note_ _that_ _the_ _above_ _sum_ _is_ _a_ _finite_ _sum_ _since_ _E_ [(] _[N]_ [)] = 0 _for_ _N_ _≫_ 1 _._


7.3. **The** **Bost–Charles** **bound.** We follow [Bos20, BC22] with a slight modification to take denominators into account.

We recall the setting of their work for our application. Consider _X_ = **P** [1] **Z** [and]

the line bundle _L_ := _O_ (1) on _X_ . We denote by _x_ := _X_ 1 _/X_ 0 the coordinate of
(an affine line in) **P** [1] **Z** [= Proj] **[ Z]** [[] _[X]_ [0] _[, X]_ [1][],] [and] [then] [for] _[D]_ _[∈]_ **[Z]** _[>]_ [0] [we] [follow] [the] [usual]

identifications _L_ = _O_ ([0]) (here [0] denotes the divisor of the point _x_ = 0) and
**Z** [1 _/x_ ] _≤D_ = Γ( _X_ _, L_ _[⊗][D]_ ).


7.3.1. _The_ _Bost–Charles_ _metric._ Following the ideas in [BC22, §§8.2, 8.3], using
_φ_ : ( **D** _,_ 0) _→_ ( **P** [1] ( **C** ) _,_ 0), we endow _L_ = _O_ (1) with the Hermitian metric _∥·_ ~~_∥_~~ _L_
defined by




 

_z∈φ_ _[−]_ [1] ( _y_ )




 

_z∈_ **D** _, φ_ ( _z_ )= _y_






 =




[1]
log [+]

_|z|_



_∥_ **1** ( _y_ ) ~~_∥_~~ _L_ := exp






 _−_



_|z|,_



where **1** = **1** [0] is the canonical section (“constant function”) of _L_ = _O_ ([0]) corresponding to the divisor [0], and _y_ _∈_ **P** [1] ( **C** ). This Hermitian metric has _C_ [b∆]

regularity in the sense of Bost–Charles (see [BC22, §§4.1.1, 4.2.1.2]). We shall denote this Hermitian line bundle by _O_ (1), or by _O_ (1) _φ_ if we wish to indicate the
dependence on _φ_ . We work in the framework of arithmetic intersection theory using
such Hermitian line bundles and Arakelov divisors with _C_ [b∆] regularity in the sense
of Bost–Charles [BC22, §4.5].


98 F. CALEGARI, V. DIMITROV, AND Y. TANG



**Remark** **7.3.2.** In [BC22], the Hermitian metric of § 7.3.1 is given by the Arakelov
divisor ([0] _, φ∗_ �log [+] _|z|_ _[−]_ [1] )�. More precisely, in the sense of [BC22, §6.2.1 using



�log [+] _|z|_ _[−]_ [1] )



divisor ([0] _, φ∗_ �log [+] _|z|_ _[−]_ [1] )�. More precisely, in the sense of [BC22, §6.2.1 using

Example 4.3.1], we have the compactly supported Arakelov divisor ([0] _,_ log [+] _|z|_ _[−]_ [1] )
on the smooth formal-analytic (hereafter, f.-a.) arithmetic surface



_V_ �( _φ_ ) := (Spf **Z** - _x_ - _,_ ( **D** _,_ 0) _, iφ_ )



_≃_

over **Z**, where _x_ _�→_ _φ_ defines an isomorphism **C** _x_ _−→_ **C** _z_ (here _z_ denotes the

coordinate on **D**, and we use the assumption that� _φ_ - _[′]_ (0) = 0),� - and thus its compoorsitional[BC22inverse, §6.1.1]inducesfor theangeneralisomorphismdefinition _iφ_ of: Spfsmooth **C** - _x_ - f.-a.= _[∼]_ **D** [�] arithmetic0. See [Bos20surface, §10.6.1]over
a number field, and § 6.4.1.1 in _loc._ _cit._ for this construction _V_ ( _φ_ ), which also

[�]
comes with a distinguished nonconstant regular function ( _ι, φ_ ) : _V_ [�] ( _φ_ ) _→_ **A** [1] **Z** [on the]



over **Z**, where _x_ _�→_ _φ_ defines an isomorphism **C** _x_

                           -                           


comes with a distinguished nonconstant regular function ( _ι, φ_ ) : _V_ [�] ( _φ_ ) _→_ **AZ** [on the]

f.-a. arithmetic surface; cf [BC22, §7.1.1.1]. Here, _ι_ : Spf **Z** - _x_ - _�→_ Spec **Z** [ _x_ ] = **A** [1] **Z**



is the natural formal immersion. In the setting of [BC22�, §�7.2.1], the Arakelov **Z**
divisor ([0] _, φ∗_ (log [+] _|z|_ _[−]_ [1] )) is the direct image of ([0] _,_ log [+] _|z|_ _[−]_ [1] ) by the morphism
( _ι, φ_ ) : _V_ [�] ( _φ_ ) _→_ **A** [1] **Z** [,] [where] [the] [pushforward] [map] _[φ][∗]_ [on] [Green] [functions] [is] [defined]



( _ι, φ_ ) : _V_ [�] ( _φ_ ) _→_ **AZ** [,] [where] [the] [pushforward] [map] _[φ][∗]_ [on] [Green] [functions] [is] [defined]

in [BC22, §3.4.2.1]. By [BC22, Corollary 4.4.2(ii)], this pushforward map preserves
_C_ [b∆] regularity of Green functions, which is essential for having a well-behaved arithmetic intersection theory. The explicit formula of the Hermitian metric associated
to _φ∗_ (log [+] _|z|_ _[−]_ [1] ) is given in [BC22, §5.1.2]. _△_


7.3.3. _Direct images and arithmetic Hilbert–Samuel._ Fix a smooth probability mea
~~_√_~~

sure _ν_ on **P** [1] ( **C** ), for instance the Fubini–Study form _ω_ FS = 2 _−π_ 1 (1+ _dz|∧zd|_ [2] _z_ ¯) [2] [; the choice]

of _ν_ is immaterial to the proof. As in [BC22, § 6], the Hermitian metric on _L_ combines with fiberwise integration over the manifold _X_ ( **C** ) to define a Euclidean lattice
structure on the **Z** -module Γ( _X_ _, L_ _[⊗][D]_ ). Explicitly, we norm _s ∈_ Γ( _X_ _, L_ _[⊗][D]_ ) by



~~_√_~~

_−_ 1



2 _−π_ 1 (1+ _dz|∧zd|_ [2] _z_ ¯) [2] [; the choice]



_∥s∥_ :=





 

_X_ ( **C** )



_∥s_ ~~_∥_~~ [2]

_L_ _[ν.]_



Following [BC22, § 6.1.2.2], we denote by Γ _L_ 2




_X_ _, ν_ ; _L_



~~_⊗_~~ _D_ [�]



Following [BC22, § 6.1.2.2], we denote by Γ _L_ 2 _X_ _, ν_ ; _L_ this Euclidean lattice.

Up to the integration metric weight _ν_, in a _D_ _→∞_ asymptotic sense, this is
essentially the zeroth direct image of _L_ = _O_ (1) _φ_ under the structure morphism

_V_ �( _φ_ ) _→_ Spec **Z** . As in [BC22, §8, Theorem 8.2.5], we can express the arithmetic
Hilbert–Samuel formula on the arithmetic surface _X_ = **P** [1] **Z** [into] [the] [form]



_V_ �( _φ_ ) _→_ Spec **Z** . As in [BC22, §8, Theorem 8.2.5], we can express the arithmetic
Hilbert–Samuel formula on the arithmetic surface _X_ = **P** [1] [into] [the] [form]



= [1] (7.3.4)

2 [(] _[L · L]_ [)] _[D]_ [2][ +] _[ o]_ [(] _[D]_ [2][)] _[.]_



deg Γ� _L_ 2




- _⊗D_ [�]
_X_ _, ν_ ; _L_



When the Hermitian metric in _L_ = _O_ (1) is smooth, this formula is due to Zhang

[Zha95, Theorem 1.4] with an additional input by Bost in comparing two Hermitian metrics in the proof of [Bos20, Theorem 10.3.2]. Zhang’s theorem is a refinement to (non-pointwise-strict) semipositive curvature (Chern form) _c_ 1( _L, ∥· ∥_ ) _≥_ 0
of the work of Gillet–Soul´e [GS92] and Bismut–Vasserot [BV89]; see also Abbes–
Bouche [AB95] for an outline of a more direct approach. Following the idea in

[Bos99, §5] and [BC22, §§3–4] to separate the Green function into a smooth Green
function and a _C_ [b∆] function, the same arithmetic Hilbert–Samuel formula holds for
ample line bundles with _C_ [b∆] Hermitian metrics of pointwise non-negative Chern
form (as defined in [BC22, § 4.2.1.2]), and so the formula is also valid in our setting.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 99


In terms of _φ_, Bost and Charles [BC22, Theorem 5.4.1 and Proposition 5.4.2]
provide the following formula for the self-intersection number:



��

_[T]_ [�][(1] _[, φ]_ [)] _[.]_
**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[ µ]_ [Haar][(] _[w]_ [) =]



( _L · L_ ) =




- _O_ (1) _φ · O_ (1) _φ_ =



(7.3.5)
We will review their computation in our mild generalization in Lemma 7.4.5
further down.


_Proof_ _of_ _Theorem_ _7.0.1._ Note that the choice of **b** is not unique; we may permute
the columns of **b** without changing the form of the _fi_ . Therefore, after a suitable
permutation of the columns, we may assume _u_ 1 _≤_ _u_ 2 _≤_ _. . ._ _≤_ _ur_ . _We_ _keep_ _this_
_convention_ _for_ _all_ _the_ _proofs_ _in_ _§_ _7._

For _D_ _∈_ **N**, we take for our evaluation module the following free **Z** -module of
rank _m_ ( _D_ + 1):



_uh_ +1



_i_ = _uh_ +1



_ED_ :=



_r_



_h_ =0




[1 _, . . ., ξD_ ] _[e][i]_

(7.3.6)

[1 _, . . ., yh_ +1 _D_ ] _· · ·_ [1 _, . . ., yrD_ ] _[f][i][ ·]_ **[ Z]** [[1] _[/x]_ []] _[≤][D][,]_



where _u_ 0 := 0 _, ur_ +1 := _m_, _ξ_ _∈_ [0 _, m_ ] and _yh_ _∈_ [0 _, bhm_ ] _⊂_ **R** are auxiliary parameters
to be optimized in the proof. Note that the indexing of _ED_ in equation (7.3.6)
differs slightly from the notation of § 2.13.1; the difference amounts to considering
polynomials of degree _<_ _D_ rather than _≤_ _D_ . We use this normalization - which
asymptotically makes no difference and so is ultimately an aesthetic choice - so
that we can talk below about sections of _L_ _[⊗][D]_ rather than _L_ _[⊗]_ [(] _[D][−]_ [1)] .

To endow _ED_ with a Euclidean norm, we take the orthogonal direct sum (7.3.6)
of the lattices




[1 _, . . ., ξD_ ] _[e][i]_

_[⊂]_ [Γ]

[1 _, . . ., yh_ +1 _D_ ] _· · ·_ [1 _, . . ., yrD_ ] **[Z]** [[1] _[/x]_ []] _[≤][D]_




- _X_ _, L_ _[⊗][D]_ [�]



**R** _[,]_



with each of these summands inheriting the norm induced from _O_ (1) _φ_ = _L_ . We
shall denote this Euclidean lattice by _ED_ .

By (7.3.4) and (7.3.5), we have




_m_


2



��



(7.3.7)




- _m_

 

_i_ =1



_r_

- _uhyh −_ _ξ_


_h_ =1



deg� _ED_ =


=




- _O_ (1) _φ.O_ (1) _φ_ +



_ei_



_ei_



_D_ [2] + _o_ ( _D_ [2] )



_D_ [2] + _o_ ( _D_ [2] ) _._




_m_

2 _T_ �(1 _, φ_ ) +



_r_



_h_ =1



_uhyh −_ _ξ_ - - _[m]_


_i_ =1




- [�]



Let _X_ denote _X_ **Q** = **P** [1] **Q** [.] [We] [identify] [Spf] **[ Q]** [�] _[x]_ [�] [=] _X_ [�] 0 as the formal completion

of _X_ at its closed subscheme 0. This designates _fi_ ( _x_ ) _∈_ Γ( _X_ [�] 0 _, O_ - _X_ 0 [),] [for] _[i]_ [=]

1 _, . . ., m_ . Let Γ( _X_ [�] 0 _, L_ _[⊗][D]_ ) denote the global sections of _L_ _[⊗][D]_ _|X_ �0 [; these get identified]
with

Γ( _X_ [�] 0 _, L_ _[⊗][D]_ ) = _x_ _[−][D]_ **Q**            - **x**            - =: _F_ **Q** _._

(Here, _x_ _[−][D]_ **Q** **x** denotes the **Q** -vector space generated by _x_ _[k]_, where _k_ _≥−D_ .)

        -        Thus _fi_ Γ( _X_ _, L_ _[⊗][D]_ ) _⊂_ Γ( _X_ [�] 0 _, L_ _[⊗][D]_ ), and we have the evaluation map



_ψD_ : _ED ⊗_ **Z Q** _�→_ _F_ **Q** _,_ ( _Qi_ )1 _≤i≤m_ _�→_



_m_



_i_ =1



_fiQi,_ (7.3.8)


100 F. CALEGARI, V. DIMITROV, AND Y. TANG


where _Qi_ _∈_ Γ( _X_ _, L_ _[⊗][D]_ ) **Q** . It is an injective homomorphism due to our assumed
**Q** ( _x_ )-linear independence of the formal functions _fi_ ( _x_ ).

We filter _F_ by the _x_ = 0 vanishing order of the formal sections of _L_ _[⊗][D]_ _|X_ �0 [:]



_F_ **Q** = _F_ **Q** [(0)]



**Q** [(0)] _⊇_ _F_ **Q** [(1)]



**Q** [(1)] _⊇· · · ⊇_ _F_ **Q** [(] _[n]_ [)]



**Q** _⊇· · ·_ _._



**Q** [(] _[n]_ [)] = Span **Q** _{x_ _[k][−][D]_ _| k_ _≥_ _n}_ . The graded piece _F_ **Q** [(] _[n]_ [)]



Concretely, _F_ [(] _[n]_ [)]



**Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]



Concretely, _F_ **Q** = Span **Q** _{x_ _| k_ _≥_ _n}_ . The graded piece _F_ **Q** _[/F]_ **Q** is a one

dimensional **Q** -vector space generated by the image of _x_ _[n][−][D]_ under the quotient
map. We take the Euclidean lattice structure on _F_ **Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)] given by the free

rank one **Z** -module generated by the image of _x_ _[n][−][D]_ and the Euclidean norm with
_∥x_ _[n][−][D]_ _∥_ = 1. Note that these Euclidean lattice structures on graded piece are all
induced from the free **Z** -module _F_ = _x_ _[−][D]_ **Z** _x_ and the Euclidean norm on _x_ _[−][D]_ **R** [ _x_ ]
that has _{x_ _[n]_ _}n∈_ **Z** _≥−D_ for an orthonormal basis.� 
As in § 7.2.11, we use _ED_ [(] _[n]_ [)] := _ψD_ _[−]_ [1]  - _F_ **Q** [(] _[n]_ [)]  - _∩_ _ED_ to denote the preimage of _F_ **Q** [(] _[n]_ [)]

in _ED_ under _ψD_ . For each _n ∈_ **N**, the evaluation map (7.3.8) induces an injective
homomorphism



**Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]




- _∩_ _ED_ to denote the preimage of _F_ **Q** [(] _[n]_ [)]



As in § 7.2.11, we use _E_ [(] _[n]_ [)]



_D_



_D_ [(] _[n]_ [)] := _ψD_ _[−]_ [1]




- _F_ [(] _[n]_ [)]



**Q**



_ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] : _ED_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_ [(] _[n]_ [+1)] _�→_ _F_ **Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]



**Q** _._




_E_ [(] _[n]_ [)]



_D_



In particular, as in (3.1.4), we have rank



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]




_∈{_ 0 _,_ 1 _}_ . Let




_E_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_



_VD_ :=




_n ∈_ **N** _|_ rank




- = 1 _._




= 1



We have # _VD_ = rank _ED_ = _m_ ( _D_ + 1).



We now provide upper bounds on the evaluation heights _h∞_ ( _ψ_ [(] _[n]_ [)]



We now provide upper bounds on the evaluation heights _h∞_ ( _ψD_ [) and] _[ h]_ [fin][(] _[ψ]_ _D_ [),]

where _h_ fin( _ψD_ [(] **[n]** [)][) :=][ �] _v∈M_ **Q** _,v_ ∤ _∞_ _[h][v]_ [(] _[ψ]_ _D_ [(] **[n]** [)][).]

The archimedean evaluation height bound stems from the work of Bost and
Bost–Charles:



_v∈M_ **Q** _,v_ ∤ _∞_ _[h][v]_ [(] _[ψ]_ _D_ [(] **[n]** [)]



_D_ [(] _[n]_ [)][) and] _[ h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



_D_ [) :=][ �]




_D_ + _o_ ( _D_ ) _._ (7.3.9)



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +]



_h∞_ ( _ψ_ [(] _[n]_ [)]




_O_ (1) _φ · O_ (1) _φ_



The proof details for our specific setting are in either § 7.4 (Lemma 7.4.1, specializing to _r_ = 1) or in § 8.2.11) (specializing to _d_ = 1), where respectively we will
need a refinement of this estimate to incorporate convexity and handle the high
dimensional setup. For the original source we refer to the two paragraphs following
Theorem 8.2.2 on page 127 in [BC22], which in turn summarize the relevant sections of [Bos20]. The specific bound is essentially [Bos20, §10.5.5, Theorem 10.5.3,
Corollary 10.5.4].

Next we estimate _h_ fin( _ψD_ [(] _[n]_ [)][).] [For] [each] [prime] _[p]_ [,] [by] [the] [definition] [of] _[h][p]_ [,] [our] [task]

is to consider an arbitrary element ( _Qi_ )1 _≤i≤m_ _∈_ _ED_ [(] _[n]_ [)] ∖ _ED_ [(] _[n]_ [+1)], and to provide an



Next we estimate _h_ fin( _ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] ∖ _ED_ [(] _[n]_ [+1)]



is to consider an arbitrary element ( _Qi_ )1 _≤i≤m_ _∈_ _ED_ ∖ _ED_, and to provide an

upper bound on log _|cn|p_, where _cn_ denotes the (leading order _n_ ) coefficient of _x_ _[n]_

in [�] _i_ _[m]_ =1 _[f][i][Q][i]_ [=] _[ c][n][x][n]_ [ +] _[ . . .]_ [.]

Recall the notation of the indices cutoffs _uj_ _∈{_ 0 _,_ 1 _, . . ., m}_, for 1 _≤_ _j_ _≤_ _r_, from
the statement of Theorem 6.0.2. Let _hi_ be the index in _{_ 0 _,_ 1 _, . . ., r}_ defined by
_uhi_ _< i ≤_ _uhi_ +1. The ultrametric triangle inequality for _| · |p_ directly gives



in [�] _i_ _[m]_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 101



log _|cn|p_

log _p_


_≤_ max
1 _≤i≤m_
0 _≤k≤_ min _{n−_ 1 _,D}_






 [val] _[p]_



_j_ =1




- ( _n −_ _k_ ) _[e][i]_

[1 _, . . ., ξD_ ] _[e][i]_










_hi_







[1 _, . . ., yjD_ ] + val _p_




- [] 







[1 _, . . ., bj_ ( _n −_ _k_ )] _·_



_r_





- [max _{n −_ _D,_ 1 _}, . . ., n_ ]

[1 _, . . ., ξD_ ]



_≤_




- _r_ 
 - val _p_ ([1 _, . . ., bh_ max _{n,_ ( _yh/bh_ ) _D}_ ])


_h_ =1



+



_j_ = _hi_ +1


- max val _p_
1 _≤i≤m_ _[e][i]_




_._



(7.3.10)
Note that for _n_ [1] _[/]_ [2] _< p ≤_ _ξD_ we have val _p_ ([max _{n −_ _D,_ 1 _}, . . ., n_ ] _/_ [1 _, . . ., ξD_ ]) _≤_ 0.
Since all terms under the _p_ -adic valuation in (7.3.10) are independent of _p_, the prime
number theorem gives



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_


_≤_



_r_



_h_ =1



_r_



_h_ =1



_bh_ max _{n,_ ( _yh/bh_ ) _D}_



log([1 _, . . ., bh_ max _{n,_ ( _yh/bh_ ) _D}_ ])



val _p_ ([max _{n −_ _D,_ 1 _}, . . ., n_ ]) log _p_ + _o_ ( _n_ )


log _p_ + _o_ ( _n_ + _D_ ) _._



+




- max  1 _≤i≤m_ _[e][i]_

_p>_ max _{n_ [1] _[/]_ [2] _,ξD}_



_p>_ max _{n_ [1] _[/]_ [2] _,ξD},_
_p|_ [max _{n−D,_ 1 _},...,n_ ]



+




max
1 _≤i≤m_ _[e][i]_





  


By Lemma 5.0.4, we have for _n ≥_ max _{ξ,_ 1 _}D_










_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_


+


+




max
1 _≤i≤m_ _[e][i]_



_r_

- _bh_ max _{n,_ ( _yh/bh_ ) _D}_ + _o_ ( _n_ + _D_ );


_h_ =1





- []



 _D_



_⌊_ ( _n/D−_ 1) _/_ max(1 _,ξ_ ) _⌋_

 - 1 _/j_


_j_ =1



(7.3.11)




- _n_
_⌊_ ( _n/D_ + ( _ξ −_ 1) [+] ) _/_ max(1 _, ξ_ ) _⌋_ _[−]_ _[ξD]_



�+ [�]



Again by Lemma 5.0.4 (taking _k_ = _n −_ 1), we have for min _{ξ,_ 1 _}D_ _≤_ _n < D_




( _n −_ _ξD_ ) [+]



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_


+




max
1 _≤i≤m_ _[e][i]_



_r_

- _bh_ max _{n,_ ( _yh/bh_ ) _D}_ + _o_ ( _n_ + _D_ );


_h_ =1



(7.3.12)



for _n < ξD_ the estimate is just



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_



_r_



_h_ =1



_bh_ max _{n,_ ( _yh/bh_ ) _D}_ + _o_ ( _n_ ) + _o_ ( _D_ ) _._ (7.3.13)



Andr´e’s Corollary 2.6.1, proved in Appendix B but also in the self-contained
Lemma 7.3.17 below, permits us to apply the Chudnovsky–Osgood Theorem 3.2.13


102 F. CALEGARI, V. DIMITROV, AND Y. TANG



on functional bad approximability. In the _D_ _→∞_ asymptotic, by the continuity of
_v_ _�→_ _I_ _[v]_ [(] _[w]_ [),] [this] [entails] [the] [total] [evaluation] [height] [upper] [bounds]



_Iu_ [(] _[w]_ [),] [this] [entails] [the] [total] [evaluation] [height] [upper] [bounds]


     -      
- [(] _[n]_ [)] _[m]_ [2] _[′]_ [2]



_h∞_ ( _ψ_ [(] _[n]_ [)]



_D_ [)] _[ ≤]_





_−_ _[m]_ [2]




[2]  
_D_ [2] + _o_ ( _D_ [2] ) _._ (7.3.14)
2 [log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ m]_ [(] _[O]_ [(1)] _[ · O]_ [(1))]



_n∈VD_



and




_n∈VD_



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_


=







_r_



_h_ =1



_bh_




- _m_



��
max
1 _≤i≤m_ _[e][i]_


��
max
1 _≤i≤m_ _[e][i]_




_Iξ_ _[m]_ [(] _[ξ]_ [) +]




_I_ _[m]_




_I_ _[m]_



_ξ_ _[m]_ [(] _[ξ]_ [) +] [1]



_D_ [2] + _o_ ( _D_ [2] )



max _{s, yh/bh} ds_
0



_r_



_h_ =1



_yh_ [2] _[/b][h]_



��



2



_D_ [2] + _o_ ( _D_ [2] ) _._





_σmm_ [2] +



_y_ [2]



(7.3.15)
Let us give more details on how to obtain (7.3.15) using Theorem 3.2.13; the
verbatim reasoning applies also to (7.3.14) and to other similar evaluation height
estimates in the rest of the section. Firstly, Lemma 7.3.17 and our standing assumptions in Theorem 7.0.1 imply that _f_ 1 _, . . ., fm_ are holonomic functions. Let _ε_ and
_C_ ( _ε_ ) be as in the statement of Theorem 3.2.13. Throughout this section, the evaluation heights _h∞_ ( _ψD_ [(] _[n]_ [)][)] [and] _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)][)] [get] [asymptotically] [upper-estimated] [with]

_o_ ( _D_ + _n_ ) implicit error terms, and with certain explicit nonnegative main terms
that are, in all cases, certainly _≥−C_ _[′]_ _D_, uniformly in _D_ _≫_ 1 and _ε_ ; in these estimates, _C_ _[′]_ as well as the decay rates in the _o_ ( _D_ + _n_ ) of the error terms only depend
on _m, {fi}_, and _φ_ . (For the _h_ fin( _ψD_ [(] _[n]_ [)][)] [situation] [under] [current] [highlight,] [we] [may] [of]

course simply take _C_ _[′]_ = 0; we keep _C_ _[′]_ to illustrate how the argument in the other
situations.) For any _ε >_ 0, Theorem 3.2.13 gives _VD_ _⊂_ [0 _,_ ( _m_ + _ε_ )( _D_ +1)+ _C_ ( _ε_ )] with
# _VD_ = _m_ ( _D_ + 1). Thus the total evaluation height [�] _n∈VD_ _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)][)] [is] [majorized]



_D_ [(] _[n]_ [)][)] [and] _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



_n∈VD_ _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



# _VD_ = _m_ ( _D_ + 1). Thus the total evaluation height [�] _n∈VD_ _[h]_ [fin][(] _[ψ]_ _D_ [)] [is] [majorized]

by the 0 _≤_ _n ≤_ ( _m_ + _ε_ )( _D_ +1)+ _C_ ( _ε_ ) sum of (7.3.11), resp. (7.3.12), (7.3.13), minus
the overcount of at most _ε_ ( _D_ +1)+ _C_ ( _ε_ ) terms, to all of which we apply the _≥−C_ _[′]_ _D_
lower bound to compensate. In the situation at hand, we get asymptotically






_n∈VD_



_h_ fin( _ψD_ [(] _[n]_ [)][)]



��
max
1 _≤i≤m_ _[e][i]_







_r_



_h_ =1



_bh_




- _m_ + _ε_ + _C_ ( _ε_ ) _/D_



_≤_




_Iξ_ _[m]_ [+] _[ε]_ [+] _[C]_ [(] _[ε]_ [)] _[/D]_ ( _ξ_ ) +




_I_ _[m]_ [+] _[ε]_ [+] _[C]_ [(] _[ε]_ [)] _[/D]_



_D_ [2]



max _{s, yh/bh} ds_
0



+ _C_ _[′]_ _D_ ( _ε_ ( _D_ + 1) + _C_ ( _ε_ )) + _o_ ( _D_ [2] ) _._


By the continuity of _Iu_ _[v]_ [(] _[w]_ [)] [in] _[v]_ [,] [we] [derive] [with] [an] [arbitrary] _[ε]_ _[>]_ [0] [the] [upper]

estimate




_Iξ_ _[m]_ [+] _[ε]_ ( _ξ_ ) +




_I_ _[m]_ [+] _[ε]_












_[h]_ [fin][(] _[ψ]_ _D_ [)]

_≤_
_D_ [2]



��
max
1 _≤i≤m_ _[e][i]_



_r_



_h_ =1



_bh_




- _m_ + _ε_



+ _C_ _[′]_ _ε._



lim
_D→∞_



_n∈VD_ _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



max _{s, yh/bh} ds_
0



As the left-hand side is independent of the choice of _ε_ in Theorem 3.2.13, we can
let _ε →_ 0 and obtain




max
1 _≤i≤m_ _[e][i]_




_Iξ_ _[m]_ [(] _[ξ]_ [) +]




_I_ _[m]_








_[h]_ [fin][(] _[ψ]_ _D_ [)]

_≤_
_D_ [2]



_r_



_h_ =1



_bh_




- _m_

max _{s, yh/bh} ds._
0



lim
_D→∞_



_n∈VD_ _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



This is exactly (7.3.15).


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 103


Now Bost’s slopes inequality (7.2.14) reads, in our situation:






_n∈VD_



_h∞_ ( _ψD_ [(] _[n]_ [)][) +]



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[.]_ (7.3.16)



deg� _ED_ _≤_






_n∈VD_



Combining the upper bounds (7.3.7), (7.3.14), and (7.3.15), and picking out
the coefficients of the leading _D_ [2] of the _D_ _→∞_ asymptotic, we derive by Bost’s
inequality (7.2.14) the upper bound




- _m_

 

_i_ =1


 


_ei_








_I_ _[m]_







(log _|φ_ _[′]_ (0) _| −_ _σm_ ) _m_ [2] _≤_ _m_




- _O_ (1) _φ · O_ (1) _φ_ + 2





_ξ_



+




max
1 _≤i≤m_ _[e][i]_



_ξ_ [(] _[ξ]_ [)]



_r_



_h_ =1



+




- _r_

 

_h_ =1



_yh_ [2] _[/b][h]_ _[−]_ [2]



_uhyh_



_._



The quadratic form [�] _h_ _[r]_



_h_ [2] _[/b][h]_ _[−]_ [2][ �] _[r]_ _h_



_h_ =1 _[y]_ _h_ [2]



The quadratic form [�] _h_ =1 _[y]_ _h_ _[/b][h]_ _[−]_ [2][ �] _h_ =1 _[u][h][y][h]_ [reaches] [its] [minimum] [when] _[y][h]_ [=]

_uhbh_ for all 1 _≤_ _h ≤_ _r_, and thus with (7.3.5) we obtained the desired bound. 


**Lemma** **7.3.17.** _If_ log _|φ_ _[′]_ (0) _| > σm,_ _then_ _all_ _the_ _fi_ _are_ _holonomic._


(See also Corollary 2.6.1 and its proof in Appendix B.)



_Proof._ Applying the differential operator - _x_ _dx_ _[d]_ - _ei_ to remove the terms _nei_ from the

denominators of the coefficients of _fi_, we may and do assume - with no loss of
generality for the goal of proving the present lemma - that **e** = **0** . The following
then is the familiar calculation as in Appendix B, which in effect gives another
proof of (B.0.1), now in the framework of Bost’s slopes inequality. For our concrete
purposes here, we need for every _i_ to construct a **Q** ( _x_ )-linear dependency among
the derivatives _fi, fi_ _[′][, f]_ _i_ _[ ′′][, . . .]_ [.] Suppose to the contrary that all those derivatives




- _x_ _[d]_



_Proof._ Applying the differential operator



_dx_



_i_ _[′][, f]_ _i_ _[ ′′]_



the derivatives _fi, fi_ _[, f]_ _i_ _[ ′′][, . . .]_ [.] Suppose to the contrary that all those derivatives

are **Q** ( _x_ )-linearly independent. With an arbitrary _m_ _[′]_ _∈_ **N**, we apply a stripped
down form of the main argument of the present section, now to the rank-( _m_ _[′]_ +1) _D_
evaluation module



_ED_ =



_m_ _[′]_




_fi_ [(] _[j]_ [)] **Z** [ _x_ ] _<D,_



_f_ [(] _[j]_ [)]



_j_ =0

equipped with the Euclidean norm in which _{fi_ [(] _[j]_ [)] _x_ _[k]_ _}_ is an orthonormal basis of

_ED ⊗_ **Z R** .

Then deg ( [�] _ED_ ) = 0, and for any _n ∈VD_, we have by the Poisson–Jensen formula
(see for instance [29] [CDT21, § 2.4]),



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_






**T**



log [+] _|φ_ ( _z_ ) _| µ_ Haar( _z_ ) + _o_ ( _n_ + _D_ )



and by the prime number theorem,

_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_ _[σ][m][n]_ [ +] _[ o]_ [(] _[n]_ [)] _[.]_


29We take _d_ = 1 and _p_ ( _x_ ) = _x_ in [CDT21]. There is a minor difference with the assumptions in

[CDT21]: we supposed there _fi_ ( _φ_ ( _z_ )) to be holomorphic on _|z| ≤_ 1, whereas here we only assume
that _fi_ ( _φ_ ( _z_ )) are meromorphic on _|z|_ _<_ 1. For all our estimates on archimedean heights in § 7,
this difference is insignificant up to the error term of _o_ ( _n_ + _D_ ). The point is that for any _ε >_ 0, we
have _fi_ ( _φ_ ((1 _−_ _ε_ ) _z_ )) meromorphic on _|z| ≤_ 1. There are at most finitely many meromorphic poles
of all _fi_ ( _φ_ ((1 _−_ _ε_ ) _z_ )) in some neighborhood of **D**, and we may take a polynomial _h_ ( _z_ ) _∈_ **C** [ _z_ ] with
_h_ (0) = 1 and such that _h_ ( _z_ ) _fi_ ( _φ_ ((1 _−_ _ε_ ) _z_ )) are all holomorphic on a neighborhood of _|z| ≤_ 1. We
observe that replacing all _fi_ ( _φ_ ( _z_ )) by _h_ ( _z_ ) _fi_ ( _φ_ ((1 _−_ _ε_ ) _z_ )) yields the same archimedean estimate
once we let _ε →_ 0 at the end. See the proof of Lemma 7.4.1 for details.


104 F. CALEGARI, V. DIMITROV, AND Y. TANG


Fix an _ϵ_ _>_ 0 with log _|φ_ _[′]_ (0) _|_ _>_ _σm_ + _ϵ_ . Then there is an _N_ 0 _∈_ **N** such that, for
all _n ≥_ _N_ 0, we have



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_






**T**



log [+] _|φ_ ( _z_ ) _| µ_ Haar( _z_ ) + ( _ϵ/_ 2) _n_ + _o_ ( _D_ );



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_ [(] _[σ][m]_ [ +] _[ ϵ/]_ [2)] _[n.]_



Hence, for all _n ∈_ **N**,


_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_






**T**



log [+] _|φ_ ( _z_ ) _| µ_ Haar( _z_ ) + ( _ϵ/_ 2) _n_ + _o_ ( _D_ );



_h_ fin( _ψD_ [(] _[n]_ [)][)] _[ ≤]_ [(] _[σ][m]_ [ +] _[ ϵ/]_ [2)] _[n]_ [ +] _[ o]_ [(] _[D]_ [)] _[.]_

By the slopes inequality (7.2.14) and log _|φ_ _[′]_ (0) _| > σm_ + _ϵ_, it ensues that



_D_ [(] _[n]_ [+1)] ) _· h_ ( _ψD_ [(] _[n]_ [)]



_D_ [) =]



0 = deg ( [�] _ED_ ) _≤_



_∞_



_n_ =0



rank( _E_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]






_n∈VD_



_h_ ( _ψD_ [(] _[n]_ [)][)]



_h_ ( _ψ_ [(] _[n]_ [)]



��


_n∈VD_










**T**



log [+] _|φ_ ( _z_ ) _|µ_ Haar( _z_ ) + _o_ ( _D_ [2] )



_≤−_


_≤−_



_n_



(log _|φ_ _[′]_ (0) _| −_ _σm −_ _ϵ_ ) + ( _m_ _[′]_ + 1) _D_ [2]










( _m_ _[′]_ +1) _D−_ 1

 - _n_


_n_ =0





log [+] _|φ_ ( _z_ ) _|µ_ Haar( _z_ ) + _o_ ( _D_ [2] )

**T**





 (log _|φ_ _[′]_ (0) _| −_ _σm −_ _ϵ_ ) + ( _m_ _[′]_ + 1) _D_ [2]



�( _m′_ + 1) _D_

= _−_

2



�( _m′_ + 1) _D_

2






**T**




(log _|φ_ _[′]_ (0) _| −_ _σm −_ _ϵ_ ) + ( _m_ _[′]_ + 1) _D_ [2]



log [+] _|φ_ ( _z_ ) _|µ_ Haar( _z_ ) + _o_ ( _D_ [2] )



(7.3.18)
Comparing the leading asymptotic order _D_ [2] coefficients and then letting _ϵ →_ 0, we
have



_< ∞,_



**T** [log][+] _[|][φ]_ [(] _[z]_ [)] _[|][µ]_ [Haar][(] _[z]_ [)]



_m_ _[′]_ + 1 _≤_ [2]







log _|φ_ _[′]_ (0) _| −_ _σm_



contrary to our assumption that _m_ _[′]_ could be arbitrarily large. 

**Example** **7.3.19.** For the case (see § 13)



�t



**b** :=




- 0 2 2 2 2 2 2 2 2 2 2 2 2 2
0 0 0 2 2 2 2 2 2 2 2 2 2 2



of relevance to the proof of Theorem A, we compute



_τ_ _[♭]_ ( **b** ) = (2 + 2) _−_ [2] _[ ·]_ [ 1][2][ + 2] _[ ·]_ [ 3][2]



49 _[.]_




_[ ·]_ [ 3]

= [191]
14 [2] 49



**Example** **7.3.20.** For the case (see § 14.5)



�t



**b** :=




- 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
0 0 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2



of relevance to the proof of Theorem C, we also compute



_τ_ _[♭]_ ( **b** ) = (2 + 2) _−_ [2] _[ ·]_ [ 1][2][ + 2] _[ ·]_ [ 3][2]



289 _[.]_




_[ ·]_ [ 3]

= [1136]
17 [2] 289


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 105


7.4. **The convexity enhancement of the Bost–Charles bound.** We follow the
same outline as in § 7.3, working with the same evaluation module _ED_ and using
the same non-archimedean evaluation heights estimate. The improvement is from
the optimal use of the dilated maps _φr_ ( _z_ ) := _φ_ ( _rz_ ) at the step of the archimedean
evaluation height estimate.

In order to estimate _ψD_ [(] _[n]_ [)] at the vanishing filtration jumps _n ∈VD_, we consider

_Qi_ _∈_ **Z** [ _x_ _[−]_ [1] ] _≤D_ = Γ( **P** [1] **Z** _[,][ O]_ [(] _[D]_ [))] [such] [that] _[s]_ [:=] [�] _i_ _[m]_ =1 _[f][i][Q][i]_ [=] _[c][n][x][n]_ [ +] _[ . . .]_ [has] [exact]



In order to estimate _ψ_ [(] _[n]_ [)]



_Qi_ _∈_ **Z** [ _x_ _[−]_ [1] ] _≤D_ = Γ( **P** [1] **Z** _[,][ O]_ [(] _[D]_ [))] [such] [that] _[s]_ [:=] [�] _i_ _[m]_ =1 _[f][i][Q][i]_ [=] _[c][n][x][n]_ [ +] _[ . . .]_ [has] [exact]

vanishing order _n_ at _x_ = 0. We can view _s_ as a formal section of _O_ ( _D_ ), and then
_s_ ( _x_ ) _· x_ _[D]_ is canonically a formal function. Recall that we have endowed _ED_ with
a Euclidean norm induced by the Hermitian line bundle _L_ = _O_ (1), on which the
Hermitian metric is induced by _φ∗_ log [+] _|z|_ _[−]_ [1] . By extension, we define _Lr_ to be the
line bundle _O_ (1) equipped with the Hermitian metric induced from ( _φr_ ) _∗_ log [+] _|z|_ _[−]_ [1] .
Explicitly:




[1] **Z** _[,][ O]_ [(] _[D]_ [))] [such] [that] _[s]_ [:=] [�] _i_ _[m]_




 

_z∈φ_ _[−]_ _r_ [1] ( _y_ )




 

_z∈D_ (0 _,r_ ) _, φ_ ( _z_ )= _y_






 =




[1]
log [+]

_|z|_



_∥_ **1** ( _y_ ) ~~_∥_~~ _Lr_ := exp






 _−_



_|z/r|._



As a generalization of (7.3.9), we have the following archimedean evaluation
height estimate in which we can take the optimal radius parameter _r_ = _r_ ( _n_ ):


**Lemma** **7.4.1.** _For_ _any_ 0 _< r_ _≤_ 1 _,_ _we_ _have_



_h∞_ ( _ψ_ [(] _[n]_ [)]



_r_ [(0)] _[|]_ [ +] _[ D]_ [(] _[L · L][r]_ [) +] _[ o]_ [(] _[D]_ [)] _[.]_



_D_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_



_Proof._ We assumed the functions _φ_ _[∗]_ _fi_ ( _z_ ) = _fi_ ( _φ_ ( _z_ )) to be meromorphic on _|z| <_ 1.
Let us firstly remark that we can reduce the proof to the stronger assumption that
_φ_ _[∗]_ _fi_ _∈M_ ( **D** ), namely that _fi_ ( _φ_ ( _z_ )) is meromorphic on an open neighborhood of
_|z|_ _≤_ 1, for all 1 _≤_ _i_ _≤_ _m_ . Indeed, in the following proof, for _r_ _<_ 1, we only
use the assumption that the _φ_ _[∗]_ _fi_ are meromorphic on an open neighborhood of
_|z|_ _≤_ _r_ ; therefore we only need to discuss the reduction step for _r_ = 1. Of course
this particular _r_ = 1 case is indeed the estimate by Bost and Charles recalled in
(7.3.9). Nevertheless, we spell out a limit argument for deducing the _r_ = 1 case
from the _r_ _<_ 1 case, for the same reduction can be applied in the proofs in §§ 7–8
to allow us to assume _φ_ _[∗]_ _fi_ _∈M_ ( **D** ). Note that

lim _r_ [(0)] _[|]_ [ = log] _[ |][φ][′]_ [(0)] _[|][,]_ lim [=] _[ L · L][.]_
_r→_ 1 [log] _[ |][φ][′]_ _r→_ 1 _[L · L][r]_

Therefore, the _r_ _→_ 1 _[−]_ limit of the inequality on _h∞_ ( _ψD_ [(] _[n]_ [)][)] [gives]



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_ [(] _[L · L]_ [) +] _[ o]_ [(] _[n]_ [ +] _[ D]_ [)] _[.]_


This gives the desired inequality with _r_ = 1 since _o_ ( _n_ + _D_ ) = _o_ ( _D_ ) by Theorem 3.2.13 and Lemma 7.3.17.

And so we start from the meromorphy _φ_ _[∗]_ _fi_ _∈M_ ( **D** ) of all pullbacks. Choose and
fix a holomorphic function _h ∈O_ ( **D** ) such that _h_ (0) = 1 and all _h_ _·_ _φ_ _[∗]_ _fi_ _∈_ _O_ ( **D** ) are
holomorphic. We follow the notation _hr_ ( _z_ ) := _h_ ( _rz_ ) for _r_ _∈_ (0 _,_ 1] and _z_ _∈_ **D** . Then,
for any _s_ = [�] _i_ _[m]_ =1 _[f][i][Q][i]_ [=] _[c][n][x][n]_ [+] _[ . . .]_ [as] [above,] _[z][−][n][h][r]_ [(] _[z]_ [)] _[ ·][ φ][∗]_ _r_ - _s_ ( _x_ ) _· x_ _[D]_ [�] _∈O_ ( **D** )




_[m]_ _i_ =1 _[f][i][Q][i]_ [=] _[c][n][x][n]_ [+] _[ . . .]_ [as] [above,] _[z][−][n][h][r]_ [(] _[z]_ [)] _[ ·][ φ][∗]_ _r_



for any _s_ = [�] _i_ =1 _[f][i][Q][i]_ [=] _[c][n][x][n]_ [+] _[ . . .]_ [as] [above,] _[z]_ _[n][h][r]_ [(] _[z]_ [)] _[ ·][ φ]_ _r_ - _s_ ( _x_ ) _· x_ _[D]_ [�] _∈O_ ( **D** )

is a holomorphic function whose _z_ = 0 value equals _cnφ_ _[′]_ _r_ [(0][)] _[n]_ [=] [0.] Therefore



_r_




- _s_ ( _x_ ) _· x_ _[D]_ [�]



is a holomorphic function whose _z_ = 0 value equals _cnφ_ _[′]_ _r_ [(0][)] _[n]_ [=] [0.] Therefore

log �� _z−nhr_ ( _z_ ) _· φ∗_ - _s_ ( _x_ ) _· x_ _[D]_ [���] is a subharmonic function on **D** .



log �� _z−nhr_ ( _z_ ) _· φ∗r_ - _s_ ( _x_ ) _· x_ _[D]_ [���] is a subharmonic function on **D** .

We modify the computation in [Bos20, §10.5.5]. Instead of using _φ_ as in _loc._
_cit._, we apply the Poisson–Jensen formula - or the subharmonic property - to



�� _z−nhr_ ( _z_ ) _· φ∗r_


106 F. CALEGARI, V. DIMITROV, AND Y. TANG


this subharmonic function log _|z_ _[−][n]_ _hrφ_ _[∗]_ _r_ [(] _[s]_ [(] _[x]_ [)] _[ ·][ x][D]_ [)] _[|]_ [.] [This] [gets] [us] [the] [upper] [bound]



log _∥φ_ _[∗]_



log _|cn| ≤−n_ log _|φ_ _[′]_ _r_ [(0)] _[|]_ [ +]



log _|hrφ_ _[∗]_ _r_ [(] _[s]_ [(] _[x]_ [)] _[ ·][ x][D]_ [)] _[|][ µ]_ [Haar]



log _|hrφ_ _[∗]_ _r_



(7.4.2)



= _−n_ log _|φ_ _[′]_ _r_ [(0)] _[|]_ [ +]






**T**



**T**


 


log _|φ_ _[∗]_ _r_ [(] _[s]_ [(] _[x]_ [)] _[ ·][ x][D]_ [)] _[|][ µ]_ [Haar] [+] _[ O]_ [(1)] _[.]_



log _|φ_ _[∗]_



Now we claim the identity



_⊗D_ _µ_ Haar _._ (7.4.3)



_D_ ( _L · Lr_ ) = _−_



**T**




_[∗]_ _r_ _[x][−][D][∥]_ _φ∗r_ _L_



To prove it, we start from the Poincar´e–Lelong formula that gives:



_i_
_π_ _[∂∂]_ [log] _[ ∥][φ]_ _r_ _[∗]_



_⊗D_ [�]



_,_




_[∗]_ _r_ [(] _[x][−][D]_ [)] _[∥]_ _φ∗r_ _L_



~~_⊗_~~ _D_ = _−c_ 1




_φ_ _[∗]_



_r_ _[L]_



_i_

[=] _[ −][δ]_ [0][ +] _[ µ]_ [Haar] _[.]_
_π_ _[∂∂]_ [log][+] _[ |][z][|][−]_ [1]

Therefore, by the Green–Stokes formula, we find



_⊗D_ _µ_ Haar




_−_


=


=


=






**T**



**D**



**D**



**D**



log _∥φ_ _[∗]_



log [+] _|z|_ _[−]_ [1] _c_ 1( _φ_ _[∗]_ _r_




_[∗]_ _r_ _[x][−][D][∥]_ _φ∗r_ _L_



_r_ _[L]_




_[∗]_ _r_ _[x][−][D][∥]_ _φ∗r_ _L_



~~_⊗_~~ _D_ _|z_ =0




_[∗]_ _r_ _[x][−][D][∥]_ _φ∗r_ _L_



_π_ _[i]_ _[∂∂]_ [log][+] _[ |][z][|][−]_ [1] _[ −]_ [log] _[ ∥][φ]_ _r_ _[∗]_




_−_ log _∥φ_ _[∗]_



_⊗D_ _[i]_




_−_ _[i]_




_[∗]_ _r_ _[x][−][D][∥]_ _φ∗r_ _L_



_r_ _[L]_



_⊗D_
_|z_ =0




_φ_ _[∗]_



_π_ _[∂∂]_ [log] _[ ∥][φ]_ _r_ _[∗]_



~~_⊗_~~ _D_ log [+] _|z|_ _[−]_ [1] + deg

[�]







~~_⊗_~~ _D_
) + deg
  



- _⊗D_
_L_ _|x_ =0







�( _ι, φr_ ) _[∗]_ _L ·_ ([0] _,_ log [+] _|z|_ _[−]_ [1] )�



�( _ι, φr_ ) _[∗]_ _L ·_ ([0] _,_ log [+] _|z|_ _[−]_ [1] )



= _D ·_


= _D ·_


= _D ·_




 - _L ·_ ( _ι, φr_ ) _∗_ ([0] _,_ log [+] _|z|_ _[−]_ [1] )�




 - _L ·_ ( _ι, φr_ ) _∗_ ([0] _,_ log [+] _|z|_ _[−]_ [1] )




 - _L · Lr_




- _._



proving (7.4.3).

At this point, by (7.4.2) and the pointwise decomposition




_[∗]_ _r_ [(] _[s]_ [(] _[x]_ [)] _[ ·][ x][D]_ [)] _[|]_ [ = log] _[ ∥][φ][∗]_ _r_



log _|φ_ _[∗]_



_r_ _[s][∥]_ _φ∗r_ _L_



_⊗D_ _−_ log _∥φ_ _[∗]_



~~_⊗_~~ _D_ (7.4.4)




_[∗]_ _r_ _[x][−][D][∥]_ _φ∗r_ _L_



inside the **T** integrands, the lemma follows if we prove an _o_ ( _D_ ) bound on the **T**
integral of the first term on the right-hand side of (7.4.4) under the assumption
_∥s∥≤_ 1.

If in place of the integration measure _µ_ Haar we had a continuous measure _µ_ on **D**,
we would have had a constant _C_ such that _Cφ_ _[∗]_ _ν_ _≥_ _µ_, and then we would have had




                 0 _≥_ log _∥s∥≥_ max [1]
1 _≤i≤m_ [log] _[ ∥][Q][i][∥]_ [=] 2 1 [max] _≤i≤m_ [log] _X_ ( **C** )



_∥Qi_ ~~_∥_~~ [2] _L_ _[ν]_



_∥Qi_ ~~_∥_~~ [2]




[1] 
2 [log]



_≥_ _C_ _[′]_ + [1]



_∥φ_ _[∗]_ _s∥_ [2]

_φ_ _[∗]_ _L_ _[µ][ ≥]_ _[C]_ _[′]_ [ +]






**T**



**D**




[2]

_φ_ _[∗]_ _L_ _[µ][ ≥]_ _[C]_ _[′]_ [ +]



log _∥φ_ _[∗]_ _s∥φ∗L µ,_



where _C_ _[′]_ is a constant depending only on _m, fi, C_, and is independent of _D_ . We
obtain the desired bound with _µ_ Haar in place of _µ_ upon approximating log [+] _|z_ 1 _|_ [(the]
Green function of _µ_ Haar) by smooth Green functions. See § 8.2.11 for details. 


�:



Next, we explicitly calculate the arithmetic intersection number




- _L · Lr_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 107


**Lemma** **7.4.5.** _For_ 0 _< r_ _≤_ 1 _,_ _we_ _have_




- _L · Lr_ - =





**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[rw]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[.]_



_Proof._ Recall from the discussion above that we have, straight from the definition,




- _L · Lr_ - =






**D**



log [+] _|z|_ _[−]_ [1] _c_ 1( _φ_ _[∗]_ _r_ _[L]_ [) +][ �] deg ( _L|x_ =0) _._



From the definition of _L_ and the functorial behavior of the Chern form under
pushforward [BC22, Proposition 3.4.5(2)], we have



_c_ 1( _φ_ _[∗]_ _r_




_[∗]_ _r_ _[L]_ [) =] _[ φ][∗]_ _r_



_r_ _[φ][∗][µ]_ [Haar] _[,]_




- =






**D**



log [+] _|z|_ _[−]_ [1] _φ_ _[∗]_ _r_ _[φ][∗][µ]_ [Haar] [+][ �] deg ( _L|x_ =0) _._




 - _L · Lr_



Recall again from the discussion above, and from _∥_ **1** ( _x_ ) ~~_∥_~~ _L_ = [�] _z∈_ **D** _,φ_ ( _z_ )= _x_ _[|][z][|]_ [ and]

using the Poisson–Jensen formula, that



��� _x_ =0






_|z|_ 



deg (� _L|x_ =0) = _−_ log _∥x_ _[−]_ [1] _∥L_



�� _x_ =0 [=] _[ −]_ [log]





( _φ_ ( _z_ )) _[−]_ [1] 

_z∈_ **D** _, φ_ ( _z_ )= _x_



= log _|φ_ _[′]_ (0) _|_ + - log _|z|_ _[−]_ [1]


0= _z∈_ **D** _, φ_ ( _z_ )=0


 


=



log _|φ_ ( _z_ ) _|µ_ Haar( _z_ ) _,_



**T**


where both the product and sum count with multiplicities.

We follow the same computation as in [BC22, §5.4 and Example 5.3.2.1]. Note
that on **C** [2] (with coordinates _x, y_ ), we have


_i_

[=] _[ −][δ]_ [∆(] **[C]** [)] _[,]_
_π_ _[∂∂]_ [log] _[ |][x][ −]_ _[y][|][−]_ [1]


where ∆( **C** ) denotes the diagonal divisor on **C** [2] .

For every _z_ _∈_ **T** _⊂_ **D**, we have (here we also view _φ_ ( _z_ ) as the constant function
that maps all points on **D** to _φ_ ( _z_ ))



_φ_ _[∗]_




_[∗]_ _r_ _[φ][∗][δ][z]_ [=] _[ φ][∗]_ _r_




_[∗]_ _r_ _[δ]_ _φ_ ( _z_ ) [= (] _[φ][r][, φ]_ [(] _[z]_ [))] _[∗][δ]_ ∆( **C** )



= ( _φr, φ_ ( _z_ )) _[∗]_ _[i]_



_π_ _[∂∂]_ [log] _[ |][φ][r]_ [(] _[w]_ [)] _[ −]_ _[φ]_ [(] _[z]_ [)] _[|][.]_




_[i]_ _[i]_

_π_ _[∂∂]_ [log] _[ |][x][ −]_ _[y][|]_ [ =] _π_



Therefore for a fixed _z_, by using the Green–Stokes formula (it is alright here
even though the Green functions are not smooth like in [BC22]), we have




 

**D**



log [+] _|w|_ _[−]_ [1] _φ_ _[∗]_ _r_ _[φ][∗][δ][z]_ [=]



log [+] _|w|_ _[−]_ [1] _φ_ _[∗]_




 

**D**

 

**D**

 

**D**

 

**T**




_[i]_
log [+] _|w|_ _[−]_ [1]

_π_ _[∂∂]_ [log] _[ |][φ][r]_ [(] _[w]_ [)] _[ −]_ _[φ]_ [(] _[z]_ [)] _[|]_





_·_ log _|φr_ ( _w_ ) _−_ _φ_ ( _z_ ) _|_



=


=


=




- _i_
_π_ _[∂∂]_ [log][+] _[ |][w][|][−]_ [1]



( _µ_ Haar( _w_ ) _−_ _δw_ =0) _·_ log _|φr_ ( _w_ ) _−_ _φ_ ( _z_ ) _|_


log _|φr_ ( _w_ ) _−_ _φ_ ( _z_ ) _|µ_ Haar( _w_ ) _−_ log _|φ_ ( _z_ ) _|._


108 F. CALEGARI, V. DIMITROV, AND Y. TANG


We now integrate over _z_ on **T** and then we have






**D**



log [+] _|w|_ _[−]_ [1] _φ_ _[∗]_ _r_ _[φ][∗][µ]_ [Haar] [=]





**T** [2][ log] _[ |][φ][r]_ [(] _[w]_ [)] _[ −]_ _[φ]_ [(] _[z]_ [)] _[|][µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]

 



_−_


We arrive at the claimed formula



**T**



log _|φ_ ( _z_ ) _|µ_ Haar( _z_ ) _._


    





**D**




**T** [2][ log] _[ |][φ][r]_ [(] _[w]_ [)] _[ −]_ _[φ]_ [(] _[z]_ [)] _[|][µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[.]_



log [+] _|z|_ _[−]_ [1] _φ_ _[∗]_




- _L · Lr_




- =


=



_r_ _[φ][∗][µ]_ [Haar] [+]



log _|φ_ ( _z_ ) _|µ_ Haar( _z_ )



**T**




                       

_Proof_ _of_ _Theorems_ _7.1.6_ _and_ _7.1.10._ By Lemma 7.1.4, we have that _T_ ( _r, φ_ ) as a

[�]
function in log _r_ is nondecreasing and convex. Therefore it suffices to prove Theorem 7.1.6. By Lemmas 7.4.1 and 7.4.5, using the slopes notation (7.1.7), we have
that for _n/D_ _∈_ [ _αk, αk_ +1], the optimal bound for _h∞_ ( _ψD_ [(] _[n]_ [)][)] [is] [obtained] [by] [using]

_rk_ among 0 _≤_ _k_ _≤_ _l_ ; here we set _α_ 0 = 0 _, αl_ +1 = _m_ . Note, once again, that by
Corollary 2.6.1 and Theorem 3.2.13 we have (for any _ε_ _>_ 0 and _D_ _≫ε_ 1) the containment _VD_ _⊂_ [0 _,_ ( _m_ + _ε_ )( _D_ + 1) + _C_ ( _ε_ )]. For _n_ _∈_ [ _mD,_ ( _m_ + _ε_ )( _D_ + 1) + _C_ ( _ε_ )],
we use the bound for _h∞_ ( _ψD_ [(] _[n]_ [)][)] [obtain] [with] [the] [full] [radius] _[r][l]_ [=] [1.] [Letting] _[ε]_ _[→]_ [0,]

by a similar argument to the proof of Theorem 7.0.1 (see the proof of (7.3.15)), we
deduce from Lemmas 7.4.1 and 7.4.5 and a straightforward computation that






_n∈VD_



_h_ fin( _ψD_ [(] _[n]_ [)][)]







_k_ [) log] _[ r][k]_







_l_




_k_ =0



( _αk_ +1 _−_ _αk_ ) _T_ [�] ( _rk, φ_ ) _−_ [1]



_≤_


=




_−_ _[m]_ [2]




_−_ _[m]_ [2]



2 [log] _[ |][φ][′]_ [(0)] _[|]_ [ +]



_D_ [2] + _o_ ( _D_ [2] )



_k_ +1 _[−]_ _[α]_ _k_ [2]
2 [(] _[α]_ [2]







2 [log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ m]_ [ �] _[T]_ [(1] _[, φ]_ [)] _[ −]_ [1] 2




      
_αk_ [2][(log] _[ r][k]_ _[−]_ [log] _[ r][k][−]_ [1][)]



_D_ [2] + _o_ ( _D_ [2] ) _._



_l_



_k_ =1



Then the desired bound follows this estimate combined with (7.3.15) and (7.3.7).

                       

**Example** **7.4.6.** In the proof of Theorem A, we use _φ_ as in § A.5, where we have

- _L · L_ - = 11 _._ 844 _. . ._ and _m_ = 14.

We first apply Theorem 7.1.6 with _l_ = 1 and _r_ 0 = _e_ _[−]_ [1] _[/]_ [2] _, r_ 1 = 1. We compute


              -              _Le−_ 1 _/_ 2 _· L_ = 10 _._ 5739 _. . .,_


and the slope




- ~~�~~
_Le−_ 1 _/_ 2 _· L_



= 2 _._ 5410 _. . . ._



_α_ 1 =




- _L · L_ ~~�~~ _−_



log _r_ 1 _−_ log _r_ 0



Therefore, the convexity saving is


_m_ 1 _[α]_ 1 [2][(log] _[ r]_ [1] _[−]_ [log] _[ r]_ [0][)]

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** ) [= 0] _[.]_ [27243] _[ . . . .]_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 109


In other words, we obtain the proof by contradiction with




 - _−_ [1]




- _L · L_



_m_ [1] _[α]_ 1 [2]




 - _−_ _m_ _[α]_ 1 [2][(log] _[ r]_ [1] _[−]_ [log] _[ r]_ [0][)]

= 13 _._ 99303 _. . . −_ 0 _._ 27243 _. . ._ = 13 _._ 7206 _. . . <_ 14 _._
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



(7.4.7)
We refine this further by taking more radii:


_r_ 0 = _e_ _[−]_ [1] _,_ _r_ 1 = _e_ _[−]_ [1] _[/]_ [2] _,_ _r_ 2 = _e_ _[−]_ [1] _[/]_ [4] _,_ _r_ 3 = 1 _._


At these radii, we compute the corresponding Bost–Charles characteristic integrals:


_T_ �( _r_ 3 _, φ_ ) =         - _L, L_         - = 11 _._ 844 _. . .,_


                 - ~~�~~
_T_ �( _r_ 2 _, φ_ ) = _Le−_ 1 _/_ 4 _· L_ = 11 _._ 049 _. . .,_


                 - ~~�~~
_T_ �( _r_ 1 _, φ_ ) = _Le−_ 1 _/_ 2 _· L_ = 10 _._ 573 _. . .,_

_T_ �( _r_ 0 _, φ_ ) =         - _Le−_ 1 _· L_ ~~�~~ = 9 _._ 8766 _. . ._ ;


and the corresponding slopes:


_α_ 1 = 1 _._ 3943 _. . ., α_ 2 = 1 _._ 9018 _. . ., α_ 3 = 3 _._ 1802 _. . . ._


We thus derive the following convexity saving in the holonomy bound:



1
_m_



�3 _k_ =1 _[α]_ _k_ [2][(log] _[ r][k]_ _[−]_ [log] _[ r][k][−]_ [1][)]

= 0 _._ 37171 _. . ._ ;
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )



In other words, the refined holonomy bound is


13 _._ 99303 _. . . −_ 0 _._ 37171 _. . ._ = 13 _._ 621 _. . ._ (7.4.8)


**Example** **7.4.9.** In order to prove Theorem A, as discussed in Remark A.5.2, we
could try to only use the 9 functions (without integrations). Then Theorem 7.1.6
with _l_ = 3 in the above example gives



11 _._ 844 _. . . −_ [1] 9 �3 _k_ =1 _[α]_ _k_ [2]



11 _._ 844 _. . . −_ 9   - _k_ =1 _[α]_ _k_ [2][(log] _[ r][k]_ _[−]_ [log] _[ r][k][−]_ [1][)]

log �256 _·_ [5448339453535586608000000000] - _−_ 2 _·_ 157



�256 _·_ 8658833407565631122430056127 [5448339453535586608000000000] - _−_ 2 _·_ 157 _/_ 81 [= 9] _[.]_ [4203] _[ . . . <]_ [ 10] _[,]_



which comes nearer to the 9 threshold but it remains insufficient to draw a contradiction with 9 functions. This is why we need the integrations idea.


7.5. **Binomial** **metrics:** **proof** **of** **Theorem** **7.1.13.** We recall our assumption
on the denominator types of _{fi}_ . Set _u_ 0 := 0 and _ur_ +1 := _m_ . For 0 _≤_ _h_ _≤_ _r_, if
_uh_ _< i ≤_ _uh_ +1, then



_fi_ ( _x_ ) = _ai,_ 0 +



_∞_



_n_ =1



_ai,n_



_x_ _[n]_

_ai,n_ _∈_ **Z** _._
_n_ _[e][i]_ [1 _, . . ., b_ 1 _· n_ ] _· · ·_ [1 _, . . ., bh · n_ ] _[,]_



We take our evaluation module to be the following free **Z** -module of rank _mD_ :



_uh_ +1



_i_ = _uh_ +1



_ED_ =



_r_



_h_ =0




[1 _, . . ., ξD_ ] _[e][i]_

[1 _, . . ., uh_ +1 _bh_ +1 _D_ ] _· · ·_ [1 _, . . ., urbrD_ ] _[f][i]_ **[ Z]** [[] _[x]_ []] _[<D][.]_



We endow _ED_ with the Euclidean norm that has _{fix_ _[k]_ _}_ 1 _≤i≤m,_ 0 _≤k<D_ as an orthogonal basis with vector lengths _∥x_ _[k]_ _∥_ = _e_ _[D]_ [(] _[λt][r]_ [+] _[µt]_ [)], where _t_ = _k/D_ . Recall from our
assumption that _λ >_ 0 and _r_ _>_ 1. We use _ED_ to denote this Euclidean lattice.


110 F. CALEGARI, V. DIMITROV, AND Y. TANG


Applying the defining formula (7.2.3) of deg [�] _ED_ to the **Q** -basis _{fix_ _[k]_ _}_ 1 _≤i≤m,_ 0 _≤k<D_
of _ED ⊗_ **Q**, we compute, as _D_ _→∞_ :



_ujbj_





 _D_ [2]



�� 1




_D_ [2] +










_r−_ 1




( _uh_ +1 _−_ _uh_ )



deg� _ED_ = _−m_


    


_λt_ _[r]_ + _µt dt_
0



_m_



_i_ =1



_r_



_j_ = _h_ +1








_−_


= _−m_




_D_ [2] +



_ξ_



_m_

- _ei_


_i_ =1



_D_ [2] + _o_ ( _D_ [2] )



(7.5.1)



_h_ =0


_u_ [2] _h_ _[b][h]_ _[−]_ _[ξ]_








- _λ_ _[µ]_
_r_ + 1 [+] 2




- _r_

 

_h_ =1



_ei_



_D_ [2] + _o_ ( _D_ [2] ) _._



Again we let _F_ **Q** := **Q** - _x_ �, and we filter it by the _x_ = 0 vanishing order:



_F_ **Q** = _F_ **Q** [(0)]



**Q** [(0)] _⊇_ _F_ **Q** [(1)]



**Q** [(1)] _⊇· · · ⊇_ _F_ **Q** [(] _[n]_ [)]



**Q** _⊇· · ·_ _,_



where



_F_ **Q** [(] _[n]_ [)] := Span **Q** _{x_ _[k]_ : _k_ _≥_ _n}._



The graded piece _F_ [(] _[n]_ [)]



**Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]



The graded piece _F_ **Q** _[/F]_ **Q** is a one dimensional **Q** -vector space generated by

the image of _x_ _[n]_ under the quotient map. The Euclidean lattice structure on
_F_ **Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)] is given by the free rank one **Z** -module generated by the image of _x_ _[n]_

and the Euclidean norm with _∥x_ _[n]_ _∥_ = 1. This is the same as in § 7.3 up to a shift
by _−D_ in the power of _x_ .

As in § 7.3, we the have natural injective _evaluation_ _map_ _ψD_ : _ED_ _→_ _F_ **Q**, inducing injections on the graded pieces _ψ_ [(] _[n]_ [)] : _E_ [(] _[n]_ [)] _[/E]_ [(] _[n]_ [+1)] _→_ _F_ [(] _[n]_ [)] _[/F]_ [ (] _[n]_ [+1)] . We still



**Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]




[ (] **Q** is given by the free rank one **Z** -module generated by the image of _x_ _[n]_



_D_ [(] _[n]_ [)] : _ED_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_ [(] _[n]_ [+1)] _→_ _F_ **Q** [(] _[n]_ [)]



**Q** [(] _[n]_ [)] _[/F]_ [ (] **Q** _[n]_ [+1)]



**Q** . We still



have rank _E_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_ _∈{_ 0 _,_ 1 _}_, and the cardinality # _VD_ = rank _ED_ = _mD_ of the



_D_ = 1




.



vanishing filtration jumps set _VD_ =




_n ∈_ **N** : rank _E_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



We now provide upper bounds on the evaluation heights _h∞_ ( _ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)][) and] _[ h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



We now provide upper bounds on the evaluation heights _h∞_ ( _ψD_ [) and] _[ h]_ [fin][(] _[ψ]_ _D_ [).]

For _v_ _∈_ _M_ **Q**, by the definition of the local evaluation height _hv_, we consider
an arbitrary ( _Qi_ )1 _≤i≤m_ _∈_ _ED_ [(] _[n]_ [)] ∖ _ED_ [(] _[n]_ [+1)], and our task is to provide an upper



_D_ [(] _[n]_ [)] ∖ _ED_ [(] _[n]_ [+1)]



an arbitrary ( _Qi_ )1 _≤i≤m_ _∈_ _ED_ ∖ _ED_, and our task is to provide an upper

bound on log _|cn|v −_ log _∥_ ( _Qi_ )1 _≤i≤m∥ED,v_, where _cn_ denotes the coefficient of _x_ _[n]_ in

- _mi_ =1 _[f][i]_ [(] _[x]_ [)] _[Q][i]_ [(] _[x]_ [),] [and] _[| · |][v]_ [is] [the] [usual] _[v]_ [-adic] [norm] [on] **[Q]** [.]

For _v_ = _∞_, we use the equivalent interpretation of _h∞_ ( _ψD_ [(] _[n]_ [)][)] [by] [considering] [any]

( _Qi_ )1 _≤i≤m_ _∈_ _ED,_ [(] _[n]_ [)] **R** [∖] _[E]_ _D,_ [(] _[n]_ [+1)] **R** with _∥_ ( _Qi_ )1 _≤i≤m∥ED,∞_ _≤_ 1, and providing an upper



For _v_ = _∞_, we use the equivalent interpretation of _h∞_ ( _ψ_ [(] _[n]_ [)]



_D,_ [(] _[n]_ [)] **R** [∖] _[E]_ _D,_ [(] _[n]_ [+1)] **R**



_D,_ **R** with _∥_ ( _Qi_ )1 _≤i≤m∥ED,∞_ _≤_ 1, and providing an upper



bound on log _|cn|∞_, which is then our upper bound for _h∞_ ( _ψ_ [(] _[n]_ [)]



bound on log _|cn|∞_, which is then our upper bound for _h∞_ ( _ψD_ [).] [By] [definition] [of]

our binomial metric, upon writing momentarily _t_ := _k/D_, the unit ball condition
_∥_ ( _Qi_ )1 _≤i≤m∥ED,∞_ _≤_ 1 implies the bounds _|αi,k|∞_ _≤_ _e_ _[−][D]_ [(] _[λt][r]_ [+] _[µt]_ [)] on the coefficients
of _Qi_ ( _x_ ) = [�] _k_ _[D]_ =0 _[−]_ [1] _[α][i,k][x][k]_ [,] [for] [all] [1] _[ ≤]_ _[i][ ≤]_ _[m]_ [.]

For simplicity of notation, we write _fi_ ( _x_ ) = [�] _n_ _[∞]_ =0 _[a]_ _i,n_ _[′]_ _[x][n]_ [.] [By] [assumption,] [all]

_fi_ converge on the closed disc _D_ (0 _, ρ_ ) for all _ρ_ _<_ _R_ . We use this information to
derive an upper bound on _h∞_ ( _ψD_ [(] _[n]_ [)][) which is useful on a certain range of] _[ n/D]_ [.] [The]

analyticity on **D** _ρ_ means that _|a_ _[′]_ _i,k_ _[|][∞]_ [=] _[ O][ρ]_ [(] _[ρ][−][k]_ [),] [where] [the] [implicit] [constant] [only]



_Qi_ ( _x_ ) = [�] _k_ =0 _[α][i,k][x][k]_ [,] [for] [all] [1] _[ ≤]_ _[i][ ≤]_ _[m]_ [.]

For simplicity of notation, we write _fi_ ( _x_ ) = [�] _n_ _[∞]_



_n_ =0 _[a][′]_



analyticity on **D** _ρ_ means that _|a_ _[′]_ _i,k_ _[|][∞]_ [=] _[ O][ρ]_ [(] _[ρ][−][k]_ [),] [where] [the] [implicit] [constant] [only]

depends on _ρ, f_ 1 _, . . ., fm_, but not on _k_ . Hence, for arbitrary _n ∈_ **N**, we derive from




_[′]_ _i,n−k_ _[,]_ [thus] _[|][c][n][|][∞]_ _[≤]_ _[mD]_ max _|αi,k|∞_ _·|a_ _[′]_

1 _≤i≤m,_
0 _≤k≤_ min ( _n,D−_ 1)



min( _n,D−_ 1)

 

_k_ =0



_i,n−k_ _[|][∞][.]_



_cn_ =



_m_



_i_ =1



_αi,ka_ _[′]_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 111


the following archimedean evaluation heights bound:



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤]_




- max _D_ + _oρ_ ( _D_ ) _._ (7.5.2)
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ ρ][}]_



The function of _t_ _∈_ [0 _,_ min _{_ 1 _, n/D}_ ] under the maximum is concave, and in
particular unimodal. From here it is easy to justify the _ρ →_ _R_ _[−]_ limit:



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤]_




- max _D_ + _o_ ( _n_ + _D_ ) _._
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ R][}]_



(7.5.3)
We include the details of this limiting argument as it also reveals the limit point
_ρ_ = _R_ _[−]_ to indeed be the optimal choice to make in (7.5.2) across _ρ_ _∈_ (0 _, R_ ).
Let us denote the maximizers of the unimodal functions under the curly brackets
in (7.5.3) and (7.5.2) to be at _t_ := _tR_ and _t_ := _tρ_, respectively. We have, noting
that by definition 0 _≤_ _tR, tρ_ _≤_ min _{_ 1 _, n/D}_ :


max _R_ _[−]_ _[µt][R]_ _[−]_ [(] _[n/D][ −]_ _[t][R]_ [) log] _[ ρ]_
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ ρ][} ≥−][λt][r]_

= (log _R −_ log _ρ_ )( _n/D −_ _tR_ ) + max
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ R][}]_


_≥_ max
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ R]_ [)] _[}][,]_


and similarly,


max _ρ_ _[−]_ _[µt][ρ]_ _[−]_ [(] _[n/D][ −]_ _[t][ρ]_ [) log] _[ R]_
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ R][} ≥−][λt][r]_

= _−_ (log _R −_ log _ρ_ )( _n/D −_ _tρ_ ) + max
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ ρ][}]_


_≥−_ (log _R −_ log _ρ_ )( _n/D_ ) + max
0 _≤t≤_ min _{_ 1 _,n/D}_ _[{−][λt][r][ −]_ _[µt][ −]_ [(] _[n/D][ −]_ _[t]_ [) log] _[ ρ][}][ .]_


This proves (7.5.3), and also the optimality of taking the limit _ρ →_ _R_ _[−]_ in (7.5.2).
Continuing with the proof, we set _s_ := _n/D_, and recall our notation



�1 _/_ ( _r−_ 1) [�]



_χ_ 0 := min




- - max _{_ 0 _,_ log _R −_ _µ}_

1 _,_
_λr_



from the statement of the theorem under proof. Its meaning is the following. By
the same computation as in the proof of Lemma 7.1.15, the following archimedean
evaluation height bound is valid in the range _s ≥_ _χ_ 0:



_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤]_



�Γ(log _R, r, λ, µ_ ) _−_ _s_ log _R_




- _D_ + _o_ ( _n_ + _D_ ); (7.5.4)



whereas in the range 0 _≤_ _s ≤_ _χ_ 0, the following improvement holds:

_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤]_ [(] _[−][λs][r][ −]_ _[µs]_ [)] _[D]_ [ +] _[ o]_ [(] _[n]_ [) +] _[ o]_ [(] _[D]_ [)] _[.]_ (7.5.5)


Saying that _s ∈_ [0 _, χ_ 0] is the domain of improvement of (7.5.5) over (7.5.4) is exactly
the definition of _χ_ 0.

For the range _s > χ_ 0, we instead use the Poisson–Jensen formula applied to the
logarithm of the holomorphic function








_· z_ _[−][n]_ _∈O_ ( **D** ) _,_



_h_ ( _z_ ) _· φ_ _[∗]_




- _m_

 

_i_ =1



_fiQi_


112 F. CALEGARI, V. DIMITROV, AND Y. TANG


where an arbitrary _h ∈O_ ( **D** ) is fixed subject to _h_ (0) = 1 and _h · φ_ _[∗]_ _fi_ _∈O_ ( **D** ) for
all _i_ = 1 _, . . ., m_ . We derive the usual bound (here we also use _| · |∞_ to denote the
usual absolute value on **C** ):


log _|cn|∞_




  - _m_
_h · φ∗_ ����� _i_ =1



_≤−n_ log _|φ_ _[′]_ (0) _|_ +


_≤−n_ log _|φ_ _[′]_ (0) _|_ +


_≤−n_ log _|φ_ _[′]_ (0) _|_ +






**T**




**T**



**T**



max
1 _≤i≤m,_ 0 _≤k≤_ min _{n,D−_ 1 _}_ [(log] _[ |][α][i,k][|][∞]_ [+] _[ k]_ [ log] _[ |][φ]_ [(] _[z]_ [)] _[|][∞]_ [)] _[ µ]_ [Haar][ +] _[ o]_ [(] _[D]_ [)]


max
0 _≤k≤_ min _{n,D−_ 1 _}_ [(] _[D]_ [(] _[−][λ]_ [(] _[k/D]_ [)] _[r][ −]_ _[µ]_ [(] _[k/D]_ [)) +] _[ k]_ [ log] _[ |][φ]_ [(] _[z]_ [)] _[|][∞]_ [)] _[ µ]_ [Haar][ +] _[ o]_ [(] _[D]_ [)] _[.]_



_fiQi_



������ _∞_



_µ_ Haar



Therefore, by the definition of _T_ ( _φ_ ; _r, λ, µ_ ) via the Legendre transform Γ( _x_ ; _r, λ, µ_ )
of the binomial metric weight function _λt_ _[r]_ + _µt_, we derive the following for our
upper bound on all the archimedean evaluation heights:


_h∞_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ DT]_ [(] _[φ]_ [;] _[ r, λ, µ]_ [) +] _[ o]_ [(] _[D]_ [)] _[.]_ (7.5.6)


Note that bound (7.5.4) is better than (7.5.6) if and only if


_n_ [:=] _[T]_ [(] _[φ]_ [;] _[ r, λ, µ]_ [)] _[ −]_ [Γ(log] _[ R]_ [;] _[ r, λ, µ]_ [)] _._
_D_ _[≤]_ _[χ]_ [1] log _|φ_ _[′]_ (0) _| −_ log _R_


Hence, by Theorem 3.2.13 (letting _ε →_ 0 right after taking _D_ _→∞_ ), we have




   
_h∞_ ( _ψD_ [(] _[n]_ [)][)]



lim sup

_D→∞_





_D_ _[−]_ [2] [�]


_n∈VD_




- _χ_ 1


_χ_ 0




- _ds_



_≤_




- _χ_ 0

( _−λs_ _[r]_ _−_ _µs_ ) _ds_ +
0



�Γ(log _R_ ; _r, λ, µ_ ) _−_ _s_ log _R_



(7.5.7)



+




- _m_


_χ_ 1




- _T_ ( _φ_ ; _r, λ, µ_ ) _−_ _s_ log _|φ_ _[′]_ (0) _|_ - _ds_




[2]

2 [log] _[ |][φ][′]_ [(0)] _[| −]_ [(] _[T]_ [(] _[φ]_ [;] _[ r, λ, µ]_ 2(log _|_ [)] _φ_ _[ −][′]_ (0) [Γ(log] _| −_ log _[ R]_ [;] _R_ _[ r, λ, µ]_ ) [))][2]



= _mT_ ( _φ_ ; _r, λ, µ_ ) _−_ _[m]_ [2]



2(log _|φ_ _[′]_ (0) _| −_ log _R_ )




           - 1 1

_−_ _χ_ 0Γ(log _R_ ; _r, λ, µ_ ) + _χ_ [2] 0 [(log] _[ R][ −]_ _[µ]_ [)]

2 _[−]_ _r_ ( _r_ + 1)




    - 1 1

[2] 0 [(log] _[ R][ −]_ _[µ]_ [)]

2 _[−]_ _r_ ( _r_ + 1)




_._



Next we turn to estimating _h_ fin( _ψ_ [(] _[n]_ [)]



Next we turn to estimating _h_ fin( _ψD_ [).] [Considering] [an] [arbitrary] [(] _[Q][i]_ [)][1] _[≤][i][≤][m]_ _[∈]_

_ED_ [(] _[n]_ [)] [∖] _[E]_ _D_ [(] _[n]_ [+1)], our task is for each prime _p_ to provide an upper bound on log _|cn|p_ .

Since the **Z** -lattice _ED_ here has essentially the same structure as the one in § 7.3,
the argument there yields for the total finite evaluation height the upper bound:



_D_ [(] _[n]_ [)] [∖] _[E]_ _D_ [(] _[n]_ [+1)]




   
_h_ fin( _ψD_ [(] _[n]_ [)][)]



_≤_ [1]

2



_r_



_h_ =1




  
_u_ [2] _h_ _[b][h]_





_σmm_ [2] +




max
1 _≤i≤m_ _[e][i]_




_Iξ_ _[m]_ [(] _[ξ]_ [)] _[.]_




_I_ _[m]_



lim sup

_D→∞_





_D_ _[−]_ [2] [�]


_n∈VD_



+



(7.5.8)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 113


We plug (7.5.1), (7.5.7), and (7.5.8) into (7.2.14) and derive:



_m_ [2]


2







_m_ [2]



��



log _|φ_ _[′]_ (0) _| −_ _σm_ + [1]



_m_ [2] [(] _[ξ]_



_m_



_i_ =1



_ei_ +




max
1 _≤i≤m_ _[e][i]_




_I_ _[m]_



_ξ_ [(] _[ξ]_ [))]




- _r_

 

_h_ =1



_u_ [2]




[2] _h_ _[b][h]_ _[−]_ [2]



_≤m_




- _λ_
_T_ ( _φ_ ; _r, λ, µ_ ) + _[µ]_
_r_ + 1 [+] 2





_−_ [(] _[T]_ [(] _[φ]_ [;] _[ r, λ, µ]_ [)] _[ −]_ [Γ(log] _[ R]_ [;] _[ r, λ, µ]_ [))][2]

2(log _|φ_ _[′]_ (0) _| −_ log _R_ )





_−_ [(] _[T]_ [(] _[φ]_ [;] _[ r, λ, µ]_ [)] _[ −]_ [Γ(log] _[ R]_ [;] _[ r, λ, µ]_ [))][2]




           - 1 1

_−_ _χ_ 0Γ(log _R_ ; _r, λ, µ_ ) + _χ_ [2] 0 [(log] _[ R][ −]_ _[µ]_ [)]

2 _[−]_ _r_ ( _r_ + 1)




_,_



which rearranges into the claimed bound on _m_ . 

**Example** **7.5.9.** In the proof of Theorem A, we use _φ_ as in § A.5, and recall that


_m_ = 14 _,_




_,_



log _|φ_ _[′]_ (0) _|_ = log




256 _·_ [5448339453535586608000000000]
8658833407565631122430056127



_τ_ ( **b** ; **e** ) = [27] [191]

80 [+] 49 _[,]_



and that all _fi_ have convergence radii at least _R_ := 4.

Select the following for the binomial metric weight parameters:


_r_ = 4 _._ 7 _, λ_ = 10 _, µ_ = _−_ 4 _._ 5 _._


A numerical computation gives


_T_ ( _φ_ ; 4 _._ 7 _,_ 10 _, −_ 4 _._ 5) = 6 _._ 5316 _. . .,_


Γ(log 4; 4 _._ 7 _,_ 10 _, −_ 4 _._ 5) = 2 _._ 6429 _. . .,_


with


_χ_ 1 = 1 _._ 0522 _. . .,_ _χ_ 0 = 0 _._ 57035 _. . .,_


meeting the special assumptions that we made in Theorem 7.1.13, and supplying
the holonomy bound _m_ _≤_ 13 _._ 8527 _. . ._ _<_ 14. The contradiction supplies a proof
of Theorem A (see § 13), with a better numeric than when we use Theorem 7.0.1
alone like in § A.5, prior to the convexity enhancement by Theorem 7.1.10.

If we only work with 9 functions as in Remark A.5.2, with the same parameters
above replacing _m_ = 9 _, τ_ ( **b** _[′]_ ; 0) = 2 _·_ [157] 81 [,] [we] [have] [the] [bound] [in] [Theorem] [7.1.13]

is 9 _._ 5234 _. . ._ _<_ 10, but not enough to draw a contradiction to deduce Theorem A.

_△_


7.6. **A** **further** **improvement.** The setup is similar to Theorem 7.1.6: fix a set
of subradii 1 = _rl_ _>_ _rl−_ 1 _>_ _· · ·_ _>_ _r_ 0 _>_ 0. The following is the counterpart - and
ultimate sharpening - of the archimedean term in the refined bound from § 6. In
place of using the Hermitian line bundle _L_ = ( _ι, φ_ ) _∗_ ([0] _,_ log [+] _|z|_ _[−]_ [1] ), we introduce
weights _s_ 0 _, . . ., sl_ _∈_ [0 _,_ 1] with total mass [�] _h_ _[l]_ =0 _[s][h]_ [=] [1,] [and] [use] [the] **[s]** [-weighted]

average of the Hermitian line bundles defined by the restricted maps _φ_ ( _rkz_ ):



_′_

_L_ :=



_l_



_h_ =0



_L⊗rhsh_ _[.]_


114 F. CALEGARI, V. DIMITROV, AND Y. TANG


Here, by a mild abuse of **R** -line bundle notation, this is the line bundle _L_ = _O_ (1)
over _X_ with Hermitian metric defined by



_l_



_h_ =0



_∥· ∥L_ ~~_′_~~ :=



~~_′_~~ :=



_∥· ∥_ _[s][h]_

_Lrh_ _[.]_



As in § 7.4, for 1 _≤_ _k_ _≤_ _l_, set



_′_

_· Lrk_ _−L_



_′_ ~~_′_~~

_· Lrk_ _−L_ _· Lrk−_ 1

log _rk −_ log _rk−_ 1



=



_βk_ := _[L]_




- _l_
_h_ =0 _[s][h]_ [(] _[L][r]_ _h_ _[· L][r]_ _k_ _[−L][r]_ _h_ _[· L][r]_ _k−_ 1 [)]

log _rk −_ log _rk−_ 1



_._ (7.6.1)



We note that by the same argument [30] as in Lemma 7.4.5 we have


         


_Lrh_ _· Lrk_ =



**T** [2][ log] _[ |][φ]_ [(] _[r][h][z]_ [)] _[ −]_ _[φ]_ [(] _[r][k][w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[.]_



Therefore, since all _sh_ _≥_ 0, Lemma 7.1.4 on convexity shows that


0 _≤_ _β_ 1 _≤_ _β_ 2 _≤· · · ≤_ _βl._


As in Theorem 7.1.6, we assume _βl_ _≤_ _m_ . (If this condition fails, it usually serves
as a stronger bound on _m_ anyhow.) We extend the notation by setting _β_ 0 := 0 and
_βl_ +1 := _m_ . For _n/D_ _∈_ [ _βk, βk_ +1), we estimate the archimedean evaluation height

_′_

in terms of _φrk_ . Namely, the proof of Lemma 7.4.1 with _L_ replaced by _L_ gives



_h∞_ ( _ψ_ [(] _[n]_ [)]



~~_′_~~ _· Lrk_ ) + _o_ ( _D_ ) _._



_D_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[| −]_ _[n]_ [ log] _[ r][k]_ [ +] _[ D]_ [(] _[L]_



Similarly to the proof of Theorem 7.1.6, using Theorem 3.2.13, we have that _VD_ _⊂_

[0 _,_ ( _m_ + _ϵ_ ) _D_ ] once _D_ _≫ϵ_ 1, and for _n_ _∈_ [ _mD,_ ( _m_ + _ϵ_ ) _D_ ], we continue to use the
bound on _h∞_ ( _ψD_ [(] _[n]_ [)][)] [from] [taking] [the] [full] [radius] _[r][l]_ [= 1.] [As] _[D]_ _[→∞]_ [and] [then] _[ϵ][ →]_ [0,]

we obtain







_≤−_ _[m]_ [2]

2 [log] _[ |][φ][′]_ [(0)] _[|]_



_≤−_ _[m]_ [2]



lim sup

_D→∞_





_D_ _[−]_ [2] [�]


_n∈VD_



_h∞_ ( _ψD_ [(] _[n]_ [)][)]



~~_′_~~ _· Lrk_ _−_ 1



_k_ +1 _[−]_ _[β]_ _k_ [2]
2 [(] _[β]_ [2]



_k_ [) log] _[ r][k][.]_



+



_l_




( _βk_ +1 _−_ _βk_ ) _L_



_k_ =0



We have the same estimate on _h_ fin( _ψD_ [(] _[n]_ [)][)] [as] [in] [(][7.3.15][).] [Finally,]



~~_′_~~
) +



_D_ [2] + _o_ ( _D_ [2] ) _._




- [�]



_r_



_h_ =1



_uhyh −_ _ξ_



_ei_




- - _[m]_


_i_ =1



deg� _ED_ =




_m_



~~_′_~~
_.L_
2 [(] _[L]_



30These are actually the same statement upon changing _φ_ ( _z_ ) to _φ_ ( _rkz_ ) and _r_ to _rh/rk_, if
_h ≤_ _k_ .


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 115


Hence, by the slopes inequality (7.2.14) as before, we get

_m_ [2] (log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** ))



~~_′_~~ _· L_



_l_



_k_ =0





_−_ ( _β_ [2]



_k_ [2] +1 _[−]_ _[β]_ _k_ [2]



_k_ [) log] _[ r][k]_ [+ 2(] _[β][k]_ [+1] _[−]_ _[β][k]_ [)] _[L]_



_′ · Lrk_



_≤−mL_



~~_′_~~ +







~~_′_~~ _· L_ 1 _−_ _mL_



~~_′_~~ _−_




_−β_ [2]



_k_ [(log] _[ r][k]_ _[−]_ [log] _[ r][k][−]_ [1][) + 2] _[β][k]_ [(] _[L]_



~~_′_~~ _· Lrk_ _−L_



= 2 _mL_



~~_′_~~ _· L_



~~_′_~~ _· Lrk−_ 1)







~~_′_~~ _· Lrk−_ 1)2



~~_′_~~ _· L_ 1 _−_ _mL_



~~_′_~~ _−_



( _L_



~~_′_~~

_· Lrk_ _−L_



log _rk −_ log _rk−_ 1



= 2 _mL_



~~_′_~~ _· L_



~~_′_~~ _· L_ 1 _−_ _mL_



~~_′_~~ _−_



_l_



_k_ =1


_l_



_k_ =1


_l_



_k_ =1



_βk_ ( _L_



_′ · Lrk_ _−L_



= 2 _mL_



~~_′_~~ _· L_



_′ · Lrk−_ 1)



_′ · Lrk_ _._



_′ · L_ 1 _−_ _mL_



_l_




_′_

( _βk_ +1 _−_ _βk_ ) _L_ _· Lrk_ _._



= _mL_



~~_′_~~ _· L_



_′_ +



_k_ =0

(7.6.2)
Note that (7.6.2) gives a bound on _m_ for every choice of partition **s** = _{sh}_ _[l]_ _h_ =0 [,]

and it recovers the convexity saving of Theorem 7.1.6 as the special case **s** =
(0 _,_ 0 _, . . .,_ 0; 1).

We propose the following choice of _{sh}_ _[l]_ _h_ =0 [.] Let us postulate the following

system of _l_ + 1 inhomogeneous linear equations in the _l_ + 1 unknowns _sh_ :

_sh_ = [1] 0 _≤_ _h ≤_ _l,_ _β_ 0 = 0 _,_ _βl_ +1 = _m._ (7.6.3)

_m_ [(] _[β][h]_ [+1] _[ −]_ _[β][h]_ [)] _[,]_



This choice is explained in Remark 7.6.7 below. We suppose the ( _l_ +1) _×_ ( _l_ +1) coefficient matrix of this linear system to have a nonzero determinant, and furthermore
that the unique solution _{s_ _[∗]_ _h_ _[}]_ [has] [nonnegative] [components.] [This] [solution] [clearly]

has [�] _h_ _[l]_ =0 _[s]_ _h_ _[∗]_ [=] [1,] [and] [we] [can] [set] [our] _[s][h]_ [:=] _[s][∗]_ _h_ [in] [(][7.6.2][).] [The] [inequality] [(][7.6.2][)]




_[l]_

_h_ =0 _[s]_ _h_ _[∗]_




_[∗]_ _h_ [=] [1,] [and] [we] [can] [set] [our] _[s][h]_ [:=] _[s][∗]_ _h_



has [�] _h_ =0 _[s]_ _h_ [=] [1,] [and] [we] [can] [set] [our] _[s][h]_ [:=] _[s]_ _h_ [in] [(][7.6.2][).] [The] [inequality] [(][7.6.2][)]

then reads:



_m_ [2] (log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )) _≤_ _m_



_l_



_h_ =0



_s_ _[∗]_ _h_ _[L][r]_ _k_ _[· L]_ [1] _[.]_



_s_ _[∗]_



In this situation we derive the following refined holonomy bound:



_m ≤_




- _l_
_h_ =0 _[s]_ _h_ _[∗]_ _[· L][r]_ _k_ _[· L]_ [1]

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** ) _[.]_



We summarize our findings into a theorem:


**Theorem** **7.6.4.** _Assume_ _the_ _same_ _conditions_ _and_ _notation_ _as_ _in_ _Theorem_ _7.0.1._
_Fix_ _a_ _sequence_ _of_ _subradii_ 1 = _rl_ _> rl−_ 1 _> · · · > r_ 0 _>_ 0 _._ _Assume_ _that_ _the_ _following_
_system_ _of_ _l_ + 1 _linear_ _inhomogeneous_ _equations_ _in_ _the_ _l_ + 1 _unknowns_ _{sh}_ _[l]_ _h_ =0



_m_



_k−_ 1



_h_ =0


_l_



_h_ =0



_sh_ =




- _l_
_h_ =0 _[s][h]_ [(] _[L][r]_ _h_ _[· L][r]_ _k_ _[−L][r]_ _h_ _[· L][r]_ _k−_ 1 [)]

log _rk −_ log _rk−_ 1



_,_ _k_ = 1 _, . . ., l,_



(7.6.5)



_sh_ = 1



_has_ _a_ _unique_ _solution_ _{s_ _[∗]_ _h_ _[} ∈]_ [[0] _[,]_ [ 1]] _[l]_ [+1] _[.]_


116 F. CALEGARI, V. DIMITROV, AND Y. TANG


_Then,_




[�] _h_ =0 _[s]_ _h_ [(] _[L]_ [1] _[ · L]_ [1] _[ −L][r]_ _h_ _[· L]_ [1][)]

_._ (7.6.6)
log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )




_[l]_ [1]

_h_ =0 _[s]_ _h_ _[∗]_



_m ≤_




 - _l_
_h_ =0 _[s]_ _h_ _[∗]_ _[L][r]_ _k_ _[· L]_ [1] _[L]_ [1] _[ · L]_ [1] _[ −]_ [�] _h_ _[l][−]_ =0 [1]

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** ) [=] log _|φ_




- _l_
_h_ =0 _[s]_ _h_ _[∗]_



**Remark** **7.6.7.** The special assumptions about the linear system (7.6.5) having a
unique solution with nonnegative components appears to hold in practice. We do
not know if it is a general feature. The heuristic behind this particular choice of
_sh_ = _s_ _[∗]_ _h_ [is] [to] [emulate] [the] [Euler–Lagrange] [stationary] [action] [principle] [on] [our] [upper]

bound (7.6.2). Namely, we compute the _d/dsh_ derivatives of that upper bound,



~~_′_~~

_· Lrk_ _−L_



~~_′_~~ _· Lrk−_ 1)2



_′_
2 _mL_ _· L_ 1 _−_ _mL_



~~_′_~~ _· L_



_′ −_



_l_



_k_ =1



( _L_



log _rk −_ log _rk−_ 1



and set these derivatives to 0. _△_


**Example** **7.6.8.** Let us revisit now the first case in Example 7.4.6: _l_ = 1 _, r_ 0 =
_e_ _[−]_ [1] _[/]_ [2], and 14 putative functions for Theorem A. We have


_C_ := _L_ 1 _· L_ 1 = 11 _._ 844 _. . ._


_B_ := _L_ 1 _· Le−_ 1 _/_ 2 = 10 _._ 573 _. . ._


_A_ := _Le−_ 1 _/_ 2 _· Le−_ 1 _/_ 2 = 8 _._ 3717 _. . . ._


Now the point of the improvement over the previous bound is that


2 _L_ 1 _· Le−_ 1 _/_ 2 _> L_ 1 _· L_ 1 + _Le−_ 1 _/_ 2 _· Le−_ 1 _/_ 2 _._


We calculate



_β_ 1 = _[s]_ [0][(] _[B][ −]_ _[A]_ [) +] _[ s]_ [1][(] _[C][ −]_ _[B]_ [)] = 2( _s_ 0( _B −_ _A_ ) + _s_ 1( _C −_ _B_ )) _>_ 2( _C −_ _B_ ) = _α_ 1 _,_

log _r_ 1 _−_ log _r_ 0



whence




_[∗]_ 0 [=] [1] 0

_m_ _[β]_ [1][(] _[s][∗]_



_s_ _[∗]_




_[∗]_ 0 _[, s]_ 1 _[∗]_ [)] _[ > α]_ [1] _[/m.]_



The new convexity saving is by _s_ _[∗]_ 0 _[′]_



_s_ 0 [(] _[C][−][B]_ [)] _α_ 1( _C−B_ ) _/m_
The new convexity saving is by log _|φ_ _[′]_ (0) _|−τ_ ( **b** ; **e** ) _[>]_ log _|φ_ _[′]_ (0) _|−τ_ ( **b** ; **e** ) [,] [where] [the] [latter]

was the previous convexity saving in Example 7.4.6. Explicitly, we find _s_ _[∗]_ [and] _[s][∗]_



was the previous convexity saving in Example 7.4.6. Explicitly, we find _s_ _[∗]_ 0 [and] _[s][∗]_ 1

as the solution of the two linear equations



_s_ 0 = [2]




[2] _s_ 1 = 1 _−_ [2]

_m_ [(] _[s]_ [0][(] _[B][ −]_ _[A]_ [) +] _[ s]_ [1][(] _[C][ −]_ _[B]_ [))] _[,]_



_m_ [(] _[s]_ [0][(] _[B][ −]_ _[A]_ [) +] _[ s]_ [1][(] _[C][ −]_ _[B]_ [))] _[.]_



The solution is



_C −_ _B_

_s_ _[∗]_ 0 [=]

_m/_ 2 + ( _A_ + _C −_ 2 _B_ ) [= 0] _[.]_ [20936] _[ . . .]_



resulting in the following improvement convexity saving over Example 7.4.6 (compare with equation (7.4.7)):

_s_ _[∗]_ 0 [(] _[C][ −]_ _[B]_ [)]

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** ) [= 0] _[.]_ [31426] _[ . . .]_ [ (] _[>]_ [ 0] _[.]_ [27243] _[ . . .]_ [)] _[.]_


In other words, the refined holonomy bound on _m_ is here


13 _._ 99303 _. . . −_ 0 _._ 31426 _. . ._ = 13 _._ 678 _. . .,_ (7.6.9)


giving a still more comfortable numerical margin for the ultimate contradiction
to _m_ = 14. (A similar but more complicated computation with four radii instead
of two would also yield a slight improvement on equation (7.4.8) in Example 7.4.6.)

_△_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 117


_At_ _this_ _point,_ _a_ _reader_ _primarily_ _interested_ _in_ _the_ _proof_ _of_ _Theorems_ _A_ _and_ _C_
_can_ _skip_ _directly_ _ahead_ _to_ _§_ _9_ _on_ _a_ _first_ _reading._


7.7. **On** **bypassing** **the** **Kolchin–Shidlovsky** **type** **theorems** **from** **§** **3.2.** At
least for our specific and qualitative applications in the present paper, it is technically possible to avoid all recourse to the - fairly technical - zero estimates
we collected in § 3.2. As the general case of our abstract holonomy bounds seems
somewhat awkward to approach in its full generality [31] without using the functional bad approximability theorems, while on the other hand the Shidlovsky (or
Chudnovsky–Osgood) type of input is a golden standard in the subject which furthermore and more importantly - turns out indispensable for all quantitative
refinements in our method to deriving actual Diophantine inequalities on the bad
approximability of a period vector by an integer vector, we limit ourselves here to
only a few brief indications on how one could technically avoid the appeal to § 3.2
or the purpose of proving certain relaxed versions of our holonomy bounds, still
sufficient for all our present applications in this paper.

We recall that for all the proofs in this section, we have made the assumption
that 0 = _u_ 0 _≤_ _u_ 1 _≤· · ·_ _≤_ _ur_ _<_ _ur_ +1 = _m_ in the denominators form (6.0.3), as
permutation on the columns of **b** does not change the assumption on _fi_ .



7.7.1. _Discussion for Theorem 7.0.1._ We sketch a proof of (7.0.3) that bypasses § 3.2
under assuming the stronger positivity condition log _|φ_ _[′]_ (0) _| > σm_ +max( _ei_ ) in place
of (7.0.2). In our application to Theorem A, and to at least some weaker form (i.e.,
with 10 _[−]_ [6] replaced by a smaller explicit positive number) of Theorem C, this condition is satisfied since log _|φ_ _[′]_ (0) _|_ = log �256 _·_ [5448339453535586608000000000] - _>_ 5 _._ 08 _>_



dition is satisfied since log _|φ_ _[′]_ (0) _|_ = log �256 _·_ 8658833407565631122430056127 [5448339453535586608000000000] - _>_ 5 _._ 08 _>_

4 + 1 = _σm_ + max _[m]_ _i_ =1 [(] _[e][i]_ [)] [in] [§] [A.5][.]
Let _h∞_ ( _ψD_ [(] _[n]_ [)][)] _[, h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)][) denote the main terms in the bounds on the archimedean,]

resp. finite evaluation heights _h∞_ ( _ψ_ [(] _[n]_ [)][)] _[, h]_ [fin][(] _[ψ]_ [(] _[n]_ [)][) that we proved in (][7.3.9][), resp. (]



_D_ [(] _[n]_ [)][)] _[, h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)][)] _[, h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



resp. finite evaluation heights _h∞_ ( _ψD_ [)] _[, h]_ [fin][(] _[ψ]_ _D_ [) that we proved in (][7.3.9][), resp. (][7.3.11][),]

(7.3.12), and (7.3.13); in _h_ fin, we take the optimal parameters choices _yh_ := _bhuh_
that we used at the end of our proof. Thus the global evaluation height has an
upper bound with main term _h_ ( _ψ_ [(] _[n]_ [)][) =] _[ h][∞]_ [(] _[ψ]_ [(] _[n]_ [)][) +] _[ h]_ [fin][(] _[ψ]_ [(] _[n]_ [)][)] [given] [by]



_D_ [(] _[n]_ [)][) =] _[ h][∞]_ [(] _[ψ]_ _D_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)][) +] _[ h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]



_D_ [)] [given] [by]



(7.7.2)




- _r_

 

_h_ =1




     
_bh_ max _{n, uhD}_




_−_ _n_ log _|φ_ _[′]_ (0) _|_ + _D_




- _O_ (1) _· O_ (1) +



+ _nχ_ [0 _,ξ_ ]( _n/D_ )




- max _Jξ_ ( _n/D_ ) _,_
1 _≤i≤m_ _[e][i]_



where _ξ_ _∈_ [0 _, m_ ] is our cutoff parameter from the definition of _τ_ _[♯]_ in our estimates,
and we set for _s ≥_ 1



_⌊_ ( _s−_ 1) _/_ max(1 _,ξ_ ) _⌋_

 

_j_ =1





  - 1

 + _⌊_ ( _s_ + ( _ξ −_ 1) [+] ) _/_ max(1 _, ξ_ ) _⌋_ _[−]_ _[ξ]_ _s_



�+
;



_Jξ_ ( _s_ ) :=





 [1]

_s_



1 _/j_



and for _s <_ 1,


31We do not have such a proof.



�+
_._



_Jξ_ ( _s_ ) :=




1 _−_ _[ξ]_
_s_


118 F. CALEGARI, V. DIMITROV, AND Y. TANG


By our proof, we only need to show that



_mD−_ 1



_n_ =0



_h_ ( _ψD_ [(] _[n]_ [)][) +] _[ o]_ [(] _[D]_ [2][)] _[.]_






_n∈VD_



_h_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤]_



To this end, it is sufficient to show that for _n ≥_ _mD_, we have

_h_ ( _ψD_ [(] _[n]_ [)][)] _[ ≤]_ 0 _≤n_ min _[′]_ _<mD_ _[h]_ [(] _[ψ]_ _D_ [(] _[n][′]_ [)] ) + _o_ ( _D_ ) _._ (7.7.3)


We observe _Jξ_ ( _s_ ) is a continuous function in _s_ which is piecewise smooth on
the intervals of the form ( _kξ_ + 1 _,_ ( _k_ + 1) _ξ_ ) _,_ (( _k_ + 1) _ξ,_ ( _k_ + 1) _ξ_ + 1), where _k_ _∈_ **N** .
Moreover



_ξ_ _[′]_ [(] _[s]_ [) =] _[ −]_ [1]



_J_ _[′]_



_s_ [2]



_k_



_j_ =1



1 _/j_ _≤_ 0



on _s ∈_ ( _kξ_ + 1 _,_ ( _k_ + 1) _ξ_ ), and



_k_



_j_ =1





1 _/j_  _≤_ _ξ/s_ [2]



_ξ_ _[′]_ [(] _[s]_ [) =] _[ −]_ [1]



_J_ _[′]_



_s_ [2]






 _−ξ_ +



on _s_ _∈_ (( _k_ + 1) _ξ,_ ( _k_ + 1) _ξ_ + 1). Moreover, _Jξ_ ( _s_ ) = 0 for _s_ _∈_ (0 _,_ min _{_ 1 _, ξ}_ ].
Hence _Jξ_ ( _s_ ) + _ξ/s_ is a decreasing function of _s ∈_ **R** _>_ 0, and in particular, its [ _ξ, ∞_ )
maximum is taken at _s_ = _ξ_, with value 1. We analyze the function



��
log _|φ_ _[′]_ (0) _| −_ _σm −_ (




- [�]
_._



_F_ ( _s_ ) := _−s_



_m_
max



max

_i_ =1 _[e][i]_ [)] _[J][ξ]_ [(] _[s]_ [)]



It is continuous on _s_ _∈_ **R** _>_ 0 and piecewise smooth on the intervals of the form
( _kξ_ + 1 _,_ ( _k_ + 1) _ξ_ ) _,_ (( _k_ + 1) _ξ,_ ( _k_ + 1) _ξ_ + 1). For _s ≥_ _ξ_, in each of those intervals,




   
_F_ _[′]_ ( _s_ ) = _−_ log _|φ_ _[′]_ (0) _| −_ _σm −_


   
_≤−_ log _|φ_ _[′]_ (0) _| −_ _σm −_




max
1 _≤i≤m_ _[e][i]_


max
1 _≤i≤m_ _[e][i]_




- _Jξ_ ( _s_ ) +




- max _sJ_ _[′]_ ( _s_ )
1 _≤i≤m_ [(] _[e][i]_ [)]




- _Jξ_ ( _s_ ) +




- max _ξ/s_
1 _≤i≤m_ _[e][i]_



_≤−_ log _|φ_ _[′]_ (0) _|_ + _σm_ +




- max _<_ 0 _._
1 _≤i≤m_ _[e][i]_



Note that since _uh_ _< m_ and _ξ_ _≤_ _m_, we have for _n ≥_ _mD_ :




max
1 _≤i≤m_ _[e][i]_




_Jξ_ ( _n/D_ ) _._



_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_




- _O_ (1) _· O_ (1) + _σmn_ + _n_




_O_ (1) _· O_ (1)



Our discussion then shows that _h_ ( _ψD_ [(] _[n]_ [)][)] [is] [a] [decreasing] [function] [in] _[n]_ [on] [the]

requisite range _n_ _≥_ _mD_ . In fact, the same argument applies to see that _h_ ( _ψD_ [(] _[n]_ [)][)]

is a decreasing function on the whole _n_ _∈_ **N** . More precisely, for _n/D_ _≥_ _ξ_ and
_n/D_ _∈_ [ _uh, uh_ +1], we have



_r_



_k_ = _h_ +1



+




- _h_

 

_k_ =1







(7.7.4)




  
_ukbk_



_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −]_ _[n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_





_O_ (1) _· O_ (1) +



_bk_



_n_




max
1 _≤i≤m_ _[e][i]_



+ _n_




_Jξ_ ( _n/D_ ) _._


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 119


Since [�] _k_ _[h]_ =1 _[b][k]_ _[≤]_ _[σ][m]_ [,] [the] [same] [argument] [as] [above] [shows] [that]



_h_



_k_ =1



_bk −_ (



_m_
max



max

_i_ =1 _[e][i]_ [)] _[J][ξ]_ [(] _[s]_ [)]




 



_Fh_ ( _s_ ) := _−s_





 - log _|φ_ _[′]_ (0) _| −_



has negative derivative and hence _h_ ( _ψD_ [(] _[n]_ [)][) is a decreasing function in] _[ n]_ [.] [For] _[ n/D]_ _[< ξ]_

and _n/D_ _∈_ [ _uh, uh_ +1], we have



_r_



_k_ = _h_ +1




 - _h_

+ 

_k_ =1



_bk_




  
_ukbk_







_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_





_O_ (1) _· O_ (1) +



_n._




_[h]_ _k_ =1 _[b][k]_ _[≤]_ _[σ][m]_ _[<]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [, we conclude that] _[ h]_ [(] _[ψ]_ _D_ [(] _[n]_ [)]



Since [�] _k_ _[h]_



Since [�] _k_ =1 _[b][k]_ _[≤]_ _[σ][m]_ _[<]_ [ log] _[ |][φ]_ [(0)] _[|]_ [, we conclude that] _[ h]_ [(] _[ψ]_ _D_ [) is a decreasing function.]

Thus we obtain (7.7.3), giving a proof of Theorem 7.0.1 free of appeal to the
Shidlovsky type theorems from § 3.2, but under the stronger assumption that
log _|φ_ _[′]_ (0) _|_ _>_ _σm_ + max _[m]_ _i_ =1 [(] _[e][i]_ [).] [In] [particular,] [in] [a] [manner] [free] [of] [any] [of] [the] [refer-]



log _|φ_ (0) _|_ _>_ _σm_ + max _i_ =1 [(] _[e][i]_ [).] [In] [particular,] [in] [a] [manner] [free] [of] [any] [of] [the] [refer-]

ences in § 3, these remarks already suffice for proving Theorem 2.5.1 except for the
clause that _|φ_ _[′]_ (0) _| > e_ [max(] _[σ][m][,τ]_ [(] **[b]** [))] can be relaxed to _|φ_ _[′]_ (0) _| > e_ _[σ][m]_ when the _fi_ are
_a_ _priori_ supposed holonomic.



7.7.5. _Discussion_ _for_ _the_ **e** = **0** _case_ _of_ _Theorem_ _7.1.6._ As the behavior of the
function _Jξ_ is the main obstacle to devising a clean proof of our general holonomy
bounds not relying on functional bad approximability theorems for holonomic functions, and since we do not logically need an alternative proof for any of our applications, we are content (still in the context of explaining how to bypass § 3.2) for
Theorem 7.1.6 with demonstrating how to handle the case **e** = **0** and under the
seemingly mild extra condition that






 _[,]_



_j_ =1 _[b][j]_





_−_ [�] _[r]_ _j_ = _h_ ( _k_ )+1 _[u][j][b][j]_




- _L · L_ ~~�~~ _−_




- _Lrk_ _· L_ - + _αk_




log _|φ_ _[′]_




_[′]_ _rk_ [(0)] _[| −]_ [�] _j_ _[h]_ =1 [(] _[k]_ [)]



_m ≥_ max

0 _≤k≤l_











log _|φ_ _[′]_ (0) _| −_ _σm_



(7.7.6)
where, for a given _k_, we pick the _h_ ( _k_ ) with _αk_ _∈_ [ _uh_ ( _k_ ) _, uh_ ( _k_ )+1), and we recall
the convention _α_ 0 = 0. In other words, we will show without appealing to § 3.2
that when **e** = **0** and under the conditions of Theorem 7.1.6, at least one of the
dimension bounds (7.1.8) or



_j_ =1 _[b][j]_













_−_ [�] _[r]_ _j_ = _h_ ( _k_ )+1 _[u][j][b][j]_





_−_ [�] _[r]_




- _L · L_ ~~�~~ _−_




- _Lrk_ _· L_ - + _αk_




log _|φ_ _[′]_




_[′]_ _rk_ [(0)] _[| −]_ [�] _j_ _[h]_ =1 [(] _[k]_ [)]



_m ≤_ max

0 _≤k≤l_











log _|φ_ _[′]_ (0) _| −_ _σm_



(7.7.7)
is in place. In practice, we have always found that the inequality (7.7.7) is already
implied by the contrapositive of the condition inequality (7.1.8), in which case the
conclusion (7.1.8) certainly follows.

For _n/D_ _∈_ [ _αk, αk_ +1] _∩_ [ _uh, uh_ +1] (here _h_ does not need to be _h_ ( _k_ ) defined above),
the proof of Theorem 7.1.6 shows that



_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −][n]_ [ log] _[ |][φ][′]_ [(0)] _[| −]_ _[n]_ [ log] _[ r][k]_ [ +] _[ D]_ [(] _[L · L][r]_ [) +] _[ n]_



_h_ ( _ψ_ [(] _[n]_ [)]



_h_



_j_ =1



_bj_ + _D_



_r_



_j_ = _h_ +1



_ujbj,_ (7.7.8)



which, if viewed as a piecewise linear function in _s_ = _n/D_, is continuous on _s_ _∈_

[0 _, ∞_ ). The local minima can only occur at points of the form _s_ = _αk_, or over a


120 F. CALEGARI, V. DIMITROV, AND Y. TANG


line segment of slope 0. But for _n/D_ _≥_ _m_ we use as archimedean height evaluation
bound

_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −][n]_ [ log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[ D]_ [(] _[L · L]_ [) +] _[ nσ][m][,]_

which decreases monotonically in _s_ = _n/D_ . Now to show (7.7.3), which as in (7.7.1)
suffices to bypass the appeal to § 3.2 in our analysis in § 7.4, it is enough to check
that



_h_ ( _ψ_ [(] _[mD]_ [)]



min _D_ );

0 _≤k≤l_ _[h]_ [(] _[ψ]_ [(] _[α][k][D]_ [)]



_D_ ) _≤_ min



here as _αkD_ might not be an integer, by a slight abuse of notation, _h_ ( _ψD_ [(] _[α][k][D]_ [)] ) means

replacing _n_ in (7.7.8) by _αkD_ . This unfolds to the definition of the condition (7.7.6).


7.7.9. _Discussion_ _for_ _Theorem_ _7.1.13._ Under the conditions



_ξ_ _> u_ 1 _≥_ 1 _,_ _b_ 1 _>_ log _R ≥_ 0 _,_ log _|φ_ _[′]_ (0) _| > σm_ + max

1 _≤i≤m_ _[e][i][,]_

Γ(log _R, r, λ, µ_ ) _≥_ _u_ 1 log _R,_



(7.7.10)



we show independently of § 3.2 that at least one of the dimension bounds (7.1.14)
or



_m ≤_



_T_ ( _φ_ ; _r, λ, µ_ ) _−_ [�] _j_ =1 _[u][j][b][j]_

(7.7.11)
log _|φ_ _[′]_ (0) _| −_ _σm −_ (max1 _≤i≤m ei_ ) _Jξ_ ( _m_ )



_T_ ( _φ_ ; _r, λ, µ_ ) _−_ [�] _[r]_



is in place. In the practical situations of many applications, usually (7.7.11) is
expected to be a smaller bound than (7.1.14). This applies for example to our
proof of Theorem A via Example 7.5.9, where the conditions (7.7.10) are met, and
the right-hand side of (7.7.11) is negative, whereas the holonomy bound of (7.1.14)
is at _∼_ 13 _._ 8527.

Let _h∞_ ( _ψD_ [(] _[n]_ [)][)] [and] _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)][)] [denote] [the] [respective] [main] [terms] [of] [our] [bounds]

on _h_ ( _ψD_ [(] _[n]_ [)][),] [given] [in] [(][7.5.5][),] [(][7.5.4][),] [and] [(][7.5.6][)] [(for] [the] [archimedean] [estimates),]

and (7.3.13) and (7.3.11) (for the finite estimates), according to the various cases
in dependence on _n/D_ . In these notations we have _h_ ( _ψD_ [(] _[n]_ [)][) continuous in] _[ s]_ [ :=] _[ n/D]_ [,]

and hence again we only need to ensure (7.7.3).

In the case at hand, our assumptions imply _m_ _≥_ max _{χ_ 1 _, ξ, u_ 1 _, . . ., ur}_ . For
_n ≥_ _mD_, we derive for the left-hand side of (7.7.3):



Let _h∞_ ( _ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)][)] [and] _[h]_ [fin][(] _[ψ]_ _D_ [(] _[n]_ [)]




- _Jξ_ ( _n/D_ ) + _DT_ ( _r, λ, µ_ ) _._



_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −][n]_




- log _|φ_ _[′]_ (0) _| −_ _σm −_ max

1 _≤i≤m_ _[e][i]_



By the same analysis as in § 7.7.1, we derive that _h_ ( _ψD_ [(] _[n]_ [)][)] [is] [a] [decreasing] [function]

of _n_ in the range _n ≥_ max _{ξ, χ_ 1 _}D_ ; therefore for _n ≥_ _mD_, we have



_h_ ( _ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)][)] _[ ≤]_ min _D_
max _{ξ,χ_ 1 _}D≤n_ _[′]_ _<mD_ _[h]_ [(] _[ψ]_ [(] _[n]_ [)]



_D_ [)] _[.]_



It remains to consider the range _n_ _[′]_ _<_ max _{ξ, χ_ 1 _}D_ . If _ξ_ _>_ _χ_ 1, then for _s_ _[′]_ :=
_n_ _[′]_ _/D_ _∈_ [ _χ_ 1 _, ξ_ ] _∩_ [ _uh, uh_ +1], we have






 _T_ ( _r, λ, µ_ ) +



_r_



_j_ = _h_ +1



_h_

- _bj_


_j_ =1






 + _D_



_h_ ( _ψD_ [(] _[n]_ [)][) =] _[ −][n][′]_





log _|φ_ _[′]_ (0) _| −_



_ujbj_






 _,_



and therefore _h_ ( _ψD_ [(] _[n]_ [)][)] [is] [a] [decreasing] [function] [in] _[s][′]_ [in] [the] [range] [[] _[χ]_ [1] _[, ξ]_ [];] [continuity]

the gives



_h_ ( _ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)][)] _[ ≤]_ _χ_ 1 _D≤_ min _n_ _[′]_ _<mD_ _[h]_ [(] _[ψ]_ _D_ [(] _[n]_ [)]



_D_ [)] _[.]_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 121


Next we take up the range _ξ_ _≤_ _s_ _[′]_ _< χ_ 1. Here we have for _s_ _[′]_ _∈_ [ _uh, uh_ +1],







_h_ ( _ψD_ [(] _[n][′]_ [)] ) = _n_ _[′]_






 _−_ log _R_ +






_h_

- _bj_ +


_j_ =1




max
1 _≤i≤m_ _[e][i]_




_Jξ_ ( _n/D_ )










 _._



_r_



_j_ = _h_ +1



+ _D_



Γ(log _R, r, λ, µ_ ) +



_ujbj_



Since _u_ 1 _< ξ_, we have _h ≥_ 1 for these _n_ _[′]_ and then _h_ ( _ψD_ [(] _[n][′]_ [)] ) is an increasing function

of _s_ _[′]_ due to our assumption log _R < b_ 1 (while, by definition, _Jξ_ _≥_ 0).

We continue: for _u_ 1 _≤_ _s_ _[′]_ _<_ min _{ξ, χ_ 1 _}_ (if _u_ 1 _>_ _χ_ 1, then this set is empty and
move on to the next case below), we have (the _h_ in the formula may vary depending
on _s_ _[′]_ as above)



_bj_ ) + _D_









Γ(log _R, r, λ, µ_ ) +



_h_ ( _ψD_ [(] _[n][′]_ [)] ) = _n_ _[′]_ ( _−_ log _R_ +



_h_ ( _ψ_ [(] _[n][′]_ [)]



_h_



_j_ =1



_r_



_j_ = _h_ +1



_ujbj_






 _,_



also an increasing function of _s_ _[′]_ .

For _χ_ 0 _≤_ _s_ _[′]_ _<_ min _{u_ 1 _, χ_ 1 _}_,






 _,_



_h_ ( _ψD_ [(] _[n][′]_ [)] ) = _−n_ _[′]_ _·_ log _R_ + _D_



Γ(log _R, r, λ, µ_ ) +



_r_



_j_ =1



_ujbj_



is a decreasing function of _s_ _[′]_ due to our assumption log _R ≥_ 0.

Finally, for 0 _≤_ _s_ _[′]_ _< χ_ 0, we have



_r_



_j_ =1






 _._



_h_ ( _ψD_ [(] _[n][′]_ [)] ) = _D_





 _−λ_ ( _s_ _[′]_ ) _[r]_ _−_ _µs_ _[′]_ +



_ujbj_



Recall that _λ_ _>_ 0. If _µ_ _>_ 0, then _h_ ( _ψD_ [(] _[n][′]_ [)] ) is a decreasing function. If _µ_ _≤_ 0, the

critical point _s_ 0 satisfies that




- log _R −_ _µ_ �1 _/_ ( _r−_ 1)

= _χ_ 0 _,_

_rλ_



�1 _/_ ( _r−_ 1)
_≤_



_s_ 0 =




- _−µ_

_rλ_



under our assumed conditions; therefore _h_ ( _ψD_ [(] _[n][′]_ [)] ) is an increasing function on [0 _, s_ 0]

and a decreasing function on [ _s_ 0 _, χ_ 0].

The above discussion shows that



0 _≤n_ min _[′]_ _≤mD_ _[h]_ [(] _[ψ]_ _D_ [(] _[n]_ [)][) = min] _[{][h]_ [(] _[ψ]_ _D_ [(0)]



_D_ [(0)][)] _[, h]_ [(] _[ψ]_ _D_ [(] _[u]_ [1] _[D]_ [)]



_D_ [(] _[u]_ [1] _[D]_ [)] ) _, h_ ( _ψD_ [(] _[mD]_ [)]



_D_ ) _}._



Since


_h_ ( _ψD_ [(0)][) =] _[ D]_



_r_



_j_ =1



_r_



_j_ =1



_ujbj,_ _h_ ( _ψD_ [(] _[u]_ [1] _[D]_ [)] ) = _−u_ 1 _D_ log _R_ + _D_






Γ(log _R, r, λ, µ_ ) +



_ujbj_






 _,_



we have _h_ ( _ψ_ [(0)]



_D_ [(0)][)] _[ ≤]_ _[h]_ [(] _[ψ]_ _D_ [(] _[u]_ [1] _[D]_ [)]



have _h_ ( _ψD_ [)] _[ ≤]_ _[h]_ [(] _[ψ]_ _D_ [1] ) due to the assumption Γ(log _R, r, λ, µ_ ) _≥_ _u_ 1 log _R_ .

In upshot, the requisite inequality



_h_ ( _ψD_ [(] _[mD]_ [)] ) _≤_ min _D_ )

0 _≤n_ _[′]_ _<mD_ _[h]_ [(] _[ψ]_ [(] _[n][′]_ [)]


122 F. CALEGARI, V. DIMITROV, AND Y. TANG



boils down to securing that _h_ ( _ψ_ [(] _[mD]_ [)]



_j_ =1 _[u][j][b][j]_ [,] [which] [is] [equivalent] [to]



_D_ [(] _[mD]_ [)] ) _≤_ _D_ [�] _j_ _[r]_



_m ≥_



_T_ ( _r, λ, µ_ ) _−_ [�] _[r]_ _j_ =1 _[u][j][b][j]_

log _|φ_ _[′]_ (0) _| −_ _σm −_ (max1 _≤i≤m ei_ ) _Jξ_ ( _m_ ) _[.]_



In other words, we have either proved (7.7.3) and hence (7.1.14) holds, or else
(7.7.11) holds.


8. The finer holonomy bound with the Bost–Charles integral


This section combines the measure concentration input of § 6 with the Bost–
Charles refinements of § 7 to give the most accurate general holonomy bound of
all the theorems worked out in our paper. The added strengthening turns out to
be zero for the particular applications to Theorems A and C, and the theorem
becomes somewhat complicated to state, nevertheless we hope that the principle
of the abstract refinement could be useful in future applications of our holonomy
bounds.

The theoretical improvement from adding high-dimensional methods to the Bost–
Charles calculus is, as far as we were able to tell in the framework of § 2, reflected
only in the denominator term _τ_ ( **b** ; **e** ). It is inevitable to ask which of the growth integrals in § 6 versus § 7 is the smaller. In § 8.1, we present a proof by Fedor Nazarov
that the Bost–Charles integral is strictly better than the rearrangement integral.
This, in particular, implies that Theorem 7.6.4 is more precise than Theorem 6.0.2,
granting our heuristic Remark 7.6.7, and at least as far as the stated denominator
is concerned in the latter theorem. (Remark 6.6.15 indicates that the multidimensional proof in § 6 can go further than § 7 in the general denominator aspect, and
at least as far as our choice of treatment in the present section § 8.) Remark 8.1.17
further down in this section suggests that the difference in the archimedean growth
terms is usually very small, implying that little is to be lost from working with
the rearrangement integrals. For purposes of sampling and testing the holonomy
bounds with different maps _φ_, the latter integrals have the practical advantage to
allow for faster and more reliable numerical computations.

We now proceed to formulating our unifying theorem. The following sums up
the sharpest [32] of all the holonomy bounds we prove in this paper.


**Theorem** **8.0.1.** _We_ _relax_ _all_ _assumptions_ _on_ _the_ _denominators_ _in_ _Theorem_ _6.0.2,_
_and_ _allow_ _for_ _an_ _arbitrary_ _denominators_ _matrix_ **b** _∈_ _Mm×r_ ( **R** _≥_ 0) _with_ _nonnegative_
_coefficients._ _Define_



(8.0.2)



_τ_ _[♭♭]_ ( **b** ) := lim sup

_ϵ→_ 0 _,ε→_ 0



lim sup

_d→∞_




- 1
_d_ [lim sup] _N_ _→∞_




     
Den _N_ ( **b** _, ϵ, d, ε_ ) _,_



Den _N_ ( **b** _, ϵ, d, ε_ ) := [2]

_N_






_k∈_ **N** _>_ 0



max [:] _[k]_ _[≤]_ _[b][i][j]_ _[,h][ ·][ n][j][}][,]_
**n** _∈Pε_ _[d]_ [(] _[N]_ [)] _[,]_ **[i]** _[∈][V]_ _m_ _[d]_ [(] _[ϵ]_ [)][ #] _[{]_ [(] _[j, h]_ [)]



_where_ ( _j, h_ ) _runs_ _through_ _{_ 1 _, . . ., d} × {_ 1 _, . . ., r},_ _the_ _set_ _Vm_ _[d]_ [(] _[ϵ]_ [)] _[⊂{]_ [1] _[, . . ., m][}][d]_ _[is]_

_defined_ _as_



_Vm_ _[d]_ [(] _[ϵ]_ [) :=]




- **i** _∈{_ 1 _, . . ., m}_ _[d]_ : _∀i_ 0 _∈{_ 1 _, . . ., m},_



_d/m −_ _ϵd <_ # _{_ 1 _≤_ _j_ _≤_ _d | ij_ = _i_ 0 _} < d/m_ + _ϵd_ - _,_



32Possibly up to considering other _φ_ in addition to _φr_, as in Theorems 6.0.2 or 7.1.13. Such
variations are straightforward to incorporate as well, but we refrain from doing this here.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 123



_and_ _Pε_ _[d]_ [(] _[N]_ [)] _[⊂]_ [[0] _[, N]_ []] _[d][ ∩]_ **[Z]** _[d]_ _[denotes]_ _[the]_ _[subset]_ _[of]_ _[those]_ **[n]** _[for]_ _[which]_ _[the]_ _[normalized]_

([0 _,_ 1) _, µ_ Lebesgue) _discrepancy_ _of_ _{ni/N_ _}_ _[d]_ _i_ =1 _[is]_ _[≤]_ _[ε][.]_



_and_ _P_ _[d]_




_[d]_ _i_ =1 _[is]_ _[≤]_ _[ε][.]_








- _r_

 


_,_ _or_ _that_



_Assume_ _either_ _that_ log _|φ_ _[′]_ (0) _| >_ max



_h_ =1



max
1 _≤i≤m_ _[b][i,h][, τ][ ♭♭]_ [(] **[b]** [) +] _[ τ][ ♯]_ [(] **[e]** [)]



log _φ_ _[′]_ (0) _>, τ_ _[♭♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ) _and_ _all_ _fi_ _are_ _holonomic._

_Then_ _we_ _have_



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._ (8.0.3)

log _|φ_ _[′]_ (0) _| −_ ( _τ_ _[♭♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ))



_m ≤_



_Further,_ _for_ _any_ _subradii_ _sequences_ 1 = _rl_ _>_ _rl−_ 1 _>_ _· · ·_ _>_ _r_ 0 _>_ 0 _as_ _in_ _Theo-_
_rem_ _7.1.6_ _and_ _using_ _the_ _Bost–Charles_ _characteristic_ _T_ _of_ _Definition_ _7.1.2,_ _we_ _have_

[�]



( _T_ [�] ( _rk,φ_ ) _−T_ [�] ( _rk−_ 1 _,φ_ )) [2]



��




- _l_
_k_ =1



_m ≤_



**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ −]_ _m_ [1]



_m_ _k_ =1 log _rk−_ log _rk−_ 1 _._

log _|φ_ _[′]_ (0) _| −_ ( _τ_ _[♭♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ))



_m_



(8.0.4)
_Moreover,_ _if_ _the_ _s_ _[∗]_ _h_ _[for]_ _[the]_ _[given]_ _[{][r][k][}]_ _[are]_ _[defined]_ _[as]_ _[in]_ _[Theorem]_ _[7.6.4]_ _[then]_ _[we]_

_have_



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ −]_ [�] _[l]_ _h_ _[−]_ =0 [1]




_[ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ −]_ [�] _h_ =0 _[s]_ _h_ _[·]_ [ (] _[T]_ [ �][(1] _[, φ]_ [)] _[ −]_ _[T]_ [�][(] _[r][h][, φ]_ [))]

_._
log _|φ_ _[′]_ (0) _| −_ ( _τ_ _[♭♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ))




_[l]_ [1]

_h_ =0 _[s]_ _h_ _[∗]_



_m ≤_



(8.0.5)


**Remark** **8.0.6.** We observe that _τ_ _[♭♭]_ ( **b** ) _∈_ [0 _, ∞_ ) by definition. More precisely, we
have the trivial bound _τ_ _[♭♭]_ ( **b** ) _≤_ [�] _[r]_ _h_ =1 [max] _i_ _[m]_ =1 _[{][b][i,h][}]_ [.]

For the denominator matrices **b** of the form considered throughout §§ 6–7, we
have _τ_ _[♭♭]_ ( **b** ) = _τ_ _[♭]_ ( **b** ). Indeed, writing _t_ for the continuous limit of the discrete
variable _k/N_, we have in the setup of Theorem 6.0.2 _τ_ _[♭♭]_ ( **b** ) bounded above by



_r_

- lim sup

_ϵ,ε→_ 0

_h_ =1






lim sup

_d→∞_ 






_k∈_ **N** _>_ 0



max [:] _[k]_ _[≤]_ _[b][i][j]_ _[,h][ ·][ n][j][}]_
**n** _∈Pε_ _[d]_ [(] _[N]_ [)] _[,]_ **[i]** _[∈][V]_ _m_ _[d]_ [(] _[ϵ]_ [)][ #] _[{]_ [(] _[j, h]_ [)]







1
_d_ [lim sup] _N_ _→∞_











2

_N_

















_r_

_≤_ 2 

_h_ =1




- _bh_

min _{_ 1 _−_ _uh/m,_ 1 _−_ _t/bh} dt_ =
0



_r_



_h_ =1




_bh −_ _[b][h][u]_ _h_ [2]

_m_ [2]




_bh −_ _[b][h][u]_ _h_ [2]




= _τ_ _[♭]_ ( **b** ) _,_



where the inequality stems from the observation that the restriction to the _balanced_ **i**
(meaning: each _i_ 0 _∈{_ 1 _, . . ., m}_ occurs with the same asymptotic frequency 1 _/m_ )
supplies the upper bound constraint 1 _−_ _uh/m_ in the integrand on the second
line, while the restriction to the _balanced_ **n** (meaning: the components set _{nj}_
takes asymptotically the uniform distribution on [0 _, N_ ]) supplies the upper bound
constraint 1 _−_ _t/bh_ in that integrand. Moreover, equalities are reached in the case
where both **n** and **i** are arranged in non-decreasing order: _n_ 1 _≤· · ·_ _≤_ _nd_ and
_i_ 1 _≤· · ·_ _≤_ _id_ . This proves that _τ_ _[♭♭]_ ( **b** ) = _τ_ _[♭]_ ( **b** ) under the standing assumptions
throughout § 6 and § 7. (See also Lemma 6.6.7 and Remark 6.6.14.) _△_


**Example** **8.0.7.** Here is a simple example to illustrate that, for a given **b**, if
one lets **b** _[′]_ range over all arrays which dominate **b** _[′]_ _≥_ **b** coefficient-wise and which
additionally meet the constraints of Theorem 6.0.2, the inequality in _τ_ _[♭♭]_ ( **b** ) _≤_ _τ_ _[♭]_ ( **b** _[′]_ )
can be strict.

Consider **b** = [0 _,_ 1 _,_ 2] [t] . In order to use _τ_ _[♭]_, the optimal choice of **b** _[′]_ is to take
**b** _[′]_ = [0 _,_ 2 _,_ 2] [t] and we have _τ_ _[♭]_ ( **b** _[′]_ ) = [16] 9 [.] [On the other hand, we have] _[ τ][ ♭♭]_ [(] **[b]** [) =] [5] 3 [=] [15] 9 [.]


124 F. CALEGARI, V. DIMITROV, AND Y. TANG


Indeed, writing _t_ := _k/N_, we have:



2 - 1
3 _[dt]_ [ +] 2 _/_ 3



_._



1 - 2
3 _[dt]_ [ +] 4 _/_ 3




_dt_ +




- 4 _/_ 3


1




1 _−_ _[t]_
2




- _dt_



_τ_ _[♭♭]_ ( **b** ) = 2



�� 2 _/_ 3


0




1 _−_ _t_ + [1]
3



This is to be compared with


_τ_ _[♭]_ ( **b** _[′]_ ) = 2




- 2

min
0




- 2
3 _[,]_ [ 1] _[ −]_ 2 _[t]_




_dt._



To explain the difference between two formulas, we notice that in the range _t_ _∈_

[2 _/_ 3 _,_ 4 _/_ 3], for every **n** to be considered in the definition of _τ_ _[♭♭]_ ( **b** ), there are at most
(max _{_ 0 _,_ 1 _−_ _t}_ + _o_ (1)) _d_ among the _nj_ with _ij_ = 2 (corresponding to _b_ 2 _,_ 1 = 1) to
contribute to _{_ ( _j,_ 1) _|_ _k_ _≤_ _n}_, and there are at most (1 _/_ 3 + _o_ (1)) _d_ among the _nj_
with _ij_ = 3 (corresponding to _b_ 3 _,_ 1 = 2) to contribute to _{_ ( _j,_ 1) _| k_ _≤_ 2 _n}_ and both
bounds can be reached with suitable choice of **n** . _△_


8.1. **Comparison** **of** **the** **Bost–Charles** **and** **the** **Rearrangement** **integrals.**
This section, due entirely to Fedor Nazarov, treats the clean comparison of the two
integrals — beneath the empirical observation that they are practically the same in
the situations we encounter in § A, as well as in practice for most of the multivalent
cases. This theorem strictly speaking is not used for any of our proofs in the paper,
and hence it can be omitted on a first (and on a second) reading.


**Basic** **Remark** **8.1.1.** As the considerations that follow rely on the potential
theory in the plane, consider first the easier situation on the simplest of all the Lie
groups: the circle **T** . The integrable function _G_ ( _z_ ) := log _|_ 1 _−_ 1 _z|_ [,] _[G]_ [ :] **[ T]** _[ →]_ **[R]** _[ ∪{∞}]_
has the nonnegative Fourier coefficients



0 _,_ if _n_ = 0;
1
if _n_ = 0 _._
2 _|n|_ _[,]_




    _G_ �( _n_ ) :=

**T**











_G_ ( _z_ ) _z_ _[−][n]_ _µ_ Haar( _z_ ) =






**T**



1
_z_ _[−][n]_ log
_|_ 1 _−_ _z|_ _[µ]_ [Haar][(] _[z]_ [) =]



(8.1.2)
By the general Bochner theorem, the positivity of the Fourier transform implies
that _G_ ( _z_ ) is a positive-definite function on the locally compact abelian group **T** :
that is, �� [2] _[ G]_ [(] _[zw][−]_ [1][)] _[ ν]_ [(] _[z]_ [)] _[ν]_ [(] _[w]_ [)] _[≥]_ [0] [for] [all] _[reasonable]_ [signed] [measures] _[ν]_ [on] **[T]** [.]



that is, �� **T** [2] _[ G]_ [(] _[zw][−]_ [1][)] _[ ν]_ [(] _[z]_ [)] _[ν]_ [(] _[w]_ [)] _[≥]_ [0] [for] [all] _[reasonable]_ [signed] [measures] _[ν]_ [on] **[T]** [.]

_Reasonable_ here may be taken to mean _ν_ = _ν_ [+] _−_ _ν_ _[−]_ with finite positive measures
_ν_ _[±]_ satisfying - _[G ν][±]_ _[<]_ _[∞]_ [.] For any such signed measure _ν_, this computation



��



_ν_ _[±]_ satisfying - **T** _[G ν][±]_ _[<]_ _[∞]_ [.] For any such signed measure _ν_, this computation

shows more precisely that







�� 1

**T** [2][ log] _|z −_ _w|_ _[ν]_ [(] _[z]_ [)] _[ν]_ [(] _[w]_ [)]



��



_I_ ( _ν_ ) :=



(8.1.3)




 

_n∈_ **Z** ∖ _{_ 0 _}_



_|ν_ ( _n_ ) _|_ [2]

 - _≥_ 0 _,_

2 _|n|_



=



�� 1

**T** [2][ log] _|_ 1 _−_ _zw_ _[−]_ [1] _|_ _[ν]_ [(] _[z]_ [)] _[ν]_ [(] _[w]_ [) =]



where manifestly the equality holds if and only if the Fourier transform _ν_ is a scalar
                                    multiple of the Dirac mass at 0 _∈_ **T** [�] = **Z**, and that in turn is the case if and only if
_ν_ is a scalar multiple of the Haar measure _µ_ Haar. This reflects the basic potential
theory on the circle.

On the circle _|z|_ = _R_ of arbitrary radius, the left-hand side of (8.1.3) scales by the
additive summand (log _R_ ) �� _ν_ �2, and so whereas for _R_ _>_ 1 the inequality (8.1.3)



additive summand (log _R_ ) �� _ν_ �2, and so whereas for _R_ _>_ 1 the inequality (8.1.3)

is false for arbitrary measures _ν_ supported by that circle, it continues to be in
place for the measures that are _balanced_ in the sense that - _ν_ = _ν_ ( **C** ) = 0. As the



�� _ν_




- _ν_ = _ν_ ( **C** ) = 0. As the


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 125


logarithmic kernel is also invariant under additive translations, the latter remark
continues to hold for balanced measures carried by any circle in **C** . _△_


As we review next, the positivity of the energy integral is a completely general
fact about balanced measures on **C** .


8.1.4. _The energy principle._ In the Newtonian gravitational field created by a point
mass at the origin **0** _∈_ **R** _[n]_, the potential energy function _U_ : **R** _[n]_ ∖ _{_ **0** _}_ _→_ **R** is
determined by the distributional Laplace equation



∆ _U_ :=



_n_



_i_ =1



_∂_ [2] _U_

_∂x_ [2] _i_



= _−δ_ **0** _,_



namely as the fundamental solution _U_ := _Un_ [2] [of that equation, where more generally]

it is useful to consider the _Riesz_ _potential_ [Rie38] defined by




- _n_ 2



Γ



2 _[α]_ Γ - _α_ 2 - _π_



_Un_ _[α]_ [(] **[x]** [) :=]











2 _n_ log 1 for _n_ = _α_ ;

2 _π_ 2 _∥_ **x** _∥_ _[,]_



Γ



1
_n_ for _n > α >_ 0 _._
2 _∥_ **x** _∥_ _[n][−][α]_ _[,]_




- _n−α_ 2



(8.1.5)



Here, _∥_ **x** _∥_ := �� _i_ =1 _[x]_ _i_ [2] [is] [the] [Euclidean] [distance] [function] [in] **[R]** _[n]_ [.] The gravi
tational potential _U_ = _U_ [2] [is] [rotationally] [invariant] [and] [defines] [a] [kernel] [function]



Here, _∥_ **x** _∥_ :=



�� ~~_n_~~
_i_ =1 _[x]_ _i_ [2]



tational potential _U_ = _Un_ [is] [rotationally] [invariant] [and] [defines] [a] [kernel] [function]

_k_ ( **x** _,_ **y** ) := _Un_ [2][(] **[x]** _[ −]_ **[y]** [),] [which] [by] [definition] [is] [furthermore] [translationally] [invariant.]

For _n >_ 2 this kernel is also positive-definite, by the fundamental formula of Frostman and Marcel Riesz [Rie38, § I.3], which generalizes the Dirichlet energy integral

21 �� _∥∇F_ _∥_ [2] dvol, and is tantamount to the computation [Den50, Sch66, Lan72,
NS91] of the distributional Fourier transform of _U_ [2][:]



_n_ [:]



��



��



_I_ ( _ν_ ) :=


   
=



**R** _[n]_ _×_ **R** _[n][ k]_ [(] **[x]** _[,]_ **[ y]** [)] _[ ν]_ [(] **[x]** [)] _[ν]_ [(] **[y]** [) =]




- _U_ [1]



_n_

**R** _[n]_ _×_ **R** _[n][ U]_ [ 2]



_n_ [ 2][(] **[x]** _[ −]_ **[y]** [)] _[ ν]_ [(] **[x]** [)] _[ν]_ [(] **[y]** [)]



(8.1.6)
�2 _µ_ Lebesgue _._



**R** _[n]_




- _Un_ [1] _[∗]_ _[ν]_



This is the spatial analogue of the energy formula (8.1.3) for the circle. To be
more precise, this formula gives the strict positivity _I_ ( _ν_ ) _>_ 0 of the energy of
any nonzero compactly supported signed measure _ν_ = _ν_ [+] _−_ _ν_ _[−]_ on **R** _[n]_ expressible
as the difference of two finite positive Borel measures _ν_ [+] _, ν_ _[−]_ of finite energies
_I_ ( _ν_ [+] ) _, I_ ( _ν_ _[−]_ ) _<_ _∞_ . For the logarithmic kernel (the case _n_ = 2, whose proper
physical interpretation is rather in electrostatics on a plate), Riesz observed [Rie38,
§ I.4] that the analogy becomes almost perfect upon additionally requiring the
signed measure _ν_ to be _balanced_ : _ν_ ( **R** [2] ) = 0. The _energy_ _principle_ states that
for balanced signed measures subject to the above regularity conditions (with the
balancing condition being only required in the case _n_ = 2), the energy _I_ ( _ν_ ) _≥_ 0 is
nonnegative, and equality holds if and only if _ν_ = 0. This refines the uniqueness
theorem for the equilibrium probability measure of a compact. The _n_ = 2 case,
which is the one of relevance to us, is treated in detail in [Hil62, Theorem 16.4.2].


8.1.7. _Fuglede’s_ _inequality._ For completeness, we summarize the more general situation due to Fuglede [Fug60] for non-balanced measures. This is a different generalization of the _n_ = 2 case, this time to the logarithmic kernel



_n_ _[n]_ [(] **[x]** _[ −]_ **[y]** [) =] [Γ(] _[n/]_ [2)]

_[n/]_ [2]



_k_ ( **x** _,_ **y** ) := _U_ _[n]_




_[n/]_ [2)] 1

2 _π_ _[n/]_ [2] [log] _∥_ **x** _−_ **y** _∥_


126 F. CALEGARI, V. DIMITROV, AND Y. TANG


on **R** _[n]_ . For this kernel, the analog of the energy formula (8.1.6) for the case of the
balanced measures is also due to Riesz [Rie38, § I.4]:





[= 0] = _⇒_ _I_ ( _ν_ ) =
**R** _[n][ ν]_






**R** _[n]_




- _Un_ _[n/]_ [2] _∗_ _ν_



�2
_µ_ Lebesgue _≥_ 0 _,_



and more generally, Fuglede [Fug60, § 4] proves the sharp energy lower bound



�2
(8.1.8)




- ��

_·_

**R** _[n][ ν]_



_I_ ( _ν_ ) _≥_ log




- _an_
_R_



for all signed measures _ν_ on **R** _[n]_ expressible as _ν_ = _ν_ [+] _−_ _ν_ _[−]_ with _ν_ _[±]_ finite positive
measures of convergent energy integrals _I_ ( _ν_ _[±]_ ) _< ∞_ and having supp( _ν_ ) _⊆{∥_ **x** _∥≤_
_R}_, and with the optimal constant _an_ being precisely




_,_ for _n_ even;




- 1 1 1
2 [+] _[ . . .]_ [ +] _n −_ 4 [+] _n −_ 2




- 1 1 1 
_,_ for _n_ odd _._

1 [+] _[ . . .]_ [ +] _n −_ 4 [+] _n −_ 2 _[−]_ [log 2]



_an_ :=











exp


exp



The cases _a_ 1 = 1 _/_ 2 and _a_ 2 = 0 (for the case _n_ = 2 of relevance to us) are already in
de la Vallee-Poussin [dlVP49, § 47]. In any case, (8.1.8) certainly implies the requisite positivity _I_ ( _ν_ ) _≥_ 0 for all (reasonable) _balanced_ measures, and more generally,
for all measures supported by a sufficiently small ball.



8.1.9. _Michelli’s_ _criterion_ _for_ _positive-definite_ _kernels._ A different generalization,
for which we refer to [Mat97] and the references there, admits an arbitrary kernel of
the form _k_ ( **x** _,_ **y** ) = _U_ ( _∥_ **x** _−_ **y** _∥_ ), where _U_ ( _t_ ) _∈_ _C_ _[∞]_ ( **R** _>_ 0) obeys ( _−_ 1) _[n]_ [ �] _[d]_ - _n U_ ( _t_ ) _≥_



the form _k_ ( **x** _,_ **y** ) = _U_ ( _∥_ **x** _−_ **y** _∥_ ), where _U_ ( _t_ ) _∈_ _C_ _[∞]_ ( **R** _>_ 0) obeys ( _−_ 1) _[n]_ [ �] _dt_ _[d]_ - _n U_ ( _t_ ) _≥_

0 for all _n ≥_ _n_ 0, and now the additional (“balancing”) constraints on the compactly
supported signed measure _ν_ = _ν_ [+] _−ν_ _[−]_ with _I_ ( _ν_ _[±]_ ) _< ∞_ on **R** _[d]_ being - _[d]_ **[ x][m]** _[ ν]_ [(] **[x]** [) =]



_dt_



supported signed measure _ν_ = _ν_ [+] _−ν_ _[−]_ with _I_ ( _ν_ _[±]_ ) _< ∞_ on **R** _[d]_ being - **R** _[d]_ **[ x][m]** _[ ν]_ [(] **[x]** [) =]

0 for all **m** _∈_ **N** _[d]_ with _|_ **m** _| < n_ 0. The condition on _U_ ( _t_ ) is equivalent to the existence
of an integral representation for - _d_ - _n_ 0 _U_ ( _t_ ) = - _∞_ _e_ _[−][tu]_ d _α_ ( _t_ ) as a Laplace–Stieltjes







of an integral representation for - _dtd_ - _n_ 0 _U_ ( _t_ ) = �0 _∞_ _e_ _[−][tu]_ d _α_ ( _t_ ) as a Laplace–Stieltjes

transform of a _positive_ Borel measure d _α_ on **R** _>_ 0.




- _d_
_dt_



8.1.10. _Intersection_ _pairing_ _and_ _signature._ Another way of informally summarizing
this discussion [33] is to say that the infinite-dimensional quadratic form


��



_⟨µ, ν⟩_ :=



**R** _[n]_ _×_ **R** _[n][ k]_ [(] **[x]** _[,]_ **[ y]** [)] _[ µ]_ [(] **[x]** [)] _[ν]_ [(] **[y]** [)]



has one ‘ _−_ ’ sign on the space of _reasonable_ (non-balanced) signed measures on **R** _[n]_ .
For the case _n_ = 2 of relevance to the rest of § 8.1, it could be interesting to know if
a more precise connection could be drawn to the arithmetic Hodge index formula in
Arakelov theory and the computations in [BC22, § 5] that led to the Bost–Charles
double integral. Is there a proof of Nazarov’s inequality (Proposition 8.1.13 below)
that works directly into the arithmetic intersection theory framework of [BC22]?
A basic remark in the algebraic model is that for any two line bundles _L, M_ on
a polarized normal projective algebraic surface, if ( _L.L_ ) = ( _M.M_ ) and deg _L_ =
deg _M_, then ( _L.L_ ) _≤_ ( _L.M_ ) following from the Hodge index theorem for the line
bundle _L ⊗_ _M_ _[−]_ [1] .


33This is taking _n_ 0 := 1 in § 8.1.9 if we are to include the more general kernels _k_ ( _x, y_ ) there.
For arithmetic geometry, the case of relevance is _n_ = 2 and the kernel _k_ ( _z, w_ ) = _−_ log _|z −_ _w|_ .


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 127


8.1.11. _Nazarov’s_ _inequality._ Consider now the case _n_ = 2 as the complex plane
**R** [2] _[∼]_ = **C** . Then the rotation group is realized by the unitary transformations _ta_ :
_z_ _�→_ _az_, indexed by the circle points _a ∈_ **T**, and our rotationally-invariant, positivedefinite kernel is given by _k_ ( _z, w_ ) = 21 _π_ [log] _|z−_ 1 _w|_ [on] [the] **[C]** [-linear] [space] [of] [balanced]
signed measures on **C** with the regularity conditions we described. We consider
a non-constant continuous function _φ_ : **T** _→_ **C**, and for any _a_ _∈_ **T** we apply the
energy principle _I_ ( _ν_ ) _≥_ 0 to the balanced signed measure _ν_ = _νa_ := _φ∗_ ( _µ_ Haar) _−_
_t_ _[∗]_ _a_ _[φ][∗]_ [(] _[µ]_ [Haar][).] As the kernel _k_ ( _z, w_ ) is symmetric and rotationally invariant, the

resulting inequality rewrites as

�� ��



**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ ≤]_



**T** [2][ log] _[ |][aφ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[,]_



(8.1.12)
for any _a_ _∈_ **T**, and with equality holding if and only if _νa_ = 0. Integrating over
_a ∈_ **T** we get:


**Proposition** **8.1.13** (Nazarov) **.** _For_ _any_ _continuous_ _function_ _φ_ : **T** _→_ **C** _,_

�� ��



**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ ≤]_


=




_[µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]
**T** [2][ log max (] _[|][φ]_ [(] _[z]_ [)] _[|][,][ |][φ]_ [(] _[w]_ [)] _[|]_ [)]

- 1

2 _t ·_ (log _|φ_ ( _e_ [2] _[πit]_ ) _|_ ) _[∗]_ _dt,_
0



_where_ _g_ _[∗]_ _denotes_ _the_ _increasing_ _rearrangement_ (2.4.1) _of_ _a_ _continuous_ _function_
(0 _,_ 1) _→_ **R** _._ _Furthermore,_ _equality_ _holds_ _if_ _and_ _only_ _if_ _φ_ ( _z_ ) = _cz_ _[m]_ _for_ _some_ _c ∈_ **C**
_and_ _m ∈_ **Z** _._


_Proof._ Using the Poisson formula


        
log _|ax −_ _y| µ_ Haar( _a_ ) = log max ( _|x|, |y|_ )

**T**

in the termwise integration - **T** _[I]_ [(] _[ν][a]_ [)] _[ µ]_ [Haar][(] _[a]_ [)] _[ ≥]_ [0 of] [(][8.1.12][).] [The equality requires]

_νa_ = 0 for almost all _a_ _∈_ **T**, hence that _φ∗_ ( _µ_ Haar) is rotationally-invariant, and
hence that the supporting loop _φ_ ( **T** ) _⊂_ **C** is rotationally-invariant and therefore a
centered circle, and that _φ_ _[∗]_ ( _µ_ Haar) is a scalar multiple of the Haar measure of that
circle. 


in the termwise integration







In particular, we get a clean proof that the Bost–Charles integral is always
strictly majorized by the doubled Nevanlinna characteristic that we have in [CDT24]
(and not merely by the slightly larger doubled Ahlfors–Shimizu characteristic






**T**



log




~~�~~ 1 + _|φ|_ [2] _µ_ Haar



noted in [BC22, Prop. 5.4.5], which is a more basic estimate following simply by
the trivial pointwise inequality _|x −_ _y|_ [2] _≤_ (1 + _|x|_ [2] )(1 + _|y|_ [2] )):


**Corollary** **8.1.14.** _Every_ _continuous_ _function_ _φ_ : **T** _→_ **C** _satisfies_



��

**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ ≤]_ [2]






**T**



log [+] _|φ| µ_ Haar _._


128 F. CALEGARI, V. DIMITROV, AND Y. TANG



Figure 8.1.15. The plots of the Rearrangement (in solid) and the
Bost–Charles integrals (dashed) for the bivalent function _φr_ ( _z_ ) =
( _rz_ ) _−_ ( _rz_ ) [2] . Above them (dotted), the plot of 2 - [log][+] _[ |][φ][r][|][ µ]_ [Haar][.]



**T** [log][+] _[ |][φ][r][|][ µ]_ [Haar][.]







**Example** **8.1.16.** Consider the function _φr_ ( _z_ ) := _rz_ _−_ ( _rz_ ) [2] with the varying
radius _r_ . For _r_ _≥_ 1, the Bost–Charles integral amounts to



_µ_ Haar( _z_ )
����



��

**T** [2][ log] _[ |][φ][r]_ [(] _[z]_ [)] _[ −]_ _[φ][r]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [) = 2 log] _[ r]_ [ +]






**T**



log [+]



_r_
���� 1 _−_ _rz_



1

= 2 log _r_ + [1]

_πr_ [+] 72 _πr_ [2] [+] _[ . . . .]_



In comparison, a computation reveals the rearrangement integral as the explicit
function


   - 1

2 _t ·_ (log _|φr_ ( _e_ [2] _[πit]_ ) _|_ ) _[∗]_ _dt_ = 2 log _r_ + [1] �8 Li3 (1 _/r_ ) _−_ Li3 �1 _/r_ [2][��]
0 2 _π_ [2]

4 4
= 2 log _r_ + _π_ [2] _r_ [+] 27 _πr_ [2] [+] _[ . . . .]_


The comparison is pretty tight for most values of _r_, as illustrated by Figure 8.1.15.
In contrast, the Nevanlinna characteristic upper bound by




 2

**T**



_√_



log [+] _|φr| µ_ Haar = 2






_|z|_ = _r_



log [+] _|z −_ _z_ [2] _| µ_ Haar( _z_ )



5 + 1

= 4 log _r_ when _r_ _≥_

2

is quite crude. _△_



= 4 log _r_ when _r_ _≥_



**Remark** **8.1.17.** The asymptotic equivalence of the two growth characteristic
integrals at a “big” radius _|z|_ = _r_ (as observed in Example 8.1.16 and Figure 8.1.15)
seems to be a fairly general feature that reflects the near-rotational invariance of
the _φ∗_ pushforward of the uniform measure _µ_ Haar of the expanding circle _|z|_ = _r_,
considering the proof of Proposition 8.1.13 via the slice-by-slice inequality (8.1.12).
An example “in action” is in our proof of Theorem C in § 14.5. In this situation, the


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 129


Bost–Charles integral (A.6.1) compares with the rearrangement integral (A.6.3) as
follows:



��
9 _._ 963 _∼_

**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z, w]_ [)] _[ ≤]_




- 1

2 _t ·_ (log _|φ_ ( _e_ [2] _[πit]_ ) _|_ ) _[∗]_ _dt_ _∼_ 9 _._ 972 _,_
0



an improvement on the order of merely a tenth of a percent. (In contrast, the
Nevanlinna characteristic quantity 2 _T_ ( _φ_ ) = 2 - [log][+] _[ |][φ][|][ µ]_ [Haar] [from] [(][B.0.1][)] [is] [in]



Nevanlinna characteristic quantity 2 _T_ ( _φ_ ) = 2 - **T** [log][+] _[ |][φ][|][ µ]_ [Haar] [from] [(][B.0.1][)] [is] [in]

this case as big as _∼_ 14 _._ 08.)

Another example of this kind can be seen by comparing the upper bounds occurring in the two proofs of Theorem A coming from Theorem 6.0.2 and Theorem 7.6.4
respectively. The proof via Theorem 6.0.2 (with two division points, see § 13)
gives a bound in terms of rearrangement integrals of the form _m_ _<_ 13 _._ 731. On
the other hand, Theorem 7.6.4 gives a bound in terms of arithmetic intersection
numbers which are expressible as integrals which are slight generalizations of the
Bost–Charles integrals (see Lemma 7.4.5). With an analogous choice of division
points, this leads to the bound _m <_ 13 _._ 679 (see Example 7.6.8, in particular Equation 7.6.9), an improvement of less than half a percent. This comparison is not
literally an example of Proposition 8.1.13 because of the slightly modified forms of
both the integrals and the bounds arising from the convexity argument. However, it
accurately reflects the amount of improvement between the rearrangement integrals
and Bost–Charles integrals that we observed numerically without convexity. _△_


8.2. **Proof** **of** **Theorem** **8.0.1.** We firstly prove (8.0.4), which contains (8.0.3) as
a special case. We will discuss at the end how to modify the proof to get (8.0.5).

For the following, we fix an _ϵ_ _>_ 0 and the number of variables _d_ . Only at the
end of the proof we will let, firstly, _d_ _→∞_, followed by _ϵ_ _→_ 0. To compare to
§ 6 and (6.0.10), we remark that the bounds in Theorem 8.0.1 only have _τ_ _[♭♭]_ ( **b** ) in
the denominator using a high dimensional equidistribution feature, while the other
terms are the same as those in the one dimensional bounds in § 7. Therefore, to
prove Theorem 8.0.1, we only need to incorporate the feature of a balanced index
**i** = ( _i_ 1 _, . . ., id_ ) in [�] _j_ _[d]_ =1 _[f][i]_ _j_ [(] _[x][j]_ [),] [while] [we] [do] [not] [need] [an] [equidistributed] [degree] **[k]**

in **x** **[k]** as in § 6.2. This motivates the following choice for the Euclidean lattice to
underlie our auxiliary evaluation module.


8.2.1. _The_ _Euclidean_ _lattice._ Consider the free **Z** -module







_ED_ :=






**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)]



_f_ **i** ( **x** ) **Z** [1 _/x_ 1 _, . . .,_ 1 _/xd_ ] _≤D,_ (8.2.2)



where we recall that _Vm_ _[d]_ [(] _[ϵ]_ [)] _[ ⊂{]_ [1] _[, . . ., m][}][d]_ [is] [defined] [(depending] [on] [the] [fixed] [small]

positive constant _ϵ_ ) as



_Vm_ _[d]_ [(] _[ϵ]_ [) =]




- **i** _∈{_ 1 _, . . ., m}_ _[d]_ : _∀i_ 0 _∈{_ 1 _, . . ., m},_



_d/m −_ _ϵd <_ # _{_ 1 _≤_ _j_ _≤_ _d | ij_ = _i_ 0 _} < d/m_ + _ϵd_ �;



and, as usual, _f_ **i** ( **x** ) := [�] _j_ _[d]_ =1 _[f][i]_ _j_ [(] _[x][j]_ [).] [Here,] **[Z]** [[1] _[/x]_ [1] _[, . . .,]_ [ 1] _[/x][d]_ []] _[≤][D]_ [denotes] [the] [free]

**Z** -module consisting of integer polynomials in 1 _/x_ 1 _, . . .,_ 1 _/xd_, all of whose partial
degrees - with respect to each 1 _/xj_ - are at most _D_ .


130 F. CALEGARI, V. DIMITROV, AND Y. TANG


By construction, rank _ED_ = ( _D_ + 1) _[d]_ _·_ # _Vm_ _[d]_ [(] _[ϵ]_ [).] [By] [Theorem] [4.2.1] [(actually,] [the]

weak law of large numbers suffices here), we have



lim
_d→∞_



# _V_ _[d]_



_m_ [(] _[ϵ]_ [)]
= 1 _,_ thus lim
_m_ _[d]_ _d→∞_ _D_ [lim]



_D→∞_



rank _ED_

= 1 _._
_m_ _[d]_ _D_ _[d]_



In order to endow _ED_ with the suitable norm, we consider the smooth projective arithmetic scheme _X_ := ( **P** [1] [)] _[d]_ [and] [the] [natural] [very] [ample] [line] [bundle]



jective arithmetic scheme _X_ := ( **P** [1] **Z** [)] _[d]_ [and] [the] [natural] [very] [ample] [line] [bundle]

_L_ := _⊗_ _[d]_ _j_ =1 [pr] _j_ _[∗]_ _[O]_ [(1)] [on] _[X]_ [,] [where] [pr] _j_ [:] _[X]_ _[→]_ **[P]** [1] **Z** [denotes] [the] [projection] [onto] [the] _[j]_ [-]

th component. Then we can identify Γ( _X_ _, L_ _[⊗][D]_ ) with **Z** [1 _/x_ 1 _, . . .,_ 1 _/xd_ ] _≤D_, where
_xj_ := _Yj/Zj_ is an affine coordinate of the _j_ -th **P** [1] **Z** [= Proj] **[ Z]** [[] _[Y][j][, Z][j]_ [].]




_[d]_ _j_ =1 [pr] _j_ _[∗]_




_[∗]_ _j_ _[O]_ [(1)] [on] _[X]_ [,] [where] [pr] _j_ [:] _[X]_ _[→]_ **[P]** [1]



_xj_ := _Yj/Zj_ is an affine coordinate of the _j_ -th **PZ** [= Proj] **[ Z]** [[] _[Y][j][, Z][j]_ [].]

Recall that we are given a holomorphic map _φ_ : ( **D** _,_ 0) _→_ ( **P** [1] ( **C** ) _,_ 0), where “0”
can mean _xj_ = 0 for each copy of **P** [1] **C** [in] _[ X]_ **[C]** [.] [The Bost–Charles metric from][ §][ 7.3.1]



can mean _xj_ = 0 for each copy of **P** [1] **C** [in] _[ X]_ **[C]** [.] [The Bost–Charles metric from][ §][ 7.3.1]

is thus defined using _φ_ on every factor pr _[∗]_ _j_ _[O]_ [(1).] [This] [induces] [a] [Hermitian] [line]

bundle structure _L_ = ( _L, ∥· ∥L_ ~~)~~ on _L_, and in turn, as in § 7.3.3, a Euclidean lattice

  - ~~_⊗_~~ _D_ [�]

Γ _L_ 2 _X_ _, ν_ ; _L_ after we fix a smooth probability measure _ν_ on ( **P** [1] ) _[d]_ ( **C** ). The

choice of _ν_ is immaterial to the proof, since _D_ _→∞_ for the fixed _ν_ and we only need
to study the asymptotic leading order term given by the arithmetic Hilbert–Samuel

        - _⊗D_ [�]

formula for deg [�] Γ _L_ 2 _X_ _, ν_ ; _L_ . For concreteness, we pick _ν_ to be the smooth



Γ _L_ 2




_X_ _, ν_ ; _L_



~~_⊗_~~ _D_ [�]



_⊗D_ [�]




_X_ _, ν_ ; _L_



formula for deg [�] Γ _L_ 2 _X_ _, ν_ ; _L_ . For concreteness, we pick _ν_ to be the smooth

measure



_√_ _d_

- _−_ 1 - _dz_ 1 _∧· · · ∧_ _dzd ∧_ _dz_ ¯1 _∧· · · ∧_ _dz_ ¯ _d_
2 _π_  - _d_

_j_ =1 [(1 +] _[ |][z][j][|]_ [2][)][2]



_ν_ :=



_d_



_j_ =1



pr _[∗]_ _j_ _[ω]_ [FS] [=]



pr _[∗]_



with _ω_ FS =



~~_√_~~

2 _−π_ 1 (1+ _dz|∧zd|_ [2] _z_ ¯) [2] [being the Fubini–Study form on] **[ P]** [1][(] **[C]** [).] [Then, as in][ §][ 7.3.3][,]




- ~~_⊗_~~ _D_ [�]
_X_ _, L_



is defined by



the Euclidean norm _∥· ∥_ on Γ



~~_⊗_~~ _D_ [�]




  
    
_∥s∥_ :=

_X_ ( **C** )



_∥s_ ~~_∥_~~ [2] (8.2.3)

_L_ _[ν.]_



Just as in § 7.3.3, we take the orthogonal direct sum (8.2.2) of the Euclidean
lattices



**Z** [1 _/x_ 1 _, . . .,_ 1 _/xd_ ] _≤D_ = Γ( _[∼]_ _X_ _, L_ _[⊗][D]_ ) _⊂_ Γ




- _X_ _, L_ _[⊗][D]_ [�]

**R**



induced from the above norm (8.2.3) on Γ _X_ _, L_ . We use _ED_ = ( _ED, ∥· ∥_ ) to


denote this Euclidean lattice.



induced from the above norm (8.2.3) on Γ




_X_ _, L_



~~_⊗_~~ _D_ [�]



8.2.4. _Arithmetic_ _degree._ The asymptotic calculation of the arithmetic degrees of
direct images to Spec **Z** is the subject of the arithmetic Hilbert–Samuel formula:


**Lemma** **8.2.5.** _As_ _D_ _→∞,_ _we_ _have_ _the_ _following_ _asymptotics_ _of_ _arithmetic_ _de-_
_grees:_



= _[d]_

2




- _O_ (1) _· O_ (1) _D_ _[d]_ [+1] + _o_ ( _D_ _[d]_ [+1] ) _,_



deg Γ� _L_ 2




- _⊗D_ [�]
_X_ _, ν_ ; _L_



_m_ _[d]_ [(] _[ϵ]_ [)]

deg� _ED_ = _[d]_ [#] _[V]_ 2



(8.2.6)




- _O_ (1) _· O_ (1) _D_ _[d]_ [+1] + _o_ ( _D_ _[d]_ [+1] ) _._



_⊗D_ ) _∼_ = _⊗d_



_⊗D_ [�]



, where the norm



_Proof._ As Euclidean lattices, Γ( _X_ _, L_



_j_ =1 [Γ]




**P** [1]




[1] **Z** _[,][ O]_ [(1)]



is the _L_ [2] -norm using the Hermitian line bundle




**P** [1]



~~_⊗_~~ _D_ [�]



on each factor Γ




[1] **Z** _[,][ O]_ [(1)]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 131


_O_ (1) and the Fubini–Study form _ω_ FS on **P** [1] ( **C** ). Therefore, by Lemma 7.2.7, we
have



_._



= _d_ ( _D_ + 1) _[d][−]_ [1] deg Γ [�]



_⊗D_ [�]




**P** [1]



**Z** _[,][ O]_ [(1)]



deg Γ�




- ~~_⊗_~~ _D_ [�]
_X_ _, L_



Now the first assertion follows from the arithmetic Hilbert–Samuel formula (7.3.4).
The second assertion follows from the first one by (7.2.4)). 

**Remark** **8.2.7.** A proof of this calculation is also a consequence of the general
arithmetic Hilbert–Samuel formula in Krull dimension _d_ + 1. In [Zha95, Theorem 1.4], the Hilbert–Samuel formula is proven for an arithmetic variety of any
dimension and an ample Hermitian line bundle with smooth metric of pointwise
non-negative Chern form. Using the idea in [Bos99, §5] and [BC22, §§3–4], the
same formula continues to hold for an ample line bundle with a _C_ [b∆] Hermitian
metric of pointwise non-negative Chern form over an arithmetic variety of any
dimension. Thus we may also deduce Lemma 8.2.5 directly from the arithmetic
Hilbert–Samuel formula for ( _X_ _, L_ ):



_d_ +1



_L_
=



( _d_ + 1)! _[D][d]_ [+1][ +] _[ o]_ [(] _[D][d]_ [+1][)] _[.]_



deg Γ� _L_ 2




- _⊗D_ [�]
_X_ _, ν_ ; _L_



Here, _Ld_ +1 denotes the arithmetic self-intersection number - _c_ 1( _L_ ) _d_ +1 _._ [ _X_ ]. In our

situation, we write _L_ = _⊗_ _[d]_ [pr] _[∗]_ _[O]_ [(1),] [and] [expand] [the] [self-intersection] [number]



Here, _L_




_[d]_ _j_ =1 [pr] _[∗]_ _j_



situation, we write _L_ = _⊗_ _[d]_ _j_ =1 [pr] _j_ _[O]_ [(1),] [and] [expand] [the] [self-intersection] [number]

by multilinearity. The only nonzero terms come from crossing all but one of the
pr _[∗]_ _j_ _[O]_ [(1)] [factors] [once] [and] [the] [remaining] [pr] _[∗]_ _j_ _[O]_ [(1)] [factor] [twice.] [By] [the] [projection]

formula, that gives us




_[∗]_ _j_ _[O]_ [(1)] [factors] [once] [and] [the] [remaining] [pr] _[∗]_ _j_




( _d −_ 1)!




- _O_ (1) _· O_ (1) _,_



~~_d_~~ +1
= _d_



_L_




- _d_ + 1

2



and we recover Lemma 8.2.5 by this perspective also. _△_

giving8.2.8. _Evaluation_ in particular _filtration._ elementsWriting _X_ := _X_ **Q**, we can identify Spf **Q** - **x** - = _X_ [�] **0**,


_f_ **i** = _f_ **i** ( **x** ) _∈_ Γ( _X_ [�] **0** _, O_              - _X_ **0** [)] _[.]_


     
The space Γ _X_ - **0** _, L_ _[⊗][D]_ [�] of global sections of _L_ _[⊗][D]_ _|X_ - **0** [is] [then] [naturally] [identified]

with



The space Γ




_X_ - **0** _, L_ _[⊗][D]_ [�]




 
Γ _X_ - **0** _, L_ _[⊗][D]_ [�]



= **x** _[−][D]_ **Q** - **x** - =: _F_ **Q** _,_



where **x** _[−][D]_ **Q** - **x** - denotes the **Q** -vector space generated by the **x** **[k]** with _kj_ _≥−D_
for all 1 _≤_ _j_ _≤_ _d_ . Thus _f_ **i** Γ( _X_ _, L_ _[⊗][D]_ ) _⊂_ Γ( _X_ [�] **0** _, L_ _[⊗][D]_ ), and we have the injective
evaluation map



_ψD_ : _ED_ _�→_ _F_ **Q** _,_ ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[�→]_




 

**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)]



_f_ **i** _Q_ **i** _,_



where _Q_ **i** _∈_ Γ( _X_ _, L_ _[⊗][D]_ ) and ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∈]_ _[E][D]_ [.]
Similarly to § 3.1.3, we filter _F_ **Q** using the total vanishing order and then the
lexicographical ordering within every jet space:



_F_ **Q** = _F_ **Q** [(] **[0]** [)]



**Q** [(] **[0]** [)] _⊇· · · ⊇_ _F_ **Q** [(] **[n]** [)]



**Q** _⊇· · ·_ _,_


132 F. CALEGARI, V. DIMITROV, AND Y. TANG



where **n** _∈_ **N** _[d]_, and _F_ **Q** [(] **[n]** [)] := Span **Q** _{_ **x** **[m]** : **n** _≺_ **m** + _D_ or **n** = **m** + _D}_ . Here,

the total order _≺_ on **N** _[d]_ is defined in § 3.1.3, and for **m** = ( _mj_ ) _[d]_ _j_ =1 [,] [we] [define]



where **n** _∈_ **N** _[d]_, and _F_ [(] **[n]** [)]



the total order _≺_ on **N** is defined in § 3.1.3, and for **m** = ( _mj_ ) _j_ =1 [,] [we] [define]

**m** + _D_ := ( _mj_ + _D_ ) _[d]_ _j_ =1 [.] [The] [ordering] _[x]_ [1] _[, . . ., x][d]_ [of] [the] [variables] [used] [to] [define]



**m** + _D_ := ( _mj_ + _D_ ) _j_ =1 [.] [The] [ordering] _[x]_ [1] _[, . . ., x][d]_ [of] [the] [variables] [used] [to] [define]

the lexicographical ordering is immaterial to the proof. In this _≺_ -filtering notation,
since [�] _j_ _[d]_ =1 _[x]_ _j_ _[−][D]_ _∈_ Γ( _X_ _, L_ _[⊗][D]_ ) is a generator of _L_ _[⊗]_ **0** _[D]_, where we use _L_ **0** to denote




_[d]_

_j_ =1 _[x]_ _j_ _[−][D]_




_[−]_ _j_ _[D]_ _∈_ Γ( _X_ _, L_ _[⊗][D]_ ) is a generator of _L_ _[⊗]_ **0** _[D]_



since [�] _j_ =1 _[x]_ _j_ _∈_ Γ( _X_ _, L_ _[D]_ ) is a generator of _L_ **0**, where we use _L_ **0** to denote

the restriction of _L_ to the **Z** -point **x** = **0**, we observe that the **x** = **0** vanishing
order ord **0** ( _g_ ( **x** )) of a _g_ ( **x** ) _∈_ _F_ **Q** = Γ( _X_ [�] **0** _, L_ _[⊗][D]_ ) (as a regular section of _L_ _[⊗][D]_ _|X_ - **0** [,]



not as a Laurent series in **x** _[−][D]_ **Q** - **x** �) is at least _n_ if and only if _g_ ( **x** ) _∈_ _F_ **Q** [(0] _[,...,]_ [0] _[,n]_ [)]

[(] **[n]** [)]



**Q** .



We also observe that _g_ ( **x** ) _∈_ _F_ [(] **[n]** [)]



We also observe that _g_ ( **x** ) _∈_ _F_ **Q** if and only if either ord0( _g_ ( **x** )) _>_ _|_ **n** _|_ or else

ord0( _g_ ( **x** )) = _|_ **n** _|_ and the lowest lexicographical order term in the homogenous
degree _|_ **n** _|_ part in _g_ has an exponent vector **m** such that **n** _≺_ **m** . (If here one prefers
to think of _g_ as a Laurent series in **x** _[−][D]_ **Q** - **x** - rather than as a section of _L_ _[⊗][D]_ _|X_ - **0** [,]
one would have to shift all exponent vectors **n** to **n** _−_ _D_ in these statements.)

As in § 3.1.3, we use **n** [+] to denote the successor of **n** under the total order
_≺_ . The graded piece _F_ **Q** [(] **[n]** [)] _[/F]_ [ (] **Q** **[n]** [+][)] is a one dimensional **Q** -vector space generated

by the image of **x** **[n]** _[−][D]_ under the quotient map. The Euclidean lattice structure
on _F_ **Q** [(] **[n]** [)] _[/F]_ [ (] **Q** **[n]** [+][)] is given by the free rank one **Z** -module generated by the image of

**x** **[n]** _[−][D]_ and the Euclidean norm with _∥_ **x** **[n]** _[−][D]_ _∥_ = 1. Note that these Euclidean lattice
structures on graded piece are all induced from the free **Z** -module _F_ = **x** _[−][D]_ **Z** **x**
and with the Euclidean norm that has _{_ **x** **[m]** _}_ **m** _∈_ **Z** _d≥−D_ [for] [an] [orthonormal] [basis.] - 
Let _ED_ [(] _[n]_ [)] := _ψD_ _[−]_ [1]  - _F_ **Q** [(] _[n]_ [)]  - _∩_ _ED_ denote the preimage of _F_ **Q** [(] **[n]** [)] in _ED_ under _ψD_ .

Then _ψD_ induces injective maps



**Q** [(] **[n]** [)] _[/F]_ [ (] **Q** **[n]** [+][)]



**Q** [(] **[n]** [)] _[/F]_ [ (] **Q** **[n]** [+][)]



_d_ [an] [orthonormal] [basis.]

_≥−D_ [for]



Let _E_ [(] _[n]_ [)]



_D_



_D_ [(] _[n]_ [)] := _ψD_ _[−]_ [1]




- _F_ [(] _[n]_ [)]



**Q**




- _∩_ _ED_ denote the preimage of _F_ **Q** [(] **[n]** [)]



_ψ_ [(] **[n]** [)]



_D_ [(] **[n]** [)] : _ED_ [(] **[n]** [)]



_D_ [(] **[n]** [)] _[/E]_ _D_ [(] **[n]** [+][)]



_D_ [(] **[n]** [+][)] _�→_ _F_ **Q** [(] **[n]** [)] _[/F]_ [ (] **Q** **[n]** [+][)]



**Q** _._



**Q** [(] **[n]** [)] _[/F]_ [ (] **Q** **[n]** [+][)]



_D_ [(] **[n]** [)] _[/E]_ _D_ [(] **[n]** [+][)]



into the one-dimensional **Q** -vector space _F_ [(] **[n]** [)]




[ (] **Q** **[n]** [)] . Therefore rank _ED_ [(] **[n]** [)]



into the one-dimensional **Q** -vector space _F_ **Q** _[/F]_ **Q** . Therefore rank _ED_ _[/E]_ _D_ _∈_

_{_ 0 _,_ 1 _}_ for all **n** _∈_ **N** _[d]_ . Let



_D_ _[d]_ [:=] _[ {]_ **[n]** _[ ∈]_ **[N]** _[d]_ _[|]_ [ rank] _[ E]_ _D_ [(] **[n]** [)]



_V_ _[d]_



_D_ [(] **[n]** [)] _[/E]_ _D_ [(] **[n]** [+][)]



_D_ = 1 _}_



be the vanishing filtration jumps. We have # _V_ _[d]_



be the vanishing filtration jumps. We have # _VD_ [= rank] _[ E][D]_ [.]

In the next two subsections § 8.2.11 and § 8.2.29, we provide an upper bound on
the local evaluation heights _hv_ ( _ψ_ [(] **[n]** [)][) at all] _[ v]_ _[∈]_ _[M]_ **[Q]** [.] [From the definition of the local]



_D_ [) at all] _[ v]_ _[∈]_ _[M]_ **[Q]** [.] [From the definition of the local]



_D_ [(] **[n]** [)] [∖] _[E]_ _D_ [(] **[n]** [+][)]



evaluation height, we need to consider an arbitrary ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∈]_ _[E]_ _D_ [(] **[n]** [)]



evaluation height, we need to consider an arbitrary ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∈]_ _[E]_ _D_ [∖] _[E]_ _D_ and

then provide an upper bound on log _|c_ **n** _|v −_ log _∥_ ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∥][E][D][,v]_ [, where] _[ c]_ **[n]** [denotes]
the coefficient of **x** **[n]** _[−][D]_ in _s_ := [�] **i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)] _[ f]_ **[i]** _[Q]_ **[i]** [.] [Here,] _[| · |][v]_ [denotes] [the] [usual] _[v]_ [-adic]



the coefficient of **x** **[n]** _[D]_ in _s_ := [�] **i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)] _[ f]_ **[i]** _[Q]_ **[i]** [.] [Here,] _[| · |][v]_ [denotes] [the] [usual] _[v]_ [-adic]

norm on **Q** .



**i** _∈V_ _[d]_



**n** _[a]_ **[n][t][n]**



**Definition 8.2.9.** For a formal power series _F_ ( _t_ 1 _, . . ., td_ ) _∈_ _k_ _t_ 1 _, . . ., td_ =

[�]

[th]                          -                          


over a field _k_, the _n_ [th] _order_ _jet_ of _F_ is the degree- _n_ homogeneous polynomial
_Jn_ ( _F_ ) _∈_ _k_ [ _t_ 1 _, . . ., td_ ]( _n_ ) given by the sum of all the degree- _n_ terms:



_a_ **nt** **[n]** _∈_ _k_ [ **t** ]( _n_ ) _._



_Jn_ ( _F_ )( _t_ 1 _, . . ., td_ ) :=






_|_ **n** _|_ = _n_



**Remark** **8.2.10.** In earlier work [Bos01, Bos04] on the algebraization of higher
dimensional formal-analytic arithmetic varieties, it sufficed to filter the auxiliary


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 133


evaluation module using only the total vanishing order at the point **0** . That we use
the finer filtration with one-dimensional quotients has two advantages:



(1) For the estimate of _hv_ at an archimedean place _v_, using the product struc
~~_d_~~

ture of **D** _→X_ ( **C** ), we have an easy “variable by variable” subharmonic

estimate similar to [CDT21, Lemma 2.4.1]. This obviates the blowingup method in [Bos01, §4.3.2], which gives an upper bound on the Mahler
measure of the leading order jet polynomial _Jn_ ( _F_ ) _∈_ **Q** [ **x** ]( _n_ ), whereas the
quantities that need to be estimated are the individual coefficients _c_ **n** in
that leading order jet. The discrepancy in these quantities is too sensitive
in the dimension _d_ = dim _X_ **Q**, which is fixed in [Bos01] whereas we want to
have _d →∞_ at the end.
(2) The advantage for the _hv_ estimate at a non-archimedean place _v_ is crucial.

Among all **n** with _|_ **n** _|_ = _n_, due to our specific construction of _ED_, we will




under the condition that _{nj}_ _[d]_ _j_



have a much better estimate of _hv_




_ψ_ [(] **[n]** [)]



_D_



_v_ _D_ _j_ _j_ =1

has asymptotically equidistributed components. Our complete filtration
with including the lexicographical ordering allows us to take stock of this
improvement. _△_



8.2.11. _Archimedean_ _estimate._ Recall that by the same reduction argument as in
the beginning of the proof of Lemma 7.4.1, we may assume that _fi_ ( _φ_ ( _z_ )) is meromorphic on an open neighborhood of _|z| ≤_ 1, for all 1 _≤_ _i ≤_ _m_ .

For ease of notation, we use _| · |_ to denote the usual absolute value _| · |∞_ . The
broader outline of the proof is similar to [Bos01, §4.3.3], with caveat the modification we described in Remark 8.2.10(1). Given _s_ _∈_ _ψD_ [(] **[n]** [)][(] _[E]_ _D_ **[n]** [∖] _[E]_ _D_ **[n]** [+][),] [we] [will]

follow [CDT21, § 2.4] in studying the _n_ [th] (leading) order jet _Jn_ ( _φ_ _[∗]_ _s_ ) ( **z** ) _∈_ **C** [ **z** ]( _n_ )

_d_

at the point **z** = **0** _∈_ **D** . Here and in the following, we use the notation _n_ := _|_ **n** _|_,



_D_ **[n]** [∖] _[E]_ _D_ **[n]** [+]



_D_ [(] _[E]_ _D_ **[n]**



_d_

at the point **z** = **0** _∈_ **D** . Here and in the following, we use the notation _n_ := _|_ **n** _|_,

~~_d_~~

and by a slight abuse of notation, we continue to denote _φ_ : **D** _→X_ ( **C** ) for the



~~_d_~~

and by a slight abuse of notation, we continue to denote _φ_ : **D** _→X_ ( **C** ) for the

analytic morphism **x** _�→_ ( _φ_ ( _z_ 1) _, . . ., φ_ ( _zd_ )) given by _φ_ : **D** _→_ **C** diagonally on each
factor. By extension of that notation, and in a manner unifying § 6 and § 7.4, we
consider for every **r** _∈_ (0 _,_ 1] _[d]_ the analytic morphism



_φ_ **r** : **D** ~~_d_~~ _→_ **C** _d_ _�→X_ ( **C** ) _,_ **z** _�→_ ( _φ_ ( _r_ 1 _z_ 1) _, . . ., φ_ ( _rdzd_ )) _._



We will use the Poisson–Jensen formula to bound log _|c_ **n** _|_ in terms of the jet function,
then relate the resulting bound to the Chern form of _L_ by means of the Poincar´e–
Lelong formula. We follow the notations in § 7.4, and we borrow from (7.1.7)
the notation for the slopes _αk_ . In addition, for each **n** _∈_ **N** _[d]_, we define _r_ ( **n** ) :=
( _r_ ( _n_ 1) _, . . ., r_ ( _nd_ )), where



_r_ ( _t_ ) :=




- _rk,_ if _t/D_ _∈_ [ _αk, αk_ +1) _,_ (8.2.12)
1 _,_ if _t/D_ _> m._



~~_d_~~

Throughout this section, **z** = ( _z_ 1 _, . . ., zd_ ) denotes the coordinate on **D** . We use

_≃_

the trivialization _L_ _[⊗][D]_ _|_ **C** _d_ _−→O_ **C** _d_ of _L_ _[⊗][D]_ over **A** _[d]_ **C** [given] [by] **[x]** _[−][D]_ _[�→]_ **[1]** [.] [Under]



Throughout this section, **z** = ( _z_ 1 _, . . ., zd_ ) denotes the coordinate on **D**



_≃_

the trivialization _L_ _[⊗][D]_ _|_ **C** _d_ _−→O_ **C** _d_ of _L_ _[⊗][D]_ over **A** _[d]_ **C** [given] [by] **[x]** _[−][D]_ _[�→]_ **[1]** [.] [Under]

this identification, _s/_ **x** _[−][D]_ = _s ·_ **x** _[D]_ =: _G_ ( **x** ) is naturally in Γ( _X_ [�] **0** _, O_ - _X_ **0** [)] [with] [van-]
ishing order _n_ . Since our analytic _φr_ ( **n** )-pullback is defined by _xj_ = _φr_ ( _nj_ )( _zj_ ) =
( _φ_ _[′]_ (0) _· r_ ( _nj_ )) _zj_ + _O_ ( _zj_ [2][),] [we] [have] [by] [construction] [that] _[φ][∗]_ _r_ ( **n** ) _[G]_ [has] **[z]** [=] **[0]** [vanish-]

ing order _n_, with _c_ **n** _φ_ _[′]_ (0) _[n]_ [ �] _[d]_ _j_ =1 _[r]_ [(] _[n][j]_ [)] **[ z][n]** [for] [the] [lexicographically] [minimal] [term]



_≃_
_−→O_ **C** _d_ of _L_ _[⊗][D]_ over **A** _[d]_



_j_ [2][),] [we] [have] [by] [construction] [that] _[φ][∗]_ _r_



_r_ ( **n** ) _[G]_ [has] **[z]** [=] **[0]** [vanish-]




_[d]_ _j_ =1 _[r]_ [(] _[n][j]_ [)] **[ z][n]** [for] [the] [lexicographically] [minimal] [term]


134 F. CALEGARI, V. DIMITROV, AND Y. TANG



in _Jn_ ( _φ_ _[∗]_




_[∗]_ _r_ ( **n** ) _[G]_ [)] [(as] [well] [as] [the] [overall] _[≺]_ [-minimal] [term] [in] _[φ][∗]_ _r_



in _Jn_ ( _φr_ ( **n** ) _[G]_ [)] [(as] [well] [as] [the] [overall] _[≺]_ [-minimal] [term] [in] _[φ]_ _r_ ( **n** ) _[G]_ [).] [However,] [since]

we only assume in this theorem the _meromorphy_ (as opposed to the holomorphy) of
the pullbacks: _φ_ _[∗]_ _fi_ _∈M_ ( **D** ), the analytic germ _φ_ _[∗]_ _r_ ( **n** ) _[G][ ∈]_ **[C]** **[z]** [only] [extends] [mero-]



the pullbacks: _φ_ _fi_ _∈M_ ( **D** ), the analytic germ _φr_ ( **n** ) _[G][ ∈]_ **[C]** [�] **[z]** [�] [only] [extends] [mero-]

morphically, rather than holomorphically through **D** . But if we choose _h ∈O_ ( **D** ) a
holomorphic function such that _h_ (0) = 1 and all _h · φ_ _[∗]_ _fi_ _∈O_ ( **D** ) are holomorphic,



~~_d_~~

is holomorphic throughout **D**, and




_G_ ( **z** ) _∈O_




- _d_ [�]
**D**




**D**



then _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _·_




_φ_ _[∗]_ _r_ ( **n** )



has the same leading order jet _Jn_




_φ_ _[∗]_ _r_ ( **n** ) _[G]_




as _φ_ _[∗]_ _r_ ( **n** ) _[G]_ [.]




as _φ_ _[∗]_



This puts us in a position to use [CDT21, Lemma 2.4.1] for upper-bounding the
requisite coefficient _|c_ **n** _|_ in terms of the Mahler measure of the (homogeneous) poly
    -     -     -     
nomial _Jn_ _φ_ _[∗]_ _r_ ( **n** ) _[G]_ = _Jn_ _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ_ _[∗]_ _r_ ( **n** ) _[G]_, in which certainly the overall

lexicographically lowest term is the monomial _c_ **nz** **[n]** in the multidegree **n** :



_r_ ( **n** ) _[G]_



nomial _Jn_




_φ_ _[∗]_



_r_ ( **n** ) _[G]_




= _Jn_




_h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ_ _[∗]_



_d_

log _|c_ **n** _| ≤−n_ log _|φ_ _[′]_ (0) _|−_ 

_j_ =1







_µ_ Haar _._
����




  ��� _Jn_ _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ_ _[∗]_ _r_ ( **n** ) _[G]_




  ��� _Jn_ _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ_ _[∗]_ _r_



_nj_ log _r_ ( _nj_ )+



**T** _[d]_ [ log]



(8.2.13)
We can connect this to Bost’s blowing up argument in [Bos01, Equation (4.28) in
Lemma 4.13] which shows





**T** _[d]_ [ log]




  ��� _Jn_ _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ_ _[∗]_ _r_ ( **n** ) _[G]_




     _µ_ Haar _≤_
����

**T** _[d]_ [ log]



��� _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ∗r_ ( **n** ) _[G]_



_µ_ Haar
���



_µ_ Haar + _Oh_ (1) _._
���



=





**T** _[d]_ [ log]



��� _φ∗r_ ( **n** ) _[G]_



(8.2.14)
To recall Bost’s argument, write _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· G_ ( _φ_ _[∗]_ [(] **[z]** [))] [=:] [�] _[d][ c][′]_ **[z][k]** [,] [and]



**k** _∈_ **N** _[d][ c][′]_



To recall Bost’s argument, write _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· G_ ( _φ_ _[∗]_ _r_ ( **n** ) [(] **[z]** [))] [=:] [�] **k** _∈_ **N** _[d][ c]_ **k** _[′]_ **[z][k]** [,] [and]

define




_[∗]_ _r_ ( **n** ) [(] **[z]** [))] [=:] [�]



_Ut_ ( **z** ) := 

**k** _∈_ **N** _[d]_



_c_ _[′]_ **k** _[t][|]_ **[k]** _[|−][n]_ **[z][k]** _[,]_ for _t ∈_ **C** with _|t| ≤_ 1 _._ (8.2.15)



Then, by the **z** _�→_ _t_ **z** substitution,





**T** _[d]_ [ log] _[ |][U][t]_ [(] **[z]** [)] _[|][ µ]_ [Haar][(] **[z]** [) =]





_|t|_ **T** _[d]_ [ log]



��� _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ∗r_ ( **n** ) _[G]_ ��� _µ_ Haar( **z** ) _−_ _n_ log _|t|._



(8.2.16)
In particular, - **T** _[d]_ [ log] _[ |][U][t]_ [(] **[z]** [)] _[|][ µ]_ [Haar][(] **[z]** [),] [which] [by] [(][8.2.15][)] [is] [clearly] [a] [subharmonic]

function in the single complex variable _t_, only depends on that complex variable _t_
through _|t|_ by means of the right-hand side of the identity (8.2.16). Hence the value



_µ_ Haar but is
���



��� _h_ ( _z_ 1) _· · · h_ ( _zd_ ) _· φ∗r_ ( **n** ) _[G]_



of that function at _t_ = 1, which equals





**T** _[d]_ [ log]



also the _t ∈_ **T** integral of



also the _t ∈_ **T** integral of - **T** _[d]_ [ log] _[ |][U][t]_ [(] **[z]** [)] _[|][ µ]_ [Haar][(] **[z]** [),] [is] [no] [less] [than] [its] [value] [at] _[t]_ [ = 0,]

which is the left-hand side of the requisite bound (8.2.14).

Next we follow the proof idea of [Bos20, Theorem 10.5.3], along with the discussion in [BC22, §§4.2–4.3] in order to pass from smooth Green functions to _C_ [b∆] ones.
By the product structure of _L_ and the computation from the proof of Lemma 7.4.1,






THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 135



we have








_[∗]_ _r_ ( **n** ) **[x]** _[−][D][∥]_ ( _φ_ _[∗]_



_r_

**T** _[d]_ [ log] _[ ∥][φ][∗]_



_j_ ) _∥O_ ( _D_ ) _µ_ Haar




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ [Haar] [=]



_d_

  


_j_ =1 **T**



log _∥φ_ _[∗]_




_[∗]_ _r_ ( _nj_ ) [(] _[x][−]_ _j_ _[D]_



_r_ ( _nj_ ) _[O]_ [(] _[D]_ [)]




_[∗]_ _r_ ( _nj_ ) _[O]_ [(] _[D]_ [)] _[|][z]_ [=0]




+ _∥φ_ _[∗]_




_[∗]_ _r_ ( _nj_ ) [(] _[x][−][D]_ [)] _[∥]_ _φ_ _[∗]_




_._



=



_d_



_j_ =1




- 
_−_

**D**



log [+] _|z|_ _[−]_ [1] _c_ 1




_φ_ _[∗]_



(8.2.17)
Since _x_ _[−][D]_ _|x_ =0 is a **Z** -generator of the free **Z** -module _O_ ( _D_ )0, we have


_∥φ_ _[∗]_ _r_ ( _nj_ ) [(] _[x][−][D]_ [)] _[∥]_ _O_ ( _D_ ) _[|][z]_ [=0][=] _[ −]_ deg [�] _O_ ( _D_ )0 = _−D_ deg [�] _O_ (1)0 _._


Putting together (8.2.13), (8.2.14), and (8.2.17), we have







log _|c_ **n** _| −_



_r_

**T** _[d]_ [ log] _[ ∥][φ][∗]_



_r_ ( **n** ) _[s][∥]_ ( _φ_ _[∗]_




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ [Haar]



_≤−n_ log _|φ_ _[′]_ (0) _| −_



_d_



_j_ =1



_nj_ log _r_ ( _nj_ )



_r_ ( **n** ) _[s][∥]_ _φ_ _[∗]_




_[∗]_ _r_ ( **n** ) _[L]_



+






**T** _[d]_




log _|φ_ _[∗]_




_[∗]_ _r_ ( **n** ) _[G]_ [(] **[z]** [)] _[| −]_ [log] _[ ∥][φ][∗]_ _r_




_µ_ Haar + _Oh_ (1)




_[∗]_ _r_ ( **n** ) **[x]** _[−][D][∥]_ ( _φ_ _[∗]_



= _−n_ log _|φ_ _[′]_ (0) _| −_


= _−n_ log _|φ_ _[′]_ (0) _| −_


+ _D_


= _−n_ log _|φ_ _[′]_ (0) _| −_



_d_



_j_ =1


_d_



_j_ =1



_d_



_j_ =1



_nj_ log _r_ ( _nj_ ) + _D_







_nj_ log _r_ ( _nj_ ) _−_


_nj_ log _r_ ( _nj_ )



_r_

**T** _[d]_ [ log] _[ ∥][φ][∗]_




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ [Haar][ +] _[ O][h]_ [(1)]



 _d_

 


_j_ =1







 + _Oh_ (1)



deg (� _O_ (1)0) +






**D**



log [+] _|z|_ _[−]_ [1] _c_ 1( _φ_ _[∗]_ _r_



_r_ ( _nj_ ) _[O]_ [(1))]



_d_

- _T_ �( _r_ ( _nj_ ) _, φ_ ) + _Oh_ (1) _,_


_j_ =1



(8.2.18)
where _T_ [�] ( _r_ ( _nj_ ) _, φ_ )) is the Bost–Charles characteristic we defined in 7.1.2, and the
final equality derives from the projection formula [BC22, Proposition 7.2.2] applied
to the morphism ( _ι, φr_ ( _nj_ )) in Remark 7.3.2 and Lemma 7.4.5. We spell out that
last step in more detail. Following the definitions of pullback of Hermitian vector bundles in[BC22, §7.1.1.1] and the arithmetic intersection number in [BC22,
Equation 6.2.4], we have



( _ι, φr_ ( _nj_ )) _[∗]_ _O_ (1) _·_ ([0] _,_ log [+] _|z|_ _[−]_ [1] ) = deg [�] _O_ (1)0 +






**D**



log [+] _|z|_ _[−]_ [1] _c_ 1( _φ_ _[∗]_ ( _O_ (1))) _._



By the projection formula [BC22, Proposition 7.2.2] together with Lemma 7.4.5,
we derive the requisite equality


( _ι, φr_ ( _nj_ )) _[∗]_ _O_ (1) _·_ ([0] _,_ log [+] _|z|_ _[−]_ [1] ) = _T_ [�] ( _r_ ( _nj_ ) _, φ_ )) _,_


and the final line on (8.2.18) follows.


136 F. CALEGARI, V. DIMITROV, AND Y. TANG



_D_ [(] **[n]** [)] ∖ _ED_ [(] **[n]** [+][)]



We claim that (8.2.18) implies for an arbitrary ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∈]_ _[E]_ _D_ [(] **[n]** [)]



We claim that (8.2.18) implies for an arbitrary ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∈]_ _[E]_ _D_ ∖ _ED_ a

uniform upper bound:



_d_



_j_ =1



log _|c_ **n** _|−∥_ ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∥≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[|−]_



_nj_ log _r_ ( _nj_ )+ _D_



_d_

- _T_ �( _r_ ( _nj_ ) _, φ_ ))+ _o_ ( _D_ ) _._


_j_ =1



(8.2.19)
As _µ_ Haar is not a continuous measure on **D** ~~_d_~~, we begin by approximating log+ _|z|−_ 1



by a sequence ( _gk_ ) _k∈_ **N** of smooth rotationally symmetric Green functions on **D** for
the divisor [0]. Precisely, by [Bos20, page 268], we choose _gk_ _∈_ _C_ _[∞]_ ( **D** ) with
supp( _gk_ ) _⊂_ **D**, such that _gk_ ( _z_ ) = _gk_ ( _|z|_ ) and _gk_ _−_ log [+] _|z|_ _[−]_ [1] _→_ 0 uniformly on **D** .
Following the same argument as in the proof of Lemma 7.4.1 (see, for instance,

[Bos20, pages. 270–271] for the one-dimensional case), we write _π_ _[i]_ _[∂∂g][k]_ [=] _[ −][δ]_ [0][ +] _[µ][k]_ [,]

where _µk_ is a smooth probability measure on **D**, and then, denoting by _µ_ _[d]_ _k_ [the]



_d_

product measure induced from _µk_ on **D** :



_k_ [the]






**D**



~~_d_~~ [log] _[ ∥][φ]_ _r_ _[∗]_




_[∗]_ _r_ ( **n** ) **[x]** _[−][D][∥]_ _φ_ _[∗]_



_k_ [=] _[ −][D]_








_[∗]_ ( _r_ ( **n** ) _[L]_ [)] _[ µ]_ _k_ _[d]_



_d_



_j_ =1



��


**D**



_gkc_ 1( _φ_ _[∗]_ _r_ ( _nj_ ) _[O]_ [(1)) +][ �] deg _O_ (1)0



_gkc_ 1( _φ_ _[∗]_ _r_



= _−D_



_d_
�( _ι, φr_ ( _nj_ )) _[∗]_ _O_ (1) _·_ ([0] _, gk_ ) _._


_j_ =1



Moreover, since _gk_ and _µk_ are rotationally invariant, Poisson–Jensen gives:



_nj_ log _r_ ( _nj_ ) _≤_


=



log _|c_ **n** _|_ + _n_ log _|φ_ _[′]_ (0) _|_ +



_d_



_j_ =1



~~_d_~~






**D**




**D**



~~_d_~~ [log] _[ |][J][n]_ [(] _[φ]_ _r_ _[∗]_




_[∗]_ _r_ ( **n** ) _[G]_ [)] _[|][ µ]_ _k_ _[d]_



_k_ _[−]_ _[n]_



log _|z|µk_ ;




log _|Jn_ ( _φ_ _[∗]_ _r_ ( **n** ) _[G]_ [)(] **[z]** [)] _[| −]_ [log] _[ |]_ **[z]** _[|]_ **[n]** [�]



_µ_ _[d]_ _k_






**D**



and our previous argument gives






**D**



~~_d_~~ [log] _[ |][J][n]_ [(] _[φ]_ _r_ _[∗]_




_[∗]_ _r_ ( **n** ) _[G]_ [)] _[|][ µ]_ _k_ _[d]_



_k_ _[≤]_






**D**



~~_d_~~ [log] _[ |][φ]_ _r_ _[∗]_




_[∗]_ _r_ ( **n** ) _[G][|][ µ]_ _k_ _[d]_



_k_ _[.]_



_d_ _d_

Since _µk_ is smooth on **D** and **D** is compact, there exists a constant _Ck_ _>_ 0

depending only on _d, gk, φ,_ **r** (but independent of _n, D_, and _s_ ), such that _Ckφ_ _[∗]_ _[ν]_ [=]



_d_
and **D**



Since _µk_ is smooth on **D**



_r_ ( **n** ) _[ν]_ [=]




_[∗]_ _r_ ( _nj_ ) _[ω]_ [FS] _[≥]_ _[µ][d]_ _k_



_k_ [as a pointwise inequality for smooth (] _[d, d]_ [)-forms on] **[ D]**



_d_
.



_Ck_




- _d_
_j_ =1 [pr] _j_ _[∗]_




_[∗]_ _j_ _[φ][∗]_ _r_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 137


Therefore, we have


log _∥_ ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∥]_



max [1]

**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)][ log] _[ ∥][Q]_ **[i]** _[∥]_ [=] 2



_≥_ max



2 **i** _∈_ [max] _Vm_ _[d]_ [(] _[ϵ]_ [)][ log]






_X_ ( **C** )



_∥Q_ **i** ~~_∥_~~ [2] _L_ _[ν]_



_∥Q_ **i** ~~_∥_~~ [2]



_≥−_ [1]




[1] [1]

2 [log] _[ C][k]_ [ +] 2 **i** _∈_ [max] _V_ _[d]_ [(]



_m_ _[d]_ [(] _[ϵ]_ [)][ log]



( _φ_ _[∗]_




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ _k_ _[d]_






**D**



~~_d_~~ _[∥][φ]_ _r_ _[∗]_




_[∗]_ _r_ ( **n** ) _[Q]_ **[i]** _[∥]_ [2] (



_k_



_|fi_ ( _z_ ) _|_ _[d]_




[1] 
2 [log]



_r_

**D** _[d][ ∥][φ][∗]_




_[∗]_ _r_ ( **n** ) _[s][∥]_ [2] (



_≥−_ [1]

2 [log] _[ C][k][ −]_ [log]










[max]

1 _≤i≤m_

 _[m][d]_ [(] _[D]_ [ + 1)] _[d]_



1 _≤i≤m,_
_z∈_ **D**








( _φ_ _[∗]_




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ _k_ _[d]_



_k_



 [1]

 [+]



_k_ _[′]_ _[−]_ _[d]_ [ log] _[ D]_ [ +] [1]



_r_

**D** _[d][ ∥][φ][∗]_



( _φ_ _[∗]_




_> −C_ _[′]_




[1] 
2 [log]




_[∗]_ _r_ ( **n** ) _[s][∥]_ [2] (




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ _k_ _[d]_



_k_




_[∗]_ _r_ ( **n** ) _[L]_ [)] _[ µ]_ _k_ _[d]_



_≥−Ck_ _[′]_ _[−]_ _[d]_ [ log] _[ D]_ [ +]







_r_

**D** _[d]_ [ log] _[ ∥][φ][∗]_



_r_ ( **n** ) _[s][∥]_ ( _φ_ _[∗]_



_k_ _[,]_



where _C_ _[′]_



where _Ck_ _[>]_ [ 0] [is] [a] [constant] [only] [depending] [on] _[d, m,][ {][f][i][}][, g][k][, φ,]_ **[ r]** [(but] [independent]

of _n, D_, and _s_ ), and the last inequality follows from the quadratic mean — geometric

~~_d_~~

mean inequality since _µ_ _[d]_ [is] [a] [probability] [measure] [on] **[D]** (see for instance [BGS94,



~~_d_~~

mean inequality since _µ_ _[d]_ _k_ [is] [a] [probability] [measure] [on] **[D]** (see for instance [BGS94,

(1.4.10)]).



_k_ [is] [a] [probability] [measure] [on] **[D]**



We get:


_d_

       
log _|c_ **n** _| −_ log _∥_ ( _Q_ **i** ) **i** _∈Vmd_ [(] _[ϵ]_ [)] _[∥≤−]_ _[n]_ [ log] _[ |][φ][′]_ [(0)] _[| −]_

_j_ =1



_nj_ log _r_ ( _nj_ ) _−_ _n_






**D**



log _|z| µk_



_d_

+ _D_ �( _ι, φr_ ( _nj_ )) _[∗]_ _O_ (1) _·_ ([0] _, gk_ ) + _o_ ( _D_ ) _,_


_j_ =1



(8.2.20)
giving for any fixed _γ_ _≥_ 0 independent of _k_ and _D_, and for all large enough _k_ _≫_ 1:



_≤_
_D_



_j_ =1 _[n][j]_ [log] _[ r]_ [(] _[n][j]_ [)]



(8.2.21)



_′_
lim sup

_D→∞_
_|_ **n** _|≥γD_



_h∞_ ( _ψ_ [(] **[n]** [)]



_D_ [(] **[n]** [)][) +] [�] _j_ _[d]_



_d_
�( _ι, φr_ ( _nj_ )) _[∗]_ _O_ (1) _·_ ([0] _, gk_ )


_j_ =1




 
_−_ _γ_ log _|φ_ _[′]_ (0) _|_ +






**D**




   
log _|z| µk_ _,_



where the dash over the limit supremum indicates that we consider all **n** _∈VD_ _[d]_

with _|_ **n** _| ≥_ _γD_ and sharing some fixed _r_ ( **n** ) (note that there are only ( _l_ + 1) _[d]_ many
possibilities of _r_ ( **n** )). Here, remarking that log _|φ_ _[′]_ (0) _|_ _>_ 0 while the uniform limit
_gk_ _→_ log [+] _|z|_ _[−]_ [1] on **D** implies






**D**



log _|z| µk_ _→_ 0 _,_


138 F. CALEGARI, V. DIMITROV, AND Y. TANG


the meaning of “large enough _k_ ” is specified by the positivity of the term log _|φ_ _[′]_ (0) _|_ +

- **D** [log] _[ |][z][|][ µ][k]_ [.] [At] [this] [point,] [the] [requisite] [estimate] [(][8.2.19][)] [follows][34] [form] [the] [con-]

vergence




 - ( _ι, φr_ ( **n** )) _[∗]_ _O_ (1) _·_ ([0] _, gk_ ) =




 ( _ι, φr_ ( **n** )) _[∗]_ _O_ (1) _·_ ([0] _, gk_ )




- _O_ (1) _·_ ( _ι, φr_ ( **n** )) _∗_ ([0] _,_ log [+] _|z|_ _[−]_ [1] )



lim
_k→∞_



=



_d_



_j_ =1



_T_ �( _r_ ( _nj_ ) _, φ_ ) _._



Armed with (8.2.19), and using inputs from the functional bad approximability
theorems in § 3.2 (which are in place since, in all cases, the _fi_ are holonomic
functions; noting that the proof of Lemma 7.3.17 entails automatic holonomicity
from the condition log _|φ_ _[′]_ (0) _|_ _>_ [�] _h_ _[r]_ =1 [max][1] _[≤][i][≤][m][ b][i,h]_ [),] [we] [now] [estimate] [the] [total]

contribution




_· h∞_ ( _ψD_ [(] **[n]** [)][) =]






**n** _∈VD_ _[d]_



_h∞_ ( _ψD_ [(] **[n]** [)][)]






**n** _∈_ **N** _[d]_



rank




_E_ [(] **[n]** [)] _/E_ [(] **[n]** [+][)][�]



of the archimedean height showing in the right-hand side of Bost’s slopes inequality
(7.2.14).

For any _ϵ_ _[′]_ _>_ 0, Lemma 3.2.14 shows that all _D_ _≫ϵ′,{fi}_ 1 satisfy



_VD_ _[d]_ _[⊂]_ [[0] _[,]_ [ (] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ []] _[d][ .]_



(In the Lemma, we may pick _ε_ := _ϵ_ _[′]_ _/_ 2 and we consider _D_ _≫ϵ′,{fi}_ 1 such that
_ϵ_ _[′]_ _D/_ 2 _>_ _C_ ( _ε_ ).) By (8.2.19), which by definition is an upper bound on the **n** [th]



archimedean evaluation height _h∞_ ( _ψ_ **[n]**



archimedean evaluation height _h∞_ ( _ψD_ [),] [we] [have:]


- [(] **[n]** [)]



_h∞_ ( _ψ_ [(] **[n]** [)]



_D_ [)]



**n** _∈VD_ _[d]_


_≤−_ log _|φ_ _[′]_ (0) _|_





 [�]

**n** _∈VD_ _[d]_






_|_ **n** _|_  + _D_






**n** _∈VD_ _[d]_



_D_ [log] _[ r]_ [(] _[n][j]_ [) +] _[T]_ [�][(] _[r]_ [(] _[n][j]_ [)] _[, φ]_ [))]



_d_



_j_ =1





_−_ _[n][j]_




+ _o_ ( _D_ _[d]_ [+1] ) _._



(8.2.22)



34To be fully rigorous, the proof of (8.2.19) is completed by the paragraph below. We firstly
note a mild sloppiness in our formulation due to the involvement of _γ_ and the requirement to only
work with the **n** constrained by _|_ **n** _|/D_ _≥_ _γ_ . In practical terms, we use a large deviations bound
to show that _|_ **n** _|/D_ = _d_ ( _m/_ 2 + _o_ (1)) for most **n** _∈VD_ _[d]_ [,] [and] [take] _[γ]_ [=] _[d]_ [(] _[m/]_ [2] _[ −]_ _[ϵ]_ [0][)] [with] _[ϵ]_ [0] _[→]_ [0] [in]

the end. Then (8.2.21) is used for these **n**, while a trivial estimate applies to the leftover meagre
set of **n** .

In any case, here is a rigorous completion of the proof of the requisite bound (8.2.19).
For any _ϵ_ _>_ 0, we can pick _k_ _≫_ 1 (depending on _d_ ) such that - **D** [log] _[ |][z][|][ µ][k]_ _<_ _ϵ_, and

���( _ι, φr_ ( **n** )) _∗_ - _O_ (1) _·_ ([0] _, gk_ )� _−_ [�] _[d]_ _j_ =1 _[T]_ [�][(] _[r]_ [(] _[n][j]_ [)] _[, φ]_ [))] ��� _<_ _ϵ_ . For this specific _k_, we consider _D_ _≫_ 1









_−_ [�] _[d]_



_<_ _ϵ_ . For this specific _k_, we consider _D_ _≫_ 1
���



_j_ =1 _[T]_ [�][(] _[r]_ [(] _[n][j]_ [)] _[, φ]_ [))]



such that the _o_ ( _D_ ) in (8.2.20) is _< ϵD/_ 2. From (8.2.21),



_h∞_ ( _ψD_ [(] **[n]** [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_ [(0)] _[| −]_



_d_



_j_ =1



_nj_ log _r_ ( _nj_ ) + _D_



_d_



_j_ =1



_T_ �( _r_ ( _nj_ ) _, φ_ )) + _ϵ_ ( _n_ + _D_ ) _._



At this point (8.2.19) follows by Lemma 7.3.17 and Shidlovsky’s lemma, which give _n_ = _|_ **n** _|_ =
_O_ ( _dD_ ) for **n** _∈VD_ _[d]_ [.]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 139


We estimate the quantities



_T_ �( _r_ ( _nj_ ) _, φ_ ))






**n** _∈VD_ _[d]_



_d_
�( _nj/D_ ) log _r_ ( _nj_ ) _,_







_|_ **n** _|,_






**n** _∈VD_ _[d]_



_j_ =1



**n** _∈VD_ _[d]_



_d_



_j_ =1



using the following consequence of Theorem 4.2.1, to the effect that most **n** _∈VD_ _[d]_

have uniformly distributed components. Similarly to § 6.2, recall from the statement
of Theorem 8.0.1, we use _P_ _[d]_ [(] _[N]_ [)] _[⊂]_ [[0] _[, N]_ []] _[d]_ _[∩]_ **[Z]** _[d]_ [to] [denote] [the] [subset] [of] [those] **[n]**



of Theorem 8.0.1, we use _Pε_ _[d]_ [(] _[N]_ [)] _[⊂]_ [[0] _[, N]_ []] _[d]_ _[∩]_ **[Z]** _[d]_ [to] [denote] [the] [subset] [of] [those] **[n]**

for which the normalized ([0 _,_ 1) _, µ_ Lebesgue) discrepancy of _{ni/N_ _}_ _[d]_ _i_ =1 [is] _[≤]_ _[ε]_ [,] [and]



for which the normalized ([0 _,_ 1) _, µ_ Lebesgue) discrepancy of _{ni/N_ _}_ _[d]_ _i_ =1 [is] _[≤]_ _[ε]_ [,] [and]

_Bd_ _[ε]_ [(] _[N]_ [)] [to] [denote] [the] [complement] [of] _[P][ d]_ _ε_ [(] _[N]_ [)] [in] [[0] _[, N]_ []] _[d][ ∩]_ **[Z]** _[d]_ [.]


**Lemma** **8.2.23.** _There_ _is_ _a_ _function_ _c_ : (0 _,_ 1) _→_ (0 _,_ 1) _,_ _such_ _that_ _the_ _following_
_holds._

_Consider_ _an_ _ϵ_ _[′′]_ _∈_ (0 _,_ 1) _._ _Then,_ _for_ _all_ _ϵ_ _[′]_ _>_ 0 _small_ _enough_ _with_ _respect_ _to_ _ϵ_ _[′′]_ _,_




_[ d]_ _ε_ [(] _[N]_ [)] [in] [[0] _[, N]_ []] _[d][ ∩]_ **[Z]** _[d]_ [.]



_d_ _[ε]_ [(] _[N]_ [)] [to] [denote] [the] [complement] [of] _[P][ d]_ _ε_



**Lemma** **8.2.23.** _There_ _is_ _a_ _function_ _c_ : (0 _,_ 1) _→_ (0 _,_ 1) _,_ _such_ _that_ _the_ _following_
_holds._




_V_ _[d]_



_d_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)]







= _O_



#



_D_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ][′′]_



lim
_D→∞_



# _VD_ _[d]_




_e_ _[−][c]_ [(] _[ϵ][′′]_ [)] _[d]_ [�] _,_



_where_ _the_ _implicit_ _coefficient_ _is_ _absolute._



_d_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)]




_≤_ # _B_ _[ϵ][′′]_



_d_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [),] [and] [recall] [that]



_Proof._ Note that #




_V_ _[d]_



_D_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ][′′]_



= 1 _._
_m_ _[d]_ _D_ _[d]_



lim
_d→∞_ _D_ [lim] _→∞_



# _V_ _[d]_



# _VD_

[rank] _[ E][D]_
_m_ _[d]_ _D_ _[d]_ [=] _m_ _[d]_ _D_ _[d]_



Hence, it suffices to show that lim _D→∞_ _d_ _m_ _[d]_ _D_ _[d]_ = _O_ ( _e_ _[−][cd]_ ) for some _c_ =

_c_ ( _ϵ_ _[′′]_ ) _>_ 0 and a small enough _ϵ_ _[′]_ .



Hence, it suffices to show that lim _D→∞_



# _B_ _[ϵ][′′]_



_d_ _[ϵ]_ [(][(] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [)]



By Theorem 4.2.1, we have

lim _d_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)] _[ /]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)] _[d]_ [=] _[ O]_ [(] _[e][−][c]_ [0][(] _[ϵ][′′]_ [)] _[d]_ [))] _[,]_
_D→∞_ [#] _[B][ϵ][′′]_

with a certain _c_ 0( _ϵ_ _[′′]_ ) _>_ 0 and an absolute implicit coefficient. For _ϵ_ _[′]_ sufficiently
small in terms of _c_ 0( _ϵ_ _[′′]_ ), we will have lim _D→∞_ (( _m_ + _ϵ_ _[′]_ ) _D_ ) _[d]_ _/_ ( _mD_ ) _[d]_ = _O_ ( _e_ _[c]_ [0][(] _[ε][′′]_ [)] _[d/]_ [2] ).
We obtain the desired bound with _c_ := _c_ 0 _/_ 2. 

Now, for an arbitrary _ϵ_ _[′′]_ _>_ 0, we pick the sufficiently small _ϵ_ _[′]_ _>_ 0 as guaranteed
by Lemma 8.2.23, and apply Lemma 3.2.14 as discussed above to obtain that _VD_ _[d]_ _[⊂]_

[0 _,_ ( _m_ + _ϵ_ _[′]_ ) _D_ ] _[d]_ for _D_ _≫_ 1. We obtain:



��



_D_ _[d]_ _[|]_ **[n]** _[|]_







_D_ _[d]_ _[∩][P][ ϵ]_ _d_ _[′′]_



_≥_ lim
_d→∞_ _D_ [lim] _→∞_




_[ ϵ]_ _d_ _[′′]_ (( _m_ + _ϵ_ _[′]_ ) _D_ ) _[|]_ **[n]** _[|]_







**n** _∈V_ _[d]_



_dD_ # _VD_ _[d]_



_dD_ # _V_ _[d]_



lim
_d→∞_ _D_ [lim] _→∞_



_dm_ _[d]_ _D_ _[d]_ [+1]



**n** _∈V_ _[d]_




[)] _[D]_ [))(] _[m]_ [ +] _[ ϵ][′]_ [)(1] _[ −]_ [2] _ϵ_ _[′′]_ ) _/_ 2

# _V_ _[d]_



_√_




_[ ϵ]_ _d_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [))(] _[m]_ [ +] _[ ϵ][′]_ [)(1] _[ −]_ [2]



_≥_ lim
_d→∞_ _D_ [lim]



(# _V_ _[d]_



_D_ _[d]_ _[∩]_ _[P][ ϵ]_ _d_ _[′′]_



_D→∞_



_√_



_√_ _D_

= ( _m_ + _ϵ_ _[′]_ )(1 _−_ 2 _ϵ_ _[′′]_ ) _/_ 2 _._



_ϵ_ _[′′]_ ) _/_ 2 _._



Here, the second inequality follows upon remarking that the definition of the dis
_√_

crepancy function implies _|_ **n** _| ≥_ _dD_ ( _m_ + _ϵ_ _[′]_ )(1 _−_ 2 _ϵ_ _[′′]_ ) _/_ 2 for all **n** _∈_ _P_ _[ϵ][′′]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [);]



_√_



_ϵ_ _[′′]_ ) _/_ 2 for all **n** _∈_ _P_ _[ϵ][′′]_



crepancy function implies _|_ **n** _| ≥_ _dD_ ( _m_ + _ϵ_ _[′]_ )(1 _−_ 2 _ϵ_ _[′′]_ ) _/_ 2 for all **n** _∈_ _Pd_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [);]

and the last equality follows from Lemma 8.2.23 which implies that, for fixed _ϵ_ _[′′]_ _, ϵ_ _[′]_,




_[ ϵ]_ _d_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)]



lim
_d→∞_ _D_ [lim] _→∞_



# _V_ _[d]_



_D_ _[d]_ _[∩]_ _[P][ ϵ]_ _d_ _[′′]_



# _VD_ _[d]_




- 1 _−_ _O_ ( _e_ _[−][c]_ [(] _[ϵ][′′]_ [)] _[d]_ ) = 1 _._



= lim

_d→∞_



= lim


140 F. CALEGARI, V. DIMITROV, AND Y. TANG


Now we let _ϵ_ _[′′]_ _→_ 0 (this will force _ϵ_ _[′]_ _→_ 0). We get:



��



_D_ _[d]_ _[|]_ **[n]** _[|]_



_≥_ _[m]_ (8.2.24)

2 _[.]_







lim
_d→∞_ _D_ [lim] _→∞_



_dm_ _[d]_ _D_ _[d]_ [+1]



**n** _∈V_ _[d]_



Similarly, still directly from the definition of the discrepancy function, we have the
following evaluation for all **n** _∈V_ _[d]_ _[∩]_ _[P][ ϵ][′′]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [):]



_D_ _[d]_ _[∩]_ _[P][ ϵ]_ _d_ _[′′]_




_[ ϵ]_ _d_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [):]



_d_



_j_ =1




- 
_−_ ( _nj/D_ ) log _r_ ( _nj_ ) + _T_ [�] ( _r_ ( _nj_ ) _, φ_ ))





_−_ ( _nj/D_ ) log _r_ ( _nj_ ) + _T_ [�] ( _r_ ( _nj_ ) _, φ_ ))




_,_




_d_ ( _ϵ_ _[′]_ +



= _[d]_

_m_



_l_



_k_ =0




( _αk_ +1 _−_ _αk_ ) _T_ [�] ( _rk, φ_ ) _−_ [1]



_k_ +1 _[−]_ _[α]_ _k_ [2]
2 [(] _[α]_ [2]



_√_




 
_ϵ_ _[′′]_ ) _,_



_k_ [) log] _[ r][k]_




+ _O_



(8.2.25)
recalling the notations (7.1.7) and (8.2.12). (The implicit coefficient here depends
linearly on _m|_ log _r_ 0 _|_ + _T_ [�] (1 _, φ_ ).) A partial summation now gives












- 
_−_ ( _nj/D_ ) log _r_ ( _nj_ ) + _T_ [�] ( _r_ ( _nj_ ) _, φ_ ))

_dm_ _[d]_ _D_ _[d]_







_D_ _[d]_ _[∩][P][ ϵ]_ _d_ _[′′]_




- _d_
_j_ =1




_[ ϵ]_ _d_ (( _m_ + _ϵ_ _[′]_ ) _D_ )



lim
_d→∞_ _D_ [lim] _→∞_



lim
_d→∞_ _D_ [lim] _→∞_











**n** _∈V_ _[d]_



= _T_ (1 _, φ_ ) _−_ [1]

[�] 2 _m_



_l_



_k_ =1



( _T_ [�] ( _rk, φ_ ) _−_ _T_ [�] ( _rk−_ 1 _, φ_ )) [2]

log _rk −_ log _rk−_ 1



+ _O_ (( _ϵ_ _[′]_ +



_√_

_ϵ_ _[′′]_ )) _,_



(8.2.26)
and the last error term goes to 0 once we take _ϵ_ _[′′]_ _→_ 0 (which implies _ϵ_ _[′]_ _→_ 0).

Further, for all **n** _∈VD_ _[d]_ [,] [we] [certainly] [have] [the] [following] [trivial] [bound]



_d_

 

_j_ =1


and thus




- 
_−_ ( _nj/D_ ) log _r_ ( _nj_ ) + _T_ [�] ( _r_ ( _nj_ ) _, φ_ )) _≤_ _d_ ( _m_ + _ϵ_ _[′]_ ) _|_ log _r_ 0 _|_ + _dT_ [�] (1 _, φ_ ) _,_





_−_ ( _nj/D_ ) log _r_ ( _nj_ ) + _T_ [�] ( _r_ ( _nj_ ) _, φ_ ))



= 0 _._
_dm_ _[d]_ _D_ _[d]_











_D_ _[d]_ _[∩][B]_ _d_ _[ϵ][′′]_



_d_ _[ϵ]_ [((] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [)]




- _d_
_j_ =1



lim
_d→∞_ _D_ [lim] _→∞_



**n** _∈V_ _[d]_



(8.2.27)
Combining (8.2.22), (8.2.24), (8.2.26), and (8.2.27), we arrive at our total archimedean
evaluation height bound:



(8.2.28)







_D_ _[d]_ _[h][∞]_ [(] _[ψ]_ _D_ [(] **[n]** [)]











_D_ [)]



lim
_d→∞_ _D_ [lim] _→∞_











**n** _∈V_ _[d]_



_dm_ _[d]_ _D_ _[d]_ [+1]



_≤−_ _[m]_

2 [log] _[ |][φ][′]_ [(0)] _[|]_ [ +] _[T]_ [�][(1] _[, φ]_ [)] _[ −]_ 2 [1] _m_



_l_



_k_ =1



( _T_ [�] ( _rk, φ_ ) _−_ _T_ [�] ( _rk−_ 1 _, φ_ )) [2]

log _rk −_ log _rk−_ 1



_._



8.2.29. _Non-archimedean_ _estimate._ The main idea here is similar to § 6.6.
Let _h_ fin( _ψ_ [(] **[n]** [)][)] [denote] [�] ∤ _[h][v]_ [(] _[ψ]_ [(] **[n]** [)][).] [For] **[n]** _[∈V]_ _[d]_ [and] [a] [prime] _[p]_ [,] [by]



_v_ ∤ _∞_ _[h][v]_ [(] _[ψ]_ _D_ [(] **[n]** [)]



_D_ [and] [a] [prime] _[p]_ [,] [by] [definition,]



_D_ [)] [denote] [�]



_D_ [).] [For] **[n]** _[∈V]_ _[d]_



_hp_ ( _ψ_ [(] **[n]** [)]



_hp_ ( _ψD_ [)] [is] [log] _[ p]_ [times] [the] [maximal] _[p]_ [-adic] [valuation] _[v][p,]_ **[n]** [of] [the] [denominators] [of]

the ( **n** _−_ _D_ )-th coefficient of [�] **i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)] _[ f]_ **[i]** _[Q]_ **[i]** [across] [all] [(] _[Q]_ **[i]** [)] **[i]** _[∈][V]_ _m_ _[d]_ [(] _[ϵ]_ [)] _[∈]_ _[E][D]_ [.] [Since] [all]



the ( **n** _−_ _D_ )-th coefficient of [�] **i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)] _[ f]_ **[i]** _[Q]_ **[i]** [across] [all] [(] _[Q]_ **[i]** [)] **[i]** _[∈][V]_ _m_ _[d]_ [(] _[ϵ]_ [)] _[∈]_ _[E][D]_ [.] [Since] [all]

_Q_ **i** ( **x** ) are **Z** -linear combinations of monomials **x** **[k]** with **k** _∈_ [ _−D,_ 0] _[d]_, it follows that
_vp,_ **n** is at most the maximum of the _p_ -adic valuations of the denominators of the


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 141


**x** **[m]** coefficients of all _f_ **i** ( **x** ) for all **m** with ( _nj_ _−_ _D_ ) [+] _≤_ _mj_ _≤_ _nj_ for all 1 _≤_ _j_ _≤_ _d_ ;
here for once we write ( _nj_ _−_ _D_ ) [+] := max( _nj_ _−_ _D,_ 0). We consider separately the

- _rh_ =1 [[1] _[, . . ., b][i,h][n]_ []] [and] [the] _[n][e][i]_ [pieces] [of] [the] _[p]_ [-denominators] [of] [the] [coefficients] [of]
_fi_ ( _x_ ):



val _p_ ([1 _, . . ., bij_ _,_ 1 _· mj_ ] _· · ·_ [1 _, . . ., bij_ _,r · mj_ ])








_vp,_ _[♭]_ **n** [:=] max

**m** _⪯_ **n** _,_ **i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)]





_d_

�







_j_ =1



 _[,]_



_eij_ val _p_ (max _{mj,_ 1 _}_ )








_v_ _[♯]_



_p,_ **n** [:=] max
**i** _∈V_ _[d]_ [(]





_d_

�












**i** _∈Vm_ [(] _[ϵ]_ [)]

( _nj_ _−D_ ) [+] _≤mj_ _≤nj_ _,∀_ 1 _≤j≤d_



_j_ =1



 _[,]_



where val _p_ denotes the usual _p_ -adic valuation with val _p_ ( _p_ ) = 1. Here we use the
convention that for _mj_ = 0, we set [1 _, . . ., bij_ _,h · mj_ ] = 1. By definition, we have



_p,_ _[♭]_ **n** [+] _[ v][♯]_



_vp,_ **n** _≤_ _v_ _[♭]_



_p,_ **n** _[.]_ (8.2.30)



We continue with the notations from § 8.2.11; in particular, _V_ _[d]_



by Lemma 3.2.14. We firstly discuss _vp,_ _[♭]_ **n** [.] [For] [the] [case] **[n]** _[ ∈V]_ _D_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [),]

we stick to the trivial bound. Observe that [�] _h_ _[r]_ =1 [[1] _[, . . .,]_ [ (max][1] _[≤][i][≤][m][ b][i,h]_ [)] _[ ·][ n]_ []] [is] [a]



by Lemma 3.2.14. We firstly discuss _v_ _[♭]_



_p,_ _[♭]_ **n** [.] [For] [the] [case] **[n]** _[ ∈V]_ _D_ _[d]_



_D_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ][′′]_



_D_ _[d]_ _[⊂]_ [[0] _[,]_ [ (] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ []] _[d]_



we stick to the trivial bound. Observe that [�] _h_ =1 [[1] _[, . . .,]_ [ (max][1] _[≤][i][≤][m][ b][i,h]_ [)] _[ ·][ n]_ []] [is] [a]

multiple of the denominators of the _x_ _[n]_ -coefficients of all _f_ 1 _, . . ., fm_ . By the prime
number theorem, it follows that




   
max
1 _≤i≤m_ _[b][i,h]_






_p_



_vp,_ _[♭]_ **n** [log] _[ p][ ≤]_



_v_ _[♭]_




- _r_

 

_h_ =1



_|_ **n** _|_ + _o_ ( _|_ **n** _|_ ) _._ (8.2.31)



_D_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ][′′]_



Summing over all **n** _∈VD_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [), so that in particular] _[ |]_ **[n]** _[| ≤]_ _[d]_ [(] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [,]

we have, as _d →∞_ :



Summing over all **n** _∈V_ _[d]_



��



_D_ _[d]_ _[∩][B]_ _d_ _[ϵ][′′]_



_p,_ **n** [log] _[ p]_











_d_ _[ϵ]_ [((] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [)]



_p_ _[v][♭]_



lim sup

_D→∞_


_≤_ lim sup

_D→∞_



**n** _∈V_ _[d]_



_dm_ _[d]_ _D_ _[d]_ [+1]


( [�] _[r]_ _h_ =1 [max][1] _[≤][i][≤][m][ b][i,h]_ [) (] _[m]_ [ +] _[ ϵ][′]_ [)] _[Dd]_



_D_ _[d]_ _[∩]_ _[B]_ _d_ _[ϵ][′′]_







# _V_ _[d]_



_d_ _[ϵ]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)]
_m_ _[d]_ _D_ _[d]_





= _od→∞_ (1) _._




   
max
1 _≤i≤m_ _[b][i,h]_



_dD_


( _m_ + _ϵ_ _[′]_ ) _e_ _[−][c]_ [(] _[ε][′′]_ [)] _[d]_



= _O_



�� _r_

 

_h_ =1



(8.2.32)
For the case **n** _∈V_ _[d]_ _[∩]_ _[P][ ϵ][′′]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [):] [at] [a] [fixed] _[p]_ [,] [our] [assumption] [on] [the] [de-]



_D_ _[d]_ _[∩]_ _[P][ ϵ]_ _d_ _[′′]_



For the case **n** _∈VD_ _[d]_ _[∩]_ _[P][ ϵ]_ _d_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [):] [at] [a] [fixed] _[p]_ [,] [our] [assumption] [on] [the] [de-]

nominator types of the _fi_ says that the _p_ -adic valuation of the denominators of the
coefficients of all the monomials with exponent vectors _⪯_ **n** in _f_ **i** is at most



_d_

- val _p_


_j_ =1



�[1 _, . . ., bij_ _,_ 1 _· nj_ ] _· · ·_ [1 _, . . ., bij_ _,r · nj_ ]� ;



for _p >_ ~~�~~ (max _i,h bi,h_ )( _m_ + _ϵ_ _[′]_ ) _D_, this equals # _{_ ( _j, h_ ) : _p ≤_ _bij_ _,hnj}_ .

Therefore, by the prime number theorem and the definition of _τ_ _[♭♭]_ ( **b** ), we have



��



_D_ _[d]_ _[∩][P][ ϵ]_ _d_ _[′′]_



_≤_ [1]

2 [(] _[m]_ [ +] _[ ϵ][′]_ [)] _[τ][ ♭♭]_ [(] **[b]** [) +] _[ o][ϵ][′′][→]_ [0][(1)] _[.]_


(8.2.33)



_p,_ **n** [log] _[ p]_








_[ ϵ]_ _d_ (( _m_ + _ϵ_ _[′]_ ) _D_ )







_p_ _[v]_ _p,_ _[♭]_



lim
_d→∞_ _D_ [lim] _→∞_



**n** _∈V_ _[d]_



_dm_ _[d]_ _D_ _[d]_ [+1]


142 F. CALEGARI, V. DIMITROV, AND Y. TANG


Combining (8.2.32) and (8.2.33), we get (noting that _ϵ_ _[′′]_ _→_ 0 has, by implication,
_ϵ_ _[′]_ _→_ 0):



��



_≤_ [1] (8.2.34)

2 _[mτ][ ♭♭]_ [(] **[b]** [)] _[.]_



_p,_ **n** [log] _[ p]_











_p_ _[v][♭]_



lim
_d→∞_ _D_ [lim] _→∞_



**n** _∈V_ _[d]_



_dm_ _[d]_ _D_ _[d]_ [+1]



_D_



Finally, we turn to _vp,_ _[♯]_ **n** [.] [For] [any] **[n]** _[∈V]_ _D_ _[d]_ _[⊂]_ [[0] _[,]_ [ (] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ []] _[d]_ [,] [at] [a] [given] _[p]_ [,] [we]

defined _vp,_ _[♯]_ **n** [as] [the] [maximal] [valuation] [of] [the] [denominators] [of] [the] [coefficients] [of] [all]

monomials [�] _j_ _[d]_ =1 _[x]_ _j_ _[m][j]_ _/mejij_ ranging over all **i** _∈_ _Vm_ _[d]_ [(] _[ϵ]_ [)] [and] [all] [exponent] [vectors] **[m]**



Finally, we turn to _v_ _[♯]_



_p,_ _[♯]_ **n** [.] [For] [any] **[n]** _[∈V]_ _[d]_




_[d]_

_j_ =1 _[x]_ _j_ _[m][j]_



_ejij_ ranging over all **i** _∈_ _Vm_ _[d]_



monomials [�] _j_ =1 _[x]_ _j_ _/mj_ ranging over all **i** _∈_ _Vm_ [(] _[ϵ]_ [)] [and] [all] [exponent] [vectors] **[m]**

such that ( _nj_ _−_ _D_ ) [+] _≤_ _mj_ _≤_ _nj_ for all 1 _≤_ _j_ _≤_ _d_ . It satisfies



_j_ _/mj_






_eij_ val _p_ ([max _{nj_ _−_ _D,_ 1 _}, . . ., nj_ ])








_v_ _[♯]_



**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)]



_p,_ **n** _[≤]_ [max]





_d_

�








_j_ =1










val _p_ ([max _{nj_ _−_ _D,_ 1 _}, . . ., nj_ ]) _._



(8.2.35)



_≤_




max
1 _≤i≤m_ _[e][i]_




- _d_

 

_j_ =1



It is here that we use the cutoff parameter _ξ_ of the defining formula (6.0.5). Summing over all _p ≥_ _ξD_, we derive the estimate




- val _p_ ([max _{nj_ _−_ _D,_ 1 _}, . . ., nj_ ]) log _p._


_p≥ξD_




- _d_

 

_j_ =1






_p≥ξD_



_vp,_ _[♯]_ **n** [log] _[ p][ ≤]_




max
1 _≤i≤m_ _[e][i]_



(8.2.36)
Since the **n** _∈_ _Pd_ _[ϵ][′′]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [)] [have] [uniformly] [distributed] [components] [up] [to] [nor-]

malized discrepancy _≤_ _ϵ_ _[′′]_, Lemma 5.0.4 with the prime number theorem yields



(8.2.37)
















_vp,_ _[♯]_ **n** [log] _[ p]_











_D_ _[d]_ _[∩][P][ ϵ]_ _d_ _[′′]_



**n** _∈V_ _[d]_




_[ ϵ]_ _d_ (( _m_ + _ϵ_ _[′]_ ) _D_ )



 _p≥ξD_




     
_ϵ_ _[′′]_ ) + _o_ ( _D_ _[d]_ [+1] ) _._




max
1 _≤i≤m_ _[e][i]_




- _√_
1 + _O_ (



_≤_ _d_




( _m_ + _ϵ_ _[′]_ ) _[d][−]_ [1] _D_ _[d]_ [+1] _Iξ_ _[m]_ [+] _[ϵ][′]_ ( _ξ_ )




( _m_ + _ϵ_ _[′]_ ) _[d][−]_ [1] _D_ _[d]_ [+1] _I_ _[m]_ [+] _[ϵ][′]_



The complementary meagre set of **n** is once again handled by the trivial estimate:



_p,_ **n** [log] _[ p]_



��
max
1 _≤i≤m_ _[e][i]_





= _O_




- ( _m_ + _ϵ_ _[′]_ ) _e_ _[−][c]_ [(] _[ϵ][′′]_ [)] _[d]_







��



_p≥ξD_ _[v][♯]_



_D_ _[d]_ _[∩][B]_ _d_ _[ϵ][′′]_



**n** _∈V_ _[d]_



_d_ _[ϵ]_ [((] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [)]



_dm_ _[d]_ _D_ _[d]_ [+1]



= _od→∞_ (1) _._

(8.2.38)
Therefore, taking _d →∞_ and noting again that _ϵ_ _[′′]_ _→_ 0 entails _ϵ_ _[′]_ _→_ 0, we arrive
at the limit majorization



��



_p,_ **n** [log] _[ p]_







_≤_







(max1 _≤i≤m_ _ei_ ) _Iξ_ _[m]_ [(] _[ξ]_ [)]

_._ (8.2.39)
_m_



_p≥ξD_ _[v][♯]_



lim
_d→∞_ _D_ [lim] _→∞_



**n** _∈V_ _[d]_



_D_



_dm_ _[d]_ _D_ _[d]_ [+1]



It remains to estimate the _p_ _≤_ _ξD_ contribution. Here we use the fact that the
multi-index **i** _∈_ _Vm_ _[d]_ [(] _[ϵ]_ [)] [is] _[ϵ]_ [-balanced.] [Therefore,] [once] [again] [by] [the] [prime] [number]

theorem (indicating that we only count val _p_ = 1), we have asymptotically as _D_ _→_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 143



_∞_ :











_p≤ξD_



_vp,_ _[♯]_ **n** [log] _[ p][ ≤]_


_≤_






_p≤ξD_




_p≤ξD_








 **i** _∈_ [max] _Vm_ _[d]_ [(]



**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)]



 **i** _∈_ [max] _Vm_ _[d]_ [(]



**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)]



_eij_ val _p_ ([1 _, . . ., nj_ ])



 [log] _[ p]_











 [log] _[ p]_ [ +] _[ o]_ [(] _[D]_ [)]



_d_



_j_ =1


_d_



_j_ =1



_eij_




- - _m_
_i_ =1 _[e][i]_




+ _o_ ( _D_ ) _._



= _dξD_



+ _O_ ( _ϵ_ )
_m_



Therefore, once we let _D_ _→∞_ followed by _d_ _→∞_ and then _ϵ_ _[′′]_ _→_ 0 (entailing
_ϵ_ _[′]_ _→_ 0), we derive




[1] _[≤][i][≤][m]_ _[e][i]_ [)] _[I]_ _ξ_ [(] _[ξ]_ [)]

_._
_m_







_D_ _[d]_ _[v][♯]_



_ξ_ ( [�] _[m]_



_p,_ **n** [log] _[ p]_



_i_ =1 _[e][i]_ [) +] _[ O]_ [(] _[ϵ]_ [) + (max][1] _[≤][i][≤][m]_ _[e][i]_ [)] _[I]_ _ξ_ _[m]_



lim
_d→∞_ _D_ [lim] _→∞_



**n** _∈V_ _[d]_



_D_ _≤_

_dm_ _[d]_ _D_ _[d]_ [+1]



(8.2.40)


_Conclusion_ _of_ _the_ _proof_ _of_ _Theorem_ _8.0.1._ We derive the desired bound from Bost’s
slopes inequality (7.2.14), upon collecting Lemma 8.2.5 and the estimates (8.2.28),
(8.2.34), and (8.2.40), and finally by letting _ϵ →_ 0 in the end.

The proof of (8.0.5) differs only in the archimedean evaluation height estimate,
upon replacing _L_ by _L_ ~~_′_~~ = [�] _l_ _[L]_ _⊗sh_ and inputting the bound from § 7.6. 


~~_′_~~ = [�] _lh_



_⊗rhsh_ and inputting the bound from § 7.6. 


_h_ =0 _[L]_



**Remark** **8.2.41.** In the case (such as we have in all our applications in this paper)
that the _m_ -dimensional **Q** ( _x_ )-vector space Span **Q** ( _x_ ) _{f_ 1 _, . . ., fm}_ is closed under differentiation, we can apply the more elementary Shidlovsky lemma (Theorem 3.2.8,
which is much easier to prove and effectivize than Theorem 3.2.13); in this situation, the statement of Lemma 3.2.14 applies even with _ϵ_ = 0. In this situation, the
large deviations bound quoted from Theorem 4.2.1 in the proof can be replaced by
the most rudimentary weak law of large numbers. _△_


**Remark** **8.2.42.** The proof immediately gives the following formal generalization
to a number field _K_ . For each _σ_ : _K_ _�→_ **C**, we consider a holomorphic mapping
_φσ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) with _φ_ _[′]_ _σ_ [(0)][ = 0.] [Assume] [there] [exists] [an] _[m]_ [-tuple] _[f]_ [1] _[, . . ., f][m]_ _[∈]_

_K_ _x_ of _K_ ( _x_ )-linearly independent formal functions with denominator types of the
form� 


_fi_ ( _x_ ) = _ai,_ 0 +



_∞_



_n_ =1



_ai,n_



_x_ _[n]_

_ai,n_ _∈OK,_
_n_ _[e][i]_ [1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] _[,]_



where _ei, bi,j_ are the same as in Theorem 6.0.2, and such that for all _i ∈{_ 1 _, . . ., m}_
and _σ_ : _K_ _�→_ **C**,we have _fi_ ( _φσ_ ( _z_ )) _∈_ **C** - _z_ - convergent on _|z| <_ 1. If



1

[ _K_ : **Q** ]




 

_σ_ : _K�→_ **C**



log _|φ_ _[′]_ _σ_ [(0)] _[|][ > σ][m][,]_



then all _fi_ are holonomic functions, and







��



_m ≤_



_σ_ : _K�→_ **C** �� **T** [2] [log] _[ |][φ][σ]_ [(] _[z]_ [)] _[ −]_ _[φ][σ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]

( [�] [log] _[ |][φ][′]_ [(0)] _[|]_ [)] _[ −]_ [[] _[K]_ [:] **[ Q]** [](] _[τ][ ♭♭]_ [(] **[b]** [) +] _[ τ][ ♯]_ [(] **[e]** [))]



_σ_ : _K�→_ **C**



_._
_σ_ : _K�→_ **C** [log] _[ |][φ]_ _σ_ _[′]_ [(0)] _[|]_ [)] _[ −]_ [[] _[K]_ [:] **[ Q]** [](] _[τ][ ♭♭]_ [(] **[b]** [) +] _[ τ][ ♯]_ [(] **[e]** [))]



The convexity improvements also extend in the obvious way. _△_


144 F. CALEGARI, V. DIMITROV, AND Y. TANG


8.3. **The** **slopes** **method** **in** **Theorem** **6.0.2.** We showed in § 8.1 that Theorem 7.0.1 formally implies the corresponding particular case Corollary 6.0.14 of
Theorem 6.0.2. In this brief section, we comment how Theorem 6.0.2 can be more
directly recovered in the framework of the preceding proof.

In constructing the Euclidean lattice _ED_, in addition to only considering the
split-variable products _f_ **i** with **i** _∈_ _Vm_ _[d]_ [(] _[ϵ]_ [),] [we] [may] [also] [—] [as] [in] [the] [Thue–Siegel]

lemma construction in § 6.2 - constrict the monomials **x** **[k]** to have exponent vectors **k** with uniformly distributed components _{ki}_ . More precisely, define the free
**Z** -module:



_ED_ :=




 - _f_ **i Zx** **[k]** _,_

**i** _∈Vm_ _[d]_ [(] _[ϵ]_ [)] _[,]_ **[ k]** _[/D][∈][P][ d]_ _ϵ_



where _Pϵ_ _[d]_ [was] [defined] [in] [(][6.2.1][).] [Then] [indeed] [we] [have] [the] [requisite] [double] [limit]




= 1 _._



lim
_d→∞_ _D_ [lim] _→∞_



lim
_d→∞_ _D_ [lim] _→∞_




- rk _ED_
_m_ _[d]_ _D_ _[d]_



We equip _ED_ with the Euclidean metric that makes _{f_ **ix** **[k]** _}_ **i** _∈Vmd_ [(] _[ϵ]_ [)] _[,]_ **[k]** _[/D][∈][P][ d]_ _ϵ_ [an] [or-]
thonormal basis.

In Theorem 6.0.2, we are given a set of _l_ + 1 holomorphic mappings (6.0.7), and
corresponding division point parameters 0 = _γ_ 0 _<_ _γ_ 1 _<_ _. . ._ _<_ _γl_ _<_ _γl_ +1 := _m_ .
Like in § 6.4, the meaning of these numbers is that we will use the Poisson–Jensen
formula for _φk_ ( _zj_ ) for the unique _k_ = _k_ ( _j_ ) determined by _nj/D_ _∈_ [ _γk, γk_ +1); we use
_φl_ ( _zj_ ) for _nj/D_ _∈_ [ _m, m_ + _ϵ_ _[′]_ ). We continue to use _V_ _[d]_ [to] [denote] [the] [set] [of] **[n]** [such]



_D_ [(] **[n]** [)] _[/E]_ _D_ [(] **[n]** [+][)]



_D_ [to] [denote] [the] [set] [of] **[n]** [such]



that rank _E_ [(] **[n]** [)]



_D_ = 1; recall that for _D_ _≫_ 1, we have _VD_ _[d]_




[)]

that rank _ED_ [(] **[n]** [)] _[/E]_ _D_ [(] **[n]** = 1; recall that for _D_ _≫_ 1, we have _VD_ _[d]_ _[⊂]_ [[0] _[,]_ [ (] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ []] _[d]_ [.]

For all **n** _∈V_ _[d]_ [,] [the] [ensuing] [evaluation] [height] [estimate] [is]



_D_ [,] [the] [ensuing] [evaluation] [height] [estimate] [is]



_tj_ log _|φk_ ( _j_ )( _zj_ ) _|_



_h∞_ ( _ψD_ [(] **[n]** [)][)] _[ ≤]_ _[D]_



_h∞_ ( _ψ_ [(] **[n]** [)]







**T** _[d]_ **t** [max] _∈Pϵ_ _[d]_





_d_

�



 _j_ =1








_|_

 _[µ]_ [Haar]



_l_ [(0)] _[|]_ [ +] _[ o]_ [(] _[D]_ [)] _[.]_



_−|_ **n** _|_ log _|φ_ _[′]_ _l_ [(0)] _[| −]_



_d_



_j_ =1



_nj_ log _|φ_ _[′]_ _k_




_[′]_ _k_ ( _j_ ) [(0)] _[/φ]_ _l_ _[′]_



As in any case we have the trivial bound









[ max]

_k,_ **T** [log] _[ |][φ][k][|][,]_



max
**t** _∈Pϵ_ _[d]_





_d_

�



 _j_ =1



_tj_ log _|φk_ ( _j_ )( _zj_ ) _|_



_k,_ **T**

 _[≤]_ _[d]_ [ max]



an argument similar to § 8.2.11 shows




[lim]

_d→∞_ _D_ [lim]



_D_ _[d]_ _[∩][P][ ϵ]_ _d_ _[′′]_







_D_ _[d]_ _[h][∞]_ [(] _[ψ]_ _D_ [(] **[n]** [)]
















_d→∞_

 _[≤]_ [lim]







_D_ [)]




_[ ϵ]_ _d_ _[′′]_ (( _m_ + _ϵ_ _[′]_ ) _D_ ) _[h][∞]_ [(] _[ψ]_ _D_ [(] **[n]** [)]



_D_ [)]



lim
_d→∞_ _D_ [lim] _→∞_



lim
_d→∞_ _D_ [lim]











**n** _∈V_ _[d]_



_dm_ _[d]_ _D_ _[d]_ [+1]



**n** _∈V_ _[d]_



_D→∞_











_dm_ _[d]_ _D_ _[d]_ [+1]



**n** _∈P_ _[ϵ][′′]_



_d_ _[ϵ]_ [(][(] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [)]











_tj_ log _|φk_ ( _j_ )( _zj_ ) _|_












max
**T** _[d]_ **t** _∈Pϵ_ _[d][,]_



_≤_ lim

_d→∞_



_≤_ lim











1

_d_





_d_

�



_j_ =1



 _[µ]_ [Haar]



_ϵ_ _[,]_







_k_ [2] +1 _[−]_ _[γ]_ _k_ [2]




_−_ _[m]_



2




_[m]_ _l_ [(0)] _[| −]_ [1]

2 [log] _[ |][φ][′]_ 2



_l_




_√_

_ϵ_ _[′′]_ )



_k_ [2][) log] _[|][φ][′]_




_[φ]_ _k_ [(0)] _[|]_

_|φ_ _[′]_ [(0)] _[|]_




_[′]_ _l_ [(0)] _[|]_ [+] _[ O]_ [(] _[ϵ][′]_ [ +]



_k_ =0



( _γ_ [2]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 145


Given **n** _∈_ _Pd_ _[ϵ][′′]_ [((] _[m]_ [ +] _[ ϵ][′]_ [)] _[D]_ [),] [asymptotically] [as] _[d]_ _[→∞]_ [,] [almost] [all] **[z]** _[∈]_ **[T]** _[d]_ [have]

the property that for every _k_ _∈{_ 0 _,_ 1 _, . . ., l}_, the set _{zj}k_ ( _j_ )= _k_ is equidistributed in
the uniform measure _µ_ Haar of **T** . Mirroring § 6.4, we thus define a function Φ _**φ**_ _,_ _**γ**_
on **T** by the piecewise splicing rule [35]




- _e_ 2 _πi_ _γkmt_ +1 _−−γkγk_




_e_




_,_ for _t ∈_ [ _γk/m, γk_ +1 _/m_ ) _._



Φ( _e_ [2] _[πit]_ ) _**φ**_ _,_ _**γ**_ := _φk_



In (6.0.8), we have _g_ _**φ**_ _,_ _**γ**_ ( _t_ ) = log _|_ Φ _**φ**_ _,_ _**γ**_ ( _e_ [2] _[πit]_ ) _|_ . Then, as in § 6.5.15, we have



**n** _∈P_ _[ϵ][′′]_



_d_ _[ϵ]_ [(][(] _[m]_ [+] _[ϵ][′]_ [)] _[D]_ [)]



_tj_ log _|φk_ ( _j_ )( _zj_ ) _|_












max
**T** _[d]_ **t** _∈Pϵ_ _[d][,]_











lim lim
_ϵ→_ 0 _ϵ_ _[′]_ _,ϵ_ _[′′]_ _→_ 0 _d_ [lim] _→∞_



lim lim
_ϵ→_ 0 _ϵ_ _[′]_ _,ϵ_ _[′′]_ _→_ 0 _d_ [lim] _→∞_











1

_d_





_d_

�








 _[µ]_ [Haar]



_ϵ_ _[,]_



 _j_ =1




- 1



=



_t · g_ _**φ**_ _[∗]_
0



_**φ**_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt.]_



The argument for the non-archimedean estimate is the same as § 8.2.29, and we
recover the thesis of Theorem 6.0.2:



_|φk_ [(0)] _[|]_

_|φ_ _[′]_ [(0)]




_[′]_ _k−_ 1 [(0)] _[|]_








_γ_ [2]



_k_ [2] [log] _|φ|φ_ _[′]_ _[′]_ _k_



_m ≤_



�01 [2] _[t][ ·][ g]_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt]_ [ +] _m_ [1]



log _|φ_ _[′]_



_._ (8.3.1)

_[′]_ _l_ [(0)] _[| −]_ [(] _[τ][ ♭♭]_ [(] **[b]** [) +] _[ τ][ ♯]_ [(] **[e]** [))]



_m_




- _l_
_k_ =1



Let us for concreteness now specialize to the setup _φk_ ( _z_ ) := _φ_ ( _rkz_ ) of § 7.4; the
argument there can equally be adapted to the general situation. If now we select
our division parameters _**γ**_ to be the slopes _γk_ := _βk_ ( _s_ _[∗]_ _h_ [)] [in] [Theorem] [7.6.4] [(assume]

the linear algebra condition of that theorem to be satisfied), then by § 8.1, we have




- 1



2 _t · g_ _**φ**_ _[∗]_ _,_ _**γ**_ [(] _[t]_ [)] _[ dt]_ [ +] [1]
0 _m_



_m_



_l_



_k_ =1



_rk_

_γk_ [2] [log]

_rk−_ 1



_k_ [2] +1 _[−]_ _[γ]_ _k_ [2]



_l_




_k_ =0



_k_ [) log] _[ r][k]_



=




- 1

2 _t_ (log _|_ Φ _|_ ) _[∗]_ ( _e_ [2] _[πit]_ ) _dt −_ [1]
0 _m_



( _γ_ [2]



_k_ [2] +1 _[−]_ _[β]_ _k_ [2]



_′ · L_ ~~_′_~~



_m_



_l_




_k_ [) log] _[ r][k]_



_≥L_



~~_′_~~ _−_ 1



( _β_ [2]



_′ · L_ ~~_′_~~



_m_



= _L_



~~_′_~~ + 1



_βk_ [2][(log] _[ r][k]_ _[−]_ [log] _[ r][k][−]_ [1][)]



_β_ [2]



_′ · L_ ~~_′_~~



_m_



= _L_



~~_′_~~ + 1



~~_′_~~
)



_k_ =0


_l_



_k_ =1


_l_



_k_ =1



_βk_ ( _Lrk_ _· L_



_′ −Lrk−_ 1 _· L_



_′ · L_ ~~_′_~~



~~_′_~~ _· L_ 1 _−_ 1



_l_




_m_



= _L_



~~_′_~~ + _L_



~~_′_~~



_k_ =0



~~_′_~~

( _βk_ +1 _−_ _βk_ ) _Lrk_ _· L_



_′_

= _L_ _· L_ 1 _,_



which is the numerator of the bound that we obtained in § 8.2. In practice, § 8.1.16
suggests these two bounds to be pretty close. In particular, numerically speaking,


35Note that this function is different from the multivariable Φ in § 6.4.


146 F. CALEGARI, V. DIMITROV, AND Y. TANG


we do not need _γk_ or _βk_ to be exact the heuristically optimal choice. The bound
(8.3.1) holds for any choice of _**γ**_ = _{γk}_ .


9. The relationship between _Y_ (2) and _Y_ 0(2)


There is a natural identification of _Y_ (2) with **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ given by the coordinate _λ_ with equation (1.2.8). If we let _Y_ 0(2) denote the modular curve of level Γ0(2),
then _Y_ 0(2) is also rational with a hauptmodul



_λ_
_h_ := _λ_ +
_λ −_ 1 [=] _[ −]_ [256] _[q]_



_∞_




_n_ =1



(1 + _q_ _[n]_ ) [24] = _−_ 256 _·_ [∆(2] _[τ]_ [)]



_q_ = _e_ [2] _[πiτ]_ _,_ (9.0.1)
∆( _τ_ ) _[,]_



where this time we write _q_ = _e_ [2] _[πiτ]_ in comparison to _q_ = _e_ _[πiτ]_ in equation (1.2.8).
Just as with _λ_, we also view _h_ by abuse of notation as a function of the parameter _q_ _∈_ **D** . The parameter _h_ gives an identification of _Y_ 0(2) with **P** [1] ∖ _{_ 0 _, ∞}_ .
The map _Y_ (2) _→_ _Y_ 0(2) of modular curves is smooth as a map of algebraic stacks,
but not of the underlying coarse moduli spaces. To properly account for this, it is
better to remember that _Y_ 0(2) has an elliptic point of order 2 at _h_ = 4, which is
the branch point of the double covering _λ_ _�→_ _h_ = _λ_ [2] _/_ ( _λ −_ 1), with _λ_ = 2 for its
unique preimage: the ramification divisor of the branched covering _Y_ (2) _→_ _Y_ 0(2)
as algebraic curves. On the stacks level, _Y_ (2) _→_ _Y_ 0(2) is an ´etale map which is
a Galois covering of degree 2, and so there is a natural relation between invariant
functions on _Y_ (2) and functions on _Y_ 0(2).

However, as we shall see below, this relationship also respects some arithmetic
properties of the corresponding power series expansions. First we remark that the
transformation



_x_
_w_ : _x �→_ (9.0.2)
_x −_ 1 _[∈]_ **[Z]** [�] _[x]_ [�]



is an involution of **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ that preserves 0 and swaps 1 and _∞_ . The integrality properties of this map (and its inverse) means that if _f_ ( _x_ ) _∈_ **Q** _x_ has a
certain denominator type then so does _f_ ( _w_ ( _x_ )). Second, we note that the map� - _w_ of
equation (9.0.2) is precisely the non-trivial Galois automorphism of (the function
field of) _Y_ (2) over _Y_ 0(2).

**Lemma** **9.0.3.** _Let_ _S_ _⊂_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ _be_ _a_ _finite_ _set_ _invariant_ _under_ _the_ _involu-_
_tion_ _w_ _of_ _equation_ (9.0.2) _,_ _and_ _define_ _T_ _⊂_ **P** [1] ∖ _{_ 0 _, ∞}_ _to_ _be_ _the_ _image_ _of_ _S_ _under_
_the_ _map_ _x �→_ _y,_ _where_



_x_ _x_ [2]
_y_ := _x_ + _w_ ( _x_ ) = _x_ + (9.0.4)
_x −_ 1 [=] _x −_ 1 _[.]_



_Consider_ _c_ 1 _, . . ., cr_ _∈_ [0 _, ∞_ ) _,_ _and_ _let_ _f_ ( _x_ ) _∈_ **Q** - _x_ - _be_ _a_ _power_ _series_ _of_ _the_ _form_



_f_ ( _x_ ) =



_∞_




_an_



_x_ _[n]_

- _r_ _an_ _∈_ **Z** _∀n ∈_ **N** _,_ (9.0.5)
_i_ =1 [[1] _[, . . ., c][i][n]_ []] _[∈]_ **[Q]** [�] _[x]_ [�] _[,]_



_n_ =0



_which_ _converges_ _on_ _a_ _neighborhood_ _of_ _x_ = 0 _and_ _continues_ _analytically_ _as_ _a_ _holo-_
_morphic_ _function_ _along_ _all_ _paths_ _in_ **P** [1] ∖ _{_ 0 _,_ 1 _, S, ∞}._ _Then:_

_(1)_ _The_ _function_ _f_ ( _w_ ( _x_ )) _∈_ **Q** _x_ _is_ _also_ _of_ _the_ _form_ _(9.0.5)._
_(2)_ _If_ _f_ ( _x_ ) = _f_ ( _w_ ( _x_ )) _,_ _then_ _we_   -   - _may_ _use_ (9.0.4) _to_ _formally_ _write_ _f_ ( _x_ ) _as_ _a_



_power_ _series_ _f_ ( _x_ ) = _F_ ( _y_ ) _∈_ **Q** _y_ _that_ _satisfies_

                 -                 


2 _F_ ( _y_ ) =



_∞_




_bn_



_y_ _[n]_

- _r_ _bn_ _∈_ **Z** _∀n ∈_ **N** _,_ (9.0.6)
_i_ =1 [[1] _[, . . .,]_ [ 2] _[c][i][n]_ []] _[∈]_ **[Q]** [�] _[y]_ [�] _[,]_



_n_ =0


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 147


_converges_ _in_ _a_ _neighborhood_ _of_ _y_ = 0 _,_ _continues_ _analytically_ _as_ _a_ _holo-_
_morphic_ _function_ _along_ _all_ _paths_ _in_ **P** [1] ∖ _{_ 0 _,_ 4 _, ∞, T_ _},_ _and_ _has_ _finite_ _local_
_monodromy_ [36] _of_ _order_ _dividing_ 2 _around_ _the_ _point_ _y_ = 4 _._



_Conversely, if_ 2 _F_ ( _y_ ) _has the form (9.0.6), then_ 2 _F_




- _x_ _x_ + _has the form (9.0.5),_
_x −_ 1



_and_ _if_ _F_ ( _y_ ) _has_ _the_ _analyticity_ _properties_ _on_ **P** [1] ∖ _{_ 0 _,_ 4 _, ∞, T_ _}_ _spelled_ _out_ _in_ (2) _,_




_has_ _the_ _analytic_ _continuation_ _property_ _on_ **P** [1] ∖ _{_ 0 _,_ 1 _, S, ∞}._



_then_ _F_




- _x_
_x_ +
_x −_ 1



_Proof._ The function-theoretic claims follow directly from Galois theory and the fact
that _x �→_ _w_ ( _x_ ) is the automorphism of _Y_ (2) over _Y_ 0(2). Hence it suffices to establish
the claims concerning integrality. Property (1) is clear from the integral coefficients
in the expansion _w_ ( _x_ ) _[n]_ = ( _−_ 1) _[n]_ _x_ _[n]_ (1 _−_ _x_ ) _[−][n]_ _∈_ _x_ _[n]_ **Z** _x_ together with the remark
that the denominator type [�] _i_ _[r]_ =1 [[1] _[, . . ., c][i][n]_ []] [is] [nested] - [by] - [division] [under] _[n][ �→]_ _[n]_ [ + 1.]

Let _x_ and _y_ be related by the identity (9.0.4). Since both the elementary symmetric
functions in _x_ and _w_ ( _x_ ) = _x/_ ( _x −_ 1) are equal to _y_ = _x_ + _w_ ( _x_ ) = _xw_ ( _x_ ), we may
define polynomials _Pn_ ( _y_ ) by the rule


_Pn_ ( _y_ ) := _x_ _[n]_ + ( _x/_ ( _x −_ 1)) _[n]_ _._ (9.0.7)


Then _P_ 0( _y_ ) = 2, _P_ 1( _y_ ) = _y_, and there is the elementary recurrence


_Pn_ ( _y_ ) = _yPn−_ 1( _y_ ) _−_ _yPn−_ 2( _y_ ) _._


We find that _Pn_ ( _y_ ) has degree _n_ and vanishes at _y_ = 0 to order _⌈n/_ 2 _⌉_ . Let us
suppose now that we have a function _f_ ( _x_ ) = _Anx_ _[n]_ whose coefficients _An_ are
rational numbers with _an_ := _An_ - _ri_ =1 [[1] _[, . . ., c][i][n]_ [�][]] _[ ∈]_ **[Z]** [.] [Then,] [in] [property] [(][2][)] [under]

proof, we exploit the assumption _f_ ( _w_ ( _x_ )) = _f_ ( _x_ ) to write




- _AkPk_ ( _y_ ) =:




- _Bny_ _[n]_ _._



_f_ ( _x_ ) + _f_




- _x_
_x −_ 1




= 2 _F_ ( _y_ ) =



The middle equality defines a legitimateand it can be taken as a definition. **Q** To� _y_ �beseries sincemore precise, _Pk_ ( _y_ ) is divisible byall the nonzero _y_ _[⌈][k/]_ co- [2] _[⌉]_,
efficients of the polynomial _Pk_ ( _y_ ) occur in the degree range [ _k/_ 2 _, k_ ], and they
are integers. Thus _Pk_ ( _y_ ) contributes to the _y_ _[n]_ term only for _k_ _∈_ [ _n,_ 2 _n_ ], and



_bn_ := _Bn_




- _ri_ =1 [[1] _[,]_ [ 2] _[, . . .,]_ [ 2] _[c][i][n]_ []] _[ ∈]_ **[Z]** [.] [Conversely,] [since] _[ x]_ [ +] _x_ _x_ [2]
_x −_ 1 [=] _x −_ 1 _[,]_ [ if we write]




- _Bk_




- _k_
=




- _Anx_ _[n]_ =




- _Bk_




- _x_
_x_ +
_x −_ 1



_x_ [2] _[k]_

( _x −_ 1) _[k]_ _[,]_



then the terms on the right-hand side contributing to _An_ occur only for _k_ _≤_ _n/_ 2. 

Motivated by this lemma, we have the following:


36In this generality, by a “finite local monodromy of order dividing 2” we simply mean that
if _γ_ : (0 _,_ 1] _→_ **P** [1] ∖ _{_ 0 _,_ 4 _, ∞, T_ _}_ is any path with origin lim _t→_ 0+ _γ_ ( _t_ ) = 0, and _π_ is a simple loop
around _y_ = 4 in **P** [1] ∖ _{_ 0 _,_ 4 _, ∞, T_ _}_ based at the endpoint _γ_ (1), then the analytic continuations
of _f_ ( _y_ ) at the ends of the concatenated paths _γ_ and _π_ [2] _· γ_ are equal. This, of course, agrees with
the usual notion in the special (finite-dimensional) case of a local system on **P** [1] ∖ _{_ 0 _,_ 4 _, ∞, T_ _}_ .


148 F. CALEGARI, V. DIMITROV, AND Y. TANG



**Definition** **9.0.8.** Let _F_ ( _x_ ) _∈_ **Q** _x_ . We define the plus and minus _symmetrization_
functions _F_ [+] ( _y_ ) and _F_ _[−]_ ( _y_ ) to be� the� elements of **Q** _y_ such that

                             -                             


_F_ [+] ( _y_ ) = _F_ ( _x_ ) + _F_




- _x_
_x −_ 1




_,_




- _x_ ��

_,_

_x −_ 1



(9.0.9)



��
_F_ ( _x_ ) _−_ _F_



_F_ _[−]_ ( _y_ ) =




- _x_
_x −_
_x −_ 1



_x_ _x_ [2]
where _y_ := _x_ + _△_
_x −_ 1 [=] _x −_ 1 [.]

We connect these symmetrizations to the analytic resolvents _φ_ _[∗]_ _f_ _∈O_ ( **D** ) in
the context of the arithmetic holonomy bounds. We firstly introduce an _ad_ _hoc_
definition (which will only be used in Lemma 9.0.13):


**Definition** **9.0.10.** A _holonomic_ _descent_ _datum_ is a tuple



_Y_ (2) _[, f]_



_Rf_ =




_UY_ (2) _,_ Σ [0]




[0] _Y_ (2) _[,]_ [ Σ][1] _Y_







consisting of:


(1) A contractible open neighborhood 0 _∈_ _UY_ (2) _⊂_ **C** ∖ _{_ 2 _}_ which is invariant



under the involution _w_ .
(2) Finite subsets Σ [0] _[⊂]_




[0] _Y_ (2) _[⊂]_ _[U][Y]_ [ (2)][ and Σ] _Y_ [1]



(2) Finite subsets Σ [0] _Y_ (2) _[⊂]_ _[U][Y]_ [ (2)][ and Σ] _Y_ [1] (2) _[⊂]_ _[Y]_ [ (2) =] **[ C]** [∖] _[{]_ [0] _[,]_ [ 1] _[}]_ [, both invariant]

under the involution _w_ .
(3) A holomorphic function _f_ _∈O_ - _UY_ (2)� which is _w_ -invariant ( _f_ ( _w_ ( _x_ )) =



A holomorphic function _f_ _∈O_ - _UY_ (2)� which is _w_ -invariant ( _f_ ( _w_ ( _x_ )) =

_f_ ( _x_ )) and analytically continuable as a holomorphic function along all paths
in **P** [1] ∖ _{_ 0 _,_ 1 _,_ Σ [0] _[,]_ [ Σ][1] _[,][ ∞}]_ [.]




- _UY_ (2)




[0] _Y_ (2) _[,]_ [ Σ][1] _Y_




[1] _Y_ (2) _[,][ ∞}]_ [.]



To every such datum _Rf_, we attach a _quotient_ _datum_



_Y_ 0(2) _[, F]_







_QF_ =




_UY_ 0(2) _,_ Σ [0] _Y_




[0] _Y_ 0(2) _[,]_ [ Σ][1] _Y_



as follows. By expressing the _w_ -invariant power series expansion _f_ ( _x_ ) _∈_ **C** _x_
formally into _y_ := _x_ + _w_ ( _x_ ), we have attached as [37] in Lemma 9.0.3 a unique formal� power series _F_ ( _y_ ) = _Ff_ ( _y_ ) _∈_ **C** - _y_ - such that



_F_ ( _y_ ) = _F_ ( _x_ + _w_ ( _x_ )) = _F_




- _x_
_x_ +
_x −_ 1




= _f_ ( _x_ ) _._ (9.0.11)



In a similar manner, we define Σ [0]




[0] _Y_ 0(2) [,] [Σ][1] _Y_




[1] _Y_ 0(2) [,] [and] _[ U][Y]_ 0 [(2)] [to be the images of Σ][0] _Y_



In a similar manner, we define Σ _Y_ 0(2) [,] [Σ] _Y_ 0(2) [,] [and] _[ U][Y]_ 0 [(2)] [to be the images of Σ] _Y_ (2) [,]

Σ [1] _Y_ (2) [,] [and] _[U][Y]_ [ (2)][,] [under] [the] [map]

_x_
_x �→_ _y_ := _x_ + _w_ ( _x_ ) = _x_ +
_x −_ 1

of (9.0.4). _△_


For brevity we also adopt the following definition, which formalizes the idea of
the univalent leaves from Proposition 2.9.3.


**Definition 9.0.12.** Consider two pointed Riemann surfaces ( _D, O_ ) and ( _X, P_ ) and
an open neighborhood _P_ _∈_ _U_ _⊂_ _X_ . A holomorphic mapping _φ_ : ( _D, O_ ) _→_ ( _X, P_ )


37Except that, now in the analytic context, we can assume _f_ _∈_ **C** _x_ rather than _f_ _∈_ **Q** _x_ ;
the proof, of course, is the same. - - - 


_Y_ (2) [,] [and] _[U][Y]_ [ (2)][,] [under] [the] [map]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 149


_has_ _a_ _univalent_ _leaf_ _over_ _U_ _at_ _O_ if _φ_ maps the connected component of _φ_ _[−]_ [1] ( _U_ )
containing _O_ conformally isomorphically onto _U_ :



_O_



_φ_ :




- _φ_ _[−]_ [1] ( _U_ )�




- _φ_ _[−]_ [1] ( _U_ )



_≃_
_−→_ _U._




[itself] [as] [the] [univalent] [leaf] [(at] _[O]_ [over] _[U]_ [).] _△_
_O_ _[⊂]_ _[D]_



We refer to




- _φ_ _[−]_ [1] ( _U_ )�



**Lemma 9.0.13.** _Let Rf_ _be a holonomic descent datum with quotient QF ._ _Let φY_ (2)
_be_ _a_ _holomorphic_ _mapping_ _that_ _obeys_




[1] _Y_ (2) _[}][,]_ _φ_ _[−]_ _Y_ [1]



_φY_ (2) : **D** _→_ **C** ∖ _{_ 1 _,_ Σ [1] _Y_



_Y_ (2) [(0) =] _[ {]_ [0] _[}][,]_




- [�]




_[U][Y]_ [ (2)] _[at]_ [0] _[∈]_ **[D]** _[containing]_
0 _[over]_



_and_ _which_ _has_ _a_ _univalent_ _leaf_




_φ_ _[−]_ _Y_ (2) [1]




- _UY_ (2)



_all_ _the_ _pre-images_ _of_ Σ [0] _Y_ (2) _[under]_ _[φ][Y]_ [ (2)] _[.]_

_Suppose_ _that_



_w_ ( _φY_ (2)( _z_ )) = _φY_ (2)( _−z_ ) _._ (9.0.14)

_The_ _pullback_ _φ_ _[∗]_ _Y_ (2) _[f]_ _[is]_ _[holomorphic]_ _[on]_ **[D]** _[.]_ _[If]_ _[φ][Y]_ 0 [(2)] _[is]_ _[the]_ _[holomorphic]_ _[map]_



_φY_ 0(2)( _z_ ) := _φY_ (2)



_√_

- _z_ - + _φY_ (2)




- _−_ _[√]_ _z_




- _∈O_ ( **D** ) _,_ (9.0.15)



_then:_



_(1)_ _φ_ _[−]_ [1]



_(1)_ _φY_ 0(2) [(0) =] _[ {]_ [0] _[}][.]_

_(2)_ _The_ _range_ _of_ _φY_ 0(2) _omits_ Σ [1]



_(2)_ _The_ _range_ _of_ _φY_ 0(2) _omits_ Σ _Y_ 0(2) _[.]_

_(3)_ _The ramification indices of φY_ 0(2) _are even at all points of the fiber φ_ _[−]_ _Y_ [1]



_(3)_ _The ramification indices of φY_ 0(2) _are even at all points of the fiber φY_ 0(2) [(4)] _[.]_

_(4)_ _The_ _neighborhood_ _UY_ 0(2) _∋_ 0 _is_ _a_ _contractible_ _domain,_ _and_ _φY_ 0(2) _has_ _a_

_univalent_ _leaf_ _over_ _UY_ 0(2) _at_ 0 _∈_ **D** _,_ _which_ _furthermore_ _contains_ _all_ _the_
_pre-images_ _of_ Σ _Y_ 0(2) _under_ _φY_ 0(2) _._
_(5)_ _F_ _|UY_ 0(2) _∈O_ - _UY_ 0(2)� _is_ _holomorphic,_ _and_ _the_ _following_ _relation_ _holds:_




- _UY_ 0(2)




- _is_ _holomorphic,_ _and_ _the_ _following_ _relation_ _holds:_




- _φY_ (2)( _[√]_ _z_ )




- _w_



�� _φY_ (2)( _−_ _[√]_ _z_ )




- _φY_ (2)( _[√]_ _z_ )



��



_F_




- _φY_ 0(2)( _z_ )� = _f_




- _φY_ 0(2)( _z_ )



_∈O_ ( **D** ) _._
2



(9.0.16)



= _[f]_




- _φY_ (2)( _[√]_ _z_ )




- = _f_


- + _f_



��



_In_ _particular,_ _the_ _pullback_ _of_ _F_ _by_ _φY_ 0(2) _is_ _holomorphic_ _on_ **D** _._



_Conversely, every holomorphic mapping φY_ 0(2) _∈O_ ( **D** ) _obeying the conditions_ (1)
_through_ (4) _determines_ _through_ (9.0.15) _a_ _unique_ _pair_ - _φY_ (2) _, w ◦_ _φY_ (2)� _of_ _holo-_



_through_ (4) _determines_ _through_ (9.0.15) _a_ _unique_ _pair_ - _φY_ (2) _, w ◦_ _φY_ (2)� _of_ _holo-_

_morphic_ _mappings_




- _φY_ (2) _, w ◦_ _φY_ (2)



_φ_ : **D** _→_ **C** ∖ _{_ 1 _,_ Σ [1] _Y_ (2) _[}][,]_ _φ_ _[−]_ [1] (0) = _{_ 0 _}_



_subject_ _to_ _w_ ( _φ_ ( _z_ )) = _φ_ ( _−z_ ) _._


_Proof._ The holomorphy of _φ_ _[∗]_ _Y_ (2) _[f]_ [on] **[D]** [follows] [directly] [from] [Proposition] [2.9.3]







�. We observe that _UY_ 0(2) - a domain,



with Ω:=




_φ_ _[−]_ [1]



_Y_ (2) [(] _[U][Y]_ [ (2)][)]




_[∈O]_    - _UY_ (2)
0 [, as] _[ f]_



by the open mapping theorem - is also a topological disc, as _UY_ (2) _⊂_ **C** ∖ _{_ 2 _}_
while the map _y_ := _x_ [2] _/_ ( _x −_ 1) has _x ∈{_ 0 _,_ 2 _}_ for its only ramification points, with
branching values _y_ _∈{_ 0 _,_ 4 _}_ .

Assume now the symmetries _f_ ( _x_ ) = _f_ ( _w_ ( _x_ )) and _w_ ( _φY_ (2)( _z_ )) = _φY_ (2)( _−z_ ),
and define the manifestly holomorphic map _φY_ 0(2) _∈O_ ( **D** ) by (9.0.15). It is the


150 F. CALEGARI, V. DIMITROV, AND Y. TANG


_w_ ( _φY_ (2)( _z_ )) = _φY_ (2)( _−z_ ) symmetry that allows to descend the analytic data to
the _Y_ 0(2) picture, as the plus-symmetrization of _φY_ (2):




- _−_ _[√]_ _z_



_φY_ 0(2)( _z_ ) := _φY_ (2)



_√_

- _z_ - + _φY_ (2)




- _φY_ (2)




- _∈O_ ( **D** )



(9.0.17)



_√_

- _z_ ��



= _φY_ (2)



_√_

- _z_ - + _w_



_φY_ (2)( _[√]_ _z_ ) [2]
= ~~_[√]_~~



_φY_ (2)( ~~_[√]_~~ _z_ ) _−_ 1 _[.]_



The second line - together with the definitional fact that Σ [1]



The second line - together with the definitional fact that Σ _Y_ (2) [is] [the] [full] [inverse]

image of Σ [1] _Y_ 0(2) [under the double covering map] _[ y]_ [=] _[ x]_ [+] _[w]_ [(] _[x]_ [) — shows that the range]

of _φY_ 0(2) omits the set Σ [1] _Y_ (2) [, as] _[ φ][Y]_ [ (2)] [omits the corresponding set Σ][1] _Y_ (2) [.] [The third]




[1] _Y_ 0(2) [, as] _[ φ][Y]_ [ (2)] [omits the corresponding set Σ][1] _Y_



of _φY_ 0(2) omits the set Σ _Y_ 0(2) [, as] _[ φ][Y]_ [ (2)] [omits the corresponding set Σ] _Y_ (2) [.] [The third]

line shows that _φY_ 0(2) satisfies _φ_ _[−]_ [1] (0) = _{_ 0 _}_ and has even ramification indices at all
points in the fiber _φ_ _[−]_ _Y_ 0 [1] (2) [(4)] [=] _[φ][−]_ _Y_ (2) [1] [(2).] [Applying] _[F]_ [(] _[x]_ [ +] _[ w]_ [(] _[x]_ [))] [=] _[f]_ [(] _[x]_ [)] [=] _[f]_ [(] _[w]_ [(] _[x]_ [))]

for the _x_ = _φY_ (2)( _[√]_ _z_ ) given on the second line in (9.0.17), we get (9.0.16), and in
particular the holomorphy of _φ_ _[∗]_ _Y_ 0(2) _[F]_ _[∈O]_ [(] **[D]** [).] [Lastly,] [the] [holomorphy] _[F]_ _[|][U]_ _Y_ 0(2) _[∈]_

_O_ - _UY_ 0(2)� follows directly from the corresponding holomorphy _f_ _|UY_ (2) _∈O_ - _UY_ (2)�

thanks to the defining equation _F_ ( _x_ + _w_ ( _x_ )) = _f_ ( _x_ ) and the definition of _UY_ 0(2) as
the _x_ + _w_ ( _x_ ) image of _UY_ (2).

For the converse, we get by the formal binomial expansion  - choosing any
branch for the square root signs - a power series _φY_ (2) _∈_ **C** - _z_ - from resolving the
quadratic relation on the third line in (9.0.17) with _z_ changed to _z_ [2] :




_[−]_ _Y_ 0 [1] (2) [(4)] [=] _[φ][−]_ _Y_ [1]




- _UY_ 0(2)




- follows directly from the corresponding holomorphy _f_ _|UY_ (2) _∈O_




- _UY_ (2)







_φY_ (2)( _z_ ) := _[φ][Y]_ [0][(2)][(] _[z]_ [2][) +]




~~�~~ _φY_ 0(2)( _z_ [2] ) _·_ - _φY_ 0(2)( _z_ [2] ) _−_ 4 _._ (9.0.18)

2



The conditions on _φ_ _[−]_ [1]



The conditions on _φY_ 0(2) [(0)] [=] _[{]_ [0] _[}]_ [and] [on] [even] [ramification] [indices] [for] _[φ][Y]_ [0][(2)]

along _φ_ _[−]_ [1] [(4)] [show] [that] [the] [formal] [function] [(][9.0.18][)] [is] [in] [fact] [holomorphic] [on] [a]



_Y_ 0(2) [(4)] [show] [that] [the] [formal] [function] [(][9.0.18][)] [is] [in] [fact] [holomorphic] [on] [a]



neighborhood of **D**, and satisfies _φ_ _[−]_ [1]




- _φY_ (2)( _z_ )



neighborhood of **D**, and satisfies _φ_ _[−]_ _Y_ (2) [1] [(0)] [=] _[{]_ [0] _[}]_ [and] _[w]_ - _φY_ (2)( _z_ )� = _φY_ (2)( _−z_ ).

The other choice of the square roots sign in (9.0.18) leads to the argument sign
swap _φY_ (2)( _−z_ ), and the pair - _φY_ (2) _, w ◦_ _φY_ (2)� is uniquely determined from _φY_ 0(2)



_Y_ (2) [(0)] [=] _[{]_ [0] _[}]_ [and] _[w]_




- _φY_ (2) _, w ◦_ _φY_ (2)



swap _φY_ (2)( _−z_ ), and the pair - _φY_ (2) _, w ◦_ _φY_ (2)� is uniquely determined from _φY_ 0(2)

and satisfies (9.0.17), whence the range property _φY_ (2) : **D** _→_ **C** ∖ _{_ 1 _,_ Σ [1] _Y_ (2) _[}]_ [is]



and satisfies (9.0.17), whence the range property _φY_ (2) : **D** _→_ **C** ∖ _{_ 1 _,_ Σ [1] _Y_ (2) _[}]_ [is]

also inherited. 


We spell out as a separate corollary the case that we will use of analytic pullbacks of the hauptmodul map (9.0.1). This should be regarded as a stacky version
for _Y_ 0(2) of Proposition 2.9.3 on overconvergence.


**Corollary** **9.0.19.** _Consider_ _an_ _arbitrary_ _power_ _series_ _F_ _∈_ **C** _y_ _that_ _defines_
_a_ _holomorphic_ _function_ _on_ _a_ _contractible_ _open_ _neighborhood_ 0 _∈_ - _U_ - _Y_ 0(2) _⊂_ **C** ∖
_{_ 4 _}._ _Suppose_ Σ [0] _Y_ 0(2) _[⊂]_ _[U][Y]_ 0 [(2)] _[and]_ [Σ][1] _Y_ 0(2) _[⊂]_ **[C]** _[are]_ _[finite]_ _[subsets]_ _[such]_ _[that]_ _[F]_ [(] _[y]_ [)]

_continues_ _analytically_ _as_ _a_ _holomorphic_ _function_ _along_ _all_ _paths_ _in_ _y_ _∈_ **P** [1] ∖
_{_ 0 _,_ 4 _,_ Σ [0] _Y_ 0(2) _[,]_ [ Σ] _Y_ [1] 0(2) _[}]_ _[and]_ _[has]_ _[around]_ _[y]_ [=] [4] _[a]_ _[finite]_ _[local]_ _[monodromy]_ _[of]_ _[order]_ _[di-]_

_viding_ 2 _._ _Let_ _h_ : **D** _→_ **C** _be_ _the_ _map_ (9.0.1) _._




[0] _Y_ 0(2) _[⊂]_ _[U][Y]_ 0 [(2)] _[and]_ [Σ][1] _Y_




[0] _Y_ 0(2) _[,]_ [ Σ] _Y_ [1]



_Then,_ _under_ _any_ _holomorphic_ _mapping_ _φY_ 0(2) : **D** _→_ **C** ∖ Σ [1] _Y_ 0(2) _[that]_ _[has]_ _[a]_



_univalent_ _leaf_ _over_ _UY_ 0(2) _at_ 0 _∈_ **D** _containing_ _φ_ _[−]_ [1][ �]



Σ [0] _Y_ 0(2)



Σ [0]




_,_ _and_ _which_ _factors_



_as_ _a_ _composition_ _φY_ 0(2) = _h_ _◦_ _ψY_ 0(2) _for_ _some_ _holomorphic_ _ψY_ 0(2) : **D** _→_ **D**
_with_ _ψ_ _[−]_ [1] [(0) =] _[ {]_ [0] _[}][,]_ _[the]_ _[pullback]_ _[of]_ _[F]_ _[is]_ _[holomorphic:]_ _[φ][∗]_ _[F]_ _[∈O]_ [(] **[D]** [)] _[.]_



_Y_ _[−]_ 0 [1] (2) [(0) =] _[ {]_ [0] _[}][,]_ _[the]_ _[pullback]_ _[of]_ _[F]_ _[is]_ _[holomorphic:]_ _[φ][∗]_ _Y_



_Y_ 0(2) _[F]_ _[∈O]_ [(] **[D]** [)] _[.]_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 151



_Proof._ Define _UY_ (2) := _y_ _[−]_ [1][ �]



_Proof._ Define _UY_ (2) := _y_ _[−]_ [1][ �] _UY_ 0(2)� as the full inverse image under the map _y_ :=

_x_ + _w_ ( _x_ ) = _x_ [2] _/_ ( _x −_ 1). Since 4 _∈/_ _UY_ 0(2), this neighborhood _UY_ (2) _∋_ 0 is also



_UY_ 0(2)



contractible. Setting also _f_ ( _x_ ) := _F_ ( _y_ ) = _F_ ( _x_ + _w_ ( _x_ )) and Σ [0] _Y_ (2) [:=] _[y][−]_ [1][ �]




[0] _Y_ (2) [:=] _[y][−]_ [1][ �]



Σ [0] _Y_ (2)



Σ [0]




,



Σ [1] _Y_ (2) [:=] _[y][−]_ [1][ �]



Σ [1] _Y_ (2)




, we have thus constructed a holonomic descent datum _Rf_



_Y_ 0(2) _[, F]_



with quotient _QF_ =




_UY_ 0(2) _,_ Σ [0] _Y_




[0] _Y_ 0(2) _[,]_ [ Σ][1] _Y_




.



Since (with our assumptions on _ψY_ 0(2)) the maps of the form _φY_ 0(2) = _h_ _◦_ _ψψY_ 0(2)
satisfy the conditions (1) through (4) in Lemma 9.0.13, the converse direction of
the lemma then constructs a holomorphic mapping _φY_ (2) : **D** _→_ **C** ∖ _{_ 1 _,_ Σ [1] _Y_ (2) _[}]_



the lemma then constructs a holomorphic mapping _φY_ (2) : **D** _→_ **C** ∖ _{_ 1 _,_ Σ [1] _Y_ (2) _[}]_

with _φ_ _[−]_ [1] [(0)] [=] _[{]_ [0] _[}]_ [and] _[w]_ - _φY_ (2)( _z_ )� = _φY_ (2)( _−z_ ), and inducing a conformal




- _φY_ (2)( _z_ )



_Y_ (2) [(0)] [=] _[{]_ [0] _[}]_ [and] _[w]_




- = _φY_ (2)( _−z_ ), and inducing a conformal



isomorphism _φ_ _[−]_ _Y_ (2) [1]




- _UY_ (2)







_≃_
0 _−→_ _UY_ (2): a univalent leaf over _UY_ (2) at 0 _∈_ **D** . The



forward direction of Lemma 9.0.13 now proves the holomorphy _φ_ _[∗]_



forward direction of Lemma 9.0.13 now proves the holomorphy _φY_ (2) _[f]_ _[∈O]_ [(] **[D]** [)]

together with the symmetrization relation (9.0.16), which in particular manifests
the holomorphy _φ_ _[∗]_ _[F]_ _[∈O]_ [(] **[D]** [).] 


_Y_ 0(2) _[F]_ _[∈O]_ [(] **[D]** [).] 


**Basic** **Remark** **9.0.20.** We combine and interpret Lemmas 9.0.3 and 9.0.13 as
follows. For the remainder of our paper, we will consistently reserve the letter _y_
to denote the covering _y_ := _x_ [2] _/_ ( _x_ _−_ 1). Suppose given a **Q** ( _x_ )-vector space _H_
generated by **Q** _x_ power series of the arithmetic type (9.0.5), holomorphic on some
neighborhood _U_ - _Y_ (2)� _∋_ 0, and analytically continuing as holomorphic functions along
all paths in **P** [1] ∖ _{_ 0 _,_ 1 _, S, ∞}_ . Lemma 9.0.3 then constructs a corresponding **Q** ( _y_ )vector space _H_ _[w]_ [=1] over **Q** ( _y_ ) of functions on **P** [1] ∖ _{_ 0 _,_ 4 _, T, ∞}_, with at most **Z** _/_ 2
local monodromy around _y_ = 4, and satisfying the arithmetic condition (9.0.6).
Moreover, from basic Galois theory, we have


dim **Q** ( _x_ ) _H_ = dim **Q** ( _y_ ) _H_ _[w]_ [=1] _._ (9.0.21)


_x_
Explicitly, we have dim **Q** ( _y_ )( **Q** ( _x_ )) = 2 with a basis given by 1 and _y_ _[−]_ = _x_ _−_ _x −_ 1 [.]

There is an isomorphism of **Q** ( _y_ )-vector spaces _H_ = _H_ _[w]_ [=1] _⊕H_ _[w]_ [=] _[−]_ [1] given by




- _x_
_x −_ 1




_, F_ ( _x_ ) _−_ _F_




- _x_
_x −_ 1



��
_,_



=



_F_ ( _x_ ) _�→_




- _F_ [+] ( _y_ ) _, F_ _[−]_ ( _y_ ) _/y_ _[−]_ [�]




_F_ ( _x_ ) + _F_



and an isomorphism _H_ _[w]_ [=1] _→H_ _[w]_ [=] _[−]_ [1] given by multiplication by _y_ _[−]_ . Hence

dim **Q** ( _y_ ) _H_ _[w]_ [=1] = [1] 2 [dim] **[Q]** [(] _[y]_ [)] _[ H]_ [ = dim] **[Q]** [(] _[x]_ [)] _[ H][.]_


One can now ask what happens (for example) to a holonomy bound of the form:



��



dim **Q** ( _x_ ) _H ≤_



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _,_ (9.0.22)

log _|φ_ _[′]_ (0) _| −_ _σ_



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]



when translated from the _Y_ (2) or **Q** ( _x_ ) domain into the _Y_ 0(2) or **Q** ( _y_ ) domain?

The answer to this question is that the corresponding bounds (9.0.22) are, like the
dimensions (9.0.21) themselves, also equivalent in the framework of Theorem 2.5.1.
Firstly, we need to make precise what we mean by the _Y_ (2) versus the _Y_ 0(2) domain in the context of formal-analytic arithmetic surfaces and arithmetic holonomy bounds. This is the content and purpose of Lemma 9.0.13. Coming from
the setting of § 2.9.5, “using the _Y_ (2) domain” refers to the holomorphic mappings


152 F. CALEGARI, V. DIMITROV, AND Y. TANG


_φ_ = _φY_ (2) : **D** _→_ **C** ∖ _{_ 1 _}_ = _Y_ (2) _∪{_ 0 _}_ with _φ_ _[−]_ [1] (0) = _{_ 0 _}_, and therefore factorizing
as


_φY_ (2) = _λ ◦_ _ψY_ (2) _,_



where _ψY_ (2) : **D** _→_ **D** is a holomorphic map still having _ψY_ _[−]_ [1]



where _ψY_ (2) : **D** _→_ **D** is a holomorphic map still having _ψY_ (2) [(0)] [=] _[{]_ [0] _[}]_ [.] [The]

proof of this factorization (cf. [Car54, §§ 4.11, 4.12] for the details) reduces to
the fact that _τ_ _�→_ _λ_ ( _τ_ ), _τ_ : **H** _→_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ is a universal covering map
at _τ_ ( _i_ ) = 1 _/_ 2. On the other hand, the basic properties of the modular lambda
map also include _λ_ ( _τ_ + 1) = _λ_ ( _τ_ ) _/_ ( _λ_ ( _τ_ ) _−_ 1) in the _τ_ _∈_ **H** domain, that is
_λ_ ( _−q_ ) = _w_ ( _λ_ ( _q_ )) in the _q_ = _e_ _[πiτ]_ _∈_ **D** domain. Therefore, if we impose the
condition _ψY_ (2)( _−z_ ) = _−ψY_ (2)( _z_ ) on the map _ψY_ (2), then the involution _w_ acts

_≃_

as _w_ ( _φY_ (2)( _z_ )) = _φY_ (2)( _−z_ ). In the special case that _ψY_ (2) : ( **D** _,_ 0) _−→_ (Ψ _,_ 0) is



_≃_

as _w_ ( _φY_ (2)( _z_ )) = _φY_ (2)( _−z_ ). In the special case that _ψY_ (2) : ( **D** _,_ 0) _−→_ (Ψ _,_ 0) is

the Riemann map of a contractible domain Ψ with 0 _∈_ Ψ _⊂_ Ψ _⊂_ **D**, this condition
simply amounts to asking for the domain Ψ to be symmetric across the origin. We
further assume that the open neighborhood _UY_ (2) of the origin meets the conditions of Lemma 9.0.13: namely, _w_ - _UY_ (2)� = _UY_ (2), and _φ_ _[−]_ [1] - _UY_ (2)� _−→≃_ _UY_ (2)



tions of Lemma 9.0.13: namely, _w_ - _UY_ (2)� = _UY_ (2), and _φ_ _[−]_ _Y_ (2) [1] - _UY_ (2)�0 _−→≃_ _UY_ (2)

is a univalent leaf of _φY_ (2) at 0 _∈_ **D** containing all pre-images of Σ [0] _Y_ (2) [.] [We] [note]




- _UY_ (2)




- = _UY_ (2), and _φ_ _[−]_ [1]



_Y_ (2)








- _UY_ (2)



is a univalent leaf of _φY_ (2) at 0 _∈_ **D** containing all pre-images of Σ _Y_ (2) [.] [We] [note]

that this property implies, but is stronger than, the corresponding property for the
inner map _ψY_ (2) in the factorization _φY_ (2) = _λ ◦_ _ψY_ (2).

We are now in the realm of Lemma 9.0.13, where we may look for a decomposition _S_ = Σ [0] _Y_ (2) _[⊔]_ [Σ] _Y_ [1] (2) [with Σ] _Y_ [0] (2) _[⊂]_ _[U][Y]_ [ (2)] [and] _[ φ][Y]_ [ (2)] [:] **[ D]** _[ →]_ **[C]** [∖] _[{]_ [1] _[,]_ [ Σ][1] _Y_ (2) _[}]_ [.] [Under]

these conditions, we obtain from _φY_ (2) a map _φY_ 0(2) such that _φ_ _[∗]_ _Y_ (2) _[f]_ [and] _[φ][∗]_ _Y_ (2) _[F]_




[0] _Y_ (2) _[⊔]_ [Σ] _Y_ [1]




[1] _Y_ (2) [with Σ] _Y_ [0]




[0] _Y_ (2) _[⊂]_ _[U][Y]_ [ (2)] [and] _[ φ][Y]_ [ (2)] [:] **[ D]** _[ →]_ **[C]** [∖] _[{]_ [1] _[,]_ [ Σ][1] _Y_




_[∗]_ _Y_ (2) _[f]_ [and] _[φ][∗]_ _Y_



these conditions, we obtain from _φY_ (2) a map _φY_ 0(2) such that _φY_ (2) _[f]_ [and] _[φ]_ _Y_ 0(2) _[F]_

are meromorphic on **D** for any _f_ _∈H_ or _F_ _∈H_ _[w]_ [=1] respectively.

It is with these choices _φY_ (2) and _φY_ 0(2) for the analytic mapping _φ_, and with
correspondingly the terms _σ_ := _τ_ ( **b** ), resp. _σ_ := _τ_ (2 **b** ) = 2 _τ_ ( **b** ) under the formulation of Theorem 2.5.1, that we are comparing the holonomy quotients (9.0.22)
under the dictionary supplied by Lemma 9.0.3.

We now substantiate our claim that these two quotients (9.0.22) are exactly
equal. The preceding analysis relies on the fact that the map _Y_ (2) _→_ _Y_ 0(2) of
algebraic stacks is ´etale. On the other hand, as the branched double covering of
rational algebraic curves _X_ (2) _→_ _X_ 0(2) is totally ramified over the center _h_ = 0
(the cusp _τ_ = _i∞_ ) of our formal function expansions, it follows by the projection
formula in Lemma 7.4.5 that _both_ the corresponding integral and conformal radius
terms on the _Y_ 0(2) version of the holonomy quotient (9.0.22) are exactly scaled by
the degree of that covering (which in our case is equal to two). In our basic situation,
we can see this in a very direct and explicit way as follows. Let us write _H_ ( _τ_ ) for
the hauptmodul _h_ evaluated at _e_ [2] _[πiτ]_, and _L_ ( _τ_ ) for _λ_ evaluated at _e_ _[πiτ]_, both with _τ_
in the upper half plane **H** . If _ψY_ (2)( _e_ _[iθ]_ ) = _e_ [2] _[πiτ]_ with _τ_ _∈_ **H**, then, making some
(consistent) choice of square roots, we have


_φY_ 0(2)( _e_ _[iθ]_ ) = _h_ ( _e_ [2] _[πiτ]_ ) = _H_ ( _τ_ ) _,_


whereas


_L_ ( _τ_ )
_φY_ (2)( _e_ _[iθ/]_ [2] ) = _λ_ ( _e_ _[πiτ]_ ) = _L_ ( _τ_ ) _,_ _φY_ (2)( _−e_ _[iθ/]_ [2] ) = _L_ ( _τ_ + 1) = _L_ ( _τ_ ) _−_ 1 _[.]_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 153


In particular, the _Y_ (2) integral involving log _|L_ ( _τ_ ) _−_ _L_ ( _σ_ ) _|_ becomes, after dividing
the integral up into four pieces, an integral of



log _|L_ ( _τ_ ) _−_ _L_ ( _σ_ ) _|_ + log



_L_ ( _τ_ )
���� _L_ ( _τ_ ) _−_ 1 _[−]_ _[L]_ [(] _[σ]_ [)] ����



_._
����



_L_ ( _τ_ ) _L_ ( _σ_ )
+ log
���� ���� _L_ ( _τ_ ) _−_ 1 _[−]_ _L_ ( _σ_ ) _−_ 1



+ log



_L_ ( _σ_ )
_L_ ( _τ_ ) _−_
���� _L_ ( _σ_ ) _−_ 1



But now (using only the multiplicativity property of the logarithm and some elementary algebra) this is exactly



_L_ ( _τ_ ) _L_ ( _σ_ )
2 log _L_ ( _τ_ ) +
���� _L_ ( _τ_ ) _−_ 1 _[−]_ _[L]_ [(] _[σ]_ [)] _[ −]_ _L_ ( _σ_ ) _−_ 1



= 2 log _|H_ ( _τ_ ) _−_ _H_ ( _σ_ ) _|._
����



Taking into account the factors of 2 coming from the various scalings, this means
that the integral in the _Y_ 0(2) domain is _precisely_ _double_ the integral in the _Y_ (2)
domain. On the other hand, the conformal radius is also squared (this is clear for
the factors of _ψY_ (2) and _ψY_ _′_ (2) together with the equality _|h_ _[′]_ (0) _|_ = 256 = _|λ_ _[′]_ (0) _|_ [2] ),
and so the logarithm of the conformal radius is also doubled. At the same time, in
the context of Lemma 9.0.3, the invariant _σ_ = [�] _i_ _[r]_ =1 _[c][i]_ [is] _[also]_ [doubled,] [and] [so] [is]

the invariant _τ_ ( **b** ) in the context of Theorem 2.5.1.

In summary, the bound (9.0.22) applied to dim **Q** ( _x_ ) _H_ and dim **Q** ( _y_ ) _H_ _[w]_ [=1] (which
are equal by equation (9.0.21)) gives the same result in both cases. This therefore
gives a (rough) equivalence between these two problems on both the arithmetic
and the analytic sides. However, it is also important to note is that this crisp
equivalence of the bounds only applies to the framework of the crude denominator
types as stated in Theorem 2.5.1 or Lemma 9.0.3, and that there _is_ still a difference
once we start to consider refined denominators data, such as with the _τ_ _[♯]_ from the
added integrals in § 6. We shall see in § 10.3 that it can then be advantageous to
perform the _φY_ (2) ⇝ _φY_ 0(2) analytic descent passage that we detailed in this Basic
Remark. _△_


10. Pure functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ and on **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_


The goal of this section is to write down a number of _G_ -functions with nice
integrality properties on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_, and then, using the translation discussion
in § 9, on **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_ as well, where the point _y_ = 4 should be though of as an
elliptic point of order 2. In terms of local systems on an orbifold, the proper way
to think of these domains is as the modular curves _Y_ (2) in the coordinate _x_ = _λ_,
and respectively, _Y_ 0(2) in the coordinate _y_ = _x_ [2] _/_ ( _x −_ 1) = _λ_ [2] _/_ ( _λ −_ 1) = _h_ .


10.1. **Five** **functions** **of** **type** [1 _, . . ., n_ ] [2] **on** **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ **.** There are four obvious **Q** ( _x_ )-linearly independent _G_ -functions we can write down on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_


154 F. CALEGARI, V. DIMITROV, AND Y. TANG


with denominator type _τ_ = [1 _,_ 2 _,_ 3 _, . . ., n_ ] [2] . Namely:


_A_ 1( _x_ ) = 1 _,_



_A_ 2( _x_ ) = _−_ log(1 _−_ _x_ ) =


_A_ 3( _x_ ) = log [2] (1 _−_ _x_ ) =


_A_ 4( _x_ ) = Li2( _x_ ) =



_∞_



_n_ =1



_∞_



_n_ =1



_x_ _[n]_

_n_ _[,]_



_x_ _[n]_

_n_ [2] _[.]_




- _∞_

 

_n_ =1



_x_ _[n]_


_n_



�2



_,_



(10.1.1)



Clearly _A_ 2( _x_ ) additionally has type _τ_ = [1 _,_ 2 _,_ 3 _, . . ., n_ ], and _A_ 3( _x_ ) has denominator
type [1 _,_ 2 _, . . ., n_ ][1 _,_ 2 _, . . ., n/_ 2]. These functions are linearly independent over **Q** ( _x_ ).
Using symmetrizations, we also obtain 4 linearly independent functions over **Q** ( _y_ ).
These can be given explicitly as follows:


_B_ 1( _y_ ) = 1 _,_



_√_

- _y_

2







_B_ 2( _y_ ) =


_B_ 3( _y_ ) =



_∞_



_n_ =2

_∞_



_n_ =1



2 _y_ _[n]_ _·_ [(] _[n][ −]_ [2)!] _[n]_ [!] = 2 _y −_ 2
(2 _n_ )!



_y_ _[n]_ _·_ [(] _[n][ −]_ [1)!][2] = 2 arcsin( _[√]_ _y/_ 2) [2]

(2 _n_ )!




~~�~~ _y_ (4 _−_ _y_ ) arcsin



��
Li2( _x_ ) _−_ Li2




- _x_
_x −_ 1



��



(10.1.2)



_B_ 4( _y_ ) = Sym _[−]_ Li2( _y_ ) =


= _−_ 2� _y_ (4 _−_ _y_ )




- _x_
_x −_
_x −_ 1



_√_

   - _y_
arcsin

- 2








- _n_

 

_k_ =0



�2 _k_

_k_




- 1
(2 _k −_ 1)(2 _n −_ 2 _k_ + 1) [2]



_y_


��2 _n −_ 2 _k_
_n −_ _k_







= 4 _·_



_∞_



_n_ =0



_y_ _[n]_ [+1]

16 _[n]_




_[y]_ [2]

+ [31] _[y]_ [3]
9 900



88200 [+] _[ . . . .]_



= _−_ 4 _y_ + [4] _[y]_ [2]




_[y]_ [3] [389] _[y]_ [4]

900 [+] 88200



These functions all have denominator type subsumed by [1 _,_ 2 _, . . .,_ 2 _n_ ] [2] (for a
more precise description, see Lemma 10.2.2 and Remark 10.2.3).

We spent a possibly embarrassing period of time believing that the four functions _A_ 1( _x_ ) _, . . ., A_ 4( _x_ ) spanned the **Q** ( _x_ )-vector space of functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_
with denominator type _τ_ = [1 _,_ 2 _, . . ., n_ ] [2] . However, there is also a fifth function one
can write down. It arises more naturally in the **Q** ( _y_ )-domain, namely as




- 1 _/_ 2 1 1 _[y]_ - _._ (10.1.3)
3 _/_ 2 3 _/_ 2 [;] 4



_B_ 5( _y_ ) =



_∞_



_n_ =1



( _n −_ 1)! [2]
_y_ _[n]_ _·_ [3] _[F]_ [2]

(2 _n −_ 1)! _·_ (2 _n −_ 1) [=] _[ y][ ·]_



The function _B_ 5( _y_ ) arises in Nesterenko’s approximations [Nes16] to Catalan’s constant _G_ = _L_ (2 _, χ−_ 4) [Cat1882] in association with the equality


_B_ 5(4) = 8 _G_ (10.1.4)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 155


due to Nielsen [Nie1909, page 166]. Here _B_ 5( _y_ ) is of type [1 _,_ 2 _,_ 3 _, . . .,_ 2 _n_ ] [2] (and even
somewhat better than this, see Lemma 10.2.2). One can easily define a corresponding function




- _x_
_x_ +
_x −_ 1



��
(10.1.5)



_A_ 5( _x_ ) = _J_ ( _x_ ) = _x ·_ 3 _F_ 2




- 1 _/_ 2 1 1 [1]
3 _/_ 2 3 _/_ 2 [;] 4



on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ with denominator type _τ_ = [1 _,_ 2 _,_ 3 _, . . ., n_ ] [2], which we originally
missed! If




_[d]_ [2]
_L_ = 2 _x_ (1 _−_ _x_ ) [2]



_dx_ [+ 1] _[,]_




_[d]_ _[d]_

_dx_ [2] [+ (2] _[ −]_ _[x]_ [)(1] _[ −]_ _[x]_ [)]



then _LJ_ ( _x_ ) = 2 _−_ 2 _x_ . We also see that


2 _x_ ( _x −_ 1) _[dJ]_ [(] _[x]_ [)] _−_ _xJ_ ( _x_ ) = 2(1 _−_ _x_ ) log(1 _−_ _x_ ) _._ (10.1.6)
_dx_

From the differential equation we see that _J_ ( _x_ ) is defined on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ . The
solutions to the homogenous differential equation _L_ ( _F_ ) = 0 are given by



1 _−_ _x,_



_A_ ( _x_ ) =



_√_



_√_

   - 1 + 1 _−_ _x_
1 _−_ _x ·_ log
1 _−_ ~~_[√]_~~ 1 _−_ _x_




_._



_√_
1 _−_ _x ·_ arctanh(



_√_
1 _−_ _x_ ) = [1]
2 _[·]_



_B_ ( _x_ ) =



_√_



Using the method of variation of parameters, an explicit solution to the ODE is
given by _H_ ( _x_ ) defined as follows:



_√_
2



_√_ _√_
1 _−_ _x·_ arctanh( 1 _−_ _x_ ) log( _−_ 1+ _x_ ) _−_ 2



1 _−_ _x_ - _−_ Li2



1 _−_ _x_ - + Li2



_√_

- _−_



_√_

- 1 _−_ _x_ �� _,_



and, having made suitable choices for the various analytic continuations of these
terms, one can write

_J_ ( _x_ ) = _H_ ( _x_ ) _−_ 2 _πiB_ ( _x_ ) + _[π]_ [2]

2 _[A]_ [(] _[x]_ [)] _[.]_


In retrospect, an easier (if equivalent) way to write a new **Q** ( _x_ )-linearly independent
function (that gives the same span as _J_ ( _x_ )) while remaining entirely on **P** [1] ∖
_{_ 0 _,_ 1 _, ∞}_ is to consider the integral:



1
~~_√_~~
1 _−_ _x_




- _x_


0



log(1 _−_ _t_ )

(10.1.7)
_t_ ~~_[√]_~~ 1 _−_ _t_ _[dt.]_



What is surprising in this formulation is the unexpected lack of extra powers of 2 in
the denominators of the Taylor series expansion of (10.1.7). While the individual
factors 1 _/_ _[√]_ 1 _−_ _x_ and - log(1 _x_ ~~_[√]_~~ 1 _−−xx_ ) _[dx]_ [have] [2-adic] [convergence] [discs] _[|][x][|]_ [2] _[<]_ [1] _[/]_ [4] [at]

_x_ = 0, their product overconverges to the full unit open 2-adic disc _|x|_ 2 _<_ 1.


**Remark** **10.1.8.** One can prove that the _k_ _∈_ **N** _>_ 0 for which the Taylor series of



1
~~_√_~~
1 _−_ _x_




- log _k−_ 1(1 _−_ _x_ )
_dx_ (10.1.9)
_x_ ~~_[√]_~~ 1 _−_ _x_



converges on the 2-adic unit disc _|x|_ 2 _<_ 1 are exactly the positive even integers,
and that for these _k_, the Taylor expansion belongs to



_∞_



_n_ =1



1
_Jk_ ( _x_ ) := ~~_√_~~
1 _−_ _x_




- log _k−_ 1(1 _−_ _x_ )
_dx ∈_
_x_ ~~_[√]_~~ 1 _−_ _x_



_x_ _[n]_

[1 _, . . ., n_ ] _[k]_ **[Z]** _[.]_


156 F. CALEGARI, V. DIMITROV, AND Y. TANG


This defines a sequence _J_ 2 _, J_ 4 _, J_ 6 _, . . ._ (with _J_ 2 = _J_ ) of _G_ -functions holonomic on
**P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_, of denominator types _x_ _[n]_ _/_ [1 _, . . ., n_ ] _[∗]_, and independent over the multiple polylogarithm ring § 10.3. _△_


10.2. **Added** **integrations.** We define two more functions _B_ 6( _y_ ) and _B_ 7( _y_ ) as
follows:



_∞_



_n_ =1



_y_ _[n]_ _·_ [(] _[n][ −]_ [1)!][2]

_n_ (2 _n_ )! _[,]_



(10.2.1)




- 2 arcsin( _√y/_ 2)2

_dy_ =
_y_



_B_ 6( _y_ ) =


_B_ 7( _y_ ) =


We have:




- _B_ 3( _y_ )
_dy_ =
_y_


- _B_ 4( _y_ )
_dy._
_y_



**Lemma** **10.2.2.** _The_ _denominator_ _types_ _of_ _Bi_ ( _y_ ) _for_ _i_ = 1 _, . . ._ 7 _,_ _as_ _defined_ _in_
_equations_ _(10.1.2),_ _(10.1.3),_ _and_ _(10.2.1)_ _are_ _as_ _follows:_


_(1)_ _B_ 1( _y_ ) _has_ _trivial_ _denominator_ _type._
_(2)_ _B_ 2( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _,, . . .,_ 2 _n_ ] _._
_(3)_ _B_ 3( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _, . . .,_ 2 _n_ ] _n._
_(4)_ _B_ 4( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _,, . . .,_ 2 _n_ ] [2] _._
_(5)_ _B_ 5( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _,, . . .,_ 2 _n_ ](2 _n −_ 1) _,_ _and_ _thus_ _in_ _particular_

_of_ _denominator_ _type_ [1 _,_ 2 _, . . .,_ 2 _n_ ] [2] _._
_(6)_ _B_ 6( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _, . . .,_ 2 _n_ ] _n_ [2] _,_ _and_ _thus_ _in_ _particular_ _of_ _de-_

_nominator_ _type_ [1 _, . . ., n_ ][1 _, . . .,_ 2 _n_ ] _n,_ _and_ a fortiori [1 _,_ 2 _, . . .,_ 2 _n_ ] [2] _n._
_(7)_ _B_ 7( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _,, . . .,_ 2 _n_ ] [2] _n._


_Proof._ This follows in the case of _B_ 4( _y_ ) from Lemma 9.0.3, and in the case of _B_ 7( _y_ )
from direct integration from the _n_ = 4 case. For the remainder, it follows by direct
computation since there is an explicit expression in terms of factorials for the general
coefficient. 

**Remark** **10.2.3.** In fact the denominators of these functions have a somewhat
better type, namely the [1 _, . . .,_ 2 _n_ ] can be relaxed to _n_ ( _n −_ 1)�2 _n_ �. In practice this



�2 _n_
_n_



better type, namely the [1 _, . . .,_ 2 _n_ ] can be relaxed to _n_ ( _n −_ 1)�2 _nn_ �. In practice this

means that the prime product [�] 2 _n/_ 3 _<p<n_ _[p]_ [is] [absent] [from] [the] [[1] _[, . . .,]_ [ 2] _[n]_ []] [part] [of]



means that the prime product [�] 2 _n/_ 3 _<p<n_ _[p]_ [is] [absent] [from] [the] [[1] _[, . . .,]_ [ 2] _[n]_ []] [part] [of]

these denominators. This remark seems to not make any improvement in the setup
for Theorem A, but the possibility of canceling prime products could be useful to
exploit in other contexts. _△_


We shall prove in § 12 that the seven functions _Bi_ ( _y_ ) are linearly independent
over **Q** ( _y_ ).


10.3. **The** **multiple** **polylogarithm** **ring.** (This section is more of an extended
aside and can be omitted on first reading.) Over **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_, a basic construction of _G_ -functions of type [1 _, . . ., n_ ] _[•]_ is supplied by the single variable multiple
polylogarithm functions



_x_ _[n]_ [1]

_n_ _[k]_ 1 [1] _[n]_ 2 _[k]_ [2] _[· · ·][ n]_ _d_ _[k][d]_



Li _k_ 1 _,...,kd_ ( _x_ ) =




 

_n_ 1 _>n_ 2 _>...>nd_



_._ (10.3.1)



Of these, the following eight functions form a maximal **Q** ( _x_ )-linearly independent
set with type _n_ [1 _, . . ., n_ ] [2] :


1 _,_ Li1 _,_ Li1 _,_ 1 _,_ Li2 _,_ Li1 _,_ 1 _,_ 1 _,_ Li1 _·_ Li2 _,_ Li1 _,_ 2 _,_ Li3 _._ (10.3.2)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 157


In Remark 10.1.8, we found that the multiple polylogarithms do not exhaust all
the **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ functions of the type [1 _, . . ., n_ ] _[•]_, and in particular, that we can
add to (10.3.2) a ninth independent function (10.1.7) of the [1 _, . . ., n_ ] [2] type. By
symmetrization, these nine **Q** ( _x_ )-linearly independent functions go to nine **Q** ( _y_ )linearly independent functions on **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_ with **Z** _/_ 2 local monodromies at
the elliptic point _y_ = 4. However, whereas in Lemma 9.0.3 we proved that the
two symmetrization operations _F_ ( _x_ ) ⇝ _F_ _[±]_ ( _y_ ) take the type [1 _, . . ., n_ ] _[σ]_ to the
type [1 _, . . .,_ 2 _n_ ] _[σ]_, an examination of the polynomials (9.0.7) of the proof reveals
that the plus symmetrization _F_ [+] takes the integrated type _n_ [1 _, . . ., n_ ] _[σ]_ to the
integrated type _n_ [1 _, . . .,_ 2 _n_ ] _[σ]_, but the minus symmetrization _F_ _[−]_ spoils the integrated type _n_ [1 _, . . ., n_ ] _[σ]_ into [1 _, . . .,_ 2 _n_ ] _[σ]_ [+1] . This is why, as it turns out, the
nine **Q** ( _x_ )-independent functions of type _n_ [1 _, . . ., n_ ] [2] on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ go to only
seven **Q** ( _y_ )-independent functions of type _n_ [1 _, . . .,_ 2 _n_ ] [2] : the above _Bi_ ( _y_ ). A similar remark shall apply to § 12.1, where under a supposed **Q** -linear dependency
among 1 _, ζ_ (2) _, L_ (2 _, χ−_ 3) we would get as many as 17 independent functions over
_x_ _∈_ **P** [1] ∖ _{_ 0 _,_ 1 _/_ 9 _, −_ 1 _/_ 8 _,_ 1 _, ∞}_ with the integrated type _n_ [1 _, . . ., n_ ] [2] and holomorphic at _{_ 0 _,_ 1 _/_ 9 _, −_ 1 _/_ 8 _}_ (only the above-listed nine of which really exist), but only 14
of the symmetrizations (seven of them genuine) have the corresponding integrated
type _n_ [1 _, . . .,_ 2 _n_ ] [2] .

One of the key ideas in our paper is that while  - as explained in Basic Remark 9.0.20 — our holonomy bounds are equivalent for the data ( _φ_ ; [�] [1 _, . . .,_ **b** _n_ ]) :=

- _λ_ [2] _/_ ( _λ −_ 1) _,_ [1 _, . . .,_ 2 _n_ ] [2][�] and ( _φ_ ; [�] [1 _, . . .,_ **b** _n_ ]) := - _λ,_ [1 _, . . ., n_ ] [2][�], the integrated

type



and ( _φ_ ; [�] [1 _, . . .,_ **b** _n_ ]) :=




- _λ,_ [1 _, . . ., n_ ] [2][�]




- _λ_ [2] _/_ ( _λ −_ 1) _, n_ [1 _, . . .,_ 2 _n_ ] [2][�]



( _φ_ ;




- _n_ **[e]** [1 _, . . .,_ **b** _n_ ]) :=



yields significantly better bounds than the integrated type




- _λ, n_ [1 _, . . ., n_ ] [2][�]



;



( _φ_ ;




- _n_ **[e]** [1 _, . . .,_ **b** _n_ ]) :=



so much so that the 14 functions in the former type turn out to be a far stronger
constraint than the 17 functions in the latter type. We elaborate on this comparison
in our next remark.


**Remark** **10.3.3.** (This remark is best appreciated after reading the entire proof of
Theorem A, although it still makes the most sense to place it in this section.) The
above 17 functions of denominator type _n_ [1 _, . . ., n_ ] [2] fit into the following refined
denominators scheme in Theorem 6.0.2:



�t



**b** :=




- 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1



and the integrations vector


**e** := (0 _,_ 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1; 0; 0 _,_ 0 _,_ 0 _,_ 0 _,_ 1 _,_ 1 _,_ 1 _,_ 1) _._


The first eight entries here are indexed by the row (10.3.2), in precisely this order, where, in view of the term max _i_ ( _ei_ ) in the definition (6.0.5) of _τ_ _[♯]_, we opt to
subsume Li2 into the type _n_ [1 _, . . ., n_ ] and Li3 into the type _n_ [1 _, . . ., n_ ] [2] . The ninth
entry is the function (10.1.7). Finally, writing _H_ ( _x_ ) _∈_ **Q** _x_ for the function in

                                -                                 

158 F. CALEGARI, V. DIMITROV, AND Y. TANG


Proposition 11.1.8 below, the eight last entries are the fictive functions




- - _x_
_,_ _H_ _[′]_

_x −_ 1




_,_



_H_ ( _x_ ) _,_ _H_ _[′]_ ( _x_ ) _,_ _H_




- _x_
_x −_ 1




- _H_ ( _x_ ) _−_ _H_ (0)
_dx,_
_x_


- _H_ ( _x_ ) _−_ _H_ (0)
_dx,_
_x −_ 1




- _H_ - _x−x_ 1



_dx,_
_x −_ 1




- _H_ - _x−x_ 1





_−_ _H_ (0)

_dx,_
_x_



_−_ _H_ (0)



which turn out to be **Q** ( _x_ )-linearly independent and holonomic on **P** [1] ∖ _{_ 0 _,_ 1 _/_ 9 _, −_ 1 _/_ 8 _,_ 1 _, ∞}_ .

Recall that _τ_ ( **b** ; **e** ) = _τ_ _[♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ) is built out of two pieces. For these denominator types, we calculate

_τ_ _[♭]_ ( **b** ) = [(1 + 3)] _[ ·]_ [ 0 + (5 + 7)] _[ ·]_ [ 1 + (9 + 11 + 13 +] _[ . . .]_ [ + 33)] _[ ·]_ [ 2]

17 [2]

= [558]

289 [= 1] _[.]_ [93079584] _[ . . .]_


which improves over the crude main denominator cap _σ_ = 2. The value for _τ_ _[♭]_ ( **b** )
we obtain here is even better than the corresponding value 191 _/_ 49 = 2 _·_ 1 _._ 948979 _. . ._
that we will use in § 13; for here we can further exploit the special integrated type _n_
of Li1 = - _dx/_ ( _x −_ 1). But for the other piece _τ_ _[♯]_ ( **e** ) of _τ_ ( **b** ; **e** ) we get


_τ_ _[♯]_ ( **e** ) = 83711 _/_ 242760 = 0 _._ 34483 _. . .,_


with the optimal _ξ_ in (6.0.5) being a certain short interval containing the choice _ξ_ =
57 _/_ 40. In total here,


_τ_ ( **b** ; **e** ) = 558 _/_ 289 + 83711 _/_ 242760 = 552431 _/_ 242760 = 2 _._ 275626 _. . . ._


This is _very_ much inferior to the value 16603 _/_ 3920 = 2 _·_ 2 _._ 1173 _. . ._ in (13.0.6), and
the three additional functions are not nearly enough to compensate, as we now
explain.

To look into the numerics of the holonomy quotients, we can choose the map _φ_
as the optimal map of the form


_φ_ ( _z_ ) := _λ_ ( _G_ ( _z_ )) _,_ _G_ : ( **D** _,_ 0) _→_ ( **D** _,_ 0) _,_ _φ_ _[′]_ (0) = 16 _G_ _[′]_ (0) _,_


where concretely _G_ can be (for example) the Riemann mapping for the topological
disc inside **D** constrained by any simple closed contour that encircles the origin,
precisely like the contours we study in § A. To be admissible, the contour must not
enclose any of the non-real fiber points in _λ_ _[−]_ [1] (1 _/_ 9) and _λ_ _[−]_ [1] ( _−_ 1 _/_ 8), but let us even
ignore this point since it will only make the numerics worse. Then the holonomy
bound, which would have to compare to _m_ = 17, is by the quotient



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]



_._ (10.3.4)

[552431] 242760



log 16 + log _|G_ _[′]_ (0) _| −_ [552431]



Using a (lightly) optimized choice Gob(0 _._ 92 _,_ 110 _,_ 23) from the gobble contours defined in § A.2, we find that _|G_ _[′]_ (0) _|_ = 0 _._ 9163768 _. . ._ and the quotient (10.3.4) comes
out to approximately 22 _._ 7527, a rather long distance from the requisite threshold
of 17. _△_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 159


10.3.5. _Perspective_ _on_ _Theorems_ _A_ _and_ _C._ This is why we shall henceforth stick
with the type _n_ [1 _, . . .,_ 2 _n_ ] [2] functions _fi_ ( _y_ ) (such as the above _Bi_ ( _y_ )), holonomic
with singularities at _y_ = _∞_, at _y_ = 4 with a **Z** _/_ 2 local monodromy, and with all
other singularities being overconvergent for the _fi_ ( _y_ ), and close enough to 0. In the
application to Theorems A and C, these latter “overconvergent” singularities turn
out to be _{_ 0 _, −_ 1 _/_ 72 _}_, as we find out in the next section. Armed with Theorem 6.0.2,
we will find in § 13 that these singularities _{_ 0 _, −_ 1 _/_ 72 _}_ are indeed close enough to 0,
and that a holonomy bound smaller than 14 can fortuitously be reached: proving that such 14 independent functions cannot simultaneously exist. Ultimately,
this contradicts the supposed **Q** -linear dependency among 1 _, ζ_ (2), and _L_ (2 _, χ−_ 3),
where as many as 7 of the 14 functions arise from any such linear relationship via
Lemma 12.1.1.


11. Zagier’s sequences **A** and **C**


11.1. **Definitions** **and** **basic** **properties.** In this section, we construct a number
of holonomic functions converging on the unit disc and extending to holomorphic
functions on the universal cover of **P** [1] ∖ _{_ 0 _,_ 1 _/_ 9 _, −_ 1 _/_ 8 _,_ 1 _, ∞}_, and also on the universal cover of (the orbifold/stack) **P** [1] ∖ _{_ 0 _, −_ 1 _/_ 72 _,_ 4 _, ∞}_ where _y_ = 4 is an elliptic
point of order 2. Under the hypothesis that there is a **Q** -linear relation between 1,
_ζ_ (2), and _L_ (2 _, χ−_ 3), these functions would have rational coefficients and bounded
denominator growth. These constructions all come - in a form very close to what
is presented here - from a paper of Zagier [Zag09], but the sequences themselves
were certainly considered before then in similar contexts, including in particular
in [SB85], and the arguments required to prove the required identities were first
observed by Beukers [Beu87]. They arise more or less as solutions to Picard–Fuchs
equations associated to modular curves with precisely four cusps. The observation that certain linear combinations of solutions in **Q** _x_ whose coefficients are
interesting periods are overconvergent (that is, extend analytically� - across the singular point of the ODE closest to _x_ = 0) was exploited by Beukers [Beu87] to
give a reinterpretation of Ap´ery’s original proof that _ζ_ (2) and _ζ_ (3) are irrational.
As Zagier notes, however, the particular functions we consider (associated to the
sequences **A** and **C** in the notation of [Zag09]) - while giving sequences which
converge to both _ζ_ (2) and _L_ (2 _, χ−_ 3) - “do not converge quickly enough to yield
the irrationality of the limit” ([Zag09, p. 360]). To be precise, these simultaneous
approximations _un/qn_ _→_ _L_ (2 _, χ−_ 3) _, vn/qn_ _→_ _ζ_ (2) converge at the rate _qn_ _[−][c]_ where



approximations _un/qn_ _→_ _L_ (2 _, χ−_ 3) _, vn/qn_ _→_ _ζ_ (2) converge at the rate _qn_ where

_c_ = log 9��2+log 9� = 0 _._ 52349 _. . ._, whereas, in the classical scheme for irrationality



_c_ = log 9��2+log 9� = 0 _._ 52349 _. . ._, whereas, in the classical scheme for irrationality

proofs, an exponent _c >_ 1 would be required. And yet, these functions are precisely
the required input in our method to prove the desired irrationality results, by exploiting not simply the convergence properties of these functions on the unit disc
_|x| <_ 1, but also their analytic continuations beyond the boundary point _x_ = 1.

The following is standard, and can also be read off from [Zag09, Table 3, p. 357]:


**Lemma** **11.1.1.** _The_ _function_



_x_ = _q_



_∞_



_n_ =1



(1 _−_ _q_ _[n]_ ) [4] (1 _−_ _q_ [6] _[n]_ ) [8]

(1 _−_ _q_ [2] _[n]_ ) [8] (1 _−_ _q_ [3] _[n]_ ) [4] [=] _[ q][ −]_ [4] _[q]_ [2][ + 10] _[q]_ [3][ +] _[ . . .]_ (11.1.2)



_with_ _q_ = _e_ [2] _[πiτ]_ _defines_ _a_ _uniformization_ _map_


_x_ : _Y_ 0(6) = **H** _/_ Γ0(6) _→_ **P** [1] ∖ _{_ 0 _,_ 1 _/_ 9 _,_ 1 _, ∞}_


160 F. CALEGARI, V. DIMITROV, AND Y. TANG


_taking_ _the_ Γ0(6) _cusps_ _τ_ = _i∞,_ 0 _,_ 1 _/_ 3 _,_ 1 _/_ 2 _to_ _the_ _respective_ _cusps_ _x_ = 0 _,_ 1 _/_ 9 _,_ 1 _, ∞._


Note that one can formally invert this power series and write



_q_ = _x_ + 4 _x_ [2] + 22 _x_ [3] + _. . . ∈_ **Z** _x_ _._ (11.1.3)

                -                 


It follows that any power series in **Z** _q_ can be written formally as a power series
in **Z** _x_, and any power series in **Q** - _q_ - can be written formally as a power series
in **Q** - _x_ �. - 
   -   


Let



_χ−_ 3( _n_ ) =




- _−_ 3 
_n_



be the unique primitive character of conductor 3. Consider the theta function of
the Eisenstein lattice **Z** [ _ζ_ 3]:



_q_ _[m]_ [2][+] _[mn]_ [+] _[n]_ [2] _._



_θ−_ 3( _τ_ ) :=






_m,n∈_ **Z**



This is a weight one modular form of level Γ0(3), and incidentally also an Eisenstein
series







_∞_

_θ−_ 3( _τ_ ) = 1 + 6 

_n_ =1







 [�]

_d|n_



_χ−_ 3( _n_ ) _q_ _[n]_ _∈_ _M_ 1(Γ0(3) _, χ−_ 3) _._



 _q_ _[n]_ _∈_ _M_ 1(Γ0(3) _, χ−_ 3) _._



On Γ0(6), we get the weight one Eisenstein series



_∞_



_n_ =1



_χ−_ 3( _n_ ) _q_ [2] _[n]_

1 _−_ _q_ [2] _[n]_



_A_ := _[θ][−]_ [3][(] _[τ]_ [) +] _[ θ][−]_ [3][(2] _[τ]_ [)] = 1 + 3

2



_A_ := _[θ][−]_ [3][(] _[τ]_ [) +] _[ θ][−]_ [3][(2] _[τ]_ [)]



_∞_



_n_ =1



_χ−_ 3( _n_ ) _q_ _[n]_

+ 3
1 _−_ _q_ _[n]_



= 1 + 3 _q_ + 3 _q_ [2] + 3 _q_ [3] + _. . . ∈_ _M_ 1(Γ0(6) _, χ−_ 3) _._


Further we have these weight three Eisenstein series in _M_ 3(Γ0(6) _, χ−_ 3):







_∞_



_n_ =1



 [�] ( _−_ 1) _[d][−]_ [1] _χ−_ 3( _n/d_ ) _d_ [2]

_d|n_





 _q_ _[n]_



and





_χ−_ 3( _d_ ) _d_ [2]  _q_ _[n]_ _−_



_∞_



_n_ =1





_χ−_ 3( _d_ ) _d_ [2]  _q_ [2] _[n]_ _._



_∞_



_n_ =1





 [�]

_d|n_





 [�]

_d|n_



Let us write them respectively as _θ_ [2] _B_ and _θ_ [2] _C_, where _θ_ = (2 _πi_ ) _[−]_ [1] _d/dτ_ = _qd/dq_,
and the _Eichler_ _integrals_ _B_ and _C_ compute to the following:







 _[q][n]_



_∞_

_B_ = 

_n_ =1


_∞_

= 

_n_ =1


_∞_

_C_ = 

_n_ =1









 [�]

_d|n_



_∞_



_n_ =1



_χ−_ 3( _n_ ) _q_ [2] _[n]_

_n_ [2] (1 _−_ _q_ [2] _[n]_ )



 [�] ( _−_ 1) _[d][−]_ [1] _χ−_ 3( _n/d_ ) _d_ [2]

_d|n_



_n_ [2] [=]



_∞_



_n_ =1



_χ−_ 3( _n_ ) _q_ _[n]_

_n_ [2] (1 _−_ _q_ _[n]_ ) _[−]_ [2]



_q_ _[n]_
_χ−_ 3( _n_ ) _n_ _[−]_ [2]



_q_ _[n]_

1 + _q_ _[n]_ [=] _[ q][ −]_ [5] 4 _[q]_ [2]




_[q]_ [2]

+ _q_ [3] _−_ [11] _[q]_ [4]
4 16




_[q]_ [4]

+ [44] _[q]_ [5]
16 25



+ _. . .,_
25













 [�]

_d|n_



4



_χ−_ 3( _d_ ) _d_ [2]



 _[q][n]_



_n_ _[q]_ [2] _[−]_ [1] 4



_n_ [2]



_∞_



_n_ =1



_χ−_ 3( _d_ ) _d_ [2]



 _[q]_ [2] _[n]_



+ _. . ._
25



= [1]

4



_∞_



_n_ =1



_χ−_ 3( _n_ )



�4Li2( _q_ _[n]_ ) _−_ Li2( _q_ [2] _[n]_ )� = _q −_ _q_ [2] + _[q]_ [3]




[3]

9 [+] _[ q]_ [4] _[ −]_ [24] 25 _[q]_ [5]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 161


These formulas make it plain [38] that lim _q→_ 1 _B_ = 2 [1] _[L]_ [(2] _[, χ][−]_ [3][) and lim] _[q][→]_ [1] _[ C]_ [=] [1] 4 _[ζ]_ [(2).]

Moreover, by canceling modularity factors in the opposite weights 1 and _−_ 1 (the
latter coming from basic properties [Wei77] of Eichler integrals), the forms _A_ ( _B −_

1
2 _[L]_ [(2] _[, χ][−]_ [3][)) and] _[ A]_ [(] _[C][ −]_ [1] 4 _[ζ]_ [(2)) have a weight zero symmetry around the Γ][0][(6) cusp]
_τ_ = 0. Expressing these two products in the Hauptmodul coordinate _x_ leads to
holonomic functions on _Y_ 0(6) _[∼]_ = **P** [1] ∖ _{_ 0 _,_ 1 _/_ 9 _,_ 1 _, ∞}_ (see, for example, [KZ01, § 2.3])
which are overconvergent at _x_ = 1 _/_ 9, and such that the coefficients of the factors
_AB_ and _AC_ in **Q** _x_ give rise to simultaneous Ap´ery limits [1] 2 _[L]_ [(2] _[, χ][−]_ [3][)] [and] [1] 4 _[ζ]_ [(2)]

when compared to� the� coefficients of _A_ (also considered as a function of _x_ ). This
is Beukers’s framework [Beu87] for irrationality proofs. Our next lemma collects
these remarks with indications on how to read them off from [Zag09].


**Lemma** **11.1.4.** _Define_ _power_ _series_ _HA_ ( _x_ ) _,_ _HB_ ( _x_ ) _,_ _and_ _HC_ ( _x_ ) _in_ _terms_ _of_ _the_
_following_ _formulas:_


_HB_ ( _x_ ) _HC_ ( _x_ )
_HA_ ( _x_ ) = _A_ ( _q_ ) _,_
_HA_ ( _x_ ) [=] _[ B]_ [(] _[q]_ [)] _[,]_ _HA_ ( _x_ ) [=] _[ C]_ [(] _[q]_ [)] _[,]_


_where_ _x_ = _x_ ( _q_ ) _is_ _as_ _in_ _Equation_ _11.1.2,_ _so_



_HA_ ( _x_ ) = 1 + 3 _x_ + 15 _x_ [2] + 93 _x_ [3] + _. . ._ =




- _anx_ _[n]_ _,_



_HB_ ( _x_ ) = _x_ + [23] _[x]_ [2]




_[x]_ [2]

+ [145] _[x]_ [3]
4 4




_[x]_ [3]

+ [3993] _[x]_ [4]
4 16



+ _. . ._ =
16




- _bnx_ _[n]_ _,_



_HC_ ( _x_ ) = _x_ + 6 _x_ [2] + [343] _[x]_ [3]




_[x]_ [3]

+ [788] _[x]_ [4]
9 3



+ _. . ._ =
3




- _cnx_ _[n]_ _._



_Then:_


_(1)_ _The_ _functions_ _HA_ ( _x_ ) _,_ _HB_ ( _x_ ) _,_ _HC_ ( _x_ ) _are_ _multivalued_ _holonomic_ _functions_

_on_ **P** [1] ∖ _{_ 0 _,_ 1 _/_ 9 _,_ 1 _, ∞};_ _that_ _is,_ _they_ _extend_ _to_ _holomorphic_ _functions_ _on_ _the_
_universal_ _cover._
_(2)_ _We_ _have_ _an_ _∈_ **Z** _and_ [1 _,_ 2 _, . . ., n_ ] [2] _bn,_ [1 _,_ 2 _, . . ., n_ ] [2] _cn_ _∈_ **Z** _._
_(3)_ _The_ _radius_ _of_ _convergence_ _of_ _HA_ ( _x_ ) _,_ _HB_ ( _x_ ) _,_ _and_ _HC_ ( _x_ ) _is_ _R_ = 1 _/_ 9 _._ _How-_

_ever,_ _any_ _linear_ _combination_ _of_ _the_ _following_ _two_ _functions:_



_HB_ ( _x_ ) _−_ _[L]_ [(2] _[, χ][−]_ [3][)]



4 _[H][A]_ [(] _[x]_ [)]




_[, χ][−]_ [3][)]

_HA_ ( _x_ ) _,_ _HC_ ( _x_ ) _−_ _[ζ]_ [(2)]
2 4



_has_ _radius_ _of_ _convergence_ _R_ = 1 _,_ _where_



_∞_



_n_ =1



1 _[π]_ [2]
_n_ [2] [=] 6 _[.]_



_L_ (2 _, χ−_ 3) =



_∞_



_n_ =1



_χ−_ 3( _n_ )

_,_ _ζ_ (2) =
_n_ [2]



_Proof._ This result follows from [Zag09, Table 3] and [Zag09, Table 5] (using an
argument previously used by Beukers [Beu87]). To orient the reader, note that the
sequence _an_ is none other than Zagier’s sequence **C** from [Zag09]. Namely, there is
an equality



_an_ =




- _n_ - _n_

_k_

_k_ =0



�2�2 _k_

_k_




_,_



38We have Li2(1) = _ζ_ (2), and the Ces`aro regularization [�] _∞n_ =1 _[χ][−]_ [3][(] _[n]_ [)] [:=] [1] _[/]_ [3] [out] [of] [the]
average of the partial sums 1 _,_ 0 _,_ 0 _,_ 1 _,_ 0 _,_ 0 _,_ 1 _,_ 0 _,_ 0 _, . . ._ is the relevant interpretation in this context.
This calculation and heuristic are readily made rigorous after an Abel summation.


162 F. CALEGARI, V. DIMITROV, AND Y. TANG


and _an_ satisfies the recurrence

( _n_ + 1) [2] _an_ +1 _−_ _An_ ( _n_ + 1) _an_ + _Bn_ [2] _an−_ 1 = _λan_ (11.1.5)


for all _n_ ([Zag09, Equation (3)]). Moreover, _bn_ satisfies the same recurrence (11.1.5)
for all _n_ = 0. In particular, the facts above concerning _HA_ ( _x_ ) and _HB_ ( _x_ ) are
explained in §6 of [Zag09]. On the other hand, _cn_ satisfies the recurrence

( _n_ + 1) [2] _cn_ +1 _−_ _An_ ( _n_ + 1) _cn_ + _Bn_ [2] _cn−_ 1 = 1 + _λcn_ (11.1.6)


for all _n ≥_ 0. While this sequence is not explicitly in [Zag09], it is a disguised form
of Zagier’s sequence **A** . More precisely, if one defines the functions




= 1 + 2 _x_ + 10 _x_ [2] + 56 _x_ [3] + _. . ._


= _x_ + [15] _[x]_ [2] + 22 _x_ [3] + _. . ._

4


= _x_ + 4 _x_ [2] + [208] _[x]_ [3] + _. . ._

9



1
_GA_ ( _x_ ) =
1 + _x_ _[·][ H][A]_


1
_GB_ ( _x_ ) =
1 + _x_ _[·][ H][B]_


1
_GC_ ( _x_ ) =
1 + _x_ _[·][ H][C]_




- _x_

_x_ + 1


- _x_

_x_ + 1


- _x_

_x_ + 1



(11.1.7)



then the coefficients of _GA_ ( _x_ ) are exactly Zagier’s sequence **A**, that is, they satisfy
equation (11.1.5) except now for the values ( _A, B, λ_ ) = (7 _, −_ 8 _,_ 2), and the coefficients of _GC_ ( _x_ ) now satisfy the same recurrence for _n_ _>_ 0. This can be easily
proved by showing that both functions satisfy the same ODE and then checking
that the first few coefficients are in agreement. 

Using this, we deduce the following:


**Proposition** **11.1.8.** _Suppose_ _there_ _exists_ _a_ **Q** _-linear_ _relationship_ _between_ 1 _,_ _ζ_ (2) _,_
_and_ _L_ (2 _, χ−_ 3) _,_ _namely,_ _suppose_ _that_


_a_ + _b · L_ (2 _, χ−_ 3) _/_ 2 + _c · ζ_ (2) _/_ 4 = 0


_for_ _rational_ _numbers_ _a,_ _b,_ _and_ _c._ _Let_


_H_ ( _x_ ) := _aHA_ ( _x_ ) + _bHB_ ( _x_ ) + _cHC_ ( _x_ )




- - (11.1.9)
_HC_ ( _x_ ) _−_ _[ζ]_ [(2)] _._

4 _[H][A]_ [(] _[x]_ [)]



= _b_




_HB_ ( _x_ ) _−_ _[L]_ [(2] _[, χ][−]_ [3][)]



_HA_ ( _x_ )
2




+ _c_



_Then_ _H_ ( _x_ ) _∈_ **Q** _x_ _with_ _denominators_ _of_ _shape_ [1 _,_ 2 _, . . ., n_ ] [2] _,_ _and_ _H_ ( _x_ ) _satisfies_
_the_ _ODE_ - 
_c_
_x_ (1 _−_ _x_ )(1 _−_ 9 _x_ ) _y_ _[′′]_ + (1 _−_ 20 _x_ + 27 _x_ [2] ) _y_ _[′]_ + 3( _−_ 1 + 3 _x_ ) _y_ = _b_ + (11.1.10)
1 _−_ _x_


_Proof._ The rationality claims were established above. Either from equation (11.1.5
and (11.1.6) or more directly using the definitions in terms of Eichler integrals
following [Beu87], one verifies that _y_ = _H_ ( _x_ ) satisfies the given differential equation.

                       

**Remark** **11.1.11.** In [Beu79], Beukers gave alternate proofs of the irrationality
of _ζ_ (2) and _ζ_ (3) in terms of multiple integrals. For example, Ap´ery’s approximations
to _ζ_ (2) were seen to be coming directly from the integral



��


[0 _,_ 1] [2]



_t_ _[n]_ (1 _−_ _t_ ) _[n]_ _s_ _[n]_ (1 _−_ _s_ ) _[n]_

_dsdt,_ (11.1.12)
(1 _−_ _st_ ) _[n]_ [+1]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 163


when evaluated as _an_ _−_ _bnζ_ (2). We note that the approximations to _L_ (2 _, χ−_ 3)
and _ζ_ (2) considered here (and in [Zag09]) can also be viewed in the same way.
In particular, one can easily verify (either by hand using a little effort or by using [AZ90] without any effort) the identities:



9 _[n]_ _s_ _[n]_ _t_ _[n]_ (1 _−_ _s_ [3] ) _[n]_ (1 _−_ _t_ [3] ) _[n]_

_dsdt,_
(1 + _st_ + _s_ [2] _t_ [2] ) [2] _[n]_ [+1]



��


[0 _,_ 1] [2]



_L_ (2 _, χ−_ 3) _HA_ ( _x_ ) _−_ 2 _HB_ ( _x_ ) =



_∞_



_n_ =0



_x_ _[n]_



(11.1.13)
and



(1 _−_ _s_ [2] ) _[n]_ (1 _−_ _t_ [2] ) _[n]_

_dsdt._ (11.1.14)
(1 _−_ _st_ ) _[n]_ [+1]



_ζ_ (2) _GA_ ( _x_ ) _−_ 4 _GC_ ( _x_ ) =


One easily finds that



_∞_

- _x_ _[n]_ ( _−_ 1) _[n]_


_n_ =0



��


[0 _,_ 1] [2]



= 1 _,_ (11.1.15)
����



(1 _−_ _s_ [2] )(1 _−_ _t_ [2] )
���� 1 _−_ _st_



max

[0 _,_ 1] [2]



9 _st_ (1 _−_ _s_ [3] )(1 _−_ _t_ [3] )
���� (1 + _st_ + _s_ [2] _t_ [2] ) [2]



= 1 _,_ max
���� [0 _,_ 1] [2]



the maxima being obtained at _s_ = _t_ = 1 _/_ 2 in the first case and _s_ = _t_ = 0 in the
second. It follows that the integrals are all bounded by 1 which gives a transparent
proof that the functions _H_ ( _x_ ) considered in Proposition 11.1.8 overconverge beyond
the singularity at _x_ = 1 _/_ 9 to the entire unit disc.

We can also evaluate the geometric series to express the integral formula (11.1.13)
as



1 + _st_ + _s_ [2] _t_ [2]

(1 + _st_ + _s_ [2] _t_ [2] ) [2] _−_ 9 _st_ (1 _−_ _t_ [3] )(1 _−_ _s_ [3] ) _x_ _[dsdt.]_



_L_ (2 _, χ−_ 3) _HA_ ( _x_ ) _−_ 2 _HB_ ( _x_ ) =



��


[0 _,_ 1] [2]



(11.1.16)
By (11.1.15), this formula represents the function _L_ (2 _, χ−_ 3) _HA_ ( _x_ ) _−_ 2 _HB_ ( _x_ ) as
a continuous integral of a family of (rational, as it happens) functions _fs,t_ ( _x_ ) _∈_
_O_ ( **C** ∖ [1 _, ∞_ )) _holomorphic_ on **C** ∖ [1 _, ∞_ ). The property of being a holomorphic
function over a complex domain is inherited by any continuous integration over a
parameter ( _s, t_ ) _∈_ [0 _,_ 1] [2], and so the integral representation makes equally transparent the analyticity of (11.1.16) on **C** ∖ [1 _, ∞_ ). This is Zudilin’s point of view
in [Zud17]. _△_


**Remark** **11.1.17.** These integral representations, and especially (11.1.16), may
also be compared to Zudilin’s [Zud03, Riv06, Nes16]



_L_ (2 _, χ−_ 4) _U_ ( _x_ ) _−_ _V_ ( _x_ ) :=



��


[0 _,_ 1] [2]



_ds dt_
�( _s −_ _s_ [2] )( _t −_ _t_ [2] ) _·_ �1 _−_ _st −_ ( _s −_ _s_ [2] )( _t −_ _t_ [2] ) _x_ 


( _s −_ _s_ [2] ) _[n][−]_ [1] _[/]_ [2] ( _t −_ _t_ [2] ) _[n][−]_ [1] _[/]_ [2]

_dsdt_
(1 _−_ _st_ ) _[n]_ [+1]



��


[0 _,_ 1] [2]



= _−_



_∞_



_n_ =0



_x_ _[n]_



giving rational approximants to Catalan’s constant _G_ = _L_ (2 _, χ−_ 4). In this instance,
the integrand peak rate is



( _s −_ _s_ [2] )( _t −_ _t_ [2] )

max

[0 _,_ 1] [2] ���� 1 _−_ _st_



=
����




- _√_
1 + 5


2




- _−_ 5



_,_


164 F. CALEGARI, V. DIMITROV, AND Y. TANG



and indeed the singularities of the linear ODE are at 0 _,_




- 1 _±_ 2 ~~_√_~~ 5 �5, and _∞_ : precisely



the same as for Ap´ery’s approximants to _ζ_ (2). Unfortunately, due to the halfintegral exponents in this integral representation, the denominators in these rational
approximations are as big as 16 _[n]_ [1 _, . . .,_ 2 _n_ ] [2] .

A different holonomic sequence of rational approximants to _G_ was given by case **E**
in [Zag09], where the ODE singularities are _{_ 0 _,_ 1 _/_ 8; 1 _/_ 4 _, ∞}_ (the first two of which
are overconvergent), and the denominator types are [1 _, . . ., n_ ] [2] .

Since _e_ [2] _>_ 16 _·_ (1 _/_ 4) and _e_ [4] _>_  - 1+2 ~~_√_~~ 5 �5 (by a wide margin!), this definitely pre
cludes an approach to the irrationality of the Catalan constant by our method using
either of these particular families of rational approximants, unless some completely
new idea is discovered. _△_


11.2. **The** **symmetrization** **of** _H_ ( _x_ ) **.** Let _a_, _b_, and _c_ be complex numbers such
that

_a_ + _b · L_ (2 _, χ−_ 3) _/_ 2 + _c · ζ_ (2) _/_ 4 = 0 _._
Then we may define _H_ ( _x_ ) _∈_ **C** _x_ as in equation (11.1.9). If we additionally assume
that 1, _π_ [2], and _L_ (2 _, χ−_ 3) are linearly� - dependent over **Q**, then we can choose _a_, _b_,
and _c_ to be rational, although the arguments of this section will not require this
hypothesis.

We now let _G_ ( _y_ ) be the symmetrization of _H_ ( _x_ ):


**Definition** **11.2.1.** Let _G_ ( _y_ ) = Sym [+] _H_ ( _x_ ) as defined in equation (9.0.9), so



Since _e_ [2] _>_ 16 _·_ (1 _/_ 4) and _e_ [4] _>_



~~_√_~~

- 1+




_∈_ **C** _y_ _,_

    -    


_G_ ( _y_ ) = _H_ ( _x_ ) + _H_


and let _GA_ ( _x_ ) = Sym [+] _HA_ ( _x_ ), so




- _x_
_x −_ 1




_∈_ **Z** _y_ _._

    -    


_GA_ ( _y_ ) = _HA_ ( _x_ ) + _HA_




- _x_
_x −_ 1



Note that _GA_ ( _y_ ) = 2 _−_ 27 _y_ +1014 _y_ [2] _−_ 49536 _y_ [3] + _. . ._ ; the function _GA_ ( _y_ ) satisfies
an order 4 ODE



3



_i_ =0



_ci_ ( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [) = 0]



which we give explicitly later in equation (12.1.5). The span of _GA_ ( _y_ ) and its
derivatives generates, over **Q** ( _x_ ), the space spanned by _HA_ ( _x_ ) and _HA_ ( _x/_ ( _x −_ 1))
and their derivatives (which are both vector spaces of dimension 4). By Lemma 9.0.3
(2), we immediately have the following:


**Lemma** **11.2.2.** _If_ _a, b, c ∈_ **Q** _,_ _then_ _G_ ( _y_ ) _has_ _denominator_ _type_ [1 _,_ 2 _, . . .,_ 2 _n_ ] [2] _._


12. Functional Linear Independence

for some finite setLet _Ai_ ( _x_ ) _∈_ **Q** - _Sx_ .� (In our situation, they will all be Siegelbe a collection of holomorphic functions _G_ -functions.)functions onSuppose **P** [1] ∖ _S_
we wish to prove that the _Ai_ ( _x_ ) are linearly independent over **Q** ( _x_ ) or **C** ( _x_ ). One
strategy is as follows. Let _γ_ be a path in **C** ; for example, take a path starting
at _x_ = 0, avoiding other points in _S_, and then returning to 0. The functions _Ai_ ( _x_ )
can be analytically continued along _γ_, and as we return to _x_ = 0 we obtain a
sequence of functions _A_ [�] _i_ ( _x_ ) which may now have singularities at _x_ = 0. Certainly


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 165


any polynomial relationship between the _Ai_ ( _x_ ) extends to (the same) polynomial
relationship between the _A_ [�] _i_ ( _x_ ), and hence also to a polynomial relationship between
the _A_ [�] _i_ ( _x_ ) _−Ai_ ( _x_ ), which can sometimes be useful. But we can alternatively consider
any identity between the _A_ [�] _i_ ( _x_ ) _modulo_ functions which are holomorphic at 0. What
may (and often does) happen in principle is that this reduces a linear relationship
between a large number of functions to a smaller number of functions, and one can
hope to employ some form of inductive strategy to establish full linear independence.
A typical example is as follows: Suppose that the path _γ_ starts at 0 _∈_ _S_ and
is a simple loop around a single point 1 _∈_ _S_ . Then, if a proper subset of the
functions _Ai_ ( _x_ ) are actually holomorphic at _x_ = 1, the corresponding _A_ [�] _i_ ( _x_ ) vanish
modulo holomorphic functions, and we obtain a corresponding linear relationship
between the _A_ [�] _i_ ( _x_ ) with fewer terms. A basic example of this is as follows. Suppose
that


_A_ 1( _x_ ) = 1 _,_ _A_ 2( _x_ ) = log(1 _−_ _x_ ) _,_ _A_ 3( _x_ ) = Li2( _x_ ) _._


After a suitably oriented loop around zero, we have


_A_ �1( _x_ ) = 1 _,_ _A_ �2( _x_ ) = log(1 _−_ _x_ ) + 2 _πi,_ _A_ �3( _x_ ) = Li2( _x_ ) + 2 _πi_ log( _x_ ) _._


Now, modulo holomorphic functions at zero, we obtain a linear relationship between
the three functions 0, 0, and 2 _πi_ log( _x_ ). Clearly this forces the coefficient of _A_ [�] 3( _x_ )
to be zero, and reduces us to showing that _A_ 1( _x_ ) and _A_ 2( _x_ ) are linearly independent
because log(1 _−_ _x_ ) is not a rational function. We will use this strategy a number
of times below. Note that another argument in this case would be to consider the
functions _A_ [�] _i_ ( _x_ ) _−Ai_ ( _x_ ) which reduces the problem to the **C** ( _x_ )-linear independence
of 1 and log _x_ .


**Lemma** **12.0.1.** _The_ _seven_ _functions_ _Bi_ ( _y_ ) _for_ _i_ = 1 _, . . .,_ 7 _defined_ _in_ _Section_ _10_
_in_ _equations_ _(10.1.2),_ _(10.1.3),_ _and_ _(10.2.1)_ _respectively_ _are_ _linearly_ _independent_
_over_ **C** ( _y_ ) _._


linear _Proof._ dependencyWe first of allovernote **C** ( _y_ that) upgradesthe _Bi_ (to _y_ )oneare overall elements **Q** ( _y_ ), andof so **Q** �it _y_ �suffices. Thereforeto proveany
the result over **Q** ( _y_ ).

We begin by proving the linear independence of the _Bi_ ( _y_ ) for _i_ = 1 _, . . .,_ 5. By
Lemma 9.0.3, it suffices to prove the linear independence of the 5-functions 1,
log(1 _−_ _x_ ), log [2] (1 _−_ _x_ ), Li2( _x_ ), and and _J_ ( _x_ ) of equation (10.1.5) over **Q** ( _x_ ). Certainly 1, log(1 _−_ _x_ ), and log [2] (1 _−_ _x_ ) are independent since log(1 _−_ _x_ ) is transcendental over **Q** ( _x_ ). These three functions are also defined on **P** [1] ∖ _{_ 1 _, ∞}_ which
distinguishes then from Li2( _x_ ) - take a path _γ_ from 0 which winds around _x_ = 1,
then winds around _x_ = 0, then winds (in the opposite way) around _x_ = 1, and
returns to zero (as in Figure 12.0.7). The first three functions will be invariant,
but Li2( _x_ ) has non-trivial monodromy on this path. So Li2( _x_ ) is independent
of these previous functions. Now suppose that _J_ ( _x_ ) was a **Q** ( _x_ )-linear combination of 1 _,_ log(1 _−_ _x_ ) _,_ log [2] (1 _−_ _x_ ) _,_ Li2( _x_ ). If the coefficient of Li2( _x_ ) was nontrivial, then, after scaling, we may assume that it is 1. But now by differentiation, and using the ODE 10.1.6 for _J_ ( _x_ ), we obtain a new relation over **Q** ( _x_ )
with 1 _,_ log(1 _−_ _x_ ) _,_ log [2] (1 _−_ _x_ ), and _J_ ( _x_ ) only (with a non-trivial coefficient of _J_ ( _x_ )
because of the ODE). But _J_ ( _x_ ) also has non-trivial monodromy over the path _γ_, so
we conclude as for Li2( _x_ ) above. Now let us return to the **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_ domain


166 F. CALEGARI, V. DIMITROV, AND Y. TANG


and consider the functions _B_ 6( _y_ ) and _B_ 7( _y_ ). Recall that:




- _B_ 4( _y_ )
_dy._
_y_



_B_ 6( _y_ ) =




- _B_ 3( _y_ )
_dy,_ _B_ 7( _y_ ) =
_y_



Using the derivation formula




_F_ ( _y_ ) _dy_




_F_ ( _y_ ) _dy_ + _A_ ( _y_ ) _F_ ( _y_ ) _,_ (12.0.2)




= _A_ _[′]_ ( _y_ )



_d_

_dy_




_A_ ( _y_ )



we can firstly assume that the coefficients of our linear relation in **Q** ( _y_ ) are polynomials, and then by differentiation reduce to an equality of the form




- _B_ 4( _y_ )
_dy_ =
_y_



5



_i_ =1



_a_ 0




- _B_ 3( _y_ )
_dy_ + _a_ 1
_y_



_bi_ ( _y_ ) _Bi_ ( _y_ ) _,_ (12.0.3)



where now _a_ 0 and _a_ 1 are constants which are not both zero and _bi_ ( _y_ ) _∈_ **Q** ( _y_ ). We
note the

_y_ (4 _−_ _y_ ) _[d]_ [(2] _[ −]_ _[y]_ [)] _[B]_ [2][(] _[y]_ [) +] _[ y]_ [2] _[,]_

_dy_ _[B]_ [2][(] _[y]_ [) =]



_y_ (4 _−_ _y_ ) _[d]_ _[−]_ _[B]_ [2][(] _[y]_ [) + 2] _[y,]_

_dy_ _[B]_ [3][(] _[y]_ [) =]

_y_ (4 _−_ _y_ ) _[d]_ [(2] _[ −]_ _[y]_ [)] _[B]_ [4][(] _[y]_ [) + (4] _[ −]_ _[y]_ [)] _[B]_ [2][(] _[y]_ [)] _[ −]_ [2] _[y]_ [(4] _[ −]_ _[y]_ [)] _[,]_

_dy_ _[B]_ [4][(] _[y]_ [) =]

2 _y_ (4 _−_ _y_ ) _[d]_ [(4] _[ −]_ _[y]_ [)] _[B]_ [5][(] _[y]_ [)] _[ −]_ [2] _[B]_ [2][(] _[y]_ [) + 4] _[y]_ [)] _[,]_
_dy_ _[B]_ [5][(] _[y]_ [) =]


But now let us differentiate (12.0.3) to get



(12.0.4)



_B_ 3( _y_ )

+ _a_ 1
_y_



_B_ 3( _y_ )



_B_ 4( _y_ )

=
_y_



_bi_ ( _y_ ) _Bi_ _[′]_



_i_ _[′]_ [(] _[y]_ [) +] _[ b]_ _i_ _[′]_



5



_i_ =1



_i_ [(] _[y]_ [)] _[B][i]_ [(] _[y]_ [)] _[.]_ (12.0.5)



_a_ 0



We see from equation (12.0.4) and equating the coefficients of _B_ 4( _y_ ) and _B_ 3( _y_ )
respectively (and using the linear independence of _Bi_ ( _y_ ) for _i_ = 1 _, . . .,_ 5 that



_a_ 0



3 [(] _[y]_ [)] _[,]_



0

_y_ [=] _[b][′]_ 3



(12.0.6)



_a_ 1




_[′]_ 4 [(] _[y]_ [) +] [(2] _[ −]_ _[y]_ [)]

_y_ (4 _−_ _y_ ) _[b]_ [4][(] _[y]_ [)] _[.]_



1

_y_ [=] _[b][′]_ 4



From the former equation we get (up to constant)


_b_ 3( _y_ ) = _a_ 0 log( _y_ ) _,_


which, since _b_ 3( _y_ ) _∈_ **Q** ( _y_ ), can only happen if _a_ 0 = 0. We may also write the latter
equation as



_a_ 1




~~�~~ _y_ (4 _−_ _y_ )



(4 _−_ _y_ )

= _[d]_
_y_ _dy_







_dy_




_b_ 3( _y_ )




- _y_ (4 _−_ _y_ )



But the integral of the left-hand side is not algebraic (if _a_ 1 = 0) but the integral
of the right-hand side is, so once more this can only happen when _a_ 1 = 0, and the
linear independence is established. 

THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 167

|Col1|δ β|
|---|---|
|0|1<br>_α_|



Figure 12.0.7. The path _γ_ = _α_ _[−]_ [1] _β_ _[−]_ [1] _δβα_


12.1. **Linear** **Independence** **of** **pure** **functions** **and** **Zagier** **functions.** Recall
from Definition 11.2.1 that



_G_ ( _x_ ) = _H_ ( _x_ ) + _H_




- _x_
_x −_ 1




_._



We also let




_∈_ **Z** _x_ _,_

    -    


_GA_ ( _x_ ) = _HA_ ( _x_ ) + _HA_




- _x_
_x −_ 1



which is a homogenous solution to a degree 4 ODE (given explicitly in equation (12.1.5) below). Our final functional linear independence result is as follows:


**Lemma** **12.1.1** (14 functions) **.** _The_ _seven_ _functions_




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y_
_dy,_
_y_ [2]




_G_ ( _y_ ) _dy,_




- _G_ ( _y_ ) _−_ _G_ (0)
_dy,_
_y_



_G_ ( _y_ ) _, G_ _[′]_ ( _y_ ) _, G_ _[′′]_ ( _y_ ) _, G_ _[′′′]_ ( _y_ ) _,_


_together_ _with_ _the_ _seven_ _functions_ _Bi_ ( _y_ ) _for_ _i_ = 1 _, . . .,_ 7 _,_ _are_ _linearly_ _independent_
_over_ **C** ( _y_ ) _._


**Remark** **12.1.2.** It is easy enough to discover Lemma 12.1.1 experimentally. A
collection of power series _Ai_ ( _x_ ) which satisfy a linear relation over **C** ( _y_ ) also satisfy
a linear relation with coefficients in **C** [ _y_ ], and thus with coefficients which are
polynomials of degree _≤_ _D_ for some _D_ _∈_ **N** _>_ 0. But the question as to whether
there exists such a relation for any given _D_ is equivalent to the vanishing of the
determinant of an explicitly computable matrix. Once one establishes that there
are no such linear relations for _D_ of moderate size (say _D_ = 20), one is sufficiently
convinced the result is true and then one writes down a proof. We admit that this
is how we arrived at both Lemma 12.1.1 and Lemma 14.3.1, even though there is
most likely a higher level proof which better explains the precise numerology. See
also Remark 12.1.12. _△_


_Proof._ Since the _Bi_ ( _y_ ) are linearly independent by Lemma 12.0.1, any dependence
must include at least one of the terms above with a non-zero coefficient. Let _γ_
denote a path which first traverses 4, then _−_ 1 _/_ 72, then 4 in the opposite direction,
and then back to 0. The function _G_ ( _y_ ) is replaced by _G_ ( _y_ ), which is a solution

[�]
to the same non-homogenous differential equation at _G_ ( _y_ ). On the other hand,


168 F. CALEGARI, V. DIMITROV, AND Y. TANG


the functions _B_ [�] _n_ ( _y_ ) = _Bn_ ( _y_ ) remain invariant Since _G_ ( _y_ ) = _G_ [�] ( _y_ ), we obtain an
equivalent relation between the functions




- _G_ �( _y_ ) _dy,_ - _G_ �( _y_ ) _−y_ _G_ (0) _dy,_

_G_ �( _y_ ) _,_ _G_ - _[′]_ ( _y_ ) _,_ _G_ - _[′′]_ ( _y_ ) _,_ _G_ - _[′′′]_ ( _y_ )




- _G_ �( _y_ ) _−_ _G_ (0) _−_ _G_ _[′]_ (0) _y_ _dy,_
_y_ [2]



and the _Bi_ ( _y_ ) with the same coefficients. Hence, with ∆= _G_ [�] ( _y_ ) _−_ _G_ ( _y_ ), we obtain
a non-zero **C** ( _y_ )-linear relationship between the seven functions




∆( _y_ ) _dy,_




- ∆( _y_ )
_dy,_
_y_




- ∆( _y_ )
_dy,_ ∆( _y_ ) _,_ ∆ _[′]_ ( _y_ ) _,_ ∆ _[′′]_ ( _y_ ) _,_ ∆ _[′′′]_ ( _y_ )
_y_ [2]



But ∆( _y_ ) is now a homogenous solution to the corresponding degree 4 ODE which
is irreducible, and so by replacing ∆( _y_ ) by its translates under elements of the
monodromy group _π_ 1( **P** [1] ∖ _{_ 0 _, −_ 1 _/_ 72 _,_ 4 _, ∞}_ ), we deduce that the corresponding
linear relation must hold for any such ∆( _y_ ), including in particular the holomorphic
solution ∆( _y_ ) = _GA_ ( _y_ ).

Assume such a linear relation exists. After scaling, we may assume that the
coefficients lie in **C** ( _y_ ) Using (12.0.2) again:




_F_ ( _y_ ) _dy_




- = _A_ _[′]_ ( _y_ ) _F_ ( _y_ ) _dy_ + _A_ ( _y_ ) _F_ ( _y_ ) _,_ (12.1.3)



_d_

_dy_




_A_ ( _y_ )



after repeated differentiation we may assume that the coefficients of the three integral terms are all constants, and that at least one is non-zero. Hence there exists
a relation



3



_i_ =0




- _GA_ ( _y_ ) - _GA_ ( _y_ )
_dy_ + _a−_ 2 _dy_ =
_y_ _y_ [2]



_bi_ ( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [)] _[.]_ [(12.1.4)]



_a_ 0




_GA_ ( _y_ ) _dy_ + _a−_ 1



Note that we cannot insist that the _bi_ ( _y_ ) _∈_ **C** [ _y_ ], for two reasons. First is that the
derivative terms from the integrals involve _GA_ ( _y_ ) divided by powers of _y_ . But also
when differentiating _G_ [(3)] _A_ [(] _[y]_ [)] [we] [obtain] _[G]_ [(4)] _A_ [(] _[y]_ [),] [and] [to] [write] [this] [in] [terms] [of] [lower]

order derivatives in _GA_ [(] _[i]_ [)][(] _[y]_ [) we need to divide by the leading term in the differential]

equation. In fact, _GA_ ( _x_ ) satisfies the ODE



4

     

_i_ =0


where _ci_ ( _y_ ) are defined as follows:



_ci_ ( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [) = 0] _[,]_



_c_ 0( _y_ ) = _−_ 18(3 + 126 _y −_ 712 _y_ [2] + 360 _y_ [3] ) _,_

_c_ 1( _y_ ) = 2( _−_ 2 _−_ 2761 _y_ + 141632 _y_ [2] _−_ 280328 _y_ [3] + 176412 _y_ [4] _−_ 95616 _y_ [5] + 20736 _y_ [6] ) _,_

_c_ 2( _y_ ) = 2 _y_ ( _−_ 34 _−_ 6353 _y_ + 690355 _y_ [2] _−_ 1065613 _y_ [3] + 867876 _y_ [4] _−_ 438336 _y_ [5] + 72576 _y_ [6] ) _,_

_c_ 3( _y_ ) = 2( _−_ 4 + _y_ ) _y_ [2] (10 + 204 _y −_ 118195 _y_ [2] + 146946 _y_ [3] _−_ 142848 _y_ [4] + 41472 _y_ [5] ) _,_

_c_ 4( _y_ ) = ( _−_ 4 + _y_ ) [2] _y_ [3] (1 + 72 _y_ )( _−_ 1 + 118 _y −_ 122 _y_ [2] + 144 _y_ [3] ) _._

(12.1.5)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 169


Thus we can assume that _bi_ ( _y_ ) _∈_ **C** [ _y, c_ 4( _y_ ) _[−]_ [1] ]. Differentiating equation (12.1.4)
one more time gives an identity



_GA_ ( _y_ )

=
_y_ [2]



_GA_ ( _y_ )



3



_i_ =0



_b_ _[′]_




_[′]_ _i_ [(] _[y]_ [)] _[G]_ [(] _A_ _[i]_ [)]



_A_ ( _y_ ) _._ (12.1.6)




[(] _A_ _[i]_ [)][(] _[y]_ [) +] _[ b][i]_ [(] _[y]_ [)] _[G]_ _A_ [(] _[i]_ [+1)]



_a_ 0 _GA_ ( _y_ ) + _a−_ 1



_GA_ ( _y_ )

+ _a−_ 2
_y_



_GA_ ( _y_ )



We rewrite (12.1.6) as




[(] _[y]_ [)]

+ _c_ _[G][A]_ [(] _[y]_ [)]
_y_ _y_ [2]



_aGA_ ( _y_ ) + _b_ _[G][A]_ [(] _[y]_ [)]



_y_ [2]



_A_ [(] _[y]_ [) +]



=


=



3



_i_ =0


3



_i_ =0



_b_ _[′]_




_[′]_ _i_ [(] _[y]_ [)] _[G]_ [(] _A_ _[i]_ [)]




_[′]_ _i_ [(] _[y]_ [)] _[G]_ [(] _A_ _[i]_ [)]



_bi−_ 1( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [) +] _[ b]_ [3][(] _[y]_ [)] _[G]_ [(4)][(] _[y]_ [)] _[,]_



_bi−_ 1( _y_ ) _G_ [(] _[i]_ [)]



(12.1.7)


(12.1.8)



3



_i_ =0



_ci_ ( _y_ )
_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [)] _[G]_ [(] _[i]_ [)][(] _[y]_ [)] _[,]_



_b_ _[′]_



_A_ [(] _[y]_ [) +]



3



_i_ =1


3



_i_ =1



_bi−_ 1( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [)] _[ −]_



_bi−_ 1( _y_ ) _G_ [(] _[i]_ [)]



and thus we deduce the simultaneous equations

_b_ _[′]_ 3 [(] _[y]_ [) +] _[ b]_ [2][(] _[y]_ [)] _[ −]_ _[c]_ [3][(] _[y]_ [)] [0] _[,]_

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]

_b_ _[′]_ 2 [(] _[y]_ [) +] _[ b]_ [1][(] _[y]_ [)] _[ −]_ _[c]_ [2][(] _[y]_ [)] [0] _[,]_

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]

_b_ _[′]_ 1 [(] _[y]_ [) +] _[ b]_ [0][(] _[y]_ [)] _[ −]_ _[c]_ [1][(] _[y]_ [)] [0] _[,]_

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]




_[′]_ 0 [(] _[y]_ [)] _[ −]_ _[c]_ [0][(] _[y]_ [)] _[a]_ [0][ +] _[a][−]_ [1]

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =] _y_



_b_ _[′]_




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]



_y_ [2] _[,]_



Recall that _b_ 3( _y_ ) _∈_ **C** [ _y, c_ 4( _y_ ) _[−]_ [1] ]. Moreover, given _b_ 3( _y_ ), one can inductively solve
for _bi_ for _i ∈{_ 2 _,_ 1 _,_ 0 _}_ from the equation



_bi_ ( _y_ ) = _[c][i]_ [+1][(] _[y]_ [)]



_i_ +1 [(] _[y]_ [)] _[.]_




_[i]_ [+1]

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [)] _[ −]_ _[b]_ _i_ _[′]_



Our strategy is as follows. Since _b_ 3( _y_ ) _∈_ **C** ( _y_ ), we can consider the power series
expansion of _b_ 3( _y_ ) around _∞_ and around any point _α_ _∈_ **C** . Then, by considering
the final equation, we obtain an explicit bound on the order of any pole of _b_ 3( _y_ )
at _α_ (note that _b_ 3( _y_ ) will be holomorphic unless _α_ = _∞_ or is a root of _c_ 4( _y_ )). But
that confines _b_ 3( _y_ ) to be a rational function such that divisor ( _b_ 3( _y_ )) + _D_ _≥_ 0 for
an explicit divisor _D_ supported at the roots of _c_ 4( _y_ ). This is a finite dimensional
(explicitly computable) vector space, and then we can solve for all possible _b_ 3( _y_ )
using linear algebra. Another way to view this is to think of this system as a (nonhomogenous) ODE in _b_ 3( _y_ ), and we are computing the (possible) local expansions
around any point using the Frobenius method. Explicitly, with _α_ = _∞_, and



_b_ 3( _y_ ) =



_∞_



_i_ = _N_



_ri_ ( _y −_ _α_ ) _[i]_ _,_



(with _N_ = _Nα_ and _ri−_ = _ri,α_, and suppressing the subscript below) then:


(1) If _α_ = 0, the last equality becomes:



_a_ 0 + _[a][−]_ [1]




_[−]_ [2]

_[−]_ [1]
_y_ [2] [=] 4




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]



4 [(3] _[ −]_ _[N]_ [)][2][(5] _[ −]_ [2] _[N]_ [)][2] _[r][N]_ _[y][N]_ _[−]_ [4][ +] _[ . . .]_


170 F. CALEGARI, V. DIMITROV, AND Y. TANG


(2) If _α_ = 4, the last equality becomes:



_a_ 0 + _[a][−]_ [1]




_[−]_ [2]

_[−]_ [1]
_y_ [2] [=] 4




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]



4 [(3] _[ −]_ _[N]_ [)(2] _[ −]_ _[N]_ [)(5] _[ −]_ [2] _[N]_ [)(3] _[ −]_ [2] _[N]_ [)] _[r][N]_ [(] _[y][ −]_ [4)] _[N]_ _[−]_ [4][ +] _[ . . .]_



(3) If _α_ = _−_ 1 _/_ 72, the last equality becomes:




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]



_a_ 0 + _[a][−]_ [1]




_[−]_ [2]

_y_ [2] [= (3] _[ −]_ _[N]_ [)][2][(2] _[ −]_ _[N]_ [)(1] _[ −]_ _[N]_ [)] _[r][N]_ [(] _[y]_ [ + 1] _[/]_ [72)] _[N]_ _[−]_ [4][ +] _[ . . .]_



(4) If _α_ is a root _β_ of 144 _y_ [3] _−_ 122 _y_ [2] + 118 _y −_ 1 = 0, then



_a_ 0 + _[a][−]_ [1]




_[−]_ [2]

_y_ [2] [= (3] _[ −]_ _[N]_ [)(2] _[ −]_ _[N]_ [)(1] _[ −]_ _[N]_ [)(1 +] _[ N]_ [)] _[r][N]_ [(] _[y][ −]_ _[β]_ [)] _[N]_ _[−]_ [4][ +] _[ . . .]_




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]



(5) At _α →∞_, with


we have



_b_ 3( _y_ ) = _y_ _[N]_



_∞_



_i_ = _N_



_riy_ _[−][i]_ _,_




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]



4 [(3] _[ −]_ _[N]_ [)][2][(5] _[ −]_ [2] _[N]_ [)][2] _[r][N]_ _[y][N]_ _[−]_ [4][ +] _[ . . .]_



_a_ 0 + _[a][−]_ [1]




_[−]_ [2]

_[−]_ [1]
_y_ [2] [=] 4



From this we deduce that:


From this, it follows that



_N_ 0 _≥_ 2

_N_ 4 _≥_ 2

_N−_ 1 _/_ 72 _≥_ 1

_Nβ_ _≥−_ 1

_N∞_ _≤_ 4 _._



(12.1.9)



_y_ [2] ( _y −_ 4) [2] ( _y_ + 1 _/_ 72)
_b_ 3( _y_ ) = (12.1.10)
(144 _y_ [3] _−_ 122 _y_ [2] + 118 _y −_ 1) _[Q]_ [(] _[y]_ [)] _[,]_


where _Q_ ( _y_ ) is a polynomial of degree at most 2. However, if we write


_Q_ ( _y_ ) = _q_ 0 + _q_ 1 _y_ + _q_ 2 _y_ [2] _,_


then we find that



_a_ 0 + _[a][−]_ [1]




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]




_[−]_ [2] 52542464 _y_ [12] _q_ 2 + _. . ._

_y_ [2] [=] 36 _y_ [2] ( _−_ 1 + 118 _y −_ 122 _y_ [2] + 144 _y_ [3] ) [4] (12.1.11)



where the numerator on the right-hand side is a degree 12 polynomial with coefficients linear in **Z** _q_ 0 _⊕_ **Z** _q_ 1 _⊕_ **Z** _q_ 2. But now by linear algebra one can directly check
that there are no choices of the parameters _qi_ to even make the numerator vanish
to order (at least) one at a non-zero root of the denominator. Hence no such _b_ 3( _y_ )
exists, and we are done. 

**Remark** **12.1.12.** Suppose instead we had tried to prove the (false!) linear independence of the seven functions _Bi_ ( _y_ ) together with




- - _G_ ( _y_ ) _−_ _G_ (0) - _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y_
_G_ ( _y_ ) _dy,_ _dy,_ _dy,_

_y_ _y_ [2]

- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y −_ _G′′_ (0) _y_ 2




- _G_ ( _y_ ) _−_ _G_ (0)
_dy,_
_y_




_G_ ( _y_ ) _dy,_



_, dy, G_ ( _y_ ) _, G_ _[′]_ ( _y_ ) _, G_ _[′′]_ ( _y_ ) _, G_ _[′′′]_ ( _y_ ) _,_
_y_ [3]


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 171


that is, adding another integral. Then the argument would have proceeded exactly
as above except now we could only deduce that _N_ 0 _≥_ 1 rather than _N_ 0 _≥_ 2. Then,
writing

_Q_ ( _y_ ) = _[q][−]_ [1] + _q_ 0 + _q_ 1 _y_ + _q_ 2 _y_ [2] _,_

_y_


just as in equation (12.1.11), we would have found that




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]




_[−]_ [3] 52542464 _y_ [13] _q_ 2 + _. . ._

_y_ [3] [=] 36 _y_ [3] ( _−_ 1 + 118 _y −_ 122 _y_ [2] + 144 _y_ [3] ) [4]



_a_ 0 + _[a][−]_ [1]




_[a][−]_ [2] _[a][−]_ [3]

_y_ [2] [+] _y_ [3]



There is now a unique choice of the parameters _qi_ up to scalar which allows us to
remove a single factor of the numerator, namely (up to scalar)

_Q_ ( _y_ ) = [1]

_y_ _[−]_ [278] _[ −]_ [844] _[y][ −]_ [4644] _[y]_ [2] _[.]_


With this choice of _b_ 3( _y_ ) as coming from equation (12.1.10), the powers of (144 _y_ [3] _−_
122 _y_ [2] + 118 _y −_ 1) disappear completely, and we arrive at the equality



_a_ 0 + _[a][−]_ [1]




_[−]_ [1]

+ _[a][−]_ [2]
_y_ _y_ [2]




_[−]_ [2]

_[a][−]_ [3]
_y_ [2] [+] _y_ [3]




_[−]_ [3]

[676]
_y_ [3] [=] 9 _y_ [2]




[676] [2]

9 _y_ [2] [+] _y_ [3] _[.]_



This, of course, does now have solutions. This reflects that there _is_ a linear dependence between these functions. In fact, there is already a **C** ( _y_ )-linear dependence
between the functions

    - _GA_ ( _y_ )    - _GA_ ( _y_ )
_dy,_ _dy,_ _GA_ ( _y_ ) _,_ _G_ _[′]_ _A_ [(] _[y]_ [)] _[,]_ _[G][′′]_ _A_ [(] _[y]_ [)] _[,]_ _[G][′′′]_ _A_ [(] _[y]_ [)] _[,]_ [and] [1] _[.]_
_y_ [2] _y_ [3]


Note as another consistency check with the solution _a−_ 2 = 676 _/_ 9 and _a−_ 3 = 2, we
have (in analogy with equation 12.1.6) that




- _GA_ ( _y_ )
_dy,_ _GA_ ( _y_ ) _,_ _G_ _[′]_
_y_ [3]




_[′′]_ _A_ [(] _[y]_ [)] _[,]_ _[G][′′′]_ _A_




_[′]_ _A_ [(] _[y]_ [)] _[,]_ _[G][′′]_



_A_ [(] _[y]_ [)] _[,]_ [and] [1] _[.]_



_GA_ ( _y_ )

+ _a−_ 3
_y_ [2]



_A_ ( _y_ )

= [676]
_y_ [3] 9



_GA_ ( _y_ )
9 _y_ [2]



_y_ [3]



_A_ ( _y_ )

+ 2 _[G][A]_ [(] _[y]_ [)]
_y_ [2] _y_ [3]



_a_ 0 _GA_ ( _y_ ) + _a−_ 1



_GA_ ( _y_ )

+ _a−_ 2
_y_



_GA_ ( _y_ )



= [4]




[866] + _. . ._

9 _y_ [2] _[−]_ [68728] 3




[4] [866]

_y_ [3] [+] 9 _y_ [2]



with no 1 _/y_ term, consistent with it being a derivative of a meromorphic function
at _y_ = 0. _△_


13. Proof of the linear independence of 1 _, ζ_ (2), and _L_ (2 _, χ−_ 3)


In this section, we complete the proof of Theorem A using the results of Appendix A. The argument is by a contradiction, by proving that a certain _G_ -function
cannot exist. Suppose for the contradiction that there exists a **Q** -linear relation
among the periods 1 _, ζ_ (2) _, L_ (2 _, χ−_ 3), which we could write as


_a_ + _b · L_ (2 _, χ−_ 3) _/_ 2 + _c · ζ_ (2) _/_ 4 = 0 (13.0.1)


with some rational integers _a, b, c_ _∈_ **Z**, not all zero. Proposition 11.1.8 then constructs a certain _G_ -function _H_ ( _x_ ) _∈_ **Q** _x_ with denominator type [1 _, . . ., n_ ] [2] and
continuing holonomically on **P** [1] ∖ _{_ 0 _,_ 1 _/_ �9 _,_ - 1 _, ∞}_ .

Now § 11.2 converts the _G_ -function _H_ ( _x_ ) to a _G_ -function _G_ ( _y_ ) := Sym [+] _H_ ( _x_ ) _∈_
**Q** _y_ in the symmetrization coordinate

 -  
_y_ := _x_ + _x/_ ( _x −_ 1) = _x_ [2] _/_ ( _x −_ 1) _._


172 F. CALEGARI, V. DIMITROV, AND Y. TANG


Lemma 11.2.2 shows that the denominator type of _G_ ( _y_ ) _∈_ **Q** _y_ is [1 _, . . .,_ 2 _n_ ] [2] .
On the other hand, _G_ ( _y_ ) is holonomic on _y_ _∈_ **P** [1] ∖ _{_ 0 _,_ 4 _, ∞, −_ 1 _/_ �72� _}_, holomorphic
on _y_ _∈_ **C** ∖ [4 _, ∞_ ), and with **Z** _/_ 2 local monodromy around _y_ = 4.

We apply Theorem 6.0.2 with the 14 _×_ 2 denominators type array



�t
(13.0.2)



**b** :=




- 0 2 2 2 2 2 2 2 2 2 2 2 2 2
0 0 0 2 2 2 2 2 2 2 2 2 2 2



and the integrations vector


**e** := (0 _,_ 0 _,_ 1; 0 _,_ 0 _,_ 0 _,_ 0 _,_ 0 _,_ 0; 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1) _,_


taking over in (6.0.9) after replacing the letter _x_ there by the symmetrization letter


_y_ := _x_ + _x/_ ( _x −_ 1) = _x_ [2] _/_ ( _x −_ 1);


and taking the following ordered list of functions _{fi}_ [14] _i_ =1 [, see (][10.1.2][), (][10.1.4][), and]

(10.2.1):


_B_ 1( _y_ ) _,_ _B_ 2( _y_ ) _,_ _B_ 3( _y_ ); _B_ 4( _y_ ) _,_ _B_ 5( _y_ ) _,_ _G_ ( _y_ ) _,_ _G_ _[′]_ ( _y_ ) _,_ _G_ _[′′]_ ( _y_ ) _,_ _G_ _[′′′]_ ( _y_ ) _,_




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y_
_dy._
_y_ [2]




- _G_ ( _y_ ) _−_ _G_ (0)
_dy,_
_y_



_B_ 6( _y_ ) _,_ _B_ 7( _y_ ) _,_




_G_ ( _y_ ) _dy,_



The **Q** ( _y_ )-linear independence of these 14 functions was proved in Lemma 12.1.1.
The denominator types were computed in Lemma 10.2.2. For the integrals, we
note that the shift in indexing caused by dividing by powers of _y_ means that
these functions are not literally of denominator type _n_ [1 _,_ 2 _, . . .,_ 2 _n_ ] [2] but rather
of type _n_ [1 _,_ 2 _, . . .,_ 2 _n_ + 3] [2] ; this is not an issue by Remark 6.0.12.

Let us denote by _HY_ 0(2) the 14-dimensional **Q** ( _y_ )-linear span of these functions.
For the analytic maps _**φ**_ figuring in the various holonomy bounds we have developed,
we take restrictions _φ_ ( _rz_ ) of the holomorphic mapping _φ ∈O_ ( **D** ) of Lemma A.4.4.
From Corollary 9.0.19 used with Σ [0] _Y_ 0(2) [:=] _[{−]_ [1] _[/]_ [72] _[}]_ [,] [Σ][1] _Y_ 0(2) [:=] _[∅]_ [,] _[φ][Y]_ 0 [(2)] [:=] _[φ]_ [,]

and _UY_ 0(2) a sufficiently small open neighborhood of the line segment [ _−_ 1 _/_ 72 _,_ 0],
we have the analyticity _φ_ _[∗]_ _HY_ 0(2) _⊂M_ ( **D** ).



Figure 13.0.3. The _ξ_ _∈_ [1 _._ 325 _,_ 3] fragment of the graph of (6 _ξ_ +
_Iξ_ [14][(] _[ξ]_ [))] _[/]_ [98,] [displaying] [the] [interval] _[ξ]_ _[∈]_ [[2] _[,]_ [ 13] _[/]_ [6]] [as] [the] [identical]

minimizer.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 173


For the denominator rates, we calculate



_τ_ _[♭]_ ( **b** ) = [1] _[ ·]_ [ 0 + (3 + 5)] _[ ·]_ [ 2 + (7 + 9 + 11 + 13 +] _[ . . .]_ [ + 27)] _[ ·]_ [ 4]



(13.0.4)
49




_[ . . .]_ [ + 27)] _[ ·]_ [ 4]

= [191]
14 [2] 49



and, from Figure 13.0.3 which reveals _ξ_ _∈_ [2 _,_ 13 _/_ 6] to be the identical minimizer,



_m_



_i_ =1



_ei_ +







2
_τ_ _[♯]_ ( **e** ) = min
_m_ [2] _ξ∈_ [0 _,m_ ]





_ξ_




max
1 _≤i≤m_ _[e][i]_




_I_ _[m]_



_ξ_ [(] _[ξ]_ [)]







= [12 +] _[ I]_ 2 [14]




_[ I]_ 2 [(2)]

= [27]
98 80



80 _[.]_



(13.0.5)



= min
_ξ∈_ [0 _,_ 14]




- 6 _ξ_ + _Iξ_ [14][(] _[ξ]_ [)]
98



We obtain

_τ_ ( **b** ; **e** ) = _τ_ _[♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** ) = [191] [27] [16603] (13.0.6)

49 [+] 80 [=] 3920 [= 4] _[.]_ [235459] _[ . . .,]_

arriving at the number [191] 49 [+] [27] 80 [=] [16603] 3920 [in] [(][A.5.1][).]

We can now connect to our holonomy bounds to prove Theorem A. By Proposition 11.1.8 and Lemma 12.1.1, we have a set of _m_ = 14 (holonomic) functions linearly independent over **Q** ( _y_ ) that are in **Q** _y_ with the denominator types (13.0.2),
contingent upon the **Q** -linear dependency �(13.0.1� ). Hence it suffices to prove that
(any one of) our holonomy bounds yields _m <_ 14: this will refute (13.0.1).

For example:


_Proof_ _via_ _Theorem_ _7.0.1._ Applying Theorem 7.0.1, we obtain the upper bound _m ≤_
13 _._ 9938 _. . ._, as computed in (A.5.1). 

_Proof_ _via_ _Theorem_ _6.0.2._ Apply Theorem 6.0.2 with _l_ = 1 _, r_ 0 = _e_ _[−]_ [1] _[/]_ [2] _, γ_ 1 = 14 _·_
0 _._ 209 = 2 _._ 926; we pick this particular parameter based on the numerics in Example 7.6.8. In this case, we have


           - 1

2 _t · g_ _**φ,γ**_ _[∗]_ [(] _[t]_ [)] _[ dt]_ [ = 11] _[.]_ [316] _[, . . .]_
0


and thus the holonomy bound reads



= 13 _._ 730 _. . . <_ 14 _._

- 27 [191] 80 [+] 49

        


_m ≤_



log



11 _._ 316 _. . ._ + [1] [1]
14 _[·]_ [ 2] _[.]_ [926][2] _[ ·]_ 2

- 256 _·_ [5448339453535586608000000000] _−_
8658833407565631122430056127



_Proof_ _via_ _Theorem_ _7.1.6._ With the choice of parameters as in Example 7.4.6 with _r_ 0 =
_e_ _[−]_ [1] _[/]_ [2] and _r_ 1 = 1, we obtain the bound (see equation 7.4.7)


_m ≤_ 13 _._ 7206 _. . . <_ 14 _._           

Of course we may also apply other holonomicity bounds in § 7. See Example 7.4.6
with four parameters _ri_ rather than two, and Examples 7.5.9 and 7.6.8.


**Remark** **13.0.7.** Had we stayed in the cruder framework **e** = **0** of Theorem 2.5.1
without added integrals, we would have had to augment **b** to the array



0 2 2 2 2 2 2 2 2 2 2 2 2 2
0 0 0 2 2 2 2 2 2 2 2 2 2 2
0 0 1 0 0 0 0 0 0 1 1 1 1 1



t






**b** _[′]_ :=










_._


174 F. CALEGARI, V. DIMITROV, AND Y. TANG


Note that although this **b** _[′]_ is not of the particular form in Theorem 6.0.2, we could
apply the more general denominator formula (8.0.2) in Theorem 8.0.1. However, for
the sake of simplicity, we give a good enough estimate of _τ_ _[♭♭]_ ( **b** _[′]_ ) which is sufficient
to illustrate the necessity of working with nonzero **e** . On one hand, the upper
bound argument in Remark 8.0.6 applies to those **b** _[′]_ such that every column in **b** _[′]_

has two values including one of which is 0. Therefore we have _τ_ _[♭♭]_ ( **b** _[′]_ ) _≤_ (2 + 2 +
1) _−_ 141 [2] [(1][2] _[ ·]_ [ 2 + 3][2] _[ ·]_ [ 2 + 8][2] _[ ·]_ [ 1) =] [32] 7 [= 4] _[.]_ [571] _[ . . .]_ [.]
On the other hand, by the definition of (8.0.2), we have an easy lower bound
by only considering **n** satisfying that _nj_ 1 _>_ _nj_ 2 implies _ij_ 1 _≥_ _ij_ 2 and then we
have _τ_ _[♭♭]_ ( **b** _[′]_ ) is at least


1 _·_ 0 + 3 _·_ 2 + 5 _·_ (2 + 1) + (7 + 9 + _. . ._ + 17) _·_ (2 + 2) + (19 + 21 + 23 + 25 + 27) _·_ (2 + 2 + 1)
14 [2]



= [884]

196 [= 4] _[.]_ [510] _[ . . .,]_

a significantly worse value than (13.0.6). _△_


14. Products of two logarithms


In this section, we apply our methods to certain products of logarithms. Baker’s
theorem [Bak22] gives a definitive result for linear forms in logarithms, even over **Q**,
but we still do not know how to show that log 2 _·_ log 3 or _π ·_ log 2 is irrational. While
our methods cannot (as yet!) handle those cases either, we do prove Theorem C,
which we recall again here:


_m_ 1

**Theorem** **14.0.1.** _Let_ _m, n_ _∈_ **Z** ∖ _{−_ 1 _,_ 0 _}_ _be_ _integers_ _such_ _that_ ��� _n_ _[−]_ [1] ��� _<_ 10 [6] _[.]_

_Then_



**Theorem** **14.0.1.** _Let_ _m, n_ _∈_ **Z** ∖ _{−_ 1 _,_ 0 _}_ _be_ _integers_ _such_ _that_



��� _mn_ _[−]_ [1]




log




1 + [1]
_n_




(14.0.2)



log




1 + [1]
_m_



_is_ _irrational._ _Moreover,_ _for_ _m_ = _n,_ _the_ _following_ _are_ _linearly_ _independent_ _over_ **Q** _:_




- 1 + [1] _,_ log
_n_




- 1 + [1] log
_m_




- 1 + [1] _._ (14.0.3)
_n_



1 _,_ log




1 + [1]
_m_




_,_ log



**Remark** **14.0.4.** We could certainly improve the constant 10 _[−]_ [6] by our methods, but some computation suggests that it is unlikely one could do better than
(say) 10 _[−]_ [4], and most likely not even that far; we make this choice of constant for
its relative simplicity. _△_


The degenerate case of _m_ = _n_ is a trivial consequence of the transcendence
of log _r_ for _r_ _>_ 0 in **Q** ∖ _{_ 1 _}_, and so we shall assume that _m_ = _n_ . We begin by
recalling a proof of the irrationality of




 
log 1 + [1]

_m_




(14.0.5)



for _m_ _≥_ 1 from [AR79, AR80, Chu79, vdP79, vdP80]), based on the method of
Ap´ery limits. It is closely related to the construction we recounted in Basic Remark 2.10.1, and also to the Hermite–Pad´e construction in § 3.3.7 for the logarithm
function.

Let _a >_ 1 be an integer. The function



1
_A_ ( _a, x_ ) := ~~_√_~~ 1 _−_ 2 _ax_ + _x_ [2] [=]



_∞_



_n_ =0



_un_ ( _a_ ) _x_ _[n]_ (14.0.6)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 175


lies in **Z** _x_ if _a_ is odd and in **Z** _x/_ 2 otherwise, and satisfies the first order ODE

     -     -     -     
(1 _−_ 2 _ax_ + _x_ [2] ) _y_ _[′]_ + ( _x −_ _a_ ) _y_ = 0 _._ (14.0.7)


There is a unique solution to the non-homogenous ODE

(1 _−_ 2 _ax_ + _x_ [2] ) _y_ _[′]_ + ( _x −_ _a_ ) _y_ = 1


with coefficients in **Q** that is holomorphic and vanishes at 0; it is given by



1
_H_ ( _a, x_ ) := ~~_√_~~

1 _−_ 2 _ax_ + _x_ [2]




- _x_


0



_dt_
~~_√_~~

1 _−_ 2 _at_ + _t_ [2]



1
= ~~_√_~~

1 _−_ 2 _ax_ + _x_ [2]




log




_a −_ _x −_




- - 1 _−_ 2 _ax_ + _x_ [2] _−_ log( _a −_ 1)



(14.0.8)




[2]

+ [(3] _[a]_ [2] _[ −]_ [1)] _[x]_ [3]
2 6



_∞_



_n_ =0



= _x_ + _[ax]_ [2]



+ _. . ._ =
6



_vn_ ( _a_ ) _x_ _[n]_ _∈_ **Q** - _x_ - _,_



and moreover the coefficients _vn_ ( _a_ ) satisfy [1 _,_ 2 _, . . ., n_ ] _vn_ ( _a_ ) _∈_ **Z** if _a_ is odd and
satisfy [1 _,_ 2 _, . . ., n_ ]2 _[n]_ _vn_ ( _a_ ) _∈_ **Z** otherwise. By (14.0.8), we have the formula




     - _a_ + 1

_H_ ( _a, x_ ) _−_ [1]

2 [log] _a −_ 1




- 1
_A_ ( _a, x_ ) = ~~_√_~~

1 _−_ 2 _ax_ + _x_ [2]




- _x_



_a−_



~~_√_~~



_dt_
~~_√_~~



1 _−_ 2 _at_ + _t_ [2] _[,]_



_a_ [2] _−_ 1



whose right-hand side overconverges at the singularity _x_ = _a_ _−_ _a_ [2] _−_ 1 due to

multiplying ( _−_ 1) monodromies of both factors after an analytic continuation along
a simple loop enclosing that singularity. This is the same mechanism for overconvergence as in § 2.11.12, as well as in § 11.1 with the canceling automorphy weights
in the Eisenstein series _A_ and the Eichler integral _B_ _−_ [1] _[L]_ [(2] _[, χ][−]_ [3][).] [The] [case] [at]



whose right-hand side overconverges at the singularity _x_ = _a_ _−_



_√_



in the Eisenstein series _A_ and the Eichler integral _B_ _−_ 2 _[L]_ [(2] _[, χ][−]_ [3][).] [The] [case] [at]

hand is readily seen to be equivalent, upon notational changes, to the respective
ODEs (3.3.12) and formulas (3.3.8) arising from the diagonal Hermite–Pad´e table
for the logarithm function, which we recounted in § 3.3.7 and § 3.3.13.



It follows that




(14.0.9)



lim
_n→∞_



_vn_ ( _a_ ) - _a_ + 1
_un_ ( _a_ ) _[→]_ [1] 2 [log] _a −_ 1



sufficiently quickly to prove the irrationality of this quantity for any odd _a_ _≥_ 3 or
any even _a ≥_ 4 in light of the inequalities



_√_
5 _._ 828 _. . ._ = 3 + 2



_√_
7 _._ 872 _. . ._ = 4 +



2 _> e_ = 2 _._ 718 _. . .,_



7 _._ 872 _. . ._ = 4 + 15 _>_ 2 _· e_ = 5 _._ 43656 _. . ._


If we let _a_ = 1 + 2 _m_, then




= log




1 + [1]
_m_




_,_



log




- _a_ + 1
_a −_ 1



giving the irrationality of (14.0.5), as promised (with a pretty decent irrationality
measure, improved further by Chudnovsky [Chu79, Chu83b] by a closer study of
this argument).

Now let us consider the arithmetic of the quantities




- - _b_ + 1
log

_b −_ 1




(14.0.10)



log




- _a_ + 1
_a −_ 1



for pairs of integers _a_ = _b_ . From (14.0.9), it is obvious that




- _b_ + 1 
_._ (14.0.11)

_b −_ 1




[1] - _a_ + 1

4 [log] _a −_ 1




log



lim
_n→∞_



_vn_ ( _a_ )

_[v][n]_ [(] _[b]_ [)]
_un_ ( _a_ ) _[·]_ _un_ ( _b_ )




_[v][n]_ [(] _[b]_ [)]

_un_ ( _b_ ) _[→]_ [1]


176 F. CALEGARI, V. DIMITROV, AND Y. TANG


However, this certainly does not converge fast enough to prove irrationality of
the right-hand side through any elementary analysis. We shall nevertheless see
that as long as _a/b_ is sufficiently close to 1, this quantity is approachable via our
new methods based on the function-theoretic properties of the generating series
themselves, and basic properties of the Hadamard product operation which allows
to construct new _G_ -functions with the desired Ap´ery limit.

For each pair of integers _a, b ∈_ **Z** ∖ _{−_ 1 _,_ 0 _,_ 1 _}_, let us write




_,_




    - _a_ + 1

_ηa_ := [1]

2 [log] _a −_ 1




- - _b_ + 1
_,_ _ηb_ := [1]

2 [log] _b −_ 1




      - _a_ + 1

_ηa,b_ := _ηaηb_ := [1]

4 [log] _a −_ 1




[1] - _a_ + 1

4 [log] _a −_ 1




log




- _b_ + 1
_b −_ 1




_._



We shall assume that _a_ = _±b_, as the irrationality and, indeed, the transcendence
of _ηa,a_ = _−ηa,−a_ = _ηa_ [2] [is already known.] [Our approach to the arithmetic properties]

of the product of the Ap´ery limits _ηa,b_ = _ηaηb_ is via the Hadamard product of the
underlying _G_ -functions.


14.1. **Hadamard** **products** **and** **Ap´ery** **limits.** Let _⋆_ denote the Hadamard
product operation on power series: ( [�] _anx_ _[n]_ ) _⋆_ ( [�] _bnx_ _[n]_ ) := _anbnx_ _[n]_ . The func
[�]
tion



_PA_ ( _x_ ) := _A_ ( _a, x_ ) _⋆A_ ( _b, x_ ) =


satisfies the following ODE _M_ ( _PA_ ( _x_ )) = 0:




- _un_ ( _a_ ) _un_ ( _b_ ) _x_ _[n]_ (14.1.1)



( _−_ 1 + _x_ ) _x_ (1 + _x_ )(1 _−_ 4 _abx −_ 2 _x_ [2] + 4 _a_ [2] _x_ [2] + 4 _b_ [2] _x_ [2] _−_ 4 _abx_ [3] + _x_ [4] ) _y_ _[′′]_

+ ( _−_ 1 + 8 _abx_ + 5 _x_ [2] _−_ 12 _a_ [2] _x_ [2] _−_ 12 _b_ [2] _x_ [2] + 16 _abx_ [3] _−_ 7 _x_ [4] + 4 _a_ [2] _x_ [4] + 4 _b_ [2] _x_ [4] _−_ 8 _abx_ [5] + 3 _x_ [6] ) _y_ _[′]_


+ ( _ab −_ ( _−_ 1 + 3 _a_ [2] + 3 _b_ [2] ) _x_ + 8 _abx_ [2] _−_ (2 + _a_ [2] + _b_ [2] ) _x_ [3] _−_ _abx_ [4] + _x_ [5] ) _y_ = 0 _._

(14.1.2)
The points _x_ = 1 and _x_ = _−_ 1 are only apparent singularities, as long as ( _a_ _−_ _b_ ) = 0
and ( _a_ + _b_ ) = 0 respectively. This follows both by general properties [Had1899] of
the Hadamard product but can also be verified directly by computing the indicial
equation (which is _R_ ( _R −_ 2) = 0), and then verifying that there are two linearly
independent power series solutions. For example, for a putative solution _cn_ ( _x_ +

[�]
1) _[n]_, the coefficients _cn_ satisfy a recurrence of the form

( _a_ + _b_ ) [2] _n_ ( _n −_ 2) _cn_ = 12( _a_ + _b_ ) [2] _cn−_ 1 _−_ 4( _a_ + _b_ ) [2] ( _n −_ 2) _cn−_ 1(7 _n −_ 9)( _n −_ 2)

+ 6( _a_ + _b_ ) [2] _cn−_ 2 + ( _n −_ 2) _cn−_ 2( _. . ._ ) + _. . .,_


which implies that there is at least one solution of the form _x_ [2] + _. . ._, but there is
another of the form:

1 + [(] _[x]_ [ + 1)] _−_ [(] _[x]_ [ + 1)][3] + _. . . ∈_ **Q** _a, b, x_ + 1 _,_
2 4            -            
and the case of _x_ = 1 is similar. The four roots of the quartic are exactly the
products of the singularities of the order one ODEs, namely




~~�~~
_b_ [2] _−_ 1) _._



( _a ±_




_a_ [2] _−_ 1) _×_ ( _b ±_



**Basic** **Remark** **14.1.3.** If _a_ and _b_ are large and _a/b_ is very close to one, then the
four nonzero finite singularities of (14.1.2) are grouped as follows:


(1) One singularity _α_ very close to 0.
(2) Two singularities very close to 1.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 177


(3) One very large singularity (“close to _∞_ ”).


In addition to these, 0 and _∞_ themselves are also (essential) singularities. We shall
construct (assuming a linear relationship over **Q** between the quantities (14.0.3))
a function _H_ _∈_ **Q** _x_ with denominator type _τ_ = [1 _,_ 2 _,_ 3 _, . . ., n_ ] [2], satisfying a nonhomogenous version� �of (14.1.2), and overconvergent beyond _α_ . When considering
functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ with _τ_ = [1 _,_ 2 _, . . ., n_ ] [2], we are required by § 2.9.5 to
choose an auxiliary function _φ_ : **D** _→_ **C** ∖ _{_ 1 _}_ with _φ_ (0) = 0 and _φ_ _[−]_ [1] (0) = 0.
If we restrict _φ_ to the disc _D_ (0 _,_ 1 _−_ _ε_ ) for any _ϵ_ _∈_ (0 _,_ 1 _/_ 2], then the image of _φ_
will avoid a small open ball containing 1 and an open ball containing _∞_, and
satisfy # _φ_ _[−]_ [1] ( _α_ ) = 1. This is the type of setting where our holonomy bounds can be
applied, for we can include not only the (presumably non-existent!) functions _H_ ( _x_ )
and their derivatives, but also the pure functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ the we devised
in § 10. As a practical matter, our maps _φ_ are of the form _λ_ _◦_ _ψ_ or, in the
equivalent **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_ setting, _h ◦_ _ψ_ for some map _ψ_ : **D** _→_ **D**, which we take
as the Riemann map of a suitably chosen domain in **D** . But even though the
function _λ_ for example avoids 1 on **D**, to avoid the values within _ε_ of 1 requires
taking _ψ_ to have significantly smaller conformal radius unless _ε_ is extremely small.
For example, if the image of _ψ_ ( **D** ) inside **D** included the point 3 _/_ 4, then _φ_ = _λ ◦_ _ψ_
on **D** would already include the value


_λ_ (3 _/_ 4) = 0 _._ 9999999999999798332 _. . ._


This numerology is ultimately what forces the hypothesis that _|m/n −_ 1 _|_ is very
small. _△_


14.1.4. _The_ _overconvergent_ _space._ We now consider solutions to a non-homogenous
version of the product ODE (14.1.2). Denoting the corresponding differential operator of (14.1.2) by _M_, then we also have the following identities:


_M_ ( _H_ ( _a, x_ ) _⋆A_ ( _b, x_ )) = _−_ _b_ + 3 _ax −_ 3 _bx_ [2] + _ax_ [3] _,_


_M_ ( _A_ ( _a, x_ ) _⋆H_ ( _b, x_ )) = _−_ _a_ + 3 _bx −_ 3 _ax_ [2] + _bx_ [3] _,_


_M_ ( _H_ ( _a, x_ ) _⋆H_ ( _b, x_ )) = _−_ 1 + 2 _x_ [2] _−_ _x_ [4] _._


We further claim that the functions:



_Pa_ := ( _H_ ( _a, x_ ) _−_ _ηaA_ ( _a, x_ )) _⋆A_ ( _b, x_ ) =



�( _vn_ ( _a_ ) _−_ _ηaun_ ( _a_ )) _un_ ( _b_ ) _x_ _[n]_ _,_



_Pb_ := _A_ ( _a, x_ ) _⋆_ ( _H_ ( _b, x_ ) _−_ _ηbA_ ( _b, x_ )) =




- _un_ ( _a_ )( _vn_ ( _b_ ) _−_ _ηban_ ( _b_ )) _x_ _[n]_ _,_



_Pab_ := _H_ ( _a, x_ ) _⋆H_ ( _b, x_ ) _−_ _ηa,bA_ ( _a, x_ ) _⋆A_ ( _b, x_ )



(14.1.5)



=


=


+




- ( _vn_ ( _a_ ) _vn_ ( _b_ ) _−_ _ηa,bun_ ( _a_ ) _un_ ( _b_ )) _x_ _[n]_


�� _ηaun_ ( _a_ ) ( _vn_ ( _b_ ) _−_ _ηbun_ ( _b_ )) + _ηb_ ( _vn_ ( _a_ ) _−_ _ηaun_ ( _a_ )) _un_ ( _b_ )� _x_ _[n]_


- ( _vn_ ( _a_ ) _−_ _ηaun_ ( _a_ )) ( _vn_ ( _b_ ) _−_ _ηbun_ ( _b_ )) _x_ _[n]_



_a_ [2] _−_ 1)( _b_ _−_



are overconvergent beyond the smallest cusp ( _a_ _−_ _a_ [2] _−_ 1)( _b_ _−_ _b_ [2] _−_ 1). This

follows from the bounds



_√_



are overconvergent beyond the smallest cusp ( _a_ _−_



_√_



_|vn_ ( _a_ ) _−_ _ηaun_ ( _a_ ) _|_ = _O_ (( _a −_


_|vn_ ( _b_ ) _−_ _ηbun_ ( _b_ ) _|_ = _O_ (( _b −_




_a_ [2] _−_ 1) _[n]_ [(1] _[−][ϵ]_ [)] ) _,_


~~�~~
_b_ [2] _−_ 1) _[n]_ [(1] _[−][ϵ]_ [)] ) _,_


178 F. CALEGARI, V. DIMITROV, AND Y. TANG


together with



_|vn_ ( _a_ ) _|, |un_ ( _a_ ) _|_ = _O_ (( _a_ +




_a_ [2] _−_ 1) _[n]_ [(1+] _[ϵ]_ [)] ) _,_



_|vn_ ( _b_ ) _|, |un_ ( _b_ ) _|_ = _O_ (( _b_ +            - _b_ [2] _−_ 1) _[n]_ [(1+] _[ϵ]_ [)] ) _._

Another way to express the power series decomposition of _Pab_ in the last two lines
of (14.1.5) is as follows:


_Pab_ = _ηaA_ ( _a, x_ ) _⋆_ ( _H_ ( _b, x_ ) _−_ _ηbA_ ( _b, x_ )) + _ηb_ ( _H_ ( _a, x_ ) _−_ _ηaA_ ( _a, x_ )) _∗_ _A_ ( _b, x_ )

+ ( _H_ ( _a, x_ ) _−_ _ηaA_ ( _a, x_ )) _⋆_ ( _H_ ( _b, x_ ) _−_ _ηbA_ ( _b, x_ ))


The general fact [Had1899] that we exploited here is the overconvergence of the
Hadamard product of any set of holonomic power series, at least one among which
is an overconvergent branch in the sense of § 2.9. This was essentially combined
with the Jacobson identity 1 _−_ _xy_ = (1 _−_ _x_ ) + (1 _−_ _y_ ) _−_ (1 _−_ _x_ )(1 _−_ _y_ ), familiar for
example from the proof of the nilpotence of the augmentation ideal of the **F** _p_ -group
ring of a finite _p_ -group.


14.1.6. _Construction_ _of_ _the_ _unlikely_ _G-function._ Assume now and until the end of
the proof of Theorem 14.0.1 that there exist integers _r_ 0, _ra_, _rb_, and _rab_ not all zero
such that

_raηa_ + _rbηb_ + _rabηa,b_ = _r_ 0 _._ (14.1.7)
Then the linear combination

_P_ := _raPa_ + _rbPb_ + _rabPab_


= _raH_ ( _a, x_ ) _⋆A_ ( _b, x_ ) + _rbA_ ( _a, x_ ) _⋆H_ ( _b, x_ )



+ _rabH_ ( _a, x_ ) _⋆H_ ( _b, x_ ) + _r_ 0 _A_ ( _a, x_ ) _⋆A_ ( _b, x_ )



(14.1.8)



=




- _cn_ ( _a, b_ ) _x_ _[n]_ _∈_ **Q** - _x_ 


is also from the overconvergent space § 14.1.4, but now it has rational coefficients. This is the _G_ -function, contingent upon our absurd hypothesis of a linear dependency (14.1.7), that will ultimately be rejected by our holonomy bounds.
The analytic properties of this unlikely function follow from the overconvergence
in § 14.1.4; we now collect the arithmetic properties. If both _a_ and _b_ are odd,
then _un_ ( _a_ ) _, un_ ( _b_ ) _∈_ **Z** and moreover both [1 _,_ 2 _, . . ., n_ ] _vn_ ( _a_ ) and [1 _,_ 2 _, . . ., n_ ] _vn_ ( _b_ ) lie
in **Z** . Therefore, in the Hadamard products construction,

[1 _,_ 2 _, . . ., n_ ] [2] _cn_ ( _a, b_ ) _∈_ **Z** _._


Moreover, with _a_ = 1 + 2 _m_ and _b_ = 1 + 2 _n_, the non-existence of a linear relationship (14.1.7) is exactly the thesis of Theorem C. (The conditions _a, b ∈_ **Z** ∖ _{−_ 1 _,_ 0 _,_ 1 _}_
become _m, n_ _∈_ **Z** ∖ _{−_ 1 _,_ 0 _}_ .) Thus to prove Theorem C it suffices to assume the
existence of a relationship (14.1.7) and a function _P_ ( _x_ ) as in (14.1.8), and establish
a contradiction.


**Definition** **14.1.9.** With _ra_, _rb_, and _rab_ satisfying (14.1.7), let _P_ ( _x_ ) be defined as
in equation (14.1.8), and let




_∈_ **Q** _y_ _._

    -    


_G_ ( _y_ ) := _P_ ( _x_ ) + _P_




- _x_
_x −_ 1



With _PA_ ( _x_ ) = _A_ ( _a, x_ ) _⋆A_ ( _b, x_ ) as in (14.1.1), let




_,_



_GA_ ( _y_ ) := _PA_ ( _x_ ) + _PA_




- _x_
_x −_ 1


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 179


hence _GA_ ( _y_ ) _∈_ **Z** - _y_ - if _a, b_ are odd, and _GA_ ( _y_ ) _∈_ **Z** [1 _/_ 2]� _y_ - otherwise. _△_

As in the proof of Theorem A, we will work with the _Y_ 0(2) picture in the dictionary of § 9, and refute the existence of a _G_ -function _G ∈_ **Q** _y_ (contingent upon the
existence of a relation (14.1.7)), of the denominators type [1� _, . . .,_ - 2 _n_ ] [2] and “close to”
the **P** [1] ∖ _{_ 0 _,_ 4 _, ∞}_ type that we studied in § 10. We record the following properties
of _G_ in Proposition 14.1.11 below, after the following definitions:


_x_
**Definition** **14.1.10.** Let _ya±,b±_ denote the _y_ := _π_ ( _x_ ) = _x_ + _x −_ 1 [images] [of]




- - _a_ [2] _−_ 1 _b ±_




~~�~~ _b_ [2] _−_ 1 _,_



_x_ =




_a ±_



where all four pairs of signs are being considered. Let _L_ denote the pushforward
of _M_ under _π_, so that _L_ ( _GA_ ( _y_ )) = 0. _△_


Recall that our present discussion is conditional on supposing a **Z** -linear relation (14.1.7). At this point, we make the additional assumption that the integers _a, b ∈_ **Z** ∖ _{±_ 1 _}_ are odd.


**Proposition** **14.1.11.** _With_ _a, b_ _∈_ **Z** ∖ _{±_ 1 _}_ _odd,_ _the_ _functions_ _G_ ( _y_ ) _∈_ **Q** _y_
_andtively.GA_ ( _Moreover,y_ ) _∈_ **Q** - _y_ - _Lof_ ( _G§A14.1.9_ ( _y_ )) = _have_ 0 _anddenominatorL_ ( _G_ ( _y_ )) _∈types_ **Q** [ _y_ ] [1 _for, . . .,some_ 2 _n_ ] [2] _non-zeroand_ 1 _,_ _respec-linear_ - _differential_ _operator_ _L_ _over_ **Q** ( _y_ ) _satisfying:_


_(1)_ _L_ _has_ _no_ _singularities_ _besides_ _y_ _∈_ �0 _,_ 4 _, ya±,b±_ _, ∞_   - _._

_(2)_ _L_ _has_ **Z** _/_ 2 _local_ _monodromy_ _around_ _the_ _singularity_ _y_ = 4 _._


We shall write down _L_ explicitly in § 14.2 below; the exact form of the polynomial _L_ ( _G_ ( _y_ )) _∈_ **Q** [ _a, b, y_ ] can be computed but will not be important.


14.2. **The** **differential** **equation** _L_ ( _GA_ ) = 0 **.** Before giving the statement and
proof of Lemma 14.3.1 (the analog of of Lemma 12.1.1), we shall examine the
ODE _L_ ( _GA_ ) = 0 in more detail. Because of the length of this computation, it
makes more sense to present it separately rather than interweave it with the proof of
Lemma 14.3.1, compared to the corresponding facts concerning the Zagier functions
which are proved during the proof of Lemma 12.1.1. However, the reader may well
want to look ahead to the statement of Lemma 14.3.1 to see where we are going.
One can compute from (14.1.2) the following explicit form of _L_ :



_L_ ( _GA_ ) =



4



_i_ =0



_ci_ ( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [) = 0] _[,]_



where _ci_ ( _y_ ) are certain polynomials with


_c_ 0( _y_ ) = _R_ 12( _y_ )


_c_ 1( _y_ ) = _R_ 16 _,A_ ( _y_ )


_c_ 2( _y_ ) = _yR_ 16 _,B_ ( _y_ )

_c_ 3( _y_ ) = _y_ [2] ( _y −_ 4) _R_ 15( _y_ )

_c_ 4( _y_ ) = ( _y −_ 4) [2] _y_ [3] _R_ 4( _y_ ) _R_ 10( _y_ ) _._



(14.2.1)


180 F. CALEGARI, V. DIMITROV, AND Y. TANG


Here _Rd_ ( _y_ ) denotes an irreducible polynomial of degree _d_ (with respect to _y_ )
in **Q** ( _a, b, y_ ), and the subscripts _A_ and _B_ denote that _R_ 16 _,A_ and _R_ 16 _,B_ are distinct. The polynomial



(1 _−_ _x_ ) [4] _R_ 4




- _x_
_x_ +
_x −_ 1







_a_ [2] _−_ 1)( _b_ _±_



has ( _a_ _±_ _a_ [2] _−_ 1)( _b_ _±_ _b_ [2] _−_ 1) as 4 of its 8 roots, together with the images of these

roots under the involution _w_ ( _x_ ) = _x/_ ( _x −_ 1). In particular, the roots of _R_ 4( _y_ ) are
the singularities _ya±,b±_ of _L_ . The polynomial _R_ 4( _y_ ) is given explicitly by



_√_



has ( _a_ _±_



_√_



_R_ 4( _y_ ) = 1 + 4 _y −_ 8 _a_ [2] _y −_ 4 _aby −_ 8 _b_ [2] _y_ + 16 _a_ [2] _b_ [2] _y_ + 4 _y_ [2] _−_ 12 _a_ [2] _y_ [2] + 16 _a_ [4] _y_ [2]

+ 20 _aby_ [2] _−_ 16 _a_ [3] _by_ [2] _−_ 12 _b_ [2] _y_ [2] _−_ 16 _ab_ [3] _y_ [2] + 16 _b_ [4] _y_ [2] _−_ 8 _a_ [2] _y_ [3] + 16 _aby_ [3]


_−_ 16 _a_ [3] _by_ [3] _−_ 8 _b_ [2] _y_ [3] + 32 _a_ [2] _b_ [2] _y_ [3] _−_ 16 _ab_ [3] _y_ [3] + 4 _a_ [2] _y_ [4] _−_ 8 _aby_ [4] + 4 _b_ [2] _y_ [4] _,_


Unlike with _R_ 4( _y_ ) or the other accompanying powers of _y_ and ( _y −_ 4) appearing
in _c_ 4( _y_ ) of (14.2.1), the roots of _R_ 10( _y_ ) are not genuine singularities of _L_ . More
precisely, this is true if the roots of _R_ 10( _y_ ) are distinct from those of _R_ 4( _y_ ) _y_ ( _y −_ 4),
and this will hold under our assumptions by Lemma 14.2.6 and Lemma 14.2.4


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 181


proved below. The polynomial _R_ 10( _y_ ) is given explicitly by


4 _a_ [2] _b_ [2] + 9 _y −_ 27 _a_ [2] _y −_ 102 _aby_ + 144 _a_ [3] _by −_ 27 _b_ [2] _y_ + 207 _a_ [2] _b_ [2] _y −_ 128 _a_ [4] _b_ [2] _y_


+ 144 _ab_ [3] _y −_ 160 _a_ [3] _b_ [3] _y −_ 128 _a_ [2] _b_ [4] _y_ + 64 _y_ [2] _−_ 93 _a_ [2] _y_ [2] + 228 _a_ [4] _y_ [2] _−_ 284 _aby_ [2] + 740 _a_ [3] _by_ [2]


_−_ 992 _a_ [5] _by_ [2] _−_ 93 _b_ [2] _y_ [2] _−_ 818 _a_ [2] _b_ [2] _y_ [2] _−_ 16 _a_ [4] _b_ [2] _y_ [2] + 740 _ab_ [3] _y_ [2] + 1208 _a_ [3] _b_ [3] _y_ [2] + 228 _b_ [4] _y_ [2] _−_ 16 _a_ [2] _b_ [4] _y_ [2]


+ 64 _a_ [4] _b_ [4] _y_ [2] _−_ 992 _ab_ [5] _y_ [2] + 164 _y_ [3] _−_ 132 _a_ [2] _y_ [3] _−_ 804 _a_ [4] _y_ [3] + 432 _a_ [6] _y_ [3] _−_ 100 _aby_ [3] + 1218 _a_ [3] _by_ [3]


+ 2360 _a_ [5] _by_ [3] _−_ 1536 _a_ [7] _by_ [3] _−_ 132 _b_ [2] _y_ [3] _−_ 1108 _a_ [2] _b_ [2] _y_ [3] _−_ 856 _a_ [4] _b_ [2] _y_ [3] + 1856 _a_ [6] _b_ [2] _y_ [3] + 1218 _ab_ [3] _y_ [3]


_−_ 3120 _a_ [3] _b_ [3] _y_ [3] _−_ 448 _a_ [5] _b_ [3] _y_ [3] _−_ 804 _b_ [4] _y_ [3] _−_ 856 _a_ [2] _b_ [4] _y_ [3] _−_ 16 _a_ [4] _b_ [4] _y_ [3] + 2360 _ab_ [5] _y_ [3] _−_ 448 _a_ [3] _b_ [5] _y_ [3] + 432 _b_ [6] _y_ [3]


+ 1856 _a_ [2] _b_ [6] _y_ [3] _−_ 1536 _ab_ [7] _y_ [3] + 168 _y_ [4] _−_ 18 _a_ [2] _y_ [4] _−_ 1476 _a_ [4] _y_ [4] + 432 _a_ [6] _y_ [4] _−_ 108 _aby_ [4] _−_ 840 _a_ [3] _by_ [4]


+ 688 _a_ [5] _by_ [4] + 384 _a_ [7] _by_ [4] _−_ 18 _b_ [2] _y_ [4] + 4384 _a_ [2] _b_ [2] _y_ [4] _−_ 8864 _a_ [4] _b_ [2] _y_ [4] + 4384 _a_ [6] _b_ [2] _y_ [4] _−_ 840 _ab_ [3] _y_ [4]


+ 15744 _a_ [3] _b_ [3] _y_ [4] _−_ 11744 _a_ [5] _b_ [3] _y_ [4] _−_ 1476 _b_ [4] _y_ [4] _−_ 8864 _a_ [2] _b_ [4] _y_ [4] + 13920 _a_ [4] _b_ [4] _y_ [4] + 688 _ab_ [5] _y_ [4] _−_ 11744 _a_ [3] _b_ [5] _y_ [4]


+ 432 _b_ [6] _y_ [4] + 4384 _a_ [2] _b_ [6] _y_ [4] + 384 _ab_ [7] _y_ [4] + 32 _y_ [5] + 180 _a_ [2] _y_ [5] + 2467 _a_ [4] _y_ [5] + 792 _a_ [6] _y_ [5] _−_ 720 _a_ [8] _y_ [5]


_−_ 424 _aby_ [5] _−_ 4228 _a_ [3] _by_ [5] + 440 _a_ [5] _by_ [5] + 1824 _a_ [7] _by_ [5] + 180 _b_ [2] _y_ [5] + 3554 _a_ [2] _b_ [2] _y_ [5]


_−_ 15928 _a_ [4] _b_ [2] _y_ [5] + 5104 _a_ [6] _b_ [2] _y_ [5] _−_ 4228 _ab_ [3] _y_ [5] + 29392 _a_ [3] _b_ [3] _y_ [5] _−_ 25088 _a_ [5] _b_ [3] _y_ [5] + 2467 _b_ [4] _y_ [5]


_−_ 15928 _a_ [2] _b_ [4] _y_ [5] + 37760 _a_ [4] _b_ [4] _y_ [5] + 440 _ab_ [5] _y_ [5] _−_ 25088 _a_ [3] _b_ [5] _y_ [5] + 792 _b_ [6] _y_ [5] + 5104 _a_ [2] _b_ [6] _y_ [5] + 1824 _ab_ [7] _y_ [5]


_−_ 720 _b_ [8] _y_ [5] _−_ 32 _y_ [6] _−_ 336 _a_ [2] _y_ [6] + 258 _a_ [4] _y_ [6] _−_ 3840 _a_ [6] _y_ [6] + 480 _a_ [8] _y_ [6] + 736 _aby_ [6] + 1064 _a_ [3] _by_ [6]


+ 6680 _a_ [5] _by_ [6] _−_ 4320 _a_ [7] _by_ [6] _−_ 336 _b_ [2] _y_ [6] _−_ 2676 _a_ [2] _b_ [2] _y_ [6] + 6976 _a_ [4] _b_ [2] _y_ [6] + 10688 _a_ [6] _b_ [2] _y_ [6] + 1064 _ab_ [3] _y_ [6]


_−_ 19632 _a_ [3] _b_ [3] _y_ [6] _−_ 12256 _a_ [5] _b_ [3] _y_ [6] + 258 _b_ [4] _y_ [6] + 6976 _a_ [2] _b_ [4] _y_ [6] + 10816 _a_ [4] _b_ [4] _y_ [6] + 6680 _ab_ [5] _y_ [6] _−_ 12256 _a_ [3] _b_ [5] _y_ [6]


_−_ 3840 _b_ [6] _y_ [6] + 10688 _a_ [2] _b_ [6] _y_ [6] _−_ 4320 _ab_ [7] _y_ [6] + 480 _b_ [8] _y_ [6] _−_ 576 _a_ [2] _y_ [7] _−_ 1392 _a_ [4] _y_ [7] + 4368 _a_ [6] _y_ [7] + 1152 _aby_ [7]


+ 5312 _a_ [3] _by_ [7] _−_ 12848 _a_ [5] _by_ [7] + 576 _a_ [7] _by_ [7] _−_ 576 _b_ [2] _y_ [7] _−_ 7840 _a_ [2] _b_ [2] _y_ [7] + 12912 _a_ [4] _b_ [2] _y_ [7] _−_ 1104 _a_ [6] _b_ [2] _y_ [7]


+ 5312 _ab_ [3] _y_ [7] _−_ 8864 _a_ [3] _b_ [3] _y_ [7] _−_ 768 _a_ [5] _b_ [3] _y_ [7] _−_ 1392 _b_ [4] _y_ [7] + 12912 _a_ [2] _b_ [4] _y_ [7] + 2592 _a_ [4] _b_ [4] _y_ [7] _−_ 12848 _ab_ [5] _y_ [7]


_−_ 768 _a_ [3] _b_ [5] _y_ [7] + 4368 _b_ [6] _y_ [7] _−_ 1104 _a_ [2] _b_ [6] _y_ [7] + 576 _ab_ [7] _y_ [7] + 192 _a_ [2] _y_ [8] + 168 _a_ [4] _y_ [8] _−_ 960 _a_ [6] _y_ [8]


_−_ 384 _aby_ [8] _−_ 864 _a_ [3] _by_ [8] + 1568 _a_ [5] _by_ [8] + 192 _b_ [2] _y_ [8] + 1392 _a_ [2] _b_ [2] _y_ [8] + 2368 _a_ [4] _b_ [2] _y_ [8] _−_ 288 _a_ [6] _b_ [2] _y_ [8]


_−_ 864 _ab_ [3] _y_ [8] _−_ 5952 _a_ [3] _b_ [3] _y_ [8] + 1152 _a_ [5] _b_ [3] _y_ [8] + 168 _b_ [4] _y_ [8] + 2368 _a_ [2] _b_ [4] _y_ [8] _−_ 1728 _a_ [4] _b_ [4] _y_ [8] + 1568 _ab_ [5] _y_ [8]


+ 1152 _a_ [3] _b_ [5] _y_ [8] _−_ 960 _b_ [6] _y_ [8] _−_ 288 _a_ [2] _b_ [6] _y_ [8] + 160 _a_ [4] _y_ [9] _−_ 640 _a_ [3] _by_ [9] + 448 _a_ [5] _by_ [9] + 960 _a_ [2] _b_ [2] _y_ [9]


_−_ 1792 _a_ [4] _b_ [2] _y_ [9] _−_ 640 _ab_ [3] _y_ [9] + 2688 _a_ [3] _b_ [3] _y_ [9] + 160 _b_ [4] _y_ [9] _−_ 1792 _a_ [2] _b_ [4] _y_ [9] + 448 _ab_ [5] _y_ [9] _−_ 32 _a_ [4] _y_ [10]


+ 128 _a_ [3] _by_ [10] _−_ 192 _a_ [2] _b_ [2] _y_ [10] + 128 _ab_ [3] _y_ [10] _−_ 32 _b_ [4] _y_ [10] _._


We also find that



_c_ 3( _y_ )

_[d]_
_c_ 4( _y_ ) [=] _dy_ [log]




- ( _y −_ 4)3 _y_ 5 _R_ 4( _y_ )3

_R_ 10( _y_ )




_._



We compute that the discriminant of _R_ 10( _y_ ) has the form (up to an element of **Q** _[×]_ ):



∆ _y_ ( _R_ 10( _y_ )) = ( _a −_ _b_ ) [12] ( _a_ + _b_ ) [6] (1 + 4 _a_ [2] _−_ 4 _ab_ )(1 + 4 _b_ [2] _−_ 2 _ab_ )

_×_ ( _−_ 3 + 4 _a_ [2] _−_ 4 _ab_ + 4 _b_ [2] )Φ14( _a, b_ )Φ79( _a, b_ ) _,_



(14.2.2)



where Φ _d_ ( _a, b_ ) _∈_ **Q** ( _a, b_ ) is irreducible, satisfies Φ _d_ ( _a, b_ ) = Φ _d_ ( _b, a_ ), and is of degree _d_ when considered as a univariate polynomial in either _a_ or _b_ . We also compute
the resultant Res _y_ ( _R_ 4( _y_ ) _, R_ 10( _y_ )) to be, up to a non-zero rational scalar; equal to



( _a −_ _b_ ) [8] ( _a_ + _b_ ) [6] (1 + 4 _a_ [2] _−_ 4 _ab_ )(1 + 4 _b_ [2] _−_ 2 _ab_ )

_×_ ( _−_ 3 + 4 _a_ [2] _−_ 4 _ab_ + 4 _b_ [2] ) [2] (9 + 16 _a_ [2] _−_ 40 _ab_ + 16 _b_ [2] )Φ26( _a, b_ ) _._



(14.2.3)


182 F. CALEGARI, V. DIMITROV, AND Y. TANG


It is easy to verify (reduce modulo 2) that none of the quadratic factors vanish for
integer _a, b_ _∈_ **Z** and any of the Φ above. One strongly suspects that there are no
other integral solutions to Φ _d_ ( _a, b_ ) = 0 for the other _d_ except for certain degenerate
solutions for some of these polynomials when _a_ = _b_ or _a_ = _−b_ . The general Siegel
theorem [Zan14, § II.I], see also [BG06, Thm. 7.3.9], certainly guarantees that every
irreducible nonrational affine algebraic curve has at most a finite number of integral
points; and here, as each of the polynomials Φ14 _,_ Φ26, and Φ79 turns out to have
its highest degree homogeneous piece divisible by _ab_ ( _a −_ _b_ ) (the degrees of these
polynomials are, respectively, 18 _,_ 34, and 92), and hence is not proportional to a
power of an irreducible polynomial over **Q**, Runge’s method [BG06, § 9.6.5] (see
also [Mas16, § 4] for a gentle and practical introduction) provides in principle an
exhaustive algorithm to enumerate all the integer solutions of these equations. For
our purposes here, since we are studying the pairs ( _a, b_ ) with _|a|_ _≍|b|_, we shall
exploit this hypothesis in the sequel as it spares us the routine but grueling task of
carrying out these computations.


**Lemma** **14.2.4.** _Assume_ _that_ _a, b ∈_ **Z** ∖ _{_ 1 _,_ 0 _, −_ 1 _}_ _with_ _a_ = _±b_ _satisfy_ _one_ _of_ _the_
_following_ _inequalities:_



1 _a_
_<_
��� 2 _[,]_ ��� _b_ [+ 1]



��� _ab_ _[−]_ [1]



1
_<_
��� 2 _[.]_



_Then:_


_(1)_ _R_ 4( _y_ ) _is_ _irreducible._
_(2)_ _R_ 10( _y_ ) _is_ _co-prime_ _to_ _R_ 4( _y_ ) _._ _In_ _particular,_ _the_ _resultant_ _(14.2.3)_ _is_ _non-_

_vanishing._



_√_



_b_ [2] _−_ 1) as a root.



_√_



_√_

_a_ [2] _−_ 1)( _b −_



_Proof._ The roots of _R_ 4




- _x_
_x_ +
_x −_ 1




include ( _a −_



_√_



_a_ [2] _−_ 1) and **Q** (



Hence, if we show that **Q** ( _a_ [2] _−_ 1) and **Q** ( _b_ [2] _−_ 1) are distinct non-trivial real

quadratic fields, then _R_ 4( _y_ ) is absolutely irreducible since it has at least one root of
degree 4. The assumptions on _a_ and _b_ certainly imply that _a_ [2] _−_ 1 and _b_ [2] _−_ 1 are not

_√_ _√_

squares, so **Q** ( _a_ [2] _−_ 1) and **Q** ( _b_ [2] _−_ 1) are quadratic fields. If they define the same



Hence, if we show that **Q** (



_√_



_a_ [2] _−_ 1) and **Q** (



_√_



squares, so **Q** ( _a_ [2] _−_ 1) and **Q** ( _b_ [2] _−_ 1) are quadratic fields. If they define the same

field, then there exist integers _D, X, Y_ _∈_ **Z** with _D_ squarefree such that ( _a_ [2] _−_ 1) =
_X_ [2] _D_ and ( _b_ [2] _−_ 1) = _Y_ [2] _D_, and so ( _a, X_ ) and ( _b, Y_ ) are solutions to the Pell
equation _u_ [2] _−_ _Dv_ [2] = 1. Let us consider the case when _a > b >_ 0, the proof applies
in the other cases _mutatis_ _mutandis_ . After checking the small cases explicitly, we
may assume that _b ≥_ 8 (note that bounding _b_ also bounds _a_ ). We deduce that, for

_√_

positive algebraic integer unit _ε >_ 1 in **Q** ( _D_ ), there is an equality



_√_



_D_ ), there is an equality



_√_



_√_



_D_ ) _._



( _a_ + _X_



_D_ ) = _ε_ ( _b_ + _Y_



The left hand side lies in the interval [2 _a −_ 1 _,_ 2 _a_ ]. The right hand side lies in the
interval _ε_ [2 _b −_ 1 _,_ 2 _b_ ]. Hence


2 _a_ _a/b_ 3 _/_ 2
1 _< ε <_ _≤_ [16] (14.2.5)
2 _b −_ 1 [=] 1 _−_ 2 [1] _b_ 1 _−_ 1 _/_ 16 [=] 10 _[.]_



On the other hand, any unit _ε >_ 1 of a real quadratic field satisfies



_√_



5 + 1

_>_ [16]
2 10 _[,]_



_ε ≥_



contradicting equation (14.2.5). The first claim follows. Now if _R_ 10( _y_ ) has a common factor with _R_ 4( _y_ ), it must be divisible by _R_ 4( _y_ ). However, we may now


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 183


synthetically divide one polynomial by the other and the four coefficients of the remaining polynomial of degree _≤_ 3 must all be zero. But there are no such solutions
in _a_ and _b_ to these four equations - already taking the resultant of any two of
them gives an explicit polynomial in _a_ with no integers roots in **Z** ∖ _{−_ 1 _,_ 0 _,_ 1 _}_ . 

We also have the following slightly unpleasant calculus exercise:


**Lemma** **14.2.6.** _Assume_ _that_ _a, b ∈_ **Z** ∖ _{_ 1 _,_ 0 _, −_ 1 _}_ _satisfy:_


_a_ 1
0 _<_ ��� _b_ _[−]_ [1] ��� _<_ 10 [3] _[.]_


_Then_ _R_ 10( _y_ ) _is_ _separable._ _Moreover,_ Res _y_ ( _R_ 10( _y_ ) _, y_ (4 _−_ _y_ )) _which_ _equals_


48 _a_ [2] _b_ [2] (9 + 16 _a_ [2] _−_ 40 _ab_ + 16 _b_ [2] )( _−_ 45 + 80 _a_ [2] _−_ 128 _ab_ + 80 _b_ [2] )Φ4( _a, b_ )


_is_ _non-vanishing._


_Proof._ Let _ε_ = 1 _/_ 1000. First let us consider ∆ _y_ ( _R_ 10( _y_ )) as a polynomial where the
coefficient _a_ varies while _b ∈_ **Z** is fixed. From (14.2.2), the only factors which could
possibly vanish for _a_ _∈_ **Z** are Φ14( _a, b_ ) and Φ79( _a, b_ ). We examine each of these
cases in turn. Consider the case of Φ14( _a, b_ ), and with _a_ and _b_ of the same sign.
Let _b_ = _a_ (1 + _x_ ), so _|x| ≤_ _ε_ . Then


Φ14( _a, a_ (1 + _x_ ))

= _Q_ 4( _x_ ) + _a_ _[−]_ [2] _Q_ 2( _x_ ) + _a_ _[−]_ [2] _Q_ 0( _x_ )( _ax_ ) _[−]_ [2]
Φ14( _a, a_ ) _x_ [2] _a_ [4]



(14.2.7)



Ψ _−_ 1 _,_ 12( _a_ )
+
_a_ [3] ( _ax_ )Φ14( _a, a_ ) [+]



12



_i_ =0



Ψ _i,_ 12( _a_ )
_x_ _[i]_
_a_ [4] Φ14( _a, a_ )) _[,]_



where Ψ _i,_ 12 for _i_ = _−_ 1 _, . . .,_ 12 are explicit polynomials in _a_ of degree at most 12,
and _Qi_ ( _x_ ) is an explicit polynomial in _x_ with _Qi_ (0) = 0. Moreover, _Q_ 4(0) = 2 and
is bounded below on the interval _x_ _∈_ [ _−_ 1 _/_ 1000 _,_ 1 _/_ 1000] by something only very
slightly less than 2. Now we exploit the fact that _b_ _∈_ **Z** is an integer to deduce
that _ax ∈_ **Z**, and so _|ax| ≥_ 1. But assuming _|ax| ≥_ 1 and _|x| ≤_ 1 _/_ 1000, all the other
terms in (14.2.7) are clearly of order _O_ ( _a_ _[−]_ [2] ) with explicitly computable constants,
and so with the na¨ıve triangle inequality bound, the left-hand side does not vanish
as soon as _a_ is large enough. To be completely explicit, we find that, for _|a| ≥_ 1000,


_|Q_ 4( _x_ ) _| ≥_ 1 _._ 984 _,_

_|Q_ 0( _x_ ) _|, |Q_ 2( _x_ ) _| ≤_ 10 _[−]_ [5] _,_



Ψ _−_ 1 _,_ 12( _a_ )
���� _a_ [3] Φ14( _a, a_ )



Ψ _−_ 1 _,_ 12( _a_ ) _≤_ 10 _−_ 10 _,_
���� _a_ [3] Φ14( _a, a_ ) ����

Ψ _i,_ 12( _a_ ) _≤_ 10 _−_ 10 _,_
���� _a_ [4] Φ14( _a, a_ ) ����



_≤_ 10 _−_ 10 _,_ _i_ = 0 _, . . .,_ 12
����



from which the non-vanishing of Φ14( _a, b_ ) comfortably follows from equation (14.2.7).
For _|a| <_ 1000, note that there are no integers _b_ satisfying the assumed inequalities
on _a_ and _b_ . Alternatively, for any integer _|a| ≤_ 1000, one can check that Φ( _a, b_ ) =
0 has no integer roots except for ( _a, b_ ) = (1 _,_ 1) and ( _−_ 1 _, −_ 1). The argument


184 F. CALEGARI, V. DIMITROV, AND Y. TANG


for Φ79( _a, b_ ) is entirely similar. The analogue of (14.2.7) in this case is


Φ79( _a, a_ (1 + _x_ ))

_[Q]_ [24][(] _[x]_ [)]
_a_ [24] _x_ [12] Φ79( _a, a_ ) [=]



+


+



5



_i_ =0


11



_i_ =1



_a_ _[−]_ [2] _[−]_ [2] _[i]_ _Q_ 22 _−_ 4 _i_ ( _x_ )( _ax_ ) _[−]_ [2] _[i]_ + _a_ _[−]_ [2] _[−]_ [2] _[i]_ _Q_ 20 _−_ 4 _i_ ( _x_ )( _ax_ ) _[−]_ [2] _[i][−]_ [2]



Ψ _−i,_ 68( _a_ )
_a_ [24] _[−][i]_ Φ79( _a, a_ )( _ax_ ) _[i]_ [+]



67



_i_ =0



Ψ _i,_ 68( _a_ )
_a_ [24] Φ79( _a, a_ ) _[x][i]_



(14.2.8)
Where Ψ _i,_ 68( _a_ ) has degree at most 68, and Φ79( _a, a_ ) has degree 70. Precisely the
same argument as above holds (for _|a|_ _≥_ 1000), again with a (very) comfortable
margin, namely,

_|Q_ 24( _x_ ) _| ≥_ 173210 _,_



_a_ _[−]_ [2] _|Qk_ ( _x_ ) _| ≤_ 30 _,_ 1 _≤_ _k_ _≤_ 12 _,_
_a_ Ψ _−i,_ 68( _a_ ) _≤_ 10 _−_ 20 _,_ _i_ = 1
���� _a_ [24] _[−][i]_ Φ79( _a, a_ ) ����



_a_ Ψ _−i,_ 68( _a_ ) _≤_ 10 _−_ 20 _,_ _i_ = 1 _, . . .,_ 11

[24] _[−][i]_ Φ79( _a, a_ ) ����

Ψ _i,_ 68( _a_ ) _≤_ 10 _−_ 20 _,_ _i_ = 0 _, . . .,_ 67 _._
���� _a_ [24] Φ14( _a, a_ ) ����



_≤_ 10 _−_ 20 _,_ _i_ = 0 _, . . .,_ 67 _._
����




                       

14.3. **Linear Independence of pure functions and functions arising from** _G_ **.**
Now, in a manner similar to § 12.1 (and with corresponding notation!), we have
the following analogue of Lemma 12.1.1. (Remark 12.1.2 concerning Lemma 12.1.1
is equally relevant in this case.)


**Lemma** **14.3.1** (17 functions, logarithmic version) **.** _Assume_ _that_ _a_ _and_ _b_ _satisfy_
_the_ _assumptions_ _of_ _Lemma_ _14.2.6._ _Then_ _the_ _ten_ _functions_




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y_
_dy,_
_y_ [2]




_yG_ ( _y_ ) _dy,_




_G_ ( _y_ ) _dy,_




- _G_ ( _y_ ) _−_ _G_ (0)
_dy,_
_y_




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y −_ _G′′_ (0) _y_ 2 [2] _dy,_

_y_ [3]




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y −_ _G′′_ (0) _y_ [2]



2 6 _dy,_

_y_ [4]




[2] _[y]_ [3]

2 _[−]_ _[G][′′′]_ [(0)] 6



_G_ ( _y_ ) _, G_ _[′]_ ( _y_ ) _, G_ _[′′]_ ( _y_ ) _, G_ _[′′′]_ ( _y_ ) _,_

_together_ _with_ _the_ _seven_ _functions_ _Bi_ ( _y_ ) _for_ _i_ = 1 _, . . .,_ 7 _,_ _are_ _linearly_ _independent_
_over_ **C** ( _y_ ) _._


_Proof._ We proceed exactly as in the proof of Lemma 12.1.1. Namely, using a
monodromy argument we replace _G_ ( _y_ ) by _G_ ( _y_ ) and then with ∆= _G_ ( _y_ ) _−_ _G_ ( _y_ )

[�] [�]
we reduce to having to show that a certain combination of derivatives and integrals
of ∆only are linearly independent. However, ∆will now be a homogenous solution
to the ODE _L_ = 0, and so it suffices to consider the case ∆( _y_ ) = _GA_ ( _y_ ). As in the
proof of Lemma 12.1.1, we are reduced to an equation of the form



1



_i_ = _−_ 4



3



_i_ =0



_bi_ ( _y_ ) _G_ [(] _A_ _[i]_ [)][(] _[y]_ [)] _[.]_ (14.3.2)



_ai_




_GA_ ( _y_ ) _y_ _[i]_ _dy_ =



which we analyze by considering the local expansions at the singular points of _L_
described in Proposition 14.1.11.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 185


Here the roots of _R_ 4( _y_ ) are genuine singularities of the ODE, whereas the roots
of _R_ 10( _y_ ) are not. Now, writing



_b_ 3( _y_ ) =



_∞_



_i_ = _N_



_ri_ ( _y −_ _α_ ) _[i]_ _,_



with _N_ = _Nα_ and _ri_ = _ri,α_, just as in the proof of Lemma 12.1.1, we have:



_b_ _[′]_ 3 [(] _[y]_ [) +] _[ b]_ [2][(] _[y]_ [)] _[ −]_ _[c]_ [3][(] _[y]_ [)] [0] _[,]_

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]

_b_ _[′]_ 2 [(] _[y]_ [) +] _[ b]_ [1][(] _[y]_ [)] _[ −]_ _[c]_ [2][(] _[y]_ [)] [0] _[,]_

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]

_b_ _[′]_ 1 [(] _[y]_ [) +] _[ b]_ [0][(] _[y]_ [)] _[ −]_ _[c]_ [1][(] _[y]_ [)] [0] _[,]_

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]



(14.3.3)



_b_ _[′]_ 0 [(] _[y]_ [)] _[ −]_ _[c]_ [0][(] _[y]_ [)]

_c_ 4( _y_ ) _[b]_ [3][(] _[y]_ [) =]



1



_i_ = _−_ 4



_aiy_ _[i]_ _,_



and inductively solving for _bi_ ( _y_ ) the last equality in equation (14.3.3) around various _α_ is as follows:


(1) If _α_ = 0, the last equality becomes:



1



_i_ = _−_ 4



_aiy_ _[i]_ = _[−]_ [1]

4 [(3] _[ −]_ _[N]_ [)][2][(5] _[ −]_ [2] _[N]_ [)][2] _[r][N]_ _[y][N]_ _[−]_ [4][ +] _[ . . .]_



_aiy_ _[i]_ = _[−]_ [1]



(2) If _α_ = 4, it becomes:



1



_i_ = _−_ 4



_aiy_ _[i]_ = _[−]_ [1]

4 [(3] _[ −]_ _[N]_ [)(2] _[ −]_ _[N]_ [)(5] _[ −]_ [2] _[N]_ [)(3] _[ −]_ [2] _[N]_ [)] _[r][N]_ [(] _[y][ −]_ [4)] _[N]_ _[−]_ [4][ +] _[ . . .]_



_aiy_ _[i]_ = _[−]_ [1]



(3) If _α_ is a root _β_ of _R_ 4( _y_ ), the last equality becomes:



1

- _aiy_ _[i]_ = _−_ (3 _−_ _N_ ) [2] (2 _−_ _N_ )(1 _−_ _N_ ) _rN_ ( _zy −_ _α_ ) _[N]_ _[−]_ [4] + _. . ._


_i_ = _−_ 4



(4) If _α_ is a root _γ_ of _R_ 10( _y_ ),



1



_i_ = _−_ 4



_aiy_ _[i]_ = (3 _−_ _N_ )(2 _−_ _N_ )(1 _−_ _N_ )(1 + _N_ ) _rN_ ( _y −_ _α_ ) _[N]_ _[−]_ [4] + _. . ._



_∞_

(5) At _α →∞_, with _b_ 3( _y_ ) = _y_ _[N]_ 

_i_ = _N_



_riy_ _[−][i]_, we have



1

- _aiy_ _[i]_ = _−_ (5 _−_ _N_ )(4 _−_ _N_ ) [2] (3 _−_ _N_ ) _rN_ _z_ _[N]_ _[−]_ [4] _rN_ _y_ _[N]_ _[−]_ [4] + _. . ._


_i_ = _−_ 4



From these we deduce that:



_N_ 0 _≥_ 0
_N_ 4 _≥_ 2

_Nβ_ _≥_ 1

_Nγ_ _≥−_ 1

_N∞_ _≤_ 5 _._



(14.3.4)


186 F. CALEGARI, V. DIMITROV, AND Y. TANG


This allows us to write:



Hence we may write



_b_ 3( _y_ ) = [(] _[y][ −]_ [4)][2] _[R]_ [4][(] _[y]_ [)] _Q_ ( _y_ ) _,_ (14.3.5)

_R_ 10( _y_ )


_Q_ ( _y_ ) = _q_ 0 + _q_ 1 _y_ + _q_ 2 _y_ [2] + _. . . q_ 9 _y_ [9] _._



We find that, as a ratio of polynomials in _y_, we have



1



_i_ = _−_ 4



_S_ 42( _y_ )
_aiy_ _[i]_ = (14.3.6)
_y_ [4] _R_ 10 [4] [(] _[y]_ [)]



for a polynomial _S_ 42( _y_ ) _∈_ **Q** ( _a, b, y_ ) of degree 42. Note for degree reasons, this
already implies that _a_ 1 = _a_ 0 = _a−_ 1 = 0), Now solving for _q_ 0 _, . . ., q_ 9 in order to
account for a single factor of _R_ 10( _y_ ), we obtain a system of 10 linear equations in 10
unknowns. If we take the corresponding determinant of the matrix, we obtain a
(symmetric) polynomial in _a_ and _b_ of the form:


( _a −_ _b_ ) [98] _a_ [4] _b_ [4] ( _a_ + _b_ ) [12] (1 + 4 _a_ [2] _−_ 4 _ab_ ) [2] (1 + 4 _b_ [2] _−_ 4 _ab_ )( _−_ 3 + 4 _a_ [2] _−_ 4 _ab_ + 4 _b_ [2] ) [2]


(9 + 16 _a_ [2] _−_ 40 _ab_ + 16 _b_ [2] ) [2] ( _−_ 45 + 80 _a_ [2] _−_ 128 _ab_ + 80 _b_ [2] ) [2]


Φ4( _a, b_ )Φ6( _a, b_ )Φ14( _a, b_ )Φ26( _a, b_ )Φ79( _a, b_ ) _._

But each of these irreducibles factor is also a factor of


∆ _yR_ 10( _y_ )Res _y_ ( _R_ 10( _y_ ) _R_ 4( _y_ ))Res _y_ ( _R_ 10( _y_ ) _, y_ ( _y −_ 4)) _,_


which under our assumptions do not vanish by Lemmas 14.2.4 and 14.2.6 respectively. Hence the determinant is non-zero, which means that the _qi_ = 0, but then
all the _ai_ are zero, and there are no linear relationships, as claimed. 

14.4. **Location** **of** **the** **singularities.** As noted in Proposition 14.1.11, the singularities of _L_ in the _Y_ 0(2) domain away from 0 _,_ 4 _, ∞_ are located at the points _ya±,b±_
of Definition 14.1.10, given by the _y_ := _x_ [2] _/_ ( _x −_ 1) = _x_ + _x/_ ( _x −_ 1) images of




- _b ±_




~~�~~ _b_ [2] _−_ 1 _._



_x_ =




_a ±_




- - _a_ [2] _−_ 1 _b ±_



Let us assume that _ε <_ 10 _[−]_ [6], and that
_m_

_< ε._

��� _n_ _[−]_ [1] ���



If _m_ and _n_ are distinct integers, then 1 _≤|m_ _−_ _n|_ _<_ _|n|ε_, so _|m|, |n|_ _≥_ _ε_ _[−]_ [1] .
Let _a_ = 2 _m_ + 1 and _b_ = 2 _n_ + 1. An elementary computation shows that, if _η_ =

_√_ _√_

( _a_ + _a_ [2] _−_ 1)( _b −_ _b_ [2] _−_ 1), that



_√_



_a_ [2] _−_ 1)( _b −_



_b_ [2] _−_ 1), that



_√_



_η_
_η_ +
���� _η −_ 1



_√_



1

_>_
���� _ε_ _[.]_



On the other hand, if _ξ_ = ( _a −_ _a_ [2] _−_ 1)( _b −_ _b_ [2] _−_ 1), and if _a ≥_ _b_, then _ξ_ _< ε_ [2] _/_ 4,

and
_ξ_ _ε_ 4
_ξ_ + _≤_
���� _ξ −_ 1 ���� 16 _[.]_



_√_



On the other hand, if _ξ_ = ( _a −_



_a_ [2] _−_ 1)( _b −_



_ε_ 4
_≤_
���� 16



16 _[.]_



Moreover, _ξ_ _[−]_ [1] _>_ 4 _/ε_ [2], and



_ξ−_ 1 + _ξ_ _[−]_ [1]
���� _ξ_ _[−]_ [1] _−_ 1



_ξ−_ 1 + _ξ_ _[−]_ [1]
���� _ξ_ _[−]_ [1]



16

_>_ [1]
���� _ε_ [2] _[>]_ _ε_ _[.]_



16

_>_ [1]
���� _ε_ [2] _[>]_ _ε_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 187


It follows that the singularities of _L_ are all contained either within the disc


_D_ (0 _, ε_ [4] _/_ 16) = _D_ (0 _,_ 10 _[−]_ [12] 2 _[−]_ [4] ) _,_


or outside the disc

_D_ (0 _, ε_ _[−]_ [1] ) = _D_ (0 _,_ 10 [6] ) _._


14.5. **The** **proof** **of** **Theorem** **C.** The overall argument is entirely similar to § 13.
A putative **Z** -linear dependency (14.1.7) with odd integers _a, b ∈_ **Z** ∖ _{±_ 1 _}_ reduces
to the general **Z** -linear dependency




  2 _ra_ log 1 + [1]
_m_




+ 2 _rb_ log




1 + [1]
_m_




+ _rab_ log




1 + [1]
_m_




log




1 + [1]
_n_




= 4 _r_ 0 _,_



writing _a_ = 2 _m_ + 1 _, b_ = 2 _n_ + 1. We want to prove that there is no such relation
if 0 _< |_ 1 _−m/n| <_ 10 _[−]_ [6], and we argue for the contradiction. By Proposition 14.1.11,
the supposed relation produces a _G_ -function with unlikely analytic and arithmetic
properties, including denominator type [1 _, . . .,_ 2 _n_ ] [2], which Lemma 14.3.1 promotes
to some further associated functions, giving with § 10 a totality of 17 functions of
type _n_ [1 _, . . .,_ 2 _n_ ] [2] and linearly independent over **Q** ( _y_ ). We are now in a position to
reject by this _G_ -function an application of either one among Theorems 6.0.2, 7.0.1,
or 7.1.13.

All these theorems are to be used after changing the letter _x_ of their respective
statements to the symmetrization letter _y_ := _x_ [2] _/_ ( _x −_ 1), and with the following
ordered list _{fi}_ [17] _i_ =1 [of] [17] [functions] [in] [Lemma] [14.3.1][:]

_B_ 1( _y_ ) _,_ _B_ 2( _y_ ) _,_ _B_ 3( _y_ ); _B_ 4( _y_ ) _,_ _B_ 5( _y_ ) _,_ _G_ ( _y_ ) _,_ _G_ _[′]_ ( _y_ ) _,_ _G_ _[′′]_ ( _y_ ) _,_ _G_ _[′′′]_ ( _y_ );




- - _G_ ( _y_ ) _−_ _G_ (0)
_G_ ( _y_ ) _dy,_ _dy,_

_y_



_B_ 6( _y_ ) _,_ _B_ 7( _y_ ) _,_




_yG_ ( _y_ ) _dy,_




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y_
_dy,_
_y_ [2]




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y −_ _G′′_ (0) _y_ 2 [2] _dy,_

_y_ [3]



_y_ [2] _[y]_ [3]

2 _[−]_ _[G][′′′]_ [(0)] 6




- _G_ ( _y_ ) _−_ _G_ (0) _−_ _G′_ (0) _y −_ _G′′_ (0) _y_ [2]



2 6 _dy._

_y_ [4]



See (10.1.2), (10.1.4), and (10.2.1) for the functions _B_ 1 _, . . ., B_ 7, and Definition 14.1.9
for the function _G_ (which in the end will not exist). The principal denominator
types for this ordered list of functions forms the 17 _×_ 2 array



�t
_,_



**b** :=




- 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
0 0 0 2 2 2 2 2 2 2 2 2 2 2 2 2 2



and the added integrations vector is


**e** := (0 _,_ 0 _,_ 1; 0 _,_ 0 _,_ 0 _,_ 0 _,_ 0 _,_ 0; 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1 _,_ 1) _._


For the ambient analytic map _φ_ _∈O_ ( **D** ) we now select _φ_ := _h_ _◦_ _ψ_, where

- yet again - _h_ is the _Y_ 0(2) hauptmodul written in the _τ_ = _i∞_ cusp-flling
coordinate _q_ = _e_ [2] _[πiτ]_ on the disc by the power series formula (9.0.1), and _ψ_ : **D** _→_
**D** is the holomorphic mapping from § A.6. Corollary 9.0.19 now applies with
Proposition 14.1.11, taking Σ [0] _Y_ 0(2) [:=] _[ {][y][a][−][,b][−]_ _[}]_ [ to be the] _[ y]_ [:=] _[ x]_ [+] _[w]_ [(] _[x]_ [) =] _[ x]_ [2] _[/]_ [(] _[x]_ _[−]_ [1)]


188 F. CALEGARI, V. DIMITROV, AND Y. TANG


Figure 14.5.1. The _ξ_ _∈_ [1 _._ 5 _,_ 2] fragment of the graph of
(2 _/_ 17 [2] )(9 _ξ_ + _Iξ_ [17][(] _[ξ]_ [)),] [displaying] [the] [interval] _[ξ]_ _[∈]_ [[1] _[.]_ [7] _[,]_ [ 1] _[.]_ [78]] [being]

contained in the range of minimizer.


image of




- _b_ [2] _−_ 1)



Σ [0] _Y_ (2) [:=]


=




( _a −_




- 1

~~_√_~~

(2 _n_ + 1 + 2 _n_ [2] + _n_ )(2




_a_ [2] _−_ 1)( _b −_



_n_ [2] + _n_ )(2 _m_ + 1 + 2



~~_√_~~



~~_√_~~



_m_ [2] + _m_ )




;



and Σ [1] _Y_ 0(2) [:=] _[∅]_ [,] _[U][Y]_ 0 [(2)] [:=] _[D]_ [(0] _[,]_ [ 1] _[/]_ [100),] [and] [of] [course,] _[φ][Y]_ 0 [(2)] [:=] _[φ]_ [=] _[h][ ◦]_ _[ψ]_ [.] [Thus]

the analyticity conditions for our holonomy bounds are satisfied.

For the denominator rates, the previous calculation now modifies to



_τ_ _[♭]_ ( **b** ) = [1] _[ ·]_ [ 0 + (3 + 5)] _[ ·]_ [ 2 + (7 + 9 + 11 + 13 +] _[ . . .]_ [ + 33)] _[ ·]_ [ 4]



(14.5.2)
289 _[,]_




_[ . . .]_ [ + 33)] _[ ·]_ [ 4]

= [1136]
17 [2] 289



and, from Figure 14.5.1 which reveals _ξ_ _∈_ [1 _._ 7 _,_ 1 _._ 78] to be contained by the minimizing interval,



_m_



_i_ =1



_ei_ +







2
_τ_ _[♯]_ ( **e** ) = min
_m_ [2] _ξ∈_ [0 _,m_ ]





_ξ_




max
1 _≤i≤m_ _[e][i]_




_I_ _[m]_



_ξ_ [(] _[ξ]_ [)]



�9 _ξ_ + _Iξ_ [17][(] _[ξ]_ [)] ��



(14.5.3)



= min
_ξ∈_ [0 _,_ 17]



�(2 _/_ 17 [2] )



= (2 _/_ 17 [2] )


Hence this time we obtain




- 9 _·_ 7 _/_ 4 + _I_ 7 [17] _/_ 4 [(7] _[/]_ [4)] = [78419]

242760 _[.]_



_τ_ ( **b** ; **e** ) = _τ_ _[♭]_ ( **b** ) + _τ_ _[♯]_ ( **e** )

(14.5.4)

= [1136] [78419] [1032659]

289 [+] 242760 [=] 242760 [= 4] _[.]_ [2538] _[ . . .,]_

arriving at the number [1032659] 242760 [in] [(][A.6.2][).]

We can once again conclude the proof by deriving a contradiction of the form
_m <_ 17. Just as in the proof of Theorem A, this can be done in a number of ways.
For example: applying Theorem 7.0.1, we obtain the upper bound _m_ _≤_ 16 _._ 2 as
computed in (A.6.2). 

THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 189


15. Complements and further questions


We close our paper with a discussion on some further open problems naturally
posed by our method. But first, we discuss more closely the relationship between
some of our results and more established methods.


15.1. **Comparison to the Siegel–Bombieri–Chudnovsky theory.** Theorem C
is an irrationality result in two parameters (subject to certain archimedean constraints). In this section, we compare Theorem C to results previously available
through the general arithmetic theory of special values of _G_ -functions. We begin by recalling Siegel’s definition of a _G_ -function, fixing for this purpose a field
embedding **Q** _�→_ **C** :

**Definition** **15.1.1** ( _G_ -function) **.** A power series _f_ ( _x_ ) = [�] _n_ _[∞]_ =0 _[a][n][x][n]_ _[∈]_ **[Q]** [�] _[x]_ [�] [is] [a]

_G-function_ if it satisfies the following two properties:


(1) _f_ ( _x_ ) is holonomic: it satisfies an ODE with coefficients in **Q** [ _x_ ].
(2) Both _an_ and the denominators of the _an_ have moderate growth, namely,

the common denominator of _a_ 0 _, . . ., an_ grows at most exponentially in _n_,
and the largest Galois conjugate _an_ of _an_ _∈_ **Q** _�→_ **C** grows as most exponentially in _n_ .


From condition (1), it follows that _f_ ( _x_ ) _∈_ _K_ _x_ for some number field _K/_ **Q** .
As recalled in § 2.2, one expects ([FR17]) that for� such� an _f_ ( _x_ ), there should exist
_A ∈_ **N** _>_ 0, _b ∈_ **Q** _>_ 0, and _σ_ _∈_ **N** such that

_anA_ _[n]_ [+1] [1 _, . . ., bn_ ] _[σ]_ _∈OK_ _∀n ∈_ **N** _,_ (15.1.2)


and moreover this is known unconditionally under the (conjecturally unnecessary)
additional assumption that _f_ ( _x_ ) arises from geometry [And89, § V app.]. In any
case, all the holonomic functions in our paper do have denominators subsumed
by (15.1.2); they are manifestly _G_ -functions.

The basic paradigm of the arithmetic theory of _G_ -functions is captured by the
following theorem:

_G_ **Theorem** _-functions_ **15.1.3.** _with_ rational _For_ _anycoefficients,_ **Q** ( _x_ ) _-linearlythereindependentis_ _a_ _constantsetN_ 0 _f_ 1= _, . . ., fN_ 0( _fh_ ) _,∈effectively_ **Q** - _x_ - _of_
_computable_ _from_ _the_ _minimal_ _ODEs_ _of_ _all_ _the_ _fi,_ _such_ _that_ _the_ _set_

_{n ∈_ **Z** : the _fi_ (1 _/n_ ) are **Q** -linearly dependent or contain a divergent value _}_


_⊂_ [ _−N_ 0 _, N_ 0] _._

(15.1.4)


This result was envisioned in Siegel’s 1929 paper [Zan14, § VII] and proved,
in the degree of abstraction that we state here, by David and Gregory Chudnovsky [CC85a], after the groundbreaking works of Galoˇckin [Gal74] (who had
to assume the ‘factorials canceling property’ that reflects in the global nilpotence
of the integrable connection; a difficulty already noted by Siegel himself), and
Bombieri [Bom81] (who proved a general adelic theorem under the similar and ultimately equivalent condition — but by far easier to check than Galoˇckin’s — that the
linear differential system is ‘Fuchsian of arithmetic type’.) The Chudnovskys’ main
result [CC85a, Theorem III], [DGS94, Theorem VIII.1.5], [And89, § VI], [DV01]
was precisely the proof of the global nilpotence property for all irreducible ODEs
that possess at least one _G_ -series formal solution.


190 F. CALEGARI, V. DIMITROV, AND Y. TANG



**Remark** **15.1.5.** In line with the discussion in § 3.3.3, the quantitative results on
Siegel’s program are, of course, stronger and more general than this quintessential form extracted from the works of Galoˇckin, Bombieri, and the Chudnovskys.
See Bombieri’s Main Theorem [39] in [Bom81, page 49], and [CC85a, Theorems I
and II], [D`eb86, § 1.2 Th´eor`eme Principal], [And89, § VII] for other treatments
with closely related results. A great picture of the pre-1997 state of the subject
is in [PS98, ch. 5 § 7]. For a more recent survey we refer to [Riv19, § 5.6], as
well as to [FR18] for further developments. Many of the standard relaxations, such
as the admission of the apparently more general special arguments _x_ = _a/n_ _∈_ **Q**

_√_

with _|a/n| < c_ 1 exp - _−c_ 2 log _n ·_ log log _n_ �, can be subsumed into the form (15.1.4)



with _|a/n| < c_ 1 exp - _−c_ 2 log _n ·_ log log _n_ �, can be subsumed into the form (15.1.4)

upon making explicit the dependence of _N_ 0 on the differential operator following [Bom81]. But (15.1.4) is also a form that directly connects to integral points
on affine algebraic curves, and also to our framework in particular cases § 15.2. We
comment on the former connection in our next paragraph.

While Bombieri’s general inequality is given in an adelic form over an arbitrary
number field, the condition in Theorem 15.1.3 on rational coefficients is of a fundamentally arithmetic nature, and it is crucial for the effectivity clause on _N_ 0.
If for instance in the _{f_ 1 _, . . ., fh}_ := _{_ 1 _, f_ _}_ case one wants to handle algebraic
number coefficients _f_ _∈_ **Q** _x_ like in Remark 8.2.42, the Siegel–Shidlovsky-style
proof logic in [CC85a, § 7]� based� on symmetric powers mandates that the hypothesis _f_ ( _x_ ) _∈/_ **Q** ( _x_ ) (non-rational functions) would need to be strengthened
to _f_ ( _x_ ) _∈/_ **Q** ( _x_ ) (transcendental functions). And indeed, Siegel’s finiteness theorem on the integral points of non-rational affine algebraic curves has, to this day,
not been resolved with an effective upper bound on the heights of the solutions [40],
but it can be shown to be equivalent to the _f_ ( _x_ ) _∈_ **Q** ( _x_ ), _{f_ 1 _, . . ., fh}_ = _{_ 1 _, f_ _}_ case
of the statement (15.1.4) _with_ _the_ _assumption_ _f_ _∈_ **Q** _x_ (of rational coefficients)
_relaxed_ _to_ _f_ _∈_ **Q** _x_ (coefficients from a number field).� �Hence, a statement such
as (15.1.4) is a wide� - open question for the case of algebraic power series with coefficients from a number field other than **Q** or an imaginary quadratic field. The
rational coefficients case handled by Theorem 15.1.3 reduces, in the algebraic case of
_f_ ( _x_ ) _∈_ **Q** ( _x_ ) _∩_ **Q** _x_, to Bombieri’s extension [BG06, Theorem 9.6.6], [Bom83, § IV],

[D`eb85] of the classical� - _Runge_ _theorem_ : an effective resolution in ( _x, y_ ) _∈_ **Z** _×_ **Q** of
an irreducible bivariate Diophantine equation _F_ ( _x, y_ ) = 0 over **Q** when the highestorder homogeneous part of _F_ ( _x, y_ ) is not proportional to a power of an irreducible
polynomial over **Q** . (More intrinsically, under the _Runge_ _splitting_ _condition_ : the
“divisor at infinity” used to give meaning to the integral points problem does not
consist of a single Galois orbit of algebraic points on the algebraic curve. As is
apparent from the explicit form of Bombieri’s inequality [Bom81, page 49], the condition is arithmetic in nature and cannot be attained by extending to a number
field; see [BG06, Equation (9.26)] for the general form of Runge’s condition over
the ring _OK,S_ of _S_ -integers of a number field _K_ .) _△_




- _−c_ 2



_√_
log _n ·_ log log _n_



39Noting Andr´e’s remark [And89, page 79] that a scalar coefficient ’2’ should be added in front
of the summation over _ζ_ _∈_ sing0( _L_ ) in the term _c_ 24 in Bombieri’s Main Theorem.

40This is exactly the content of Hilbert’s Tenth problem for the case of Diophantine equations
in two variables.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 191


In these optics, our Theorem C may be considered as an ( _x, y_ ) = (1 _/n,_ 1 _/m_ )
special values analog for the particular _bivariate_ _G_ -function


_F_ ( _x, y_ ) := log(1 _−_ _x_ ) log(1 _−_ _y_ ) _._ (15.1.6)


At least some basic results [Gal74, Gal75, Gal96, Hat98, Lys18] of this type are,
of course, contained by the single variable Theorem 15.1.3, for instance one can
evaluate the univariate _G_ -function _f_ ( _x_ ) = log(1 _−x_ ) log(1+ _x_ ) at the point _x_ = 1 _/n_ .
Already on an example as simple as this, the threshold term _N_ 0 arising from the
general theory is extremely big; it is estimated in [Hat98] to be on the order of _e_ [170]

in this example. As far as we are aware, the record-lowest threshold on which
the irrationality log(1 _−_ 1 _/n_ ) log(1 + 1 _/n_ ) _∈/_ **Q** has been proved is Lysov’s _n_ _≥_ 33
in [Lys18], by explicit (special!) Hermite–Pad´e constructions. In this section, we
investigate the scope of the general _G_ -function methods on our Theorem C.


15.1.7. _The_ _scope_ _of_ _the_ _single_ _variable_ _theory._ To apply the single variable theory,
we should treat _k_ := _m −_ _n_ as a parameter, and consider the _G_ -function




_∈_ **Q** _x_ ; _k_ := _m −_ _n ∈_ **Z** _,_ (15.1.8)

    -    


_f_ ( _x_ ) := log(1 _−_ _x_ ) log




- _x_
1 _−_
1 + _kx_



whose value at _x_ = 1 _/n_ gives the desired product of two logarithms:


_f_ (1 _/n_ ) = log(1 _−_ 1 _/n_ ) log(1 _−_ 1 _/m_ ) = _F_ (1 _/n,_ 1 _/m_ ) _._


For notational simplicity alone, we shall only be concerned here with the irrationality of the product log(1 _−_ 1 _/n_ ) log(1 _−_ 1 _/m_ ), and not with its linear independence
from the individual factors; this, of course, suffices for demonstrating the limitations of the general arithmetic theory of special values of _G_ -functions. Thus we
apply Theorem 15.1.3 with _{f_ 1 _, . . ., fh}_ := _{_ 1 _, f_ _}_ . Then we need to quantify the
_N_ 0 = _N_ 0( _k_ ) = _N_ 0( _m −_ _n_ ) in Theorem 15.1.3 as a function of _k_, that is essentially
of the height of the linear ODE.

We claim that log _N_ 0( _k_ ) _≍_ log _|k|_ for the minimal ODE of the function _fk_, by any
of methods from the references that we listed in Remark 15.1.5 on the general arithmetic _G_ -function theory. [41] Given this claim, the condition that guarantees _f_ (1 _/n_ ) _∈/_
**Q** from (15.1.4) becomes _|n| > |k|_ _[c]_ for some absolute constant _c ∈_ **R** _>_ 0, that is the
condition


_|_ 1 _−_ _m/n| < |k/n| < |n|_ [1] _[−]_ [1] _[/c]_ _._


This means that the cases of Theorem C that were implicitly known through the
general _G_ -functions theory are all under a condition of the form


0 _< |_ 1 _−_ _m/n| ≪|n|_ _[−][κ]_ _,_ for some _κ ∈_ (0 _,_ 1) _,_


a condition necessary and sufficient for these general methods to apply; but a
condition significantly stronger than our 0 _< |_ 1 _−_ _m/n| <_ 10 _[−]_ [6] .


41We omit the details, but the enterprising reader can find them in the latex source code for
this paper available on the arXiv.


192 F. CALEGARI, V. DIMITROV, AND Y. TANG


15.1.9. _Multivariable_ _G-function_ _theory._ The arithmetic theory of multivariable _G_ functions is still in its infancy; we refer to [AB97] for the geometric foundations,
and to [Nag97] (for dimension two) and [DV01] (for arbitrary dimension) for the
generalizations of the Chudnovskys’ fundamental theorem. It seems likely that a
two-dimensional version of Siegel’s approximating forms scheme § 3.3.1, as carried
out by Bombieri in [Bom81], might combine with standard nonvanishing methods [Dys47, Bom82] for Diophantine auxiliary constructions at a special point,
to give the irrationality _f_ (1 _/n,_ 1 _/m_ ) _∈/_ **Q** of the specializations of a bivariate _G_ function _f_ ( _x, y_ ) _∈_ **Q** _x, y_ ∖ **Q** ( _x, y_ ) at arguments of the form _x_ = 1 _/n, y_ = 1 _/m_,
where _n, m_ _∈_ **Z** ∖ _{_ 0� _}_ with� log _|n|_ _≫f_ 1 and log _|m|/_ log _|n|_ _≫f_ 1; to our knowledge, this kind of program has not as yet been worked out in the literature. The
range _|_ 1 _−_ _m/n| <_ 10 _[−]_ [6] that we obtained for (15.1.6) from the Ap´ery limits method
is entirely orthogonal to this!


15.1.10. _Avenues from Hermite–Pad´e constructions._ As explained in §§ 3.3.7, 3.3.13,
our proof in § 14 of Theorem C can be conceptually linked to the Hermite–Pad´e
approximants to the logarithm function, used with the Hadamard product construction § 14.1. While products of three or more logarithms appear unreachable
by our method here (by the numerology _e_ [3] _>_ 16), it could be worthwhile to attempt linear independence of more than a single pair of products of two logarithms,
starting from the simultaneous Hermite–Pad´e approximation theory with several
logarithms worked out explicitly in [RT86] and [DHKK22].

A more general scheme, such as we indicated on the most basic examples in § 3.3.3
and § 3.3.7, could be sought with forming the generating function of the special linear forms obtained from evaluating a regular sequence of functional Hermite–Pad´e
approximants to a basic function. Beukers [Beu81, Beu84], using polylogarithms,
and Pr´evost [Pr´e96], having _ζ_ (3 _,_ 1 + 1 _/y_ ) for the basic function to be evaluated
at the points of the form _y_ = 1 _/n_, each were able to interpret the Ap´ery sequences inside such a scheme. The former type was vastly generalized by Fischler
and Rivoal [FR03]. It could be interesting to find a similar interpretation with
simultaneous Hermite–Pad´e approximants for the simultaneous linear forms in _ζ_ (2)
and _L_ (2 _, χ−_ 3) that we exploited in § 11. We note however that such generating
function procedures far from always give rise to _G_ -functions, even if the starting
function for the Hermite–Pad´e approximation is algebraic [BC97b]; for the Pr´evost
type, some non-examples related to zeta values are in [PR21, § 8].

Two other subjects that we have omitted here (in part, for reasons of space)
are applications to non-rational algebraic arguments for the two logarithms, as well
as _p_ -adic logarithms. Another reason for omitting the later application is that, in
this paper, we have emphasized the archimedean place as special when it comes to
overconvergence. In [CDT24], we plan to write our holonomicity bound in a more
general Arakelov adelic form over a global field.

Finally, speaking more broadly of holonomic explicit constructions by any method,
we remark that in many of the more intricate ones in the literature - such as in
Zudilin’s work [Zud14] on simultaneous approximation to _ζ_ (2) and _ζ_ (3), and in
Brown and Zudilin’s work [BZ22] on _ζ_ (5) — progress towards a not-yet-attained irrationality goal is measured by setting up a complex set of parameters to maximize


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 193




           -           
the _worthiness_ _exponent_ lim sup _−_ [log] _[ |]_ log _[η][−]_ _q_ _[p/q][|]_ . The latter is very far from faith
fully measuring worthiness as a potential for applying in our framework of rational
holonomy bounds.



the _worthiness_ _exponent_ lim sup





_−_ [log] _[ |][η][−][p/q][|]_



log _q_



15.2. **Integral** **holonomic** **modules.** Although _N_ 0 in Theorem 15.1.3 is effective,
it is a wide open [42] problem to precisely (in principle) determine the left-hand side set
in (15.1.4). Moreover, as we have seen with a case as simple as [Hat98], the bound
on _N_ 0 in the general property (15.1.4) is, in practice, very big. Our findings with

the **Q** - _x,_ 1 _−_ 1 _x_ �-integrality refinements in §§ 2.7, 2.8, see especially Remarks 2.7.6

and 2.8.2, seem to point towards a completely different approach to those of the
cases of (15.1.4) whose holonomicity is recognized by Andr´e’s arithmetic criterion
(Corollary 2.6.1). Our inspiration for hoping to reverse the proof logic in Remark 2.7.6 for the purpose of applying to similar other potential linear independence
setups — many of them unproved conjectures — stems from the ideas of B´ezivin and
Robba [BR89] which they used for reproving the Hermite–Lindemann–Weierstrass
theorem as an application of Bertrandias’s arithmetic rationality criterion [Ami75,
Th´eor`eme 5.4.6] (see also [BBR90] for a historical dissection of that proof); and,
ultimately, the refinement of those ideas at the hands of Andr´e [And00a, And00b]
and Beukers [Beu06], using the Chudnovskys’s theorem and the Fourier–Laplace
duality between _E_ - and _G_ -functions, to reprove (and further refine) the qualitative
Siegel–Shidlovsky theorem on special values of _E_ -functions.

Let _∂_ := _x ·_ ( _d/dx_ ) be the multiplicatively invariant derivation. Consider (for
simplicity here) an _´etale_ [43] holomorphic mapping _φ_ : **D** _→_ **C** taking _φ_ (0) = 0, and
a vector **b** := ( _b_ 1 _, . . ., br_ ) _∈_ [0 _, ∞_ ) _[r]_ with _|φ_ _[′]_ (0) _|_ _>_ _e_ _[b]_ [1][+] _[···]_ [+] _[b][r]_ . Consider the set _D_
comprised of the formal power series of the shape



_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

- _r_ _an_ _∈_ **Z** _∀n ∈_ **N** (15.2.1)
_h_ =1 [[1] _[, . . ., b][i][ ·][ n]_ []] _[,]_



such that _φ_ _[∗]_ _f_ _∈O_ ( **D** ) is a holomorphic function on the disc. This is a module
over the noncommutative ring **Z** [ _x, ∂_ ]: the derivation _∂_ acts on the monomials
by _∂_ ( _x_ _[n]_ ) = _nx_ _[n]_, which preserves the integrality type in (15.2.1), while the chain
rule with the ´etaleness of _φ_ show that if _f_ ( _φ_ ( _z_ )) is holomorphic, so also is


_φ_ ( _z_ )

[=] _[ φ]_ [(] _[z]_ [)] _[f][ ′]_ [(] _[φ]_ [(] _[z]_ [)) = (] _[∂f]_ [)(] _[φ]_ [(] _[z]_ [))] _[.]_
_φ_ _[′]_ ( _z_ ) [(] _[f]_ [(] _[φ]_ [(] _[z]_ [)))] _[′]_


By construction, the **Z** [ _x, ∂_ ]-module _D_ is embedded as a submodule of the ring **Q** _x_ .
Within this ambient ring, _D_ contains the subring comprised of the _α_ _∈_ **Z** - _x_ 
                                           -                                            with _φ_ _[∗]_ _α_ _∈O_ ( **D** ). Let us denote this ring by _O_ ( _V_ [�] ), for reasons related to [BC22]
and our Remark 7.3.2, in which this ring is the ring of regular functions on the
formal-analytic [44] arithmetic surface we denoted _V_ := _V_ ( _φ_ ). Then _D_ is a module

[�] [�]
over the ring _O_ ( _V_ [�] ). By Corollary 2.6.1, the field of fractions Frac( _O_ ( _V_ [�] )) is a finite


computer42Oncesearchagain, istheatexceptionleast in theoryis the algebraicenough tocasefinish _fi_ ( _x_ off) _∈_ this **Q** ( _x_ problem) _∩_ **Q** - _x_ �in, infinitewhichcomputationalcase a finite
time.

43In other words: the derivative _φ′_ is nowhere vanishing on **D** .
44If _φ_ extends to a holomorphic function on some open neighborhood of the closed disc **D**,
to match the convention in [BC22]. For applying the finiteness theorem [BC22, Theorem 9.1.1],
this is not a restriction upon considering _φ_ ( _z_ ) := _φ_ ((1 _−_ _ε_ ) _z_ ) with an _ε_ _>_ 0 small enough to still

                 have _|φ_ _[′]_ (0) _| > e_ _[b]_ [1][+] _[···]_ [+] _[b][r]_ _≥_ 1.

   

194 F. CALEGARI, V. DIMITROV, AND Y. TANG


field extension of **Q** ( _x_ ), and _D⊗O_ ( _V_ �) Frac( _O_ ( _V_ [�] )) is a finite-dimensional vector space
over that field. Since furthermore _D_ is preserved by the derivation _∂_, there is a
finite and Gal( **Q** _/_ **Q** )-stable set of complex algebraic points Σ _⊂_ **Q** _�→_ **C** such that
all elements of _D_ _⊗O_ ( _V_ �) Frac( _O_ ( _V_ [�] )) (and, _a_ _fortiori_, all elements of Frac( _O_ ( _V_ [�] )))
continue analytically as _meromorphic_ functions along all paths in **C** ∖ Σ.

However, Bost and Charles proved a deeper finiteness theorem [BC22, Theorem 9.1.1]: the ring _O_ ( _V_ [�] ) is a finitely generated **Z** -algebra. Moreover, their proof
leads in principle to an effective algorithm for listing a finite set of generating
elements for this **Z** -algebra. On the other hand, as shown by Remark 2.7.5 on
the example **b** = (1) and _φ_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2], where _O_ ( _V_ [�] ) = **Z** [ _x,_ 1 _/_ (1 _−_ _x_ )],
the _O_ ( _V_ [�] )-module _D_ is in general infinite. We hence tensor it with **Q** and consider _D_ **Q** := _D ⊗_ **Z** **Q**, which is a torsion-free module over _O_ ( _V_ [�] **Q** ) := _O_ ( _V_ [�] ) _⊗_ **Z** **Q** .
The latter [45] ring is a finitely generated **Q** -algebra but also, being of Krull dimension one and integrally closed in its fraction field, it has the added simplicity of
being a Dedekind domain. A module over a Dedekind domain is finite and torsion
free if and only if it is locally free of finite rank, if and only if it is projective and
_generically_ _finite_ (where the latter means the finite-dimensionality of the induced
vector space over the field of fractions). The content of Theorem 2.7.2 is that, in
the previous example of **b** = (1) and _φ_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2], the _O_ ( _V_ [�] **Q** )-module _D_ **Q** is
free of rank 2 with basis _{_ 1 _,_ log(1 _−_ _x_ ) _}_ . However, the content of Remark 2.7.4 is
that, in the slightly modified example **b** = (1 + 1 _/_ 100) and _φ_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2] still
having _O_ ( _V_ [�] ) = **Z** [ _x,_ 1 _/_ (1 _−_ _x_ )] and _O_ ( _V_ [�] **Q** ) = **Q** [ _x,_ 1 _/_ (1 _−_ _x_ )], the _O_ ( _V_ [�] **Q** )-module
_D_ **Q** is infinite while the _O_ ( _V_ [�] **Q** )[1 _/x_ ]-module _D_ **Q** [1 _/x_ ] is once again free of rank 2
with basis _{_ 1 _,_ log(1 _−_ _x_ ) _}_ . Similar remarks apply to Theorem 2.8.4. In line with
these we could ask:


**Question** **15.2.2.** _Can_ _one_ _effectively_ _construct_ _an_ _h ∈O_ ( _V_ [�] ) ∖ _{_ 0 _}_ _so_ _that:_


( _⋆_ ) _The_ _module_ _D_ **Q** [1 _/h_ ] _is_ _locally_ _free_ _over_ _the_ _ring_ _O_ ( _V_ [�] **Q** )[1 _/h_ ]?


_Are_ _there_ _natural_ _verifiable_ _conditions_ _such_ _that_ _this_ _holds_ _even_ _with_ _h_ = _x?_


As remarked above, the rings _O_ ( _V_ [�] **Q** ) and their localizations are Dedekind domains, and hence, since the _O_ ( _V_ [�] **Q** )[1 _/h_ ]-module _D_ **Q** [1 _/h_ ] is torsion-free and generically finite, the local freeness in ( _⋆_ ) is equivalent to the module being finite, and also
to the module being projective. We will see why the insistence on effectivity is the
important point for deriving irrationality proofs on _x_ = 1 _/n_ special values of certain
functions from the holonomic module _D_ . The reason for such a connection is the
same as with the Andr´e–Beukers (qualitative) refinement [And00a, And00b, Beu06]
of the Siegel–Shidlovsky theorem being ultimately derived from a commutative algebra statement formally similar to ( _⋆_ ):


**Fact** **15.2.3.** _The_ _ring_ _of_ **E** _⊂_ **Q** _x_ _of_ _E-functions_ _with_ _rational_ _coefficients_ _gen-_
_erates_ _over_ _the_ _Laurent_ _polynomial_ - _ring_ - **Q** [ _x, x_ _[−]_ [1] ] _an_ _infinite_ _free_ **Q** [ _x, x_ _[−]_ [1] ] _-module_
**E** [1 _/x_ ] = **E** _⊗_ **Q** [ _x_ ] **Q** [ _x, x_ _[−]_ [1] ] _._

See [Beu06, Theorem 1.5] for the statement [46] and [Beu06, proof of Cor. 2.2] for
the mechanism. The inversion of _x_ here is also necessary, just as we saw with ( _⋆_ ) on


45This is a definition in our _ad_ _hoc_ notation here, which does not occur in [Bos20] or [BC22].
46A theorem of Kaplansky, see [Bos20, § 4.1.2], states that over a Dedekind domain any module
which is projective and countably generated, but is not finitely generated, is a free module. Hence


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 195


the example **b** = (1+1 _/_ 100) and _φ_ ( _z_ ) = 4 _z/_ (1+ _z_ ) [2] . In the setting of _E_ -functions,
take

_{_ ( _d/dx_ ) _[j]_ _{_ ( _e_ _[x]_ _−_ 1) _/x}_ : _j_ _∈_ **N** _}_

as an example. This set generates an infinite **Q** [ _x_ ]-module which localizes to a rank 2
free **Q** [ _x, x_ _[−]_ [1] ]-module with basis _{_ 1 _, e_ _[x]_ _}_ . The special role of _x_ = 0 in the Andr´e–
Beukers theory reflects the presence of transcendental _E_ -functions like _f_ ( _x_ ) = _e_ _[x]_

whose minimal ODE does not have 0 for singularity, but yet the special value _f_ (0) =
1 _∈_ **Q** is rational.
There is a similar formal mechanism to [BR89, And00b, Beu06] for deriving
linear independence proofs if Question 15.2.2 has a positive answer. Suppose _h_ _∈_
_O_ ( _V_ [�] ) ∖ _{_ 0 _}_ is such that the localized _O_ ( _V_ [�] **Q** )[1 _/h_ ]-module _D_ **Q** [1 _/h_ ] is locally free.
Assume now additionally that, as in § 2.9, there is a contractible open neighborhood
0 _∈_ Ω _⊂_ **D** to which _φ_ restricts as a univalent map, and such that _φ_ _[−]_ [1] (Σ) _⊂_
Ω. Consider _f_ ( _x_ ) _∈D_ **Q** and a finite, Gal( **Q** _/_ **Q** )-stable set of complex algebraic
points _Sf_ _⊂_ **Q** _�→_ **C** containing Σ, such that _f_ ( _x_ ) continues _holomorphically_ along
all paths in **C** ∖ _Sf_ . Assume furthermore that those various analytic continuations
end up taking on at least two distinct values at the point _x_ = 1 _/n_ .

Now suppose _n ∈_ **Z** ∖ _{_ 0 _}_ obeys the following restrictions:

(1) _φ_ _[−]_ [1] (1 _/n_ ) _⊂_ Ω;
(2) 1 _/n_ _∈/_ _Sf_ ;
(3) All analytic continuations of the element _h_ in **C** [1] ∖ Σ take nonzero values

at the point 1 _/n_ .
_Then_ _the_ _special_ [47] _value_ _f_ (1 _/n_ ) _satisfies_ _an_ _irrationality_ _property_ _as_ _in_ (15.1.4) _:_
_either_ _f_ (1 _/n_ ) _∈/_ **Q** _,_ _or_ _else_ _f_ (1 _/n_ ) _is_ _divergent._

The point is formally the same as in [Beu06]. There is a non-zero polynomial _Qf_ _∈_ **Z** [ _x_ ] ∖ _{_ 0 _}_ such that _{Qf_ = 0 _}_ = _Sf_ and _Qf_ ( _x_ ) _f_ ( _x_ ) continues _holo-_
_morphically_ along all paths in **C** ∖ Σ. If _f_ (1 _/n_ ) = _p/q_ were rational, the local
univalence property (1) in our setup from § 2.9 would apply to the function

_f_ �( _x_ ) := _Qf_ ( _x_ ) _[f]_ [(] _[x]_ [)] 1 _[ −]_ _−_ _[f]_ _nx_ [(1] _[/n]_ [)] _∈_ **Q**           - _x_           - _,_

with Σ [1] := _{s_ _∈_ Σ : _φ_ _[−]_ [1] ( _s_ ) = _∅}_ and Σ [0] := _{_ 1 _/n} ∪_ (Σ ∖ Σ [1] ) and Σ of Proposition 2.9.3 augmented by Σ _∪{_ 1 _/n}_, to derive that


           
_∂_ _[j]_ [ �] _f_ �( _x_ ) _∈D_ **Q** _,_ for all _j_ _∈_ **N** _._ (15.2.4)


The assumptions ( _⋆_ ), (2), and (3) imply that the functions (15.2.4) generate a
finite **C** ( _x_ )-module, as well as a finite **C** - 1 _−_ 1 _nx_ [�][-module.] Hence _L_ ( _f_ [�] ) = 0 for
some nonzero linear differential operator _L_ over **C** ( _x_ ) which is non-singular at

the point _x_ = 1 _/n_ . But this conflicts with our condition that _f_ has some analytic

[�]
continuation _F_, necessarily also a solution of the ODE _L_ ( _F_ ) = 0, such that _x_ = 1 _/n_

[�] [�]
is a meromorphic pole of _F_ ( _x_ ).

[�]


the **Q** [ _x, x_ _[−]_ [1] ]-freeness of **E** [1 _/x_ ] reduces to the freeness of all its finitely generated **Q** [ _x, x_ _[−]_ [1] ]submodules, that is to [Beu06, Theorem 1.5].

47This is meant as **Q** _x_ series evaluated at _x_ = 1 _/n_ ; hence the usual dichotomy with “either
irrational or divergent.” �We� can, however, say here the more precise conclusion of irrationality of
the value _f_ (1 _/n_ ) _∈_ **C**, well-defined by analytic continuation from _x_ = 0 staying within the univalent leaf Ω _⊃{_ 0 _,_ 1 _/n}_ . An inclusion into a Ball–Rivoal framework of special values beyond the disc
of convergence for certain _G_ -functions has been recently achieved by Fischler and Rivoal [FR21].


196 F. CALEGARI, V. DIMITROV, AND Y. TANG


This puts some prize on constructing an element _h ∈O_ ( _V_ [�] )∖ _{_ 0 _}_ for the finiteness
property ( _⋆_ ) in Question 15.2.2. As a simple example, if _h_ = 1 or even just _h_ = _x_
(analogously to the Andr´e–Beukers Fact 15.2.3 and the discussion preceding it) is
admissible for the bivalent map _φ_ ( _z_ ) = 8( _z_ + _z_ [3] ) _/_ (1 + _z_ ) [4] of Basic Remark 2.11.1
and the [1 _, . . ., n_ ] [2] denominator type ( **b** = (1 _,_ 1)), that by itself would suffice - in
lieu of the full Conjecture 2.8.1 in that context, which could be more difficult to embed Remark 2.8.2 into the above discussion, and conclude at one stroke the
irrationalities Li2(1 _/n_ ) _∈/_ **Q** for the remaining values _n_ _∈{−_ 4 _, −_ 3 _, −_ 2 _,_ 2 _,_ 3 _,_ 4 _,_ 5 _}_ .
Indeed, on this example, an easy computation (see, for example, [Rob68]) gives
_O_ ( _V_ [�] ) = **Z** [ _x,_ 1 _/_ (1 _−_ _x_ )] with Σ = _{_ 0 _,_ 1 _, ∞}_, and for Ωwe can take any open
neighborhood of ( _−_ 1 _,_ 1) in **D** that is small enough to have _φ_ _[−]_ [1] ( _φ_ (Ω)) = Ω.


15.3. **Quantitative** **aspects** **of** **linear** **independence.** As is usual [48] in transcendental number theory, our linear independence proofs in this paper can in principle
by promoted to quantitative lower bounds on the linear forms in the relevant periods. In this case, however, the transition is not straightforward and requires a
substantial amount of added work that we decided to not engage with in the present
paper. The discussion in § 3.3.3 points to a first methodological clue for making
such a transition. We plan to turn to this in a future work.


15.4. **The** **structure** **ring.** It would be interesting to clarify the scope of arithmetic characterization theorems of the kind of Theorem 2.7.2 (on log _x_ ) and Theorem 2.8.4 (on log [2] _x_ ), and of the more precise Conjecture 2.8.1 on the [1 _, . . ., n_ ] [2]

layer _G_ -functions on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ . One could for example ask how much of the
multiple polylogarithm ring § 10.3 may be captured in arithmetic algebraization
terms. The following question falls short of our methodology:


**Question** **15.4.1.** _Consider_ _H_ _to_ _be_ _the_ **Q** ( _x_ ) _-vector_ _space_ _generated_ _by_ _func-_
_tions_ _f_ ( _x_ ) _of_ _the_ _form_



_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** _∀n ∈_ **N** (15.4.2)

[1 _, . . ., n_ ] [3] _[∈]_ **[Q]** [�] _[x]_ [�] _[,]_



_arising_ _from_ _G-functions_ _of_ _geometric_ _origin_ _on_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}._ _Is_ _H_ _finite_ _dimen-_
_sional?_


The universal map _φ_ : **D** _→_ **C** ∖ _{_ 1 _}_ taking _φ_ (0) = 0 and satisfying _φ_ _[−]_ [1] (0) = _{_ 0 _}_
is _λ_ . Since 16 _<_ _e_ _[τ]_ = _e_ [3], our methods have nothing directly to say about
Question 15.4.1; we do not even have a guess as to what the answer might be.
(To contrast, for the denominator types - for example - [1 _, . . ., n_ ] [2] [1 _, . . ., n/_ 2]
or [�] _k_ [8] =1 [[1] _[, . . ., n/k]_ [],] [Corollary] [2.6.1] [proves] [that] [the] [corresponding] _[G]_ [-functions]

on **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ form a finite-dimensional space, although it is probably quite
difficult to determine these spaces, even conjecturally.)

We emphasize that the problem does not necessarily become any easier even
when _τ_ = 0; one can ask for which _α_ _∈_ **Q** the **Q** ( _x_ )-vector space generated by
_algebraic_ power series _f_ ( _x_ ) in **Z** _x_ on **P** [1] ∖ _{_ 0 _, α, ∞}_ is infinite. This space is finite
when _α >_ 1 _/_ 16, and infinite when� _α_ - = 1 _/_ 16, where one can construct such functions
by writing modular functions with integer coefficients (on congruence subgroups)
in terms of _x_ = _λ/_ 16. The main result of [CDT21] was to show that all such _f_ ( _x_ )


48 _Except_ for Andr´e’s _transcendance_ _sans_ _transcendance_ [And00a, And00b] applying the arithmetic theory of _G_ -functions to recover the Siegel–Shidlovsky theorem on _E_ -functions.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 197


arise in this way. But as soon as _α <_ 1 _/_ 16, we have no methods to understand this
problem, or even to determine whether there exists a single non-rational function
in _H_ . One can, however, leverage the _α_ = 1 _/_ 16 example to show that for certain
templates with _τ_ _>_ 0, the space of _G_ -functions is infinite dimensional.


**Proposition 15.4.3.** _Let H denote the_ **Q** ( _x_ ) _-vector space generated by functions f_ ( _x_ )
_of_ _the_ _form_



_f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** _∀n ∈_ **N** (15.4.4)

[1 _, . . .,_ 2 _n_ ] [2] _[∈]_ **[Q]** [�] _[x]_ [�] _[,]_



_arising_ _from_ _G-functions_ _of_ _geometric_ _origin_ _on_ **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}._ _Then_ _H_ _is_ _infinite_
_dimensional._

from _Proof._ theLetcusps. _g_ ( _q_ ) _∈_ Then, **Z** - _q_ - writingbe a modular function on _f_ ( _q_ ) as a function _X_ of0( _xN_ =) which is holomorphic away _λ/_ 16, we find that


_g_ ( _x_ ) _∈_ **Z** _x_

                        -                         
is an algebraic function on **P** [1] ∖ _{_ 0 _,_ 1 _/_ 16 _, ∞}_, and the space of such _g_ ( _x_ ) is infinite
dimensional over **Q** ( _x_ ) (by taking larger and larger _N_ ). Now let




=




- _x_ _[n]_
�2 _n_ �2 _[.]_
_n_



_h_ ( _x_ ) = 3 _F_ 2




- 1 1 1 _[x]_
1 _/_ 2 1 _/_ 2 [;] 16



The function _h_ ( _x_ ) has denominator type _τ_ = [1 _,_ 2 _,_ 3 _, . . .,_ 2 _n_ ] [2] and is a _G_ -function
of geometric origin over **P** [1] ∖ _{_ 0 _,_ 16 _, ∞}_ . Now the Hadamard products


_f_ ( _x_ ) = _g_ ( _x_ ) _⋆h_ ( _x_ )


lie in _H_ and also generate an infinite dimensional space over **Q** ( _x_ ). 

Note that the numerology in this case corresponds to _e_ [4] _>_ 16.


15.5. **Algorithmic** **Questions.** Given an ODE of geometric origin, one can generally always give a bound on the denominator type. However, determining the
precise growth of the denominators appears to be difficult in general. Two enlightening examples can be given as follows. In [Coo12], the following example is
considered. Let



�4
_,_



_x_ = _q_



_∞_





- (1 _−_ _q_ 7 _n_ )
(1 _−_ _q_ _[n]_ )



_n_ =1



which is a Hauptmodul for _X_ 0(7). There is a corresponding uniformizer for _X_ 0(7) [+]



as follows:



_x_
_y_ = 1 + 13 _x_ + 49 _x_ [2] _[.]_



If we now take the weight 2 Eisenstein series

_E_ = [7] _[E]_ [2][(] _[τ]_ [)] _[ −]_ _[E]_ [2][(7] _[τ]_ [)] = 1 + 4 _q_ + 12 _q_ [2] + 16 _q_ [3] + 28 _q_ [4] + _. . ._

1 _−_ 7


and then write it in terms of _y_, we get an order three ODE without singularities
on **P** [1] ∖ _{_ 0 _,_ 1 _/_ 27 _, −_ 1 _, ∞}_, given explicitly by _LHA_ ( _x_ ) = 0 with



_L_ = _x_ [2] (1 + _x_ )( _−_ 1 + 27 _x_ ) _[d]_ [3]




_[d]_ [3] _[d]_ [2]

_dx_ [3] [+ 3] _[x]_ [(] _[−]_ [1 + 39] _[x]_ [ + 54] _[x]_ [2][)] _dx_ [2]



_dx_ [2]



+ ( _−_ 1 + 86 _x_ + 186 _x_ [2] ) _[d]_

_dx_ [+ 4(1 + 6] _[x]_ [)] _[.]_


198 F. CALEGARI, V. DIMITROV, AND Y. TANG


If one considers the non-homogenous version _LH_ ( _x_ ) = _−_ 1, then there exists a
holomorphic solution _H_ ( _x_ ) which is overconvergent beyond the cusp 1 _/_ 27. This
solution is of modular origin, namely, there exists a weight 4 modular form whose
triple (Eichler) integral gives rise to _H_ ( _x_ ) _/HA_ ( _x_ ) written in terms of the parameter _q_ . What is unusual about this example is that the weight four form
is meromorphic rather than holomorphic; it has the form _h/E_ for the unique
Hecke eigenform _h_ _∈_ _S_ 6(Γ0(7) _,_ **Q** ), and so _h/E_ has poles away from the cusps.
But perhaps more surprisingly, the form _h/E_ is _magnetic_ in the sense of [BZ19];
that is, if _h/E_ = _anq_ _[n]_ then _n|an_ for all _n_ . As a consequence, the holomor
[�]
phic solution _H_ ( _x_ ), which from all appearances (and in light of the three integrations required to construct _H_ ( _x_ )) one should expect to have denominator
type _τ_ = [1 _,_ 2 _, . . ., n_ ] [3], actually has denominator type _τ_ = [1 _,_ 2 _, . . ., n_ ] [2] . This is
not at all apparent from the ODE, and it is not clear whether there is an algorithm to compute this _a_ _priori_ . As a curious consequence, it also means that the
irrationality of the Ap´ery limit associated to Cooper’s sequence is amenable to our
methods; however, since the corresponding constant appears to be _π_ [2] _/_ 42, we have
not pursued this!

The second example which highlights the difficulty in computing denominator
types is as follows. Associated to Ramanujan’s modular form ∆= [�] _τ_ ( _n_ ) _q_ _[n]_,
one can write down an ODE with a non-homogeneous solution corresponding to
the Eichler integral [�] _τ_ ( _n_ ) _n_ _[−]_ [11] _q_ _[n]_ . One expects that the denominator type of
the resulting function will be [1 _,_ 2 _, . . ., n_ ] [11] . If one can prove that it is _not_ of
the form _A_ _[n]_ [1 _,_ 2 _, . . ., n_ ] [10], however, then one would have proven that there exist
infinitely many ordinary primes for ∆, a somewhat notorious open problem.



15.6. **The Gelfond–Schnirelman topic.** Recall the numerology of the very basic
special case of Theorem 2.7.10 on which we based our arithmetic characterization
of the logarithm: the slit plane domain Ω:= **C** ∖ [1 _, ∞_ ) has conformal mapping
radius _ρ_ (Ω _,_ 0) = 4 with Riemann map _φ_ ( _z_ ) = 4 _z/_ (1 + _z_ ) [2], and it admits the
transcendental analytic function log(1 _−_ _x_ ) = _−_ [�] _[∞]_ _n_ =1 _[x][n][/n]_ [whose] [denominator]

type can be expressed into the form (2.7.8) with _r_ = 1 and _b_ 1 = 1. We have
(2 _/_ 3) log 4 = 0 _._ 924196 _. . ._ for the right-hand side of (2.7.9) in this example.

This broaches another popular topic that was considered [Chu83a, § II], [FW08,
pages 493–494], presumably for its methodological relevance, by several of the creators of the arithmetic theory of _G_ -functions that we described in § 15.1. This is the
old idea of Gelfond and Schnirelman who observed in 1936 that some prime counting
lower bound _π_ ( _X_ ) _>_ (log 2) _X/_ log _X_ for all _X_ _≫_ 1 follows at one stroke just by remarking upon the pointwise _≤_ 4 _[−][n]_ integrand in [1 _, . . .,_ 2 _n_ +1] - 1 [(] _[t]_ _[−]_ _[t]_ [2][)] _[n][ dt][ ∈]_ **[N]** _[>]_ [0][.]



marking upon the pointwise _≤_ 4 _[−][n]_ integrand in [1 _, . . .,_ 2 _n_ +1] �01 [(] _[t]_ _[−]_ _[t]_ [2][)] _[n][ dt][ ∈]_ **[N]** _[>]_ [0][.]

Using the functional bad approximability property § 3.3.7 of log(1 _−x_ ) (the normality of the Hermite–Pad´e table), the use of the prime number theorem in the proof
of Theorem 2.7.2 can be turned around to devise a Gelfond–Schnirelman style elementary proof of the integrated prime counting function estimate - _X_ _[ψ]_ [(] _[t]_ [)] _[ dt]_ _[>]_



ementary proof of the integrated prime counting function estimate �1 _X_ _[ψ]_ [(] _[t]_ [)] _[ dt]_ _[>]_

(4 _/_ 3) log 2 _· X_ [2] _/_ 2, for all sufficiently big _X_ . The coefficient here is slightly better
than Chebyshev’s log �2 [1] _[/]_ [2] 3 [1] _[/]_ [3] 5 [1] _[/]_ [5] 30 _[−]_ [1] _[/]_ [30][�] = 0 _._ 921292 _. . ._, and now the point is



than Chebyshev’s log �2 [1] _[/]_ [2] 3 [1] _[/]_ [3] 5 [1] _[/]_ [5] 30 _[−]_ [1] _[/]_ [30][�] = 0 _._ 921292 _. . ._, and now the point is

that this proof is not really new: it is an isomorphic argument to Bombieri, Nair,


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 199


and Chudnovsky’s opening estimates which they got from using the discriminant [49]

polynomial in the multivariable method; see [Chu83a, page 94], and note that the
Cauchy determinant from the proof of [Nai82, Theorem 1] is none other than the
Hankel determinant of the function log(1 _−_ _x_ ) as applied to our Remark 1.2.5. As
the logic of the prime number theorem can be reversed in every single one of our
arithmetic holonomy bounds, one cannot help but be curious about the denominator arithmetic in “asymptotic near-misses” of our holonomy bounds.


15.7. **A** **historical** **note** **and** **acknowledgments.** We originally conceived of our
new approach to irrationality in 2020, starting with an easy proof of the irrationality of the 2-adic avatar of _ζ_ (5) (which now we finally exposit in a companion
paper [CDT24]), and even during that year we realized with the help of [Zag09]
that the method could apply in principle to _L_ (2 _, χ−_ 3). However, at the time, the
holonomy bounds that we could prove following [And89, § VIII] were totally insufficient, as explained in § 2. Our first serious improvements - such as (2.2.3)

- over Andr´e’s holonomy bound (sup **T** log _|φ|_ ) _/_ (log _|φ_ _[′]_ (0) _| −_ _τ_ ) were still insufficient for this rather (as it seemed back then!) elusive application, but we found
them nonetheless to carry a certain asymptotic precision which was the key to the
proof [CDT21] of the unbounded denominators conjecture (the case _τ_ = 0 of algebraic functions). The paper [BC22] cites [CDT21] as a significant influence. In turn,

[BC22], which implicitly already has the bound (2.2.5), has clearly been a crucial
inspiration for our present paper, and (in part) it was by trying to synthesize our
ideas with those of [BC22] that lead to the optimal holonomy bounds here.

The whole § 8.1 is due to Fedja Nazarov. We are grateful to him for explaining to us the precise analytic comparison between the Bost–Charles integral and
the rearrangement integral. Remark 6.0.16 is based on a discussion with Samuel
Goodman.

In addition, we would like to thank a number of people for conversations throughout the past four years on ideas related to this paper, including Yves Andr´e, JeanBenoˆıt Bost, Alin Bostan, Fran¸cois Charles, David and Gregory Chudnovsky, Tom
Hutchcroft, Javier Fr´esan, Lars K¨uhne, Peter Sarnak, Umberto Zannier, Wadim
Zudilin.


Appendix A. Choosing a contour


Recall (9.0.1) the function _h_ defined as follows:



_λ_
_h_ := _λ_ +
_λ −_ 1 [=] _[ −]_ [256] _[q]_



_∞_




_n_ =1



(1 + _q_ _[n]_ ) [24] = _−_ 256 _·_ [∆(2] _[τ]_ [)]



_q_ = _e_ [2] _[πiτ]_ _._ (A.0.1)
∆( _τ_ ) _[,]_



For any biholomorphic map _ψ_ : **D** _→_ Ω _⊂_ **D** with _ψ_ (0) = 0, let _φ_ = _h_ ( _ψ_ ( _x_ )). Our
task is to choose a function _ψ_ for which:


(1) The image of _ψ_ inside **D** avoids all preimages of the point _−_ 1 _/_ 72 under _h_

except for the one preimage 0 _._ 0000541 _. . . ∈_ **R** . (This is the only preimage
on the real line.)


49In Bombieri’s case, this inquiry led to the re-discovery of the Selberg integral and, bearing
with this for the true mathematical fruit, the historic proof of the Dyson–Mehta conjecture along
with cases of the Macdonald conjectures. This is the story recounted in [FW08, §§ 1.2, 1.3].


200 F. CALEGARI, V. DIMITROV, AND Y. TANG


(2) The quantity (compare equation (7.0.3))


��

**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] (A.0.2)

log _|_ 256 _ψ_ _[′]_ (0) _| −_ _τ_ ( **b** ; **e** )


is as small as possible, for a certain explicit constant

_τ_ ( **b** ; **e** ) = [16603] [27] [191]

3920 [=] 80 [+] 49 _[.]_

Here log _|ψ_ _[′]_ (0) _|_ is the conformal radius of Ω. The friction here is that we want the
denominator of (A.0.2) to be large, and so Ω _⊂_ **D** to be large; at the same time,
the function _h_ ( _z_ ) has asymptotic growth


1
log _|h_ ( _z_ ) _| ∼_
2 _π_ [2] _q_ [2] (1 _−|z|_ )


as _z_ varies in a straight line from 0 to the cusp _e_ [2] _[πiα]_ where _α_ = _p/q_ and _q_ is odd.
(All of this follows easily from the fact that _h_ is a modular function of level Γ0(2).)
In order to choose Ω, it is instructive first to examine the topography of _h_ . The
shaded region in Figure A.0.3 indicates the _|z| ≤_ 1 for which _|h_ ( _z_ ) _| ≥_ _e_ [20], the level
sets _|h_ ( _z_ ) _|_ _∈{_ 1 _, e_ [4] _, e_ [8] _, e_ [12] _, e_ [16] _}_, and then finally level sets _|h_ ( _z_ ) + 1 _/_ 72 _|_ = 1 _/_ 200
around the preimages of _−_ 1 _/_ 72. (The two types of level sets can be distinguished by
whether any connected component has a subsequence tending towards the boundary
or not.) The basic idea for constructing a Ωis to choose a circle centered at the
origin with radius avoiding the preimages of _−_ 1 _/_ 72 in the vicinity of _z_ = _±i_, and
then to (approximately) remove from Ωthe following:


(1) The intersection of this circle with a horoball near _z_ = 1.
(2) Slits from this circle to the remaining preimages of _−_ 1 _/_ 72 along the (ap
proximate) horoball in the vicinity of _z_ = _−_ 1.

The Riemann mapping theorem guarantees the existence of a _ψ_ ( _x_ ) for any such
region Ω. However, we additionally want to choose _ψ_ ( _x_ ) in an explicit form as
follows in order to be able to rigorously estimate (A.0.2). Thus in practice we
choose simple explicit functions which approximate this region. The construction
of Ωis very much bespoke, and it is completely unclear (to us!) how to actually minimize (A.0.2) over all Ω, except to say from our experience that we believe our construction is not a long way from being optimal. Our ultimate choice
of Ωis displayed in Figure A.4.5 (which also has a more detailed topographic map
of log _|h_ ( _z_ ) _|_ ).


A.1. **Preliminaries** **on** **Lunes.** Let _D_ ( _c, R_ ) denote the disc of radius _R_ centered
at _c_ . Fix _c >_ 1, and consider the map

_f_ ( _z, c_ ) = _z ·_ [(] _[c]_ [2][ + 1) + (] _[c]_ [2] _[ −]_ [1)] _[z]_

( _c_ [2] _−_ 1) + ( _c_ [2] + 1) _z_ _[.]_


This map has the following property; it is a conformal map from the lune _L_ ( _c_ )
consisting of







_L_ ( _c_ ) := **D** ∖ **D** _∩_ _D_




- 2 _c_

_−_ _[c]_ [2][ + 1]

_c_ [2] _−_ 1 _[,]_ _c_ [2] _−_ 1



to the unit disc sending _z_ = 0 to 0. That is, the unit disc minus the intersection of
two discs which intersect at _|z|_ = 1 at right angles. (This guarantees the existence


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 201


Figure A.0.3. The shaded region consists of _|z| ≤_ 1 with _|h_ ( _z_ ) _| ≥_
_e_ [20] near the cusps _z_ = _e_ [2] _[πip/q]_ with _q_ odd. The other curves
are the level sets _|h_ ( _z_ ) _|_ _∈{_ 1 _, e_ [4] _, e_ [8] _, e_ [12] _e_ [16] _}_, as well as the level
sets _|h_ ( _z_ ) + 1 _/_ 72 _|_ = 1 _/_ 200 around the preimages of _−_ 1 _/_ 72. The
connected components of the former level sets are distinguished
from the latter by containing subsequences converging to the
boundary.



of an explicit and elementary conformal map). The “innermost” point of the right
circle is the point




_−_ _[c]_ [2][ + 1]



_c_ + 1 _[.]_




_[c]_ [2] 2 _c_

_c_ [2] _−_ 1 [+] _c_ [2] _−_ 1 [=] _[ −]_ _c_ _[c]_ + 1 _[ −]_ [1]



In the limit _c →∞_, this point tends to _−_ 1, and the region _L_ ( _c_ ) tends to the entire
disc, and _f_ ( _z_ ) tends to _z_ . The function _f_ ( _z_ ) has an explicit inverse map as follows:


[+] ~~�~~ (1 + _c_ [2] ) [2] (1 + _z_ ) [2] _−_ 16 _c_ [2] _z_
_h_ ( _z, c_ ) = _[z]_ [(1 +] _[ c]_ [2][)] _[ −]_ [1] _[ −]_ _[c]_ [2] _,_ (A.1.1)

2( _c_ [2] _−_ 1)


and hence the conformal radius of _L_ ( _c_ ) is


_c_ [2] _−_ 1
(A.1.2)
_c_ [2] + 1 _[.]_


A.2. **Gobbles.** We do not use the contours of this section in the proofs of Theorems A or C, having replaced them by a combination of lunes with the slits considered in § A.3 below. However, they are used in the proof of Theorem 2.8.4 in § 6.8.
Moreover, preliminary versions of our argument did employ them, and they do provide convenient contours on which to provide benchmarks for other examples, and
are also more flexible than our somewhat custom use of slits.


202 F. CALEGARI, V. DIMITROV, AND Y. TANG


Suppose we wish to remove _two_ symmetrically opposite discs, not necessarily
of equal sizes. There is no easily expressible simple conformal map in this case.
However, as a first approximation, we can first remove one disc, and then remove
the other. We define


Gob( _z, e, f_ ) := _h_ ( _−h_ ( _z, f_ ) _, e_ ) _._


Using equation (A.1.1), it has a somewhat messy but completely explicit form.


**Definition** **A.2.1.** The _gobble_ inside **D** with parameters _r_ _∈_ (0 _,_ 1], _e ∈_ (1 _, ∞_ ], and
_f_ _∈_ (1 _, ∞_ ] is the image of **D** = _D_ (0 _,_ 1) under the map


Gob( _r, e, f_ ) : **D** _→_ **C** _,_ _z_ _�→_ _r ·_ Gob( _z, e, f_ ) _._


One key property is that, for a wide range of parameters, the gobble is visually
indistinguishable from the complement in _D_ (0 _,_ 1) of two discs, while at the same
time being much more explicit and thus easier to compute with. From the explicit
formula, we easily obtain:



**Lemma** **A.2.2.** _The_ _conformal_ _radius_ _of_ Gob( _r, e, f_ )( **D** ) _centered_ _at_ _z_ = 0 _is_ _equal_
_to_



_r ·_ [(] _[e]_ [2] _[ −]_ [1)(] _[f]_ [ 2] _[ −]_ [1)]



( _e_ [2] + 1)( _f_ [2] + 1) _[.]_



A.3. **Slits.** For a real number _r_ _∈_ (0 _,_ 1), a conformal isomorphism



( **D** _,_ 0)



_≃_
_−→_ ( **D** ∖ ( _−_ 1 _, −r_ ] _,_ 0)



is given by the function Slit( _z, r_ ) defined by the following formula:


( _r_ + 1) [2] _−_ 2( _r −_ 1) [2] _z_ + ( _r_ + 1) [2] _z_ [2] + (1 + _r_ )( _−_ 1 + _z_ ) ~~�~~ (1 + _r_ ) [2] _−_ 2(1 _−_ 6 _r_ + _r_ [2] ) _z_ + (1 + _r_ ) [2] _z_ [2]


8 _rz_



4 _r_
= [8] _[r]_ [(1] _[ −]_ _[r]_ [)][2]
(1 + _r_ ) [2] _[z]_ [ +] (1 + _r_ ) [4]




_[r]_ [(1] _[ −]_ _[r]_ [)][2] [4(1] _[ −]_ _[r]_ [)][2] _[r]_ [(3] _[ −]_ [14] _[r]_ [ + 3] _[r]_ [2][)]

(1 + _r_ ) [4] _[z]_ [2][ +] (1 + _r_ ) [6]




_[r]_ [(3] [14] _[r]_ [ + 3] _[r]_ [)]

_z_ [3] + _. . . ._
(1 + _r_ ) [6]



(A.3.1)
In particular, the conformal radius of **D** ∖ ( _−_ 1 _, −r_ ] at the origin is equal to


4 _r_
_|_ Slit _[′]_ (0 _, r_ ) _|_ = (1 + _r_ ) [2] _[.]_ (A.3.2)


We include a sketch of the derivation of the map (A.3.1). The starting point is to
remark that the rational transformation


_z_ _�→_ _z/_ (1 + _z_ ) [2] _,_



0 _�→_ 0; _−_ 1 _�→∞_ ; 1 _�→_ 1 _/_ 4; _−r_ _�→−r/_ (1 _−_ _r_ ) [2] _,_




_[√]_ [1] _[ −]_ [4] _[z]_
with inverse _z_ _�→_ [1] _[ −]_ [2] _[z]_ [ +]



_,_
2 _z_



takes our slit disc **D** ∖ ( _−_ 1 _, −r_ ] conformally isomorphically onto the _z_ _�→_ 1 _/z_
image of **P** [1] ∖ - _−_ (1 _−_ _r_ ) [2] _/r,_ 4�. Now a line segment [ _A, B_ ] _⊂_ **R** has transfinite



image of **P** [1] ∖ - _−_ (1 _−_ _r_ ) [2] _/r,_ 4�. Now a line segment [ _A, B_ ] _⊂_ **R** has transfinite

diameter ([ _∞_ ] _-capacitance_ ) equal to a quarter of its length. This already proves
the formula (A.3.2) on the conformal size, for the complement in **P** [1] = **C** _∪{∞}_ of
a contractible compact _K_ _⊂_ **C** is a topological disc whose Riemann mapping radius
from _∞_ is equal to the reciprocal of the transfinite diameter of _K_ . For the actual
Riemann map (A.3.1), we continue further by observing that the inverse Riemann




- _−_ (1 _−_ _r_ ) [2] _/r,_ 4


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 203


map from _∞_ for a segment complement **P** [1] ∖ [ _A, B_ ] in the Riemann sphere is given
by a square root function:



**P** [1] ∖ [ _A, B_ ]



_−→≃_ **H** _,_ _z_ _�→_ _i_ ~~�~~ ( _z −_ _A_ ) _/_ ( _z −_ _B_ ) _,_ _∞�→_ _i,_



with inverse _z_ _�→_ _[A]_ 1 + [ +] _[ Bz]_ _z_ [2] [2] _[,]_ _i �→∞._



_≃_

Following this through by the Cayley transform _z_ _�→_ ( _z_ _−_ _i_ ) _/_ ( _z_ + _i_ ) _,_ **H** _−→_ **D** _,_ whose

inversion is _z_ _�→_ _i_ (1 + _z_ ) _/_ (1 _−_ _z_ ) _,_ we arrive at the composed Riemann map (A.3.1).


A.4. **Combining multiple slits and lunes.** Suppose we wish to remove _four_ slits
and, additionally, a lune. There is no easily expressible simple conformal map in this
case. However, both the conformal maps in (A.1.1) and (A.3.1) have the property
that they are well–approximated by the identity map _z_ _�→_ _z_ for “most” points in
the circle (namely, the points away from the lune and the slits, respectively). Thus
one very primitive way to construct such maps is simply to _compose_ these maps in
succession. To this end, we consider the following function:




_e_ [2] _[πiθ]_ [2] _·_ Slit




_e_ [2] _[πiθ]_ [3] Slit




- _e_ [2] _[πiθ]_ [4] _·_ Slit ( _z, r_ 1) _, r_ 2 _, r_ 3




_, r_ 4




- _, c_ _._



_G_ ( _z_ ) := _−R·h_




_−e_ [2] _[πiθ]_ [1] _·_ Slit



We fix the first parameter _R_ = 77 _/_ 100 to ensure that the initial circle only contains
preimages of _−_ 1 _/_ 72 in the horoball around _−_ 1, and indeed that there are only 4
such preimages that we need to exclude. We also fix the lune parameter _c_ = 75 _/_ 10
which measures the (approximate) horoball we remove near _z_ = 1. The angle
parameters _θi_ allow us to “line up” the slits so that they include these preimages,
and the length parameters _ri_ allow us to minimize the lengths of these slits so they
do not go beyond the preimages we wish to exclude. The final choice of parameters
is as follows:



_R_ = [77]



10 _[,]_




[77] _c_ = [75]

100 _[,]_ 10



_r_ 1 = [91]




[91] _r_ 2 = [6188]

100 _[,]_ 10000




[6188] _r_ 3 = [55515]

10000 _[,]_ 100000




[55515] _r_ 4 = [772]

100000 _[,]_ 1000



1000 _[,]_



(A.4.1)



7977
_θ_ 1 = _θ_ 2 = [11543]
100000 _[,]_ 100000




[11543] _θ_ 3 = 3525 _θ_ 4 = _−_ [783]

100000 _[,]_ 100000 _[,]_ 10000



10000 _[.]_



These parameters are chosen from an _ad_ _hoc_ computation making the ends of the
slits as close to the four parameters as possible. Since it is not possible (numerically)
to choose these parameters so that the bad preimages lie exactly on these slits, we
finally define



_ψ_ ( _z_ ) = _G_




- 995 _._ (A.4.2)
1000 _[·][ z]_



By restricting to this open disc, we are removing not simply (curved) slits but open
regions, which enables one to easily prove that the bad preimages are excluded.
It is simple enough to compute that the conformal radius of _ψ_ ( _z_ ) (using (A.1.2)
and (A.3.2)) and it is equal to



_|ψ_ _[′]_ (0) _|_ = [995] _[c]_ [2] _[ −]_ [1]

1000 _[·][ R][ ·]_ _c_ [2] + 1 _[·]_



4



_i_ =1



4 _ri_
(1 + _ri_ ) [2]



(A.4.3)



= [5448339453535586608000000000]

8658833407565631122430056127 [= 0] _[.]_ [6292232680] _[ . . .]_



Recall that _h_ : **D** _→_ **C** is given by _−_ 256 _q_ [�] _n_ _[∞]_ =1 [(1] [+] _[q][n]_ [)][24] [with] _[q]_ _[∈]_ **[D]** [.] The

parameters _ri_ and _θi_ are chosen above to ensure that the following holds:


204 F. CALEGARI, V. DIMITROV, AND Y. TANG


**Lemma** **A.4.4.** _The_ _map_ _φ_ := _h ◦_ _ψ_ : **D** _→_ **C** _has_ _a_ _unique_ _preimage_ _of_ _−_ 1 _/_ 72 _._


_Proof._ There is a preimage with _x_ = 0 _._ 0000541829 _. . ._ . But one can determine (to
any precision) the other preimages by passing back to **H** and then the preimages
are obtained by the action of Γ0(2). The preimages in the region (approximating a
horoball) near _z_ = _±i_ have absolute value at least

0 _._ 782767 _. . . > R_ = [77]
100 _[.]_

The closest other preimages lie near the horoball at _z_ = _−_ 1; but the precise choice
of the parameters _ri_ and _θi_ ensure that they lie outside image of _ψ_ as can be
confirmed by a simple numerical computation. 

The contour _ψ_ ( **T** ) is drawn in Figure A.4.5. The asymmetry is due to our using
four successive compositions of single slit maps, rather than having all four slits
taken out at once.


Figure A.4.5. The image of _|z|_ = 1 under _ψ_ ( _z_ ) together with
preimages of _−_ 1 _/_ 72 under _h_ : **D** _→_ **C**, together with level sets
for log _|h|_ at values in an arithmetic progression; the color scheme
transitions between yellow for large positive values of log _|h_ ( _z_ ) _|_ and
blue for large negative values.


**Remark** **A.4.6.** Our choice of constants reflects merely the principle of finding
an example “which works” rather than is the most aesthetically pleasing. There
is no doubt some scope for improvement but since it is not necessary we have not
tried to optimize these choices - we expect improvements in either respect would
anyway be quite modest. _△_


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 205


A.5. **A** **contour** **for** **the** _L_ (2 _, χ−_ 3) **problem.** With our specific choice of _ψ_ ( _z_ ) as
in Definition A.4.2, we now define


_φ_ ( _z_ ) = _h_ ( _ψ_ ( _z_ )) _,_


which is uniformly continuous on **D**, and which is explicit enough as to be amenable
to rigorous numerical estimates. We then finally obtain the estimate


��

**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [) = 11] _[.]_ [844] _[ . . .]_


and thus (A.0.2) is bounded above by




- 27 [191]
80 [+] 49



= 13 _._ 9938 _. . . . <_ 14 _._



(A.5.1)



log



11 _._ 845


256 _·_ [5448339453535586608000000000]
8658833407565631122430056127





_−_



**Remark** **A.5.2** (Bounds without integrations) **.** Even with all our improvements,
the best bound we could achieve before integrations, for either Theorems A or C,
was also above 9; we give some of the numerics now. Consider the following basic
application of Theorem 2.5.1. We consider the functions _Ai_ ( _x_ ) for _i_ = 1 _, . . .,_ 9
in the **P** [1] ∖ _{_ 0 _,_ 1 _, ∞}_ domain. (Here the first five functions are given explicitly
in § 10, and the four functions _A_ 6( _x_ ) _, . . ., A_ 9( _x_ ) correspond to _B_ 6( _z_ ) _, . . ., B_ 9( _z_ ) via
the transformations of that section. Note that these last four functions only exist
if there is a **Q** -linear relation between our three periods.) Consider Theorem 2.5.1
for



�t
_,_



**b** :=




- 0 1 1 1 1 1 1 1 1
0 0 1 1 1 1 1 1 1



hence


and



_σ_ 1 = 0 _,_ _σ_ 2 = 1; _σ_ 3 = _· · ·_ = _σ_ 9 = 2 _,_



_τ_ ( **b** ) = [1] _[ ·]_ [ 0 + 3] _[ ·]_ [ 1 + (5 + 7 + 9 + 11 + 13 + 15 + 17)] _[ ·]_ [ 2]



81 _[.]_




_[ ·]_ [ 2]

= [157]
81 81



As explained in Remark 9.0.20, if we use the same contour as given in Definition A.4.2 except pulled back to the _X_ (2) domain, both the integral and the conformal radius terms are doubled. Equivalently, they remain the same and the _τ_
term is halved. Hence the corresponding bound we obtain in this case is:


11 _._ 844 _. . ._
(A.5.3)
5 _._ 081 _. . . −_ 2 _·_ 157 _/_ 81 [= 9] _[.]_ [833] _[ . . . <]_ [ 10] _[.]_


which comes close but is not a contradiction because this term is not less than 9.
While this can be refined slightly (using the Bost–Charles integral and modifying
the contour), it seems unlikely that one may reach a direct contradiction by our
methods without involving added integrations; see Examples 7.4.9 and 7.5.9. _△_


A.6. **A** **contour** **for** **the** **logarithm** **problem.** We could literally use the same
contour as above to complete the proof of Theorem C, except with a somewhat
worse constant. Following the arguments of Section 14.4, it would suffice to find
the _ε_ such that the image of _φ_ above excludes the regions where _z_ is not too small
and _h_ ( _z_ ) lies in _D_ (0 _, ε_ [2] _/_ 16) and also where _h_ ( _z_ ) lies outside _D_ (0 _, ε_ _[−]_ [1] ). This leads
to a choice of _ε_ somewhere between 10 [7] and 10 [8] . However, a compromise between


206 F. CALEGARI, V. DIMITROV, AND Y. TANG


optimizing over various conformal maps and using the same map as above is just
to write down simple lunes: If we take




[3] - _z,_ [23]

4 _[h]_ 10







_ψ_ ( _z_ ) = _−_ [3]



10



of conformal radius 1287 _/_ 2516, then the image of _ψ_ ( _z_ ) avoids all the required discs
as well as the regions where _|h_ ( _z_ ) _|_ _≥_ 10 [6] and _|h_ ( _z_ ) _|_ _≤_ 10 _[−]_ [12] 2 _[−]_ [4] (except for the
preimages near _z_ = 0). In this case, we obtain the bound


��

(A.6.1)
**T** [2][ log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _[ ∼]_ [9] _[.]_ [963] _[ . . . <]_ [ 10] _[,]_


and we have the very easy bound



10



= 16 _._ 103 _. . . <_ 17 (A.6.2)



log




256 _·_ [1287]
2516





_−_ [1032659]

242760





_−_ [1032659]



which we use for the proof of Theorem C in § 14.5. In comparison, we may also
estimate the rearrangement integral


         - 1

2 _t ·_ (log _|φ_ ( _e_ [2] _[πit]_ ) _|_ ) _[∗]_ _dt ∼_ 9 _._ 972 _. . ._ (A.6.3)
0


which also suffices to prove Theorem C, this time via Theorem 6.0.2 with only the
trivial partition of [0 _, m_ ].

A graph of the image of _ψ_ ( _z_ ) together with the regions where _|h| ≥_ 10 [6] and _|h| ≤_
10 _[−]_ [12] 2 _[−]_ [4] is given in Figure A.6.4


Appendix B. A dynamic box principle


In this appendix we give a short new proof of the basic holonomy bound



2 _T_ ( _φ_ )
_m ≤_
log _|φ_ _[′]_ (0) _| −_ _b_ 1 _−· · · −_ _br_



_,_ (B.0.1)



under the condition of the positive denominator, for a **Q** ( _x_ )-linearly independent
_φ_ set; _φ_ _[∗]_ of _f_ 1formal _, . . ., φ_ _[∗]_ functions _fm_ _∈_ _M_ ( **D** _f_ 1) _, . . ., f_ are simultaneously _m_ _∈_ **Q** - _x_ - of meromorphicthe types (2.6.2on)aandneighborhoodsuch that
of the closed unit disc **D** . Here,




 

_ρ∈_ **D**
poles of _φ_



log [1] (B.0.2)

_ρ_



_T_ ( _φ_ ) :=






**T**



log [+] _|φ| µ_ Haar +



is the _Nevanlinna_ _characteristic_ of the meromorphic mapping _φ_ (the meromorphic
poles being taken with their multiplicities).

This is based on the idea of Perelli and Zannier [PZ84] with a dynamic box principle such as they formulate with their Lemma 1 of _loc.cit_ . It may be considered
as a more elementary form of Bost’s technique in § 7, to which it is both an introduction and an alternative, and to our companion paper [CDT24], where these
ideas are pursued further. We divide the proof into three steps according to the
dissection in § 2.12.


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 207


Figure A.6.4. The image of _|z|_ = 1 together with the images
of the level sets _|z|_ = _k/_ 10 and arg( _z_ ) = 2 _πk/_ 32 for integers _k_,
together with the regions with _|h| ≥_ 10 [6] and _|h| <_ 10 _[−]_ [12] 2 _[−]_ [4] (distinguished by the angle of the shading)


B.1. **Evaluation** **module.** Suppose we have a **Q** ( _x_ )-linearly independent set of
a neighborhood of the closed unit complex discfunctionswell as each _f_ 1(power _x_ ) _, . . ., f_ series _m_ ( _x_ ) _fi∈_ ( _φ_ **Q** ( _z_ �)) _x_ - _∈_ of **C** �the _z_ �, typeare _|_ germs _z_ (2.6.2 _| ≤_ 1.of) (Having this slightly biggersuchmeromorphicthat _φ_ ( _z_ )functions _∈_ **C** - _z_ �, onas
disc is no loss of generality upon replacing _φ_ ( _z_ ) by _φ_ ( _ρz_ ) for some _ρ <_ 1 still having
_ρ|φ_ _[′]_ (0) _| > e_ _[b]_ [1][+] _[...]_ [+] _[b][r]_ .) We introduce two positive integer parameters _D_ and _T_, and
we consider the collection



_D−_ 1



_j_ =0



 _[,]_








_ID_ ( _T_ ) :=






[:] _[Q][i]_ [(] _[x]_ [) =]
 [(] _[Q]_ [1] _[, . . ., Q][m]_ [)] _[ ∈]_ **[Z]** [[] _[x]_ []]



_ci,jx_ _[j]_ _,_ _ci,j_ _∈_ [0 _, T_ ) _∩_ **Z**



(B.1.1)
of cardinality

# _ID_ = _T_ _[mD]_ _._ (B.1.2)


By the assumed **Q** ( _x_ )-linear independence of the _m_ formal power series _fi_ ( _x_ ) _∈_
**Q** _x_, the **Z** -module _evaluation_ _map_

 -  


_ψD_ : **Z** [ _x_ ] _[⊕]_ deg _[m]_ _<D_ _[�][→]_ **[Q]** [�] _[x]_ [�] _[,]_ ( _Q_ 1 _, . . ., Qm_ ) _�→_



_m_




_i_ =1



_Qi_ ( _x_ ) _fi_ ( _x_ ) _∈_ **Q** - _x_ - (B.1.3)



is _injective_ . Hence, the image



_OD_ := _ψD_ ( _ID_ ) _⊂_ **Q** - _x_ 

208 F. CALEGARI, V. DIMITROV, AND Y. TANG


under this map also has cardinality

# _OD_ = # _ID_ = _T_ _[mD]_ _._ (B.1.4)


In the free **Z** -module (B.1.3) of rank _mD_, we define the _vanishing_ _filtration_ _jumps_



_rD_ [(] _[n]_ [)] := dim **Q**



_D_ _[−]_ [1] [(] _[x][n]_ **[Q]** [�] _[x]_ [�][)] _[ ⊗]_ **[Q]**



�� _ψ_ _[−]_ [1]



��� _ψ_ _[−]_ [1]



_D_




- _x_ _[n]_ [+1] **Q** _x_

     -     



- _⊗_ **Q**



�� _._ (B.1.5)



They are in _{_ 0 _,_ 1 _}_, because the linear injective map _ψD_ induces a linear injection




- _ψ_ _[−]_ [1]



��� _ψ_ _[−]_ [1]



_D_




- _x_ _[n]_ [+1] **Q** _x_

     -     



- _⊗_ **Q**



_D_ _[−]_ [1] [(] _[x][n]_ **[Q]** [�] _[x]_ [�][)] _[ ⊗]_ **[Q]**




- _�→_ _x_ _[n]_ **Q** _x_ - _x_ _[n]_ [+1] **Q** _x_ = **Q** _· x_ _[n]_

     -      -      -      - _[∼]_



into a one-dimensional **Q** -vector space. On the other hand, we have



_∞_



_n_ =0



_r_ [(] _[n]_ [)]



_D_ **[Q]** [�] _[x]_ [�] [=] _[ mD.]_ (B.1.6)



_D_ [(] _[n]_ [)] = dim **Q** _ψD_ _[−]_ [1]



Hence there is a size- _mD_ set of possible _x_ = 0 vanishing orders

 - - _m_







_Qi_ ( _x_ ) _fi_ ( _x_ )







_n ∈_ **N** : _∃_ ( _Q_ 1 _, . . ., Qm_ ) _∈_ **Z** [ _x_ ] _[⊕][m]_



deg _<D_ _[,]_ [ord] _[x]_ [=0]




- _m_

 


= _n_



_i_ =1



=



_i_ =1 (B.1.7)

�0 _≤_ _u_ (1) _< u_ (2) _< · · · < u_ ( _mD_ )�



for our auxiliary functions. They depend only on the module (B.1.3) - in other
words, on _f_ 1 _, . . ., fm_ and the parameter _D_, - but not on the parameter _T_, which
remains free to select in the following. (The parameter _T_ will be taken to be any
sufficiently big integer in dependence of the filtration jumps (B.1.7).)


This fulfills step (i) of § 2.12.


B.2. **Box** **principle.** For step (ii), we measure up the tendency of the Taylor
series of the auxiliary function _F_ ( _x_ ) to depend recursively on its string of initial
coefficients under the critical condition _|φ_ _[′]_ (0) _| > e_ _[b]_ [1][+] _[...]_ [+] _[b][r]_ .

We can upper-estimate the output cardinality # _OD_ by a product [�] _p_ _[mD]_ =1 _[γ][p]_ [, where]

_γp_ is an upper estimate on the largest possible number of distinct _x_ _[u]_ [(] _[p]_ [)] coefficients
_βu_ ( _p_ ) _∈_ **Q** in any set of output functions _F_ ( _x_ ) = [�] _k_ _[∞]_ =0 _[β][k][x][k]_ [that] [share] [a] [common]



We can upper-estimate the output cardinality # _OD_ by a product [�] _p_ _[mD]_ =1



_βu_ ( _p_ ) _∈_ **Q** in any set of output functions _F_ ( _x_ ) = [�] _k_ _[∞]_ =0 _[β][k][x][k]_ [that] [share] [a] [common]

string ( _β_ 0 _, β_ 1 _, . . ., βu_ ( _p_ ) _−_ 1) for their preceding coefficients:



_u_ ( _p_ ) _−_ 1

- _βkx_ _[k]_


_k_ =0



#



_∀_ ( _β_ 0 _, . . ., βu_ ( _p_ ) _−_ 1) _∈_ **Q** _[u]_ [(] _[p]_ [)] _,_





_[∈]_ **[Q]** [:] _[∃]_ [(] _[Q]_ [1] _[, . . ., Q][m]_ [)] _[ ∈I][D][,]_
 _[β]_


       


_m_



_i_ =1



_Qi_ ( _x_ ) _fi_ ( _x_ ) _−_



= _βx_ _[u]_ [(] _[p]_ [)] + _O_ - _x_ _[u]_ [(] _[p]_ [)+1][�]



_≤_ _γu_ ( _p_ )



At this point, the integrality condition (2.6.2) is used to remark that all such rational
numbers _β_ _∈_ **Q** belong in fact to a **Z** -module given by the requisite denominators
type:

1
_β_ _∈_

[1 _, . . ., b_ 1 _u_ ( _p_ )] _· · ·_ [1 _, . . ., bru_ ( _p_ )] **[Z]** _[.]_

Hence, if _Ap_ _∈_ **R** _[>]_ [0] is such that any two such coefficients _β_ differ by some real
number in [ _−Ap, Ap_ ], then we can take

_γp_ := 1+2 _Ap ·_ [1 _, . . ., b_ 1 _u_ ( _p_ )] _· · ·_ [1 _, . . ., bru_ ( _p_ )] = 1+ _Ap ·_ _e_ [(] _[b]_ [1][+] _[...]_ [+] _[b][r]_ [)] _[u]_ [(] _[p]_ [)+] _[o]_ [(] _[u]_ [(] _[p]_ [))+] _[O]_ [(1)]

(B.2.1)


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 209


as a total bound on the output possibilities of _βu_ ( _p_ ) given ( _β_ 0 _, . . ., βu_ ( _p_ ) _−_ 1). This
step emulates the dynamic box principle of Perelli and Zannier [PZ84, § 2 Lemma 1].


B.3. **Diophantine** **analysis** **of** **the** **lowest** **order** **coefficient.** The bound for _Ap_
comes analytically from using the simultaneous meromorphic uniformization map _φ_ .
Consider _φ_ = _v/u_ any representation of _φ_ as the quotient of two convergent power
series _u_ and _v_ on **D** such that _u_ (0) = 1. Let _h_ be a convergent power series on
**D** such that _h_ (0) = 1 and _hfi_ is holomorphic for each _i_ = 1 _, . . ., m_ . Let us write
_n_ := _u_ ( _p_ ) for the following. Any two output functions _F_ 1( _x_ ) and _F_ 2( _x_ ) as above
whose _x_ = 0 Taylor series coincide up to _O_ ( _x_ _[n]_ ), and whose respective _x_ _[n]_ coefficients
are _β_ [(1)] and _β_ [(2)], will have


_V_ ( _z_ ) := _h_ ( _z_ ) _u_ ( _z_ ) _[D]_ _·_ ( _F_ 1( _φ_ ( _z_ )) _−_ _F_ 2( _φ_ ( _z_ )))


holomorphic (convergent) on a neighborhood of the closed unit disc **D**, and with
leading order term _φ_ _[′]_ (0) _[n]_ ( _β_ [(1)] _−_ _β_ [(2)] ) _z_ _[n]_ + _O_ ( _z_ _[n]_ [+1] ) expressible as a _|z|_ = 1 contour
integral by Cauchy’s formula:



_φ_ _[′]_ (0) _[n]_ ( _β_ [(1)] _−_ _β_ [(2)] ) =






**T**



_V_ ( _z_ )
_z_ _[n]_ [+1] _[µ]_ [Haar] _[.]_ (B.3.1)



Estimating by the supremum of the integrand, we can take for our _Ap_ the upper
bound on the bottom row of
_β_ (1) _−_ _β_ (2) _≤|φ′_ (0) _|−n ·_ sup _|V |_
��� ���
**T**




    - _D_

max ( _|u|, |v|_ ) _· mD ·_ sup

**T**



_≤|φ_ _[′]_ (0) _|_ _[−][u]_ [(] _[p]_ [)] _· T_




sup

**T**



_|h · φ_ _[∗]_ _fi|_ =: _Ap,_



(B.3.2)
used with _n_ := _u_ ( _p_ ).

We get for the [�] _p_ _[mD]_ =1 _[γ][p]_ [output] [possibilities] [the] [upper] [estimate] _[T][ mD]_ [= #] _[O][D]_




_−_







_≤_



_mD_






1 + _T_ exp




- log _|φ_ _[′]_ (0) _| −_ _b_ 1 _−· · · −_ _br_ + _o_ (1)� _u_ ( _p_ )


��



_p_ =1



+ _D_ sup log max( _|u|, |v|_ ) + log _D_ + _Om,h_ (1)

**T**



_._



At this point, we look at the last inequality asymptotically in _T_ _→∞_, or more
concretely, we select a _T_ so big that all _mD_ factors of the product are _≥_ 2. Using
the trivial inequality 1 + _x ≤_ 2 _x_ for _x ≥_ 1 and canceling the common ensuing _T_ _[mD]_

from both sides, we get (after taking the logarithm)




_−_ - log _|φ_ _[′]_ (0) _| −_ _b_ 1 _−· · · −_ _br_




- log _|φ_ _[′]_ (0) _| −_ _b_ 1 _−· · · −_ _br_



�(1 _−_ _o_ (1))



_mD_

- _u_ ( _p_ ) + _mD_ [2] sup

**T**

_p_ =1



log max( _|u|, |v|_ ) + _O_ ( _D_ log _D_ )



_≥−mD_ log 2 _−_ _Om,h_ ( _D_ ) _._


As 0 _≤_ _u_ ( _p_ ) _< u_ (2) _< · · · < u_ ( _mD_ ) are a strictly increasing sequence of nonnegative
integers, we have



_mD_



_p_ =1




_._ (B.3.3)



_u_ ( _p_ ) _≥_



_mD−_ 1

- _n_ =


_n_ =0




- _mD_

2


210 F. CALEGARI, V. DIMITROV, AND Y. TANG


We derive




   - _mD_

(1 _−o_ (1))

2



��
log _|φ_ _[′]_ (0) _|−b_ 1 _−· · ·−br_




- _≤_ _mD_ [2] sup

**T**



log max( _|u|, |v|_ )+ _Om,h,_ 1( _D_ ) _,_



(B.3.4)
which in the _D_ _→∞_ asymptotic filters down to the _arithmetic_ _holonomy_ _bound_



2 sup **T** log max( _|u|, |v|_ )
_m ≤_
log _|φ_ _[′]_ (0) _| −_ _b_ 1 _−· · · −_ _br_



_._ (B.3.5)



This is true for any meromorphic quotient representation _φ_ = _v/u_ with _u_ (0) = 1.
A well-known lemma of Nevanlinna (cf. [Nev70, § VII.1.4] or [Gol69, § VII.5]),
based on the canonical Blaschke products and the canonical decomposition log =
log [+] _−_ log _[−]_ in the Poisson–Jensen formula, constructs _on the open disc_ **D** a quotient
representation _φ_ = _v/u_ with _u_ (0) = 1 and with both sup **D** _|u|_ and sup **D** _|v|_ bounded
by exp ( _T_ ( _φ_ )). Dilating the radius a little bit, we get for any _ε_ _>_ 0 a quotient
representation _φ_ = _v/u_, now on some neighborhood of the closed disc **D** as required
in the above analysis, with sup **T** _|u|_ and sup **T** _|v|_ bounded by exp ( _T_ ( _φ_ ) + _ε_ ). This
concludes the proof of the bound (B.0.1). 

References


[AB95] Ahmad Abbes and Thierry Bouche, _Th´eor`eme_ _de_ _Hilbert-Samuel_ _“arithm´etique”_,
Ann. Inst. Fourier (Grenoble) **45** (1995), no. 2, 375–401. 98

[AB97] Yves Andr´e and Francesco Baldassarri, _Geometric_ _theory_ _of_ _G-functions_, Arithmetic
geometry (Cortona, 1994), Sympos. Math., vol. XXXVII, Cambridge Univ. Press,
Cambridge, 1997, pp. 1–22. 192

[Ada87] Colin C. Adams, _The_ _noncompact_ _hyperbolic_ 3 _-manifold_ _of_ _minimal_ _volume_, Proc.
Amer. Math. Soc. **100** (1987), no. 4, 601–606. 4

[Ami75] Yvette Amice, _Les_ _nombres_ _p-adiques_, Collection SUP: “Le Math´ematicien”, vol. 14,
Presses Universitaires de France, Paris, 1975, Pr´eface de Ch. Pisot. 7, 193

[And89] Yves Andr´e, _G-Functions_ _and_ _Geometry_, Aspects of Mathematics, no. E13, Friedr.
Vieweg Sohn, Braunschweig, 1989. 7, 12, 17, 37, 52, 53, 189, 190, 199

[And96], _G-fonctions_ _et_ _transcendance_, J. Reine Angew. Math. **476** (1996), 95–125.
12

[And00a], _S´eries_ _Gevrey_ _de_ _type_ _arithm´etique._ _I._ _Th´eor`emes_ _de_ _puret´e_ _et_ _de_ _dualit´e_,
Ann. of Math. (2) **151** (2000), no. 2, 705–740. 193, 194, 196

[And00b], _S´eries_ _Gevrey_ _de_ _type_ _arithm´etique._ _II._ _Transcendance_ _sans_ _transcendance_,
Ann. of Math. (2) **151** (2000), no. 2, 741–756. 193, 194, 195, 196

[And04], _Sur_ _la_ _conjecture_ _des_ _p-courbures_ _de_ _Grothendieck–Katz_ _et_ _un_ _probl`eme_ _de_
_Dwork_, Geometric Aspects of Dwork Theory, vol. I, de Gruyter, Berlin, 2004, pp. 55–
112. 7, 12, 52

[Ang1919] Aurel Angelesco, _Sur_ _deux_ _extensions_ _des_ _fractions_ _continues_ _alg´ebriques_, Comptes
Rendues Hebdomadaires des S´eances de l’Acad´emie des Sciences **18** (1919), 262–263.
51

[Ape79] Roger Apery, _Irrationalit´e_ _de_ _ζ_ 2 _et_ _ζ_ 3, Ast´erisque (1979), no. 61, 11–13, Luminy
Conference on Arithmetic. 3, 18

[AR79] Krishna Alladi and Michael L. Robinson, _On certain irrational values of the logarithm_,
Number theory, Carbondale 1979 (Proc. Southern Illinois Conf., Southern Illinois
Univ., Carbondale, Ill., 1979), Lecture Notes in Math., vol. 751, Springer, Berlin,
1979, pp. 1–9. 174

[AR80], _Legendre_ _polynomials_ _and_ _irrationality_, J. Reine Angew. Math. **318** (1980),
137–155. 57, 174

[AZ90] Gert Almkvist and Doron Zeilberger, _The_ _method_ _of_ _differentiating_ _under_ _the_ _integral_
_sign_, J. Symbolic Comput. **10** (1990), no. 6, 571–591. 163

_[√]_ 3

[Bak64] Alan Baker, _Rational_ _approximations_ _to_ 2 _and_ _other_ _algebraic_ _numbers_, Quart. J.
Math. Oxford Ser. (2) **15** (1964), 375–383. 56


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 211


[Bak22], _Transcendental_ _number_ _theory_, Cambridge Mathematical Library, Cambridge
University Press, Cambridge, 2022, With an introduction by David Masser, Reprint
of the 1975 original. 174

[BB85] Daniel Bertrand and Frits Beukers, _Equations_ _[´]_ _diff´erentielles_ _lin´eaires_ _et_ _majorations_
_de_ _multiplicit´es_, Ann. Sci. Ecole [´] Norm. Sup. (4) **18** (1985), no. 1, 181–192. 38, 52

[BB98] Jonathan M. Borwein and Peter B. Borwein, _Pi_ _and_ _the_ _AGM_, Canadian Mathematical Society Series of Monographs and Advanced Texts, vol. 4, John Wiley & Sons, Inc.,
New York, 1998, A study in analytic number theory and computational complexity,
Reprint of the 1987 original, A Wiley-Interscience Publication. 30

[BBR90] Frits Beukers, Jean-Paul B´ezivin, and Philippe Robba, _An_ _alternative_ _proof_ _of_ _the_
_Lindemann-Weierstrass_ _theorem_, Amer. Math. Monthly **97** (1990), no. 3, 193–197.
193

[BC97a] Enrico Bombieri and Paula B. Cohen, _Effective_ _Diophantine_ _approximation_ _on_ **G** _m._
_II_, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) **24** (1997), no. 2, 205–225. 54

[BC97b], _Siegel’s lemma,_ _Pad´e approximations and Jacobians_, Ann. Scuola Norm. Sup.
Pisa Cl. Sci. (4) **25** (1997), no. 1-2, 155–178, With an appendix by Umberto Zannier,
Dedicated to Ennio De Giorgi. 35, 192

[BC22] Jean-Benoˆıt Bost and Fran¸cois Charles, _Projective_ _and_ _formal-analytic_ _arithmetic_
_surfaces_, 2022, `[https://arxiv.org/abs/2206.14242v2](https://arxiv.org/abs/2206.14242v2)` . 10, 11, 13, 14, 15, 17, 31, 44,
45, 54, 68, 71, 89, 90, 91, 93, 97, 98, 99, 100, 107, 126, 127, 131, 134, 135, 193, 194,
199

[BCY04] Daniel Bertrand, Vladimir Chirskii, and Johan Yebbou, _Effective_ _estimates_ _for_ _global_
_relations_ _on_ _Euler-type_ _series_, Ann. Fac. Sci. Toulouse Math. (6) **13** (2004), no. 2,
241–260. 38, 52

[Ber99] Daniel Bertrand, _On Andr´e’s proof of the Siegel–Shidlovsky theorem_, Colloque FrancoJaponais: Th´eorie des Nombres Transcendants (Tokyo, 1998), Sem. Math. Sci., vol. 27,
Keio Univ., Yokohama, 1999, pp. 51–63. 38

[Ber12], _Le_ _th´eor`eme_ _de_ _Siegel–Shidlovsky_ _revisit´e_, Number theory, analysis and geometry, Springer, New York, 2012, pp. 51–67. 38, 52

[Beu79] Frits Beukers, _A_ _note_ _on_ _the_ _irrationality_ _of_ _ζ_ (2) _and_ _ζ_ (3), Bull. London Math. Soc.
**11** (1979), no. 3, 268–272. 162

[Beu81], _Pad´e-approximations_ _in_ _number_ _theory_, Pad´e approximation and its applications, Amsterdam 1980 (Amsterdam, 1980), Lecture Notes in Math., vol. 888,
Springer, Berlin-New York, 1981, pp. 90–99. 192

[Beu84], _The values of polylogarithms_, Topics in classical number theory, Vol. I, II (Budapest, 1981), Colloq. Math. Soc. J´anos Bolyai, vol. 34, North-Holland, Amsterdam,
1984, pp. 219–228. 192

[Beu87], _Irrationality_ _proofs_ _using_ _modular_ _forms_, Ast´erisque (1987), no. 147-148,
271–283, 345, Journ´ees arithm´etiques de Besan¸con (Besan¸con, 1985). 19, 159, 161,
162

[Beu06], _A_ _refined_ _version_ _of_ _the_ _Siegel–Shidlovskii_ _theorem_, Ann. of Math. (2) **163**
(2006), no. 1, 369–379. 193, 194, 195

[BG06] Enrico Bombieri and Walter Gubler, _Heights_ _in_ _Diophantine_ _Geometry_, Cambridge
New Mathematical Monographs, no. 4, Cambridge University Press, 2006. 7, 23, 35,
60, 75, 76, 78, 91, 182, 190

[BGMN05] Franck Barthe, Olivier Gu´edon, Shahar Mendelson, and Assaf Naor, _A_ _probabilistic_

_approach_ _to_ _the_ _geometry_ _of_ _the_ _lp_ _[n][-ball]_ [,] [Ann.] [Probab.] **[33]** [(2005),] [no.] [2,] [480–513.] [59]

[BGS94] Jean-Benoˆıt Bost, Henri Gillet, and Christophe Soul´e, _Heights_ _of_ _projective_ _varieties_
_and_ _positive_ _Green_ _forms_, J. Amer. Math. Soc. **7** (1994), no. 4, 903–1027. 4, 137

[Bin16] Gal Binyamini, _Multiplicity_ _estimates:_ _a_ _Morse-theoretic_ _approach_, Duke Math. J.
**165** (2016), no. 1, 95–128. 53

[BLM13] St´ephane Boucheron, G´abor Lugosi, and Pascal Massart, _Concentration_ _inequalities_,
Oxford University Press, Oxford, 2013, A nonasymptotic theory of independence,
With a foreword by Michel Ledoux. 61

[BM80] W. Dale Brownawell and David W. Masser, _Multiplicity_ _estimates_ _for_ _analytic_ _func-_
_tions._ _II_, Duke Math. J. **47** (1980), no. 2, 273–295. 53

[BM83] Enrico Bombieri and Julia Mueller, _On_ _effective_ _measures_ _of_ _irrationality_ _for_ ~~[�]~~ _r_ _a/b_



_approach_ _to_ _the_ _geometry_ _of_ _the_ _l_ _[n]_



Enrico Bombieri and Julia Mueller, _On_ _effective_ _measures_ _of_ _irrationality_ _for_ _a/b_

_and_ _related_ _numbers_, J. Reine Angew. Math. **342** (1983), 173–196. 54


212 F. CALEGARI, V. DIMITROV, AND Y. TANG


[Bom81] Enrico Bombieri, _On_ _G-functions_, Recent progress in analytic number theory, Vol. 2
(Durham, 1979), Academic Press, London-New York, 1981, pp. 1–67. 57, 189, 190,
192

[Bom82], _On_ _the_ _Thue–Siegel–Dyson_ _theorem_, Acta Math. **148** (1982), 255–296. 54,
192

[Bom83], _On_ _Weil’s_ _“th´eor`eme_ _de_ _d´ecomposition”_, Amer. J. Math. **105** (1983), no. 2,
295–308. 190

[Bom93], _Effective_ _Diophantine_ _approximation_ _on_ **G** _m_, Ann. Scuola Norm. Sup. Pisa
Cl. Sci. (4) **20** (1993), no. 1, 61–89. 54

[Bor1914] ´Emile Borel, _Introduction_ _g´eom´etrique_ _`a_ _quelques_ _th´eories_ _physiques_, 1914. 59

[Bos99] Jean-Benoˆıt Bost, _Potential_ _theory_ _and_ _Lefschetz_ _theorems_ _for_ _arithmetic_ _surfaces_,
Ann. Sci. Ecole [´] Norm. Sup. (4) **32** (1999), no. 2, 241–312. 98, 131

[Bos01], _Algebraic_ _leaves_ _of_ _algebraic_ _foliations_ _over_ _number_ _fields_, Publ. Math. Inst.
Hautes Etudes [´] Sci. (2001), no. 93, 161–221. 44, 94, 96, 97, 132, 133, 134

[Bos04], _Germs_ _of_ _analytic_ _varieties_ _in_ _algebraic_ _varieties:_ _canonical_ _metrics_ _and_
_arithmetic_ _algebraization_ _theorems_, Geometric aspects of Dwork theory. Vol. I, Walter
de Gruyter, Berlin, 2004, pp. 371–418. 44, 132

[Bos20], _Theta_ _invariants_ _of_ _Euclidean_ _lattices_ _and_ _infinite-dimensional_ _Hermit-_
_ian_ _vector_ _bundles_ _over_ _arithmetic_ _curves_, Progress in Mathematics, vol. 334,
Birkh¨auser/Springer, 2020. 13, 44, 45, 90, 94, 97, 98, 100, 105, 134, 136, 194

[Boy98] David W. Boyd, _Mahler’s_ _measure_ _and_ _special_ _values_ _of_ _L-functions_, Experiment.
Math. **7** (1998), no. 1, 37–82. 31

[BR89] Jean-Paul B´ezivin and Philippe Robba, _A_ _new_ _p-adic_ _method_ _for_ _proving_ _irrationality_
_and_ _transcendence_ _results_, Ann. of Math. (2) **129** (1989), no. 1, 151–160. 193, 195

[BR01] Keith Ball and Tanguy Rivoal, _Irrationalit´e_ _d’une_ _infinit´e_ _de_ _valeurs_ _de_ _la_ _fonction_
_zˆeta_ _aux_ _entiers_ _impairs_, Invent. Math. **146** (2001), no. 1, 193–207. 5, 51

[BV89] Jean-Michel Bismut and Eric [´] Vasserot, _The_ _asymptotics_ _of_ _the_ _Ray–Singer_ _analytic_
_torsion_ _associated_ _with_ _high_ _powers_ _of_ _a_ _positive_ _line_ _bundle_, Comm. Math. Phys. **125**
(1989), no. 2, 355–367. 98

[BZ19] David Broadhurst and Wadim Zudilin, _A_ _magnetic_ _double_ _integral_, J. Aust. Math.
Soc. **107** (2019), no. 1, 9–25. 198

[BZ20] Fran¸cois Brunault and Wadim Zudilin, _Many_ _variations_ _of_ _Mahler_ _measures—a_ _last-_
_ing_ _symphony_, Australian Mathematical Society Lecture Series, vol. 28, Cambridge
University Press, Cambridge, 2020. 4

[BZ22] Francis Brown and Wadim Zudilin, _On_ _cellular_ _rational_ _approximations_ _to_ _ζ_ (5), 2022,
`[https://arxiv.org/abs/2210.03391v2](https://arxiv.org/abs/2210.03391v2)` . 192

[Car54] Constantin Carath´eodory, _Theory of Functions of a Complex Variable. Vol. 2_, Chelsea
Publishing Co., New York, 1954, Translated by F. Steinhardt. 24, 152

[Cat1882] Eug`ene Charles Catalan, _Recherches_ _sur_ _la_ _constante_ _G,_ _et_ _sur_ _les_ _int´egrales_
_eul´eriennes_, M´emoires de l’Acad´emie Imp´eriale des Sciences de St. P´etersbourg **Tome**
**XXXI** (1882), 55 p. 154

[CC83] David V. Chudnovsky and Gregory V. Chudnovsky, _Rational_ _approximations_ _to_ _solu-_
_tions_ _of_ _linear_ _differential_ _equations_, Proc. Nat. Acad. Sci. U.S.A. **80** (1983), no. 16,
5158–5162. 38, 53, 54

[CC85a], _Applications_ _of_ _Pad´e_ _approximations_ _to_ _Diophantine_ _inequalities_ _in_ _values_
_of_ _G-functions_, Number theory (New York, 1983–84), Lecture Notes in Math., vol.
1135, Springer, Berlin, 1985, pp. 9–51. 52, 53, 57, 189, 190

[CC85b], _Applications of Pad´e approximations to the Grothendieck conjecture on linear_
_differential_ _equations_, Number theory (New York, 1983–84), Lecture Notes in Math.,
vol. 1135, Springer, Berlin, 1985, pp. 52–100. 37

[CC85c], _Pad´e_ _approximations_ _and_ _Diophantine_ _geometry_, Proc. Nat. Acad. Sci.
U.S.A. **82** (1985), no. 8, 2212–2216. 37

[CDT21] Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, _The_ _unbounded_ _denominators_
_conjecture_, 2021, `[https://arxiv.org/abs/2109.09040](https://arxiv.org/abs/2109.09040)` . 7, 8, 9, 11, 12, 13, 14, 15, 38,
40, 42, 43, 44, 60, 62, 66, 69, 70, 71, 72, 74, 77, 78, 79, 80, 81, 103, 133, 134, 196, 199

[CDT24], _Arithmetic_ _holonomy_ _bounds_ _and_ _the_ _irrationality_ _of_ _the_ 2 _-adic_ _ζ_ (5), 2024.
13, 67, 71, 94, 127, 192, 199, 206


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 213


[Che09] Huayi Chen, _Maximal_ _slope_ _of_ _tensor_ _product_ _of_ _Hermitian_ _vector_ _bundles_, J. Algebraic Geom. **18** (2009), no. 3, 575–603. 96

[Chu79] Gregory V. Chudnovsky, _Formules_ _d’Hermite_ _pour_ _les_ _approximants_ _de_ _Pad´e_ _de_ _log-_
_arithmes_ _et_ _de_ _fonctions_ _binˆomes,_ _et_ _mesures_ _d’irrationalit´e_, C. R. Acad. Sci. Paris
S´er. A-B **288** (1979), no. 21, A965–A967. 35, 51, 56, 174, 175

[Chu80], _Rational and Pad´e approximations to solutions of linear differential equations_
_and_ _the_ _monodromy_ _theory_, Complex analysis, microlocal calculus and relativistic
quantum theory (Proc. Internat. Colloq., Centre Phys., Les Houches, 1979), Lecture
Notes in Phys., vol. 126, Springer, Berlin-New York, 1980, pp. 136–169. 38, 52

[Chu83a], _Number theoretic applications of polynomials with rational coefficients defined_
_by_ _extremality_ _conditions_, Arithmetic and geometry, Vol. I, Progr. Math., vol. 35,
Birkh¨auser Boston, Boston, MA, 1983, pp. 61–105. 51, 198, 199

[Chu83b], _On_ _the_ _method_ _of_ _Thue–Siegel_, Ann. of Math. (2) **117** (1983), no. 2, 325–382.
35, 50, 51, 56, 175

[Chu05] Wenchang Chu, _Harmonic_ _number_ _identities_ _and_ _Hermite–Pad´e_ _approximations_ _to_
_the_ _logarithm_ _function_, J. Approx. Theory **137** (2005), no. 1, 42–56. 57

[Coh78] Henri Cohen, _D´emonstration_ _de_ _l’irrationalit´e_ _de_ _ζ_ (3) _(d’apr`es_ _R._ _Ap´ery)_, S´eminaire
de th´eorie des nombres de Grenoble **6** (1977–78), VI.1–9. 3, 18

[Coo12] Shaun Cooper, _Sporadic_ _sequences,_ _modular_ _forms_ _and_ _new_ _series_ _for_ 1 _/π_, Ramanujan J. **29** (2012), no. 1-3, 163–183. 197

[D`eb85] Pierre D`ebes, _Quelques_ _remarques_ _sur_ _un_ _article_ _de_ _Bombieri_ _concernant_ _le_ _th´eor`eme_
_de_ _d´ecomposition_ _de_ _Weil_, Amer. J. Math. **107** (1985), no. 1, 39–44. 190

[D`eb86], _G-fonctions_ _et_ _th´eor`eme_ _d’irreductibilit´e_ _de_ _Hilbert_, Acta Arith. **47** (1986),
no. 4, 371–402. 37, 190

[Den50] Jacques Deny, _Les_ _potentiels_ _d’´energie_ _finie_, Acta Math. **82** (1950), 107–183. 125

[DF87] Persi Diaconis and David Freedman, _A_ _dozen_ _de_ _Finetti-style_ _results_ _in_ _search_ _of_ _a_
_theory_, Ann. Inst. H. Poincar´e Probab. Statist. **23** (1987), no. 2, 397–423. 59

[DGS94] Bernard Dwork, Giovanni Gerotto, and Francis J. Sullivan, _An_ _introduction_ _to_ _G-_
_functions_, Annals of Mathematics Studies, vol. 133, Princeton University Press,
Princeton, NJ, 1994. 8, 18, 52, 53, 57, 189

[DHKK22] Sinnou David, Noriko Hirata-Kohno, and Makoto Kawashima, _Linear_ _forms_ _in_ _poly-_

_logarithms_, Ann. Sc. Norm. Super. Pisa Cl. Sci. **XXIII** (2022), no. 5, 1447–1490.
192

[Dir1837] Peter Gustav Lejeune Dirichlet, _Beweis_ _des_ _Satzes,_ _dass_ _jede_ _unbegrenzte_ _arith-_
_metische_ _Progression,_ _deren_ _erstes_ _Glied_ _und_ _Differenz_ _ganze_ _Zahlen_ _ohne_ _gemein-_
_schaftlichen_ _Factor_ _sind,_ _unendlich_ _viele_ _Primzahlen_ _enth¨alt_, 1837. 3

[dlVP49] Charles-Jean de la Vall´ee-Poussin, _Le_ _potentiel_ _logarithmique_ _—_ _balayage_ _et_
_repr´esentation_ _conforme_, 1949. 126

[DT97] Michael Drmota and Robert F. Tichy, _Sequences,_ _discrepancies_ _and_ _applications_, Lecture Notes in Mathematics, vol. 1651, Springer-Verlag, Berlin, 1997. 60

[DV01] Lucia Di Vizio, _Sur_ _la_ _th´eorie_ _g´eom´etrique_ _des_ _G-fonctions._ _Le_ _th´eor`eme_ _de_ _Chud-_
_novsky_ _`a_ _plusieurs_ _variables_, Math. Ann. **319** (2001), no. 1, 181–213. 52, 189, 192

[Dwo99] Bernard M. Dwork, _On_ _the_ _size_ _of_ _differential_ _modules_, Duke Math. J. **96** (1999),
no. 2, 225–239.

[Dys47] Freeman John Dyson, _The_ _approximation_ _to_ _algebraic_ _numbers_ _by_ _rationals_, Acta
Math. **79** (1947), 225–240. 192

[DZ14] Simon Dauguet and Wadim Zudilin, _On_ _simultaneous_ _diophantine_ _approximations_ _to_
_ζ_ (2) _and_ _ζ_ (3), J. Number Theory **145** (2014), 362–387. 85

[Ell06] Richard S. Ellis, _Entropy,_ _large_ _deviations,_ _and_ _statistical_ _mechanics_, Classics in
Mathematics, Springer-Verlag, Berlin, 2006, Reprint of the 1985 original. 61, 94

[Eul1735] Leonhard Euler, _De_ _summis_ _serierum_ _reciprocarum_, 1735. 3

[Fis04] St´ephane Fischler, _Irrationalit´e_ _de_ _valeurs_ _de_ _zˆeta_ _(d’apr`es_ _Ap´ery,_ _Rivoal,_ _. . . )_,
Ast´erisque (2004), no. 294, vii, 27–62. 51

[FPLL11a] Ulises Fidalgo Prieto and Guillermo Tom´as L´opez-Lagomasino, _Nikishin_ _systems_ _are_

_perfect_, Constructive Approximation **34** (2011), no. 3, 297–356. 51

[FPLL11b], _Nikishin_ _systems_ _are_ _perfect._ _The_ _case_ _of_ _unbounded_ _and_ _touching_ _supports_,
J. Approx. Theory **163** (2011), no. 6, 779–811. 51


214 F. CALEGARI, V. DIMITROV, AND Y. TANG


[FR03] St´ephane Fischler and Tanguy Rivoal, _Approximants_ _de_ _Pad´e_ _et_ _s´eries_ _hy-_
_perg´eom´etriques_ _´equilibr´ees_, J. Math. Pures Appl. (9) **82** (2003), no. 10, 1369–1394.
51, 192

[FR17], _On_ _the_ _denominators_ _of_ _the_ _Taylor_ _coefficients_ _of_ _G-functions_, Kyushu J.
Math. **71** (2017), no. 2, 287–298. 12, 189

[FR18], _Rational_ _approximation_ _to_ _values_ _of_ _G-functions,_ _and_ _their_ _expansions_ _in_
_integer_ _bases_, Manuscripta Math. **155** (2018), no. 3-4, 579–595. 190

[FR21], _Linear_ _independence_ _of_ _values_ _of_ _G-functions,_ _II:_ _outside_ _the_ _disk_ _of_ _conver-_
_gence_, Ann. Math. Qu´e. **45** (2021), no. 1, 53–93. 195

[Fug60] Bent Fuglede, _The_ _logarithmic_ _potential_ _in_ _higher_ _dimensions_, Mat.-Fys. Medd.
Danske Vid. Selsk. **33** (1960), no. 1, 14. 125, 126

[FW94] Gerd Faltings and Gisbert W¨ustholz, _Diophantine_ _approximations_ _on_ _projective_
_spaces_, Invent. Math. **116** (1994), no. 1-3, 109–138. 60

[FW08] Peter J. Forrester and S. Ole Warnaar, _The_ _importance_ _of_ _the_ _Selberg_ _integral_, Bull.
Amer. Math. Soc. (N.S.) **45** (2008), no. 4, 489–534. 198, 199

[Gal74] Alexander Ivanovich Galoˇckin, _Lower_ _bounds_ _of_ _polynomials_ _in_ _the_ _values_ _of_ _a_ _certain_
_class_ _of_ _analytic_ _functions_, Mat. Sb. (N.S.) **95(137)** (1974), 396–417, 471. 189, 191

[Gal75], _Lower_ _bounds_ _of_ _linear_ _forms_ _of_ _the_ _values_ _of_ _certain_ _G-functions_, Mat.
Zametki **18** (1975), no. 4, 541–552. 191

[Gal96], _Lower_ _bounds_ _for_ _linear_ _forms_ _of_ _values_ _of_ _G-functions_, Vestnik Moskov.
Univ. Ser. I Mat. Mekh. (1996), no. 3, 23–29, 91, in Russian. 191

[Gol69] Gennady Mikhailovich Goluzin, _Geometric_ _Theory_ _of_ _Functions_ _of_ _a_ _Complex_ _Vari-_
_able_, Translations of Mathematical Monographs, Vol. 26, American Mathematical
Society, Providence, R.I., 1969. 210

[Gro07] Misha Gromov, _Metric_ _structures_ _for_ _Riemannian_ _and_ _non-Riemannian_ _spaces_, English ed., Modern Birkh¨auser Classics, Birkh¨auser Boston, Inc., Boston, MA, 2007,
Based on the 1981 French original, With appendices by M. Katz, P. Pansu and S.
Semmes, Translated from the French by Sean Michael Bates. 59

[GS92] Henri Gillet and Christophe Soul´e, _An_ _arithmetic_ _Riemann-Roch_ _theorem_, Invent.
Math. **110** (1992), no. 3, 473–543. 98

[Had1899] Jacques Hadamard, _Th´eor`eme_ _sur_ _les_ _s´eries_ _enti`eres_, Acta Math. **22** (1899), no. 1,
55–63. 176, 178

[Hat93] Masayoshi Hata, _Rational_ _approximations_ _to_ _the_ _dilogarithm_, Trans. Amer. Math.
Soc. **336** (1993), no. 1, 363–387. 25

[Hat98], _The_ _irrationality_ _of_ log(1 + 1 _/q_ ) log(1 _−_ 1 _/q_ ), Trans. Amer. Math. Soc. **350**
(1998), no. 6, 2311–2327. 191, 193

[Her1874] Charles Hermite, _Sur_ _la_ _fonction_ _exponentielle_, 1874. 4, 35, 50, 55

[Her1893], _Sur_ _la_ _g´en´eralisation_ _des_ _fractions_ _continues_ _alg´ebriques_, Annali di Matematica, 2 [e] s´erie, **XXI** (1893), 289–308, Extrait d’une lettre `a M. Pincherle. 35, 50

[Her1917], _Oeuvres_, 1917.

[Hil62] Einar Hille, _Analytic_ _function_ _theory._ _Vol._ _II_, Introductions to Higher Mathematics,
Ginn and Company, Boston, Mass.-New York-Toronto, 1962. 125

[Hoe63] Wassily Hoeffding, _Probability_ _inequalities_ _for_ _sums_ _of_ _bounded_ _random_ _variables_, J.
Amer. Statist. Assoc. **58** (1963), 13–30. 61

[HPHP11] Khodabakhsh Hessami Pilehrood and Tatiana Hessami Pilehrood, _Bivariate_ _identities_
_for_ _values_ _of_ _the_ _Hurwitz_ _zeta_ _function_ _and_ _supercongruences_, Electron. J. Combin.
**18** (2011), no. 2, Paper 35, 30. 3

[Jac1859] Carl Gustav Jacob Jacobi, _Untersuchungen_ _¨uber_ _die_ _Differentialgleichung_ _der_ _hyper-_
_geometrischen_ _Reihe_, J. Reine Angew. Math. **56** (1859), 149–165. 55, 57

[Jag64] Hendrik Jager, _A_ _multidimensional_ _generalization_ _of_ _the_ _Pad´e_ _table._ _I–VI_, Indag.
Math. **26** (1964), 193–249, Nederl. Akad. Wetensch. Proc. Ser. A **67** . 51, 57

[Kat72] Nicholas M. Katz, _Algebraic_ _solutions_ _of_ _differential_ _equations_ _(p-curvature_ _and_ _the_
_Hodge_ _filtration)_, Invent. Math. **18** (1972), 1–118. 12

[Kol59] Ellis R. Kolchin, _Rational_ _approximation_ _to_ _solutions_ _of_ _algebraic_ _differential_ _equa-_
_tions_, Proc. Amer. Math. Soc. **10** (1959), 238–244. 38, 51

[KZ01] Maxim Kontsevich and Don Zagier, _Periods_, Mathematics unlimited—2001 and beyond, Springer, Berlin, 2001, pp. 771–808. 3, 161


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 215


[Lan66] Serge Lang, _Introduction_ _to_ _transcendental_ _numbers_, Addison-Wesley Publishing Co.,
Reading, Mass.-London-Don Mills, Ont., 1966. 51

[Lan72] Naum S. Landkof, _Foundations of modern potential theory_, Die Grundlehren der mathematischen Wissenschaften, vol. Band 180, Springer-Verlag, New York-Heidelberg,
1972, Translated from the Russian by A. P. Doohovskoy. 125

[Led01] Michel Ledoux, _The_ _concentration_ _of_ _measure_ _phenomenon_, Mathematical Surveys
and Monographs, vol. 89, American Mathematical Society, Providence, RI, 2001. 59,
61

[Leg1794] Adrien-Marie Legendre, _El´ements_ _de_ _G´eom´etrie_, 1794. 4

[Lin1882] Ferdinand von Lindemann, _Uber_ _[¨]_ _die_ _Zahl_ _π_, Math. Ann. **20** (1882), no. 2, 213–225.
3, 4

[Lys18] Vladimir Genrikhovich Lysov, _On_ _Diophantine_ _approximants_ _for_ _the_ _product_ _of_ _log-_
_arithms_, 2018, `[https://keldysh.ru/papers/2018/prep2018_158.pdf](https://keldysh.ru/papers/2018/prep2018_158.pdf)` (in Russian),
pp. 1–20. 191

[Mah53] Kurt Mahler, _On_ _the_ _approximation_ _of_ _π_, Indag. Math. **15** (1953), 30–42, Nederl.
Akad. Wetensch. Proc. Ser. A **56** . 51

[Mah68], _Perfect_ _systems_, Compositio Math. **19** (1968), 95–166. 50

[Mah76], _Lectures_ _on_ _transcendental_ _numbers_, Lecture Notes in Mathematics, vol. Vol.
546, Springer-Verlag, Berlin-New York, 1976. 51

[Mah19a], _Ein_ _Beweis_ _der_ _Transzendenz_ _der_ _P_ _-adischen_ _Exponentialfunktion_, Doc.
Math. (2019), 325–331, Reprint of the original 1933 paper. 21

[Mah19b], _On_ _the_ _approximation_ _of_ _logarithms_ _of_ _algebraic_ _numbers_, Doc. Math. (2019),
527–555, Reprint of the original 1953 paper. 51

[Mai1906] ´Edmond Maillet, _Introduction `a la th´eorie des nombres transcendants et des propri´et´es_
_arithm´etiques_ _des_ _fonctions_, 1906. 51

[Mai27] Wilhelm Maier, _Potenzreihen_ _irrationalen_ _Grenzwertes_, J. Reine Angew. Math. **156**
(1927), 93–148. 25

[Mas16] David W. Masser, _Auxiliary_ _polynomials_ _in_ _number_ _theory_, Cambridge Tracts in
Mathematics, vol. 207, Cambridge University Press, Cambridge, 2016. 57, 182

[Mat97] Lutz Mattner, _Strict definiteness of integrals via complete monotonicity of derivatives_,
Trans. Amer. Math. Soc. **349** (1997), no. 8, 3321–3342. 126

[Mil82] John Milnor, _Hyperbolic_ _geometry:_ _the_ _first_ _150_ _years_, Bull. Amer. Math. Soc. (N.S.)
**6** (1982), no. 1, 9–24. 4

[Mil83], _On_ _polylogarithms,_ _Hurwitz_ _zeta_ _functions,_ _and_ _the_ _Kubert_ _identities_, Enseign. Math. (2) **29** (1983), no. 3-4, 281–322. 4

[Mil92] Vitali Milman, _Dvoretzky’s_ _theorem—thirty_ _years_ _later_, Geom. Funct. Anal. **2** (1992),
no. 4, 455–479. 59

[MS86] Vitali Milman and Gideon Schechtman, _Asymptotic_ _theory_ _of_ _finite-dimensional_
_normed_ _spaces_, Lecture Notes in Mathematics, vol. 1200, Springer-Verlag, Berlin,
1986, With an appendix by M. Gromov. 59

[Nag97] Makoto Nagata, _Regular_ _singularities_ _in_ _G-function_ _theory_, Analytic number theory
(Kyoto, 1996), London Math. Soc. Lecture Note Ser., vol. 247, Cambridge Univ. Press,
Cambridge, 1997, pp. 321–336. 192

[Nai82] Mohan Nair, _A_ _new_ _method_ _in_ _elementary_ _prime_ _number_ _theory_, J. London Math.
Soc. (2) **25** (1982), no. 3, 385–391. 199

[Nes88] Yuri V. Nesterenko, _Estimates_ _for_ _the_ _number_ _of_ _zeros_ _of_ _certain_ _functions_, New advances in transcendence theory (Durham, 1986), Cambridge Univ. Press, Cambridge,
1988, pp. 263–269. 53

[Nes96], _Modular_ _functions_ _and_ _transcendence_ _questions_, Mat. Sb. **187** (1996), no. 9,
65–96. 53

[Nes08], _Algebraic_ _independence_ _of_ _p-adic_ _numbers_, Izv. Ross. Akad. Nauk Ser. Mat.
**72** (2008), no. 3, 159–174. 21

[Nes16], _On_ _Catalan’s_ _constant_, Trudy Mat. Inst. Steklova **292** (2016), no. Algebra,
Geometriya i Teoriya Chisel, 159–176. 154, 163

[Nes19], _Mahler_ _and_ _transcendence:_ _Effective_ _constructions_ _in_ _transcendental_ _number_
_theory_, Doc. Math. (2019), 123–148. 21

[Nev70] Rolf Nevanlinna, _Analytic_ _Functions_, Die Grundlehren der mathematischen Wissenschaften, Springer-Verlag, New York-Berlin, 1970. 91, 210


216 F. CALEGARI, V. DIMITROV, AND Y. TANG


[Nie1909] Niels Nielsen, _Der_ _eulersche_ _dilogarithmus_ _und_ _seine_ _verallgemeinerungen:_ _Eine_
_monographie_, Nova Acta Leop. **90** (1909), 121–212. 155

[Nik80] Evgeny Mikhailovich Nikiˇsin, _Simultaneous_ _Pad´e_ _approximants_, Mat. Sb. (N.S.)
**113(155)** (1980), no. 4(12), 499–519, 637. 51

[NP01] Yuri V. Nesterenko and Patrice Philippon (eds.), _Introduction_ _to_ _algebraic_ _indepen-_
_dence_ _theory_, Lecture Notes in Mathematics, vol. 1752, Springer-Verlag, Berlin, 2001,
With contributions from F. Amoroso, D. Bertrand, W. D. Brownawell, G. Diaz, M.
Laurent, Yuri V. Nesterenko, K. Nishioka, Patrice Philippon, G. R´emond, D. Roy and
M. Waldschmidt. 53

[NS91] Evgeny Mikhailovich Nikiˇsin and Vladimir Nikolaevich Sorokin, _Rational_ _approxima-_
_tions_ _and_ _orthogonality_, Translations of Mathematical Monographs, vol. 92, American
Mathematical Society, Providence, RI, 1991, Translated from the Russian by Ralph
P. Boas. 51, 125

[Osg85] Charles F. Osgood, _Sometimes_ _effective_ _Thue–Siegel-Roth–Schmidt–Nevanlinna_
_bounds,_ _or_ _better_, J. Number Theory **21** (1985), no. 3, 347–389. 38, 53

[Phi91] Patrice Philippon, _Sur_ _des_ _hauteurs_ _alternatives._ _I_, Math. Ann. **289** (1991), no. 2,
255–283. 4

[P´ol1923] George P´olya, _Sur_ _les_ _s´eries_ _enti`eres_ _a_ _coefficients_ _enti`ers_, Proc. London Math. Soc.
(2) **21** (1923), 22–38. 7, 68

[P´ol28], _¨Uber_ _gewisse_ _notwendige_ _Determinantenkriterien_ _f¨ur_ _die_ _Fortsetzbarkeit_
_einer_ _Potenzreihe_, Math. Ann. **99** (1928), no. 1, 687–706. 8

[Pom69] Christian Pommerenke, _Hankel_ _determinants_ _and_ _meromorphic_ _functions_, Mathematika **16** (1969), 158–166. 8

[PR21] Marc Pr´evost and Tanguy Rivoal, _Diagonal_ _convergence_ _of_ _the_ _remainder_ _Pad´e_ _ap-_
_proximants_ _for_ _the_ _Hurwitz_ _zeta_ _function_, J. Number Theory **222** (2021), 346–361.
192

[Pr´e96] Marc Pr´evost, _A_ _new_ _proof_ _of_ _the_ _irrationality_ _of_ _ζ_ (2) _and_ _ζ_ (3) _using_ _Pad´e_ _approxi-_
_mants_, J. Comput. Appl. Math. **67** (1996), no. 2, 219–235. 192

[PS98] A. N. Parshin and I. R. Shafarevich, _Number_ _theory._ _IV_, Encyclopaedia of Mathematical Sciences, vol. 44, Springer-Verlag, Berlin, 1998, Transcendental Numbers, _by Naum_
_I._ _Fel’dman_ _and_ _Yuri_ _V._ _Nesterenko_, A translation of _Number_ _theory._ _4_ _(Russian)_,
Ross. Akad. Nauk, Vseross. Inst. Nauchn. i Tekhn. Inform., Moscow, Translation by
N. Koblitz. 57, 190

[PZ84] Alberto Perelli and Umberto Zannier, _On_ _recurrent_ _mod_ _p_ _sequences_, J. Reine Angew.
Math. **348** (1984), 135–146. 13, 17, 37, 44, 206, 209

[Rie38] Marcel Riesz, _Int´egrales_ _de_ _Riemann–Liouville_ _et_ _potentiels_, Acta sci. math. Szeged
**9** (1938), 1–42. 125, 126

[Riv00] Tanguy Rivoal, _La_ _fonction_ _zˆeta_ _de_ _Riemann_ _prend_ _une_ _infinit´e_ _de_ _valeurs_ _irra-_
_tionnelles_ _aux_ _entiers_ _impairs_, C. R. Acad. Sci. Paris S´er. I Math. **331** (2000), no. 4,
267–270. 5, 51

[Riv06], _Nombres d’Euler,_ _approximants de Pad´e et constante de Catalan_, Ramanujan
J. **11** (2006), no. 2, 199–214. 163

[Riv19], _Les_ _E-fonctions_ _et_ _G-fonctions_ _de_ _Siegel_, 2019, p. 77. 190

[Rob68] Raphael M. Robinson, _An_ _extension_ _of_ _P´olya’s_ _theorem_ _on_ _power_ _series_ _with_ _integer_
_coefficients_, Trans. Amer. Math. Soc. **130** (1968), 532–543. 68, 196

[Rot55] Klaus F. Roth, _Rational_ _approximations_ _to_ _algebraic_ _numbers_, Mathematika **2** (1955),
1–20; corrigendum, 168. 39

[Roy90] Ranjan Roy, _The_ _discovery_ _of_ _the_ _series_ _formula_ _for_ _π_ _by_ _Leibniz,_ _Gregory_ _and_ _Ni-_
_lakantha_, Math. Mag. **63** (1990), no. 5, 291–306. 3

[RR91] Svetlozar Rachev and Ludgar R¨uschendorf, _Approximate_ _independence_ _of_ _distribu-_
_tions_ _on_ _spheres_ _and_ _their_ _stability_ _properties_, Ann. Probab. **19** (1991), no. 3, 1311–
1337. 59

[RT86] Georges Rhin and Philippe Toffin, _Approximants_ _de_ _Pad´e_ _simultan´es_ _de_ _logarithmes_,
J. Number Theory **24** (1986), no. 3, 284–297. 192

[RV96] Georges Rhin and Carlo Viola, _On_ _a_ _permutation_ _group_ _related_ _to_ _ζ_ (2), Acta Arith.
**77** (1996), no. 1, 23–56. 85

[RV05], _The_ _permutation_ _group_ _method_ _for_ _the_ _dilogarithm_, Ann. Sc. Norm. Super.
Pisa Cl. Sci. (5) **4** (2005), no. 3, 389–437. 25


THE LINEAR INDEPENDENCE OF 1, _ζ_ (2), AND _L_ (2 _, χ−_ 3) 217


[RV19], _Linear_ _independence_ _of_ _1,_ Li1 _and_ Li2, Mosc. J. Comb. Number Theory **8**
(2019), no. 1, 81–96. 25

[Sal07] Vladislav Kh. Salikhov, _On_ _the_ _irrationality_ _measure_ _of_ ln 3, Dokl. Akad. Nauk **417**
(2007), no. 6, 753–755. 29

[SB85] Jan Stienstra and Frits Beukers, _On_ _the_ _Picard–Fuchs_ _equation_ _and_ _the_ _formal_ _Brauer_
_group_ _of_ _certain_ _elliptic_ _K_ 3 _-surfaces_, Math. Ann. **271** (1985), no. 2, 269–304. 159

[Sch36] Theodor Schneider, _Uber_ _[¨]_ _die_ _Approximation_ _algebraischer_ _Zahlen_, J. Reine Angew.
Math. **175** (1936), 182–192. 39

[Sch66] Laurent Schwartz, _Th´eorie_ _des_ _distributions_, Publications de l’Institut de
Math´ematique de l’Universit´e de Strasbourg, vol. IX-X, Hermann, Paris, 1966, Nouvelle ´edition, enti´erement corrig´ee, refondue et augment´ee. 125

[Shi59] Andrei Borisovich Shidlovskii, _A_ _criterion_ _for_ _algebraic_ _independence_ _of_ _the_ _values_ _of_
_a_ _class_ _of_ _entire_ _functions_, Izv. Akad. Nauk SSSR Ser. Mat. **23** (1959), 35–66. 38,
46, 51

[Shi89], _Transcendental_ _numbers_, De Gruyter Studies in Mathematics, vol. 12, Walter
de Gruyter & Co., Berlin, 1989, Translated from the Russian by Neal Koblitz, With
a foreword by W. Dale Brownawell. 38, 51

[Sie1921] Carl Ludwig Siegel, _Approximation_ _algebraischer_ _Zahlen_, Math. Z. **10** (1921), no. 3-4,
173–213. 39

[Sie37], _Die_ _Gleichung_ _ax_ _[n]_ _–by_ _[n]_ = _c_, Math. Ann. **114** (1937), no. 1, 57–68. 56, 57

[Sie49], _Transcendental Numbers_, Annals of Mathematics Studies, vol. No. 16, Princeton University Press, Princeton, NJ, 1949. 52

[Sor96] Vladimir Nikolaevich Sorokin, _On_ _the_ _measure_ _of_ _transcendency_ _of_ _the_ _number_ _π_ [2],
Mat. Sb. **187** (1996), no. 12, 87–120. 51

[Sor16], _On_ _Salikhov’s_ _integral_, Trans. Moscow Math. Soc. (2016), 107–126. 29, 85

[Sta23] _In_ _Pascal’s_ _triangle_ _without_ _the_ 1 _s,_ _what_ _is_ _the_ _sum_ _of_ _squares_ _of_ _reciprocals?_, Mathematics Stack Exchange, 2023, `[https://math.stackexchange.com/q/4828596](https://math.stackexchange.com/q/4828596)` (version:
2023-12-17). 3

[Sto74] Kenneth Stolarsky, _Algebraic_ _numbers_ _and_ _Diophantine_ _approximation_, Pure and Applied Mathematics, vol. No. 26, Marcel Dekker, Inc., New York, 1974. 60

[SZ90] Gideon Schechtman and Joel Zinn, _On_ _the_ _volume_ _of_ _the_ _intersection_ _of_ _two_ _L_ _[n]_ _p_ _[balls]_ [,]

Proc. Amer. Math. Soc. **110** (1990), no. 1, 217–224. 59

[Thu77] Axel Thue, _Selected_ _mathematical_ _papers_ _of_ _Axel_ _Thue_, Universitetsforlaget, Oslo–
Bergen–Tromsø, 1977, with an introduction by Carl Ludwig Siegel. 35, 56, 57

[Thu82] William P. Thurston, _Three-dimensional_ _manifolds,_ _Kleinian_ _groups_ _and_ _hyperbolic_
_geometry_, Bull. Amer. Math. Soc. (N.S.) **6** (1982), no. 3, 357–381. 4

[Thu97], _Three-dimensional_ _geometry_ _and_ _topology._ _Vol._ _1_, Princeton Mathematical
Series, vol. 35, Princeton University Press, Princeton, NJ, 1997, Edited by Silvio Levy.
4

[vdP80] Alfred van der Poorten, _Some_ _wonderful_ _formulae_ _. . ._ _footnotes_ _to_ _Ap´ery’s_ _proof_ _of_ _the_
_irrationality_ _of_ _ζ_ (3), S´eminaire Delange-Pisot-Poitou, 20e ann´ee: 1978/1979. Th´eorie
des nombres, Fasc. 2 (French), Secr´etariat Math., Paris, 1980, pp. Exp. No. 29, 7.
174

[vdP79], _A_ _proof_ _that_ _Euler_ _missed. . .Ap´ery’s_ _proof_ _of_ _the_ _irrationality_ _of_ _ζ_ (3), Math.
Intelligencer **1** (1978/79), no. 4, 195–203, An informal report. 3, 5, 18, 174

[Vio04] Carlo Viola, _The_ _arithmetic_ _of_ _Euler’s_ _integrals_, Riv. Mat. Univ. Parma (7) **3*** (2004),
119–149. 85

[Wan04] Julie Tzu-Yueh Wang, _An_ _effective_ _Schmidt’s_ _subspace_ _theorem_ _over_ _function_ _fields_,
Math. Z. **246** (2004), no. 4, 811–844. 38, 54

[Wei1885] Karl Weierstrass, _Zu_ _Lindemann’s_ _Abhandlung:_ _‘ Uber_ _[¨]_ _die_ _Ludolph’sche_ _Zahl”._,
Sitzungsberichte der K¨oniglich Preussischen Akademie der Wissen-schaften zu Berlin
**5** (1885), no. 2, 1067–1085. 3, 4

[Wei77] Andr´e Weil, _Remarks_ _on_ _Hecke’s_ _lemma_ _and_ _its_ _use_, Algebraic number theory (Kyoto
Internat. Sympos., Res. Inst. Math. Sci., Univ. Kyoto, Kyoto, 1976), Japan Soc.
Promotion Sci., Tokyo, 1977, pp. 267–274. 161

[Wir71] Eduard Wirsing, _On_ _approximations_ _of_ _algebraic_ _numbers_ _by_ _algebraic_ _numbers_ _of_
_bounded_ _degree_, 1969 Number Theory Institute (Proc. Sympos. Pure Math., Vol. XX,


218 F. CALEGARI, V. DIMITROV, AND Y. TANG


State Univ. New York, Stony Brook, N.Y., 1969), Proc. Sympos. Pure Math., vol.
Vol. XX, Amer. Math. Soc., Providence, RI, 1971, pp. 213–247. 39, 60, 61

[Zag09] Don Zagier, _Integral_ _solutions_ _of_ _Ap´ery-like_ _recurrence_ _equations_, Groups and symmetries, CRM Proc. Lecture Notes, vol. 47, Amer. Math. Soc., Providence, RI, 2009,
pp. 349–366. 1, 6, 10, 18, 159, 161, 162, 163, 164, 199

[Zan09] Umberto Zannier, _Lecture_ _notes_ _on_ _Diophantine_ _analysis_, Appunti. Scuola Normale
Superiore di Pisa (Nuova Serie) [Lecture Notes. Scuola Normale Superiore di Pisa (New
Series)], vol. 8, Edizioni della Normale, Pisa, 2009, With an appendix by Francesco
Amoroso. 57

[Zan14] Umberto Zannier (ed.), _On_ _some_ _applications_ _of_ _Diophantine_ _approximations_,
Quaderni/Monographs, vol. 2, Edizioni della Normale, Pisa, 2014, A translation of
Carl Ludwig Siegel’s “Uber [¨] einige Anwendungen diophantischer Approximationen”
by Clemens Fuchs, With a commentary and the article “Integral points on curves:
Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier. 8, 25, 52, 55,
182, 189

[Zha95] Shouwu Zhang, _Positive_ _line_ _bundles_ _on_ _arithmetic_ _varieties_, J. Amer. Math. Soc. **8**
(1995), no. 1, 187–221. 98, 131

[Zud01] Wadim Zudilin, _One_ _of_ _the_ _numbers_ _ζ_ (5) _,_ _ζ_ (7) _,_ _ζ_ (9) _,_ _ζ_ (11) _is_ _irrational_, Uspekhi Mat.
Nauk **56** (2001), no. 4(340), 149–150. 5

[Zud03], _An_ _Ap´ery-like_ _difference_ _equation_ _for_ _Catalan’s_ _constant_, Electron. J. Combin. **10** (2003), Research Paper 14, 10. 163

[Zud14], _Two_ _hypergeometric_ _tales_ _and_ _a_ _new_ _irrationality_ _measure_ _of_ _ζ_ (2), Ann.
Math. Qu´e. **38** (2014), no. 1, 101–117. 85, 192

[Zud17], _A_ _determinantal_ _approach_ _to_ _irrationality_, Constr. Approx. **45** (2017), no. 2,
301–310. 8, 23, 28, 163

_Email_ _address_ : `fcale@math.uchicago.edu`


The University of Chicago, 5734 S University Ave, Chicago, IL 60637, USA


_Email_ _address_ : `dimitrov@caltech.edu`


Department of Mathematics, California Institute of Technology, Pasadena, CA

91125, USA


_Email_ _address_ : `yungqing.tang@berkeley.edu`


Department of Mathematics, University of California, Berkeley, Evans Hall, Berke
ley, CA 94720, USA


