## Arithmetic holonomy bounds and effective Diophantine approximation [∗]

Frank Calegari [†], Vesselin Dimitrov [‡], and Yunqing Tang [§]


**Abstract.** In this paper, we explore several threads arising from our recent joint work on arithmetic holonomy
bounds, which were originally devised to prove new irrationality results based on the method of Apéry limits. We
propose a new method to address effective Diophantine approximation on the projective line and the multiplicative
group. This method, and all our other results in the paper, emerged from quantifying our holonomy bounds in a
way that directly yields effective measures of irrationality and linear independence. Applying these to a dihedral
algebraic construction, we derive good effective irrationality measures for high order roots of an algebraic number,
in an approach that might be considered a multivalent continuation of the classical hypergeometric method of
Thue, Siegel, and Baker. A well-known Dirichlet approximation argument of Bombieri allows one to derive from
this the classical effective Diophantine theorems, hitherto only approachable by Baker’s linear forms in logarithms
or by Bombieri’s equivariant Thue–Siegel method. These include the algorithmic resolution of the two-variable
_S_ -unit equation, the Thue–Mahler equation, and the hyperelliptic and superelliptic equations, as well as the
Baker–Feldman effective power sharpening of Liouville’s theorem. We also give some other applications, including
irrationality measures for the classical _L_ (2 _, χ−_ 3) and the 2-adic _ζ_ (5), and a new proof of the transcendence of _π_ .
Due to space limitations, a full development of these ideas will be deferred to future work.


**1** **Effective** **Diophantine** **approximation** **on** **G** _m_ **.** Denote by _h_ : **G** _m_ ( **Q** ) _→_ [0 _, ∞_ ) the canonical
logarithmic absolute Weil height on the multiplicative group of the field of algebraic numbers, and by _H_ := exp( _h_ )
its exponentiated (“multiplicative”) version. We refer to Bombieri and Gubler’s book [23, § 1.5.7] for the definitions
and basic properties of these notions, and in particular [23, § 1.4.3] for the normalization _| · |v_ we will be using of
the absolute value in the place _v_ _∈_ _MK_ of a number field _K_ . These are the normalizations (see also subsection 1.1)
such that, with log [+] ( _t_ ) := max (0 _,_ log _|t|_ ) and _α ∈_ **Q** is arbitrary, we have _h_ ( _α_ ) = [�] _v∈MK_ [log][+] _[ |][α][|][v]_ [independently]

of a choice of number field _K_ containing _α_ .

A landmark theorem in Diophantine analysis takes on the following minimalistic but structurally robust form.


Theorem 1.1. _Consider_ _the_ _following_ _data:_


  - _a_ _number_ _field_ _K;_


  - _a_ _place_ _v_ _of_ _K;_


  - _a_ _finitely_ _generated_ _subgroup_ Γ _< K_ _[×]_ _of_ _the_ _multiplicative_ _group_ **G** _m_ ( _K_ ) = _K_ _[×]_ _;_


  - _a_ _positive_ _number_ _ε >_ 0 _._


_From_ _these_ _data,_ _one_ _can_ _extract_ _an_ _effectively_ _computable_ _function_ _C_ ( _K, v,_ Γ _, ε_ ) _∈_ **R** _,_ _for_ _which_ _the_ _following_
_Diophantine boundedness property takes place:_ _For every A ∈_ _K_ _[×]_ _, all solutions γ_ _∈_ Γ _of the Diophantine inequality_


(1.1) _|_ 1 _−_ _Aγ|v_ _≤_ _H_ ( _γ_ ) _[−][ε]_


_satisfy_ _the_ _effective_ _height_ _bound_


(1.2) _h_ ( _γ_ ) _≤_ _C_ ( _K, v,_ Γ _, ε_ ) (1 + _h_ ( _A_ )) _._


∗2020 Mathematics Subject Classification. 11J68, 11J72
†The University of Chicago, 5734 S University Ave, Chicago, IL 60637, USA. Supported in part by NSF Grants DMS-2001097 and
DMS-2450123. [(fcale@math.uchicago.edu)](mailto:fcale@math.uchicago.edu)

‡Department of Mathematics, California Institute of Technology, Pasadena, CA 91125, USA. [(dimitrov@caltech.edu)](mailto:dimitrov@caltech.edu)
§Department of Mathematics, University of California, Berkeley, Evans Hall, Berkeley, CA 94720, USA. Supported in part by NSF
Grant DMS-2231958 and a Sloan Research Fellowship. [(yunqing.tang@berkeley.edu).](mailto:yunqing.tang@berkeley.edu)


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


One goal of this paper is to outline a new proof of Theorem 1.1. We begin, however, with an abridged history.
Theorem 1.1 was first proved by Alan Baker [7] in the Archimedean case (enhancing his original method for
lower bounds on linear forms in logarithms in many variables through ideas of Stark and Feldman), and Kunrui
Yu [65] in the nonarchimedean case. The effectivity clause is the important one—it is the feature allowing for an
algorithmic output of all solutions to many Diophantine equations and inequalities (in the spirit of Hilbert’s Tenth
Problem). In contrast, the mere existence of some _C_ ( _K, v,_ Γ _, ε_ ) _∈_ **R** follows easily from Roth’s (or indeed from
Siegel’s) ineffective Diophantine exponent of an arbitrary algebraic number, as Gelfond observed based on Siegel’s
argument with collecting coset representatives under a high degree isogeny [ _r_ ] : **G** _m_ _→_ **G** _m_ . (See, for example,

[62, Theorem 1.9] for how the _A_ = 1 case follows ineffectively from Roth’s theorem. The general argument
for _A ∈_ _K_ _[×]_ is similar and implicit in this reduction scheme, see also section 4 below.)

By a standard and easy argument (see [23, § 5.4.3]), the special case _A_ = 1 of Theorem 1.1 (formulated as
Theorem 5.4.1 in [23]) provides an effective height bound on the general _S_ -unit equation _x_ + _y_ = 1 in two variables,
to be solved in the group of _S_ -units _x, y_ _∈OK,S_ _[×]_ [in] [a] [number] [field] _[K]_ [,] [with] _[S]_ _[⊂]_ _[M][K]_ [signifying] [an] [arbitrary] [finite]

set of places that contains all Archimedean places, namely:




- 1
_K, v, OK,S_ _[×]_ _[,]_

2 _|S|_



��
_._



(1.3) _h_ ( _x_ ) + _h_ ( _y_ ) _≤_ log 16 + 2 max

_v∈S_




_C_



In turn, by the classical arguments of Siegel and Mahler (see [23, § 5.3] or [42, § 9.6]), an effective height bound (1.3)
leads in theory to an algorithmic resolution of the general Thue–Mahler _F_ ( _x, y_ ) _∈OK,S_ _[×]_ [and] [superelliptic]

_y_ _[m]_ = _f_ ( _x_ ) equations in _S_ -integers _x, y_ _∈OK,S_, and more broadly to compute the set of integral points on
various other (although far from all) affine algebraic curves. Here, _F_ ( _x, y_ ) _∈_ _K_ [ _x, y_ ] is an arbitrary homogeneous
form and _f_ ( _x_ ) _∈_ _K_ [ _x_ ] is an arbitrary polynomial. Furthermore, the linear dependence in Equation (1.2) on the
parameter _h_ ( _A_ ), which in the Archimedean case is formulated and proved as Baker’s Theorem 1.10 in [30, §§ 1,
4, 11, E], also allows one (via the Thue equation, see [30, §§ 4.3, 4.4]) to derive a form of the Baker–Feldman
theorem [43] on the effective improvement _µ_ eff ( _α_ ) _≤_ deg _α−ϵ_ ( **Q** ( _α_ )) of Liouville’s Diophantine exponent _d_ = deg _α_
for an arbitrary algebraic number of a degree _d ≥_ 3.



The best (known) dependence


(1.4) _C_ ( _K, v,_ Γ _, ε_ ) _≪_ [ _K_ : **Q** ] _,v,ε,t_



_t_




(1 + _h_ ( _ξi_ ))



_i_ =1


on the heights of a set of generators _ξ_ 1 _, . . ., ξt_ of Γ (apart from an absolute numerical coefficient involved, which
however is frequently quite important in practical applications) comes from Baker’s theory of linear forms in
logarithms in many variables, cf. [9] or [61, 62] in the Archimedean case, and [66, 67, 68] in the nonarchimedean
case. Note that the ultimate Baker–Wüstholz dependency in the form (1.4) eliminates the special role of the
coset _A_ Γ, and _A_ = 1 is no longer any loss of generality in this formulation. The form (1.4) has no reason to have
any finality; the most optimistic folklore conjecture closely related to _abc_ speculates that the product in (1.4)
should get replaced by a sum. For simplicity of the exposition, we shall hence stick to the minimalistic essential
form of Theorem 1.1, including the distinguished coset parameter _A_ in the shape of Baker’s _Sharpening_ _II_ [7], and
we abstain from pursuing here the refinement to the form (1.4). A number of different and easier proofs [16, 29],

[30, § 4.1], [62, Corollary 10.18] of Theorem 1.1 were obtained using Bombieri’s geometry of numbers argument.
The most rudimentary form of Bombieri’s idea [30, Lemma 4.2] goes back to an observation of Stark [58, page 262]
which we will use ourselves in section 4. This argument only requires relatively simpler-to-prove bounds [51, 52, 31]
for two logarithms, and in particular it does not require the optimal (logarithmic) dependence on the variables
of the linear form (or the exponents, as one frequently says). What they _do_ require, however, is that they come
with Waldschmidt’s optimal range of uniformity in the arguments (inputs) of the logarithms. (This feature was
first introduced in [61, _parameter_ _M_ _on_ _page_ _179_ ], see also [62, _Theorem_ _9.1_ _(ii)_ _with_ _the_ _modified_ _parameter_ _B_ ].)

Once the reduction to softer bounds on linear forms in two logarithms (given Waldschmidt’s uniformity
feature) had been made, it opened up a second and more algebraic path to Theorem 1.1 independent from the
analytic theory of linear forms in logarithms. This was carried out by Bombieri in the 1990s, grounded in a
Galois equivariant form of the Thue–Siegel principle found by Bombieri, van der Poorten, and Vaaler [18, 24]. A
general and completely explicit bound (1.2), which for large enough _h_ ( _A_ ) is also of the Baker–Wüstholz form (1.4)
(although with an inferior dependence on the implicit parameters [ _K_ : **Q** ] _, v, ε_, and _t_ = rank (Γ)), can be found in


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


Bombieri [17] in the Archimedean case, and Bombieri–Cohen [21] and [22] in the nonarchimedean case. Bombieri’s
original work [17] was founded upon Viola’s geometric form [60] of Dyson’s nonvanishing lemma, whereupon the
introduction of an extrapolation parameter thereafter in [21, 22] denoted “ _M_ ” led in [21] (worked out in detail
only in the nonarchimedean case) to a logarithmically improved implicit coefficient in the final estimate of the
form (1.4). Finally in [22] the appeal to Viola’s theorem was bypassed and replaced by an elementary Wronskian
argument, and the final implicit coefficient in the form (1.4) (once again for _h_ ( _A_ ) _≫_ [ _K_ : **Q** ] _,v,ε,t_ 1, and worked out
there in the nonarchimedean case) was improved some further.

Ultimately, both the Baker–Waldschmidt and the Thue–Siegel (Bombieri) paths to Theorem 1.1 (the only
known proofs) remain fairly complicated, and there is no easy path known to such a theorem, even in the
special case _A_ = 1. This is despite the central role of Theorem 1.1 in modern Diophantine analysis, and after
several decades of intensive research (see [30, 8, 10, 54] for a panorama of this subject, and to [19, 20, 39] for
an introduction to the paradigm’s history and some speculation about its future in the light of the famous and
elusive _abc_ conjecture). In this paper, we give a new—and perhaps simpler—proof of Theorem 1.1 by applying
our quantitative arithmetic holonomy bounds that we develop below. Explicit bounds will be given in a future
paper as we continue to explore the potential of the method we outline here. Two longstanding unsolved problems
in the area are to give an effective height bound on the multivariable _S_ -unit equation, and to effectivize Thue’s
theorem for general algebraic numbers besides those of the binomial form [�] _r_ _a/b_ .


**1.1** **Notation.** As we already said in the introduction, all our conventions and notations for heights
and absolute values are the ones found in Bombieri and Gubler’s book [23]. We spell out, in particular, that




[ _Kv_ : **R** ]



_| · |v_ is normalized so that _|p|v_ = _p_ _[−]_




[ _Kv_ : **Q** _p_ ]




[ _K_ : **Q** ] if _v_ _|_ _p_, and _|x|v_ = _|x|_



_| · |v_ is normalized so that _|p|v_ = _p_ [ _K_ : **Q** ] if _v_ _|_ _p_, and _|x|v_ = _|x|∞_ [ _K_ : **Q** ] for _v_ _|_ _∞_ and _| · |∞_ the Euclidean

norm on _Kv_ _⊂_ **C** . We let **D** _v_ ( _R_ ) and **D** _v_ ( _R_ ) denote the open and closed unit discs of radius _R_ in **C** _v_,
and **T** _v_ ( _R_ ) = _∂_ **D** _v_ ( _R_ ) := _{|x|v_ = _R}_ ; we sometimes omit the subscript when _v_ = _∞_, and we also abridge
**D** _v_ := **D** _v_ (1), **D** _v_ := **D** _v_ (1), **T** _v_ := **T** _v_ (1). More generally, we follow the notation of [34]. We will use _c_ 0, _c_ 1 _, . . ._
to denote a sequence of effective constants readily computable in a constructive function of a datum indicated
within (possibly empty) brackets. Similarly, the Vinogradov symbols _≪_, _≍_, and _≫_ used without subscripts will
imply absolute effective constants, and in general implicit constants that are effectively and straightforwardly
computable in terms of the data listed in the subscript. The semantical meaning of every occurrence of those
symbols is that effective implicit conditions can be written down for which the given statement holds.



**2** **Arithmetic** **holonomy** **bounds:** **a** **quantitative** **theory.**


**2.1** **Holonomy** **bounds** **and** **irrationality.** Let us recall the framework in [34, § 1.2, § 2] for proving the
irrationality of certain periods _η_ . We start (typically) with _A_ ( _x_ ) _∈_ **Z** _x_ and _B_ ( _x_ ) _∈_ **Q** _x_ such that _B_ ( _x_ ) _−_ _ηA_ ( _x_ )
has larger convergence radius than both _A_ ( _x_ ) and _B_ ( _x_ ) as power series in� - **R** _x_ . By analogy with [59, 15], we call� - _η_
an Apéry limit. We pick a holomorphic mapping _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) such that� - _φ_ _[∗]_ ( _B_ ( _x_ ) _−_ _ηA_ ( _x_ )) is meromorphic
that the denominators of their coefficients have the same shape (or better) as those ofon **D** _⊂_ **D** . We then bound the largest number of **Q** ( _x_ )-linearly independent power series _B_ ( _x_ ) _f_, and additionally that1 _, . . ., fm_ _∈_ **Q** - _x_ - such
_φ_ _[∗]_ _fi_ is meromorphic on **D** for all _i_ . If we assume for contradiction that _η_ _∈_ **Q**, then we can take some of these
_fi_ ’s to be _B_ ( _x_ ) _−_ _ηA_ ( _x_ ) and its derivatives, but there may exist (unconditionally) additional such functions. Our
holonomy bound (see Theorem 2.1 below) provides an upper bound of _m_ in terms of _φ_ and denominator types
when _|φ_ _[′]_ (0) _|_ is sufficiently large comparing to the denominators. We deduce that _η_ _∈/_ **Q** precisely when we find
more functions _fi_ (including _B_ ( _x_ ) _−_ _ηA_ ( _x_ ) and its derivatives) than the upper bound provided by the following
theorem proved in [34, Theorem 2.5.1].



Theorem 2.1. _Consider_ _two_ _positive_ _integers_ _m, r_ _∈_ **N** _>_ 0 _and_ _an_ _m_ _×_ _r_ _rectangular_ _array_ _of_ _nonnegative_ _real_
_numbers_ **b** := - _bi,j_ �1 _≤i≤m,_ 1 _≤j≤r_ _[,]_ _[all]_ _[of]_ _[whose]_ _[columns]_ _[have]_ _[the]_ _[form]_ [0] [=] _[b]_ [1] _[,j]_ [=] _[· · ·]_ [=] _[b][u][j]_ _[,j]_ _[<]_ _[b][u][j]_ [+1] _[,j]_ [=] _[· · ·]_ [=]

_bm,j_ =: _bj,_ _∀j_ = 1 _, . . ., r,_ _for_ _some_ _uj_ _∈{_ 0 _,_ 1 _, . . ., m}_ _depending_ _on_ _the_ _column._ _Let_ _σi_ := _bi,_ 1 + _. . ._ + _bi,r,_ _i_ =




- _bi,j_







_u_ [2] _j_ _[b][j]_ _[∈]_ [[0] _[, σ][m]_ []] _[.]_



1
1 _, . . ., m_ _be_ _the_ _i-th_ _row_ _sum,_ _and_ _define_ _τ_ ( **b** ) :=
_m_ [2]



_m_




_i_ =1



(2 _i −_ 1) _σi_ = _σm −_ [1]



_r_




_j_ =1



_m_ [2]



_Consider_ _a_ _holomorphic_ _mapping_ _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _as_ _above_ _with_ _derivative_ _(conformal_ _size)_ _satisfying_ _the_
_condition_ log _|φ_ _[′]_ (0) _|_ _>_ _τ_ ( **b** ) _._ _Suppose_ _there_ _exists_ _an_ _m-tuple_ _f_ 1 _, . . ., fm_ _∈_ **Q** - _x_ - _of_ **Q** ( _x_ ) _-linearly_ _independent_


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


_formal_ _functions_ _with_ _denominator_ _types_ _of_ _the_ _form_



(2.1) _fi_ ( _x_ ) =



_∞_



_n_ =0



_ai,n_



_x_ _[n]_

_ai,n_ _∈_ **Z** _,_

[1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] _[,]_



_x_ _[n]_



_suchfi_ _arethatholonomic.fi_ ( _φ_ ( _z_ )) _∈Then_ **C** - _z_ - _is_ _the_ _germ_ _of_ _a_ _meromorphic_ _function_ _on_ _|z| <_ 1 _for_ _all_ _i_ = 1 _, . . ., m;_ _assume_ _that_ _all_



��



(2.2) _m ≤_



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)] _._

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** )



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]



Let _⃗b_ := ( _b_ 1 _, . . ., br_ ) and _V_ ( _φ,⃗b_ ) denote the **Q** ( _x_ )-span of power series _f_ where _φ_ _[∗]_ _f_ is meromorphic on **D** and



(2.3) _f_ ( _x_ ) =



_∞_



_n_ =0



_an_



_x_ _[n]_

_an_ _∈_ **Z** _._

[1 _, . . ., b_ 1 _· n_ ] _· · ·_ [1 _, . . ., br · n_ ] _[,]_



When log _|φ_ _[′]_ (0) _| >_ [�] _j_ _[r]_ =1 _[b][j]_ [,] [Theorem] [2.1] [provides] [an] [upper] [bound] [of] [dim] **[Q]** [(] _[x]_ [)] _[ V]_ [(] _[φ,⃗b]_ [)][.]

_Remark_ 2.2. In [34, §§ 6–8], we allow more general denominators of _fi_, and we have various improvements
and alternative bounds. For the rest of this section, we will discuss upper bounds on the irrationality measure of
_η_ and use the bound (2.2) as a showcase. We hope it will be clear to the reader how the proof idea of Theorem 2.6
can be used to refine all our qualitative holonomy bounds in [34, §§ 6–8] to include an irrationality measure. By
the same token, simpler proofs of the bounds needed for the application to Theorem 1.1 can be more directly
obtained with the Perelli–Zannier dynamic box principle technique that we explain in [34, Appendix B].


**2.2** **Irrationality** **measures.** We recall the definition of irrationality measure.


Definition 2.3. _Let v_ _be a place of_ **Q** _._ _The irrationality exponent/measure of η_ _∈_ **Q** _v_ ∖ **Q** _, denoted by µ_ ( _η_ ) _, is_



���� _v_



_the_ _supremum_ _of_ _the_ _set_ _of_ _numbers_ _κ_ _such_ _that_ 0 _<_



_p_
_η −_
���� _q_



_<_ _q_ [1] _[κ]_ _[is]_ _[satisfied]_ _[by]_ _[infinitely]_ _[many]_ [(] _[p, q]_ [)] _[ ∈]_ **[Z]** _[×]_ **[Z]** _[>]_ [0] _[.]_



In other words, for _κ_ _>_ _µ_ ( _η_ ), the above inequality only has finitely many solutions ( _p, q_ ) as above; thus there



���� _v_



exists a constant _C_ = _C_ ( _η, κ_ ) _∈_ **R** _>_ 0 such that for all ( _p, q_ ) _∈_ **Z** _×_ **Z** _>_ 0, we have



_p_
_η −_
���� _q_




_>_ _q_ _[C][κ]_ [.] [When] _[η]_ [is]



algebraic of degree _d_ _≥_ 2, Liouville’s theorem [54, ch. 1 § 1.6] gives _κ_ = _d_ with an effective constant _C_, and in
this case there is a distinction to be made between Definition 2.3 (which, by Roth’s theorem, reads _µ_ ( _η_ ) = 2
whenever 2 _≤_ [ **Q** ( _η_ ) : **Q** ] _<_ _∞_ ), and exponents _κ_ for which an explicit _C_ ( _η, κ_ ) can be provided. The infimum of
the latter _κ_, though this not a mathematical definition, is commonly denoted _µ_ eff ( _η_ ), and it is the notion featured
in all our theorems in this paper (see Theorem 2.7). We denote by _µ_ eff _,K,v_ ( _η_ ) the straightforward generalization
over a number field _K_ and place _v_ _∈_ _MK_ for _v_ -adic _K_ -rational approximations to an _η_ _∈_ _Kv_ ∖ _K_ .

Theorem 2.1 extends to a quantitative refinement that includes an explicit upper bound on the irrationality
measure _µ_ ( _η_ ) for an Apéry limit _η_ _∈_ **R** ∖ **Q** as considered in subsection 2.1; for concreteness we formulate our
next proposition for the case of the Archimedean place of **Q** . Let _V_ ( _φ,⃗b, η_ ) denote the **R** ( _x_ )-span of power series
_g_ _∈_ **R** _x_ of form _g_ ( _x_ ) = _B_ ( _x_ ) _−_ _ηA_ ( _x_ ) such that _φ_ _[∗]_ _g_ is meromorphic on **D** and _A_ ( _x_ ) _, B_ ( _x_ ) satisfy (2.3).

   -    -    - _r_




- _r_
_j_ =1 _[b][j]_ _._ _Let_



Proposition 2.4. _Fix_ _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0) _and_ _a_ _denominator_ _type⃗b_ _with_ _|φ_ _[′]_ (0) _| > e_



_m_ = dim **R** ( _x_ ) _V_ ( _φ,⃗b, η_ ) _≥_ dim **Q** ( _x_ ) _V_ ( _φ,⃗b_ ) = _γ · m,_ _γ_ _∈_ **Q** _∩_ (0 _,_ 1] _._


_Take_ _ρ_ _∈_ (0 _,_ 1] _so_ _that_ _there_ _exists_ _a_ _basis_ _{gi_ = _Bi −_ _ηAi}_ _of_ _V_ ( _φ,⃗b, η_ ) _where_ _φ_ _[∗]_ _Ai_ _and_ _φ_ _[∗]_ _Bi_ _both_ _individually_
_converge_ _on_ _|z|_ _<_ _ρ._ _Consider_ **b** _as_ _in_ _Theorem_ 2.1 _such_ _that_ _Ai, Bi_ _satisfy_ (2.1) _._ _Assume_ _that_ _all_ _gi_ _are_
_holonomic._ _Then_



��



(2.4) _m ≤_



�� **T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ) _−_ (1 _−_ _γ_ ) (2 _µ_ ( _η_ ) _[−]_ [1] _−_ (1 _−_ _γ_ ) _µ_ ( _η_ ) _[−]_ [2] ) log [1]



_,_



_ρ_



_conditionally_ _on_ _the_ _positive_ _denominator._



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


If we set _µ_ ( _η_ ) _→∞_ in (2.4), we recover (2.2). In particular, every qualitative irrationality proof by the holonomy
bounds method of Theorem 2.1 automatically refines via (2.4) to an explicit measure of irrationality. It must be
said, however, that in this form of the result, the extra coefficient 2 of _µ_ ( _η_ ) _[−]_ [1] in (2.4) means that, when the _usual_
Apéry limit works, Proposition 2.4 does _not_ recover the most basic standard bound on the irrationality measure.
It remains an open problem to give an _ε_ -improvement over the usual irrationality measure in every single case.


_Remark_ 2.5. Consider the general denominator type as in [34, Thm 6.0.2 and 7.0.1], i.e., _Ai, Bi_ are of the
form



_ai,n_



_ai,_ 0 +



_∞_




_x_ _[n]_

_ai,n_ _∈_ **Z** _,_
_n_ _[e][i]_ [1 _, . . ., bi,_ 1 _· n_ ] _· · ·_ [1 _, . . ., bi,r · n_ ] _[,]_



_n_ =1



where **e** = ( _e_ 1 _, . . ., em_ ) _∈_ **N** _[m]_ . Define _τ_ _[♯]_ ( **e** ) as in [34, §6]. Then we have the following bound on _µ_ ( _η_ ):



��



(2.5) _m ≤_



�� **T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][(] _[z]_ [)] _[µ]_ [Haar][(] _[w]_ [)]

log _|φ_ _[′]_ (0) _| −_ _τ_ ( **b** ) _−_ _τ_ _[♯]_ ( **e** ) _−_ (1 _−_ _γ_ ) (2 _µ_ ( _η_ ) _[−]_ [1] _−_ (1 _−_ _γ_ ) _µ_ ( _η_ ) _[−]_ [2] ) log [1]



_._



_ρ_



Proposition 2.4 is a special case, with _K_ = **Q** and _S_ = _{v}_ a singleton, of Theorem 2.6 below. For our
more general setup, we consider a number field _K_ together with a finite subset _S_ _⊂_ _MK_ of its places, whereby
_K_ -rational approximations (sometimes restricted to be from a subfield of _K_ ) are to be made simultaneously in all
places from _S_ . We organize the targets of the approximation into a “soft” collection _η_ = ( _ηu_ ) _u∈S_ of local elements
_ηu_ _∈_ _Ku_, which in theory do not have to be related, but in practice always have some sort of structural connection,
although not always by a rule as simple as to take the _u_ -embedding of an underlying element _η_ _∈_ _K_ . One central
example of this, which in a Kummer equivariant form occurs within the proofs of Propositions 3.3 and 3.4, is
similar to the equivariant setup [18, page 75] of Bombieri, van der Poorten, and Vaaler: the approximants _β_ are
to be drawn from a subfield _F_ _⊂_ _K_, with _K/F_ being Galois and the set _S_ _⊂_ _MK_ being Gal( _K/F_ )-stable, and
the assignment _u_ ⇝ _ηu_ transforms according to a given projective representation _π_ : Gal( _K/F_ ) _→_ PGL2( _F_ ).

Following the framework of André [2, § VIII] but now combined with axiomatics of Apéry limits, we consider
a collection ( _φv_ ) _v∈MK_ of analytic functions on an unspecified open neighborhood of **D** _v_, with _φv_ ( _z_ ) = _z_ for all
but finitely many _v_ ; and a collection ( _ρu_ ) _u∈S_ of radii _ρu_ _∈_ (0 _,_ 1]. These data are to be used for imposing and
controlling convergence properties of the formal functions in the Apéry limits method. Though one may consider
more general linear independence settings, the focus here on single Apéry limits, but used in a power system
_{_ 1 _, H, . . ., H_ _[k]_ _}_, compels us to consider only the powers _η_ _[j]_ := ( _ηu_ _[j]_ [)] _[u][∈][S]_ [of] [the] [original] [Apéry] [limit,] [along] [with] [the]

implied _K_ -rational approximations _β_ _[j]_ . We define _V_ ( _{φv}, {ρu},⃗b, η, ν_ ) to be the formal [1] _K_ ( _η, x_ )-linear span of
all formal power series _g_ _∈_ _K_ ( _η_ ) _x_ of the form _g_ ( _x_ ) = [�] _j_ _[ν]_ =0 _[η][j][A][j]_ [(] _[x]_ [)] [such] [that:]

                  -                  


1. For all _u ∈_ _S_, _φ_ _[∗]_ _u_ _[g]_ _[∈M]_ [(] **[D]** _[u]_ [)] [is] [meromorphic] [on] **[D]** _[u]_ [,] [and] [every] [individual] _[φ][∗]_ _u_ _[A][j]_ [is] [convergent] [on] _[|][z][|][u]_ _[< ρ][u]_ [.]



2. For all _v_ _∈_ _MK_ ∖ _S_, every individual _φ_ _[∗]_ _v_ _[A][j]_ [is] [meromorphic] [on] **[D]** _[v]_ [.]


3. There exists a finite subset _S_ _[′]_ _⊂_ _MK_ for which _A_ 0 _, . . ., Aν_ _∈_ [�] _[∞]_ _n_ =0



_x_ _[n]_ _OK,S′_

[1 _,...,b_ 1 _·n_ ] _···_ [1 _,...,br·n_ ] [.]



Theorem 2.6. _Given_ ( _φv_ ) _v∈MK_ _, η_ = ( _ηu_ ) _u∈S,_ ( _ρu_ ) _u∈S_ _∈_ (0 _,_ 1] _[S]_ _as_ _above,_ _consider_ _r, µ_ _∈_ **N** _and,_ _for_
_ν_ = 0 _,_ 1 _, . . ., µ,_ _a_ _vector⃗bν_ _∈_ [0 _, ∞_ ) _[r]_ _,_ _and_ _a_ _list_ _of_ holonomic _(over_ _K_ ( _x_ ) _)_ _elements_


_gν,_ 1 _, . . ., gν,mν_ _∈V_ ( _{φv}, {ρu},⃗bν, η, ν_ ) ∖ _V_ ( _{φv}, {ρu},⃗bν, η, ν −_ 1)


_satisfying conditions (1)–(3) above._ _Assume the totality {gν,i}_ 0 _≤ν≤µ,_ 1 _≤i≤mν_ _of these m_ = _m_ 0 + _. . ._ + _mµ_ _holonomic_
_functions_ _to_ _be_ _K_ ( _η, x_ ) _-linearly_ _independent,_ _and_ _order_ _them_ _in_ _some_ _arbitrary_ _way._ _Consider_ _for_ _the_ _chosen_
_ordering_ _a_ _denominators_ _capping_ _m × r-matrix_ **b** _obeying_ _the_ _constraint_ _spelled_ _out_ _in_ _Theorem_ 2.1 _,_ _and_ _having_
_its_ _k-th_ _row_ _vector_ _dominate_ _entrywise_ _the⃗b-vector⃗bν_ _of_ _the_ _k-th_ _function_ _gν,i._


1This we take to mean to consider in every realization _u_ _∈_ _S_ the _Ku_ ( _x_ )-linear span of the power series [�] _j_ _[ν]_ =0 _[η]_ _u_ _[j]_ _[A]_ _j_ [(] _[x]_ [)] _[∈]_ _[K]_ _u_ [�] _[x]_ [�][.]

A _K_ ( _η, x_ )-linear dependence is defined to be a _K_ ( _η, x_ )-linear form which evaluates to a _Ku_ ( _x_ )-linear dependence simultaneously in
all places _u ∈_ _S_ .


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


_Consider_ _a_ _vector_ _of_ _exponents_ _**κ**_ = ( _κu_ ) _u∈S_ _∈_ **R** _[S]_ _>_ 0 _[subjected]_ _[to]_ _[the]_ _[inequalities:]_



��



**T** [2] _v_ [log] _[ |][φ][v]_ [(] _[z]_ [)] _[ −]_ _[φ][v]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][ +] [�]




_v∈MK_ _,v|∞_



_v_

- [�] _[µ]_



_v∈S_ _[κ][v][ −]_ [�] _ν_ _[µ]_



��

_MK_ _,v|∞_ **T** [2] _v_ [log] _[ |][φ][v]_ [(] _[z]_ [)] _[ −]_ _[φ][v]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][ +] [�] _v∈MK_ _,v_ ∤ _∞_ [sup] _z∈_ **T** _v_ [log] _[ |][φ][v]_ [(] _[z]_ [)] _[|][v]_

            - 2

- _[′]_ [�] _[−]_ [1] [(] _u∈S_ _[κ][u][−]_ [�] _ν_ _[µ]_ =0 _[νm][ν]_ _[/m]_ [)]



_,_



2



_u∈S_ _[κ][u][−]_ [�] _ν_ _[µ]_





_u∈S_




_[µ]_

_ν_ =0 _[νm][ν]_ _[/m]_ [)]







_κ_ [2] _u_
log _ρ_ _[−]_ _u_ [1]



(2.6)



_m >_


_κu_ _≤_



_v∈MK_ [log] _[ |][φ][′]_ [(0)] _[|][v][ −]_ _[τ]_ [(] **[b]** [)] _[ −]_ [�]



_u∈S_ [log] _[ ρ]_ _u_ _[−]_ [1] + [(]



log _ρ_ _[−]_ [1]



_v∈S_



_κ_ [2]



_u_







_v_ _∀u ∈_ _S._

_[µ]_

_ν_ =0 _[νm][ν][/m,]_



_v_
log _ρ_ _[−]_ _v_ [1]



_Then_ _there_ _exists_ _a_ _constant_ _C_ _∈_ **R** _>_ 0 _such_ _that_ _the_ _following_ _Diophantine_ _property_ _is_ _in_ _place:_

(2.7) _For_ _all_ _β_ _∈_ _K_ _with_ _height_ _h_ ( _β_ ) _> C,_ _there_ _exists_ _a_ _place_ _v_ _∈_ _S_ _where_ _|ηv −_ _β|v_ _≥_ _H_ ( _β_ ) _[−][κ][v]_ _._



_Remark_ 2.7. By Northcott’s theorem [23, Theorem 1.6.8], (2.7) is another way to say that all but finitely
many _β_ _∈_ _K_ have some _v_ = _v_ ( _β_ ) where _|ηv −_ _β|v_ _≥_ _H_ ( _β_ ) _[−][κ][v]_ . As in Theorem 1.1, the point of writing it this way
is that _C_ in our proof can readily be made explicit in terms of meromorphic presentations _φ_ _[∗]_ _u_ _[g][ν,i]_ [=] _[ R]_ _ν,i_ _[u]_ _[/V]_ _ν,i_ _[u]_ [and]

_φ_ _[∗]_ _v_ _[A][ν,i,j]_ [=] _[S]_ _ν,i,j_ _[v]_ _[/W][ v]_ _ν,i,j_ [with] _[V]_ _ν,i_ _[v]_ [(0)] [=] _[W][ v]_ _ν,i,j_ [(0)] [=] [1] [along] [with] [the] [data] - _|ηu|u, κu, ρu_ - _u∈S_ [,] **[b]** [,] [sup] **[T]** _[v]_ [log] _[ |][R]_ _ν,i_ _[u]_ _[|]_ [,]

sup **T** _v_ log _|Vν,i_ _[u]_ _[|]_ [,] [sup] **T** _v_ ( _ρv_ ) [log] _[ |][S]_ _ν,i,j_ _[u]_ _[|]_ [,] [and] [sup] **T** _v_ ( _ρv_ ) [log] _[ |][W][ u]_ _ν,i,j_ _[|]_ [for] [all] _[u]_ _[∈]_ _[S]_ [and] _[v]_ _[∈]_ _[M][K]_ [(extending] _[ρ][v]_ [:=] [1] [to]




_[∗]_ _u_ _[g][ν,i]_ [=] _[ R][u]_



_ν,i_ _[u]_ _[/V]_ _[u]_







_u∈S_ [,] **[b]** [,] [sup] **[T]** _[v]_ [log] _[ |][R][u]_



_ν,i,j_ _[v]_ _[/W][ v]_



_ν,i_ _[v]_ [(0)] [=] _[W][ v]_




_[∗]_ _v_ _[A][ν,i,j]_ [=] _[S][v]_




_[ v]_ _ν,i,j_ [with] _[V]_ _ν,i_ _[v]_




_[ v]_ _ν,i,j_ [(0)] [=] [1] [along] [with] [the] [data]




- _|ηu|u, κu, ρu_



_ν,i_ _[u]_ _[|]_ [,] [sup] **T** _v_ ( _ρv_ ) [log] _[ |][S][u]_



_ν,i,j_ _[u]_ _[|]_ [,] [and] [sup] **T** _v_ ( _ρv_ ) [log] _[ |][W][ u]_



sup **T** _v_ log _|Vν,i_ _[u]_ _[|]_ [,] [sup] **T** _v_ ( _ρv_ ) [log] _[ |][S]_ _ν,i,j_ _[u]_ _[|]_ [,] [and] [sup] **T** _v_ ( _ρv_ ) [log] _[ |][W][ u]_ _ν,i,j_ _[|]_ [for] [all] _[u]_ _[∈]_ _[S]_ [and] _[v]_ _[∈]_ _[M][K]_ [(extending] _[ρ][v]_ [:=] [1] [to]

_v_ _∈_ _MK_ ∖ _S_ ), in a linear dependence on those four suprema uniformly in terms of the Chudnovsky–Osgood
functional bad approximability constant for the system _{Aν,i,j}_, as discussed in [34, § 3.2] and bounded explicitly
by Chudnovsky’s [34, Theorem 3.2.10] in the case of a differentially closed system.


_Remark_ 2.8. Comparing to (2.2), the extra term subtracted off in the denominator of (2.6) is [�] _u∈S_ _[α][u]_ _[−]_

�� _u∈S_ _[κ][u][ −]_ _[E]_ �2 _/_ �� _u∈S_ _[κ]_ _u_ [2] _[/α][u]_ - _,_ where _αu_ := log _ρ_ _[−]_ _u_ [1][,] _[ γ][ν]_ [:=] _[ m][ν][/m]_ [with] [�] _ν_ _[µ]_ =0 _[γ][ν]_ [= 1][,] _[ E]_ [:=][ �] _[µ]_ _ν_ =0 _[νγ][ν]_ _[∈]_ [[0] _[, µ]_ []][.]

The positivity of this term for the case [�] _u∈S_ _[κ][u]_ _[>]_ _[E]_ [follows] [by] [the] [Cauchy–Schwarz] [inequality.] In the



_Remark_ 2.8. Comparing to (2.2), the extra term subtracted off in the denominator of (2.6) is [�]



�2 ��
_/_



_u_ _[/α][u]_




_[µ]_ _ν_ =0 _[γ][ν]_ [= 1][,] _[ E]_ [:=][ �] _[µ]_ _ν_




- _,_ where _αu_ := log _ρ_ _[−]_ _u_ [1]



_u∈S_ _[κ][u][ −]_ _[E]_



_u∈S_ _[κ]_ _u_ [2]




_[−]_ _u_ [1][,] _[ γ][ν]_ [:=] _[ m][ν][/m]_ [with] [�] _ν_ _[µ]_



The positivity of this term for the case [�] _u∈S_ _[κ][u]_ _[>]_ _[E]_ [follows] [by] [the] [Cauchy–Schwarz] [inequality.] In the

proportionality regime _κu_ := _αuT_, the second condition in (2.6) is automatically fulfilled, and the subtracted
term reduces to 2 _/_ ( _ET_ ) _−_ ( _E/T_ ) [2] _/_ ( [�] _u_ _[α][u]_ [)][.] [This] [with] _[T]_ _[→∞]_ [is] [how] [Theorem] [2.6] [subsumes] [Theorem] [2.1.]


**2.3** **Proof** **of** **Theorem** **2.6.** We use the framework of Bost’s slopes method [25, §§4.1, 4.2]. Without loss
of generality upon permuting the columns of **b**, the indices _ui_ in the condition spelled out in Theorem 2.1 satisfy
_u_ 1 _≤_ _u_ 2 _≤_ _. . . ≤_ _ur_ . In our ordering, let us denote by _gi_ the _i_ -th function _{gν,j}_, and by _ν_ ( _i_ ) the index for which
_gi_ _∈V_ ( _{φv}, {ρu},⃗b, η, ν_ ( _i_ )) ∖ _V_ ( _{φv}, {ρu},⃗b, η, ν_ ( _i_ ) _−_ 1).

We present the argument in its qualitative form: assume for contradiction that the constant _C_ does not
exist. This means there is some _ε_ _>_ 0 and an infinite sequence of _β_ _∈_ _K_ with _H_ ( _β_ ) _→∞_ along which
_|ηu −_ _β|u_ _< H_ ( _β_ ) _[−][κ][u]_ [+] _[ε]_ _,_ simultaneously for all _u ∈_ _S_ . (We shall let _ε →_ 0 at the end of the proof.) Consider the
following _OK_ -module of rank _m_ ( _D_ + 1):



_u_ _[α][u]_ [)][.] [This] [with] _[T]_ _[→∞]_ [is] [how] [Theorem] [2.6] [subsumes] [Theorem] [2.1.]



_uh_ +1



_i_ = _uh_ +1



_ED_ :=



_r_



_h_ =0



1

[1 _, . . ., uh_ +1 _bh_ +1 _D_ ] _· · ·_ [1 _, . . ., urbrD_ ] _[y][i][ · O][K]_ [[1] _[/x]_ []] _[≤][D][,]_



where the orthogonal direct sum is in the category of Hermitian vector bundles over Spec _OK_ : for _v_ ∤ _∞_, the
vectors _yi, yix_ _[−]_ [1] _, . . ., yix_ _[−][D]_ are equipped with the norm _∥yix_ _[k]_ _∥v_ := max( _|β|v,_ 1) _[ν]_ [(] _[i]_ [)] (max **T** _v_ log _|φv|v_ ) _[k]_ . For _v_ _| ∞_,
the Hermitian metric is defined (as in [34, §§ 7.3.1, 7.3.3]) for _s ∈OK_ [1 _/x_ ] _≤D_ by _∥yis∥v_ := max( _|β|v,_ 1) _[ν]_ [(] _[i]_ [)] _∥s∥_ BC,
where _∥· ∥_ BC signifies the Bost–Charles metric [26, §§ 8.2-8.3]. We use _ED_ to denote _ED_ with this Hermitian
metric. Approximately speaking, we will choose an optimizing _D_ in linear proportion with _h_ ( _β_ ) = log _H_ ( _β_ ).
This allows us to focus on _D_ _→∞_ asymptotic estimates as we will let _h_ ( _β_ ) _→∞_ running along our sequence of
counterexamples _β_ _∈_ _K_ . It will be apparent from the local estimates that the argument is actually effective.

By the arithmetic Hilbert–Samuel theorem and a theorem of Bost and Charles [26, Theorem 5.4.1 and
Proposition 5.4.2], we have





deg� _ED_ =  _[m]_

2





 [�]

_v|∞_



sup

**T** _v_



_r_



_h_ =1



��





 _D_ [2]






_v_ ∤ _∞_






log _|φv|v_  +



_u_ [2] _h_ _[b][h]_




_−_




- _µ_

 

_ν_ =0



_νγν_



log _|φv_ ( _z_ ) _−_ _φv_ ( _w_ ) _| µ_ Haar +

**T** [2] _v_



_h_ ( _β_ ) _mD_ + _o_ ( _D_ [2] + _Dh_ ( _β_ )) _._



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


Write _gi_ ( _x_ ) = [�] _j_ _[µ]_




_[µ]_ _j_ =0 _[η][j][A][i,j]_ [(] _[x]_ [)][.] [We] [evaluate] _[E][D]_ [on] _[y][i]_ [:=] [�] _j_ _[µ]_



Write _gi_ ( _x_ ) = [�] _j_ =0 _[η][j][A][i,j]_ [(] _[x]_ [)][.] [We] [evaluate] _[E][D]_ [on] _[y][i]_ [:=] [�] _j_ =0 _[β][j][A][i,j]_ [(] _[x]_ [)] _[,]_ [and] [thus] [for] _[h]_ [(] _[β]_ [)] _[≫]_ [1] [we] [obtain]

_v_ an _x_ _[n]_ _∈_ _[−]_ injective _[D]_ _MKK_ - _x_ . �We _⊇_ homomorphismdefine _. . ._, and _E_ [(] _[n]_ we [)] :=metricize _ψψD_ _[−]_ [1] : - _ExD_ _[n][−]_ the _[D]_ _�→K_ graded _xx_ _[−][D]_ �. _K_ For�quotients _x_ - _._ eachWe filter _nx∈_ _[n][−]_ **N** _[D]_ _x_ _[−]_, _K_ _[D]_ the� _Kx_ �� _/x_ evaluation _x_ - _[n]_ [+1] as _[−]_ _x_ _[D][−]_ _K_ _[D]_ - _K_ map _x_ �� _x_ by� _ψ⊇D∥xx_ induces _[n]_ [1] _[−][−][D][D]_ _∥Kv_ - _x_ an=� 1 _⊇_ injectivefor _. . ._ all _⊇_



_D_ [(] _[n]_ [)] := _ψD_ _[−]_ [1]




- _x_ _[n][−][D]_ _K_ _x_

     -     


_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_



�. For each _n_ _∈_ **N**, the evaluation map _ψD_ induces an injective



homomorphism _ψ_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_ [(] _[n]_ [)] : _ED_ [(] _[n]_ [)]



_D_




_∈{_ 0 _,_ 1 _}_ . Let




_E_ [(] _[n]_ [)]



_D_ [(] _[n]_ [)] _[/E]_ _D_ [(] _[n]_ [+1)]



_D_ [(] _[n]_ [+1)] _�→_ _x_ _[n][−][D]_ _K_ - _x_ - _/x_ _[n]_ [+1] _[−][D]_ _K_ - _x_ - _._ Therefore, rank - _ED_ [(] _[n]_ [)]



_D_




. We have # _VD_ = rank _ED_ = _m_ ( _D_ +1). By the Chudnovsky–Osgood



_VD_ :=




_n ∈_ **N** : rank




= 1



functional bad approximability theorem [34, Theorem 3.2.13], we have _VD_ _⊂{_ 0 _,_ 1 _, . . .,_ ( _m_ + _δ_ ) _D}_ once _δ_ _>_ 0 and
_D_ _≫δ_ 1.



Bost’s slopes inequality in our setting gives deg [�] _ED_ _≤_ [�]



_D_ [)][.] [We] [provide] [an] [upper] [bound]



_n∈VD_







_v∈MK_ _[h][v]_ [(] _[ψ]_ _D_ [(] _[n]_ [)]



on each local evaluation height _hv_ ( _ψ_ [(] _[n]_ [)]



on each local evaluation height _hv_ ( _ψD_ [)] [as] [follows.] [For] [the] [ease] [of] [notation,] [we] [will] [adopt] [the] [convention] [that]

0 [2]
log 1 _[−]_ [1] [= 0] [and] [set] _[ρ][v]_ [:= 1][,] _[κ][v]_ [:= 0][,] [and] _[η][v]_ [:=] _[ β]_ [for] _[v]_ _[∈][/]_ _[S]_ [.] [Write] _[h][i]_ [(] _[x]_ [) :=] _[ f][i]_ [(] _[x]_ [)] _[ −]_ _[g][i]_ [(] _[x]_ [) =][ �] _[µ]_ _j_ =0 [(] _[β][j][ −]_ _[η][j]_ [)] _[A][i,j]_ [(] _[x]_ [)][.]



0 [2]
log 1 _[−]_ [1] [= 0] [and] [set] _[ρ][v]_ [:= 1][,] _[κ][v]_ [:= 0][,] [and] _[η][v]_ [:=] _[ β]_ [for] _[v]_ _[∈][/]_ _[S]_ [.] [Write] _[h][i]_ [(] _[x]_ [) :=] _[ f][i]_ [(] _[x]_ [)] _[ −]_ _[g][i]_ [(] _[x]_ [) =][ �] _[µ]_ _j_ =0 [(] _[β][j][ −]_ _[η][j]_ [)] _[A][i,j]_ [(] _[x]_ [)][.]

Let _L_ denote the line bundle _O_ ([0]) on **P** [1] [.]



_OK_ [.]



Lemma 2.9. _For_ _v_ _| ∞,_ _we_ _have_ _(here_ _we_ _can_ _replace_ _ε_ _by_ 0 _if_ _v_ _∈/_ _S)_ _the_ _local_ _evaluation_ _height_ _upper_ _bound:_



_hv_ ( _ψ_ [(] _[n]_ [)]



_v_ [(0)] _[|][v]_ [+] _[ D]_



_D_ [(] _[n]_ [)][)] _[ ≤−][n]_ [ log] _[ |][φ][′]_



��


**T** [2] _v_



log _|φv_ ( _z_ ) _−_ _φv_ ( _w_ ) _| µ_ Haar + ( _−_ ( _κv −_ _ε_ ) _h_ ( _β_ ) + _n_ log(1 _/ρv_ )) [+] + _o_ ( _n_ ) _._



_Proof._ For simplicity of notation, we drop _v_ from the subscript and set _|β|_ + := max( _|β|,_ 1). An easy reduction,
see [34, Lemma 7.4.1], lets us to assume that all _φ_ _[∗]_ _gi_ _∈O_ ( **D** ), as well as all _φ_ _[∗]_ _Ai,j_ _∈O_ ( **D** _ρ_ ), are holomorphic on
their respective closed discs, rather than merely meromorphic on the open discs.

Given _{Pi}_ _[m]_ _i_ =1 _[⊂]_ _[K]_ [[1] _[/x]_ []] _[≤][D]_ [with] _[∥][y][i][P][i][∥≤]_ [1][,] [set] _[s]_ [:=] [�] _i_ _[m]_ =1 _[P][i][f][i]_ [=] _[c][n][x][n][−][D]_ [+] _[ . . .]_ [,] [which] [is] [a] [section] [of] [the]

line bundle _L_ _[⊗][D]_ on the formal neighborhood of 0 in **P** [1] _K_ [;] [we] [write] _[s]_ [1] [:=] [�] _i_ _[m]_ =1 _[P][i][g][i]_ [and] _[s]_ [2] [:=] [�] _i_ _[m]_ =1 _[P][i][h][i]_ [.] [Let]

( _hi_ ( _φ_ ( _z_ )) _≤n_ denote the _O_ ( _z_ _[n]_ [+1] ) truncation of the _z_ -power series _hi_ ( _φ_ ( _z_ )). Note that _x_ _[D]_ _· s_ is a formal function
on **P** [1] [and] _[φ][∗]_ [(] _[x][D]_ _[·][ s]_ [)] [=] _[c][n][φ][′]_ [(0)] _[n][z][n]_ [+] _[ . . .]_ [.] [The] [function] _[F]_ [(] _[z]_ [)] [:=] _[φ][∗]_ [(] _[x][D]_ _[·][ s]_ [1][) +] _[m]_ _[φ][∗]_ [(] _[x][D][P][i]_ [)] _[ ·]_ [ (] _[h][i]_ [(] _[φ]_ [(] _[z]_ [))] _[≤][n]_ [is]




_[m]_ _i_ =1 _[⊂]_ _[K]_ [[1] _[/x]_ []] _[≤][D]_ [with] _[∥][y][i][P][i][∥≤]_ [1][,] [set] _[s]_ [:=] [�] _i_ _[m]_




_[m]_ _i_ =1 _[P][i][g][i]_ [and] _[s]_ [2] [:=] [�] _i_ _[m]_



Given _{Pi}_ _[m]_ _i_




[1] _K_ [;] [we] [write] _[s]_ [1] [:=] [�] _i_ _[m]_




[1] _K_ [and] _[φ][∗]_ [(] _[x][D]_ _[·][ s]_ [)] [=] _[c][n][φ][′]_ [(0)] _[n][z][n]_ [+] _[ . . .]_ [.] [The] [function] _[F]_ [(] _[z]_ [)] [:=] _[φ][∗]_ [(] _[x][D]_ _[·][ s]_ [1][) +][ �] _[m]_ _i_



on **P** [1] _K_ [and] _[φ][∗]_ [(] _[x][D]_ _[·][ s]_ [)] [=] _[c][n][φ][′]_ [(0)] _[n][z][n]_ [+] _[ . . .]_ [.] [The] [function] _[F]_ [(] _[z]_ [)] [:=] _[φ][∗]_ [(] _[x][D]_ _[·][ s]_ [1][) +][ �] _[m]_ _i_ =1 _[φ][∗]_ [(] _[x][D][P][i]_ [)] _[ ·]_ [ (] _[h][i]_ [(] _[φ]_ [(] _[z]_ [))] _[≤][n]_ [is]

holomorphic on **D** and has the same lowest order term as _φ_ _[∗]_ ( _x_ _[D]_ _·_ _s_ ). Therefore log _|z_ _[−][n]_ _F_ ( _z_ ) _|_ is subharmonic, and



log _|cn|_ + _n_ log _|φ_ _[′]_ (0) _| ≤_






**T**



log _|F_ ( _z_ ) _|µ_ Haar



_≤_


_≤_






**T**




**T**



log sup _{|φ_ _[∗]_ ( _x_ _[D]_ _Pi_ ) _· φ_ _[∗]_ _gi|, |φ_ _[∗]_ ( _x_ _[D]_ _Pi_ ) _·_ ( _hi_ ( _φ_ ( _z_ )) _≤n|}µ_ Haar + _O_ (1)

1 _≤i≤m_



log sup



sup _{|φ_ _[∗]_ ( _x_ _[D]_ _Pi_ ) _| · |β|_ _[ν]_ + [(] _[i]_ [)]

1 _≤i≤m_




_[ν]_ + [(] _[i]_ [)] _[}][µ]_ [Haar] [+ (] _[−][κh]_ [(] _[β]_ [) +] _[ n]_ [ log(1] _[/ρ]_ [))][+][ +] _[ O]_ [(1)]



= ( _−κh_ ( _β_ ) + _n_ log(1 _/ρ_ )) [+] _−_






**T**



log _∥φ_ _[∗]_ _x_ _[−][D]_ _∥φ∗L_ ~~_⊗_~~ _D_ _µ_ Haar +



log sup






**T**



sup _∥φ_ _[∗]_ _Pi∥φ∗L_

1 _≤i≤m_



~~_⊗_~~ _D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



+ _[µ]_ [Haar] [+] _[ O]_ [(1)]






**T**



= ( _−κh_ ( _β_ ) + _n_ log(1 _/ρ_ )) [+] + _D_



��

**T** [2][ log] _[ |][φ][v]_ [(] _[z]_ [)] _[ −]_ _[φ][v]_ [(] _[w]_ [)] _[|][ µ]_ [Haar][ +]



log sup



sup _∥φ_ _[∗]_ _Pi∥φ∗L_

1 _≤i≤m_



~~_⊗_~~ _D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



+ _[µ]_ [Haar] [+] _[ O]_ [(1)] _[.]_



For the third inequality, note that on **T**,



_|φ_ _[∗]_ _gi| · |β|_ _[−]_ + _[ν]_ [(] _[i]_ [)]




_[−]_ + _[ν]_ [(] _[i]_ [)] = _O_ (1) _,_ _|_ ( _hi_ ( _φ_ ( _z_ )) _≤n| · |β|_ _[−]_ + _[ν]_ [(] _[i]_ [)]



+ = _O_




- _|β −_ _η|_ max - = _O_ ( _H_ ( _β_ ) _[−][κ]_ [+] _[ε]_ _ρ_ _[−][n]_ ) _,_
0 _≤l≤n,_ 1 _≤i≤m,_ 0 _≤j≤µ_ _[|][b][i,j,l][|]_



where _bi,j,l_ is the _z_ _[l]_ -coefficient of _φ_ _[∗]_ _Ai,j_ . At the fourth and the fifth lines, by a mild abuse of notation upon
embedding by the given _v_ : _K_ _�→_ **C**, we use _L_ to denote the line bundle _L_ **C** equipped with the Bost–Charles
Hermitian metric as in [34, § 7.3.1] (i.e., we ignore all other places, only focus on _v_ : _K_ _�→_ **C** ). The final equality
is a computation due to Bost and Charles performed in [34, (7.3.5), (7.4.3)].


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


~~_⊗_~~ _D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



+ _[µ]_ [Haar] [under] [the] [condition] [log sup] 1 _≤i≤m_ _[∥][y][i][P][i][∥≤]_ [0][:]



It remains to bound






**T**



log sup



sup _∥φ_ _[∗]_ _Pi∥φ∗L_

1 _≤i≤m_






**T**



sup _∥φ_ _[∗]_ _Pi∥φ∗L_

1 _≤i≤m_



sup _∥φ_ _[∗]_ _Pi∥φ∗L_
1 _≤i≤m_



~~_⊗_~~ _D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



+ _[µ]_ [Haar]



log sup



_⊗D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



+ _[µ]_ [Haar] _[≤]_ [log]




   
_≤_ log

**T**



_m_



_i_ =1



~~_⊗_~~ _D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



_∥φ_ _[∗]_ _Pi∥φ∗L_



+ _[µ]_ [Haar] [= log]






**T**

_m_



_i_ =1






**T**



_∥φ_ _[∗]_ _Pi∥φ∗L_



_⊗D_ _· |β|_ _[ν]_ [(] _[i]_ [)]



+ _[µ]_ [Haar]



_≤_ log sup _∥yiPi∥_ + log _m_ + _o_ ( _n_ ) _≤_ _o_ ( _n_ ) _._

1 _≤i≤m_



The estimate for _v_ ∤ _∞_ is similar, with the subharmonicity of log _|z_ _[−][n]_ _F_ ( _z_ ) _|_ being replaced by the maximum
principle for _z_ _[−][n]_ _F_ ( _z_ ). Summing the local estimates we derive for the _n_ -th global evaluation height:



_v∈MK_ [fin]



_r_



_h_ =1



_bh_ max _{n, uhD} −_ _n_







_hv_ ( _ψD_ [(] _[n]_ [)][) =]



_hv_ ( _ψ_ [(] _[n]_ [)]



log _|φ_ _[′]_ _v_ [(0)] _[|][v]_ [+] _[ D]_



sup

**T** _v_











log _|φv|v_



_v∈MK_ [fin]



_v∈MK_ [fin]

( _n_ log(1 _/ρu_ ) _−_ ( _κu −_ _ε_ ) _h_ ( _β_ )) [+] + _o_ ( _n_ ) _._



+






_u∈S_



We plug our estimates of deg [�] _ED_ and _hv_ ( _ψD_ [(] _[n]_ [)]



_D_ [)][ into the slopes inequality] deg [�] _ED_ _≤_ [�]



We plug our estimates of deg [�] _ED_ and _hv_ ( _ψD_ [)][ into the slopes inequality] deg [�] _ED_ _≤_ [�] _n∈VD_ - _v∈MK_ _[h][v]_ [(] _[ψ]_ _D_ [)][.] [The]

optimal choice of _D_ for a given _h_ ( _β_ ) is found by minimizing



_n∈VD_







_v∈MK_ _[h][v]_ [(] _[ψ]_ _D_ [(] _[n]_ [)]






_u∈S_




- _m_



max _{_ 0 _, t_ log _ρ_ _[−]_ _u_ [1]
0



_u_ _−_ ( _κu −_ _ε_ ) _h_ ( _β_ ) _/D} dt._



(2.8)




- _µ_

 

_ν_ =0




 
_νγν_



_mh_ ( _β_ ) _/D_ +



Set _q_ := _h_ ( _β_ ) _/D_, _χu_ := [(] _[κ][u][−][−][ε]_ [)][1] _[q]_



Set _q_ := _h_ ( _β_ ) _/D_, _χu_ := _[u]_ for _ρu_ _<_ 1, and _χu_ := 0 otherwise. Later we will pick _q_ so that _χu_ _≤_ _m_ for all

log _ρ_ _[−]_ _u_ [1]

_u ∈_ _S_ . Under this condition _χu_ _≤_ _m_, a direct computation transforms (2.8) into



log _ρ_ _[−]_ _u_ [1]








- _m_ 2 _−_ 2 _χ_ 2 _u_ log _ρ_ _[−]_ _u_ [1] _−_ ( _κu −_ _ε_ )( _m −_ _χu_ ) _q_




- _m_ 2 _−_ 2 _χ_ 2 _u_ log _ρ_ _[−]_ _u_ [1]







_νγν_



_mq_ +






_u∈S_



��


_u∈S_



log _ρ_ _[−]_ _u_ [1]




_m_ [2]

2 _[,]_




_m_ [2]



��


_u∈S_



( _κu −_ _ε_ ) _−_



_νγν_



_µ_



_ν_ =0



=




- _µ_

 

_ν_ =0

��


_u∈S_



( _κu −_ _ε_ ) [2]

log _ρ_ _[−]_ _u_ [1]




_q_ [2]

2 _[−]_




_q_ [2]





_mq_ +



_u∈S_ [(] _[κ][u]_ _[−]_ _[ε]_ [)] _[ −]_ [�] _[µ]_ _ν_



_m._ Note that the condition








_[κ][u]_ _[−]_ _[ε]_ [)] _[ −]_ [�] _ν_ =0 _[νγ][ν]_

- ( _κv−ε_ ) [2]



This is a quadratic form in _q_, with minimum taken at _q_ :=


_χu_ _< m_ does indeed follow from (2.6) for _ε_ sufficiently small.



_u∈S_



( _κv−ε_ ) [2]

log _ρ_ _[−]_ _u_ [1]



_u_



Now we let _h_ ( _β_ ) _→∞_ and take _D_ := _⌊qh_ ( _β_ ) _⌋_ . The leading (order _D_ [2] ) terms in the slopes inequality give



_m_ [2]


2





 [�]

_v∈MK_










_u∈S_



log _|φ_ _[′]_ _v_ [(0)] _[|][v]_ _[−]_ _[τ]_ [(] **[b]** [)] _[ −]_



log _|φ_ _[′]_






_u∈S_



log _ρ_ _[−]_ _u_ [1] +



�� _u∈S_ [(] _[κ][u]_ _[−]_ _[ε]_ [)] _[ −]_ [�] _[µ]_ _ν_




_[κ][u]_ _[−]_ _[ε]_ [)] _[ −]_ [�] _[µ]_ _ν_ =0 _[νγ][ν]_ �2

- ( _κu−ε_ ) [2]



_ν_ =0 _[νγ][ν]_



( _κu−ε_ ) [2]

log _ρ_ _[−]_ _u_ [1]



_u_



_≤_ _[m]_

2





 [�]

_v|∞_



��



log _|φv_ ( _z_ ) _−_ _φv_ ( _w_ ) _| µ_ Haar +

**T** [2] _v_



sup
_z∈_ **T** _v_






_v_ ∤ _∞_






log _|φv|v_  _,_



which with _ε →_ 0 converges to the thesis of the theorem.



**3** **A** **dihedral** **method.** We begin by recalling the classical hypergeometric method [54, ch. 1, § 3], by
which Thue originally proved his ineffective finiteness theorem on the integer solutions ( _X, Y_ ) _∈_ **Z** [2] of the equation
_aX_ _[r]_ _−_ _bY_ _[r]_ = _c_ for _r_ _≥_ 3 and _a, b, c ∈_ **Z** ∖ _{_ 0 _}_ . The hypergeometric equation with three parameters _α, β, γ_ is the
second-order linear ODE



_x_ ( _x −_ 1) _[d]_ [2] _[F]_




[= 0] _[,]_
_dx_ [+] _[ αβF]_




_[F]_ _[dF]_

_dx_ [2] [+ ((] _[α]_ [ +] _[ β]_ [ + 1)] _[x][ −]_ _[γ]_ [)] _dx_



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


with one solution, regular at the singular point _x_ = 0, being given by the power series




- _α_ _β_ 
:=

_γ_ [;] _[ x]_




- _α_ _β_
_γ_ [;] _[ x]_



_∞_



_k_ =0



_α_ ( _α_ + 1) _· · ·_ ( _α_ + _k −_ 1) _· β_ ( _β_ + 1) _· · ·_ ( _β_ + _k −_ 1)

_γ_ ( _γ_ + 1) _· · ·_ ( _γ_ + _k −_ 1)



_x_ _[k]_

_k_ ! _[.]_



_F_ ( _x_ ) = 2 _F_ 1



A well-known fact going back to Gauss and Jacobi [48, page 160] is that the Hermite–Padé approximants to




are all explicitly given in terms of hypergeometric



the hypergeometric functions of the special form 2 _F_ 1




- _α_ 1



_γ_ [;] _[ x]_



polynomials themselves. This applies in particular to the logarithm function log(1 _−_ _x_ ) = _−x ·_ 2 _F_ 1� 121 [;] _[ x]_ - as well

as the binomial functions (1 _−_ _x_ ) _[ν]_ = 2 _F_ 1� _−ν_ 1 ; _x_ �, and we have:



polynomials themselves. This applies in particular to the logarithm function log(1 _−_ _x_ ) = _−x ·_ 2 _F_ 1




 - _−ν_ 1 1 ; _x_



�, and we have:




- _−ν −_ _n_ _−_ _m_ _−m −_ _n_ ; _x_ _−_ (1 _−_ _x_ ) _[ν]_ _·_ 2 _F_ 1




- _−ν −_ _n_ _−_ _m_
; _x_
_−m −_ _n_




- _ν −_ _m_ _−_ _n_ ; _x_
_−m −_ _n_




- _ν −_ _m_ _−_ _n_
; _x_
_−m −_ _n_



2 _[F]_ 1



(3.1)








- _n_ + _ν_
_m_ + _n_ +1




- _m_ + _n_
_m_







= ( _−_ 1) _[m]_




- _n_ + _ν_
_m_ + _n_ +1




- _m_ + _n_
_m_




- 2 _[F]_ 1




- _−ν_ + _m_ + 1 _n_ + 1 ; _x_ _x_ _[m]_ [+] _[n]_ [+1] = ( _−_ 1) _[m]_
_m_ + _n_ + 2



_x_ _[m]_ [+] _[n]_ [+1] + _O_ ( _x_ _[m]_ [+] _[n]_ [+2] ) _._




In a famous paper [4] in 1964 preceding his first general lower bounds on linear forms in logarithms of algebraic
numbers, Baker followed the method of Thue and Siegel [57] to establish the explicit Diophantine inequality

_[√]_ 3 _[√]_ 3

_|_ 2 _−_ _p/q|_ _>_ 10 _[−]_ [6] _q_ _[−]_ [2] _[.]_ [955] by considering the sequence of rational approximations to 2 obtained from the




_[√]_ 3 _[√]_ 3

_|_ 2 _−_ _p/q|_ _>_ 10 _[−]_ [6] _q_ _[−]_ [2] _[.]_ [955] by considering the sequence of rational approximations to 2 obtained from the

specializations _m_ = _n_, _ν_ = 1 _/_ 3, and _x_ := 3 _/_ 128 in (3.1). A crucial point of the numerology is that the linear
forms thus specialized in 1 and [�] 3 1 _−_ 3 _/_ 128 = (5 _/_ 8) _[√]_ 3 2 have exponentially small denominators, for instance of
the form �2 _n_ �2 [7] _[n]_ 3 _[⌊][n/]_ [2] _[⌋]_ . More in line with the Apéry limits method and our holonomy bounds, the generating



�2 _n_
_n_



the form �2 _nn_ �2 [7] _[n]_ 3 _[⌊][n/]_ [2] _[⌋]_ . More in line with the Apéry limits method and our holonomy bounds, the generating

function of those linear forms is a _G_ -function in the sense of Siegel [69, § VII, page 43], obeying a certain thirdorder linear homogeneous ODE on the domain **P** [1] ∖ �0 _, ∞,_ �(1 _±_ �1 _−_ 3 _/_ 128 ) _/_ 2� _−_ 2 [�], overconvergent at the first


singularity ((1 + �1 _−_ 3 _/_ 128 ) _/_ 2) _[−]_ [2] _≈_ 1 _._ 012, and, as a result, holomorphic all the way up to the next singularity

((1 _−_ �1 _−_ 3 _/_ 128 ) _/_ 2) _[−]_ [2] _≈_ 28784 _._ 766. Chudnovsky’s improvements in [38] came from a close study of which



�0 _, ∞,_ �(1 _±_



�1 _−_ 3 _/_ 128 ) _/_ 2� _−_ 2 [�], overconvergent at the first



singularity ((1 +



((1 _−_ �1 _−_ 3 _/_ 128 ) _/_ 2) _[−]_ [2] _≈_ 28784 _._ 766. Chudnovsky’s improvements in [38] came from a close study of which

primes dividing �2 _n_ - actually appear in the denominator, and therefore to compute the exact asymptotics of the



�2 _n_
_n_



primes dividing �2 _nn_ - actually appear in the denominator, and therefore to compute the exact asymptotics of the

true denominator. In more recent times, Bennett has refined the hypergeometric method, improving [11] Baker’s

_[√]_ 3

example to the clean bound _|_ 2 _−_ _p/q|_ _>_ _q_ _[−]_ [2] _[.]_ [5] _/_ 4, and establishing in collaboration with de Weger the striking




_[√]_ 3

example to the clean bound _|_ 2 _−_ _p/q|_ _>_ _q_ _[−]_ [2] _[.]_ [5] _/_ 4, and establishing in collaboration with de Weger the striking

theorem [12, 13] that for every _r_ _≥_ 3 and _a, b ∈_ **Z** the original Thue equation _aX_ _[r]_ _−_ _bY_ _[r]_ = 1 has not more than
one solution in positive integers ( _X, Y_ ) _∈_ **N** [2] (in particular, by bridging the gap to the wholly complementary
range of applicability of the theory of linear forms in logarithms).



**3.1** **Multivalence.** The behavior of the generating functions of the _m_ = _n_ diagonal specializations of
the Hermite–Padé forms (3.1)—namely, that they are holonomic and overconvergent at the smallest non-zero
singularity—exemplifies the mechanism of overconvergence for Apéry limits described in subsection 2.1. Following [34], we seek to continue the traditional hypergeometric method by considering the analytic continuations
of these functions beyond their convergence discs. Ideally, we can find conformally large, possibly multivalent
analytic mappings _φ_ : ( **D** _,_ 0) _→_ ( **C** _,_ 0), and then apply our holonomy bounds. To obtain better multivalence
properties, it turns out to be advantageous to ignore the arithmetic denominator savings in [38], and instead
take the generating function of (3.1) after first clearing through the binomial coefficient. For _ν_ _∈_ **Q** —as it turns
out—we obtain an algebraic (dihedral) generating function on the domain _y_ _∈_ **P** [1] ∖ �((1 _±_ _[√]_ 1 _−_ _x_ ) _/x_ ) [2] _, ∞_ 


�((1 _±_ _[√]_ 1 _−_ _x_ ) _/x_ ) [2] _, ∞_







( _y_ = 0 is no longer a singularity!). We have the clean hypergeometric polynomial generating function identity



_∞_



_m,n_ =0




- (1 _−_ _xy_ ) _[ν]_
_y_ _[m]_ _z_ _[n]_ =

1 _−_ _y −_ _z_ + _xyz_ _[.]_




- (1 _−_ _xy_ ) _[ν]_
_y_ _[m]_ _z_ _[n]_ =



2 _[F]_ 1




- _−ν −_ _n_ _−_ _m_ �� _m_ + _n_
; _x_
_−m −_ _n_ _m_




- _−ν −_ _n_ _−_ _m_
; _x_
_−m −_ _n_



On the _m_ = _n_ diagonal, this gives, by a standard Cauchy integral (over a “vanishing cycle” [44, 41]):


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


Proposition 3.1. _For_ _ν_ _∈_ **Q** _rational_ _of_ _denominator_ _r,_ _the_ _functions_



_n_



_k_ =0




- _n_ + _k_ 
( _−x_ ) _[n][−][k]_

_k_




_y_ _[n]_



_Aν_ ( _x, y_ ) :=



_∞_



_n_ =0




- ( _n −_ _ν_ )( _n −_ 1 _−_ _ν_ ) _· · ·_ ( _k_ + 1 _−_ _ν_ )
( _n −_ _k_ )!



_∞_


2 _[F]_ 1


_n_ =0




- _−ν −_ _n_ _−_ _n_ ��2 _n_
; _x_

_−_ 2 _n_ _n_




- _−ν −_ _n_ _−_ _n_
; _x_

_−_ 2 _n_



(3.2)



=




_y_ _[n]_ _∈_ **Z** _y, xy/r_ [2] _,_

     -      

_y_ _[n]_ _∈_ **Z** _y, xy/r_ [2]

     -      



- _ν −_ _n_ _−_ _n_ ��2 _n_
; _x_

_−_ 2 _n_ _n_




- _ν −_ _n_ _−_ _n_
; _x_

_−_ 2 _n_



_Bν_ ( _x, y_ ) := _A−ν_ ( _x, y_ ) =



_∞_



_n_ =0



2 _[F]_ 1



_are_ _algebraic_ _functions_ _of_ _y_ _over_ **Q** ( _x_ ) _,_ _with_ _Galois_ _group_ _the_ _spherical_ _triangle_ _group_ _of_ _signature_ (2 _,_ 2 _, r_ ) _,_ _that_
_is_ _Dr,_ _if_ _r_ _is_ _odd,_ _and_ _Dr/_ 2 _,_ _if_ _r_ _is_ _even._ _They_ _form_ _a_ **C** _-basis_ _of_ _y_ = 0 _formal_ _solutions_ _to_ _the_ _second-order_ _linear_
_ODE_ _of_ _“associated_ _Legendre_ _kind”_ _on_ _y_ _∈_ **P** [1] ∖ �((1 _±_ _[√]_ 1 _−_ _x_ ) _/x_ ) [2] _, ∞_ - _:_



�((1 _±_ _[√]_ 1 _−_ _x_ ) _/x_ ) [2] _, ∞_




- _:_



(3.3) (1 _−_ 4 _y_ + 2 _xy_ + _x_ [2] _y_ [2] ) _[d]_ [2] _[f]_




[= 0] _[.]_
_dy_ [+] _[ x]_ [2][(1] _[ −]_ _[ν]_ [2][)] _[f]_




_[d]_ _[f]_ _[df]_

_dy_ [2] [+ 3(] _[x]_ [2] _[y]_ [ +] _[ x][ −]_ [2)] _dy_



_Another_ **C** _-basis_ _of_ _solutions_ _to_ (3.3) _are_ _the_ _basic_ _dihedral_ _functions_



sin








- _ν_ arccos _[x]_ [2] ~~_[√]_~~ _[y]_ [+] _[x][−]_ [2]



2 ~~_[√]_~~ 1 _−x_



cos




- _ν_ arccos _[x]_ [2] ~~_[√]_~~ _[y]_ [+] _[x][−]_ [2]



2 ~~_[√]_~~ 1 _−x_







�1 _−_ 4 _y_ + 2 _xy_ + _x_ [2] _y_ [2] _[.]_



(3.4)



_and_

~~�~~ 1 _−_ 4 _y_ + 2 _xy_ + _x_ [2] _y_ [2]



_For |x| ≤_ 1 _, the particular linear combination Bν_ ( _x, y_ ) _−_ (1 _−x_ ) _[ν]_ _Aν_ ( _x, y_ ) _spans the one-dimensional_ **C** _-vector space_
_of_ _solutions_ _of_ (3.3) _that_ _are_ _regular_ (“overconverge”) _at_ _the_ _singularity_ _y_ = ((1 _−_ _[√]_ 1 _−_ _x_ ) _/x_ ) [2] _._ _The_ _functions_
_Aν_ ( _x, y_ ) _, Bν_ ( _x, y_ ) _of_ (3.2) _have_ _the_ _property_ _that,_ _at_ _every_ _finite_ _place_ _v_ _∈_ _M_ [fin] [�] [1] _[/]_ [(] _[p][−]_ [1)] _[when]_ _[x]_ _[∈]_ **[Q]** _[is]_



**Q** ( _x,_ [�]



_algebraic,_ _they_ _map_ _the_ _closed_ _v-adic_ _disc_ _|y|v_ _≤_ max(1 _, |x|v_ ) _[−]_ [1] _|r_

[�]



_p|r−_ 1 _[p]_ [1] _[/]_ [(] _[p][−]_ [1)][)] _[when]_ _[x]_ _[∈]_ **[Q]** _[is]_



_p|r_ _[p]_ [1] _[/]_ [(] _[p][−]_ [1)] _[|][v]_ _[to]_ _[the]_ _[closed]_ _[unit]_ _[disc]_ _[|][Y][ |][v]_ _[≤]_ [1] _[.]_



The local monodromies of (3.3) are **Z** _/_ 2 **Z** at the finite singularities _y_ = ((1 _±_ _[√]_ 1 _−_ _x_ ) _/x_ ) [2], and **Z** _/r_ **Z**
at _y_ = _∞_ . We take up David and Gregory Chudnovskys’ arithmetic algebraization method [37] for cases of
Grothendieck’s _p_ -curvature conjecture (as extended by André [2, §§ 1.2–1.4] and Bost [25] when the monodromy
group is _a_ _priori_ virtually solvable). The exponential map to a commutative algebraic group gives rise [55] to
certain entire meromorphic resolutions _φ_ (generally in several variables) of growth order _≤_ 2. One then exploits
these resolutions to prove algebraicity (under the running hypotheses) in a manner similar to that of section 2.
In our situation, we have an _a_ _priori_ algebraic function _H_ = _B −_ _ηA_ with holonomic rank 2, but one of a high

_[√]_ _r_
algebraicity degree _∈{r,_ 2 _r}_, with an algebraic Apéry limit of the form _η_ = _a_ (if we specialize _x_ := 1 _−_ _a_ with
_a ∈_ **Q** ); and we can take the entire map _φ ∈O_ ( **C** ) to be holomorphic in just one single variable, and with growth
order 1 (for _A_ and _B_ simultaneously), or 1 _/_ 2 (for the overconvergent combination _H_ := _B_ _−_ _ηA_ ). This pair
of maps is universal for the general (“spherical triangle type (2 _,_ 2 _, ∞_ )”) ODE on **P** [1] ∖ _{α, β, ∞}_ having order 2
local monodromies around the two finite singularities _α_ and _β_ . The latter map—crucially for our application,
of growth order strictly _<_ 1—has never apparently been considered in this circle of problems before. In these
arrangements, even though both our functions as well as our Apéry limits are _a_ _priori_ algebraic, we continue to
get striking conclusions when we apply the Diophantine extensions in section 2 of the holonomy bounds to the
case of the system _{_ 1 _, H, H_ [2] _, . . ., H_ _[k]_ _}_, for an optimal choice of the power _k_ _<_ _r_ . We can write down explicit
entire holomorphic maps _φ_ that apply to every local system of ramification type (2 _,_ 2 _, •_ ) on **P** [1] ∖ _{α, β, ∞}_, as
follows:


Lemma 3.2. _Let_ _α_ = _β,_ _and_ _let_ _f_ _∈_ **C** _x_ _be_ _a_ _holomorphic_ _function_ _germ_ _which_ _analytically_ _continues_ _as_ _a_
_meromorphic_ _function_ _along_ _all_ _paths_ _in_ **P** [1] - ∖� _{α, β, ∞},_ _with_ _monodromy_ _of_ _order_ 2 _around_ _both_ _α_ _and_ _β._




                 -                  - _z_

_1._ _ψα,β_ _[∗]_ _[f]_ _[is meromorphic on]_ **[ C]** _[,]_ _[where][ ψ][α,β]_ [(] _[z]_ [) =] _[α]_ [ +] _[ β]_ _·_ 1 _−_ cosh ~~_√_~~

2 _αβ_



��
+




~~�~~ _αβ ·_ sinh




= _z_ + _. . .._




- _z_
~~_√_~~
_αβ_



_2._ _Suppose_ _moreover_ _that_ _f_ _extends_ _analytically_ _at_ _z_ = _α_ _along_ _some_ _path_ _γ_ _from_ 0 _to_ _α._ _Then,_ _for_ _some_



_√_ _√_
_β_ + _α_
2 [1] [log] ~~_√_~~ _β −_ ~~_√_~~ _α_ _and_ tanh [2] ( _u_ ) = _α/β,_ _the_ _pullback_ _φ_ _[∗]_



_choice_ _of_ _u_ _with_ _u_ := [1]



_α,β_ _[f]_ _[is]_ _[meromorphic]_ _[on]_ **[C]** _[,]_ _[where]_



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited





 = _z_ + _. . ._




�2



sinh



��
_u_ ( _u −_ _z_ tanh( _u_ ) _/α_


sinh [2] ( _u_ )



(3.5) _φα,β_ ( _z_ ) = _α_






1 _−_




_The_ _entire_ _holomorphic_ _maps_ _ψα,β_ _and_ _φα,β_ _have_ _growth_ _orders_ 1 _and_ 1 _/_ 2 _,_ _respectively._



If _|α|_ _<_ _|β|_, and the path _γ_ lies within the disc of radius _|α|_, then one can take _u_ = tanh _[−]_ [1] ( ~~�~~ _α/β_ )

to be given by the corresponding convergent power series. Lemma 3.2 can be verified by an elementary but
unenlightening calculation, so instead we give some hints as to where these formulas come from. For the first
claim, we can pull back via a quadratic map ramifying over _α_ and _β_, and thus reduce to the case **P** [1] ∖ _{_ 1 _, ∞}_
with monodromy **Z** and universal covering map _ψ_ ( _z_ ) = 1 _−_ _e_ _[−][z]_ . For the second claim, there is a unique quadratic

[�]
map _h_ : **P** [1] _→_ **P** [1] with _h_ ( _z_ ) = _z_ + _O_ ( _z_ [2] ) that ramifies over _{β, ∞}_, so _h_ _[−]_ [1] ( _∞_ ) = _{∞}_ and the order 2 singularity
at _β_ is resolved; explicitly, _h_ ( _z_ ) = _z −_ _z_ [2] _/_ (4 _β_ ). Let _h_ _[−]_ [1] ( _α_ ) = _{α,_ _β}_ . The overconvergence along _γ_ pulls back to

                         - [�]
an overconvergence along a path _γ_ from 0 to _α_ (which distinguishes _α_ from _β_ ). Moreover, the monodromy of _h_ _[∗]_ _f_

             -              -              - [�]
is once again of type (2 _,_ 2 _, •_ ). One can now successively iterate these quadratic maps, and the limit converges—in
some neighborhood of _z_ = 0—to _φα,β_ (where the choice of _γ_ determines _u_ ).


**3.2** **An** **effective** **irrationality** **type** **for** **high** **order** **roots.** Whereas the _x_ = _−_ 1 _/n_ specialization
to _[√]_ _r_ 1 _−_ _x_ in (3.1) directly constructs a sequence of rational approximations to [�] _r_ 1 + 1 _/n_ which converge fast

enough to supply an effective irrationality measure _µ_ _→_ 2 in the limit _n_ _≫r_ 1, historically it was not easy to

_[√]_ _r_

obtain any nontrivial effective irrationality measure for 2 for large _r_ . This had to wait until 1971 with the first

_[√]_ _r_

of Baker’s _Sharpening_ series of papers [5]. The asymptotic bound _µ_ eff ( 2) _≪_ log _r_ in [6] is, up to the absolute




_[√]_ _r_ 1 _−_ _x_ in (3.1) directly constructs a sequence of rational approximations to [�] _r_




_[√]_ _r_




_[√]_ _r_



of Baker’s _Sharpening_ series of papers [5]. The asymptotic bound _µ_ eff ( _r_ 2) _≪_ log _r_ in [6] is, up to the absolute

constant, still the state-of-art today. But Theorem 2.6 with the dihedral algebraic construction work together to
directly supply a sub-Liouville effective bound _µ_ eff ( _[√]_ _r_ 2) _≪_ ~~�~~ _r_ (log _r_ ) [3] . This irrationality measure is essentially of




_[√]_ _r_



directly supply a sub-Liouville effective bound _µ_ eff ( _r_ 2) _≪_ ~~�~~ _r_ (log _r_ ) [3] . This irrationality measure is essentially of

Siegel’s strength, but it is effective, and applies just as well to any binomial algebraic number [�] _r_ _a/b_ . In a way, our

argument effectivizes Mahler’s explicit Hermite–Padé treatment [53] of Siegel’s [56] ineffective exponent 2 _[√]_ _r_ for
the particular case of binomial numbers ~~[�]~~ _r_ _a/b_ with 0 _< a < b_ . Thue, Siegel, and Mahler worked with the explicit

type I Hermite–Padé form directly for the extended binomial system _{_ 1 _,_ (1 _−_ _x_ ) [1] _[/r]_ _, . . .,_ (1 _−_ _x_ ) _[k/r]_ _}_ and, with
an optimal choice of _k_ _<_ _r_, specialized _x_ := 1 _−_ _aq_ _[r][/bp][r]_ _[≈]_ [0] [for] [a] [hypothetical] [exceptionally] [good] [“anchoring”]



an optimal choice of _k_ _<_ _r_, specialized _x_ := 1 _−_ _aq_ 0 _[r][/bp][r]_ 0 _[≈]_ [0] [for] [a] [hypothetical] [exceptionally] [good] [“anchoring”]

approximation _p_ 0 _/q_ 0 _≈_ ~~[�]~~ _r_ _a/b_ . By Baker’s theorem, such a “Thue ghost lever” _p_ 0 _/q_ 0 is known to _not_ exist, and this



approximation _p_ 0 _/q_ 0 _≈_ _r_ _a/b_ . By Baker’s theorem, such a “Thue ghost lever” _p_ 0 _/q_ 0 is known to _not_ exist, and this

is the ultimate source of the ineffectivity in the whole Thue paradigm. In contrast, we work with the “dual” system
_{_ 1 _, H, . . ., H_ _[k]_ _}_ where _H_ is the dihedral algebraic generating function of the Hermite–Padé forms of _{_ 1 _,_ (1 _−x_ ) [1] _[/r]_ _}_,
specialized directly at the requisite point _x_ = 1 _−_ _a/b ∈_ (0 _,_ 1) _∩_ **Q** . The growth properties of the entire multivalent
maps of Lemma 3.2 (2) are restricted to a suitable choice of radius, and input into Proposition 2.4. The ensuing
holonomy bound enables us to make a choice of _k_ = _m_ _−_ 1 closely similar to Siegel’s (and, by extension, Mahler’s)
optimizing choice, but now the Diophantine bound is effective as we have used the multivalence of _φα,β_, in place
of the ghost Thue lever _p_ 0 _/q_ 0, for increasing the overconvergence as far as possible.

_[√]_ _r_

Concretely in our 2 example, consider _H_ ( _y_ ) := _B_ 1 _/r_ ( _−_ 1 _, y_ ) _−_ 2 [1] _[/r]_ _A_ 1 _√/r_ ( _−_ 1 _, y_ ) _∈_ **Q**   - _y_   - + 2 [1] _[/r]_ **Q**   - _y_   - from

Proposition 3.1, where the corresponding ODE has singularities at _α_ = 3 _−_ 2 2 (the overconvergent singularity)

_√_

and _β_ = 3 + 2 2. With _K_ = **Q**, we have **b** = **0**, and the _p_ -adic convergence radii have _Rp_ = 1, for _p_ ∤ _r_, and

- _p|r_ _[R]_ _p_ _[−]_ [1] = _r_ [�] _p|r_ _[p]_ [1] _[/]_ [(] _[p][−]_ [1)][.] [Hence] [�] _p∈M_ **Q** [fin] [log] _[ R][p]_ [=] _[−]_ [log] _[ r]_ _[−]_ [�] _p|r_ log _p− p_ 1 _[≥−]_ [log] _[ r]_ _[−]_ [log log] _[ r]_ _[−]_ _[O]_ [(1)][.] [At] [the]

Archimedean place, we select the map _φ∞_ ( _z_ ) = _φ_ ( _z_ ) := _φα,β_ ( _Rz_ ) where _φα,β_ is given by (3.5). Conditionally on
_k_ _<_ _r_ and the positive denominator, and making use both of the explicit formula (3.5) and its low asymptotic
growth order of 1 _/_ 2, our holonomy bound reads



Concretely in our




_[√]_ _r_



_√_



_√_



_p|r_ _[R]_ _p_ _[−]_ [1]



_p|r_ _[p]_ [1] _[/]_ [(] _[p][−]_ [1)][.] [Hence] [�]



**Q** [fin] [log] _[ R][p]_ [=] _[−]_ [log] _[ r]_ _[−]_ [�]



_p_ _[−]_ [1] = _r_ [�]



log _p_



_p∈M_ [fin]



_p|r_



2)) log _R_ _[.]_



(3.6) _k_ + 1 _≪_



_√_

_R_
log _R −_ log ( _r_ log _r_ ) _−_ _c_ 0 _−_ ( _c_ 0 _k/µ_ eff (




~~_[√]_~~ _r_




_[√]_ _r_



The choices _R_ := _c_ 1 _r_ log _r_ and _k_ := _c_ 2 _r_ log _r_ give an effective measure of irrationality _µ_ eff ( _r_ 2) _≪_ ~~�~~ _r_ (log _r_ ) [3] .

_[√]_ _r_
This computation extends directly to the _K_ -relative irrationality measures of arbitrary roots _a_ from elements
_a_ _∈_ _K_ . But to get to Theorem 1.1 by Bombieri’s elementary geometry of numbers reduction in section 4,



The choices _R_ := _c_ 1 _r_ log _r_ and _k_ := _c_ 2



_√_
_r_ log _r_ give an effective measure of irrationality _µ_ eff (



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


we need a bound that has Waldschmidt’s feature of remaining asymptotically sub-Liouville in the uniformity
range _r_ _≫_ 1 + _h_ ( _a_ ), as in Bombieri’s [17, Theorem 1]. The best such bounds [61, 46, 36] have the form
_|_ log _a −_ _r_ log _b|u_ _≫pv_ _−d_ [4] _h_ max(1 _,_ log( _r/h_ )), with _d_ = [ _K_ : **Q** ], _h_ = 1 + _h_ ( _a_ ), and a tower _u_ _|_ _v_ _|_ _pv_ of places
with _u_ _∈_ _MK_ ( ~~_[√]_~~ _r_ _a_ ), _pv_ _∈_ _M_ **Q** . However, any effective bound of the shape _≫−r/g_ ( _r/h_ ) with _g_ ( _t_ ) = _gK,v_ ( _t_ ) _→∞_
is sufficient. (The papers [17, 21, 22] on the Thue–Siegel principle reach a _g_ ( _t_ ) proportional to _[√]_ log _t_, _t/_ (log _t_ ) [7],
and _t/_ (log _t_ ) [5], respectively.) Our method with applying the arithmetic holonomy bounds to Proposition 3.1 leads

1

quite straightforwardly to a bound with _g_ ( _t_ ) = _t_ 2 _d_ (log _t_ ) _[−]_ [3], at least under the assumption - entirely harmless

for the application to Theorem 1.1 - that _r_ factorizes suitably.

The above example and computation, contained in the next proposition as the special case _K_ = **Q**, _l_ = 1,
and _a_ = 2, extends with Waldschmidt’s uniformity as follows. In the following, we consider _a ∈_ _K_ in our arbitrary
number field _K_ . We write _d_ := [ _K_ : **Q** ], and we consider two alternatives on the place _v_ _∈_ _MK_ .

Proposition 3.3 (Archimedean case). _Let_ _l, s ∈_ **N** _and_ _r_ = _ls._ _For_ _every_ _place_ _u | v_ _of_ _K_ ( _[√][r]_ _a_ ) _,_



(3.7) log _|_ _[√][r]_ _a −_ _b|u_ _≫d_ _−_ �1 + _h_ ( _a_ [1] _[/r]_ ) + _h_ ( _b_ )� _e_ _[h]_ [(] _[a]_ [)] _[/l]_ _ls_


_holds_ _for_ _all_ _b ∈_ _K,_ _provided_ _s ≥_ _c_ 3 _._ _In_ _particular,_



_d_
_d_ +1 (log _s_ )



2 _d_ +1
_d_ +1 _,_



(3.8) _µ_ eff _,K,u_ ( _[√][r]_ _a_ ) _≪d_ _e_ _[h]_ [(] _[a]_ [)] _[/l]_ _ls_




[ _K_ : **Q** ]

[ _K_ : **Q** ]+1
(log _s_ )



2[ _K_ : **Q** ]+1

[ _K_ : **Q** ]+1 _._



_Proof._ We describe the basic idea, whose proper detail is deferred to a subsequent publication. By a standard
reduction, we may replace _a_ by _a_ _[±][m]_ for some 1 _≤_ _m_ _≤_ 6 so that _|_ 1 _−_ _a_ [1] _[/l]_ _|u_ _≤_ 1. Apply Proposition 3.1
to the exponent _ν_ := 1 _/s_ and the specialization _x_ := 1 _−_ _a_ [1] _[/l]_ of height _h_ ( _a_ ) _/l_ + _O_ (1). With _H_ :=
_B_ 1 _/s_ (1 _−_ _a_ [1] _[/l]_ _, y_ ) _−_ _[√]_ _r_ _a A_ 1 _/s_ (1 _−_ _a_ 1 _/l, y_ ) _∈_ _K_ [ _a_ 1 _/l_ ]� _y_ - + _[√]_ _r_ _a K_ [ _a_ 1 _/l_ ]� _y_ �, we apply Theorem 2.6 to the system
_{_ 1 _, H, . . ., H_ _[k]_ _}_, changing the variable notation _x_ of section 2 to our present variable _y_, and working over the
number field _K_ _[′]_ := _K_ ( _a_ [1] _[/l]_ ) to replace the field denoted _K_ there. The extension _K_ _[′]_ _/K_ has degree at most _l_ . At
each place _w_ _∈_ _MK′_ extending _v_, we select _ηw_ := _ζ_ _[√][r]_ _a_ for the _l_ -th root of unity _ζ_ = _ζw_ for which the _w_ -place of

_[√]_ _r_
_ζ_ _[√][r]_ _a_ is equal to the _u_ -place of _a_ . Here again, _k_ _< s_ is a parameter to optimize. With _α, β_ _∈_ **C** the dihedral ODE
singularities, we take the map _φw_ ( _z_ ) := _φα,β_ ( _R_ [2] _z_ ) of Lemma 3.2, for _w_ _| v_, and the map _φw_ ( _z_ ) := _ψα,β_ ( _Rz_ ), for
the other Archimedean places _w_ ∤ _v_ . This time the holonomy quotient (3.6) reads (upon a positive denominator):



_R_
(3.9) _k_ + 1 _≪_



+1 ~~_[√]_~~ _[r]_ _[a]_ [)) log] _[ R.]_

_d_ [log] _[ R][ −]_ [log (] _[s]_ [ log] _[ s]_ [)] _[ −]_ _[c]_ [0] _[ −]_ _[h]_ [(] _[a]_ [)] _[/l][ −]_ _[c]_ [4] _[ −]_ [(] _[c]_ [4] _[ kl/µ]_ [eff] _[,K,u]_ [(]



_d_ +1



The similar choices of _R_ and _k_ as in the




_[√]_ _r_



The similar choices of _R_ and _k_ as in the 2 illustrative example now lead directly to the bound (3.8). The

uniform dependence on the height _h_ ( _a_ ) is traced back to the dependence of the constant _C_ in Theorem 2.7.


In the nonarchimedean case we have a closely similar bound, now based on an Archimedean multivalence
in Lemma 3.2 together with the special circumstance of Teichmüller representatives: lim _n→∞_ _a_ _[p][n]_ _∈_ _µp∞_ ( _Kv_ ), if
_p_ is the residual characteristic of _Kv_ .

Proposition 3.4 (Nonarchimedean case). _Let_ _p_ = _pv_ _be_ _the_ _residu√al_ _characteristic_ _of_ _v_ _and_ _h_ _∈_ [1 _, r/e_ ] _a_
_parameter._ _Consider_ _r_ = _ls_ _with_ _l ≡_ 1 mod _p,_ _where_ _s ≍_ ~~�~~ _r/h_ _and_ _l ≍_ _rh._ _Then,_ _for_ _all_ _a ∈_ _K_ _with_ _h_ ( _a_ ) _≤_ _h,_

_and_ _at_ _every_ _place_ _u | v_ _of_ _K_ ( _[√][r]_ _a_ ) _,_




~~�~~ _r/h_ _and_ _l ≍_



_√_



(3.10) _µ_ eff _,K,u_ ( _[√][r]_ _a_ ) _≪v,d_ _h_ ( _r/h_ )


_More_ _precisely,_ _for_ _all_ _b ∈_ _K,_ _the_ _condition_ _r_ _≥_ _c_ 5 _h_ _implies_



2 _d−_ 1
2 _d_ log [2] ( _r/h_ ) _._



(3.11) log _|_ _[√][r]_ _a −_ _b|u_ _≫v,d_ _−_



�1 + _h_ ( _[√][r]_ _a_ ) + _h_ ( _b_ )� _h_ ( _r/h_ )



2 _d−_ 1
2 _d_ log [2] ( _r/h_ ) _._



_Proof._ We indicate only a brief guideline. A standard reduction allows us to assume that (1 _−_ _a_ ) _/p_ is an
algebraic _p_ -integer. Write _q_ := _p_ _[n]_ with _n_ a parameter, and apply Proposition 3.1 to the exponent _ν_ := 1 _/_ ( _qs_ ) and
the specialization _x_ := 1 _−_ _a_ _[q/l]_, with _|x|w_ _≤|q|w_ for all _w_ _| p_, and of height _qh_ ( _a_ ) _/l_ + _O_ (1). As in subsection 5.2
below, the multivalence input will be Archimedean with a choice of radius _R_, this time applied to a map


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


from Lemma 3.2 (1) at all Archimedean places. Now the holonomy quotient reads (upon a positive denominator):



(3.12) _k_ + 1 _≪v,d_



_R_ + _d_ _[−]_ [1] log _q_
log _R_ + _d_ _[−]_ [1] log _q −_ log ( _s_ log _s_ ) _−_ _c_ 6 _−_ _qh_ ( _a_ ) _/l −_ ( _c_ 6 _kl/µ_ eff _,K,u_ ( ~~_[√]_~~ _[r]_ _a_ )) log _q_ _[.]_



Select _q_ _≍p_ _s_ _≍_ - _r/h_, so that _qh_ ( _a_ ) _/l_ _≪_ 1, and _R_ _≍c_ 6 ( _s_ log _s_ ) _/q_ [1] _[/d]_ _≍_ _s_ [1] _[−]_ [1] _[/d]_ log _s_ . With _k_ := _⌊c_ 7 _s_ [1] _[−]_ [1] _[/d]_ log _s⌋_

the holonomy bound (3.12) amounts to (3.10). The refinement to (3.11) is once again routine from tracking the
constant _C_ in Theorem 2.7, as we will do in proper detail in a subsequent paper.


**3.3** **A** **new** **proof** **of** **the** **transcendence** **of** _π_ **and** **other** **logarithms.** If we take the _ν_ _→_ 0 limit
of (3.3), we obtain an ODE whose solutions are given by _A_ ( _x, y_ ) := �1 _−_ 4 _y_ + 2 _xy_ + _x_ [2] _y_ [2][�] _[−]_ [1] _[/]_ [2] and _B_ ( _x, y_ ) :=



2 _A_ ( _x, y_ ) log �1 _−_ _x_ �1 + _xy −_ �1 _−_ 4 _y_ + 2 _xy_ + _x_ [2] _y_ [2] - _/_ 2



2 _A_ ( _x, y_ ) log �1 _−_ _x_ �1 + _xy −_ �1 _−_ 4 _y_ + 2 _xy_ + _x_ [2] _y_ [2] - _/_ 2�, and such that _H_ := _B_ ( _x, y_ ) _−_ log(1 _−_ _x_ ) _A_ ( _x, y_ ) is the


_y_ -generating series of the diagonal Hermite–Padé approximants of the logarithm function [34, § 3.3.7]. The domain
_y_ _∈_ **P** [1] ∖ _{_ ((1 _±_ _[√]_ 1 _−_ _x_ ) _/x_ ) _, ∞}_ and overconvergence property of _H_ are exactly the same as in the discussion
with the algebraic dihedral functions in subsection 3.1, but now _H_ is a transcendental function with an infinite
dihedral monodromy _D∞_ = ( _[∼]_ **Z** _/_ 2 **Z** ) _∗_ ( **Z** _/_ 2 **Z** ), and correspondingly _B_ _∈_ **Q** [ _x_ ] _y_ has [1 _, . . ., n_ ] type denominators.
Examining the analog of the holonomy quotients (3.9) and (3.12) leads in�this� context to a new proof of the
transcendence of the complex and _p_ -adic logarithms log _a_ at all algebraic arguments _a_ = 1 _−_ _x ∈_ **Q** ~~_×_~~ ∖ _{_ 1 _} �→_ **C**



transcendence of the complex and _p_ -adic logarithms log _a_ at all algebraic arguments _a_ = 1 _−_ _x ∈_ **Q** ~~_×_~~ ∖ _{_ 1 _} �→_ **C**

or _a_ _∈_ **Q** ~~_×_~~ ∖ _µp∞_ _�→_ **C** _p_ with _|_ 1 _−_ _a|p_ _<_ 1. We illustrate this on the case of _π_ (with _x_ = 2). Replacing _y_ by _iz_,



or _a_ _∈_ **Q** ~~_×_~~ ∖ _µp∞_ _�→_ **C** _p_ with _|_ 1 _−_ _a|p_ _<_ 1. We illustrate this on the case of _π_ (with _x_ = 2). Replacing _y_ by _iz_,

we apply the dihedral method to _H_ ( _z_ ) := _B_ ( _z_ ) _−_ _πA_ ( _z_ ) on _z_ _∈_ **P** [1] ∖ _{−_ 1 _/_ 2 _,_ 1 _/_ 2 _, ∞}_, where:



(3.13) _A_ ( _z_ ) := (1 _−_ 4 _z_ [2] ) _[−]_ [1] _[/]_ [2] _∈_ **Z** _z_ _,_ _B_ ( _z_ ) := _−_ 2 _A_ ( _z_ ) arcsin(2 _z_ ) _∈_

                        -                         





_n≥_ 0



_z_ _[n]_ **Z**

[1 _, . . ., n_ ] _[.]_



If _π_ were contained by some number field _K_ of some degree _d_, the system _{_ 1 _, H, . . ., H_ _[k]_ _}_ would fit Theorem 2.6
with type [1 _, . . ., n_ ][1 _, . . ., n/_ 2] _· · ·_ [1 _, . . ., n/k_ ], which has _τ_ ( **b** ) = [�] _j_ _[k]_ =1 [1] _[/j]_ [=] [log] _[ k]_ [ +] _[ O]_ [(1)][.] [At] [this] [point,] [taking]

again the maps _φ−_ 1 _/_ 2 _,_ 1 _/_ 2( _R_ [2] _z_ ) at one (the “overconvergent”) embedding _K_ _�→_ **C** and _ψ−_ 1 _/_ 2 _,_ 1 _/_ 2( _Rz_ ) at the _d −_ 1
other complex embeddings, the—qualitative, for simplicity—holonomy quotient bound similar to (3.9) becomes



_j_ =1 [1] _[/j]_



_k_ + 1 _≪_ _R_ - [�] _d_ +1 _d_ [log] _[ R][ −]_ [�] _j_ _[k]_ =1 [1] _[/j]_ - _,_ provided a positive denominator. With the choice of radius _R_ := (4 _k_ ) _d_ +1 _d_,

this yields a contradiction for _k_ _≫d_ 1.



_k_ + 1 _≪_ _R_




- [�] _d_ +1



+1

_d_ [log] _[ R][ −]_ [�] _j_ _[k]_




_,_ provided a positive denominator. With the choice of radius _R_ := (4 _k_ )



The alternate specialization _x_ = _−_ 1 recovers exactly the approximations used by [1, 59] to produce an explicit
irrationality measure for log 2. In contrast, the _x_ = 2 specialization considered above does not even directly give
a sequence of rational numbers converging to _π_, but yet still leads to the transcendence of _π_, and even to explicit
(if not impressive) irrationality measures such as _µ_ ( _π_ ) _≤_ 15 _._ 086.


**4** **Conclusion** **of** **the** **new** **proof** **of** **Theorem** **1.1.** In Propositions 3.3 and 3.4 we constructed a
monotonic function _g_ = _gK,v_ : **R** _≥_ 0 _→_ **R** _>_ 1 which can be made fully explicit, depending only on _K_ and _v_ and
having lim _x→∞_ _g_ ( _x_ ) = _∞_, such that, for all _r_ _∈_ **N** possessing a factor _l ≍_ 1+ _h_ ( _a_ ), resp. a factor _l ≍_ - _r_ (1 + _h_ ( _a_ ))

congruent to 1 mod _p_, the following lower bound in two logarithms holds uniformly for all places _u | v_ of _K_ ( _[√][r]_ _a_ )
and all elements _a, η_ _∈_ _K_ :




- _g_ ( _r/h_ ( _a_ )) _._



(4.1) log _|_ 1 _−_ _a_ [1] _[/r]_ _η|u_ _≥−_




- log 2 + _h_ ( _a_ [1] _[/r]_ ) + _h_ ( _η_ ) _r_



Construct _c_ 8( _K, v, ε_ ) _∈_ **R** _≥_ 1 so that _gK,v_ ( _x_ ) _≥_ 2 _/ε_ for all _x ≥_ _c_ 8( _K, v, ε_ ). Then, for all exponents _r_ that meet our
_ad_ _hoc_ factorizability condition for (4.1), we derive:


(4.2) _a, η_ _∈_ _K_ with _r_ _≥_ _c_ 8( _K, v, ε_ ) _h_ ( _a_ ) = _⇒_ _|_ 1 _−_ _a_ [1] _[/r]_ _η|u_ _≥_ _H_ ( _a_ ) _[−][ε/]_ [2] (2 _H_ ( _η_ )) _[−][εr/]_ [2] _._


The next type of argument to conclude Theorem 1.1 is due to Bombieri [17, § 8] and is now standard. The
simplest form of [17, Lemma 4] is:


Lemma 4.1. _Consider_ _n_ 1 _, . . ., nt_ _∈_ **Z** _and_ _two_ _integer_ _parameters_ _Q, N_ _∈_ **N** _._ _There_ _exists_ _a_ _positive_ _integer_ _r_
_of_ _the_ _form_ _r_ = _Q_ ! _N/q_ _for_ _some_ _q_ _∈{_ 1 _, . . ., Q}_ _and_ _rational_ _integers_ _p_ 1 _, . . ., pt_ _∈_ **Z** _satisfying_


(4.3) _|ni −_ _rpi| ≤_ _rQ_ _[−]_ [1] _[/t]_ _,_ _i_ = 1 _, . . ., t._


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


_Proof._ Dirichlet’s approximation theorem applied to the vector ( _n_ 1 _/Q_ ! _N, . . ., nt/Q_ ! _N_ ) and with _Q_ as the
Dirichlet parameter gives a simultaneous rational approximation ( _p_ 1 _/q, . . ., pt/q_ ) with some common denominator
_q_ _∈{_ 1 _, . . ., Q}_ for which (4.3) holds with _r_ := _Q_ ! _N/q_ _∈_ **N** .


_Remark_ 4.2. Of course, one can replace _Q_ ! in this argument by the lowest common multiple [1 _, . . ., Q_ ].
Bombieri and Cohen used a slightly more involved version [17, Lemma 4], [21, § 6] with weights, which for large
_h_ ( _A_ ) leads to the bounds with (1.4). We suppress this feature for our introductory purposes in this paper.


Consider an arbitrary _γ_ = _ζξ_ 1 _[n]_ [1] _[· · ·][ ξ]_ _t_ _[n][t]_ as in Theorem 1.1, where _ζ_ _∈_ Γtors is a root of unity and _ξ_ 1 _, . . ., ξt_ are

generators for the free part Γ _/_ Γtors. To bound the height of _γ_ means to bound the largest absolute value of an
exponent _ni_ . With the _r_ and the _p_ 1 _, . . ., pt_ coming from Lemma 4.1, there exists a decomposition



1 _[p]_ [1] _[· · ·][ ξ]_ _t_ _[p][t][,]_ _a_ 0 := _ζξ_ 1 _[n]_ [1] _[−][rp]_ [1]



_γ_ = _a_ 0 _η_ _[r]_ _,_ _η_ := _ξ_ 1 _[p]_ [1]



1 _[n]_ [1] _[−][rp]_ [1] _· · · ξt_ _[n][t][−][rp][t]_ _,_ with _h_ ( _a_ 0) _≤_ _c_ 9(Γ) _rQ_ _[−]_ [1] _[/t]_ _._



We arrive at a coset representative _a_ := _Aa_ 0 _∈_ _Aγ_ Γ _[r]_ _< A_ Γ with height satisfying


(4.4) _|h_ ( _a_ ) _−_ _h_ ( _A_ ) _| ≤_ _h_ ( _a_ 0) _≤_ _c_ 9(Γ) _rQ_ _[−]_ [1] _[/t]_ _._


In Lemma 4.1, we select


(4.5) _Q_ = _Q_ ( _K, v,_ Γ _, ε_ ) := _⌈_ (2 _c_ 8( _K, v, ε_ )) _[t]_ _c_ 9(Γ) _[t]_ _⌉,_


getting by (4.4) the bound _h_ ( _a_ ) _≤_ _h_ ( _A_ ) + _r/_ (2 _c_ 8( _K, v, ε_ )) _._ Upon changing the coset representative _A_ of _A_ Γ,
for the purpose of proving Theorem 1.1 we may and do assume that _h_ ( _A_ ) _≥_ _L_, with another and arbitrary

_[√]_ _r_
constructive function _L_ := _L_ ( _K, v,_ Γ _, ε_ ) of the data which we are free to select later. Choose _α_ := _a_ in a place
_u_ _|_ _v_ of _L_ := _K_ ( _[√][r]_ _a_ ) to be the branch closest to the _K_ -rational element _η_ _[−]_ [1] _∈_ Γ _⊂_ _K_ . Then ( _αη_ ) _[r]_ = _Aγ_ . To
supply the requisite exponent factorization _r_ = _ls_, we will take the parameter _N_ in Lemma 4.1 to be a prime
power _N_ = _g_ _[m]_, where _g_ _∈{_ 2 _,_ 3 _}_ is 2 unless _v_ is nonarchimedean of residual characteristic 2, and _g_ = 3 in the
latter case. _Define_ _N_ _to_ _be_ _the_ _smallest_ _power_ _of_ _g_ _that_ _exceeds_ 2 _c_ 8( _K, v, ε_ ) _h_ ( _A_ ) _/_ ( _Q_ _−_ 1)! _._ Our remark regarding
_h_ ( _A_ ) _>_ _L_ then allows us to assume _N_ _>_ _Q_ ! [2] . This in turn ensures that _r_ = _NQ_ ! _/q_ does indeed possess both
requisite factorizations. The bound (4.1) is therefore in place, and (4.2) follows.

Our (or rather Bombieri’s) choices of _Q_ and _N_ were selected precisely to supply the condition _r_ _≥_
_c_ 8( _K, v, ε_ ) _h_ ( _a_ ) for (4.2). First, (4.4) with the choice (4.5) give _h_ ( _a_ ) _≤_ _h_ ( _A_ ) + _r/_ (2 _c_ 8( _K, v, ε_ )). Then the requisite
bound _r_ _≥_ _c_ 8( _K, v, ε_ ) _h_ ( _a_ ) follows from the implication


(4.6) _r_ _≥_ ( _Q −_ 1)! _N_ _≥_ 2 _c_ 8( _K, v, ε_ ) _h_ ( _A_ ) = _⇒_ _r_ _≥_ _c_ 8( _K, v, ε_ ) ( _h_ ( _A_ ) + _r/_ (2 _c_ 8( _K, v, ε_ ))) _≥_ _c_ 8( _K, v, ε_ ) _h_ ( _a_ ) _,_


In the direction opposite to (4.2), as in [17, Equation (8.4)], we have


(4.7) _|_ 1 _−_ _αη|u_ _<_ 2 _[r]_ _|_ 1 _−_ _Aγ|v_ _≤_ 2 _[r]_ _H_ ( _γ_ ) _[−][ε]_ _≤_ 2 _[Q]_ [!] _[N]_ _H_ ( _A_ ) _[ε]_ _H_ ( _Aγ_ ) _[−][ε]_ = 2 _[Q]_ [!] _[N]_ _H_ ( _A_ ) _[ε]_ _H_ ( _αη_ ) _[−][εr]_ _,_


under our assumption (1.1) in the theorem-under-proof. Together these conditions bound _h_ ( _αη_ ) _≤_ _c_ 10( _K, v,_ Γ _, ε_ ),
therefore _h_ ( _Aγ_ ) _≤_ _c_ 10( _K, v,_ Γ _, ε_ ) _r_ _≤_ _c_ 10( _K, v,_ Γ _, ε_ ) _Q_ ! _N_ . Hence ultimately _h_ ( _γ_ ) _≤_ _h_ ( _A_ ) + _h_ ( _Aγ_ ) _≤_ _h_ ( _A_ ) +
_c_ 10( _K, v,_ Γ _, ε_ ) _Q_ ! _N_ _≤_ _c_ 11( _K, v,_ Γ _, ε_ )(1 + _h_ ( _A_ )) due to the choice of _N_ . We arrive at _C_ ( _K, v,_ Γ _, ε_ ) := _c_ 11( _K, v,_ Γ _, ε_ ).


**5** **Irrationality** **measures:** **Examples.** We finish with two illustrative examples of Theorem 2.6 and its
variants. The first is an irrationality measure for _L_ (2 _, χ−_ 3), making one of the main irrationality results of [34]
effective (see Theorem 2.7). The second is the irrationality of _ζ_ 2(5) _∈_ **Q** 2, which in early 2020 had been our first
joint result in this collaboration.


**5.1** **An** **irrationality** **measure** **for** _L_ (2 _, χ−_ 3) **.** We can apply Proposition 2.4 (in the form Theorem 2.5) to
give an explicit irrationality measure for _L_ (2 _, χ−_ 3) using the explicit template _φ_ ( _z_ ) = _h_ ( _ψ_ ( _z_ )) of [34, Def A.4.2].
The overconvergent singularity in this setting corresponds to _−_ 1 _/_ 72. The unique preimage _x_ of _−_ 1 _/_ 72 of _h_ in the
image of _ψ_ ( _z_ ) is computed in ([34, Lemma A.4.4]); the _ρ_ with _ψ_ ( _ρ_ ) = _x_ and thus _φ_ ( _ρ_ ) = _−_ 1 _/_ 72 is


_ρ ∼_ 0 _._ 000049668 _−_ 0 _._ 000070341 _i,_ _|ρ_ _[−]_ [1] _| <_ 11614 _._


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


Precisely 7 of our _m_ = 14 functions are genuine (Lemma [34, 12.1.1]), and so _γ_ = 1 _/_ 2. Thus (2.5) becomes



11 _._ 845
(5.1) 14 _<_




- 27 [191]
80 [+] 49





_−_ log(11614)




- _κ −_ (1 _/_ 4)
_κ_ [2]







log




256 _·_ [5448339453535586608000000000]
8658833407565631122430056127





_−_



As _κ →∞_, the RHS converges to 13 _._ 9938 _. . . <_ 14 (cf. [34, A.5.1]), which shows that _L_ (2 _, χ−_ 3) _∈/_ **Q** . From (5.1),
we deduce a contradiction as soon as _κ_ is sufficiently large. Explicitly, we deduce:



1
���� _>_ _q_ [24781] _[.]_



Theorem 5.1. _For all p/q_ _∈_ **Q** _except possibly a finite and computable list, we have_



_p_
_L_ (2 _, χ−_ 3) _−_
���� _q_



The same theorem (and proof) holds with _L_ (2 _, χ−_ 3) replaced by any **Q** -linear combination of _L_ (2 _, χ−_ 3) and _π_ [2] .



**5.2** **The** **irrationality** **of** _ζ_ 2(5) _∈_ **Q** 2 **.** Let _W_ [+] be the space of continuous homomorphisms _κ_ : **Z** _[×]_ _p_




_[×]_ _p_ _[→]_ **[C]** _p_ _[×]_



2 2 _p_ _p_

with _κ_ ( _−_ 1) = 1. The _p_ -adic zeta function _ζp_ ( _κ_ ) is a rigid analytic function on _W_ [+] away from the point _κ_ = 1,
at which it has a simple pole. If _κ_ has the form _x_ _�→_ _χ_ ( _x_ ) _x_ _[k]_ for an integer _k_, then _ζp_ ( _κ_ ) = _Lp_ ( _χ,_ 1 _−_ _k_ ),
where _Lp_ ( _χ, k_ ) is the Kubota–Leopoldt _p_ -adic _L_ -function [47]. If _κ_ has the form _x_ _�→_ _x_ [2] _[k]_ for an integer _k_, then
we write _ζp_ (1 + 2 _k_ ) := _ζp_ ( _κ_ ). For _complex_ _s_, write _ζ_ _[∗]_ ( _s_ ) = (1 _−_ _p_ _[−][s]_ ) _ζ_ ( _s_ ) for the _p_ -deprived zeta function, that is,
the usual Riemann zeta function with the local factor at _p_ removed. For a negative integer _k_, there is an equality



(5.2) _ζp_ (1 + 2 _k_ ) = _ζ_ _[∗]_ (1 + 2 _k_ )


which should be interpreted as meaning that both values ( _a_ _priori_ elements of **C** _p_ and **C** respectively) are both
inside **Q** and are equal. For a _positive_ integer _k_, the continuity of _ζp_ ( _κ_ ) together with (5.2) implies the equality


(5.3) _ζp_ (1 + 2 _k_ ) = lim

_m→k_ _[ζ]_ _[∗]_ [(1 + 2] _[m]_ [)] _[,]_


where the limit is is over _m_ _∈_ **Z** subject to the condition that 2 _m_ _≡_ 2 _k_ mod _p_ _−_ 1 and the topology on **Z**
is induced from the inclusion **Z** _⊂_ **Z** _p_ . One can view (5.3) as interpolating the Kummer congruences on the
Bernoulli numbers. The characterization of _ζp_ (1+2 _k_ ) relevant for us is that, for any 2 _k_ _∈_ **Z** ∖ _{_ 0 _}_, it is the unique
_p_ -adic number for which the formal power series





_d_ _[−]_ [2] _[k][−]_ [1]  _q_ _[n]_ _∈_ **Q** _p_ + _q_ **Q** - _q_ 




 [�]

_d|n, p_ ∤ _d_




_−_ _[∗]_ 2 _k_ [:=] _[ζ][p]_ [(1 + 2] _[k]_ [)]



(5.4) _E_ _[∗]_



+
2



_∞_



_n_ =1



is the _q_ -expansion of an overconvergent _p_ -adic modular form of level Γ0( _p_ ) and weight _−_ 2 _k_ ([40, §2.2]). The
specializations _E_ 2 _[∗]_ _k_ [when] _[k]_ [is] [a] _[positive]_ [integer] [are] [just] [the] [classical] _[p]_ [-stabilized] [Eisenstein] [series] [of] [level] [Γ][0][(] _[p]_ [)][;]

they have coefficients in **Q** by (5.2). We now prove that the 2-adic zeta value _ζ_ 2(5) _∈_ **Q** 2 is irrational.



Theorem 5.2. _For_ _sufficiently_ _large_ _p_ _or_ _q,_ _we_ _have_



_p_ 1
_ζ_ 2(5) _−_ _>_
���� _q_ ����2 max( _|p|, |q|_ ) [20] _[.]_



_Proof._ We begin with the same setup as [33], where it is proved that _ζ_ 2(3) _∈/_ **Q** . The new input is to consider a
non-trivial template _φ_ ( _z_ ) at the Archimedean place. We have an identification _X_ 0(2) _[∼]_ = **P** [1] _x_ [with the Hauptmodul]



(5.5) _x_ = _x_ ( _q_ ) := [∆(2] _[τ]_ [)]

∆( _τ_ ) [=] _[ q]_



_∞_

- (1 + _q_ _[n]_ ) [24] _,_


_n_ =1



where the ordinary locus of _X_ 0(2) is given by the two components _|x|_ 2 _≤_ 1 and _|x|_ 2 _≥_ 2 [12] and the complementary
annulus is the supersingular locus. We may formally invert (5.5) to obtain the expansion


_q_ = _x −_ 24 _x_ [2] + 852 _x_ [3] _−_ 35744 _x_ [4] + _· · · ∈_ _x_ + _x_ [2] **Z** _x_ _._

                                           -                                           
We now consider (for _p_ = 2) the following pair of Eisenstein series (5.4):



_E_ _[∗]_



2 _[∗]_ _k_ _[∈]_ **[Q]** [ +] _[ x]_ **[Z]** [�] _[x]_ [�] _[,]_ _E−_ _[∗]_




_−_ _[∗]_ 2 _k_ _[∈]_ _[ζ]_ [2][(1 + 2] _[k]_ [)]



+ _x_ **Q** _x_ _._
2 - 


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


We have _τ_ ( _E_ _[∗]_



2 _[∗]_ _k_ [(] _[x]_ [))] [=] [0] [in] [the] _[x]_ [-coordinate] [and] _[τ]_ [(] _[E]_ _−_ _[′]_ 2 _k_ [(] _[x]_ [))] [=] [2] _[k]_ [ + 1] [in] [the] _[x]_ [-coordinate,] [where] _[E][′]_



We have _τ_ ( _E_ 2 _k_ [(] _[x]_ [))] [=] [0] [in] [the] _[x]_ [-coordinate] [and] _[τ]_ [(] _[E]_ _−_ 2 _k_ [(] _[x]_ [))] [=] [2] _[k]_ [ + 1] [in] [the] _[x]_ [-coordinate,] [where] _[E]_ _−_ 2 _k_ _[∈]_ _[x]_ **[Q]** [�] _[x]_ [�]

is _E−_ _[∗]_ 2 _k_ [with] [the] [constant] [term] [omitted.] [Suppose] [for] [contradiction] [that] _[ζ]_ [2][(2] _[k]_ [ + 1)] _[ ∈]_ **[Q]** [,] [so] [that] _[E]_ _−_ _[∗]_ 2 _k_ _[∈]_ **[Q]** [�] _[x]_ [�][.] [It]

follows that the overconvergent modular _function_ _H_ := _E_ _[∗]_ _[E][∗]_ [for] [Γ][0][(2)] _[has]_ _[rational]_ _[coefficients]_ [and] [satisfies]




_−_ _[∗]_ 2 _k_ [with] [the] [constant] [term] [omitted.] [Suppose] [for] [contradiction] [that] _[ζ]_ [2][(2] _[k]_ [ + 1)] _[ ∈]_ **[Q]** [,] [so] [that] _[E][∗]_



follows that the overconvergent modular _function_ _H_ := _E_ 2 _[∗]_ _k_ _[E]_ _−_ _[∗]_ 2 _k_ [for] [Γ][0][(2)] _[has]_ _[rational]_ _[coefficients]_ [and] [satisfies]

_τ_ ( _H_ ) = 2 _k_ + 1. One finds that radii _Rp_ = 1 for _p_ _∈{/_ 2 _, ∞}_ . For _p_ = 2, Buzzard’s theorem [32, Thm 5.2] gives
analyticity of _E_ 2 _[∗]_ _k_ [and thus of] _[ H]_ [on the union of the component of the ordinary locus containing] _[ ∞]_ [and the entire]

supersingular locus. This region is precisely the disk _|x|_ 2 _<_ _R_ 2 of radius _R_ 2 = 2 [12] : hence this is (a lower bound
for) the 2-adic convergence radius of the power series _H_ ( _x_ ). The Archimedean convergence radius of the power
series _H_ ( _x_ ) is 1 _/_ 64. For _k_ = 1, the usual Apéry argument gives that _ζ_ 2(3) _∈/_ **Q**, and this is essentially the content
of [33]. For _k_ = 2, it is crucial that we exploit the analytic continuation of _H_ ( _x_ ) to a region beyond this disc.
In particular, _H_ ( _x_ ) = _H_ ( _x_ ( _q_ )) is analytic on the larger region _{|q|_ _<_ 1 _}_, which has conformal radius 64 times
the naïve disc in the coordinate _x_ . As in [34, §A], the goal is to choose a simply connected region Ω _⊂_ _D_ (0 _,_ 1)
so that _x_ ( _q_ ) restricted to Ω is not too large and yet the conformal radius of Ω is not too small. Without trying




, and thus



too hard to optimize Ω, we initially choose Ω to be the circle: Ω= Ω [circ] =




_z_ _∈_ _D_ (0 _,_ 1) _,_



2
_z_ +
���� 5



(composing _x_ ( _q_ ) with the standard uniformization _D_ (0 _,_ 1) _→_ Ω [circ] sending 0 to 0) the choice



3
_≤_
���� 5



_∞_

- = _z_ 2 _z_ + 3

_n_ =1




- - _z_ - _n_ �24
1 + _._
2 _z_ + 3



_φ_ ( _z_ ) = _x_




- _z_

2 _z_ + 3



with _|φ_ _[′]_ (0) _|_ = 1 _/_ 3. By Kontsevich and Zagier ([49], the proof of Fact 1 in section 2.3), the power series _H_ ( _x_ )
satisfies a linear inhomogeneous differential equation over **Q** ( _x_ ) of the exact minimal order 5 = 2 _k_ +1, so that the
functions 1 _, H_ ( _x_ ) _, H_ _[′]_ ( _x_ ) _, H_ _[′′]_ ( _x_ ) _, H_ _[′′′]_ ( _x_ ) and _H_ [(] _[iv]_ [)] ( _x_ ) exhibit _six_ **Q** ( _x_ )-linearly independent elements of the space



_V_




- _φ_ 2( _z_ ) = 2 _[−]_ [12] _z,_ _φ∞_ ( _z_ ) = _φ_ ( _z_ ); (5) . With _Rp_ = 1 for _p_ = 2 and _R_ 2 = 2 [12], and with _r_ = 1, **b** = (0 _,_ 5 _,_ 5 _,_ 5 _,_ 5 _,_ 5)



and _τ_ ( **b** ) = [1]

36



6



_i_ =2



5(2 _i −_ 1) = [35] [our] [holonomy] [bound] [Theorem] [2.1] [implies] [that]
36 _[·]_ [ 5][,]



��



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|]_ [ +] [�]



**T** [2] [log] _[ |][φ]_ [(] _[z]_ [)] _[ −]_ _[φ]_ [(] _[w]_ [)] _[|]_ [ +] [�] _p_ [log] _[ R][p]_

log _|φ_ _[′]_ (0) _|_ + [�] _p_ [log] _[ R][p][ −]_ _[τ]_ [(] **[b]** [)]




[(] _[w]_ [)] [ +] _p_ [log] _[ R][p]_ 2 _._ 13322 _. . ._ + 12 log 2

=
_p_ [log] _[ R][p][ −]_ _[τ]_ [(] **[b]** [)] _−_ log 3 + 12 log 2 _−_ 175 _/_ 36 [= 4] _[.]_ [43206] _[ . . . <]_ [ 6] _[,]_



(5.6) 6 _≤_ _m ≤_



which is the desired contradiction. We now turn to the irrationality measure. Of the _m_ = 6 functions, only one
lies in **Q** - _x_ �. Hence _γ_ = 1 _/_ 6. With _ρ_ 2 = 2 _[−]_ [12], we get an irrationality measure for any _κ_ satisfying (cf. (5.6))



2 _._ 13322 _. . ._ + 12 log 2
(5.7) 6 _>_




_−_ log 3 + 12 log 2 _−_ 175 _/_ 36 _−_ 12 log(2) [2(1] _[−][γ]_ [)] _[κ][−]_ [2] [(1] _[−][γ]_ [)][2]



_,_



_κ_ [2]



or _κ_ _∼_ 22 _._ 0724. This can be improved with a more involved choice of Ω. For example, consider the alternate

_≃_

choice _φ_ ( _z_ ) = _x_ ( _ψ_ ( _z_ )) with the lune contour [34, (A.1.1)] _ψ_ : _D_ (0 _,_ 1) _−→_ Ω [lune] _⊂_ _D_ (0 _,_ 2 _/_ 3) given explicitly by:











1 _−_ [2(5][4] _[ −]_ [6] _[ ·]_ [ 5][2][2][2][ + 2][4][)] _z_ + _z_ [2]
(5 [2] + 2 [2] ) [2]



= [14]

29 _[·][ z]_ [ +] _[ . . .]_





1 + _z −_




[2] - _−z,_ [2]

3 _[h]_ 5



_ψ_ ( _z_ ) = [2]



5




= [2] [(5][2][ + 2][2][)]

3 _[·]_ 2(5 [2] _−_ 2 [2] )



This leads to the estimate _κ <_ 19 _._ 7439 _<_ 20, where the analogue of (5.7) is



3 _._ 92881 _. . ._ + 12 log 2
6 _<_



(log 14 _−_ log 29) + 12 log 2 _−_ 175 _/_ 36 _−_ 12 log(2) [2(1] _[−][γ]_ [)] _[κ][−]_ [2] [(1] _[−][γ]_ [)][2]



_._



_κ_ [2]



We bound the value of the Bost–Charles integral above by the rearrangement integral [34, Prop 8.1.13] which is
easier to compute rigorously.


_Remark_ 5.3. As far as the qualitative irrationality in Theorem 5.2 is concerned, the proof of _ζ_ 2(5) _∈/_ **Q** neither
requires the full force of the holonomy bounds in [34], nor even of their precursors in [35]. Indeed, the proof goes
through (with the same _φ∞_ corresponding to Ω [circ] ) even after replacing the Bost–Charles integral term in the
numerator by sup **T** log _|φ|_, and _τ_ ( **b** ) by _τ_ = 5. The corresponding computation for (5.6) is:



max log _|φ_ ( _z_ ) _|_ + [�]
(5.8) 6 _≤_ _m ≤_



max log _|φ_ ( _z_ ) _|_ + [�] _p_ [log] _[ R][p]_

log _|φ_ _[′]_ (0) _|_ + [�] _p_ [log] _[ R][p][ −]_ _[τ]_



_p_ [log] _[ R][p]_ [log]

_p_ [log] _[ R][p][ −]_ _[τ]_ [=]



�(1 _/_ 5) [�] _n_ _[∞]_



_n_ =1 [(1 + (1] _[/]_ [5)] [)] + 12 log 2

= 5 _._ 52667 _. . . <_ 6 _._

_−_ log 3 + 12 log 2 _−_ 5



_n_ =1 [(1 + (1] _[/]_ [5)] _[n]_ [)][24][�]



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


We proved such bounds (together with the application to _ζ_ 2(5)) in 2020 (see [34, §15.7]), but we put the argument
aside in order to work towards the main theorems of [34]; we apologize for the delay! Quite recently, Lai, Sprang,
and Zudilin [50] have found a completely new proof of the irrationality of _ζ_ 2(5), more in the spirit of Apéry’s
original argument, by working with a differential equation with better convergence properties. The corresponding
local system in their case appears to have a genuinely different geometric origin, coming from a moduli space of
Calabi–Yau 3-folds rather than a symmetric power of the Picard–Fuchs equation of a modular curve. Neither of
these results, however, have any direct bearing on the (ir)rationality of the classical _ζ_ (5). [2]


**Acknowledgments.** As discussed in [34], our work on arithmetic holonomy bounds owes an obvious debt
to the mathematics of the Chudnovskys [37, 38], André [2], Bost [25], and Bost–Charles [26].


**References**


[1] K. Alladi and M. L. Robinson, _Legendre_ _polynomials_ _and_ _irrationality_, J. Reine Angew. Math., 318

(1980), pp. 137–155.


[2] Y. André, _G-Functions_ _and_ _Geometry_, no. E13 in Aspects of Mathematics, Friedr. Vieweg Sohn,

Braunschweig, 1989.


[3] Y. André, _Galois_ _theory,_ _motives_ _and_ _transcendental_ _numbers_, in Renormalization and Galois theories,

vol. 15 of IRMA Lect. Math. Theor. Phys., Eur. Math. Soc., Zürich, 2009, pp. 165–177.

_[√]_ 3

[4] A. Baker, _Rational_ _approximations_ _to_ 2 _and_ _other_ _algebraic_ _numbers_, Quart. J. Math. Oxford Ser. (2),

15 (1964), pp. 375–383.


2One may wonder why one can prove the irrationality of _ζ_ 2(5) _∈_ **Q** 2 but not the irrationality of _ζ_ (5) _∈_ **R** . We give a heuristic
explanation why the first problem is easier. Let _MT_ ( **Z** ) denote the Tannakian category of mixed Tate motives over **Z** . Associated
to _MT_ ( **Z** ) is a **Q** -algebra of real (fixed by complex conjugation) motivic periods _P_ [27]. The comparison theorem between Betti
cohomology and de Rham cohomology (over **C** ) induces a period map _P_ _→_ **R**, and Grothendieck’s period conjecture implies that
this map is injective [3]. A consequence of this conjecture is that the **Q** -algebra generated by _ζ_ (2) and the odd values _ζ_ (2 _k_ + 1)
for _k_ _≥_ 1 is free on these generators; equivalently, that these values are all transcendental and moreover algebraically independent.
What is perhaps surprising at first is that the _p_ -adic analogue of this story behaves somewhat differently [14, 45]. One of the most
basic manifestations of this difference is that the _p_ -adic comparison theorem naturally places the _p_ -adic analogue of 2 _πi_ as an element
in _B_ dR [+] [which maps to zero in] **[ C]** _[p]_ [.] [In particular, the only sensible definition of] _[ ζ][p]_ [(2)][ returns] _[ ζ][p]_ [(2) = 0][ ([63, Rem 3.7]).] [One nonetheless]

conjectures [64] that the **Q** -algebra **Q** ( _ζp_ (3) _, ζp_ (5) _, ζp_ (7) _, . . ._ ) is free (on the obvious generators). Let us consider how the vanishing
of _ζp_ (2) affects approaches to irrationality. The first step in any Apéry type scheme is to produce a motivic local system where the
corresponding _L_ -value arises as a period. One issue, when trying to construct such local systems is that various periods get “mixed”
together and it is hard to separate the period one is particularly interested in. (One interesting discussion of these issues from a
geometric point of view can be found in [28].) The point is now that, _p_ -adically, the vanishing of _ζp_ (2) makes it easier to realize the odd
zeta values on their own. Relevantly for us, the construction in [33] directly generalizes to produce an ODE over **P** [1] ∖ _{_ 0 _, −_ 1 _/_ 2 [6] _, ∞}_
associated to _ζ_ 2(2 _k_ + 1) for any _k_ ; we know of no simple analogous construction for _ζ_ (2 _k_ + 1) _∈_ **R** . As another example; the ODE
for the 2-adic Catalan’s constant in [33] has the form _LF_ = 0 over **P** [1] ∖ _{_ 0 _, −_ 1 _/_ 2 [4] _, ∞}_ where




_[d]_ [2]
_L_ = _x_ (1 + 16 _x_ ) [2]



_dx_ _[−]_ [4] _[.]_




_[d]_ _[d]_

_dx_ [2] [+ (1 + 16] _[x]_ [)][2]



Up to scaling this is a hypergeometric equation which one can solve explicitly, namely, with:




- 1 _/_ 2 1 _/_ 2
; _−_ 16 _x_
1




_,_ _C_ ( _x_ ) = (1 + 16 _x_ ) [1] _[/]_ [2] _·_ 2 _F_ 1




- 1 _/_ 2 1 _/_ 2
; 1 + 16 _x_
1




_._



(5.9) _A_ ( _x_ ) = (1 + 16 _x_ ) [1] _[/]_ [2] _·_ 2 _F_ 1



The holomorphic solution _B_ ( _x_ ) _∈_ **Q** _x_ to the non-homogenous equation _LF_ = 1+16 _x_ with _B_ (0) = 0 and _B_ _[′]_ (0) = 1 is of denominator
type _τ_ = [1 _,_ 2 _, . . ., n_ ] [2] . Another solution� - to this equation _LF_ = 1 + 16 _x_ is given explicitly by



_D_ ( _x_ ) = _−_ [1 + 16] _[x]_ _·_ 3 _F_ 2

4




- 1 1 1 _._
3 _/_ 2 3 _/_ 2 [; 1 + 16] _[x]_



Over the real numbers, _D_ ( _x_ ) is singular at _x_ = 0, and we have the equality




_[G]_

2 _[·][ A]_ [(] _[x]_ [)] _[ −]_ _[π]_ 16 [2]



(5.10) _D_ ( _x_ ) = _B_ ( _x_ ) _−_ _[G]_



16 _[·][ C]_ [(] _[x]_ [)] _[,]_



where _G_ _∈_ **R** is now the usual Catalan’s constant. In contrast, 2-adically, we see that _D_ ( _x_ ) converges for _|_ 1 + 16 _x|_ 2 _<_ 2 [4], or
for _|x|_ 2 _<_ 2 [8], and so it is certainly regular at _x_ = 0. Now the 2-adic avatar of (5.10) simplifies to the formula



(5.11) _D_ ( _x_ ) = _B_ ( _x_ ) _−_ _[G]_ [2]



2 _[·][ A]_ [(] _[x]_ [)] _[,]_



in which _G_ 2 _∈_ **Q** 2 is the 2-adic Catalan constant. Thus (5.11) realizes _G_ 2 as an Apéry limit. The key point is now that (5.10) is
precisely the “same” equation as (5.11) as long as we interpret the 2-adic meaning of (2 _πi_ ) [2] to be zero, but Apéry’s method only
allows one to deduce that _G_ 2 _∈_ **Q** 2 ∖ **Q**, but not that _G ∈_ **R** ∖ **Q** . That said, while this is an argument to explain why the _p_ -adic zeta
values of small weight should be easier to study than their Archimedean counterparts, there is also the contrasting remark that we
can’t as yet even rule out the possibility that _ζp_ (3) = 0 for all sufficiently large _p_, let alone prove that all those values are irrational.



Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


[5] A. Baker, _A_ _sharpening_ _of_ _the_ _bounds_ _for_ _linear_ _forms_ _in_ _logarithms_, Acta Arith., 21 (1972), pp. 117–129.


[6] A. Baker, _Recent_ _advances_ _in_ _transcendence_ _theory_, Trudy Mat. Inst. Steklov., 132 (1973), pp. 67–69, 264.


[7] A. Baker, _A_ _sharpening_ _of_ _the_ _bounds_ _for_ _linear_ _forms_ _in_ _logarithms._ _II_, Acta Arith., 24 (1973), pp. 33–36.


[8] A. Baker, _Transcendental_ _number_ _theory_, Cambridge Mathematical Library, Cambridge University Press,

Cambridge, 2022. With an introduction by David Masser, Reprint of the 1975 original.


[9] A. Baker and G. Wüstholz, _Logarithmic_ _forms_ _and_ _group_ _varieties_, J. Reine Angew. Math., 442 (1993),

pp. 19–62.


[10] A. Baker and G. Wüstholz, _Logarithmic_ _forms_ _and_ _Diophantine_ _geometry_, vol. 9 of New Mathematical

Monographs, Cambridge University Press, Cambridge, 2007.


[11] M. A. Bennett, _Effective_ _measures_ _of_ _irrationality_ _for_ _certain_ _algebraic_ _numbers_, J. Austral. Math. Soc.

Ser. A, 62 (1997), pp. 329–344.


[12] M. A. Bennett, _Rational_ _approximation_ _to_ _algebraic_ _numbers_ _of_ _small_ _height:_ _the_ _Diophantine_ _equation_

_|ax_ _[n]_ _−_ _by_ _[n]_ _|_ = 1, J. Reine Angew. Math., 535 (2001), pp. 1–49.


[13] M. A. Bennett and B. M. M. de Weger, _On_ _the_ _Diophantine_ _equation_ _|ax_ _[n]_ _−_ _by_ _[n]_ _|_ = 1, Math. Comp.,

67 (1998), pp. 413–438.


[14] A. Besser, P. Buckingham, R. de Jeu, and X.-F. Roblot, _On_ _the_ _p-adic_ _Beilinson_ _conjecture_ _for_

_number_ _fields_, Pure Appl. Math. Q., 5 (2009), pp. 375–434.


[15] F. Beukers, _Irrationality_ _proofs_ _using_ _modular_ _forms_, 1987. Journées arithmétiques (Besançon, 1985).


[16] Y. Bilu and Y. Bugeaud, _Démonstration_ _du_ _théorème_ _de_ _Baker–Feldman_ _via_ _les_ _formes_ _linéaires_ _en_ _deux_

_logarithmes_, J. Théor. Nombres Bordeaux, 12 (2000), pp. 13–23.


[17] E. Bombieri, _Effective_ _Diophantine_ _approximation_ _on_ **G** _m_, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 20

(1993), pp. 61–89.


[18] E. Bombieri, _The_ _equivariant_ _Thue–Siegel_ _method_, in Arithmetic geometry (Cortona, 1994), vol. XXXVII

of Sympos. Math., Cambridge Univ. Press, Cambridge, 1997, pp. 70–86.


[19] E. Bombieri, _Diophantine_ _equations_ _in_ _low_ _dimension_, Atti Accad. Naz. Lincei Cl. Sci. Fis. Mat. Natur.

Rend. Lincei (9) Mat. Appl., (2000), pp. 11–29. Mathematics towards the third millennium (Rome, 1999).


[20] E. Bombieri, _Forty_ _years_ _of_ _effective_ _results_ _in_ _Diophantine_ _theory_, in A panorama of number theory or the

view from Baker’s garden (Zürich, 1999), Cambridge Univ. Press, Cambridge, 2002, pp. 194–213.


[21] E. Bombieri and P. B. Cohen, _Effective_ _Diophantine_ _approximation_ _on_ **G** _m._ _II_, Ann. Scuola Norm. Sup.

Pisa Cl. Sci. (4), 24 (1997), pp. 205–225.


[22] E. Bombieri and P. B. Cohen, _An elementary approach to effective Diophantine approximation on_ **G** _m_, in

Number theory and algebraic geometry, vol. 303 of London Math. Soc. Lecture Note Ser., Cambridge Univ.
Press, Cambridge, 2003, pp. 41–62.


[23] E. Bombieri and W. Gubler, _Heights_ _in_ _Diophantine_ _Geometry_, no. 4 in Cambridge New Mathematical

Monographs, Cambridge University Press, 2006.


[24] E. Bombieri, A. J. Van der Poorten, and J. D. Vaaler, _Effective_ _measures_ _of_ _irrationality_ _for_ _cubic_

_extensions_ _of_ _number_ _fields_, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 23 (1996), pp. 211–248.


[25] J.-B. Bost, _Algebraic_ _leaves_ _of_ _algebraic_ _foliations_ _over_ _number_ _fields_, Publ. Math. Inst. Hautes Études Sci.,

(2001), pp. 161–221.


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


[26] J.-B. Bost and F. Charles, _Quasi-projective_ _and_ _formal-analytic_ _arithmetic_ _surfaces_, 2022.
arXiv:2206.14242v2.


[27] F. Brown, _Notes_ _on_ _motivic_ _periods_, Commun. Number Theory Phys., 11 (2017), pp. 557–655.


[28] F. Brown and W. Zudilin, _On_ _cellular_ _rational_ _approximations_ _to_ _ζ_ (5), 2022. arXiv:2210.03391v2.


[29] Y. Bugeaud, _Bornes effectives pour les solutions des équations en S-unités et des équations de Thue–Mahler_,

J. Number Theory, 71 (1998), pp. 227–244.


[30] Y. Bugeaud, _Linear_ _Forms_ _in_ _Logarithms_ _and_ _Applications_, vol. 28 of IRMA Lectures in Mathematics and

Theoretical Physics, European Mathematical Society (EMS), Zürich, 2018.


[31] Y. Bugeaud and M. Laurent, _Minoration_ _effective_ _de_ _la_ _distance_ _p-adique_ _entre_ _puissances_ _de_ _nombres_

_algébriques_, J. Number Theory, 61 (1996), pp. 311–342.


[32] K. Buzzard, _Analytic continuation of overconvergent eigenforms_, J. Amer. Math. Soc., 16 (2003), pp. 29–55.


[33] F. Calegari, _Irrationality_ _of_ _certain_ _p-adic_ _periods_ _for small p_, Int. Math. Res. Not., (2005), pp. 1235–1249.


[34] F. Calegari, V. Dimitrov, and Y. Tang, _The_ _linear_ _independence_ _of_ 1 _,_ _ζ_ (2) _,_ _and_ _L_ (2 _, χ−_ 3), 2024.

arXiv:2408.15403.


[35] F. Calegari, V. Dimitrov, and Y. Tang, _The_ _unbounded_ _denominators_ _conjecture_, J. Amer. Math. Soc.,

38 (2025), pp. 627–702.


[36] K. C. Chim, _Lower bounds for linear forms in two p-adic logarithms_, J. Number Theory, 266 (2025), pp. 295–

349.


[37] D. V. Chudnovsky and G. V. Chudnovsky, _Applications_ _of_ _Padé_ _approximations_ _to_ _the_ _Grothendieck_

_conjecture on linear differential equations_, in Number theory (New York, 1983–84), vol. 1135 of Lecture Notes
in Math., Springer, Berlin, 1985, pp. 52–100.


[38] G. V. Chudnovsky, _On_ _the_ _method_ _of_ _Thue–Siegel_, Ann. of Math. (2), 117 (1983), pp. 325–382.


[39] P. B. Cohen, _Perspectives_ _de_ _l’approximation_ _diophantienne_ _et_ _de_ _la_ _transcendance_, 2003. Rankin memorial

issues.


[40] R. Coleman and B. Mazur, _The_ _eigencurve_, in Galois representations in arithmetic algebraic geometry

(Durham, 1996), vol. 254 of London Math. Soc. Lecture Note Ser., CUP, Cambridge, 1998, pp. 1–113.


[41] P. Deligne, _Intégration_ _sur_ _un_ _cycle_ _évanescent_, Invent. Math., 76 (1984), pp. 129–143.


[42] J.-H. Evertse and K. Győry, _Unit equations in Diophantine number theory_, vol. 146 of Cambridge Studies

in Advanced Mathematics, Cambridge University Press, Cambridge, 2015.


[43] N. I. Feldman, _An_ _effective_ _power_ _sharpening_ _of_ _a_ _theorem_ _of_ _Liouville_, Izv. Akad. Nauk SSSR Ser. Mat.,

35 (1971), pp. 973–990.


[44] H. Furstenberg, _Algebraic_ _functions_ _over_ _finite_ _fields_, J. Algebra, 7 (1967), pp. 271–277.


[45] H. Furusho, _p-adic_ _multiple_ _zeta_ _values._ _I._ _p-adic_ _multiple_ _polylogarithms_ _and_ _the_ _p-adic_ _KZ_ _equation_,

Invent. Math., 155 (2004), pp. 253–286.


[46] N. Gouillon, _Explicit_ _lower_ _bounds_ _for_ _linear_ _forms_ _in_ _two_ _logarithms_, J. Théor. Nombres Bordeaux, 18

(2006), pp. 125–146.


[47] K. Iwasawa, _Lectures_ _on_ _p-adic_ _L-functions_, Annals of Mathematics Studies, No. 74, Princeton University

Press, Princeton, NJ; University of Tokyo Press, Tokyo, 1972.


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


[48] C. G. J. Jacobi, _Untersuchungen_ _über_ _die_ _Differentialgleichung_ _der_ _hypergeometrischen_ _Reihe_, J. Reine

Angew. Math., 56 (1859), pp. 149–165.


[49] M. Kontsevich and D. Zagier, _Periods_, in Mathematics unlimited—2001 and beyond, Springer, Berlin,

2001, pp. 771–808.


[50] L. Lai, J. Sprang, and W. Zudilin, _A_ _note_ _on_ _the_ _irrationality_ _of_ _ζ_ 2(5), 2025. arXiv:2505.05005.


[51] M. Laurent, _Linear_ _forms_ _in_ _two_ _logarithms_ _and_ _interpolation_ _determinants_, Acta Arith., 66 (1994),

pp. 181–199.


[52] M. Laurent, M. Mignotte, and Y. Nesterenko, _Formes_ _linéaires_ _en_ _deux_ _logarithmes_ _et_ _déterminants_

_d’interpolation_, J. Number Theory, 55 (1995), pp. 285–321.


[53] K. Mahler, _Ein_ _Beweis_ _des_ _Thue–Siegelschen_ _Satzes_ _über_ _die_ _Approximation_ _algebraischer_ _Zahlen_ _für_

_binomische_ _Gleichungen_, Math. Ann., 105 (1931), pp. 267–276.


[54] A. N. Parshin and I. R. Shafarevich, _Number_ _theory._ _IV_, vol. 44 of Encyclopaedia of Mathematical

Sciences, Springer-Verlag, Berlin, 1998. Transcendental Numbers, _by_ _Naum_ _I._ _Fel’dman_ _and_ _Yuri_ _V._
_Nesterenko_, Translation by N. Koblitz.


[55] J.-P. Serre, _Quelques_ _propriétés_ _des_ _groupes_ _algébriques_ _commutatifs_, Astérisque, 69–70 (1979), pp. 191–

202.


[56] C. L. Siegel, _Approximation_ _algebraischer_ _Zahlen_, Math. Z., 10 (1921), pp. 173–213.


[57] C. L. Siegel, _Die_ _Gleichung_ _ax_ _[n]_ _−_ _by_ _[n]_ = _c_, Math. Ann., 114 (1937), pp. 57–68.


[58] H. M. Stark, _Further_ _advances_ _in_ _the_ _theory_ _of_ _linear_ _forms_ _in_ _logarithms_, in Diophantine approximation

and its applications (Proc. Conf., Washington, D.C., 1972), Academic Press, 1973, pp. 255–293.


[59] A. van der Poorten, _A_ _proof_ _that_ _Euler_ _missed. . .Apéry’s_ _proof_ _of_ _the_ _irrationality_ _of_ _ζ_ (3), Math.

Intelligencer, 1 (1978/79), pp. 195–203. An informal report.


[60] C. Viola, _On_ _Dyson’s_ _lemma_, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 12 (1985), pp. 105–135.


[61] M. Waldschmidt, _Minorations_ _de_ _combinaisons_ _linéaires_ _de_ _logarithmes_ _de_ _nombres_ _algébriques_, Canad. J.

Math., 45 (1993), pp. 176–224.


[62] M. Waldschmidt, _Diophantine_ _approximation_ _on_ _linear_ _algebraic_ _groups:_ _Transcendence_ _properties_ _of_

_the_ _exponential_ _function_ _in_ _several_ _variables_, vol. 326 of Grundlehren der mathematischen Wissenschaften,
Springer-Verlag, Berlin, 2000.


[63] G. Yamashita, _Bounds_ _for_ _the_ _dimensions_ _of_ _p-adic_ _multiple_ _L-value_ _spaces_, Doc. Math., (2010), pp. 687–

723.


[64] G. Yamashita, _p-adic_ _multiple_ _zeta_ _values,_ _p-adic_ _multiple_ _L-values,_ _and_ _motivic_ _Galois_ _groups_, in Galois
Teichmüller theory and arithmetic geometry, vol. 63 of Adv. Stud. Pure Math., Math. Soc. Japan, Tokyo,
2012, pp. 629–658.


[65] K. Yu, _Linear_ _forms_ _in_ _p-adic_ _logarithms._ _II_, Compositio Math., 74 (1990), pp. 15–113.


[66] K. Yu, _p-adic_ _logarithmic_ _forms_ _and_ _group_ _varieties._ _I_, J. Reine Angew. Math., 502 (1998), pp. 29–92.


[67] K. Yu, _p-adic_ _logarithmic_ _forms_ _and_ _group_ _varieties._ _II_, Acta Arith., 89 (1999), pp. 337–378.


[68] K. Yu, _p-adic_ _logarithmic_ _forms_ _and_ _group_ _varieties._ _III_, Forum Math., 19 (2007), pp. 187–280.


[69] U. Zannier, ed., _On_ _some_ _applications_ _of_ _Diophantine_ _approximations_, vol. 2 of Quaderni/Monographs,

Edizioni della Normale, Pisa, 2014. A translation of Carl Ludwig Siegel’s “Über einige Anwendungen
diophantischer Approximationen” by Clemens Fuchs, With a commentary and the article “Integral points
on curves: Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier.


Copyright © 2026 by SIAM
Unauthorized reproduction of this article is prohibited


