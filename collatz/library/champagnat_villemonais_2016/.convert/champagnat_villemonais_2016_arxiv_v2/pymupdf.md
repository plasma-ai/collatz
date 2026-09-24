## Exponential convergence to quasi-stationary distribution and Q -process

Nicolas Champagnat [1] _[,]_ [2], Denis Villemonais [1] _[,]_ [2]


December 25, 2014


**Abstract**


For general, almost surely absorbed Markov processes, we obtain
necessary and sufficient conditions for exponential convergence to a
unique quasi-stationary distribution in the total variation norm. These
conditions also ensure the existence and exponential ergodicity of the
_Q_ -process (the process conditioned to never be absorbed). We apply these results to one-dimensional birth and death processes with
catastrophes, multi-dimensional birth and death processes, infinitedimensional population models with Brownian mutations and neutron
transport dynamics absorbed at the boundary of a bounded domain.


_Keywords:_ process with absorption; quasi-stationary distribution; _Q_ -process;
Dobrushin’s ergodicity coefficient; uniform mixing property; birth and death
process; neutron transport process.


_2010_ _Mathematics_ _Subject_ _Classification._ Primary: 60J25; 37A25; 60B10;
60F99. Secondary: 60J80; 60G10; 92D25.

### **1 Introduction**


Let (Ω _,_ ( _Ft_ ) _t≥_ 0 _,_ ( _Xt_ ) _t≥_ 0 _,_ ( _Pt_ ) _t≥_ 0 _,_ (P _x_ ) _x∈E∪{∂}_ ) be a time homogeneous Markov
process with state space _E_ _∪{∂}_ [31, Definition III.1.1], where ( _E, E_ ) is a
measurable space and _∂_ _∈_ _E_ . We recall that P _x_ ( _X_ 0 = _x_ ) = 1, _Pt_ is the transition function of the process satisfying the usual measurability assumptions
and Chapman-Kolmogorov equation. The family ( _Pt_ ) _t≥_ 0 defines a semigroup of operators on the set _B_ ( _E_ _∪{∂}_ ) of bounded Borel functions on


1Universit´e de Lorraine, IECN, Campus Scientifique, B.P. 70239, Vandœuvre-l`es-Nancy
Cedex, F-54506, France

2Inria, TOSCA team, Villers-l`es-Nancy, F-54600, France.
E-mail: Nicolas.Champagnat@inria.fr, Denis.Villemonais@univ-lorraine.fr


1


_E ∪_ _∂_ endowed with the uniform norm. We will also denote by _p_ ( _x_ ; _t, dy_ ) its
transition kernel, _i.e._ _Ptf_ ( _x_ ) = - _E∪{∂}_ _[f]_ [(] _[y]_ [)] _[p]_ [(] _[x]_ [;] _[ t, dy]_ [) for all] _[ f]_ _[∈B]_ [(] _[E][ ∪{][∂][}]_ [).]

For all probability measure _µ_ on _E ∪{∂}_, we will use the notation



P _µ_ ( _·_ ) :=






_E∪{∂}_



P _x_ ( _·_ ) _µ_ ( _dx_ ) _._



We shall denote by E _x_ (resp. E _µ_ ) the expectation corresponding to P _x_ (resp.
P _µ_ ).

We consider a Markov processes absorbed at _∂_ . More precisely, we assume that _Xs_ = _∂_ implies _Xt_ = _∂_ for all _t ≥_ _s_ . This implies that


_τ∂_ := inf _{t ≥_ 0 _, Xt_ = _∂}_


is a stopping time. We also assume that _τ∂_ _<_ _∞_ P _x_ -a.s. for all _x_ _∈_ _E_ and
for all _t ≥_ 0 and _∀x ∈_ _E_, P _x_ ( _t < τ∂_ ) _>_ 0.

Our first goal is to prove that Assumption (A) below is a necessary and
sufficient criterion for the existence of a unique quasi-limiting distribution
_α_ on _E_ for the process ( _Xt, t_ _≥_ 0), i.e. a probability measure _α_ such that
for all probability measure _µ_ on _E_ and all _A ∈E_,


lim _[∈]_ _[A][ |][ t < τ][∂]_ [) =] _[ α]_ [(] _[A]_ [)] _[,]_ (1.1)
_t→_ + _∞_ [P] _[µ]_ [(] _[X][t]_


where, in addition, the convergence is exponential and uniform with respect
to _µ_ and _A_ . In particular, _α_ is also the unique _quasi-stationary_ _distribu-_
_tion_ [28], i.e. the unique probability measure _α_ such that P _α_ ( _Xt_ _∈·_ _|_ _t_ _<_
_τ∂_ ) = _α_ ( _·_ ) for all _t ≥_ 0.


**Assumption** **(A)** There exists a probability measure _ν_ on _E_ such that


(A1) there exists _t_ 0 _, c_ 1 _>_ 0 such that for all _x ∈_ _E_,


P _x_ ( _Xt_ 0 _∈· | t_ 0 _< τ∂_ ) _≥_ _c_ 1 _ν_ ( _·_ );


(A2) there exists _c_ 2 _>_ 0 such that for all _x ∈_ _E_ and _t ≥_ 0,


P _ν_ ( _t < τ∂_ ) _≥_ _c_ 2P _x_ ( _t < τ∂_ ) _._


**Theorem** **1.1.** _Assumption_ _(A)_ _implies_ _the_ _existence_ _of_ _a_ _probability_ _mea-_
_sure_ _α_ _on_ _E_ _such_ _that,_ _for_ _any_ _initial_ _distribution_ _µ,_

_∥_ P _µ_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α_ ( _·_ ) _∥TV_ _≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][t/t]_ [0] _[⌋]_ _,_ (1.2)


_where_ _⌊·⌋_ _is_ _the_ _integer_ _part_ _function_ _and_ _∥·∥TV_ _is_ _the_ _total_ _variation_ _norm._

_Conversely, if there is uniform exponential convergence for the total vari-_
_ation_ _norm_ _in_ (1.1) _,_ _then_ _Assumption_ _(A)_ _holds_ _true._


2


Stronger versions of this theorem and of the other results presented in
the introduction will be given in the next sections.

The quasi-stationary distribution describes the distribution of the process on the event of non-absorption. It is well known (see [28]) that when
_α_ is a quasi-stationary distribution, there exists _λ_ 0 _>_ 0 such that, for all
_t ≥_ 0,


P _α_ ( _t < τ∂_ ) = _e_ _[−][λ]_ [0] _[t]_ _._ (1.3)


The following proposition characterizes the limiting behaviour of the absorption probability for other initial distributions.


**Proposition** **1.2.** _There_ _exists_ _a_ _non-negative_ _function_ _η_ _on_ _E ∪{∂},_ _pos-_
_itive_ _on_ _E_ _and_ _vanishing_ _on_ _∂,_ _such_ _that_


_µ_ ( _η_ ) = lim

_t→∞_ _[e][λ]_ [0] _[t]_ [P] _[µ]_ [(] _[t < τ][∂]_ [)] _[,]_


_where_ _the_ _convergence_ _is_ _uniform_ _on_ _the_ _set_ _of_ _probability_ _measures_ _µ_ _on_ _E._


Our second goal is to study consequences of Assumption (A) on the
behavior of the process _X_ conditioned to never be absorbed, usually referred
to as the _Q_ -process (see [1] in discrete time and for example [5] in continuous
time).


**Theorem** **1.3.** _Assumption_ _(A)_ _implies_ _that_ _the_ _family_ (Q _x_ ) _x∈E_ _of_ _proba-_
_bility_ _measures_ _on_ Ω _defined_ _by_


Q _x_ ( _A_ ) = lim _[∀][A][ ∈F][s][,]_ _[∀][s][ ≥]_ [0] _[,]_
_t→_ + _∞_ [P] _[x]_ [(] _[A][ |][ t < τ][∂]_ [)] _[,]_


_is_ _well_ _defined_ _and_ _the_ _process_ (Ω _,_ ( _Ft_ ) _t≥_ 0 _,_ ( _Xt_ ) _t≥_ 0 _,_ (Q _x_ ) _x∈E_ ) _is_ _an_ _E-valued_
_homogeneous_ _Markov_ _process._ _In_ _addition,_ _this_ _process_ _admits_ _the_ _unique_
_invariant_ _distribution_


_η_ ( _x_ ) _α_ ( _dx_ )
_β_ ( _dx_ ) =           _E_ _[η]_ [(] _[y]_ [)] _[α]_ [(] _[dy]_ [)]


_and,_ _for_ _any_ _x ∈_ _E,_


_∥_ Q _x_ ( _Xt_ _∈·_ ) _−_ _β∥TV_ _≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][t/t]_ [0] _[⌋]_ _._


The study of quasi-stationary distributions goes back to [38] for branching processes and [12, 33, 13] for Markov chains in finite or denumerable
state spaces, satisfying irreducibility assumptions. In these works, the existence and the convergence to a quasi-stationary distribution are proved using


3


spectral properties of the generator of the absorbed Markov process. This is
also the case for most further works. For example, a extensively developed
tool to study birth and death processes is based on orthogonal polynomials
techniques of [23], applied to quasi-stationary distributions in [22, 6, 34]. For
diffusion processes, we can refer to [30] and more recently [4, 5, 26], all based
on the spectral decomposition of the generator. Most of these works only
study one-dimensional processes, whose reversibility helps for the spectral
decomposition. Processes in higher dimensions were studied either assuming
self-adjoint generator in [5], or using abstract criteria from spectral theory
like in [30, 10] (the second one in infinite dimension). Other formulations in
terms of abstract spectral theoretical criteria were also studied in [24]. The
reader can refer to [28, 11, 36] for introductory presentations of the topic.

Most of the previously cited works do not provide convergence results
nor estimates on the speed of convergence. The articles studying these
questions either assume abstract conditions which are very difficult to check
in practice [33, 24], or prove exponential convergence for very weak norms [4,
5, 26].
More probabilistic methods were also developed. The older reference is
based on a renewal technique [21] and proves the existence and convergence
to a quasi-stationary distribution for discrete processes for which Assumption (A1) is not satisfied. More recently, one-dimensional birth and death
processes with a unique quasi-stationary distribution have been shown to
satisfy (1.1) with uniform convergence in total variation [27]. Convergence
in total variation for processes in discrete state space satisfying strong mixing conditions was obtained in [9] using Fleming-Viot particle systems whose
empirical distribution approximates conditional distributions [37]. Sufficient
conditions for exponential convergence of conditioned systems in discrete
time can be found in [15] with applications of discrete generation particle
techniques in signal processing, statistical machine learning, and quantum
physics. We also refer the reader to [16, 17, 18] for approximations techniques of non absorbed trajectories in terms of genealogical trees.

In this work, we obtain in Section 2 necessary and sufficient conditions
for exponential convergence to a unique quasi-stationary distribution for
general (virtually any) Markov processes (we state a stronger form of Theorem 1.1). We also obtain spectral properties of the infinitesimal generator
as a corollary of our main result. Our non-spectral approach and results
fundamentally differ from all the previously cited references, except [27, 9]
which only focus on very specific cases. In Section 3, we show, using penalisation techniques [32], that the same conditions are sufficient to prove the
existence of the _Q_ -process and its exponential ergodicity, uniformly in total


4


variation. This is the first general result showing the link between quasistationary distributions and _Q_ -processes, since we actually prove that, for
general Markov processes, the uniform exponential convergence to a quasistationary distribution implies the existence and ergodicity of the _Q_ -process.

Section 4 is devoted to applications of the previous results to specific examples of processes. Our goal is not to obtain the most general criteria, but
to show how Assumption (A) can be checked in different practical situations.
We first obtain necessary and sufficient conditions for one-dimensional birth
and death processes with catastrophe in Section 4.1.1. We show next how
the method of the proof can be extended to treat several multi-dimensional
examples in Section 4.1.2. One of these examples is infinite-dimensional
(as in [10]) and assumes Brownian mutations in a continuous type space.
Our last example is the neutron transport process in a bounded domain,
absorbed at the boundary (Section 4.2). This example belongs to the class
of piecewise-deterministic Markov processes, for which up to our knowledge
no results on quasi-stationary distributions are known. In this case, the
absorption rate is unbounded, in the sense that the absorption time cannot be stochastically dominated by an exponential random variable with
constant parameter. Other examples of Markov processes with unbounded
absorption rate can be studied thanks to Theorem 2.1. For example, the
study of diffusion processes on R [+] absorbed at 0, or on R _[d]_ [,] [absorbed] [at] [0]



study of diffusion processes on R absorbed at 0, or on R+ [,] [absorbed] [at] [0]

or R _[d]_ _[\]_ [ (][R] _[∗]_ [)] _[d]_ [is] [relevant] [for] [population] [dynamics] [(see] [for] [example] [[4,] [5])]



or R _[d]_ + _[\]_ [ (][R] + _[∗]_ [)] _[d]_ [is] [relevant] [for] [population] [dynamics] [(see] [for] [example] [[4,] [5])]

and is studied in [8]. More generally, the great diversity of applications of
the very similar probabilistic criterion for processes without absorption (see
all the works building on [29]) indicates the wide range of applications and
extensions of our criteria that can be expected.

The paper ends with the proof of the main results of Section 2 and 3 in
Sections 5 and 6.

### **2 Existence and uniqueness of a quasi-stationary** **distribution**


**2.1** **Assumptions**


We begin with some comments on Assumption (A).

When _E_ is a Polish space, Assumption (A1) implies that _Xt_ comes back
fast in compact sets from any initial conditions. Indeed, there exists a
compact set _K_ of _E_ such that _ν_ ( _K_ ) _>_ 0 and therefore, inf _x∈E_ P _x_ ( _τK∪{∂}_ _<_
_t_ 0) _>_ 0, where _τK∪{∂}_ is the first hitting time of _K_ _∪{∂}_ by _Xt_ . When


5




_[d]_

+ _[\]_ [ (][R] _[∗]_


_E_ = (0 _,_ + _∞_ ) or N and _∂_ = 0, this is implied by the fact that the process _X_
_comes_ _down_ _from_ _infinity_ [4] (see Section 4.1 for the discrete case).

Assumption (A2) means that the highest non-absorption probability
among all initial points in _E_ has the same order of magnitude as the nonabsorption probability starting from distribution _ν_ . Note also that (A2)
holds true when, for some _A ∈E_ such that _ν_ ( _A_ ) _>_ 0 and some _c_ _[′]_ 2 _[>]_ [ 0,]



_y_ inf _∈A_ [P] _[y]_ [ (] _[t < τ][∂]_ [)] _[ ≥]_ _[c]_ 2 _[′]_ _x_ [sup] _∈E_



P _x_ ( _t < τ∂_ ) _._



We now introduce the apparently weaker assumption (A’) and the stronger
assumption (A”), proved to be equivalent in Theorem 2.1 below.


**Assumption (A’)** There exists a family of probability measures ( _νx_ 1 _,x_ 2) _x_ 1 _,x_ 2 _∈E_
on _E_ such that,


(A1 _[′]_ ) there exists _t_ 0 _, c_ 1 _>_ 0 such that, for all _x_ 1 _, x_ 2 _∈_ _E_,


P _xi_ ( _Xt_ 0 _∈· | t_ 0 _< τ∂_ ) _≥_ _c_ 1 _νx_ 1 _,x_ 2( _·_ ) for _i_ = 1 _,_ 2;


(A2 _[′]_ ) there exist a constant _c_ 2 _>_ 0 such that for all _x_ 1 _, x_ 2 _∈_ _E_ and _t ≥_ 0,



P _νx_ 1 _,x_ 2 ( _t < τ∂_ ) _≥_ _c_ 2 sup

_x∈E_



P _x_ ( _t < τ∂_ ) _._



**Assumption** **(A”)** Assumption (A1) is satisfied and


(A2 _[′′]_ ) for any probability measure _µ_ on _E_, the constant _c_ 2( _µ_ ) defined by



_c_ 2( _µ_ ) := inf
_t≥_ 0 _, ρ∈M_ 1( _E_ )



P _µ_ ( _t < τ∂_ )
P _ρ_ ( _t < τ∂_ )



is positive, where _M_ 1( _E_ ) is the set of probability measures on _E_ .


**2.2** **Results**


The next result is a detailed version of Theorem 1.1.


**Theorem** **2.1.** _The_ _following_ _conditions_ (i)–(vi) _are_ _equivalent._


(i) _Assumption_ (A) _._


(ii) _Assumption_ (A’) _._


(iii) _Assumption_ (A”) _._


6


(iv) _There_ _exist_ _a_ _probability_ _measure_ _α_ _on_ _E_ _and_ _two_ _constants_ _C, γ_ _>_ 0

_such_ _that,_ _for_ _all_ _initial_ _distribution_ _µ_ _on_ _E,_


_∥_ P _µ_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α_ ( _·_ ) _∥TV_ _≤_ _Ce_ _[−][γt]_ _,_ _∀t ≥_ 0 _._ (2.1)


(v) _There_ _exist_ _a_ _probability_ _measure_ _α_ _on_ _E_ _and_ _two_ _constants_ _C, γ_ _>_ 0

_such_ _that,_ _for_ _all_ _x ∈_ _E,_


_∥_ P _x_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α_ ( _·_ ) _∥TV_ _≤_ _Ce_ _[−][γt]_ _,_ _∀t ≥_ 0 _._


(vi) _There_ _exists_ _a_ _probability_ _measure_ _α_ _on_ _E_ _such_ _that_




- _∞_

sup
0 _x∈E_



_∥_ P _x_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α_ ( _·_ ) _∥TV_ _dt < ∞._ (2.2)



_In_ _this_ _case,_ _α_ _is_ _the_ _unique_ _quasi-stationary_ _distribution_ _for_ _the_ _process._
_In_ _addition,_ _if_ _Assumption_ _(A’)_ _is_ _satisfied,_ _then_ (iv) _holds_ _with_ _the_ _explicit_
_bound_


_∥_ P _µ_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α_ ( _·_ ) _∥TV_ _≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][t/t]_ [0] _[⌋]_ _._ (2.3)


This result and the others of this section are proved in Section 5.

One can expect that the constant _C_ in (iv) might depend on _µ_ proportionally to _∥µ −_ _α∥TV_ . This is indeed the case, but with a constant of
proportionality depending on _c_ 2( _µ_ ), defined in Assumption (A2”), as shown
by the following result.


**Corollary** **2.2.** _Hypotheses_ _(i–vi)_ _imply_ _that,_ _for_ _all_ _probability_ _measures_
_µ_ 1 _, µ_ 2 _on_ _E,_ _and_ _for_ _all_ _t >_ 0 _,_

_∥_ P _µ_ 1( _Xt_ _∈· | t < τ∂_ ) _−_ P _µ_ 2( _Xt_ _∈· | t < τ∂_ ) _∥TV_ _≤_ _c_ [(1] 2( _[ −]_ _µ_ 1 _[c]_ ) [1] _∧_ _[c]_ [2] _c_ [)] 2 _[⌊]_ ( _[t/t]_ _µ_ [0] 2 _[⌋]_ ) _[∥][µ]_ [1] _[ −]_ _[µ]_ [2] _[∥][TV][ .]_


_Remark_ 1 _._ It immediately follows from (1.3) and (A”) that



_e_ _[−][λ]_ [0] _[t]_ _≤_ sup P _ρ_ ( _t < τ∂_ ) _≤_ _[e][−][λ]_ [0] _[t]_ (2.4)
_ρ∈M_ 1( _E_ ) _c_ 2( _α_ ) _[.]_



In the proof of Theorem 2.1, we actually prove that one can take



Ç



å



_c_ 2( _α_ ) = sup

_s>_ 0



exp



_−λ_ 0 _s −_ _[Ce]_ [(] _[λ]_ [0] _[−][γ]_ [)] _[s]_



1 _−_ _e_ _[−][γs]_



_,_ (2.5)



where _C_ and _γ_ satisfy (2.1).



7


_Remark_ 2 _._ In the case of Markov processes without absorption, Meyn and
Tweedie [29, Chapter 16] give several equivalent criteria for the exponential
ergodicity with respect to _∥· ∥TV_, among which are unconditioned versions
of (iv) and (v). The last results can be interpreted as an extension of these
criteria to conditioned processes. Several differences remain.


1. In the case without absorption, the equivalence between the unconditioned versions of criteria (iv) and (v) is obvious. In our case, the
proof is not immediate.


2. In the case without absorption, the unconditioned version of criterion
(vi) can be replaced by the weaker assumption sup _x∈E ∥_ P _x_ ( _Xt_ _∈·_ ) _−_
_α∥TV_ _→_ 0 when _t_ _→_ + _∞_ . Whether (vi) can be improved in such
a way remains an open problem in general. However, if one assumes
that there exists _c_ _[′]_ 2 _[>]_ [ 0] [such] [that] [for] [all] _[t][ ≥]_ [0,]



_ρ∈M_ inf1( _E_ ) [P] _[ρ]_ [(] _[t < τ][∂]_ [)] _[ ≥]_ _[c]_ 2 _[′]_ _ρ∈M_ sup1( _E_ )



P _ρ_ ( _t < τ∂_ ) _,_



then one can adapt the arguments of Corollary 2.2 to prove that



sup
_x∈E_


implies (i–vi).



_∥_ P _x_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α_ ( _·_ ) _∥TV_ _−−−→t→∞_ [0]



3. The extension to quasi-stationary distributions of criteria based on
Lyapunov functions as in [29] requires a different approach because the
survival probability and conditional expectations can not be expressed
easily in terms of the infinitesimal generator.


4. In the irreducible case, there is a weaker alternative to the Dobrushintype criterion of Hypothesis (A1) known as Doeblin’s condition: there
exist _µ_ _∈M_ 1( _E_ ), _ε_ _<_ 1, _t_ 0 _, δ_ _>_ 0 such that, for all measurable set _A_
satisfying _µ_ ( _A_ ) _> ε_,


_x_ inf _∈E_ [P] _[x]_ [(] _[X][t]_ [0] _[∈]_ _[A]_ [)] _[ ≥]_ _[δ.]_


It is possible to check that the conditional version of this criterion
implies the existence of a probability measure _ν_ = _µ_ such that (A1)
is satisfied. Unfortunately _ν_ is far from being explicit in this case
and (A2), which must involve the measure _ν_, is no more a tractable
condition, unless one can prove directly (A2”) instead of (A2).


8


It is well known (see [28]) that when _α_ is a quasi-stationary distribution,
there exists _λ_ 0 _>_ 0 such that, for all _t ≥_ 0,


P _α_ ( _t < τ∂_ ) = _e_ _[−][λ]_ [0] _[t]_ and _e_ _[λ]_ [0] _[t]_ _αPt_ = _α._ (2.6)


The next result is a detailed version of Proposition 1.2.


**Proposition** **2.3.** _There_ _exists_ _a_ _non-negative_ _function_ _η_ _on_ _E ∪{∂},_ _pos-_
_itive_ _on_ _E_ _and_ _vanishing_ _on_ _∂,_ _defined_ _by_



_η_ ( _x_ ) = lim

_t→∞_



P _x_ ( _t < τ∂_ )
lim
P _α_ ( _t < τ∂_ ) [=] _t→_ + _∞_ _[e][λ]_ [0] _[t]_ [P] _[x]_ [(] _[t < τ][∂]_ [)] _[,]_



_where_ _the_ _convergence_ _holds_ _for_ _the_ _uniform_ _norm_ _on_ _E ∪{∂}_ _and_ _α_ ( _η_ ) = 1 _._
_Moreover,_ _the_ _function_ _η_ _is_ _bounded,_ _belongs_ _to_ _the_ _domain_ _of_ _the_ _infinites-_
_imal_ _generator_ _L_ _of_ _the_ _semi-group_ ( _Pt_ ) _t≥_ 0 _on_ ( _B_ ( _E ∪{∂}_ ) _, ∥· ∥∞_ ) _and_


_Lη_ = _−λ_ 0 _η._


In the irreducible case, exponential ergodicity is known to be related to a
spectral gap property (see for instance [25]). Our results imply a similar
property under the assumptions (i–vi) for the infinitesimal generator _L_ of
the semi-group on ( _B_ ( _E ∪{∂}_ ) _, ∥· ∥∞_ ).


**Corollary** **2.4.** _If_ _f_ _∈B_ ( _E_ _∪{∂}_ ) _is_ _a_ _right_ _eigenfunction_ _for_ _L_ _for_ _an_
_eigenvalue_ _λ,_ _then_ _either_


_1._ _λ_ = 0 _and_ _f_ _is_ _constant,_


_2._ _or_ _λ_ = _−λ_ 0 _and_ _f_ = _α_ ( _f_ ) _η,_

_3._ _or_ _λ ≤−λ_ 0 _−_ _γ,_ _α_ ( _f_ ) = 0 _and_ _f_ ( _∂_ ) = 0 _._

### 3 Existence and exponential ergodicity of the Q - **process**


We now study the behavior of the _Q_ -process. The next result is a detailed
version of Theorem 1.3.


**Theorem** **3.1.** _Assumption_ _(A)_ _implies_ _the_ _three_ _following_ _properties._


(i) Existence of the _Q_ -process. _There_ _exists_ _a_ _family_ (Q _x_ ) _x∈E_ _of_ _probability_

_measures_ _on_ Ω _defined_ _by_


lim
_t→_ + _∞_ [P] _[x]_ [(] _[A][ |][ t < τ][∂]_ [) =][ Q] _[x]_ [(] _[A]_ [)]


9


_for all Fs-measurable set A._ _The process_ (Ω _,_ ( _Ft_ ) _t≥_ 0 _,_ ( _Xt_ ) _t≥_ 0 _,_ (Q _x_ ) _x∈E_ )
_is_ _an_ _E-valued_ _homogeneous_ _Markov_ _process._ _In_ _addition,_ _if_ _X_ _is_ _a_
_strong_ _Markov_ _process_ _under_ P _,_ _then_ _so_ _is_ _X_ _under_ Q _._


(ii) Transition kernel. _The_ _transition_ _kernel_ _of_ _the_ _Markov_ _process_ _X_ _under_

(Q _x_ ) _x∈E_ _is_ _given_ _by_


_p_ ˜( _x_ ; _t, dy_ ) = _e_ _[λ]_ [0] _[t][ η]_ [(] _[y]_ [)]

_η_ ( _x_ ) _[p]_ [(] _[x]_ [;] _[ t, dy]_ [)] _[.]_


_In_ _other_ _words,_ _for_ _all_ _ϕ ∈B_ ( _E_ ) _and_ _t ≥_ 0 _,_


_P_ ˜ _tϕ_ ( _x_ ) = _[e][λ]_ [0] _[t]_ (3.1)

_η_ ( _x_ ) _[P][t]_ [(] _[ηϕ]_ [)(] _[x]_ [)]


_where_ ( _P_ [˜] _t_ ) _t≥_ 0 _is_ _the_ _semi-group_ _of_ _X_ _under_ Q _._


(iii) Exponential ergodicity. _The_ _probability_ _measure_ _β_ _on_ _E_ _defined_ _by_


_β_ ( _dx_ ) = _η_ ( _x_ ) _α_ ( _dx_ ) _._


_is_ _the_ _unique_ _invariant_ _distribution_ _of_ _X_ _under_ Q _._ _Moreover,_ _for_ _any_
_initial_ _distributions_ _µ_ 1 _, µ_ 2 _on_ _E,_


_∥_ Q _µ_ 1( _Xt_ _∈·_ ) _−_ Q _µ_ 2( _Xt_ _∈·_ ) _∥TV_ _≤_ (1 _−_ _c_ 1 _c_ 2) _[⌊][t/t]_ [0] _[⌋]_ _∥µ_ 1 _−_ _µ_ 2 _∥TV,_



_where_ Q _µ_ =




_E_ [Q] _[x][ µ]_ [(] _[dx]_ [)] _[.]_



Note that, as an immediate consequence of Theorem 2.1, the uniform exponential convergence to a quasi-stationary distribution implies points (i–iii)
of Theorem 3.1.

We investigate now the characterization of the _Q_ -process in term of its
weak infinitesimal generator (see [19, Ch I.6]). Let us recall the definition
of the bounded pointwise convergence: for all _fn_, _f_ in _B_ ( _E_ _∪{∂}_ ), we say
that


b.p.- lim [=] _[ f]_
_n→∞_ _[f][n]_


if and only if sup _n ∥fn∥∞_ _< ∞_ and for all _x ∈_ _E ∪{∂}_, _fn_ ( _x_ ) _→_ _f_ ( _x_ ).

The weak infinitesimal generator _L_ _[w]_ of ( _Pt_ ) is defined as



_L_ _[w]_ _f_ = b.p.- lim

_h→_ 0


10



_Phf_ _−_ _f_

_,_
_h_


for all _f_ _∈B_ ( _E ∪{∂}_ ) such that the above b.p.–limit exists and


b.p.- lim [=] _[ L][w][f.]_

_h→_ 0 _[P][h][L][w][f]_


We call weak domain and denote by _D_ ( _L_ _[w]_ ) the set of such functions _f_ . We
define similarly the b.p.–limit in _B_ ( _E_ ) and the weak infinitesimal generator

_L_ ˜ _[w]_ of ( ˜ _Pt_ ) and its weak domain _D_ (˜ _L_ _[w]_ ).


**Theorem** **3.2.** _Assume_ _that_ _(A)_ _is_ _satisfied._ _Then_



®



´



_D_ ( _L_ [˜] _[w]_ ) =



_f_ _∈B_ ( _E_ ) _,_ _ηf_ _∈D_ ( _L_ _[w]_ ) _and_ _[L][w]_ [(] _[ηf]_ [)]



_is_ _bounded_
_η_



(3.2)



_and,_ _for_ _all_ _f_ _∈D_ ( _L_ [˜] _[w]_ ) _,_



_L_ ˜ _[w]_ _f_ = _λ_ 0 _f_ + _[L][w]_ [(] _[ηf]_ [)] _._

_η_



_If_ _in_ _addition_ _E_ _is_ _a_ _topological_ _space_ _and_ _E_ _is_ _the_ _Borel_ _σ-field,_ _and_ _if_ _for_
_all_ _open_ _set_ _U_ _⊂_ _E_ _and_ _x ∈_ _U_ _,_


lim [lim] (3.3)
_h→_ 0 _[p]_ [(] _[x]_ [;] _[ h, U]_ [) =] _h→_ 0 _[P][h]_ [1] _[U]_ [(] _[x]_ [) = 1] _[,]_


_then_ _the_ _semi-group_ ( _P_ [˜] _t_ ) _is_ _uniquely_ _determined_ _by_ _its_ _weak_ _infinitesimal_
_generator_ _L_ [˜] _[w]_ _._


Let us emphasize that (3.3) is obviously satisfied if the process _X_ is
almost surely c`adl`ag.


_Remark_ 3 _._ One can wonder if the weak infinitesimal generator can be replaced in the previous result by the standard one. Then Hille-Yoshida Theorem would give necessary and sufficient condition for a strongly continuous
contraction semi-group on a Banach space _B_ to be characterized by its standard infinitesimal generator (see for example [20, Thm 1.2.6, Prop 1.2.9]).
However this is an open question that we couldn’t solve. To understand
the difficulty, observe that even the strong continuity of _P_ [˜] cannot be easily
deduced from the strong continuity of _P_ : in view of (3.1), if _ηf_ _∈_ _B_, we
have



��� _P_ ˜ _tf_ _−_ _f_ ��� _∞_ _−−→t→_ 0 [0] _⇔_



���� _η_ 1 [(] _[P][t]_ [(] _[ηf]_ [)] _[ −]_ _[ηf]_ [)] ���� _∞_



_−−→_

_t→_ 0 [0] _[.]_



We don’t know whether the last convergence can be deduced from the strong
continuity of _P_ or if counter examples exist.


11


### **4 Applications**

This section is devoted to the application of Theorems 2.1 and 3.1 to discrete
and continuous examples. Our goal is to show how Assumption (A) can be
checked in different practical situations.


**4.1** **Generalized** **birth** **and** **death** **processes**


Our goal is to apply our results to generalized birth and death processes.
In subsection 4.1.1, we extend known criteria to one dimensional birth and
death processes with catastrophe. In subsection 4.1.2, we apply a similar
method to multi-dimensional and infinite dimensional birth and death processes.


**4.1.1** **Birth** **and** **death** **processes** **with** **catastrophe**


We consider an extension of classical birth and death processes with possible mass extinction. Our goal is to extend the recent result from [27] on
the characterisation of exponential convergence to a unique quasi-stationary
distribution. The existence of quasi-stationary distributions for similar processes was studied in [35].

Let _X_ be a birth and death process on Z+ with birth rates ( _bn_ ) _n≥_ 0 and
death rates ( _dn_ ) _n≥_ 0 with _b_ 0 = _d_ 0 = 0 and _bk, dk_ _>_ 0 for all _k_ _≥_ 1. We also
allow the process to jump to 0 from any state _n_ _≥_ 1 at rate _an_ _≥_ 0. In
particular, the jump rate from 1 to 0 is _a_ 1 + _d_ 1. This process is absorbed in
_∂_ = 0.


**Theorem** **4.1.** _Assume_ _that_ sup _n≥_ 1 _an_ _<_ _∞._ _Conditions_ (i-vi) _of_ _Theo-_
_rem_ _2.1_ _are_ _equivalent_ _to_






_l≥k_



1
_dkαk_



_S_ :=






_k≥_ 1



_αl_ _< ∞,_ (4.1)



_/_



ä



_with_ _αk_ =



_αk_ = - _i_ =1 _[b][i]_ _/_ - _i_ =1 _[d][i]_ _._

_Moreover,_ _there_ _exist_ _constants_ _C, γ_ _>_ 0 _such_ _that_



Ä

 - _k−_ 1



_i_ =1 _[b][i]_



ä



Ä

 - _k_



_i_ =1 _[d][i]_



_∥_ P _µ_ 1( _Xt_ _∈· | t < τ∂_ ) _−_ P _µ_ 2( _Xt_ _∈· | t < τ∂_ ) _∥TV_ _≤_ _Ce_ _[−][γt]_ _∥µ_ 1 _−_ _µ_ 2 _∥TV_ (4.2)


_for_ _all_ _µ_ 1 _, µ_ 2 _∈M_ 1( _E_ ) _and_ _t ≥_ 0 _._


The last inequality and the following corollary of Theorem 3.1 are original results, even in the simpler case of birth and death processes without
catastrophes.


12


**Corollary** **4.2.** _Under_ _the_ _assumption_ _that_ sup _n≥_ 1 _an_ _< ∞_ _and_ _S_ _< ∞,_ _the_
_family_ (Q _x_ ) _x∈E_ _of_ _probability_ _measures_ _on_ Ω _defined_ _by_


lim _[∀][A][ ∈F][s][,]_ _[∀][s][ ≥]_ [0] _[,]_ (4.3)
_t→_ + _∞_ [P] _[x]_ [(] _[A][ |][ t < τ][∂]_ [) =][ Q] _[x]_ [(] _[A]_ [)] _[,]_


_is_ _well_ _defined._ _In_ _addition,_ _the_ _process_ _X_ _under_ (Q _x_ ) _admits_ _the_ _unique_
_invariant_ _distribution_


_β_ ( _dx_ ) = _η_ ( _x_ ) _α_ ( _dx_ )


_and_ _there_ _exist_ _constants_ _C, γ_ _>_ 0 _such_ _that,_ _for_ _any_ _x ∈_ _E,_


_∥_ Q _x_ ( _Xt_ _∈·_ ) _−_ _β∥TV_ _≤_ _Ce_ _[−][γt]_ _._ (4.4)


_Remark_ 4 _._ In view of Point 2. in Remark 2, we actually also have the
following property. Conditionally on non-extinction, _X_ converges uniformly
in total variation to some probability measure _α_ if and only if it satisfies
(i–vi).


_Proof_ _of_ _Theorem_ _4.1._ Let _Y_ be the birth and death process on Z+ (without
catastrophe) with birth and death rates _bn_ and _dn_ from state _n_ . The process
_X_ and _Y_ can be coupled such that _Xt_ = _Yt_, for all _t < τ∂_ almost surely.

We recall (see [34]) that _S_ _< ∞_ if and only if the birth and death process
_Y_ comes down from infinity, in the sense that



sup
_n≥_ 0



E _n_ ( _τ∂_ _[′]_ [)] _[ <][ ∞][,]_



where _τ∂_ _[′]_ [= inf] _[{][t][ ≥]_ [0] _[,]_ _[Y][t]_ [= 0] _[}]_ [.] [More] [precisely,] [for] [any] _[z]_ _[≥]_ [0,]






_l≥k_






_k≥z_ +1



1
_dkαk_



sup
_n≥z_



E _n_ ( _Tz_ _[′]_ [) =]



_αl_ _< ∞,_ (4.5)



where _Tz_ _[′]_ [=] [inf] _[{][t]_ _[≥]_ [0] _[,]_ _[Y][t]_ _[≤]_ _[z][}]_ [.] [Note] [that] [this] [equality] [remains] [true] [even]

when the sum is infinite.


Let us first assume that (A1) is satisfied. This will be sufficient to prove
that _S_ _< ∞_ . Let _z_ be large enough so that _ν_ ( _{_ 1 _, . . ., z}_ ) _>_ 0. Then, for all
_n ≥_ 1,


P _n_ ( _Yt_ 0 _≤_ _z_ ) _≥_ P _n_ ( _Xt_ 0 _≤_ _z_ and _t_ 0 _≤_ _τ∂_ )

_≥_ _c_ 1 _ν_ ( _{_ 1 _, . . ., z}_ )P _n_ ( _t_ 0 _≤_ _τ∂_ ) _._


13


Since the jump rate of _X_ to 0 from any state is always smaller than ~~_q_~~ = _d_ 1 +
sup _n≥_ 1 _an_, the absorption time dominates an exponential r.v. of parameter
~~_q_~~ . Thus P _n_ ( _t_ 0 _≤_ _τ∂_ ) _≥_ _e_ _[−][qt]_ [0] and hence


_n_ inf _≥_ 1 [P] _[n]_ [(] _[Y][t]_ [0] _[≤]_ _[z]_ [)] _[ ≥]_ _[ce][−][qt]_ [0] _[,]_


for some _c_ _>_ 0. Defining _θ_ = inf _{n_ _≥_ 0 _,_ _Ynt_ 0 _≤_ _z}_, we deduce from the
Markov property that, for all _n ≥_ 1 and _k_ _≥_ 0,


P _n_ ( _θ_ _> k_ + 1 _| θ_ _> k_ ) _≤_ sup _[≥]_ _[z]_ [)] _[ ≤]_ [1] _[ −]_ _[ce][−][qt]_ [0] _[.]_

_m>z_ [P] _[m]_ [(] _[Y][t]_ [0]


Thus P _n_ ( _θ_ _>_ _k_ ) _≤_ (1 _−_ _ce_ _[−][qt]_ [0] ) _[k]_ and sup _n≥z_ E _n_ ( _Tz_ _[′]_ [)] _[≤]_ [sup] _n≥z_ [E] _[n]_ [(] _[t]_ [0] _[θ]_ [)] _[<]_ _[∞]_ [.]

By (4.5), this entails _S_ _< ∞_ .


Conversely, let us assume that _S_ _< ∞_ . For all _ε >_ 0 there exists _z_ such
that



sup
_n≥z_



E _n_ ( _Tz_ _[′]_ [)] _[ ≤]_ _[ε.]_



Therefore, sup _n≥z_ P _n_ ( _Tz_ _[′]_



Therefore, sup _n≥z_ P _n_ ( _Tz_ _[≥]_ [1)] _[≤]_ _[ε]_ [and,] [applying] [recursively] [the] [Markov]

property, sup _n≥z_ P _n_ ( _Tz_ _[′]_ _[≥]_ _[k]_ [)] _[≤]_ _[ε][k]_ [.] [Then,] [for] [all] _[λ]_ _[>]_ [0,] [there] [exists] _[z]_ _[≥]_ [1]



property, sup _n≥z_ P _n_ ( _Tz_ _[′]_ _[≥]_ _[k]_ [)] _[≤]_ _[ε][k]_ [.] [Then,] [for] [all] _[λ]_ _[>]_ [0,] [there] [exists] _[z]_ _[≥]_ [1]

such that



sup
_n≥_ 1



E _n_ ( _e_ _[λT]_ _z_ _[ ′]_



_z_ ) _<_ + _∞._ (4.6)



Fix _x_ 0 _∈_ _E_ and let us check that this exponential moment implies (A2)
and then (A1) with _ν_ = _δx_ 0. We choose _λ_ = 1 + ~~_q_~~ and apply the previous
construction of _z_ . Defining the finite set _K_ = _{_ 1 _,_ 2 _, . . ., z} ∪{x_ 0 _}_ and _τK_ =
inf _{t ≥_ 0 _,_ _Xt_ _∈_ _K}_, we thus have



_A_ := sup

_x∈E_



E _x_ ( _e_ _[λτ][K]_ _[∧][τ][∂]_ ) _< ∞._ (4.7)



Let us first observe that for all _y, z_ _∈_ _K_, P _y_ ( _X_ 1 = _z_ )P _z_ ( _t < τ∂_ ) _≤_ P _y_ ( _t_ +
1 _<_ _τ∂_ ) _≤_ P _y_ ( _t_ _<_ _τ∂_ ). Therefore, the constant _C_ _[−]_ [1] := inf _y,z∈K_ P _y_ ( _X_ 1 =
_z_ ) _>_ 0 satisfies the following inequality:



sup
_x∈K_



P _x_ ( _t < τ∂_ ) _≤_ _C_ _x_ inf _∈K_ [P] _[x]_ [(] _[t < τ][∂]_ [)] _[,]_ _∀t ≥_ 0 _._ (4.8)



Moreover, since _λ_ is larger than the maximum absorption rate ~~_q_~~, for _t ≥_ _s_,


_e_ _[−][λs]_ P _x_ 0( _t −_ _s < τ∂_ ) _≤_ P _x_ 0( _t −_ _s < τ∂_ ) inf _x≥_ 1 [P] _[x]_ [(] _[s < τ][∂]_ [)] _[ ≤]_ [P] _[x]_ [0][(] _[t < τ][∂]_ [)] _[.]_


14


For all _x ∈_ _E_, we deduce from Chebyshev’s inequality and (4.7) that


P _x_ ( _t < τK_ _∧_ _τ∂_ ) _≤_ _Ae_ _[−][λt]_ _._


Using the last three inequalities and the strong Markov property, we have


P _x_ ( _t < τ∂_ ) = P _x_ ( _t < τK_ _∧_ _τ∂_ ) + P _x_ ( _τK_ _∧_ _τ∂_ _≤_ _t < τ∂_ )



_≤_ _Ae_ _[−][λt]_ +




- _t_

sup
0 _y∈K∪{∂}_



P _y_ ( _t −_ _s < τ∂_ )P _x_ ( _τK_ _∧_ _τ∂_ _∈_ _ds_ )



_≤_ _A_ P _x_ 0( _t < τ∂_ ) + _C_




- _t_

P _x_ 0( _t −_ _s < τ∂_ )P _x_ ( _τK_ _∧_ _τ∂_ _∈_ _ds_ )
0



_≤_ _A_ P _x_ 0( _t < τ∂_ ) + _C_ P _x_ 0( _t < τ∂_ )


_≤_ _A_ (1 + _C_ )P _x_ 0( _t < τ∂_ ) _._


This shows (A2) for _ν_ = _δx_ 0.




- _t_

_e_ _[λs]_ P _x_ ( _τK_ _∧_ _τ∂_ _∈_ _ds_ )
0



Let us now show that ( _A_ 1) is satisfied. We have, for all _x ∈_ _E_,


P _x_ ( _τK_ _< t_ ) = P _x_ ( _τK_ _< t ∧_ _τ∂_ ) _≥_ P _x_ ( _t < τ∂_ ) _−_ P _x_ ( _t < τK_ _∧_ _τ∂_ )

_≥_ _e_ _[−][qt]_ _−_ _Ae_ _[−][λt]_ _._


Since _λ >_ ~~_q_~~ ~~,~~ there exists _t_ 0 _>_ 0 such that


_x_ inf _∈E_ [P] _[x]_ [(] _[τ][K]_ _[< t]_ [0] _[ −]_ [1)] _[ >]_ [ 0] _[.]_


But the irreducibility of _X_ and the finiteness of _K_ imply that inf _y∈K_ P _y_ ( _X_ 1 =
_x_ 0) _>_ 0, thus the Markov property entails



_x_ inf _∈E_ [P] _[x]_ [(] _[X][t]_ [0] [=] _[ x]_ [0][)] _[ ≥]_ _x_ [inf] _∈_



_x_ [inf] _∈E_ [E] _[x]_ [[][1] _[τ][K]_ _[<t]_ [0] _[−]_ [1] _y_ [inf] _∈_



_y_ [inf] _∈K_ [P] _[y]_ [(] _[X]_ [1] [=] _[ x]_ [0][)] _[e][−][q][x]_ [0] [(] _[t]_ [0] _[−]_ [1] _[−][τ][K]_ [)][]] _[ >]_ [ 0] _[,]_



where _qx_ 0 = _ax_ 0 + _bx_ 0 + _dx_ 0 is the the jump rate from state _x_ 0, which implies
(A1) for _ν_ = _δx_ 0. Finally, using Theorem 2.1, we have proved that (i–vi)
holds.

In order to conclude the proof, we use Corollary 2.2 and the fact that


_x_ inf _∈E_ _[c]_ [2][(] _[δ][x]_ [)] _[ ≥]_ _x_ [inf] _∈E_ [P] _[x]_ [(] _[X][t]_ [0] [=] _[ x]_ [0][)] _[c]_ [2][(] _[δ][x]_ [0][)] _[ >]_ [ 0] _[.]_


This justifies the last part of Theorem 4.1.


15


**4.1.2** **Extensions** **to** **multi-dimensional** **birth** **and** **death** **processes**


In this section, our goal is to illustrate how the previous result and proof
apply in various multi-dimensional cases, using comparison arguments. We
focus here on a few instructive examples in order to illustrate the tools of our
method and its applicability to a wider range of models. We will consider
three models of multi-specific populations, with competitive or cooperative
interaction within and among species.

Our first example deals with a birth and death process in Z _[d]_ + [, where each]

coordinate represent the number of individuals of distinct types (or in different geographical patches). We will assume that mutations (or migration)
from each type (or patch) to each other is possible at birth, or during the
life of individuals. In this example, the absorbing state _∂_ = 0 corresponds
to the total extinction of the population.

We consider in our second example a cooperative birth and death process
without mutation (or migration), where extinct types remain extinct forever.
In this case, the absorbing states are _∂_ = Z _[d]_ + _[\]_ [ N] _[d]_ [,] [where] [N][ =] _[ {]_ [1] _[,]_ [ 2] _[, . . .][}]_ [.]

Our last example shows how these techniques apply to discrete populations with continuous type space and Brownian genetical drift. Such multitype birth and death processes in continuous type space naturally arise in
evolutionary biology [7] and the existence of a quasi-stationary distribution
of similar processes has been studied in [10].


_Example_ 1 (Birth and death processes with mutation or migration) _._
We consider a _d_ -dimensional birth and death process with type-dependent
individual birth and death rates _X_, where individuals compete with each
others with type dependent coefficients. We denote by _λij_ _>_ 0 the birth
rate of an individual of type _j_ from an individual of type _i_, _µi_ _>_ 0 the death
rate of an individual of type _i_ and by _cij_ _>_ 0 the death rate of an individual
of type _i_ from competition with an individual of type _j_ . More precisely, if
_x_ _∈_ Z _[d]_ + [,] [denoting] [by] _[b][i]_ [(] _[x]_ [)] [(resp.] _[d][i]_ [(] _[x]_ [))] [the] [birth] [(resp.] [death)] [rate] [of] [an]

individual of type _i_ in the population _x_, we have




- _b_ _[i]_ ( _x_ ) = [�] _j_ _[d]_



_b_ ( _x_ ) = [�] _j_ =1 _[λ][ji][x][j][,]_

_d_ _[i]_ ( _x_ ) = _µixi_ + [�] _j_ _[d]_



_j_ =1 _[c][ij][x][i][x][j][.]_



Note that _∂_ = 0 is the only absorbing state for this process.

The process _X_ can be coupled with a birth and death process _Y_ such


16


that _|Xt| ≤_ _Yt_ with birth and death rates



_bn_ := _nd_ sup

_i,j_



_λij_ _≥_ sup
_x∈_ Z _[d]_ + _[,]_ _[|][x][|]_ [=] _[n]_



_d_

- _b_ _[i]_ ( _x_ ) (4.9)

_i_ =1



_i_ _[µ][i]_ [ +] _[ n]_ [2][ inf] _i,j_




_[d]_ + _[,]_ _[|][x][|]_ [=] _[n]_



_dn_ := _n_ inf




_[≤]_ inf
_i,j_ _[c][ij]_ _x∈_ Z _[d]_ _[,]_ _[|]_



_d_



_i_ =1



_d_ _[i]_ ( _x_ ) _,_ (4.10)



where _|x|_ = _x_ 1 + _· · ·_ + _xd_ . We can check that _S_, defined in (4.1), is finite and
hence one obtains (4.6) and (4.7) exactly as in the proof of Theorem 4.1.
From these inequalities, the proof of (A2) and (A1) is the same as for Theorem 4.1, with _K_ = _{x ∈_ _E,_ _|x| ≤_ _z} ∪{x_ 0 _}_ and ~~_q_~~ = max _i µi_ + _cii_ _< ∞_ .

Hence there exists a unique quasi-stationary distribution. Moreover,
conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).


_Example_ 2 (Weak cooperative birth and death process without mutation) _._


We consider a _d_ -dimensional birth and death process with type-dependent
individual birth and death rates, where individuals of the same type compete
with each others and where individuals of different types cooperate with each
others. Denoting by _λi_ _≥_ 0 and _µi_ _≥_ 0 the individual birth and death rates,
by _cii_ _>_ 0 the intra-type individual competition rate and by _cij_ _≥_ 0 the
inter-type individual cooperation rate for any types _i_ = _j_, we thus have the
following multi-dimensional birth and death rates:




- _b_ _[i]_ ( _x_ ) = _λixi_ + [�]



_b_ ( _x_ ) = _λixi_ + [�] _j_ = _i_ _[c]_ _ij_ _[x]_ _i_ _[x]_ _j_

_d_ _[i]_ ( _x_ ) = _µixi_ + _ciix_ [2] _i_ _[.]_



_i_ _[.]_



This process is absorbed in _∂_ = Z _[d]_ + _[\]_ [ N] _[d]_ [.]

We assume that the inter-type cooperation is weak, relatively to the
competition between individuals of same types. More formally, we assume
that, for all _i ∈{_ 1 _, . . ., d}_,



Å

1 _−_ [1]
_d_



ã



(4.11)
_β_



max

_i_ = _j_



_cij_ + _cji_



+ _cji_

_<_ [1]
2 _β_



where _β_ = [�] _j_ _[d]_ =1 _c_ 1 _jj_ [.]

We claim that there exists a unique quasi-stationary distribution and
that conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).



where _β_ = [�] _j_ _[d]_



_j_ =1



17


Indeed the same coupling argument as in the last example can be used
with _bn_ and _dn_ defined as



ã



_bn_ := _n_ max
_i∈{_ 1 _,...,d}_ _[λ][i]_ [ +] _[ n]_ [2]



Å

1 _−_ [1]
_d_



max

_i<j_



_cij_ + _cji_

_,_
2



_dn_ := _n_ min _[n]_ [2]
_i∈{_ 1 _,...,d}_ _[µ][i]_ [ +] _β_ _[.]_


From this definition, one can check that



_d_



_i_ =1




- _xixj_

_i_ = _j_



sup
_x∈_ Z _[d]_ + _[,][ |][x][|]_ [=] _[n]_



_d_



_i_ =1



_b_ _[i]_ ( _x_ ) _≤_ max
_i∈{_ 1 _,...,d}_ _[λ][i]_



_xi_ + max

_i<j_



_cij_ + _cji_

2



_cij_ + _cji_

_≤_ _n_ max
_i∈{_ 1 _,...,d}_ _[λ][i]_ [ + max] _i<j_ 2







_n_ [2] _−_ _n_ [2] min
_y∈_ R _[d]_ _[,][|][y]_




_[d]_

+ _[,][|][y][|]_ [=1]







_d_



_i_ =1



_yi_ [2]



= _bn_



and



_d_



_i_ =1



inf
_x∈_ Z _[d]_ + _[,][ |][x][|]_ [=] _[n]_



_d_



_i_ =1



_d_ _[i]_ ( _x_ ) _≥_ _n_ min min
_i∈{_ 1 _,...,d}_ _[µ][i]_ [ +] _[ n]_ [2] _y∈_ R _[d]_ + _[,][|][y][|]_ [=1]



_ciiyi_ [2] _[.]_



Since the function _y_ _�→_ [�] _[d]_



_i_ [2] [on] _[ {][y]_ _[∈]_ [R] _[d]_ +




_[d]_

_i_ =1 _[c][ii][y]_ _i_ [2]



Since the function _y_ _�→_ [�] _i_ =1 _[c][ii][y]_ _i_ [on] _[ {][y]_ _[∈]_ [R] + _[,][ |][y][|]_ [ = 1] _[}]_ [ reaches its minimum]

at (1 _/c_ 11 _, . . .,_ 1 _/cdd_ ) _/β_, we have



inf
_x∈_ Z _[d]_ + _[,][ |][x][|]_ [=] _[n]_



_d_



_i_ =1



_d_ _[i]_ ( _x_ ) _≥_ _dn._



Now we deduce from (4.11) that _bn/dn_ +1 converges to a limit smaller than
1. Hence,






_l≥k_



_S_ _[′]_ :=






_k≥d_



1
_dkαk_ _[′]_



_αl_ _[′]_ _[<][ ∞][,]_



_α_ _[′]_



_/_



with _α_ _[′]_



with _αk_ [=] - _i_ = _d_ _[b][i]_ _/_ - _i_ = _d_ _[d][i]_ . This implies that, for any _λ_ _>_ 0, there

exists _z_ such that (4.6) holds. Because of the cooperative assumption, the
maximum absorption rate is given by ~~_q_~~ = max _i µi_ + _cii_ _<_ _∞_ and we can
conclude following the proof of Theorem 4.1, as in Example 1.


_Example_ 3 (Infinite dimensional birth and death processes) _._
We consider a birth and death process _X_ evolving in the set _M_ of finite point
measures on T, where T is the set of individual types. We refer to [10] for a
study of the existence of quasi-stationary distributions for similar processes.


18



_k_ [=]



Ä

 - _k−_ 1



_i_ = _d_ _[b][i]_



ä



Ä

 - _k_



_i_ = _d_ _[d][i]_



ä


If _Xt_ = [�] _i_ _[n]_ =1 _[δ][x]_ _i_ [,] [the] [population] [at] [time] _[t]_ [is] [composed] [of] _[n]_ [individuals]

of types _x_ 1 _, . . ., xn_ . For simplicity, we assume that T is the unit torus of R _[d]_,
_d ≥_ 1, and that each individual’s type is subject to mutation during its life
according to independent standard Brownian motions in T.

We denote by _λ_ ( _x_ ) _>_ 0 the birth rate of an individual of type _x_ _∈_ T,
_µ_ ( _x_ ) _>_ 0 its death rate and by _c_ ( _x, y_ ) _>_ 0 the death rate of an individual of
type _x_ from competition with an individual of type _y_, where _λ_, _µ_ and _c_ are
continuous functions. More precisely, if _ξ_ = [�] _i_ _[n]_ =1 _[δ][x]_ _i_ _[∈M \ {]_ [0] _[}]_ [,] [denoting]

by _b_ ( _xi, ξ_ ) (resp. _d_ ( _xi, ξ_ )) the birth (resp. death) rate of an individual of
type _xi_ in the population _ξ_, we have




- _b_ ( _xi, ξ_ ) = _λ_ ( _xi_ ) _,_
_d_ ( _xi, ξ_ ) = _µ_ ( _xi_ ) +




T _[c]_ [(] _[x][i][, y]_ [)] _[dξ]_ [(] _[y]_ [)] _[.]_



This corresponds to clonal reproduction. Similarly to Example 1, we assume
that the process is absorbed at _∂_ = 0 (see [7] for the construction of this
process).

We claim that there exists a unique quasi-stationary distribution and
that conditions (i–vi) hold as well as (4.2), (4.3) and (4.4).

Indeed, one can check as in example 1 that there exists _t_ 0 _≥_ 0 such that


inf _[X][t]_ [0] _[|]_ [ = 1)] _[ >]_ [ 0] _[.]_
_ξ∈M_ [P] _[ξ]_ [(] _[|]_ [Supp]


Observe that for all measurable set Γ _⊂_ T,


P _δx_ ( _X_ 1 = _δy,_ with _y_ _∈_ Γ) _≥_ _e_ _[−]_ [sup] _[x][∈]_ [T][(] _[b]_ [(] _[x,δ][x]_ [)+] _[d]_ [(] _[x,δ][x]_ [))] P _x_ ( _B_ [˜] 1 _∈_ Γ) _,_


where _B_ [˜] is a standard Brownian motion in T. Hence, defining _ν_ as the
law of _δU_, where _U_ is uniform on T, there exists _c_ 1 _>_ 0 such that, for all
measurable set _A ⊂M_,


inf _[∈]_ _[A]_ [)] _[ ≥]_ _[c]_ [1] _[ν]_ [(] _[A]_ [)] _[.]_
_ξ∈M_ [P] _[ξ]_ [(] _[X][t]_ [0][+1]


This entails (A1) for the measure _ν_ . As in the two previous examples,
(A2) follows from similar computations as in the proof of Theorem 4.1.
In particular, there exists _n_ 0 such that sup _ξ∈M_ E _ξ_ ( _e_ _[λτ][Kn]_ [0] _[ ∧][τ][∂]_ ) _<_ _∞_, where
_λ_ = 1 + sup _x∈_ T[ _µ_ ( _x_ ) + _c_ ( _x, x_ )] and


_Kn_ 0 = _{ξ_ _∈M,_ _|_ Supp( _ξ_ ) _| ≤_ _n_ 0 _}._


19


The new difficulty is to prove (4.8). Since absorption occurs only from states
with one individual, this is equivalent to: there exists a constant _C_ _>_ 0 such
that, for all _t ≥_ 0, _x_ 0 _∈_ T,



P _δx_ 0 ( _t < τ∂_ ) _≥_ _C_ sup

_ξ∈Kn_ 0



P _ξ_ ( _t < τ∂_ ) _._ (4.12)



If this holds, we conclude the proof as for Theorem 4.1.

To prove (4.12), let us first observe that the jump rate from any state
of _Kn_ 0 is uniformly bounded from above by a constant _ρ_ _<_ _∞_ . Hence,
we can couple the process _Xt_ with an exponential r.v. _τ_ with parameter _ρ_
independent of the Brownian motions driving the mutations in such a way
that _X_ does not jump in the time interval [0 _, τ_ ]. For any _x_ _∈_ T _[n]_ and any
Brownian motion _B_ on T _[n]_ independant of _τ_, we have


P( _x_ + _Bτ_ _∧_ 1 _∈_ Γ) _≤_ P( _x_ + _Bτ_ _∈_ Γ)+P( _x_ + _B_ 1 _∈_ Γ) _≤_ _C_ Leb(Γ) _,_ _∀_ Γ _∈B_ (T _[n]_ ) _,_


where the last inequality follows from the explicit density of _Bτ_ [3, Eq. 1.0.5].
From this it is easy to deduce that there exists _C_ _[′]_ _<_ _∞_ such that, for all
1 _≤_ _n ≤_ _n_ 0, _A ∈B_ ( _Kn \ Kn−_ 1) and _ξ_ _∈_ _Kn \ Kn−_ 1,


P _ξ_ ( _Xτ_ _∧_ 1 _∈_ _A_ ) _≤_ _C_ _[′]_ _Un_ ( _A_ ) _,_


where _Un_ is the law of [�] _i_ _[n]_ =1 _[δ][U]_ _i_ [,] [where] _[U]_ [1] _[, . . ., U][n]_ [are] [i.i.d.] [uniform] [r.v.] [on]

T. Since one also has


P _δx_ 0 ( _X_ 1 _∈_ _A_ ) _≥_ P _δx_ 0 ( _|_ Supp( _X_ 1 _/_ 2) _|_ = _n,_ _X_ 1 _∈_ _A_ ) _≥_ _C_ _[′′]_ _Un_ ( _A_ ) _,_ _∀A ∈B_ ( _Kn\Kn−_ 1)


for a constant _C_ _[′′]_ independent of _A_, we have proved that



P _δx_ 0 ( _X_ 1 _∈_ _A_ ) _≥_ _C_ sup
_ξ∈Kn\Kn−_ 1



P _ξ_ ( _Xτ_ _∧_ 1 _∈_ _A_ ) _,_ _∀A ∈B_ ( _Kn \ Kn−_ 1)



for a constant _C_ independent of _A_ and _n_ _≤_ _n_ 0. We can now prove (4.12):
for all fixed _ξ_ _∈_ _Kn \ Kn−_ 1,



P _δx_ 0 ( _t_ + 1 _< τ∂_ ) _≥_






_Kn\Kn−_ 1



P _ζ_ ( _t < τ∂_ )P _δx_ 0 ( _X_ 1 _∈_ _dζ_ )



_≥_ _C_






_Kn\Kn−_ 1



P _ζ_ ( _t < τ∂_ )P _ξ_ ( _Xτ_ _∧_ 1 _∈_ _dζ_ )



= _C_ P _ξ_ ( _τ_ _∧_ 1 + _t < τ∂_ ) _≥_ _C_ P _ξ_ ( _t_ + 1 _< τ∂_ ) _._


20


**4.2** **Absorbed** **neutron** **transport** **process**


The propagation of neutrons in fissible media is typically modeled by neutron transport systems, where the trajectory of the particle is composed of
straight exponential paths between random changes of directions [14, 39].
An important problem to design nuclear devices is the so-called shielding
structure, aiming to protect humans from ionizing particles. It is in particular crucial to compute the probability that a neutron exits the shielding
structure _D_ before its absorption by the medium [2]. This question is of
course related to the quasi-stationary behavior of neutron tranport, where
absorption corresponds to the exit of a neutron from _D_ .

We consider a piecewise-deterministic process of neutron transport with
constant velocity. Let _D_ be an open connected bounded domain of R [2], let _S_ [2]

be the unit sphere of R [2] and _σ_ ( _du_ ) be the uniform probability measure on _S_ [2] .
We consider the Markov process ( _Xt, Vt_ ) _t≥_ 0 in _D×S_ [2] constructed as follows:
_Xt_ = �0 _t_ _[V][s][ ds]_ [and] [the] [velocity] _[V][t]_ _[∈]_ _[S]_ [2] [is] [a] [pure] [jump] [Markov] [process,] [with]

constant jump rate _λ_ _>_ 0 and uniform jump probability distribution _σ_ . In
other words, _Vt_ jumps to i.i.d. uniform values in _S_ [2] at the jump times of a
Poisson process. At the first time where _Xt_ _∈_ _D_, the process immediately
jumps to the cemetery point _∂_, meaning that the process is absorbed at the
boundary of _D_ . An example of path of the process ( _X, V_ ) is shown in Fig. 1.
For all _x ∈_ _D_ and _u ∈_ _S_ [2], we denote by P _x,u_ (resp. E _x,u_ ) the distribution of
( _X, V_ ) conditionned on ( _X_ 0 _, V_ 0) = ( _x, u_ ) (resp. the expectation with respect
to P _x,u_ ).


_Remark_ 5 _._ The assumptions of contant velocity, uniform jump distribution,
uniform jump rates and on the dimension of the process can be relaxed
but we restrict here to the simplest case to illustrate how conditions (A1)
and (A2) can be checked. In particular, it is easy to extend our results to
variants of the process where, for instance, the jump measure for _V_ may
depend on the state of the process, provided this measure is absolutely
continuous w.r.t. _σ_ with density uniformly bounded from above and below.


We denote by _∂D_ the boundary of the domain _D_, diam( _D_ ) its diameter,
and for all _A_ _⊂_ R [2] and _x_ _∈_ R [2], by _d_ ( _x, A_ ) the distance of _x_ to the set _A_ :
_d_ ( _x, A_ ) = inf _y∈A |x −_ _y|_ . We also denote by _B_ ( _x, r_ ) the open ball of R [2]

centered at _x_ with radius _r_ . We assume that the domain _D_ is connected
and smooth enough, in the following sense.


**Assumption** **(B)** We assume that there exists _ε >_ 0 such that


(B1) _Dε_ := _{x ∈_ _D_ : _d_ ( _x, ∂D_ ) _> ε}_ is non-empty and connected;


21


Figure 1: A sample path of the neutron transport process ( _X, V_ ). The times
_J_ 1 _< J_ 2 _< . . ._ are the successive jump times of _V_ .



(B2) there exists 0 _< sε_ _< tε_ and _σ_ _>_ 0 such that, for all _x ∈_ _D \ Dε_, there

exists _Kx_ _⊂_ _S_ [2] measurable such that _σ_ ( _Kx_ ) _≥_ _σ_ and for all _u_ _∈_ _Kx_,
_x_ + _su ∈_ _Dε_ for all _s ∈_ [ _sε, tε_ ] and _x_ + _su̸ ∈_ _∂D_ for all _s ∈_ [0 _, sε_ ].


As illustrated by Fig. 2, assumption (B2) means that, for all _x ∈_ _D \_ _Dε_,
the set ® ´



®



´



_Lx_ :=



_y_ _∈_ R [2] : _|y −_ _x| ∈_ [ _sε, tε_ ] and _[y][ −]_ _[x]_



_|y −_ _x|_ _[∈]_ _[K][x]_



is included in _Dε_ and has Lebesgue measure larger than _[σ]_ 2



2 [(] _[t]_ _ε_ [2] _[−]_ _[s]_ _ε_ [2]



is included in _Dε_ and has Lebesgue measure larger than 2 [(] _[t]_ _ε_ _[−]_ _[s]_ _ε_ [)] _[ >]_ [ 0.]

These assumptions are true for example if _∂D_ is a _C_ [2] connected compact manifold, since then the so-called interior sphere condition entails the
existence of a cone _Kx_ satisfying (B2) provided _ε_ is small enough compared
to the maximum curvature of the manifold.


**Theorem** **4.3.** _Assumption_ (B) _implies_ (i–vi) _in_ _Theorem_ _2.1._


_Proof._ In all the proof, we will make use of the following notation: for all
_k_ _≥_ 1, let _Jk_ be the _k_ -th jump time of _Vt_ (the absorption time is not
considered as a jump, so _Jk_ +1 = _∞_ if _Jk_ _< ∞_ and _Xt_ hits _∂D_ after _Jk_ and
before the ( _k_ + 1)-th jump of _Vt_ ).

Let us first prove (A1). The following properties are easy consequences
of the boundedness of _D_ and Assumption (B).


22


Figure 2: The sets _Kx_ and _Lx_ of Assumption (B2).


**Lemma** **4.4.** (i) _There_ _exists_ _n_ _≥_ 1 _and_ _x_ 1 _, . . ., xn_ _∈_ _Dε_ _such_ _that_ _Dε_ _⊂_

  - _n_
_i_ =1 _[B]_ [(] _[x][i][, ε/]_ [16)] _[.]_


(ii) _For all x, y_ _∈_ _Dε, there exists m ≤_ _n and i_ 1 _, . . ., im_ _distinct in {_ 1 _, . . ., n}_

_such that x ∈_ _B_ ( _xi_ 1 _, ε/_ 16) _, y_ _∈_ _B_ ( _xim, ε/_ 16) _and for all_ 1 _≤_ _j_ _≤_ _m−_ 1 _,_
_B_ ( _xij_ _, ε/_ 16) _∩_ _B_ ( _xij_ +1 _, ε/_ 16) = _∅._


The next lemma is proved just after the current proof.


**Lemma** **4.5.** _For_ _all_ _x_ _∈_ _D,_ _u_ _∈_ _S_ [2] _and_ _t_ _>_ 0 _such_ _that_ _d_ ( _x, ∂D_ ) _>_ _t,_ _the_
_law_ _of_ ( _Xt, Vt_ ) _under_ P _x,u_ _satisfies_



P _x,u_ ( _Xt_ _∈_ _dz,_ _Vt_ _∈_ _dv_ ) _≥_ _[λ]_ [2] _[e][−][λt]_



_t_ + _|z −_ _x|_ [1] _[z][∈][B]_ [(] _[x,t]_ [)][Λ(] _[dz]_ [)] _[σ]_ [(] _[dv]_ [)] _[,]_




_[e][−][λt]_ ( _t −|z −_ _x|_ ) [2]

4 _πt_ _t_ + _|z −_ _x|_



_where_ Λ _is_ _Lebesgue’s_ _measure_ _on_ R [2] _._


This lemma has the following immediate consequence. Fix _i_ = _j_ in
_{_ 1 _, . . ., n}_ such that _B_ ( _xi, ε/_ 16) _∩_ _B_ ( _xj, ε/_ 16) = _∅_ . Then, for all _x_ _∈_
_B_ ( _xi, ε/_ 16) and _u ∈_ _S_ [2],


P _x,u_ ( _Xε/_ 2 _∈_ _dz,_ _Vε/_ 2 _∈_ _dv_ ) _≥_ _Cε_ 1 _B_ ( _xj_ _,ε/_ 8) _∪B_ ( _xi,ε/_ 8)( _z_ )Λ( _dz_ ) _σ_ ( _dv_ ) _,_


for a constant _Cε_ _>_ 0 independent of _x_, _i_ and _j_ .

Combining this result with Lemma 4.4, one easily deduces that for all
_x ∈_ _Dε_, _u ∈_ _S_ [2] and _m ≥_ _n_,


P _x,u_ ( _Xmε/_ 2 _∈_ _dz,_ _Vmε/_ 2 _∈_ _dv_ ) _≥_ _Cεc_ _[m]_ _ε_ _[−]_ [1] 1 _Dε_ ( _z_ )Λ( _dz_ ) _σ_ ( _dv_ ) _,_


23


where _cε_ = _Cε_ Λ( _B_ ( _ε/_ 16)) = _Cεπε_ [2] _/_ 256. Proceeding similarly, but with a
first time step of length in [ _ε/_ 2 _, ε_ ), we can also deduce from Lemma 4.5 that,
for all _t ≥_ _nε/_ 2,



_ε_ _[′]_ _[c][⌊]_ _ε_ [2] _[t/ε][⌋−]_ [1]



P _x,u_ ( _Xt_ _∈_ _dz,_ _Vt_ _∈_ _dv_ ) _≥_ _C_ _[′]_



_ε_ 1 _Dε_ ( _z_ )Λ( _dz_ ) _σ_ ( _dv_ ) (4.13)



for a contant _C_ _[′]_



a contant _Cε_ _[>]_ [ 0.]

This entails (A1) with _ν_ the uniform probability measure on _Dε_ _× S_ [2]



and any _t_ 0 _≥_ _nε/_ 2, but only for initial conditions in _Dε × S_ [2] .



Now, assume that _x ∈_ _D \ Dε_ and _u ∈_ _S_ [2] . Let



_s_ = inf _{t ≥_ 0 : _x_ + _tu ∈_ _Dε ∪_ _∂D}._


If _x_ + _su_ _∈_ _∂Dε_, then P _x,u_ ( _Xs_ _∈_ _∂Dε_ ) _≥_ _e_ _[−][λs]_ _≥_ _e_ _[−][λ]_ [ diam(] _[D]_ [)], and thus,
combining this with (4.13), for all _t > nε/_ 2,


P _x,u_ ( _Xs_ + _t_ _∈_ _dz,_ _Vs_ + _t_ _∈_ _dv_ _| s_ + _t < τ∂_ ) _≥_ P _x,u_ ( _Xs_ + _t_ _∈_ _dz,_ _Vs_ + _t_ _∈_ _dv_ )



_≥_ _e_ _[−][λ]_ [ diam(] _[D]_ [)] _C_ _[′]_



_ε_ _[′]_ _[c][⌊]_ _ε_ [2] _[t/ε][⌋−]_ [1]



_ε_ 1 _Dε_ ( _z_ )Λ( _dz_ ) _σ_ ( _dv_ ) _._



If _x_ + _su ∈_ _∂D_,


P _x,u_ ( _Xtε_ _∈_ _Dε,_ _tε_ _< τ∂_ ) _≥_ P( _J_ 1 _< s ∧_ ( _tε −_ _sε_ ) _,_ _VJ_ 1 _∈_ _Kx_ + _uJ_ 1 _,_ _J_ 2 _> tε_ )

_≥_ _σe_ _[−][λt][ε]_ P( _J_ 1 _< s ∧_ ( _tε −_ _sε_ )) _._


Hence (4.13) entails, for all _t ≥_ _nε/_ 2 such that _t_ + _tε_ _≥_ _s_,


P _x,u_ ( _Xtε_ + _t_ _∈_ _dz,_ _Vtε_ + _t_ _∈_ _dv_ _| tε_ + _t < τ∂_ )

_[∈]_ _[D][ε][,]_ _[t][ε]_ _[< τ][∂][,]_ _[X][t][ε]_ [+] _[t]_ _[∈]_ _[dz,]_ _[V][t][ε]_ [+] _[t]_ _[∈]_ _[dv]_ [)]
_≥_ [P] _[x,u]_ [(] _[X][t][ε]_

P _x,u_ ( _t_ + _tε_ _< τ∂_ )




_[< s][ ∧]_ [(] _[t][ε][ −]_ _[s][ε]_ [))]
_≥_ [P][(] _[J]_ [1]



_ε_ 1 _Dε_ ( _z_ )Λ( _dz_ ) _σ_ ( _dv_ ) _._




_[ε]_ _[ε]_

P( _J_ 1 _< s_ ) _σe_ _[−][λt][ε]_ _c_ _[⌊]_ _ε_ [2] _[t/ε][⌋]_ [+1]



Since _tε_ _≤_ diam( _D_ ), we have for all 0 _< s ≤_ diam( _D_ )



_< s ∧_ ( _tε −_ _sε_ ))

_≥_ [1] _[ −]_ _[e][−][λ]_ [(] _[t][ε][−][s][ε]_ [)]
P( _J_ 1 _< s_ ) 1 _−_ _e_ _[−][λ]_ [ diam(] _[D]_



P( _J_ 1 _< s ∧_ ( _tε −_ _sε_ ))



1 _−_ _e_ _[−][λ]_ [ diam(] _[D]_ [)] _[>]_ [ 0] _[.]_



Hence, we have proved (A1) with _ν_ the uniform probability measure on
_Dε × S_ [2] and _t_ 0 = _[nε]_ 2 [+ diam(] _[D]_ [).]

Now we come to the proof of (A2). This can be done in two steps: first,
we prove that for all _x ∈_ _D_ and _u ∈_ _S_ [2],


P _x,u_ ( _J_ 4 _< ∞,_ _XJ_ 4 _∈_ _dz_ ) _≤_ _C_ 1 _D_ ( _z_ )Λ( _dz_ ) (4.14)


24


for some constant _C_ independent of _x_ and _u_ ; second


P _ν_ ( _J_ 1 _< ∞,_ _XJ_ 1 _∈_ _dz_ ) _≥_ _c_ 1 _D_ ( _z_ )Λ( _dz_ ) (4.15)


for some constant _c >_ 0.

Since for all _k_ _≥_ 1, conditionally on _{Jk_ _<_ _∞}_, _VJk_ is uniformly distributed on _S_ [2] and independent of _XJk_, this is enough to conclude as follows: by (4.14) and the inequality _J_ 4 _≤_ 4 diam( _D_ ) a.s. on _τ∂_ _>_ _t_, for all
_t ≥_ 4 diam( _D_ ),


P _x,u_ ( _t < τ∂_ ) _≤_ E _x,u_ [P _XJ_ 4 _,VJ_ 4 ( _t −_ 4 diam( _D_ ) _< τ∂_ )]





_S_ [2][ P] _[z,v]_ [(] _[t][ −]_ [4 diam(] _[D]_ [)] _[ < τ][∂]_ [)] _[σ]_ [(] _[dv]_ [)Λ(] _[dz]_ [)] _[.]_



_≤_ _C_



��


_D_



Similarly, (4.15) entails that, for all _t ≥_ diam( _D_ ),





_S_ [2][ P] _[z,v]_ [(] _[t < τ][∂]_ [)] _[σ]_ [(] _[dv]_ [)Λ(] _[dz]_ [)] _[,]_



P _ν_ ( _t < τ∂_ ) _≥_ _c_



��


_D_



and thus, for all _t ≥_ 5 diam( _D_ ),



P _x,u_ ( _t < τ∂_ ) _≤_ _[C]_ _c_ [P] _[ν]_ [(] _[t][ −]_ [4 diam(] _[D]_ [)] _[ < τ][∂]_ [)] _[.]_


Now, it follows from (A1) that P _ν_ (( _Xt_ 0 _, Vt_ 0) _∈·_ ) _≥_ _c_ 1P _ν_ ( _t_ 0 _<_ _τ∂_ ) _ν_ ( _·_ ) and
thus


P _ν_ ( _t −_ 4 diam( _D_ ) + _t_ 0 _< τ∂_ ) = E _ν_ [P _Xt_ 0 _,Vt_ 0 ( _t −_ 4 diam( _D_ ) _< τ∂_ )]

_≥_ _c_ 1P _ν_ ( _t −_ 4 diam( _D_ ) _< τ∂_ ) _._


Iterating this inequality as needed completes the proof of (A2).

So it only remains to prove (4.14) and (4.15). We start with (4.14). We
denote by ( _X_ [ˆ] _t,_ _V_ [ˆ] _t_ ) _t≥_ 0 the neutron transport process in _D_ [ˆ] = R [2], coupled
with ( _X, V_ ) such that _X_ [ˆ] _t_ = _Xt_ and _V_ [ˆ] _t_ = _Vt_ for all _t_ _<_ _τ∂_ . We denote by

_J_ ˆ1 _<_ _J_ ˆ2 _< . . ._ the jumping times of _V_ ˆ . It is clear that _J_ ˆ _k_ = _Jk_ for all _k_ _≥_ 1
such that _Jk_ _< ∞_ .

Now, _X_ [ˆ] _J_ ˆ4 = _Y_ 1 + _Y_ 2 + _Y_ 3 + _Y_ 4, where the r.v. _Y_ 1 _, . . ., Y_ 4 are independent,
_Y_ 1 = _x_ + _uZ_, where _Z_ is an exponential r.v. of parameter _λ_, and _Y_ 2 _, Y_ 3 _, Y_ 4
are all distributed as _V Z_, where _V_ is uniform on _S_ [2] and independent of
_Z_ . Using the change of variable from polar to Cartesian coordinates, one
checks that _V Z_ has density _g_ ( _z_ ) = _[λe]_ 2 _[−]_ _π|_ _[λ]_ _z_ _[|]_ _|_ _[z][|]_ [w.r.t.] [Λ(] _[dz]_ [), so that] _[ g]_ _[∈]_ _[L]_ [3] _[/]_ [2][(][R][2][).]


25


Applying twice Young’s inequality, one has _g ∗_ _g ∗_ _g_ _∈_ _L_ _[∞]_ (R [2] ). Hence, for
all _f_ _∈B_ (R [2] ),



E _x,u_ [ _f_ ( _XJ_ 4); _J_ 4 _< τ∂_ ] _≤_ E[ _f_ ( _X_ [ˆ] _J_ ˆ4)] _≤∥g ∗_ _g ∗_ _g∥∞_


Hence (4.14) is proved.



��

R [2] _[ f]_ [(] _[z]_ [)Λ(] _[dz]_ [)] _[.]_



We finally prove (4.15). For all _x, y_ _∈_ R [2], we denote by [ _x, y_ ] the segment
delimited by _x_ and _y_ . For all _f_ _∈B_ (R [2] ),




- _∞_

1[ _x,x_ + _su_ ] _⊂D λe_ _[−][λs]_ _f_ ( _x_ + _su_ ) _ds_
0



Λ( _dx_ )
Λ( _Dε_ )

Λ( _dx_ )
Λ( _Dε_ )





_S_ [2] _[ σ]_ [(] _[du]_ [)]







E _ν_ [ _f_ ( _XJ_ 1); _J_ 1 _< ∞_ ] =


=



��


_Dε_


��


_Dε_



��


_D_



Λ( _dz_ )1[ _x,z_ ] _⊂D_



_λe_ _[−][λ][|][z][−][x][|]_

2 _π|z −_ _x|_ _[f]_ [(] _[z]_ [)]



_λe_ _[−][λ]_ [ diam(] _[D]_ [)]
_≥_

2 _π_ diam( _D_ )Λ( _Dε_ )



��


_D_



Λ( _dz_ ) _f_ ( _z_ )



��


_Dε_



Λ( _dx_ )1[ _x,z_ ] _⊂D._



Now, for all _z_ _∈_ _D \ Dε_, using assumption (B2),



��


_Dε_


and for all _z_ _∈_ _Dε_,


��



1[ _x,z_ ] _⊂D_ Λ( _dx_ ) _≥_ Λ( _Lz_ ) _≥_ _[σ]_ _ε_ _[−]_ _[s]_ _ε_ [2][)] _[,]_
2 [(] _[t]_ [2]



_Dε_



1[ _x,z_ ] _⊂D_ Λ( _dx_ ) _≥_ Λ( _Dε ∩_ _B_ ( _z, ε_ )) _._



Since the map _z_ _�→_ Λ( _Dε∩B_ ( _z, ε_ )) is continuous and positive on the compact
set _Dε_, we have proved (4.15).


_Proof_ _of_ _Lemma_ _4.5._ Using twice the relation: for all bounded measurable
_f_, _k_ _≥_ 1, _t ≥_ 0, _x ∈_ _D_ and _u ∈_ _S_ [2],


E _x,u_ [ _f_ ( _Xt, Vt_ ); _Jk_ _≤_ _t < Jk_ +1]





_[≤]_ _[t][ −]_ _[s < J][k]_ []] _[,]_
_S_ [2] _[ σ]_ [(] _[dv]_ [)][E] _[x]_ [+] _[su,v]_ [[] _[f]_ [(] _[X][t][−][s][, V][t][−][s]_ [);] _[ J][k][−]_ [1]



=


we obtain




- _t_

_dsλe_ _[−][λs]_
0



E _x,u_ [ _f_ ( _Xt, Vt_ ); _J_ 2 _≤_ _t < J_ 3] = _λ_ [2] _e_ _[−][λt]_




- _t−s_

_dθf_ ( _x_ + _su_ + _θv_ + ( _t −_ _s −_ _θ_ ) _w, w_ ) _._
0


26





_S_ [2] _[ σ]_ [(] _[dv]_ [)]





_S_ [2] _[ σ]_ [(] _[dw]_ [)]




- _t_

_ds_
0


For all _x, y, z_ _∈_ R [2], we denote by [ _x, y, z_ ] the triangle of R [2] delimited by _x_,
_y_ and _z_ . Using the well-known fact that a point in [ _x, y, z_ ] with barycentric
coordinates distributed uniformly on the simplex is distributed uniformly
on [ _x, y, z_ ], we deduce that


E _x,u_ [ _f_ ( _Xt, Vt_ ); _J_ 2 _≤_ _t < J_ 3]



= _[λ]_ [2] _[t]_ [2]



_S_ [2] _[ σ]_ [(] _[dv]_ [)]




_[t]_  
2 _[e][−][λt]_



��


[ _u,v,w_ ]



Λ( _dz_ )
_f_ ( _x_ + _tz, w_ )
Λ([ _u, v, w_ ]) _[.]_





_S_ [2] _[ σ]_ [(] _[dw]_ [)]



Now, for all _u, v, w_ _∈_ _S_ [2],


Λ([ _u, v, w_ ]) = [1]

2 _[|][u][ −]_ _[w][| |][v][ −]_ _[v][′][| ≤|][u][ −]_ _[w][|][,]_


where _v_ _[′]_ is the orthogonal projection of _v_ on the line ( _u, w_ ) (see fig. 3), and
where we used the fact that _|v −_ _v_ _[′]_ _| ≤_ 2.


Figure 3: The triangle [ _u, v, w_ ] and the point _v_ _[′]_ .


27


Moreover, for fixed _t ≥_ 0, _x ∈_ _D_, _u, w_ _∈_ _S_ [2],



��


[ _u,vθ,w_ ]




- 2 _π_

_dθ_
0





_S_ [2] _[ σ]_ [(] _[dv]_ [)]



��


[ _u,v,w_ ]



_f_ ( _x_ + _tz, w_ ) Λ( _dz_ ) = [1]

2 _π_



_f_ ( _x_ + _tz, w_ )Λ( _dz_ )



��


_B_ (1)



= [1]

2 _π_




- 2 _π_

_dθ_
0



_f_ ( _x_ + _tz, w_ )1 _z∈_ [ _u,vθ,w_ ]Λ( _dz_ )



_uzwz_
_f_ ( _x_ + _tz, w_ ) [˘]

2 _π_ [Λ(] _[dz]_ [)] _[,]_



=



��


_B_ (1)



where _vθ_ = (cos _θ,_ sin _θ_ ) _∈_ R [2], _B_ ( _r_ ) is the ball centered at 0 of radius _r_ of
R [2], _uz_ (resp. _wz_ ) is the symmetric of _u_ (resp. _w_ ) with respect to _z_ in _S_ [2]

(see Fig. 4) and _uv_ ı is the length of the arc between _u_ and _v_ in _S_ [2] .





















Figure 4: Definition of _uz_, _wz_, _u_ ˘ _zwz_, _z_ 0, _u_ 0 and _w_ 0. The angle marked is

                                         larger than the one marked ).


Fix 0 _<_ _δ_ _<_ 1, and let _z_ 0 be the farthest point in _B_ ( _δ_ ) from _{u, w}_
(this point is unique except when the segment [ _u, w_ ] between _u_ and _w_ is a
diameter of _S_ [2] ). We set _u_ 0 = _uz_ 0 and _w_ 0 = _wz_ 0 (see Fig. 4). Note that
Thales’ theorem implies that

_|u_ 0 _−_ _w_ 0 _|_ = [1] _[ −]_ _[δ]_

1 + _δ_ _[|][u][ −]_ _[w][|][.]_


28


Then, for any _z_ _∈_ _B_ ( _δ_ ), we have _uz_ ’0 _w_ _≤_ _uzw_ ‘, where _xyz_ ‘ is the measure
of the angle formed by the segments [ _y, x_ ] and [ _y, z_ ]. Since in addition
_|z_ 0 _−_ _u_ 0 _|_ = _|z_ 0 _−_ _w_ 0 _|_ _≤_ 1 and _|z −_ _uz| ∧|z −_ _wz|_ _≥_ 1 _−_ _δ_, Thales’ theorem
yields

_|uz −_ _wz|_

_≥|u_ 0 _−_ _w_ 0 _|._
1 _−_ _δ_

Puting everything together, we deduce that


E _x,u_ [ _f_ ( _Xt, Vt_ ); _J_ 2 _≤_ _t < J_ 3]



_≥_ _[λ]_ [2] _[t]_ [2]



_S_ [2] _[ σ]_ [(] _[dw]_ [)]




_[t]_    
4 _π_ _[e][−][λt]_

[2] _[t]_ [2]  
4 _π_ _[e][−][λt]_



_f_ ( _x_ + _tz, w_ ) _[|][u][z][ −]_ _[w][z][|]_

_|u −_ _w|_ [Λ(] _[dz]_ [)]



_≥_ _[λ]_ [2] _[t]_ [2]



_S_ [2] _[ σ]_ [(] _[dw]_ [)]



��


_B_ (1)


��


_B_ (1)



_f_ ( _x_ + _tz, w_ ) [(1] _[ −|][z][|]_ [)][2]

1 + _|z|_ [Λ(] _[dz]_ [)] _[.]_



This ends the proof of Lemma 4.5.

### **5 Quasi-stationary distribution: proofs of the re-** **sults of Section 2**


This section is devoted to the proofs of Theorem 2.1 (Sections 5.1 and 5.2),
Corollary 2.2 (Section 5.3), Proposition 2.3 (Section 5.4) and Corollary 2.4
(Section 5.5). In Theorem 2.1, the implications (iii) _⇒_ (i) _⇒_ (ii) and (iv) _⇒_ (v) _⇒_ (vi)
are obvious so we only need to prove (ii) _⇒_ (iv) and (vi) _⇒_ (iii).


**5.1** **(ii)** **implies** **(iv)**


Assume that _X_ satisfies Assumption (A’). We shall prove the result assuming
(A1’) holds for _t_ 0 = 1. The extension to any _t_ 0 is immediate.


_Step 1:_ _control of the distribution at time 1,_ _conditionally on non-absorption_
_at_ _a_ _later_ _time._
Let us show that, for all _t ≥_ 1 and for all _x_ 1 _, x_ 2 _∈_ _E_, there exists a probability
measure _νx_ _[t]_ 1 _,x_ 2 [on] _[E]_ [such] [that,] [for] [all] [measurable] [set] _[A][ ⊂]_ _[E]_ [,]

P _xi_ ( _X_ 1 _∈_ _A | t < τ∂_ ) _≥_ _c_ 1 _c_ 2 _νx_ _[t]_ 1 _,x_ 2 [(] _[A]_ [)] _[,]_ [for] _[i]_ [ = 1] _[,]_ [ 2] _[.]_ (5.1)


Fix _x_ 1 _, x_ 2 _∈_ _E_, _i ∈{_ 1 _,_ 2 _}_, _t ≥_ 1 and a measurable subset _A ⊂_ _E_ . Using the
Markov property, we have


P _xi_ ( _X_ 1 _∈_ _A_ and _t < τ∂_ ) = E _xi_ [1 _A_ ( _X_ 1)P _X_ 1 ( _t −_ 1 _< τ∂_ )]

= E _xi_ [1 _A_ ( _X_ 1)P _X_ 1 ( _t −_ 1 _< τ∂_ ) _|_ 1 _< τ∂_ ] P _xi_ (1 _< τ∂_ )

_≥_ _c_ 1 _νx_ 1 _,x_ 2 (1 _A_ ( _·_ )P _·_ ( _t −_ 1 _< τ∂_ )) P _xi_ (1 _< τ∂_ ) _,_


29


by Assumption (A1’). Dividing both sides by P _xi_ ( _t < τ∂_ ), we deduce that

P _xi_ ( _X_ 1 _∈_ _A | t < τ∂_ ) _≥_ _c_ 1 _νx_ 1 _,x_ 2 (1 _A_ ( _·_ )P _·_ ( _t −_ 1 _< τ∂_ )) [P] P _[x]_ _x_ _[i]_ _i_ [ (1] ( _t < τ_ _[ < τ]_ _∂_ _[∂]_ ) [)] _[.]_


Using again the Markov property, we have



P _xi_ ( _t < τ∂_ ) _≤_ P _xi_ (1 _< τ∂_ ) sup

_y∈E_



P _y_ ( _t −_ 1 _< τ∂_ ) _,_



so that



P _xi_ ( _X_ 1 _∈_ _A | t < τ∂_ ) _≥_ _c_ 1



_νx_ 1 _,x_ 2 (1 _A_ ( _·_ )P _·_ ( _t −_ 1 _< τ∂_ ))

_._
sup _y∈E_ P _y_ ( _t −_ 1 _< τ∂_ )



Now Assumption (A2’) implies that the non-negative measure


_B_ _�→_ _[ν][x]_ [1] _[,x]_ [2][ (][1] _[B]_ [(] _[·]_ [)][P] _[·]_ [ (] _[t][ −]_ [1] _[ < τ][∂]_ [))]

sup _y∈E_ P _y_ ( _t −_ 1 _< τ∂_ )


has a total mass greater than _c_ 2. Therefore (5.1) holds with



_x_ _[t]_ 1 _,x_ 2 [(] _[B]_ [) =] _[ν][x]_ [1] _[,x]_ [2][ (][1] _[B]_ [(] _[·]_ [)][P] _[·]_ [ (] _[t][ −]_ [1] _[ < τ][∂]_ [))]



_ν_ _[t]_



P _νx_ 1 _,x_ 2 ( _t −_ 1 _< τ∂_ )



_Step_ _2:_ _exponential_ _contraction_ _for_ _Dirac_ _initial_ _distributions_
We now prove that, for all _x, y_ _∈_ _E_ and _T_ _≥_ 0


_∥_ P _x_ ( _XT_ _∈· | T_ _< τ∂_ ) _−_ P _y_ ( _XT_ _∈· | T_ _< τ∂_ ) _∥TV_ _≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][T]_ _[⌋]_ _._ (5.2)


Let us define, for all 0 _≤_ _s ≤_ _t ≤_ _T_ the linear operator _Rs,t_ _[T]_ [by]


_Rs,t_ _[T]_ _[f]_ [(] _[x]_ [) =][ E] _[x]_ [(] _[f]_ [(] _[X][t][−][s]_ [)] _[ |][ T]_ _[−]_ _[s < τ][∂]_ [)]

= E( _f_ ( _Xt_ ) _| Xs_ = _x,_ _T_ _< τ∂_ ) _,_


by the Markov property. For any _T_ _>_ 0, the family ( _Rs,t_ _[T]_ [)][0] _[≤][s][≤][t][≤][T]_ [is] [a]

Markov semi-group: we have, for all 0 _≤_ _u_ _≤_ _s_ _≤_ _t_ _≤_ _T_ and all bounded
measurable function _f_,



_R_ _[T]_



_u,s_ _[T]_ [(] _[R][T]_



_s,t_ _[T]_ _[f]_ [)(] _[x]_ [) =] _[ R][T]_



_u,t_ _[f]_ [(] _[x]_ [)] _[.]_



This can be proved as Lemma 12.2.2 in [15] or by observing that a Markov
process conditioned by an event in its tail _σ_ -field remains Markovian (but
no longer time-homogeneous).


30


For any _x_ 1 _, x_ 2 _∈_ _E_, we have by (5.1) that _δxiR_ _[T]_



_s,s_ _[T]_ +1 _[−]_ _[c]_ [1] _[c]_ [2] _[ν]_ _x_ _[T]_ 1 _[−]_ _,x_ _[s]_



For any _x_ 1 _, x_ 2 _∈_ _E_, we have by (5.1) that _δxiRs,s_ +1 _[−]_ _[c]_ [1] _[c]_ [2] _[ν]_ _x_ 1 _,x_ 2 [is] [a]

positive measure whose mass is 1 _−_ _c_ 1 _c_ 2, for _i_ = 1 _,_ 2. We deduce that




_[δ][x]_ 2 _[R]_ _s,s_ _[T]_ +1��� _TV_

_≤∥δx_ 1 _Rs,s_ _[T]_ +1



_x_ _[T]_ 1 _[−]_ _,x_ _[s]_ 2 _[∥][TV]_ [+] _[ ∥][δ][x]_ 2 _[R][T]_



��� _δx_ 1 _Rs,sT_ +1 _[−]_ _[δ][x]_ 2 _[R][T]_



_s,s_ +1



_s,s_ _[T]_ +1 _[−]_ _[c]_ [1] _[c]_ [2] _[ν]_ _x_ _[T]_ 1 _[−]_ _,x_ _[s]_



_s,s_ _[T]_ +1 _[−]_ _[c]_ [1] _[c]_ [2] _[ν]_ _x_ _[T]_ 1 _[−]_ _,x_ _[s]_



_≤∥δx_ 1 _Rs,s_ +1 _[−]_ _[c]_ [1] _[c]_ [2] _[ν]_ _x_ 1 _,x_ 2 _[∥][TV]_ [+] _[ ∥][δ][x]_ 2 _[R]_ _s,s_ +1 _[−]_ _[c]_ [1] _[c]_ [2] _[ν]_ _x_ 1 _,x_ 2 _[∥][TV]_

_≤_ 2(1 _−_ _c_ 1 _c_ 2) _._



Let _µ_ 1 _, µ_ 2 be two mutually singular probability measures on _E_ and any
_f_ _≥_ 0, we have



��� _µ_ 1 _Rs,sT_ +1 _[−]_ _[µ]_ [2] _[R]_ _s,s_ _[T]_ +1



��
_≤_
��� _TV_ _E_ [2]



��� _δxRs,sT_ +1 _[−]_ _[δ][y][R]_ _s,s_ _[T]_ +1



��� _TV_ _dµ_ 1 _⊗_ _dµ_ 2( _x, y_ )



_≤_ 2(1 _−_ _c_ 1 _c_ 2) = (1 _−_ _c_ 1 _c_ 2) _∥µ_ 1 _−_ _µ_ 2 _∥TV ._


Now if _µ_ 1 and _µ_ 2 are any two different probability measures (not necessarily mutually singular), one can apply the previous result to the mutually
singular probability measures ( _µ_ (1 _µ−_ 1 _µ−_ 2 _µ_ )2+)(+ _E_ ) [and] ( _µ_ (1 _µ−_ 1 _µ−_ 2 _µ_ )2 _−_ )( _−E_ ) [.] [Then]



( _µ_ 1 _−_ _µ_ 2)+
����� ( _µ_ 1 _−_ _µ_ 2)+( _E_ ) _[R][T]_



( _µ_ 1 _−_ _µ_ 2) _−_
_s,s_ _[T]_ +1 _[−]_
( _µ_ 1 _−_ _µ_ 2) _−_ ( _E_ ) _[R][T]_



_s,s_ +1



����� _TV_



_≤_ (1 _−_ _c_ 1 _c_ 2)



( _µ_ 1 _−_ _µ_ 2)+ ( _µ_ 1 _−_ _µ_ 2) _−_
����� ( _µ_ 1 _−_ _µ_ 2)+( _E_ ) _[−]_ ( _µ_ 1 _−_ _µ_ 2) _−_ ( _E_ ) ����� _TV_ _._



Since _µ_ 1( _E_ ) = _µ_ 2( _E_ ) = 1, we have ( _µ_ 1 _−_ _µ_ 2)+( _E_ ) = ( _µ_ 1 _−_ _µ_ 2) _−_ ( _E_ ). So
multiplying the last inequality by ( _µ_ 1 _−_ _µ_ 2)+( _E_ ), we deduce that



_∥_ ( _µ_ 1 _−_ _µ_ 2)+ _R_ _[T]_



_s,s_ _[T]_ +1 _[−]_ [(] _[µ]_ [1] _[−]_ _[µ]_ [2][)] _[−][R][T]_




[)] _[−][R]_ _s,s_ +1 _[∥][TV]_

_≤_ (1 _−_ _c_ 1 _c_ 2) _∥_ ( _µ_ 1 _−_ _µ_ 2)+ _−_ ( _µ_ 1 _−_ _µ_ 2) _−∥TV ._



Since ( _µ_ 1 _−_ _µ_ 2)+ _−_ ( _µ_ 1 _−_ _µ_ 2) _−_ = _µ_ 1 _−_ _µ_ 2, we obtain



_∥µ_ 1 _R_ _[T]_



_s,s_ _[T]_ +1 _[−]_ _[µ]_ [2] _[R][T]_



_s,s_ +1 _[∥][TV]_ _[≤]_ [(1] _[ −]_ _[c]_ [1] _[c]_ [2][)] _[∥][µ]_ [1] _[−]_ _[µ]_ [2] _[∥][TV]_ _[.]_



Using the semi-group property of ( _Rs,t_ _[T]_ [)] _[s,t]_ [, we deduce that, for any] _[ x, y]_ _[∈]_ _[E]_ [,]



_∥δxR_ 0 _[T]_



0 _[T]_ _,T_ _[−]_ _[δ][y][R]_ 0 _[T]_ _,T_ _[∥][TV]_ [=] _[ ∥][δ][x][R]_ 0 _[T]_ _,T_ _−_ 1 _[R]_ _T_ _[T]_ _−_ 1 _,T_ _[−]_ _[δ][y][R]_ 0 _[T]_



0 _[T]_ _,T_ _−_ 1 _[R]_ _T_ _[T]_ _−_ 1 _,T_ _[∥][TV]_



_≤_ (1 _−_ _c_ 1 _c_ 2) _∥δxR_ 0 _[T]_ _,T_ _−_ 1 _[−]_ _[δ][y][R]_ 0 _[T]_ _,T_ _−_ 1 _[∥][TV]_

_≤_ _. . ._ _≤_ 2 (1 _−_ _c_ 1 _c_ 2) _[⌊][T]_ _[⌋]_ _._


31


By definition of _R_ 0 _[T]_ _,T_ [,] [this] [inequality] [immediately] [leads] [to] [(5.2).]


_Step_ _3:_ _exponential_ _contraction_ _for_ _general_ _initial_ _distributions_
We prove now that inequality (5.2) extends to any pair of initial probability
measures _µ_ 1 _, µ_ 2 on _E_, that is, for all _T_ _≥_ 0,


_∥_ P _µ_ 1 ( _XT_ _∈· | T_ _< τ∂_ ) _−_ P _µ_ 2 ( _XT_ _∈· | T_ _< τ∂_ ) _∥TV_ _≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][T]_ _[⌋]_ _._ (5.3)


Let _µ_ 1 be a probability measure on _E_ and _x ∈_ _E_ . We have


_∥_ P _µ_ 1( _XT_ _∈· | T_ _< τ∂_ ) _−_ P _x_ ( _XT_ _∈· | T_ _< τ∂_ ) _∥TV_

1
= _[∈·]_ [)] _[ −]_ [P] _[µ]_ [1][(] _[T]_ _[< τ][∂]_ [)][P] _[x]_ [(] _[X][T]_ _[∈· |][ T]_ _[< τ][∂]_ [)] _[∥][TV]_
P _µ_ 1( _T_ _< τ∂_ ) _[∥]_ [P] _[µ]_ [1][(] _[X][T]_



1
_≤_
P _µ_ 1( _T_ _< τ∂_ )

1
_≤_
P _µ_ 1( _T_ _< τ∂_ )

1
_≤_
P _µ_ 1( _T_ _< τ∂_ )






_y∈E_




_y∈E_




_y∈E_



_∥_ P _y_ ( _XT_ _∈·_ ) _−_ P _y_ ( _T_ _< τ∂_ )P _x_ ( _XT_ _∈· | T_ _< τ∂_ ) _∥TV dµ_ 1( _y_ )


P _y_ ( _T_ _< τ∂_ ) _∥_ P _y_ ( _XT_ _∈· | T_ _< τ∂_ ) _−_ P _x_ ( _XT_ _∈· | T_ _< τ∂_ ) _∥TV dµ_ 1( _y_ )


P _y_ ( _T_ _< τ∂_ )2(1 _−_ _c_ 1 _c_ 2) _[⌊][T]_ _[⌋]_ _dµ_ 1( _y_ )



_≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][T]_ _[⌋]_ _._


The same computation, replacing _δx_ by any probability measure, leads
to (5.3).


_Step_ _4:_ _existence_ _and_ _uniqueness_ _of_ _a_ _quasi-stationary_ _distribution_ _for_ _X._
Let us first prove the uniqueness of the quasi-stationary distribution. If _α_ 1
and _α_ 2 are two quasi-stationary distributions, then we have P _αi_ ( _Xt_ _∈·|t_ _<_
_τ∂_ ) = _αi_ for _i_ = 1 _,_ 2 and any _t_ _≥_ 0. Thus, we deduce from inequality (5.3)
that

_∥α_ 1 _−_ _α_ 2 _∥TV_ _≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][t][⌋]_ _,_ _∀t ≥_ 0 _,_


which yields _α_ 1 = _α_ 2.

Let us now prove the existence of a QSD. By [28, Proposition 1], this
is equivalent to prove the existence of a quasi-limiting distribution for _X_ .
So we only need to prove that P _x_ ( _Xt_ _∈·|t_ _<_ _τ∂_ ) converges when _t_ goes to
infinity, for some _x ∈_ _E_ . We have, for all _s, t ≥_ 0 and _x ∈_ _E_,



_δxPt_ + _s_
P _x_ ( _Xt_ + _s_ _∈· | t_ + _s < τ∂_ ) =
_δxPt_ + _s_ 1 _E_



_δxPtPs_
=
_δxPtPs_ 1 _E_



_δxR_ 0 _[s]_
=



_δxR_ 0 _,s_ _[P][t]_

_δxR_ 0 _[s]_ _,s_ _[P][t]_ [1]



_δxPt_ + _s_ 1 _E_ _δxPtPs_ 1 _E_ _δxR_ 0 _[s]_ _,s_ _[P][t]_ [1] _[E]_

= P _δxR_ _[s]_ _[∈· |][ t < τ][∂]_ [)] _[,]_

[(] _[X][t]_



0 _[s]_ _,s_ [(] _[X][t]_ _[∈· |][ t < τ][∂]_ [)] _[,]_ (5.4)



32


where we use the identity _R_ 0 _[s]_ _,s_ _[f]_ [(] _[x]_ [) =] _PPss_ 1 _fE_ (( _xx_ )) [for] [the] [third] [equality.] [Hence]


_∥_ P _x_ ( _Xt_ _∈·|t < τ∂_ ) _−_ P _x_ ( _Xt_ + _s_ _∈·|t_ + _s < τ∂_ ) _∥TV_

= _∥_ P _x_ ( _Xt_ _∈·|t < τ∂_ ) _−_ P _δxR_ 0 _[s]_ _,s_ [(] _[X][t]_ _[∈·|][t < τ][∂]_ [)] _[∥][TV]_

_≤_ 2 (1 _−_ _c_ 1 _c_ 2) _[⌊][t][⌋]_ _−−−−−→_

_s,t→_ + _∞_ [0] _[.]_


In particular the sequence (P _x_ ( _Xt_ _∈· | t < τ∂_ )) _t≥_ 0 is a Cauchy sequence for
the total variation norm. The space of probability measures on _E_ equipped
with the total variation norm is complete, so P _x_ ( _Xt_ _∈·_ _|_ _t_ _<_ _τ∂_ ) converges
when _t_ goes to infinity to some probability measure _α_ on _E_ .

Finally Equation (2.3) follows from (5.3) with _µ_ 1 = _µ_ and _µ_ 2 = _α_ .
Therefore we have proved (iv) and the last statement of Theorem 2.1 concerning existence and uniqueness of a quasi-stationary distribution and the
explicit expression for _C_ and _γ_ .


**5.2** **(vi)** **implies** **(iii)**


Assume that (2.2) holds with some probability measure _α_ on _E_ . Let us
define



_ε_ ( _t_ ) = sup

_x∈E_



_∥_ P _x_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α∥TV_ _._



_Step_ _1:_ _ε_ ( _·_ ) _is_ _non-increasing_ _and_ _α_ _is_ _a_ _quasi-stationary_ _distribution_
For all _s, t ≥_ 0, _x ∈_ _E_ and _A ∈E_,


_|_ P _x_ ( _Xt_ + _s_ _∈_ _A | t_ + _s < τ∂_ ) _−_ _α_ ( _A_ )



=



E _x {_ 1 _t<τ∂_ P _Xt_ ( _s < τ∂_ ) [P _Xt_ ( _Xs_ _∈_ _A | s < τ∂_ ) _−_ _α_ ( _A_ )] _}_
����� P _x_ ( _t_ + _s < τ∂_ )



�����




_[∈]_ _[A][ |][ s < τ][∂]_ [)] _[ −]_ _[α]_ [(] _[A]_ [)] _[|}]_
_≤_ [E] _[x][ {]_ [1] _[t<τ][∂]_ [P] _[X][t]_ [(] _[s < τ][∂]_ [)] _[ |]_ [P] _[X][t]_ [(] _[X][s]_

P _x_ ( _t_ + _s < τ∂_ )
_≤_ _ε_ ( _s_ ) _._



Taking the supremum over _x_ and _A_, we deduce that the function _ε_ ( _·_ ) is
non-increasing. By (2.2), this implies that _ε_ ( _t_ ) goes to 0 when _t →_ + _∞_ . By
Step 4 above, _α_ is a quasi-stationary distribution and there exists _λ_ 0 _>_ 0
such P _α_ ( _t < τ∂_ ) = _e_ _[−][λ]_ [0] _[t]_ .


33


_Step_ _2:_ _proof_ _of_ _(A_ 2 _[′′]_ _)_ _for_ _µ_ = _α_
We define, for all _s ≥_ 0,




[P] _[x]_ [(] _[s < τ][∂]_ [)]
_A_ ( _s_ ) = [sup] _[x][∈][E]_




_[x][∈][E]_ [P] _[x]_ _[∂]_

= _e_ _[λ]_ [0] _[s]_ sup
P _α_ ( _s < τ∂_ ) _._ _x∈E_



_x∈E_



P _x_ ( _s < τ∂_ ) _._



Our goal is to prove that _A_ is bounded. The Markov property implies, for
_s ≤_ _t_,


P _x_ ( _t < τ∂_ ) = P _x_ ( _s < τ∂_ ) E (P _Xs_ ( _t −_ _s < τ∂_ ) _| s < τ∂_ ) _._


By (2.2), the total variation distance between _α_ and _Lx_ ( _Xs_ _|_ _s_ _<_ _τ∂_ ) is
smaller than _ε_ ( _s_ ), so



Ç



å



P _x_ ( _t < τ∂_ ) _≤_ P _x_ ( _s < τ∂_ )


For _s ≤_ _t_, we thus have



P _α_ ( _t −_ _s < τ∂_ ) + _ε_ ( _s_ ) sup

_y∈E_



P _y_ ( _t −_ _s < τ∂_ )



_._



_A_ ( _t_ ) _≤_ _A_ ( _s_ ) (1 + _ε_ ( _s_ ) _A_ ( _t −_ _s_ )) _._ (5.5)


The next lemma proves that



P _α_ ( _t < τ∂_ ) = _e_ _[−][λ]_ [0] _[t]_ _≥_ _c_ 2( _α_ ) sup P _x_ ( _t < τ∂_ ) (5.6)

_x∈E_



for the constant _c_ 2( _α_ ) = 1 _/_ sup _s>_ 0 _A_ ( _s_ ) and concludes Step 2.

**Lemma** **5.1.** _A_ _function_ _A_ : R+ _�→_ R+ _satisfying_ (5.5) _for_ _all_ _s_ _≤_ _t_ _is_
_bounded._


_Proof._ We introduce the non-decreasing function _ψ_ ( _t_ ) = sup0 _≤s≤t As._ It
follows from (5.5) that, for all _s ≤_ _u ≤_ _t_,


_A_ ( _u_ ) _≤_ _ψ_ ( _s_ ) (1 + _ε_ ( _s_ ) _ψ_ ( _t −_ _s_ )) _._


Since this inequality holds also for _u ≤_ _s_, we obtain for all _s ≤_ _t_,


_ψ_ ( _t_ ) _≤_ _ψ_ ( _s_ ) (1 + _ε_ ( _s_ ) _ψ_ ( _t −_ _s_ )) _._ (5.7)


By induction, for all _N_ _≥_ 1 and _s ≥_ 0,



_ψ_ ( _Ns_ ) _≤_ _ψ_ ( _s_ )



_N_ _−_ 1



_k_ =1



(1 + _ε_ ( _ks_ ) _ψ_ ( _s_ ))



_N_ _−_ 1



_k_ =1

_∞_



_k_ =1




  
_ε_ ( _ks_ )


  


_ε_ ( _ks_ )



_≤_ _ψ_ ( _s_ ) exp


_≤_ _ψ_ ( _s_ ) exp





_ψ_ ( _s_ )



_ψ_ ( _s_ )



_,_ (5.8)



34


where [�] _k_ _[∞]_ =1 _[ε]_ [(] _[ks]_ [)] _[ <][ ∞]_ [by] [(2.2).]

Since _ψ_ is non-decreasing, it is bounded.


_Remark_ 6 _._ Note that, under Assumption (v), _ε_ ( _t_ ) _≤_ _Ce_ _[−][γt]_ . Using the fact
that _ψ_ ( _s_ ) _≤_ _e_ _[λ]_ [0] _[s]_, we deduce from (5.8) that, for all _s >_ 0,



Ç



å


_._



_A_ ( _Ns_ ) _≤_ exp


This justifies (2.5) in Remark 1.



_λ_ 0 _s_ + _[Ce]_ [(] _[λ]_ [0] _[−][γ]_ [)] _[s]_



1 _−_ _e_ _[−][γs]_



_Step_ _3:_ _proof_ _of_ _(A_ 2 _[′′]_ _)_
Applying Step 3 of Section 5.1 with _µ_ 1 = _ρ_ and _δx_ = _α_, we easily obtain



_ε_ ( _t_ ) = sup
_ρ∈M_ 1( _E_ )



_∥_ P _ρ_ ( _Xt_ _∈· | t < τ∂_ ) _−_ _α∥TV_ _._



Let _µ_ be a probability measure on _E_ . For any _s_ _≥_ 0, let us define _µs_ ( _·_ ) =
P _µ_ ( _Xs_ _∈· | s < τ∂_ ). We have _∥µs −_ _α∥TV_ _≤_ _ε_ ( _s_ ) and so



P _µs_ ( _t −_ _s < τ∂_ ) _≥_ P _α_ ( _t −_ _s < τ∂_ ) _−_ _ε_ ( _s_ ) sup P _x_ ( _t −_ _s < τ∂_ )

_x∈E_



_≥_ _e_ _[−][λ]_ [0][(] _[t][−][s]_ [)] _−_ _[ε]_ [(] _[s]_ [)]

_c_ 2( _α_ ) _[e][−][λ]_ [0][(] _[t][−][s]_ [)]


by (5.6). Since _ε_ ( _s_ ) decreases to 0, there exists _s_ 0 such that _ε_ ( _s_ 0) _/c_ 2( _α_ ) =
1 _/_ 2. Using the Markov property, we deduce that, for any _t ≥_ _s_ 0,


P _µ_ ( _t < τ∂_ ) = P _µs_ 0 ( _t −_ _s_ 0 _< τ∂_ )P _µ_ ( _s_ 0 _< τ∂_ )

_≥_ _[e][−][λ]_ [0][(] _[t][−][s]_ [0][)] P _µ_ ( _s_ 0 _< τ∂_ ) _._

2


Therefore, by (5.6), we have proved that



P _µ_ ( _t < τ∂_ ) _≥_ _c_ 2( _µ_ ) sup

_x∈E_



P _x_ ( _t < τ∂_ )



for



_c_ 2( _µ_ ) = [1] _[< τ][∂]_ [)] _[ >]_ [ 0] _[.]_

2 _[c]_ [2][(] _[α]_ [)] _[e][λ]_ [0] _[s]_ [0][P] _[µ]_ [(] _[s]_ [0]


_Step_ _4:_ _construction_ _of_ _the_ _measure_ _ν_ _in_ _(A1)_
We define the measure _ν_ as the infimum of the family of measures ( _δxR_ 0 [2] _,_ _[t]_ 2 _t_ [)] _[x][∈][E]_ [,]

as defined in the next lemma, for a fixed _t_ such that _c_ 2( _α_ ) _≥_ 2 _ε_ ( _t_ ). To prove
( _A_ 1) for _t_ 0 = 2 _t_, we only need to check that _ν_ is a positive measure.


35


**Lemma** **5.2.** _Let_ ( _µx_ ) _x∈F_ _be_ _a_ _family_ _of_ _positive_ _measures_ _on_ _E_ _indexed_ _by_
_an_ _arbitrary_ _set_ _F_ _._ _For_ _all_ _A ∈E,_ _we_ _define_







_µ_ ( _A_ ) = inf




- _n_

 

_i_ =1



_µxi_ ( _Bi_ ) _| n ≥_ 1 _,_ _x_ 1 _, . . ., xn_ _∈_ _F,_ _B_ 1 _, . . ., Bn_ _∈E_ _partition_ _of_ _A_



_._



_Then_ _µ_ _is_ _the_ _largest_ _non-negative_ _measure_ _on_ _E_ _such_ _that_ _µ_ _≤_ _µx_ _for_ _all_
_x ∈_ _F_ _and_ _is_ _called_ _the_ _infimum_ _measure_ _of_ ( _µx_ ) _x∈F ._


_Proof_ _of_ _Lemma_ _5.2._ Clearly _µ_ ( _A_ ) _≥_ 0 for all _A_ _∈E_ and _µ_ ( _∅_ ) = 0. Let us
prove the _σ_ -additivity. Consider disjoints measurable sets _A_ 1 _, A_ 2 _, . . ._ and
define _A_ = _∪kAk_ . Let _B_ 1 _, . . ., Bn_ be a measurable partition of _A_ . Then



_n_



_i_ =1



_µxi_ ( _Bi_ ) =



_∞_ _n_

- 

_k_ =1 _i_ =1



_µxi_ ( _Bi ∩_ _Ak_ ) _≥_



_∞_



_k_ =1



_µ_ ( _Ak_ ) _._



Hence _µ_ ( _A_ ) _≥_ [�] _[∞]_



_µ_ ( _A_ ) _≥_ [�] _k_ =1 _[µ]_ [(] _[A][k]_ [).]

Fix _K_ _≥_ 1 and _ϵ_ _>_ 0. For all _k_ _∈{_ 1 _, . . ., K}_, let ( _B_ _[k]_



Fix _K_ _≥_ 1 and _ϵ_ _>_ 0. For all _k_ _∈{_ 1 _, . . ., K}_, let ( _Bi_ [)] _i∈{_ 1 _,...,nk}_ [be] [a]

partition of _Ai_ and ( _x_ _[k]_ _i_ [)] _i∈{_ 1 _,...,nk}_ [be] [such] [that]



_i_ [)] _i∈{_ 1 _,...,nk}_ [be] [such] [that]




_[.]_
2 _[k]_



_µ_ ( _Ak_ ) _≥_



_nk_



_i_ =1



_µxk_



_ki_ [(] _[B]_ _i_ _[k]_



_i_ _[k]_ [)] _[ −]_ _[ϵ]_



Then



_K_



_k_ =1




- _nk_

 

_i_ =1




  - _K_

_≥_ _µ_ 
_k_ =1




 
_Ak_







2 _[k]_



_µ_ ( _Ak_ ) _≥_



_K_



_k_ =1



_µxk_



_ki_ [(] _[B]_ _i_ _[k]_



_i_ _[k]_ [)] _[ −]_ _[ϵ]_

_[k]_




_−_ _ϵ._



Since, for any _x_ 0 _∈_ _F_,


_µ_ ( _A_ ) _≤_ _µ_




- _K_

 

_k_ =1



_Ak_







_K_



_k_ =1



_Ak_







+ _µx_ 0





_A \_



_,_



_k_ =1 _[A][k]_



choosing _K_ large enough, _µ_ ( _A_ ) _≤_ _µ_ _∪k_ =1 _[A][k]_ + _ϵ_ . Combining this with the

previous inequality, we obtain



choosing _K_ large enough, _µ_ ( _A_ ) _≤_ _µ_



Ä



_∪_ _[K]_



ä



_µ_ ( _A_ ) _≥_



_∞_

- _µ_ ( _Ak_ ) _≥_ _µ_ ( _A_ ) _−_ 2 _ϵ._

_k_ =1



This concludes the proof that _µ_ is a non-negative measure.


36


Let us now prove that _µ_ is the largest non-negative measure on _E_ such
that _µ ≤_ _µx_ for all _x ∈_ _F_ . Let _µ_ ˆ be another measure such that _µ_ ˆ _≤_ _µx_ . Then,
for all _A ∈E_ and _B_ 1 _, . . ., Bn_ a measurable partition of _A_ and _x_ 1 _, . . ., xn_ _∈_ _F_,



_µ_ ˆ( _A_ ) =



_n_



_i_ =1



_µ_ ˆ( _Bi_ ) _≤_



_n_

- _µxi_ ( _Bi_ ) _._

_i_ =1



Taking the infimum over ( _Bi_ ) and ( _xi_ ) implies that _µ_ ˆ _≤_ _µ_ .


Let us now prove that _ν_ is a positive measure. By (5.4), for any _x_ _∈_ _E_,
_t ≥_ 0 and _A ⊂_ _E_ measurable,


_δxR_ 0 [2] _,_ _[t]_ 2 _t_ [(] _[A]_ [) =][ P] _δxR_ 0 _[t]_ _,t_ [(] _[X][t]_ _[∈]_ _[A][|][t < τ][∂]_ [)]



=




_E_ [P] _[y]_ [(] _[X][t]_ _[∈]_ _[A]_ [)] _[δ][x][R][t]_




_E_ [P] _[y]_ [(] _[X][t]_ _[∈]_ _[A]_ [)] _[δ][x][R]_ 0 _,t_ [(] _[dy]_ [)]

 _E_ [P] _[y]_ [(] _[t < τ][∂]_ [)] _[δ][x][R]_ 0 _[t]_ _,t_ [(] _[dy]_ [)]



0 _[t]_ _,t_ [(] _[dy]_ [)] _[.]_



By Step 2, we have




        0 [2] _,_ _[t]_ 2 _t_ [(] _[A]_ [)] _[ ≥]_ _[c]_ [2][(] _[α]_ [)] _[e][λ]_ [0] _[t]_



_δxR_ 0 [2] _,_ _[t]_



_E_



P _y_ ( _Xt_ _∈_ _A_ ) _δxR_ 0 _[t]_ _,t_ [(] _[dy]_ [)] _[.]_



We set _ν_ [+]



_t,x_ [+] [=] [(] _[α]_ _[−]_ _[δ][x][R][t]_



We set _νt,x_ [=] [(] _[α]_ _[−]_ _[δ][x][R]_ 0 _,t_ [)][+][.] Using the inequality (between measures)

_δxR_ 0 _[t]_ _,t_ _[≥]_ _[α][ −]_ _[ν]_ _t,x_ [+] [,]



0 _[t]_ _,t_ _[≥]_ _[α][ −]_ _[ν]_ _t,x_ [+] [,]




              0 [2] _,_ _[t]_ 2 _t_ [(] _[A]_ [)] _[ ≥]_ _[c]_ [2][(] _[α]_ [)] _[α]_ [(] _[A]_ [)] _[ −]_ _[c]_ [2][(] _[α]_ [)] _[e][λ]_ [0] _[t]_



_δxR_ 0 [2] _,_ _[t]_



_E_



P _y_ ( _Xt_ _∈_ _A | t < τ∂_ )P _y_ ( _t < τ∂_ ) _νt,x_ [+] [(] _[dy]_ [)] _[.]_



Since _νt,x_ [+] [is] [a] [positive] [measure,] [Step] [2] [implies] [again]




          0 [2] _,_ _[t]_ 2 _t_ [(] _[A]_ [)] _[ ≥]_ _[c]_ [2][(] _[α]_ [)] _[α]_ [(] _[A]_ [)] _[ −]_



_δxR_ 0 [2] _,_ _[t]_



_E_



P _y_ ( _Xt_ _∈_ _A | t < τ∂_ ) _νt,x_ [+] [(] _[dy]_ [)]



ä



= _c_ 2( _α_ ) _α_ ( _A_ ) _−_



_δyR_ 0 _[t]_ _,t_ [(] _[A]_ [)] _[ν]_ _t,x_ [+] [(] _[dy]_ [)]



_t,x_ [(] _[E]_ [)]






_E_



_α_ ( _A_ ) _−_



ä
0 _[t]_ _,t_ [(] _[A]_ [)] _[ −]_ _[α]_ [(] _[A]_ [)]



_νt,x_ [+] [(] _[dy]_ [)]



Ä



_≥_



Ä



_c_ 2( _α_ ) _−_ _ν_ [+]







_δyR_ _[t]_



ä
0 _[t]_ _,t_ [(] _[A]_ [)] _[ −]_ _[α]_ [(] _[A]_ [)]



_E_



_t,x_ [(] _[dy]_ [)] _[,]_






_E_



+ _[ν]_ [+]



_≥_ ( _c_ 2( _α_ ) _−_ _ε_ ( _t_ )) _α_ ( _A_ ) _−_



Ä



_δyR_ _[t]_



where the inequality _ν_ [+]



_t,x_ [+] [(] _[E]_ [)] _[≤]_ _[ε]_ [(] _[t]_ [)] [follows] [from] [(2.2).] Moreover _νt,x_ [+]



where the inequality _νt,x_ [(] _[E]_ [)] _[≤]_ _[ε]_ [(] _[t]_ [)] [follows] [from] [(2.2).] Moreover _νt,x_ [=]

( _α −_ _δxR_ 0 _[t]_ _,t_ [)][+] _[≤]_ _[α]_ [,] [therefore]



0 _,t_ [)][+] _[≤]_ _[α]_ [,] [therefore]



ä
0 _[t]_ _,t_ [(] _[A]_ [)] _[ −]_ _[α]_ [(] _[A]_ [)]




              0 [2] _,_ _[t]_ 2 _t_ [(] _[A]_ [)] _[ ≥]_ [(] _[c]_ [2][(] _[α]_ [)] _[ −]_ _[ε]_ [(] _[t]_ [))] _[ α]_ [(] _[A]_ [)] _[ −]_



Ä



+ _[α]_ [(] _[dy]_ [)] _[.]_



_δxR_ 0 [2] _,_ _[t]_



_E_



_δyR_ _[t]_



37


Hence, for all _B_ 1 _, . . ., Bn_ a measurable partition of _E_ and all _x_ 1 _, . . ., xn_ _∈_ _E_,



_n_



_i_ =1



ä
0 _[t]_ _,t_ [(] _[B][i]_ [)] _[ −]_ _[α]_ [(] _[B][i]_ [)]




               0 [2] _,_ 2 _t_ _[t]_ [(] _[B][i]_ [)] _[ ≥]_ [(] _[c]_ [2][(] _[α]_ [)] _[ −]_ _[ε]_ [(] _[t]_ [))] _[ α]_ [(] _[E]_ [)] _[ −]_



Ä



_δxiR_ 0 [2]



_E_



+ _[α]_ [(] _[dy]_ [)] _[.]_



_n_



_i_ =1



_δyR_ _[t]_



Now



_n_



_i_ =1



Ä



ä
0 _[t]_ _,t_ [(] _[B][i]_ [)] _[ −]_ _[α]_ [(] _[B][i]_ [)]



_δyR_ _[t]_



+ _[≤]_



��� _δyR_ 0 _t_ _,t_ [(] _[B][i]_ [)] _[ −]_ _[α]_ [(] _[B][i]_ [)] ��� _TV_ _≤_ _ε_ ( _t_ ) _._



Therefore _ν_ ( _E_ ) _≥_ _c_ 2( _α_ ) _−_ 2 _ε_ ( _t_ ) _>_ 0.

This concludes the proof of Theorem 2.1.


**5.3** **Proof** **of** **Corollary** **2.2**


Assume that the hypotheses of Theorem 2.1 are satisfied and let _µ_ 1 _, µ_ 2 be
two probability measures and _t_ _≥_ 0. Without loss of generality, we assume
that P _µ_ 1( _t < τ∂_ ) _≥_ P _µ_ 2( _t < τ∂_ ) and prove that

_∥_ P _µ_ 1 ( _Xt_ _∈· | t < τ∂_ ) _−_ P _µ_ 2 ( _Xt_ _∈· | t < τ∂_ ) _∥≤_ [(1] _[ −]_ _[c]_ [1] _[c]_ [2][)] _[⌊][t/t]_ [0] _[⌋]_ _∥µ_ 1 _−_ _µ_ 2 _∥TV ._

_c_ 2( _µ_ 1)


Using the relation


_µ_ 1 _Pt_ = ( _µ_ 1 _−_ ( _µ_ 1 _−_ _µ_ 2)+) _Pt_ + ( _µ_ 1 _−_ _µ_ 2)+ _Pt,_


the similar one for _µ_ 2 _Pt_ and _µ_ 1 _−_ ( _µ_ 1 _−_ _µ_ 2)+ = _µ_ 2 _−_ ( _µ_ 2 _−_ _µ_ 1)+, we can write



_µ_ 1 _Pt_
_µ_ 1 _Pt_ 1 _E_



_µ_ 2 _Pt_

_−_
_µ_ 2 _Pt_ 1 _E_



= _α_ 1 _Pt −_ _α_ 2 _Pt,_ (5.9)



where _α_ 1 and _α_ 2 are the positive measures defined by

_α_ 1 = [(] _[µ]_ [1] _[ −]_ _[µ]_ [2][)][+]

_µ_ 1 _Pt_ 1 _E_


and



1

_−_
_µ_ 1 _Pt_ 1 _E_



_α_ 2 = [(] _[µ]_ [2] _[ −]_ _[µ]_ [1][)][+]

_µ_ 2 _Pt_ 1 _E_



ã



+



Å
1
_µ_ 2 _Pt_ 1 _E_



_×_ ( _µ_ 1 _−_ ( _µ_ 1 _−_ _µ_ 2)+) _._



We immediately deduce from(5.9), that _α_ 1 _Pt_ 1 _E_ = _α_ 2 _Pt_ 1 _E_, so that



_α_ 2
_Pt −_
_α_ 2 _Pt_ 1 _E_



_α_ 1 _α_ 2

= _α_ 1 _Pt_ 1 _E_ _Pt −_ _Pt_

���� _α_ 1 _Pt_ 1 _E_ _α_ 2 _Pt_ 1 _E_ ���� _TV_

_≤_ 2(1 _−_ _c_ 1 _c_ 2) _[⌊][t/t]_ [0] _[⌋]_ _α_ 1 _Pt_ 1 _E._



_∥α_ 1 _Pt −_ _α_ 2 _Pt∥TV_ = _α_ 1 _Pt_ 1 _E_



_α_ 1
���� _α_ 1 _Pt_ 1 _E_



_Pt_



38


Since



_α_ 1 _Pt_ 1 _E_ = [(] _[µ]_ [1] _[ −]_ _[µ]_ [2][)][+] _[P][t]_ [1] _[E]_

_µ_ 1 _Pt_ 1 _E_



_≤_ ( _µ_ 1 _−_ _µ_ 2)+( _E_ )



sup _ρ∈M_ 1( _E_ ) _ρPt_ 1 _E_

_µ_ 1 _Pt_ 1 _E_



_≤_ _[∥][µ]_ [1] _[ −]_ _[µ]_ [2] _[∥][TV]_

2 _c_ 2( _µ_ 1)



by definition of _c_ 2( _µ_ 1), the proof of Corollary 2.2 is complete.


**5.4** **Proof** **of** **Proposition** **2.3**


_Step_ _1:_ _Existence_ _of_ _η._
For all _x ∈_ _E_ and _t ≥_ 0, we set


_ηt_ ( _x_ ) = [P] _[x]_ [(] _[t < τ][∂]_ [)]

P _α_ ( _t < τ∂_ ) [=] _[ e][λ]_ [0] _[t]_ [P] _[x]_ [(] _[t < τ][∂]_ [)] _[.]_


By the Markov property


_ηt_ + _s_ ( _x_ ) = _e_ _[λ]_ [0][(] _[t]_ [+] _[s]_ [)] E _x_ (1 _t<τ∂_ P _Xt_ ( _s < τ∂_ ))

= _ηt_ ( _x_ )E _x_ ( _ηs_ ( _Xt_ ) _| t < τ∂_ ) _._


By (A2 _[′′]_ ), - _E_ _[η][s]_ [(] _[y]_ [)] _[ρ]_ [(] _[dy]_ [)] [is] [uniformly] [bounded] [by] [1] _[/c]_ [2][(] _[α]_ [)] [in] _[s]_ [and] [in] _[ρ]_ _[∈]_

_M_ 1( _E_ ). Therefore, by (2.1),


_C_
_|_ E _x_ ( _ηs_ ( _Xt_ ) _| t < τ∂_ ) _−_ _α_ ( _ηs_ ) _| ≤_
_c_ 2( _α_ ) _[e][−][γt][.]_


Since, _α_ ( _ηs_ ) = 1, we obtain



sup
_x∈E_



_C_
_|ηt_ + _s_ ( _x_ ) _−_ _ηt_ ( _x_ ) _| ≤_

_[e][−][γt][.]_
_c_ 2( _α_ ) [2]



That implies that ( _ηt_ ) _t≥_ 0 is a Cauchy family for the uniform norm and hence
converges uniformly to a bounded limit _η_ . By Lebesgue’s theorem, _α_ ( _η_ ) = 1.

It only remains to prove that _η_ ( _x_ ) _>_ 0 for all _x ∈_ _E_ . This is an immediate
consequence of (A2 _[′′]_ ).


_Step_ _2:_ _Eigenfunction_ _of_ _the_ _infinitesimal_ _generator._
We prove now that _η_ belongs to the domain of the infinitesimal generator _L_
of the semi-group ( _Pt_ ) _t≥_ 0 and that


_Lη_ = _−λ_ 0 _η._ (5.10)


39


For any _h >_ 0, we have by the dominated convergence theorem and Step 1,



_Phη_ ( _x_ ) = E _x_ ( _η_ ( _Xh_ )) = lim

_t→∞_



E _x_ (P _Xh_ ( _t < τ∂_ ))

_._
P _α_ ( _t < τ∂_ )



We have P _α_ ( _t < τ∂_ ) = _e_ _[−][λ]_ [0] _[h]_ P _α_ ( _t_ + _h < τ∂_ ). Hence, by the Markov property,




[P] _[x]_ [(] _[t]_ [ +] _[ h < τ][∂]_ [)]

lim

_t→∞_ _[e][−][λ]_ [0] _[h]_ P ( _t_ + _h < τ_ )



_Phη_ ( _x_ ) = lim



P _α_ ( _t_ + _h < τ∂_ )



= _e_ _[−][λ]_ [0] _[h]_ _η_ ( _x_ ) _._


Since _η_ is uniformly bounded, it is immediate that



_Phη −_ _η_

_h_



_−−−→∥·∥∞_

_h→_ 0 _[−][λ]_ [0] _[η.]_



By definition of the infinitesimal generator, this implies that _η_ belongs to
the domain of _L_ and that (5.10) holds.


**5.5** **Proof** **of** **Corollary** **2.4**


Since _Lf_ = _λf_, we have E _x_ ( _f_ ( _Xt_ )) = _Ptf_ ( _x_ ) = _e_ _[λt]_ _f_ ( _x_ ). When _f_ ( _∂_ ) = 0,
taking _x_ = _∂_, we see that _λ_ = 0 and, taking _x_ = _∂_, the left hand side
converges to _f_ ( _∂_ ) and thus _f_ is constant. So let us assume that _f_ ( _∂_ ) = 0.
By property (v),


_Ptf_ ( _x_ )
_Pt_ 1 _E_ ( _x_ ) _[−]_ _[α]_ [(] _[f]_ [)] _[ −−−−→]_ _t→_ + _∞_ [0]


uniformly in _x ∈_ _E_ and exponentially fast. Assume first that _α_ ( _f_ ) = 0, then
by Proposition 2.3,



_e_ [(] _[λ]_ [+] _[λ]_ [0][)] _[t]_ _f_ ( _x_ )



_−−−−→_ _[∀][x][ ∈]_ _[E.]_

_t→_ + _∞_ _[α]_ [(] _[f]_ [)] _[,]_



_−−−−→_
_η_ ( _x_ ) _t→_ + _∞_



We deduce that _λ_ = _−λ_ 0 and _f_ ( _x_ ) = _α_ ( _f_ ) _η_ ( _x_ ) for all _x ∈_ _E ∪{∂}_ . Assume
finally that _α_ ( _f_ ) = 0, then, using (2.4) to give a lower bound for 1 _/Pt_ 1 _E_ ( _x_ ),
we deduce that

_c_ 2( _α_ ) _e_ [(] _[γ]_ [+] _[λ]_ [+] _[λ]_ [0][)] _[t]_ _f_ ( _x_ ) _≤_ _[e][γt][P][t][f]_ [(] _[x]_ [)] _[∀][x][ ∈]_ _[E,]_

_Pt_ 1 _E_ ( _x_ ) _[,]_


where the right hand side is bounded by property (v) of Theorem 2.1. Thus
_γ_ + _λ_ + _λ_ 0 _≤_ 0.


40


### 6 Q -process: proofs of the results of Section 3

We first prove Theorem 3.1 in Subsection 6.1 and then Theorem 3.2 in
Subsection 6.2.


**6.1** **Proof** **of** **Theorem** **3.1**


_Step_ _1:_ _existence_ _of the_ _Q-process_ Q _x_ _and_ _expression_ _of its_ _transition_ _kernel._
We introduce Γ _t_ = 1 _t<τ∂_ and define the probability measure


Γ _t_

_Q_ [Γ] _t_ _[,x]_ = E _x_ (Γ _t_ ) [P] _[x][,]_


so that the _Q_ -process exists if and only if _Q_ [Γ] _t_ _[,x]_ admits a proper limit when

_t →∞_ . We have by the Markov property



E _x_ (Γ _t_ _| Fs_ )



(Γ _t_ _| Fs_ ) = [1] _[s<τ][∂]_ [P] _[X][s]_ [ (] _[t][ −]_ _[s < τ][∂]_ [)]

E _x_ (Γ _t_ ) P _x_ ( _t < τ∂_ )




_[s]_ _._

P _x_ ( _t < τ∂_ )



By Proposition 2.3, this is uniformly bounded and converges almost surely
to

_Ms_ := 1 _s<τ∂_ _e_ _[λ]_ [0] _[s]_ _[η]_ _η_ [(] ( _[X]_ _x_ _[s]_ ) [)] _[.]_


By the dominated convergence Theorem, we obtain that


E _x_ ( _Ms_ ) = 1 _._


By the penalisation’s theorem of Roynette, Vallois and Yor [32, Theorem 2.1], these two conditions imply that _M_ is a martingale under P _x_ and
that _Q_ [Γ] _t_ _[,x]_ (Λ _s_ ) converges to E _x_ ( _Ms_ 1Λ _s_ ) for all Λ _s_ _∈Fs_ when _t_ _→∞_ . This

means that Q _x_ is well defined and



_d_ Q _x_

_d_ P _x_ _Fs_



= _Ms._



In particular, the transition kernel of the _Q_ -process is given by


_p_ ˜( _x_ ; _t, dy_ ) = _e_ _[λ]_ [0] _[t][ η]_ [(] _[y]_ [)]

_η_ ( _x_ ) _[p]_ [(] _[x]_ [;] _[ t, dy]_ [)] _[.]_


Let us now prove that (Q _x_ ) _x∈E_ defines a Markov process, that is


EQ _x_ ( _f_ ( _Xt_ ) _| Fs_ ) = EQ _x_ ( _f_ ( _Xt_ ) _| Xs_ ) _,_


41


for all _s_ _<_ _t_ and all _f_ _∈B_ ( _E_ ). One easily checks from the definition of the
conditional expectation that


_Ms_ EQ _x_ ( _f_ ( _Xt_ ) _| Fs_ ) = E _x_ ( _Mtf_ ( _Xt_ ) _| Fs_ )


By definition of _Mt_ and by the Markov property of P _x_, we deduce that


_Ms_ EQ _x_ ( _f_ ( _Xt_ ) _| Fs_ ) = E _x_ ( _Mtf_ ( _Xt_ ) _| Xs_ ) _._


Since E _x_ ( _Mtf_ ( _Xt_ ) _| Xs_ ) = _Ms_ EQ _x_ ( _f_ ( _Xt_ ) _| Xs_ ), this implies the Markov
property for the _Q_ -process. The same proof gives the strong Markov property of _X_ under (Q _x_ ) _x∈E_ provided that _X_ is strong Markov under (P _x_ ) _x∈E_ .

This concludes parts _i_ ) and _ii_ ) of Theorem 3.1.


_Step_ _2:_ _exponential_ _ergodicity_ _of_ _the_ _Q-process._
Let us first check that _β_ is invariant for _X_ under Q. By (2.6) and (3.1), we
have for all _t ≥_ 0 and _ϕ ∈B_ ( _E_ )


_α_ ( _ηP_ [˜] _tϕ_ ) = _e_ _[λ]_ [0] _[t]_ _α_ ( _Pt_ ( _ηϕ_ )) = _α_ ( _ηϕ_ ) _._


Since _η_ is bounded, _β_ is well defined and is an invariant distribution for _X_
under Q.

By (5.1) and the semi-group property of ( _Rs,t_ _[T]_ [)] _[s,t]_ [, we have for all] _[ µ]_ [1] _[, µ]_ [2] _[∈]_

_M_ 1( _E_ ) and all _t ≤_ _T_


��� _µ_ 1 _R_ 0 _T,t_ _[−]_ _[µ]_ [2] _[R]_ 0 _[T]_ _,t_ ��� _TV_ _≤_ (1 _−_ _c_ 1 _c_ 2) _⌊t/t_ 0 _⌋∥µ_ 1 _−_ _µ_ 2 _∥TV ._


By definition of _R_ 0 _[T]_ _,t_ [and by dominated convergence when] _[ T]_ _[→∞]_ [, we obtain]


_∥_ Q _µ_ 1( _Xt_ _∈·_ ) _−_ Q _µ_ 2( _Xt_ _∈·_ )) _∥TV_ _≤_ (1 _−_ _c_ 1 _c_ 2) _[⌊][t/t]_ [0] _[⌋]_ _∥µ_ 1 _−_ _µ_ 2 _∥TV ._


Taking _µ_ 2 = _β_, this implies that _X_ is exponentially ergodic under Q with
unique invariant distribution _β_ .


**6.2** **Proof** **of** **Theorem** **3.2**


_Step_ _1:_ _computation_ _of_ _L_ [˜] _[w]_ _and_ _a_ _first_ _inclusion_ _in_ (3.2) _._
Let us first show that



®



´



_D_ ( _L_ [˜] _[w]_ ) _⊃_



_f_ _∈B_ ( _E_ ) _,_ _ηf_ _∈D_ ( _L_ _[w]_ ) and _[L][w]_ [(] _[ηf]_ [)]



is bounded
_η_



_._



42


Let _f_ belong to the set in the r.h.s. of the last equation. We have



_P_ ˜ _hf_ _−_ _f_



_Ph_ ( _ηf_ ) _−_ _ηf_




_−_ _f_

= _[e][λ]_ [0] _[h]_
_h_ _η_



) _−_ _ηf_

+ _f_ _[e][λ]_ [0] _[h][ −]_ [1]
_h_ _h_



_._ (6.1)
_h_



_η_



So, obviously,



_P_ ˜ _hf_ _−f_ converges pointwise to _L_ [˜] _[w]_ _f_ . By [19, I.1.15.C],

_h_



_Pt_ ( _ηf_ ) _−_ _ηf_ =




- _t_

_PsL_ _[w]_ ( _ηf_ ) _ds._
0



Since _|L_ _[w]_ ( _ηf_ ) _| ≤_ _Cη_ for some constant _C_ _>_ 0 and _Psη_ = _e_ _[λ]_ [0] _[s]_ _η_, we obtain



_|Pt_ ( _ηf_ ) _−_ _ηf_ _| ≤_ _C_ _[e][λ]_ [0] _[t][ −]_ [1]

_λ_ 0



_η._



Therefore the r.h.s. of (6.1) is uniformly bounded. Finally, _L_ [˜] _[w]_ _f_ is the
b.p.–limit of _P_ ˜ _hf_ _−f_ .



_P_ ˜ _hf_ _−f_



b.p.–limit of _h_ .

_h_
It only remains to check that b.p.-lim _P_ [˜] _hL_ [˜] _[w]_ _f_ = _L_ [˜] _[w]_ _f_ . Since _L_ [˜] _[w]_ _f_ is
bounded, we only have to prove the pointwise convergence. We have



_η_ _[P][h][L][w]_ [(] _[ηf]_ [)]



_P_ ˜ _h_ ˜ _L_ _[w]_ _f_ = _λ_ 0 ˜ _Phf_ + _P_ ˜ _h_



_L_ _[w]_ ( _ηf_ )



( _ηf_ )

= _λ_ 0 _P_ [˜] _hf_ + _[e][λ]_ [0] _[h]_
_η_ _η_



where the last equality comes from (3.1). Since _ηf_ _∈D_ ( _L_ _[w]_ ), the pointwise
convergence is clear.
_Step_ _2:_ _the_ _second_ _inclusion_ _in_ (3.2) _._
Let _f_ _∈D_ ( _L_ [˜] _[w]_ ). We have b.p.–convergence in (6.1) and, since _η_ and _f_ are
bounded, _[P][h]_ [(] _[ηf]_ [)] _[−][ηf]_ b.p.–converges to some limit _g_ _∈B_ ( _E ∪{∂}_ ) (recall that

_h_
by convention _ηf_ ( _∂_ ) = 0) such that


_g_ = _ηL_ [˜] _[w]_ _f_ _−_ _λ_ 0 _ηf._


Let us check that b.p.-lim _Phg_ = _g_ . Since _g_ is bounded, we only have to
prove the pointwise convergence. We have

_Phg_ = _Ph_ ( _ηL_ [˜] _[w]_ _f_ ) _−_ _λ_ 0 _Ph_ ( _ηf_ ) = _ηe_ _[−][λ]_ [0] _[h]_ [ ˜] _PhL_ [˜] _[w]_ _f_ _−_ _λ_ 0 _Ph_ ( _ηf_ ) _,_


by (3.1). Since _f_ _∈D_ ( _L_ [˜] _[w]_ ), the first term converges pointwise _ηL_ [˜] _[w]_ _f_ . The
second term converges to _−λ_ 0 _ηf_ since we have proved the b.p.–convergence
of _[P][h]_ [(] _[ηf]_ [)] _[−][ηf]_ . We deduce that

_h_


b.p.- lim _[−]_ _[λ]_ [0] _[ηf]_ [=] _[ g.]_

_h→_ 0 _[P][h]_ [(] _[g]_ [) =] _[ η]_ [ ˜] _[L][w][f]_


43


Thus _ηf_ _∈D_ ( _L_ _[w]_ ) and _L_ _[w]_ ( _ηf_ ) = _ηL_ [˜] _[w]_ _f_ _−_ _λ_ 0 _ηf_, so that _|L_ _[w]_ ( _ηf_ ) _|_ _≤_ _Cη_ for
some constant _C_ _>_ 0.
_Step_ _3:_ _characterization_ _of_ ( _P_ [˜] _t_ ) _by_ _L_ [˜] _[w]_

We assume that _E_ is a topological space and that _E_ is the Borel _σ_ -field. By

[19, Thm II.2.3], the result follows if ( _P_ [˜] _t_ ) is stochastically continuous, _i.e._,
for all open set _U_ _⊂_ _E_ and all _x ∈_ _U_,


_P_ ˜ _h_ 1 _U_ ( _x_ ) _−−−→_

_h→_ 0 [1] _[.]_


By (3.1), we have



_P_ ˜ _t_ 1 _U_ _c_ ( _x_ ) = _[e][λ]_ [0] _[t]_



_Pt_ (1 _U_ _c_ )( _x_ ) _._
_η_ ( _x_ )




_[e][λ]_ [0] _[t]_

_η_ ( _x_ ) _[P][t]_ [(] _[η]_ [1] _[U]_ _[c]_ [)(] _[x]_ [)] _[ ≤]_ _[e][λ]_ [0] _η_ _[t]_ ( _[∥]_ _x_ _[η]_ ) _[∥][∞]_



The results follows from the assumption (3.3).


**Acknowledgements:** We are grateful to the anonymous referee for constructive comments and suggestions.

### **References**


[1] K. B. Athreya and P. E. Ney. _Branching_ _processes_ . Springer-Verlag,

New York, 1972. Die Grundlehren der mathematischen Wissenschaften,
Band 196.


[2] F. Bachoc, A. Bachouch, and L. Lenˆotre. Hasting-Metropolis algorithm

on Markov chains for small-probability estimation. Preprint, 2014.


[3] A. N. Borodin and P. Salminen. _Handbook_ _of_ _Brownian_ _motion—facts_

_and_ _formulae_ . Probability and its Applications. Birkh¨auser Verlag,
Basel, second edition, 2002.


[4] P. Cattiaux, P. Collet, A. Lambert, S. Mart´ınez, S. M´el´eard, and

J. San Mart´ın. Quasi-stationary distributions and diffusion models in
population dynamics. _Ann._ _Probab._, 37(5):1926–1969, 2009.


[5] P. Cattiaux and S. M´el´eard. Competitive or weak cooperative stochastic

lotka-volterra systems conditioned to non-extinction. _J._ _Math._ _Biology_,
60(6):797–829, 2010.


[6] J. A. Cavender. Quasi-stationary distributions of birth-and-death pro
cesses. _Adv._ _Appl._ _Probab._, 10(3):570–586, 1978.


44


[7] N. Champagnat and S. M´el´eard. Invasion and adaptive evolution
for individual-based spatially structured populations. _J._ _Math._ _Biol._,
55(2):147–188, 2007.


[8] N. Champagnat and D. Villemonais. Exponential convergence to quasi
stationary distribution for one-dimensional and multi-dimensional diffusions. In progress, 2014.


[9] B. Cloez and M.-N. Thai. Quantitative results for the Fleming-Viot

particle system in discrete space. _ArXiv_ _e-prints_, Dec. 2013.


[10] P. Collet, S. Martinez, S. M´el´eard, and J. San Martin. Quasi-stationary

distributions for structured birth and death processes with mutations.
_Probability_ _Theory_ _and_ _Related_ _Fields_, 151:191–231, 2011.


[11] P. Collet, S. Mart´ınez, and J. San Mart´ın. _Quasi-stationary_ _distribu-_

_tions_ . Probability and its Applications (New York). Springer, Heidelberg, 2013. Markov chains, diffusions and dynamical systems.


[12] J. N. Darroch and E. Seneta. On quasi-stationary distributions in ab
sorbing discrete-time finite Markov chains. _J._ _Appl._ _Probability_, 2:88–
100, 1965.


[13] J. N. Darroch and E. Seneta. On quasi-stationary distributions in
absorbing continuous-time finite Markov chains. _J._ _Appl._ _Probability_,
4:192–196, 1967.


[14] R. Dautray and J.-L. Lions. _Mathematical_ _analysis_ _and_ _numerical_
_methods_ _for_ _science_ _and_ _technology._ _Vol._ _6_ . Springer-Verlag, Berlin,
1993. Evolution problems. II, With the collaboration of Claude Bardos,
Michel Cessenat, Alain Kavenoky, Patrick Lascaux, Bertrand Mercier,
Olivier Pironneau, Bruno Scheurer and R´emi Sentis, Translated from
the French by Alan Craig.


[15] P. Del Moral. _Mean_ _field_ _simulation_ _for_ _Monte_ _Carlo_ _integration_, vol
ume 126 of _Monographs_ _on_ _Statistics_ _and_ _Applied_ _Probability_ . CRC
Press, Boca Raton, FL, 2013.


[16] P. Del Moral and A. Doucet. Particle motions in absorbing medium

with hard and soft obstacles. _Stochastic_ _Analysis_ _and_ _Applications_,
22(5):1175–1204, 2004.


45


[17] P. Del Moral and A. Guionnet. On the stability of interacting pro
cesses with applications to filtering and genetic algorithms. _Annales_ _de_
_l’Institut_ _Henri_ _Poincar´e_, 37(2):155–194, 2001.


[18] P. Del Moral and L. Miclo. Branching and interacting particle systems

approximations of feynman-kac formulae with applications to non-linear
filtering. _S´eminaire_ _de_ _Probabilit´es_ _XXXIV,_ _Lecture_ _Notes_ _in_ _Mathe-_
_matics,_ _Springer_, 1729:1–145, 2000.


[19] E. B. Dynkin. _Markov_ _processes._ _Vols._ _I,_ _II_, volume 122 of _Trans-_
_lated_ _with_ _the_ _authorization_ _and_ _assistance_ _of_ _the_ _author_ _by_ _J._ _Fabius,_
_V._ _Greenberg,_ _A._ _Maitra,_ _G._ _Majone._ _Die_ _Grundlehren_ _der_ _Mathema-_
_tischen_ _Wissenschaften,_ _B¨ande_ _121_ . Academic Press Inc., Publishers,
New York, 1965.


[20] S. N. Ethier and T. G. Kurtz. _Markov_ _processes_ . Wiley Series in
Probability and Mathematical Statistics: Probability and Mathematical Statistics. John Wiley & Sons Inc., New York, 1986. Characterization and convergence.


[21] P. A. Ferrari, H. Kesten, S. Martinez, and P. Picco. Existence of quasi
stationary distributions. A renewal dynamical approach. _Ann._ _Probab._,
23(2):501–521, 1995.


[22] P. Good. The limiting behavior of transient birth and death processes

conditioned on survival. _J._ _Austral._ _Math._ _Soc._, 8:716–722, 1968.


[23] S. Karlin and J. L. McGregor. The differential equations of birth-and
death processes, and the Stieltjes moment problem. _Trans. Amer. Math._
_Soc._, 85:489–546, 1957.


[24] R. Knobloch and L. Partzsch. Uniform conditional ergodicity and in
trinsic ultracontractivity. _Potential_ _Analysis_, 33:107–136, 2010.


[25] M. Ledoux. _The_ _concentration_ _of_ _measure_ _phenomenon_, volume 89 of

_Mathematical_ _Surveys_ _and_ _Monographs_ . American Mathematical Society, Providence, RI, 2001.


[26] J. Littin C. Uniqueness of quasistationary distributions and discrete

spectra when _∞_ is an entrance boundary and 0 is singular. _J._ _Appl._
_Probab._, 49(3):719–730, 2012.


46


[27] S. Martinez, J. San Martin, and D. Villemonais. Existence and unique
ness of a quasi-stationary distribution for Markov processes with fast
return from infinity. _J._ _Appl._ _Probab._, 2013. to appear.


[28] S. M´el´eard and D. Villemonais. Quasi-stationary distributions and pop
ulation processes. _Probability_ _Surveys_, 2012. To appear.


[29] S. Meyn and R. Tweedie. _Markov_ _chains_ _and_ _stochastic_ _stability_ . Cam
bridge University Press New York, NY, USA, 2009.


[30] R. G. Pinsky. On the convergence of diffusion processes conditioned to

remain in a bounded region for large time to limiting positive recurrent
diffusion processes. _Ann._ _Probab._, 13(2):363–378, 1985.


[31] L. C. G. Rogers and D. Williams. _Diffusions,_ _Markov_ _processes,_ _and_

_martingales. Vol. 1_ . Cambridge Mathematical Library. Cambridge University Press, Cambridge, 2000. Foundations, Reprint of the second
(1994) edition.


[32] B. Roynette, P. Vallois, and M. Yor. Some penalisations of the Wiener

measure. _Jpn._ _J._ _Math._, 1(1):263–290, 2006.


[33] E. Seneta and D. Vere-Jones. On quasi-stationary distributions in
discrete-time Markov chains with a denumerable infinity of states. _J._
_Appl._ _Probab._, 3:403–434, 1966.


[34] E. A. van Doorn. Quasi-stationary distributions and convergence to

quasi-stationarity of birth-death processes. _Adv._ _in_ _Appl._ _Probab._,
23(4):683–700, 1991.


[35] E. A. van Doorn. Conditions for the existence of quasi-stationary dis
tributions for birth-death processes with killing. _Stochastic_ _Process._
_Appl._, 122(6):2400–2410, 2012.


[36] E. A. van Doorn and P. K. Pollett. Quasi-stationary distributions for

discrete-state models. _European_ _J._ _Oper._ _Res._, 230(1):1–14, 2013.


[37] D. Villemonais. General approximation method for the distribution of

markov processes conditioned not to be killed. _ESAIM:_ _Probability_ _and_
_Statistics_, eFirst, 2 2014.


[38] A. M. Yaglom. Certain limit theorems of the theory of branching ran
dom processes. _Doklady_ _Akad._ _Nauk_ _SSSR_ _(N.S.)_, 56:795–798, 1947.


47


[39] A. Zoia, E. Dumonteil, and A. Mazzolo. Collision densities and mean

residence times for _d_ -dimensional exponential flights. _Phys._ _Rev._ _E_,
83:041137, Apr 2011.


48


