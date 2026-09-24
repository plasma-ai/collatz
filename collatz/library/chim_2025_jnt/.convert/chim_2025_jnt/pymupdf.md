Journal of Number [Theory](https://doi.org/10.1016/j.jnt.2024.07.012) 266 (2025) 295–349


Contents lists available at [ScienceDirect](http://www.ScienceDirect.com/)

## Journal of Number Theory


journal homepage: [www.elsevier.com/locate/jnt](http://www.elsevier.com/locate/jnt)


General Section

# Lower bounds for linear forms in two p -adic logarithms


Kwok Chi Chim


_Institute_ _of_ _Analysis_ _and_ _Number_ _Theory,_ _Graz_ _University_ _of_ _Technology,_
_Steyrergasse_ _30/II,_ _8010_ _Graz,_ _Austria_


a r t i c l e i n f - a b s t r a c t



_Article_ _history:_
Received 18 September 2019
Received in revised form 30 June
2024
Accepted 30 July 2024
Available online 21 August 2024
Communicated by L. Smajlovic


_MSC:_
11J86
11J61


_Keywords:_
_p_ -adic logarithmic form
Linear forms in logarithms
Baker’s method
Approximation in non-Archimedean
valuations


Contents



We prove explicit lower bounds for linear forms in two _p_ adic logarithms. More specifically, we establish explicit lower
bounds for the _p_ -adic distance between two integral powers
of algebraic numbers, that is, _|Λ|p_ = _|α_ _[b]_ 1 [1] _−_ _α_ _[b]_ 2 [2] _[|][p]_ [(and]

corresponding explicit upper bounds for _vp_ ( _Λ_ )), where _α_ 1 _,_ _α_ 2
are numbers that are algebraic over Q and _b_ 1 _,_ _b_ 2 are positive
rational integers.
This work is a _p_ -adic analogue of Gouillon’s explicit lower
bounds in the complex case. Our upper bound for _vp_ ( _Λ_ ) has
an explicit constant of reasonable size and the dependence of
the bound on _B_ (a quantity depending on _b_ 1 and _b_ 2) is log _B_,
instead of (log _B_ ) [2] as in the work of Bugeaud and Laurent in
1996.
© 2024 The Author. Published by Elsevier Inc. This is an

open access article under the CC BY-NC-ND license
[(http://creativecommons.org/licenses/by-nc-nd/4.0/).](http://creativecommons.org/licenses/by-nc-nd/4.0/)



1. Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 296
2. Statements of the results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 297
3. Background on the _p_ -adic setting, multiplicity estimates and the Δ-functions . . . . . . . . . 302
4. Construction of matrices . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 307
5. Arithmetic lower bound for _|γ|p_ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 312


_E-mail_ _addresses:_ [chim@math.tugraz.at,](mailto:chim@math.tugraz.at) [chim@alumni.tugraz.at.](mailto:chim@alumni.tugraz.at)


[https://doi.org/10.1016/j.jnt.2024.07.012](https://doi.org/10.1016/j.jnt.2024.07.012)
0022-314X/© 2024 The Author. Published by Elsevier Inc. This is an open access article under the CC
BY-NC-ND license [(http://creativecommons.org/licenses/by-nc-nd/4.0/).](http://creativecommons.org/licenses/by-nc-nd/4.0/)


296 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


6. Analytic upper bound for _|γ|p_ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 318
7. Proof of the Main Proposition . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 332
8. Preparation for the proof of Theorem 2.1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 333
9. Proof of Theorem 2.1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 341
10. Variants of Theorem 2.1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 345
Data availability . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 348
Acknowledgments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 348
References . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 348


1. Introduction


In the 1960s, Baker [1–4] published a series of papers on linear forms in logarithms.
He obtained in [2, Theorem 3] that


_|Λ|_ = _|β_ 1 log _α_ 1 + _. . ._ + _βn_ log _αn| > Ce_ _[−]_ [(log] _[ h]_ [)] _[κ]_ _,_


where _α_ 1, _. . ._, _αn_ are non-zero algebraic numbers such that log _α_ 1 _,_ _. . ._ _,_ log _αn_ are linearly
independent over the rationals, _β_ 1, _. . ._, _βn_ are algebraic numbers not all 0 with degrees at
most _d_, _h_ denotes the maximum of the classical (naive) heights of _β_ 1 _,_ _. . ._ _,_ _βn_, _κ_ _>_ 2 _n_ +1
( _n_ _≥_ 2) and _C_ = _C_ ( _n,_ _α_ 1 _,_ _. . ._ _,_ _αn,_ _κ,_ _d_ ) _>_ 0 is an effectively computable number.

Further investigations were performed subsequently by other mathematicians. In
particular, Baker and Wüstholz [5] refined the lower bound for log _|Λ|_, where _|Λ|_ =
_|b_ 1 log _α_ 1 + _· · ·_ + _bn_ log _αn|_, with an explicit constant _C_ ( _n,_ _d_ ) and a dependence on
log _B_, where _d_ is the degree of the field generated by _α_ 1 _,_ _. . ._ _,_ _αn_ over Q, _B_ _≥_
max _{|b_ 1 _|,_ _. . ._ _,_ _|bn|,_ _e}_ and _b_ 1 _,_ _. . ._ _,_ _bn_ are rational integers (not all 0). This was a vast
improvement to lower bounds which had a worse dependence on _B_ than log _B_ or had
an additional factor of log Ω _[′]_ (where Ω _[′]_ = log _A_ 1 _· · ·_ log _An−_ 1 with _Ai_ being an upper
bound for the height of _αi_ ) in preceding publications by other mathematicians especially
Baker’s original results [1–4]. The final structure for the lower bound for linear forms in
logarithms without an explicit determination of the constant _C_ ( _n,_ _d_ ) involved has been
established by Wüstholz [26] by applying his theory of multiplicity estimates on group
varieties [27], and the precise determination of that constant is the central aspect of [5]
(see also [6]). Other results on the lower bound of linear forms in _n_ logarithms with a dependence on log _B_ and explicit constants include [19,25]. For an extensive account on the
historical development, see [28]. An extension generalizing studies on logarithmic forms
to the _p_ -adic domain has also been developed. In particular, Kunrui Yu [32–35] obtained
_p_ -adic analogues of the results of Baker and Wüstholz [5] and subsequent improvement.

There is also another line of work which starts with the results of Mignotte and
Waldschmidt [20]. With their technique, the dependence on _B_ in the bound is (log _B_ ) [2]

rather than log _B_, but the constants are much smaller. So for many problems, lower
bounds for linear forms in logarithms obtained are sharper when _B_ is not too large
and are practical. In the early 1990’s, Laurent introduced his method of interpolation
determinants, which when applied to linear forms in two logarithms provided further


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 297


improvements to the size of the constants. In particular, his study in [14] was for _n_ = 2,
with


_|Λ|_ = _|b_ 2 log _α_ 2 _−_ _b_ 1 log _α_ 1 _|,_


where _α_ 1 _,_ _α_ 2 _≥_ 1 are two real and multiplicatively independent algebraic numbers, _b_ 1 and
_b_ 2 are rational integers. The lower bound for log _|Λ|_ involves a dependence on (log _B_ ) [2]

(here _B_ has a different, but analogous, expression to that of Baker and Wüstholz [5])
but the numerical constant _C_ in the lower bound was greatly reduced to a size of less
than 100, compared to constants obtained by other results of linear forms in logarithms
for arbitrary _n_ when taking _n_ = 2. Further improvements on the constant were given by
Laurent, Mignotte and Nesterenko in [16] and Laurent in [15]. Bugeaud and Laurent [9]
obtained the _p_ -adic analogue.

In 2006, Gouillon [12] modified the methodology used in [14] and succeeded in obtaining lower bounds of linear forms in two logarithms where the dependence on _B_ is log _B_,
while the constant _C_ is of reasonable size.

The purpose of this paper is to obtain an analogue of Gouillon’s results for the nonArchimedean case. We manage to obtain lower bounds where the dependence on _B_
(that is, the quantity depending on _b_ 1 and _b_ 2) is _H_ (which is analogous to log _B_ ) and the
explicit constant is of reasonable size using the method of interpolation determinants.
This is the first explicit result for linear forms in two _p_ -adic logarithms with a dependence
on log _B_ instead of (log _B_ ) [2] by this method. We shall present our theorem (Theorem 2.1)
and the Main Proposition in Section 2.


2. Statements of the results


To begin with, we introduce some notations and the setting. Let _p_ be a prime number.
Denote by Q _p_ an algebraic closure of the _p_ -adic field Q _p_ . The field Q _p_ has the ultrametric
absolute value _|x|p_ = _p_ _[−][v][p]_ [(] _[x]_ [)], where _vp_ denotes the unique extension of the standard _p_ adic valuation in Q _p_ normalized by _vp_ ( _p_ ) = 1. Let _α_ 1, _α_ 2 be two numbers that are
algebraic over Q and we regard them as elements of the field Q _p_ in the _p_ -adic context.

We consider obtaining a lower bound for _|Λ|p_ with



_Λ_ = _α_ 1 _b_ 1 _−_ _α_ 2



_b_ 2 _,_



where _b_ 1 and _b_ 2 are positive rational integers. As in the complex case in [14] and [16],
we denote by _h_ ( _α_ ) the absolute logarithmic height of the complex algebraic number _α_,
that is,



_h_ ( _α_ ) = [1]

_d_





  - _d_

log _|a|_ +


_i_ =1




     

log max(1 _, |α_ [(] _[i]_ [)] _|_ )



_,_



where the minimal polynomial of _α_ over Q is written as _a_ [�] _[d]_ _i_ =1 [(] _[X]_ _[−]_ _[α]_ [(] _[i]_ [)][).]


298 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


The results depend in addition on several parameters related to the field K _v_ =
Q _p_ ( _α_ 1 _,_ _α_ 2). Denote by _e_ the ramification index of the valuation group from Q _p_ to K _v_ and
denote by _f_ the residue class degree, also known as the inertia degree, of the extension.
Denote by _κ_ _≥_ 0 the integer satisfying the inequalities


2 _e_
_p_ _[κ][−]_ [1] _≤_ (2.1)
_p −_ 1 _[< p][κ][.]_


Put


_D_ = [[][Q][(] _[α]_ [1] _[, α]_ [2][) :][ Q][]] _._

_f_



Denote _Uv_ as the multiplicative group of units K _[∗]_ _v_



Denote _Uv_ as the multiplicative group of units K _[∗]_ _v_ [(formed] [of] _[x]_ _[∈]_ [K] _[v]_ [with] _[v][p]_ [(] _[x]_ [)] [=] [0).]

Denote by _U_ [1] [the] [subgroup] [of] [principal] [units] [(for] [which] _[v][p]_ [(] _[x]_ _[−]_ [1)] _[>]_ [ 0).] [We] [assume] [that]



Denote by _Uv_ [1] [the] [subgroup] [of] [principal] [units] [(for] [which] _[v][p]_ [(] _[x]_ _[−]_ [1)] _[>]_ [ 0).] [We] [assume] [that]

_α_ 1 and _α_ 2 belong to _Uv_, that is



_vp_ ( _α_ 1) = _vp_ ( _α_ 2) = 0 (2.2)


in the rest of the paper. Denote by _g_ the smallest positive integer such that



_αi_



_g_ _∈_ _Uv_ 1 ( _i_ = 1 _,_ 2) _._ (2.3)



That is, we have _vp_ ( _α_ 1 _[g]_ _−_ 1) _>_ 0 and _vp_ ( _α_ 2 _[g]_ _−_ 1) _>_ 0. To show the existence, by [29,
Lemma 1.3], there exists _di_ _∈_ Z with 0 _≤_ _di_ _<_ _p_ _[f]_ _−_ 1 such that _vp_ ( _αiζ_ 0 _[d][i]_ _[−]_ [1)] _[>]_ [0]



Lemma 1.3], there exists _di_ _∈_ Z with 0 _≤_ _di_ _<_ _p_ _[f]_ _−_ 1 such that _vp_ ( _αiζ_ 0 _[i]_ _[−]_ [1)] _[>]_ [0]

for _i_ = 1 _,_ 2, where _ζ_ 0 is a ( _p_ _[f]_ _−_ 1)-th primitive root of unity. Let _g_ be the smallest
positive integer such that _d_ 0 _g_ _≡_ 0 mod _p_ _[f]_ _−_ 1 where _d_ 0 = ( _d_ 1 _,_ _d_ 2). Then _g_ is the
smallest positive integer such that _dig_ _≡_ 0 mod _p_ _[f]_ _−_ 1 for _i_ = 1 _,_ 2. By (2.2), we have
_vp_ ( _αi_ _[x][ζ]_ _[y]_ [)] [=] [0] [for] [all] [non-negative] [integers] _[x,]_ _[y]_ [so] [that] _[v][p]_ [(] _[α][g]_ _[−]_ [1)] [=] _[v][p]_ [((] _[α][i][ζ]_ 0 _[d][i]_ [)] _[g]_ _[−]_ [1)] [=]



_vp_ ( _αi_ _[x][ζ]_ _[y]_ [)] [=] [0] [for] [all] [non-negative] [integers] _[x,]_ _[y]_ [so] [that] _[v][p]_ [(] _[α]_ _i_ _[g]_ _[−]_ [1)] [=] _[v][p]_ [((] _[α][i][ζ]_ 0 _[d][i]_ [)] _[g]_ _[−]_ [1)] [=]

_vp_ ( _αiζ_ 0 _[d][i]_ _[−]_ [1)] [+] _[ v][p]_ [((] _[α][i][ζ]_ 0 _[d][i]_ [)] _[g][−]_ [1][ + (] _[α][i][ζ]_ 0 _[d][i]_ [)] _[g][−]_ [2][ +] _[ · · ·]_ [ + 1)] _[>]_ [ 0] [for] _[i]_ [= 1] _[,]_ [2.] [It] [should] [be] [noted]



_i_ _[x][ζ]_ _[y]_ [)] [=] [0] [for] [all] [non-negative] [integers] _[x,]_ _[y]_ [so] [that] _[v][p]_ [(] _[α]_ _i_ _[g]_



_i_ _[g]_ _[−]_ [1)] [=] _[v][p]_ [((] _[α][i][ζ]_ 0 _[d][i]_



_vp_ ( _αiζ_ 0 _[d][i]_ _[−]_ [1)] [+] _[ v][p]_ [((] _[α][i][ζ]_ 0 _[d][i]_ [)] _[g][−]_ [1][ + (] _[α][i][ζ]_ 0 _[d][i]_ [)] _[g][−]_ [2][ +] _[ · · ·]_ [ + 1)] _[>]_ [ 0] [for] _[i]_ [= 1] _[,]_ [2.] [It] [should] [be] [noted]

that _g_ divides _p_ _[f]_ _−_ 1. (See [9, Lemme 4].)



Let _A_ 1 _,_ _A_ 2 _>_ 1 be two real numbers such that





( _i_ = 1 _,_ 2) _._



log _Ai_ _≥_ max


Furthermore, we denote




_h_ ( _αi_ ) _,_ [log] _[ p]_

_D_



_b_ 1
_b_ _[′]_ =
_D_ log _A_ 2



_b_ 2
+
_D_ log _A_ 1



_._



We shall state the theorem.


Theorem 2.1. _Suppose_ _that_ _α_ 1 _and_ _α_ 2 _are_ _multiplicatively_ _independent._ _Then_ _we_ _have_
_the_ _upper_ _bound_


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 299




_Z_ 1 log _p_
+ 4 _._ 85 + log _D_
2 _D_




_gD_ [4]

(log _p_ ) [3]




_H_ log _A_ 1 log _A_ 2 (2.4)



_vp_ ( _Λ_ ) _< C_




_p_
_p −_ 1



_where_


⎧
⎪
⎪
⎪⎨


⎪
⎪
⎪⎩


_H_ = max




log _b_ _[′]_ + log log _p,_ [1000 log] _[ p]_



_,_ 180
_D_



_C_ = 4250 _,_ _Z_ 1 = 4 _,_ _if_ _p_ = 2 _,_
_C_ = 4650 _,_ _Z_ 1 = 3 _,_ _if_ _p_ = 3 _,_ _or_ _if_ _p_ = 5 _, e ≥_ 2 _,_




- 1
_,_ _Z_ 1 = [3]




[3] 2 _[,]_ _if_ _p ≥_ 5 _, e_ = 1 _,_



_C_ = 5500




_p−_ 2



_p_



_C_ = 20650 _,_ _Z_ 1 = 1 _,_ _if_ _p ≥_ 7 _, e ≥_ 2 _,_





log _p_



(2.5)



_._ (2.6)


(2.7)




_Z_ 1 log _p_
+ 4 _._ 85 + log _D_
2 _D_



_Moreover,_ (2.5) _can_ _be_ _replaced_ _by_



⎧
⎪
⎪
⎪⎨


⎪
⎪
⎪⎩



_C_ = 20650 _,_ _Z_ 1 = 1 _,_ _if_ _κ_ = 0 _, e ≥_ 2 _._



_C_ = 4250 _,_ _Z_ 1 = 4 _,_ _if_ _κ ≥_ 2 _,_
_C_ = 4650 _,_ _Z_ 1 = 3 _,_ _if_ _κ_ = 1 _,_




- 1
_,_ _Z_ 1 = [3]



2 _[,]_ _if_ _κ_ = 0 _, e_ = 1 _,_



_C_ = 5500




_p−_ 2



_p_



The deduction for each scenario classified in (2.5) and that for the corresponding
scenario classified in (2.7) are the same. This will be evident when deducing (8.22) in
Section 8.2 by referring to (2.1). Therefore, we shall mainly present the proof of (2.5) in
Theorem 2.1 in Section 8 and Section 9.

It should be noted that _g_ _≤_ _p_ _[f]_ _−_ 1, and that the values 1000 and 180 in the expression
of _H_ in (2.6) can be changed and the value of _C_ in the upper bound will be changed
accordingly. For example, if we take




_Z_ 1 log _p_
+ 4 _._ 85 + log _D_
2 _D_





log _p_





_,_



_H_ = max




log _b_ _[′]_ + log log _p,_ [500 log] _[ p]_ _,_ 90

_D_




             -             
then _C_ becomes 4690, 4970, 5650 _p−p_ 2 and 21250 for the four scenarios respectively

in (2.5) and (2.7). Results of some variants of Theorem 2.1 are listed in Table 1 in
Section 10.




_p−_ 2



then _C_ becomes 4690, 4970, 5650



_p_



If we compare Theorem 2.1 with Théorème 3 from Bugeaud and Laurent [9], we notice
that their final constant is much smaller and the dependence on log _p_ is slightly better.
The main difference however is that our results yield a dependence on _H_, which is the
best possible, instead of _H_ [2] in their results.

Theorem 2.1 and the variants in Table 1 are derived from the Main Proposition, to
be stated below, by using appropriate choices of parameters and values of intermediate
constants. The formulation of (2.16) in the Main Proposition comes out of the proof and
is the key for determining the parameters which enter in our final results (i.e. Theorem 2.1
and the variants). We state it here to give the reader a flavor of our method. It will be
more evident when we come back to it later. First, let us define the following additional


300 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


notations and consider the following setting. In the rest of the paper we denote by N0
the set N _∪{_ 0 _}_ .

We fix a _g_ -th primitive root of unity _ζ_ in Q _p_ . [9, Lemme 4] shows that _ζ_ belongs to
the subfield K _v_ . Using (2.2), we can write _α_ 1 and _α_ 2 uniquely as


_αi_ = _ζ_ _[m][i]_ _θi,_ _θi_ _∈_ _Uv_ [1] ( _i_ = 1 _,_ 2) (2.8)



where _m_ 1, _m_ 2 are integers determined modulo _g_ and that _vp_ ( _θ_ 1 _−_ 1) _>_ 0 and _vp_ ( _θ_ 2 _−_ 1) _>_
0. In fact, we can take _ζ_ = _ζ_ 0 _[d]_ [0][,] [where] _[d]_ [0] [= (] _[d]_ [1] _[,]_ _[d]_ [2][)] [and] _[ζ]_ [0] [is] [a] [(] _[p][f][ −]_ [1)-th] [primitive] [root]
of unity. Then _ζ_ is a _g_ -th primitive root of unity. Write _di_ = _d_ 0 _d_ _[′]_ _i_ [and] [let] _[θ][i]_ [be] [such] [that]



of unity. Then _ζ_ is a _g_ -th primitive root of unity. Write _di_ = _d_ 0 _di_ [and] [let] _[θ][i]_ [be] [such] [that]

_θi_ = _αiζ_ 0 _[d][i]_ [=] _[ α][i][ζ]_ _[d]_ _i_ _[′]_ for _i_ = 1 _,_ 2. Then, we have _αi_ = _ζ_ _[−][d]_ _i_ _[′]_ _θi_ = _ζ_ _[m][i]_ _θi_ where 0 _≤_ _mi_ _< g_ and



0 _[d][i]_ [=] _[ α][i][ζ]_ _[d]_ _i_ _[′]_ for _i_ = 1 _,_ 2. Then, we have _αi_ = _ζ_ _[−][d]_ _i_ _[′]_



_θi_ = _αiζ_ 0 _[d][i]_ [=] _[ α][i][ζ]_ _[d]_ _i_ for _i_ = 1 _,_ 2. Then, we have _αi_ = _ζ_ _[−][d]_ _i_ _θi_ = _ζ_ _[m][i]_ _θi_ where 0 _≤_ _mi_ _< g_ and

by [29, Lemma 1.3] that _vp_ ( _θi_ _−_ 1) = _vp_ ( _αiζ_ 0 _[d][i]_ _[−]_ [1)] _[>]_ [ 0 for] _[i]_ [= 1] _[,]_ [2,] [showing] [the] [existence.]



by [29, Lemma 1.3] that _vp_ ( _θi_ _−_ 1) = _vp_ ( _αiζ_ 0 _[i]_ _[−]_ [1)] _[>]_ [ 0 for] _[i]_ [= 1] _[,]_ [2,] [showing] [the] [existence.]

Suppose that _αi_ = _ζ_ _[m]_ _i_ _[′]_ _θi_ _[′][,]_ _[θ]_ _i_ _[′]_ _[∈]_ _[U]_ _v_ [ 1] [for] _[i]_ [= 1] _[,]_ [2.] [Then] _[v][p]_ [(] _[θ][i]_ _[−][θ]_ _i_ _[′]_ [)] [=] _[ v][p]_ [((] _[θ][i]_ _[−]_ [1)] _[−]_ [(] _[θ]_ _i_ _[′]_ _[−]_ [1))] _[>]_ [ 0]



_i_ _θ_ _[′]_



_i_ _[′][,]_ _[θ]_ _i_ _[′]_



_i_ _[′]_ _[∈]_ _[U]_ _v_ [ 1]



_v_ [ 1] [for] _[i]_ [= 1] _[,]_ [2.] [Then] _[v][p]_ [(] _[θ][i]_ _[−][θ]_ _i_ _[′]_



_i_ _[′]_ [)] [=] _[ v][p]_ [((] _[θ][i]_ _[−]_ [1)] _[−]_ [(] _[θ]_ _i_ _[′]_



_i_ ) _>_ 0. This implies _mi_ = _m_ _[′]_ _i_



Suppose that _αi_ = _ζ_ _[m]_ _i_ _θi_ _[′][,]_ _[θ]_ _i_ _[′]_ _[∈]_ _[U]_ _v_ [ 1] [for] _[i]_ [= 1] _[,]_ [2.] [Then] _[v][p]_ [(] _[θ][i]_ _[−][θ]_ _i_ _[′]_ [)] [=] _[ v][p]_ [((] _[θ][i]_ _[−]_ [1)] _[−]_ [(] _[θ]_ _i_ _[′]_ _[−]_ [1))] _[>]_ [ 0]

and thus _vp_ ( _αi_ ( _ζ_ _[−][m][i]_ _−ζ_ _[−][m]_ _i_ _[′]_ )) _>_ 0 and hence _vp_ ( _ζ_ _[−][m][i]_ _−ζ_ _[−][m]_ _i_ _[′]_ ) _>_ 0. This implies _mi_ = _m_ _[′]_ _i_

modulo _g_ and thus _θi_ = _θi_ _[′]_ [for] _[i]_ [=] [1] _[,]_ [2,] [showing] [the] [uniqueness.] [Alternatively,] [one] [can]




_[′]_ _i_ )) _>_ 0 and hence _vp_ ( _ζ_ _[−][m][i]_ _−ζ_ _[−][m]_ _i_ _[′]_



modulo _g_ and thus _θi_ = _θi_ [for] _[i]_ [=] [1] _[,]_ [2,] [showing] [the] [uniqueness.] [Alternatively,] [one] [can]

see that _α_ 1 and _α_ 2 can be uniquely represented as in (2.8) by applying (2.2) and [21,
Proposition 5.3].

Let _K,_ _L_ be in N with _K_ _≥_ 3 and let _T_ 1 _,_ _T_ 2 _,_ _T_ 3 _,_ _R_ 1 _,_ _R_ 2 _,_ _R_ 3 _,_ _S_ 1 _,_ _S_ 2 _,_ _S_ 3 be in N0. We
set


_R_ = _R_ 1 + _R_ 2 + _R_ 3 _,_ _S_ = _S_ 1 + _S_ 2 + _S_ 3 _,_ _T_ = _T_ 1 + _T_ 2 + _T_ 3


with _T_ _≥_ 2. For any pair of positive integers ( _b_ 1 _,_ _b_ 2), denote by _p_ _[u]_ the greatest power of
_p_ that divides simultaneously _b_ 1 and _b_ 2. That is,


_u_ = _vp_ (gcd( _b_ 1 _, b_ 2)) _._ (2.9)


Denote



_N_ = [(] _[K]_ [ + 1)(] _[K]_ [ + 2)(] _[L]_ [ + 1)] _,_ _B_  - = _[Rb]_ [2][ +] _[ Sb]_ [1] _,_ Ψ( _n_ ) = ( _R_ + _n_ )( _S_ + _n_ )( _T_ + 1) _._

2 2 _K_

(2.10)


Denote by _g_ 0, _ω_ and _ω_ 0 real numbers which satisfy the lower bounds:



_g_ 0 _≥_ [1]




[1] _gN_ _ω_ _≥_ 1 _−_ _gN_ _ω_ 0 _≥_ [3Ψ(] _[g]_ [)]

4 _[−]_ 12Ψ( _g_ ) _[,]_ 2Ψ( _g_ ) _[,]_ 2 _gN_



(2.11)
2 _gN_ _[.]_



Suppose that there exist residue classes _c_ 1, _c_ 2 and _c_ 3 modulo _g_ such that the conditions


_T_ 1 _≥_ _K,_ Card _E_ 1 _A_ _≥_ _K_ + 1 _,_


( _T_ 1 + 1)Card _E_ 1 _B_ _≥_ _L_ + 1 _,_ ( _T_ 2 + 1)Card _E_ 2 _B_ _≥_ 2 _KL_ + 1 _,_ (2.12)

( _T_ 2 + 1)Card _E_ 2 _A_ _≥_ _K_ [2] + 1 _,_ ( _T_ 3 + 1)Card _E_ 3 _≥_ 3 _K_ [2] _L_ + 1


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 301



where



_E_ 1 _A_ = _{rb_ 2 + _sb_ 1 : 0 _≤_ _r_ _≤_ _R_ 1 _,_ 0 _≤_ _s ≤_ _S_ 1 _,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 1 mod _g},_



2 : 0 _≤_ _r_ _≤_ _R_ 1 _,_ 0 _≤_ _s ≤_ _S_ 1 _,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 1 mod _g_



_E_ 1 _B_ =




_α_ _[p][κ][r]_



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_




_,_



_E_ 2 _A_ = _{rb_ 2 + _sb_ 1 : 0 _≤_ _r_ _≤_ _R_ 2 _,_ 0 _≤_ _s ≤_ _S_ 2 _,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 2 mod _g},_



2 : 0 _≤_ _r_ _≤_ _R_ 2 _,_ 0 _≤_ _s ≤_ _S_ 2 _,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 2 mod _g_



_E_ 2 _B_ =




_α_ _[p][κ][r]_



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_




_,_



2 ) : 0 _≤_ _r_ _≤_ _R_ 3 _,_ 0 _≤_ _s ≤_ _S_ 3 _,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 3 mod _g_







_E_ 3 =




( _rb_ 2 + _sb_ 1 _, α_ 1 _[p][κ][r]_



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_



are satisfied. Furthermore, we introduce



2
1 _−_
_L_ + 1



_V_ = [1]

4





1
1 _−_
_L_ + 1 [+]










( _K_ + 2)( _L_ + 1) _λ,_ (2.13)



where


0 _< λ_ = _ηϑ,_ with _η_ = 1 _−_ 10 _[−]_ [50] _, ϑ_ =


Since _K_ _≥_ 3 and _L_ _≥_ 1, we have



⎧
⎪⎨


⎪
⎩



otherwise.
2 _e_ _[,]_



_p −_ 2
if _p ≥_ 5 _, e_ = 1 _,_
_p −_ 1 _[,]_



(2.14)



_p_ _[κ]_



1
_V_ _>_ (2.15)
_p −_ 1 _[.]_


Recall again that _vp_ ( _α_ 1) = _vp_ ( _α_ 2) = 0 in (2.2). Our Main Proposition is as follows.


Main Proposition. _Suppose_ _the_ _following_ _condition_ _holds:_




  
_V_

2 _[≥]_ _T_ + _[K]_ 3



_V_



3




_K_
_λ_ +
3( _p −_ 1)




_N_
2




+ _[K]_



3




_T_
_KL_




+ [1454]







_D_
+
_e_ log _p_





log




log _B_ [�] + log



(2.16)



��

+ 1



309



+ ( _ωT_ + _ω_ 0)




- 107( _K_ + 3) _L_
2 + log + 1
309 _ωT_



+ _p_ _[κ]_ ( _L_ + 1) _g_ 0 (( _R_ + _g_ ) _h_ ( _α_ 1) + ( _S_ + _g_ ) _h_ ( _α_ 2))





_._



_Then_



_|Λ|p_ _> p_ _[−]_ [(] _[V]_ [ +] _[u]_ [)] _._ (2.17)


302 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Our results are obtained with the use of the interpolation determinant. A square
matrix _δ_ with non-vanishing determinant _γ_, which is a polynomial in _α_ 1 and _α_ 2, is first
constructed. The square matrix _δ_ used in our proof is similar to that used by Gouillon

[12]. It consists of more parameters than that used in Bugeaud and Laurent [9]. Next,
we determine an analytic upper bound for _|γ|p_ by assuming that (2.17) does not hold, as
well as an arithmetic lower bound for _|γ|p_ . For the arithmetic lower bound we follow a
similar proof from Bugeaud and Laurent [9] (by means of Liouville’s estimate). We obtain
the analytic upper bound by proceeding with reference to the settings and deductions
in the proof of Bugeaud and Laurent [9] and the proof in Gouillon [12,13] (by means
of a _p_ -adic version of Schwarz’s lemma). We get a contradiction from which the Main
Proposition follows. Finally, Theorem 2.1 and the variants in Table 1 are derived from the
Main Proposition by using appropriate choices of parameters and values of intermediate
constants, so that all the required conditions (including (2.16)) are satisfied. Compared
with the complex case, in the _p_ -adic setting there are parameters such as _p_ and _κ_ . This
explains why the Main Proposition looks similar but differs from what has been worked
out in [9] and [12]. The choices of parameters, intermediate constants and subsequent
deductions are customized not only to satisfy all conditions in our setting but also to
yield a sharper final bound.

The rest of this paper is arranged as follows. A brief description of the _p_ -adic setting,
multiplicity estimates and the Δ-functions will be presented in Section 3. After the
construction of the square matrix _δ_ with non-vanishing determinant _γ_ in Section 4, we
proceed with deducing the arithmetic lower bound for _|γ|p_, analytic upper bound for _|γ|p_
and the Main Proposition in Section 5, Section 6 and Section 7 respectively. Next, we
derive Theorem 2.1 using the Main Proposition and appropriate choices of parameters
in Section 8 and Section 9. Finally, we present results of variants of Theorem 2.1 in
Section 10.


3. Background on the _**p**_ -adic setting, multiplicity estimates and the **Δ** -functions


In this section, background on the _p_ -adic exponential and logarithmic functions, multiplicity estimates and the Δ-function will be presented.


_3.1._ _The_ _p-adic_ _exponential_ _and_ _logarithmic_ _functions_


The convergence of exponential and logarithmic functions is an important issue in
the _p_ -adic setting. There is a comprehensive description on the _p_ -adic exponential and
logarithmic functions, normal series and functions as well as supernormality in Yu [29,
Sections 1.1–1.3]. We shall make use of some facts described there in our work.

Here we shall briefly present some technical tools about the _p_ -adic exponential function
and the _p_ -adic logarithm. As usual, let C _p_ be the completion of the algebraic closure of
Q _p_ and B( _r_ ) the open disc _|x|p_ _< r_ . Furthermore we introduce O _p_ as the set of _x_ _∈_ C _p_
1
such that _|x|p_ _≤_ 1 and write M for the set of _x_ _∈_ O _p_ such that _|x|p_ _< p_ _[−]_ _p−_ 1 .


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 303


Some properties of the exponential function _e_ _[z]_ and the logarithm log _z_ are derived
which are necessary to deal with the proof of the proposition below. This means that we
have to study the formal power series



Exp( _X_ ) =




- _X_ _[n]_

_n_ !

_n≥_ 0



for the exponential function and at the same time its inverse, the power series



Log(1 + _X_ ) =






_n≥_ 1



( _−_ 1) _[n][−]_ [1] _X_ _[n]_

_n_



for the logarithm.


Exp. The formal power series for Exp( _X_ ) can be expressed as


Exp( _X_ ) = 1 + _Xε_ ( _X_ ) (3.1)


for




_[X]_ [2]
2 [+] 3!




[order] [terms] _[.]_
3! [+ higher]



_ε_ ( _X_ ) =






_n≥_ 1



_X_ _[n][−]_ [1]



= 1 + _[X]_
_n_ ! 2



We write _e_ _[z]_ = Exp( _X_ ) _|X_ = _z_ . Then (3.1) means that _|e_ _[z]_ _|p_ = 1 for _z_ _∈_ M.


Log. Similar to Exp( _X_ ) the formal power series for the logarithm can be rewritten as


Log(1 + _X_ ) = _Xλ_ ( _X_ ) (3.2)


where




[order] [terms] _[.]_
2 [+ higher]



_λ_ ( _X_ ) =






_n≥_ 1



( _−_ 1) _[n][−]_ [1] _X_ _[n][−]_ [1]



_X_

= 1 _−_ _[X]_
_n_ 2



The Log function maps M bijectively onto itself and has the property that the composition of the two power series Exp( _X_ ) and Log( _X_ ) give the identity:


_z_ _∈_ M _[m]_ _�→_ _e_ _[z]_ _∈_ 1 + M _[m]_ _�→_ _z_ _∈_ M _[m]_ _,_


_m_
where _M_ _[m]_ is the ideal _{x_ _∈_ O _p_ : _|x|p_ _<_ _p_ _[−]_ _p−_ 1 _}_ . We write log( _z_ ) = Log( _X_ ) _|X_ = _z_ . One
derives that


log(1 + _z_ ) = _zλ_ ( _z_ )


and deduces that


304 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


_|_ log(1 + _z_ ) _|p_ = _|z|p_


for _z_ _∈_ M.


Exponential function (1 + _X_ ) _[Y]_ . We define


(1 + _X_ ) _[Y]_ = Exp( _Y_ log(1 + _X_ )) (3.3)


and easily one sees that the series on the right exists as a formal power series. The reason
is that its constant term is zero and one applies standard results from [8, Chapter IV,
Section 4]. We then define



(1 + _a_ ) _[z]_ := (1 + _X_ ) _[Y]_ [ ��]



_X_ = _a,Y_ = _z_



for _a_ _∈_ M and _z_ _∈_ O _p_ . The main objective is to establish the following statement.


Proposition 3.1. _For_ _x_ _∈_ M _,_ _z_ _∈_ O _p_ _we_ _have_


(1 + _x_ ) _[z]_ = 1 + _xzv_ ( _x, z_ )


_with_ _some_ _power_ _series_ _v_ ( _S,_ _T_ ) _∈_ Q _p_ [[ _S,_ _T_ ]] _such_ _that_ _v_ ( _x,_ _z_ ) _∈_ Q _p_ _with_ _|v_ ( _x,_ _z_ ) _|p_ _≤_ 1 _._


Proof. From (3.1) to (3.3) and the definition above Proposition 3.1 it becomes clear that


(1 + _X_ ) _[Y]_ = 1 + _XY λ_ ( _X_ ) _ε_ ( _Y_ log(1 + _X_ )) = 1 + _XY v_ ( _X, Y_ ) _._


Now we evaluate (1 + _X_ ) _[Y]_ at _X_ = _x_ _∈_ M and _Y_ = _z_ _∈_ O _p_, then _|λ_ ( _X_ ) _|p_ _≤_ 1 and
_|ε_ ( _Y_ log(1 + _X_ )) _|p_ _≤_ 1 so that _|v_ ( _X,_ _Y_ ) _|p_ _≤_ 1, and that (1 + _x_ ) _[z]_ maps O _p_ into 1 + M.
The latter holds for Z and then by continuity (with respect to the _p_ -adic absolute value)
also for O _p_ . This establishes Proposition 3.1. 

_3.2._ _Multiplicity_ _estimates_



We now state the theory of multiplicity estimate. It is an analogue of the theory used
in [12,13] with _m_ = 2. Let K be an algebraically closed field of characteristic 0. We
work with the product group K [2] _×_ K _[×]_ whose group law is written additively by the
symbol +. For any element ( _v_ 0 _,_ _v_ 1) in K [2] and any element _w_ in K _[×]_ we denote briefly
( _v,_ _w_ ) = ( _v_ 0 _,_ _v_ 1 _,_ _w_ ) _∈_ K [2] _×_ K _[×]_ . For ( _v,_ _w_ ) = ( _v_ 0 _,_ _v_ 1 _,_ _w_ ) _,_ ( _v_ _[′]_ _,_ _w_ _[′]_ ) = ( _v_ 0 _[′]_ _[,]_ _[v]_ 1 _[′]_ _[,]_ _[w][′]_ [)] [we] [have]



( _v,_ _w_ ) = ( _v_ 0 _,_ _v_ 1 _,_ _w_ ) _∈_ K [2] _×_ K _[×]_ . For ( _v,_ _w_ ) = ( _v_ 0 _,_ _v_ 1 _,_ _w_ ) _,_ ( _v_ _[′]_ _,_ _w_ _[′]_ ) = ( _v_ 0 _[′]_ _[,]_ _[v]_ 1 _[′]_ _[,]_ _[w][′]_ [)] [we] [have]

( _v,_ _w_ )+( _v_ _[′]_ _,_ _w_ _[′]_ ) = ( _v_ 0+ _v_ 0 _[′]_ _[,]_ _[v]_ [1][+] _[v]_ 1 _[′]_ _[,]_ _[w][·][w][′]_ [).] [Let] [D] [:=] _∂_ [+] _[Y]_ _∂_ [be] [a] [derivation] [operating] [on]



( _v,_ _w_ )+( _v_ _[′]_ _,_ _w_ _[′]_ ) = ( _v_ 0+ _v_ 0 _[′]_ _[,]_ _[v]_ [1][+] _[v]_ 1 _[′]_ _[,]_ _[w][·][w][′]_ [).] [Let] [D] [:=] _∂X∂_ 0 [+] _[Y]_ _∂Y∂_ [be] [a] [derivation] [operating] [on]

the polynomial ring K[ _X,_ _Y_ ]. Let _T_ be a non-negative integer. We say that a polynomial
_P_ _∈_ K[ _X,_ _Y_ ] vanishes to order _> T_ with respect to D on the set Σ _⊆_ K [2] _×_ K _[×]_, if for all
integers 0 _≤_ _t_ _≤_ _T_, D _[t]_ _P_ vanishes identically on Σ.


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 305


Theorem 3.2. _Let_ _K,_ _L be_ _in_ N _,_ _T_ 1 _,_ _T_ 2 _,_ _T_ 3 _be_ _in_ N0 _and_ _let_ Σ1 _,_ Σ2 _,_ Σ3 _be_ _non-empty_ _finite_
_sets_ _of_ K [2] _×_ K _[×]_ _._ _Denote_ _by_ Σ1 + Σ2 + Σ3 _the_ _sum-set_ _of_ _these_ _three_ _sets._ _Denote_ _by_
_μj_ ( _W ×_ K _[×]_ ) _and_ _μj_ ( _W ×{_ 1 _}_ ) _the_ _number_ _of_ _distinct_ _elements_ _of_ Σ _j_ _modulo_ _W ×_ K _[×]_ _and_
_W_ _× {_ 1 _}_ _respectively,_ _where_ _W_ _is_ _a_ _vector_ _subspace_ _of_ K [2] _._ _Assume_ _that_ _for_ _all_ _j_ = 1 _,_ 2
_and_ _any_ _vector_ _subspace_ _W_ _of_ K [2] _with_ _dimension_ _≤_ 2 _−_ _j,_ _we_ _have_




_Tj_ + 1
_εj_




_μj_ ( _W_ _×_ K _[×]_ ) _> K_ _[j]_ _, where_ _εj_ =




1 _,_ _if_ (1 _,_ 0) _∈/_ _W,_
(3.4)
0 _,_ _otherwise._



_Assume_ _further_ _that_ _for_ _all_ _j_ = 1 _,_ 2 _,_ 3 _and_ _any_ _vector_ _subspace_ _W_ _of_ K [2] _with_ _dimension_
_≤_ 3 _−_ _j,_ _we_ _have_


( _Tj_ + 1) _μj_ ( _W_ _× {_ 1 _}_ ) _> jK_ _[j][−]_ [1] _L._ (3.5)


_Then_ _any_ _polynomial_ _P_ _∈_ K[ _X,_ _Y_ ] _of_ _total_ _degree_ _≤_ _K_ _in_ _X_ _and_ _of_ _degree_ _≤_ _L_ _in_ _Y_
_which_ _vanishes_ _on_ Σ1 + Σ2 + Σ3 _to_ _order_ _> T_ 1 + _T_ 2 + _T_ 3 _with_ _respect_ _to_ D _is_ _identically_
_zero._


Proof. The proof for K = C is in [12, Theorem 3.1] and [13, Théorème 2.1]. By Lefschetz’s
principle [10], the theorem in [12,13] holds for any algebraically closed field K with
characteristic 0 described above. 

_3.3._ _The_ Δ _-functions_ _and_ _a_ _variation_


We shall present the Δ-functions and a variation. Define for any _z_ _∈_ C and any _n_ _∈_ N0
the functions Δ, which were introduced by Feldman [11], by


Δ( _z_ ; _n_ ) = [(] _[z]_ [ + 1)] _[ · · ·]_ [ (] _[z]_ [ +] _[ n]_ [)] _,_

_n_ !


for any _n_ _∈_ N, and Δ( _z_ ; 0) = 1 for _n_ = 0. It is clear that Δ( _z_ ; _n_ ) takes integer value
for all _z_ _∈_ Z. It should also be noted that Δ( _z_ ; 0) _,_ Δ( _z_ ; 1) _,_ _. . ._ _,_ Δ( _z_ ; _n_ ) forms a basis for
the vector space of polynomials of degree _≤_ _n_ . Several variations of the Δ-function were
used in the literature, such as in [18,24]. In this paper we adopt the following variation.
For any _a_ _∈_ N0 and any _b_ _∈_ N we define the polynomial Δ( _z_ ; _b,_ _a_ ) _∈_ Q[ _z_ ] of degree _a_ by


Δ( _z_ ; _b, a_ ) = Δ( _z_ ; _b_ ) _[q]_ Δ( _z_ ; _r_ ) _,_


where by Euclidean division _a_ = _bq_ + _r_ with 0 _≤_ _r_ _< b_ . For any _c_ _∈_ N0 we denote




- _c_
Δ( _z_ ; _b, a_ ) = [1]

_c_ !




_d_
_dz_




- _c_
Δ( _z_ ; _b_ ) _[q]_ Δ( _z_ ; _r_ ) _._



_π_ ( _z_ ; _b, a, c_ ) = [1]

_c_ !




_d_
_dz_



We write _ν_ ( _b_ ) for the least common multiple of 1 _,_ 2 _,_ _. . ._ _,_ _b_ . Finally, denote


306 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Δ( _l_ ; _b, a, c_ ) = _ν_ ( _b_ ) _[c]_ _π_ ( _l_ ; _b, a, c_ ) _._ (3.6)


The following is a nice property of Δ( _l_ ; _b,_ _a,_ _c_ ).


Lemma 3.3. _Let_ _a,_ _c_ _be_ _in_ N0 _and_ _b_ _be_ _in_ N _._ _Then_ _for_ _any_ _l ∈_ N0 _,_ Δ( _l_ ; _b,_ _a,_ _c_ ) _∈_ Z _._



Proof. We modify the proof of [13, Lemme 3.2]. Since the degree of Δ( _l_ ; _b,_ _a_ ) as a polynomial in _l_ is equal to _a_, it is trivial that Δ( _l_ ; _b,_ _a,_ _c_ ) = 0 _∈_ Z when _c_ _>_ _a_ . We thus
assume that _c_ _≤_ _a_ in what follows. - - - First, we note that 0 _≤_ _r_ _<_ _b_ and notice that _vp_ ( _b_ !) = [�] _[∞]_ _b_ _[u]_ = [�] _[u]_ _b_ _[u]_ .



assume that _c_ _a_ in what follows. - - - First, we note that 0 _≤_ _r_ _<_ _b_ and notice that _vp_ ( _b_ !) = [�] _[∞]_ _u_ =1 _pb_ _[u]_ = [�] _p_ _[u]_ _≤b_ _pb_ _[u]_ .

Therefore,




= [�]



_p_ _[u]_ _≤b_




_b_
_p_ _[u]_



_u_ =1




_b_
_p_ _[u]_




_b_
_p_ _[u]_





+




_r_
_p_ _[u]_



��

_._ (3.7)





_q_



_vp_ ( _b_ ! _[q]_ _r_ !) =






_p_ _[u]_ _≤b_



Next, denote by _P_ = (( _l_ + 1) _· · ·_ ( _l_ + _b_ )) _[q]_ ( _l_ + 1) _· · ·_ ( _l_ + _r_ ) the product of _a_ terms of
rational integers and denote by _ρu_ the number of terms in _P_ which are multiple of _p_ _[u]_ .
We have





=




- _∞_

_ρu_ =


_u_ =1



_vp_ ( _P_ ) = _vp_



�� - _q_
( _l_ + _b_ )! ( _l_ + _r_ )!
_l_ ! _l_ !



where


_ρu_ = _q_



��
_l_ + _b_
_p_ _[u]_





_−_




_l_
_p_ _[u]_



��

+



��
_l_ + _r_
_p_ _[u]_





_−_




_l_
_p_ _[u]_



��
_≥_ _q_




- _b_

+

_p_ _[u]_





_ρu,_

_p_ _[u]_ _≤b_


- _r_

for all _u ≥_ 1 _._

_p_ _[u]_



If _c_ out of _a_ terms of numbers from _P_ are deleted and if _P_ _[′]_ denotes the product of the
remaining _a_ _−_ _c_ terms of numbers, we have




- _b_

+

_p_ _[u]_




_r_
_p_ _[u]_





_−_ _c,_ 0





_._ (3.8)



_vp_ ( _P_ _[′]_ ) _≥_


We note that






_p_ _[u]_ _≤b_



max _{ρu −_ _c,_ 0 _} ≥_






_p_ _[u]_ _≤b_



max





_q_



Δ( _l_ ; _b, a, c_ ) = _[ν]_ [(] _[b]_ [)] _[c]_ _[· · ·]_ [(] _[l]_ [ +] _[ b]_ [))] _[q]_ [ (] _[l]_ [ + 1)] _[· · ·]_ [(] _[l]_ [ +] _[ r]_ [)]

_b_ ! _[q]_ _r_ ! [((] _[l]_ [ + 1)]




( _l_ + _j_ 1) _[−]_ [1] _· · ·_ ( _l_ + _jc_ ) _[−]_ [1]

~~�~~ ~~��~~ ~~�~~

     -      _ac_ terms



(3.9)




                  -                  
where the summation is over all the _ac_ possible selections of _c_ integers _j_ 1 _,_ _. . ._ _,_ _jc_ from

the sequence ( _fn_ ) _[a]_ _n_ =1 [=] [(1] _[,]_ _[. . .]_ _[,]_ _[b,]_ _[. . .]_ _[,]_ [1] _[,]_ _[. . .]_ _[,]_ _[b,]_ [1] _[,]_ _[. . .]_ _[,]_ _[r]_ [),] [in] [which] [1] _[,]_ _[. . .]_ _[,]_ _[b]_ [is] [repeated] _[q]_



where the summation is over all the




_a_
_c_



the sequence ( _fn_ ) _n_ =1 [=] [(1] _[,]_ _[. . .]_ _[,]_ _[b,]_ _[. . .]_ _[,]_ [1] _[,]_ _[. . .]_ _[,]_ _[b,]_ [1] _[,]_ _[. . .]_ _[,]_ _[r]_ [),] [in] [which] [1] _[,]_ _[. . .]_ _[,]_ _[b]_ [is] [repeated] _[q]_

times, in sequel. By (3.6), (3.7), (3.8) and the fact that _vp_ ( _ν_ ( _b_ )) = [�] _[u]_ [1,] [it] [follows]



times, in sequel. By (3.6), (3.7), (3.8) and the fact that _vp_ ( _ν_ ( _b_ )) = _p_ _[u]_ _≤b_ [1,] [it] [follows]

that


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 307




_b_
_p_ _[u]_





+




- _r_

_−_ _c,_ 0

_p_ _[u]_







_vp_ (Δ( _l_ ; _b, a, c_ )) _≥_ _c · vp_ ( _ν_ ( _b_ )) _−_ _vp_ ( _b_ ! _[q]_ _r_ !) +







max





_q_




_b_
_p_ _[u]_



_p_ _[u]_ _≤b_





+




_r_
_p_ _[u]_



���
_≥_ 0 _._




- 0 _, c −_ _q_



=






_p_ _[u]_ _≤b_



max



Therefore, Lemma 3.3 follows. 

The following lemma reveals an upper bound for _|_ Δ( _l_ ; _b, a, c_ ) _|_ when _c_ _≤_ _a_ .


Lemma 3.4. _Let_ _a,_ _c,_ _q,_ _r,_ _l_ _be_ _in_ N0 _and_ _b_ _be_ _in_ N _with_ _a_ = _bq_ + _r,_ _r_ _< b_ _and_ _c_ _≤_ _a._ _Then_
_we_ _have_




( _l_ + _b_ ) _a−c_

_e_ _[a]_ [+] _[b]_ _._
_b_ _[a]_



_|_ Δ( _l_ ; _b, a, c_ ) _| < e_


Proof. Using (3.9), we have




 107 _bc_ _a_
103
_c_



Δ( _l_ ; _b, a, c_ ) = _ν_ ( _b_ ) _[c]_ Δ( _l_ ; _b, a_ )




( _l_ + _j_ 1) _[−]_ [1] _· · ·_ ( _l_ + _jc_ ) _[−]_ [1]

- - ~~�~~ ( _[a]_ _c_ [)] [terms]



_._



Since _ji_ _≤_ _b_ for all 1 _≤_ _i_ _≤_ _c_, we get Δ( _l_ ; _b,_ _a_ )( _l_ + _j_ 1) _[−]_ [1] _· · ·_ ( _l_ + _jc_ ) _[−]_ [1] _≤_ [(] _[l]_ [+] _[b][q]_ [)] _[a][−][c]_




- _q_ - _br_
_r_ !



_b_ ! _[q]_ _r_ ! . By using



the Taylor expansion of _e_ _[x]_, we have _e_ _[b]_ = 1+ _b_ + _· · ·_ + _[b][r]_



_b_ ! [+] _[· · ·]_ [so] [that]



_b_ !




_[b][r]_ _[b][b]_

_r_ ! [+] _[· · ·]_ [+] _b_ !



�!
_b_ _[b]_




_≤_



_e_ _[bq]_ _e_ _[b]_ _≤_ _e_ _[a]_ [+] _[b]_ and thus _b_ ! _[q]_ 1 _r_ ! _[≤]_ _b_ 1 _[a]_ _[e][a]_ [+] _[b]_ [.] [Finally,] [we] [use] _[ν]_ [(] _[b]_ [)] _[<]_ [ exp(1] _[.]_ [03883] _[b]_ [)] _[<]_ [ exp]




- 107 _b_
103



(see [32, p.62, (10.17)] and [23, p.71, (3.35)]). Therefore Lemma 3.4 follows. 

4. Construction of matrices **M**, _**M**_, _**M**_ [�] and _**δ**_


Our goal in this section is to obtain a square matrix _δ_ with det _δ_ = 0 under the
conditions in (2.12). Then we shall deduce the arithmetic lower bound and analytic
upper bound for _|γ|p_ = _|_ det _δ|p_ in Sections 5 and 6 respectively.

Recall _N_ and Ψ(1) as defined in (2.10). To begin with, we construct a matrix, denoted
by **M**, of size _N_ _×_ Ψ(1) with _N_ _≤_ Ψ(1) whose entries are



1 _[k]_ [1] _[Y]_ _[l]_ ����(0 _,rb_ 2+ _sb_ 1 _,αpκr_ 1 _α_ _[pκs]_ 2




_α_ _[p][κ][rl]_



2 (4.1)




_t_
_k_ 0



1 _[p][κ][rl]_ _α_ 2 _[p][κ][sl]_




_[pκs]_ 2 ) [= (] _[rb]_ [2][ +] _[ sb]_ [1][)] _[k]_ [1] _[l][t][−][k]_ [0]



D _[t]_




_X_ _[k]_ [0]



0
_k_ 0! _[X]_ 1 _[k]_ [1]



where ( _k_ 0 _,_ _k_ 1 _,_ _l_ ) with 0 _≤_ _k_ 0 + _k_ 1 _≤_ _K_, 0 _≤_ _l_ _≤_ _L_ is the row index, while ( _r,_ _s,_ _t_ ) with
0 _≤_ _r_ _≤_ _R_, 0 _≤_ _s_ _≤_ _S_, 0 _≤_ _t_ _≤_ _T_ is the column index (with _k_ 0 _,_ _k_ 1 _,_ _l,_ _r,_ _s,_ _t_ _∈_ N0) and
where _κ_ is as defined in (2.1). Here we are considering _α_ 1 and _α_ 2 as elements of C.

Note that **M** is analogue to that constructed in [12,13] with _α_ 1 and _α_ 2 there replaced
by _α_ 1 _[p][κ]_ [and] _[α]_ 2 _[p][κ]_ [.] [Next,] [we] [extract] [a] [matrix] _[M]_ [,] [formed] [by] [columns] [(] _[r,]_ _[s,]_ _[t]_ [) of] **[M]** [ satisfying]

_m_ 1 _r_ + _m_ 2 _s_ _≡_ _c_ modulo _g_, where _c_ = _c_ 1 + _c_ 2 + _c_ 3 and _c_ 1 _,_ _c_ 2 and _c_ 3 are fixed integers such


308 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


that the conditions in (2.12) hold. The ordering of the rows and columns for **M** and _M_
are not important.


Lemma 4.1. _The_ _matrix_ _M_ _has_ _maximal_ _rank,_ _equal_ _to_ _the_ _number_ _of_ _rows_ _N_ _._



Proof. The proof follows along the same lines as in [13] with _α_ 1 and _α_ 2 there replaced
by _α_ 1 _[p][κ]_ and _α_ 2 _[p][κ]_ [,] [and] [the] [subsequent] [changes] [also] [made] [to] [the] [sets] [Σ][1][,] [Σ][2] [and] [Σ][3][.]

We proceed by contradiction assuming that rank( _M_ ) _<_ _N_ . Then there exist _λ_ 1 _, . . ._ _,_
_λN_ _∈_ C, not all zero, such that if we denote by **L** _i_ ( _i_ = 1 _,_ _. . ._ _,_ _N_ ) the rows of _M_, we
have the linear relationship




- _N_


_i_ =1



_λi_ **L** _i_ = **0** _,_



where **0** is a zero row vector. Let _P_ be the polynomial



1 [1] _[,i]_ _Y_ _[l][i]_ _._



_P_ =




- _N_


_i_ =1



_λi_



_X_ _[k]_ [0] _[,i]_



0
_k_ 0 _,i_ ! _[X]_ 1 _[k]_ [1] _[,i]_



Note that _P_ is not a zero polynomial. Besides, by definition 0 _≤_ _k_ 0 _,i_ + _k_ 1 _,i_ _≤_ _K_ and
0 _≤_ _li_ _≤_ _L_ for all _i_ = 1 _,_ _. . ._ _,_ _N_, so that



max deg _Y_ _P_ = max

1 _≤i≤N_ _[{][k]_ [0] _[,i]_ [ +] _[ k]_ [1] _[,i][} ≤]_ _[K,]_ 1 _≤i≤_



deg _X_ _P_ = max



max

1 _≤i≤N_ _[{][l][i][} ≤]_ _[L.]_



Besides, we also notice that D _[t]_ _P_ vanishes on the set



Σ _RS_ = _{_ (0 _, rb_ 2 + _sb_ 1 _, α_ 1 _[p][κ][r]_



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_



2 ) : 0 _≤_ _r_ _≤_ _R,_ 0 _≤_ _s ≤_ _S, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g}_



for all 0 _≤_ _t_ _≤_ _T_ . Now, let Σ1 _,_ Σ2 and Σ3 be the sets



Σ1 = _{_ (0 _, rb_ 2 + _sb_ 1 _, α_ 1 _[p][κ][r]_

Σ2 = _{_ (0 _, rb_ 2 + _sb_ 1 _, α_ 1 _[p][κ][r]_

Σ3 = _{_ (0 _, rb_ 2 + _sb_ 1 _, α_ 1 _[p][κ][r]_



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_

1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_

1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_



2 ) : 0 _≤_ _r_ _≤_ _R_ 1 _,_ 0 _≤_ _s ≤_ _S_ 1 _, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 1 mod _g},_

2 _[p][κ][s]_ ) : 0 _≤_ _r_ _≤_ _R_ 2 _,_ 0 _≤_ _s ≤_ _S_ 2 _, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 2 mod _g},_

2 _[p][κ][s]_ ) : 0 _≤_ _r_ _≤_ _R_ 3 _,_ 0 _≤_ _s ≤_ _S_ 3 _, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ 3 mod _g}_



with _c_ 1 + _c_ 2 + _c_ 3 _≡_ _c_ mod _g_ .

Observe that all these sets are subsets of C [2] _×_ C _[×]_ . It can be easily checked that


Σ _RS_ _⊇_ Σ1 + Σ2 + Σ3


since _R_ = _R_ 1 + _R_ 2 + _R_ 3, _S_ = _S_ 1 + _S_ 2 + _S_ 3 and _c_ = _c_ 1 + _c_ 2 + _c_ 3. Observe that Σ1 +Σ2 +Σ3
is defined as in Section 3.2. It follows that the polynomial _P_ vanishes on Σ1 + Σ2 + Σ3
with order _> T_ = _T_ 1 + _T_ 2 + _T_ 3 with respect to the derivation D.


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 309


We shall now apply Theorem 3.2 with K = C to obtain a contradiction by verifying
assumptions (3.4) and (3.5) of Theorem 3.2. For this we recall that _W_ is a subspace of
C [2] . We first check the assumption (3.4). There are three scenarios.

For _j_ = 1, the dimension of _W_ must be _≤_ 1. Two of the three scenarios arise here, as
we have either (1 _,_ 0) _∈/_ _W_, or (1 _,_ 0) _∈_ _W_ . If (1 _,_ 0) _∈/_ _W_, we have to check that


( _T_ 1 + 1) _μ_ 1( _W_ _×_ C _[×]_ ) _≥_ _K_ + 1 _._ (4.2)


As _μ_ 1( _W_ _×_ C _[×]_ ) _≥_ 1, assumption (4.2) is therefore implied by the inequality _T_ 1 _≥_ _K_,
which is the first condition in (2.12). Therefore, assumption (4.2) is verified. If (1 _,_ 0) _∈_ _W_,
we have a check on the inequality


_μ_ 1( _W_ _×_ C _[×]_ ) _≥_ _K_ + 1 _._ (4.3)


Since dim _W_ _≤_ 1, it is necessary that _W_ = C _× {_ 0 _}_ . So, _μ_ 1(C _× {_ 0 _}_ _×_ C _[×]_ ) = Card _E_ 1 _A_ .
Assumption (4.3) is thus implied by the second condition in (2.12).

For _j_ = 2, we have dim _W_ _≤_ 0 and hence _W_ = _{_ (0 _,_ 0) _}_ . With _εj_ = 1, we have a check
on the inequality


( _T_ 2 + 1) _μ_ 2( _{_ (0 _,_ 0) _} ×_ C _[×]_ ) _≥_ _K_ [2] + 1 _._ (4.4)


Since _μ_ 2( _{_ (0 _,_ 0) _}_ _×_ C _[×]_ ) = Card _E_ 2 _A_, the fifth condition in (2.12) implies (4.4).

By a similar deduction, we can check that the third, fourth and sixth condition
in (2.12) imply assumption (3.5). According to Theorem 3.2, _P_ is a zero polynomial.
However, it contradicts the fact that _λi_ ( _i_ = 1 _,_ _. . ._ _,_ _N_ ) are not all zero. Therefore,
rank( _M_ ) = _N_ . 

Now we follow a similar argument as in [12, p.131] to modify _M_ . First we perform
row operations to translate the term ( _rb_ 2 + _sb_ 1) _[k]_ [1] in (4.1) to Δ( _rb_ 2 + _sb_ 1; _k_ 1) to obtain
the first intermediate matrix whose entries are




      _t_

Δ( _rb_ 2 + _sb_ 1; _k_ 1) _l_ _[t][−][k]_ [0]

_k_ 0




_α_ _[p][κ][rl]_



2 (4.5)



1 _[p][κ][rl]_ _α_ 2 _[p][κ][sl]_



while its rank stays the same as rank( _M_ ). Next, we are about to replace _l_ _[t][−][k]_ [0] by
_π_ ( _l_ ; _T_ _[′]_ _,_ _t,_ _k_ 0), where _T_ _[′]_ _∈_ N is a parameter with _T_ _[′]_ _<_ _T_ to be chosen in Section 7.
Note that




- _k_ 0
_l_ _[t]_ _._




= [1]

_k_ 0!




_d_
_dl_



_l_ _[t][−][k]_ [0]




_t_
_k_ 0



We shall make use of Lemma 4.2 (which corresponds to [12, Lemma 4.2]) below and
replace _l_ _[t]_ by a well chosen polynomial with the same degree.


310 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Lemma 4.2. _Let_ _T,_ _T_ _[′]_ _be_ _in_ N _with_ _T_ _[′]_ _< T_ _._ _Let_ **Q** _∈_ GL _T_ +1(Q) _be_ _the_ _matrix_ _defined_ _by_


(1 _, z, . . ._ _, z_ _[T]_ ) **Q** = (Δ( _z_ ; _T_ _[′]_ _,_ 0) _, . . ._ _,_ Δ( _z_ ; _T_ _[′]_ _, T_ )) _._ (4.6)


_Then_ _for_ _any_ _l,_ _k_ 0 _,_ _t_ _∈_ N0 _with_ _t_ _≤_ _T_ _,_




_l_ _[ν][−][k]_ [0] _,_



_π_ ( _l_ ; _T_ _[′]_ _, t, k_ 0) =


_where_ _the_ _qν,t_ _are_ _the_ _entries_ _of_ **Q** _._




- _T_


_ν_ =0



_qν,t_




_ν_
_k_ 0



Proof. Since each of Δ( _z_ ; _T_ _[′]_ _,_ 0) _,_ _. . ._ _,_ Δ( _z_ ; _T_ _[′]_ _,_ _T_ ) is a polynomial in _z_ with rational coefficients, the matrix **Q** is in GL _T_ +1(Q). Let us denote by _qν,t_ the entry in the ( _ν_ + 1)-th
row and ( _t_ + 1)-th column of **Q** . From (4.6), we have



Δ( _z_ ; _T_ _[′]_ _, t_ ) =




- _T_


_ν_ =0



_qν,t z_ _[ν]_ _,_ _∀_ 0 _≤_ _t ≤_ _T._



Differentiating _k_ 0 times with respect to _z_ and dividing by _k_ 0!, we have




- _k_ 0
Δ( _l_ ; _T_ _[′]_ _, t_ ) =




- _T_


_ν_ =0



_qν,t_

_k_ 0!




- _k_ 0
_l_ _[ν]_ =




- _T_

_qν,t_


_ν_ =0




_l_ _[ν][−][k]_ [0] _._  



_ν_
_k_ 0



_π_ ( _l_ ; _T_ _[′]_ _, t, k_ 0) = [1]

_k_ 0!




_d_
_dl_




_d_
_dl_



Lemma 4.2 shows that a second intermediate matrix with entries



Δ( _rb_ 2 + _sb_ 1; _k_ 1) _π_ ( _l_ ; _T_ _[′]_ _, t, k_ 0) _α_ 1 _[p][κ][rl]_



1 _[p][κ][rl]_ _α_ 2 _[p][κ][sl]_



2



can be deduced from the first intermediate matrix by linear operations among columns
of which _r_ and _s_ are fixed, hence maintaining the same rank as _M_ .

Furthermore, we multiply each row by _ν_ ( _T_ _[′]_ ) _[k]_ [0] . We refer to (3.6) that Δ( _l_ ; _T_ _[′]_ _,_ _t,_ _k_ 0) =
_ν_ ( _T_ _[′]_ ) _[k]_ [0] _π_ ( _l_ ; _T_ _[′]_ _,_ _t,_ _k_ 0). As a result, we get a new matrix, denoted by _M_ [�], with entries



Δ( _rb_ 2 + _sb_ 1; _k_ 1)Δ( _l_ ; _T_ _[′]_ _, t, k_ 0) _α_ 1 _[p][κ][rl]_



1 _[p][κ][rl]_ _α_ 2 _[p][κ][sl]_



2 (4.7)



in which Δ( _rb_ 2+ _sb_ 1; _k_ 1) _∈_ Z and Δ( _l_ ; _T_ _[′]_ _,_ _t,_ _k_ 0) _∈_ Z by Lemma 3.3. It follows immediately
that rank( _M_ [�] ) = rank( _M_ ) = _N_ .
For the last step we extract a square matrix of size _N ×N_, denoted by _δ_, with det _δ_ = 0
from _M_ [�] . With a suitable ordering of rows and columns in _δ_ we can write




  2 _[p][κ][s][j]_ _[l][i]_



(4.8)
1 _≤i,j≤N_ _[.]_



_γ_ = det _δ_ = det




Δ( _rjb_ 2 + _sjb_ 1; _k_ 1 _,i_ )Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _α_ 1 _[p][κ][r][j]_ _[l][i]_



1 _[p][κ][r][j]_ _[l][i]_ _α_ 2 _[p][κ][s][j]_ _[l][i]_



Lemma 4.1 and the subsequent transformation of the matrix _M_ mentioned above guarantee that the square matrix _δ_ extracted consists of _N_ columns ( _rν,_ _sν,_ _tν_ ), _ν_ = 1 _,_ _. . ._ _,_ _N_,


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 311


of which 0 _≤_ _tν_ _≤_ _T_ and the same paired value of ( _rν,_ _sν_ ) appears at most ( _T_ +1) times,
satisfying the conditions


0 _≤_ _rν_ _≤_ _R,_ 0 _≤_ _sν_ _≤_ _S,_ _m_ 1 _rν_ + _m_ 2 _sν_ _≡_ _c_ mod _g._ (4.9)


Recall from (4.1) that ( _k_ 0 _,_ _k_ 1 _,_ _l_ ) satisfies (0 _≤_ _k_ 0 + _k_ 1 _≤_ _K,_ 0 _≤_ _l_ _≤_ _L_ ). Denote _i_ and _j_
as the row index and column index of _δ_ respectively. We shall suppose that the rows in
_δ_ are ordered in such a way that


    -     
 - _li_ = ( _K_ +1)( _i−K_ 1+2) _/_ 2,

 - _k_ 0 _,i_ _≤_ _k_ 0 _,i_ +1, and

 - whenever _k_ 0 _,i_ = _k_ 0 _,i_ +1 we have _k_ 1 _,i_ _≤_ _k_ 1 _,i_ +1


for 1 _≤_ _i_ _≤_ _N_ . With this ordering we have _k_ 1 _,i_ = 0 whenever _i_ = 1 or _k_ 0 _,i−_ 1 + _k_ 1 _,i−_ 1 = _K_ .
Consider the polynomial




 - _N_

sgn( _σ_ )


_i_ =1



_P_ ( _X, Y_ ) =






_σ_




Δ( _b_ 2 _rσ_ ( _i_ ) + _b_ 1 _sσ_ ( _i_ ); _k_ 1 _,i_ )Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ ) _X_ _[l][i][r][σ]_ [(] _[i]_ [)] _Y_ _[l][i][s][σ]_ [(] _[i]_ [)] [�]



_,_



(4.10)
where _σ_ runs over all permutations _σ_ _∈_ S _N_, with S _N_ the symmetric group on _N_
elements, and sgn( _σ_ ) is the signature of the permutation _σ_ . As discussed in (4.7), we
notice that _P_ ( _X,_ _Y_ ) has integer coefficients. By expanding the determinant _γ_, we get



_γ_ = _P_




_α_ _[p][κ]_




   1 _[p][κ][, α]_ 2 _[p][κ]_ . We shall first present the following lemma for _P_ ( _X,_ _Y_ ).



Lemma 4.3. _Let_ _P_ ( _X,_ _Y_ ) _be_ _as_ _in_ (4.10) _._ _Then_ _for_ _any_ _q_ _∈_ C _,_ _we_ _have_







_._ (4.11)
1 _≤i,j≤N_



_P_ ( _X, Y_ ) = det




( _b_ 2 _rj_ + _b_ 1 _sj_ _−_ _q_ ) _k_ 1 _,i_ Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _X_ _[l][i][r][j]_ _Y_ _[l][i][s][j]_

_k_ 1 _,i_ !



Proof. Referring to (4.10), we have



_P_ ( _X, Y_ ) = det




Δ( _rjb_ 2 + _sjb_ 1; _k_ 1 _,i_ )Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _X_ _[l][i][r][j]_ _Y_ _[l][i][s][j]_ [�] 1 _≤i,j≤N_ _[.]_



Denote a _i_ as the _i_ -th row in _P_ ( _X,_ _Y_ ), i.e. a _i_ = (Δ( _rjb_ 2 + _sjb_ 1; _k_ 1 _,i_ )Δ( _li_ ; _T_ _[′]_ _, tj,_
_k_ 0 _,i_ ) _X_ _[l][i][r][j]_ _Y_ _[l][i][s][j]_ ), 1 _≤_ _j_ _≤_ _N_ . Next, denote



b1( _q_ )

...
b _N_ ( _q_ )



⎞


⎟
⎠


1 _≤i,j≤N_



_Q_ ( _q_ ) = det



⎛


⎜
⎝




      -      
where b _i_ ( _q_ ) = ( _b_ 2 _rj_ + _bk_ 11 _s,ij_ ! _−q_ ) _[k]_ [1] _[,i]_ Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _X_ _[l][i][r][j]_ _Y_ _[l][i][s][j]_, 1 _≤_ _j_ _≤_ _N_ . It suffices to

show that _P_ ( _X,_ _Y_ ) = _Q_ ( _q_ ). We note that a _i_ can be expressed as



where b _i_ ( _q_ ) =




( _b_ 2 _rj_ + _b_ 1 _sj_ _−q_ ) _[k]_ [1] _[,i]_



_k_ 11 _s,ij_ ! _q_ ) Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _X_ _[l][i][r][j]_ _Y_ _[l][i][s][j]_


312 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



a _i_ =




bb _ii_ (( _qq_ )) + _,_ [�] _[k]_ _x_ [1] =1 _[,i]_ _[m][x]_ [ a] _[i][−][x][,]_ ifotherwise _k_ 1 _,i_ = 0 _,_



where _mx_ _∈_ C. Thus, if we start rewriting from the last row, we obtain



⎞


⎟
⎟
⎟
⎟
⎠



_k_ �1 _,N_

+


_x_ =1



a1

...

a _N_ _−_ 1
a _N_ _−x_



a1

...

a _N_ _−_ 1
b _N_ ( _q_ )



⎞


⎟
⎟
⎟
⎟
⎠



⎞


⎟
⎟
⎟
⎟
⎠



⎛


⎜
⎜

_mx_ det ⎜⎜

⎝



_P_ ( _X, Y_ ) = det



⎛

a1

⎜
⎜⎜ ...
⎜
⎝ a _N_ _−_ 1

b _N_ ( _q_ )



= det



⎛


⎜
⎜
⎜
⎜
⎝



_._



We proceed similarly to the next preceding row and so on and finally obtain _P_ ( _X,_ _Y_ ) =
_Q_ ( _q_ ). 

5. Arithmetic lower bound for _**|γ|p**_


Our goal of this section is to deduce the arithmetic lower bound for _|γ|p_ . It is stated
in the following.


Proposition 5.1 _(Arithmetic_ _lower_ _bound)._ _We_ _have_ _the_ _lower_ _bound_




log _B_ [�] + log




_T_
_K_ ( _L_ + _T_ _[′]_ )




+ [11]




[107] _[T][ ′]_
3 [+] 103



103





+ log( _N_ !)



log _|γ|p_ _> −_ _[D]_

_e_




_KN_
3



��
+ _NT_ _[′]_ + 2 _p_ _[κ]_ ( _G_ 1 _h_ ( _α_ 1) + _G_ 2 _h_ ( _α_ 2))







+ ( _ωT_ + _ω_ 0) _N_




- _L_ + _T ′_
1 + log



_T_ _[′]_



(5.1)



_where_ _G_ 1 _,_ _G_ 2 _are_ _defined_ _in_ _Lemma_ _5.8_ _and_ _ω,_ _ω_ 0 _are_ _defined_ _in_ (2.11) _._


_5.1._ _Some_ _auxiliary_ _results_


Before giving a proof to Proposition 5.1, we present some technical lemmata.


Lemma 5.2. _Let_ _K,_ _L_ _be_ _in_ N _and_ _N_ _be_ _as_ _in_ (2.10) _._ _We_ _have_ _the_ _upper_ _bound_




 

( _k_ 0 _,k_ 1) _∈_ N0 [2]

_k_ 0+ _k_ 1 _≤K_




- 11
6 _[−]_ [log] _[ K]_ _._



⎞


⎟
⎟
⎠ _[≤]_ _[KN]_

3



log



⎛


⎜� _L_
⎜
⎝

_l_ =0



1
_k_ 0!



Proof. This follows from a slight modification to the proof of [13, Lemme A.1 p.73–75].
We shall omit the proof. 

_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 313




_,_



Lemma 5.3. _Let_ _N_ _,_ _g,_ _g_ _[′]_ _,_ _g_ _[′′]_ _be_ _in_ N _and_ _R,_ _S,_ _T_ _,_ _R_ _[′]_ _,_ _S_ _[′]_ _be_ _in_ N0 _with_ _R_ _[′]_ =




_R_
_g_ _[′]_




_and_ _g_ = _g_ _[′]_ _g_ _[′′]_ _._ _Let_ _m_ 1 _,_ _m_ 2 _,_ _c_ _be_ _in_ Z _with_ _m_ 1 _,_ _m_ 2 _and_ _g_ _coprime._ _Let_



_S_ _[′]_ =




_S_
_g_ _[′′]_



( _r_ 1 _,_ _s_ 1) _,_ _. . ._ _,_ ( _rN_ _,_ _sN_ ) _be_ _a_ _sequence_ _of_ _N_ _pairs_ _of_ _integers,_ _among_ _which_ _the_ _same_ _paired_
_value_ _appears_ _at_ _most_ ( _T_ + 1) _times,_ _satisfying_ _condition_ (4.9) _,_ _that_ _is_ 0 _≤_ _rν_ _≤_ _R,_
0 _≤_ _sν_ _≤_ _S,_ _m_ 1 _rν_ + _m_ 2 _sν_ _≡_ _c_ mod _g_ _for_ _all_ _ν_ = 1 _,_ _. . ._ _,_ _N_ _._ _Then_ _we_ _have_


( _R_ _[′]_ + 1)( _S_ _[′]_ + 1)( _T_ + 1) _≥_ _N._ (5.2)


Proof. The proof follows closely the first part of the proof of [9, Lemme 10]. Denote


_g_ _[′]_ = gcd( _m_ 2 _, g_ ) _,_ _g_ _[′′]_ = _g/g_ _[′]_ _._


Since _m_ 1 _,_ _m_ 2 and _g_ are coprime, we have gcd( _m_ 1 _,_ _g_ _[′]_ ) = 1. Denote by _c_ _[′]_ an integer with
0 _≤_ _c_ _[′]_ _≤_ _g_ _[′]_ _−_ 1 that satisfies _m_ 1 _c_ _[′]_ _≡_ _c_ mod _g_ _[′]_ . Note that such a condition for _c_ _[′]_ is always
valid since gcd( _m_ 1 _,_ _g_ _[′]_ ) = 1. Then (4.9) implies





_._



_rν_ = _c_ _[′]_ + _g_ _[′]_ _rν_ _[′]_ _[,]_ 0 _≤_ _rν_ _[′]_ _[≤]_ _[R][′]_ [:=]




_R_
_g_ _[′]_



To show this, we write _rν_ = _crν_ + _g_ _[′]_ _rv_ _[′]_ [with] [0] _[≤]_ _[c][rν]_ _[≤]_ _[g][′]_ _[−]_ [1] [and] [substitute] [this] [into]

(4.9) to get _m_ 1( _crν_ + _g_ _[′]_ _rν_ _[′]_ [)] [+] _[ m]_ [2] _[s][ν]_ _[≡]_ _[c]_ [mod] _[g]_ [,] [which,] [by] [writing] _[m]_ [2] [=] _[ g][′][u]_ [2][,] [implies]



To show this, we write _rν_ = _crν_ + _g_ _[′]_ _r_ _[′]_



_ν_ _[′]_ [)] [+] _[ m]_ [2] _[s][ν]_ _[≡]_ _[c]_ [mod] _[g]_ [,] [which,] [by] [writing] _[m]_ [2] [=] _[ g][′][u]_ [2][,] [implies]



_m_ 1 _crν_ + _m_ 1 _g_ _[′]_ _rν_ _[′]_ [+] _[ g][′][u]_ [2] _[s][ν]_ _[≡]_ _[m]_ [1] _[c][′]_ mod _g_ _[′]_ _._



This gives _m_ 1( _crν_ _−_ _c_ _[′]_ ) _≡_ 0 mod _g_ _[′]_ . Since gcd( _m_ 1 _,_ _g_ _[′]_ ) = 1, this gives _crν_ _≡_ _c_ _[′]_ mod _g_ _[′]_

and we deduce that _crν_ = _c_ _[′]_ . In addition, the same congruence (4.9) shows that for _r_ fixed,
the class of _s_ modulo� _g_ _[′′]_ �is uniquely determined. To show this, we write _sν_ = _csν_ + _g_ _[′′]_ _s_ _[′]_ _ν_

with 0 _≤_ _s_ _[′]_ _ν_ _[≤]_ _[S][′]_ [:=] _gS_ _[′′]_ _,_ 0 _≤_ _csν_ _≤_ _g_ _[′′]_ _−_ 1. We substitute the expression into (4.9) to

get




          -          - _ν_ _sν_ _ν_

with 0 _≤_ _s_ _[′]_ _[≤]_ _[S][′]_ [:=] _S_ _[′′]_ _,_ 0 _≤_ _csν_ _≤_ _g_ _[′′]_ _−_ 1. We substitute the expression into (4.9) to




_[′]_ _ν_ _[≤]_ _[S][′]_ [:=]




_S_
_g_ _[′′]_



_m_ 1 _rν_ + _m_ 2( _csν_ + _g_ _[′′]_ _s_ _[′]_ _ν_ [)] _[ ≡]_ _[c]_ mod _g,_



which, by writing _m_ 2 = _g_ _[′]_ _u_ 2 and _rν_ = _c_ _[′]_ + _g_ _[′]_ _rν_ _[′]_ [,] [implies]



_g_ _[′]_ ( _m_ 1 _rν_ _[′]_ [+] _[ u]_ [2] _[c][sν]_ [)] _[ ≡]_ _[c][ −]_ _[m]_ [1] _[c][′]_ mod _g._ (5.3)



Therefore, when _r_ is fixed, _rν_ _[′]_ [is] [fixed] [so] [that] _[c][sν]_ [can] [be] [determined] [by] [(][5.3][).] [To] [show]

that _csν_ is uniquely determined modulo _g_ _[′′]_, suppose there exist _csν_ 1 _,_ _csν_ 2 such that



_ν_ _[′]_ [+] _[ u]_ [2] _[c][sν]_ 1 [)] _[ ≡]_ _[c][ −]_ _[m]_ [1] _[c][′]_ _[≡]_ _[g][′]_ [(] _[m]_ [1] _[r][′]_



_g_ _[′]_ ( _m_ 1 _r_ _[′]_



_ν_ _[′]_ [+] _[ u]_ [2] _[c][sν]_ 1 [)] mod ( _g_ _[′]_ _g_ _[′′]_ )



_m_ 1 _r_ _[′]_



_ν_ _[′]_ [+] _[ u]_ [2] _[c][sν]_ 1 _[≡]_ _[m]_ [1] _[r][′]_



_ν_ _[′]_ [+] _[ u]_ [2] _[c][sν]_ 2 mod _g_ _[′′]_



_u_ 2 _csν_ 1 _≡_ _u_ 2 _csν_ 2 mod _g_ _[′′]_

_csν_ 1 _≡_ _csν_ 2 mod _g_ _[′′]_ since gcd( _u_ 2 _, g_ _[′′]_ ) = 1 _._


314 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



��                          -                          
Thus, as long as _r_ is fixed (i.e. _r_ _[′]_ is fixed), there are at most _gS_ _[′′]_ + 1 ( _T_ + 1) pairs of

integers ( _r,_ _s_ ) satisfying condition (4.9). Therefore, we have (5.2). 


��
_S_
_g_ _[′′]_




+ 1



Thus, as long as _r_ is fixed (i.e. _r_ _[′]_ is fixed), there are at most



Lemma 5.4. _Let_ _N_ _be_ _in_ N _,_ _R,_ _S,_ _T_ _be_ _in_ N0 _and_ Ψ(1) _be_ _as_ _in_ (2.10) _with_ Ψ(1) _≥_ _N_ _._
_Let_ ( _t_ 1 _,_ _. . ._ _,_ _tN_ ) _be_ _a_ _sequence_ _of_ _integers_ _between_ 0 _and_ _T_ _with_ _each_ _value_ _appearing_ _at_
_most_ ( _R_ + 1)( _S_ + 1) _times._ _Then_ _we_ _have_





_._ (5.4)




- _N_

_ti_ _≤_ _N_


_i_ =1



��
_N_
1 _−_
2Ψ(1)




_T_ + [3Ψ(1)]

2 _N_




_T_ + [3Ψ(1)]



Proof. We define _a_ =




_N_
( _R_ +1)( _S_ +1)




and consider the cases Ψ(1) _> N_ and Ψ(1) = _N_ sepa


rately. For Ψ(1) _> N_, we have [�] _[N]_




_[N]_

_i_ =1 _[t][i]_ _[≤]_ [(] _[R]_ [ + 1)(] _[S]_ [ + 1)] [�] _[a]_ _j_




_[N]_

_i_ =1 _[t][i]_ _[≤]_ [(] _[R]_ [+1)(] _[S]_ [+1)] [�] _[a]_ _j_



_j_ =0 [(] _[T]_ _[−]_ _[j]_ [).] [Whereas] [for] [Ψ(1)] [=]



_j_ =1 [((] _[T]_ [+ 1)] _[ −]_ _[j]_ [).]



_N_, we have _a_ =




_N_
( _R_ +1)( _S_ +1)




 - _i_ =1 _[i]_
= _T_ + 1 and [�] _[N]_



Both expressions are bounded above by _NT_ + ( _R_ + 1)( _S_ + 1) _T_ _−_ 2( _R_ +1)( _N_ [2] _S_ +1) [+] _[N]_ 2 [+]



��             12 [(] _[R]_ [ + 1)(] _[S]_ [ + 1)] [and] [hence] [by] _[N]_ 1 _−_ 2Ψ(1) _N_ _T_ + [3Ψ(1)] 2 _N_




  
[3Ψ(1)] 2 _N_ . 


Lemma 5.5. _Let_ _N_ _,_ _g,_ _g_ _[′]_ _,_ _g_ _[′′]_ _be_ _in_ N _and_ _R,_ _S,_ _T_ _,_ _R_ _[′]_ _,_ _S_ _[′]_ _be_ _in_ N0 _with_ _R_ _[′]_ =




_R_
_g_ _[′]_




_,_




_,_ _g_ = _g_ _[′]_ _g_ _[′′]_ _and_ ( _R_ _[′]_ + 1)( _S_ _[′]_ + 1)( _T_ + 1) _≥_ _N_ _._ _Let_ ( _t_ 1 _,_ _. . ._ _,_ _tN_ ) _be_ _a_ _sequence_ _of_



_S_ _[′]_ =




_S_
_g_ _[′′]_



_integers_ _between_ 0 _and_ _T_ _with_ _each_ _value_ _appearing_ _at_ _most_ ( _R_ _[′]_ +1)( _S_ _[′]_ +1) _times._ _Then_
_we_ _have_




- _N_


_i_ =1



_ti_ _≤_ _N_ ( _ωT_ + _ω_ 0)



_where_ _ω_ _and_ _ω_ 0 _are_ _defined_ _in_ (2.11) _._


Proof. This bound is obtained at once from inequality (5.4) of Lemma 5.4 after using
the trivial bounds _g_ _[′]_ ( _R_ _[′]_ + 1) _≤_ _R_ + _g_ and _g_ _[′′]_ ( _S_ _[′]_ + 1) _≤_ _S_ + _g_ . 



_,_



Lemma 5.6. _Let_ _K,_ _L,_ _T_ _,_ _T_ _[′]_ _,_ _g,_ _g_ _[′]_ _,_ _g_ _[′′]_ _be_ _in_ N _and_ _R,_ _S,_ _R_ _[′]_ _,_ _S_ _[′]_ _be_ _in_ N0 _with_ _R_ _[′]_ =




_R_
_g_ _[′]_




   -   
_S_ _[′]_ = _gS_ _[′′]_ _,_ _g_ = _g_ _[′]_ _g_ _[′′]_ _and_ _T_ _[′]_ _< T_ _._ _Let_ _N_ _be_ _as_ _in_ (2.10) _with_ ( _R_ _[′]_ +1)( _S_ _[′]_ +1)( _T_ +1) _≥_ _N_ _._

_Let_ ( _tk_ 0 _,k_ 1 _,l_ ) _be_ _a_ _sequence_ _of_ _N_ _integers_ _between_ _0_ _and_ _T_ _where_ 0 _≤_ _k_ 0 + _k_ 1 _≤_ _K_ _and_
0 _≤_ _l ≤_ _L_ _with_ _k_ 0 _,_ _k_ 1 _,_ _l ∈_ N0 _._ _Assume_ _that_ _each_ _tk_ 0 _,k_ 1 _,l_ _appears_ _at_ _most_ ( _R_ _[′]_ + 1)( _S_ _[′]_ + 1)
_times,_ _then_ _we_ _have_



_S_ _[′]_ =




_S_
_g_ _[′′]_




 

_k_ 0+ _k_ 1 _≤K_




_T_
_K_ ( _L_ + _T_ _[′]_ )




+ [11]




[11] [107] _[T][ ′]_

6 [+] 103



103







⎞

_|_ Δ( _l_ ; _T_ _[′]_ _, tk_ 0 _,k_ 1 _,l, k_ 0) _|_ ⎠ _<_ _[KN]_ 3





log



log



⎛

 - _L_

⎝


_l_ =0



��
+ _NT_ _[′]_



+ ( _ωT_ + _ω_ 0) _N_




- _L_ + _T ′_
1 + log

_T_ _[′]_


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 315


_where_ _ω_ _and_ _ω_ 0 _are_ _defined_ _in_ (2.11) _._




 - _tk_ 0 _,k_ 1 _,l_
_k_ 0



Proof. First, by Lemma 3.4 and noting that




_≤_ _[T]_ _k_ _[k]_ 0 [0] ! [,] [for] _[k]_ [0] _[≤]_ _[t][k]_ [0] _[,k]_ [1] _[,l]_ [we] [have]




_≤_ _[T]_ _[k]_ [0]




  107103 _T_ _[′]_ _k_ 0 _tk_ 0 _,k_ 1 _,l_
_k_ 0



_|_ Δ( _l_ ; _T_ _[′]_ _, tk_ 0 _,k_ 1 _,l, k_ 0) _| < e_




( _l_ + _T ′_ ) _tk_ 0 _,k_ 1 _,l−k_ 0

_e_ _[t][k]_ [0] _[,k]_ [1] _[,l]_ [+] _[T][ ′]_
_T_ _[′][ t][k]_ [0] _[,k]_ [1] _[,l]_




( _l_ + _T ′_ ) _tk_ 0 _,k_ 1 _,l−k_ 0



( _L_ + _T_ _[′]_ ) _[t][k]_ [0] _[,k]_ [1] _[,l][−][k]_ [0]



103 _._



_≤_ _[T][ k]_ [0]

_k_ 0!



_≤_ _[T][ k]_ [0]



_T_ ) _[k]_ [0] _[,k]_ [1] _[,l]_ [0] _e_ _[t][k]_ [0] _[,k]_ [1] _[,l]_ [+] _[T][ ′]_ [+] [107] 103 _[T]_ _[′]_ _[k]_ [0]

_T_ _[′][ t][k]_ [0] _[,k]_ [1] _[,l]_



The above upper bound� is also valid when _k_ 0 _>_ _tk_ 0 _,k_ 1 _,l_ . Next, by using Lemma 5.2,
Lemma 5.5 and [�] _[L]_ _[k]_ [0] [=] _[KN]_ [,]







3 [,]



_l_ =0



_k_ 0+ _k_ 1 _≤K_ _[k]_ [0] [=] _[KN]_ 3




- _L_







_|_ Δ( _l_ ; _T_ _[′]_ _, tk_ 0 _,k_ 1 _,l, k_ 0) _|_



_k_ 0+ _k_ 1 _≤K_



_l_ =0



⎛



⎛

 - _L_

⎝


_l_ =0



_k_ 0+ _k_ 1 _≤K_



⎛

 - _L_

⎝


_l_ =0






 

_k_ 0+ _k_ 1 _≤K_



_e_ _[t][k]_ [0] _[,k]_ [1] _[,l]_ [+] _[T][ ′]_ [+] [107] 103 _[T]_ _[′][k]_ [0]



⎞

- _tk_ 0 _,k_ 1 _,l_ ⎠




- _L_



⎛



⎞


_T_ _[k]_ [0] ⎠




_L_ + _T ′_

_T_ _[′]_



⎞


⎠







_<_




 - _L_

⎝




 

_k_ 0+ _k_ 1 _≤K_



_l_ =0

⎛



1
_k_ 0!



( _L_ + _T_ _[′]_ ) _[−][k]_ [0]



⎞


⎠



⎞


⎠




 - _L_

⎝




- _L_




_·_




 - _L_

⎝




- _L_




 

_k_ 0+ _k_ 1 _≤K_



_l_ =0



_l_ =0



_k_ 0+ _k_ 1 _≤K_



�( _ωT_ + _ω_ 0) _N_ ( _L_ + _T_ _[′]_ ) _[−]_ _[KN]_ 3 _e_ _[N]_ [(] _[ωT]_ [ +] _[ω]_ [0][+] _[T][ ′]_ [+] [107] 309 _[KT]_ _[′]_ ) _._




 _L_ + _T ′_
3



_T_ _[′]_



_≤_ _e_



_KN_ - 11 
3 6 _[−]_ [log] _[ K]_ _T_



_KN_



Thus, the upper bound in Lemma 5.6 follows. 


Lemma 5.7. _Let_ _K,_ _L,_ _R,_ - _S,_ _T_ _be_ _in_ N0� _and_ _N_ _,_ Ψ(1) _be_ _as_ _in_ (2.10) _with_ Ψ(1) _≥_ _N_ _._
_Let_ _lν_ _be_ _defined_ _as_ _lν_ = ( _K_ +1)( _ν−K_ 1+2) _/_ 2 _,_ (1 _≤_ _ν_ _≤_ _N_ ) _._ _For_ _each_ _sequence_ _of_ _integers_

( _r_ 1 _[′]_ _[,]_ _[. . .]_ _[,]_ _[r]_ _N_ _[′]_ [)] _[ between]_ [0] _[ and]_ _[R]_ _[such]_ _[that]_ _[none]_ _[of]_ _[them]_ _[is]_ _[repeated]_ _[more]_ _[than]_ [(] _[S]_ [+1)(] _[T]_ [ +1)]

_times,_ _we_ _have_ _the_ _estimates_




_ν−_ 1
( _K_ +1)( _K_ +2) _/_ 2



0�

_,_ (1 _≤_ _ν_ _≤_ _N_ ) _._ _For_ _each_ _sequence_ _of_ _integers_



( _r_ _[′]_



_M_ 1 _[′]_ _[−]_ _[G]_ 1 _[′]_ _[≤]_




- _N_


_ν_ =1



_lνr_ _[′]_



_ν_ _[′]_ _[≤]_ _[M][ ′]_ 1




_[ ′]_ 1 [+] _[ G]_ 1 _[′]_ _and_ _M_ 2 _[′]_



2 _[′]_ _[−]_ _[G]_ 2 _[′]_ _[≤]_




- _N_


_ν_ =1



_lνs_ _[′]_




_[′]_ _ν_ _[≤]_ _[M][ ′]_ 2




_[ ′]_ 2 [+] _[ G]_ 2 _[′]_



_where_





_,_



_._



1 [+] _[ · · ·]_ [ +] _[ r]_ _N_ _[′]_ [)]
1 _[′]_ [=] _[L]_ [(] _[r][′]_ _,_ _G_ _[′]_ 1
2

1 [+] _[ · · ·]_ [ +] _[ s]_ _N_ _[′]_ [)]
2 _[′]_ [=] _[L]_ [(] _[s][′]_ _,_ _G_ _[′]_ 2
2




1 _N_
4 _[−]_ 12Ψ(1)

1 _N_
4 _[−]_ 12Ψ(1)



_M_ _[′]_



_M_ _[′]_




_[′]_ 1 [=] _[N]_ [(] _[L]_ [ + 1)(] _[R]_ [ + 1)]

2

_[′]_ 2 [=] _[N]_ [(] _[L]_ [ + 1)(] _[S]_ [ + 1)]

2



Proof. The estimate for [�] _[N]_



_ν_ _[′]_ [is] [Lemme] [A.2] [in] [[][13][].] [The] [estimate] [for] [�] _[N]_ _ν_




_[N]_

_ν_ =1 _[l][ν][r][′]_




_[N]_

_ν_ =1 _[l][ν][s]_ _ν_ _[′]_



_ν_ =1 _[ν]_ _ν_ _ν_ =1 _[ν]_ _ν_

can be obtained similarly. 

316 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


The following lemma coincides with Lemma 5.7 when _g_ = 1.



Lemma 5.8. _Let_ _K,_ _L,_ _R,_ _S,_ _T_ _be_ _in_ N0 _,_ _g_ _be_ _in_ N _,_ _m_ 1 _,_ _m_ �2 _,_ _c_ _be_ _in_ Z _with_ - _m_ 1 _,_ _m_ 2 _and_
_g_ _coprime_ _and_ _g_ 0 _be_ _as_ _in_ (2.11) _._ _Let_ _lν_ _be_ _defined_ _as_ _lν_ = ( _K_ +1)( _ν−K_ 1+2) _/_ 2 _,_ (1 _≤_ _ν_ _≤_ _N_ ) _._

_Let_ ( _r_ 1 _,_ _s_ 1) _,_ _. . ._ _,_ ( _rN_ _,_ _sN_ ) _be_ _sequence_ _of_ _N_ _pairs_ _of_ _integers,_ _which_ _among_ _them_ _the_ _same_
_paired_ _value_ _appears_ _at_ _most_ ( _T_ +1) _times,_ _satisfying_ _condition_ (4.9) _,_ _that_ _is_ 0 _≤_ _rν_ _≤_ _R,_
0 _≤_ _sν_ _≤_ _S,_ _m_ 1 _rν_ + _m_ 2 _sν_ _≡_ _c_ mod _g_ _for_ _all_ _ν_ = 1 _,_ _. . ._ _,_ _N_ _._ _Then_ _we_ _have_ _the_ _estimates_



�2 _,_ _c_ _be_ _in_ Z
_ν−_ 1
( _K_ +1)( _K_ +2) _/_ 2




- _m_ 1 _,_ _m_ 2 _and_
_,_ (1 _≤_ _ν_ _≤_ _N_ ) _._



_M_ 1 _−_ _G_ 1 _≤_




- _N_


_ν_ =1



_lνrν_ _≤_ _M_ 1 + _G_ 1 _,_ _M_ 2 _−_ _G_ 2 _≤_




- _N_


_ν_ =1



_lνsν_ _≤_ _M_ 2 + _G_ 2 (5.5)



_where_



_M_ 1 = _[L]_ [(] _[r]_ [1][ +] _[ · · ·]_ [ +] _[ r][N]_ [)]




[ +] _[ r][N]_ [)]

_,_ _M_ 2 = _[L]_ [(] _[s]_ [1][ +] _[ · · ·]_ [ +] _[ s][N]_ [)]
2 2



_,_
2



_G_ 1 = _[N]_ [(] _[L]_ [ + 1)(] _[R]_ [ +] _[ g]_ [)] _[g]_ [0]




_[R]_ [ +] _[ g]_ [)] _[g]_ [0]

_,_ _G_ 2 = _[N]_ [(] _[L]_ [ + 1)(] _[S]_ [ +] _[ g]_ [)] _[g]_ [0]
2 2



_._
2



Proof. We shall show that _M_ 1 _−_ _G_ 1 _≤_ [�] _[N]_ _ν_



Proof. We shall show that _M_ 1 _−_ _G_ 1 _≤_ _ν_ =1 _[l][ν][r][ν]_ _[≤]_ _[M]_ [1][ +] _[ G]_ [1][.] [The] [second] [result] _[M]_ [2] _[ −]_

_G_ 2 _≤_ [�] _[N]_ _ν_ =1 _[l][ν][s][ν]_ _[≤]_ _[M]_ [2] [+] _[ G]_ [2] [can] [be] [obtained] [similarly] [by] [simply] [replacing] _[r]_ [with] _[s]_ [.]



_ν_ =1 _[l][ν][s][ν]_ _[≤]_ _[M]_ [2] [+] _[ G]_ [2] [can] [be] �� [obtained] - - [similarly] [by] [simply] [replacing] _[r]_ [with] _[s]_ [.]



��
_S_
_g_ _[′′]_




( _T_ + 1) pairs of integers ( _r,_ _s_ ) satisfying



By Lemma 5.3, there are at most




 + 1



condition (4.9) while _r_ (and hence _r_ _[′]_ ) is fixed. Applying Lemma 5.7 to the sequence of
integers ( _r_ 1 _[′]_ _[,]_ _[. . .]_ _[,]_ _[r]_ _N_ _[′]_ [)] [in] [Lemma] [5.3] [gives]



_M_ 1 _[′]_ _[−]_ _[G]_ 1 _[′]_ _[≤]_




- _N_


_ν_ =1



_lνr_ _[′]_



_ν_ _[′]_ _[≤]_ _[M][ ′]_ 1




_[ ′]_ 1 [+] _[ G]_ 1 _[′]_



1 _[′]_ [=] _L_ ( _r_ _[′]_




_[′]_ 1 [=] _N_ ( _L_ +1)(2 _R_ _[′]_ +1)




   -   2 _R_ _[′]_ +1) 14 _[−]_ 12( _R_ _[′]_ +1)( _SN_ _[′]_ +1)( _T_ +1) . Recall that



where _M_ _[′]_



1 _[′]_ [+] _[···]_ [+] _[r]_ _N_ _[′]_ [)]
2, _G_ _[′]_ 1




                     -                      
_rν_ = _c_ _[′]_ + _g_ _[′]_ _rν_ _[′]_ in Lemma 5.3 and _lν_ = ( _K_ +1)( _ν−K_ 1+2) _/_ 2 for 1 _≤_ _ν_ _≤_ _N_ . We get

- _Nν_ =1 _[l][ν]_ [=] _[NL]_ 2 and thus



_rν_ = _c_ _[′]_ + _g_ _[′]_ _r_ _[′]_



_ν_ in Lemma 5.3 and _lν_ =




_ν−_ 1
( _K_ +1)( _K_ +2) _/_ 2



2 and thus




  - _N_

_M_ 1 _[′]_ _[g][′]_ [ +] _[ c][′]_

_ν_ =1



_ν_ =1



_lν_ + _g_ _[′]_ _G_ _[′]_ 1




 - _N_

_[ ′]_ 1 _[g][′]_ [ +] _[ c][′]_



_lν_ _−_ _g_ _[′]_ _G_ _[′]_ 1 _[≤]_




- _N_


_ν_ =1



_lν_ ( _c_ _[′]_ + _g_ _[′]_ _r_ _[′]_



_ν_ _[′]_ [)] _[ ≤]_ _[M][ ′]_ 1



_M_ 1 _−_ _g_ _[′]_ _G_ _[′]_ 1 _[≤]_




- _N_


_ν_ =1



_lνrν_ _≤_ _M_ 1 + _g_ _[′]_ _G_ _[′]_ 1 _[.]_




                    
Trivially, we have the upper bound _R_ _[′]_ +1 = _gR_ _[′]_




+1 _≤_ _[R]_ [+] _g_ _[′][g][′]_ (that is ( _R_ _[′]_ +1) _g_ _[′]_ _≤_ _R_ + _g_ _[′]_ _≤_



_R_ + _g_ ) and _g_ _[′′]_ ( _S_ _[′]_ + 1) _≤_ _S_ + _g_ . Therefore, _g_ _[′]_ _G_ _[′]_ 1 _[≤]_ _[N]_ [(] _[L]_ [+1)(] 8 _[R]_ [+] _[g]_ [)] _−_ 24( _NS_ [2] +( _Lg_ )(+1) _T_ +1) _g_ _[≤]_ _[G]_ [1][.] 

_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 317


_5.2._ _Deduction_ _of_ _Proposition_ _5.1_


We shall prove Proposition 5.1. It is based on the following _p_ -adic analogue of Liouville’s inequality.


Lemma 5.9 _(p-adic_ _analogue_ _of_ _Liouville’s_ _inequality)._ _For_ _any_ _polynomial_ _P_ ( _X,_ _Y_ ) _,_ _with_
_integer_ _coefficients_ _and_ _all_ _algebraic_ _numbers_ _ξ_ _and_ _ζ_ _contained_ _in_ Q _p_ _such_ _that_ _P_ ( _ξ,_ _ζ_ ) =
0 _,_ _we_ _have_ _the_ _lower_ _bound_


log _|P_ ( _ξ, ζ_ ) _|p_ _≥−_ [[][Q][(] _[ξ, ζ]_ [) :][ Q][]] (log _L_ ( _P_ ) + (deg _X P_ ) _h_ ( _ξ_ ) + (deg _Y_ _P_ ) _h_ ( _ζ_ )) _,_

_ef_


_where_ _e_ _and_ _f_ _denote_ _as_ _before_ _the_ _ramification_ _index_ _and_ _the_ _residue_ _degree_ _of_ _the_
_extension_ _of_ Q _p_ ( _ξ,_ _ζ_ ) _over_ Q _p,_ _and_ _where_ _L_ ( _P_ ) _,_ _the_ _length_ _of_ _polynomial_ _P_ _,_ _is_ _the_ _sum_
_of_ _the_ _absolute_ _values_ _of_ _the_ _coefficients_ _of_ _P_ _._


Proof. See Yu [29, Lemma 2.1]. 


Proof of Proposition 5.1� . By referring� to _P_ ( _X,_ _Y_ ) in (4.10), _γ_ in (4.8) and Lemma 4.3,
we notice that _γ_ = _P_ _α_ _[p][κ]_ _[, α][p][κ]_, which can be expressed as




_α_ _[p][κ]_




   1 _[p][κ]_ _[, α]_ 2 _[p][κ]_, which can be expressed as



1 _p_ _[κ]_ _lirσ_ ( _i_ ) _α_








( _b_ 2 _rσ_ ( _i_ ) + _b_ 1 _sσ_ ( _i_ ) _−_ _q_ ) _[k]_ [1] _[,i]_



_p_ _[κ]_ _lisσ_ ( _i_ )
2



_γ_ =






_σ_



sgn( _σ_ )




- _N_


_i_ =1



_k_ 11 _,iσ_ !( _i_ ) Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ ) _α_



(5.6)
for any _q_ _∈_ C, where _σ_ runs over all permutations _σ_ _∈_ S _N_ and where sgn( _σ_ ) is the signa
andture [�] of _[N]_ the _[k]_ permutation [1] _[,i]_ [=][ �] _[L]_ - _σ_ . We choose _[k]_ [1] _[,i]_ _q_ [=] = [ �] _[Rb][L]_ [2][+] 2 _[Sb]_ _K_ [1] (. _K_ Then+1)( _K_ +2)using= Lemma _[KN]_ [,] [we] 5.2 [deduce], Lemma [that] 5.6




_[N]_ _i_ =1 _[k]_ [1] _[,i]_ [=][ �] _[L]_ _l_



_K_ ( _K_ +1)( _K_ +2)



3 [,] [we] [deduce] [that]



_l_ =0




_k_ 0 _,i_ + _k_ 1 _,i≤K_ _[k]_ [1] _[,i]_ [=][ �] _[L]_ _l_



_l_ =0



6 _K_ +2) = _[KN]_ 3








- _N_



( _b_ 2 _rσ_ ( _i_ ) + _b_ 1 _sσ_ ( _i_ ) _−_ _q_ ) _[k]_ [1] _[,i]_



�����



_L_ ( _P_ ) =



�����



_σ_


_≤_ _N_ !


_< N_ !



_i_ =1







_k_ 11 _,iσ_ !( _i_ ) Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ )




- _N_


_i_ =1



�����




- _N_


_i_ =1



Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ )

�����





 - _N_



�����



max
����� _σ_



�����



( _b_ 2 _rσ_ ( _i_ ) + _b_ 1 _sσ_ ( _i_ ) _−_ _q_ ) _[k]_ [1] _[,i]_



_i_ =1



1
_k_ 1 _,i_ !



max

_σ_




_BT_   _K_ ( _L_ + _T_ _[′]_ )




- _[KN]_
3 [�]
_L_ + _T ′_

_T_ _[′]_



�( _ωT_ + _ω_ 0) _N_




  11 _KN_

_·_ exp + [107] _[KNT][ ′]_ + ( _ωT_ + _ω_ 0 + _T_ _[′]_ ) _N_
9 309





_._ (5.7)



DuefromtoLemmathe definition5.8 to estimateof _g_ in (both2.3), the [�] _[N]_ integers _[l][i][r][σ]_ [(] _[i]_ [)] _m_ [and] 1 _,_ _m_ [�] 2 _[N]_ and _[l][i][s]_ _g_ _[σ]_ are [(] _[i]_ [)] [in] coprime. [(][5.6][).] [Denote] We use [by] (5.5 _[V]_ [1] )




_[N]_

_i_ =1 _[l][i][r][σ]_ [(] _[i]_ [)] [and] [�] _[N]_ _i_



_i_ =1 _[l][i][s][σ]_ [(] _[i]_ [)] [in] [(][5.6][).] [Denote] [by] _[V]_ [1]


318 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


(resp. _V_ 2) the integral part of _M_ 1 + _G_ 1 (resp. _M_ 2 + _G_ 2), and by _U_ 1 (resp. _U_ 2) the smallest
integer _≥_ _M_ 1 _−_ _G_ 1 (resp. _M_ 2 _−_ _G_ 2). Then



2



1 _[p][κ][V]_ [1] _α_ 2 _[p][κ][V]_ [2]




  1
2 _[p][κ][V]_ [2] _P_ _α_ _[p][κ]_





_,_



1 1

_,_
1 _[p][κ]_ _α_ 2 _[p][κ]_



_γ_ = _P_




_α_ _[p][κ]_




   1 _[p][κ]_ _[, α]_ 2 _[p][κ]_ = _α_ 1 _[p][κ][V]_ [1]



where _P_ [�] ( _X,_ _Y_ ) is a polynomial with integer coefficients. Besides, the length _L_ ( _P_ [�] ) is equal
to _L_ ( _P_ ), and the degree of _X_ and _Y_ for _P_ [�] ( _X,_ _Y_ ) are bounded respectively by _V_ 1 _−_ _U_ 1
and _V_ 2 _−_ _U_ 2.

Now we apply Lemma 5.9 to the polynomial _P_ [�], knowing that _h_ ( _αi_ _[−][p][κ]_ ) = _p_ _[κ]_ _h_ ( _αi_ ) for

_i_ = 1 _,_ 2 and noting that _D_ = [[][Q][(] _[α]_ [1] _[,α]_ [2][):][Q][]], to give the lower bound



Now we apply Lemma 5.9 to the polynomial _P_ [�], knowing that _h_ ( _α_ _[−][p][κ]_



_f_ [2], to give the lower bound



2



�����
_p_



_≥−_ _[D]_

_e_




log _L_ ( _P_ [�] ) + (deg _X_ _P_ [�] ) _h_ ( _α_ 1 _[−][p][κ]_







log




 1
_P_
�����
_α_ _[p][κ]_



1
_,_
1 _[p][κ]_ _α_ 2 _[p][κ]_



1 _[−][p][κ]_ ) + (deg _Y_ _P_ [�] ) _h_ ( _α_ 2 _[−][p][κ]_



2 )



_≥−_ _[D]_

_e_




- log _L_ ( _P_ [�] ) + _p_ _[κ]_ ( _V_ 1 _−_ _U_ 1) _h_ ( _α_ 1) + _p_ _[κ]_ ( _V_ 2 _−_ _U_ 2) _h_ ( _α_ 2) _._



Note that _L_ ( _P_ [�] ) = _L_ ( _P_ ), _|α_ 1 _|p_ = _|α_ 2 _|p_ = 1 and _Vi −_ _Ui_ _≤_ 2 _Gi_ for _i_ = 1 _,_ 2. Thus,



_e_ [(log] _[ L]_ [(] _[P]_ [) + 2] _[p][κ]_ [ (] _[G]_ [1] _[h]_ [(] _[α]_ [1][) +] _[ G]_ [2] _[h]_ [(] _[α]_ [2][)))] _[ .]_



log _|γ|p_ = log




 ��� _P_ _α_ _[p][κ]_



1 _[p][κ]_ _[, α]_ 2 _[p][κ]_ ����
_p_ _[≥−]_ _[D]_ _e_



The lower bound in (5.1) can be obtained after using the upper bound of _L_ ( _P_ ) in
(5.7). 

6. Analytic upper bound for _**|γ|p**_


The goal of this section is to deduce the analytic upper bound for _|γ|p_, which is stated
in


Proposition 6.1 _(Analytic_ _upper_ _bound)._ _Suppose_ _that_


_|Λ|p_ _≤_ _p_ _[−]_ [(] _[V]_ [ +] _[u]_ [)] _,_ (6.1)


_where_ _V_ _>_ _p−_ 1 1 _[is]_ _[defined]_ _[in]_ [(][2.13][)] _[.]_ _[Then]_




1
_λ_ +
_p −_ 1



��

log _p._ (6.2)



log _|γ|p_ _< N_


_6.1._ _Some_ _auxiliary_ _results_




_Tλ −_ _[V]_ _[K]_

2 [+] 3



We first present some technical lemmata and the _p_ -adic Schwarz’s lemma.


Lemma 6.2. _For_ _any_ _n_ _∈_ N _,_ _we_ _have_ _vp_ ( _n_ !) _<_ _p−n_ 1 _[.]_


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 319


Proof. See for example Neukirch [21, p.138–139]. 

Lemma 6.3. _Let_ _θ_ _be_ _an_ _element_ _of_ Q _p_ _such_ _that_ _vp_ ( _θ −_ 1) _>_ 0 _._ _Then_



1
_p vp_ ( _θ −_ 1) _,_ _if_ _vp_ ( _θ −_ 1) _<_ _p −_ 1 _[,]_

1
_vp_ ( _θ −_ 1) + 1 _,_ _if_ _vp_ ( _θ −_ 1) _>_ _p −_ 1 _[,]_



_vp_ ( _θ_ _[p]_ _−_ 1) =



⎧
⎪⎨


⎪
⎩



_p_ 1 1
_vp_ ( _θ_ _[p]_ _−_ 1) _≥_ _p −_ 1 [=] _p −_ 1 [+ 1] _[,]_ _if_ _vp_ ( _θ −_ 1) = _p −_ 1 _[.]_


Proof. See [9, Lemme 3]. This has also been used for example in the proof of [29, Lemma
1.2] and [30, Lemma 1.1]). 

Lemma 6.4. _Suppose_ _θ_ _∈_ K _v_ _satisfies_ _vp_ ( _θ −_ 1) _>_ 0 _(that_ _is_ _vp_ ( _θ −_ 1) _≥_ [1] _e_ _[)]_ _[and]_ _[let]_ _[κ]_ _[≥]_ [0]

_be_ _the_ _integer_ _satisfying_ _the_ _inequalities_ (2.1) _,_ _that_ _is_ _p_ _[κ][−]_ [1] _≤_ _p_ 2 _−e_ 1 _[< p][κ][.]_ _[Then]_


1 1

_vp_ ( _θ_ _[p][κ]_ _−_ 1) _≥_ _[p]_ 2 _[κ]_ _e_ [+] _p −_ 1 _[>]_ _p −_ 1 _[.]_ (6.3)


Proof. See Yu [31, Lemma 1.1]. 

It should be noted that if _p_ _≥_ 5, _e_ = 1 (equivalently if _κ_ = 0, _e_ = 1), we have
_vp_ ( _θ_ _[p][κ]_ _−_ 1) = _vp_ ( _θ −_ 1) _≥_ 1 = _[p]_ _p_ _[−]_ _−_ [2] 1 [+] _p−_ 1 1 _[>]_ _p−_ 1 1 [.]


Lemma 6.5. _Let_ _u_ _be_ _in_ N _._ _For_ _any_ _root_ _of_ _unity_ _ξ_ _of_ _order_ _exactly_ _p_ _[u]_ _,_ _the_ _ramification_
_index_ _of_ _the_ _extension_ Q _p_ ( _ξ_ ) _/_ Q _p_ _is_ _equal_ _to_ _p_ _[u][−]_ [1] ( _p_ _−_ 1) _._ _Furthermore,_ _for_ _any_ _m_ _∈_ N
_not_ _divisible_ _by_ _p,_ _we_ _have_




      

_ζ_ _[mpu]_ =1

_ζ_ =1


Proof. See [9, Lemme 5, p.319]. 


_vp_ ( _ζ −_ 1) = _u._



Lemma 6.6 _(Krasner’s_ _lemma)._ _Let_ _ξ_ _and_ _σ_ _be_ _in_ Q _p._ _Let_ _ξ_ 1 = _ξ,_ _ξ_ 2 _,_ _. . ._ _,_ _ξd_ _denote_ _the_
_Galois_ _conjugates_ _of_ _ξ_ _over_ Q _p._ _If_ _vp_ ( _σ −_ _ξ_ ) _> vp_ ( _σ −_ _ξi_ ) _for_ _i_ = 2 _,_ _. . ._ _,_ _d,_ _then_ _ξ_ _belongs_
_to_ _the_ _field_ Q _p_ ( _σ_ ) _._


Proof. See for example [22, p.130]. 

Before stating the _p_ -adic Schwarz’s lemma, we introduce some notations. Let K be
a complete ultrametric valuation field of characteristic 0 with residual characteristic _p_ .
Let _f_ = [�] _n≥_ 0 _[a][n][X]_ _[n]_ [be] [a] [formal] [power] [series] [with] [coefficients] [in] [K] [such] [that] [there]

exists a real number _R >_ 0 satisfying lim _n→_ + _∞_ _|an|pR_ _[n]_ = 0. Then, _f_ defines an analytic


320 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


function on the disc _{z_ _∈_ K : _|z|p_ _≤_ _R}_ . For any _r_ _∈_ R such that 0 _≤_ _r_ _≤_ _R_, we put
_|f_ _|r_ = sup _n≥_ 0 _|an|pr_ _[n]_ . We have


_|f_ _|r_ _≤|f_ _|R._ (6.4)


In particular, if K is algebraically closed, then _|f_ _|r_ = sup _|z|p≤r |f_ ( _z_ ) _|p_ and (6.4) expresses
the maximum principle.


Lemma 6.7 _(p-adic_ _Schwarz’s_ _lemma)._ _Let_ _p be_ _a_ _prime_ _number._ _Let_ _M_ _be_ _in_ N0 _,_ _r,_ _R_ _be_
_in_ R _satisfying_ 0 _< r_ _≤_ _R_ _and_ _f_ _be_ _an_ _analytic_ _function_ _on_ _the_ _disc_ _{z_ _∈_ C _p_ : _|z|p_ _≤_ _R}._
_Assume_ _f_ _has_ _a_ _zero_ _of_ _multiplicity_ _at_ _least_ _M_ _at_ 0 _._ _Then_



_|f_ _|r_ _≤_




- - _−M_
_R_

_|f_ _|R._

_r_



Proof. We consider the function _z_ _�→_ _g_ ( _z_ ) = _z_ _[−][M]_ _f_ ( _z_ ), which is analytic in the disc
_{z_ _∈_ C _p_ : _|z|p_ _≤_ _R}_ . Since _r_ _≤_ _R_, we have _|g|r_ _≤|g|R_ with _|g|r_ = _r_ _[−][M]_ _|f_ _|r_ and
_|g|R_ = _R_ _[−][M]_ _|f_ _|R_ . This completes the proof. See also [7, Proposition 1] and [17, Satz
3]. 

_6.2._ _Deduction_ _of_ _Proposition_ _6.1_


In this section we deduce the analytic upper bound for _|γ|p_ in Proposition 6.1. Our
proof follows first the line of arguments of [9] and then [12] with an application of the
_p_ -adic Schwarz’s lemma. We shall assume that (6.1) holds in this section.


Lemma 6.8. _Recall_ _θ_ 1 _and_ _θ_ 2 _as_ _defined_ _in_ (2.8) _._ _We_ _introduce_



1 _[p][κ][l][i][r][j]_ _θ_ 2 _[p][κ][l][i][s][j]_







(6.5)
1 _≤i,j≤N_



_γ_ _[′]_ = det




( _b_ 2 _rj_ + _b_ 1 _sj_ _−_ _q_ ) _k_ 1 _,i_



_k_ 11 _,ij_ ! Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _θ_ 1 _[p][κ][l][i][r][j]_



2



_where_ _q_ _is_ _any_ _number_ _in_ C _and_ _set_ _Λ_ [�] = _θ_ 1 _[b]_ [1] _[−]_ _[θ]_ 2 _[b]_ [2] _[.]_ _[Then]_ _[we]_ _[have]_


_vp_ ( _γ_ ) = _vp_ ( _γ_ _[′]_ ) _and_ _vp_ ( _Λ_ ) = _vp_ ( _Λ_ [�] ) _._



Proof. We consider the determinant� - _γ_ stated in (4.8) and utilize _P_ ( _X,_ _Y_ ) as defined in
(4.10). Recall that _γ_ = _P_ _α_ _[p][κ]_ _[, α][p][κ]_ . By referring to (4.11), we get




_α_ _[p][κ]_




   1 _[p][κ]_ _[, α]_ 2 _[p][κ]_ . By referring to (4.11), we get



1 _[p][κ][l][i][r][j]_ _α_ 2 _[p][κ][l][i][s][j]_







_._
1 _≤i,j≤N_



_γ_ = det




( _b_ 2 _rj_ + _b_ 1 _sj_ _−_ _q_ ) _k_ 1 _,i_



_k_ 11 _,ij_ ! Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _α_ 1 _[p][κ][l][i][r][j]_



2



Since _m_ 1 _rj_ + _m_ 2 _sj_ _≡_ _c_ mod _g_ ( _j_ = 1 _,_ _. . ._ _,_ _N_ ), by rewriting _α_ 1 _,_ _α_ 2 as defined in (2.8), we
obtain


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 321


_γ_ = _ζ_ _[cp][κ]_ [(][�] _i_ _[N]_ =1 _[l][i]_ [)] _γ_ _[′]_ _._


Therefore, _vp_ ( _γ_ ) = _vp_ ( _γ_ _[′]_ ) follows because _vp_ ( _ζ_ ) = 0. Next, under the assumption (6.1),
since


_Λ_ = _α_ 1 _[b]_ [1] _[−]_ _[α]_ 2 _[b]_ [2] [=] _[ ζ]_ _[m]_ [1] _[b]_ [1] _[θ]_ 1 _[b]_ [1] _[−]_ _[ζ]_ _[m]_ [2] _[b]_ [2] _[θ]_ 2 _[b]_ [2]


has positive valuation, _m_ 1 _b_ 1 and _m_ 2 _b_ 2 are necessarily in the same class modulo _g_ . Thus,
it follows that _vp_ ( _Λ_ ) = _vp_ ( _Λ_ [�] ). 

Lemma 6.8 reveals that it suffices to verify Proposition 6.1 with _α_ 1 = _θ_ 1, _α_ 2 = _θ_ 2 being
principal units. We recall from (2.9) that _u_ is such that _p_ _[u]_ divides exactly gcd( _b_ 1 _,_ _b_ 2). In
case that _u_ _>_ 0, we set




_[′]_ 1 [=] _p_ _[b]_ [1] _[u]_ _[,]_ _b_ _[′]_ 2



_b_ 2



_b_ _[′]_




_[′]_ 2 [=] _p_ _[b]_ [2] _[u]_ _[,]_ _β_ = _[b]_ _b_ [1] 2



1
1

_[θ]_

_θ_ _[b]_ 2 _[′]_



(6.6)
2
2 _[b][′]_



1

= _[b][′]_



1
_b_ _[′]_




_[′]_ 1 _,_ _σ_ = _[θ]_ 1 _[b]_ 1 _[′]_

_[′]_ 2 _θ_ _[b]_ 2 _[′]_



and we may assume that _p_ does not divide _b_ _[′]_ 2 [.] [Let] _[ξ]_ [1] _[,]_ _[. . .,]_ _[ξ][p][u]_ [be] [all] [the] _[p][u]_ [-th] [roots] [of]

unity in Q _p_ with the ordering


_vp_ ( _σ −_ _ξ_ 1) _≥· · · ≥_ _vp_ ( _σ −_ _ξp_ _[u]_ ) _._ (6.7)


Let _Λ_ _[′]_ be defined as


_Λ_ _[′]_ = _θ_ 1 _[b]_ 1 _[′]_ _[−]_ _[ξ]_ [1] _[θ]_ 1 _[b]_ 2 _[′]_ _[.]_ (6.8)


Lemma 6.9. _Suppose_ _that_ _(6.1)_ _holds._ _Then_ _we_ _have_ _ξ_ 1 _[p][κ]_ = 1 _and_ _the_ _lower_ _bound_


_vp_ ( _Λ_ _[′]_ ) = _vp_ ( _Λ_ ) _−_ _u ≥_ _V._ (6.9)


Proof. We follow the line of arguments of [9, p.323–324] to achieve this. Note by using
(2.15), Lemma 6.8 and the hypothesis that



2

2 _[p][u]_

_θ_ _[b][′]_







= _vp_




_[′]_ 2 _[p][u]_







_vp_ ( _σ_ _[p][u]_ _−_ 1) = _vp_




_θ_ _[b][′]_



1 _[p][u]_

1 _[b][′]_ _−_ _θ_ 2 _[b][′]_




_[′]_ 1 _[p][u]_



2 _[b]_ 2 _[′]_ _[p][u]_



�� _Λ_
_θ_ 2 _[b]_ [2]



1
= _vp_ ( _Λ_ ) _≥_ _V_ + _u >_ _p −_ 1 [+] _[ u.]_



In other words, we have


   - _p_ _[u]_


_v_ =1



1
_vp_ ( _σ −_ _ξv_ ) = _vp_ ( _Λ_ ) _≥_ _V_ + _u >_ _p −_ 1 [+] _[ u.]_ (6.10)



With the ordering of these roots as in (6.7), we shall show that in fact _vp_ ( _σ_ _−_ _ξ_ 1) _>_
_vp_ ( _σ −_ _ξ_ 2). By the ultrametric inequality,


322 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_




= _vp_ ( _ξv −_ _ξ_ 1) _≥_ min _{vp_ ( _σ −_ _ξv_ ) _, vp_ ( _σ −_ _ξ_ 1) _}_ = _vp_ ( _σ −_ _ξv_ ) (6.11)



_vp_




_ξv_
_ξ_ 1




_−_ 1



for _v_ = 2 _,_ _. . ._ _,_ _p_ _[u]_ . Next, we consider [�]

_ξ_ _[pu]_ =1



_vp_ ( _ξ −_ 1), where each of the _ξ_ in the sum


_ξ_ =1




_[ξ]_ _ξ_ _[v]_ 1 [(] _[v]_ [= 2] _[,]_ [3] _[,]_ _[. . .]_ _[,]_ _[p][u]_ [),] [so] [that] _[ξ]_ - [= 1] [and] - _[ξ][p][u]_ [= 1.] [Besides,] [for] [each]



mation represents _ξ_ = _[ξ][v]_



_ξ_ 1              -              
of these valuations _vp_ ( _ξ −_ 1), we have _vp_ ( _ξ −_ 1) = _vp_ _ξξv_ 1 _[−]_ [1] _≥_ _vp_ ( _σ −_ _ξv_ ) from (6.11).

Therefore, using (6.10),



of these valuations _vp_ ( _ξ −_ 1), we have _vp_ ( _ξ −_ 1) = _vp_




_ξv_
_ξ_ 1 _[−]_ [1]



_vp_ ( _σ −_ _ξ_ 1) +






_ξ_ _[pu]_ =1

_ξ_ =1



_vp_ ( _ξ −_ 1) _≥_ _vp_ ( _σ −_ _ξ_ 1) +




- _p_ _[u]_


_v_ =2



_vp_ ( _σ −_ _ξv_ )




1

_>_
_p −_ 1 [+] _[ u.]_



= _vp_




_σ_ _[p][u]_ _−_ 1



According to Lemma 6.5, [�]

_ξ_ _[pu]_ =1



_vp_ ( _ξ −_ 1) = _u_, yielding _vp_ ( _σ −_ _ξ_ 1) _>_ _p−_ 1 1 [.] [We] [claim]



_ξ_ =1

that this implies _vp_ ( _σ −_ _ξ_ 1) _>_ _vp_ ( _σ −_ _ξ_ 2). Indeed, if _vp_ ( _σ −_ _ξ_ 1) = _vp_ ( _σ −_ _ξ_ 2), then with
the ultrametric inequality,




 1

_−_ 1 = _vp_ ( _ξ_ 2 _−_ _ξ_ 1) _≥_ _vp_ ( _σ −_ _ξ_ 2) _>_

_p −_ 1 _[,]_



1
_p_ _[w][−]_ [1] ( _p −_ 1) [=] _[ v][p]_




_ξ_ 2
_ξ_ 1



where _p_ _[w]_ denotes the exact order of the root of unity _ξ_ _[ξ]_ 1 [2] [= 1,] [a] [contradiction.] [Lemma][ 6.6]

(Krasner’s lemma) then shows that _ξ_ 1 belongs to the field Q _p_ ( _σ_ ) _⊆_ K _v_ . If we denote by _p_ _[w]_

the order of the root of unity _ξ_ 1, then the ramification index of the extension Q _p_ ( _ξ_ 1) _/_ Q _p_
equals _p_ _[w][−]_ [1] ( _p_ _−_ 1) by Lemma 6.5. It follows from Q _p_ ( _σ_ ) _⊆_ K _v_ that _p_ _[w][−]_ [1] ( _p_ _−_ 1) _≤_ _e_ .
Together with (2.1) we have


_p_ _[w][−]_ [1] ( _p −_ 1) _≤_ _e <_ [1]

2 _[p][κ]_ [(] _[p][ −]_ [1)] _[.]_



It follows that _w_ _≤_ _κ_, and _ξ_ _[p][κ]_



1 _[p][κ]_ = 1. To prove (6.9), since _ξ_ 1 _[p][u]_



It follows that _w_ _≤_ _κ_, and _ξ_ 1 = 1. To prove (6.9), since _ξ_ 1 = 1, Lemma 6.3 and

Lemma 6.8 then show that







_vp_ ( _Λ_ ) = _vp_ ( _Λ_ [�] ) = _vp_ ( _σ_ _[p][u]_ _−_ 1) = _vp_



�� - _p_ _[u]_
_σ_
_ξ_ 1




_−_ 1



= _vp_ ( _σ −_ _ξ_ 1) + _u_ = _vp_ ( _Λ_ _[′]_ ) + _u._



We note that the equality _vp_ ( _Λ_ ) = _vp_ ( _Λ_ _[′]_ ) + _u_ also results directly from the ultrametric
inequality. By (6.1), the lower bound (6.9) follows. 

Now we introduce the function Φ _I_ ( _z_ ) for _z_ _∈_ C _p_, represented in the form of a determinant of an _N ×N_ matrix, with ( _i,_ _j_ ) indicating the _i_ -th row and _j_ -column respectively,
satisfying


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 323


_|z|p_ _≤_ _p_ _[λ]_ (6.12)


where _λ_ is as in (2.14). Let _I_ be a subset of _{_ 1 _,_ _. . ._ _,_ _N_ _}_ and _σi,j_ be in Q _p_ with _|σi,j|p_ _≤_ 1.
We define







Φ _I_ ( _z_ ) := _±_ det




Φ [+]



Φ _I_ [(] _[z]_ [)]

Φ _[−]_ [(] _[z]_ [)]



_I_ [(] _[z]_ [)]



(6.13)




[+] _I_ [(] _[z]_ [)] [= (] _[C][i,j]_ [(] _[z]_ [))] [for] _[i]_ _[∈]_ _[I]_ [,] [Φ] _[−]_ _I_



where Φ [+]



_I_ [(] _[z]_ [)] [= (] _[σ][i,j][C][i,j]_ [(] _[z]_ [))] [for] _[i]_ _[∈][/]_ _[I]_ [with]




[+] _[ s][j][β]_ [))] _[k]_ [1] _[,i]_
_Ci,j_ ( _z_ ) = [(] _[z]_ [(] _[r][j]_ Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _θ_ 1

_k_ 1 _,i_ !




[+] _[ s][j][β]_ [))] _[k]_ [1] _[,i]_
_Ci,j_ ( _z_ ) = [(] _[z]_ [(] _[r][j]_



_p_ _[κ]_ _liz_ ( _rj_ + _sj_ _β_ ) (6.14)



and _±_ 1 is chosen for the determinant depending on the positioning of the rows.
(Lemma 6.11 and (6.20) reveal another representation for Φ _I_ ( _z_ ).)

The following lemma (Lemma 6.10) provides a lower bound for _vp_ (Φ _I_ ( _z_ )).


Lemma 6.10. _For_ _any_ _set_ _I_ _⊆{_ 1 _,_ _. . ._ _,_ _N_ _}_ _and_ _for_ _any_ _z_ _∈_ C _p_ _with_ _|z|p_ _≤_ _p_ _[λ]_ _,_ _we_ _have_



_vp_ (Φ _I_ ( _z_ )) _> −_ _[KN]_

3




- 1
_λ_ + _._
_p −_ 1



Proof. We write _ξ_ 1 _,j_ = _rj_ + _sjβ_ . Expanding the determinant Φ _I_ ( _z_ ) in (6.13) gives



��



_σi,σ_ ( _i_ )




- _N_


_i_ =1




( _zξ_ 1 _,σ_ ( _i_ )) _[k]_ [1] _[,i]_



_k,σ_ 1( _,ii_ )! Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ )



_i/∈I_



Φ _I_ ( _z_ ) =






_σ∈_ S _N_



sgn( _σ_ ) _θ_ 1



_p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)]



_p_ _[κ]_ _z_ [�] _[N]_



where _σ_ runs over all permutations _σ_ _∈_ S _N_, sgn( _σ_ ) is the signature of the permutation
_σ_, and _σi,σ_ ( _i_ ) = _σi,j_ _∈_ Q _p_ with _j_ = _σ_ ( _i_ ). We have _|σi,σ_ ( _i_ ) _|p_ _≤_ 1. Thus,



��


_i/∈I_



_σi,σ_ ( _i_ )



⎞


⎠




- _N_


_i_ =1




( _zξ_ 1 _,σk_ 1( _,ii_ )!) _[k]_ [1] _[,i]_ Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ )




( _zξ_ 1 _,σ_ ( _i_ )) _[k]_ [1] _[,i]_



_vp_ (Φ _I_ ( _z_ )) _≥_ min

_σ∈_ S _N_



⎧
⎨

⎩ _[v][p]_


⎧
⎪⎪⎨



⎛


⎝ _θ_ 1



_p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ 1 _,σ_ ( _i_ )



_p_ _[κ]_ _z_ [�] _[N]_



⎫
⎬


⎭





 - _N_


_i_ =1




    
( _zξ_ 1 _,σ_ ( _i_ )) _[k]_ [1] _[,i]_

_k_ 1 _,i_ !




+ _vp_



= min

_σ∈_ S _N_



⎪⎪⎩




_θ_ 1



_p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ 1 _,σ_ ( _i_ )



_p_ _[κ]_ _z_ [�] _[N]_



_vp_




  
  - _N_

+ _vp_


_i_ =1




      
Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ )







⎫
⎪⎪⎬

⎪⎪⎭



_._



+






_i/∈I_



_vp_




~~�~~ ~~��~~ ~~�~~
_≥_ 0




_σi,σ_ ( _i_ )




_[N]_

_i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)] [�]



.



(a). Determination of _vp_




_θ_ 1



_p_ _[κ]_ _z_ [�] _[N]_



_p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)] . First consider



_p_ _[κ]_ _z_ [�] _[N]_



We shall apply a similar argument as in Section 3.1 to _θ_ 1


324 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_




- 1 + _θ_ 1



_liξ_ 1 _,σ_ ( _i_ )







�� [�]



_p_ _[κ]_

_−_ 1



exp



��


_z_




- _N_


_i_ =1



log



with log the _p_ -adic logarithm. We shall show that




 

_z_

�����




  -  
log 1 + _θ_ 1



�� [�]

_p_ _[κ]_

_−_ 1

����
_p_




- _N_


_i_ =1







_liξ_ 1 _,σ_ ( _i_ )



1
_< p_ _[−]_ _p−_ 1 _._



By Lemma 6.4, we have (6.3), that is _vp_ ( _θ_ 1 _[p][κ]_



_p_ 2 _e_ [+] _p−_ 1 1 _[>]_ _p−_ 1 1 [.] [In] [particular,]



1 _[p][κ]_ _−_ 1) _≥_ _p_ 2 _[κ]_ _e_




_−_ �1 
1 + _θ_ 1



��



_vp_ ( _θ_ 1 _[p][κ]_ _−_ 1) _≥_ _pp−−_ 21 [+] _p−_ 1 1 _[>]_ _p−_ 1 1 [for] _[p]_ _[≥]_ [5,] _[e]_ [=] [1.] [Therefore,] [log]



_vp_ ( _θ_ 1 _[p][κ]_



_p_ _[κ]_

_−_ 1



converges and


       -       ���log 1 + _θ_ 1



�����
_p_ [=]



���
_p_ _[≤]_ _[p]_




1
_< p_ _[−]_ _p−_ 1



_p_ _[κ]_

_−_ 1



_p_ _[κ]_
��� _θ_ 1 _−_ 1���




 
_−_ _ϑ_ + _p−_ 1 1




_ϑ_ + _p−_ 1 1



_b′_ 1
��� _b_ _[′]_



where _ϑ_ is as in (2.14). Besides, since _li,_ _rσ_ ( _i_ ) _,_ _sσ_ ( _i_ ) _∈_ Z _⊂_ Z _p_, _|β|p_ =

_ξ_ 1 _,σ_ ( _i_ ) = _rσ_ ( _i_ ) + _sσ_ ( _i_ ) _β_ _∈_ Z _p_ and hence [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)] _[∈]_ [Z] _[p]_ [.] [Therefore,]

1.
Furthermore, for _z_ _∈_ C _p_ such that _|z|p_ _≤_ _p_ _[λ]_,



2 _p_

- _N_
��� _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)]



���
_p_ _[≤]_



2



��� [so] [that]
_p_ _[≤]_ [1,]



_z_
�����




- _N_


_i_ =1



_liξ_ 1 _,σ_ ( _i_ )

�����
_p_



�����
_p_



= _|z|p_



�����




- _N_


_i_ =1



_liξ_ 1 _,σ_ ( _i_ )



_≤_ _p_ _[λ]_ _< p_ _[ϑ]_ _._



Therefore,


   

_z_

�����


Therefore, exp


We have



�� [�]
����
_p_




- _N_

_liξ_ 1 _,σ_ ( _i_ )


_i_ =1








 - 
_−_ _ϑ_ + _p−_ 1 1 = _p_ _[−]_ _p−_ 1 1 _._



log




- 1 + _θ_ 1



_p_ _[κ]_

_−_ 1



_< p_ _[ϑ]_ _p_



��
_z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)]



��
_z_ [�] _[N]_




log




- 1 + _θ_ 1



_p_ _[κ]_

_−_ 1



���
converges and we have



exp
�����



��


_z_




- _N_


_i_ =1



log



�� [��]
����
_p_



_liξ_ 1 _,σ_ ( _i_ )


- 1 + _θ_ 1

��








- 1 + _θ_ 1







_p_ _[κ]_

_−_ 1



= 1 _._


_p_ _[κ]_

_−_ 1



_p_ _[κ]_

_−_ 1


- _N_



�� _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)]



_θ_ 1



_p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)] =



�� [�]



= exp



_z_



_liξ_ 1 _,σ_ ( _i_ )



log




- 1 + _θ_ 1



_i_ =1

��� [Equivalently,]
_p_ [= 1.]



and thus



��� _θ_ 1 _p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)]


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 325




 
_vp_ _θ_ 1



_p_ _[κ]_ _z_ [�] _[N]_ _i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)] [�]




_[N]_

_i_ =1 _[l][i][ξ]_ [1] _[,σ]_ [(] _[i]_ [)] [�]



= 0 _._ (6.15)




     
(b). Bound for _vp_ - _Ni_ =1



( _zξ_ 1 _,σ_ ( _i_ )) _[k]_ [1] _[,i]_

_k_ 1 _,i_ !






.



Since _ξ_ 1 _,j_ = _rj_ + _sjβ_, we know that _vp_ ( _ξ_ 1 _,σ_ ( _i_ )) _≥_ 0. Thus,




 

_k_ 1 _,i_ !


 

_k_ 1 _,i_ !


⎞











= _−vp_


_≥−vp_





 - _N_


_i_ =1


 - _N_


_i_ =1



+ _[KN]_ 3 _[v][p]_ [(] _[z]_ [)] _[,]_



_vp_





 - _N_


_i_ =1



( _zξ_ 1 _,σ_ ( _i_ )) _[k]_ [1] _[,i]_

_k_ 1 _,i_ !



+




- _N_


_i_ =1



_k_ 1 _,i vp_




_zξ_ 1 _,σ_ ( _i_ )



where, using Lemma 6.2,




 

_k_ 1 _,i_ !




- _K_

( _K_ + 1 _−_ _n_ ) _vp_ ( _n_ !)


_n_ =2



_vp_





 - _N_


_i_ =1



= ( _L_ + 1) _vp_



⎛

 ⎝


_k_ 0 _,i_ + _k_ 1 _,i≤K_



_k_ 1 _,i_ !⎠ = ( _L_ + 1)



⎠ = ( _L_ + 1)




- _K_



_KN_
6 [(] _[K]_ [ + 4)(] _[K][ −]_ [1)] _[ <]_ 3( _p −_ 1) _[.]_



_<_ ( _L_ + 1)



_n_
( _K_ + 1 _−_ _n_ ) _[L]_ [ + 1]
_p −_ 1 [=] _p −_ 1



_n_ =2




_[L]_ [ + 1] _[K]_

_p −_ 1 _[·]_ 6



Therefore with _|z|p_ _≤_ _p_ _[λ]_ we have





_._ (6.16)








1
_λ_ +
_p −_ 1



_vp_





 - _N_


_i_ =1



( _zξ_ 1 _,σ_ ( _i_ )) _[k]_ [1] _[,i]_

_k_ 1 _,i_ !




_> −_ _[KN]_

3



�� _N_
_i_ =1 [Δ(] _[l][i]_ [;] _[ T][ ′][, t][σ]_ [(] _[i]_ [)] _[, k]_ [0] _[,i]_ [)]



(c). Bound for _vp_ �� _Ni_ =1 [Δ(] _[l][i]_ [;] _[ T][ ′][, t][σ]_ [(] _[i]_ [)] _[, k]_ [0] _[,i]_ [)] �.

By Lemma 3.3,



(c). Bound for _vp_




     
Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ )



_vp_





 - _N_


_i_ =1



=




- _N_


_i_ =1



_vp_




- Δ( _li_ ; _T_ _[′]_ _, tσ_ ( _i_ ) _, k_ 0 _,i_ ) _≥_ 0 _._ (6.17)



By (6.15), (6.16) and (6.17), we obtain the result stated in Lemma 6.10. 

Next, we wish to obtain a lemma (Lemma 6.12) which concerns the multiplicity of
zeros for Φ _I_ ( _z_ ). Before achieving this, we start by rewriting Φ _I_ ( _z_ ). We shall make use
of the function _ϕi_ ( _z_ 0 _,_ _z_ 1) as stated in (6.19), which is defined for all ( _z_ 0 _,_ _z_ 1) with _|z_ 0 _|p_ _<_
1
_p_ _[−]_ _p−_ 1 and _|z_ 1 _|p_ _< p_ _[ϑ]_ . The following lemma concerns _Ci,j_ ( _z_ ) in (6.14).


Lemma 6.11. _For_ _all_ 1 _≤_ _i,_ _j_ _≤_ _N_ _,_ _we_ _have_




- _νj_
_ϕi_ ( _zξj_ ) (6.18)



_Ci,j_ ( _z_ ) =




- _T_


_νj_ =0



_qνj_ _,tj_




_∂_
_∂z_ 0


326 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



_∂z_ _[∂]_ 0 [)] _[ν][j]_ _[ϕ][i]_ [(] _[z]_ [0] _[,]_ _[z]_ [1][)]



��
( _z_ 0 _,z_ 1)=( _zξj_ ) _[,]_



_where_ _qνj_ _,tj_ _is_ _as_ _in_ _Lemma 4.2,_


_with_




_∂_
_∂z_ 0




- _νj_ _ϕi_ ( _zξj_ ) _represents_ ( _[∂]_



_ϕi_ ( _z_ 0 _, z_ 1) = _[z]_ 1 _[k]_ [1] _[,i]_

_k_ 1 _,i_ !



_k_ 0 _,i_ ! _z_ 0 _[k]_ [0] _[,i]_



_ν_ ( _T_ _[′]_ ) _[k]_ [0] _[,i]_



0 [0] _[,i]_ _e_ _[z]_ [0] _[l][i]_ _θ_ 1



_p_ _[κ]_ _liz_ 1 _and_ _ξj_ = ( _ξ_ 0 _,j, ξ_ 1 _,j_ ) = (0 _, rj_ + _sjβ_ ) _._


(6.19)



Proof. This lemma can be deduced from Lemma 4.2. Indeed, if _νj_ _≥_ _k_ 0 _,i_,




- _νj_
_z_ 0 _[k]_ [0] _[,i]_ _e_ _[z]_ [0] _[l][i]_ =



_k_ [1] 1 _[,j]_ _,i_ ! _ν_ ( _T_ _[′]_ ) _[k]_ [0] _[,i]_ _θ_ 1 _[p][κ][l][i][zξ]_ [1] _[,j]_




- _νj_



0 _[k]_ [0] _[,i][−][x]_ _li_ _[ν][j]_ _[−][k]_ [0] _[,i]_



_i_ _[j]_ [0] _[,i]_ _e_ _[z]_ [0] _[l][i]_



_x_ =0
_x_ = _k_ 0 _,i_




_νj_
_x_




_k_ 0 _,i_ !
( _k_ 0 _,i −_ _x_ )! _[z]_ 0 _[k]_ [0] _[,i][−][x]_




_k_ 0 _,i_ ! _li_ _[ν][j]_ _[−][k]_ [0] _[,i]_ _e_ _[z]_ [0] _[l][i]_




_k_ 0 _,i_ ! _l_ _[ν][j]_ _[−][k]_ [0] _[,i]_




_νj_
_k_ 0 _,i_



+



so that


 - _T_

_qνj_ _,tj_

_νj_ =0




_∂_
_∂z_ 0


_∂_
_∂z_ 0




- _νj_
_ϕi_ ( _zξj_ ) = [(] _[zξ]_ [1] _[,j]_ [)] _[k]_ [1] _[,i]_



1




- _T_


_νj_ =0




_νj_
_k_ 0 _,i_




_li_ _[ν][j]_ _[−][k]_ [0] _[,i]_




_l_ _[ν][j]_ _[−][k]_ [0] _[,i]_



_qνj_ _,tj_




          
Whereas if _νj_ _< k_ 0 _,i_, _kν_ 0 _j,i_



= _Ci,j_ ( _z_ ) _._


= 0, and




_∂_
_∂z_ 0




- _νj_
_z_ 0 _[k]_ [0] _[,i]_ _e_ _[z]_ [0] _[l][i]_ =




- _νj_ - _νj_

_x_

_x_ =0




_k_ 0 _,i_ !
( _k_ 0 _,i −_ _x_ )! _[z]_ 0 _[k]_ [0] _[,i][−][x]_



0 _[k]_ [0] _[,i][−][x]_ _li_ _[ν][j]_ _[−][k]_ [0] _[,i]_



_i_ _[j]_ [0] _[,i]_ _e_ _[z]_ [0] _[l][i]_




- _νj_
_ϕi_ ( _zξj_ ) = 0 = _Ci,j_ ( _z_ ) by Lemma 4.2.   


thus [�] _[T]_ _νj_ =0 _[q][ν][j]_ _[,t][j]_




_∂_
_∂z_ 0



Using Lemma 6.11, we expand the determinant Φ _I_ ( _z_ ) in (6.13) to get








- _N_


_j_ =1



Φ _I_ ( _z_ ) =



_qνj_ _,tj_ Φ _I,ν_ ( _z_ ) _,_ (6.20)



( _ν_ 1 _,...,νN_ ) _∈_ N0 _[N]_

_νj_ _≤T,_ 1 _≤j≤N_



where




Φ [+]







Φ _I,ν_ ( _z_ ) = _±_ det



Φ _I,ν_ [(] _[z]_ [)]

Φ _[−]_ [(] _[z]_ [)]



_I,ν_ [(] _[z]_ [)]



(6.21)



with Φ [+] _I,ν_ [(] _[z]_ [)] [=] �� _∂z∂_ 0 - _νj_ _ϕi_ ( _zξj_ )� for _i_ _∈_ _I_, Φ _[−]_ _I,ν_ [(] _[z]_ [)] [=] - _σi,j_ - _∂z∂_ 0 - _νj_ _ϕi_ ( _zξj_ )� for _i_ _∈/_ _I_

and _±_ 1 is chosen for the determinant depending on the positioning of the rows. Therefore,
in order to obtain a lower bound for the multiplicity of zeros for Φ _I_ ( _z_ ), it suffices to obtain




for _i_ _∈_ _I_, Φ _[−]_



_I,ν_ [(] _[z]_ [)] [=]




_∂_
_∂z_ 0




- _νj_
_ϕi_ ( _zξj_ )



with Φ [+]



_I,ν_ [(] _[z]_ [)] [=]



��
_∂_
_∂z_ 0




- _νj_
_ϕi_ ( _zξj_ )




_σi,j_


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 327


a lower bound for the multiplicity of zeros for Φ _I,ν_ ( _z_ ), denoted by _M_, for all _N_ -tuples
( _ν_ 1 _,_ _. . ._ _,_ _νN_ ), 0 _≤_ _νj_ _≤_ _T_ ( _j_ = 1 _,_ _. . ._ _,_ _N_ ).

We rewrite _ϕi_ ( _z_ 0 _,_ _z_ 1) = _pi_ ( _z_ 0 _,_ _z_ 1) _e_ _[l][i]_ [(] _[z]_ [0][+] _[z]_ [1] _[w]_ [)] where


_w_ = log( _θ_ 1 _[p][κ]_ [)] (6.22)



with log the _p_ -adic logarithm and


1
_pi_ ( _z_ 0 _, z_ 1) =
_k_ 1 _,i_ !



_ν_ ( _T_ _[′]_ ) _[k]_ [0] _[,i]_

_z_ 0
_k_ 0 _,i_ !



_k_ 0 _,i_ _z_ 1



_k_ 1 _,i_



is a monomial of total degree _≤_ _K_, since _k_ 0 _,i_ + _k_ 1 _,i_ _≤_ _K_ . To facilitate the proof of
Lemma 6.12, we modify Φ _I,ν_ ( _z_ ) in (6.21). We apply the change of variable _Z_ 0 = _z_ 0 + _z_ 1 _w_
so that _e_ _[l][i]_ [(] _[z]_ [0][+] _[z]_ [1] _[w]_ [)] = _e_ _[l][i][Z]_ [0] . This change of variable, being a translation with respect to
the variable _z_ 0, is natural as for any continuous function




_∂_
_∂z_ 0





_f_ ( _z_ 0 _, z_ 1)



��
( _z_ 0 _, z_ 1)=(0 _, zξ_ 1 _,j_ ) [=]




_f_ ( _Z_ 0 _−_ _z_ 1 _w, z_ 1)



��
( _Z_ 0 _, z_ 1)=( _zξ_ 1 _,j_ _w, zξ_ 1 _,j_ ) _[.]_




_∂_
_∂Z_ 0



We denote


Ψ [+] _I,ν_ [(] _[z]_ [) =]


where




for _i ∈_ _I,_ Ψ _[−]_ _I,ν_ [(] _[z]_ [) =]




- _νj_
_φi_ ( _zxj_ )



��
_∂_

_∂Z_ 0




- _νj_
_φi_ ( _zxj_ )




_σi,j_




_∂_

_∂Z_ 0




for _i_ _∈/_ _I,_



_φi_ ( _Z_ 0 _, z_ 1) = _qi_ ( _Z_ 0 _, z_ 1) _e_ _[l][i][Z]_ [0] _,_ _xj_ = (( _rj_ + _sjβ_ ) _w, rj_ + _sjβ_ ) _,_








_k_ 0 _,i_
_τ_



_ν_ ( _T_ _[′]_ ) _[k]_ [0] _[,i]_

( _−w_ ) _[τ]_
_k_ 0 _,i_ !



_τ_ + _k_ 1 _,i_ _,_ _pi,τ_ = 1
_k_ 1 _,i_ !



_qi_ ( _Z_ 0 _, z_ 1) =




- _k_ 0 _,i_


_τ_ =0



_pi,τ_ _Z_ 0



_k_ 0 _,i−τ_ _z_ 1



for 1 _≤_ _i,_ _j_ _≤_ _N_ . Note that the degree of _z_ 1 in the polynomial _qi_ ( _Z_ 0 _,_ _z_ 1) is at most _K_ . It
can be verified that the function Φ _I,ν_ ( _z_ ) then becomes







Φ _I,ν_ ( _z_ ) = Ψ _I,ν_ ( _z_ ) = _±_ det




Ψ [+]



Ψ _I,ν_ [(] _[z]_ [)]

Ψ _[−]_ [(] _[z]_ [)]



_I,ν_ [(] _[z]_ [)]



(6.23)



where _±_ 1 is chosen for the determinant depending on the positioning of the rows. Furthermore, we note that _β_ _∈_ Z _p_ from (6.6), _vp_ ( _z_ ) _> −ϑ_ from (6.12) and that _vp_ ( _w_ ) _≥_ _ϑ_ + _p−_ 1 1
from (6.22), (3.2) and Lemma 6.4, where _ϑ_ is as in (2.14). Thus, for the substitution of
the value _z_ ( _rj_ + _sjβ_ ) _w_ to _Z_ 0 in the exponential function _e_ _[l][i][Z]_ [0], we have


1
_vp_ ( _liz_ ( _rj_ + _sjβ_ ) _w_ ) = _vp_ ( _li_ ( _rj_ + _sjβ_ )) + _vp_ ( _z_ ) + _vp_ ( _w_ ) _>_ _p −_ 1 _[.]_


328 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Now we present the following lemma (Lemma 6.12), which concerns the multiplicity of
zeros for Φ _I_ ( _z_ ). As already remarked before, it suffices to obtain a lower bound for the
multiplicity of zeros for Φ _I,ν_ ( _z_ ) for all _N_ -tuples ( _ν_ 1 _,_ _. . ._ _,_ _νN_ ), 0 _≤_ _νj_ _≤_ _T_ ( _j_ = 1 _,_ _. . ._ _,_ _N_ ).


Lemma 6.12. _For_ _any_ _set_ _I_ _⊆{_ 1 _,_ _. . ._ _,_ _N_ _}_ _with_ _cardinality_ _|I|,_ _the_ _function_ Φ _I_ ( _z_ ) _has_ _a_
_zero_ _at_ _the_ _origin_ _with_ _multiplicity_ _of_ _at_ _least_ _M_ _,_ _where_




   _|I|_

_M_ _≥_ max

2




- _|I|_ + 1
_K_ + 1 _[−]_ _[K]_ 2 _[−]_ [1] _−_ _TN,_ 0




_|I|_ + 1
_K_ + 1 _[−]_ _[K]_ 2





_._



Proof. First, we take Taylor’s expansion with respect to the variable _Z_ 0 for the function
_φi_ ( _Z_ 0 _,_ _z_ 1). That is,




    - _∞_

_φi_ ( _Z_ 0 _, z_ 1) = _qi_ ( _Z_ 0 _, z_ 1)


_u_ =0




- _k_ 0 _,i_


_τ_ =0



( _liZ_ 0) _[u]_

=
_u_ !






_u≥_ 0



_u_



_τ_ + _k_ 1 _,i_ _Z_ 0



_pi,τ_



_li_



_u_ ! _[z]_ [1]



_u_ + _k_ 0 _,i−τ_ _._



It gives, for all 1 _≤_ _j_ _≤_ _N_, an expansion of the form




_∂_
_∂Z_ 0




- _νj_
_φi_ ( _Z_ 0 _, z_ 1) =






_u≥_ 0




- _k_ 0 _,i_


_τ_ =0





_νj_ ! _z_ 1




_u_ + _k_ 0 _,i −_ _τ_
_νj_



_u_ + _k_ 0 _,i−τ_ _−νj_ _._



_u_



_pi,τ_



_li_



_u_ !



_τ_ + _k_ 1 _,i_ _Z_ 0



Further, with the change of variable _τ_ 0 = _u_ + _k_ 0 _,i −_ _τ_ and _τ_ 1 = _τ_ + _k_ 1 _,i_, we get




_∂_
_∂Z_ 0




- _νj_
_φi_ ( _Z_ 0 _, z_ 1) =


=



_k_ 0 _,i_ �+ _k_ 1 _,i_


_τ_ 1= _k_ 1 _,i_




- - _K_


_τ_ 0 _≥_ 0 _τ_ 1=0




_νj_ ! _di,τ_ 0 _,τ_ 1 _Z_ 0 _τ_ 0 _−νj_ _z_ 1



_τ_ 0 _−νj_ _z_ 1 _τ_ 1 (6.24)




 

_τ_ 0+ _τ_ 1 _≥k_ 0 _,i_ + _k_ 1 _,i_




_τ_ 0
_νj_



_τ_ 1




_νj_ ! _di,τ_ 0 _,τ_ 1 _Z_ 0




_τ_ 0
_νj_



where _di,τ_ 0 _,τ_ 1 = _pi,τ_ _[l]_ _τ_ _[i]_ 0 _τ_ +0+ _ττ−−kk_ 00 _,i,i_ ! [with] _[d][i,τ]_ [0] _[,τ]_ [1] [= 0] [when] _[τ]_ [1] _[< k]_ [1] _[,i]_ [,] _[τ]_ [1] _[> k]_ [0] _[,i]_ [ +] _[ k]_ [1] _[,i]_ [,] _[τ]_ [0][ +] _[ τ]_ [1] _[<]_

_k_ 0 _,i_ + _k_ 1 _,i_ if _li_ _>_ 0 and when _τ_ 0 + _τ_ 1 = _k_ 0 _,i_ + _k_ 1 _,i_ if _li_ = 0.



where _di,τ_ 0 _,τ_ 1 = _pi,τ_ _[l]_ _τ_ _[i]_ 0 _τ_ +0+ _ττ−−kk_ 00 _,i,i_ ! [with] _[d][i,τ]_ [0] _[,τ]_ [1] [= 0] [when] _[τ]_ [1] _[< k]_ [1] _[,i]_ [,] _[τ]_ [1] _[> k]_ [0] _[,i]_ [ +] _[ k]_ [1] _[,i]_ [,] _[τ]_ [0][ +] _[ τ]_ [1] _[<]_

_k_ 0 _,i_ + _k_ 1 _,i_ if _li_ _>_ 0 and when _τ_ 0 + _τ_ 1 = _k_ 0 _,i_ + _k_ 1 _,i_ if _li_ = 0.

Using the expression (6.24) above, we expand Φ _I,ν_ ( _z_ ) (that is Ψ _I,ν_ ( _z_ )) by modifying
the entries in the submatrix Ψ [+] _I,ν_ [(] _[z]_ [)] [to]



Using the expression (6.24) above, we expand Φ _I,ν_ ( _z_ ) (that is Ψ _I,ν_ ( _z_ )) by modifying
the entries in the submatrix Ψ [+] [(] _[z]_ [)] [to]




_νj_ ! _di,τ_ 0 _,i,τ_ 1 _,i_ ( _z_ ( _rj_ + _sjβ_ ) _w_ ) _[τ]_ [0] _[,i][−][ν][j]_ ( _z_ ( _rj_ + _sjβ_ )) _[τ]_ [1] _[,i]_ _._






_τ_ 0 _,i≥_ 0




- _K_ - _τ_ 0 _,i_

_νj_

_τ_ 1 _,i_ =0



We take _ξ_ 1 _,j_ = _rj_ + _sjβ_ as before. Now Φ _I,ν_ ( _z_ ) (that is Ψ _I,ν_ ( _z_ )) can be written as


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 329



⎛


⎝




- _,i_
_∂_
_∂Z_ 0



⎞

⎠ _[}][i][ ∈]_ _[I]_

_}i_ _∈/_ _I_




- _K_
_τ_ 1 _,i_ =0




 - _ν_ 1 _j,i_ _νj_
_φi_ ( _zxj_ )




- _τ_ 0 _,i_
_νj_




_νj_ ! _di,τ_ 0 _,i,τ_ 1 _,i_ ( _zξ_ 1 _,j_ _w_ ) _[τ]_ [0] _[,i][−][ν][j]_ ( _zξ_ 1 _,j_ ) _[τ]_ [1] _[,i]_



Φ _I,ν_ ( _z_ ) = _±_ det




_τ_ 0 _,i≥_ 0



_σi,j_




- _τ_ 0 _,i_
_νj_

_σi,j_




 _∂_
_∂Z_ 0



⎞

⎠ _[}][i][ ∈]_ _[I]_

_}i_ _∈/_ _I_



⎛


⎝




- _νj_ 0 _,i_ 1 _,i_
_φi_ ( _zxj_ )



1 _τ,j_ 0 _,i_ + _τ_ 1 _,i−νj_ _z_ _[τ]_ [0] _[,i]_ [+] _[τ]_ [1] _[,i][−][ν][j]_




_νj_ ! _di,τ_ 0 _,i,τ_ 1 _,i_ _w_ _[τ]_ [0] _[,i][−][ν][j]_ _ξ_



=


=




 

( _τ_ 0 _,i,τ_ 1 _,i_ ) _,i∈I_
_τ_ 0 _,i≥_ 0 _, τ_ 1 _,i≤K_


 

( _τ_ 0 _,i,τ_ 1 _,i_ ) _,i∈I_
_τ_ 0 _,i≥_ 0 _, τ_ 1 _,i≤K_



_±_ det



��


_i∈I_



_di,τ_ 0 _,i,τ_ 1 _,i_ _z_ _[τ]_ [0] _[,i]_ [+] _[τ]_ [1] _[,i][−][T]_



( _±_ det Ω _I,τ_ ( _z_ )) _,_







where the entries in Ω _I,τ_ ( _z_ ) are the functions




_∂_
_∂Z_ 0




- _νj_ 1 _,j_
_φi_ ( _zxj_ ) _,_ _i_ _∈/_ _I_



1 _[τ]_ _,j_ [0] _[,i]_ [+] _[τ]_ [1] _[,i]_ _[ν][j]_ _z_ _[T][ −][ν][j]_ _,_ _i ∈_ _I,_



_Wi,j_ ( _z_ ) =



⎧ ⎨ _τ_ 0 _,i_

_νj_

⎩ _σi,j_




_νj_ ! _w_ _[τ]_ [0] _[,i][−][ν][j]_ _ξ_ _[τ]_ [0] _[,i]_ [+] _[τ]_ [1] _[,i][−][ν][j]_



with 0 _≤_ _νj_ _≤_ _T_ . The matrix Ω _I,τ_ ( _z_ ) is of rank _<_ _N_, in the case where there exist
_i,_ _i_ _[′]_ _∈_ _I_, such that _i_ = _i_ _[′]_ and ( _τ_ 0 _,i,_ _τ_ 1 _,i_ ) = ( _τ_ 0 _,i_ _[′]_ _,_ _τ_ 1 _,i_ _[′]_ ). It follows that the multiplicity of
zeros of Φ _I,ν_ ( _z_ ) is greater than or equal to the minimum value of the sums







( _τ_ 0 _,i_ + _τ_ 1 _,i −_ _T_ ) _,_



( _τ_ 0 _,i,τ_ 1 _,i_ ) _,i∈I_

_τ_ 1 _,i≤K_


where all couples ( _τ_ 0 _,i,_ _τ_ 1 _,i_ ) are pairwise distinct, while excluding the scenarios that
_di,τ_ 0 _,τ_ 1 = 0 in the _i_ -th row for _i_ _∈_ _I_ .

By referring to the proof of [13, Lemme A.4], we note that the proof still applies to our
situation for obtaining a lower bound for the multiplicity of zeros of Φ _I,ν_ ( _z_ ), after taking
into account scenarios with _di,τ_ 0 _,τ_ 1 = 0 mentioned above.� Therefore,� it suffices to adopt

the bound obtained in [13, Lemme A.4], that is _[|][I]_ 2 _[|]_ _|KI|_ +1+1 _[−]_ _[K]_ 2 _[−]_ [1] _−_ _TN_ . Finally, due

to the way that Φ _I,ν_ ( _z_ ) is defined, the actual minimum possible value of _M_ is zero. 



 
_[I][|]_ _|I|_ +1

2 _K_ +1



the bound obtained in [13, Lemme A.4], that is _[|][I][|]_



_I_ +1

_K_ +1 _[−]_ _[K]_ 2



We have acquired all necessary lemmata to deduce the analytic upper bound for _|γ|p_
(that is, the lower bound for _vp_ ( _γ_ )) in Proposition 6.1 as follows.



Proof of Proposition 6.1. It is clear from Lemma 6.8 that _vp_ ( _γ_ ) = _vp_ ( _γ_ _[′]_ ). We now expand
_γ_ _[′]_ defined in (6.5). Recall from (6.6) that we assume _p_ ∤ _b_ _[′]_ [.] [From] [the] [relation] [in] [(][6.8][)]



_b_ _[′]_
2 1
2 _[b][′]_ [=] _[θ]_



_ξ_ _[θ]_ 11 1 _Λ_ _[′]_ ) and noting that _ξ_ 1 _[p][κ]_



1 = 1 from Lemma 6.9, we obtain



2 [.] [From] [the] [relation] [in] [(][6.8][)]



that _θ_ _[b][′]_



_ξ_ _[−]_ 1 _[Λ]_ = _[θ]_



1
1 _[−][Λ][′]_



_b_ _[′]_ 1 _−b_ _[′]_

1 [(1] _[−][θ]_ 1



_b_ _[′]_



_θ_ _[b][′]_



2 _[b]_ 2 _[′]_ _[p][κ][l][i][s][j]_ = _θ_ 1 _[b][′]_



1 _[b]_ 1 _[′]_ _[p][κ][l][i][s][j]_ (1 _−_ _θ_ 1 _[−][b][′]_



1 _[−][b]_ 1 _Λ_ _[′]_ ) _[p][κ][l][i][s][j]_ (1 _≤_ _i, j_ _≤_ _N_ ) _._ (6.25)



By inequalities (6.3) in Lemma 6.4,


1 1

_vp_ ( _θi_ _[p][κ]_ _−_ 1) _≥_ _ϑ_ + _p −_ 1 _[>]_ _p −_ 1 _[.]_


330 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



Secondly, by Lemma 6.9 and (2.15), _vp_ ( _Λ_ _[′]_ ) _≥_ _V_ _>_ _p−_ 1 1 [so] [that] _[v][p]_ [(] _[θ]_ 1 _[−][b][′]_



Secondly, by Lemma 6.9 and (2.15), _vp_ ( _Λ_ _[′]_ ) _≥_ _V_ _>_ _p−_ 1 1 [so] [that] _[v][p]_ [(] _[θ]_ 1 _[b]_ 1 _Λ_ _[′]_ ) _>_ _p−_ 1 1 [.] [It]

should also be noted that _vp_ ( _p_ _[κ]_ _lisj/b_ _[′]_ 2 [)] _[≥]_ _[κ]_ _[≥]_ [0.] [Raising] [both] [sides] [of] [(][6.25][)] [to] [the]



should also be noted that _vp_ ( _p_ _[κ]_ _lisj/b_ _[′]_ 2 [)] _[≥]_ _[κ]_ _[≥]_ [0.] [Raising] [both] [sides] [of] [(][6.25][)] [to] [the]

power 1 _/b_ _[′]_ [and] [taking] _[β]_ [as] [defined] [in] [(][6.6][)] [gives]



2 [and] [taking] _[β]_ [as] [defined] [in] [(][6.6][)] [gives]



_θ_ _[p][κ][l][i][s][j]_



2 _[p][κ][l][i][s][j]_ = _θ_ 1 _[p][κ][βl][i][s][j]_



1 _[p][κ][βl][i][s][j]_ (1 _−_ _θ_ 1 _[−][b][′]_



1
1 _[−][b]_ _Λ_ _[′]_ ) _[p][κ][l][i][s][j]_ _[/b][′]_



2 _._



By applying Proposition 3.1 in Section 3.1 to (1 _−_ _θ_ _[−][b][′]_




_[′]_ 2 with _x_ = _−θ_ 1 _[−][b]_ 1 _[′]_ _Λ_ _[′]_



1 _[−][b]_ 1 _Λ_ _[′]_ ) _[p][κ][l][i][s][j]_ _[/b]_ 2 _[′]_



and _z_ = _p_ _[κ]_ _lisj/b_ _[′]_ 2 [,] [we] [get]



_θ_ _[p][κ][l][i][s][j]_



2 _[p][κ][l][i][s][j]_ = _θ_ 1 _[p][κ][βl][i][s][j]_



1 _[p]_ _[βl][i][s][j]_ (1 + _σi,jΛ_ _[′]_ ) (1 _≤_ _i, j_ _≤_ _N_ ) _,_ (6.26)



where _σi,j_ = _−θ_ 1 _[−][b][′]_



where _σi,j_ = _−θ_ 1 _[b]_ 1 _p_ _[κ]_ _lisj/b_ _[′]_ 2 _[v]_ [(] _[x,]_ _[z]_ [)] _[∈]_ [Q] _p_ [with] _[|][v]_ [(] _[x,]_ _[z]_ [)] _[|][p]_ _[≤]_ [1.] [In] [addition,] [as] _[l][i][s][j][/b][′]_ 2 _[∈]_ [Z] _[p]_ [,]

we deduce that



1 _[b]_ 1 _p_ _[κ]_ _lisj/b_ _[′]_



_|σi,j|p_ _≤_ _p_ _[−][κ]_ _≤_ 1 _._


Now we substitute (6.26) into the determinant _γ_ _[′]_ displayed in (6.5). By Lemma 4.2,
multilinearity of determinants, taking _q_ = 0 and noting (3.6),


             - _N_

_γ_ _[′]_ = _b_ 2 _i_ =1 _[k]_ [1] _[,i]_ _γ_ _[′′]_


where _γ_ _[′′]_ = det ( _ci,j_ (1 + _σi,jΛ_ _[′]_ ))1 _≤i,j≤N_ with




[+] _[ s][j][β]_ [)] _[k]_ [1] _[,i]_
_ci,j_ = [(] _[r][j]_



1 _[i]_ _[j]_ _[j]_ _._



_k_ 1 _,i_ _[j]_ ! Δ( _li_ ; _T_ _[′]_ _, tj, k_ 0 _,i_ ) _θ_ 1 _[p][κ][l][i]_ [(] _[r][j]_ [+] _[s][j]_ _[β]_ [)]



Trivially,



+ _vp_ ( _γ_ _[′′]_ ) _≥_ _vp_ ( _γ_ _[′′]_ ) _,_ (6.27)



_vp_ ( _γ_ _[′]_ ) = _vp_




_b_




- _N_ _i_ =1 _[k]_ [1] _[,i]_
2




- - ~~�~~ _≥_ 0



so we shall now focus on obtaining a lower bound for _vp_ ( _γ_ _[′′]_ ). By further expanding _γ_ _[′′]_,



_γ_ _[′′]_ =




 
( _Λ_ _[′]_ ) _[N]_ _[−|][I][|]_ _γI_ (6.28)


_I⊆{_ 1 _,...,N_ _}_



where _|I|_ is the cardinality of _I_ and


             _γI_ [+]

_γI_ := _±_ det

_γI_ _[−]_







with _γI_ [+] = ( _ci,j_ ) for _i_ _∈_ _I_, _γI_ _[−]_ = ( _σi,j_ _ci,j_ ) for _i_ _∈/_ _I_ and _±_ 1 is chosen for the determinant
depending on the positioning of the rows. Referring to the function Φ _I_ ( _z_ ) defined in
(6.13), it can be observed that


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 331


Φ _I_ (1) = _γI_ _._







Alternatively, we write _γI_ = [�]



0
_νj_ ⩽ _T,_ 1⩽ _j_ ⩽ _N_




_γ_ [+]



_I,ν_
_γ_ _[−]_



_I,ν_



( _ν_ 1 _,...,νN_ ) _∈_ N _[N]_




- _Nj_ =1 _[q][ν]_ _j_ _[,t]_ _j_ _[γ][I,][ν]_ [,] [where] _[γ][I,][ν]_ [=] _[ ±]_ [det]



with _γI,_ [+] _ν_ [=] �� _∂z∂_ 0 - _νj_ _ϕi_ ( _ξj_ )� for _νj_ _iT,∈_ 1 _Ij_ and _N_ _γI,_ _[−]_ _ν_ [=] - _σi,j_ - _∂z∂_ 0 - _νj_ _ϕi_ ( _ξj_ )� for _i_ _∈/_ _I_ and

_±_ 1 is chosen for the determinant depending on the positioning of the rows. We refer to
Φ _I_ ( _z_ ) in (6.20) and note that Φ _I_ (1) = _γI_ .




- _νj_
_ϕi_ ( _ξj_ )




- _νj_ _T,_ 1 _j_ _N_
for _i_ _∈_ _I_ and _γ_ _[−]_



_I,ν_ [=]




_∂_
_∂z_ 0




- _νj_
_ϕi_ ( _ξj_ )



with _γ_ [+]



_I,ν_ [=]



��
_∂_
_∂z_ 0




_σi,j_



We have shown in Lemma 6.12 that the function Φ _I_ ( _z_ ) has a zero at the origin with
multiplicity of at least _M_ . We apply Lemma 6.7 ( _p_ -adic Schwarz’s lemma) with _r_ = 1,
_R_ = _p_ _[λ]_, _f_ = Φ _I_ ( _z_ ) to get



_|γI_ _|p_ = _|_ Φ _I_ (1) _|p_ _≤_




_p_ _[λ]_ [�] _[−][M]_ max (6.29)

_|z|p_ = _p_ _[λ][ |]_ [Φ] _[I]_ [(] _[z]_ [)] _[|][p][.]_



We refer to the lower bound for _vp_ (Φ _I_ ( _z_ )) obtained in Lemma 6.10, which essentially
gives an upper bound for max _|z|p_ = _pλ |_ Φ _I_ ( _z_ ) _|p_ . With the fact that _p_ _[λ]_ _>_ 1 from (2.14), we
obtain



_I_ +1

_K_ +1 _[−]_ _[K]_ 2




  
_[K]_ 2 _[−]_ [1] _−T N,_ 0









_p_




  
_KN_ 3 _λ_ + _p−_ 1 1



_−λ_ max




_|I|_




 
_I|_ _|I|_ +1

2 _K_ +1



_|γI_ _|p_ _< p_


_≤_ _p_




_|I|_



_I_ +1

_K_ +1 _[−]_ _[K]_ 2




- _λ_ + _[KN]_ 3 _λ_ + _p−_ 1 1




_λ_ + _[KN]_




  2 _[−]_ [1] _−T N_




_−_




 
_I|_ _|I|_ +1

2 _K_ +1



Equivalently,


_vp_ ( _γI_ ) _>_




_|I|_
2




- _|I|_ + 1
_K_ + 1 _[−]_ _[K]_ 2 _[−]_ [1] _−_ _TN_




_λ −_ _[KN]_

3





_._


1
_λ_ +
_p −_ 1





_._



We shall now obtain the upper bound for _|γ|p_, which is the same as the upper bound for
_|γ_ _[′]_ _|p_ by Lemma 6.8 and we already have _|γ_ _[′]_ _|p_ _≤|γ_ _[′′]_ _|p_ due to (6.27). We refer to (6.28)
and note from Lemma 6.9 that _vp_ ( _Λ_ _[′]_ ) _≥_ _V_ . Hence,


_vp_ ( _γ_ _[′′]_ ) _≥_ min _[−|][I][|]_ [)] _[V]_ [+] _[ v][p]_ [(] _[γ][I]_ [)] _[}]_
_I⊆{_ 1 _,...,N_ _}_ _[{]_ [(] _[N]_


where _|I|_ is the cardinality of _I_ . But the upper bound for _|γI|p_ derived before does not
depend on _I_ . So the minimum for ( _N_ _−|I|_ ) _V_ + _vp_ ( _γI_ ) is independent of _I_ . Thus,



_vp_ ( _γ_ _[′]_ ) _≥_ _vp_ ( _γ_ _[′′]_ )




_|I|_
2




- _|I|_ + 1
_K_ + 1 _[−]_ _[K]_ 2 _[−]_ [1] _−_ _TN_




_λ −_ _[KN]_

3




1
_λ_ +
_p −_ 1



��

_._




_>_ min

_|I|_




( _N_ _−|I|_ ) _V_ +



We shall minimize the following expression with respect to _|I|_ :




- _|I|_ + 1
_K_ + 1 _[−]_ _[K]_ 2 _[−]_ [1] _−_ _TN_





_λ._ (6.30)



( _N_ _−|I|_ ) _V_ +




_|I|_
2


332 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



Note that (6.30) is a second degree� polynomial in the� variable _|I|_ . The minimum is
reached on R at the value _|I|_ = _V_ [+] _[K]_ [+2] _−_ 1 ( _K_ + 1). The minimum value is




            -             
reached on R at the value _|I|_ = _Vλ_ [+] _[K]_ 4 [+2] _−_ 2( _K_ 1+1) ( _K_ + 1). The minimum value is

then




_V_



_V_ _[K]_ [+2]

_λ_ [+] 4




[2][(] _[K]_ [ + 1)]
_NV_ _−_ _[V]_




[ + 3)] _[V]_

_−_ _[K]_ [2][(] _[K]_ [ + 3)][2] _[λ]_
4 32( _K_ + 1)




_[K]_ [ + 1)]

_−_ _[K]_ [(] _[K]_ [ + 3)] _[V]_
2 _λ_ 4




_−_ _NTλ._ (6.31)
32( _K_ + 1)



Similar to [12], we wish to simplify (6.31) by obtaining its lower bound in the form

_NV_ 2 _[−][NTλ]_ [ instead.] [It] [suffices] [to] [find] [the] [value] [of] [the] [parameter] _[V]_ [satisfying] [the] [quadratic]

inequality



_V_ [2] ( _K_ + 1)




[ + 3)] _[V]_ + _[K]_ [2][(] _[K]_ [ + 3)][2] _[λ]_

4 32( _K_ + 1)



2 _[.]_ (6.32)



_K_ + 1) + _[K]_ [(] _[K]_ [ + 3)] _[V]_

2 _λ_ 4




[(] _[K]_ [ + 3)] _[λ]_

_≤_ _[NV]_
32( _K_ + 1) 2



It is checked that condition (6.32) is satisfied for _V_ defined in (2.13). As a result,







_vp_ ( _γ_ ) = _vp_ ( _γ_ _[′]_ ) _>_ _[NV]_




_−_ _NTλ −_ _[KN]_
2 3



3




1
_λ_ +
_p −_ 1



where _λ_ is as in (2.14). It is equivalent to (6.2) in Proposition 6.1. 

7. Proof of the Main Proposition


We now present the proof of the Main Proposition.



Proof of the Main Proposition. Suppose on the contrary of (2.17) that we have (6.1). We
shall demonstrate that there is a contradiction to condition (2.16) in the Main Proposi_N_ tion.! _≤_ Combining� _N_ - _N_ for _N_ the _≥_ results6 and thefromfactPropositionthat log - 5.1 _T_, Proposition _[′]_ - _<_ log - 6.1 _T_,�,usingwe obtainthe inequality



Combining� _N_ 2 - _N_ for _N_ the _≥_ results6 and thefromfactPropositionthat log - _K_ 5.1( _LT_,+ _T_ _[′]_ )




_<_ log




_T_
_KL_




, we obtain




  
_V_

2 _[<]_ _T_ + _[K]_ 3





log









_V_



3




_K_ _D_
_λ_ +
3( _p −_ 1) [+] _e_ log _p_




_T_
_KL_




+ [11]




[107] _[T][ ′]_
3 [+] 103




_N_
2



103



+ _[K]_

3




log _B_ [�] + log



(7.1)



_N_ [(] _[G]_ [1] _[h]_ [(] _[α]_ [1][) +] _[ G]_ [2] _[h]_ [(] _[α]_ [2][))]





_._



+ ( _ωT_ + _ω_ 0)




- _L_ + _T ′_
1 + log



_T_ _[′]_



��
+ _T_ _[′]_ + [2] _[p][κ]_



The value of the variable _T_ _[′]_ is now chosen so that RHS of (7.1) is preferably the smallest.
By a similar deduction as in [13], we take for simplicity




309 _ωT_
+ 1 _≥_
107( _K_ + 3) _[.]_



_T_ _[′]_ =




309 _ωT_
309 + 107 _K_


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 333




107(309 _KωT_ +3) _L_ + 1




and




- 107309 _K_ [+ 1] _T_ _[′]_ _≤_ [107] 309 _[K]_



This gives log



This gives log _T_ _[′]_ _<_ log 309 _ωT_ + 1 and 309 [+ 1] _T_ _≤_ 309 [+1] [+] _[ωT]_ [.] [Using]

the definitions of _G_ 1 and _G_ 2 in Lemma 5.8, it follows that




_L_ + _T_ _[′]_



_T_ _[′]_




_<_ log





log




_N_
2




+ _[K]_



��

+ 1




_T_
_KL_




+ [1454]

309








  
_V_

2 _[<]_ _T_ + _[K]_ 3



_V_



3




_K_ _D_
_λ_ +
3( _p −_ 1) [+] _e_ log _p_




- 107( _K_ + 3) _L_
2 + log + 1
309 _ωT_




log _B_ [�] + log



3



+ ( _ωT_ + _ω_ 0)



+ _p_ _[κ]_ ( _L_ + 1) _g_ 0 (( _R_ + _g_ ) _h_ ( _α_ 1) + ( _S_ + _g_ ) _h_ ( _α_ 2))





_._



However, this contradicts condition (2.16) and therefore proves the Main Proposition. 

8. Preparation for the proof of Theorem 2.1


Our goal is to obtain Theorem 2.1 by using appropriate formulae and numerical choices
of parameters involved in the Main Proposition. The proof will be divided into two cases
which will be further described in Section 9. The deduction for each scenario classified
in (2.5) ((i) _p_ = 2, (ii) _p_ = 3, or _p_ = 5 _,_ _e_ _≥_ 2, (iii) _p_ _≥_ 5 _,_ _e_ = 1, (iv) _p_ _≥_ 7 _,_ _e_ _≥_ 2)
and that for the corresponding scenario classified in (2.7) ((i) _κ_ _≥_ 2, (ii) _κ_ = 1, (iii)
_κ_ = 0 _,_ _e_ = 1, (iv) _κ_ = 0 _,_ _e_ _≥_ 2) are the same. This will be evident when deducing (8.22)
in Section 8.2 by referring to (2.1). Therefore, we shall mainly present the proof of (2.5)
in Theorem 2.1.


_8.1._ _Choice_ _of_ _parameters_ _and_ _estimates_


We list the choices and assumptions of parameters that appear in the Main Proposition
and are generated during the deduction. Recall _N_ = [(] _[K]_ [+2)(] _[K]_ 2 [+1)(] _[L]_ [+1)] defined in (2.10)

and _η_ = 1 _−_ 10 _[−]_ [50] defined in (2.14). We put





(8.1)


|Scenario|g ω ω ϖ X Y Y Y Z Z Z Z Z<br>0 0 1 1 2 3 1 2 3 4 5|
|---|---|
|_p_ = 2|0_._24<br>0_._94 12_._45 4_._35 12000 1_._5<br>1<br>4 720 4<br>1<br>1 1_._43 1_._4|
|_p_ = 3, or<br>_p_ = 5_, e ≥_2|<br>0.24<br>0.94 12.45 4.35 12000 1.5<br>1<br>4 720 3<br>1<br>1 1.59 1.5|
|_p ≥_5_, e_ = 1|0_._24<br>0_._94 12_._45 4_._85 10400 1_._3<br>2<br>9 810<br>3<br>2<br>2<br>3<br>1<br>_D_ 1_._58 1_._5|
|_p ≥_7_, e ≥_2|<br><br><br> <br> 0_._2385 0_._931 10_._8<br>3_._35 31360 3_._92<br>1<br>3 540 1<br>1<br>1 2_._82 2_._8|



where _g_ 0, _ω_ and _ω_ 0 are defined in (2.11) and their values are obtained by determining
the upper bound of [Ψ(] _gN_ _[g]_ [)] [in] [(][8.18][).] [The] [quantities] _[Y]_ [1][,] _[Y]_ [2] [and] _[Z]_ [1] [are] [extracted] [from] [the]

choice of log _E_ _[∗]_ in (8.5). The quantity _Y_ 3 is extracted from the choice of _H_ in (8.6) and
we have _Y_ 2 _Y_ 3 = 180. The values of _X_ 1 and all other quantities in (8.1) arise from the
deduction of (8.17) and the modification of condition (2.16) in Section 8.2 respectively.


334 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Let _C_ 0 and _C_ 1 be positive real numbers to be specified later, which satisfy



8000 _≤_ _C_ 0 _≤_ 10000 _,_ (8.2)




10 _,_ if _p ≥_ 7 _, e ≥_ 2 _,_
(8.3)
2 _,_ otherwise _._



_C_ 1 _≥_



We further pose the following conditions.





_,_ ( _i_ = 1 _,_ 2) (8.4)



��

_[ω]_ _,_ (8.5)

3 [log] _[ C]_ [0][ +] _[ ω]_ [ log] _[ D]_



_ai_ = _[D]_ [ log] _[ A][i]_



_≥_ max
log _p_




_Dh_ ( _αi_ )
log _p_ _[,]_ [ 1]



log _E_ _[∗]_ _≥_ max


_H_ _≥_ max


We introduce




_Y_ 1
_D_ _[, Y]_ [2] _[ ·]_





log




_b_ 2
_a_ 1




_ηZ_ 1 log _p_ + 2 + _[ω]_
2 _D_ 3



+ _[b]_ [1]

_a_ 2



_, Y_ 3 log _E_ _[∗]_ log _p_
_D_




_,_ [1000 log] _[ p]_





_._ (8.6)




_K_ + 1
_, L_ + 1
2




_,_ _R_ _[∗]_ = _g_ [1] _[/]_ [3] _J_ ( _K_ + 1) [2] _[/]_ [3]




~~�~~
_a_ 2
_a_ 1



_J_ =




2 _D_ log _E∗_

_g_ 0 ~~_[√]_~~ _a_ 1 _a_ 2



�1 _/_ 3
_,_ Γ = min



_,_




_a_ 1
_a_ 2



_S_ _[∗]_ = _g_ [1] _[/]_ [3] _J_ ( _K_ + 1) [2] _[/]_ [3]



_,_ _T_ _[∗]_ = _[g]_ [1] _[/]_ [3][(] _[L]_ [ + 1)(] _[K]_ [ + 1)][2] _[/]_ [3] _._

_J_ [2]



_,_ _T_ _[∗]_ = _[g]_ [1] _[/]_ [3][(] _[L]_ [ + 1)(] _[K]_ [ + 1)][2] _[/]_ [3]



In our proof the following expressions for the parameters



_K_ = [ _C_ 0 _ga_ 1 _a_ 2 _D_ log _E_ _[∗]_ ] _,_ (8.7)





_,_ (8.8)



�1 _/_ 6 [�]


�1 _/_ 6 [�]



_L_ =


_R_ 1 =


_S_ 1 =




_C_ 1 _DH_
log _p_




_R_ _[∗]_

_J_

_S_ _[∗]_

_J_



_,_ _R_ 2 =


_,_ _S_ 2 =




_g_
_K_ + 1


_g_
_K_ + 1




- _R∗_

_,_ _R_ 3 =

Γ [1] _[/]_ [3]


- _S∗_

_,_ _S_ 3 =

Γ [1] _[/]_ [3]

- _T ∗_

_,_ _T_ 3 =

Γ [1] _[/]_ [3]




3 [1] _[/]_ [3] _R_ _[∗]_ [�] _,_ (8.9)


3 [1] _[/]_ [3] _S_ _[∗]_ [�] _,_ (8.10)


3 [1] _[/]_ [3] _T_ _[∗]_ [�] (8.11)



��
_L_ + 1

_T_ 1 = max

_K_ + 1




- 
_, K_ _,_ _T_ 2 =



are used. From (8.1) to (8.6), the following inequalities can be deduced:



log _E_ _[∗]_ _≥_




_Y_ 1 _/_ 2 _,_ if _p ≥_ 7 _, e ≥_ 2 _,_ (8.12)
_Y_ 1 _,_ otherwise _,_



_K_ + 1 _≥_ _X_ 1 _,_ (8.13)


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 335



_L_ + 1 _≥_


1
3 [1] _[/]_ [3] + Γ [1] _[/]_ [3] _[≤]_




10000 _,_ if _p ≥_ 7 _, e ≥_ 2 _,_
(8.14)
2000 _,_ otherwise _,_

1 _._ 489 _,_ if _p ≥_ 7 _, e ≥_ 2 _,_
(8.15)
1 _._ 522 _,_ otherwise _._



Besides, we recall that _R_ = _R_ 1 + _R_ 2 + _R_ 3, _S_ = _S_ 1 + _S_ 2 + _S_ 3 and _T_ = _T_ 1 + _T_ 2 + _T_ 3. Using
(8.9) to (8.11), we obtain



1
+ 3 [1] _[/]_ [3] +
_J_ Γ [1] _[/]_ [3]



�1 _/_ 6



⎞


⎟
⎠ _,_



_R ≤_ _R_ _[∗]_


_S_ _≤_ _S_ _[∗]_



⎛


⎜
⎝



⎛


⎜
⎝




_g_
_K_ +1



1
+ 3 [1] _[/]_ [3] +
_J_ Γ [1] _[/]_ [3]



(8.16)




_g_
_K_ +1



�1 _/_ 6



⎞


⎟
⎠



and









_, K_




+ _T_ _[∗]_




1
3 [1] _[/]_ [3] +
Γ [1] _[/]_ [3]







_g_ [2] _[/]_ [3]



0 ( _L_ + 1)( _K_ + 1)




3 [1] _[/]_ [3] + 1
Γ [1] _[/]_ [3]




 - ��

_[/]_ [3] _L_ + 1

~~�~~ 1 _/_ 3 _[≤]_ _[T]_ _[≤]_ [max] _K_ + 1



2 [2] _[/]_ [3] _C_ 0 [1] _[/]_ [3] _D_ log _E_ _[∗]_




~~�~~
1 + _g_ ( _X_ 11 _−_ 1)



(8.17)
where _X_ 1 is as in (8.1). These bounds enable us to show that the values of _g_ 0, _ω_ and
_ω_ 0 in (8.1) satisfy (2.11). The main step involved is to obtain an estimate for the upper
bound



_S_



Ψ( _g_ )



_g_ ) [+ 1)]

= [(] _[R]_ [ +] _[ g]_ [)(] _[S]_ [ +] _[ g]_ [)(] _[T]_
_gN_ _gN_



_<_ 2 _g ·_
_gN_



_R_



( _K_ + 1) [2] _[/]_ [3] _[·]_



_g_ [+ 1]



( _K_ + 1) _g_ [2] _[/]_ [3] _[·]_ ( _L_ + 1)( _T_ _K_ + 1 + 1) [2] _[/]_ [3] _[.]_



_g_ [+ 1]



(8.18)
The computations are tedious but elementary. We omit the details here.


_8.2._ _Modification_ _of_ _condition_ _(2.16)_ _with_ _choices_ _of_ _parameters_



Our goal is to establish inequality (8.32), which is given at the end of this section. We
shall show that using our choice and conditions of parameters in Section 8.1, condition
(2.16) in the Main Proposition can be implied by inequality (8.32). We proceed by



proving several lemmata and a proposition. Recall that _λ_ =




_η_ ( _pp−−_ 12) _[,]_ if _p ≥_ 5 _, e_ = 1 _,_
_ηp_ _[κ]_



2 _e_ _[,]_ otherwise
in (2.14). Denote



2
1 _−_
_L_ + 1







Θ = [1]

8





1
1 _−_
_L_ + 1 [+]







_._ (8.19)


336 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Using (2.13), condition (2.16) becomes:





log







Θ( _K_ + 2)( _L_ + 1) _λ ≥_




_T_ + _[K]_



3




_K_ _D_
_λ_ +
3( _p −_ 1) [+] _e_ log _p_




_T_
_KL_




+ [1454]



309








_N_
2



+ _[K]_

3




log _B_ [�] + log



��

+ 1



+ ( _ωT_ + _ω_ 0)




- 107( _K_ + 3) _L_
2 + log + 1
309 _ωT_



+ _p_ _[κ]_ ( _L_ + 1) _g_ 0 (( _R_ + _g_ ) _h_ ( _α_ 1) + ( _S_ + _g_ ) _h_ ( _α_ 2))


With the use of (2.14), this is rearranged to





_._



Θ( _K_ + 1)( _L_ + 1) _η_

_≥_ Ξ (8.20)
2



where



Ξ = _−_ [Θ(] _[L]_ [ + 1)] _[η]_



+
2




_T_ + _[K]_




_η_ _Y_ 4 _K_
2 [+] 3( _p −_ 1)




_N_
2




+ _[K]_



3



3




log _B_ [�] + log




_T_
_KL_




+ [1454]











+ _[Y]_ [4] _[D]_

_e_ log _p_





log



(8.21)



��

+ 1



309



+ ( _ωT_ + _ω_ 0)




- 107( _K_ + 3) _L_
2 + log + 1
309 _ωT_



+ _[Y]_ [4] _[Dp][κ]_

_e_ log _p_ [(] _[L]_ [ + 1)] _[g]_ [0][ ((] _[R]_ [ +] _[ g]_ [)] _[h]_ [(] _[α]_ [1][) + (] _[S]_ [ +] _[ g]_ [)] _[h]_ [(] _[α]_ [2][))]


with _Y_ 4 = 2( _pp−−_ 12) [if] _[p]_ _[≥]_ [5] _[,]_ _[e]_ [= 1] [and] _[Y]_ [4] [=] _pe_ _[κ]_ [otherwise.]
We begin with several steps to obtain the first upper bound for Ξ. The steps involved
are:




                 -                 
(a). we use _e_ _≤_ _D_, log _[N]_ 2 _[<]_ [ 2] [log] _K_ 2+2 + log( _L_ + 1),

(b). we use _h_ ( _αi_ ) _≤_ log _Ai_ = _[a][i]_ [ log] _[ p]_ _,_ ( _i_ = 1 _,_ 2) by



(a). we use _e_ _≤_ _D_, log _[N]_



(b). we use _h_ ( _αi_ ) _≤_ log _Ai_ = _[i]_ _D_ _,_ ( _i_ = 1 _,_ 2) by referring to (8.4),

(c). we observe from (2.1) that



(i). if _p_ = 2, we have _κ_ _≥_ 2 so we take _p_ _[κ]_ _≥_ 4,
(ii). if _p_ = 3, or if _p_ = 5 _,_ _e_ _≥_ 2, we have _κ_ _≥_ 1 so we take _p_ _[κ]_ _≥_ 3,
(iii). if _p_ _≥_ 5, _e_ = 1, we have _κ_ = 0 so we take _p_ _[κ]_ = 1 and use _[p][−]_ [1]




_[p]_ _p_ _[−]_ _−_ [1] 2 _[≤]_ [4] 3



(iii). if _p_ _≥_ 5, _e_ = 1, we have _κ_ = 0 so we take _p_ = 1 and use _p−_ 2 _[≤]_ 3 [,] [and]

(iv). if _p_ _≥_ 7 _,_ _e_ _≥_ 2, we have _κ_ _≥_ 0 so we take _p_ _[κ]_ _≥_ 1.
Alternatively,



(i). if _κ_ _≥_ 2, we have _p_ _≥_ 2 so we take _p_ _[κ]_ _≥_ 4,
(ii). if _κ_ = 1, we have _p_ _≥_ 3 so we take _p_ _[κ]_ _≥_ 3,
(iii). if _κ_ = 0, _e_ = 1, we have _p_ _[κ]_ = 1 and _p_ _≥_ 5 so we use _[p][−]_ [1]




_[p]_ _p_ _[−]_ _−_ [1] 2 _[≤]_ [4] 3



(iii). if _κ_ = 0, _e_ = 1, we have _p_ = 1 and _p_ _≥_ 5 so we use _p−_ 2 _[≤]_ 3 [,] [and]

(iv). if _κ_ = 0 _,_ _e_ _≥_ 2, we have _p_ _≥_ 7 so we take _p_ _[κ]_ _≥_ 1.


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 337


In particular, step (c) above indicates that the deduction for each scenario in (2.5) and
that for the corresponding scenario in (2.7) are the same. This gives




_T_
_KL_




+ _[Z]_ [3][ log] _[ p]_



_p −_ 1









+ log



Ξ _<_ _[ηK]_



_DK_
+
6 3 _Z_ 1 log _p_




log _B_ [�] + [1454]




[1454] [6]

309 [+] _K_ [log]




_K_ + 2
2




- - ~~�~~ terms with _K_ as key term




107( _K_ + 3) _L_
+ 1
309 _ωT_



��



_DT_
+
_Z_ 1 log _p_




_Z_ 1 _η_ log _p_
+ 2 _ω_ + _ω_ log
2 _D_




~~�~~ - ~~�~~ terms with _T_ as key term



+ _Z_ 2 _g_ 0( _L_ + 1) (( _R_ + _g_ ) _a_ 1 + ( _S_ + _g_ ) _a_ 2)

~~�~~  - ~~�~~  terms with _g_ 0





+ 1 + log( _L_ + 1)





_−_ [Θ(] _[L]_ [ + 1)] _[η]_



2
(8.22)



_D_
+
_Z_ 1 log _p_




- 107( _K_ + 3) _L_
2 _ω_ 0 + _ω_ 0 log + 1
309 _ωT_



where _Z_ 1, _Z_ 2 and _Z_ 3 are as in (8.1).

We shall now derive several lemmata towards a larger upper bound for Ξ, a proposition
to obtain the upper bound for ( _K_ +1)(Ξ _L_ +1) [,] [and] [then] [a] [lower] [bound] [for] [Θ] 2 _[η]_ [.] [Then] [we]

require that the lower bound for [Θ] 2 _[η]_ [supersedes] [the] [upper] [bound] [obtained] [for] ( _K_ +1)(Ξ _L_ +1) [.]

This assertion will be justified in Section 9.1. This will show that condition (2.16) is
satisfied with our choice of parameters. We start with obtaining an upper bound for
several terms with _K_ as key term in (8.22). The following lemma is similar to [12,
Lemma 5.1] and [13, Lemme 5.2].


Lemma 8.1. _With_ _the_ _use_ _of_ (8.1) _to_ (8.17) _,_ _we_ _have_





+ log




_T_
_KL_




+ _[Z]_ _p_ [3] _−_ [ log] 1 _[ p]_ _≤_ _H_ _−_ _Z_ 4 _._



log _B_ [�] + [1454] [6]

309 [+] _K_ [log]




_K_ + 2
2



Proof. We present the proof for _p_ _≥_ 7 _,_ _e_ _≥_ 2. The proof for the other scenarios is similar
and shall be omitted. It is noted that _D_ _≥_ _e_ _≥_ 2. Going back to the definition of _B_ [�] in
(2.10), we start with deducing the upper bound for _K_ _[R]_ [and] _K_ _[S]_ [.] [This] [can] [be] [achieved] [by]

adopting the upper bounds for _R_ and _S_ in (8.16) and the choice of _K_ in (8.7). We obtain



_,_


_._







_K_
_a_ 1




- [�]


- [�]



_R_ _[R]_
_K_ [=]


_S_ _[S]_
_K_ [=]




1 + _K_ [1]



1 + _K_ [1] _≤_ [1 +] _K_ [1]

_K_ + 1 _a_ 1



1 + _K_ [1] _≤_ [1 +] _K_ [1]

_K_ + 1 _a_ 2




1 + _K_ [1]







_K_
_a_ 2





      
1 2
~~_√_~~ +
_C_ 0 _D_ log _E∗_ _g_ 0 _C_ 0


      
1 2
~~_√_~~ +
_C_ 0 _D_ log _E∗_ _g_ 0 _C_ 0



�1 _/_ 3 �
1
3 [1] _[/]_ [3] +
Γ [1] _[/]_ [3]

�1 _/_ 3 �
1
3 [1] _[/]_ [3] +
Γ [1] _[/]_ [3]



Together with (8.3), (8.5) and (8.13), we get _[R]_



_K_ _[R]_ _[≤]_ [0] _a_ _[.]_ [16] 1



_a_ _[.]_ [16] 1 and _K_ _[S]_



_K_ _[S]_ _[≤]_ [0] _a_ _[.]_ [16] 2



_a_ 2 [,] [and] [hence]


338 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



+ _[b]_ [1]

_a_ 2





_−_ 2 _._ 52 _._ (8.23)



log _B_ [�] _≤_ log




_b_ 2
_a_ 1




- _K_ 2+2 _≤_ 0 _._ 0019 and use �(8.2), (8.5�� ), (8.13� ),



Next, we make use of (8.13) to obtain _K_ [6] [log]



��
1+ _L_ +12








1+ _K_ 2+1



(8.14), _g_ 0 in (8.1) and the upper bound for _T_ in (8.17) to get _[T]_



(8.14), _g_ 0 in (8.1) and the upper bound for _T_ in (8.17) to get _KL_ _[T]_ _[≤]_ ( _KK_ +1)(+1 _L_ +1) _L_ +1 _≤_

0 _._ 0048. Now making use of (8.6), (8.23) and these two upper bounds, Lemma 8.1 follows. 


_KL_ _[T]_ _[≤]_



_T_



Next, we shall obtain an upper bound for terms with _T_ as key term in (8.22).


Lemma 8.2. _With_ _the_ _use_ _of_ (8.1) _,_ (8.2) _,_ (8.5) _,_ (8.13) _and_ (8.17) _,_ _we_ _have_




107( _K_ + 3) _L_
+ 1
309 _ωT_



��
_<_ _[DTϖ]_ [ log] _[ E][∗]_ _._

_Z_ 1 log _p_



��
_<_ _[DTϖ]_ [ log] _[ E][∗]_



_DT_
_Z_ 1 log _p_




_Z_ 1 _η_ log _p_
+ 2 _ω_ + _ω_ log
2 _D_



Proof. The proof for� _p_ _≥_ 7 _,_ _e_ _≥_ 2 is�presented as follows. We begin with obtaining the
upper bound for log 107( _K_ +3) _L_ + 1 . First, we use (8.1), (8.13), and the lower bound



Proof. The proof for� _p_ 7 _,_ _e_ 2 is�presented as follows. We begin with obtaining the
upper bound for log 107(309 _KωT_ +3) _L_ + 1 . First, we use (8.1), (8.13), and the lower bound

for _T_ in (8.17) to get




- _p_ 7 _,_ _e_ 2
107(309 _KωT_ +3) _L_ + 1



_L_

_<_ _[K]_ [ + 3]
_T_ _K_ + 1



_T_ _≤_ 2 _._ 87 _C_ 0 [1] _[/]_ [3]



( _K_ + 3) _L_




_[K]_ [ + 3] [(] _[K]_ [ + 1)(] _[L]_ [ + 1)]

_K_ + 1 _[·]_ _T_



0 [1] _[/]_ [3] _D_ log _E_ _[∗]_ _._



Then, by using (8.1), (8.2), (8.5) and _D_ _≥_ _e_ _≥_ 2, we deduce that




3 + _[ω]_ [ log log] _[ E][∗]_

log _E_ _[∗]_




3 + _[ω]_ [ log log] _[ E][∗]_



_Z_ 1 _η_ log _p_







+ 2 _ω_ + _ω_ log
2 _D_




107( _K_ + 3) _L_
+ 1
309 _ωT_




log _E_ _[∗]_



_<_




_η_ log _p_ + 2 + _[ω]_
2 _D_ 3




      
_[ω]_ + _ω_ log log _E_ _[∗]_ =

3 [log] _[ C]_ [0][ +] _[ ω]_ [ log] _[ D]_



_< ϖ_ log _E_ _[∗]_ _._ (8.24)


The proof for the other scenarios is similar and shall be omitted. 


We remark that as a consequence� of (8.24),�we obtain an upper bound for two terms
in (8.22), namely 2 _ω_ 0 + _ω_ 0 log 107(309 _KωT_ +3) _L_ + 1 _<_ _[ω]_ [0] _ω_ _[ϖ]_ log _E_ _[∗]_ .

Now we group the term _[DT ϖ]_ _Z_ 1 log [ log] _p_ _[ E][∗]_ obtained as upper bound in Lemma 8.2 with the

terms with _g_ 0 in (8.22). We make use of the upper bounds for _R_, _S_ in (8.16) to obtain




107(309 _KωT_ +3) _L_ + 1




_<_ _[ω]_ [0] _[ϖ]_




[0] _ω_ _[ϖ]_ log _E_ _[∗]_ .



Now we group the term _[DT ϖ]_ [ log] _[ E][∗]_



_K_ + 1 + _J_ ( _K_ + 1) [2] _[/]_ [3]



_Ra_ 1 + _Sa_ 2 _≤_ 2 _g_ [1] _[/]_ [3] _[√]_ _a_ 1 _a_ 2




_g_ [1] _[/]_ [6] _[√]_




- ��
1
3 [1] _[/]_ [3] + _,_ (8.25)
Γ [1] _[/]_ [3]



which is used together with the upper bound for _T_ in (8.17) to yield





_,_



_DTϖ_ log _E_ _[∗]_



log _E_ _[∗]_

+ _Z_ 2 _g_ 0( _L_ + 1) (( _R_ + _g_ ) _a_ 1 + ( _S_ + _g_ ) _a_ 2) _<_ Φ + _[Dϖ]_ [ log] _[ E][∗]_
_Z_ 1 log _p_ _Z_ 1 log _p_




_L_ + 1
_K_ + 1



_Z_ 1 log _p_


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 339


where _g_ 0, _ϖ_, _Z_ 1 and _Z_ 2 are as in (8.1) and



Φ = _[Dϖ]_ [ log] _[ E][∗][K]_




~~�~~
_ga_ 1 _a_ 2( _K_ + 1)



+ _Z_ 2 _gg_ 0( _L_ + 1)( _a_ 1 + _a_ 2) + 2 _Z_ 2 _g_ 0( _L_ + 1)
_Z_ 1 log _p_





_._




1
3 [1] _[/]_ [3] +
Γ [1] _[/]_ [3]



+




_ϖ_
2 _Z_ 1 log _p_ [+ 2] _[Z]_ [2]




_g_ [2] _[/]_ [3]



0 [2] _[/]_ [3] (2 _ga_ 1 _a_ 2 _D_ log _E_ _[∗]_ ) [1] _[/]_ [3] ( _L_ + 1)( _K_ + 1) [2] _[/]_ [3]



Up to now, we have deduced the upper bound








_L_ + 1
_K_ + 1



+ _[DK]_ [(] _[H]_ _[−]_ _[Z]_ [4][)]
6 3 _Z_ 1 log _p_



_Z_ 1 log _p_



Ξ _<_ _[ηK]_




[(] _[H]_ _[−]_ _[Z]_ [4][)] + Φ + _[Dϖ]_ [ log] _[ E][∗]_

3 _Z_ 1 log _p_ _Z_ 1 log _p_



_._
2



(8.26)


(8.27)



_D_
+
_Z_ 1 log _p_




_ω_ 0 _ϖ_
log _E_ _[∗]_ + 1 + log( _L_ + 1)
_ω_





_−_ [Θ(] _[L]_ [ + 1)] _[η]_



We rewrite the upper bound for Ξ in (8.27) as



_D_ ( _K_ + 1) _H_



( _K_ + 1) _H_ + _[Kη]_

3 _Z_ 1 log _p_ 6




_−_ _[Z]_ [4] _[DK]_
6 3 _Z_ 1 log



(8.28)
3 _Z_ 1 log _p_ [+ Φ + Ω] _[,]_



where _Z_ 1, _Z_ 4 and Φ are defined in (8.1) and (8.26) respectively and



_D_

Ω = _−_ [Θ(] _[L]_ [ + 1)] _[η]_ +

2 _Z_ 1 log _p_


+ 1 + log( _L_ + 1) + _ϖ_





_−_ _[H]_




_L_ + 1
_K_ + 1




_[ω]_ [0] _[ϖ]_ log _E_ _[∗]_
3 [+] _ω_



(8.29)




log _E_ _[∗]_





_._



We shall deduce a larger upper bound for Ξ than that stated above. We proceed by
deducing that Ω _<_ 0 in the following lemma.


Lemma 8.3. _Let_ Φ _and_ Ω _be_ _as_ _in_ (8.26) _and_ (8.29) _respectively._ _We_ _have_ Ω _<_ 0 _and_



Ξ _<_ _[D]_ [(] _[K]_ [ + 1)] _[H]_




[(] _[K]_ [ + 1)] _[H]_ + _[Kη]_

3 _Z_ 1 log _p_ 6




_−_ _[Z]_ [4] _[DK]_
6 3 _Z_ 1 log



(8.30)
3 _Z_ 1 log _p_ [+ Φ] _[,]_



_where_ _Z_ 1 _and_ _Z_ 4 _are_ _as_ _in_ (8.1) _._


Proof. First we note that by using (8.7), (8.8) and (8.14) we obtain Ω _<_ Ω1 + Ω2, where



Ω1 = _−_ [Θ(] _[L]_ [ + 1)] _[y]_ [1] _[η]_




_[y]_ [1] _[η]_ + _D_ _[ϖ]_ [(] _[L]_ [ + 1)]

2 _Z_ 1 log _p_ [(1] _[.]_ [1 + log(] _[C]_ [1] _[H]_ [)) +] _C_ 0 _Z_ 1 _g_ log




_D_
log _p_



_C_ 0 _Z_ 1 _g_ log _p_ _[,]_



��



_D_

Ω2 = _−_ [Θ(] _[L]_ [ + 1)(1] _[ −]_ _[y]_ [1][)] _[η]_ +

2 _Z_ 1 log _p_





_−_ _[H]_




_[ω]_ [0] _[ϖ]_ log _E_ _[∗]_ + log
3 [+] _ω_


340 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


with _y_ 1 _∈_ R, 0 _<_ _y_ 1 _≤_ 1. To show that Ω1 _<_ 0, we take _y_ 1 = 0 _._ 95, make use of (8.8),
(8.14) and the fact that Θ _≥_ 0 _._ 24 by referring to (8.19) to verify that Ω1 is a decreasing
function in the variable _C_ 1 _H_ . Then we deduce from (8.3) and (8.6) that Ω1 _<_ 0.

Next, we can show that Ω2 _<_ 0 by using (8.1), (8.5), (8.6) and (8.8). We obtain that




_D_
log _p_



��




_D_
log _p_



��



_D_





_−_ 100 log _E_ _[∗]_ + log



_D_





_−_ 20 (2 + _ω_ log _D_ ) + log



Ω2 _<_



_<_
_Z_ 1 log _p_



_<_ 0 _._
_Z_ 1 log _p_



Thus, we have Ω _<_ 0 and (8.30). 

Finally, we present the following proposition, which gives an upper bound for

Ξ
( _K_ +1)( _L_ +1) [.]


Proposition 8.4. _We_ _have_


Ξ
( _K_ + 1)( _L_ + 1)


1 2 _Z_ 2 _g_ 0
_<_ +
3 _Z_ 1 _C_ 1 _C_ 0 _D_ log _E_ _[∗]_ min _{a_ 1 _, a_ 2 _}_



+ _[ϖ]_ [ log] _[ E][∗]_



_Z_ 5 2 _Z_ 2 _g_ 0

_[η]_ [ log] _[ p]_

6 _C_ 1 _DH_ _[−]_ 3 _Z_ 1 _C_ 1 _H_ [+] ( _C_ 0 _D_ log _E_ _[∗]_ ) [1] _[/]_ [2]




_[ϖ]_ [ log] _[ E]_ _[η]_ [ log] _[ p]_

_Z_ 1 _C_ 1 _H_ [+] 6 _C_ 1 _DH_




- �� _−_ 1 _/_ 3 [�]
_C_ 1 _DH_
log _p_ _[, ][C]_ [0] _[ga]_ [1] _[a]_ [2] 2 _[D]_ [ log] _[ E][∗]_





   3 [1] _[/]_ [3] + min



_,_



+




- 2 _Z_ 1 _ϖ_ log _p_ [+ 2] _[Z]_ [2] _g_ 0 [2] _[/]_ [3]



_C_ 0 [1] _[/]_ [3]



0 2 [1] _[/]_ [3]



_where_ _g_ 0 _,_ _ϖ,_ _Z_ 1 _,_ _Z_ 2 _and_ _Z_ 5 _are_ _as_ _in_ (8.1) _._


Proof of Proposition 8.4. We begin by dividing (8.30) in Lemma 8.3 by ( _K_ + 1)( _L_ + 1)
and then using the choices of _K_ and _L_ in (8.7) and (8.8) respectively to get


Ξ 1 _Z_ 5 Φ
( _K_ + 1)( _L_ + 1) _[<]_ 3 _Z_ 1 _C_ 1 + 6 _[η]_ _C_ [ log] 1 _DH_ _[ p]_ _[−]_ 3 _Z_ 1 _C_ 1 _H_ [+] ( _K_ + 1)( _L_ + 1) _[.]_


The result follows by adopting the definition of Φ in (8.26) and using again the choices
of _K_ and _L_ in (8.7) and (8.8) respectively. 

Finally, we obtain a lower bound for the term [Θ] 2 _[η]_ [,] [which] [is] [actually] [the] [LHS] [of] [(][8.20][)]

divided by ( _K_ + 1)( _L_ + 1). This is simply done by referring to the definition of Θ in
(8.19) and to the choice of _L_ in (8.8). This yields




~~�~~

1 _−_ [2 log] _[ p]_
_C_ 1 _DH_







Θ _η_



_η_

_≥_ _[η]_
2 16



16





log _p_
1 _−_
_C_ 1 _DH_ [+]



_._ (8.31)


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 341


We require that the lower bound for [Θ] 2 _[η]_ [obtained] [in] [(][8.31][)] [supersedes] [the] [upper] [bound]

for ( _K_ +1)(Ξ _L_ +1) [obtained] [in] [Proposition] [8.4][.] [That] [is,] [we] [require] [that]




~~�~~

1 _−_ [2 log] _[ p]_
_C_ 1 _DH_








_−_ 2 _Z_ 2 _g_ 0
( _C_ 0 _D_ log _E_ _[∗]_ ) [1] _[/]_ [2]



_η_
16


_−_





log _p_
1 _−_
_C_ 1 _DH_ [+]



_C_ 0 [1] _[/]_ [3]




- 2 _Z_ 1 _ϖ_ log _p_ [+ 2] _[Z]_ [2] _g_ 0 [2] _[/]_ [3] 2 [1] _[/]_ [3]





   3 [1] _[/]_ [3] + min




_C_ 1 _DH_
log _p_ _[, ][C]_ [0] _[ga]_ [1] _[a]_ [2] 2 _[D]_ [ log] _[ E][∗]_



�� _−_ 1 _/_ 3 [�]



_≥_ 1 + 2 _Z_ 2 _g_ 0 _[ϖ]_ [ log] _[ E][∗]_
3 _Z_ 1 _C_ 1 _C_ 0 _D_ log _E_ _[∗]_ min _{a_ 1 _, a_ 2 _}_ [+] _Z_ 1 _C_ 1 _H_



_Z_ 5

_[η]_ [ log] _[ p]_

6 _C_ 1 _DH_ _[−]_ 3 _Z_ 1 _C_ 1 _H_
(8.32)




[ log] _[ E]_ _[η]_ [ log] _[ p]_

_Z_ 1 _C_ 1 _H_ [+] 6 _C_ 1 _DH_



holds, where _g_ 0, _ϖ_, _Z_ 1, _Z_ 2 and _Z_ 5 are as in (8.1). This would imply that condition
(2.16) holds. As a conclusion, we have shown that under the choices and conditions of
parameters in Section 8.1, (8.32) implies condition (2.16) in the Main Proposition.


9. Proof of Theorem 2.1


In this section we assume that _α_ 1 and _α_ 2 are multiplicatively independent. We shall
prove (2.5) in Theorem 2.1 (the proof is also applicable to (2.7)) by considering separately
the following two cases:


Case 1 ( _rb_ 2 + _sb_ 1 are all distinct):
For any class _c_ modulo _g_ and for _i_ = 1 _,_ 2 _,_ 3,



Card _{rb_ 2 + _sb_ 1 : 0 _≤_ _r_ _≤_ _Ri,_ 0 _≤_ _s ≤_ _Si, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g}_


= Card _{_ ( _r, s_ ) : 0 _≤_ _r_ _≤_ _Ri,_ 0 _≤_ _s ≤_ _Si, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g} ._


Case 2 ( _rb_ 2 + _sb_ 1 are not all distinct):
There exists a class _c_ modulo _g_ and a certain _i_ _∈{_ 1 _,_ 2 _,_ 3 _}_ such that


Card _{rb_ 2 + _sb_ 1 : 0 _≤_ _r_ _≤_ _Ri,_ 0 _≤_ _s ≤_ _Si, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g}_


_<_ Card _{_ ( _r, s_ ) : 0 _≤_ _r_ _≤_ _Ri,_ 0 _≤_ _s ≤_ _Si, m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g} ._


_9.1._ _Deduction_ _for_ _Case_ _1_



(9.1)


(9.2)



We notice that our choice of parameters from (8.7) to (8.11) satisfies the four inequalities


342 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_



_T_ 1 _≥_ _K,_


( _R_ 1 + 1)( _S_ 1 + 1) _≥_ _g ·_ max


( _R_ 2 + 1)( _S_ 2 + 1) _≥_ _g ·_ max




2 _KL_ + 1
_T_ 2 + 1 _[, ][K]_ _T_ 2 [2] + 1 [ + 1]



_T_ 2 + 1




_K_ + 1 _,_ _[L]_ [ + 1]



_T_ 1 + 1





_,_



(9.3)





_,_



( _R_ 3 + 1)( _S_ 3 + 1) _≥_ _g ·_ [3] _[K]_ [2] _[L]_ [ + 1] _._

_T_ 3 + 1



Using (9.1) and the assumption that _α_ 1 and _α_ 2 are multiplicatively independent, we
have




- _g_


_c_ =1


- _g_


_c_ =1



Card _{rb_ 2 + _sb_ 1 : 0 _≤_ _r_ _≤_ _Ri,_ 0 _≤_ _s ≤_ _Si,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g}_ = ( _Ri_ + 1)( _Si_ + 1) _,_




_α_ _[p][κ][r]_



2 : 0 _≤_ _r_ _≤_ _Ri,_ 0 _≤_ _s ≤_ _Si,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g_



Card



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_



for _i_ = 1 _,_ 2 and



2 ) : 0 _≤_ _r_ _≤_ _R_ 3 _,_ 0 _≤_ _s ≤_ _S_ 3 _,_ _m_ 1 _r_ + _m_ 2 _s ≡_ _c_ mod _g_




- _g_


_c_ =1




( _rb_ 2 + _sb_ 1 _, α_ 1 _[p][κ][r]_




= ( _Ri_ + 1)( _Si_ + 1)


      


Card



1 _[p][κ][r]_ _α_ 2 _[p][κ][s]_



= ( _R_ 3 + 1)( _S_ 3 + 1) _._


By using (9.3) and the pigeonhole principle, we conclude that there exist residue classes
_c_ 1, _c_ 2 and _c_ 3 modulo _g_ such that the conditions in (2.12) hold.

Next we adopt the following explicit expressions for parameters, which can be shown
to fulfill conditions (8.2) to (8.6) trivially. We recall that _Y_ 2 and _Z_ 1 are as in (8.1).





(9.4)


























|Col1|p = 2|p = 3, or p = 5, e ≥2|p ≥5, e = 1|p ≥7, e ≥2|
|---|---|---|---|---|
|_C_0|8900|8900|8220|9680|
|_C_1|3_._81|4_._17<br>~~~~|6_._01<br>|12_._79|
|log_ E∗_|_Y_2_ ·_<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>~~~~<br>~~~~ <br> <br>~~~~<br> <br>~~~~|_Y_2_ ·_<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>~~~~<br>~~~~ <br> <br>~~~~<br> <br>~~~~|_Y_2_ ·_<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>~~~~<br>~~~~ <br> <br>~~~~<br> <br>~~~~|_Y_2_ ·_<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>~~~~<br>~~~~ <br> <br>~~~~<br> <br>~~~~|
|_H_|max<br><br>log<br> _b_2<br>_a_1<br>+ _b_1<br>_a_2<br> <br>_,_ 1000 log_ p_<br>_D_<br>_,_ 180<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>log_ p_<br>|max<br><br>log<br> _b_2<br>_a_1<br>+ _b_1<br>_a_2<br> <br>_,_ 1000 log_ p_<br>_D_<br>_,_ 180<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>log_ p_<br>|max<br><br>log<br> _b_2<br>_a_1<br>+ _b_1<br>_a_2<br> <br>_,_ 1000 log_ p_<br>_D_<br>_,_ 180<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>log_ p_<br>|max<br><br>log<br> _b_2<br>_a_1<br>+ _b_1<br>_a_2<br> <br>_,_ 1000 log_ p_<br>_D_<br>_,_ 180<br>_Z_1 log_ p_<br>2_D_<br>+ 4_._85 + log_ D_<br> <br>log_ p_<br>|



It remains to show that the choices fulfill inequality (8.32), and hence condition (2.16).
We shall consider the scenario when _p_ _≥_ 7 _,_ _e_ _≥_ 2 and note that _D ≥_ _e_ _≥_ 2. We substitute
all the parameters in (9.4) and (8.1)�into both the LHS�and RHS of inequality (8.32).

Besides, we notice that log _E_ _[∗]_ = [1] 3 log2 _D p_ [+ 4] _[.]_ [85 + log] _[ D]_ _≥_ 2, so _H_ _≥_ 1080 log _p_ . We

get:




 
[1] log _p_

3 2 _D_



Besides, we notice that log _E_ _[∗]_ = [1]


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 343




~~�~~
2(0 _._ 2385)

_−_

(9680(2)2) [1] _[/]_ [2]




2
1 _−_
2160 _C_ 1



LHS _≥_ _[η]_

16




1
1 _−_ +
2160 _C_ 1




 -  2 log 73 _._ 35 [+ 2] 0 _._ 2385 [2] _[/]_ [3] 2 [1] _[/]_ [3]

_−_

9680 [1] _[/]_ [3]





   3 [1] _[/]_ [3] + min




- �� _−_ 1 _/_ 3 [�]
2160 _C_ 1 _,_ [2(2)] _[C]_ [0] _[g]_
2




_>_ 0 _._ 02634 _,_







RHS _≤_ 1 + 2 _g_ 0 1
3 _C_ 1 _C_ 0 _D_ log _E_ _[∗]_ [+] 540 _C_ 1(log _E_ _[∗]_ )(log _p_ )




_ϖ_ log _E_ _[∗]_ + _[η]_ [ log] _[ p]_




[ log] _[ p]_

_−_ [2] _[.]_ [8]
6 _D_ 3



3




_≤_ 1 + _g_ 0 1
3 _C_ 1 _C_ 0 log _E_ _[∗]_ [+] 540 _C_ 1

_≤_ 1 + _g_ 0 1
3 _C_ 1 _C_ 0 log _E_ _[∗]_ [+] 540 _C_ 1




_ϖ_ 2 _._ 8 _η_
log _p_ _[−]_ 3(log _E_ _[∗]_ )(log _p_ ) [+] 6(2) log _E_ _[∗]_




1
log 7




2 _._ 8
_ϖ −_
3 log _E_ _[∗]_




_η_
+
12 log _E_ _[∗]_











_ϖ_
+
540 _C_ 1 log 7



1 1
= +
3 _C_ 1 540 _C_ 1 log _E_ _[∗]_


_<_ 0 _._ 02632 _<_ LHS _._




0 _._ 2385(540)(12 _._ 79) 2 _._ 8

_−_ _[η]_
9680 3 log 7 [+] 12




~~�~~ - ~~�~~ _<_ 0



Thus, (8.32) is fulfilled, which implies that condition (2.16) is fulfilled.



Note that _p_ _[u]_ is the greatest power of _p_ dividing both _b_ 1 and _b_ 2. Using _u_ _≤_ [log min] _[{][b]_ [1] _[,b]_ [2] _[}]_




_b_ 1
_a_ 2




_,_ 1




- log
and (8.4), we can obtain the upper bound for _u_ as



log _p_ [1] [2],



log _b_ 1 _≤_ _a_ 2 max




log



_D_ [2]
_u ≤_ (log _p_ ) [3] [log] _[ A]_ [1][ log] _[ A]_ [2] _[H.]_ (9.5)



Finally, we refer to the lower bound for _|Λ|p_ in (2.17), use (8.4), (8.7), (8.8), (9.4),
(9.5), the fact that _V_ _<_ [1] [(] _[K]_ [ +2)(] _[L]_ [+1)] _[λ]_ [ from] [(][2.13][) and] [get] [from] [(][2.1][) and] [(][2.14][) that]



2 [(] _[K]_ [ +2)(] _[L]_ [+1)] _[λ]_ [ from] [(][2.13][) and] [get] [from] [(][2.1][) and] [(][2.14][) that]




- 2
_η_ ( _pp−−_ 12) _[,]_ if _p ≥_ 5 _, e_ = 1
_ηp_ _[κ]_ _ηp_



0 _< λ_ =



2 _pe_ _[κ]_ _−_ 1 _[≤]_ _pηp−_ 1 _[,]_ otherwise with _η_ = 1 _−_ 10 _[−]_ [50], we get



_vp_ ( _Λ_ ) _<_ [1]



2 [(] _[K]_ [ + 2)(] _[L]_ [ + 1)] _[λ]_ [ +] _[ u]_




- log _p_
+ 2
2 _D_ [+ 4] _[.]_ [85 + log] _[ D]_







_≤_ [1]

2




9680 _gD_ 3 log _A_ 1 log _A_ 2
3(log _p_ ) [2]




 12 _._ 79 _DH_

_·_ + 1
log _p_



(log _p_ ) [3]




_ηp_ _D_ [2]
_p −_ 1 [+] (log



(log _p_ ) [3] _[H]_ [ log] _[ A]_ [1][ log] _[ A]_ [2]



_<_ 20650




_p_
_p −_ 1




_gD_ [4]




- log _p_
_H_ log _A_ 1 log _A_ 2 _._
2 _D_ [+ 4] _[.]_ [85 + log] _[ D]_



Thus, Theorem 2.1 is proved for Case 1 when _p_ _≥_ 7 _,_ _e_ _≥_ 2. The deduction for the other
scenarios is similar and shall be omitted.


344 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


_9.2._ _Deduction_ _for_ _Case_ _2_


We shall obtain a stronger upper bound for _vp_ ( _Λ_ ) for Case 2 using Liouville’s inequality, referring to the line of arguments in [9]. From (9.2), there exist at least two pairs
( _r_ 1 _,_ _s_ 1) _,_ ( _r_ 2 _,_ _s_ 2) with 0 _≤_ _r_ 1 _,_ _r_ 2 _≤_ _Ri_ and 0 _≤_ _s_ 1 _,_ _s_ 2 _≤_ _Si_ such that


_b_ 2( _r_ 1 _−_ _r_ 2) + _b_ 1( _s_ 1 _−_ _s_ 2) = 0 and _m_ 1( _r_ 1 _−_ _r_ 2) + _m_ 2( _s_ 1 _−_ _s_ 2) _≡_ _c −_ _c ≡_ 0 mod _g._


Observe that _|r_ 1 _−_ _r_ 2 _|_ _≤_ _Ri_ _≤_ _R_ and _|s_ 1 _−_ _s_ 2 _|_ _≤_ _Si_ _≤_ _S_, thus there is a pair of integers
( _r_ 0 _,_ _s_ 0) = (0 _,_ 0) satisfying _|r_ 0 _|_ _≤_ _Ri_ _≤_ _R_ and _|s_ 0 _|_ _≤_ _Si_ _≤_ _S_ with


_r_ 0 _b_ 2 + _s_ 0 _b_ 1 = 0 _,_ _m_ 1 _r_ 0 + _m_ 2 _s_ 0 _≡_ 0 mod _g._


We write _r_ = gcd( _rr_ 00 _,s_ 0) [,] _[s]_ [=] gcd( _sr_ 00 _,s_ 0) [and] [then] _[b]_ [1] [=] _[nr]_ [and] _[b]_ [2] [=] _[−][ns]_ [,] _[n]_ _[∈]_ [Z][.] [Then] [we]
can write




- _n_

_−_ 1





=






_ξ_ _[n]_ =1




- _α_ 1 _[r]_ _[−]_ _[ξα]_ 2 _[−][s]_ _._



1 _[b]_ [1] _[−]_ _[α]_ 2 _[b]_ [2] [=] _[ α]_ 1 _[nr]_ _[−]_ _[α]_ 2 _[−][ns]_ = _α_ 2 _[−][ns]_



��
_α_ 1 _r_
_α_ 2 _[−][s]_



_Λ_ = _α_ _[b]_ [1]



2



As _n_ = gcd( _b_ 1 _,_ _b_ 2) = _n_ _[′]_ _p_ _[u]_ with gcd( _n_ _[′]_ _,_ _p_ ) = 1, Lemma 6.5 shows that [�] _ξ_ _[n]_ =1

_ξ_ =1



_vp_ ( _ξ −_ 1) =



_u_ . Proceeding as in the proof of Lemma 6.9, there exists a unique _n_ -th root of unity _μ_
such that



_vp_


_vp_




_α_ 1 _[r]_

_α_ _[r]_




     1 _[r]_ _[−]_ _[μα]_ 2 _[−][s]_ _≥_ _vp_ ( _Λ_ ) _−_ _u,_ (9.6)




     1 _[r]_ _[−]_ _[μα]_ 2 _[−][s]_ _> vp_




_α_ _[r]_




    1 _[r]_ _[−]_ _[ξα]_ 2 _[−][s]_ ( _ξ_ _[n]_ = 1 _, ξ_ = _μ_ )



since _vp_ ( _Λ_ ) _>_ _p−_ 1 1 [+] _[ u]_ [.] [Then,] [Lemma] [6.6] [shows] [that] _[μ]_ [belongs] [to] [the] [field] [Q] _[p]_ [(] _[α]_ 1 _[r]_



since _vp_ ( _Λ_ ) _>_ _p−_ 1 1 [+] _[ u]_ [.] [Then,] [Lemma] [6.6] [shows] [that] _[μ]_ [belongs] [to] [the] [field] [Q] _[p]_ [(] _[α]_ 1 _[r][α]_ 2 _[s]_ [)] _[⊆]_

K _v_ .
Consider that _ζ_ is a root of unity of order exactly _g_ . We can write _μ_ = _ζ_ _[m]_ _ξ_, for an integer
_m_ and a _p_ _[κ]_ -th root of unity _ξ_ . The reason is that the class in _Uv/Uv_ [1] [of] [the] [component]



_m_ and a _p_ -th root of unity _ξ_ . The reason is that the class in _Uv/Uv_ [of] [the] [component]

of _μ_ of order prime to _p_ is generated by the classes of _α_ 1 and _α_ 2,�and that the� order
of the _p_ -primary component of _μ_ divides _p_ _[κ]_ . Since _ξ_ _∈_ _U_ [1] [and] _[v][p]_ _α_ _[r]_ _[−]_ _[μα][−][s]_ _>_ 0, a



1 2                                 -                                 of the _p_ -primary component of _μ_ divides _p_ _[κ]_ . Since _ξ_ _∈_ _Uv_ [1] [and] _[v][p]_ _α_ 1 _[r]_ _[−]_ _[μα]_ 2 _[−][s]_ _>_ 0, a

reduction modulo _U_ [1] [implies] [the] [congruence] _[m]_ [1] _[r]_ _[≡−][m]_ [2] _[s]_ [+] _[ m]_ [mod] _[g]_ [.] [Then,]



_v_ [and] _[v][p]_




_α_ _[r]_



_v_ [1] [implies] [the] [congruence] _[m]_ [1] _[r]_ _[≡−][m]_ [2] _[s]_ [+] _[ m]_ [mod] _[g]_ [.] [Then,]



_m ·_ gcd( _r, s_ ) _≡_ _m_ 1 _r_ + _m_ 2 _s ≡_ 0 mod _g._


Now, let _g_ _[′]_ be such that _g_ _[′]_ = gcd( _gm,g_ ) [.] [The] [congruence] [above] [shows] [that] [gcd(] _[r,]_ _[s]_ [)] [is]
divisible by _g_ _[′]_ . This gives the upper bounds



_|r| ≤_ _[R]_




_[R]_ and _|s| ≤_ _[S]_

_g_ _[′]_ _g_



_g_ _[′]_ _[.]_



We apply Liouville’s inequality to the polynomial _X_ _−_ _Y_ and obtain


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 345



_g_ _[′]_ _[h]_ [(] _[α]_ [2][)]





_._







log



�� _α_ 1 _r_ _[−]_ _[μα]_ 2 _[−][s]_ �� _p_ _[≥−]_ [[][Q][(] _[α]_ [1] _[, α]_ [2] _[, μ]_ [) :][ Q][]]




[Q _p_ ( _α_ 1 _, α_ 2 _, μ_ ) : Q _p_ ]




log 2 + _[R]_




_[R]_ _[S]_

_g_ _[′]_ _[h]_ [(] _[α]_ [1][) +] _g_ _[′]_



_g_ _[′]_ _[h]_ [(] _[α]_ [2][)]



_≥−_ [[][Q][(] _[α]_ [1] _[, α]_ [2] _[, μ]_ [) :][ Q][]]

_ef_




log 2 + _[R]_




_[R]_ _[S]_

_g_ _[′]_ _[h]_ [(] _[α]_ [1][) +] _g_ _[′]_



Furthermore, _ζ_ _[m]_ is the root of unity of order exactly _g_ _[′]_ . We have the upper bound



2 _, μ_ ) : Q] _≤_ [[][Q][(] _[α]_ [1] _[, α]_ [2][) :][ Q][]] _[ ·]_ [ [][Q][(] _[ζ]_ _[m]_ [) :][ Q][]] _[ ·]_ [ [][Q][(] _[ξ]_ [) :][ Q][]]

_ef_ _ef_




[Q( _α_ 1 _, α_ 2 _, μ_ ) : Q]



_ef_



_≤_ _[Dg][′][p][κ][−]_ [1][(] _[p][ −]_ [1)] _≤_ 2 _Dg_ _[′]_ _._

_e_



By (8.4), we get


log



�� _α_ 1 _r_ _[−]_ _[μα]_ 2 _[−][s]_ �� _p_ _[≥−]_ [2] _[Dg][′]_




log 2 + _[Rh]_ [(] _[α]_ [1][)]




[(] _[α]_ [1][)] + _[Sh]_ [(] _[α]_ [2][)]

_g_ _[′]_ _g_ _[′]_









log _p._



_g_ _[′]_



_≥−_ 2




_gD_ log 2
+ _Ra_ 1 + _Sa_ 2
log _p_



Using (8.5), (8.7) and (8.25),




_gD_ log 2
( _K_ + 1) log _p_ [+]



log



�� _αr_ 1 _[−]_ _[μα]_ 2 _[−][s]_ �� _p_ _[≥−]_ [2(] _[K]_ [+ 1)]




- [��]




2
_g_ 0 _C_ 0



�1 _/_ 3 �
1
3 [1] _[/]_ [3] +
Γ [1] _[/]_ [3]



+ 2




1
~~_√_~~
_D_ log _E∗C_ 0



+



By (8.1), (8.2), (8.4), (8.7), (8.12), (8.13) and (8.14),



log _p._


_<_ 1 _._



�1 _/_ 3 � - [�]
1
3 [1] _[/]_ [3] +
Γ [1] _[/]_ [3]



_gD_ log 2
( _K_ + 1) log _p_ [+ 2]




1
~~_√_~~
_D_ log _E∗C_ 0



+




2
_g_ 0 _C_ 0




     -     
Thus, _vp_ _α_ 1 _[r]_ _[−]_ _[μα]_ 2 _[−][s]_ _<_ 2( _K_ + 1). Together with (9.6) we get the result



_vp_ ( _Λ_ ) _≤_ _vp_




- _α_ 1 _[r]_ _[−]_ _[μα]_ 2 _[−][s]_ + _u <_ 2( _K_ + 1) + _u._ (9.7)



The upper bound for Case 2 in (9.7) is obviously stronger than that obtained in Case
1. As a conclusion, Theorem 2.1 is proved for the scenario when _p_ _≥_ 7 _,_ _e_ _≥_ 2. The proof
for the other scenarios is similar and shall be omitted.


10. Variants of Theorem 2.1


By applying the Main Proposition, we can obtain various theorems by having proper
choice of parameters and the values of intermediate constants within the deduction.


346 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_


Table 1
Some variants of Theorem 2.1.



For _p_ = 2 in (2.5),
and for _κ ≥_ 2 in (2.7)

_x_ 1 _x_ 2 _x_ 3 _C_ 0 _C_ 1 _C_ 2
200 25 4.93 9780 4.48 5500
200 30 4.93 9900 4.28 5320
200 35 4.93 9950 4.13 5160
250 25 4.93 9810 4.36 5360
250 35 4.93 9960 4.07 5090
250 45 4.93 9950 3.92 4890
300 32 4.93 9950 4.05 5060
300 48 4.93 9950 3.87 4830
300 55 4.93 9960 3.78 4720
350 35 4.93 9970 3.94 4930
350 50 4.93 9990 3.78 4730
350 55 4.93 9990 3.75 4700


500 60 4.85 8400 4.68 4930
500 75 4.85 8490 4.52 4810
500 90 4.85 8570 4.37 4690
650 80 4.85 8600 4.31 4640
650 100 4.85 8670 4.21 4570
650 120 4.85 8710 4.1 4470
850 90 4.85 8700 4.12 4490
850 120 4.85 8730 4.04 4420
850 150 4.85 8800 3.94 4340
1000 120 4.85 8800 3.95 4350
1000 150 4.85 8900 3.85 4290
1000 180 4.85 8900 3.81 4250
1500 180 4.85 9050 3.65 4140
1500 225 4.85 9080 3.61 4100
1500 270 4.85 9130 3.55 4060
2000 360 4.85 9210 3.45 3980
5000 900 4.85 9330 3.35 3920



For _p_ = 3, or for _p_ = 5 _, e ≥_ 2 in (2.5),
and for _κ_ = 1 in (2.7)

_x_ 1 _x_ 2 _x_ 3 _C_ 0 _C_ 1 _C_ 2
200 25 4.93 9800 4.65 5720
200 30 4.93 9890 4.51 5600
200 35 4.93 9960 4.38 5480
250 25 4.93 9820 4.56 5620
250 35 4.93 9910 4.36 5420
250 45 4.93 9920 4.23 5260
300 32 4.93 9930 4.33 5390
300 48 4.93 9920 4.19 5210
300 55 4.93 9960 4.1 5120
350 35 4.93 9930 4.25 5290
350 50 4.93 9960 4.12 5150
350 55 4.93 9970 4.09 5110


500 60 4.85 8400 4.89 5150
500 75 4.85 8500 4.76 5070
500 90 4.85 8560 4.64 4970
650 80 4.85 8600 4.59 4940
650 100 4.85 8680 4.5 4890
650 120 4.85 8690 4.43 4820
850 90 4.85 8710 4.43 4830
850 120 4.85 8800 4.33 4770
850 150 4.85 8800 4.28 4720
1000 120 4.85 8850 4.27 4730
1000 150 4.85 8900 4.21 4690
1000 180 4.85 8900 4.17 4650
1500 180 4.85 9050 4.04 4580
1500 225 4.85 9070 4.01 4550
1500 270 4.85 9110 3.96 4520
2000 360 4.85 9230 3.87 4470
5000 900 4.85 9340 3.79 4430



The values 1000 and 180 in the expression of _H_ in (2.6) of Theorem 2.1 can be changed
and the value of _C_ in (2.5) and (2.7) of Theorem 2.1 will be changed accordingly. In fact,
if we change these two values, we shall also change the values of 1000 and _Y_ 3 in (8.6)
accordingly. We can use the same deductions as before to obtain new values for (8.1)
and other intermediate inequalities correspondingly. The quantities _Y_ 1, _Y_ 2, _Z_ 1 which are
extracted from (8.5) and _Z_ 2, _Z_ 3 which are extracted from (8.22) can be kept unchanged.
After obtaining a new requirement in place of (8.32), we adopt explicit expressions for
log _E_ _[∗]_ and _H_, new choices for _C_ 0, _C_ 1 in place of (9.4) and go through the deductions
thereafter to obtain variants of Theorem 2.1. The value 4.85 in (9.4) gives an upper


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 347



Table 1 ( _continued_ )



For _p ≥_ 5 _, e_ = 1 in (2.5),
and for _κ_ = 0 _, e_ = 1 in (2.7)
(Note: _C_ 2 = _[p][−]_ [2] _C_ 2 _[′]_ [)]




_[−]_ _p_ [2] _C_ _[′]_



2 [)]



_x_ 1 _x_ 2 _x_ 3 _C_ 0 _C_ 1 _C_ 2 _[′]_

200 25 4.93 8000 7.06 6300
200 30 4.93 8000 6.96 6210
200 35 4.93 8020 6.86 6130
250 25 4.93 8020 6.96 6220
250 35 4.93 8020 6.8 6080
250 45 4.93 8030 6.67 5970
300 32 4.93 8060 6.75 6060
300 48 4.93 8060 6.6 5930
300 55 4.93 8060 6.53 5860
350 35 4.93 8090 6.64 5980
350 50 4.93 8090 6.52 5880
350 55 4.93 8080 6.5 5850


500 60 4.85 8010 6.43 5740
500 75 4.85 8010 6.38 5690
500 90 4.85 8030 6.32 5650
650 80 4.85 8050 6.28 5630
650 100 4.85 8050 6.25 5600
650 120 4.85 8070 6.19 5560
850 90 4.85 8110 6.17 5570
850 120 4.85 8150 6.11 5540
850 150 4.85 8160 6.07 5510
1000 120 4.85 8160 6.09 5530
1000 150 4.85 8200 6.04 5510
1000 180 4.85 8220 6.01 5500
1500 180 4.85 8270 5.97 5490
1500 225 4.85 8280 5.95 5480
1500 270 4.85 8280 5.94 5470
2000 360 4.85 8320 5.9 5460
5000 900 4.85 8380 5.84 5450



For _p ≥_ 7 _, e ≥_ 2 in (2.5),
and for _κ_ = 0 _, e ≥_ 2 in (2.7)


_x_ 1 _x_ 2 _x_ 3 _C_ 0 _C_ 1 _C_ 2
200 25 4.93 9970 14.07 23400
200 30 4.93 9980 13.76 22910
200 35 4.93 9980 13.65 22580
250 25 4.93 9990 14.02 23370
250 35 4.93 9980 13.53 22530
250 45 4.93 9990 13.22 22030
300 32 4.93 9990 13.63 22720
300 48 4.93 9980 13.16 21920
300 55 4.93 9980 13.02 21680
350 35 4.93 9990 13.5 22500
350 50 4.93 9990 13.09 21810
350 55 4.93 9980 13.02 21680


500 60 4.85 9470 13.82 21830
500 75 4.85 9430 13.69 21530
500 90 4.85 9510 13.4 21250
650 80 4.85 9510 13.47 21360
650 100 4.85 9550 13.23 21070
650 120 4.85 9620 13 20860
850 90 4.85 9620 13.18 21150
850 120 4.85 9610 13 20830
850 150 4.85 9640 12.89 20720
1000 120 4.85 9680 12.87 20780
1000 150 4.85 9680 12.82 20700
1000 180 4.85 9680 12.79 20650
1500 180 4.85 9780 12.6 20550
1500 225 4.85 9790 12.56 20510
1500 270 4.85 9780 12.56 20480
2000 360 4.85 9810 12.49 20430
5000 900 4.85 9850 12.38 20340



bound for 2 + _[ω]_ 3 [log] _[ C]_ [0] [so] [that] [(][8.5][)] [and] [(][8.6][)] [are] [satisfied.] [This] [value] [may] [be] [chosen]

differently when deducing variants of Theorem 2.1.

As an illustration, we give a list of modifications to the values of _C_ 0, _C_ 1 in each setting
and state the corresponding variants obtained in Table 1. Here,




_Z_ 1 log _p_
+ _x_ 3 + log _D_
2 _D_





log _p_







_H_ = max




log _b_ _[′]_ + log log _p,_ _[x]_ [1][ log] _[ p]_ _, x_ 2

_D_



and


348 _K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_




_Z_ 1 log _p_
+ _x_ 3 + log _D_
2 _D_




_gD_ [4]

(log _p_ ) [3]




_H_ log _A_ 1 log _A_ 2



_vp_ ( _Λ_ ) _< C_ 2




_p_
_p −_ 1



where _Z_ 1 is as in (8.1). The deductions are very similar to the previous sections and we
shall omit them here.

For simplicity in comparison, we adopt _x_ 3 = 4 _._ 85 for the settings with 500 _≤_ _x_ 1 _≤_ 5000
and adopt _x_ 3 = 4 _._ 93 for the settings with 200 _≤_ _x_ 1 _≤_ 350.


Data availability


No data was used for the research described in the article.


Acknowledgments


The author is very grateful to Professor Gisbert Wüstholz for his guidance and advice
to explore the field of linear forms in logarithms and related issues, and to this work.
She is indebted to him for his great support and encouragement.
The author would also like to thank Professor Clemens Fuchs for his help in the revision
of the paper, the anonymous reviewer for valuable comments, Professor Robert Tichy
and all mathematicians who offered help and suggestions.
The author acknowledges the support of the Austrian Science Fund (FWF) under the
projects P26114 and F5510-N26.


References


[1] A. Baker, Linear forms in the logarithms of [algebraic](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibA40556F38741BF160334AE448333B3B1s1) numbers I, Mathematika 13 (1966) 204–216.

[2] A. Baker, Linear forms in the logarithms of [algebraic](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibAC3B48ABE030B7C6C98B3B48D9D18774s1) numbers II, Mathematika 14 (1967) 102–107.

[3] A. Baker, Linear forms in the logarithms of [algebraic](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibE1E65264FEB8796E2674892797559E6Ds1) numbers III, Mathematika 14 (1967) 220–228.

[4] A. Baker, Linear forms in the logarithms of [algebraic](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibB52815FDF3A065652B979F4D46C629C5s1) numbers IV, Mathematika 15 (1968) 204–216.

[5] A. Baker, G. Wüstholz, Logarithmic forms and [group](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibF73E4282BA33A8251D1C7391C9BE2A1Ds1) varieties, J. Reine Angew. Math. 442 (1993)

[19–62.](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibF73E4282BA33A8251D1C7391C9BE2A1Ds1)

[6] A. Baker, G. Wüstholz, Logarithmic Forms and [Diophantine](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib1EA65187233375E68598513EECF0C862s1) Geometry, New Mathematical Mono
graphs, vol. 9, Cambridge [University](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib1EA65187233375E68598513EECF0C862s1) Press, Cambridge, 2007.

[7] D. Bertrand, Lemmes de Schwarz et lemmes [d’approximations](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibF76A01B075AC2BAD5159F4AC098D2FD5s1) dans les domaines ultramétriques,

in: Groupe d’Étude d’Analyse Ultramétrique (3e année: 1975/76), no. 2 (Marseille-Luminy, 1976),
Exp. No. J8, Secrétariat [Math.,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibF76A01B075AC2BAD5159F4AC098D2FD5s1) Paris, 1977, 12 pp.

[8] N. Bourbaki, Algebra II, Chapters [4–7,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibD54C55A45C023E117E61E06EE0E8E896s1) Springer, Berlin, Heidelberg, 2003.

[9] Y. Bugeaud, M. Laurent, Minoration effective de la distance _p_ -adique entre puissances de nombres

algébriques, J. Number [Theory](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib496D735576257DFF74380E95156261D5s1) 61 (2) (1996) 311–342.

[10] P.C. Eklof, Lefschetz’s principle and local [functors,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibCA91676F9F3A73155A9F54D4D2162E3Es1) Proc. Am. Math. Soc. 37 (1973) 333–339.

[11] N.I. Feldman, Estimation of a linear form in the [logarithms](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib3502AAAE402618BB93559712C8B7D533s1) of algebraic numbers, Mat. Sb. 76 (1968)

304–319; and similar titles, Mat. Sb. 77 (1968) [423–436;](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib3502AAAE402618BB93559712C8B7D533s1) Usp. Mat. Nauk 23 (1968) 185–186; Dokl.
Akad. Nauk 182 [(1968)](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib3502AAAE402618BB93559712C8B7D533s1) 1278–1279.

[12] N. Gouillon, Explicit lower bounds for linear [forms](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib3D51D16D71D34EF23A264CBA21C1079Es1) in two logarithms, J. Théor. Nr. Bordx. 18 (1)

(2006) [125–146.](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib3D51D16D71D34EF23A264CBA21C1079Es1)

[13] N. Gouillon, Minorations explicites de formes [linéaires](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibD24C146B621DD4826E3BC74CAD9A6C0Cs1) en deux logarithmes, Thesis, Université de

la Méditerranée [Aix-Marseille](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibD24C146B621DD4826E3BC74CAD9A6C0Cs1) II, 2003.

[14] M. Laurent, Linear forms in two logarithms [and](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib182A58C22B1693944CC31970B37C018Bs1) interpolation determinants, Acta Arith. 66 (2)

(1994) [181–199.](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib182A58C22B1693944CC31970B37C018Bs1)


_K.C._ _Chim_ _/_ _Journal_ _of_ _Number_ _Theory_ _266_ _(2025)_ _295–349_ 349


[15] M. Laurent, Linear forms in two logarithms and [interpolation](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib194861976A881CC0F8B848FB5141272Cs1) determinants II, Acta Arith. 133 (4)

(2008) [325–348.](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib194861976A881CC0F8B848FB5141272Cs1)

[16] M. Laurent, M. Mignotte, Y. Nesterenko, [Formes](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib1AD8B059E208FB64E6D421D0706CA96Cs1) linéaires en deux logarithms et déterminants

d’interpolation, J. Number [Theory](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib1AD8B059E208FB64E6D421D0706CA96Cs1) 55 (2) (1995) 285–321.

[17] K. Mahler, Über transzendente _P_ -adische Zahlen, Compos. Math. 2 (1935) 259–275.

[18] E.M. Matveev, On the arithmetic properties of [the](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibA2F080AC4F89D1DD6AA16220476BAF11s1) values of generalized binomial polynomials, Mat.

Zametki 54 (4) (1993) 76–81; English [transl.,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibA2F080AC4F89D1DD6AA16220476BAF11s1) Math. Notes 54 (1993) 1031–1034.

[19] E.M. Matveev, An explicit lower bound for a [homogeneous](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibD7170067AB2B1021D07F0EE439EE1A08s1) rational linear form in logarithms of

algebraic numbers. II, Izv. Ross. Akad. Nauk, [Ser.](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibD7170067AB2B1021D07F0EE439EE1A08s1) Mat. 64 (6) (2000) 125–180, translation in Izv.
Math. 64 (6) [(2000)](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibD7170067AB2B1021D07F0EE439EE1A08s1) 1217–1269.

[20] M. Mignotte, M. Waldschmidt, Linear forms in [two](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib84C8F728FCC61F4CC6852D9B1FA39634s1) logarithms and Schneider’s method, Math. Ann.

231 (3) [(1977/78)](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib84C8F728FCC61F4CC6852D9B1FA39634s1) 241–267.

[21] J. Neukirch, Algebraic Number Theory, [Grundlehren](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibAF2374B1DBFB3B267E7ED347741FF665s1) der Mathematischen Wissenschaften [Funda
mental Principles of Mathematical Sciences], [vol. 322,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibAF2374B1DBFB3B267E7ED347741FF665s1) Springer-Verlag, Berlin, 1999. Translated from
the 1992 German original and with a note by [Norbert](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibAF2374B1DBFB3B267E7ED347741FF665s1) Schappacher, with a foreword by G. Harder.

[22] A.M. Robert, A Course in _p_ -Adic Analysis, [Graduate](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib71D360E75B0A14CC5B2FFA337DF60D84s1) Texts in Mathematics, vol. 198, Springer
Verlag, [New](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib71D360E75B0A14CC5B2FFA337DF60D84s1) York, 2000.

[23] J.B. Rosser, L. Schoenfeld, Approximate formulas for some functions of prime numbers, Ill. J. Math.

6 [(1962)](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib3F47E197699872FB81ABFB451675861Es1) 64–94.

[24] R. Tijdeman, On the equation of [Catalan,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib8C2D002F4C2995A0409690BAF69250B3s1) Acta Arith. 29 (2) (1976) 197–209.

[25] M. Waldschmidt, Minorations de combinaisons [linéaires](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib36D19CAD1486FFB737F2B02972845496s1) de logarithmes de nombres algébriques,

Can. J. Math. 45 [(1)](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib36D19CAD1486FFB737F2B02972845496s1) (1993) 176–224.

[26] G. Wüstholz, A new approach to Baker’s [theorem](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib5CA8DED3BBF5B338CDF8F1E4A74D8906s1) on linear forms in logarithms. III, in: New

Advances in Transcendence Theory, Durham, [1986,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib5CA8DED3BBF5B338CDF8F1E4A74D8906s1) Cambridge Univ. Press, Cambridge, 1988,
pp. [399–410.](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib5CA8DED3BBF5B338CDF8F1E4A74D8906s1)

[27] G. Wüstholz, Multiplicity estimates on group [varieties,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibEEFB645CFCEB81F0DDEC3F8FDCFFD12Es1) Ann. Math. (2) 129 (3) (1989) 471–500.

[28] G. Wüstholz, Obituary of Alan Baker [FRS,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib1F04936BD831F4FD0D5FDB610BC40A2Bs1) Acta Arith. 189 (4) (2019) 309–345.

[29] Kunrui Yu, Linear forms in _p_ -adic [logarithms,](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib0E50B4F82883F79D4EDBD5084B15E3F9s1) Acta Arith. 53 (2) (1989) 107–186.

[30] Kunrui Yu, Linear forms in _p_ -adic [logarithms](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibBF1B9B05ABE4F87FC1EBB7B9A5D63E91s1) II, Compos. Math. 74 (1) (1990) 15–113.

[31] Kunrui Yu, Linear forms in _p_ -adic [logarithms](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib689989498C8E97086B9BE620C8231870s1) III, Compos. Math. 91 (3) (1994) 241–276.

[32] Kunrui Yu, _p_ -adic logarithmic forms and group [varieties](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib6A424FB6A86E173153711321D4B95AAAs1) I, J. Reine Angew. Math. 502 (1998) 29–92.

[33] Kunrui Yu, _p_ -adic logarithmic forms and group varieties II, Acta Arith. 89 (4) (1999) 337–378.

[34] Kunrui Yu, _p_ -adic logarithmic forms and group [varieties](http://refhub.elsevier.com/S0022-314X(24)00179-3/bibC44B1147DAB5041F0707692789B0366Bs1) III, Forum Math. 19 (2) (2007) 187–280.

[35] Kunrui Yu, _p_ -adic logarithmic forms and a [problem](http://refhub.elsevier.com/S0022-314X(24)00179-3/bib2C466326FD2BD81385AA3DD92E2DB9CEs1) of Erdős, Acta Math. 211 (2) (2013) 315–382.


