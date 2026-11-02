## Positive density of Collatz convergence at every rate above 3 / log(4 / 3)

Idris Ali Shaik
Independent researcher (unaffiliated)
[shaikidris@apache.org](mailto:shaikidris@apache.org)
ORCID: [0009-0009-9699-9712](https://orcid.org/0009-0009-9699-9712)
Revised source draft, 1 October 2026
Based on published version [1.0.0,](https://doi.org/10.5281/zenodo.22871622) 21 September 2026
© 2026 Idris Ali Shaik. Licensed under CC BY 4.0.


**Abstract**


We prove that a positive proportion of positive integers reach 1 within _c_ log _x_ ordinary Collatz steps for every

fixed _c >_ 3 _/_ log(4 _/_ 3), with one positive lower natural-density bound independent of _c_ . For each fixed positive
target not divisible by three, the same range of times holds with a target-dependent bound, irrespective of its
subsequent orbit. Targets divisible by three have predecessor basins of natural density zero. Diagonalization
gives one positive-density set with a vanishing excess above the limiting time coefficient.


The proof extends weighted inverse trajectories from a fixed finite family of roots and preserves positive weighted
mass at every sufficiently large scale. We derive an explicit Fourier-decay estimate, at frequencies not divisible
by three, for an auxiliary distribution on residue classes. Its proof uses paired geometric valuations and their
exact binomial first-passage law. At order 6409, the coefficient _C_ satisfies log2 log2 log2 _C_ _<_ 176, compared
with _>_ 2 [172] for the explicit coefficient in Mazur’s work. Fractional-moment certificates, residue-capacity
bounds, and an enlarged family of roots give explicit density estimates after harmonic and dyadic counting.
Further refinements locate surviving mass within the root family, retain conditional residue information, and
recover additional distinct sources with a bounded extra step cost.


The primitive-decay theorem and the main qualitative density conclusions are formalized in Lean 4. The
coefficient-size comparison and the complete optimized density bounds remain paper proofs.


**Keywords:** Collatz problem; hitting times; lower natural density; inverse trajectories; Fourier decay; formal
verification.


**2020** **Mathematics** **Subject** **Classification:** 11B83, 37P99.


**Introduction** **and** **main** **results**


**Ordinary** **hitting** **times** **and** **lower** **density**


Write N = _{_ 1 _,_ 2 _,_ 3 _, . . .}_ . The ordinary Collatz map is



Col( _x_ ) =




_x/_ 2 _,_ _x_ even _,_

3 _x_ + 1 _,_ _x_ odd _._



The Collatz conjecture asserts that every positive integer eventually reaches 1. Throughout this paper,
convergence means reaching 1, and each application of Col counts as one step.


For a positive target _y_, let _τy_ ( _x_ ) be the least nonnegative integer _j_ such that Col _[j]_ ( _x_ ) = _y_, with _τy_ ( _x_ ) = _∞_
when there is no such _j_ . All unmarked logarithms are natural, and log2 denotes base two. Put


3
_c_ 0 = _Gc_ ( _y_ ) = _{x ≥_ 1 : _τy_ ( _x_ ) _≤_ _c_ log _x},_ _Gc_ = _Gc_ (1) _._
log(4 _/_ 3) _[,]_


The notation

_G_ = _{x ≥_ 1 : _τ_ 1( _x_ ) _≤_ (10431 _/_ 1000) log _x}_


is used for the fixed numerical specialization. For _S_ _⊆_ N, its lower natural density is



_d_ ( _S_ ) = lim inf

_X→∞_



#( _S ∩_ [1 _, X_ ])

_._
_X_



Our results count both even and odd integers and give lower bounds at every sufficiently large cutoff. A
positive lower natural density is weaker than density one and does not assert that the natural density exists.
For a starting integer greater than one, reaching one also witnesses descent; our conclusions control the time
to reach one, rather than only a drop below the starting value.


1


**Main** **results**


**Theorem** **I.1** **(positive** **density** **at** **every** **rate** **above** _c_ 0 **).** There is an explicitly computable constant
_c∗_ _>_ 0 such that, for every real _c > c_ 0,



lim inf

_Y →∞_



1

_[τ]_ [1][(] _[x]_ [)] _[ ≤]_ _[c]_ [ log] _[ x][} ≥]_ _[c][∗]_ _[>]_ [ 0] _[.]_ (I.main)
_Y_ [#] _[{][x][ ∈]_ [N][ :] _[ x][ ≤]_ _[Y,]_



The constant _c∗_ is independent of _c_ . For each fixed _c > c_ 0 and 0 _< d < c∗_, the proportion is at least _d_ at every
sufficiently large cutoff; that cutoff may depend on _c_ and _d_ . The finite certificates and effective finite-search
approximation defining _c∗_ are given in (D.densityrecipe).


The ratio _c_ 0 _≈_ 10 _._ 42817849 arises from geometric valuations with Pr( _K_ = _k_ ) = 2 _[−][k]_, _k_ _≥_ 1. One accelerated
odd step has mean ordinary cost 1 + E _K_ = 3 and mean logarithmic contraction E _K_ log 2 _−_ log 3 = log(4 _/_ 3).
Related stochastic stopping-time models are surveyed in [5]. The exact stopped means (S.means) and the
weighted inverse construction connect this ratio to the counting theorem. The endpoint discussion describes
the role of the strict inequality _c > c_ 0.


**Theorem** **I.2** **(every** **fixed** **target** **coprime** **to** **three).** For every positive integer _y_ with 3 ∤ _y_, there is an
effectively defined _dy_ _>_ 0 such that

_∀c > c_ 0 : _d_ ( _Gc_ ( _y_ )) _≥_ _dy._ (I.targets)


The estimate applies irrespective of the orbit after the target is reached. Its constant is fixed before _c_ . The
fixed-target construction gives the root-score recipe and its one-period refinement (D.oneperiodscore). The
restriction on _y_ is exact: when 3 _|_ _y_, its predecessor basin is _{_ 2 _[j]_ _y_ : _j_ _≥_ 0 _}_, which has natural density zero.
Disjoint predecessor basins also preclude a positive constant uniform over all admissible targets.


An elementary maximum estimate gives the common-clock result without the large finite moment tables:


_∀c > c_ 0 : _d_ ( _Gc_ ) _≥_ _d_ qual _>_ 0 _._ (I.qualitative)


Both the root score and the coarse residue level in (D.elementarydensity) are chosen before _c_ . The qualitative
argument can also use Tao’s reference-law mixing estimates [1]. The common density has the diagonal
consequence (D.vanishingclock): there is one positive-density set on which _τ_ 1( _x_ ) _≤_ ( _c_ 0 + _η_ ( _x_ )) log _x_ for a
nonincreasing _η_ ( _x_ ) _→_ 0.


Section 12 strengthens the quantitative construction while leaving the clock threshold and qualitative scope
unchanged. It replaces a worst-case allocation of surviving mass by a bound on its location in the root list,
improves the conditional moment input, and counts additional distinct inverse sources. For every eligible seed
stage _n_, it supplies the explicit bound _C_ rev( _W_ pre( _n_ )) in (P.density). The final fresh-source step alone improves
its preceding complete formula by at least 4727 _/_ 4704; that factor is not the total improvement. Both an
exact product-profile alternative and the conditional-moment formula are retained. These additions are paper
proofs, outside the eighteen selected statements in the current Lean package.


**Root** **scores** **and** **explicit** **density** **bounds**


The construction begins with a finite family of odd _roots_ with specified paths to the target. A reference
distribution modulo powers of three assigns a marker to each inverse trajectory. A _root_ _score_ _W_ _>_ 0 is a
guaranteed sum of persistent marked weights, each divided by its root. Sections 7–8 construct the baseline
rational score _W∗_ _∈_ (0 _,_ 2 _[−]_ [4096] ].


There are four density estimates for a given score. The formula _c_ MV( _W_ ) uses maximum and centered
second-moment bounds; _c_ FM( _W_ ) adds a direct 3 _/_ 2-moment with twelve-step propagation; _c_ FM _,_ 16( _W_ ) also
uses sixteen-step propagation; and _c_ comp( _W_ ) uses complementary residue capacity. Section 10 defines these
functions by optimization over the coarse residue level, with a common mixing envelope and counting
conversion.


For every 0 _< W_ _≤_ 2 _[−]_ [4096], writing _a_ = log2(1 _/W_ ), we prove


_c_ FM( _W_ )

_[>]_ [ 2] _[.]_ (I.gain)
_c_ MV( _W_ ) _[>]_ [ 2][ 2][(] _[a][−]_ [9)] _[/]_ [95] _[/]_ [1000] _[−]_ [2] _[a][−]_ [31]


At the same score, (Q.sixteengain) gives _c_ comp( _W_ ) _> c_ FM _,_ 16( _W_ ) _>_ (1369 _/_ 625) _c_ FM( _W_ ). These comparisons
concern the complete optimized lower-bound formulas. Their absolute size is estimated in Section 11.


2


**Quantitative** **refinement** **of** **the** **root** **pool.** The residue-completion construction in Appendix C supplies
a score _WF_ [joint] = _WF_ [joint] ( _qN_ _, P_ ), where _qN_ and _P_ are the startup level and residual mass from (R.residual)–

(R.score). It satisfies



_WF_ [joint] _>_ A _bW∗,_ A _b_ = 2 _._ 9273409933 _. . . ×_ 10 [275] _,_ _b_ = 2 [25] _._ (I.rootgain)



For comparisons within the twelve-step formula, define


_c∗_ := _c_ FM( _W∗_ ) _,_


_c_ amp := _c_ FM(A _bW∗_ ) _,_

_c_ joint := _c_ FM( _WF_ [joint] ) _._


The combined density bound is



(I.constants)



_d_ ( _Gc_ ) _≥_ _c_ comp( _W_ [joint]



_F_ )



(I.rootdensity)

_> c_ joint _> c_ amp _> c∗_ _>_ 0 ( _c > c_ 0) _._



The first comparison follows from (Q.sixteengain), and the remaining ones from (Q.cubicscore) and
(C.domainguard). All constants are independent of _c_ . The root construction redistributes valuations
along fixed trajectories and subtracts their sum from the incoming inverse step. This preserves the total
ordinary clock for each seed and index. Backward residue completion and prefix-height estimates produce
residue-complete nonrecurrent root blocks.


**The** **counting** **mechanism**


Exact affine formulas identify the valuation words that give positive integer trajectories. After normalization
by the roots and identification of repeated representations, the aggregate weight of a source _x_ is at most 1 _/x_ .
Thus source weight _u_ in [ _X,_ Λ _X_ ) already requires at least _uX_ distinct integers. Harmonic allocation and
counting their disjoint dyadic towers give the sharper conversion used in Section 10.


The analytic step bounds primitive Fourier coefficients of the reference law. Appendix E derives an explicit
coefficient using the original pair process, its binomial first-passage law, and separated phase triangles. Section
6 converts this estimate into all-level mixing with exponent 2314 _/_ 25 and coefficient _C_ 6 = 2 _C_ primitive20 [6409] + 2.
This controls the total variation of the root marks and the error in passing to a fixed coarse level.


Splitting a reference word gives a mixture of affine permutations. Jensen’s inequality therefore bounds a
moment at a combined level by the product of the moments at the two component levels, for every real order
_p ≥_ 1. The finite direct 3 _/_ 2-moment certificates extend to all levels through this product inequality. Hölder’s
inequality, applied to both occupied and complementary residue capacity, converts marked mass into source
mass.

_√_

For example, the second-moment bound _M_ 2(12) _≤_ 6 _._ 803 and mean one give _M_ 3 _/_ 2(12) _≤_ 6 _._ 803 _≈_ 2 _._ 608256,

whereas direct calculation gives _M_ 3 _/_ 2(12) _≤_ 2 _._ 113605. The counting denominators from the second-moment
block at sixteen and fractional block at twelve have rates



For example, the second-moment bound _M_ 2(12) _≤_ 6 _._ 803 and mean one give _M_ 3 _/_ 2(12) _≤_



_√_



8 _._ 685 [1] _[/]_ [16] _≈_ 1 _._ 14465106 _,_ 2 _._ 113605 [1] _[/]_ [6] _≈_ 1 _._ 13284538 _._


The slower growth of the latter compensates for its extra power of the residual marked mass, as (I.gain) shows.
The direct depth-sixteen fractional certificate further reduces its denominator rate to 1 _._ 10650942918 _. . ._ .



The seed words have exact depth _bj_ and total valuation in [2 _bj −⌈b_ [3] _j_ _[/]_ [5]




[3] _j_ _[/]_ [5] _⌉,_ 2 _bj_ + _⌈b_ [3] _j_ _[/]_ [5]



The seed words have exact depth _bj_ and total valuation in [2 _bj −⌈bj_ _⌉,_ 2 _bj_ + _⌈bj_ _⌉_ ]. Their reference survival is

at least 24 _/_ 25. A summable variation bound then supplies a fixed positive root score. Varying the continuation
and terminal parameters gives every fixed _c > c_ 0 with this same score; 10431 _/_ 1000 = 10 _._ 431 is one numerical
specialization.



**Relation** **to** **previous** **work**


Classical stopping-time and density results include the work of Terras [9], Everett [10], and Korec [11]. These
concern descent along an orbit, whereas reaching a prescribed fixed target is the stronger event considered
here. Lagarias [12] surveys the problem and its generalizations; Inselmann [13] studies approximation of the
map and average total stopping time. These provide context for the distinction between a descent witness, a
hitting-time bound, and a counting theorem for convergence.


Krasikov and Lagarias [6] use difference inequalities and a computer-assisted argument to obtain at least
_X_ [0] _[.]_ [84] predecessors below _X_ for each fixed positive target coprime to three, once _X_ is sufficiently large. Tao [1]


3


proves that the minimum of a Collatz orbit is below any prescribed function tending to infinity for almost all
starting integers in logarithmic density. His proof develops the reference-law and Fourier methods used here.


Mazur [3] obtains convergence to 1 within (523 _/_ 50) log _x_ ordinary steps on a set of positive lower natural
density, with an explicit finite cutoff. We build on his weighted inverse-trajectory and terminal-counting
framework. The analytic and trajectory estimates used in our density proof are derived in this paper, including
the primitive Fourier bound in Appendix E. The pairing and separated-triangle method follows Tao [1, Section
7] and its explicit development in [3]; our first-passage calculation works directly with the original pair process
and supplies the coefficient used throughout.


The main clock result gives one density constant for every fixed _c_ _>_ 3 _/_ log(4 _/_ 3). The moment estimates,
complementary capacity, and root completion provide its quantitative refinements. Section 11 compares their
formulas with the bound in [3], including its distinct finite-cutoff recipe. Appendix A compares the two seed
constructions at a common analytic coefficient.


Mazur [4] also proves positive lower natural density of predecessors for each fixed positive target coprime to
three. Theorem I.2 supplies ordinary hitting times throughout _c > c_ 0, with one effective target-dependent
constant. Its root construction applies independently of the orbit after the target is reached.


The author’s earlier preprints treat two related descent questions. The polylogarithmic-descent paper [7] gives
natural-density-one conclusions with a common landing for the shortcut and ordinary orbits, logarithmic
passage times, and control of the preceding trajectories. The endpoint-transport paper [8] proves an exceptionalset pullback estimate and applies it to stretched-logarithmic descent. Their target scales still grow with the
starting value, so those results do not by themselves imply convergence to one. Here the target is fixed and
the conclusion is positive lower natural density, rather than density one. The earlier papers are comparisons,
not inputs to the proof below.


**Terminology** **and** **recurring** **notation**


A _source_ is a starting integer being counted, a _target_ is the integer to be reached, and a _root_ is a selected odd
intermediate integer with a specified finite path to that target. A _valuation_ _word_ records the positive numbers
of halvings between successive odd states. The finite initial word families form the _seed_ . A _graft_ is the finite
transition to the stopped blocks used to continue the inverse trajectories.


A _persistent_ _mark_ is a lower bound valid at every later stage. Its weighted sum, rather than each individual
mark, is positive. A _residue-complete_ _block_ has one root in every unit residue class at the chosen modulus;
_unit_ means coprime to three. A root family is _nonrecurrent_ when no positive accelerated iterate of a member

belongs to the family, including the same member.


Notation Meaning


Col _, τy_ ( _x_ ) Ordinary Collatz map and first hitting time; an odd
step and every halving are counted separately.
_c, c_ 0 Ordinary-step coefficient and the ratio 3 _/_ log(4 _/_ 3).
_c∗, c_ amp _, c_ joint Density constants in (I.constants).
_Gq, Uq_ All residues and unit residues modulo 3 _[q]_ .
_fq, ρq, Hq_ Mean-one reference density, its rescaling (2 _/_ 3) _fq_, and
the reference fan.
_W, W∗_ A root score and the baseline score.
_W_ pre( _n_ ) _, C_ rev Prefix-based root score and retained quantitative
alternatives in Section 12.
_c_ MV _, c_ FM _, c_ FM _,_ 16 _, c_ comp Maximum/variance, twelve-step fractional,
sixteen-step fractional, and complementary-capacity
density formulas.
_m, k_ ( _X_ ) Fixed coarse residue level and finer level growing
with the cutoff.


Symbols confined to a construction have local meanings. The schedule coefficient _L_ in Sections 3–5 is distinct
from _L_ = 2 log 2 in counting; the seed sizes _bj_ are distinct from the growing terminal size _b_ ; and the accelerated
map _U_ in Section 1 is distinct from the source mass _U_ in Section 10. Local notation tables accompany the
terminal and counting arguments.


4


**Proof** **architecture** **and** **order** **of** **choices**


The argument passes from analytic mixing to persistent root scores, then to integer source families and density:


Primitive Fourier decay (Appendix E)

_↓_
Reference mixing and a fixed persistent root score

_↓_
Source families at every large scale, for each _c > c_ 0

_↙_ _↘_
Elementary maximum bound Direct moment bounds
_↘_ _↙_
Harmonic and dyadic counting

_↓_
Positive lower natural density _._


The quantitative reduction states the source-family theorem and counting estimates first. Sections 1–2
establish the exact word identities and transfer bounds. Sections 3–5 construct all-scale sources from mixing
and persistent-root estimates, proved in Sections 6–8. Sections 9–10 give the moment and counting arguments,
and Section 11 compares their explicit bounds. Section 12 then revisits the seed, root allocation, terminal
shell and counting stages in that order, keeping all costs needed by the final density consumer. The forward
references from the construction are thus discharged before its final application.


The principal dependencies are summarized below. Equations retain their mnemonic labels; theorem numbers
follow the section numbers, with I and R for the introduction and the preliminary reduction.


Conclusion Inputs used Proof location



Primitive decay Exact pair law, first passage,
phase geometry

Reference mixing Primitive decay and finite Fourier
decomposition

Persistent positive root score Mixing, seed survival, finite root
period

Sources at every large scale Exact word laws, persistent score,
finite graft



Common-clock convergence and
fixed-target hitting



Source families, capacity bounds,
harmonic and dyadic counting



Quantitative improvements Direct moment certificates,
coefficient comparison, larger root
scores

Profile and entropy consequences Affine mixtures, projectivity,
summable mixing

Revised quantitative family Coupled seed and root prefixes;
radius-four sources; conditional
moments, joint allocation and
fresh inverse sources



Appendix E


Section 6


Sections 7–8


Sections 1–5


Section 10


Sections 9–11; Appendices B–C


Appendix D


Section 12



Appendix A compares fixed-depth and first-crossing seeds. Appendix B proves monotonicity in the analytic
coefficient. Appendix C establishes the root refinement; Appendix D develops concentration-profile and
entropy consequences. Appendix E contains the primitive-decay proof required for the explicit theorem.


The analytic coefficient, seed, finite root pool, and moment certificates are fixed first. The root score and
mixing envelope determine the coarse counting level, independently of the clock. Next choose _c_ _>_ _c_ 0, its
positive terminal parameter, an error tolerance, and a finite graft. The counting cutoff then tends to infinity.
The root pool and graft remain fixed while the terminal trajectories and their precision grow. The final
counting argument uses finitely many disjoint intervals before taking its remaining limits.


**From** **source** **families** **to** **density**


This section isolates the estimates used in counting. The intervening construction will supply the source
families in the theorem below; its proof can be read after the quantitative purpose of those families is clear.


5


**The** **reference** **distribution** **and** **source-family** **theorem**



For an integer _m_ _≥_ 0, let _Gm_ = Z _/_ 3 _[m]_ Z, and write _⟨h⟩m_ = 3 _[−][m]_ [ �]



For an integer _m_ _≥_ 0, let _Gm_ = Z _/_ 3 Z, and write _⟨h⟩m_ = 3 [ �] _r∈Gm_ _[h]_ [(] _[r]_ [).] [Take] [independent] [positive]

integers _Ki_ with Pr( _Ki_ = _a_ ) = 2 _[−][a]_, and put _Si_ = _K_ 1 + _· · ·_ + _Ki_ . The reference law _µm_ is the distribution
of [�] _i_ _[m]_ =1 [3] _[i][−]_ [1][2] _[−][S][i]_ [in] _[G][m]_ [,] [where] [powers] [of] [two] [are] [inverted] [modulo] [3] _[m]_ [.] [Its] [density] [relative] [to] [the] [uniform]



of [�] _i_ _[m]_ =1 [3] _[i][−]_ [1][2] _[−][S][i]_ [in] _[G][m]_ [,] [where] [powers] [of] [two] [are] [inverted] [modulo] [3] _[m]_ [.] [Its] [density] [relative] [to] [the] [uniform]

measure is _fm_ ( _r_ ) = 3 _[m]_ _µm_ ( _r_ ), and _ρm_ = (2 _/_ 3) _fm_ . The empty sum gives _f_ 0 = 1. Section 2 relates this reference
law to weighted integer trajectories by exact affine transfer identities.



The weighted sum needed after reducing terminal trajectories is


_Fj_ ( _x_ ) = 4 _[j]_ _x_ + (4 _[j]_ _−_ 1) _/_ 3 _,_ _Hm_ ( _x_ ) =






_j≥_ 0



4 _[−][j]_ _ρm_ ( _Fj_ ( _x_ )) _._



We call this sum the reference fan. Each _Fj_ permutes _Gm_, so _⟨Hm⟩m_ = 8 _/_ 9 =: _µ_ . The reference-moment

section proves its exact relation to _fm_ +1 and its moment estimates.


**Theorem** **R.1** **(all-scale** **source** **families).** The root construction supplies a fixed rational score _W∗_ _>_ 0.
For every fixed _c > c_ 0, every _η_ _>_ 0 and every fixed Λ _>_ 16, a single finite extension of the construction works
at all sufficiently large real _X_ . It gives a finite odd-source set _SX_ _⊆Gc ∩_ [ _X, RX_ _X_ ), weights 0 _≤_ _ax_ _≤_ 1 _/x_,
and an integer _k_ ( _X_ ), such that



_W∗_ _−_ _η_ _≤_






_x∈SX_



_axHk_ ( _X_ )( _x_ ) _,_ _RX_ _<_ Λ _,_ _RX_ _−→_ 16 _,_ _k_ ( _X_ ) _−→∞,_ 3 _[k]_ [(] _[X]_ [)] _/X_ _−→_ 0 _._ (I.sources)



The roots and score are independent of _c, η,_ Λ _, X_ .


This is (N.everyclock), with the actual radius supplied by (N.selector) and (N.scales); (R.graftinput) proves
its root and mixing premises. The score is defined by the finite recipe (R.score).


**General** **moments** **give** **lower** **bounds** **for** **physical** **source** **mass**


Fix a coarse level _m_ _≥_ 2. Let _ϵm_ be the mixing-error envelope (M.envelope), with its explicitly specified
positive integer coefficient _C_ 6. In particular, for every _n ≥_ _m_,


_⟨|fn −_ _fm ◦_ _πn,m|⟩n_ _≤_ _ϵm_ _≤_ _C_ 6 _m_ _[−]_ [2314] _[/]_ [25] _,_


where _πn,m_ is reduction from _Gn_ to _Gm_ . Put _L_ = 2 log 2, _κ_ = (8 _/_ 9) _L_, and _pm_ = ( _W_ _−_ _κϵm_ )+, where
_t_ + = max _{t,_ 0 _}_ and _W_ is a score for which the source-family conclusion holds.



For _s >_ 1, suppose _Bs,m_ _≥⟨H_ _[s]_



_x_ _[a][x]_ [then] [has] [the] [limiting] [lower] [bound]



_m_ _[s]_ _[⟩][m]_ [.] [The] [total] [source] [mass] _[U]_ [=][ �]



_p_ _[s/]_ _m_ [(] _[s][−]_ [1)]
_vs,m_ ( _W_ ) = (I.generalp)

( _LBs,m_ ) [1] _[/]_ [(] _[s][−]_ [1)] _[.]_



More precisely, every strict smaller nonnegative mass is available at every sufficiently large scale, after fixing
the error allowance.


Here is the key inequality. With _Q_ = 3 _[m]_, the actual residue masses _wr_ = [�] _x≡r_ ( _Q_ ) _[a][x]_ [obey]




_[X]_

_TX_ = _[Q]_
_Q_ _[,]_ _X_



2 [log] _[ R][X]_ _[−→]_ _[L.]_



_wr_ _≤_ _[T][X]_




_[Q]_ [1]

_X_ [+]



Indeed, odd representatives in a residue class have spacing 2 _Q_ . Weighted Hölder therefore gives



�1 _/s_






_r_



_wrHm_ ( _r_ ) _≤_ _U_ [1] _[−]_ [1] _[/s]_



��


_r_



_wrHm_ ( _r_ ) _[s]_



_≤_ _U_ [1] _[−]_ [1] _[/s]_ ( _TX_ _Bs,m_ ) [1] _[/s]_ _._



The fine-to-coarse error tends to at most _κϵm_ . Taking limits with _m, s_ fixed yields (I.generalp). The proof of
(D.generalp) below supplies the precise tolerance and all-scale quantifiers. The finite-cutoff estimates use _TX_ ;

their limiting coefficient is _L_ .


Distinct odd sources have disjoint sets of multiples by powers of two, and these multiples remain in _Gc_, since
_c_ log 2 _>_ 1. Keeping their weights while counting gives the conversion


_D_ ( _u_ ) = [32] 0 _≤_ _u ≤_ [1] 2 [log(3] _[/]_ [2)] _[,]_ _d_ ( _Gc_ ) _≥D_ ( _u_ ) _._ (I.conversion)

225 [(] _[e]_ [2] _[u][ −]_ [1)] _[,]_


6


Here _u_ must be available in every sufficiently late interval of every fixed ratio greater than sixteen. The proof
is (D.radial). For the constructed range 0 _< W_ _≤_ 27 _/_ 2 [27], all mass bounds used here lie within this domain.



_m_ [2] _[≤]_ [5(57] _[/]_ [50)] _[m]_ [,] [and] [(I.generalp)] [is] _[p]_ [3]



At _s_ = 3 _/_ 2, the direct certificate gives _B_ 3 _/_ 2 _,m_ = _Bm_, where _B_ [2]




[3] _m_ _[/]_ [(] _[L]_ [2] _[B]_ [2]



At _s_ = 3 _/_ 2, the direct certificate gives _B_ 3 _/_ 2 _,m_ = _Bm_, where _Bm_ _[≤]_ [5(57] _[/]_ [50)] [,] [and] [(I.generalp)] [is] _[p]_ _m_ _[/]_ [(] _[L]_ _[B]_ _m_ [).]

The formula _c_ FM( _W_ ) retains the maximum of this branch and the maximum/variance branches, then optimizes
the coarse level using the same conversion _D_ . Thus each of the long construction’s inputs has a specific role:
the root score supplies marked mass, mixing bounds the error in changing level, and concentration bounds
force enough actual source mass to be counted.


**Corollary** **R.2** **(a** **simple** **rational** **density** **bound).** For a rational source-family score 0 _< W_ _≤_ 27 _/_ 2 [27],
define







�25 _/_ 2314 [��]



_m◦_ = max



2 _,_



��
5 _C_ 6
2 _W_



Then



4          - 57
_d_ ( _Gc_ ) _≥_ _c_ FM( _W_ ) _>_
1125 _[W]_ [ 3] 50



_._


- _−m◦_
_._ (I.rational)



The choice gives _pm◦_ _> W/_ 2; (D.explicit) proves the remaining constants and the integer-power recipe for _m◦_ .
This convenient rational bound is weaker than the optimized formula. In particular it applies to _W_ = _W∗_,
giving an explicit lower bound without first carrying out the full optimization.


**1.** **Exact** **valuation** **words** **and** **physical** **trajectories**


We first relate a finite list of valuations to a congruence class of trajectories and an exact affine formula.

Reversing that formula constructs predecessors of a known convergent integer. The resulting weight bound,
after histories with the same starting integer are combined, will be the input to the final count.


For a prime _p_ and a positive integer _n_, write _νp_ ( _n_ ) for the largest integer _a ≥_ 0 such that _p_ _[a]_ divides _n_ .


Let _U_ ( _x_ ) = (3 _x_ + 1) _/_ 2 _[ν]_ [2][(3] _[x]_ [+1)] on positive odd integers. An ordinary Collatz step sends odd _x_ to 3 _x_ + 1, and
even _x_ to _x/_ 2. One _U_ -step of valuation _k_ comprises _k_ + 1 ordinary steps.


**Exact** **local** **certificates**


For a word _w_ = ( _k_ 1 _, . . ., kd_ ) of positive integers, put



_Sj_ =






_i≤j_



_ki,_ _S_ 0 = 0 _,_ _B_ 0 = 0 _,_ _Bj_ = 3 _Bj−_ 1 + 2 _[S][j][−]_ [1] _._ (W.data)



A certificate WordCert( _r, E, w_ ) consists of a positive odd representative _r_, an integer _E_ _≥_ _Sd_ + 1, and the
finite checks _ν_ 2(3 _U_ _[j][−]_ [1] ( _r_ ) + 1) = _kj_ for 1 _≤_ _j_ _≤_ _d_ . An empty word is allowed, with _E_ _≥_ 1.


Here a _source_ is the starting integer of the forward trajectory, and its _endpoint_ is the value reached after the
word. The congruence condition _x ≡_ _r_ (mod 2 _[E]_ ) is called a _cylinder_ . Specifying a value to _e_ bits of precision
means fixing its residue modulo 2 _[e]_ .


**Theorem** **1.1** **(word** **invariance,** **affine** **endpoint,** **and** **precision).** Every positive _x ≡_ _r_ (mod 2 _[E]_ ) has
exactly the certified word and satisfies



For _x_ = _r_ + 2 _[E]_ _h >_ 0,



_U_ _[j]_ ( _x_ ) = [3] _[j][x]_ [ +] _[ B][j]_ (0 _≤_ _j_ _≤_ _d_ ) _._ (W.affine)

2 _[S][j]_


_U_ _[d]_ ( _x_ ) = _U_ _[d]_ ( _r_ ) + 3 _[d]_ 2 _[E][−][S][d]_ _h._ (W.output)



The guaranteed output precision is _E −_ _Sd_ bits, and cannot uniformly be increased by one bit on this entire
cylinder. If 2 _[S][d]_ _>_ 3 _[d]_, descent holds for every such source with _x > Bd/_ (2 _[S][d]_ _−_ 3 _[d]_ ). The word takes exactly
_Sd_ + _d_ ordinary steps.


_Proof._ Suppose the two trajectories agree in valuations through step _j −_ 1. Their next pre-division numerators

differ by 3 _[j]_ ( _x −_ _r_ ) _/_ 2 _[S][j][−]_ [1], divisible by 2 _[E][−][S][j][−]_ [1] . Since _E −_ _Sj−_ 1 _≥_ _kj_ + 1, this does not change the known
valuation _kj_ . Division gives the next affine formula and difference, completing induction. The coefficient of _h_
in (W.output) has exact valuation _E −_ _Sd_, since 3 _[d]_ is odd. Two consecutive sufficiently large nonnegative _h_ ’s
give positive sources and endpoints differing by that valuation, so no stronger uniform precision is possible.
Descent is exactly (2 _[S][d]_ _−_ 3 _[d]_ ) _x > Bd_ . Summing _kj_ + 1 gives the clock. 

7


**Lemma** **1.2** **(one** **source** **cylinder** **per** **word).** Every positive valuation word is realized by exactly one
odd residue class modulo 2 _[S][d]_ [+1] . That cylinder has Haar probability 2 _[−][S][d]_ among odd 2-adic integers.


In finite terms, exactly one of the 2 _[S][d]_ odd residue classes modulo 2 _[S][d]_ [+1] realizes the word. Haar probability
assigns equal mass to these classes.


_Proof._ The empty word is the odd class modulo two. Suppose a prefix of total valuation _S_ has its unique

class modulo 2 _[S]_ [+1] . By (W.output), refining it modulo 2 _[S]_ [+] _[k]_ [+1] makes its current endpoint run bijectively
over odd residues modulo 2 _[k]_ [+1], because the variable coefficient is twice a unit. Exactly one residue obeys
3 _y_ + 1 _≡_ 2 _[k]_ (mod 2 _[k]_ [+1] ), the condition for valuation _k_ . That residue is odd, and the selected source class
has positive representatives. Induction proves existence and uniqueness. The product of the successive Haar
fractions 2 _[−][k]_ is 2 _[−][S][d]_ . The later counting argument uses the actual weights of integer sources. 

**Orientation** **and** **affine** **composition**


An inverse word ( _k_ 1 _, . . ., kd_ ) attached to an odd root _M_ means


_x_ 0 = _M,_ _xi_ = (2 _[k][i]_ _xi−_ 1 _−_ 1) _/_ 3 _._ (W.inverse)


It is physically realized when every _xi_ is positive, odd, and integral. We use _physical_ only to distinguish these
actual integer trajectories from the auxiliary residue-class calculations introduced later. Then _U_ ( _xi_ ) = _xi−_ 1,
and the chronological forward word from _xd_ is ( _kd, . . ., k_ 1), not the displayed inverse order. Direct substitution
gives



_M_ = 3 _[d]_ 2 _[−][S][d]_ _xd_ + _Cw,_ _Cw_ =



_d_



_i_ =1



3 _[i][−]_ [1] 2 _[−][S][i]_ _._ (W.offset)



The totals _Sd, d_ and the clock _Sd_ + _d_ are reversal invariant; prefix tests and additive offset formulas are not.

_Proof._ Solve the next inverse step as _xi−_ 1 = 3 2 _[−][k][i]_ _xi_ + 2 _[−][k][i]_ . Substitution into _M_ = 3 _[i][−]_ [1] 2 _[−][S][i][−]_ [1] _xi−_ 1 + _Ci−_ 1

adds 3 _[i][−]_ [1] 2 _[−][S][i]_ to the offset and gives the next slope. Induction proves (W.offset). Oddness of _xi−_ 1 in
3 _xi_ + 1 = 2 _[k][i]_ _xi−_ 1 proves the valuation is exactly _ki_ . 

If _M_ = _ω_ 1 _y_ + _C_ 1 and _y_ = _ω_ 2 _x_ + _C_ 2, then


_M_ = _ω_ 1 _ω_ 2 _x_ + _C_ 1 + _ω_ 1 _C_ 2 _._ (W.compose)


This composition formula will be used when new inverse blocks are attached to a finite history. It retains the
order of the blocks and their offsets.


**Convergent** **roots** **and** **uniqueness** **of** **source** **weights**


The _pre-1_ _odd_ _basin_ of a root consists of the odd integers whose forward trajectory visits that root before
reaching one. A family of words is _prefix-free_ if no selected word is a proper initial segment of another. _Parsing_
a concatenation means identifying the cuts between its component words. These two properties will prevent a
trajectory from being counted more than once.


For _s_ _≥_ 1, let _Rs_ = (4 _[s]_ _−_ 1) _/_ 3. It is positive and odd, 3 _Rs_ + 1 = 2 [2] _[s]_, and _U_ ( _Rs_ ) = 1. For _s_ _>_ 1, its first
ordinary hitting time of one is 2 _s_ + 1; _R_ 1 = 1 has hitting time zero. Distinct _Rs_ _>_ 1 have disjoint pre-1
odd basins: after visiting one of them a trajectory has next odd value one, where it remains. It cannot visit
another root, or visit the same root twice before reaching one.


A physically realized complete history ending at _Rs_ _>_ 1, with source _x_ and physical weight _ω_ = 3 _[d]_ 2 _[−][S][d]_,
satisfies

_xω_ _≤_ _Rs_ (W.charge)


by the nonnegative offset in (W.offset). Under a deterministic prefix-free stopping/parsing rule, a source and
root admit at most one complete retained history: the orbit and valuations are unique, the root is visited at
most once, and parsing has no choice. Thus the same weight bound applies after grouping by actual source,
provided compression preimages have first been identified rather than counted as additional reduced histories.


Normalize the weight at root _Rs_ by dividing by _Rs_, and pool distinct such roots. Basin disjointness gives the
aggregate weight bound _ax_ _≤_ 1 _/x_, not one copy of that bound per root. The later terminal-compression proof
must establish unique reduced-history parsing before invoking this conclusion.


**Lemma** **1.3** **(source** **weights** **for** **a** **nonrecurrent** **root** **family).** Let _P_ be a finite set of distinct positive
odd roots such that

_U_ _[j]_ ( _M_ ) = _L_ ( _M, L ∈P,_ _j_ _≥_ 1) _,_ (W.antichain)


8


including _M_ = _L_ . Then a source visits the pool at most once. Under the same deterministic parsing and
identification of compression preimages,




 

_z_ reduced from _M_

_xz_ = _x_



1

_M_



_ωz_ _≤_ [1] (W.poolcharge)

_x_ _[.]_



_ax_ =






_M_ _∈P_



Indeed, two visits in chronological order would violate (W.antichain). The single visit fixes its valuation word
and its parsed history, and _xωz_ _≤_ _M_ follows from (W.offset). Distinct convergent roots form such a pool
whenever none is a forward iterate of another; a root greater than one that reaches one cannot recur. The
nonrecurrence condition is imposed on the actual orbit. 

**Lemma** **1.4** **(one-step** **roots** **of** **an** **arbitrary** **odd** **unit).** For _y_ _>_ 0 odd, 3 ∤ _y_, define



_e_ ( _y_ ) =




2 _,_ _y_ _≡_ 1 (mod 3) _,_
_Xt_ ( _y_ ) = [2][2] _[t]_ [+] _[e]_ [(] _[y]_ [)] _[y][ −]_ [1] ( _t ≥_ 0) _._ (W.constructor)
1 _,_ _y_ _≡_ 2 (mod 3) _,_ 3



These are precisely the positive odd predecessors of _y_, without repetition, with exact valuation 2 _t_ + _e_ ( _y_ ).
Integrality determines the parity of that valuation, and 3 _Xt_ ( _y_ ) + 1 = 2 [2] _[t]_ [+] _[e]_ [(] _[y]_ [)] _y_ proves the claim. There is no
odd predecessor when 3 _|_ _y_ . With _R_ 0 = 0, one also has _Xt_ ( _y_ ) = 2 _[e]_ [(] _[y]_ [)] _yRt_ + (2 _[e]_ [(] _[y]_ [)] _y −_ 1) _/_ 3. For _q_ _≥_ 1, the
multiplier is invertible modulo 3 _[q]_, so the root-period proof in Section 2, which also applies to nonnegative
indices, shows that every 3 _[q]_ consecutive _t_ ’s give every residue once. Filtering out nonunits retains exactly
2 _·_ 3 _[q][−]_ [1] roots. 

**Lemma** **1.5** **(removing** **a** **possible** **cycle** **predecessor).** For any function _F_ and fixed _y_, at most one
_z_ with _F_ ( _z_ ) = _y_ is periodic. The nonperiodic points in that fiber satisfy the analogue of (W.antichain). A
periodic predecessor puts _y_ on its cycle, where there is exactly one cyclic predecessor of _y_ . If _F_ _[j]_ ( _z_ ) = _w_, _j_ _>_ 0,
for two predecessors, then _F_ _[j]_ ( _y_ ) = _y_ and _w_ = _F_ _[j][−]_ [1] ( _y_ ); thus _w_ is periodic. This also rules out recurrence of
one nonperiodic predecessor. 

**Corollary** **1.6** **(the** **complete** **finite-depth** **hierarchy).** Define


_C_ 0 = _{_ 1 _},_ _Cd_ +1 = _{Xt_ ( _y_ ) : _y_ _∈Cd,_ 3 ∤ _y,_ _t ≥_ 0 _,_ _Xt_ ( _y_ ) _>_ 1 _}._ (W.depthclasses)


Then _Cd_ is exactly the set of positive odd integers with first accelerated hitting time _d_ to one. Induct on _d_,
using (W.constructor) and uniqueness of the next odd value. Excluding one prevents extending its cycle, and
3 _| y_ supplies no predecessors. For _d ≥_ 1, different members of _Cd_ cannot lie on one another’s forward orbit:
such a visit would strictly decrease the remaining first-hitting depth. Thus every finite subset is an antichain.
The hierarchy exhausts finite convergent odd trajectories, without asserting that every odd integer belongs to
a finite level.


**2.** **Reference** **transfer** **and** **capacity** **of** **physical** **histories**


The word formulas now connect actual trajectories to the auxiliary residue distribution of [1, 2]. The affine
transfer follows [3, §2], and the selected-family comparison follows [3, §3]. We give their proofs with the
word orientation and normalization used here, then bound the total trajectory weight in each residue class.
These capacity bounds will compare weighted sums with the reference distribution. The quantitative mixing
estimate is stated here and proved in the later mixing section.


**The** **reference** **law** **and** **its** **normalization**


Write _Gq_ = Z _/_ 3 _[q]_ Z, including the one-point group _G_ 0, and _⟨f_ _⟩q_ = 3 _[−][q]_ [ �] _y∈Gq_ _[f]_ [(] _[y]_ [).] [A] [dyadic] [rational] [has] [an]

unambiguous image in every _Gq_ : a fraction with denominator a power of two is evaluated using the inverse of
that denominator modulo 3 _[q]_ . At positive levels, the units are the residues not divisible by three. We call _q_
the _ternary_ _residue_ _level_ of the modulus 3 _[q]_ . For _n ≥_ _m_, let _πn,m_ : _Gn_ _→_ _Gm_ be reduction modulo 3 _[m]_ . On an
auxiliary probability space let _Ki_ be independent with Pr( _Ki_ = _a_ ) = 2 _[−][a]_, _a ≥_ 1, and put _Si_ = _K_ 1 + _· · ·_ + _Ki_ .
Define



_Cn_ =



_n_



_i_ =1



3 _[i][−]_ [1] 2 _[−][S][i]_ (mod 3 _[n]_ ) _,_ _µn_ ( _y_ ) = Pr( _Cn_ = _y_ ) _,_ _fn_ = 3 _[n]_ _µn,_ _ρn_ = [2] (T.law)

3 _[f][n][.]_



Thus _f_ 0 = 1 and _ρ_ 0 = 2 _/_ 3. This normalization is applied once. The function _fn_ is the probability density
relative to the uniform measure on _Gn_, and _ρn_ is its scaled version. A _marker_ means the numerical factor


9


_ρn_ ( _x_ mod 3 _[n]_ ). To mark a trajectory weight, multiply it by this factor at the current end of the inverse
construction, which is the source of the corresponding forward trajectory. Its _marked_ _mass_ is the sum of those
products, whereas _unmarked_ _mass_ is the sum of the weights themselves. Markers are not indicator functions.
In particular _⟨fn⟩n_ = 1 and _⟨ρn⟩n_ = 2 _/_ 3. For _n ≥_ 1 their support consists of units. Reversing the iid word
shows that _Cn_ has the same law as _n_ iterations of _y_ _�→_ (3 _y_ + 1) _/_ 2 _[K]_ starting at zero. We use the inverseprefix order because its affine offset is exactly the one in (W.offset).


For _n ≥_ _m_, the first _m_ terms of _Cn_ are _Cm_ and every later term is zero modulo 3 _[m]_ . Consequently _µn_ projects
to _µm_ . Equivalently, the average of _fn_ over each fiber of _Gn_ _→_ _Gm_ is _fm_ . This is the projectivity identity for
the reference law.


The only analytic premise in this section is a fixed nonnegative envelope _ϵm_ satisfying, for every _n ≥_ _m ≥_ 1,


_⟨|fn −_ _fm ◦_ _πn,m|⟩n_ _≤_ _ϵm._ (T.mix)


Section 6 specifies the explicit coefficient and mixing envelope used in the density formula. The left side is
the unhalved L1 distance after uniform lifting, averaged over the full residue group. For _ρ_, the distance is
multiplied by 2 _/_ 3.


**One** **word** **as** **an** **affine** **injection**


Fix an inverse word _w_ of length _d_ and total valuation _A_ . Let _ωw_ = 3 _[d]_ 2 _[−][A]_ and _Cw_ be its offset from (W.offset).
If _q_ _≥_ _d_, the map


_Jw,q_ : _Gq−d_ _−→_ _Gq,_ _Jw,q_ ( _z_ ) = _Cw_ + 3 _[d]_ 2 _[−][A]_ _z_ (T.injection)


is well defined and injective. Its image is the single fiber _y_ = _Cw_ mod 3 _[d]_ . Indeed, changing _z_ by 3 _[q][−][d]_ changes
the expression by a multiple of 3 _[q]_, and 2 _[−][A]_ is a unit. This also proves bijectivity onto that fiber. For a real
function _g_ on _Gq−d_, define



( _Tw,qg_ )( _y_ ) =




_ωwg_ ( _Jw,q_ _[−]_ [1] [(] _[y]_ [))] _[,]_ _y_ _∈_ im _Jw,q,_

(T.operator)
0 _,_ otherwise _._



**Lemma** **2.1** **(exact** **transfer** **norms).** This operator is linear and positive, and


_⟨Tw,qg⟩q_ = 2 _[−][A]_ _⟨g⟩q−d,_ _⟨|Tw,qg|⟩q_ = 2 _[−][A]_ _⟨|g|⟩q−d._ (T.norm)


_Proof._ Sum over the affine image using its unique preimage. The scaling is 3 _[−][q]_ _ωw_ 3 _[q][−][d]_ = 2 _[−][A]_ . Positivity

makes the same calculation valid for absolute values. The empty word gives the identity, including _q_ = 0. 

At an odd integer root _M_, membership in this affine image is equivalent to integrality of the last inverse
endpoint. It also implies integrality of every earlier endpoint. More explicitly, the inverse recurrence has
denominator 3 _[i]_ at step _i_, and the full inverse numerator reduced modulo 3 _[i]_ is its step- _i_ numerator multiplied
by the unit 2 _[A][−][S][i]_ . Each integral endpoint is odd by induction, since the numerator 2 _[k][i]_ _xi−_ 1 _−_ 1 is odd.


Positivity is a separate condition. If _M_ _> Cw_, then _M_ _> Cv_ for each prefix _v_, because the offset partial sums
increase. The identities _xi_ = ( _M_ _−_ _Cw|i_ ) _/ωw|i_ prove every endpoint positive. Under this condition the value
of (T.operator) at _M_ is exactly the physical inverse word weight times its endpoint marker. The condition
_M_ _> Cw_ therefore identifies the residue transfer with positive integer trajectories.


**Prefix-free** **stopping** **and** **its** **exact** **deficit**


Let _V_ be a finite prefix-free set of inverse words, each of length at most _h_ . Set _p_ ( _V_ ) = [�] _w∈V_ [2] _[−][A]_ [(] _[w]_ [)] [and]

_q_ = _h_ + _k_, where _k_ _≥_ 1. A length- _q_ iid word can have at most one prefix in _V_ ; therefore _p_ ( _V_ ) _≤_ 1. Put






_w∈V_



_Tw,q_ ( _ρk ◦_ _πq−|w|,k_ ) _._ (T.selected)



_AV,q_ =






_w∈V_



_Tw,qρq−|w|,_ _LV,q,k_ =



**Lemma** **2.2** **(selected** **reference** **density).** Pointwise 0 _≤_ _AV,q_ _≤_ _ρq_, and


10


_⟨AV,q⟩q_ = _⟨LV,q,k⟩q_ = [2]




[2] _⟨ρq −_ _AV,q⟩q_ = [2]

3 _[p]_ [(] _[V]_ [ )] _[,]_ 3



(T.deficit)
3 [(1] _[ −]_ _[p]_ [(] _[V]_ [ ))] _[.]_



_Proof._ Condition the length- _q_ iid word on having prefix _w_ . Its remaining _q −|w|_ letters are independent

geometric variables, and its offset is _Cw_ + _ωwC_ tail. Its contribution to the full density is therefore _Tw,qρq−|w|_ .
The prefix events are disjoint. Their union gives the selected nonnegative subdensity, proving the pointwise
inequality. Its mean and that of _L_ follow from (T.norm) and _⟨ρr⟩_ = 2 _/_ 3. Subtract the means for the last
identity. This also covers _V_ empty or containing the empty word. 

**Theorem** **2.3** **(finite** **stopping** **transfer).** For 1 _≤_ _ℓ_ _≤_ _q_,



_⟨|LV,q,k −_ _ρℓ_ _◦_ _πq,ℓ|⟩q_ _≤_ [2] 3 _[{][p]_ [(] _[V]_ [ )] _[ϵ][k]_ [ +] _[ ϵ][ℓ]_ [+ 1] _[ −]_ _[p]_ [(] _[V]_ [ )] _[} ≤]_ [2] 3 _[{][ϵ][k]_ [ +] _[ ϵ][ℓ]_ [+ 1] _[ −]_ _[p]_ [(] _[V]_ [ )] _[}][.]_ (T.stopped)


_Proof._ Replace each coarse _ρk_ by _ρq−|w|_ . The triangle inequality, (T.norm), and (T.mix) bound the replacement

cost by (2 _/_ 3) _ϵk_ - _w_ [2] _[−][A]_ [(] _[w]_ [)][.] [The] [selected] [density] [differs] [from] _[ρ][q]_ [by] [the] [exact] [nonnegative] [deficit] [in] [(T.deficit).]

Finally replace _ρq_ by the lifted _ρℓ_ at cost (2 _/_ 3) _ϵℓ_ . The family retains its original reference weights. 


cost by (2 _/_ 3) _ϵk_







The same statements apply to any fixed subfamily of _V_ . If the family is chosen differently for different physical
parents, this theorem alone does not control that choice: partition the parents by their chosen family and pay
the comparison for each nonempty group, or prove a different coupling.


**Capacity** **of** **actual** **integer** **histories**


Let _H_ be a finite family of physically realized inverse histories from a fixed positive odd root _M_ . We call a
pair consisting of the word length and total valuation a _tag_ . At most _T_ _≥_ 0 distinct total tags ( _d, A_ ) occur.
Assume that each history has weight _ω_ = 3 _[d]_ 2 _[−][A]_ _≤_ _σ_, where _σ_ _≥_ 0, offset in [ _c−, c_ +], where _c−_ _≤_ _c_ +, and that
within each tag an integer source supports at most one history. Write _C_ = _c_ + _−_ _c−_ and



_Hq_ ( _a_ ) =




 

_h∈H_ : _xh≡a_ (3 _[q]_ )



_ωh._



**Theorem** **2.4** **(offset-window** **capacity).** For every _q_ _≥_ 0 and every residue _a_,






_a_



_Hq_ ( _a_ ) _ψ_ ( _a_ ) _≤_ _T_ ( _C_ + 3 _qσ_ ) _⟨|ψ|⟩q._ (T.capacity)

�����



3 _[q]_ _Hq_ ( _a_ ) _≤_ _T_ ( _C_ + 3 _[q]_ _σ_ ) _,_



�����



_Proof._ Fix a tag. Its slope _ω_ is constant, and _M_ = _ωxh_ + _Ch_ confines all sources to an interval of length _C/ω_ .

Sources in a residue class modulo 3 _[q]_ have spacing at least 3 _[q]_ . With no duplicate source within the tag, there
are at most 1 + _C/_ ( _ω_ 3 _[q]_ ) of them. Multiplication by _ω_ bounds their mass by _σ_ + _C/_ 3 _[q]_ . Sum at most _T_ tags.
Pairing the pointwise bound with _|ψ|_ proves the second inequality. 

Any restriction of _H_ obeys the same bound, without renormalization. If total depth and valuation are both at
most _S_, one may take _T_ = ( _S_ + 1) [2] . For _B_ concatenated blocks of slopes at most _β_, one may take _σ_ = _β_ _[B]_ .
The boundary term 3 _[q]_ _σ_ is retained at every level.


Pairing (T.stopped) with such a parent histogram yields a physical marked variation bound of


2
(T.pairing)
3 _[T]_ [(] _[C]_ [ + 3] _[q][σ]_ [)(] _[ϵ][k]_ [ +] _[ ϵ][ℓ]_ [+ 1] _[ −]_ _[p]_ [(] _[V]_ [ ))] _[.]_


To identify this pairing with an orbit extension, check both integrality and positivity as above for every
selected child. All comparisons remain exact when the formal residue class contains just one occupied physical
source.


11


**A** **finite** **root** **period**


**Lemma** **2.5** **(root** **residues).** For _q_ _≥_ 0, every interval of 3 _[q]_ consecutive positive indices _s_ contains exactly
one _Rs_ = (4 _[s]_ _−_ 1) _/_ 3 in each residue modulo 3 _[q]_ . For _q_ _≥_ 1, _Rs_ is a unit exactly when 3 does not divide _s_ .


_Proof._ For _t ≥_ 1, _ν_ 3(4 _[t]_ _−_ 1) = 1 + _ν_ 3( _t_ ). If 3 ∤ _t_, then (4 _[t]_ _−_ 1) _/_ 3 = 1 + 4 + _· · ·_ + 4 _[t][−]_ [1] is _t_ modulo three. Next,

if _a_ _≡_ 1 (mod 3), then _a_ [2] + _a_ + 1 has valuation one: writing _a_ = 1 + 3 _z_ gives 3(1 + 3 _z_ + 3 _z_ [2] ). Factoring
_a_ [3] _−_ 1 shows that multiplying _t_ by three raises the valuation by one. This proves the formula for all _t_ . Now
_Rs_ + _t −_ _Rs_ = 4 _[s]_ (4 _[t]_ _−_ 1) _/_ 3 has valuation _ν_ 3( _t_ ). Two indices have the same root residue exactly when they agree
modulo 3 _[q]_ . Finally _Rs_ _≡_ _s_ (mod 3). 

A finite root family can therefore realize a full ternary average exactly. To use this average uniformly at later
stages, we must also control the total subsequent change of the marks at each fixed root.


**3.** **Stopped** **reference** **blocks** **and** **a** **global** **continuation** **schedule**


The preceding identities apply to any suitable finite word family. We now construct families by stopping when
the affine slope first becomes small enough. Grouping several stopped words controls both size growth and
the ordinary step count. Crucially, these families depend on the prescribed block index, not on the integer to
which they are attached. Their probability space is the reference law of (T.law).


**A** **constant-slope** **stopping** **rule**


Let _λ_ = log2 3 and _β_ = 1 _/_ 8. For an inverse word _w_ define its depth _d_, total valuation _A_, displacement
_Y_ = _A −_ _λd_, and ordinary step count _R_ = _A_ + _d_ . Its slope is 2 _[−][Y]_, so the displacement is the negative
base-two logarithm of that slope. Let _τ_ be the first positive depth with [�] _i≤τ_ [(] _[K][i]_ _[−]_ _[λ]_ [)] _[≥]_ [3.] [Write] _[Y, R]_



base-two logarithm of that slope. Let _τ_ be the first positive depth with [�] _i≤τ_ [(] _[K][i]_ _[−]_ _[λ]_ [)] _[≥]_ [3.] [Write] _[Y, R]_

also for the stopped totals. For integer _E_ _≥_ 1, let _V_ ( _E_ ) consist of first-crossing words with _A < E_, and set
_p_ ( _E_ ) = [�] _w∈V_ ( _E_ ) [2] _[−][A]_ [(] _[w]_ [)][,] _[ε]_ [(] _[E]_ [) = 1] _[ −]_ _[p]_ [(] _[E]_ [).]


The set _V_ ( _E_ ) is finite because its positive parts sum to at most _E −_ 1, and prefix-free because a first-crossing
word cannot properly extend another. It may be empty for small _E_ . Every word in it has slope at most _β_ .


**Lemma** **3.1** **(stopped** **exponential** **moments).** The stopping time is almost surely finite, and E _e_ _[sR]_ _< ∞_
for some _s >_ 0. The vector ( _Y, R_ ) has an exponential moment in a neighborhood of zero.


_Proof._ Put _X_ = _K −_ _λ_ . Its mean is 2 _−_ _λ >_ 0. Its MGF is finite around zero, so for some _t >_ 0, _q_ = E _e_ _[−][tX]_ _<_ 1.

If _τ_ _> n_, the displacement at depth _n_ is below three. Markov’s inequality gives


Pr( _τ_ _> n_ ) _≤_ _e_ [3] _[t]_ _q_ _[n]_ _._ (S.tautail)



_w∈V_ ( _E_ ) [2] _[−][A]_ [(] _[w]_ [)][,] _[ε]_ [(] _[E]_ [) = 1] _[ −]_ _[p]_ [(] _[E]_ [).]



For small _s_ _>_ 0, let _g_ ( _s_ ) = E _e_ [2] _[s]_ [(] _[K]_ [+1)] ; choose _s_ with _g_ ( _s_ ) _q_ _<_ 1. On _τ_ = _n_, _R_ = [�] _i≤n_ [(] _[K][i]_ [+ 1).] [By]

Cauchy–Schwarz and Pr( _τ_ = _n_ ) _≤_ Pr( _τ_ _> n −_ 1),


E( _e_ _[sR]_ ; _τ_ = _n_ ) _≤_ _g_ ( _s_ ) _[n/]_ [2] _e_ [3] _[t/]_ [2] _q_ [(] _[n][−]_ [1)] _[/]_ [2] _._


Summing the geometric majorant proves the claim. Since _|Y | ≤_ (1 + _λ_ ) _R_, a sufficiently small joint exponential
moment follows. 

**Lemma** **3.2** **(exact** **stopped** **means** **and** **concentration).** Set _µY_ = E _Y_ and _µR_ = E _R_ . Then



_µR_
_µY_ = (2 _−_ _λ_ )E _τ_ _≥_ 3 _,_ _µR_ = 3E _τ,_
(log 2) _µY_



3
= (S.means)
log(4 _/_ 3) _[.]_



For each fixed _δ_ _>_ 0 there are finite positive _Cδ, cδ_ such that independent stopped copies obey



_l_



_i_ =1



�����



_l_



_i_ =1








_> δl_ or
�����



_Ri −_ _lµR_




_> δl_
�����



_≤_ _Cδe_ _[−][c][δ][l]_ _._ (S.corridor)



Pr



������



_Yi −_ _lµY_



_Proof._ The event _τ_ _≥_ _i_ depends only on _K_ 1 _, . . ., Ki−_ 1. Independence and absolute integrability allow
summing E[ _Ki_ 1 _τ_ _≥i_ ] = 2 Pr( _τ_ _≥_ _i_ ). Thus E [�] _i≤τ_ _[K][i]_ [= 2][E] _[τ]_ [,] [which] [gives] [the] [two] [means] [without] [an] [unbounded]

optional-stopping assertion. The stopped displacement is at least three pointwise. The ratio follows from
(2 _−_ _λ_ ) log 2 = log(4 _/_ 3). For a centered coordinate _Z_ = _Y_ _−_ _µY_ or _R −_ _µR_, its log-MGF is differentiable at


12


zero with derivative zero. Choose _t >_ 0 small enough that log E _e_ _[tZ]_ _< tδ/_ 2, and likewise for _−Z_ . Markov’s
inequality bounds each of the four tails by _e_ _[−][tδl/]_ [2] ; take the minimum exponent and sum the four bounds. 

These constants are effective: (S.tautail) and the displayed geometric majorant give explicit tails for stoppedword expectations and MGFs. At fixed depth, a large-valuation tail is bounded by the geometric MGF; the
depth tail is bounded by the majorant above. Finite rational searches for strict inequalities therefore terminate.
Their numerical optimization is not used in the density score.


**An** **elementary** **precision** **tail** **with** **a** **fully** **fixed** **range**


**Lemma** **3.3** **(two-binomial-tail** **certificate).** For every integer _E_ _≥_ 256,


_ε_ ( _E_ ) _≤_ 2 _e_ _[−][E/]_ [75] _≤_ 2 _[−][E/]_ [100] _._ (S.timeout)


_Proof._ Put _N_ = _⌊_ 2 _E/_ 5 _⌋_ and _L_ = _⌈λN_ + 3 _⌉_ . If _L ≤_ [�] _i≤N_ _[K][i]_ _[< E]_ [,] [then] [the] [displacement] [has] [crossed] [three]

by depth _N_ and the first-crossing total is below _E_ . Consequently


_ε_ ( _E_ ) _≤_ Pr _{_ Bin( _L −_ 1 _,_ 1 _/_ 2) _≥_ _N_ _}_ + Pr _{_ Bin( _E −_ 1 _,_ 1 _/_ 2) _≤_ _N_ _−_ 1 _}._ (S.binomial)


This is the exact waiting-time correspondence: the sum of _N_ positive geometric variables is the trial of the
_N_ -th success. Both _E −_ 1 and _N_ _−_ 1 in the second event are essential.

For a sum of _n ≥_ 1 fair bits, either centered tail at distance _a ≥_ 0 is at most _e_ _[−]_ [2] _[a]_ [2] _[/n]_ . Indeed a centered bit
has MGF cosh( _t/_ 2) _≤_ _e_ _[t]_ [2] _[/]_ [8], since the derivative of log cosh _u_ is tanh _u ≤_ _u_ for _u ≥_ 0; symmetry handles _−t_ .
Independence and optimization at _t_ = 4 _a/n_ prove the bound.


Use _λ <_ 8 _/_ 5, proved by 3 [5] _<_ 2 [8] . With _n_ = _L −_ 1,




[8] 5 _[N]_ [+ 3] _[ ≤]_ [16] 25 _[E]_ [ + 3] _[ ≤]_ 3 [2] _[E,]_ _N_ _−_ _[n]_ 2



_n <_ [8]




_[n]_ 2 _[>]_ 5 [1] _[N]_ _[−]_ [3] 2 _[≥]_ 252 _[E][ −]_ [17] 10 _[≥]_ 151 _[E.]_



The last inequalities hold for _E_ _≥_ 256. The first probability in (S.binomial) is therefore at most _e_ _[−][E/]_ [75] . In
the second event the downward distance is ( _E −_ 1) _/_ 2 _−_ ( _N_ _−_ 1) _≥_ _E/_ 10 + 1 _/_ 2, so its probability is at most
_e_ _[−][E/]_ [50] . Their sum is at most 2 _e_ _[−][E/]_ [75] . Finally log 2 _<_ 7 _/_ 10: the first four terms of _e_ [7] _[/]_ [10] sum to more than
two. Thus _E_ (1 _/_ 75 _−_ (log 2) _/_ 100) _≥_ 256(19 _/_ 3000) _>_ log 2, proving the second bound. 

This conservative exponent fixes an effective continuation schedule. It does not replace the sharper reference
survival certificate used for the initial word family. In the next section we show that changing to this
continuation after a sufficiently long initial history loses arbitrarily little marked mass, with that initial choice
fixed before the cutoff limit.


**Global** **indices,** **finite** **parsing,** **and** **bounded** **offsets**


Fix once and for all


_Ei_ = _⌈_ 1000 log2( _i_ + 2) _⌉_ ( _i ≥_ 1) _._ (S.precision)


Then _Ei_ _≥_ 256 and (S.timeout) gives _ε_ ( _Ei_ ) _≤_ ( _i_ + 2) _[−]_ [10] . For any word of depth _d_, (W.offset) and _Ki_ _≥_ 1 give



0 _≤_ _Cw_ _≤_



_d_



_i_ =1



3 _[i][−]_ [1] 2 _[−][i]_ = (3 _/_ 2) _[d]_ _−_ 1 _._ (S.offset)



For concatenated words _wi_ _∈_ _V_ ( _Ei_ ), successive slopes are at most _β_ . The composition identity (W.compose)
bounds the complete offset by the fixed finite number



_β_ _[i][−]_ [1] ((3 _/_ 2) _[E][i][−]_ [1] _−_ 1) _< ∞._ (S.offsetsum)



_C∞_ =






_i≥_ 1



The bracket grows at most polynomially in _i_, while _β_ _[i][−]_ [1] is geometric. A ratio bound on a polynomial-geometric
tail gives effective truncation. The factors _β_ _[i][−]_ [1] provide the accumulated contraction in this sum.


13


Concatenations of a prescribed finite number of prefix-free blocks have a unique parsing. Parse the first word
at its first crossing, remove it, and repeat with the next prescribed precision. If one concatenation properly
extended another with the same number of component blocks, this parsing would force every component to
agree and leave no extension. Thus the concatenation family is prefix-free, as is every restriction of it.


**Rational** **corridors** **and** **finite** **selection**


Fix a rational outer tolerance _δ_ _>_ 0. Effective approximation of (S.means) supplies rational centers satisfying


_|µ_                  - _Y_ _−_ _µY | < δ/_ 4 _,_ _|µ_                  - _R −_ _µR| < δ/_ 4 _._ (S.centers)


For a concatenation of _l_ stopped blocks retain the rational inner bounds


_|Y_ _−_ _µ_                 - _Y l| ≤_ ( _δ/_ 2) _l,_ _|R −_ _µ_                 - _Rl| ≤_ ( _δ/_ 2) _l._ (S.innercorridor)


The true _δ/_ 4-corridor is contained in this inner corridor, which is contained in the true _δ_ -corridor. Both
inclusions follow from the triangle inequality. Thus selection preserves the outer geometric bounds while its
rejected mass is controlled by (S.corridor) at tolerance _δ/_ 4.


This is a decidable finite selection. The _R_ -comparison is rational. For a rational endpoint _a/b_, _b_ _>_ 0,
comparison of _Y_ = _A −_ _d_ log2 3 with _a/b_ reduces, when _bA −_ _a_ _≥_ 0, to comparing the integers 2 _[bA][−][a]_ and
3 _[bd]_ . If _bA −_ _a_ _<_ 0, its sign decides the comparison; depth zero is rational. Both inequalities defining the
absolute-value bound are handled this way.


For the continuation construction, use the effective constants _Cδ/_ 4 _, cδ/_ 4 from (S.corridor). Every transition and
macroblock below uses these concentration constants, while its geometric conclusions use the outer tolerance
_δ_ .


**Parent-independent** **macroblocks** **at** **the** **actual** **current** **count**


Fix _δ_ = 1 _/_ 20000 for the later clock, choose the centers above, and take a fixed _L >_ 0 with _cδ/_ 4 _L >_ 10. For
cumulative original-block count _B_ _≥_ 0, define


_ℓ_ ( _B_ ) = _⌈L_ log( _B_ + 2) _⌉,_ _Bj_ +1 = _Bj_ + _ℓ_ ( _Bj_ ) _._ (S.schedule)


A _macroblock_ groups _ℓ_ ( _B_ ) successive stopped blocks. The next family _CB_ consists of concatenations _wi_ _∈_ _V_ ( _Ei_ ),
_B_ _< i ≤_ _B_ + _ℓ_ ( _B_ ), satisfying the following decidable displacement and step-count corridors:




- _R_ ( _wi_ ) _−_ _µ_ - _Rℓ_ ( _B_ ) _| ≤_ ( _δ/_ 2) _ℓ_ ( _B_ ) _._ (S.macro)



_|_




- _Y_ ( _wi_ ) _−_ _µ_ - _Y ℓ_ ( _B_ ) _| ≤_ ( _δ/_ 2) _ℓ_ ( _B_ ) _,_ _|_



It is finite, prefix-free, and independent of the physical parent. Its reference mass _pB_ obeys



( _Ei −_ 1) = _O_ (log [2] ( _B_ + 2)) _._


(S.macrodeficit)



1 _−_ _pB_ _≤_ _ℓ_ ( _B_ )( _B_ + 3) _[−]_ [10] + _Cδ/_ 4 _e_ _[−][c][δ/]_ [4] _[ℓ]_ [(] _[B]_ [)] = _O_ (( _B_ + 2) _[−]_ [9] ) _,_ _hB_ _≤_



_B_ + _ℓ_ ( _B_ )



_i_ = _B_ +1



_Proof._ Independently sample complete stopped blocks. They have total mass one by (S.tautail); restarting

after a finite stopping word gives the same law because each concatenation has probability equal to the
product of its word probabilities. Reject if any block exceeds its prescribed precision or either inner corridor
fails. By (S.centers)–(S.innercorridor), that failure implies failure of the true quarter-tolerance corridor. The
union bound, (S.timeout), and (S.corridor) give the estimate. The depth bound follows from _d_ _≤_ _A_ _<_ _Ei_
for every component. Since _ℓ_ ( _B_ ) = _O_ (log( _B_ + 2)) and _cδ/_ 4 _L >_ 10, the final polynomial bound has constants
independent of the starting count _B_ 0. 

In particular _pB_ _>_ 0 eventually. At a fixed starting _B_ 0, every retained continuation satisfies the summed
corridors, with only its fixed incoming prefix contributing additive constants. The map from displacement
and step count to valuation and depth is invertible:


_d_ = ( _R −_ _Y_ ) _/_ (1 + _λ_ ) _,_ _A_ = ( _λR_ + _Y_ ) _/_ (1 + _λ_ ) _._ (S.tags)


14


Windows of width _O_ ( _B_ ) in both _Y, R_ therefore permit _O_ (( _B_ +1) [2] ) total integer tags, with constants depending

only on the fixed corridors. Applying (T.capacity) retains this tag cost, the offset envelope, and the boundary
term 3 _[q]_ _β_ _[B]_ . At _k_ = _⌈B/_ 1000 _⌉_ and _q_ = _k_ next + _hB_, _q/B_ tends to 1 _/_ 1000 _<_ log3 8, so that boundary term
decays exponentially. For the full history from block one, if _ϵk_ _≤_ _C_ 6 _/k_ [6], (T.pairing) has summable increments:
the unrestricted _O_ ( _B_ [2] log [2] _B_ ) tag bound times _O_ ( _B_ _[−]_ [6] + _B_ _[−]_ [9] ) is summable even over every integer _B_ . The
tighter corridor tag count removes the harmless log [2] _B_ factor when its literal hypotheses are available.


For the literal application, set _k_ old = _⌈B/_ 1000 _⌉_, _k_ new = _⌈_ ( _B_ + _ℓ_ ( _B_ )) _/_ 1000 _⌉_, and _q_ = _k_ new + _hB_ . In (T.stopped),
use _k_ = _k_ new and its _ℓ_ = _k_ old. The hypotheses 1 _≤_ _k_ old _≤_ _q_ hold for _B_ _≥_ 1. Any initial _B_ = 0 stage is
separate finite bookkeeping; positive-level mixing is used only for the eventual tail above.


When the continuation starts after a large count _B_ 0, the schedules (S.precision) and (S.schedule) use that

actual count. Restarting a fixed small macro index would leave an initial rejection probability without a
bound. The next section also retains the number of incoming tags in the error bound and proves that its
product with the continuation tail tends to zero as the initial history is extended.


**4.** **A** **finite** **graft** **with** **uniformly** **vanishing** **weighted** **loss**


We need to extend a family with positive marked mass while retaining control of the trajectories’ sizes and

step counts. An initial family of words is called a _seed_ _family_ . A _graft_ keeps a finite initial segment of seed
blocks, appends a finite transition, and then continues with the stopped macroblocks of the preceding section.
Its _splice_ _index_ is the number of seed blocks retained. The estimate below bounds the marked mass lost in
this change of continuation, uniformly in the root.


Quantitative reference mixing and lower bounds on the seed marks are explicit premises here. They are
established in the mixing, seed-mark and persistent-root sections. All estimates below retain the actual
inverse-history weights _ω_ = 3 _[d]_ 2 _[−][A]_ .


**The** **seed** **words** **and** **their** **geometric** **interface**


Fix an integer _b_ 0 _≥_ 32 [5], and define




[201] _g_ = [2013]

200 _[,]_ 2000



_bt_ +1 = _bt_ + _⌊bt/_ 100 _⌋,_ _mb_ = _⌈b_ [3] _[/]_ [5] _⌉,_ _γ_ = [201]



(G.seed)
2000 _[.]_



Here _t_ counts seed blocks. At stage _t_, take exactly the words


_Vt_ = _{w_ : _|w|_ = _bt,_ _|A_ ( _w_ ) _−_ 2 _bt| ≤_ _mbt}._ (G.fixedseed)


The parameter _bt_ also specifies the parent-size threshold 16 _[b][t]_ . Every family is finite, since its positive letters
have bounded total valuation, and prefix-free, since all its words have the same length. The seed fixes the
depth and restricts the total valuation. The later stopped blocks retain their own first-crossing rule from
Section 3; their survival and graft estimates are established separately below.


For a positive odd root _M_ _≥_ 16 _[b]_ [0], let _Pt_ ( _M_ ) contain the physically realized concatenations of the first _t_ such
words. The empty concatenation at _t_ = 0 is included. Histories retain their complete words and cuts; identical
copies are not counted as different histories. Write _xh, ωh, Ch_ for source, slope and offset. All integral positive
odd sources are admitted, including nonunits; markers at positive level vanish on the latter.


**Lemma** **4.1** **(seed** **geometry** **and** **actual** **capacity).** Set


_C_ tag = 20(4 _b_ 0 + 1) _,_ _C_ in = _C_ tag(2 _[b]_ [0][+1] + 16 _[b]_ [0] ) _,_ _Pt_ = _C_ in( _t_ + 1) [3] _g_ _[t]_ _._ (G.capacityconstant)


Every history in _Pt_ ( _M_ ) satisfies


_xh_ _≥_ 16 _[b][t]_ _,_ _ωh_ _≤_ 16 _[b]_ [0] _[−][b][t]_ _,_ 0 _≤_ _Ch_ _≤_ 2 _[b]_ [0][+1] _,_ _b_ 0 _γ_ _[t]_ _≤_ _bt_ _≤_ _b_ 0(101 _/_ 100) _[t]_ _._ (G.prefix)



There are at most _C_ tag( _t_ + 1) [3] _g_ _[t]_ _≤_ _Pt_ total depth/valuation tags. For _H_ [in]



_h_ : _xh≡a_ (3 _[q]_ ) _[ω][h]_ [,]



_t,q_ [in] [(] _[a]_ [) =][ �]



3 _[q]_ _Ht,q_ [in] [(] _[a]_ [)] _[ ≤]_ _[P][t]_ (0 _≤_ _q_ _≤_ 2 _bt_ ) _._ (G.incapacity)


These bounds are independent of the root and persist under restriction of the history family without
renormalization.


15


_Proof._ Write _λ_ = log2 3 _<_ 8 _/_ 5, using 3 [5] _<_ 2 [8] . For _b ≥_ 32 [5], _mb/b ≤_ 2 _b_ _[−]_ [2] _[/]_ [5] _≤_ 1 _/_ 512, so every selected word



satisfies



_Y_ = _A −_ _λb ≥_ (2 _−_ _λ_ ) _b −_ _mb_ _> b/_ 3 _,_ _Cw_ _≤_ (3 _/_ 2) _[b]_ _−_ 1 _<_ 2 _[b]_ _._ (G.seedgeometry)



The offset estimate is (S.offset). At a parent _R ≥_ 16 _[b]_, it gives _R −_ _Cw_ _> R/_ 2, and hence



_x_ = _[R][ −]_ _[C][w]_

_ωw_




_>_ 2 _[b/]_ [3] _[−]_ [1] _R,_ _ωw_ _<_ 2 _[−][b/]_ [3] _._



Since _b/_ 3 _−_ 1 _≥_ 4 _⌊b/_ 100 _⌋_ on the stated range, _x ≥_ 16 _[⌊][b/]_ [100] _[⌋]_ _R_ and _ωw_ _≤_ 16 _[−⌊][b/]_ [100] _[⌋]_ . This also gives positivity
for every compatible word and its prefixes. Multiplying proves the endpoint and slope bounds in (G.prefix).


The composition identity (W.compose) bounds the total offset by



2 _[−]_ [3] _[j]_ _<_ 2 _[b]_ [0][+1] _,_






_j<t_



16 _[b]_ [0] _[−][b][j]_ 2 _[b][j]_ _≤_ 2 _[b]_ [0][ �]


_j≥_ 0



since _bj_ _−_ _b_ 0 _≥_ _j_ . Also _⌊b/_ 100 _⌋≥_ _b/_ 200 for _b ≥_ 200; the recurrence bounds in (G.prefix) follow.



For the tag count put _B∗_ =

[�]



_j<t_ _[b][j]_ [and] _[m][∗]_ [=] [�]



For the tag count put _B∗_ = [�] _j<t_ _[b][j]_ [and] _[m][∗]_ [=] [�] _j<t_ _[m][b][j]_ [.] [Total] [depth] [is] [exactly] _[B][∗]_ [,] [and] [total] [valuation]

lies in [2 _B∗_ _−_ _m∗,_ 2 _B∗_ + _m∗_ ]. There are therefore at most 2 _m∗_ + 1 total depth/valuation tags. The exact
comparison (101 _/_ 100) [3] _< g_ [5], together with _mb_ _≤_ 2 _b_ [3] _[/]_ [5], gives _m∗_ _≤_ 2 _tb_ [3] 0 _[/]_ [5] _g_ _[t]_, whence


2 _m∗_ + 1 _≤_ (4 _b_ 0 + 1)( _t_ + 1) _g_ _[t]_ _≤_ _C_ tag( _t_ + 1) [3] _g_ _[t]_ _._ (G.seedtags)


We retain the latter conservative constant in the continuation estimates.


A source and the total depth determine the canonical forward word; the prescribed block lengths determine
all seed cuts. There is at most one history per source in each tag. Apply (T.capacity) with offset width 2 _[b]_ [0][+1]

and slope bound 16 _[b]_ [0] _[−][b][t]_ . If _q_ _≤_ 2 _bt_, its boundary term is at most 16 _[b]_ [0] (9 _/_ 16) _[b][t]_ _≤_ 16 _[b]_ [0], giving (G.incapacity).
Restriction can only remove nonnegative weights. 

**Inputs** **and** **parameter** **order** **for** **the** **graft**


Assume (T.mix) with _ϵk_ _≤_ _C_ 6 _/k_ [6] for _k_ _≥_ 1, where the nonnegative _C_ 6 is fixed. The density recipe uses
the particular source coefficient to be specified in its mixing section; the present implication holds for any
coefficient satisfying this premise. For _t ≥_ 0 put _at_ = _⌊bt/_ 4 _⌋≥_ 1, and define the incoming mark



0 _g_ _[t]_, whence



_Zt_ ( _M_ ) =




 

_h∈Pt_ ( _M_ )



_ωh ρat_ ( _xh_ mod 3 _[a][t]_ ) _._ (G.inmark)



The geometric lemma above does not assert that this mark is positive. The later seed-score argument is to
supply a fixed finite nonempty pool _R_ of distinct positive odd roots, all at least 16 _[b]_ [0], and numbers _zM_ _≥_ 0
such that, for some fixed _N_,



_Zt_ ( _M_ ) _≥_ _zM_ ( _t ≥_ _N,_ _M_ _∈R_ ) _,_ 0 _< W_ _≤_ 

_M_ _∈R_



_zM_

(G.marks)
_M_ _[.]_



The graft theorem preserves the pool, its persistent lower marks _zM_, and its score _W_ . When counting sources
we additionally require (W.antichain) and finite paths from the roots to the chosen target.


Fix the stopping section’s _δ_ = 1 _/_ 20000, _β_ = 1 _/_ 8, means _µY, µR_, rational centers (S.centers), and concentration
constants _Cδ/_ 4 _, cδ/_ 4 _>_ 0 at tolerance _δ/_ 4. Choose one integer _L ≥_ 1 with _cδ/_ 4 _L >_ 10. The global precisions
are _Ei_ = _⌈_ 1000 log2( _i_ + 2) _⌉_, and macro lengths are _ℓ_ ( _B_ ) = _⌈L_ log( _B_ + 2) _⌉_ . All these choices precede the splice
index _t_, and _t_ will precede any physical counting cutoff.


**The** **transition** **and** **its** **error** **bound**


At a proposed splice _t_, write



_E_ = _⌊_




- _bt⌋,_ _B_ 0 = _⌊E/_ 4 _⌋,_ _k_ 0 = _⌈B_ 0 _/_ 1000 _⌉,_ _Q_ = 2 _bt._ (G.transition)


16


Take _B_ 0 words from _V_ ( _E_ ), and retain the concatenation only if its total displacement and step count satisfy


_|Y_ _−_ _µ_               - _Y B_ 0 _| ≤_ ( _δ/_ 2) _B_ 0 _,_ _|R −_ _µ_               - _RB_ 0 _| ≤_ ( _δ/_ 2) _B_ 0 _._


These decidable inner bounds imply the outer _δ_ -corridors about the true means, by (S.centers)–(S.innercorridor).
This fixed transition family is finite, prefix-free and independent of the physical parent. It has maximum
depth at most _B_ 0( _E −_ 1) _≤_ _bt/_ 4. For _E_ _≥_ 256, its reference mass _pt_ obeys


1 _−_ _pt_ _≤_ _B_ 0 2 _[−][E/]_ [100] + _Cδ/_ 4 _e_ _[−][c][δ/]_ [4] _[B]_ [0] _._ (G.transitionfailure)


Indeed sample _B_ 0 complete stopped blocks first, of total reference mass one. The union of their precision
failures has probability at most _B_ 0 _ε_ ( _E_ ); (S.timeout) and the quarter-tolerance concentration bound give the
two terms. Retained words keep their original reference weights.


Apply this same family to each incoming endpoint, keeping its original weight. Mark the resulting physical
endpoint at level _k_ 0, and call the total _Zt,_ [hyb] 0 [(] _[M]_ [).] [Physical] [realization] [for] [every] [compatible] [branch] [will] [be]

established below before using the comparison. For sufficiently large _t_, _k_ 0 _≥_ 1, _at_ _≤_ _Q_, and the maximum
transition depth plus _k_ 0 is at most _Q_ . Use (T.stopped) with the possibly enlarged depth bound _h_ = _Q −_ _k_ 0,
rather than requiring _Q_ to be the minimal possible level. Then (G.incapacity) gives



_a_ [6]



_t_




_._ (G.transitiondebit)



_|Z_ [hyb]



_t_ [tr] [:=] [2]



_t,_ [hyb] 0 [(] _[M]_ [)] _[ −]_ _[Z][t]_ [(] _[M]_ [)] _[| ≤]_ _[D]_ _t_ [tr]



3 _[P][t]_




- _C_ 6
_k_ [6]



6

+ _[C]_ [6]
0 [6] _a_ [6] _t_



+ _B_ 0 2 _[−][E/]_ [100] + _Cδ/_ 4 _e_ _[−][c][δ/]_ [4] _[B]_ [0]



The bound includes both mixing terms and the rejected reference mass. In particular, the incoming estimate
is used only at its allowed level _Q_ = 2 _bt_ .


This error bound tends to zero uniformly in the root. To see the dependence explicitly, for _E_ _≥_ 256 one has




- _bt/_ 16 _≤_ _B_ 0 _≤_




- _bt/_ 4 _,_ _k_ 0 _≥_




- _bt/_ 16000 _,_ _at_ _≥_ _bt/_ 8 _._



_E_ _≥_




- _bt/_ 2 _,_



For fixed _c >_ 0, _e_ _[−][cu]_ _≤_ _r_ ! _c_ _[−][r]_ _u_ _[−][r]_, by the _r_ -th term of the exponential series. Use _r_ = 7 on the precision term,
including its factor _B_ 0, and _r_ = 6 on the corridor term. It follows that _Dt_ [tr] _[≤]_ _[C]_ [tr] _[P][t][b]_ _t_ _[−]_ [3] for a fixed effective

_C_ tr. Since _g_ _< γ_ [3], ( _t_ + 1) [3] ( _g/γ_ [3] ) _[t]_ _→_ 0, as required.


**Composed** **offsets** **and** **realization** **of** **every** **retained** **branch**


It is useful to replace the stopped section’s infinite offset envelope by a finite rational upper bound. Let



_C_ _∞_ =



1997



_i_ =1



8 [1] _[−][i]_ ( _i_ + 2) [1000] + [4] 3 [8] _[−]_ [1997][2000][1000] _[.]_ (G.offsetconstant)



Then _C∞_ _≤_ _C_ _∞_ . In fact (3 _/_ 2) _[E][i][−]_ [1] _−_ 1 _<_ ( _i_ + 2) [1000] . For _Di_ = 8 [1] _[−][i]_ ( _i_ + 2) [1000] and _i_ _≥_ 1998, the binomial
theorem gives



�1000 1
_≤_
8(1 _−_ 1000 _/_ ( _i_ + 2)) _[≤]_ [1] 4 _[.]_



_Di_ +1

_Di_



= [1]

8




- 1
1 +
_i_ + 2



Summing this geometric tail proves the assertion.


The transition counts as the first _B_ 0 appended stopped blocks. Its exceptional common precision _E_ is not
substituted into the later logarithmic schedule. At every later macro start use its actual cumulative appended
count:


_Bj_ +1 = _Bj_ + _ℓ_ ( _Bj_ ) _,_ _CBj_ uses the indices _Bj_ _< i ≤_ _Bj_ +1 _._ (G.continuation)


Every complete appended word, through any such stage, has slope at most _β_ _[B]_ and offset at most


_C_ app _≤_ [(3] _[/]_ [2)] _[E][−]_ [1] + _C_ _∞._

1 _−_ _β_


For the transition this is a geometric sum over its _B_ 0 contractions. For the later blocks the preceding
contractions are _β_ _[i][−]_ [1], including the transition, so their contribution is a tail of the global envelope. The
continuation therefore uses its actual cumulative block index.


17


Compose with an incoming seed history:


_M_ = _ω_ pre _ω_ app _x_ + _C_ pre + _ω_ pre _C_ app _._


By (G.prefix), _E_ _≤_ _bt_, and 3 _/_ 2 _<_ 2,



_ω_ pre _C_ app _≤_ 16 _[b]_ [0]




- 8 7 [2] _[−]_ [3] _[b][t]_ [+] _[ C]_ _[∞]_ [2] _[−]_ [4] _[b][t]_ _−→_ 0 _._ (G.offsetabsorption)



Choose a fixed splice threshold so that the displayed bound is at most one thereafter, and put _C∗_ := 2 _[b]_ [0][+1] + 1.
Every total offset is then at most _C∗_ _<_ 16 _[b]_ [0] _≤_ _M_, uniformly in root, stage and level. The same bound
holds for prefixes of a selected appended word, whose offset partial sums only increase. By (T.injection),
compatibility gives integrality of every endpoint; the strict offset margin and (W.inverse) give positivity and
oddness. Thus each formal compatible branch counted by the transfer is exactly a physical branch with the
stated valuations. These are precisely the branches used in the transition and continuation comparisons.


**Uniform** **continuation** **capacity** **and** **its** **complete** **tail**


The transition corridor and all subsequent macro corridors add. At a cumulative count _B_ _≥_ _B_ 0, every retained
appended word satisfies


_|Y_ app _−_ _µY B| ≤_ _δB,_ _|R_ app _−_ _µRB| ≤_ _δB._ (G.totalcorridor)


Under (S.tags), the possible depths occupy an interval of length 4 _δB/_ (1 + _λ_ ), and the valuations an interval
of length 2 _δB_ . Since _λ >_ 1 and 2 _δ_ _<_ 1, there are at most ( _B_ + 1) [2] appended integer tags. Together with the
incoming tag count this permits at most _Pt_ ( _B_ + 1) [2] combined total tags.


Within a combined total tag, a source determines its complete forward word. Its reversal determines the

first _t_ seed cuts, then the _B_ 0 transition first crossings and all later prescribed macro cuts. Hence there is at
most one history per source in a tag, even if multiple pairs of incoming/appended tags have the same sum.
Applying (T.capacity) anew, with the composed offset width and _ω_ pre _≤_ 1, gives


3 _[q]_ _Ht,B,q_ [hyb] [(] _[a]_ [)] _[ ≤]_ _[P][t]_ [(] _[B]_ [ + 1)][2][(] _[C][∗]_ [+ 3] _[q][β][B]_ [)] ( _q_ _≥_ 0) _._ (G.hybridcapacity)


Unlike (G.incapacity), this fresh spacing estimate is valid at every level. All its constants were fixed before _t_ .


For definiteness, the following explicit threshold suffices to control the boundary term:


_B_ cap = [400000( _L_ + 1)] [2] _,_ _D_ mac = _L_ + 1 + _Cδ/_ 4 _,_ _K_ var = 3 [8] [(] _[C][∗]_ [+ 1)(2] _[C]_ [6][ 1000][6][ +] _[ D]_ [mac][)] _[.]_ [(G.tailconstants)]


At a macro start _B_, put _B_ _[′]_ = _B_ + _ℓ_ ( _B_ ), _k_ = _⌈B/_ 1000 _⌉_, _k_ _[′]_ = _⌈B_ _[′]_ _/_ 1000 _⌉_, and



_hB_ =



_B_ _[′]_



_i_ = _B_ +1



( _Ei −_ 1) _,_ _q_ ( _B_ ) = _k_ _[′]_ + _hB._



For every _B_ _≥_ _B_ cap, _q_ ( _B_ ) _≤_ _B/_ 2, and therefore 3 _[q]_ [(] _[B]_ [)] _β_ _[B]_ _≤_ 1. Here is a direct bound with no hidden
dependence on the splice. Write _a_ = _L_ + 1. For _B_ _≥_ 2, _ℓ_ ( _B_ ) _≤_ _a_ log( _B_ + 2). The inequality log _x ≤_ 4 _x_ [1] _[/]_ [4] for
_x_ _≥_ 1 shows _ℓ_ ( _B_ ) _≤_ 5 _aB_ [1] _[/]_ [4] _≤_ _B_ at the stated threshold. For the corresponding indices, _i_ + 2 _≤_ 2( _B_ + 2).
Since log 2 _>_ 1 _/_ 2, one obtains


_hB_ _≤_ 4000 _a_ log [2] ( _B_ + 2) _,_ _q_ ( _B_ ) _≤_ _B/_ 1000 + 4002 _a_ log [2] ( _B_ + 2) _._



_√_

Also log [2] ( _B_ + 2) _≤_ 16



_B_ + 2 _≤_ 24



_B_ . Using _B_ _≥_ 400000 _a_, the last bound is at most


- 1 
[96048] _B_ = [96448] _[< B/]_ [2] _[.]_
1000 [+] 400000 400000 _[B]_



_√_



_B_ . Using



_√_




_B_ = [96448]




_[< B/]_ [2] _[.]_
400000 _[B]_



The logarithmic inequalities follow from the exponential series and log 2 = �12 _[x][−]_ [1] _[ dx >]_ [ 1] _[/]_ [2;] [no] [numerical] [fit]

is used.


18


The macro failure estimate (S.macrodeficit) satisfies the explicit bound


_D_ mac
1 _−_ _pB_ _≤_
( _B_ + 2) [9] _[.]_


Indeed _ℓ_ ( _B_ ) _≤_ ( _L_ + 1)( _B_ + 2), and _e_ _[−][c][δ/]_ [4] _[ℓ]_ [(] _[B]_ [)] _≤_ ( _B_ + 2) _[−][c][δ/]_ [4] _[L]_ _≤_ ( _B_ + 2) _[−]_ [10] . Both marker errors are at most
_C_ 6(1000 _/B_ ) [6] . Pair (T.stopped) at _k_ _[′]_ _, k, q_ ( _B_ ) with (G.hybridcapacity); all these are positive marker levels
once _B_ _≥_ _B_ cap. The marked increments satisfy



_|Z_ [hyb]



_t,j_ [hyb] +1 [(] _[M]_ [)] _[ −]_ _[Z]_ _t,j_ [hyb]



_t,j_ [hyb][(] _[M]_ [)] _[| ≤]_ _[K]_ [var] _[P][t][B]_ _j_ _[−]_ [4]



_j_ _[.]_ (G.increment)



This uses ( _B_ + 1) [2] _≤_ 4 _B_ [2], the boundary bound, and the two distinct mixing costs. The current marker in
_Zt,j_ [hyb] is always _ρ⌈Bj_ _/_ 1000 _⌉_ .


The visited _Bj_ ’s are increasing integers. For _B_ 0 _≥_ 2,




- _∞_


_B_ 0 _−_ 1



1
_x_ _[−]_ [4] _dx_ = 3( _B_ 0 _−_ 1) [3] _[≤]_ [3] _[B]_ 0 _[−]_ [3] _[.]_






_n≥B_ 0



_n_ _[−]_ [4] _≤_



Consequently the total continuation error bound, including its first macro, is at most 3 _K_ var _PtB_ 0 _[−]_ [3][.] [The bound]

is uniform in the splice.


**The** **graft** **theorem** **and** **the** **fixed-root** **quantifiers**


**Theorem** **4.2** **(finite** **graft).** At all sufficiently late splices _t_, the construction above is physically realized
and, for every _j_ _≥_ 0 and every positive odd root _M_ _≥_ 16 _[b]_ [0],



_|Z_ [hyb]



_t_ [tr] [+ 3] _[K]_ [var] _[P][t][B]_ 0 _[−]_ [3]



0 _−→_ 0 _._ (G.graft)



_t,j_ [hyb][(] _[M]_ [)] _[ −]_ _[Z][t]_ [(] _[M]_ [)] _[| ≤]_ [∆] _[t][,]_ ∆ _t_ = _Dt_ [tr]



Each hybrid marked sequence has a nonnegative limit, with the same bound. If the fixed pool satisfies
(G.marks), then for every _η_ _>_ 0 there is one finite common splice _t ≥_ _N_ such that






_M_ _∈R_



_Z_ [hyb]



_t,j_ [(] _[M]_ [)]



_≥_ _W_ _−_ _η_ ( _j_ _≥_ 0) _._ (G.pool)
_M_



The same holds for its limit. Neither the root pool nor _W_ depends on _η_, the stage or any subsequent counting
cutoff.


_Proof._ Choose _t_ beyond the offset threshold, with _E_ _≥_ 256 and _B_ 0 _≥_ _B_ cap. The realization argument validates

the finite transition comparison and every continuation comparison. Sum (G.increment) and (G.transitiondebit)
to obtain (G.graft). Absolute summability gives the limit and preserves nonnegativity.


The transition error bound has already been shown to tend to zero. For the other term, (G.prefix) and
_B_ 0 _≥_ _[√]_ _bt/_ 16 imply



0 _[−]_ [3] _≤_ 4096 _C_ in _b_ _[−]_ 0 [3] _[/]_ [2]



_PtB_ 0 _[−]_ [3]




_[−]_ 0 [3] _[/]_ [2] ( _t_ + 1) [3] ( _g/γ_ [3] _[/]_ [2] ) _[t]_ _−→_ 0 _,_



because



16263
_γ_ [3] _−_ _g_ [2] =
8000000 _[>]_ [ 0] _[.]_



All thresholds and constants are independent of the root and of the chosen later splice; they are effective from
the displayed rules and the effective stopped-law constants.


Finally fix the pool and let _S_ = [�] _M_ _∈R_ [1] _[/M]_ _[>]_ [ 0.] [Choose] [a] [single] _[t][ ≥]_ _[N]_ [with] [∆] _[t][S]_ _[< η]_ [.] [Use] _[Z][t]_ [(] _[M]_ [)] _[ ≥]_ _[z][M]_

and sum (G.graft) with the positive coefficients 1 _/M_ . This proves (G.pool) for the pooled marks. If _η_ _< W_,
at least one retained family is nonempty at every stage. The choice of _t_ is made before a physical cutoff is
introduced. 

19


**State** **supplied** **to** **the** **terminal** **construction**


For the convergence-to-one specialization, suppose the fixed pool is a convergent antichain satisfying
(W.antichain), with specified finite root-to-one paths. This includes (R.pool). For the fixed pool and
splice, let



_t_ =



_A_ [max] _t_ =







(2 _br_ + _mbr_ ) _,_ _Tt_ [max]



�(3 _br_ + _mbr_ ) _._


_r<t_



_r<t_



The fixed depths and valuation windows give these upper bounds on incoming valuation and ordinary step
count. In particular _ω_ pre _≥_ 2 _[−][A]_ _t_ [max] . Let _M−_ = min _R_, _M_ + = max _R_, and _TR_ = max _M_ _∈R τ_ 1( _M_ ), finite by

the specified paths. Immediate predecessors of one are a special case. For every retained source at a central
count _B_ = _Bj_,



( _µY_ _−_ _δ_ ) _B_ + log2( _M−_ _−_ _C∗_ ) _≤_ log2 _x ≤_ ( _µY_ + _δ_ ) _B_ + log2 _M_ + + _A_ [max] _t_



_t_ _,_



(G.terminalstate)
_t_ [max] + _TR._



_τ_ 1( _x_ ) _≤_ ( _µR_ + _δ_ ) _B_ + _Tt_ [max]



Indeed _x_ = ( _M_ _−_ _C_ total)2 _[Y]_ [app] _/ω_ pre; use 0 _≤_ _C_ total _≤_ _C∗_ _< M−_, the two slope bounds, and (G.totalcorridor).
The ordinary step count is the actual sum _A_ + _d_, and adding the root-to-one path gives the second line. These
inequalities are uniform over the whole fixed finite pool, even if some root families are empty.


The terminal construction will use these bounds to obtain sources in a common interval at every sufficiently
large scale. It must retain the same histories, weights and one fixed splice throughout.


**Connection** **to** **the** **terminal** **construction**


The seed used here is the fixed-depth family (G.fixedseed). The estimates above control the transition and
continuation errors uniformly in the root. Reference mixing and the persistent seed-mark premise (G.marks)
are the two remaining inputs to this construction; the later sections prove them with the choices needed here.
The next step is to place the resulting sources in short intervals at every sufficiently large scale.


**5.** **Terminal** **sources** **at** **every** **sufficiently** **large** **scale**


The preceding graft preserves a fixed pool’s marked mass while controlling the displacement and ordinary
step count of its histories. Here we place the outer sources in a short multiplicative interval at every large
scale, compress their terminal overshoot, and count each physical source once. This is the interface used by
all the later density bounds.


The shifted first-crossing barrier follows [3, §3]; terminal scale selection, even overshoot compression and the
reference fan follow [3, §5]. We prove the probability and integer-trajectory estimates needed here, including
the ordinary clock for the compressed sources.


**Graft** **and** **terminal** **parameter** **lookup**


The numerical construction below uses _θ_ = 1 _/_ 1000. The parameterized source theorem allows every fixed
0 _< θ_ _≤_ 1 _/_ 1000; the table records both choices.


Quantities Role and order of choice Definition



_R, W_ Fixed roots and persistent score,
chosen before the clock; counting
also uses nonrecurrence

_y⋆, TR_ Fixed target and finite maximum
root-to-target path length; _y⋆_ = 1
in the convergence construction

_θ, δ_ = _θ/_ 20 Terminal ratio and concentration
tolerance; positive and fixed before
the splice

_L, ℓ_ ( _B_ ) _, Ei_ Macro-block length
_ℓ_ ( _B_ ) = _⌈L_ log( _B_ + 2) _⌉_ and global
word precisions; _L_ depends on _δ_


20



(G.marks), (W.antichain)


(G.terminalstate),
(N.targetfamily)


(N.everyclock), (N.parammargin)


(S.schedule), (S.precision)


Quantities Role and order of choice Definition



_t, B_ 0 _, B_ Seed splice index, initial appended
block count, and current appended
block count

_µY, µR_ Mean binary displacement and
ordinary step cost per stopped
block

_µ_ - _Y,_ - _µR_ Rational centers for the inner
corridor; concentration is used at
tolerance _δ/_ 4

_b_ = _⌊θB⌋,_ _k_ = _⌈θB⌉_ Terminal size and reference level,
growing with the stage

_wb, lb, hb, eb, rb_ Crossing window, overshoot scale
and range of terminal shifts

_u, K_ = _eb_ Parent-dependent barrier shift and
retained overshoot cap

_IB, RX_ Common interval of counting
cutoffs and actual source-shell
radius



(G.transition), (G.terminalstate)


(S.means)


(S.centers), (S.innercorridor)


(N.stage), (N.everyclock)


(N.parameters)


(N.words), (N.stage)


(N.common), (N.everyclock)



Here _B_ counts stopped reference blocks; it is not the number of valuation letters. The seed sizes _bj_ and the
terminal size _b_ are distinct. After the clock and tolerance are fixed, the splice and its schedules stay fixed
while _B, b, k_ grow with the counting cutoff.


**A** **finite** **terminal** **family** **and** **its** **exact** **reference** **deficit**


Let _λ_ = log2 3 and _J_ ( _v_ ) = _⌈λv⌉_ for nonnegative integers _v_, with _J_ (0) = 0. For an integer _b ≥_ 200, put


_wb_ = _⌊_ 3 _b/_ 5 _⌋,_ _lb_ = _b −_ _wb,_ _hb_ = _b_ + _wb,_ _eb_ = _⌊b/_ 100 _⌋,_ _rb_ = 2 _wb −_ _J_ ( _wb_ ) _−_ 2 _eb._ (N.parameters)


The integer _rb_ is nonnegative. More precisely,


229

_[≤]_ [3] _eb_ _≥_ _b/_ 200 _._ (N.radius)
1000 _[b][ −]_ [2] _[ ≤]_ _[r][b]_ 5 [(2] _[ −]_ _[λ]_ [)] _[b,]_


Indeed _λ <_ 317 _/_ 200, as 3 [200] _<_ 2 [317] . Using _wb_ _≥_ 3 _b/_ 5 _−_ 1, _J_ ( _wb_ ) _≤_ _λwb_ + 1, and _eb_ _≤_ _b/_ 100 gives the lower
bound with additive loss less than two. The upper bound follows from _J_ ( _wb_ ) _≥_ _λwb_ and _eb_ _≥_ 0. The last
floor inequality holds for every _b ≥_ 200.


For an integer 0 _≤_ _u ≤_ 2 _rb_, define the nondecreasing integer barrier


_Hb,u_ ( _s_ ) = 2 _b_ + _J_ (( _s −_ _b_ )+) _−_ _J_ (( _b −_ _s_ )+) + _u −_ _rb._ (N.barrier)


For an inverse word _v_ = ( _k_ 1 _, . . ., kd_ ), write _As_ = [�] _i≤s_ _[k][i]_ [.] [For] [an] [integer] [cap] _[K]_ _[≥]_ [0,] [let] _[V]_ [(] _[b, u, K]_ [)] [consist] [of]

words satisfying


_lb_ _< d ≤_ _hb,_ _As_ _< Hb,u_ ( _s_ ) ( _lb_ _≤_ _s < d_ ) _,_ 0 _≤_ _Ad −_ _Hb,u_ ( _d_ ) _≤_ _K._ (N.words)


The miss at _lb_ is required; the first crossing is the first one after that depth, not necessarily the first one
from depth zero. This family is finite, since depth and total valuation are bounded, and prefix-free: a
proper extension of a selected word already has its eligible crossing. Its unnormalized reference mass is
_p_ ( _b, u, K_ ) = [�] _v∈V_ ( _b,u,K_ ) [2] _[−][A][d]_ [.]


**Lemma** **5.1** **(two** **endpoint** **tails** **and** **overshoot).** Uniformly over the indicated integers _b, u, K_,


1 _−_ _p_ ( _b, u, K_ ) _≤_ 2 _e_ _[−][b/]_ [64000] + 2 _[−]_ [(] _[K]_ [+1)] _._ (N.deficit)


21


_Proof._ In the geometric reference law, put _Ss_ = _As −_ 2 _s_ . The exact endpoint identities are


_Hb,u_ ( _lb_ ) _−_ 2 _lb_ = 2 _eb_ + _u,_ _Hb,u_ ( _hb_ ) _−_ 2 _hb_ = _u −_ 2 _rb −_ 2 _eb._ (N.endpoints)


If the lower-endpoint miss or subsequent crossing by _hb_ fails, then


_Slb_ _≥_ 2 _eb_ or _Shb_ _< −_ 2 _eb._


For the second implication, a miss at _lb_ with no eligible hit leaves _Ahb_ _<_ _Hb,u_ ( _hb_ ) _≤_ 2 _hb −_ 2 _eb_ . This is an
event on the incoming state and its reference continuation.


The exact waiting-time correspondence used in (S.binomial) gives


Pr( _Slb_ _≥_ 2 _eb_ ) = Pr _{_ Bin(2 _lb_ + 2 _eb −_ 1 _,_ 1 _/_ 2) _≤_ _lb −_ 1 _},_ (N.coin)

Pr( _Shb_ _< −_ 2 _eb_ ) = Pr _{_ Bin(2 _hb −_ 2 _eb −_ 1 _,_ 1 _/_ 2) _≥_ _hb}._


The respective distances from the binomial means are both _eb_ + 1 _/_ 2. Both numbers of trials are positive, and
at most 16 _b/_ 5: for the first, 2 _lb_ + 2 _eb −_ 1 _≤_ (41 _/_ 50) _b_ + 1 _≤_ _b_ ; for the second use _hb_ _≤_ 8 _b/_ 5. The fair-coin
Chernoff bound proved in the stopping section and _eb_ _≥_ _b/_ 200 therefore bound each probability by



exp





_−_ [2(] _[e][b]_ [ + 1] _[/]_ [2)][2]

16 _b/_ 5




_≤_ _e_ _[−][b/]_ [64000] _._



For an eligible first-hit prefix ending at depth _d −_ 1, let _a_ = _Hb,u_ ( _d_ ) _−_ _Ad−_ 1. The preceding miss and
monotonicity of the barrier imply _a ≥_ 1. Conditional on the next valuation being at least _a_, the probability
that it exceeds _a_ + _K_ is exactly 2 _[−]_ [(] _[K]_ [+1)] . Sum over disjoint first-hit events. The overshoot failure has mass
2 _[−]_ [(] _[K]_ [+1)] times the uncapped crossing mass, hence at most 2 _[−]_ [(] _[K]_ [+1)] . This proves (N.deficit). 

**Physical** **realization,** **compression,** **and** **a** **sharp** **shell**


For a terminal parent _y_ _≥_ 16 _[b]_, every residue-compatible word in _V_ ( _b, u, K_ ) is physically realized. In fact
(S.offset) gives


0 _≤_ _Cv_ _≤_ (3 _/_ 2) _[d]_ _−_ 1 _<_ 2 _[b]_ _,_ _Cv/y_ _< ηb_ := 8 _[−][b]_ _._ (N.offset)


Here _d_ _≤_ 8 _b/_ 5 and (3 _/_ 2) [8] _<_ 2 [5] . Compatibility gives integrality of every prefix by (T.injection); the strict
offset margin gives positivity, oddness and the exact valuations by (W.inverse). This applies to all caps, not
only to the compressed family. If the parent is a multiple of three, no nonempty inverse word is compatible;
its positive-level marker is also zero.


The terminal _overshoot_ is the excess of the total valuation over its crossing barrier. The next lemma reduces
an arbitrary retained overshoot to zero or one by removing an even number from the last valuation. The
resulting source relation leads to an affine family, called the _fan_ .


For _j_ _≥_ 0 put




_[−]_ [1]
_Fj_ ( _x_ ) = 4 _[j]_ _x_ + [4] _[j]_ _,_ _Hk_ ( _x_ ) =

3






_j≥_ 0



4 _[−][j]_ _ρk_ ( _Fj_ ( _x_ )) _._ (N.fan)



The second series is convergent, since _ρk_ is a bounded function on a finite residue group. All its arguments
are reduced modulo 3 _[k]_ . Thus _Hk_ ( _x_ ) combines all the reference factors in the fan, with their relative weights.
Keeping the index of a fan member will preserve the identity of the original history during compression.


**Lemma** **5.2** **(even** **overshoot** **compression).** A physical word with overshoot _O_ _≤_ _K_ has a unique image
consisting of a word with overshoot at most one and the integer _j_ = _⌊O/_ 2 _⌋_ . Its parent, earlier inverse
endpoints, shift and depth are unchanged. If _x_ and _v_ are the reduced source and complete physical weight,
the original source and weight are


_x_ old = _Fj_ ( _x_ ) _,_ _v_ old = 4 _[−][j]_ _v._ (N.compress)


22


_Proof._ Subtract 2 _j_ from the last valuation. If the preceding total is _Ad−_ 1, the old last valuation is _Hb,u_ ( _d_ ) _−_

_Ad−_ 1 + _O_, whose first term is at least one. The new valuation is positive and its overshoot is zero or one.
Earlier misses and the first-crossing depth are unchanged. Removing an even number preserves last-step
admissibility modulo three. The reduced word has the same offset bound (N.offset), so every inverse endpoint
remains positive and odd.


At the common penultimate endpoint, the identity 3 _Fj_ ( _x_ ) + 1 = 4 _[j]_ (3 _x_ + 1) gives the source formula. The
total valuation has fallen by 2 _j_, giving the weight formula. Raising that last valuation by 2 _j_ recovers the
original word. Thus the map is injective while the fan index is retained. 

Define


4 _[b]_ _y_ 16
_gb_ = 2(1 _−_ _ηb_ ) _,_ _Lb_ ( _y_ ) = 4 2 _[r][b]_ 3 _[b]_ _[,]_ _L_ _[♯]_ _b_ [(] _[y]_ [) =] _[ g][b][L][b]_ [(] _[y]_ [)] _[,]_ _Rb_ = 1 _−_ _ηb_ _._ (N.scales)


**Lemma** **5.3** **(source** **bounds** **after** **compression).** Every compatible terminal source with overshoot at
most one satisfies


8
2 _[u]_ _L_ _[♯]_ _b_ [(] _[y]_ [)] _[ ≤]_ _[x][ ≤]_ 2 _[u]_ _L_ _[♯]_ _b_ [(] _[y]_ [)] _[.]_ (N.shell)
1 _−_ _ηb_


_Proof._ For _d_ = _b_ + _v_, the rounding error _J_ ( _v_ ) _−_ _λv_ belongs to [0 _,_ 1); for _d_ = _b −_ _v_, its negative belongs to
( _−_ 1 _,_ 0]. Consequently, with overshoot at most one,


12 [(4] _[/]_ [3)] _[b]_ [2] _[u][−][r][b]_ _[≤]_ [2] _[A][d]_ [3] _[−][d]_ _[≤]_ [4(4] _[/]_ [3)] _[b]_ [2] _[u][−][r][b]_ _[.]_


Use _x_ = ( _y −_ _Cv_ )2 _[A][d]_ 3 _[−][d]_, (N.offset), and the definition of _L_ _[♯]_ _b_ [.] [□]



For every _L_ _[♯]_




_[♯]_ _b_ [(] _[y]_ [),] [choose] [the] [least] [integer] _[u]_ [ =] _[ u]_ [(] _[y, X]_ [)] [with] [2] _[u][L][♯]_ _b_




_[♯]_ _b_ [(] _[y]_ [)] _[ < X]_ _[≤]_ [2][2] _[r][b]_ _[L][♯]_ _b_



_b_ [(] _[y]_ [)] _[ ≥]_ _[X]_ [.] [Then]



1 _≤_ _u ≤_ 2 _rb,_ _X_ _≤_ 2 _[u]_ _L_ _[♯]_ _b_ [(] _[y]_ [)] _[ <]_ [ 2] _[X,]_ _X_ _≤_ _x < RbX._ (N.selector)



The strict lower endpoint explains why the chosen shift is at least one; the reference estimates also include
the unused boundary shift zero. The ratio _Rb_ tends to 16. The offset estimate (N.offset) gives the stated
finite-radius correction.


**One** **common** **interval** **for** **the** **fixed** **pool**


Assume (T.mix) with _ϵk_ _≤_ _C_ 6 _/k_ [6], and the admissible pool and persistent marks (G.marks), with the convergent
antichain specified at (G.terminalstate). Fix a sufficiently late graft as in (G.graft). Its current appended
counts are _B_ = _Bj_, with _Bj_ +1 = _Bj_ + _ℓ_ ( _Bj_ ). Write


_b_ = _⌊B/_ 1000 _⌋,_ _k_ = _⌈B/_ 1000 _⌉,_ _K_ = _eb,_ _δ_ = 1 _/_ 20000 _._ (N.stage)


From (G.terminalstate), there are fixed constants _c−, c_ + _, cτ_, uniform over the whole finite pool, such that
every current endpoint _y_ satisfies


( _µY_ _−_ _δ_ ) _B_ + _c−_ _≤_ log2 _y_ _≤_ ( _µY_ + _δ_ ) _B_ + _c_ + _,_ _τ_ 1( _y_ ) _≤_ ( _µR_ + _δ_ ) _B_ + _cτ_ _._ (N.central)


These constants include the chosen finite seed/graft and the root-to-one paths. They do not depend on the
terminal cutoff or later stage. Since _µY_ _≥_ 3, all these endpoints satisfy _y_ _≥_ 16 _[b]_ eventually. We always work
beyond that threshold and _b ≥_ 200.


Put

_a_ ( _B_ ) = log2 _gb_ + (2 _−_ _λ_ ) _b −_ _rb −_ 2 _,_

_A_ ( _B_ ) = ( _µY_ + _δ_ ) _B_ + _c_ + + _a_ ( _B_ ) _,_ _D_ ( _B_ ) = ( _µY −δ_ ) _B_ + _c−_ + _a_ ( _B_ )+2 _rb,_ _IB_ = (2 _[A]_ [(] _[B]_ [)] _,_ 2 _[D]_ [(] _[B]_ [)] ] _._ (N.common)



Every _X_ _∈_ _IB_ is in the selector interval for every retained endpoint: its lower endpoint dominates all _L_ _[♯]_ _b_ [(] _[y]_ [),]

and its upper endpoint is below all 2 [2] _[r][b]_ _L_ _[♯]_ _b_ [(] _[y]_ [).] [The] [interval] [(N.common)] [uses] [the] [fixed] [deterministic] [bounds]

for the whole pool.


23


**Lemma** **5.4** **(coverage** **of** **a** **half-line).** At all sufficiently late central stages _IB_ is nonempty, consecutive
intervals overlap, and their union contains every sufficiently large real number. A stage chosen for _X_ _→∞_
necessarily has _B_ _→∞_ .


_Proof._ From (N.radius) and _b ≥_ _B/_ 1000 _−_ 1,


179
_D_ ( _B_ ) _−_ _A_ ( _B_ ) = 2 _rb −_ 2 _δB_ + _c−_ _−_ _c_ + _≥_ (N.room)
500000 _[B][ −]_ _[C]_


for a fixed _C_ . To check consecutive overlap, use the deterministic endpoints themselves. If _b_ _[′]_ _≥_ _b_, the floor and
ceiling formulas give _wb′ −wb_ _≤_ (3 _/_ 5)( _b_ _[′]_ _−b_ )+1, _eb′ −eb_ _≤_ ( _b_ _[′]_ _−b_ ) _/_ 100+1, and _J_ ( _wb′_ ) _−J_ ( _wb_ ) _≤_ _λ_ ( _wb′ −wb_ )+1.
Thus _|rb′ −rb| ≤_ 3( _b_ _[′]_ _−b_ )+7. Also _|_ log2 _gb′ −_ log2 _gb| ≤_ 1. With _B_ _[′]_ = _B_ + _ℓ_ ( _B_ ), we have _b_ _[′]_ _−b ≤_ _ℓ_ ( _B_ ) _/_ 1000+1,
so both _|A_ ( _B_ _[′]_ ) _−_ _A_ ( _B_ ) _|_ and _|D_ ( _B_ _[′]_ ) _−_ _D_ ( _B_ ) _|_ are _O_ (log( _B_ + 2)). All constants here were fixed with the graft.
This logarithmic change is smaller than the positive linear width in (N.room), proving both inequalities needed
for consecutive intersection.


Finally (N.radius) gives _a_ ( _B_ ) _≥_ log2 _gb_ +(2 _/_ 5)(2 _−_ _λ_ ) _b_ _−_ 2, which tends to infinity. Both interval ends therefore
tend to infinity. Their consecutive intersections make the tail union an interval unbounded above, hence it
contains a half-line. Any fixed finite collection of the _IB_ ’s is bounded. Thus selecting an interval containing
an increasingly large _X_ forces its stage to increase. 

**Controlling** **the** **parent-dependent** **terminal** **choice**


For each _X_ _∈_ _IB_, append _V_ ( _b, u_ ( _y, X_ ) _, K_ ) to each current endpoint _y_, retaining the complete history. Let
_ZB,X_ [ter] [(] _[M]_ [)] [be] [its] [physical] [mass] [at] [root] _[M]_ [,] [marked] [by] _[ρ][k]_ [at] [the] [original,] [uncompressed] [outer] [source.] [Write]

_ZB_ [hyb][(] _[M]_ [)] [for] [the] [current] [graft] [mark.]


The terminal family depends on _y_, so a single common-family transfer cannot be applied to all parents at
once. Partition them by their selected integer shift. There are at most 2 _rb_ + 1 _≤_ 2 _b_ + 1 _≤_ _B_ groups at the
stages under consideration. Each restricted histogram inherits (G.hybridcapacity) without renormalization.


Use the ambient level _q_ = _hb_ + _k_, child marker _k_, and old marker _k_ in (T.stopped). At _B_ _≥_ 200000,


_q_ _≤_ [13] 5 _[b]_ [ + 1] _[ ≤]_ 500013 _[B]_ [ + 1] _[ ≤]_ _[B/]_ [2] _[,]_ 3 _[q]_ _β_ _[B]_ _≤_ 1 _._


The all-level graft capacity is therefore applicable, and every compatible terminal branch is physical by
(N.offset). Sum the comparisons only after restricting to the actual shift groups. It follows that




_−→_ 0 _._




         - 2 _C_ 6

[2]

3 _[P][t]_ [(] _[B]_ [ + 1)][2][(] _[C][∗]_ [+ 1)(2] _[r][b]_ [ + 1)] _k_ [6] [+ 2] _[e][−][b/]_ [64000][ + 2] _[−]_ [(] _[e][b]_ [+1)]



_B_ [hyb][(] _[M]_ [)] _[| ≤]_ _[d][B]_ [:=] [2]



sup
_X∈IB_



_|Z_ [ter]



_B,X_ [ter] [(] _[M]_ [)] _[ −]_ _[Z]_ _B_ [hyb]



(N.payment)


Here _Pt, C∗_ are the fixed graft constants. The limit is uniform in _M_ and _X_ : _k_ _≥_ _B/_ 1000, _b_ _≥_ _B/_ 2000
eventually, and the right side is _O_ ( _PtB_ _[−]_ [3] ) plus polynomial factors times decaying exponentials. Both marker
substitutions, the selected-family deficit, the shift count, and the level boundary are included in this bound.


**Aggregate** **source** **weights** **and** **the** **terminal** **fan**


Replace each terminal family by its physically realized family with overshoot at most one, retaining the same
central histories, parent-dependent shift, and fixed stage. Count each complete reduced history just once,
not once for each original that compresses to it. For a reduced history _z_ from root _M_, denote its weight and
source by _v_ ( _z_ ) and _xz_ .


At a fixed root _M_ in the convergent antichain, a source determines its complete forward orbit and cannot
visit _M_ twice. Reversing its uniquely determined word recovers the seed cuts, the fixed transition stops, and
the prescribed subsequent stopped-block and macro cuts. The current parent is then determined, its shift is
the selector _u_ ( _y, X_ ), and the terminal word is fixed. Thus a source supports at most one complete reduced
history at this stage.


The affine identity gives _xzv_ ( _z_ ) _≤_ _M_ . The pool satisfies (W.antichain), so (W.poolcharge) applies after
identifying reduced histories. After division by the root and grouping by actual source, this gives


24


_z_ : _xz_ = _x_



1

_M_



_v_ ( _z_ ) _≤_ [1] (N.charge)

_x_ _[.]_



_ax_ :=






_M_ _∈R_



By (N.compress), originals inject into pairs ( _z, j_ ). First sum only this finite image, then enlarge to all reduced
histories and all _j_ _≥_ 0, using nonnegativity. The normalized original terminal mark satisfies



_axHk_ ( _x_ ) _._ (N.fancharge)



_Z_ [ter]



_B,X_ [(] _[M]_ [)]



_AB,X_ :=






_M_ _∈R_



_≤_
_M_






_x_



The fan index is summed only in the marked inequality. The reduced source weights in (N.charge) count each
history once at the single selected stage.


**Fine** **precision** **and** **the** **reduced-source** **clock**


For any current endpoint _y_, the lower end of the common interval gives




_[♯]_ _b_ [(] _[y]_ [)] _[ ≥]_ _[g][b]_ [16] _[b]_

_[b]_



_X_ _> L_ _[♯]_



4 3 _[b]_ _[,]_



because _rb_ _≤_ 2 _b_ . Since _k_ _≤_ _b_ + 1,



3 _[k]_



(9 _/_ 16) _[b]_ _−→_ 0 _._ (N.precision)



3

_X_ _[≤]_ [12] _gb_



_gb_



This includes the genuine ceiling case _k_ = _b_ + 1. The limit is uniform over all cutoffs in the common interval.
Also _k_ _→∞_ with the selected stage.


For every terminal word of cap _K_ = _eb_, monotonicity of _J_, _u −_ _rb_ _≤_ _rb_, and the exact radius identity imply


_Ad_ _≤_ 2 _b_ + _J_ ( _wb_ ) + _rb_ + _eb_ = 2 _b_ + 2 _wb −_ _eb,_ _Ad_ + _d ≤_ 3 _b_ + 3 _wb −_ _eb_ _≤_ [24]

5 _[b.]_


The family with overshoot at most one has the same last bound, since _eb_ _≥_ 2. Thus the looser retained
coefficient 481 _/_ 100 also bounds its terminal step count.


The reduced source itself is eventually at least its current parent: from (N.shell), _u ≥_ 0, and (N.radius),



log2



_x_ [2]
_y_ _[≥]_ [log][2] _[ g][b]_ [ + (2] _[ −]_ _[λ]_ [)] _[b][ −]_ _[r][b][ −]_ [2] _[ ≥]_ [log][2] _[ g][b]_ [ +] 5 [(2] _[ −]_ _[λ]_ [)] _[b][ −]_ [2] _[ >]_ [ 0] _[.]_



Combining this size bound with (N.central) gives, uniformly over reduced sources and cutoffs,



lim sup _[τ]_ [1][(] _[x]_ [)]




[1][(] _[x]_ [)]

log _x_ _[≤]_ _[µ][R]_ [ +] (log 2)( _[ δ]_ [ + 481] _µY_ _[/]_ _−_ [100000] _δ_ )



_._ (N.clock)
(log 2)( _µY_ _−_ _δ_ )



Here the limit runs through the central stages, and fixed prefix/root step counts are already included in _cτ_ .
The denominator is a lower bound on the logarithm of the reduced source, not that of its larger original.


By (S.means), the right side is decreasing in _µY_ _≥_ 3. At three it is



9 _[δ]_ [ + 481] _[/]_ [100000]
(3 _−_ _δ_ ) log(4 _/_ 3) [+] (3 _−_ _δ_ ) log 2




[1747479290400] [10431] (N.clockmargin)

167532267749 _[<]_ 1000 _[.]_




[ + 481] _[/]_ [100000]

_<_ [1747479290400]
(3 _−_ _δ_ ) log 2 167532267749



For a short exact verification, the positive atanh series log((1 + _z_ ) _/_ (1 _−_ _z_ )) = 2 [�] _j≥_ 0 _[z]_ [2] _[j]_ [+1] _[/]_ [(2] _[j]_ [ + 1)] [gives]

log(4 _/_ 3) _>_ 2(1 _/_ 7 + 1 _/_ (3 _·_ 7 [3] ) + 1 _/_ (5 _·_ 7 [5] )) and log 2 _>_ 2(1 _/_ 3 + 1 _/_ (3 _·_ 3 [3] ) + 1 _/_ (5 _·_ 3 [5] )) _>_ 693 _/_ 1000. Substituting
these lower bounds gives the displayed rational upper bound; the final cross-multiplied gap is


10431 _·_ 167532267749 _−_ 1000 _·_ 1747479290400 = 49794489819 _>_ 0 _._


The series follows by integrating the geometric series on [0 _, z_ ]. Because (N.clock) is uniform, increasing the
stage threshold for each fixed finite extension ensures that every later reduced source satisfies the literal
ordinary step bound _τ_ 1( _x_ ) _≤_ (10431 _/_ 1000) log _x_ .


25


**The** **all-scale** **physical** **source-family** **theorem**


**Theorem** **5.5.** Suppose the mixing and finite-pool premises of (G.marks) hold with certified score _W_ _>_ 0,
and the pool is a convergent antichain as specified at (G.terminalstate). For every _ε_ _>_ 0 and every fixed
Λ _>_ 16, one can choose one finite common graft and a threshold _X_ 0 such that, for every real _X_ _≥_ _X_ 0, there

are a finite set of odd sources _SX_, nonnegative weights _ax_, a level _k_ ( _X_ ), and a normalized original terminal
mark _AX_ satisfying


_SX_ _⊆_ [ _X,_ Λ _X_ ) _∩{x_ : _τ_ 1( _x_ ) _≤_ (10431 _/_ 1000) log _x},_ _ax_ _≤_ 1 _/x,_



_W_ _−_ _ε ≤_ _AX_ _≤_






_x∈SX_



_axHk_ ( _X_ )( _x_ ) _,_



(N.sourcefamily)



_k_ ( _X_ ) _−→∞,_ 3 _[k]_ [(] _[X]_ [)] _/X_ _−→_ 0 _._


The fixed pool and _W_ do not depend on _ε,_ Λ _, X_ . The graft and its schedules are fixed before _X_ ; its selected
terminal stage and shift families may depend on _X_ .


_Proof._ Put _a_ = min _{ε/_ 2 _, W/_ 4 _} >_ 0. Use (G.pool) to fix one common graft with central normalized marks at

least _W −_ _a_ at every later stage. The reciprocal-root sum _S_ = [�] _M_ _∈R_ [1] _[/M]_ [is fixed and finite.] [By (N.payment),]

_SdB_ _< a_ eventually, so _AB,X_ _≥_ _W_ _−_ 2 _a ≥_ _W_ _−_ _ε_ uniformly on _IB_ . In particular positive original terminal
mass is retained.


Increase this fixed stage threshold until the common intervals cover their tail, _Rb_ _<_ Λ, and the reduced-source
clock holds. For every sufficiently large _X_, select one of these intervals containing it and take its whole pooled
reduced family. Apply (N.selector), (N.charge), and (N.fancharge). The stage must tend to infinity with _X_,
so (N.precision) gives both final limits. All limiting assertions are uniform over the cutoffs in each selected
interval. The graft is fixed at the chosen positive error tolerance. 

**Clocks** **arbitrarily** **close** **to** **the** **stopped-mean** **ratio**


Put _c_ 0 = 3 _/_ log(4 _/_ 3). The fixed numerical construction above has a parameterized version with the same
incoming pool and score.


**Theorem** **5.6** **(parameterized** **source** **families).** Under the mixing and persistent-pool hypotheses of
(G.marks), with the same convergent antichain, for every fixed _c > c_ 0, every _ε >_ 0, and every fixed Λ _>_ 16,

the conclusion of (N.sourcefamily) holds with _c_ log _x_ in place of (10431 _/_ 1000) log _x_ . More precisely, the same
fixed score _W_ and root pool admit sources satisfying


_SX_ _⊆_ [ _X, RX_ _X_ ) _∩{x_ : _τ_ 1( _x_ ) _≤_ _c_ log _x},_ 0 _≤_ _ax_ _≤_ 1 _/x,_



_W_ _−_ _ε ≤_ _AX_ _≤_






_x∈SX_



_axHk_ ( _X_ )( _x_ ) _,_



(N.everyclock)



_RX_ _<_ Λ _,_ _RX_ _−→_ 16 _,_ _k_ ( _X_ ) _−→∞,_ 3 _[k]_ [(] _[X]_ [)] _/X_ _−→_ 0 _._


One finite graft and its schedules are fixed before all sufficiently large real _X_ . They may depend on _c, ε,_ Λ;
the root pool and _W_ do not.


_Proof._ We check each estimate affected by the new parameter. Fix a rational 0 _< θ_ _≤_ 1 _/_ 1000, put _δ_ = _θ/_ 20,

choose rational centers (S.centers), and choose concentration constants _Cδ/_ 4 _, cδ/_ 4 at tolerance _δ/_ 4, with an
integer _L ≥_ 1 satisfying _cδ/_ 4 _L >_ 10. Use the decidable inner selectors (S.innercorridor) in the transition and
macroblocks. Retain the stopped law, _β_ = 1 _/_ 8, global precisions (S.precision), and seed families. Use the
same macro schedule with this _L, δ_, and replace every appended marker level by _⌈θB⌉_ . All these choices
precede the splice.

At a splice _t_, retain _E_ = _⌊_ _[√]_ _bt⌋_, _B_ 0 = _⌊E/_ 4 _⌋_, and _Q_ = 2 _bt_, and take _k_ 0 = _⌈θB_ 0 _⌉_ . The transition rejection
bound (G.transitionfailure) holds with the new concentration constants. Eventually




- _bt/_ 16 _≥_ 1 _,_ _B_ 0( _E −_ 1) + _k_ 0 _≤_ _Q._



_B_ 0 _≥_




- _bt/_ 16 _,_ _k_ 0 _≥_ _θ_



The unchanged incoming capacity is therefore available at _Q_ . The two substitutions and rejected mass in
(G.transitiondebit) give _Dt_ [tr] _[≤]_ _[C]_ [tr][(] _[θ]_ [)] _[P][t][b]_ _t_ _[−]_ [3] _→_ 0, using the same exponential-series bounds as before. The

offsets and slopes have not changed, so (G.offsetabsorption) still proves physical realization of every compatible
branch at a sufficiently late splice.


26


The new transition and macro corridors still sum to (G.totalcorridor). Since 2 _δ_ _<_ 1, the appended tag count
is at most ( _B_ + 1) [2], and the full capacity remains (G.hybridcapacity), including its incoming multiplier _Pt_ . At
a macro start put _B_ _[′]_ = _B_ + _ℓ_ ( _B_ ), _k_ = _⌈θB⌉_, _k_ _[′]_ = _⌈θB_ _[′]_ _⌉_, and _q_ ( _B_ ) = _k_ _[′]_ + _hB_ . The same depth bound gives



_q_ ( _B_ ) _≤_ _θB_ + 4002( _L_ + 1) log [2] ( _B_ + 2) _≤_ _B/_ 2




- _B_ _≥_ [400000( _L_ + 1)] [2][�] _._



Indeed _θ_ _≤_ 1 _/_ 1000, so the explicit boundary calculation following (G.tailconstants) applies. With

_K_ var( _θ_ ) = 3 [8] [(] _[C][∗]_ [+ 1)] �2 _C_ 6 _θ_ _[−]_ [6] + _L_ + 1 + _Cδ/_ 4� _,_


the increment is at most _K_ var( _θ_ ) _PtB_ _[−]_ [4] . Consequently the combined transition and continuation error is at
most



_t_ [tr] [+ 3] _[K]_ [var][(] _[θ]_ [)] _[P][t][B]_ 0 _[−]_ [3]



∆ _t_ ( _θ_ ) = _Dt_ [tr]



0 _−→_ 0 _._ (N.paramgraft)



The crucial incoming-factor estimate is unchanged:



0 _[−]_ [3] _≤_ 4096 _C_ in _b_ _[−]_ 0 [3] _[/]_ [2]



_PtB_ 0 _[−]_ [3]




_[−]_ 0 [3] _[/]_ [2] ( _t_ + 1) [3] ( _g/γ_ [3] _[/]_ [2] ) _[t]_ _−→_ 0 _,_ _γ_ [3] _−_ _g_ [2] = 16263 _/_ 8000000 _>_ 0 _._



Thus one sufficiently late common splice meets any prescribed positive pool tolerance. The constants may
grow as _θ_ _↓_ 0; only a fixed positive _θ_ is being used in this limit.


Now take _b_ = _⌊θB⌋_, _k_ = _⌈θB⌉_, and _K_ = _eb_ at the terminal stage. The state (G.terminalstate) holds with the
new _δ_ and fixed prefix constants. Since _µY_ _−_ _δ_ _>_ 4 _θ_, every central endpoint satisfies _y_ _≥_ 16 _[b]_ eventually. Use
the same terminal barriers, radii and common intervals (N.common). Their width is




- _B −_ _O_ (1) = [179] (N.paramroom)

500 _[θB][ −]_ _[O]_ [(1)] _[.]_



_D_ ( _B_ ) _−_ _A_ ( _B_ ) _≥_



�(458 _/_ 1000) _θ −_ 2 _δ_



Floors and ceilings now give _b_ _[′]_ _−_ _b_ _≤_ _θℓ_ ( _B_ ) + 1; the changes in both interval endpoints are still _Oθ_ (log _B_ ).
The positive linear width implies consecutive overlap, and both endpoints tend to infinity by the same bound
on _a_ ( _B_ ). These intervals therefore cover a half-line at this fixed _θ_ .


The selected-shift partition still has at most 2 _b_ + 1 _≤_ _B_ groups eventually. Since _k_ _≤_ _b_ + 1, its level is
_q_ = _hb_ + _k_ _≤_ (13 _/_ 5) _b_ + 1 _≤_ _B/_ 2 eventually. Formula (N.payment) therefore holds literally with the new
_b, k_ . Its right side is _Oθ_ ( _PtB_ _[−]_ [3] ) plus polynomial factors times exponentials decaying in _θB_ : use _k_ _≥_ _θB_ and
_b ≥_ _θB/_ 2 eventually. It tends to zero uniformly over the fixed pool and every cutoff in the selected interval.
This retains both marker costs and the cost of the parent-dependent choice.


Compression, its injection with a retained fan index, and (N.charge) are unchanged. The actual radius is still
16 _/_ (1 _−_ 8 _[−][b]_ ) _→_ 16. The ceiling bound _k_ _≤_ _b_ + 1 gives (N.precision), so 3 _[k]_ _/X_ _→_ 0 and _k_ _→∞_ . The reduced
source is still at least its parent eventually. Its terminal ordinary step cost is at most (481 _/_ 100) _b ≤_ (481 _/_ 100) _θB_,
hence uniformly



lim sup _[τ]_ [1][(] _[x]_ [)]




[1][(] _[x]_ [)] [:=] _[µ][R]_ [ +] _[ θ/]_ [20 + (481] _[/]_ [100)] _[θ]_

log _x_ _[≤]_ _[c][θ]_ (log 2)( _µY_ _−_ _θ/_ 20)



_._ (N.paramclock)
(log 2)( _µY_ _−_ _θ/_ 20)



Using (S.means) and _µY_ _≥_ 3 yields


0 _< cθ −_ _c_ 0 = _θ_ [(1 +] _[ c]_ [0][ log 2)] _[/]_ [20 + 481] _[/]_ [100] _<_ 3 _θ._ (N.parammargin)
(log 2)( _µY_ _−_ _θ/_ 20)


For the strict last bound, log(4 _/_ 3) _>_ 2 _/_ 7 _>_ 3 _/_ 11 implies _c_ 0 _<_ 11, and 2 _/_ 3 _<_ log 2 _<_ 7 _/_ 10. The numerator of
the last fraction is less than 1049 _/_ 200, whereas three times its denominator exceeds 6 _−_ 1 _/_ 10000 _>_ 1049 _/_ 200.
Choose the fixed rational _θ_ also to satisfy 3 _θ_ _< c −_ _c_ 0. Then _cθ_ _< c_, so one eventual threshold gives the literal
clock _c_ log _x_ for every later reduced source.


Finally choose one splice meeting the first half of the desired normalized mark tolerance, using (N.paramgraft),
and then a stage threshold meeting the terminal half by (N.payment). Enlarge the latter for the common
half-line, radius, size, and clock bounds. The proof of (N.sourcefamily) now gives (N.everyclock) for every real
cutoff beyond one threshold. The seed, persistent pool and score were fixed before _θ_, so none depends on _c_ . 

**Sources** **reaching** **a** **fixed** **target**


**Theorem** **5.7** **(fixed-target** **source** **families).** Let _y⋆_ _>_ 0 be a fixed integer. Suppose a nonempty finite
odd pool satisfies (G.marks) and (W.antichain), and each root has a specified finite ordinary path to _y⋆_ .


27


Retain the same mixing hypothesis as in (N.everyclock). For every fixed _c > c_ 0, every _ε >_ 0, and every Λ _>_ 16,
every conclusion of that theorem holds with _Gc_ ( _y⋆_ ) in place of _Gc_ :


_SX_ _⊆_ [ _X, RX_ _X_ ) _∩Gc_ ( _y⋆_ ) _,_ 0 _≤_ _ax_ _≤_ 1 _/x,_



_W_ _−_ _ε ≤_ _AX_ _≤_






_x∈SX_



_axHk_ ( _X_ )( _x_ ) _,_



(N.targetfamily)



_RX_ _→_ 16 _,_ _k_ ( _X_ ) _→∞,_ 3 _[k]_ [(] _[X]_ [)] _/X_ _→_ 0 _._


The pool, target and score precede _c_ ; the graft and cutoff may depend on _c, ε,_ Λ. No convergence of _y⋆_ is
assumed.


_Proof._ The seed realization, variation and graft proofs are uniform for all odd roots above 16 _[b]_ [0] . Let _TR_ now

be the maximum of the specified root-to-target path lengths. Concatenation gives _τy⋆_ ( _x_ ) _≤_ _A_ + _d_ + _TR_ for a
word of total valuation _A_ and length _d_ . Thus the second line of (G.terminalstate) and (N.central) holds with
_τy⋆_ and this finite additive constant; all source-size bounds are unchanged.


The terminal selector, shift partition and two marker error bounds depend on those size bounds and incoming
capacity. Their proofs are unchanged. Nonrecurrence gives a unique root visit and hence the same complete
valuation word and deterministic cuts. After the same compression identification, (W.poolcharge) supplies
(N.charge); the finite-image injection still supplies (N.fancharge).


The reduced source is at least its parent eventually, and its terminal ordinary cost is still bounded by
(481 _/_ 100) _θB_ . Consequently (N.paramclock) holds for _τy⋆_, with precisely the same _cθ_ . Choose 3 _θ_ _< c −_ _c_ 0 and

apply (N.parammargin). The finite target-path cost disappears in that ratio. All interval overlap, radius and
precision statements concern the same constructed sources, so the final assembly proves (N.targetfamily). 

**Why** **the** **present** **estimates** **stop** **short** **of** **the** **endpoint**


Every fixed _θ_ _>_ 0 gives _cθ_ _−_ _c_ 0 _>_ 0 in (N.parammargin). Taking _θ_ smaller controls this upper-bound gap
but does not remove it. Setting _θ_ = 0 would instead give _b_ = _k_ = 0, outside the terminal construction, and
_δ_ = 0, outside its positive-tolerance concentration estimates. It also removes the positive linear width in
(N.paramroom), the parameterized form of (N.room), which makes consecutive cutoff intervals overlap.


The graft constants contain _θ_ _[−]_ [6], and the limiting arguments fix _θ_ before the splice and cutoff. A shrinkingparameter construction would require additional uniform control of these errors, coverage and clock slack.
The common lower-density bound for _c_ _>_ _c_ 0 does not supply that control or pass automatically to _c_ = _c_ 0.
The nonquantitative diagonal consequence (D.vanishingclock) does give an unspecified vanishing clock loss; it
requires no uniform shrinking-parameter estimates.


**From** **source** **families** **to** **density**


The result above gives the precise interval coverage, aggregate source weights and ordinary clock needed for
counting. Its mixing and persistent-mark premises are inherited through (G.marks). We now establish those
premises, then return to this source family to derive the explicit density bound.


**6.** **Explicit** **reference** **mixing** **from** **primitive** **Fourier** **decay**


The construction compares reference densities at different ternary levels. We now bound the error in replacing
a finer distribution by the uniform lift of a coarser one. The explicit Fourier-decay theorem proved in Appendix
E supplies the input. The Fourier decomposition below gives a bound valid at every finer level; we then
optimize its auxiliary parameter. This error bound controls both the continuing seed construction and the
final conversion from marked mass to source weight.


**The** **primitive** **theorem** **and** **the** **quantitative** **target**


Use the reference law _µn_ of (T.law). For a function _p_ : _Gn_ _→_ C, set



_p_ ( _ξ_ ) = 

_x∈Gn_



_p_ ( _x_ ) _e_ [2] _[πiξx/]_ [3] _[n]_ _._



The Fourier transform is unnormalized. A frequency _ξ_ _∈_ _Gn_ is primitive when 3 ∤ _ξ_ . We first work with any
fixed real _C_ _≥_ 1 satisfying the following input:


28


_|µ_                 - _n_ ( _ξ_ ) _| ≤_ _Cn_ _[−]_ [6409] ( _n ≥_ 1 _,_ _ξ_ _∈_ _Gn,_ 3 ∤ _ξ_ ) _._ (M.primitive)


The canonical numerical choice of _C_ and the local theorem asserting this input are given in the final subsection.
The proofs up to that instantiation are uniform in every such _C_ .


Write _h_ = log 2, _γ_ = log(4 _/_ 3), _λ_ = log 3 _/_ log 2, and fix


_D_ = _C_ 20 [6409] _,_ _C_ 6 = 2 _D_ + 2 _,_ _m_ 0 = 2 [80] _,_ _A_ = 2314 _/_ 25 _._ (M.constants)


For real 80 _≤_ _v_ _≤_ 679 _/_ 5, put


_a_ ( _v_ ) = 6407 _−_ [1] 2 _[hv]_ [2] _[,]_ _qv_ = _hv,_


32
_Ev_ ( _x_ ) = 2 _Dx_ _[−][a]_ [(] _[v]_ [)] + [+ 2] _[x][−][q][v]_ [+ 2] _[x][−][q][v][−]_ [1] ( _x ≥_ _m_ 0) _._ (M.widthbound)
_qv_ [2] log _x_ _[x]_ [1] _[−][q][v]_


The target is, for every integer 1 _≤_ _m ≤_ _n_,



Osc( _m, n_ ) :=






_x∈Gn_



_|µn_ ( _x_ ) _−_ 3 _[m][−][n]_ _µm_ ( _x_ mod 3 _[m]_ ) _| ≤_ _ϵm,_ (M.target)



_ϵm_ =




min _{_ 2 _, C_ 6 _m_ _[−][A]_ _},_ _m < m_ 0 _,_
(M.envelope)
min _{_ 2 _, C_ 6 _m_ _[−][A]_ _,_ min80 _≤v≤_ 679 _/_ 5 _Ev_ ( _m_ ) _},_ _m ≥_ _m_ 0 _._



Uniform lifting divides each probability at level _m_ equally among its 3 _[n][−][m]_ refinements at level _n_ . Thus
Osc( _m, n_ ) is the sum of absolute differences from that lift. The _mixing_ _envelope_ _ϵm_ bounds this error for
every finer level at once.


All logarithms in this section are natural. The coefficient _C_ is fixed first. The width _v_ is fixed during each
proof, but every estimate has the same displayed cutoff throughout its compact range. Consequently one may
optimize _v_ at a fixed coarse level _m_ ; it never depends on a physical source or on a subsequent counting cutoff.


**A** **head** **selected** **by** **its** **first** **crossing**


Fix _n ≥_ _m_ 0, write _L_ = log _n_, and use independent valuations Pr( _Ki_ = _a_ ) = 2 _[−][a]_, _a ≥_ 1. Put _Si_ = [�] _j≤i_ _[K][j]_ [,]

_S_ 0 = 0. For a word _w_ = ( _k_ 1 _, . . ., kd_ ), define its dyadic offset and its integer cleared offset by



_d_



_i_ =1



3 _[i][−]_ [1] 2 _[S][d][−][S][i]_ _._ (M.offset)



_C_ ( _w_ ) =



_d_



_i_ =1



3 _[i][−]_ [1] 2 _[−][S][i]_ _,_ _B_ ( _w_ ) = 2 _[S][d]_ _C_ ( _w_ ) =



Here the _Si_ are the partial sums of that word. The empty offset is zero. For concatenated words _w, t_, direct
splitting gives


_C_ ( _wt_ ) = _C_ ( _w_ ) + 3 _[|][w][|]_ 2 _[−][S][|][w][|]_ _C_ ( _t_ ) _._ (M.split)


This is the inverse-prefix orientation of (T.law).


A word is _√v_ -typical at ambient length _n_ if every nonempty contiguous subword of length _r_ has valuation sum
within _v_ ( _rL_ + _L_ ) of 2 _r_ . Let _Fn,v_ be the failure of this condition for the full length- _n_ word. Set



_√_



_rL_ + _L_ ) of 2 _r_ . Let _Fn,v_ be the failure of this condition for the full length- _n_ word. Set



_Q_ = _λn −_ _v_ [2] _L._ (M.gatelevel)


For 0 _≤_ _k_ _< n_ and 0 _≤_ _l <_ 2 _n_, the ( _k, l_ ) head family consists of typical words of length _d_ = _k_ + 1, total _Sd_ = _l_,
with _Sk_ _≤_ _Q < Sk_ +1. Positivity of the valuations makes this crossing unique. The remaining tail keeps its
unrestricted law.


We record explicitly why these families cover every globally typical word and why their residue maps are

injective at the common cutoff.


29


**Lemma** **6.1** **(common** **scalar** **margins).** Throughout 80 _≤_ _v_ _≤_ 679 _/_ 5 and _n ≥_ _m_ 0, one has _L >_ 4 and


((3 _/_ 2) _v_ [2] + _v_ ) _L ≤_ (3 _/_ 200) _n,_ ((5 _/_ 2) _v_ [2] + _v_ ) _L ≤_ (3 _/_ 10) _n._ (M.logbudgets)


Also 1 _< λ <_ 8 _/_ 5, 693 _/_ 1000 _< h <_ 347 _/_ 500, and 2 _/_ 7 _< γ_ _<_ 1 _/_ 3.


_Proof._ The logarithmic bounds follow, for example, from the positive series



log [1 +] _[ t]_




  1 _−_ _t_ [= 2]



_j≥_ 0



_t_ [2] _[j]_ [+1]

(0 _< t <_ 1) _,_ (M.logseries)
2 _j_ + 1



obtained by integrating the geometric series. At _t_ = 1 _/_ 3, ten terms give a lower bound _H−_, and the omitted
tail is at most



2 3 _[−]_ [21]



21(1 _−_ 1 _/_ 9) _[.]_



Direct rational comparison gives


2 3 _[−]_ [21]
693 _/_ 1000 _< H−_ _< h < H_ + := _H−_ + _[<]_ [ 347] _[/]_ [500] _[.]_ (M.logbounds)

21(1 _−_ 1 _/_ 9) _[<]_ [ 693147181] _[/]_ [10][9]


At _t_ = 1 _/_ 7, the first term gives _γ_ _>_ 2 _/_ 7; the upper bound follows from log(1 + 1 _/_ 3) _<_ 1 _/_ 3. Finally 3 _>_ 2 and
3 [5] _<_ 2 [8] give the bounds on _λ_ .

For _x >_ 0, log _x ≤_ _[√]_ _x_ . Indeed, with _z_ = _[√]_ _x/_ 2, log _z_ _≤_ _z −_ 1 and log 2 _≤_ 1 imply this inequality. For _n ≥_ 2 [80],
therefore _L ≤_ _[√]_ _n_ and _[√]_ _n_ _≥_ 2 [40] . Both coefficients in (M.logbudgets) increase with _v_ . The exact comparisons


(3 _/_ 2)136 [2] + 136 _<_ (3 _/_ 200)2 [40] _,_ (5 _/_ 2)136 [2] + 136 _<_ (3 _/_ 10)2 [40]


prove the result. Also _L ≥_ 80 _h >_ 4. 

**Lemma** **6.2** **(head** **location).** Every globally typical word has a unique head in the families above. Every
nonempty head family satisfies


20 _k_ _≤_ 17 _n,_ _Q < l ≤_ _Q_ + 2 _vL <_ 2 _n._ (M.headlocation)


_Proof._ The second budget implies _v_ [2] _L ≤_ _n_, so _Q >_ 0. The inequality



_√_

_v_



_sL ≤_ _s/_ 10 + (5 _/_ 2) _v_ [2] _L_ (M.youngindex)



follows by completing a square. Applied with _s_ = _n_, typicality and (M.logbudgets) give _Sn_ _≥_ (8 _/_ 5) _n_ _>_ _Q_ .
Thus there is a unique first crossing at a depth _k_ + 1 _≤_ _n_, and its prefix is typical.


For a nonempty head, typicality of its prefix of length _k_ and _Sk_ _≤_ _Q_ give, when _k_ _>_ 0,


(19 _/_ 10) _k_ _≤_ _λn_ + ((3 _/_ 2) _v_ [2] + _v_ ) _L <_ (323 _/_ 200) _n._



Hence _√_ 20 _k_ _<_ 17 _n_ . The c _√_ ase _k_ = 0 also satisfies the asserted bound. The last valuation is at most
2 + _v_ ( _L_ + _L_ ) _≤_ 2 _vL_ : use _L ≤_ _L/_ 2, _L ≥_ 4, and _v_ _≥_ 17. Consequently _l ≤_ _Q_ + 2 _vL_ = _λn −_ _v_ ( _v −_ 2) _L <_ 2 _n_ .

This proves both coverage and the stated finite index ranges. 

**Lemma** **6.3** **(small** **cleared** **offset).** Every head satisfies


0 _< B_ ( _w_ ) _<_ 3 _[n]_ _._ (M.headsmall)



_L_ + _L_ ) _≤_ 2 _vL_ : use



_√_



_√_

_Proof._ Its prefix sums obey _Si_ _≥_ 2 _i −_ _v_ (


_B_ ( _w_ ) _≤_ 2 _[l][−]_ [2]


Completing a square once more gives



_iL_ + _L_ ). Therefore, writing _j_ = _i −_ 1,



_d−_ 1



_j_ =0



exp _{−γj_ + _hv_ (�( _j_ + 1) _L_ + _L_ ) _}._



_hv_




~~�~~ ( _j_ + 1) _L ≤_ (3 _γ/_ 4)( _j_ + 1) + _[h]_ [2] _[v]_ [2] _[L]_ _._

3 _γ_


30


The remaining geometric sum is at most (1 _−_ _e_ _[−][γ/]_ [4] ) _[−]_ [1] _<_ 16 _< e_ [16] . For the first inequality, _γ/_ 4 _>_ 1 _/_ 14 and
_e_ [1] _[/]_ [14] _≥_ 1 + 1 _/_ 14 _>_ 16 _/_ 15 suffice. With _l ≤_ _λn −_ _v_ [2] _L_ + 2 _vL_, it follows that


_B_ ( _w_ ) _<_ 3 _[n]_ exp _{Q∗_ ( _v_ ) _L_ + _K∗},_



_Q∗_ ( _v_ ) = _v_ [2]




_−h_ + _[h]_ [2]

3 _γ_




+ 3 _hv,_ _K∗_ = _−_ 2 _h_ + 3 _γ/_ 4 + 16 _._ (M.headmargin)



The bounds in (M.logbounds) give



_−h_ + _[h]_ [2]




[196637] [1041]

1500000 _[v]_ [2][ +] 500 _[v.]_




_[h]_ _Q∗_ ( _v_ ) _< −_ [196637]

3 _γ_ _[<][ −]_ 1500000 [196637] _[,]_ 1500000



The displayed quadratic is decreasing for _v_ _≥_ 80 and is less than _−_ 672 at 80. Also _K∗_ _<_ 17. Since _L >_ 4, the
exponent is negative. Positivity of every summand proves the lower bound. 

**Lemma** **6.4** **(head** **injection** **and** **its** **second** **moment).** At fixed _d, l_, the map from a head to _C_ ( _w_ ) mod 3 _[n]_

is injective. Let _pk,l_ be the nonnegative sub-probability mass function on _Gn_ obtained by mapping the ( _k, l_ )
head family with its original iid weights. Then






_y∈Gn_



_pk,l_ ( _y_ ) [2] _≤_ 2 _[−][l]_ _._ (M.headL2)



_Proof._ We first show that _B_ ( _w_ ), together with _d, l_, determines the word. For _d_ = 1, its only valuation is _l_ .



For _d ≥_ 2,



_B_ ( _w_ ) _−_ 3 _[d][−]_ [1] = 2 _[k][d]_ _B_ ( _k_ 1 _, . . ., kd−_ 1) _._



The shorter cleared offset is odd: its last summand is odd and every earlier summand is even. Thus _kd_ is
exactly the 2-adic valuation of the positive left side. Divide by 2 _[k][d]_, reduce the total from _l_ to _l −_ _kd_, and
induct.


Equality of the source residues, multiplied by the common unit 2 _[l]_, gives equality of the cleared offsets modulo
3 _[n]_ . By (M.headsmall) they are equal as integers, and the preceding decoding applies. Each accepted head has
probability exactly 2 _[−][l]_ . Injection makes every occupied atom of _pk,l_ equal to 2 _[−][l]_ ; hence its squared sum is
2 _[−][l]_ [ �] _y_ _[p][k,l]_ [(] _[y]_ [)] _[ ≤]_ [2] _[−][l]_ [.] [Empty] [families] [give] [zero.] [□]


**Tail** **levels** **and** **the** **squared** **Fourier** **estimate**


For any real vector _p_ on _Gn_, define its uniform fiber average and its oscillation by



(A _m,np_ )( _x_ ) = 3 _[m][−][n]_ 

_y≡x_ (3 _[m]_ )



_p_ ( _y_ ) _,_ O _m,n_ ( _p_ ) = _∥p −_ A _m,np∥_ 1 _._ (M.average)



Projectivity makes O _m,n_ ( _µn_ ) = Osc( _m, n_ ). The averaging map is positive, mass-preserving and L1-contracting.
For real vectors _p, t_ and convolution ( _p ∗_ _t_ )( _x_ ) = [�] _y_ _[p]_ [(] _[y]_ [)] _[t]_ [(] _[x][ −]_ _[y]_ [),] [the] [following] [finite] [identity] [is] [the] [precise]

use of Fourier cancellation.


**Lemma** **6.5** **(finite** **collision** **bound).** If 1 _≤_ _m_ _≤_ _n_ and _|_ [�] _t_ ( _ξ_ ) _|_ _≤_ _δ_ at every frequency not divisible by
3 _[n][−][m]_, with _δ_ _≥_ 0, then



O _m,n_ ( _p ∗_ _t_ ) [2] _≤_ _δ_ [2] 3 _[n]_ [ �]


_y_



_|p_ ( _y_ ) _|_ [2] _._ (M.collision)



_Proof._ The geometric character sum on a fiber shows that the Fourier transform of A _m,n_ keeps exactly the

frequencies divisible by 3 _[n][−][m]_, and sets all others to zero. Orthogonality of the same characters gives Parseval
in the present normalization: [�] _ξ_ _[|][p]_ [�][(] _[ξ]_ [)] _[|]_ [2] [= 3] _[n]_ [ �] _y_ _[|][p]_ [(] _[y]_ [)] _[|]_ [2][.] [Also] _p_ [�] _∗_ _t_ = _p_ - [�] _t_, by changing variables in the finite



_ξ_ _[|][p]_ [�][(] _[ξ]_ [)] _[|]_ [2] [= 3] _[n]_ [ �]



in the present normalization: [�] _ξ_ _[|][p]_ [�][(] _[ξ]_ [)] _[|]_ [2] [= 3] _[n]_ [ �] _y_ _[|][p]_ [(] _[y]_ [)] _[|]_ [2][.] [Also] _p_ [�] _∗_ _t_ = _p_ - [�] _t_, by changing variables in the finite

double sum. If _z_ = _p ∗_ _t −_ A _m,n_ ( _p ∗_ _t_ ), these identities and Cauchy–Schwarz give




- _|p_ ( _ξ_ ) [�] _t_ ( _ξ_ ) _|_ [2] _≤_ _δ_ [2][ �]

   3 _[n][−][m]_ ∤ _ξ_ _ξ_



_∥z∥_ [2] 1 _[≤]_ [3] _[n]_ [ �]

_y_



_|z_ ( _y_ ) _|_ [2] =



_ξ_







_|p_ ( _ξ_ ) _|_ [2] _._

 


This proves the claim, including the empty discarded-frequency set when _m_ = _n_ . 

31


Now assume 9 _n ≤_ 10 _m ≤_ 10 _n_ and consider a nonempty ( _k, l_ ) head family. Its length _d_ = _k_ + 1 satisfies _d ≤_ _m_ :
by (M.headlocation), _m −_ _k_ _≥_ _n/_ 20 _≥_ 1. Set _T_ = _n −_ _d_ . Let _tk,l_ be the law on _Gn_ of 3 _[d]_ 2 _[−][l]_ _CT_, using the
remaining independent _T_ valuations. The selected full-word submass is exactly


_ck,l_ = _pk,l ∗_ _tk,l._ (M.convolution)


Indeed, (M.split) has this form, and the tail is unrestricted and independent of the head; all heads in this slice
have the same _d, l_ .


For a discarded frequency, choose its nonzero representative and put _t_ = _ν_ 3( _ξ_ ) _< n −_ _m_ . Multiplication by
2 _[−][l]_ preserves this valuation. Since _d ≤_ _m_, one has _t < T_ . The character applied to 3 _[d]_ 2 _[−][l]_ _CT_ has conductor
3 _[r]_, where
_r_ = _T_ _−_ _t ≥_ _m −_ _k_ _≥_ _n/_ 20 _._ (M.tailconductor)


Projectivity identifies its expectation with a primitive Fourier coefficient of _µr_, at a unit frequency; hence
(M.primitive) yields

_|_ [�] _tk,l_ ( _ξ_ ) _| ≤_ _Cr_ _[−]_ [6409] _≤_ _Dn_ _[−]_ [6409] _._ (M.taildecay)


The conductor bound gives the factor 20 [6409] .


**Proposition** **6.6** **(general-width** **high-regime** **estimate).** For 80 _≤_ _v_ _≤_ 679 _/_ 5, _n ≥_ _m_ 0 and 9 _n ≤_ 10 _m ≤_
10 _n_,
Osc( _m, n_ ) _≤_ 2 _Dn_ _[−][a]_ [(] _[v]_ [)] + 2 Pr( _Fn,v_ ) _._ (M.high)


_Proof._ By (M.collision), (M.headL2) and (M.taildecay),


O _m,n_ ( _ck,l_ ) [2] _≤_ _D_ [2] _n_ _[−]_ [12818] 3 _[n]_ 2 _[−][l]_ _< D_ [2] _n_ _[−]_ [12818+] _[hv]_ [2] _,_


where the strict crossing _l_ _>_ _Q_ = _λn −_ _v_ [2] _L_ gives 3 _[n]_ 2 _[−][l]_ _<_ _n_ _[hv]_ [2] . Taking the square root preserves half the
entropy exponent, before summing any slices.


The first-crossing head events for different ( _k, l_ ) are disjoint. Their union includes all globally typical words
by (M.headlocation). Consequently






_y_



_b_ ( _y_ ) _≤_ Pr( _Fn,v_ ) _._



_µn_ =




 

_k<n,_ _l<_ 2 _n_



_ck,l_ + _b,_ _b ≥_ 0 _,_



There are at most 2 _n_ [2] slices. An empty slice contributes zero. Linearity of averaging, the triangle inequality,
and O _m,n_ ( _b_ ) _≤_ 2 _∥b∥_ 1 prove (M.high). The prefix families have not been normalized by their success masses. 

**The** **reference** **rejection** **probability**


The preceding decomposition has isolated the rejected mass. We now bound that mass directly under the
reference law, without charging all interval lengths at their worst common rate.


**Lemma** **6.7** **(geometric** **log-MGF** **at** **its** **pole).** Put _X_ = _K −_ 2 and _c_ = 1 _/h_ . Define _g_ ( _s_ ) = log E _e_ _[sX]_ for
every real _s < h_ . For 0 _≤_ _θ_ _< h_,


_θ_ [2]
_g_ ( _θ_ ) := log E _e_ _[θX]_ = _−θ −_ log(2 _−_ _e_ _[θ]_ ) _≤_ (M.mgf)

1 _−_ _cθ_ _[.]_


For every _θ_ _≥_ 0, _g_ ( _−θ_ ) _≤_ _θ_ [2] .


_Proof._ Summing the geometric series gives the equality. One has _g_ (0) = _g_ _[′]_ (0) = 0 and _g_ _[′′]_ ( _θ_ ) = 2 _e_ _[θ]_ _/_ (2 _−_ _e_ _[θ]_ ) [2] .

For _H_ ( _θ_ ) = _θ_ [2] _/_ (1 _−_ _cθ_ ), _H_ _[′′]_ = 2 _/_ (1 _−_ _cθ_ ) [3] . Their ratio is


_R_ ( _θ_ ) = _[e][θ]_ [(1] _[ −]_ _[cθ]_ [)][3]

(2 _−_ _e_ _[θ]_ ) [2] _[.]_


It starts at one and is nonincreasing if


_F_ ( _θ_ ) = 3 _c_ (2 _−_ _e_ _[θ]_ ) _−_ (1 _−_ _cθ_ )(2 + _e_ _[θ]_ ) _≥_ 0 _._


On [0 _, h_ ] = [0 _,_ 1 _/c_ ], _F_ (0) = 3( _c −_ 1) _>_ 0, _F_ ( _h_ ) = 0, and _F_ _[′′]_ ( _θ_ ) = _−e_ _[θ]_ ( _c_ + 1 _−_ _cθ_ ) _<_ 0. Concavity proves _F_ _≥_ 0,
hence _g_ _[′′]_ _≤_ _H_ _[′′]_ . Integrate twice from zero. For the other sign, _g_ _[′′]_ ( _−θ_ ) _≤_ 2 for _θ_ _≥_ 0; the same integration
gives _g_ ( _−θ_ ) _≤_ _θ_ [2] . 

32


**Lemma** **6.8** **(two-sided** **sum** **bound).** For _r_ _≥_ 1 _, z_ _>_ 0 and independent copies _X_ 1 _, . . ., Xr_,

Pr _{|_ [�] _i_ _[r]_ =1 _[X][i][| ≥]_ [2] _[√][rz]_ [+] _[ cz][} ≤]_ [2] _[e][−][z][.]_ (M.chernoff)


_Proof._ For either sign apply the exponential Markov inequality at _θ_ = _s/_ (1 + _cs_ ) _<_ _h_, _s_ = - _z/r_ . The

log-MGF bound gives exponent _−θ_ (2 _[√]_ _rz_ + _cz_ ) + _rθ_ [2] _/_ (1 _−_ _cθ_ ) = _−z_ . Add the two tails. 

**Proposition** **6.9** **(length-sensitive** **failure).** With _q_ = _vh_ and _L_ = log _n_,


Pr( _Fn,v_ ) _≤_ [16] (M.failure)

_q_ [2] _L_ _[n]_ [1] _[−][q]_ [ +] _[ n][−][q]_ [ +] _[ n][−][q][−]_ [1] _[.]_



_√_



_Proof._ For an interval of integer length 1 _≤_ _r_ _≤_ _L_, use _z_ = _qL_ + ( _q/_ 2)



_Proof._ For an interval of integer length 1 _≤_ _r_ _≤_ _L_, use _z_ = _qL_ + ( _q/_ 2) _rL_ in (M.chernoff). Writing

_s_ = ~~�~~ _r/L ≤_ 1, its threshold divided by _L_ is at most




~~�~~ _r/L ≤_ 1, its threshold divided by _L_ is at most



2 _s_ - _q_ + ( _q/_ 2) _s_ + _c_ ( _q_ + ( _q/_ 2) _s_ ) _≤_ _v_ + _s_ (2�3 _q/_ 2 + _v/_ 2) _≤_ _v_ (1 + _s_ ) _._



The last inequality is equivalent to _v_ _≥_ 24 _h_, valid on the stated range. Thus failure of this interval’s typicality

~~_√_~~

has probability at most 2 _n_ _[−][q]_ _e_ _[−]_ [(] _[q/]_ [2)] _rL_ . There are at most _n_ starts at each length. The decreasing-integrand



~~_√_~~



has probability at most 2 _n_ _[−][q]_ _e_ _[−]_ [(] _[q/]_ _√_ [2)] _rL_ . There are at most _n_ starts at each length. The decreasing-integrand

comparison and substitution _u_ = _xL_ give



_√_



_xL_ give



~~_√_~~ _xL dx_ = 8

_q_ [2] _L_ _[.]_




- _∞_

_e_ _[−]_ [(] _[q/]_ [2)]
0




- _∞_



~~_√_~~






_r≥_ 1



~~_√_~~

_rL_ _≤_



~~_√_~~



_e_ _[−]_ [(] _[q/]_ [2)]



This proves the first term in (M.failure).



_√_

For _r_ _> L_, use _z_ = ( _q_ + 2) _L_ . Its threshold is at most _v_ (



_rL_ + _L_ ), because



_v_ _≥_ 2� _q_ + 2 + 2 _c._



To check this uniformly, use _h <_ 7 _/_ 10, _c <_ 3 _/_ 2; ( _v −_ 3) [2] _>_ 4((7 _/_ 10) _v_ + 2) at _v_ = 80, with positive derivative
thereafter. Each long interval therefore fails with probability at most 2 _n_ _[−][q][−]_ [2] . Bounding their number by the
total _n_ ( _n_ + 1) _/_ 2 gives the remaining two terms. The strict failure events are contained in the non-strict tail
events just estimated. 

Combining (M.high) and (M.failure) gives


Osc( _m, n_ ) _≤_ _Ev_ ( _n_ ) ( _n ≥_ _m_ 0 _,_ 9 _n ≤_ 10 _m ≤_ 10 _n_ ) _._ (M.localmixing)


**From** **nearby** **levels** **to** **the** **full** **compact** **envelope**


For _m ≤_ _r_ _≤_ _n_, projectivity and uniform lifting give


Osc( _m, n_ ) _≤_ Osc( _m, r_ ) + Osc( _r, n_ ) _._ (M.triangle)


To see the normalization, insert 3 _[r][−][n]_ _µr_ between the two vectors defining Osc( _m, n_ ). The second difference is
the uniform lift of _µr −_ 3 _[m][−][r]_ _µm_, whose L1 norm is unchanged.


Every power appearing in (M.widthbound) exceeds 8 throughout the width range. Indeed _a_ ( _v_ ) _≥_ _a_ (679 _/_ 5) _>_ 8
by (M.logbounds), and _qv −_ 1 _≥_ 80 _H−_ _−_ 1 _>_ 8. The positive terms are decreasing in _x_ . Since (11 _/_ 10) [8] _>_ 2,


2 _Ev_ ((11 _/_ 10) _x_ ) _< Ev_ ( _x_ ) ( _x ≥_ _m_ 0) _,_ (M.contraction)


also for the term with 1 _/_ log _x_, which is decreasing.


**Theorem** **6.10** **(all** **high** **levels).** For every fixed permitted width,


Osc( _m, n_ ) _≤_ _Ev_ ( _m_ ) ( _n ≥_ _m ≥_ _m_ 0) _._ (M.allhigh)


_Proof._ Induct on _n −_ _m_, simultaneously for all pairs. The equal case is zero. Put _r_ = _⌊_ 10 _m/_ 9 _⌋_ . Since

_m_ _≥_ _m_ 0 _>_ 90, _r_ _≥_ (11 _/_ 10) _m_ _>_ _m_ . If _n_ _≤_ _r_, (M.localmixing) and monotonicity give _Ev_ ( _n_ ) _≤_ _Ev_ ( _m_ ).
Otherwise _m_ _<_ _r_ _<_ _n_ : apply (M.localmixing) to ( _m, r_ ), the induction hypothesis to ( _r, n_ ), and then
(M.triangle)–(M.contraction). The result is at most 2 _Ev_ ( _r_ ) _≤_ 2 _Ev_ ((11 _/_ 10) _m_ ) _< Ev_ ( _m_ ). The induction uses

the geometric sequence of intermediate levels. 

33


**Theorem** **6.11** **(full** **quantitative** **mixing).** The target (M.target) with the envelope (M.envelope) holds.
In particular

Osc( _m, n_ ) _≤_ _C_ 6 _m_ _[−]_ [2314] _[/]_ [25] _≤_ _C_ 6 _m_ _[−]_ [92] _≤_ _C_ 6 _m_ _[−]_ [6] (1 _≤_ _m ≤_ _n_ ) _._ (M.powers)


_Proof._ Take _v∗_ = 6749 _/_ 50. Use the ten-term rational bounds _H−_ and _H_ + in (M.logbounds); the two margins

below exceed 7 _/_ 1000 and 1 _/_ 1000, respectively. These give


6407 _−_ [1] 2 _[v]_ _∗_ [2] _[H]_ [+] _[>]_ [ 2314] _[/]_ [25] _[,]_ _v∗H−_ _−_ 1 _>_ 2314 _/_ 25 _._ (M.exponentguards)


For _m ≥_ _m_ 0, (M.allhigh) therefore implies



Osc( _m, n_ ) _≤_ _m_ _[−][A]_




- 32
2 _D_ + [2]
_qv_ [2] _∗_ log _m_ [+]




[2] [2]

_m_ [+] _m_



_m_ [2]




_<_ (2 _D_ + 2) _m_ _[−][A]_ = _C_ 6 _m_ _[−][A]_ _._



The bracket after 2 _D_ is less than two already with _qv∗_ _>_ 80(693 _/_ 1000) _>_ 55, log _m >_ 4, and _m ≥_ 2 [80] . For
_m_ _<_ _m_ 0, both compared vectors are probability masses, so Osc( _m, n_ ) _≤_ 2. On the other hand _C_ _≥_ 1 and
_A <_ 100 give

_C_ 6 _>_ 2 20 [6409] _>_ 2 [25637] _>_ 2 [8001] _>_ 2(2 [80] ) _[A]_ _._


Thus 2 _< C_ 6 _m_ _[−][A]_ also in this range.


For each fixed _m ≥_ _m_ 0, _v_ _�→_ _Ev_ ( _m_ ) is continuous on the closed interval [80 _,_ 679 _/_ 5], so it attains its minimum.
All its values are bounds for the same Osc( _m, n_ ); take their minimum along with the power bound and the
universal bound two. This proves (M.envelope). The two weaker powers follow from _m ≥_ 1. 

For the paper’s normalized markers the exact identity is


_⟨|ρn −_ _ρm ◦_ _πn,m|⟩n_ = [2] (M.marker)

3 [Osc(] _[m, n]_ [)] _[ ≤]_ [2] 3 _[ϵ][m][.]_


This discharges (T.mix) for the complete retained envelope, and also its sixth-order specialization used in the
finite graft and terminal source sections. The order-92 seed variation bound and the later density optimization
use the stronger statements with the same _C_ 6.


**The** **explicit** **coefficient**


The finite recipe in (E.recipe) specifies our coefficient:


_C_ primitive := _C_ 6409 [loc] _[≥]_ [1] _[.]_ (M.canonicalC)


**Theorem** **6.12** **(primitive** **input).** This coefficient satisfies (M.primitive).


_Proof._ Apply (E.primitive) at _B_ = 6409. Its law is (T.law), its transform is unnormalized, its frequencies are

precisely those not divisible by three, and it covers every positive level. 

Together with the preceding uniform-in- _C_ conversion, this fixes _D_ = _C_ primitive20 [6409] and _C_ 6 = 2 _D_ + 2 for the
seed, root-score and density recipes. The coefficient and all startup choices precede the physical counting
cutoff and the chosen clock.


For comparisons only, (E.mazur-coefficient) preserves the earlier source integer _C_ primitive [Maz] [.] [The] [adapter] [in] [[3]] [is]


_C_ Maz = 2 _C_ primitive [Maz] [20][6409][ + 2 + 2][481] _[> C]_ [6] _[.]_ (M.sourceadapter)


The strict comparison follows from (E.coefficientcomparison). Section 11 compares against this fixed coefficient.
Appendix A compares fixed-depth and first-crossing seeds at a common primitive coefficient.


Appendix E uses the pairing and separated-triangle method of [1, Section 7] and [3]. The preceding argument
converts its coefficient into the envelope (M.envelope), used by the seed and counting constructions.


**7.** **Seed** **marks** **and** **variation** **bounds** **uniform** **over** **roots**


We return to the seed families defined in the continuation construction. Their reference average can be

evaluated exactly, but an average at one stage does not guarantee that any fixed root keeps a positive mark
later. Using the preceding mixing estimate, we bound the total change at each root over all subsequent stages.
The next section combines this variation bound with positive reference survival to choose the required fixed
roots.


34


**The** **finite** **mark** **and** **its** **exact** **normalization**


Fix an integer _b_ = _b_ 0 _≥_ 32 [5] . Use the fixed-depth seed families (G.fixedseed), with


_bj_ +1 = _bj_ + _⌊bj/_ 100 _⌋,_ _mj_ = _⌈b_ [3] _j_ _[/]_ [5] _⌉,_ _aj_ = _⌊bj/_ 4 _⌋._ (B.parameters)


Thus _Vj_ = _{w_ : _|w|_ = _bj,_ _|A_ ( _w_ ) _−_ 2 _bj| ≤_ _mj}_ . Set






_j<N_



_pj_ =




- 2 _[−][A]_ [(] _[w]_ [)] _,_ _DN_ =


_w∈Vj_



_bj,_ _qN_ = _DN_ + _aN_ _._ (B.conductor)



Every _Vj_ is prefix-free, so 0 _≤_ _pj_ _≤_ 1. For _N_ _≥_ 0, concatenate one word from each _V_ 0 _, . . ., VN_ _−_ 1 and call the
resulting set _VN_ . At _N_ = 0 it contains the empty word. The prescribed lengths determine all cuts. The
family _VN_ is prefix-free, of exact length _DN_, and independent reference letters give






_w∈VN_



2 _[−][A]_ [(] _[w]_ [)] = 

_j<N_



_pj._ (B.product)



The product is one at _N_ = 0, and zero if one chosen family is empty.


On _GqN_ define the backward seed mark by the finite sum



_gN_ ( _y_ ) =






_w∈VN_



_Tw,qN_ ( _ρaN_ _◦_ _πqN_ _−|w|,aN_ )( _y_ ) _._ (B.mark)



Here _T_ is (T.operator). For a word of length _d_ and valuation _A_, its nonzero summand is 3 _[d]_ 2 _[−][A]_ _ρaN_ ( _z_ mod 3 _[a][N]_ ),
where _y_ = _Cw_ +3 _[d]_ 2 _[−][A]_ _z_ in _GqN_ . Here _qN −d_ = _aN_ for every complete seed word, so the payload has exactly the
required residual precision. No choice of a physical root occurs in this definition, and no family is normalized
by its surviving probability.


**Lemma** **7.1** **(finite** **mean** **and** **support).** For every _N_ _≥_ 0,



_gN_ _≥_ 0 _,_ _gN_ ( _y_ ) = 0 (3 _| y_ ) _,_ _⟨gN_ _⟩qN_ = [2] 3






_j<N_



_pj,_ 1 - _gN_ ( _y_ ) =
2 3 _[q][N]_ _[−]_ [1]

3∤ _y_






_j<N_



_pj._ (B.mean)



_Proof._ Positivity follows from (T.operator). The full-group mean of each summand is (2 _/_ 3)2 _[−][A]_ [(] _[w]_ [)] by (T.norm),

since lifting the marker does not change its mean. Sum and use (B.product). For a nonempty word, _Cw_ _≡_ 2 _[−][k]_ [1]
(mod 3), so its affine image contains only units. For the empty word, _aN_ _≥_ 1 and the marker itself vanishes

on nonunits. There are exactly 2 3 _[q][N]_ _[−]_ [1] units; converting the full-group mean to the unit-relative mean cancels
the factor 2 _/_ 3. The calculation is an exact average over a complete residue period. 

**A** **pointwise** **cap** **for** **the** **seed** **mark**


The iid reversal in (T.law) gives the recursion



_ρr_ +1( _y_ ) = 3




 

_a≥_ 1
2 _[a]_ _y≡_ 1 (3)



2 _[−][a]_ _ρr_ ((2 _[a]_ _y −_ 1) _/_ 3 mod 3 _[r]_ ) _._ (B.recursion)



The argument is well defined for _y_ mod 3 _[r]_ [+1] . On the coset _y_ _≡_ 1 (mod 3), the allowed letters are even and
their total coefficient is one; on _y_ _≡_ 2 (mod 3), they are odd and their total coefficient is two. There are no
allowed letters on the third coset. Consequently


_∥ρr∥∞_ _≤_ [2] ( _r_ _≥_ 0) _._ (B.markercap)

3 [2] _[r]_


Indeed, iterate the factor-two bound starting at _ρ_ 0 = 2 _/_ 3.


For completeness, this bound extends to a finite prefix-free stopping tree without assuming equal leaf depths.
Give each leaf a nonnegative payload at most _B_, and suppose the tree has maximum depth _D_ . At a node of
depth _d_, its remaining weighted transfer is at most 2 _[D][−][d]_ _B_ . A leaf has value at most _B_ _≤_ 2 _[D][−][d]_ _B_ . An internal
node is a positive sum over its allowed next letters; the total one-letter coefficient at any residue is at most
two by (B.recursion). Downward induction therefore proves the bound at that node. A node cannot be both
a leaf and an internal node because the family is prefix-free. Missing branches contribute zero. The induction
uses the residual level at each node; the padding in (B.mark) ensures that every leaf payload is defined there.


35


Apply this argument with _D_ = _DN_ and _B_ = (2 _/_ 3)2 _[a][N]_ . It gives


0 _≤_ _gN_ ( _y_ ) _≤_ _BqN_ := [2] (B.cap)
3 [2] _[q][N][ .]_


Thus the cap is proved pointwise. It is not deduced from the mean.


**Realization** **at** **physical** **roots**


For every positive odd integer _M_ _≥_ 16 _[b]_, let _ZN_ ( _M_ ) be the physical mark (G.inmark), with the same complete
words and cuts. Then

_ZN_ ( _M_ ) = _gN_ ( _M_ mod 3 _[q][N]_ ) ( _N_ _≥_ 0) _._ (B.physical)


To prove this, fix a word in _VN_ . Membership of the root residue in its affine image is, by (T.injection),
equivalent to integrality of its full inverse endpoint and implies integrality of all earlier endpoints. At the first
block the parent is at least 16 _[b]_ . The local seed estimate in the proof of (G.prefix) gives a strictly positive
offset margin for every compatible word and a new endpoint at least 16 _[b]_ [1] . Repeat at successive blocks. All
endpoints are positive and odd and have exactly the prescribed valuations; no further root-dependent rejection
is necessary. Equivalently, the total offset bound _Cw_ _≤_ 2 _[b]_ [+1] _<_ 16 _[b]_ _≤_ _M_ gives positivity at every prefix.


Conversely every physical history in _PN_ ( _M_ ) arises from one such compatible complete word. Its cuts have
the prescribed fixed block lengths. Formula (T.operator) assigns exactly its actual slope weight and endpoint
marker. Summing proves (B.physical), including the empty history at _N_ = 0. Nonunit endpoints may be
retained in the physical family; their positive-level marker is zero. This changes neither side of the identity.


**A** **fixed-time** **estimate** **for** **the** **valuation** **window**



Work only on the auxiliary iid probability space. Write _SB_ = [�] _i_ _[B]_



Work only on the auxiliary iid probability space. Write _SB_ = [�] _i_ =1 [(] _[K][i]_ _[−]_ [2).] [For] _[B]_ _[≥]_ [32][5][,] _[m]_ [=] _[⌈][B]_ [3] _[/]_ [5] _[⌉]_

satisfies



_m_ 1 _m_ [2]
_m ≥_ 32 [3] _,_ _[≤]_
_B_ _[≤]_ [2] _[B][−]_ [2] _[/]_ [5] 512 _[,]_ _B_



(B.widthguards)
_B_ _[≥]_ _[B]_ [1] _[/]_ [5] _[.]_



By (M.mgf) and 1 _/_ log 2 _<_ 3 _/_ 2,


_θ_ [2]
log E _e_ _[θ]_ [(] _[K][−]_ [2)] _≤_ (0 _≤_ _θ_ _<_ 2 _/_ 3) _,_ log E _e_ _[−][θ]_ [(] _[K][−]_ [2)] _≤_ _θ_ [2] ( _θ_ _≥_ 0) _._ (B.mgf)

1 _−_ (3 _/_ 2) _θ_


Independence and Markov’s inequality, with _θ_ = _m/_ (2 _B_ + (3 _/_ 2) _m_ ) for the positive tail and _θ_ = _m/_ (2 _B_ ) for
the negative tail, give


Pr( _SB_ _≥_ _m_ ) _≤_ _e_ _[−][m]_ [2] _[/]_ [(4] _[B]_ [+3] _[m]_ [)] _,_ Pr( _SB_ _≤−m_ ) _≤_ _e_ _[−][m]_ [2] _[/]_ [(4] _[B]_ [)] _._ (B.fixedtime)


The seed failure _|SB| > m_ is contained in the union of these two events. In particular











_b_ [1] _j_ _[/]_ [5]

4 + 3 _/_ 512











_≤_ 2 exp



1 _−_ _pj_ _≤_ 2 exp




_−_ _m_ [2] _j_



_j_
4 _bj_ + 3 _mj_




_−_



_._ (B.failure)



The positive-tail denominator includes the geometric MGF’s 3 _m_ correction. No stopping-window or overshoot
error term is needed for this seed.


**The** **increment** **before** **simplifying** **its** **constants**


All reference mixing below uses the fixed coefficient _C_ 6 from (M.constants), with (M.powers) at order 92. A
generic order-six coefficient is not sufficient. At stage _j_, put _B_ = _bj_ and


_ℓ_ = _aj_ = _⌊B/_ 4 _⌋,_ _k_ = _aj_ +1 = _⌊_ ( _B_ + _⌊B/_ 100 _⌋_ ) _/_ 4 _⌋,_ _q_ = _B_ + _k._ (B.incrementlevels)


Both marker levels are at least one and _k_ _≥_ _ℓ_ _≥_ _B/_ 8. For the last inequality, _⌊B/_ 4 _⌋≥_ _B/_ 4 _−_ 1 _≥_ _B/_ 8 when
_B_ _≥_ 8. Moreover




_B_ = [501] _[<]_ [ 2] _[B.]_ (B.paidconductor)

400 _[B]_



_ℓ_ _≤_ _q,_ _q_ _≤_




1 + [101]
400



Thus the comparison level stays within (G.incapacity)’s allowance.


Define _L_ = _LVj_ _,q,k_ by (T.selected), and let _Hj,q_ [in] [be] [the] [actual] [incoming] [histogram] [of] [(G.incapacity).] [The] [same]

root-independent family _Vj_ is applied to each parent. Its affine compatibility is exactly physical realization:


36


(G.prefix) puts that parent at least at 16 _[B]_, so every compatible extension is positive. Uniqueness of the

prescribed cut and multiplication of the slope weights then give the exact signed identity



_Zj_ +1( _M_ ) _−_ _Zj_ ( _M_ ) =






_y∈Gq_



_Hj,q_ [in] [(] _[y]_ [)[] _[L]_ [(] _[y]_ [)] _[ −]_ _[ρ][ℓ]_ [(] _[π][q,ℓ][y]_ [)]] _[.]_ (B.incrementidentity)



There is no conditioning or division by retained mass in this formula. Combining (T.stopped), (G.incapacity)
and (M.powers) proves, simultaneously for every positive odd _M_ _≥_ 16 _[b]_ and every _j_ _≥_ 0,




_._ (B.rawincrement)



_|Zj_ +1( _M_ ) _−_ _Zj_ ( _M_ ) _| ≤_ [2]

3 _[P][j]_




- _C_ 6

_[C]_ [6]
_k_ [92] [+] _ℓ_ [92] [+ 1] _[ −]_ _[p][j]_



In particular this retains the actual incoming tag factor 20(4 _b_ + 1)( _j_ + 1) [3] (2013 _/_ 2000) _[j]_ . Its capacity coefficient
is

_Pj_ = 20(4 _b_ + 1)(2 _[b]_ [+1] + 16 _[b]_ )( _j_ + 1) [3] (2013 _/_ 2000) _[j]_ _._


The 16 _[b]_ term bounds the finite-modulus boundary error 3 _[q]_ _ω_ ; it has not been discarded as a negligible asymptotic
term. The two mixing costs and the valuation-window failure are three separate costs in (B.rawincrement).


**An** **every-generation** **majorant** **with** **the** **retained** **coefficient**


Put

_α_ = 100999 _/_ 100000 _,_ _g_ = 2013 _/_ 2000 _,_ _λ_ var = _gα_ _[−]_ [92] _,_ _S_ 92 = 8 _·_ 465! _·_ 576 [465] _._ (B.rates)


For every integer _B_ _≥_ 100000,


_B_ + _⌊B/_ 100 _⌋≥_ (101 _/_ 100) _B −_ 1 _≥_ _αB._


All floors in (B.parameters) meet this condition, so _bj_ _≥_ _bα_ _[j]_ . There is no omitted early-stage exception.


Since 4 + 3 _/_ 512 _<_ 2333 _/_ 100, (B.failure) is at most 2 _e_ _[−][b]_ _j_ [1] _[/]_ [5] _/_ (2333 _/_ 100). For _B_ _≥_ 1, use 2333 _/_ 100 _<_ 576, followed

by the degree-465 exponential-series term, to get


2 _e_ _[−][B]_ [1] _[/]_ [5] _[/]_ [(2333] _[/]_ [100)] _≤_ 8 _Be_ _[−][B]_ [1] _[/]_ [5] _[/]_ [576] _≤_ 8 _·_ 465! 576 [465] _B_ [1] _[−]_ [465] _[/]_ [5] = _S_ 92 _B_ _[−]_ [92] _._ (B.polynomialfailure)


Also 465! _<_ 512 [465] and 576 _<_ 1024, whence _S_ 92 _<_ 2 [8838] . The actual coefficient in the reference-mixing
section satisfies _C_ 6 _>_ 2 [25637], so _S_ 92 _< C_ 6. This absorption uses the size of the coefficient; an arbitrary mixing
hypothesis without that size condition would not suffice.



Let



_b_ _[∗]_ [=] [2]



_H_ _[∗]_



3 [(4] _[b]_ [ + 1)22(2] _[b]_ [+1][ + 16] _[b]_ [)] _[.]_



Replacing the smaller tag coefficient 20 by 22 and using _k, ℓ_ _≥_ _bj/_ 8 gives



_b_ _[∗]_ [(] _[j]_ [ + 1)][3] [2] _[C]_ [6][ 8][92][ +] _[ S]_ [92]

[92]



_|Zj_ +1( _M_ ) _−_ _Zj_ ( _M_ ) _| ≤_ _Hb_ _[∗]_




[92]

_λ_ _[j]_
_b_ [92]



var _[.]_ (B.onerate)



The incoming factor _g_ _[j]_ is included in _λ_ _[j]_ var [.] [Exact] [rational] [comparisons] [give]

2 _[<]_ [41] [1] (B.ratebounds)
5 _[< λ]_ [var] 100 _[<]_ 2 _[.]_



Also 4 _b_ + 1 _≤_ 5 _b_ and 2 _[b]_ [+1] _≤_ 16 _[b]_, so _Hb_ _[∗]_ _[≤]_ [220] _[b]_ [16] _[b]_ [.] [Finally]


220(2 8 [92] + 1) _<_ 2 [467] _._ (B.coefficientguard)


Indeed 8 [92] = 2 [276], 2 8 [92] + 1 _<_ 2 [278] and 220 _<_ 2 [8], giving even the upper bound 2 [286] _<_ 2 [467] . We retain the
displayed conservative coefficient for the startup recipe; optimizing that variation coefficient is a separate
question.


**Theorem** **7.2** **(seed** **variation** **uniformly** **over** **roots).** With exactly


_Fb_ = 2 [467] _b_ 16 _[b]_ ( _C_ 6 + 1) _,_


every positive odd _M_ _≥_ 16 _[b]_ satisfies, at every _j_ _≥_ 0,


_|Zj_ +1( _M_ ) _−_ _Zj_ ( _M_ ) _| ≤_ _Fb_ ( _j_ + 1) [3] _λ_ _[j]_ var _[.]_ (B.variation)


37


_Proof._ In (B.onerate), use _b_ _[−]_ [92] _≤_ 1, _S_ 92 _< C_ 6, _Hb_ _[∗]_ _[≤]_ [220] _[b]_ [16] _[b]_ [and] [(B.coefficientguard),] [then] _[C]_ [6] _[< C]_ [6][ + 1.] [All]

bounds are independent of the root and valid starting at _j_ = 0. 

Consequently _Zj_ ( _M_ ) converges to a nonnegative limit, and for all integers _n ≥_ _N_ _≥_ 0,






_j≥N_



_|Zn_ ( _M_ ) _−_ _ZN_ ( _M_ ) _| ≤_ _Fb_



( _j_ + 1) [3] _λ_ _[j]_ var _[.]_ (B.tail)



( _j_ + 1) [3] _λ_ _[j]_



The series converges by 0 _< λ_ var _<_ 1 _/_ 2; sum finite increments first and then bound by its entire nonnegative
tail. The same bound holds for the limit. Nonnegativity of that limit does not imply it is positive.


**Persistent** **marks** **for** **the** **root** **construction**


The exact finite mark, cap, mean and physical identity are (B.mark)–(B.physical). The full later-generation
loss is (B.tail). To obtain (G.marks), the next step must still certify positive infinite reference survival, choose
a finite _N_ for which the entire variation tail fits the retained budget, and select one fixed finite convergent
root pool. The persistent-root section retains the exact residual (R.residual) and minimum score (R.score);
the full variation tail supplies persistence at the fixed roots.


The positive-level markers vanish on nonunit terminal children, which have no further integral inverse child.
This permits all positive odd histories to be included in (B.physical). The geometric moment estimate and
the mixing bound of Section 6 give the variation bound used below.


**Coefficient** **scope.** The same proof of (B.variation) and (B.tail) applies with _C_ 6 replaced throughout by any
fixed integer _C_ _>_ 2 [8838] for which (T.mix) holds with

[�]

                - _ϵm_ = min _{_ 2 _,_ _Cm_ [�] _[−]_ [2314] _[/]_ [25] _}._ (B.coefficientscope)


Indeed this supplies both the order-92 and order-six estimates, and _S_ 92 _<_ 2 [8838] _<_ _C_ [�] supplies the coefficient
in (B.onerate). The remaining bounds are the same scalar inequalities. With _F_ [�] _b_ = 2 [467] _b_ 16 _[b]_ ( _C_ [�] + 1), the
survival theorem in the next section is unchanged, its variation tail still tends to zero, and its finite startup
and root-pool recipes give a positive score. The startup inequalities use _t_ = _⌈_ log2 _F_ [�] _b⌉≥_ 4 _b_, which is retained.

The sufficient condition _C_ [�] _>_ 2 [8838] is used through _S_ 92 _<_ _C_ [�] in (B.onerate). The startup bound _t ≥_ 4 _b_ = 2 [27] _>_
25637 holds for every _C_ _≥_ 1. Thus the finite startup argument applies throughout this coefficient range; the

[�]
explicit construction takes _C_ [�] = _C_ 6.


**8.** **Infinite** **survival** **and** **a** **fixed** **persistent** **root** **score**


The preceding section bounded the total future variation of the seed marks. We now show that their reference
average stays above that loss after a fixed initial stage. A complete finite period of known convergent roots
realizes the reference average. Allocating the remaining mass among these roots gives a positive lower bound
for their reciprocal-root weighted sum, called the _root_ _score_ . This establishes (G.marks), the premise needed
by the finite continuation and terminal-source constructions. The survival estimate below uses a summable
fixed-time tail and small rational inequalities.


**A** **short** **proof** **of** **reference** **survival**


Fix _b_ = 32 [5] = 2 [25], retaining the fixed-depth stage families, success masses _pj_, floors _bj_ and marks of Section 7.
Put



_α_ = [100999]




[100999] _r_ = [504]

100000 _[,]_ 503




[504] _u_ = [511]

503 _[,]_ 64



_dj_ = 2 _e_ _[−][ur][j]_ _._ (R.deficits)
64 _[,]_



The recurrence gives _bj_ _≥_ _bα_ _[j]_, and the exact comparisons


32
100999 503 [5] _−_ 100000 504 [5] = 32325056940257 _>_ 0 _,_ [16384] [511] (R.survivalguards)
4 + 3 _/_ 512 [=] 2051 _[>]_ 64


show that (B.failure) implies 0 _≤_ 1 _−_ _pj_ _≤_ _dj_ .



The function _f_ ( _t_ ) = _e_ _[−][ur][t]_ is decreasing on [0 _, ∞_ ). Thus [�]



The function _f_ ( _t_ ) = _e_ _[−][ur][t]_ is decreasing on [0 _, ∞_ ). Thus [�] _j≥_ 0 _[f]_ [(] _[j]_ [)] _[ ≤]_ _[f]_ [(0) +] �0 _∞_ _f_ ( _t_ ) _dt_ . Substitution _x_ = _ur_ _[t]_,

followed by log _r_ _>_ 1 _/_ 504, gives



_j≥_ 0 _[f]_ [(] _[j]_ [)] _[ ≤]_ _[f]_ [(0) +]



_u_ [3]




- _dj_ _<_ 2 _e_ _[−][u]_


_j≥_ 0




- - 1
1 + 504
_u_ _[−]_ _u_ [1]




[1] [2]

_u_ [2] [+] _u_ [3]



��
_._ (R.survivalsum)



38


Here log(1 + _x_ ) _> x/_ (1 + _x_ ) for _x >_ 0 follows by integration of 1 _/_ (1 + _t_ ). For the integral estimate used in
(R.survivalsum), write




- _∞_


_u_



_e_ _[−][x]_

_x_ _[dx]_ [ =] _[ e][−][u]_




- _∞_


0



_e_ _[−][t]_

_u_ + _t_ _[dt][ ≤]_ _[e][−][u]_



_e_ _[−][t]_




- 1
_u_ _[−]_ _u_ [1]




[1] [2]

_u_ [2] [+] _u_ [3]



_u_ [3]




_._



The pointwise inequality 1 _/_ ( _u_ + _t_ ) _≤_ 1 _/u −_ _t/u_ [2] + _t_ [2] _/u_ [3] holds for _t ≥_ 0; multiplication by _u_ + _t_ leaves the
nonnegative remainder _t_ [3] _/u_ [3] . Integrating 1 _, t, t_ [2] against _e_ _[−][t]_ gives 1 _,_ 1 _,_ 2.


The required numerical comparisons are:



1
_u_ _[−]_ _u_ [1]




[2] [15142976]

_u_ [3] [=] 133432831




[1] [2]

_u_ [2] [+] _u_




[15142976] [227] _e_ _[u]_ _>_ 2920 _._ (R.exponentialguard)

133432831 _[<]_ 2000 _[,]_



For the second use _u_ = 8 _−_ 1 _/_ 64,


16

_e_ [8] _>_               

_k_ =0


and



8 _[k]_



_,_ _e_ _[−]_ [1] _[/]_ [64] _>_ 63 _/_ 64 _,_
23648625



8 [70233453593]

_k_ ! [=] 23648625



63 _·_ 70233453593 _−_ 2920 _·_ 64 _·_ 23648625 = 5252536359 _>_ 0 _._



Consequently

   


2
(1 _−_ _pj_ ) _<_
2920




1 + 504 [227]
2000




= [14551] [1] (R.failurebudget)

365000 _[<]_ 25 _[.]_




= [14551]



_j≥_ 0



For a finite product, [�]



_j<N_ _[p][j]_ _[≥]_ [1] _[−]_ [�]



For a finite product, [�] _j<N_ _[p][j]_ _[≥]_ [1] _[−]_ [�] _j<N_ [(1] _[−]_ _[p][j]_ [), by induction from (1] _[−]_ _[a]_ [)(1] _[−]_ _[b]_ [)] _[ ≥]_ [1] _[−]_ _[a]_ _[−]_ _[b]_ [ for 0] _[ ≤]_ _[a, b][ ≤]_ [1.]

The finite products decrease in [0 _,_ 1], so their limit exists. We have therefore proved



Π = [24]



_pj_ _>_ Π ( _N_ _≥_ 0) _,_




  25 _[,]_




- _pj_ _≥_ Π _._ (R.certificate)


_j≥_ 0



_j<N_



This proves survival from the displayed rational inequalities. The finite reference-moment tables are separate
inputs to the quantitative density formula.


**Complete** **variation** **tail** **and** **earliest** **positive** **startup**


For the canonical score use _C_ 6 from the reference-mixing section. The qualitative alternative (B.coefficientscope)
may replace it throughout this section by _C_, retaining both the order-92 estimate and its scalar size condition.

[�]
A coefficient supplying only order six does not suffice. Define


_Fb_ = 2 [467] _b_ 16 _[b]_ ( _C_ 6 + 1) _,_ _t_ = _⌈_ log2 _Fb⌉,_ _L_ = _⌈_ log2( _t_ + 1) _⌉,_



( _j_ + 1) [3] _z_ _[j]_ _._



_a_ = 2013 100000 [92] _,_ _d_ = 2000 100999 [92] _,_ _λ_ = _a/d,_ _V_ ( _n_ ) = 2 _[t]_ _T_ 3( _n, λ_ ) _,_ _T_ 3( _n, z_ ) =







_j≥n_

(R.variationdata)


Thus _t_ is an integer, _Fb_ _≤_ 2 _[t]_, _t ≥_ 4 _b_ = 2 [27], and _t <_ 2 _[L]_ . The canonical arithmetic specification of _C_ 6 makes _t_
an effective integer; it is not necessary to print its expansion. By (B.tail), for every admissible root _M_ and
every _j_ _≥_ _n_,


_|Zj_ ( _M_ ) _−_ _Zn_ ( _M_ ) _| ≤_ _V_ ( _n_ ) _._ (R.latermarks)


For 0 _< z_ _<_ 1, expanding ( _n_ + 1 + _h_ ) [3] and summing the four absolutely convergent geometric moment series
gives




_[n]_ [ + 1)] _[z]_

+ [3(] _[n]_ [ + 1)] _[z]_ [(1 +] _[ z]_ [)]
(1 _−_ _z_ ) [2] (1 _−_ _z_ ) [3]




[ + 1)] _[z]_ [(1 +] _[ z]_ [)]

+ _[z]_ [(1 + 4] _[z]_ [ +] _[ z]_ [2][)]
(1 _−_ _z_ ) [3] (1 _−_ _z_ ) [4]



(1 _−_ _z_ ) [4]



_T_ 3( _n, z_ ) = _z_ _[n]_




- ( _n_ + 1)3



+ 1)3

+ [3(] _[n]_ [ + 1)][2] _[z]_
1 _−_ _z_ (1 _−_ _z_ ) [2]




_._ (R.exacttail)



The geometric moments follow by differentiating [�] _h≥_ 0 _[z][h]_ [on] [any] [compact] [subinterval] [of] [(0] _[,]_ [ 1),] [or] [directly]

by multiplying their convergent sums by 1 _−_ _z_ . Hence this is an exact rational function at _z_ = _λ_ . Also
_V_ ( _n_ ) _−_ _V_ ( _n_ + 1) = 2 _[t]_ ( _n_ + 1) [3] _λ_ _[n]_ _>_ 0.


39


The rational inequalities (B.ratebounds) give 2 _/_ 5 _< λ <_ 41 _/_ 100. The additional finite integer comparison is


2 [131] 2013 [100] 100000 [9200] _<_ 2000 [100] 100999 [9200] _,_ _λ_ [100] _<_ 2 _[−]_ [131] _._ (R.hundredrate)


If _n ≥_ 16 and 0 _< z_ _≤_ 41 _/_ 100, successive terms of _T_ 3( _n, z_ ) have ratio at most (41 _/_ 100)(18 _/_ 17) [3] _<_ 1 _/_ 2; the
last inequality is 478224 _<_ 491300. Therefore


_T_ 3( _n, z_ ) _<_ 2( _n_ + 1) [3] _z_ _[n]_ _._ (R.tailmajorant)


For the fixed-budget comparison and a finite upper bound on the startup, put _N_ fixed = _⌈_ 100( _t_ +3 _L_ +214) _/_ 131 _⌉_ .
For all integers _t ≥_ 25637,


17 _≤_ _N_ fixed _≤_ (100 _t_ + 300 _L_ + 21530) _/_ 131 _≤_ 4 _t/_ 5 _._ (R.searchguard)


For the upper bound write _k_ = _⌊_ log2 _t⌋≥_ 14, so _L_ = _k_ + 1. It suffices that 1500( _k_ + 1) + 107650 _≤_ 24 2 _[k]_ . At
_k_ = 14 this is 130150 _≤_ 393216; its right increment exceeds its left increment 1500 for every later _k_ . The
ceiling bound and the elementary lower bound on _N_ fixed give the other claims.


The hundred-step comparison applies to every integer exponent: ( _λ_ _[n]_ ) [100] _<_ 2 _[−]_ [131] _[n]_ for _n ≥_ 1. No divisibility
condition on _n_ is present. Since _λ_ _[−]_ [1] _<_ 5 _/_ 2, (R.searchguard) and (R.tailmajorant) imply



_V_ ( _N_ fixed _−_ 1) _<_ 2 _[t]_ [+1] _N_ fixed [3] _[λ][N]_ [fixed] _[−]_ [1]

_<_ 2(4 _/_ 5) [3] (5 _/_ 2) 2 _[t]_ [+3] _[L][−]_ [131] _[N]_ [fixed] _[/]_ [100]

_≤_ (64 _/_ 25)2 _[−]_ [214] _<_ 3 2 _[−]_ [214] _<_ Π _._


Consequently the exact definitions



(R.searchendpoint)



_N_ = min _{n ≥_ 16 : _V_ ( _n_ ) _<_ Π _},_ _P_ = Π _−_ _V_ ( _N_ ) _>_ 0 (R.residual)


make sense, with 16 _≤_ _N_ _≤_ _N_ fixed _−_ 1. Strict monotonicity of _V_ permits rational binary search on this
finite interval. All values below 16 fail the positivity predicate: the tail then contains 17 [3] _λ_ [16] _>_ 17 [3] 2 _[−]_ [32], and
multiplication by 2 _[t]_ already exceeds one. This defines the startup by a finite integer recipe. The exact value
Π = 24 _/_ 25, and then the whole residual _P_, are retained.


For later quantitative comparisons one needs more than _P_ _>_ 0. Let _e_ = _d −_ _a >_ 0, and for any integer _n ≥_ 0
define



�( _n_ + 1) [3] _e_ [3] + 3( _n_ + 1) [2] _ae_ [2] + 3( _n_ + 1) _a_ ( _d_ + _a_ ) _e_ + _a_ ( _d_ [2] + 4 _ad_ + _a_ [2] )



_Un_ = _d_




 - _._



Substitution into (R.exacttail) gives _T_ 3( _n, λ_ ) = _a_ _[n]_ _Un/_ [ _d_ _[n]_ ( _d −_ _a_ ) [4] ]. If _P_ ( _n_ ) = Π _−_ _V_ ( _n_ ) _>_ 0, its numerator
over the common denominator 25 _d_ _[n]_ ( _d −_ _a_ ) [4] is a positive integer. Because _d <_ 2 [11+17] _[·]_ [92] = 2 [1575],


_P_ ( _n_ ) _≥_ [25 _d_ _[n]_ ( _d −_ _a_ ) [4] ] _[−]_ [1] _>_ 2 _[−]_ [1575] _[n][−]_ [6305] _>_ 2 _[−]_ [1575] _[n][−]_ [7324] _._ (R.denominator)


Here 25 _<_ 2 [5] ; the final weaker bound is retained for the startup comparison. No reduced-denominator
calculation or lower bound on the numerical distance to a threshold is assumed. The integer 2 _[t]_ adds no
denominator.


**The** **fixed** **finite** **convergent** **root** **pool**


Write _q_ = _qN_ as in (B.conductor), and let


_H_ = 2 _b_ + 1 _,_ _Sq_ = _{s ∈_ Z : _H_ _≤_ _s < H_ + 3 _[q]_ _,_ 3 ∤ _s},_ _Rs_ = (4 _[s]_ _−_ 1) _/_ 3 _,_ _Kq_ = 2 3 _[q][−]_ [1] _,_ _Bq_ = (2 _/_ 3)2 _[q]_ _._

(R.pool)


40


Here _q_ _≥⌊b/_ 4 _⌋_ = 2 [23] . The reference-transfer section’s root-period lemma proves that _s_ _�→_ _Rs_ mod 3 _[q]_ is a
bijection from _Sq_ onto the unit residues. Thus this is a finite pool of exactly _Kq_ distinct roots. Each is odd
and _Rs_ _≥_ _RH_ = (4 16 _[b]_ _−_ 1) _/_ 3 _>_ 16 _[b]_ _>_ 1. Moreover 3 _Rs_ + 1 = 4 _[s]_, so its next accelerated odd iterate is one,
and its ordinary stopping time is 1 + 2 _s_ . The root pool and its maximum clock are finite and fixed before any
physical counting cutoff.


Set _gs_ = _gN_ ( _Rs_ mod 3 _[q]_ ). By (B.mean), (B.cap), (B.physical), and the reference survival bound,



0 _≤_ _gs_ _≤_ _Bq,_ _ZN_ ( _Rs_ ) = _gs,_






_s∈Sq_



_gs_ = _Kq_




- _pj_ _≥_ _Kq_ Π _._ (R.rootmean)


_j<N_



The unit-relative mean on the right is _pj_, not (2 _/_ 3) _pj_ . The latter is the full-group mean before restricting

[�] [�]
to unit support. This step is an exact finite period, not equidistribution of actual sources.


Define the persistent lower marks by


_zs_ = ( _gs −_ _V_ ( _N_ ))+ _._


They satisfy 0 _≤_ _zs_ _≤_ _Bq_, and since ( _x −_ _y_ )+ _≥_ _x −_ _y_,






_s_



_zs_ _≥_ _KqP,_ _Zj_ ( _Rs_ ) _≥_ _zs_ ( _j_ _≥_ _N,_ _s ∈Sq_ ) _._ (R.persistence)



For the second claim use (R.latermarks) and _Zj_ _≥_ 0. The bound includes the entire future variation tail. No
assumption that every root survives is made.


**Exact** **weighted** **allocation** **and** **discharge** **of** **the** **graft** **input**


For _q_ _≥_ 1 and 0 _≤_ _p ≤_ 1, define







_vs_
_Rs_



: 0 _≤_ _vs_ _≤_ _Bq,_






_s_



_vs_ _≥_ _Kqp_






_W∗_ = _W_ ( _qN_ _, P_ ) _._ (R.score)
 _[,]_



_W_ ( _q, p_ ) = min








 _s∈Sq_



The fixed constant _W∗_ names the score for the chosen construction: _N_ is the earliest stage with positive
guaranteed residual, and the full residual _P_ = Π _−_ _V_ ( _N_ ) is retained. The minimum accounts for the least
favorable allocation of that residual among the specified roots.


The constant _H_ remains fixed. The feasible region is nonempty (take _vs_ = _p_, since _Bq_ _≥_ 4 _/_ 3), compact,
and finite dimensional. The objective is continuous, so the minimum exists. Its coefficients are strictly
positive; a minimizer has total mass exactly _Kqp_, by decreasing some coordinate if necessary. For _p_ _>_ 0,
_W_ ( _q, p_ ) _≥_ _Kqp/_ max _s Rs_ _>_ 0.


For the following evaluation only, relabel the roots in decreasing order as _R_ 1 _> · · · > RKq_ . Write _h_ = _⌊Kqp/Bq⌋_,
_r_ 0 = _Kqp −_ _hBq_ . Since _p ≤_ 1 _< Bq_, _h < Kq_ . Then



_h_ +1 _[.]_ (R.greedy)



_W_ ( _q, p_ ) = _Bq_



_h_



_i_ =1



_R_ _[−]_ [1]



_i_ _[−]_ [1] + _r_ 0 _Rh_ _[−]_ [1]



Indeed, if a smaller root has positive mass and a larger root has spare capacity, moving the minimum of those
two amounts to the larger root strictly decreases the objective. Repeating this exchange proves the displayed
formula, including zero mass, exact cap boundaries, and one partial cap. At fixed _q_, _W_ ( _q, p_ ) is continuous
and strictly increasing in _p_ : between cap boundaries its slope is one of the positive numbers _Kq/Ri_ .


For later comparisons, decreasing the level also has a precise effect on the minimum. At fixed _H_, _q_ _≥_ 2 and
0 _< p ≤_ 1,
_W_ ( _q_ + 1 _, p_ ) _<_ 3 4 _[−]_ [(3] _[q]_ [+1)] _W_ ( _q, p_ ) _._ (R.conductormonotone)


Indeed, allocate mass 3 _p_ to each unit index in the last interval [ _H_ + 2 _·_ 3 _[q]_ _, H_ + 3 _[q]_ [+1] ) of _Sq_ +1. It contains
exactly _Kq_ such indices; the allocation is feasible, since _Bq_ +1 _≥_ 3 and 3 _Kq_ = _Kq_ +1. Its smallest root exceeds


41


4 [3] _[q]_ [+1] times the largest root in _Sq_ : the index gap is at least 3 _[q]_ + 1, and _Rs_ +∆ _>_ 4 [∆] _Rs_ . Compare this feasible
upper bound with _W_ ( _q, p_ ) _≥_ _Kqp/_ max _Sq Rs_ . Iterating gives, for _Q > q_ _≥_ 2,


_W_ ( _q, p_ ) _>_ (4 _/_ 3) _[Q][−][q]_ 2 [3] _[Q][−]_ [3] _[q]_ _W_ ( _Q, p_ ) _._ (R.conductorgain)


This comparison uses the exact cap and minimum-allocation definition, rather than assuming that a smaller
root pool automatically helps.


By (R.persistence), the actual lower vector ( _zs_ ) is feasible in (R.score). Thus



0 _< W∗_ _≤_ 

_s∈Sq_



_zs_
_Rs_



_,_ _Zj_ ( _Rs_ ) _≥_ _zs_ ( _j_ _≥_ _N_ ) _._ (R.graftinput)



This is precisely (G.marks), with one fixed finite root pool, one fixed startup, and the same explicit score _W∗_ .
The score is a lower certificate obtained by minimum allocation; it is not the unknown actual weighted sum of
the marks and need not equal that sum.


The fixed-pool graft theorem (G.pool) supplies the input to (N.sourcefamily) with ordinary clock
(10431 _/_ 1000) log _x_ . Its parameterized version (N.paramgraft)–(N.everyclock) supplies, for every fixed _c > c_ 0,

the same score, aggregate source-weight bound and coverage at every large real scale with clock _c_ log _x_ . The
order is: canonical constants, certificate, startup, pool and score; then _c_, a positive terminal ratio, a positive
graft tolerance and one finite splice; finally every sufficiently large cutoff. No root or seed precision is selected
afresh as a function of that cutoff. The terminal stage and level may vary along the fixed graft schedule, as in
(N.sourcefamily).


**General** **residue-complete** **blocks** **and** **their** **common** **score**


Let _F_ be a nonempty finite collection of disjoint root blocks. Fix _q_ _≥_ 2. Each block has one odd root
_Mi_ ( _r_ ) _≥_ 16 _[b]_ in every unit residue _r_ mod 3 _[q]_ . Put






_r_



1
_V_ ( _q, p_ ) = _{v_ : 0 _≤_ _vr_ _≤_ _Bq,_
_Mi_ ( _r_ ) _[,]_



_Uq_ = (Z _/_ 3 _[q]_ Z) _[×]_ _,_ _AF_ ( _r_ ) =






_i_



_vr_ _≥_ _Kqp},_



_vr_
(R.jointscore)
_Mi_ ( _r_ ) _[.]_



_WF_ [joint] ( _q, p_ ) = min

_v∈V_ ( _q,p_ )






_r_



_vrAF_ ( _r_ ) _,_ _Wi_ ( _q, p_ ) = min
_v∈V_ ( _q,p_ )






_r_



Here 0 _< p ≤_ 1; at _p_ = 0 every score is zero. Each minimum exists, is positive and is rational for rational _p_ .


For the persistent-mark application, specialize to the selected startup _N_ and put


_q_ = _qN_ _,_ _p_ = _P._ (R.markapplication)


Retain the corresponding _Bq, Kq_ . Then _zr_ = ( _gN_ ( _r_ ) _−_ _V_ ( _N_ ))+ is feasible by the mean, capacity and full
variation bounds (B.mean), (B.cap) and (R.latermarks), as in (R.persistence). Thus the joint score is an
available persistent score whenever the union has the required counting and target-path properties. The finite
allocation statements below remain valid for every _q_ _≥_ 2 and 0 _≤_ _p ≤_ 1.


**Proposition** **8.1** **(shared** **allocation** **and** **coverage).**



_WF_ [joint] ( _q, p_ ) _≥_






_i_



_Wi_ ( _q, p_ ) _,_ (R.jointdominance)



with equality exactly when all block objectives have a common minimizing residue allocation. In particular



_AF_ ( _r_ ) _≥_ _aF_ = _⇒_ _WF_ [joint]
_r_



min



_F_ ( _q, p_ ) _≥_ _Kqp aF_ _._ (R.coverage)



_Proof._ The feasible set is nonempty and compact. Since every cost is positive, a minimizer uses total mass

exactly _Kqp_ . The exchange argument of (R.greedy) fills the smallest costs first and proves rationality. All
blocks use one common residue vector. For every feasible vector each summand is at least its separate minimum;
equality in their sum requires equality in every summand. The coverage bound follows by multiplying its
coefficient bound by the total mass. 

42


**Lemma** **8.2** **(affine** **block** **comparison).** Suppose a block uses the baseline indices _Sq_, is residue-complete,
and has

_Ms_ = _αRs_ + _[α][ −]_ [1] _,_ 0 _< α <_ 1 _._ _WM_ ( _q, p_ ) _> α_ _[−]_ [1] _W_ ( _q, p_ ) ( _p >_ 0) _._ (R.blockcomparison)

3


Indeed _Ms_ _< αRs_ pointwise. Evaluate the strict reciprocal inequality at a minimizer for this block; at least
one coordinate has positive mass. The baseline-root objective of that vector is at least _W_ ( _q, p_ ). This argument
uses the common cap and total mass and does not assume invariance of _gN_ under the residue permutation.
A proved upper coefficient _α ≤_ _β_ _<_ 1 gives the weaker factor _β_ _[−]_ [1] . These finite comparisons will be used in
Appendix C.


**Quantitative** **score** **bounds** **and** **the** **fixed-recipe** **optimum**

For _p >_ 0, every root in _Sq_ is less than 4 _[H]_ [+3] _[q]_ _/_ 12. Hence the required total mass gives


_W_ ( _q, p_ ) _>_ 8 _p_ 3 _[q]_ 4 _[−]_ [(] _[H]_ [+3] _[q]_ [)] _._ (R.scorelower)


For _q_ _≥_ 3 and 0 _<_ _p_ _≤_ 1, the upper half-period of indices _H_ + (3 _[q]_ + 1) _/_ 2 _≤_ _s_ _<_ _H_ + 3 _[q]_ contains at least
3 _[q][−]_ [1] _−_ 1 indices not divisible by three. This follows either by counting residues modulo three in that interval
or by deleting at most one excess multiple of three from its two-thirds proportion. Its total capacity is at
least (3 _[q][−]_ [1] _−_ 1)(2 _/_ 3)2 _[q]_ _≥_ 2 3 _[q][−]_ [1] = _Kq_ : (1 _−_ 3 [1] _[−][q]_ )2 _[q]_ _≥_ 3 already holds at three and increases. Every root
there exceeds 2 [3] _[q]_, because _H_ _≥_ 1 and 2 _s ≥_ 2 _H_ + 3 _[q]_ + 1. A feasible allocation supported there proves


_W_ ( _q, p_ ) _≤_ 3 _[q]_ 2 _[−]_ [3] _[q]_ _._ (R.scoreupper)


For _p_ = 0 this bound follows from _W_ ( _q,_ 0) = 0. The bound concerns the minimum, not every feasible vector.
The right side decreases for integer _q_ _≥_ 1, as its successive ratio is 3 2 _[−]_ [2] _[·]_ [3] _[q]_ _<_ 1. At the actual _q_ _≥_ 2 [23] _>_ 18,
use 3 _[q]_ _<_ 2 [2] _[q]_ and 3 [18] _−_ 36 = 387420453 to obtain


0 _< W∗_ _<_ 2 _[−]_ [134217727] _<_ 2 _[−]_ [4096] _._ (R.scoredomain)


This supplies the small-score domain of the fractional-moment density comparison without evaluating the
score or using an empirical estimate.


It is also useful to retain why this particular startup is optimal within the fixed certificate and rounded
one-rate majorant. For the level _q_ ( _n_ ) = _qn_,


_q_ ( _n_ ) _≥_ _bn,_ _H_ _≤_ 8 _q_ ( _n_ ) + 7 _,_ _q_ ( _n_ + 1) _≥_ _q_ ( _n_ ) + 1 _._ (R.conductorguards)


The first follows by retaining _bj_ _≥_ _b_ in its sum, the second from _q_ ( _n_ ) _≥⌊b/_ 4 _⌋_, and the third from the
new positive summand and nondecreasing terminal quarter. Fix any later _n_ _>_ _N_ and any 0 _<_ _p_ _≤_ 1, and
put _q_ = _qN_ . By (R.scoreupper) and its monotonicity, the later score is at most 3 _[q]_ [+1] 2 _[−]_ [3] _[q]_ [+1] . Combining
(R.scorelower), (R.denominator) at _N_, and (R.conductorguards), gives



log2



_W∗_

[+ 3] _[ −]_ [log][2][ 3] _[ −]_ [1575] _[N]_ _[−]_ [7324]
_W_ ( _q_ ( _n_ ) _, p_ ) _[>]_ [ 3] _[q][ −]_ [2] _[H]_

_>_ 3 _[q]_ _−_ 17 _q −_ 7337 _≥_ 12193 _._



(R.startupoptimum)



Here 1575 _N_ _≤_ _q_ since _b >_ 1575. The last function equals 12193 at _q_ = 9 and has positive successive increments
2 3 _[q]_ _−_ 17; all actual levels exceed nine. Earlier startups leave no positive guaranteed budget under this
same majorant. At _N_, (R.residual) is the largest budget it allows, and fixed-level score monotonicity shows
that no smaller budget improves the score. Every later startup loses even if allowed budget one. Thus the
selected startup and its full residual uniquely optimize this minimum-score recipe. This does not optimize
the underlying variation coefficient, reference family, actual marks, or alternative root pools. The rational
residual condition and large-level condition are essential: an arbitrary tiny real budget in an earlier small pool
need not beat a later pool.


The coefficient dependence of the startup, residual, and root score is proved in Appendix B.


43


**The** **score** **used** **in** **counting**


The fixed-depth survival proof, complete variation bound and earliest positive allocation provide the score used
below. They use the affine transfer, root-period, capacity and finite-graft estimates proved in the preceding
sections. Appendix A compares this score with the central first-crossing benchmark.


The reproducibility archive contains the rational survival and rate checks. The all-stage estimates use the
primitive coefficient (M.canonicalC); (B.coefficientscope) gives the variant with a general mixing coefficient.
We next estimate the reference moments used to convert the score into an ordinary counting bound.


**9.** **Reference** **moments** **and** **their** **finite** **certificates**


We now bound the concentration of the reference fan by its maximum, variance, and average power of order
3 _/_ 2. The counting section will use these three bounds to turn a guaranteed marked sum into a lower bound
on total source weight. All moments concern the auxiliary law (T.law). A product inequality propagates finite
moment bounds to every level, so finite certificates suffice for the estimates used at arbitrarily large moduli.


**Orientation** **and** **a** **conditional** **affine** **mixture**


Let _Ta_ ( _x_ ) = (3 _x_ + 1) _/_ 2 _[a]_, interpreted in the appropriate ternary ring. The composition _Tan · · · Ta_ 1(0) is



_n_



_i_ =1



3 _[n][−][i]_ 2 _[−]_ [(] _[a][i]_ [+] _[···]_ [+] _[a][n]_ [)] _._



Reversing a finite iid word turns this into the offset sum in (T.law), without changing its probability 2 _[−]_ [�] _ai_ .

Thus the forward random affine construction and the inverse-prefix construction have the same law at every
level. The physical histories retain the orientation fixed in (W.inverse).


For _p ≥_ 1 put



_Mp_ ( _n_ ) = _⟨fn_ _[p]_



(F.norms)
_Gn_ _[f][n][.]_



_n_ _[⟩][n][,]_ _An_ = max



All averages in this section are over the full group, including zero and the nonunits. We have _M_ 1( _n_ ) = 1,
_Mp_ (0) = _A_ 0 = 1.


**Theorem** **9.1** **(moment** **inheritance).** For integers _u, v_ _≥_ 0 and real _p ≥_ 1,


_Mp_ ( _u_ + _v_ ) _≤_ _Mp_ ( _u_ ) _Mp_ ( _v_ ) _,_ _Au_ + _v_ _≤_ _AuAv._ (F.inheritance)


_Proof._ Zero-length blocks give equality. Otherwise condition on the last _v_ forward valuations, a word _w_ with

probability _θw_ . Its affine action is _bw_ + 3 _[v]_ _cwx_, where _cw_ is a ternary unit. For _y_ _∈_ _Gv_, write the lifts as
_y_ + 3 _[v]_ _z_, _z_ _∈_ _Gu_ . For each word with _bw_ _≡_ _y_ (mod 3 _[v]_ ), the equation for the final residue determines the
preceding residue as an affine permutation _x_ = _ψw_ ( _z_ ) of _Gu_ . Independence of the two reference blocks gives
the exact identity



_fu_ + _v_ ( _y_ + 3 _[v]_ _z_ ) = 3 _[v]_ 

_w_ : _bw≡y_ (3 _[v]_ )



_θwfu_ ( _ψw_ ( _z_ )) _._ (F.mixture)



The nonnegative coefficients sum to _fv_ ( _y_ ). If this sum vanishes, the whole fiber vanishes. Otherwise divide
by it and apply Jensen’s inequality to the probability mixture. Every _ψw_ preserves the full average, so
averaging first over _z_ and then over _y_ gives the first assertion. Bounding each _fu_ by _Au_ instead gives
_fu_ + _v_ ( _y_ + 3 _[v]_ _z_ ) _≤_ _Aufv_ ( _y_ ), proving the second. Countably many words cause no problem: the functions on
each finite group are bounded, and the coefficients have finite sum; Jensen follows by truncation and one
remainder atom, or directly for a countable probability distribution. 

For a probability law on a finite group, its collision probability is the sum of the squared point probabilities:
this is the chance that two independent samples agree. In particular the normalized collision energy is
_M_ 2( _n_ ) = 3 _[n]_ [ �] _y_ _[µ][n]_ [(] _[y]_ [)][2][,] [and] [is] [submultiplicative.] [General] _[p]_ [matters:] [interpolation] [between] [the] [maximum] [and]

this second moment does not supply the smaller direct _p_ = 3 _/_ 2 table below.


The general convex-order inequality and the divergence consequences of moment inheritance are collected in
Appendix D. The moment inequality above is all that is needed for the finite certificates and their propagation
below.


44


**The** **whole** **affine** **fan** **and** **the** **exact** **coset** **split**


Conditioning on the last forward valuation gives



_fn_ +1( _y_ ) = 3




 

_a≥_ 1
2 _[a]_ _y≡_ 1 (3)



2 _[−][a]_ _fn_ ((2 _[a]_ _y −_ 1) _/_ 3 mod 3 _[n]_ ) _._ (F.transfer)



The divisibility condition and the modulus 3 _[n]_ [+1] on _y_ make the argument well defined. Define



_Fj_ ( _x_ ) = 4 _[j]_ _x_ + (4 _[j]_ _−_ 1) _/_ 3 _,_ _Hm_ ( _x_ ) =






_j≥_ 0



4 _[−][j]_ _ρm_ ( _Fj_ ( _x_ )) _,_ _ϕm_ ( _x_ ) = (3 _x_ + 1) _/_ 2 (mod 3 _[m]_ [+1] ) _._ (F.fan)



Every _Fj_ permutes _Gm_ ; the series converges absolutely. The map _ϕm_ : _Gm_ _→_ _Gm_ +1 is a bijection onto the
2 (mod 3) coset: equality of its values is equivalent to equality of its inputs modulo 3 _[m]_ . At its image the
allowed exponents in (F.transfer) are _a_ = 2 _j_ + 1, with predecessor _Fj_ ( _x_ ). Therefore


_Hm_ ( _x_ ) = [4] (F.fanidentity)

9 _[f][m]_ [+1][(] _[ϕ][m]_ [(] _[x]_ [))] _[.]_


If _y_ _≡_ 1 (mod 3), shifting its even admissible exponents down by one proves _fn_ (2 _y_ ) = 2 _fn_ ( _y_ ) for _n ≥_ 1. The
nonunit coset is zero. Since multiplication by two bijects the two unit cosets, the _p_ -power sums on them have
ratio 1 : 2 _[p]_ . Consequently



_m_ _[p]_ _[⟩][m]_ [=] [3(8] _[/]_ [9)] _[p]_



_⟨H_ [2]
9 [=:] _[ µ,]_



_m_ [2] _[⟩][m]_ [=] [64]



_⟨H_ _[p]_




[3(8] _[/]_ [9)] _⟨Hm⟩m_ = [8]

1 + 2 _[p]_ _[M][p]_ [(] _[m]_ [ + 1)] _[,]_ 9



(F.fanmoments)
135 _[M]_ [2][(] _[m]_ [ + 1)] _[.]_



These constants use full-group averages, not unit-relative ones. The maximum likewise lies in the 2-coset,
since every value on the 1-coset is doubled on its image. Thus


_∥Hm∥∞_ = [4] (F.fanmax)

9 _[A][m]_ [+1] _[.]_


The word with all _m_ + 1 valuations equal to one has probability 2 _[−]_ [(] _[m]_ [+1)] and endpoint _−_ 1 (mod 3 _[m]_ [+1] ). Since
_ϕm_ ( _−_ 1) = _−_ 1, it also proves the coherent lower bound


_Hm_ ( _−_ 1) _≥_ [2] (F.spike)

3 [(3] _[/]_ [2)] _[m][.]_


This all-depth family rules out a polynomial fan maximum. It does not rule out a polynomial collision or
fractional moment, because its support occupies a decreasing fraction of the residue group.


**The** **finite** **inequalities** **used** **by** **the** **density** **recipe**


The finite certificate consists precisely of


_Ad_ _≤_ _ad_ (0 _≤_ _d ≤_ 16) _,_ _M_ 2( _d_ ) _≤_ _ed_ (0 _≤_ _d ≤_ 16) _,_ _M_ 3 _/_ 2( _d_ ) _≤_ _bd_ (0 _≤_ _d ≤_ 16) _,_ (F.finitetarget)


with the following rational values. The first three maximum and collision values are exact; the subsequent
comparisons may be proved strictly.


_d_ _ad_ _ed_ _bd_


0 1 1 1
1 2 5/3 1276143/1000000
2 22/7 15/7 711317/500000
3 24/5 521/200 769803/500000
4 73/10 3069/1000 32779/20000
5 11 707/200 862279/500000
6 17 4001/1000 449901/250000
7 25 2233/500 116627/62500
8 38 1233/250 962777/500000
9 57 5399/1000 1979303/1000000
10 85 2933/500 253519/125000


45


_d_ _ad_ _ed_ _bd_


11 127 3167/500 259093/125000
12 948/5 6803/1000 422721/200000
13 1896/5 7273/1000 134447/62500
14 20856/35 7743/1000 109287/50000
15 3201/5 4107/500 2217669/1000000
16 4802/5 1737/200 561799/250000



The horizons fix the finite work needed by this recipe. Depth sixteen supplies the retained second-moment block
rate _e_ [1] _[/]_ [16] ; depth twelve supplies the direct fractional rate _b_ [1] _[/]_ [6] [and] [the] [rational] [inequality] _[b]_ [2] _[<]_ [ (57] _[/]_ [50)][12][,]




[1] 16 _[/]_ [16] ; depth twelve supplies the direct fractional rate _b_ [1] 12 _[/]_ [6]



rate _e_ 16 ; depth twelve supplies the direct fractional rate _b_ 12 [and] [the] [rational] [inequality] _[b]_ [2] 12 _[<]_ [ (57] _[/]_ [50)][12][,]

together with its remainder bounds. The latter rate is smaller, so the comparison compensates for the
fractional branch’s extra residual-mass power. The quantitative comparison (Q.paid) checks this on its stated
small-score range. These are sufficient certificate choices, not minimal depths for a rate advantage: already
_b_ [32] _[< e]_ [11][.] [The] [twelve-step] [fractional] [formula] [is] [retained] [as] [a] [named] [benchmark.] [The] [sixteen-step] [certificate]



_b_ [32] 11 _[< e]_ 16 [11][.] [The] [twelve-step] [fractional] [formula] [is] [retained] [as] [a] [named] [benchmark.] [The] [sixteen-step] [certificate]

gives the smaller propagated denominator rate



_b_ [1] 16 _[/]_ [8] [= 1] _[.]_ [10650942918] _[ . . . < b]_ 12 [1] _[/]_ [6] [= 1] _[.]_ [13284538025] _[ . . . .]_ (F.sixteenrate)



These are rates of certified ceilings, not assertions about the true asymptotic moments. Section 11 compares
the complete optimized formulas.


Here is a complete specification of the finite verification and why it is an upper-bound certificate. Let _S_ = 2 _[t]_,
and suppose the nonnegative integer array _z_ bounds _Sfd−_ 1 entrywise. Positivity of (F.transfer) allows its
input to be replaced by _z_ . All divisions below round upward.


In the cyclic algorithm the powers of two enumerate the units modulo 3 _[d]_ in a cycle of length _ℓ_ = 2 _·_ 3 _[d][−]_ [1] .
Indeed, the valuation formula proved for (T.law)’s root period gives order 3 _[d][−]_ [1] for four and hence order
2 _·_ 3 _[d][−]_ [1] for two. Write _yi_ = 2 _[i]_ mod 3 _[d]_, and put _g_ ( _i_ ) = _z_ ( _yi−_ 1) _/_ 3 on the 1-coset and zero otherwise. The infinite
sum



_h_ ( _i_ ) =






_a≥_ 1



2 _[−][a]_ _g_ ( _i_ + _a_ ) = [1] 2 [(] _[g]_ [(] _[i]_ [ + 1) +] _[ h]_ [(] _[i]_ [ + 1))] (F.cyclic)



is periodic. Its first _T_ terms at zero plus (max _z_ )2 _[−][T]_ bound _h_ (0). Starting with that upward-rounded bound,
iterate (F.cyclic) backwards at _i_ = _ℓ_ _−_ 1 _, . . .,_ 1. Induction gives an upper bound at every index; no approximate
fixed-point solve is used. Assign 3 _h_ ( _i_ ) to the unit _yi_, and zero to the nonunits. The code checks the whole
cycle and uniqueness explicitly.


The separate direct algorithm evaluates every unit independently. Let _e_ = 1 on the 2-coset and _e_ = 2 on the
1-coset, and _x_ 0 = (2 _[e]_ _y −_ 1) _/_ 3 mod 3 _[d][−]_ [1], _xj_ +1 = 4 _xj_ + 1. For _J_ terms put _A_ = [�] _j_ _[J]_ =0 _[−]_ [1] [4] _[J][−]_ [1] _[−][j][z][x]_ _j_ [.] [The] [exact]
positive infinite parity sum is bounded by

3 _A_ + max _z_
_._ (F.direct)
2 _[e]_ [+2] _[J][−]_ [2]

To verify the tail, multiply 3 _·_ 2 _[−][e]_ [ �] _j≥J_ [4] _[−][j]_ [ max] _[ z]_ [by] [the] [displayed] [denominator;] [the] [product] [is] [exactly][ max] _[ z]_ [.]

This proves both tail and normalization before rounding.


For the depth-sixteen maximum and collision table, use _t_ = 48, _T_ = 96, _J_ = 16, seeding both algorithms with
upward rounding of the exact depth-two vector


_f_ 2 = (0 _,_ 8 _/_ 7 _,_ 16 _/_ 7 _,_ 0 _,_ 11 _/_ 7 _,_ 4 _/_ 7 _,_ 0 _,_ 2 _/_ 7 _,_ 22 _/_ 7) _._ (F.exacttwo)


Compute max _z/S_ and [�] _zy_ [2] _[/]_ [(3] _[d][S]_ [2][)] [at] [every] [depth] [through] [sixteen.] [Checked] [unsigned] [64-bit] [arrays] [store]

the entries; all transfer, energy and comparison arithmetic uses unbounded integers. Every array assignment
rejects overflow. The largest group has 3 [16] = 43 _,_ 046 _,_ 721 entries; no residue class is sampled.


For the fractional rows through twelve, both algorithms also run with _t_ = 128, _T_ = 168, _J_ = 32, starting from
_f_ 0 = 1. For any even _t_ and upper vector _z_ _≥_ 2 _[t]_ _fd_,







_M_ 3 _/_ 2( _d_ ) _≤_



_y_ _[z][y][⌈√][z][y]_ ~~_[⌉]_~~



_._ (F.sqrtcertificate)
3 _[d]_ 2 [3] _[t/]_ [2]



The ceiling square root is found by integer square root and a perfect-square test. Thus no floating approximation
of a fractional power decides a table inequality. Positive partial sums rounded downward supply independent


46


lower controls. The cyclic _t_ = 48, _T_ = 96 arrays give the additional fractional rows through sixteen by the
same inequality, now with denominator 3 _[d]_ 2 [72] . The final full-group computation gives

_M_ 3 _/_ 2(16) _≤_ 203282392447840896882957090816 [456815260910074290115278246270] _[<]_ [561799] 250000 [= 2] _[.]_ [247196] _[.]_ (F.sixteencertificate)


The denominator is exactly 3 [16] 2 [72] . This calculation uses all 43 _,_ 046 _,_ 721 residues, checked unsigned 64-bit
storage, and unbounded integers for arithmetic and the square-root sum. It requires no second full direct
fractional run through sixteen.


As a calibration, an exact rational parity sum through a full period 3 _[d][−]_ [1] computes every entry through depth
five; its denominator contains 4 [3] _[d][−]_ [1] _−_ 1. It checks (F.exacttwo), full means, coset ratios, projection and the fan
identities against both upper algorithms. The implementations and complete certificate records are supplied
in the reproducibility archive. The product inequality (F.inheritance) extends the finite table bounds to all
levels.


**All-level** **moment** **bounds**


For _n_ = 16 _s_ + _r_, 0 _≤_ _r_ _<_ 16, and separately _n_ = 12 _t_ + _j_, 0 _≤_ _j_ _<_ 12, define



_Dn_ = _e_ _[s]_




_[s]_ 16 _[e][r][,]_ _Dn_ [(3] _[/]_ [2)]



_n_ [(3] _[/]_ [2)] = _b_ _[t]_



12 _[b][j][.]_ (F.blockceilings)



Also define a finite dynamic minimum recursively by


_A_ �0 = 1 _,_ _A_           - _n_ = 1 _≤j≤_ minmin( _n,_ 16) _[a][j][A]_ [�] _[n][−][j][.]_ (F.dynamic)


The inheritance theorem and induction prove _M_ 2( _n_ ) _≤_ _Dn_, _M_ 3 _/_ 2( _n_ ) _≤_ _Dn_ [(3] _[/]_ [2)], and _An_ _≤_ _A_ [�] _n_ . Each term in

the minimum is a valid upper bound; minimizing never relies on mutually compatible extremizers.


Put _βs_ = 31 _/_ 20, _βf_ = 57 _/_ 50. Exact rational comparisons of the finite table give



_s_ [12] _[,]_ _ar_ _≤_ 2 _βs_ _[r][−]_ [1]



_a_ 12 _< βs_ [12]



_s_ _[r][−]_ [1] (0 _≤_ _r_ _<_ 12 _,_ _r_ = 2) _,_ _a_ 12 _a_ 2 _<_ 2 _βs_ [13]



_s_ _[,]_ (F.supgates)




[2] 12 _[< β]_ _f_ [12] _[,]_ _b_ [2] _r_



_b_ [2]




[2] _r_ _[≤]_ [4] _[β]_ _f_ _[r]_



_f_ [(0] _[ ≤]_ _[r]_ _[<]_ [ 12)] _[.]_ (F.fracgates)



For _n_ = _m_ + 1 _≥_ 3, write _n_ = 12 _s_ + _r_ . Unless _r_ = 2, (F.supgates) gives _An_ _≤_ 2 _βs_ _[n][−]_ [1]



For _n_ = _m_ + 1 _≥_ 3, write _n_ = 12 _s_ + _r_ . Unless _r_ = 2, (F.supgates) gives _An_ _≤_ 2 _βs_ . In the exceptional case

_s ≥_ 1; use _a_ _[s][−]_ [1][(] _[a]_ [12] _[a]_ [2][)] [instead.] [Consequently] [the] [following] [ceilings] [are] [valid] [for] [every] _[m][ ≥]_ [2:]



12 [(] _[a]_ [12] _[a]_ [2][)] [instead.] [Consequently] [the] [following] [ceilings] [are] [valid] [for] [every] _[m][ ≥]_ [2:]



_Sm_ = min _{_ (8 _/_ 9) _βs_ _[m][,]_ [ (4] _[/]_ [9)] _[A]_ [ �] _[m]_ [+1] _[}][,]_ _∥Hm∥∞_ _≤_ _Sm,_

_Vm_ = (64 _/_ 135) _Dm_ +1 _−_ _µ_ [2] _,_ _⟨_ ( _Hm −_ _µ_ ) [2] _⟩m_ _≤_ _Vm,_



(F.ceilings)



_Bm_ = [3(8] _[/]_ [9)][3] _[/]_ [2]



_m_ _[⟩][m]_ _[≤B][m][.]_



1 + 2 [3] _[/]_ [2] _[D]_ _m_ [(3] +1 _[/]_ [2)] _[,]_ _⟨Hm_ [3] _[/]_ [2]



The variance ceiling is positive: _Dn_ _≥_ 521 _/_ 200 _>_ 5 _/_ 3 for 3 _≤_ _n <_ 16, and _Dn_ _≥_ 1737 _/_ 200 for _n ≥_ 16. The
supremum envelope’s restriction _m ≥_ 2 matters: _∥H_ 1 _∥∞_ = 88 _/_ 63 _>_ (8 _/_ 9) _βs_ .



_√_



The prefactor in _Bm_ is less than one: its square is (512 _/_ 81) _/_ (9 + 4



The prefactor in _Bm_ is less than one: its square is (512 _/_ 81) _/_ (9 + 4 2) _<_ 1. Together with (F.fracgates) and

4 _βf_ _<_ 5, this yields the useful but weaker comparison bound



_m_ [2] _[≤]_ [5] _[β]_ _f_ _[m]_



_B_ [2]



_f_ _[.]_ (F.fracsimple)



The density formula uses the exact table expression (F.ceilings), not (F.fracsimple). Jensen and the exact
mean also give _Bm_ [2] _[≥]_ _[µ]_ [3][;] [this] [will] [check] [the] [radial] [counting] [domain.]


For the sixteen-step fractional bound set



16 [(3] _[/]_ _,n_ [2)] [=] _[ b]_ 16 _[⌊][n/]_ [16] _[⌋]_ _bn_ mod 16 _,_ _B_ 16 _,m_ = [3(8] _[/]_ [9)][3] _[/]_ [2]

[3] _[/]_ [2]



_D_ [(3] _[/]_ [2)]



1 + 2 [3] _[/]_ [2] _[D]_ 16 [(3] _[/]_ _,m_ [2)] +1 _[,]_ _Bm_ [best]



_m_ = min _{Bm, B_ 16 _,m}._ (F.sixteenceiling)



Inheritance and the same fan identity prove that each is a valid 3 _/_ 2-moment ceiling. In particular _Bm_ [best] _≥_ _µ_ [3] _[/]_ [2] .

Both fractional ceilings are retained: their minimum is valid without requiring compatible extremizers.


**Use** **of** **the** **moment** **estimates**


The finite maximum, second-moment and direct fractional-moment tables supply the capacity inputs used
by the density formulas. The two transfer implementations use distinct recurrences with the same reference
law and rational table targets. The product inequality extends these finite bounds to every level. The next
section applies them to actual source weights and logarithmic-time convergence.


47


**10.** **Actual-weight** **capacity** **and** **lower** **natural** **density**


The parameterized construction supplies integer trajectories reaching one at every fixed clock above the
reference ratio, with the same root score (R.score). We now count their distinct starting integers. The
aggregate source-weight bound controls weighted sums in residue classes. An elementary maximum estimate
already gives a common positive density; the certified moment bounds refine it quantitatively. We count each
odd source together with its even multiples, using the actual source weights throughout.


**Counting** **notation**


The following lookup collects the quantities already defined in the proof.


Proof stage Symbols and meanings Definition



Integer trajectories _w, d, A, Cw, ωw_ : inverse word,
length, total valuation, affine
offset and slope weight

Reference distribution _Gq, µq, fq, ρq_ : residue group,
probability law, density relative to
the uniform measure, and its
scaled version

Approximation _ϵm, C_ 6: uniform error bound from
level _m_ to finer levels, and its
fixed coefficient

Positive root mass Π _, V_ ( _N_ ) _, P_ : guaranteed reference
survival, total future variation
bound, and their positive
difference

Root family _Rs, W∗_ : known convergent roots
and a lower bound for their
reciprocal-root weighted marked
mass

Sources and reference factors _ax, Hm_ : aggregate weight at
integer _x_, and the weighted
reference fan

Moment bounds _Sm, Vm, Bm_ : upper bounds for the
fan maximum, variance, and
average 3 _/_ 2-power

Fractional refinement _B_ 16 _,m, Bm_ [best] : sixteen-step ceiling

and the smaller fractional ceiling

Density conversion _D_ ( _u_ ): lower-density bound from
an all-scale harmonic mass _u_



(W.inverse), (W.offset),
(W.charge)


(T.law)


(M.constants), (M.envelope)


(R.certificate), (R.residual)


(R.pool), (R.score)


(N.fan), (N.everyclock)


(F.ceilings)


(F.sixteenceiling)


(I.conversion), (D.radial)



The variance bound _Vm_ is distinct from the seed variation bound _V_ ( _N_ ). In this section _U_ denotes total source
weight, not the odd accelerated map, and _T_ denotes a residue-capacity coefficient.


Fix an arbitrary _c > c_ 0 = 3 _/_ log(4 _/_ 3) throughout this section, and write


_Gc_ = _{x ∈_ N _>_ 0 : _τ_ 1( _x_ ) _≤_ _c_ log _x},_ _µ_ = 8 _/_ 9 _,_ _L_ = 2 log 2 _,_ _κ_ = 16 log 2 _/_ 9 _._ (D.constants)


The counting density is lower natural density, _d_ ( _Gc_ ) = lim inf _Y →∞_ #( _Gc ∩_ [1 _, Y_ ]) _/Y_ . The clock is ordinary
unaccelerated Collatz time, and logarithms are natural unless marked log2.


**Harmonic** **sum** **bound** **for** **the** **source** **weights**


Fix an odd integer modulus _Q_, a real _X_ _>_ 0, a radius _R_ _>_ 1, and a finite set of positive odd integers in

[ _X, RX_ ) carrying weights 0 _≤_ _ax_ _≤_ 1 _/x_ . Put _U_ = [�] _x_ _[a][x]_ [and] _[w][r]_ [=] [�] _x≡r_ ( _Q_ ) _[a][x]_ [.] [Odd] [representatives] [of]



_x_ _[a][x]_ [and] _[w][r]_ [=] [�]




[ _X, RX_ ) carrying weights 0 _≤_ _ax_ _≤_ 1 _/x_ . Put _U_ = [�] _x_ _[a][x]_ [and] _[w][r]_ [=] [�] _x≡r_ ( _Q_ ) _[a][x]_ [.] [Odd] [representatives] [of]

one residue class modulo _Q_ have spacing 2 _Q_ . The monotonicity of 1 _/t_ and comparison of all but the first
summand with their preceding intervals give



2 _Q_ _[.]_




 

_X≤x<RX_
_x_ odd _,_ _x≡r_ ( _Q_ )



1
_x_ _[≤]_ _X_ [1]




[1] [log] _[ R]_

_X_ [+] 2 _Q_



48


Equivalently, with



_TX,Q,R_ = _Q/X_ + [1] 2 [log] _[ R,]_ 0 _≤_ _wr_ _≤_ _TX,Q,R/Q,_ (D.residuecap)



every nonnegative residue test _ψ_ satisfies


      - _axψ_ ( _x_ ) _≤_ _TX,Q,R⟨ψ⟩Q._ (D.harmonic)


_x_



Here _⟨·⟩Q_ is the full average modulo _Q_, namely _⟨ψ⟩Q_ = _Q_ _[−]_ [1][ �] _r_ mod _Q_ _[ψ]_ [(] _[r]_ [).] [In this local notation the subscript]

is the modulus itself; elsewhere _⟨·⟩m_ averages modulo 3 _[m]_ . The proof bounds a weighted subset by an ambient
sum; it does not infer its empirical distribution from a reference law.


Apply this to the source family produced in the terminal-source section. In addition to (N.everyclock), its
construction gives the actual radius _RX_ = _Rb_ ( _X_ ) = 16 _/_ (1 _−_ 8 _[−][b]_ [(] _[X]_ [)] ) _→_ 16, by (N.selector) and (N.scales),
uniformly in the common cutoff intervals. The source set is contained in [ _X, RX_ _X_ ), before it is enlarged to
any prescribed [ _X,_ Λ _X_ ), Λ _>_ 16. For fixed coarse _m ≥_ 2, the terminal level _k_ = _k_ ( _X_ ) eventually exceeds _m_,
and 3 _[k]_ _/X_ _→_ 0.


Every _Fj_ in (F.fan) permutes _Gk_ . The mixing estimate (T.mix) for _f_ and the normalization _ρ_ = (2 _/_ 3) _f_ yield


_⟨|Hk −_ _Hm ◦_ _πk,m|⟩k_ _≤_ [8] (D.fandiscrepancy)

9 _[ϵ][m][.]_


Indeed, sum the individual discrepancies after the affine permutations; their factors are [�] _j≥_ 0 [4] _[−][j]_ [=] [4] _[/]_ [3.]

Nonnegativity and absolute convergence justify exchanging sums and averages. Harmonic charging at the fine
modulus 3 _[k]_ then proves



_axHm_ ( _x_ ) + 9 [8] _[T][X,]_ [3] _[k][,R][X]_ _[ϵ][m][,]_ _TX,_ 3 _k,RX_ _−→_ _L._ (D.coarse)



_AX_ _≤_






_x_



Thus the limiting error bound is exactly _κϵm_ . Fixing Λ _>_ 16 in the final shell declaration does not replace this
error bound by (4 _/_ 9) log Λ _ϵm_ : the physical family still has its sharper radius tending to sixteen. Conversely,
one may not assume a literal radius sixteen at finite cutoffs.


**Three** **capacity** **bounds** **for** **the** **same** **physical** **mass**


For a fixed level _m_, let _Q_ = 3 _[m]_, _T_ = _TX,Q,RX_ . The exact mean of _Hm_ is _µ_, and its variance is at most _Vm_
from (F.ceilings). Subtract the constant _U/Q_ from each residue mass; the centered marker sums to zero. Then



�( _wr −_ _U/Q_ ) [2] =


_r_






_r_



_wr_ [2] _[−]_ _[U]_ [ 2] _[/Q][ ≤]_ [(] _[TU]_ _[−]_ _[U]_ [ 2][)] _[/Q.]_



Cauchy–Schwarz, the maximum bound and weighted Hölder give respectively






_x_




_x_




_x_



_axHm_ ( _x_ ) _≤_ _µU_ +


_axHm_ ( _x_ ) _≤_ _SmU,_




~~�~~ _VmU_ ( _T_ _−_ _U_ ) _,_



(D.capacity)



�2 _/_ 3



_axHm_ ( _x_ ) _≤_ _U_ [1] _[/]_ [3]



��


_x_



_axHm_ ( _x_ ) [3] _[/]_ [2]



_≤_ _U_ [1] _[/]_ [3] ( _T_ _Bm_ ) [2] _[/]_ [3] _._



The last inequality is (D.harmonic) applied to the nonnegative 3 _/_ 2-power. All three bounds use the same
actual source weights. Their validity depends on the source-weight bound (N.charge) established before the
residue masses were formed.


**Proposition** **10.1** **(general** **moment-to-mass** **conversion).** Let _s >_ 1 and _Bs,m_ _≥⟨Hm_ _[s]_ _[⟩][m]_ [,] [with] _[m][ ≥]_ [2]

fixed. For a source-family score 0 _< W_ _≤_ 27 _/_ 2 [27], set _pm_ = ( _W_ _−_ _κϵm_ )+. Then


_p_ _[s/]_ _m_ [(] _[s][−]_ [1)]
_vs,m_ ( _W_ ) = (D.generalp)

( _LBs,m_ ) [1] _[/]_ [(] _[s][−]_ [1)]


is a limiting lower bound on the available unmarked source mass: every 0 _≤_ _u < vs,m_ ( _W_ ) is available at every
sufficiently large scale, for every fixed containing ratio Λ _>_ 16.


49


_Proof._ At a finite cutoff, weighted Hölder and (D.harmonic) give






_r_



_wrHm_ ( _r_ ) _≤_ _U_ [1] _[−]_ [1] _[/s]_ [�]



_TX,_ 3 _[m]_ _,RX_ _Bs,m_



�1 _/s._



By (D.coarse), the left side is at least _W_ _−_ _η_ _−_ _κϵm_ _−_ _o_ (1) for a fixed positive graft tolerance _η_ . Since
_TX,_ 3 _m,RX_ _→_ _L_, inversion gives every strict lower bound in (D.generalp) by first choosing a sufficiently small
fixed _η_, then a sufficiently large cutoff. No positive lower bound is asserted when _pm_ = 0.


Jensen and the mean _µ_ give _Bs,m_ _≥_ _µ_ _[s]_ _>_ 0. Since _pm_ _≤_ _W_ _< Lµ_,



�1 _/_ ( _s−_ 1)
_≤_ _[W]_

_µ_ _[.]_



_vs,m_ ( _W_ ) _≤_ _[p][m]_

_µ_




- _pm_
_Lµ_



This lies in the radial domain (D.domain), by the numerical bounds proved there. At _s_ = 3 _/_ 2, the formula is
exactly _p_ [3] _m_ _[/]_ [(] _[L]_ [2] _[B]_ _m_ [2] [).] [□]


The order is denoted by _s_ here to distinguish it from the residual marked mass _pm_ . The quantity _Bs,m_ is a
full-group moment, not an _s_ -norm. Further certified orders may be used in this proposition; the optimized
formulas here use the direct 3 _/_ 2 tables.


**Using** **complementary** **residue** **capacity**


**Proposition** **10.2** **(two-sided** **moment** **capacity).** Let _hr_ _≥_ 0 on a set of _Q_ residues, with full mean _µ_ and
_⟨h_ _[s]_ _⟩≤_ _Bs_, _s >_ 1. Suppose 0 _≤_ _wr_ _≤_ _T/Q_ and [�] _r_ _[w][r][h][r]_ _[≥]_ _[p]_ [,] [where] [0] _[ < p < Tµ]_ [.] [Define] _[q][s]_ [(] _[p, T]_ [)] _[ ∈]_ [(0] _[, p/µ]_ []] [by]




[3] _m_ _[/]_ [(] _[L]_ [2] _[B]_ [2]




[□]
_m_ [).]



_p_ _[s]_

_qs_ _[s][−]_ [1]



+ ( _T_ [(] _[Tµ]_ _−_ _[ −]_ _qs_ ) _[p][s]_ [)] _[−][s]_ [1] [=] _[ TB][s][.]_ (D.twosidedcapacity)



There is one such solution on that interval, and [�] _r_ _[w][r]_ _[≥]_ _[q][s]_ [(] _[p, T]_ [).] [If] _[B][s]_ [=] _[ µ][s]_ [,] [its] [value] [is] _[p/µ]_ [.]


_Proof._ Scale the weights down to marked mass exactly _p_, which can only decrease their total mass; call the

result _u_ . Complementary weights _T/Q −_ _wr_ have total mass _T_ _−_ _u_ and marked mass _Tµ −_ _p_ . Hölder on the
occupied and complementary parts, followed by addition, gives



_p_ _[s]_ [(] _[Tµ][ −]_ _[p]_ [)] _[s]_

_u_ _[s][−]_ [1] [+] ( _T_ _−_ _u_ ) _[s][−]_ [1]



_p_ _[s]_



( _T_ _−_ _u_ ) _[s][−]_ [1] _[≤]_ _[TB][s][.]_ (D.complementholder)



Here 0 _< u < T_ . On (0 _, p/µ_ ) the left side is strictly decreasing: its derivative has the sign of (( _Tµ −_ _p_ ) _/_ ( _T_ _−_
_u_ )) _[s]_ _−_ ( _p/u_ ) _[s]_ . It decreases from infinity to _Tµ_ _[s]_, which is at most _TBs_ by Jensen. This proves the stated
solution and lower bound if _u < p/µ_ ; if _u ≥_ _p/µ_, the lower bound is immediate. 

An explicit weaker inverse follows by replacing ( _T_ _−_ _u_ ) _[s][−]_ [1] with its upper bound _T_ _[s][−]_ [1] :


_p_ _[s/]_ [(] _[s][−]_ [1)]
_v_         - _s_ ( _p, T_ ) = [ _T_ _{Bs −_ ( _µ −_ _p/T_ ) _[s]_ _}_ ] [1] _[/]_ [(] _[s][−]_ [1)] _[≤]_ _[q][s]_ [(] _[p, T]_ [)] _[.]_ (D.complementexplicit)


Its denominator is positive. Indeed, putting _a_ = _p/T_ _∈_ (0 _, µ_ ),


_Bs −_ ( _µ −_ _a_ ) _[s]_ _≥_ _µ_ _[s]_ _−_ ( _µ −_ _a_ ) _[s]_ _≥_ _aµ_ _[s][−]_ [1] _>_ 0 _._


Consequently _v_ - _s_ ( _p, T_ ) _≤_ _p/µ_ . It strictly exceeds the occupied-only bound _p_ _[s/]_ [(] _[s][−]_ [1)] _/_ ( _TBs_ ) [1] _[/]_ [(] _[s][−]_ [1)], since the
subtracted complementary term is positive.


At a finite cutoff use _T_ = _TX,_ 3 _m,RX_, the actual capacity coefficient, and a guaranteed positive marked mass
below _W −_ _η −_ _κϵm −_ _o_ (1). First fix a sufficiently small graft tolerance _η_, then take the cutoff large. Continuity
as _T_ _→_ _L_ gives every strict lower bound below the displayed inverse with _p_ = _pm_ = ( _W_ _−_ _κϵm_ )+, _T_ = _L_ . Set
the inverse to zero when _pm_ = 0. The bound by _pm/µ_ also gives continuity there and keeps it in (D.domain).
Thus the same radial counting applies; no limiting capacity is imposed at a finite cutoff.


Fix a score 0 _< W_ _≤_ _W_ max := 27 _/_ 2 [27] for which the local source-family theorem holds. Set


_pm_ = ( _W_ _−_ _κϵm_ )+ _,_ _Bm_ ( _p_ ) = 2 _µp_ + _VmL,_



2 _p_ [2]
Ψ _m_ ( _p_ ) =



_Bm_ ( _p_ ) +




~~�~~ _Bm_ ( _p_ ) [2] _−_ 4( _µ_ [2] + _Vm_ ) _p_ [2] _[,]_ Ψ _m_ (0) = 0 _,_ (D.inverse)



50


_p_ [3]

[MV] _m_ [(] _[W]_ [) = max] _[{]_ [Ψ] _[m]_ [(] _[p][m]_ [)] _[, p][m][/S][m][}][,]_ _vm_ ( _W_ ) =

[2]



_,_ _um_ ( _W_ ) = max _{u_ [MV] _m_ [(] _[W]_ [)] _[, v][m]_ [(] _[W]_ [)] _[}][.]_



_u_ [MV]



_m_
_L_ [2] _Bm_ [2]



(D.massrecipe)
The stronger branches and their common maximum are



_p_ [3]
_v_ 16 _,m_ ( _W_ ) =



_m_
_L_ [2] _B_ [2]



_,_
16 [2] _,m_



_v_ - _m_ ( _W_ ) = _L_ [2] [ _Bm_ [best] _−_ ( _µp_ [3] _m −_ _pm/L_ ) [3] _[/]_ [2] ] [2] ( _pm_ _>_ 0) _,_ _v_ - _m_ ( _W_ ) = 0 ( _pm_ = 0) _,_



(D.refinedmass)



_u_ 16 _,m_ ( _W_ ) = max _{um_ ( _W_ ) _, v_ 16 _,m_ ( _W_ ) _},_

_u_ [comp] _m_ ( _W_ ) = max _{u_ 16 _,m_ ( _W_ ) _,_   - _vm_ ( _W_ ) _}._


The complementary branch uses the better of the two moment ceilings. All branches concern the same actual
source family and fixed score. Their limiting mass bounds are at most _W/µ_, as are the original branches by
(D.domain).


The label MV denotes the combination of the centered second-moment and maximum bounds; it does not
change the root score or mixing estimate. The added term _vm_ ( _W_ ) is the direct fractional-moment bound.
Each expression estimates the same unmarked source mass. The square root and its choice of branch have
the following justification. On [0 _, L/_ 2], the function _gm_ ( _u_ ) = _µu_ + ~~�~~ _Vmu_ ( _L −_ _u_ ) is strictly increasing, with

_gm_ (0) = 0 and _gm_ ( _L/_ 2) _≥_ _µL/_ 2 _> W_ max. Consequently there is a unique inverse for 0 _≤_ _p ≤_ _W_ max. Squaring
on the branch _p −_ _µu ≥_ 0 gives


( _µ_ [2] + _Vm_ ) _u_ [2] _−_ (2 _µp_ + _VmL_ ) _u_ + _p_ [2] = 0 _._


The required solution is the smaller root, whose rationalized expression is (D.inverse). It obeys Ψ _m_ ( _p_ ) _≤_
_p/µ < L/_ 2. Choosing the other quadratic root would assert a false capacity bound.


The radial domain will also be respected. Since _Sm_ _≥_ _µ_, both benchmark branches are at most _W/µ_ . Jensen
in (F.fanmoments) gives _Bm_ [2] _[≥]_ _[µ]_ [3][.] [Since] [log][ 2] _[ >]_ [ 2] _[/]_ [3,] _[L]_ [2] _[µ]_ [3] _[>]_ [ (16] _[/]_ [9)(512] _[/]_ [729)] _[ >]_ [ 1.] [Therefore] _[v][m]_ _[≤]_ _[W]_ [ 3] _[≤]_ _[W]_ [.]

In particular

0 _≤_ _um_ ( _W_ ) _≤_ _W/µ <_ [1] 2 [log(3] _[/]_ [2)] _[ < L/]_ [2] _[.]_ (D.domain)

The strict numerical inequality follows already from _W_ max _/µ_ _<_ 1 _/_ 100 and [1] 2 [log][(3] _[/]_ [2)] _[>]_ [1] _[/]_ [6,] [the] [latter] [by]

integrating 1 _/t >_ 2 _/_ 3 on [1 _,_ 3 _/_ 2).


**Lemma** **10.3** **(all-scale** **unmarked** **mass).** For each fixed _m ≥_ 2, each _u < um_ ( _W_ ) with _u ≥_ 0, and each
fixed Λ _>_ 16, every sufficiently large real _X_ has a finite family of odd sources in _Gc ∩_ [ _X,_ Λ _X_ ), with



_ax_ _≤_ 1 _/x,_






_x_



_ax_ _≥_ _u._ (D.mass)



_Proof._ Fix _m,_ Λ and a positive graft tolerance _η_ . (N.everyclock) and (D.coarse) give coarse marked mass at

least _W_ _−_ _η −_ _κϵm −_ _o_ (1); both fine and coarse capacity coefficients tend to _L_, uniformly at large cutoffs.
Apply (D.capacity). To justify the limit without postulating one zero-error graft, first allow _η_ _↓_ 0 in these
scalar inequalities. If an asserted branch lower bound failed by a fixed positive amount for every sufficiently
small tolerance, one could choose _ηi_ _→_ 0 and corresponding sufficiently large bad cutoffs. Their masses have a
convergent subsequence, since _U_ _≤_ _T_ _→_ _L_ . The limit _U∗_ would satisfy all three inequalities with left side
_pm_ and capacity _L_ . If _U∗_ _≥_ _L/_ 2, (D.domain) already contradicts the failure; otherwise monotonicity of _gm_
and the other two inversions give _U∗_ _≥_ _um_ ( _W_ ), again a contradiction. Hence a single sufficiently small fixed
tolerance and a single associated finite graft work for the chosen strict _u_ and all large _X_ . At _pm_ = 0, all the
asserted branch bounds are zero and there is nothing positive to prove. 

The same conclusion (D.mass) holds for every 0 _≤_ _u_ _<_ _u_ [comp] _m_ ( _W_ ). For the sixteen-step branch use

(D.generalp) with (F.sixteenceiling); for the complementary branch use the finite-cutoff argument after
(D.complementexplicit). A finite maximum of valid limiting mass bounds remains valid by choosing an

attaining branch and its fixed tolerance. All lie in (D.domain).


These bounds give the explicit density recipes below. Appendix D.2 gives the stronger finite allocation problem
using the whole concentration profile, without asserting a new numerical value for the optimized constant.


51


**Joint** **harmonic** **allocation** **and** **dyadic** **counting**


The _dyadic_ _tower_ of an odd integer is the set of its multiples by nonnegative powers of two. We keep these
multiples and their source weights together when converting harmonic mass into an integer count.


For positive _x ≤_ _Y_, let

_DY_ ( _x_ ) = 1 + _⌊_ log2( _Y/x_ ) _⌋._ (D.dyadic)


This is the number of members of that tower at most _Y_ . Distinct odd integers have disjoint dyadic towers. Also
_Gc_ is closed under multiplication by powers of two: for _r_ _≥_ 0, _τ_ 1(2 _[r]_ _x_ ) _≤_ _r_ + _τ_ 1( _x_ ), and _c_ log 2 _> c_ 0 log 2 _>_ 1.
Thus all the counted towers remain inside the same literal logarithmic-time set.


**Theorem** **10.4** **(conversion** **from** **small** **harmonic** **mass** **to** **lower** **density).** Suppose, for every fixed
_R >_ 16 and every sufficiently large real _X_, the odd members of a dyadically closed set _G_ in [ _X, RX_ ) admit
weights 0 _≤_ _ax_ _≤_ 1 _/x_ totaling at least _u_ . If 0 _≤_ _u ≤_ [1] 2 [log(3] _[/]_ [2),] [then]

_d_ ( _G_ ) _≥D_ ( _u_ ) := [32] (D.radial)

225 [(] _[e]_ [2] _[u][ −]_ [1)] _[.]_


The function _D_, introduced in (I.conversion), converts weighted counts over intervals of sizes comparable to
_X_ into density below a final cutoff. We call it the radial conversion.


_Proof._ The zero case is immediate. First consider one exact band ( _Xj,_ 16 _Xj_ ), where _Xj_ = _Y/_ 16 _[j]_, _j_ _≥_ 1 is

fixed. Away from its four dyadic boundaries, the tower count on (2 _[h]_ _Xj,_ 2 _[h]_ [+1] _Xj_ ) is 4 _j −_ _h_, for _h_ = 0 _,_ 1 _,_ 2 _,_ 3.
Relax integer selection to occupations 0 _≤_ _tx_ _≤_ 1 at all ambient odd points, taking _tx_ = _xax_ on the actual
family and zero elsewhere. Their harmonic mass is [�] _tx/x_, and their fractional counting cost is [�] _txDY_ ( _x_ ).
The actual integer count is at least that cost.


The cost per unit harmonic mass is _xDY_ ( _x_ ). In the first subband it increases as 4 _jx_ . The minimum in
any later subband is at least 2 _[h]_ (4 _j −_ _h_ ) _Xj_ _≥_ (8 _j −_ 2) _Xj_ _≥_ 6 _jXj_ . For fixed 1 _<_ _s_ _<_ 3 _/_ 2, all odd points in
( _Xj, sXj_ ) therefore cost no more per unit mass than any remaining point. An exchange of harmonic mass

from a dearer occupied point to a cheaper unfilled one cannot increase cost. At a prescribed small mass the
relaxed minimum is thus obtained by filling the odd points nearest the bottom, with at most one partial
occupation, up to the required level.


Uniform integral comparisons and odd spacing give




 

_Xj_ _<x<sXj_

_x_ odd



1

[1]
_x_ [=] 2




[1] 2 [log] _[ s]_ [ +] _[ O]_ [(] _[X]_ _j_ _[−]_ [1] ) _,_ # _{x_ odd : _Xj_ _< x < sXj}_ = [1] 2



2 [(] _[s][ −]_ [1)] _[X][j]_ [+] _[ O]_ [(1)] _[.]_ (D.bandcensus)



If the prescribed mass tends to _a_ with 0 _< a <_ [1] 2 [log][(3] _[/]_ [2),] [take] _[s]_ [ =] _[ e]_ [2] _[a]_ [.] [The] _[O]_ [(] _[X]_ _j_ _[−]_ [1] ) discrepancy in mass

changes the minimum cost by only _O_ ( _j_ ): each available point near this fixed level has mass of order _X_ _[−]_ [1] and



If the prescribed mass tends to _a_ with 0 _< a <_ [1]



changes the minimum cost by only _O_ ( _j_ ): each available point near this fixed level has mass of order _Xj_ and

cost of order _j_ . It follows that every occupation of mass at least _a −_ _o_ (1) costs at least



2 _j_ ( _e_ [2] _[a]_ _−_ 1) 16 _[Y]_ _[j]_ _[−]_ _[o]_ [(] _[Y]_ [ )] _[.]_ (D.bandcost)



At the upper endpoint use every smaller _a_ and let it increase to the endpoint. Removing the finitely many
dyadic boundary points costs only _O_ ( _Xj_ _[−]_ [1] ) harmonic mass; their extra tower copies cannot weaken a lower

count. Thus (D.bandcost) covers all boundary conventions.


The available shells do not have exact radius sixteen. Fix a packing depth _J_ 0 _≥_ 1 and a fixed _R >_ 16, then
choose the hypothesized families in the pairwise disjoint shells [ _Y/R_ _[j]_ _, Y/R_ _[j][−]_ [1] ), 1 _≤_ _j_ _≤_ _J_ 0. Remove sources
below _Y/_ 16 _[j]_ . At most

_j_
2 [log(] _[R/]_ [16) +] _[ O]_ [(] _[Y]_ _[−]_ [1][)] (D.stripdebit)

of harmonic mass is lost, by the same odd census, with constants allowed to depend on the fixed _j, R_ . The
remainder lies in the exact band [ _Y/_ 16 _[j]_ _, Y/_ 16 _[j][−]_ [1] ). Its mass is at least _aj −o_ (1), where _aj_ = ( _u−_ _[j]_ [log][(] _[R/]_ [16))][+][.]



remainder lies in the exact band [ _Y/_ 16 _, Y/_ 16 ). Its mass is at least _aj −o_ (1), where _aj_ = ( _u−_ 2 [log][(] _[R/]_ [16))][+][.]

For each positive _aj_, apply (D.bandcost) with an arbitrarily small fixed downward tolerance; the zero cases
contribute zero. The selected odd sources in different shells are distinct and their towers are disjoint. After
dividing their total count by _Y_, first let _Y_ _→∞_, then _R_ _↓_ 16 with _J_ 0 fixed, and finally _J_ 0 _→∞_ . All
inequalities concern the same set _G_, so source families and startup cutoffs may depend on these fixed choices.
Since [�] _j≥_ 1 [4] _[j/]_ [16] _[j]_ [= 64] _[/]_ [225,] [the] [result] [is]



_j≥_ 1 [4] _[j/]_ [16] _[j]_ [= 64] _[/]_ [225,] [the] [result] [is]



_d_ ( _G_ ) _≥_ _[e]_ [2] _[u][ −]_ [1]

2






_j≥_ 1



4 _j_ [32]
16 _[j]_ [=] 225 [(] _[e]_ [2] _[u][ −]_ [1)] _[.]_



52


This proves (D.radial). 

The linear consequence is _D_ ( _u_ ) _≥_ 64 _u/_ 225, which retains the factor 32 _/_ 15 over the older separate packingand-doubling coefficient 2 _u/_ 15. The nonlinear expression is stronger still, but its ratio to the linear one tends
to one as _u ↓_ 0. No extra fixed multiplicative improvement is claimed from that small second-order correction.


**A** **common** **positive** **density** **without** **finite** **moment** **certificates**


**Proposition** **10.5** **(elementary** **common-density** **bound).** Suppose (T.mix) has _ϵm_ _→_ 0, and a fixed
persistent pool supplies a score 0 _< W_ _≤_ _W_ max = 27 _/_ 2 [27] for (N.everyclock). Choose one fixed _m ≥_ 2 such
that _κϵm_ _< W/_ 2. Then


4 _W_
_∀c > c_ 0 : _d_ ( _Gc_ ) _≥_ (D.elementarydensity)
25 2 _[m]_ _[>]_ [ 0] _[.]_


Both _W_ and _m_ are fixed before _c_ . This deduction uses no moment certificates at level twelve or sixteen.


_Proof._ Such an _m_ exists because _ϵm_ _→_ 0. The elementary recursion (B.markercap) and the fan definition
(F.fan) give



4 _[−][j]_ _∥ρm∥∞_ _≤_ [8] (D.elementarycap)
9 [2] _[m][.]_



_∥Hm∥∞_ _≤_






_j≥_ 0



For a fixed _c_ _>_ _c_ 0, the source theorem (N.everyclock) and (D.coarse) therefore supply every mass strictly
smaller than
_W_ _−_ _κϵm_ 9 _W_

(8 _/_ 9)2 _[m]_ _[> a][m]_ [:=] 16 2 _[m]_ _[.]_


Indeed, for a fixed positive graft tolerance _η_, the finite coarse marked mass is at least _W_ _−_ _η −_ _κϵm −_ _o_ (1).
First make _η_ small enough for the desired strict mass, then take all cutoffs sufficiently large. This works for
every fixed containing ratio Λ _>_ 16, using the actual radius tending to sixteen.


Since _m_ _≥_ 2, _am_ _<_ _W_ _≤_ _W_ max _<_ 1 _/_ 100; also [1] 2 [log][(3] _[/]_ [2)] _[≥]_ [1] _[/]_ [6,] [by] [integrating] [1] _[/t]_ _[≥]_ [2] _[/]_ [3] [on] [[1] _[,]_ [ 3] _[/]_ [2].] [Thus]

every 0 _< u < am_ is in the radial domain. The set _Gc_ is dyadically closed as proved above. Apply (D.radial),
let _u ↑_ _am_, and use continuity and _D_ ( _u_ ) _≥_ 64 _u/_ 225:


9 _W_ 4 _W_

_d_ ( _Gc_ ) _≥D_ ( _am_ ) _≥_ [64]

225 16 2 _[m]_ [=] 25 2 _[m]_ _[.]_


The fixed score and coarse level have no dependence on _c_ ; the graft and eventual cutoff may have such a
dependence. 

**Explicit** **density** **bounds**


Define



_m_

_m≥_ 2 _[D]_ [(] _[u]_ [MV]



(D.densityrecipe)
_m≥_ 2 _[D]_ [(] _[u][m]_ [(] _[W]_ [))] _[.]_



_c_ MV( _W_ ) = max



_m_ [(] _[W]_ [))] _[,]_ _c_ FM( _W_ ) = max



The two refinements are



_m≥_ 2 _[D]_ [(] _[u]_ [16] _[,m]_ [(] _[W]_ [))] _[,]_



_c_ FM _,_ 16( _W_ ) = max



_m_

_m≥_ 2 _[D]_ [(] _[u]_ [comp]



_c_ comp( _W_ ) = max



(D.refinedrecipe)

[comp] _m_ ( _W_ )) _._



Here comp denotes complementary residue capacity.


Here FM stands for fractional moment. The two formulas _c_ MV and _c_ FM optimize the same score, finite tables,
mixing error bound and counting function; only the fractional-moment branch is omitted from _c_ MV. These are
the complete optimized formulas, rather than the simpler exponential upper bounds used to compare them.


**Theorem** **10.6** **(quantitative** **density** **at** **every** **larger** **clock).** With the canonical primitive input
(M.primitive), survival theorem (R.certificate) and finite certificates (F.finitetarget), every source-family score

0 _< W_ _≤_ _W_ max from a fixed convergent antichain satisfies


_d_ ( _Gc_ ) _≥_ _c_ comp( _W_ ) _≥_ _c_ FM _,_ 16( _W_ )

(D.headline)
_≥_ _c_ FM( _W_ ) _≥_ _c_ MV( _W_ ) _>_ 0 ( _c > c_ 0) _._


In particular the baseline score _W∗_ gives


_∀c > c_ 0 : _d_ ( _Gc_ ) _≥_ _c_ FM( _W∗_ ) _>_ 0 _._ (D.everyclock)


53


All scores and density functions are independent of _c_ . The same implications hold for any fixed integer _C_ _≥_ 1
satisfying (M.primitive), with its corresponding mixing, startup and score recipes. For fixed _c > c_ 0 and any
strict lower bound _d < c_ comp( _W_ ), all sufficiently large _X_ have #( _Gc ∩_ [1 _, X_ ]) _≥_ _dX_ .


_Proof._ The reference-mixing, seed-mark and persistent-root sections provide the graft premises: (R.graftinput)

discharges (G.marks), and (N.everyclock) supplies all-scale source families in the fixed set _Gc_ . For each _m_, use
(D.mass) and its extension to (D.refinedmass), followed by (D.radial). Let the strict mass bound increase to

the corresponding limiting value and use continuity of _D_ . Taking the supremum gives each density formula.


Each supremum is a positive attained maximum. The error envelope tends to zero, so _pm_ _>_ 0 eventually.
The maximum branch tends to zero by (F.spike), and the centered inverse tends to zero since _Vm_ _→∞_ and
Ψ _m_ _≤_ 2 _W_ [2] _/_ ( _VmL_ ). Both fractional branches tend to zero because _b_ 12 _, b_ 16 _>_ 1. Finally _Bm_ [best] _→∞_ ; once it

exceeds 2 _µ_ [3] _[/]_ [2],

_v_                - _m_ ( _W_ ) _≤_ 4 max _{vm_ ( _W_ ) _, v_ 16 _,m_ ( _W_ ) _} −→_ 0 _._

This follows by bounding the subtracted complementary term by _µ_ [3] _[/]_ [2] . Thus each positive mass sequence tends
to zero and attains its supremum at a finite level. Inclusion of branches proves the non-strict comparisons.
Section 11 proves the strict improvements.


The pool and score precede _c_ by (N.everyclock); none of _L, κ, ϵm_, the moment ceilings or the optimizations
depends on _c_ . Only the graft and eventual cutoffs do. The final counting assertion is the definition of lower
density. In particular, _c_ = 10431 _/_ 1000 gives the certified numerical specialization. 

**Corollary** **10.7** **(an** **unspecified** **vanishing** **clock** **loss).** If a constant _d_ 0 _>_ 0 satisfies the common-clock
conclusion above, there exists a nonincreasing _η_ : [1 _, ∞_ ) _→_ (0 _, ∞_ ), with _η_ ( _x_ ) _→_ 0, such that


_d{x ≥_ 1 : _τ_ 1( _x_ ) _≤_ ( _c_ 0 + _η_ ( _x_ )) log _x} ≥_ _d_ 0 _._ (D.vanishingclock)


In particular one set of lower density at least _d_ 0 has lim sup _x→∞_ _τ_ 1( _x_ ) _/_ log _x ≤_ _c_ 0, with the limit restricted to
that set. No decay rate for _η_ is specified.


_Proof._ Put _Aj_ = _Gc_ 0+1 _/j_ ; these sets decrease with _j_ . Choose strictly increasing integer cutoffs _Xj_ _≥_ _j_ such

that #( _Aj_ _∩_ [1 _, X_ ]) _≥_ ( _d_ 0 _−_ 1 _/j_ ) _X_ for every _X_ _≥_ _Xj_ . Set _η_ = 1 _/j_ on [ _Xj, Xj_ +1) and _η_ = 1 below _X_ 1.
If _X_ is in the _j_ -th band, every point of _Aj_ below _X_ satisfies the new clock bound: its earlier band has
allowance at least 1 _/j_ . The resulting set therefore has at least ( _d_ 0 _−_ 1 _/j_ ) _X_ points below _X_ . Let _X_ _→∞_ .
This diagonalization uses the nested fixed-clock sets; the endpoint _c_ = _c_ 0 is discussed in Section 5. The same
proof applies to any fixed target with a common density constant throughout _c > c_ 0. 

**Theorem** **10.8** **(finite-pool** **transfer** **to** **a** **fixed** **target).** Under the same analytic and moment inputs as
(D.everyclock), fix a positive target _y⋆_ and a nonempty finite pool satisfying (G.marks), (W.antichain), and

the finite root-to-target path hypothesis of (N.targetfamily). If 0 _< W_ _≤_ _W_ max, then


_∀c > c_ 0 : _d_ ( _Gc_ ( _y⋆_ )) _≥_ _c_ comp( _W_ ) _≥_ _c_ FM( _W_ ) _>_ 0 _._ (D.finitepool)


Without the moment-table premise, the same pool gives the elementary bound (D.elementarydensity), with

_Gc_ ( _y⋆_ ) replacing _Gc_ .


_Proof._ Apply (N.targetfamily). Every step of the harmonic-capacity and coarse-transfer argument uses its

source weights, radius and precision; none depends on which fixed target is eventually visited. The target-clock
set is dyadically closed because _τy⋆_ (2 _[r]_ _x_ ) _≤_ _r_ + _τy⋆_ ( _x_ ) and _c_ log 2 _>_ 1. Thus (D.mass), including its refined
branches, the general set formulation of (D.radial), and the attainment argument in (D.headline) give the
bound. The elementary maximum argument proves the table-free variant. The pool, score and coarse estimates
precede _c_, so one constant works throughout its stated range. 

**Corollary** **10.9** **(odd** **sources** **in** **every** **large** **shell).** Fix _c > c_ 0, Λ _>_ 16, _m ≥_ 2, and 0 _< u < um_ ( _W_ ) for
a score in (D.everyclock). Then for all sufficiently large real _X_,


# _{x ∈Gc ∩_ [ _X,_ Λ _X_ ) : _x_ odd _} ≥_ _uX._ (D.shellcount)


Indeed, (D.mass) as used above supplies unmarked mass at least _u_, and each source has weight at most 1 _/X_ .
Marked mass alone would not give this count. The assertion uses Λ _>_ 16 and a strict mass below the limiting
bound.


54


**Every** **prescribed** **target** **not** **divisible** **by** **three**


Two complete incoming periods suffice for the general target theorem.


**Theorem** **10.10** **(every** **fixed** **positive** **unit** **target).** For every positive integer _y⋆_, 3 ∤ _y⋆_, an effectively
defined _dy⋆_ _>_ 0 satisfies

_∀c > c_ 0 : _d_ ( _Gc_ ( _y⋆_ )) _≥_ _dy⋆_ _._ (D.everytarget)


_Proof._ Use the selected startup _N_ and _q_ = _qN_, as in (R.markapplication). Write _y⋆_ = 2 _[v]_ _y_, with _y_ odd. In
(W.constructor), choose _t_ 0 _≥_ 0 so that _Xt_ 0 ( _y_ ) _≥_ 16 _[b]_ and 2 _t_ 0 + _e_ ( _y_ ) _≥_ _v_ + 1. Take the unit roots in each of the

disjoint index intervals [ _t_ 0 _, t_ 0 + 3 _[q]_ ) and [ _t_ 0 + 3 _[q]_ _, t_ 0 + 2 _·_ 3 _[q]_ ). Each contains one root in every unit residue. All
roots have next odd value _y_ . By the cycle-predecessor lemma of Section 1, at most one root in their union is
periodic. At least one whole block therefore satisfies (W.antichain).


Let


_M_ max = _Xt_ 0+2 _·_ 3 _q−_ 1( _y_ ) _,_ _Wy⋆_ = min _{W_ max _, KqP/M_ max _} >_ 0 _,_ _dy⋆_ = _c_ FM( _Wy⋆_ ) _._ (D.targetscore)



The identity (B.physical), uniform over roots, and full future variation bound (R.latermarks) give _zr_ =
( _gN_ ( _r_ ) _−_ _V_ ( _N_ ))+ on either block, with [�] _r_ _[z][r]_ _[≥]_ _[K][q][P]_ [.] [Hence the suitable block has][ �] _M_ _[z][M]_ _[/M]_ _[≥]_ _[K][q][P/M]_ [max][.]



_r_ _[z][r]_ _[≥]_ _[K][q][P]_ [.] [Hence the suitable block has][ �]



( _gN_ ( _r_ ) _−_ _V_ ( _N_ ))+ on either block, with [�] _r_ _[z][r]_ _[≥]_ _[K][q][P]_ [.] [Hence the suitable block has][ �] _M_ _[z][M]_ _[/M]_ _[≥]_ _[K][q][P/M]_ [max][.]

Its root indexed by _t_ reaches _y⋆_ along the ordinary odd-and-halving segment in 1 + 2 _t_ + _e_ ( _y_ ) _−_ _v_ steps. These
specified finite paths need no information about the orbit after _y⋆_ . Apply (D.finitepool).


The score recipe is effective and the same for either candidate block; no cycle-detection procedure is needed
to define it or to prove that one block is suitable. All choices are finite and precede _c_ . With the qualitative
analytic input, (D.elementarydensity) instead gives 4 _Wy⋆_ _/_ (25 2 _[m]_ ) _>_ 0 at one fixed _m_ making the mixing error
smaller than half the score, without the large moment tables. 

This proves (I.targets). It does not assert convergence of the target.


**Corollary** **10.11** **(one-period** **quantitative** **target** **score).** Retain the selected startup _q_ = _qN_, _K_ = _Kq_,
_B_ = _Bq_, _P_ = Π _−_ _V_ ( _N_ ) and the index _t_ 0 of the preceding proof. Set




_[−]_ _[B]_
_y_ [one] _⋆_ = _[KP]_



_M_ 1 = _Xt_ 0+3 _q−_ 1( _y_ ) _,_ _Wy_ [one]



_M_ 1



_._ (D.oneperiodscore)



Then 0 _< Wy_ [one] _⋆_ _<_ 2 _[−]_ [4096], and



_∀c > c_ 0 : _d_ ( _Gc_ ( _y⋆_ )) _≥_ _c_ comp( _Wy_ [one] _⋆_ [)] _[ >]_ [ 0] _[.]_ (D.oneperioddensity)



Its score strictly improves the two-period value in (D.targetscore):



_Wy_ [one] _⋆_

_Wy⋆_




_>_ [1] 2 [4][3] _[q]_ _[.]_ (D.oneperiodgain)



2, give



_Proof._ Equations (R.denominator) and (R.conductorguards), with _b_ = 2 [25], _N_ _≥_ 16, and 3 _/_ 2 _>_



_√_



_KP_

= _P_ (3 _/_ 2) _[q]_ _>_ 2 _[q/]_ [2] _[−]_ [1575] _[N]_ _[−]_ [6305] _≥_ 2 [(] _[b/]_ [2] _[−]_ [1575)] _[N]_ _[−]_ [6305] _>_ 2 _._ (D.singlecap)
_B_


The last exponent is at least 268403951. One full unit period has persistent marks totalling at least _KP_ .
Remove its periodic root if present. There is at most one, so its removal costs at most _B_ ; the remaining pool
is nonempty and satisfies (W.antichain). It retains the specified finite paths to the actual target, including its
even factor. Root-uniform persistence gives score at least ( _KP_ _−_ _B_ ) _/M_ 1. Apply (D.finitepool).


For the domain, put _T_ = 3 _[q]_ . The recurrence _Xt_ +1( _y_ ) = 4 _Xt_ ( _y_ ) + 1 gives _M_ 1 _≥_ 16 _[b]_ 4 _[T][ −]_ [1], while _KP_ _< K_ _< T_
and _T/_ 4 _[T][ −]_ [1] _<_ 1. Hence _Wy_ [one] _⋆_ _<_ 16 _[−][b]_ _<_ 2 _[−]_ [4096] . If _M_ 2 = _Xt_ 0+2 _T −_ 1( _y_ ), the same recurrence gives


_M_ 2 = 4 _[T]_ _M_ 1 + (4 _[T]_ _−_ 1) _/_ 3 _>_ 4 _[T]_ _M_ 1 _._


The clipping in (D.targetscore) is inactive by the same domain bound. Since _KP −_ _B_ _> KP/_ 2, division proves
(D.oneperiodgain). The score is a finite rational recipe; no cycle-decision procedure is needed to define it. The

two-period construction remains available for the qualitative theorem without the scalar cap comparison. 

**Corollary** **10.12** **(exact** **obstruction** **to** **positive-density** **hitting).** For every positive integer _y_ and
every fixed _c > c_ 0,

_d_ ( _Gc_ ( _y_ )) _>_ 0 _⇐⇒_ 3 ∤ _y._ (D.targetcriterion)


55


_Proof._ If 3 ∤ _y_, apply (D.everytarget). Suppose 3 _| y_ . An odd predecessor of a number divisible by three is

impossible, since 3 _x_ + 1 _≡_ 1 (mod 3). Its only predecessor is therefore its double, which is again divisible by
three. Iterating this observation backwards along any finite path, and conversely taking repeated halvings,
gives


_{x ≥_ 1 : _τy_ ( _x_ ) _< ∞}_ = _{_ 2 _[j]_ _y_ : _j_ _∈_ Z _≥_ 0 _},_

(D.divisiblepredecessors)
# _{x ≤_ _X_ : _τy_ ( _x_ ) _< ∞}_ = 1 + _⌊_ log2( _X/y_ ) _⌋_ = _Oy_ (log _X_ ) ( _X_ _≥_ _y_ ) _._


The full predecessor basin has natural density zero, and so does its subset _Gc_ ( _y_ ). 

There can be no positive density constant uniform over all admissible targets: the predecessor basins of the
infinitely many distinct _Rs_ _>_ 1 with 3 ∤ _s_ are pairwise disjoint, and these targets are units modulo three. If
any _J_ such basins each had lower density at least _d >_ 0, their union would have lower density at least _Jd ≤_ 1.
Letting the finite number _J_ increase rules out a common positive _d_ .


**Remark** **(a** **score** **from** **one** **persistent** **root).** At least one root _M_ from (R.pool) has a fixed score _WM_ _>_ 0
such that, for every _c > c_ 0,

_d{x_ : _τM_ ( _x_ ) _≤_ _c_ log _x} ≥_ _c_ FM( _WM_ ) _>_ 0 _,_ (D.roottarget)


where _τM_ is the least ordinary hitting time of _M_ .


_Proof._ By (R.persistence), [�] _s_ _[z][s]_ _[≥]_ _[K][q][P]_ _[>]_ [0.] [Choose] [the] [first] _[s]_ [,] [in] [increasing] [order] [in] [the] [finite] [set] _[S][q]_ [,]

with _zs_ _>_ 0, put _M_ = _Rs_, and take _WM_ = min _{zs/M, W_ max _}_ _>_ 0. These are finite rational operations,
although no numerical target is evaluated here. The singleton pool obeys (G.marks) with that score. Every
constructed inverse history passes through _M_, so its bound on time to one also bounds its time to _M_ . The
latter logarithmic-time set is dyadically closed. Repeat the proof of (D.everyclock) for this set. This singleton
argument selects a positive entry of the persistent vector; it does not assert that every entry is positive. 

**Remark** **(one-block** **construction** **for** **a** **convergent** **target).** For every fixed convergent odd unit _y_, the
set _Gc_ ( _y_ ) has positive lower natural density, with one target-dependent constant for all _c > c_ 0. Indeed choose
a barrier exceeding 16 _[b]_ and every odd state on the finite trajectory of _y_ . A complete period of the roots _Xt_ ( _y_ )
above that barrier is residue-complete and a convergent antichain: after its first odd step every later odd state
is below the barrier. The persistent vector has positive total mass on this block. Apply (D.finitepool) with
target _y_ .


**Corollary** **10.13** **(qualitative** **analytic** **input).** A single positive lower density bound for all _c > c_ 0 follows
from the local primitive theorem and the seed, persistent-root, graft and terminal constructions, without
the large finite moment certificates. Alternatively, Tao’s published reference-law estimates [1] suffice without
specifying a numerical analytic coefficient.


_Proof._ For the local route, (E.primitive) supplies (M.primitive), Section 6 gives its mixing envelope, and

Sections 7–8 give a fixed positive score. Choose one coarse level at which the error is less than half the score,
and apply (D.elementarydensity). This needs no large moment certificate.


For the alternative route, [1, Proposition 1.17] applied at order 6409 gives (M.primitive) for an integer
coefficient _C_ _≥_ 1, with the Fourier sign changed by conjugation when necessary. Section 6 and the finite
startup argument then give a positive score _W_ ( _C_ ).


Alternatively, [1, Proposition 1.14] supplies (T.mix) with unhalved error _KAm_ _[−][A]_ . Take _A_ = 2314 _/_ 25 and an
integer _C_ [�] _>_ max _{KA,_ 2 [8838] _}_ . The envelope in (B.coefficientscope), the survival bound Π = 24 _/_ 25, and the
root allocation give a positive score. In either case decrease the score into (0 _, W_ max], choose a coarse level
with error less than half that score, and apply (D.elementarydensity).


In every route the coefficient, pool, score and coarse level are fixed before _c_ . The law and norm are those of
(T.law) and (T.mix). 

The alternative scores depend on their chosen analytic coefficients. The explicit density formulas use _C_ primitive
and the finite tables of Section 9.


**Corollary** **10.14** **(explicit** **rational** **specialization).** For rational 0 _< W_ _≤_ _W_ max satisfying the sourcefamily theorem, let



��
5 _C_ 6
2 _W_



�25 _/_ 2314 [��]



_._



_m◦_ = max





2 _,_



Then the bound announced in (I.rational) holds:


4
_c_ FM( _W_ ) _>_ (D.explicit)
1125 _[W]_ [ 3][(57] _[/]_ [50)] _[−][m][◦]_ _[.]_


56


_Proof._ The chosen envelope obeys _ϵm◦_ _≤_ _C_ 6 _m_ _[−]_ _◦_ [2314] _[/]_ [25] _≤_ 2 _W/_ 5. Since _κ_ = 16 log 2 _/_ 9 _<_ 100 _/_ 81 _<_ 5 _/_ 4,

its residual _pm◦_ is strictly greater than _W/_ 2. Using _L_ [2] _<_ 2, (F.fracsimple), and the fractional branch in
(D.massrecipe), gives

_W_ [3]
_um◦_ ( _W_ ) _>_ 80(57 _/_ 50) _[m][◦]_ _[.]_


The inequality _D_ ( _u_ ) _≥_ 64 _u/_ 225 proves (D.explicit). The logarithmic bounds used here follow from log 2 _<_
25 _/_ 36; then _L_ [2] _<_ (25 _/_ 18) [2] _<_ 2. For the canonical integer _C_ 6 and rational _W_, the least integer in the ceiling is
determined by

_m_ [2314] (2 _W_ ) [25] _≥_ (5 _C_ 6) [25] _._


Clearing denominators makes this an integer comparison. The recipe terminates, although its integers are not
of practical size. 

For any constant strictly below the displayed density bound, the proof supplies an eventual all-cutoff lower
bound with that constant. A lower density liminf alone does not assert exact attainment of the displayed
constant at every sufficiently large finite cutoff. Neither the fixed root pool nor the finite coarse precision is
chosen anew at each cutoff.


The estimate combines the source-family theorem, the reference-moment bounds and the counting argument
above. Its analytic input is the primitive Fourier theorem (M.primitive); the survival and moment certificates
supply the stated finite inequalities. It remains to quantify the improvement over the formula without
fractional moments.


**11.** **Quantifying** **the** **fractional-moment** **improvement**


We first compare the twelve-step fractional-moment formula with the optimized maximum and second-moment

bounds. Its fractional branch has slower growth in the ternary level, but contains an extra power of the small
marked mass; the comparison must account for both effects. We then prove the strict improvements from
sixteen-step propagation and complementary capacity, retaining the same mixing envelope (M.envelope).


**Two** **properties** **of** **the** **certified** **error** **envelope**


For every integer _n ≥_ 2, the explicit formula (M.envelope) satisfies


1
_ϵn_ _≥_ _ϵm_ _≤_ _[n]_ ( _m ≥_ _n ≥_ 2 _,_ _ϵn_ _<_ 2) _._ (Q.error)
300 _[n][−]_ [95] _[,]_ _m_ _[ϵ][n]_


These inequalities describe the envelope (M.envelope).


To prove them, use log 2 _<_ 25 _/_ 36. Throughout the compact range 80 _≤_ _v_ _≤_ 679 _/_ 5, one has _qv_ _<_ 95 and
_a_ ( _v_ ) _>_ 1, while _A_ = 2314 _/_ 25 _<_ 95. The latter exponent bound follows already from 6407 _−_ (25 _/_ 72)(679 _/_ 5) [2] _>_ 1.
Every nonconstant candidate in (M.envelope) therefore decreases at least as _x_ _[−]_ [1] ; in the second term of
(M.widthbound), _qv_ _>_ 2 and 1 _/_ log _x_ is also decreasing. If _ϵn_ _<_ 2, a nonconstant candidate attains that

minimum. It remains available at every larger level, including when crossing _m_ 0, where more choices are added.
This proves the second assertion. Compactness and continuity ensure attainment of the width minimum.


For the first assertion, the second positive term of each compact-width candidate is at least


32 1
95 [2] _[n][−]_ [95] _[>]_ 300 _[n][−]_ [95] _[,]_


using log _n ≤_ _n_ and _qv_ _<_ 95. The constant two and _C_ 6 _n_ _[−][A]_, with _C_ 6 _≥_ 1, also exceed this floor. Taking the
minimum proves (Q.error) without estimating the actual reference discrepancy from below.


**A** **bound** **for** **the** **maximum** **and** **second-moment** **formula**


Fix 0 _< W_ _≤_ 2 _[−]_ [4096], put _a_ = log2(1 _/W_ ), and let


_n_ = min _{m ≥_ 2 : _W_ _> κϵm}._ (Q.firstpositive)


This minimum exists because _ϵm_ _→_ 0. Since _κ >_ 1, (Q.error) implies _W_ _> n_ _[−]_ [95] _/_ 300, and hence


_n >_ 2 [(] _[a][−]_ [9)] _[/]_ [95] _>_ 1000(2 _a_ + 32) _,_ _n >_ 32 _._ (Q.largeconductor)


57


For the second inequality, at _a_ = 4096 the middle expression exceeds 2 [43] _>_ 1000(2 _·_ 4096+32). The logarithmic
derivative of its ratio to 2 _a_ + 32 is (log 2) _/_ 95 _−_ 1 _/_ ( _a_ + 16) _>_ 1 _/_ 190 _−_ 1 _/_ 4112 _>_ 0 thereafter. The constant
_κ >_ 1 follows from log 2 _>_ 2 _/_ 3.


For the collision table, exact rational comparisons give


64
_e_ 16 _>_ (8 _/_ 7) [16] _,_ _[>]_ [1]
135 [(7] _[/]_ [8)][14] 16 _[.]_


Because every remainder _er_ _≥_ 1, writing _m_ + 1 = 16 _s_ + _r_, 0 _≤_ _r_ _<_ 16, yields


(64 _/_ 135) _Dm_ +1 _≥_ [1]

16 [(8] _[/]_ [7)] _[m][.]_



At _m ≥_ 32 this exceeds 2 _µ_ [2], so


This is a lower bound for the ceiling _Vm_ .



_Vm_ _≥_ [1] (Q.variancefloor)

32 [(8] _[/]_ [7)] _[m][.]_



If _U_ = Ψ _m_ ( _pm_ ), the correct inverse relation in (D.inverse) gives _pm_ = _µU_ + - _VmU_ ( _L −_ _U_ ), with _U_ _< L/_ 2.

Thus _U_ _≤_ 2 _p_ [2] _[/]_ [(] _[V][m][L]_ [)] _[≤]_ [64] _[W]_ [ 2][(7] _[/]_ [8)] _[m]_ [,] [since] _[L]_ _[>]_ [1.] The other benchmark branch obeys _pm/Sm_ _≤_



If _U_ = Ψ _m_ ( _pm_ ), the correct inverse relation in (D.inverse) gives _pm_ = _µU_ +



Thus _U_ _≤_ 2 _p_ [2] _m_ _[/]_ [(] _[V][m][L]_ [)] _[≤]_ [64] _[W]_ [ 2][(7] _[/]_ [8)] _[m]_ [,] [since] _[L]_ _[>]_ [1.] The other benchmark branch obeys _pm/Sm_ _≤_

(3 _/_ 2) _W_ (2 _/_ 3) _[m]_, by (F.spike), since _Sm_ is a valid upper bound for that maximum. All branches vanish at

_m < n_ . For every _m ≥_ _n_, both benchmark branches are at most 64 _W_ (7 _/_ 8) _[n]_ . Their actual masses are also less
than 1 _/_ 2, by (D.domain). On 0 _≤_ _u ≤_ 1 _/_ 2, convexity of the exponential and _e <_ 3 give _e_ [2] _[u]_ _−_ 1 _≤_ 2( _e−_ 1) _u <_ 4 _u_ .
Here _e <_ 3 follows by summing 1 _/k_ ! _≤_ 2 _[−]_ [(] _[k][−]_ [1)] for _k_ _≥_ 2, with strict inequality at _k_ = 3. Therefore



_c_ MV( _W_ ) _≤_ [8192] (Q.oldbound)

225 _[W]_ [(7] _[/]_ [8)] _[n][.]_


The comparison bounds the formula _c_ MV.


**Strict** **improvement** **over** **the** **optimized** **benchmark**


Choose _m_ = _⌈_ 101 _n/_ 100 _⌉_, solely for this comparison; the headline still optimizes all levels. The definition of _n_
implies _ϵn_ _< W/κ <_ 2, so (Q.error) proves


_pm_ = _W_ _−_ _κϵm_ _> W_ (1 _−_ _n/m_ ) _≥_ _W/_ 101 _._ (Q.residual)


From (F.fracsimple), _L_ [2] _<_ 2, and _D_ ( _u_ ) _≥_ 64 _u/_ 225,


64
_c_ FM( _W_ ) _>_ (Q.newbound)
2250 _·_ 101 [3] _[W]_ [ 3][(57] _[/]_ [50)] _[−][m][.]_


The bound _L_ [2] _<_ 2 follows from (25 _/_ 18) [2] _<_ 2. Dividing by (Q.oldbound), and writing _βf_ = 57 _/_ 50, gives




- _n_



_c_ FM( _W_ ) _W_ [2]
_c_ MV( _W_ ) _[>]_ 1280 _·_ 101 [3] _βf_




8 _/_ 7

_βf_ [101] _[/]_ [100]



(Q.paid)




_>_ 2 _[n/]_ [1000] _[−]_ [2] _[a][−]_ [31] _>_ 2 _._


The middle inequality is exactly the pair of rational inequalities


(8 _/_ 7) [1000] _>_ 2 _βf_ [1010] _,_ 1280 _·_ 101 [3] _βf_ _<_ 2 [31] _,_ (Q.ratechecks)


and the last is (Q.largeconductor). Each inequality is verified by integer cross-multiplication in the finite
driver. Unlike an interpolation heuristic, the strict exponential separation compensates for the extra _W_ and
the fixed displacement of the chosen coarse level.


The auxiliary first positive level can be eliminated from the comparison. For every 0 _<_ _W_ _≤_ 2 _[−]_ [4096], with
_a_ = log2(1 _/W_ ), we obtain

_c_ FM( _W_ )

_[>]_ [ 2] _[.]_ (Q.explicitgain)
_c_ MV( _W_ ) _[>]_ [ 2][ 2][(] _[a][−]_ [9)] _[/]_ [95] _[/]_ [1000] _[−]_ [2] _[a][−]_ [31]


Indeed, substitute _n_ _>_ 2 [(] _[a][−]_ [9)] _[/]_ [95] from (Q.largeconductor) into (Q.paid). The other inequality in
(Q.largeconductor) gives 2 [(] _[a][−]_ [9)] _[/]_ [95] _/_ 1000 _−_ 2 _a −_ 31 _>_ 1. This proves the stated strict factor for the complete

density formulas, with no new estimate or choice of roots.


58


Combining (D.everyclock), (Q.paid) and (R.scoredomain) gives


_∀c > c_ 0 : _d{x_ : _τ_ 1( _x_ ) _≤_ _c_ log _x} ≥_ _c_ FM( _W∗_ ) _>_ 2 _c_ MV( _W∗_ ) _>_ 0 _._ (Q.headline)


The explicit specialization _c_ = 10431 _/_ 1000 is included. With _c∗_ = _c_ FM( _W∗_ ), (D.everyclock) proves (I.main),
while (Q.explicitgain) gives the stronger comparison (I.gain). The bound uses (M.primitive), its specified
coefficient, the finite certificates and the auxiliary estimates proved above. Both comparisons keep the root
score and mixing estimate fixed.


**Improvement** **from** **the** **sixteen-step** **and** **complementary** **bounds**


**Theorem** **11.1** **(strict** **refinement** **at** **a** **fixed** **score).** For 0 _< W_ _≤_ 2 _[−]_ [4096], with _a_ = log2(1 _/W_ ),


_c_ comp( _W_ ) _> c_ FM _,_ 16( _W_ ) _>_ [1369] (Q.sixteengain)

625 _[c]_ [FM][(] _[W]_ [)] _[,]_



and



_c_ FM _,_ 16( _W_ ) _>_ 2 [2][(] _[a][−]_ [9)] _[/]_ [95] _[/]_ [30] _[−]_ [10] _._ (Q.sixteenscoregain)

_c_ FM( _W_ )



All formulas have the same root score and mixing envelope.


_Proof._ Let _m∗_ attain the positive maximum defining _c_ FM( _W_ ). By (Q.paid), its attaining branch is fractional.
Write _n_ = _m∗_ + 1 = 48 _t_ + _r_, 0 _≤_ _r_ _<_ 48. Equation (Q.largeconductor) gives _t ≥_ 5. Every fractional remainder

is at least one, and all rows are at most _b_ 16; hence



_n_ [(3] _[/]_ [2)] _≥_ _b_ [4] 12 _[t]_



16 [(3] _[/]_ _,n_ [2)] _[≤]_ _[b]_ 16 [3] _[t]_ [+3] _._



_D_ [(3] _[/]_ [2)]




[4] 12 _[t]_ _[,]_ _D_ 16 [(3] _[/]_ _,n_ [2)]



The exact scalar comparisons are




[4] 12 _[> b]_ 16 [3] _[,]_ 25 _b_ [20] 12 _[>]_ [ 37] _[b]_ 16 [18] _[,]_ _b_ [20] 12



_b_ [4]




[20] 12 _[>]_ [ 16] _[b]_ 16 [15] _[,]_ _b_ [6]



16 _[<]_ [ 256] _[.]_ (Q.sixteenguards)




[4] 12 _[/b]_ [3] 16 [,] [the] [first] [pair] [implies] _[D]_ _n_ [(3] _[/]_ [2)] _/D_ 16 [(3] _[/]_ _,n_ [2)]



Writing _R_ = _b_ [4] 12 _[/b]_ [3] 16 [,] [the] [first] [pair] [implies] _[D]_ _n_ _/D_ 16 _,n_ _[≥]_ _[R][t][/b]_ 16 [3] _[>]_ [ 37] _[/]_ [25.] [The] [common] [residual] [and] [fan]

prefactor cancel, so _v_ 16 _,m∗_ _>_ (37 _/_ 25) [2] _vm∗_ . Increasing convexity of _D_, with _D_ (0) = 0, proves the factor
1369 _/_ 625 after optimizing.



Writing _R_ = _b_ [4]



For the stronger estimate, the last pair gives _R_ [5] _>_ 16 and



_n_ [(3] _[/]_ [2)] _/D_ 16 [(3] _[/]_ _,n_ [2)]



( _D_ [(3] _[/]_ [2)]



16 [(3] _[/]_ _,n_ [2)][)][2] _[≥]_ _[R]_ [2] _[t][/b]_ [6] 16 _[>]_ [ 2][(8] _[/]_ [5)] _[t][−]_ [8] _[>]_ [ 2] _[n/]_ [30] _[−]_ [10] _[,]_



since _t ≥_ ( _n −_ 47) _/_ 48 and 47 _/_ 30 + 8 _<_ 10. Use _n >_ 2 [(] _[a][−]_ [9)] _[/]_ [95] and the same density conversion.


Finally, a maximizing branch of _c_ FM _,_ 16 is also fractional: _c_ FM _,_ 16 _≥_ _c_ FM _> c_ MV excludes both nonfractional
branches. At that level the positive complementary term makes _v_ - _m_ strictly larger than both occupied-only
fractional bounds, since it uses _Bm_ [best] . Monotonicity of _D_ proves _c_ comp _>_ _c_ FM _,_ 16. All masses remain in

(D.domain). 

**How** **a** **larger** **root** **score** **improves** **the** **full** **formula**


**Theorem** **11.2** **(cubic** **score** **comparison).** For the fixed retained envelope and finite tables, if 0 _< W_ 1 _≤_
2 _[−]_ [4096] and _W_ 1 _< W_ 2 _≤_ _W_ max, then


_c_ FM( _W_ 2) _>_ ( _W_ 2 _/W_ 1) [3] _c_ FM( _W_ 1) _._ (Q.cubicscore)


_Proof._ The positive maximum at _W_ 1 is attained. By (Q.paid), no benchmark branch can attain it, so at

a maximizing level _m_, _c_ FM( _W_ 1) = _D_ ( _vm_ ( _W_ 1)) with _vm_ ( _W_ 1) _>_ 0. Put _a_ = _W_ 2 _/W_ 1 _>_ 1, _δ_ = _κϵm_ . Then
_W_ 2 _−_ _δ_ = _a_ ( _W_ 1 _−_ _δ_ ) + ( _a −_ 1) _δ_ _≥_ _a_ ( _W_ 1 _−_ _δ_ ); hence _vm_ ( _W_ 2) _≥_ _a_ [3] _vm_ ( _W_ 1). Strict convexity, monotonicity and
_D_ (0) = 0 give _D_ ( _a_ [3] _u_ ) _> a_ [3] _D_ ( _u_ ) for _u >_ 0. Maximizing at _W_ 2 proves the claim. All intermediate masses are
at most _vm_ ( _W_ 2), already in (D.domain). 

The small-score hypothesis is used at the smaller score to prove which branch attains the maximum. Merely
including a cubic branch would not suffice. The inequality is a lower comparison between certified formulas; it
gives neither their exact ratio nor an upper bound on that ratio. The same argument for a globally active
order- _s_ branch gives exponent _s/_ ( _s −_ 1), provided its dominance is separately proved. For _c_ FM _,_ 16, such


59


dominance follows from _c_ FM _,_ 16 _≥_ _c_ FM _>_ _c_ MV at the smaller score. A maximizing branch is one of the two
pure fractional branches, whose denominator depends only on its level. The identical proof gives


_c_ FM _,_ 16( _W_ 2) _>_ ( _W_ 2 _/W_ 1) [3] _c_ FM _,_ 16( _W_ 1) _._ (Q.sixteencubic)


The denominator of _v_ - _m_ also depends on the residual; no cubic score comparison for _c_ comp follows from this
argument. The pure-fractional comparisons remain available as lower bounds through the retained formulas.

Appendix C supplies the available scores _WF_ [joint] _>_ A _bW∗_ _>_ _EbW∗_ _>_ 0, all below 2 _[−]_ [4096] . Therefore

(D.finitepool), with target one, and (Q.cubicscore) give a strictly stronger common-density bound than

the baseline (Q.headline). The explicit comparisons are stated in (C.densitygain). The meaning of _W∗_ is
unchanged.


**Finite** **level** **search**


Each density formula can be approximated effectively. Once a positive rational incumbent for the mass
maximum has been certified, a finite level cutoff follows from the decreasing tail bound, valid for _m ≥_ 32,


_um_ ( _W_ ) _≤_ 64 _W_ [2] (7 _/_ 8) _[m]_ + [3] 2 _[W]_ [(2] _[/]_ [3)] _[m]_ [ + 4] _[W]_ [ 3] _[b]_ 12 _[−]_ [2] _[⌊]_ [(] _[m]_ [+1)] _[/]_ [12] _[⌋]_ _._ (Q.searchtail)



The first two terms were proved above without the additional assum _√_ ption _m ≥_ _n_ . For the third, all _br_ _≥_ 1
and the squared fan prefactor exceeds 1 _/_ 4: indeed (512 _/_ 81) _/_ (9 + 4 2) _>_ 512 _/_ 1215 _>_ 1 _/_ 4. Also _L_ [2] _>_ 1.



_√_



and the squared fan prefactor exceeds 1 _/_ 4: indeed (512 _/_ 81) _/_ (9 + 4 2) _>_ 512 _/_ 1215 _>_ 1 _/_ 4. Also _L_ [2] _>_ 1.

This gives the stated tail, which tends to zero and can be bounded by exact rational arithmetic when _W_ is
rational. The actual _W∗_ is rational by (R.greedy) and the finite rational startup recipe. A rational positive
incumbent exists, for example by using _ϵm_ _≤_ _C_ 6 _m_ _[−][A]_ at a sufficiently large explicit _m_ and certified logarithm
bounds. Compact-width minimization on a fixed bounded interval uses continuous elementary functions with
computable uniform error bounds. The remaining finite maximum can therefore be approximated to any
prescribed accuracy, using certified enclosures for its finitely many values.



For the refined formulas, a tail valid for _m ≥_ 32 is




[comp] _m_ ( _W_ ) _≤_ 64 _W_ [2] (7 _/_ 8) _[m]_ + [3] 2



_u_ [comp]




[3]

2 _[W]_ [(2] _[/]_ [3)] _[m]_



16 - _._



+ 16 _W_ [3][�]



_b_ _[−]_ [2] _[⌊]_ [(] _[m]_ [+1)] _[/]_ [12] _[⌋]_




_[−]_ 12 [2] _[⌊]_ [(] _[m]_ [+1)] _[/]_ [12] _[⌋]_ + _b_ _[−]_ 16 [2] _[⌊]_ [(] _[m]_ [+1)] _[/]_ [16] _[⌋]_



(Q.refinedtail)



Indeed both fractional fan ceilings exceed 2 _µ_ [3] _[/]_ [2] there: the common prefactor exceeds 1 _/_ 2, every remainder is
at least one, and _b_ [2] 12 _[, b]_ [2] 16 _[>]_ [ 4.] [Thus] _[v]_ [�] _[m]_ _[≤]_ [4][ max] _[{][v][m][, v]_ [16] _[,m][}]_ [.] [The] [argument] [for] [the] [third] [term] [of] [(Q.searchtail)]

applies to each fractional block length. This proves the displayed tail and finite search for both new optimizers.
Their expressions are continuous at zero residual by their common bound _pm/µ_, so equality decisions at a
zero residual are unnecessary for approximation to a requested accuracy.


**The** **absolute** **scale** **of** **the** **density** **formulas**


**Proposition** **11.3** **(score-to-density** **scale).** Put _a_ = log2(1 _/W_ ) for 0 _< W_ _≤_ 2 _[−]_ [4096], and define


_m_ +( _W_ ) = max _{_ 2 _, ⌈_ (3 _C_ 6 _/W_ ) [25] _[/]_ [2314] _⌉}._


Then
4 _W_
25 2 _[m]_ [+][(] _[W]_ [ )] _[≤]_ _[c]_ [FM][(] _[W]_ [)] _[ ≤]_ [47] _[W]_ [2] _[−]_ [2][(] _[a][−]_ [9)] _[/]_ [95] _[/]_ [6] _[.]_ (Q.formulascale)


_Proof._ The first positive level _n_ of (Q.firstpositive) satisfies _n_ _>_ 2 [(] _[a][−]_ [9)] _[/]_ [95] _>_ 32. In (Q.searchtail), use

_b_ 12 _>_ 2, (8 _/_ 7) [6] _>_ 2, (3 _/_ 2) [6] _>_ 2, and _⌊_ ( _m_ + 1) _/_ 12 _⌋≥_ ( _m −_ 11) _/_ 12. Its three terms are respectively at
most 64 _W_ [2] 2 _[−][m/]_ [6], (3 _/_ 2) _W_ 2 _[−][m/]_ [6], and 16 _W_ [3] 2 _[−][m/]_ [6], since 2 [11] _[/]_ [6] _<_ 4. As _W_ _<_ 1, their sum is at most
(163 _/_ 2) _W_ 2 _[−][m/]_ [6] . The recipe vanishes below _n_ ; on its radial domain _D_ ( _u_ ) _≤_ (128 _/_ 225) _u_ . Maximizing and

using (128 _/_ 225)(163 _/_ 2) = 10432 _/_ 225 _<_ 47 proves the upper bound.


At _m_ = _m_ +( _W_ ), (M.envelope) gives _ϵm_ _≤_ _C_ 6 _m_ _[−]_ [2314] _[/]_ [25] _≤_ _W/_ 3. Since _κ <_ 5 _/_ 4, the resulting error is less than
_W/_ 2. The maximum branch has _Sm_ _≤_ (8 _/_ 9)2 _[m]_ ; its inverse and _D_ ( _u_ ) _≥_ 64 _u/_ 225 give the lower bound, exactly
as in (D.elementarydensity). 

These bounds concern the chosen formula. The error-envelope floor used for the upper bound is not a lower
bound on true mixing error. For fixed _C_ 6 and tables, as _W_ _↓_ 0, they imply


_a_
(Q.logscale)
95 _[−]_ _[O]_ [(1)] _[ ≤]_ [log][2][ log][2][(1] _[/c]_ [FM][(] _[W]_ [))] _[ ≤]_ 2314 [25] _[a]_ [+] _[ O][C]_ [6][(1)] _[.]_


60


For fixed _H, P_ _>_ 0, (R.scorelower)–(R.scoreupper) give _W_ ( _q, P_ ) = 2 _[−]_ [Θ(3] _[q]_ [)] as _q_ _→∞_ . Multiplying by the
fixed A _b_ retains this score scale; composition with (Q.formulascale) gives _c_ FM(A _bW_ ( _q, P_ )) = 2 _[−]_ [2][Θ(3] _[q]_ [)] . This
describes the formulas at fixed parameters as the residue level grows. The canonical level satisfies the domain
bound (C.domainguard).


The upper bound in (Q.formulascale) retains its literal twelve-step meaning. For the strongest retained
formula, a separate estimate is


_c_ comp( _W_ ) _<_ 55 _W_ 2 _[−]_ 8 [1] [2][(] _[a][−]_ [9)] _[/]_ [95] (0 _< W_ _≤_ 2 _[−]_ [4096] _,_ _a_ = log2(1 _/W_ )) _._ (Q.refinedscale)


To verify it, the rational rows satisfy _b_ [2] 12 _[>]_ [(11] _[/]_ [10)][12][,] _[b]_ [2] 16 _[>]_ [(11] _[/]_ [10)][16][,] [and] _[b]_ [2] 12 _[, b]_ [2] 16 _[<]_ [6.] [For] [either] [block]

length _d_ = 12 _,_ 16,



_b_ _[−]_ [2] _[⌊]_ [(] _[m]_ [+1)] _[/d][⌋]_




[2] _d_ [(10] _[/]_ [11)] _[m]_ [+1] _[<]_ [ 6(10] _[/]_ [11)] _[m][.]_



_d_ [2] [(] _[m]_ [+1)] _[/d]_ _≤_ _b_ [2] _d_



Hence each pure fractional mass is at most 24 _W_ [3] (10 _/_ 11) _[m]_, and the complementary one at most 96 _W_ [3] (10 _/_ 11) _[m]_

for _m_ _≥_ 32. The two nonfractional branches are bounded by 64 _W_ [2] (7 _/_ 8) _[m]_ and (3 _/_ 2) _W_ (2 _/_ 3) _[m]_, so their
maximum together with the complementary branch is at most 96 _W_ (10 _/_ 11) _[m]_, since _W_ _<_ 1. All branches
vanish below the first positive level _n_ . Use _D_ ( _u_ ) _≤_ (128 _/_ 225) _u_, (128 _/_ 225)96 _<_ 55, (11 _/_ 10) [8] _>_ 2, and
_n >_ 2 [(] _[a][−]_ [9)] _[/]_ [95] . This proves (Q.refinedscale). The lower bound in (Q.formulascale) remains valid by inclusion
of the old formula. Thus the two-sided logarithmic scale in (Q.logscale) also holds for _c_ FM _,_ 16 and _c_ comp, with
their own constants. These upper bounds concern the defined density formulas.


**Comparison** **with** **Mazur’s** **printed** **bound**


With _L_ 3( _x_ ) = log2 log2 log2 _x_, (E.coefficientcomparison) gives _L_ 3( _C_ primitive) _<_ 176 and _L_ 3( _C_ primitive [Maz] [)] _[ >]_ [ 2][172][.]

Appendix B proves that this coefficient decrease strictly improves the baseline density formula, accounting for
both startup rounding and score allocation.


We compare the actual arithmetic recipes, retaining the root parameters printed in [3]. The printed primitive

coefficient remains _C_ primitive [Maz] [,] [while] [ours] [is] [the] [smaller] [local] [coefficient] [in] [(M.canonicalC).] [The] [printed] [sixth-]

order adapter is _C_ Maz from (M.sourceadapter), while our proved adapter is _C_ 6 = 2 _D_ + 2 _< C_ Maz. To preserve
the literal printed benchmark, write


_Fb,_ Maz = 2 [467] _b_ 16 _[b]_ ( _C_ Maz + 1) _._


The marker normalization contributes the single factor 2 _/_ 3 in (M.marker); it is not absorbed into either
coefficient.


Write _b_ Maz = 2 [80], _H_ Maz = 2 _b_ Maz + 1, and


_t_ Maz = _⌈_ log2 _Fb_ Maz _,_ Maz _⌉,_ _N_ Maz = 20000( _t_ Maz + 64) _,_


Starting from _β_ 0 = _b_ Maz, let _βj_ +1 = _βj_ + _⌊βj/_ 100 _⌋_ and



_q_ Maz =




 - - _βj_ + _⌊_ 3 _βj/_ 5 _⌋_


_j<N_ Maz




- + _⌊βN_ Maz _/_ 4 _⌋._



These expand the recurrences in [3, equations (8.1)–(8.4)]. Its printed constant in equations (8.5)–(8.6) is



3
+ 1 _,_ _c_ Maz = (Q.mazrecipe)
256 _M_ 2 _[m]_ [Maz] _[.]_



_M_ = 4 _[H]_ [Maz][+3] _[q]_ [Maz] _,_ _m_ Maz =




(88 _MC_ Maz) [1] _[/]_ [6][�]



**Proposition** **11.4** **(comparison** **with** **the** **printed** **constant).** The selected score satisfies



_W∗_ _> M_ _[−]_ [1] _,_ _c_ MV( _W∗_ ) _>_ [22208]




[22208] _c_ FM( _W∗_ ) _>_ [44416]

825 _[c]_ [Maz] _[,]_ 825



(Q.mazgain)
825 _[c]_ [Maz] _[.]_



_Proof._ Our construction starts at _b_ = 2 [25], with _t_ = _⌈_ log2 _Fb⌉_, _N_ _≤_ 4 _t/_ 5, _q_ = _qN_, and _H_ = 2 _b_ + 1. Since

_Fb,_ Maz _> Fb_ and these formulas increase with _b_, _t_ Maz _≥_ _t_ and _N_ Maz _> N_ . The floor recurrence, the summands
in (B.conductor), and the terminal quarter are nondecreasing in their initial value. The extra positive
summand gives _q_ Maz _≥_ _q_ + 1; also _H_ Maz _> H_ .


By (R.scorelower), (R.denominator), and (R.conductorguards),


log2( _W∗M_ ) _>_ 3 _−_ 1575 _N_ _−_ 6305 + _q_ log2 3 + 2( _H_ Maz _−_ _H_ ) + 2(3 _[q]_ [Maz] _−_ 3 _[q]_ )

_>_ 4 _·_ 3 _[q]_ _−_ _q −_ 6302 _>_ 0 _._


61


Here _q_ _≥_ _bN_ _≥_ 1575 _N_ . The final expression is already positive at nine and increases thereafter, whereas our
levels exceed nine. This proves the first assertion.


Set _m_ = _m_ Maz _≥_ 2. The chosen envelope (M.envelope), with exponent 2314 _/_ 25 _>_ 6, gives


1 347
_ϵm_ _≤_ _C_ 6 _m_ _[−]_ [6] _< C_ Maz _m_ _[−]_ [6] _<_ _pm_ _>_
88 _M_ _[,]_ 352 _M_ _[,]_


using _κ <_ 5 _/_ 4 and _W∗_ _> M_ _[−]_ [1] . Since _Sm_ _≤_ (8 _/_ 9)2 _[m]_ and _D_ ( _u_ ) _≥_ 64 _u/_ 225,


347

_c_ MV( _W∗_ ) _≥D_ ( _pm/Sm_ ) _≥_ [8] _[>]_ [22208]

25 _[p][m]_ [2] _[−][m]_ 1100 _M_ 2 _[m]_ [=] 825 _[c]_ [Maz] _[.]_


The radial domain is (D.domain). Finally (Q.paid), applied to _W∗_ using (R.scoredomain), gives the last
assertion. 

Retaining the symbolic score in the same calculation gives a stronger comparison. Put _R_ = _W∗M_ and
_Eq_ = 4 _·_ 3 _[q]_ _−_ _q_ _−_ 6302. The proof above gives _R_ _>_ 2 _[E][q]_ _>_ 1 and, at _m_ = _m_ Maz, _pm_ _>_ ( _R −_ 5 _/_ 352) _/M_ .
Therefore




- _c_ FM( _W∗_ )
_,_

_c_ Maz




_>_ [4096]

75



_c_ MV( _W∗_ )

_c_ Maz




_>_ [2048]

75




- 5
_R −_
352




- 5 _R −_ _._ (Q.mazsymbolic)
352



The first bound uses (8 _/_ 25) _/_ (3 _/_ 256) = 2048 _/_ 75; the second uses the certified factor greater than two at the
same _W∗_ . Substituting 2 _[E][q]_ for _R_ preserves strict lower bounds. The comparison is symbolic in the score and
conductor.


Thus the conservative factor over the printed constant is 44416 _/_ 825 _≈_ 53 _._ 8376. Against the benchmark
obtained by doubling that constant through dyadic closure, the factor is 22208 _/_ 825 _≈_ 26 _._ 9188. The explicit
numerical clock specialization here is 10431 _/_ 1000 = 10 _._ 431, compared with 523 _/_ 50 = 10 _._ 46 in [3]; both count
ordinary Collatz steps and use natural logarithms.


This printed benchmark is distinct from _c_ MV( _W_ ), which fixes our root family and optimizes the maximum and
second-moment estimates. The former comparison measures the change from the stated earlier bound; the
latter isolates the direct fractional-moment gain. The benchmark [3] also includes a single explicit finite-cutoff
recipe. Here the proof gives effective eventual thresholds for every strictly smaller density constant, without
assembling them into a comparable final cutoff formula.


**Further** **quantitative** **improvements**


The convex-order inequality (F.convexfan) and optimal allocation formula (D.hinge) in Appendix D identify
a further route: certify upper-tail profiles, then compare the resulting density bound with the complete
_c_ comp( _W∗_ ), keeping the roots and mixing envelope fixed. The challenge is to propagate the finite distributions
efficiently while preserving certified upper bounds and to control the remaining level search. A quantitative
comparison can use the exact two-sided inverse (D.twosidedcapacity) as well as propagated profile bounds.


Other direct moment orders can be used in (D.generalp). Interpolating existing moment ceilings is insufficient
on its own. Indeed, suppose 1 _<_ _s_ 0 _<_ _s_ 1, 0 _≤_ _α_ _≤_ 1, _s_ = _αs_ 0 + (1 _−_ _α_ ) _s_ 1, and the only new bound is
_Bs_ = _Bs_ _[α]_ _[B]_ _s_ [1] _[−][α]_ . For a positive residual _p_, let _vs_ = _p_ _[s/]_ [(] _[s][−]_ [1)] _/_ ( _LBs_ ) [1] _[/]_ [(] _[s][−]_ [1)] . Its logarithm is the weighted average



_Bs_ = _Bs_ _[α]_ 0 _[B]_ _s_ [1] 1 _[−][α]_ . For a positive residual _p_, let _vs_ = _p_ _[s/]_ [(] _[s][−]_ [1)] _/_ ( _LBs_ ) [1] _[/]_ [(] _[s][−]_ [1)] . Its logarithm is the weighted average

of log _vs_ 0 and log _vs_ 1, with weights _α_ ( _s_ 0 _−_ 1) _/_ ( _s −_ 1) and (1 _−_ _α_ )( _s_ 1 _−_ 1) _/_ ( _s −_ 1). Thus it cannot exceed the
better endpoint branch. New direct certificates or additional distribution information are needed. The rate
statement (F.divergencerate) does not by itself improve the capacity formula as the order decreases. For exact
fan moments and residual _p >_ 0, its full logarithm is



_s_ _[α]_ 0 _[B]_ _s_ [1] 1 _[−][α]_



_s_
log _vs_ =
_s −_ 1 [log(] _[p/µ]_ [)] _[ −]_ _s_ [log] _−_ _[ L]_ 1 _[−]_ _[D][s]_ [(] _[H][m][/µ]_ [)] _[,]_



where _Ds_ ( _h_ ) = log _⟨h_ _[s]_ _⟩m/_ ( _s −_ 1) for a mean-one density _h_ . The residual and capacity terms remain in this
formula alongside the divergence. Adding a certified branch to the maximum can never decrease the bound; a
strict gain still needs proof against the whole optimized formula. Polynomial or subexponential collision and
fractional-moment bounds remain open.


Absolute density also depends on the root score. From (D.domain),



_c_ FM( _W_ ) _≤_ [32]

225




_e_ [9] _[W/]_ [4] _−_ 1


62




_∼_ [8] ( _W_ _↓_ 0) _._ (Q.scoreceiling)

25 _[W]_




_∼_ [8]


This bounds the certified formula, not the true convergence density. Even the exact residue-capacity optimum
satisfies _Cm_ ( _pm_ ) _≤_ _W/µ_, by the feasible uniform allocation in (D.hinge). Thus a substantial absolute lower
bound requires improving the root score or using further constraints on the actual sources, in addition to
improving concentration estimates.


A separate analytic route concerns the head localization in Section 6. With the present squared-width loss, its
two competing exponents are


_a_ ( _v_ ) = 6407 _−_ [1] 2 [(log 2)] _[v]_ [2] _[,]_ _qv −_ 1 = (log 2) _v −_ 1 _._ (Q.headtradeoff)


The first decreases and the second increases with _v_ _>_ 0. Their equality determines the best asymptotic
exponent within this specific tradeoff; _v∗_ = 6749 _/_ 50 gives the retained exponent 2314 _/_ 25 with explicit rational
slack. Improving the quadratic localization loss, or replacing that argument by a multiscale or exponentialmoment estimate, could improve the resulting exponent. Such a change must reprove the head-frequency
estimate, rejection bound, level induction and complete envelope with explicit constants.


The parameterized clock is established in (N.everyclock)–(D.everyclock), with the full fixed density bound
for every _c >_ 3 _/_ log(4 _/_ 3). The endpoint clock remains unproved. A family of bounds valid for every strictly
larger coefficient does not imply the endpoint, and the reference-model mean does not establish deterministic
optimality below it.


**12.** **Sharper** **persistence** **and** **source** **counting**


The preceding results use a fixed root score and several reductions from weighted trajectories to distinct
integers. This section retains information discarded in those reductions. It gives a smaller seed floor, a score
based on the location of surviving root mass, adaptive conditional moment bounds, and additional sources
obtained from the stopping construction. The original constants in (I.constants) retain their definitions.


The resulting bounds form an explicit family: a seed stage is chosen once, before the clock and the counting
cutoff. Optimization over the later reference level is part of each bound. The exact product-profile bound
and the bound using conditional moments are both retained; their complete small-score comparison is proved
below. These refinements do not change _c_ 0.


**A** **smaller** **seed** **floor** **with** **its** **full** **variation** **cost**


Write _b_ old = 2 [25], and retain _C_ 6, _t_, and the original startup _N_ from Section 8. Define


_B_ 0 = 100000 _,_ _Bj_ +1 = _Bj_ + _⌊Bj/_ 100 _⌋,_ _w_ ( _B_ ) = _⌈_ (4096 _/_ 125) _B_ [3] _[/]_ [5] _⌉,_



_α_ = 100999 _/_ 100000 _,_ _h_ = 503 _/_ 500 _,_ _σ_ = 797 _/_ 2000 _,_ _ν_ = _hσ,_ _Ah_ = 10923000 _,_ _η_ = 1 _−_ _A_ _[−]_ _h_ [1] _[,]_

_a∗_ = 2314 _/_ 25 _,_ _E_ = _t −_ 134160956 _,_



(P.seed)



_V†_ ( _n_ ) = 2 _[E]_




- _νn_



_νn_ _[σ][n]_

1 _−_ _ν_ _[−]_ _[η]_ 1 _−_



1 _−_ _σ_




( _n ≥_ 200) _,_ Π _†_ = 1 _−_ 2 _[−]_ [2046] _._



At stage _j_, retain exactly the words of depth _Bj_ whose valuation sum differs from 2 _Bj_ by at most _w_ ( _Bj_ ),
with their original weights.


**Lemma** **12.1** **(paid** **persistence).** These seeds have total reference survival at least Π _†_ . Their marks are
physically realized at every positive odd root at least 2 [100000] . For every _n ≥_ 200, _V†_ ( _n_ ) bounds their entire
subsequent variation, uniformly over these roots. The finite graft and the ordinary-clock source construction
apply to every fixed finite admissible root pool above this height.


_Proof._ The floor recurrence gives _Bj_ _≥_ 100000 _α_ _[j]_ . Since (101 _/_ 100) [3] _< h_ [5],



_w_ ( _Bj_ ) _≤_ 32769 _h_ _[j]_ _,_ 1 + 2 

_i<j_



_w_ ( _Bi_ ) _≤_ _Ah_ ( _h_ _[j]_ _−_ _η_ ) _._ (P.tags)



For every _B_ _≥_ 100000, _w_ ( _B_ ) _/B_ _≤_ 32769 _/_ 100000. Thus each retained word has logarithmic displacement


_A −_ _B_ log2 3 _>_ (7231 _/_ 100000) _B_ _> B/_ 16 _._


Its inverse slope is below 2 _[−][B/]_ [16], and its offset is at most (3 _/_ 2) _[B]_ _−_ 1. At a parent at least 2 _[B]_ this offset is
less than half the parent. As _B/_ 16 _−_ 1 _≥_ 4 _⌊B/_ 100 _⌋_, induction and the offset composition formula give


_xj_ _≥_ 2 [100000] 16 _[B][j]_ _[−]_ [100000] _,_ _ω_ pre _≤_ 16 [100000] _[−][B][j]_ _,_ _C_ pre _<_ [32] _[<]_ [ 2][99999] _[.]_ (P.geometry)

29 [(3] _[/]_ [2)][100000]


63


The partial offsets are smaller, so the same argument realizes every prefix. Also log2 _xj_ _>_ 100000+(21 _/_ 4)( _Bj −_
100000), using [�] _i<j_ _[B][i]_ _[≥]_ [100(] _[B][j]_ _[−]_ [100000).] [Since] _[α]_ [200] _[>]_ [ 4,] [the] [stronger] [old] [height] [premise] _[x][j]_ _[≥]_ [16] _[B][j]_ [holds]

from stage 200.


The fixed-time geometric tail, with this wider window, gives


1 _−_ _pj_ _≤_ 2 exp _{−w_ ( _Bj_ ) [2] _/_ (4 _Bj_ + 3 _w_ ( _Bj_ )) _} <_ 2 _e_ _[−]_ [2048] _[α][j/]_ [5] _._


Here 4 + 3(32769 _/_ 100000) _<_ 5 and 4096 _/_ 125 _>_ 32. Since (1001 _/_ 1000) [5] _< α_, summing gives




[3048]
(1 _−_ _pj_ ) _<_ 2 _e_ _[−]_ [2048]








_[<]_ [ 2] _[−]_ [2046] _[.]_ (P.survival)
2048 _[<]_ [ (381] _[/]_ [128)2] _[−]_ [2048]



_j_



Finite products are at least one minus the sum of their deficits.


For variation, keep the full exponent _a∗_ from (M.powers). The degree-468 exponential-series term bounds
the window failure by _S∗Bj_ _[−][a][∗]_, where _S∗_ = 8 _·_ 468! _·_ 576 [468] _<_ 2 [8895] _< C_ 6. At the actual increment modulus

_q_ _≤_ 501 _Bj/_ 400, the boundary 16 [100000] 4 _[−][B][j]_ is at most one for _j_ _≥_ 200. The capacity coefficient is therefore
below 3(3 _/_ 2) [100000] . The signed increment argument of Section 7, with (P.tags), has coefficient at most


2 _Ah_ (3 _/_ 2) [100000] (2 _C_ 6 8 _[a][∗]_ + _S∗_ )100000 _[−][a][∗]_ _._


The exact guards


_σ_ [25] _α_ [2314] _>_ 1 _,_ 8 _[a][∗]_ _<_ 2 [278] _,_

2 _Ah_ (2 [279] + 1) _<_ 2 [279] _b_ old _,_ 3 [100000] _<_ 2 [158497] _,_ ( _b_ old _/_ 100000) _[a][∗]_ _<_ 2 [777]


bound it by 2 _[E]_ . Indeed 2 [279] _b_ old2 _[b]_ [old] ( _C_ 6 + 1) _/b_ _[a]_ old _[∗]_ [is] [the] [old] _[F][b]_ [times] [2] _[−]_ [100665798][;] [the] [remaining] [saving] [is]

2 _[−]_ [33495158] . Each increment is consequently bounded by 2 _[E]_ ( _ν_ _[j]_ _−_ _ησ_ _[j]_ ). Summing the positive terms proves
(P.seed), with its negative term retained.


For the graft, _ω_ pre _C_ app _→_ 0, so one common late splice has total offset below 2 [99999] + 1 _<_ 2 [100000] . The
original polynomial tag bound also bounds (P.tags). Transition and continuation errors still tend to zero,
while the recovered late height supplies their physical premise. The splice is fixed before the physical cutoff.
This verifies the changed interfaces to Sections 4–5. 

Call _n_ _eligible_ if

_n ≥_ 200 _,_ _V†_ ( _n_ ) _<_ 3 _/_ 100 _._ (P.eligible)


There are eligible stages because _ν_ _<_ 1. An explicit comparison witness is _n_ = _N_ _−_ _b_ old. In fact _N_ _>_ 2 _b_ old,
since _V_ (2 _b_ old) _>_ 1 by _t ≥_ 4 _b_ old and _λ >_ 1 _/_ 4. The rational guard _ν_ _< λ_, and 2 _/_ 5 _< ν_, give


_V†_ ( _N_ _−_ _b_ old) _<_ 2 _[−]_ [134160956] _ν_ _[−][b]_ [old] _V_ ( _N_ ) _<_ 2 _[−]_ [89421713] _<_ 3 _/_ 100 _._ (P.witness)


For the first comparison, bound the new tail above by _ν_ _[N]_ _[−][b]_ [old] _/_ (1 _−_ _ν_ ), and the old cubic tail below by
( _N_ + 1) [3] _λ_ _[N]_ _/_ (1 _−_ _λ_ ). Thus this witness does not depend on reconstructing a sequence of intermediate startup

improvements. Any earlier eligible stage remains an allowed, separately computable choice.


**Locating** **persistent** **mass** **on** **the** **root** **list**


Fix an eligible _n_, and put



_Bj,_ _a_ = _⌊Bn/_ 4 _⌋,_ _q_ = _D_ + _a,_ _K_ = 2 _·_ 3 _[q][−]_ [1] _,_ _H_ = 50001 _,_ _Rs_ = (4 _[s]_ _−_ 1) _/_ 3 _._ (P.rootdata)



_D_ =






_j<n_



List the indices _H_ _≤_ _s < H_ + 3 _[q]_ not divisible by three as _s_ 1 _< · · · < sK_ . Every _Rsi_ exceeds 2 [100000] and has
next odd iterate one; the roots are an admissible antichain.


The concatenated seed family has exactly depth _D_ . Its mark _g_ has payload _ρa_, so it is precisely the selected
density _AV,q_ of (T.selected), with no change of padding. If _p_ = [�] _j<n_ _[p][j]_ [,] [then]



0 _≤_ _g_ _≤_ _ρq,_ 

_r_ unit



( _ρq_ ( _r_ ) _−_ _g_ ( _r_ )) = _K_ (1 _−_ _p_ ) _,_ _p >_ Π _†._ (P.subdensity)



This is not a normalized conditional distribution. Fixed total depth and the equality _q −_ _D_ = _a_ are essential.


64


Let _V_ = _V†_ ( _n_ ) and _zi_ = ( _g_ ( _Rsi_ ) _−_ _V_ )+. These are persistent physical marks by Lemma 12.1. For 1 _≤_ _m ≤_ _q_,
write _Km_ = 2 _·_ 3 _[m][−]_ [1] . The identity _ν_ 3(4 _[u]_ _−_ 4 _[v]_ ) = 1 + _ν_ 3( _u −_ _v_ ) shows that _s �→_ _Rs_ mod 3 _[m]_ is a bijection of
one period and takes unit indices to unit residues. Hence _ρm_ ( _Rsi_ ) has period _Km_ and sum _Km_ over each
period. Nonnegativity gives a prefix sum at least _j −_ _Km_ . Reference mixing, in unit normalization, gives total
absolute discrepancy at most _Kϵm_ . Its negative part has mass at most _Kϵm/_ 2, since both full vectors have
total _K_ . Subtracting this loss and the entire selected deficit in (P.subdensity) therefore proves






_i≤j_



_zi_ _≥_ [(1 _−_ _V_ ) _j −_ _Km −_ _K_ (1 _−_ _p_ + _ϵm/_ 2)]+ _._ (P.prefix)



The coefficient has not been hidden in the choice _m_ = _a_ . From the definition of _E_, 2 _[E]_ _≥_ 2 [57264] ( _C_ 6 + 1). The
first positive term in the tail, _n ≥_ 200, and _h_ [200] _>_ 3 _/_ 2 give _V_ _>_ 2 [57263] _C_ 6 _σ_ _[n]_ . As _a ≥_ _Bn/_ 8 and _α_ _[−][a][∗]_ _< σ_,


_ϵa_ _≤_ _C_ 6 _a_ _[−][a][∗]_ _<_ 2 _[−]_ [56985] _V,_ _Ka/K_ = 3 _[−][D]_ _<_ 2 _[−]_ [2048] _._ (P.prefixerror)


Define the following exact rational quantities:


_γ_ = 1 _−_ _V,_ _E_ pre = _Ka_ + _K_ (2 _[−]_ [2046] + 2 _[−]_ [56986] _V_ ) _,_ _j_ 0 = _⌊E_ pre _/γ⌋_ + 1 _,_



_W_ pre( _n_ ) = max
_j∈{j_ 0 _,j_ 0+1 _}_



_γj −_ _E_ pre

_Rsj_



_,_ _sj_ = 50001 + _⌊_ (3 _j −_ 1) _/_ 2 _⌋._ (P.prefixscore)



Both candidates lie between 1 and _K_ . Indeed _E_ pre _/K_ _<_ 11 _·_ 2 _[−]_ [2049] and _γ_ _>_ 97 _/_ 100. For [¯] _j_ = _⌈K/_ 2 [2044] _⌉_,


( _γ_ [¯] _j −_ _E_ pre) _>_ (501 _/_ 800) [¯] _j_ _>_ [¯] _j/_ 2 _._


Before _j_ 0 the positive part vanishes. After _j_ 0 + 1 the numerator increases by a factor less than two at each
step, whereas consecutive unit roots increase by a factor greater than four. Thus (P.prefixscore) is exactly the
best single-prefix consequence of (P.prefixerror); it requires two comparisons, rather than enumerating the
root period.



Summation by parts, or just [�]



_i≤j_ _[z][i][/R][s]_ _i_ _[≥]_ [(][�]



_i≤j_ _[z][i]_ [)] _[/R][s]_ _j_ [,] [proves]



0 _< W_ pre( _n_ ) _≤_ 2 _[−]_ [100000] _<_ 2 _[−]_ [4096] _._ (P.scoredomain)


It is a valid score before _c_ is selected. Several prefix constraints could be combined to improve it; global
optimality is not asserted.


For comparison, rebuild the residue-complete blocks of Appendix C at height 2 [100000] . Their full-prefix budgets
are 49996 _,_ 49994 _,_ 49993; the prefix-specific corrections are unchanged. Their later states stay below the height,
their roots above it, and their compensated incoming valuations remain at least two. There are _J_ _<_ 2 [916] blocks.
Let _W_ mc( _n_ ) denote their old shared mean-and-cap score. A feasible allocation avoids the first _ℓ_ = _⌊K/_ (2 _J_ ) _⌋_
positions of every block and gives


_W_ mc( _n_ ) _≤_ ( _KJ/_ 2 [100000] )4 _[−][ℓ]_ _≤_ 2 _[−][ℓ]_ _,_ _ℓ> K/_ 2 [918] _._


To construct it, remove the union of these _Jℓ_ _≤_ _K/_ 2 positions in residue coordinates and distribute the
required mass with height at most two on the complement. The geometric root tails give the displayed cost.
The inherited cap exceeds two. Here _K_ _>_ 16 _J_ [2], so _K_ _≤_ _ℓ_ [2] _≤_ 2 _[ℓ]_ . The prefix witness above has _W_ pre( _n_ ) _>_ 2 _[−]_ [6¯] _[j]_,
with [¯] _j_ _≤_ _K/_ 2 [2043] and _H_ _≤_ [¯] _j_ . Consequently


_W_ pre( _n_ ) _>_ 2 _[K/]_ [2][919] _W_ mc( _n_ ) _._ (P.rootgain)


This compares guaranteed scores for the same finite pool; the scores cannot be added over their overlapping
roots.


**A** **radius-four** **source** **family** **and** **its** **stopping** **antichain**


Retain the terminal parameters _b, wb, lb, hb, eb, rb_ from Section 5. Replace its barrier and shift set by


_Hv_ ( _s_ ) = 2 _b_ + _⌈_ (log2 3)( _s −_ _b_ ) + _v⌉−_ _rb,_ _v_ _∈{j/b_ : 0 _≤_ _j_ _≤_ _b_ (2 _rb −_ 1) _}._ (P.barrier)


The single ceiling has error in [0 _,_ 1), also when _s_ _<_ _b_ . The endpoint inequalities _Hv_ ( _lb_ ) _≥_ 2 _lb_ + 2 _eb_ and
_Hv_ ( _hb_ ) _≤_ 2 _hb_ _−_ 2 _eb_ _−_ 1 prove the same two binomial-tail inclusions. The barrier is nondecreasing, so its
geometric overshoot argument is unchanged. Thus the reference deficit is at most 2 _e_ _[−][b/]_ [64000] + 2 _[−]_ [(] _[K]_ [cap][+1)] .


65


After the even-overshoot compression of Lemma 5.2, the endpoint satisfies


4
2 _[v]_ _L_ [+] _b_ [(] _[y]_ [)] _[ ≤]_ _[x <]_ 1 _−_ 8 _[−][b]_ [2] _[v][L]_ _b_ [+][(] _[y]_ [)] _[,]_ _L_ [+] _b_ [(] _[y]_ [) = (1] _[ −]_ [8] _[−][b]_ [)(4] _[/]_ [3)] _[b]_ [2] _[−][r][b]_ _[y.]_


The least mesh shift with 2 _[v]_ _L_ [+] _b_ [(] _[y]_ [)] _[ ≥]_ _[X]_ [therefore] [gives]


_X_ _≤_ _x < RbX,_ _Rb_ = 4 2 [1] _[/b]_ _/_ (1 _−_ 8 _[−][b]_ ) _−→_ 4 _._ (P.shell)


The common logarithmic interval loses only one unit of width. Its positive linear width and logarithmic
endpoint motion still cover all sufficiently large cutoffs. The new number of shift classes is at most 2 _b_ [2] +1 _≤_ _B_ [2],
where _b_ = _⌊θB⌋_ at the terminal stage and 0 _< θ_ _≤_ 1 _/_ 1000 is fixed. One must pay for all these classes. With
fixed _θ_ _>_ 0, _k_ = _⌈θB⌉_, and the fixed graft constants, their total error is bounded by


2
(P.shiftpayment)
3 _[P][t]_ [(] _[B]_ [ + 1)][2][(] _[C][∗]_ [+ 1)[] _[b]_ [(2] _[r][b][ −]_ [1) + 1]] _[{]_ [2] _[C]_ [6] _[/k]_ [6][ + 2] _[e][−][b/]_ [64000][ + 2] _[−]_ [(] _[e][b]_ [+1)] _[}]_ [ =] _[ o]_ [(1)] _[.]_


Its polynomial part is _Oθ_ ( _PtB_ _[−]_ [2] ). The original total-step allowance 481 _b/_ 100, fine-precision condition, and
_cθ_ _−_ _c_ 0 _<_ 3 _θ_ remain valid. This proves the source theorem with _RX_ _→_ 4, the same score, and every fixed
_c > c_ 0.


We will use one more producer property. At each fixed cutoff the selected odd sources form an antichain

for _U_ ( _x_ ) = (3 _x_ + 1) _/_ 2 _[ν]_ [2][(3] _[x]_ [+1)] . To see this, parse complete reversed histories at their fixed seed cuts, their
prefix-free transition, and their fixed number of prefix-free macro blocks. Comparable central words have the
same cuts and the same parent. The deterministic terminal shift at that parent is then the same. Compressed
terminal words still obey the first-crossing rule; a proper extension would already have crossed. The complete
word family is therefore prefix-free. If _U_ _[h]_ ( _x_ ) = _z_ for selected sources and _h >_ 0, distinct root owners contradict
the root antichain; the same owner contradicts prefix-freeness. All roots are visited before one, excluding a
cycle exception. This property follows from the actual construction, rather than from the reciprocal-weight
inequality alone. For a general fixed target, the same reasoning applies at all sufficiently large cutoffs. If that
target lies on a cycle, exclude its finite set of cycle states by increasing the cutoff; if it is not periodic, a path
cannot return from the target to a source that already reaches it. This uses no assumption that the target
itself reaches one.


**Conditional** **reference** **laws** **and** **a** **finite** **convex** **envelope**


Let _Xn_ be the mean-one law of _fn_ on either unit coset divided by its first-digit value _f_ 1( _a_ ). The two cosets
have the same normalized law, and _X_ 1 = 1. In the affine mixture (F.mixture), condition on the coarse residue
_Y_ mod 3 _[v]_ and a suffix word of length _v −_ 1. Its coefficient is 3 _[v][−]_ [1] _θwf_ 1( _aw_ ); these coefficients sum to _fv_ ( _Y_ ).
Each normalized fine fibre has law _Xu_ . Jensen for these actual coefficients gives


_Xu_ + _v−_ 1 _⪯_ cx _XuXv,_ _u, v_ _≥_ 1 _,_ (P.shared)


where the variables on the right are independent comparison variables. Zero coarse density gives zero
contributions, and the countably many words can be grouped by their finitely many induced maps before
Jensen. Projection gives _Xj_ _⪯_ cx _Xn_ for _j_ _≤_ _n_ . Consequently



_Hm/µ ⪯_ cx



_dm_



_i_ =1



_X_ 16 [(] _[i]_ [)] _[,]_ _µ_ = 8 _/_ 9 _,_ _dm_ = _⌈m/_ 15 _⌉._ (P.product)



The product is an envelope, not the distribution of independent physical Collatz paths.


Here is a compact finite replacement for _X_ 16. Use the upward recurrence of Section 9 at scale _S_ = 2 [48]

on its 3 [15] entries in the first unit coset. Spread each upper entry to its adjacent endpoints in the grid
_{_ 0 _} ∪{_ 2 _[−]_ [24] (17 _/_ 16) _[k]_ : 0 _≤_ _k_ _≤_ 378 _}_, preserving its mean. For a bin with one entry retain that entry itself. In
particular the two singleton values are


40016666875724526 _/S,_ 135156244001121987 _/S._


Bin counts and scaled sums determine these endpoint probabilities exactly. Remove the excess mean from
the smallest positive atoms, transferring the corresponding probability to zero and splitting at the threshold.
Denote the resulting 146-point probability law by _X_ _[♯]_, including its zero atom.


For clarity, this repair has a proof. If _U_ _≥_ _X_ 16 is the upper array and _V_ its mean-preserving endpoint
spread, put _X_ _[′]_ = ( _X_ 16 _/U_ ) _V_, with zero at _U_ = 0. Then _X_ 16 _⪯_ cx _X_ _[′]_ _≤_ _V_ . For any convex Φ, the slopes


66


(Φ( _v_ ) _−_ Φ(0)) _/v_ increase with _v_ _>_ 0. The chord bound shows that, among variables of mean one bounded

by _V_, retaining mean at the largest atoms maximizes every convex test. This is exactly the stated repair.
Singleton contractions preserve it: the removed excess is below both changed bins. Thus



_X_ 16 _⪯_ cx _X_ _[♯]_ _,_ _EX_ _[♯]_ = 1 _,_ _E_ ( _X_ _[♯]_ ) [33] _[/]_ [32] _<_ 10227 _/_ 10000 _,_ _E_



_√_

_X_ _[♯]_ _<_ 24 _/_ 25 _._ (P.envelope)



The last inequality also follows from (P.product) and _X_ 2 uniform on _{_ 8 _/_ 7 _,_ 11 _/_ 7 _,_ 2 _/_ 7 _}_, whose square-root mean
is less than 143 _/_ 150. Directed rational root enclosures certify the displayed finite moment; floating-point
values are not certificate premises.


A stronger conditional bound retains two digits. For _u_ _≥_ _h_ and _fh_ ( _a_ ) _>_ 0, let _Xu|h,a_ have values _fu_ ( _a_ +
3 _[h]_ _z_ ) _/fh_ ( _a_ ) under uniform fine lifts. In the suffix mixture of length _v −_ _h_, use coefficients _βw_ = 3 _[v][−][h]_ _θwfh_ ( _aw_ ).
Their sum is exactly _fv_ ( _Y_ ). Therefore



_a_ _EXu_ _[p]_



_Mp_ ( _u_ + _v −_ _h_ ) _≤_ _Mp_ ( _v_ ) max



_u|h,a_ _[,]_ _p ≥_ 1 _,_ _u, v_ _≥_ _h._ (P.conditional)



The maximum cannot be replaced by a uniform average of the fibres; their moments need not agree.


At _h_ = 2, the states 1 _,_ 4 _,_ 7 mod 9 have normalizers 8 _/_ 7 _,_ 11 _/_ 7 _,_ 2 _/_ 7; coset doubling accounts for the other unit
states. Split the same depth-sixteen histogram by these states, normalize each, and apply the mean-one repair
separately. Exact rational certificates give



_a_ _EX_ 16 [33] _|_ _[/]_ 2 [32] _,a_



max



16 [33] _|_ _[/]_ 2 [32] _,a_ _[< B]_ [:= 5101] _[/]_ [5000] _[,]_ _EX_ 2 [33] _[/]_ [32]



2 _< B._



A full block adds fourteen digits. Paying for the initial law and a possible partial last block yields


_E_ ( _Hm/µ_ ) [33] _[/]_ [32] _≤_ _B_ _[L][m]_ _,_ _Lm_ = 1 + _⌈_ ( _m −_ 1) _/_ 14 _⌉,_ _m ≥_ 2 _._ (P.conditionalfan)


The unconditional and three conditional histograms cover every entry of the same depth-sixteen array. Their
exact counts, sums, recurrence hashes, and rational moment enclosures are supplementary finite certificates;
they are not additional analytic assumptions.


The same finite laws also permit the order to depend on the required mass. Under size bias, their log means,
variances, and centered log radii, including the initial law, have the rational upper bounds


_h_ ad = 61623 _/_ 100000 _,_ _v_ ad = 3 _/_ 2 _,_ _c_ ad = 16 _/_ 9 _,_ _|_ log _X_ _−_ _EQ_ log _X| ≤_ 3 _c_ ad _._


Expanding the centered exponential and using _j_ ! _≥_ 2 _·_ 3 _[j][−]_ [2] gives a common log-moment bound. The conditional
recurrence, with its initial and partial blocks, yields



log _E_ ( _Hm/µ_ ) [1+] _[t]_ _≤_ _Lm_




- _v_ ad _t_ [2]
_h_ ad _t_ +

2(1 _−_ _c_ ad _t_ )




_,_ 0 _< t <_ 9 _/_ 16 _._ (P.adaptivemoment)



For 0 _< r_ _<_ 1, put _a_ = log(1 _/r_ ) and




~~�~~ 2 _Lmv_ ad _a −_ _c_ ad _a}._ (P.adaptivequery)



_t∗_ ( _m, r_ ) =



_√_

2 _a_
~~_√_~~
_Lmv_ ad + _c_ ad



~~_√_~~



_q_ ad( _m, r_ ) = _r_ exp _{−Lmh_ ad _−_
2 _a_ _[,]_



Hölder and exact minimization prove this allocation lower bound. At _r_ = 0 set it to zero; at _r_ = 1 use the
continuous values _q_ ad = _e_ _[−][L][m][h]_ [ad] and _t∗_ = 0. If _a ≤_ _Lm/_ 10 [6], the rational inequalities �3 _/_ 10 [6] + (16 _/_ 9)10 _[−]_ [6] _<_

177 _/_ 100000 and 32 log _B_ _>_ 639 _/_ 1000 give



_q_ ad( _m, r_ ) _≥_ _re_ _[−]_ [(309] _[/]_ [500)] _[L][m]_ _,_ _t∗_ ( _m, r_ ) _<_ 1 _/_ 32 _,_ log _[q]_ [ad][(] _[m, r]_ [)]

_r_ [33] _B_ _[−]_ [32] _[L][m]_ _[>]_ [ (21] _[/]_ [1000)] _[L][m]_ [ + 32] _[a.]_



The square-root and residual penalties are retained in the query. Its leading exponent per reference level
is _h_ ad _/_ 14, about 0 _._ 0440164, compared with 32 log _B/_ 14, about 0 _._ 0457113, for the fixed-order query. The
following recipe keeps both orders.


**A** **closed** **conditional** **matrix** **with** **its** **tilt** **cost**


The conditional maximum can be sharpened by retaining the state vector. Fix _v_ = 16 and _A_ = _{_ 1 _,_ 4 _,_ 7 _}_ mod 9.
Let _qa_ equal _f_ 2 on the pair _{a,_ 2 _a_ mod 9 _}_ and vanish elsewhere, and let _βa_ be its image under _v −_ 2 original
positive linear reference transfers. These fields sum to _fv_ . For _b ∈_ _A_, define




- _t_
_,_ _t ≥_ 0 _._ (P.statematrix)



1
T _v_ ( _t_ ) _ba_ =
3 _[v][−]_ [2] _f_ 2( _b_ )




 

_Y ∈Gv_
_Y ≡b_ (9)



_βa_ ( _Y_ )




- _fv_ ( _Y_ )
_f_ 2( _b_ )


67


Zero density contributes zero. If _eu_ ( _a,_ 1 + _t_ ) = _EXu_ [1+] _|_ 2 _[t]_ _,a_ [,] [conditional] [Jensen] [on] [each] _[b]_ [-fibre] [gives] [the]

componentwise inequality

_**e**_ _u_ + _v−_ 2(1 + _t_ ) _≤_ T _v_ ( _t_ ) _**e**_ _u_ (1 + _t_ ) _,_ _u ≥_ 2 _._ (P.stateclosure)


The suffix length is fixed, so one matrix can be iterated.


At _t_ = 0, every row is _π_ = (8 _/_ 21 _,_ 11 _/_ 21 _,_ 2 _/_ 21), for every _v_ _≥_ 3. Indeed the depth-one projection of _qa_ is _πaf_ 1.
Commutation of the linear transfer with uniform projection therefore gives the depth-two projection _πaf_ 2
after the suffix transfers. The identity _Lϕ_ (2 _y_ ) = 2 _Lϕ_ ( _y_ ) for _y_ _≡_ 1 (mod 3) follows by shifting the geometric
summation index; its omitted term has the wrong integrality residue. It identifies the paired conditional
moments. Thus the rank-one order-one matrix and the closure follow from the actual transfer, rather than
from a numerical transition model.


The three repaired state laws have size-biased entropy upper bounds



_h_ 1 = _h_ 7 = 423112 _/_ 10 [6] _,_ _h_ 4 = 616230 _/_ 10 [6] _,_ _h_ st =






_a_



_πaha_ = 220193 _/_ 420000 _._



Set _da_ = _ha_ _−_ _h_ st and _wa_ ( _t_ ) = 1 + _tda_ . Then _π_ _· d_ = 0 and _|da|_ _<_ 1 _/_ 5. For an actual conditional law
_X_ = _f_ 16 _/f_ 2( _b_ ), the positive transfer bound gives _X_ _<_ 2 [18] . Under its size bias put _Z_ = log _X_ . Convex-order
domination supplies _EQZ_ _≤_ _hb_ _<_ 1. The inequalities _x|_ log _x| ≤_ 1 _/e_ and _x_ (log _x_ ) [2] _≤_ 4 _/e_ [2] on 0 _< x <_ 1 give
_EQ|Z| <_ 2 and _EQ_ ( _Z−_ ) [2] _<_ 1. For 0 _< t ≤_ 1 _/_ 36, Taylor’s remainder and _e_ [18] _[t]_ _<_ 2 imply






_a_



T _v_ ( _t_ ) _ba_ _≤_ 1 + _thb_ + 325 _t_ [2] _,_






_a_



_|_ T _v_ ( _t_ ) _ba −_ _πa| <_ 4 _t._



Consequently

T _v_ ( _t_ ) _w_ ( _t_ ) _≤_ [1 + _h_ st _t_ + 330 _t_ [2] ] _w_ ( _t_ ) _,_ 0 _< t ≤_ 1 _/_ 36 _._ (P.statevector)


To check the constants, the left side is at most 1 + _thb_ + 326 _t_ [2] ; the right side is at least 1 + _thb_ + (330 _−_ 1 _/_ 5 _−_
330 _/_ 180) _t_ [2] . This pays the tilted weights explicitly.


Iterate from _**e**_ 2 = **1**, and use projection to pad a partial last block. The initial law has entropy below
17 _/_ 100; (P.adaptivemoment)’s centered estimate gives its log moment at most (17 _/_ 100) _t_ + _t_ [2] here. Also
log( _w_ max _/w_ min) _<_ (1 _/_ 2) _t_ . With _Lm_ = 1 + _⌈_ ( _m −_ 1) _/_ 14 _⌉_, this proves


log _E_ ( _Hm/µ_ ) [1+] _[t]_ _≤_ [ _h_ st _Lm_ + 67 _/_ 100] _t_ + 330 _Lmt_ [2] _,_ 0 _< t ≤_ 1 _/_ 36 _._ (P.statemoment)


For 0 _< r_ _<_ 1, _a_ = log(1 _/r_ ), define



_t_ st( _m, r_ ) = min _{_ 1 _/_ 36 _,_




- _a/_ (330 _Lm_ ) _},_ _q_ st( _m, r_ ) = _r_ exp _{−h_ st _Lm −_ 67 _/_ 100 _−_ _a/t_ st _−_ 330 _Lmt_ st _}._



(P.statequery)
This is Hölder’s allocation query with the paid order constraint. Its last two penalties are 2 _[√]_ 330 _Lma_ when
_a ≤_ 330 _Lm/_ 1296, and 36 _a_ + 330 _Lm/_ 36 otherwise. Set it to zero at _r_ = 0; at _r_ = 1, use _e_ _[−][h]_ [st] _[L][m][−]_ [67] _[/]_ [100] and
order zero. If _a ≤_ _Lm/_ 10 [8], rational bounds give


_q_ st( _m, r_ ) _≥_ _r_ exp _{−_ (66 _/_ 125) _Lm −_ 67 _/_ 100 _}._


The leading exponent per level is _h_ st _/_ 14, about 0 _._ 0374478. This is a smaller exponential ceiling, with the
initial and square-root costs retained. It does not assert subexponential moment growth.


**Factored** **moment** **queries** **and** **the** **retained** **complementary** **branch**


For a finite mean-one law _X_ = _X_ _[♯]_, put _M_ ( _t_ ) = _EX_ [1+] _[t]_, _M∞_ = max _X_, _t >_ 0. For each positive upper tail let
_Ai_ = _E_ [ _X_ 1 _X≥xi_ ] and _Pi_ = Pr( _X_ _≥_ _xi_ ), and set



_A_ [1+] _i_ _[t]_
_i_



_BX_ ( _t_ ) = max




[1+] _i_ _[t]_ _/Pi_ _[t]_



_i_ _[t][,]_ _ct_ = _t_ _[t]_ _/_ (1 + _t_ ) [1+] _[t]_ _._



Writing the hinge as the maximum of its tail lines proves



sup

_s>_ 0



_s_ _[t]_ _E_ ( _X_ _−_ _s_ )+ = _ctBX_ ( _t_ ) _,_ _BX_ ( _t_ ) _< M_ ( _t_ ) _._



The strict inequality is Hölder on each tail and strict convexity on the full nonconstant positive support.
Conditioning on one factor of a _d_ -fold product bounds its hinge by _ctBX_ ( _t_ ) _M_ ( _t_ ) _[d][−]_ [1] _s_ _[−][t]_ .


68


A second bound controls the concentration of its logarithm under the tilted law _Qt_ ( _x_ ) = _x_ [1+] _[t]_ Pr( _X_ = _x_ ) _/M_ ( _t_ ).
Fix two distinct positive atoms _x < y_, put ∆= log( _y/x_ ), and set


_αt_ = 2 min _{x_ Pr( _X_ = _x_ )( _x/M∞_ ) _[t]_ _, y_ Pr( _X_ = _y_ )( _y/M∞_ ) _[t]_ _}._


This positive number is at most twice either corresponding tilted probability. A tilted factor contains a fair
two-point component with probability _αt_ . Among _d_ factors its count is Bin( _d, αt_ ). Chebyshev bounds the
event with fewer than _αtd/_ 2 such components by 4 _/_ ( _αtd_ ); off that event the largest lattice atom is at most
2 _/_ _[√]_ _αtd_ . The unimodal function _gt_ ( _v_ ) = ( _e_ _[−][tv]_ _−_ _e_ _[−]_ [(] _[t]_ [+1)] _[v]_ )1 _v>_ 0 has supremum _ct_ and integral 1 _/_ [ _t_ ( _t_ + 1)]. Its
lattice sum is at most 2 _ct_ + 1 _/_ [∆ _t_ ( _t_ + 1)], by comparison with integrals on either side of the maximum. The
resulting hinge coefficient is




_,_



4 2
_Rd_ ( _t_ ) = ~~_√_~~
_αtd_ [+] _αtd_




- 1
2 +
_ct_ ∆ _t_ ( _t_ + 1)



_Cd_ ( _t_ ) = min _{BX_ ( _t_ ) _M_ ( _t_ ) _[d][−]_ [1] _,_ _M_ ( _t_ ) _[d]_ _Rd_ ( _t_ ) _},_

_qt_ ( _d, r_ ) = _r_ [1+1] _[/t]_ _Cd_ ( _t_ ) _[−]_ [1] _[/t]_ _,_ _q_ fac( _d, r_ ) = sup

_t>_ 0



(P.factored)



_qt_ ( _d, r_ ) _._



Set both queries to zero when _r_ = 0. These are lower bounds for the product allocation profile. They retain
the ordinary moment query since _BX_ ( _t_ ) _<_ _M_ ( _t_ ). At the top-atom endpoint the _t_ _→∞_ limit is _r/M∞_ _[d]_ [;] [at]

_r_ = 1 the zero-order factor limit is also retained. No claim of a strict scalar gain is made where the old moment
query already equals the exact top-atom profile. The two atoms may, for definiteness, be the positive-atom
indices 33 and 97, starting at zero, in the sorted certificate.


We retain the old complementary information as well. Put _L_ = 2 log 2, _p_ 16 _,m_ = ( _W_ _−_ _Lµϵm_ )+, and



_τ_ = (1 + 2 [3] _[/]_ [2] ) _/_ 3 _,_ _γ_ 15 = 160514 _/_ 91153 _,_ _Jf_ = _µ_ [3] _[/]_ [2] _/τ,_ _B_ _[′]_



_m_ [best] _, Jf_ _γ_ 15 _[⌊][m/]_ [15] _[⌋]_



15 _b_ 1+( _m_ mod 15) _}._



_m_ _[′]_ [= min] _[{B]_ _m_ [best]



Here _bi_ and _Bm_ [best] are the fractional rows and fan ceiling of Sections 9–10. Formula (P.shared) proves this

ceiling: each length-sixteen block adds fifteen digits, and 638071 _/_ 500000 _< τ_ is the denominator used to form
_γ_ 15. For _p_ 16 _,m_ _>_ 0, define







_p_ [3]

[comp] _m_ ( _W_ ) _,_







16 _,m_
_L_ [2] [ _Bm_ _[′]_ _−_ ( _µ −_ _p_ 16 _,m/L_ ) [3] _[/]_ [2] ] [2]



_,_ (P.complement)



_u_ ov _,_ m = max



_u_ [comp]



and set it to zero otherwise. It is a valid harmonic-mass lower bound also for the new smaller shell. For
_m ≥_ 60, its explicit decreasing bound is


_Um_ ( _W_ ) = 64 _W_ [2] (7 _/_ 8) _[m]_ + (3 _/_ 2) _W_ (2 _/_ 3) _[m]_ + 16 _W_ [3] _γ_ 15 _[−]_ [2(] _[⌊][m/]_ [15] _[⌋−]_ [1)] _._ (P.oldtail)



_m_ _[′]_ _[≥]_ _[J][f]_ _[γ]_ 15 _[⌊][m/]_ [15] _[⌋−]_ [1]



For the last term, _B_ _[′]_



For the last term, _Bm_ _[′]_ _[≥]_ _[J][f]_ _[γ]_ 15 _>_ 2 _µ_ [3] _[/]_ [2] ; the first two terms are the maximum and second-moment

branches. The shared complementary branch dominates the older fractional branches.



**A** **single** **density** **recipe** **retaining** **the** **completed** **refinements**


The harmonic capacity of the new shell is _T_ = log 2, rather than 2 log 2. At fixed _m ≥_ 2 define


_pm_ = ( _W_ _−_ _µTϵm_ )+ _,_ _rm_ = _pm/_ ( _µT_ ) _,_ _dm_ = _⌈m/_ 15 _⌉,_

_q_ con _,_ m = _rm_ [33] _[B][−]_ [32] _[L][m][,]_

_q_ ad _,_ m = _q_ ad( _m, rm_ ) _,_ _q_ st _,_ m = _q_ st( _m, rm_ ) _,_


_um_ = max _{u_ ov _,_ m _,_ _Tq_ fac( _dm, rm_ ) _,_ _Tq_ con _,_ m _,_ _Tq_ ad _,_ m _,_ _Tq_ st _,_ m _}._ (P.mass)

The actual finite census coefficient is 3 _[m]_ _/X_ + [1] 2 [log] _[ R][X]_ [,] [before] [taking] [the] [cutoff] [limit.] [Thus] _[p][m]_ [includes] [the]

changed mixing loss; it is not obtained by replacing a finite capacity by its limit prematurely. For _W_ _≤_ 2 _[−]_ [4096],
all the displayed masses are at most _W/µ <_ log(9 _/_ 8).


At cutoff _Y_, put _Xj_ = _Y/_ 4 _[j]_ . An odd source at _x_ = _Xjt_, 1 _≤_ _t <_ 4, has at least



_dj_ ( _t_ ) =




2 _j,_ 1 _≤_ _t <_ 2 _,_

2 _j −_ 1 _,_ 2 _≤_ _t <_ 4


69


dyadic multiples below _Y_ . The minimal relaxed cost of harmonic mass _u ≤_ log(9 _/_ 8) in one band is



1 [seq] ( _u_ ) = 2( _e_ _[u]_ _−_ 1) _,_ _Jj_ [seq]



_J_ [seq]



_j_ [seq] ( _u_ ) = _j_ ( _e_ [2] _[u]_ _−_ 1) ( _j_ _≥_ 2) _._



At _j_ = 1, the bottoms of the two half-bands have the same cost per harmonic mass and must be filled together.
For _j_ _≥_ 2, filling the lower half alone suffices on this mass range. Summation gives



_D_ 4( _u_ ) =




- 4 _[−][j]_ _Jj_ [seq] ( _u_ ) = [1] 2 [(] _[e][u][ −]_ [1) +] 36 [7] [(] _[e]_ [2] _[u][ −]_ [1)] _[,]_ 89 _[u][ ≤D]_ [4][(] _[u]_ [)] _[ ≤]_ [2] _[u.]_ (P.radial)

_j≥_ 1



This proves a factor at least 6575 _/_ 2176 _>_ 3 over the old radius-sixteen conversion at the same positive mass.
The capacity change also improves every profile branch: if _ri_ = _pi/_ ( _µTi_ ), then _r_ 4 _≥_ 2 _r_ 16, and convexity of a
profile _P_, with _P_ (0) = 0, gives _T_ 4 _P_ ( _r_ 4) _≥_ _T_ 16 _P_ ( _r_ 16).


For _t >_ 0, define the radial power mean




- 4




_[ds]_

[ _dj_ ( _s_ ) _s_ ] _[−][t]_
1 _s_



_s_




_−_ 1 _/t_

_._ (P.powermean)



_M−t,j_ =




- 1

2 _T_



It is at most its geometric-mean limit 2 ~~�~~ 2 _j_ (2 _j −_ 1) _≤_ 4 _j_ . The complete band bound is



_Jj_ [seq] ( _um_ ) _,_



_,_



_∞_ _[−][d][m]_ _Jj_ [seq]



_M_ _[−][d][m]_



_j_ ( _Trm_ ) _,_



_T_ sup



_M−t,jqt_ ( _dm, rm_ ) _,_



_Fj,m_ = max

















_t>_ 0

_T_ _M−_ 1 _/_ 32 _,jq_ con _,_ m _,_

_T_ _M−t∗_ ( _m,rm_ ) _,jq_ ad _,_ m _,_

_T_ _M−t_ st( _m,rm_ ) _,jq_ st _,_ m







(P.bandrecipe)



_Cm_ = 

_j≥_ 1



4 _[−][j]_ _Fj,m._



All terms are zero at _rm_ = 0. This shorter maximum retains the earlier moment, adaptive-order, factoredhinge and singleton-refinement bounds: their moment queries are bounded by _q_ fac, their caps by _M∞_, and
their sequential terms by _um_ . More explicitly, the two chosen atoms and their size-biased probabilities are
unchanged by the singleton refinement, while the maximum decreases. Thus its tilted-mixture probability
increases, and both hinge coefficients decrease. The inherited entropy query is bounded by the _t_ = 1 _/_ 32 term,
since _E_ ( _X_ _[♯]_ ) [33] _[/]_ [32] _<_ 10227 _/_ 10000 _<_ 8423 _/_ 8192 and _rm_ _≥_ 2 _r_ 16 _,m_ . These observations also cover the previous
adaptive and fixed-order branches. No competing branch is discarded.


Here is the direct source-to-count justification. Put _ox_ = _xax_ _≤_ 1. For _λ, ζ_ _≥_ 0,




    
_−_ _dj_ ( _x/Xj_ )



+




- _λHm_ ( _x_ ) + _ζ_
_x/Xj_



_._



_oxdj_ ( _x/Xj_ ) _≥_ _ox_



_λHm_ ( _x_ ) + _ζ_

_x/Xj_




_−_



Sum the last term over all odd integers in the band. Each coarse residue class has spacing 2 _·_ 3 _[m]_ . Integral
comparison on the two monotone half-bands has error at most 2 _·_ 3 _[m]_ sup _ψ_, where _ψ_ is that positive-part
function. This is _o_ ( _Xj_ ) at fixed _m, λ, ζ_ . Convex-order domination bounds its averaged penalty; inserting the
hinge bound from (P.factored) gives the third term of (P.bandrecipe). Hölder with (P.conditionalfan) gives
the fourth; (P.adaptivemoment) gives the fifth and (P.statemoment) the sixth. At zero order the power mean
is interpreted by its geometric-mean limit. A mean-one law bounded by _M∞_ _[d][m]_ [is] [convex-dominated] [by] [the] [law]
taking that value with probability _M∞_ _[−][d][m]_ and zero otherwise; its band allocation is the second term. The first
term is (P.radial). These arguments concern actual source occupations and assume no favourable distribution
of physical sources.




_[d][m]_

_i_ =1 _[X]_ 16 [(] _[i]_ [)]



The stronger exact product-profile alternative remains available. For _Ym_ = [�] _i_ _[d][m]_



16 [,] [define]



_PYm_ ( _r_ ) = min _u_ [ex] _m_ [= max] _[{][u]_ [ov] _[,]_ [m] _[, TP][Y]_ _m_ [(] _[r][m]_ [)] _[}][,]_
0 _≤a≤_ 1 _,_ _E_ [ _aYm_ ] _≥r_ _[E]_ [[] _[a]_ []] _[,]_








[1] - 4

2 _[E]_



_,_




- _λµYm_ + _ζ_ 
_−_ _dj_ ( _s_ )
_s_




- _λµYm_ + _ζ_

_−_ _dj_ ( _s_ )
_s_



+




 
_ds_



_Jj_ ( _p, u_ ; _Ym_ ) = sup

_λ,ζ≥_ 0



_λp_ + _ζu −_ [1]



1



(P.exactprofile)



_C_ ex( _W_ ) = max

_m≥_ 2




- 4 _[−][j]_ _Jj_ ( _pm, u_ [ex] _m_ [;] _[ Y][m]_ [)] _[.]_

_j≥_ 1


70


The same census proves this bound. Equivalently, _Jj_ minimizes the band cost over occupations with marked
mass at least _p_ and harmonic mass at least _u_ . Finite support and weak-* compactness give primal attainment;
a strictly feasible constant occupation gives duality for our interior mass range. The dual also attains its
maximum: its objective is at most (3 _j −_ 1) _−_ _λ_ ( _µT_ _−_ _p_ ) _−_ _ζ_ ( _T_ _−_ _u_ ). Its separate residue-then-radius relaxation
is _Jj_ [seq] (max _{u, TPYm_ ( _r_ ) _}_ ). Equality occurs exactly when that harmonic mass already supplies _p_ at the mean

marker _µ_ . Thus retaining residue and radius can strictly improve the separate relaxations.


The exact-profile and conditional branches use different information. The small-score comparison
(P.adaptivegain) below pays for both complete alternatives, without assuming an ordering of their individual

bands.


**Additional** **sources** **with** **paid** **overlap** **and** **the** **same** **clock**


Fix finitely many bands and trim their actual sources to


_Aj_ = _SXj_ _∩_ [ _Xj,_ 4 _Xj_ _−_ 1) _._


The removed harmonic mass is [1] 2 [log][(] _[R][X][j]_ _[/]_ [4) +] _[ O]_ [(1] _[/X][j]_ [) =] _[ o]_ [(1).] [Trim] [after] [the] [fine-to-coarse] [comparison:] [at]

fixed _m_, the removed coarse marked mass is at most max _Hm_ times this loss. Each _Aj_ remains an odd-orbit
antichain.


For _x ∈_ _Aj_, _j_ _≥_ 3, choose ( _e, r_ ) = (2 _,_ 1) if _x <_ 2 _Xj_, and ( _e, r_ ) = (1 _,_ 2) otherwise. There is a unique _k_ _∈{_ 0 _,_ 1 _,_ 2 _}_
with _x_ + _k_ _≡_ _r_ (mod 3). Set



_y_ = 4 _[k]_ _x_ + (4 _[k]_ _−_ 1) _/_ 3 _,_ _z_ = (2 _[e]_ _y −_ 1) _/_ 3 _,_ _b_ = _j −_ _k,_ _f_ ( _x_ ) =




_y,_ _y_ _∈/_ _Ab,_
(P.fresh)
_z,_ _y_ _∈_ _Ab._



Both _y, z_ are odd integers in the same band [ _Xb,_ 4 _Xb_ ); the unit-width trim pays the additive upper-end offsets.
The residue choice gives integrality of _z_, and


_U_ ( _y_ ) = _U_ ( _x_ ) _,_ _U_ ( _z_ ) = _y,_ _ν_ 2(3 _z_ + 1) = _e._


If _y_ _∈_ _Ab_, its predecessor _z_ cannot be in _Ab_ by the antichain property. Hence _f_ ( _x_ ) is outside every selected _Ai_ .


For one base band the map is injective. Different _k_ have disjoint target bands. Within fixed _k_, each output
type determines its input. For _k_ _≥_ 1, _y_ -outputs have valuation at least three whereas _z_ -outputs have valuation
one or two; they cannot collide. For _k_ = 0, _y_ = _x_ is already selected and only the _z_ -case occurs. Use base
bands _j_ = 3 _,_ 6 _,_ 9 _, . . ._ ; their target triples are disjoint. All fresh odd cores and their dyadic towers are therefore
distinct from one another and from the original towers.


Choose _c_ 0 _< c_ _[′]_ _< c_ for the source theorem. For large _x_, the shared next odd iterate and the one added inverse
step give

_τ_ 1( _f_ ( _x_ )) _≤_ _c_ _[′]_ log _x_ + 7 _≤_ _c_ _[′]_ log _f_ ( _x_ ) + 7 + _c_ _[′]_ log 2 _._


The fixed additive cost is absorbed by ( _c −_ _c_ _[′]_ ) log _f_ ( _x_ ) as _Y_ _→∞_ with finitely many bands fixed. Dyadic
closure uses _c_ log 2 _>_ 1. The same upper inequalities hold for a fixed target once _x_ exceeds it; no target-to-one
orbit assumption is introduced.


At level _m_, # _Aj_ _≥_ _Xj_ ( _um −_ _o_ (1)). Each fresh output from base band _j_ has at least 2 _j −_ 5 dyadic multiples
below _Y_ . The additional density contribution is consequently



23
(6 _n −_ 5)4 _[−]_ [3] _[n]_ =
1323 _[u][m][.]_



_um_






_n≥_ 1



This is an integer injection, not a new reference mark. Define



_C_ 1( _W_ ) = max



_C_ 2( _W_ ) = max
_m≥_ 2 _[C][m][,]_ _m≥_ 2



_C_ rev( _W_ ) = max _{C_ ex( _W_ ) _, C_ 2( _W_ ) _}._
_m≥_ 2 _[{][C][m]_ [ + (23] _[/]_ [1323)] _[u][m][}][,]_



(P.finalrecipe)


**Theorem** **12.2** **(refined** **quantitative** **convergence).** For every eligible seed stage _n_, and every _c > c_ 0,


_d_ ( _Gc_ ) _≥_ max _{c_ comp( _WF_ [joint] ) _, C_ rev( _W_ pre( _n_ )) _} >_ 0 _._ (P.density)


For any admissible fixed-target pool realized by the same source construction and supplying a score _W_ in
the same small-score domain, the counting conclusion _d_ ( _Gc_ ( _y_ )) _≥C_ rev( _W_ ) also holds. The explicit canonical
prefix score above is for target one.


71


_Proof._ Lemma 12.1 and (P.prefixscore) supply persistent root marks. The fixed-pool graft and (P.shell)

supply the actual source families. Use the census and mass bounds for finitely many trimmed bands, then
let the physical cutoff tend to infinity. Take arbitrarily close fixed dual or moment witnesses before that
limit. Send the fixed graft tolerance to zero, and then increase the finite band collection. All counts are
nonnegative; distinct odd cores have disjoint dyadic towers. This proves both alternatives in (P.finalrecipe).
The earlier density theorem remains valid independently, giving the maximum in (P.density). The pool, score
and reference level precede the choice of clock. 

**Comparisons,** **approximation,** **and** **scope**


Since _Fj,m_ _≤_ 8 _jum_, one has _Cm_ _≤_ (32 _/_ 9) _um_ . At an attaining level of the complete _C_ 1 formula,


_C_ 2( _W_ ) _≥_ [4727] (P.freshgain)

4704 _[C]_ [1][(] _[W]_ [)] _[.]_


Thus 23 _/_ 4704, approximately 0 _._ 48895%, is the last counting improvement only. It is not the combined
improvement of this section, nor a measurement of the density of convergent integers.


For comparison with the previous complete factored formula, omit only the conditional queries and their joint
terms in (P.mass)–(P.bandrecipe), calling the result _C_ 0. For 0 _< W_ _≤_ 2 _[−]_ [4096],


_C_ 1( _W_ ) _>_ (508 _/_ 263) _C_ 0( _W_ ) _._ (P.conditionalgain)



Here is a direct comparison paying for every branch. Let _A_ = log2(1 _/W_ ), and let _m_ attain _C_ 0( _W_ ) _>_ 0.
Then _m_ _>_ 2 [(] _[A][−]_ [9)] _[/]_ [95] _>_ 2 [43] by the lower error envelope. Set _d_ = _⌈m/_ 15 _⌉_, _k_ = _⌈_ 1001 _m/_ 1000 _⌉_, and _P_ =
_P_ [�] _d_ [Under] [the] [size-biased] [single-factor] [law,] _[E]_ [ log] _[ X]_ _[♯]_ _[>]_ [277] _[/]_ [400] [and] _[|]_ [ log] _[ X]_ _[♯][|]_ _[<]_ [8;] [these] [are]

_i_ =1 _[X]_ _[♯]_ [(] _[i]_ [)][(] _[r][m]_ [).]

rationally enclosed properties of the finite certificate. Chebyshev _√_ supplies a product size-biased event of mass
at least 3 _/_ 4 on which the product exceeds exp( _d_ (277 _/_ 400) _−_ 16 _d_ ). A fraction of that event carrying mass

_rm_ _<_ 1 _/_ 25 is feasible for the profile, so



_d_ [Under] [the] [size-biased] [single-factor] [law,] _[E]_ [ log] _[ X]_ _[♯]_ _[>]_ [277] _[/]_ [400] [and] _[|]_ [ log] _[ X]_ _[♯][|]_ _[<]_ [8;] [these] [are]

_i_ =1 _[X]_ _[♯]_ [(] _[i]_ [)][(] _[r][m]_ [).]



_√_



_√_

_P_ _≤_ _rm_ exp _{−d_ (277 _/_ 400) + 16



_d}._



Every band of _C_ 0 is at most _Jj_ [seq] ( _u_ ov _,_ m) + 8 _jTP_ . The error scaling gives _pk_ _≥_ _W/_ 1001, _rk_ _≥_ _W/_ 1001, whereas

_rm_ _<_ 2 _W_ . Using log _B_ _<_ 1 _/_ 50, log 1001 _<_ 7, and the initial and remainder factor in _Lk_, one obtains


log( _q_ con _,_ k _/P_ ) _> m/_ 5000 _−_ 32 _A −_ 234 _>_ 4 _._


The last inequality follows at _A_ = 4096 from _m >_ 2 [43] and then from monotonicity of 2 [(] _[A][−]_ [9)] _[/]_ [95] _/_ (32 _A_ + 238).
To cover the complementary branch directly, (P.oldtail) and 7 _/_ 4 _< γ_ 15 _<_ 2 give _u_ ov _,_ m _<_ 322 _e_ _[−][m/]_ [15] . The same
conditional query obeys





_> m/_ 50 _−_ 33 _A −_ 240 _>_ 4



log




- _Tq_ con _,_ k
_u_ ov _,_ m



whenever _u_ ov _,_ m _>_ 0; a zero value needs no division. Thus _q_ con _,_ k _>_ 16 _P_ and _Tq_ con _,_ k _>_ 16 _u_ ov _,_ m. It follows that
_C_ 0( _W_ ) _<_ (25 _/_ 72) _Tq_ con _,_ k, whereas _C_ 1( _W_ ) _≥_ (8 _/_ 9) _Tq_ con _,_ k. Their ratio exceeds 64 _/_ 25 _>_ 508 _/_ 263, proving the
stated conservative comparison without assuming a winning old moment order.


The adaptive orders also give strict comparisons with complete formulas. Let _C_ 28 be _C_ 2 with both adaptive
queries and their joint terms omitted, and let _C_ 29 omit only the state-vector query and its joint term. Write
_B_ 28 = max _{C_ ex _, C_ 28 _}_ . For 0 _< W_ _≤_ 2 _[−]_ [4096], put _A_ = log2(1 _/W_ ) and _RA_ = 2 [(] _[A][−]_ [9)] _[/]_ [95] . Then


_C_ 29( _W_ ) _> e_ _[R][A][/]_ [1000] _B_ 28( _W_ ) _,_ (P.adaptivegain)


_C_ 2( _W_ ) _> e_ _[R][A][/]_ [250] _C_ 29( _W_ ) _> e_ _[R][A][/]_ [200] _B_ 28( _W_ ) _._ (P.stateweightedgain)


These compare complete lower-bound formulas at the same score.


We first bound the actual product-profile alternative in the required direction. The depth-sixteen original-law

entropy certificate gives

_EQ_ log _X_ 16 = _D_ 1(16) _−_ (2 _/_ 3) log 2 _>_ 69 _/_ 100 _._


Moreover _X_ 16 _≤_ 2 [16], so its size-biased log variance is below 16 [2] + 1 = 257: the positive log is below sixteen,
and the negative second moment is at most 4 _/e_ [2] _<_ 1. Chebyshev and 257 _/_ 34 [2] _<_ 1 _/_ 4 therefore give

_Pm_ [actual] := _PYm_ ( _rm_ ) _≤_ _rme_ _[−]_ [(69] _[/]_ [100)] _[d][m]_ [+34] ~~_[√]_~~ _[d][m]_ _._ (P.actualprofileupper)


72


A fractional occupation on the size-biased event proves this bound; its probability is at least 3 _/_ 4 _> rm_ . In
each exact joint band, an occupation depending only on the product has cost (3 _j_ _−_ 1) _Pm_ [actual] . Taking its

pointwise maximum with the sequential occupation supplying _u_ ov _,_ m preserves both mass constraints. Since

- _j≥_ 1 [4] _[−][j]_ [(3] _[j][ −]_ [1) = 1,] [the] [complete] [exact] [level] [is] [at] [most]



_D_ 4( _u_ ov _,_ m) + _Pm_ [actual]



_m_ [actual] _≤_ 2 _u_ ov _,_ m + _Pm_ [actual]



_m_ _._



Let _Pm_ _[♯]_ [be] [the] [repaired] [product] [profile] [used] [above.] [Thus] [both] [old] [complete] [alternatives] [at] [level] _[m]_ [are] [at]

most four times



max _{u_ ov _,_ m _, TP_ _[♯]_



_m_ [ actual] _, Tq_ con _,_ m _},_ (P.oldrecipeupper)



_m_ _[♯]_ _[, TP]_ _m_ [ actual]



using _T_ _>_ 1 _/_ 2 and 4727 _/_ 1323 _<_ 4.



Choose a level _m_ attaining _B_ 28 _>_ 0, and put _k_ = _⌈_ 1001 _m/_ 1000 _⌉_ . The same residual calculation gives
_m_ _>_ _RA_ _>_ 2 [43], _rk_ _≥_ _W/_ 1001, _rm_ _<_ 2 _W_, and _Lk_ _≤_ 1001 _m/_ 14000 + 2. The ratio _RA/_ ( _A_ + 7) increases
for _A_ _≥_ 4096; its base value gives log(1 _/rk_ ) _<_ _A_ + 7 _<_ _Lk/_ 10 [6] . Hence _q_ ad _,_ k _≥_ _rke_ _[−]_ [(309] _[/]_ [500)] _[L][k]_ . Put
_g_ = (309 _/_ 500)(1001 _/_ 14000) = 44187 _/_ 10 [6] . For each positive denominator, the logarithmic new-to-old ratios
exceed _[√]_




[(277 _/_ 6000) _−_ _g_ ] _m −_ 16 _[√]_ _m −_ 10 _> m/_ 800 _,_




[(69 _/_ 1500) _−_ _g_ ] _m −_ 34 _[√]_ _m −_ 10 _> m/_ 800 _,_




[(639 _/_ 14000) _−_ _g_ ] _m_ + 32 _A_ log 2 _−_ 42 _> m/_ 800 _,_




[(1 _/_ 15) _−_ _g_ ] _m −_ _A −_ 16 _> m/_ 800 _._

The profile rate gaps exceed 19 _/_ 10000 and 18 _/_ 10000; 34 _[√]_ _m < m/_ 80000 follows from _m >_ 2 [43] _>_ (34 _·_ 80000) [2] .
The fixed-order gap exceeds 7 _/_ 5000. For the last inequality use (1 _/_ 15) _−_ _g_ _>_ 1 _/_ 50, (15 _/_ 800)2 [43] _>_ 4096 + 16,
and the increasing ratio _RA/_ ( _A_ + 16). Zero denominators need no division. The new level is at least
(1199 _/_ 1323) _Tq_ ad _,_ k. The prefactor 1199 _/_ (4 _·_ 1323) _>_ 1 _/_ 5, with log 5 _<_ 2 _< m/_ 4000, proves (P.adaptivegain).

This includes the exact-profile alternative as well as all old moment orders and fresh sources.


For the state-vector comparison, choose an attaining level of _C_ 29 and use the same _k_ . The stronger base
bound 2 [43] _>_ 14 _·_ 10 [8] (4096 + 7) gives log(1 _/rk_ ) _<_ _Lk/_ 10 [8] . Now _q_ st _,_ k _≥_ _rke_ _[−]_ [(66] _[/]_ [125)] _[L][k][−]_ [67] _[/]_ [100], with paid
rate _g_ st = (66 _/_ 125)(1001 _/_ 14000) = 37752 _/_ 10 [6] . Add _Tq_ ad _,_ m to (P.oldrecipeupper)’s maximum and use
_q_ ad _,_ m _≤_ _rme_ _[−][h]_ [ad] _[L][m]_ . The old rate gaps above _g_ st exceed, respectively, 8 _/_ 1000 _,_ 8 _/_ 1000 _,_ 7 _/_ 1000 _,_ 1 _/_ 40, and 3 _/_ 500
for the adaptive term. The same square-root and residual payments, including the initial 67 _/_ 100, make each log
ratio greater than _m/_ 200. Multiplying by 1199 _/_ (4 _·_ 1323) _>_ 1 _/_ 5 and using _m/_ 1000 _>_ 2 gives _C_ 2 _> e_ _[R][A][/]_ [250] _C_ 29.
Combining the two exponents proves (P.stateweightedgain).


All these consumers scale at least linearly with _W_ . At a fixed level, increasing _W_ by a factor _s ≥_ 1 increases
each positive residual by at least _s_ . The queries _qt/r_, _q_ con _/r_, _q_ ad _/r_ and _q_ st _/r_ increase with _r_ ; both chosen
adaptive orders decrease, so their radial power means increase; sequential and cap terms are increasing convex
functions vanishing at zero. The exact joint dual is convex and increasing in its two mass constraints. Maxima,
sums and an old attaining level preserve the comparison. Thus (P.rootgain) reaches the complete consumer,
for example

_C_ 1( _W_ pre( _n_ )) _>_ 2 _[⌊][K/]_ [2][919] _[⌋]_ _C_ 1( _W_ mc( _n_ )) _._ (P.rootdensitygain)


At the explicit witness (P.witness), the new conductor is at least 100000 _b_ old _>_ 1800 below the old conductor:
the new block recurrence is smaller at every common stage. The geometric ceiling used above, applied to
the old complete pool, and the elementary new baseline bound _W_ base _>_ 2 _[−]_ [4] _[·]_ [3] _[q]_ then give _W_ base _>_ 2 [3] _[q]_ _WF_ [joint] .



the old complete pool, and the elementary new baseline bound _W_ base _>_ 2 then give _W_ base _>_ 2 _WF_ .

Also _W_ pre( _n_ ) _> W_ mc( _n_ ) _> W_ base. For every valid score, (P.mass) retains _u_ [comp] _m_ ( _W_ ); (P.radial) therefore gives

_C_ 1( _W_ ) _>_ 3 _c_ comp( _W_ ). Together with the score comparison this proves that the revision improves the previous
complete bound for an explicit eligible choice, rather than only at an isolated reference level. No percentage
for the combined canonical improvement is evaluated.


For completeness, the maxima and suprema define effective bounds. The ordinary product profile has
_P_ ( _r_ ) _≤_ _rρ_ _[d][m]_ _/_ (1 _−_ _ρ_ _[d][m]_ ), _ρ_ = 24 _/_ 25: use a fractional allocation on the event that the product is at least
one. Together with (P.oldtail) and _q_ con _,_ m _≤_ [ _W/_ ( _µT_ )] [33] _B_ _[−]_ [32] _[L][m]_ and _q_ ad _,_ m _≤_ [ _W/_ ( _µT_ )] _e_ _[−][h]_ [ad] _[L][m]_, together with
_q_ st _,_ m _≤_ [ _W/_ ( _µT_ )] _e_ _[−][h]_ [st] _[L][m][−]_ [67] _[/]_ [100], supply a decreasing coarse-level tail tending to zero. For the exact joint
formula, combine that feasible product allocation with the sequential occupation and cap their sum at one.
Its complete band sum is at most _rmρ_ _[d][m]_ _/_ (1 _−_ _ρ_ _[d][m]_ ) + 2 _u_ [ex] _m_ [,] [which] [also] [tends] [to] [zero.] [Positive] [incumbents]

prove finite attainment.



For completeness, the maxima and suprema define effective bounds. The ordinary product profile has
_P_ ( _r_ ) _≤_ _rρ_ _[d][m]_ _/_ (1 _−_ _ρ_ _[d][m]_ ), _ρ_ = 24 _/_ 25: use a fractional allocation on the event that the product is at least
one. Together with (P.oldtail) and _q_ con _,_ m _≤_ [ _W/_ ( _µT_ )] [33] _B_ _[−]_ [32] _[L][m]_ and _q_ ad _,_ m _≤_ [ _W/_ ( _µT_ )] _e_ _[−][h]_ [ad] _[L][m]_, together with
_q_ st _,_ m _≤_ [ _W/_ ( _µT_ )] _e_ _[−][h]_ [st] _[L][m][−]_ [67] _[/]_ [100], supply a decreasing coarse-level tail tending to zero. For the exact joint
formula, combine that feasible product allocation with the sequential occupation and cap their sum at one.
Its complete band sum is at most _rmρ_ _[d][m]_ _/_ (1 _−_ _ρ_ _[d][m]_ ) + 2 _u_ [ex] _m_ [,] [which] [also] [tends] [to] [zero.] [Positive] [incumbents]



The band tails are explicit:




_._ (P.tails)




- 6 _L_ + 1 6 _/_ 64
1 _−_ 1 _/_ 64 [+] (1 _−_ 1 _/_ 64) [2]






_j>J_



4 _[−][j]_ _Fj,m_ _≤_ [8] 9 [(3] _[J]_ [+ 4)4] _[−][J]_ _[u][m][,]_ - (6 _n −_ 5)64 _[−][n]_ = 64 _[−][L][−]_ [1]

_n>L_


73


Finite-law logarithms, powers and moments admit directed rational enclosures. Infinite-order and zero-order
limits of (P.factored) are handled separately; interior orders can be approximated on compact intervals with
their numerical error included in the full logarithm of the bound. These facts give terminating certified
approximation, not a feasible expansion of the canonical product or root arrays.


The Fourier coefficient and clock threshold have not improved here. The absolute bound remains extremely
small. Subexponential growth of higher reference moments, general mixing for weighted physical source
sets, and efficient evaluation of the entire canonical concentration profile are not premises of Theorem 12.2.
The new seed, conditional certificates, root-prefix and fresh-source arguments are paper proofs with finite
computational checks; the selected eighteen-statement Lean release does not yet formalize them.


**Appendix** **A.** **Comparison** **of** **fixed-depth** **and** **first-crossing** **seeds**


This appendix compares the fixed-depth seed with a central first-crossing benchmark. The constants of both
constructions are specified below. Throughout this appendix _b_ = 2 [25], the sequence _bj_ and the root index
origin _H_ = 2 _b_ + 1 are fixed. The following comparison is uniform in a fixed integer primitive coefficient _C_ _≥_ 1.
Put _D_ = _C_ 20 [6409] ; use the same _C_ in both seed recipes. The canonical instance takes _C_ = _C_ primitive. The
comparison with [3] takes _C_ = _C_ primitive [Maz] [.] [Each] [comparison] [uses] [one] [common] [value] [of] _[C]_ [.] [In] [this] [appendix] _[W][∗]_

denotes the fixed-depth score at that coefficient; it agrees with (R.score) in the canonical instance.


**The** **two** **seed** **recipes**


Use + for the fixed-depth seed and its local adapter, and _−_ for the first-crossing benchmark:



6 [+] [= 2] _[D]_ [ + 2] _[,]_ _C_ 6 _[−]_



_C_ [+]



6 _[−]_ [= 2] _[D]_ [ + 2 + 2][481] [=:] _[ C]_ [fc][(] _[C]_ [)] _[,]_



�( _bj_ + _⌊_ 3 _bj/_ 5 _⌋_ ) + _⌊bn/_ 4 _⌋._ (Q.seedrecipes)


_j<n_



_q_ [+] ( _n_ ) =






_j<n_



_bj_ + _⌊bn/_ 4 _⌋,_ _q_ _[−]_ ( _n_ ) =



The level _qn_ in (B.conductor) is _q_ [+] ( _n_ ). The first-crossing survival certificate uses Π _[−]_ = _C_ fc _,_ surv _/_ 2 [1024], with
the literal integer _C_ fc _,_ surv:



`2061762831452627561117621507930261879616154182614395881353921295406156581078373680855300` _⌋_

_�→_ `509409022988015549298473791805092547401262675586282838584155782604706328219170452237` _⌋_

_�→_ `8342863853189519310456714109487194639513012960066163451504920988540481985`


Direct integer comparison gives



3 2 _[−]_ [214] _<_ Π _[−]_ _<_ [1] [:=] [24] (Q.oldsurvival)
4 _[<]_ [ Π][+] 25 _[.]_


This integer belongs to the first-crossing survival certificate. The fixed-depth survival proof (R.certificate)
does not use that computation.

Set _Fb_ _[±]_ = 2 [467] _b_ 16 _[b]_ ( _C_ 6 _[±]_ [+ 1)] [and] _[t][±]_ [=] _[⌈]_ [log] 2 _[F][ ±]_ _b_ _[⌉]_ [.] [These] [rounded] [exponents] [agree] [exactly.] [The] [common]

_C_ is an integer, so 2 _D_ is divisible by 2 [12819] . Both 2 _D_ + 3 and 2 _D_ + 3 + 2 [481] lie strictly between 2 _D_ and
2 _D_ + 2 [12819] . There is no power of two in this interval: any such power would exceed 2 _D_ _≥_ 2 [12819] and would
itself be divisible by 2 [12819] . Multiplication by 2 [467] _b_ 16 _[b]_, a power of two at _b_ = 2 [25], preserves the equality of
the ceiling logarithms. Hence



Set _F_ _[±]_



_b_ _[±]_ = 2 [467] _b_ 16 _[b]_ ( _C_ 6 _[±]_



_t_ [+] = _t_ _[−]_ = _t,_ _V_ [+] ( _n_ ) = _V_ _[−]_ ( _n_ ) = _V_ ( _n_ ) _,_ _Lt_ = _⌈_ log2( _t_ + 1) _⌉._ (Q.roundinginvariance)


The retained conservative variation majorant is the same for this comparison; its separate optimization has
not been used.


Define the first-crossing startup and scores by


_N_ _[−]_ = min _{n ≥_ 16 : _V_ ( _n_ ) _<_ Π _[−]_ _},_ _P_ _[−]_ = Π _[−]_ _−_ _V_ ( _N_ _[−]_ ) _,_ _W_ fc = _W_ ( _q_ _[−]_ ( _N_ _[−]_ ) _, P_ _[−]_ ) _,_



_N_ _[−]_



fixed _[−]_ [=] _[ ⌈]_ [100(] _[t]_ [ + 3] _[L][t]_ [ + 214)] _[/]_ [131] _[⌉]_ [=] _[ N]_ [fixed] _[,]_ _W_ fixed _,_ fc = _W_ ( _q_ _[−]_ ( _N_ _[−]_



fixed _[−]_ [)] _[,]_ [ Π] _[−]_ _[−]_ [2] _[−]_ [213][)] _[.]_ [(Q.previousscore)]



These scores use the first-crossing level and survival constant; _W_ fixed _,_ fc also fixes the residual budget in advance.
Both scores are positive: (R.searchendpoint)’s first three bounds put _V_ ( _N_ fixed _[−]_ _[−]_ [1)] _[<]_ [3 2] _[−]_ [214] _[<]_ [Π] _[−]_ [.] [The]

same term-ratio argument also gives



_V_ ( _N_ _[−]_




[1] 2 _[V]_ [ (] _[N]_ fixed _[ −]_ _[−]_ [1)] _[ <]_ [32]



fixed _[−]_ [)] _[ <]_ [1] 2




_[<]_ [ 2] _[−]_ [213] _[.]_ (Q.previousadmissible)
25 [2] _[−]_ [214]



Thus the fixed-budget allocation is admissible.



74


**Level** **reduction** **and** **earlier** **startup**


At every _n ≥_ 16,



_q_ [+] ( _n_ ) _<_ [63] (Q.conductortrim)

100 _[q][−]_ [(] _[n]_ [)] _[.]_



To prove it, set _S_ = [�] _j<n_ _[b][j]_ [and] _[a][n]_ [=] _[⌊][b][n][/]_ [4] _[⌋]_ [.] [The] [recurrence] [gives] _[b][n]_ _[≤]_ _[b]_ [ +] _[ S/]_ [100,] [while] _[S]_ _[≥]_ _[nb]_ [,] [so]

_an/S_ _≤_ 1 _/_ (4 _n_ ) + 1 _/_ 400 _≤_ 29 _/_ 1600. Also




- _⌊_ 3 _bj/_ 5 _⌋≥_




- 3
5 _[−]_ 5 [4] _b_




_S._



_j<n_


Since (1 + _x_ ) _/_ (1 + _δ_ + _x_ ) increases in _x_ for _δ_ _>_ 0,



_q_ [+] ( _n_ ) 1 + 29 _/_ 1600 [63]
_q_ _[−]_ ( _n_ ) _[≤]_ 8 _/_ 5 _−_ 4 _/_ (5 _b_ ) + 29 _/_ 1600 _[<]_ 100 [;]


the last inequality is rational at _b_ = 2 [25] . This is a reduction greater than 37 percent at a common stage.
Moreover _bn_ = _b_ + _S/_ 100 + _O_ ( _n_ ) and _n_ = _o_ ( _bn_ ), by geometric growth, so the same-stage ratio tends to
401 _/_ 641.


Write _N_ [+] = _N_ for the fixed-depth startup. The tail at 16 exceeds one after multiplication by 2 _[t]_, so _N_ _[−]_ _≥_ 17.

For _n ≥_ 1,



_T_ 3( _n −_ 1 _, λ_ ) = _λ_ _[−]_ [1][ �]


_k≥n_



_k_ [3] _λ_ _[k]_ _< λ_ _[−]_ [1] _T_ 3( _n, λ_ ) _._



Together with _λ_ _[−]_ [1] _<_ 5 _/_ 2 and (Q.oldsurvival), this gives


_V_ ( _N_ _[−]_ _−_ 1) _<_ (5 _/_ 2)Π _[−]_ _<_ 5 _/_ 8 _<_ 24 _/_ 25 _,_ _N_ [+] _< N_ _[−]_ _._ (Q.earlierseed)


In particular _q_ [+] ( _N_ [+] ) _<_ (63 _/_ 100) _q_ _[−]_ ( _N_ _[−]_ ) as well.


The fixed-depth startup bound (R.startupoptimum), evaluated at _n_ = _N_ _[−]_ and _p_ = _P_ _[−]_, followed by
(R.conductormonotone), gives

_W∗_ _>_ 2 [12193] _W_ ( _q_ [+] ( _N_ _[−]_ ) _, P_ _[−]_ ) _>_ 2 [12193] _W_ fc _._ (Q.seedscoregain)


The corresponding fixed-budget comparison follows from the same allocation estimates. In the following
denominator, _a, d_ are the rate integers of (R.variationdata). The positive rational Π _[−]_ _−V_ ( _N_ _[−]_ ) has denominator
dividing 2 [1024] _d_ _[N]_ _[−]_ ( _d −_ _a_ ) [4], and so exceeds 2 _[−]_ [1575] _[N][ −][−]_ [7324] . The bounds _q_ _[−]_ ( _n_ ) _≥_ _bn_, _H_ _≤_ 8 _q_ _[−]_ ( _n_ ) + 7 and
_q_ _[−]_ ( _n_ + 1) _≥_ _q_ _[−]_ ( _n_ ) + 1 also hold. Apply the proof of (R.startupoptimum) with _q_ _[−]_, _N_ _[−]_ and that denominator
bound. Since _N_ _[−]_ _< N_ fixed _[−]_ [,] [it] [proves]

_W_ fc _>_ 2 [12193] _W_ fixed _,_ fc _,_ _W∗_ _>_ 2 [24386] _W_ fixed _,_ fc _._ (Q.historicalscoregain)


**Passing** **the** **gains** **to** **the** **complete** **density** **formulas**


Here _L_ = 2 log 2 is the density interval length, distinct from _Lt_ . For fixed _m_, the function used in (D.inverse)
is increasing and concave on [0 _, L/_ 2], and its inverse is increasing and convex. Consequently the maximum
branch, the centered second-moment branch and the direct fractional-moment branch are convex in _W_ ; the
last is a positive multiple of a cubed positive part. Their maximum, its composition with the increasing convex
_D_, and the supremum over levels remain convex. Both density formulas vanish at zero. For either formula _c_,


_c_ ( _aW_ ) _≥_ _a c_ ( _W_ ) ( _a ≥_ 1 _,_ 0 _≤_ _W_ _≤_ _aW_ _≤_ _W_ max) _._ (Q.scoregain)



Let _c_ FM _,±_ and _c_ MV _,±_ denote the complete formulas with adapter _C_ 6 _[±]_



Let _c_ FM _,±_ and _c_ MV _,±_ denote the complete formulas with adapter _C_ 6 [;] [all] [reference] [tables] [and] [the] [compact-]

width terms _Ev_ are identical. Thus _ϵ_ [+] _m_ _[≤]_ _[ϵ]_ _m_ _[−]_ [and] [each] [+] [formula] [dominates] [its] _[−]_ [counterpart] [at] [fixed] [score.]




[+] _m_ _[≤]_ _[ϵ]_ _m_ _[−]_



width terms _Ev_ are identical. Thus _ϵ_ [+] _m_ _[≤]_ _[ϵ]_ _m_ [and] [each] [+] [formula] [dominates] [its] _[−]_ [counterpart] [at] [fixed] [score.]

Within this comparison, formulas without subscripts are the + formulas at the chosen common _C_ ; at the

canonical instance these are the main text’s local formulas.


All scores above lie in (0 _,_ 2 _[−]_ [4096] ), by (R.scoreupper) and their large levels. The quantitative comparison
(Q.paid) holds for either adapter: its proof uses the same compact envelope and a coefficient at least one.

Applying (Q.scoregain) with the actual score ratios, (Q.seedscoregain) and (Q.historicalscoregain) now gives


_c_ FM( _W∗_ ) _>_ 2 [12193] _c_ FM _,−_ ( _W_ fc) _,_ _c_ FM( _W∗_ ) _>_ 2 [24387] _c_ MV _,−_ ( _W_ fixed _,_ fc) _>_ 0 _._ (Q.retainedgain)


The second inequality includes the certified fractional-moment factor greater than two. These inequalities
hold separately at each common coefficient _C_ . For the coefficient in [3], use _C_ = _C_ primitive [Maz] [throughout] [this]

appendix, then apply (D.coefficientgain) to its left-hand current-seed formula. Thus the main text’s local
formula also retains the displayed strict gains over those specified first-crossing bounds. The rounding identity
(Q.roundinginvariance) is used at a common primitive coefficient.


75


**Appendix** **B.** **Dependence** **on** **the** **analytic** **coefficient**


Fix the reference law, seed schedule, and finite moment tables. This appendix compares the resulting startup,
root score, and density bound as the valid primitive-decay coefficient varies.


**Dependence** **on** **the** **analytic** **coefficient**


Write _t_ ( _C_ ) _, VC, N_ ( _C_ ) _, P_ ( _C_ ) _, W_ ( _C_ ) for the fixed-depth startup and allocation of Section 8 with integer primitive

coefficient _C_ _≥_ 1 and adapter 2 _C_ 20 [6409] + 2. The seed, its survival probability, the rate _λ_, and the level
sequence _q_ ( _n_ ) are fixed. The coefficient guards in Sections 6–8 hold for every such _C_ . If _C_ 1 _≤_ _C_ 2, then


_t_ ( _C_ 1) _≤_ _t_ ( _C_ 2) _,_ _VC_ 1( _n_ ) _≤_ _VC_ 2( _n_ ) _,_ _N_ ( _C_ 1) _≤_ _N_ ( _C_ 2) _,_ _W_ ( _C_ 1) _≥_ _W_ ( _C_ 2) _._ (R.coefficientmonotonicity)


Moreover _t_ ( _C_ 1) _< t_ ( _C_ 2) implies _W_ ( _C_ 1) _> W_ ( _C_ 2).


_Proof._ The first three comparisons follow from the increasing adapter, the ceiling logarithm and the definition

of the first positive residual. If the startup indices agree, the smaller variation tail gives a larger residual at
that same level; use the strict increase in (R.greedy). If _N_ ( _C_ 1) _< N_ ( _C_ 2), apply (R.startupoptimum) for _C_ 1 to
the later level _N_ ( _C_ 2) and budget _P_ ( _C_ 2) _≤_ 1. Its proof is uniform in the integer coefficient: (R.denominator)
is unchanged because 2 _[t]_ [(] _[C]_ [)] is an integer. It gives even _W_ ( _C_ 1) _>_ 2 [12193] _W_ ( _C_ 2). If the rounded exponents differ
but startup indices agree, the residual comparison is strict. 


The arithmetic bounds (E.coefficientcomparison) give _C_ [Maz]



The arithmetic bounds (E.coefficientcomparison) give _C_ primitive _[>]_ [ 4] _[C]_ [primitive][.] [To] [see] [that] [the] [factor] [four] [is]

allowed, (E.local-size) implies _L_ 3(4 _C_ primitive) _<_ 177 _<_ 2 [172] . Consequently the ratio of the corresponding _Fb_ ’s
exceeds two, so _t_ ( _C_ [Maz] [)] _[ ≥]_ _[t]_ [(] _[C]_ [primitive][) + 1.] [Thus]



primitive [Maz] [)] _[ ≥]_ _[t]_ [(] _[C]_ [primitive][) + 1.] [Thus]



_W∗_ = _W_ ( _C_ primitive) _> W_ ( _C_ primitive [Maz] [)] _[ >]_ [ 0] _[.]_ (R.localcoefficientgain)



The comparison includes both the rounded startup and the resulting allocation residual.


**Density** **bounds**


**Corollary** **B.1** **(coefficient** **improvement** **through** **the** **complete** **formula).** For the same reference
tables, let _c_ FM _,C_ denote the density formula with coefficient _C_ . If _C_ 1 _≤_ _C_ 2 are valid integer primitive
coefficients, every term of the mixing envelope for _C_ 1 is no larger than the corresponding term for _C_ 2. The
maximum and moment branches therefore give


_c_ FM _,C_ 1( _W_ ) _≥_ _c_ FM _,C_ 2( _W_ ) (0 _≤_ _W_ _≤_ _W_ max) _._


The score scaling (Q.scoregain), whose proof uses only the defining functions, then implies, with _Wi_ = _W_ ( _Ci_ ),



_c_ FM _,C_ 1( _W_ 1) _≥_ _[W]_ _W_ [1] 2



_c_ FM _,C_ 2( _W_ 2) _._ (D.coefficientgain)



Both scores are in the required small-score domain by (R.scoredomain). For _C_ 1 = _C_ primitive, _C_ 2 = _C_ primitive [Maz] [,]

(R.localcoefficientgain) makes this a strict improvement of the baseline density formula. The larger coefficient

is also a valid primitive bound by (E.primitive) and (E.coefficientcomparison). The other retained branches
remain valid with the new envelope, and every fixed-target source construction still fixes its new startup, pool
and score before choosing the clock.


**Appendix** **C.** **Proofs** **and** **certificates** **for** **the** **finite-root** **refinement**


This appendix proves the finite-root refinement (I.rootdensity). The finite-pool theorem (D.finitepool) and the
allocation comparison (R.blockcomparison) reduce that task to residue coverage, separation of root trajectories,
and a lower bound for the combined score. We verify these properties for valuation redistributions of certified
trajectories and evaluate their parameter counts exactly.


Section C.1 fixes the notation. Sections C.2–C.5 supply the constructions and counting lemmas; Section C.6
assembles the score comparison. Section C.7 gives the canonical finite certificates. The final two sections
explain a strict shared-allocation gain and the limitations of increasing the number of blocks at fixed height.
The baseline score _W∗_ and the density formulas in the main text retain their definitions.


76


**C.1.** **Setup** **and** **notation**


In this appendix, a _seed_ is a certified finite trajectory used to construct additional roots. It is distinct from
the fixed-depth word family used for the initial marks in Sections 4 and 7.


The constructor (W.constructor) supplies each incoming block. We redistribute valuations along certified
finite trajectories while keeping complete residue coverage and a finite root-to-one clock. Throughout this
appendix, _b ≥_ 2 [25], _H_ = 2 _b_ + 1, and the residue period and unit index set are those of the root-pool section.
All blocks use the same analytic inputs.


Let a seed have a certified first-hitting trajectory



_−→· · ·a_ 2



_−−→aD_ 1 _,_ 3 _yi−_ 1 + 1 = 2 _[a][i]_ _yi,_



_y_ 0



_−→a_ 1 _y_ 1



and let _Aj_ = [�] _i≤j_ _[a][i]_ [,] _[A]_ [0] [= 0.] [Fix] _[e]_ [ =] _[ e]_ [(] _[y]_ [0][),] _[d][ ≥]_ [0,] [and]


2 _[e]_ _y_ 0 _≡_ 4 _[d]_ (mod 9) _,_ _α_ 0 = 2 _[e]_ _y_ 0 _/_ 4 _[d]_ _>_ 3 _/_ 4 _._ (C.seed)


The finite base-height condition and the certified trajectory-height condition must also hold:


(2 _[e]_ _y_ 0 4 _[H][−][d]_ _−_ 1) _/_ 3 _≥_ 16 _[b]_ _,_ max _yj_ _<_ 16 _[b]_ _,_ _d ≤_ _H._ (C.baseheight)

_j_


The base conditions imply _T_ 0 = 2 _b −_ _d_ + _e −_ 1 _≥_ 0. Its only possible negative case is _e_ = 1 _, d_ = _H_, when the
base root (2 _y_ 0 _−_ 1) _/_ 3 _< y_ 0 _<_ 16 _[b]_, contradicting the height condition.


For a prefix of length _r_, put




[(] _j_ _[r]_ [)] = [2] _[A][r][−][r][−][A][j][j]_ _[y][r]_



4 [2] _[d][e]_ _[L]_ 0 [(] _[r]_ [)] _[,]_ Γ _r_ = 4 [2] _[d][e]_



4 _[d]_ 0 [max] _≤j<r_ _[L]_ _j_ [(] _[r]_ [)] _[.]_ (C.leading)



_L_ [(] _[r]_ [)]




_[r][−][A][j]_ _[y][r]_

_,_ _βr_ = [2] _[e]_
3 _[r][−][j]_ 4 _[d]_



The depth _D_ and prefix length _r_ below refer only to the certified seed trajectory. They are unrelated to the
reference moments and divergence notation used elsewhere.


Notation Role in this appendix



_y_ 0 _, . . ., yD_ = 1; _ai, Aj_ Certified seed trajectory, its valuations and their
partial sums.
_b, H_ = 2 _b_ + 1; _e, d_ Fixed height parameter, initial root index, and
seed-dependent parameters in (C.seed).
_r, ℓi, Sj_ Prefix length, added valuations and their partial
sums in the general construction below.
_Yj, Ms_ Modified trajectory states and the incoming root
with index _s_ .
_L_ [(] _[r]_ [)] _[, β][r][,]_ [ Γ] _[r]_ Leading height coefficients defined in (C.leading);



_j_ _[, β][r][,]_ [ Γ] _[r]_ Leading height coefficients defined in (C.leading);
_L_ [(] _[r]_ [)] is unrelated to the counting constant _L_ .



_Lj_ is unrelated to the counting constant _L_ .

_χr, Tr_ Height correction and remaining increment budget,
defined in (C.heightdebit) and (C.budget).
_Nr, Qr,_ Λ _y,r_ Rectangular count, quotient-simplex count and
selected layer count, defined in (C.rectcount),
(C.quotientcount) and (C.selectedcount).
_Eb,_ A _b_ Rectangular benchmark and canonical guaranteed
score multiplier.



**C.2.** **Rectangular** **redistribution** **and** **retained** **layers**


The rectangular rule takes



_ti_ = 3 _[i]_ [+1] _ki,_ _h_ =






_i_



_ti_ _≤_ _T_ 0 := 2 _b −_ _d_ + _e −_ 1 _,_




_[i][Y][i][ −]_ [1]

_,_ _Ms_ = [2][2(] _[s][−][d][−][h]_ [)+] _[e][Y]_ [0] _[ −]_ [1]
3 3



_Yr_ = _yr,_ _Yi−_ 1 = [2] _[a][i]_ [+2] _[t][i][Y][i][ −]_ [1]



_._ (C.rectangular)
3



A sufficient rectangular condition is Γ _r_ _<_ 1. It implies _βr_ _<_ 1.


77


**Proof** **of** **its** **arithmetic** **interface.** The valuation identity _ν_ 3(4 _[t]_ _−_ 1) = 1 + _ν_ 3( _t_ ) gives 4 _[t][i]_ _≡_ 1 (mod 3 _[i]_ [+2] ).
Backwards induction gives _Yj_ _≡_ _yj_ (mod 3 _[j]_ [+2] ). In particular _Y_ 0 _≡_ _y_ 0 (mod 9), and _h_ is a multiple of nine,
so the root’s compensated affine coefficient is one modulo nine. The original unit index set is therefore
unchanged.


The geometric and clock arguments are the special case _ℓi_ = 2 _ti_ of the height and clock lemmas below. Every
new root is at least 16 _[b]_, all later odd states are below 16 _[b]_, and its clock is 2 _s_ + _e_ +1+ _τ_ 1( _y_ 0) _−_ 2 _d_ . A parameter
vector is recovered from its actual valuations. Across different seeds, distinct full first-hitting depths are a
sufficient distinctness certificate. 

**Theorem** **C.1** **(exact** **count** **recurrence).**



Set



_Nr_ ( _T_ ) = # _{k_ _∈_ Z _[r]_ _≥_ 0 [:]



_r_

- 3 _[i]_ [+1] _ki_ _≤_ _T_ _},_


_i_ =1



with _Nr_ ( _T_ ) = 0 for _T_ _<_ 0 and _N_ 0( _T_ ) = 1 for _T_ _≥_ 0. Then


_Nr_ ( _T_ ) = _Nr−_ 1( _T_ ) + _Nr_ ( _T_ _−_ 3 _[r]_ [+1] ) _._ (C.rectcount)


The number with last nonzero coordinate exactly _r_ is


∆ _r_ ( _T_ ) = _Nr_ ( _T_ _−_ 3 _[r]_ [+1] ) _._ (C.rectlayer)


**Proof.** Partition by _kr_ = 0 or _kr_ _>_ 0. In the second part subtract one from _kr_ ; this is a bijection to the
indicated lower-budget set. 

For _T_ _≥_ 0, the unit-cube bounds give



_r_ ! 3 _[r]_ _T_ [(] _[r][r]_ [+3)] _[/]_ [2] _[≤]_ _[N][r]_ [(] _[T]_ [)] _[ ≤]_ [(] _[T]_ [+] _r_ ! 3 [ �] _[r]_ [(] _[r]_ _i_



_T_ _[r]_



_._ (C.volume)
_r_ ! 3 _[r]_ [(] _[r]_ [+3)] _[/]_ [2]



_i_ =1 [3] _[i]_ [+1][)] _[r]_



Flooring points of the real simplex proves the lower bound via unit cubes; its cube cover lies inside the enlarged
simplex for the upper bound. The resulting asymptotic is for fixed _r_, not uniformly growing dimension.


**Theorem** **C.2** **(retention** **of** **sharper** **earlier** **layers).**


Unrolling the original prefix gives



4 _[d]_ 3 _[r]_ [+1] _[>]_ [ 0] _[.]_ (C.betastep)



_L_ [(] 0 _[r]_ [)] = _y_ 0 +



_r_



_i_ =1



2 _[A][i][−]_ [1]




_[i][−]_ [1]

_,_ _βr_ +1 _−_ _βr_ = [2] _[e]_ [+] _[A][r]_
3 _[i]_ 4 _[d]_ 3 _[r]_



Thus replacing each retained block ceiling by the final _βr_ can weaken a coarse certificate. Instead define



_GR_ ( _T_ ) = _α_ 0 _[−]_ [1] +



_R_



_r_ =1



_Nr_ ( _T_ _−_ 3 _[r]_ [+1] )

_βr_



_._ (C.rectscore)



Then

_GR_ ( _T_ ) _−_ _GR−_ 1( _T_ ) = _NR_ ( _T_ _−_ 3 _[R]_ [+1] ) _/βR._ (C.rectincrement)


The right side is positive exactly when that new rectangular layer is nonempty.

**Proof.** The zero vector gives the base target block and the factor _α_ 0 _[−]_ [1][.] [A] [nonzero] [vector] [has] [a] [unique] [last]

nonzero coordinate _r_ ; its later coordinates vanish, so the target is exactly its _r_ -prefix construction, with
coefficient less than _βr_ . Apply (R.blockcomparison) separately to those ∆ _r_ blocks and retain their budgets. 

Equation (C.rectincrement) gives the exact increment of the guaranteed multiplier.



**Exact** **evaluation** **without** **canonical** **root** **enumeration** The same counts admit the following exact
radix evaluation. Let



_r−_ 1




(1 _−_ _z_ [3] _[j]_ ) _[−]_ [1] _._



_Hr,p_ ( _n_ ) = [ _z_ _[n]_ ](1 _−_ _z_ ) _[−]_ [(] _[p]_ [+1)]


78



_j_ =0


- _n_ + _p_
_p_



Then _Nr_ ( _T_ ) = _Hr,_ 0( _⌊T/_ 9 _⌋_ ), _H_ 0 _,p_ ( _n_ ) = - _n_ + _p_ _p_ �, and all values with _n <_ 0 vanish. For _n_ = 3 _m_ + _a_, _a ∈{_ 0 _,_ 1 _,_ 2 _}_,

define



Then _Nr_ ( _T_ ) = _Hr,_ 0( _⌊T/_ 9 _⌋_ ), _H_ 0 _,p_ ( _n_ ) =



�� _−_ 3( _v_ + 1) + _a_ + _p_ + 1�

_._

_p_ + 1



�� _−_ 3( _v_ + 1) + _a_ + _p_ + 1

_p_ + 1



_cj_ ( _p, a_ ) =



_j_




( _−_ 1) _[v]_



_v_ =0




- _j_

_v_



Using generalized binomial coefficients for negative upper arguments,



_Hr,p_ (3 _m_ + _a_ ) =



_p_ +1



_j_ =0



_cj_ ( _p, a_ ) _Hr−_ 1 _,j_ ( _m_ ) _._ (C.radix)



To prove it, expand the polynomial �3 _u_ + _pa_ +1+ _p_ +1� in the basis - _u_ + _j_ _j_ �, whose coefficients are the displayed

backward differences. Apply the generating-function identity for division of the geometric weights by three.
This is a signed-integer recurrence; no decimal values decide the counts.




- _u_ + _j_
_j_



To prove it, expand the polynomial



�3 _u_ + _a_ + _p_ +1
_p_ +1




- in the basis



The canonical rectangular prefixes (7 _,_ 15 _,_ 14) give


_Eb_ = 1 + _G_ 101 _,_ 7(2 _b −_ 4) + _G_ 193 _,_ 15(2 _b −_ 4) + _G_ 12289 _,_ 14(2 _b −_ 7) _._ (C.E)


It remains a separately named benchmark in the canonical comparison below.


**C.3.** **General** **increments,** **heights,** **residues** **and** **clocks**


Now allow **arbitrary** **nonnegative** **integer** **increments** _ℓ_ 1 _, . . ., ℓr_, not necessarily even. Write



_j_



_i_ =1



_S_ =


Define, whenever the divisions are integral,



_r_

- _ℓi,_ _Sj_ =


_i_ =1



_ℓi._



_Yr_ = _yr,_ _Yi−_ 1 = [2] _[a][i]_ [+] _[ℓ][i][Y][i][ −]_ [1] _,_ (C.redistribution)

3



and let the incoming root exponent be


_a_ in( _s_ ) = 2( _s −_ _d_ ) + _e −_ _S,_ _Ms_ = [2] _[a]_ [in][(] _[s]_ [)] _[Y]_ [0] _[ −]_ [1] _._ (C.incoming)

3


Here _e_ is the original seed parameter. It need not equal _e_ ( _Y_ 0). Correct incoming parity will follow from
the compensated congruence; one must not substitute a nonintegral half-shift into the one-step constructor
formula.


Assume the backward values are positive odd units and satisfy


2 _[e]_ _Y_ 0 _≡_ 4 _[d]_ 2 _[S]_ (mod 9) _._ (C.compensated)


The residue-completion theorem gives a complete deterministic way to meet these conditions.


**Lemma** **C.3** **(geometry** **and** **exact** **affine** **coefficient).**


For 0 _≤_ _j_ _< r_,

2 _[S][−][S][j]_ _yj_ _≤_ _Yj_ _< L_ [(] _j_ _[r]_ [)][2] _[S][−][S][j]_ _[.]_ (C.geometry)


Consequently



_α_ ( _ℓ_ ) = [2] _[e][Y]_ [0]



_._ (C.affine)
3



4 [2] _[d][e]_ 2 _[Y][S]_ [0] _[,]_ _α_ 0 _≤_ _α_ ( _ℓ_ ) _< βr,_ _Ms_ = _α_ ( _ℓ_ ) _Rs_ + _[α]_ [(] _[ℓ]_ [)] 3 _[ −]_ [1]



The exact subtraction terms are



_α_ ( _ℓ_ ) = _βr −_ [2] _[e]_

4 _[d]_



_r_



_i_ =1



2 _[A][i][−]_ [1]

3 _[i]_ 2 _[ℓ][i]_ [+] _[···]_ [+] _[ℓ][r]_ _[.]_ (C.exactalpha)



**Proof.** Backwards induction proves the lower bound. If _Yi_ _≥_ 2 _[S][−][S][i]_ _yi_, then


_[−]_ [1]
_Yi−_ 1 _≥_ 2 _[S][−][S][i][−]_ [1] _yi−_ 1 + [2] _[S][−][S][i][−]_ [1] _≥_ 2 _[S][−][S][i][−]_ [1] _yi−_ 1 _._

3


79


Dropping the subtractive one in each inverse step proves the strict upper bound; already the last inverse step
is strictly below its leading term. Unrolling the complete affine composition yields (C.exactalpha). Dividing
(C.geometry) at _j_ = 0 by the stated powers gives (C.affine). 

**Lemma** **C.4** **(height** **correction).**


Assume _βr_ _<_ 1. There is no need to impose Γ _r_ _<_ 1. Define the least nonnegative integer


_χr_ = min _{v_ _≥_ 0 : Γ _r_ 2 _[e][−]_ [2] _≤_ 4 _[v]_ _},_ _Tr_ = 2 _b −_ _d_ + _e −_ 1 _−_ _χr._ (C.heightdebit)


Restrict the total increment by

_S_ _≤_ 2 _Tr._ (C.budget)


If _Tr_ _<_ 0, use no nonzero vectors at this layer. Under the base conditions (C.seed)–(C.baseheight), every
selected root is at least 16 _[b]_, every subsequent modified odd state is strictly below 16 _[b]_, and the incoming
exponent is positive.


**Proof.** At _s ≥_ _H_,

_a_ in( _s_ ) _≥_ 2 _H_ _−_ 2 _d_ + _e −_ 2 _Tr_ = 4 _−_ _e_ + 2 _χr_ _≥_ 2 _._


The lower bound _α ≥_ _α_ 0 retains the finite minimum-root height condition. On the other hand,


_Yj_ _< L_ [(] _j_ _[r]_ [)][2][2] _[T][r]_ _[≤]_ [Γ] _[r]_ [2] _[e][−]_ [2][4] _[−][χ][r]_ [16] _[b]_ _[≤]_ [16] _[b][.]_ (C.height)


The inequality is strict because the leading-term bound is strict. The unchanged tail already lies below 16 _[b]_ . 

Thus a large intermediate leading coefficient costs a fixed number of budget units rather than automatically
prohibiting the prefix. Earlier layers keep their own _χj, Tj, βj_ ; a later height correction must not be imposed
on them.


**Lemma** **C.5** **(residues,** **distinctness,** **and** **clock).**


Under (C.compensated), the coefficient _α_ is one modulo nine in the dyadic-rational sense. Therefore
_r_ _�→_ _αr_ + ( _α −_ 1) _/_ 3 is an invertible affine map modulo every 3 _[q]_, with constant term divisible by three. The
baseline indices _Sq_ give one root in every unit residue, unchanged.


For every selected vector,


_τ_ 1( _Y_ 0) = _τ_ 1( _y_ 0) + _S,_ _τ_ 1( _Ms_ ) = 2 _s_ + _e_ + 1 + _τ_ 1( _y_ 0) _−_ 2 _d._ (C.clock)


**Proof.** Multiplying (C.compensated) by the inverse of 4 _[d]_ 2 _[S]_ proves the coefficient congruence. The root-period
lemma for _Rs_, followed by the affine permutation, gives complete coverage.


Oddness of each _Yi_ makes its valuation exactly _ai_ + _ℓi_ . The lower geometry bound implies _Yj_ _≥_ _yj_ _>_ 1 for
_j_ _< r_, so there is no premature hit of one. The unchanged tail follows from _Yr_ = _yr_ . Sum the ordinary step
costs and cancel _S_ against the incoming exponent in (C.incoming). 

Within one seed, the full vector of increments, padded by zeros to the original first-hitting depth, is recovered

from the actual valuation word. Different vectors give different targets. To combine different seeds, require
distinct perturbed targets; distinct original full first-hitting depths are a sufficient certificate, used in the
canonical example. The height barrier then proves the joint root antichain, including the unchanged baseline
block.


**C.4.** **Residue** **completion**


The necessary congruences can be solved backwards from the certified endpoint, with a bounded correction at
each step.


**Theorem** **C.6** **(complete** **residue-completion** **algorithm).**


Fix a prefix of length _r_ _≥_ 1, with base conditions (C.seed), and choose


( _k_ 1 _, . . ., kr_ ) _∈_ Z _[r]_ _≥_ 0 _[,]_ ( _ε_ 1 _, . . ., εr−_ 1) _∈{_ 1 _,_ 2 _}_ _[r][−]_ [1] _._


The labels _εi_ prescribe the unit residues of the intermediate states _Yi_ . They are deterministic branch labels,
not probabilities.


80


Start with _Yr_ = _yr_ . For _i_ = _r, r −_ 1 _, . . .,_ 2, choose the unique _ci_ _∈{_ 0 _, . . .,_ 5 _}_ such that

2 _[a][i]_ [+] _[c][i]_ _Yi_ _≡_ 3 _εi−_ 1 + 1 (mod 9) _,_ _ℓi_ = 6 _ki_ + _ci,_ _Yi−_ 1 = [2] _[a][i]_ [+] _[ℓ][i][Y][i][ −]_ [1] _._ (C.internal)

3

Put _S_ _[′]_ = [�] _i_ _[r]_ =2 _[ℓ][i]_ [,] [with] _[S][′]_ [= 0] [when] _[r]_ [= 1,] [and] [form]

_D_ _≡_ 2 _[e]_ [+] _[a]_ [1] _Y_ 1 _−_ 3 _·_ 4 _[d]_ 2 _[S][′]_ (mod 27) _._ (C.topresidue)


Choose the unique _c_ 1 _∈{_ 0 _, . . .,_ 17 _}_ with

2 _[c]_ [1] _D_ _≡_ 2 _[e]_ (mod 27) _,_ _ℓ_ 1 = 18 _k_ 1 + _c_ 1 _,_ _Y_ 0 = [2] _[a]_ [1][+] _[ℓ]_ [1] _[Y]_ [1] _[ −]_ [1] _._ (C.top)

3


This always constructs positive odd unit states, exact valuations _ai_ + _ℓi_, and the compensated congruence
(C.compensated).


Moreover, the construction is a bijection onto the nonnegative increment vectors for which all the backward
states are positive odd units and (C.compensated) holds. No coordinatewise condition 3 _[i]_ [+1] _| ℓi/_ 2 is required.


**Proof:** **internal** **steps.** Powers of two have order six modulo nine and enumerate all its units. Since _Yi_ is a
unit, exactly one exponent residue gives each of the two target numerator residues 4 and 7. Division by three
gives _Yi−_ 1 _≡_ _εi−_ 1 (mod 3). The quotient is integral and odd. Positivity and the lower bound by the original
state follow from the induction in Lemma C.3.


**Proof:** **first** **step** **and** **root** **condition.** The residue _D_ is a unit modulo three and hence modulo 27. Powers
of two have order eighteen modulo 27 and enumerate all units: 2 [9] _≡−_ 1 (mod 27), while 2 [6] _≡_ 1 (mod 27)
and 2 [2] _≡_ 1 (mod 27), excluding the proper candidate orders after using the nine-step sign. Thus (C.top) has
exactly one residue solution.


Reducing (C.top) modulo three gives 2 _[a]_ [1][+] _[ℓ]_ [1] _Y_ 1 _≡_ 1 (mod 3), so _Y_ 0 is integral. In full precision it reads

2 _[e]_ (2 _[a]_ [1][+] _[ℓ]_ [1] _Y_ 1 _−_ 1) _≡_ 3 _·_ 4 _[d]_ 2 _[S][′]_ [+] _[ℓ]_ [1] (mod 27) _._


Divide this congruence by three, using the integer numerator, to obtain


2 _[e]_ _Y_ 0 _≡_ 4 _[d]_ 2 _[S]_ (mod 9) _._


It also implies 3 ∤ _Y_ 0. Positive oddness follows as before.


**Proof:** **bijection.** Conversely, take any vector satisfying the stated physical and congruence conditions. For
_i_ _≥_ 2, the residue of _Yi−_ 1 determines _εi−_ 1, and _ℓi_ mod 6 must be the unique solution of (C.internal). Its
quotient is _ki_ = _⌊ℓi/_ 6 _⌋_ . The final compensated congruence is equivalent to (C.top), so _ℓ_ 1 mod 18 is the unique
first residue and _k_ 1 = _⌊ℓ_ 1 _/_ 18 _⌋_ . These recovered inputs reproduce the vector. 

For _r_ = 1, one has _D_ = 2 _[e]_ + 3(2 _[e]_ _y_ 0 _−_ 4 _[d]_ ) _≡_ 2 _[e]_ (mod 27), so the base congruence makes _c_ 1 = 0. Thus
_ℓ_ 1 = 18 _k_ 1, exactly the original single-parameter lift. For a general prefix,



_S_ = 18 _k_ 1 + 6



_r_



_i_ =2



_ki_ +



_r_



_i_ =1



_ci._ (C.totalincrement)



The uniformly bounded residue corrections give the counting cost.


**A** **small** **parity-changing** **example** Use the seed 101, with _d_ = 4 _, e_ = 1, and its first two valuations (4 _,_ 1),
ending at 29. Set _k_ = (0 _,_ 0) and choose _Y_ 1 _≡_ 2 (mod 3). The algorithm gives


( _ℓ_ 1 _, ℓ_ 2) = (11 _,_ 2) _,_ _Y_ 1 = 77 _,_ _Y_ 0 = 841045 _._



Indeed



3 _·_ 841045 + 1 = 2 [15] _·_ 77 _,_ 3 _·_ 77 + 1 = 2 [3] _·_ 29 _._



The total added valuation is 13. The roots are


_Ms_ = (841045 2 [2] _[s][−]_ [20] _−_ 1) _/_ 3 _,_ _τ_ 1( _Ms_ ) = 2 _s_ + 19 _._


For example, at _b_ = 5 _, H_ = 11 _, s_ = 11, the root is 1121393 _>_ 16 [5], while all its subsequent odd states are below
16 [5] . Its ordinary first hitting time is 41. This is an arithmetic example only; the density theorem still retains
its canonical analytic range for _b_ .


Here _e_ ( _Y_ 0) = 2, although the seed parameter is _e_ = 1. The compensated incoming exponent has automatically
changed parity. Keeping _e_ ( _Y_ 0) = _e_ ( _y_ 0) would wrongly exclude this valid family.


81


**Relation** **to** **the** **rectangular** **family** Every rectangular vector satisfies the completed family’s conditions:
it is integral, all intermediate states are units, and its affine coefficient is one modulo nine. Theorem C.6
therefore recovers it uniquely. The completed family is strictly larger; the example above contains an odd
increment and cannot be a rectangular vector.


The original recurrence (C.rectcount) remains the exact count of its original rectangular set. It must not be
presented as the exact count of the larger residue-completed set.


**C.5.** **Counting** **completed** **layers**


**Lemma** **C.7** **(quotient-simplex** **count).**


For _r_ _≥_ 1, define


_Qr_ ( _n_ ) = # _{k_ _∈_ Z _[r]_ _≥_ 0 [: 3] _[k]_ [1] [+] _[ k]_ [2] [+] _[ · · ·]_ [ +] _[ k][r]_ _[≤]_ _[n][}][,]_ _Qr_ ( _n_ ) = 0 ( _n <_ 0) _._


Then



_Qr_ ( _n_ ) =



_⌊n/_ 3 _⌋_



_v_ =0




- _n −_ 3 _v_ + _r −_ 1�

_._ (C.quotientcount)

_r −_ 1



This counts all choices of the remaining _r −_ 1 coordinates and unused budget after choosing _k_ 1 = _v_ .


For an efficient exact evaluation, write _n_ = 3 _m_ + _a_, _a ∈{_ 0 _,_ 1 _,_ 2 _}_, and



_j_
�( _−_ 1) _[j][−][v]_


_v_ =0




- _j_

_v_




_Pr,a_ ( _v_ ) _._



_Pr,a_ ( _u_ ) =



�3 _u_ + _a_ + _r −_ 1�

_,_ _dj_ =

_r −_ 1



Then



_Qr_ (3 _m_ + _a_ ) =



_r−_ 1



_j_ =0



_dj_




- _m_ + 1�

_._ (C.quotienteval)

_j_ + 1



**Proof.** Reindex the sum in (C.quotientcount) as [�] _u_ _[m]_



**Proof.** Reindex the sum in (C.quotientcount) as [�] _u_ =0 _[P][r,a]_ [(] _[u]_ [).] [The] [polynomial] [has] [degree] _[r][ −]_ [1,] [so] [its] [finite]

Newton expansion is _P_ ( _u_ ) = [�] _j_ _[r]_ =0 _[−]_ [1] _[d][j]_ - _uj_ �. Summing and using [�] _u_ _[m]_ =0 - _uj_ - = - _mj_ +1+1� proves (C.quotienteval).




 - _u_
_j_



�. Summing and using [�] _u_ _[m]_




- _m_ +1
_j_ +1



Newton expansion is _P_ ( _u_ ) = [�] _j_ =0 _[d][j]_ - _uj_ �. Summing and using [�] _u_ =0 - _uj_ - = - _mj_ +1+1� proves (C.quotienteval).

All arithmetic is integer arithmetic. 

Thus the dimension-43 count is evaluated from a degree-42 polynomial using exact binomial operations.


**Lemma** **C.8** **(disjoint** **last-nonzero** **layers** **with** **explicit** **correction** **budgets).**


A nonzero increment vector has a unique last nonzero coordinate _r_ . Later coordinates are zero, so it is the
_r_ -prefix construction. At its last internal step, _Yr_ = _yr_ . The two residue completions for _cr_ are



_j_ =0 _[d][j]_



_u_ =0




- _u_
_j_




- =



_cr_ = 0 or _cr_ = _σr_ :=




2 _,_ _yr−_ 1 _≡_ 1 (mod 3) _,_
4 _,_ _yr−_ 1 _≡_ 2 (mod 3) _._



The first choice preserves the original residue of _yr−_ 1, and the other switches it.


For _r_ _≥_ 2, each of the earlier _r −_ 2 internal residues is freely chosen from two units. The first correction is at
most 17, and those earlier internal corrections are at most five each. Consequently a fixed last correction
_c ∈{_ 0 _, σr}_ has total correction at most


_δr,c_ = 17 + 5( _r −_ 2) + _c_ = 5 _r_ + 7 + _c._ (C.correctionbudget)


To ensure _ℓr_ _>_ 0, use three disjoint classes:



Guaranteed
free-quotient
budget



Class



Last residue

correction Last quotient Earlier branch choices



A 0 _kr_ _≥_ 1 2 _[r][−]_ [2] subtract _δr,_ 0 + 6
from 2 _T_


82


Guaranteed
free-quotient
budget



Class



Last residue

correction Last quotient Earlier branch choices



B _σr_ _kr_ _≥_ 1 2 _[r][−]_ [2] subtract
_δr,σr_ + 6 from
2 _T_
C _σr_ _kr_ = 0 2 _[r][−]_ [2] subtract _δr,σr_
from 2 _T_


Subtract one from _kr_ in A and B. In C omit the last quotient. The exact number in the selected parameter
classes is



�� 2 _T_ _−_ _δr,_ 0 _−_ 6
6



��
+ _Qr_



�� 2 _T_ _−_ _δr,σr_ _−_ 6
6



��



(C.selectedcount)



Λ _r_ ( _T_ ) = 2 _[r][−]_ [2]




_Qr_



���
( _r_ _≥_ 2) _,_



+ _Qr−_ 1


where Λ _r_ ( _T_ ) = 0 for _T_ _<_ 0, and



�� 2 _T_ _−_ _δr,σr_
6



Λ1( _T_ ) = max(0 _, ⌊T/_ 9 _⌋_ ) _._


**Proof.** The last-step residues follow by multiplying the original numerator residue, either four or seven
modulo nine, by powers of two. The alternate valid unit output occurs at exponent two or four respectively.
At this last step, _cr_ is independent of its own quotient _kr_, because 2 [6] _≡_ 1 (mod 9). Earlier corrections may
depend on downstream quotients through the computed states; the uniform bounds cover that dependence.


For each fixed earlier branch string, (C.totalincrement) and the correction budget ensure _S_ _≤_ 2 _T_ . The
quotient counts are precisely (C.quotientcount). Theorem C.6 is injective in all the choices, and the three
last-quotient/residue classes are disjoint. Therefore multiplication by 2 _[r][−]_ [2] and addition are exact counts of
the chosen parameter classes. At _r_ = 1, the nonzero shifts are exactly 18 _k_ 1 _≤_ 2 _T_, _k_ 1 _≥_ 1. 

These are exact counts of **explicitly** **selected** **safe** **parameter** **sets** . They are lower bounds on the count of
all admissible completed vectors, because an individual vector can have a smaller correction than the common
budget used above. Neither rounding nor a distributional assumption enters the selected counts.


**The** **larger** **finite** **domain** For every prefix _r_, let _Lr_ consist of all nonnegative vectors with last nonzero
coordinate _r_, satisfying the physical unit conditions, (C.compensated), and _S_ _≤_ 2 _Tr_ . This is a finite,
deterministically decidable set. Theorem C.6 enumerates it by bounded quotient vectors and unit branches,
followed by its literal total-budget test. It contains the selected classes of Lemma C.8.


Padded zero suffixes identify these as disjoint layers of the full original certificate. The single all-zero vector is
added once per seed, not once for every prefix.


For a depth- _D_ seed, all these choices inject into the unrestricted depth- _D_ completion parameters with
18 _k_ 1 + 6 [�] _i≥_ 2 _[k][i]_ _[≤]_ [2] _[T]_ [0][.] [Thus] [the] [number] [of] [its] [blocks,] [including] [its] [zero] [vector,] [is] [at] [most]


2 _[D][−]_ [1] _QD_ ( _⌊T_ 0 _/_ 3 _⌋_ ) _._ (C.blockcount)


This upper bound deliberately ignores some completion and height costs. It is used only for the domain
condition.


**Structural** **count** **improvement** **at** **fixed** **dimension** For fixed _r_, let _Nr_ ( _T_ ) count all completed vectors
with _S_ _≤_ 2 _T_, before imposing a prefix-specific height correction. For _r_ _≥_ 2, the last residue correction is at
most four, the first is at most seventeen, and the other corrections total at most 5( _r −_ 2). Thus



��
_≤Nr_ ( _T_ ) _≤_ 2 _[r][−]_ [1] _Qr_ ( _⌊T/_ 3 _⌋_ ) _._



2 _[r][−]_ [1] _Qr_



�� 2 _T_ _−_ (5 _r_ + 11)

6



The same quotient-simplex argument as for (C.volume), now with weights (3 _,_ 1 _, . . .,_ 1), gives _Qr_ ( _n_ ) =
_n_ _[r]_ _/_ (3 _r_ !) + _Or_ ( _n_ _[r][−]_ [1] ). Therefore



_Nr_ ( _T_ ) = [2] _[r][−]_ [1]



3 _[r]_ [+1] _r_ ! _[T][ r]_ [ +] _[ O][r]_ [(] _[T][ r][−]_ [1][)] _[.]_



83


For _r_ = 1 and _T_ _≥_ 0, the exact count is 1 + _⌊T/_ 9 _⌋_, with the same leading coefficient. The selected last-layer
formula (C.selectedcount) has this same degree- _r_ leading coefficient: the first two terms supply it, while the
third and the shorter layers have lower degree.


Relative to the rectangular lattice’s degree- _r_ coefficient in (C.volume), the ratio is


2 _[r][−]_ [1] 3 [(] _[r][−]_ [1)(] _[r]_ [+2)] _[/]_ [2] _._


This asymptotic comparison holds with _r_ fixed. The canonical finite result uses the explicit counts and
inequalities below.


**Retained-layer** **multiplier** **for** **the** **completed** **construction** Define



_R_

_G_ - _R_ = _α_ 0 _[−]_ [1] + 
_r_ =1



Λ _r_ ( _Tr_ )

_βr_



_._ (C.layerscore)



Then

_G_            - _R −_ _G_            - _R−_ 1 = Λ _R_ ( _TR_ ) _/βR_ _≥_ 0 _._


Every nonempty selected new layer gives a strictly positive increment. Crucially, a later _βR_, height correction, or
shorter budget never replaces the earlier layers’ retained certificates. This is the analogue of (C.rectincrement),
with both residue corrections and height bounds included.


Using the exact count of _Lr_, or finer per-vector coefficients from (C.exactalpha), can improve this convenient
explicit multiplier further. The selected-set formula is not asserted to equal the exact shared score.


**C.6.** **Finite-family** **score** **comparison**


**Theorem** **C.9** **(residue-completed** **finite-family** **score** **comparison).**


Retain the analytic and counting inputs of the main text. Fix a nonempty finite collection of certified convergent
odd unit seeds _y_, greater than one, each with parameters _e_ = _e_ ( _y_ ) _, d_ satisfying (C.seed)–(C.baseheight). For
each seed choose a terminal prefix length 1 _≤_ _R ≤_ _D_, where _D_ is its certified first-hitting depth, and assume
_βR_ _<_ 1. Earlier leading coefficients are smaller by (C.betastep). Form _χr, Tr_ separately for every 1 _≤_ _r_ _≤_ _R_ .


Use the zero vector once and any or all of the finite completed layers _Lr_ . In particular one may use the full
layer sets. Require that generated targets from different seeds be distinct; pairwise distinct full accelerated
first-hitting depths suffice. Retain the original block _{Rs_ : _s ∈Sq}_ .


The finite score comparisons below hold for every _q_ _≥_ 2. For the persistent-mark and density conclusions,
take _q_ = _qN_ and _p_ = _P_, as in (R.markapplication). The resulting root family is a finite convergent antichain,
partitioned into complete unit-residue blocks; at _q_ = _qN_ these blocks carry the common persistent marks
(G.marks). With the selected classes included, set



A = 1 +






seeds _y_



_G_ - _Ry_ _._



Then

_WF_ [joint] ( _q, P_ ) _>_ A _W_ ( _q, P_ ) _>_ 0 _._ (C.master)


All roots are at least 16 _[b]_, every later odd state from a new root is below 16 _[b]_, the largest root is the largest
baseline root, and every root clock is given by (C.clock).


Let



_J_ up = 1 + 

_y_



2 _[R][y][−]_ [1] _QRy_ ( _⌊T_ 0 _,y/_ 3 _⌋_ ) _._



The following bound holds:



_F_ [joint] _<_ [4]



_W_ [joint]



(C.domain)
3 _[J]_ [up][16] _[−][b][.]_



At _q_ = _qN_, whenever the shared score is within _W_ max, (D.finitepool) gives the corresponding every-clock
density bound. If the right side of (C.domain) is at most 2 _[−]_ [4096], all positive scores in (C.master) are also in
the cubic comparison range.


**Proof.** The geometric and residue lemmas prove each block’s admissibility. A target’s modified first-hitting
depth is unchanged, so the stated cross-seed condition proves target distinctness. Within a seed, actual


84


valuations recover the increment vector and hence its unique layer. A root’s next odd value identifies its block.
The height barrier proves no root subsequently visits any selected root. Therefore there is one aggregate 1 _/x_
bound on each source weight.


Every block uses the same capacity _Bq_ and mass requirement _KqP_ . At _q_ = _qN_, the mark identity, uniform
over roots, and full variation bound supply these as actual persistent marks in every complete block. For
the zero vector use the factor _α_ 0 _[−]_ [1][.] [In] [layer] _[r]_ [,] [(C.affine)] [gives] _[M][s]_ _[< β][r][R][s]_ [,] [so] [(R.blockcomparison)] [supplies] [a]

strict block factor _βr_ _[−]_ [1][.] [Count] [the] [disjoint] [selected] [classes] [by] [(C.selectedcount),] [sum] [their] [budgets,] [retain] [the]

baseline block, and apply the shared-score dominance (R.jointdominance). This proves (C.master).


For (C.domain), the constant vector _vr_ = _P_ _≤_ 1 is feasible in (R.jointscore). Each block obeys _Ms_ +1 = 4 _Ms_ +1
on the full sequence of consecutive indices and starts at least at 16 _[b]_ . Its finite unit-subset reciprocal sum is
strictly less than [�] _j≥_ 0 [4] _[−][j]_ [16] _[−][b]_ [= (4] _[/]_ [3)16] _[−][b]_ [.] [Bound] [the] [number] [of] [blocks] [by] [(C.blockcount)] [and] [include] [the]

baseline block. This proves an upper bound on the finite allocation minimum, with no sum over infinitely
many physical histories. The remaining density conclusion is (D.finitepool). 

For a seed used only through a proper prefix, (C.blockcount) and (C.domain) use that prefix length and pad
shorter layers only to it. Distinctness still uses the full first-hitting depth of its certified original trajectory.
The canonical application below uses full prefixes, so these lengths coincide there.


**Strongest** **finite** **certificate** **retained** **by** **the** **theorem** For the explicitly defined finite family,
(R.jointscore) retains the full residue coupling and exact root denominators. It dominates the sum of
individual block minima, which in turn dominates the exact coefficient sum (R.blockcomparison) and the
selected-count multiplier (C.master). The resulting certificate hierarchy is


shared residue allocation _≥_ separate block allocations


_>_ exact affine-coefficient comparison _≥_ certified cell/layer comparisons _._


The rectangular _Eb_ certificate is retained as a benchmark. In the canonical completed family its rectangular
blocks are contained in the full completed layers: their original prefixes have zero height correction, their
budgets are unchanged, and the completion theorem recovers their vectors. The larger family is not obtained
by changing the definition of _Eb_ .


**C.7.** **Canonical** **certificates** **and** **density** **bounds**



Here _q_ = _qN_, _p_ = _P_, and _W_ [joint]



_F_ [joint] = _WF_ [joint]



Here _q_ = _qN_, _p_ = _P_, and _WF_ = _WF_ ( _qN_ _, P_ ). The three certificates used here have the following exact

data:



Ordinary

time



Maximum

odd state _α_ 0



Seed _y_ _d_ _e_



Full odd
depth _D_



101 4 1 7 25 101 101128
193 5 2 43 119 3077 193256
12289 8 2 14 50 12289 1228916384


Their complete valuation words, in forward order and ending at the first hit of one, are:

```
101:
 4, 1, 3, 1, 2, 3, 4

193:
 2, 2, 3, 2, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2,
 1, 1, 1, 2, 3, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1,
 3, 1, 1, 1, 4, 2, 2, 4, 3, 1, 1, 5, 4

12289:
 2, 2, 2, 2, 2, 4, 1, 5, 3, 3, 1, 2, 3, 4

```

Apply 3 _y_ + 1, check the displayed exact valuation, and divide by its power of two at every step. This
reconstructs each finite certificate; no assumption about an uncertified trajectory is needed.


The full-prefix leading data are


85


Seed _AD_ _βD_ Γ _D_ _χD_



Final _TD_ at

_b_ = 2 [25]



101 18 20482187 20482187 0 67,108,860
2 [68] 262144
193 76 3 [43] 19683 2 67,108,858
12289 36 41943044782969 41943044782969 0 67,108,857


All full-prefix _βD_ are less than one, and hence so are the earlier _βr_ . For 193, Γ43 lies strictly between four and
sixteen, so the least height correction is exactly two. Its earlier layers retain the smaller correction appropriate
to each prefix.


The base minimum-root excesses over 16 _[b]_ are, respectively,


5 16 _[b]_ _−_ 32 16 _[b]_ _−_ 64 16 _[b]_ _−_ 4096
_,_ _,_ _._
96 192 12288


They are positive for _b ≥_ 4, and the maximum certified odd state of each target is below 16 [4] . These verify the
finite base conditions. The analytic application continues to use _b_ = 2 [25] .


**Exact** **score** **multiplier** For every seed and prefix, compute _βy,r,_ Γ _y,r, χy,r_ from (C.leading) and
(C.heightdebit), and Λ _y,r_ from (C.selectedcount). Define








1
_αy_



A _b_ = 1 +




   

( _y,d,D_ )=(101 _,_ 4 _,_ 7) _,_ (193 _,_ 5 _,_ 43) _,_ (12289 _,_ 8 _,_ 14)



+



_D_



_r_ =1



Λ _y,r_ (2 _b −_ _d_ + _e_ ( _y_ ) _−_ 1 _−_ _χy,r_ )

_βy,r_



_._ (C.factor)



This is an exact rational definition involving 64 prefix layers. Each integer count is evaluated by the finitedifference formula (C.quotienteval). It does not require a root list, a residue table at the canonical _qN_, or an
optimized value of _c_ FM.


At _b_ = 2 [25],

A _b_ _≈_ 2 _._ 9273409933096237 _×_ 10 [275] _,_

A [3] _b_ _[≈]_ [2] _[.]_ [5085337209674080] _[ ×]_ [ 10][826] _[,]_

(A _b/Eb_ ) [3] _≈_ 2 _._ 0173520932097131 _×_ 10 [697] _._


The following strict inequalities




[3] _b_ _[>]_ [250]



(C.numericguards)
100 [10][697]



A [3]




[250] (A _b/Eb_ ) [3] _>_ [201]

100 [10][826] _[,]_ 100



are checked by integer cross-multiplication of exact fractions. Decimal displays play no role in the inequalities.


**Benchmark** **root** **families**


Certificate Fixed meaning Guaranteed score multiplier over _W∗_



_Cb_ One-coordinate period-nine
lifts


_Db_ Rectangular multivariate
volume estimate, prefixes
(7 _,_ 13 _,_ 13)


_Eb_ Exact rectangular counts with
retained layers, prefixes
(7 _,_ 15 _,_ 14)


A _b_ Residue-completed increments,
height corrections, full prefixes
(7 _,_ 43 _,_ 14)


86



57101167060327 _/_ 1953295

_≈_ 2 _._ 9233253 _×_ 10 [7]


5 _._ 324667695451 _. . ._

_×_ 10 [42]


1 _._ 0753406914595744 _. . ._

_×_ 10 [43]


2 _._ 9273409933096237 _. . ._

_×_ 10 [275]


For clarity, the one-coordinate and rectangular-volume benchmarks are the literal quantities



��� 24 [192]
19 [+] 145




+




- - 2 _b −_ 7
1 +
9



�� 12288
9217 _[,]_



(C.earlier)



_Cb_ = 1 +




- - 2 _b −_ 4
1 +
9



_Db_ = 1 + [(2] _[b][ −]_ [4)][7]




[(2] _[b][ −]_ [4)][7] (2 _b −_ 4) [13]

7! 2 [11] 3 [28] [+] 13! 1269760 3



(2 _b −_ 4) [13] (2 _b −_ 7) [13]

13! 1269760 3 [91] [+] 13! 1310720 3



13! 1310720 3 [91] _[.]_



The affine comparison and the rectangular simplex bound give these weaker benchmarks by retaining their
indicated blocks and leading ceilings. The definition of _Eb_ in (C.E) retains each earlier layer’s sharper
coefficient. The full completed family contains those rectangular blocks: their original prefixes have zero
height correction and unchanged budgets. None of these symbols is redefined to mean the larger completed
family. The exact counts and rational evaluations accompany the computational evidence.


**Domain** **and** **root** **clocks** The canonical block-count upper bound is


_J_ up = 1 + 2 [6] _Q_ 7( _⌊_ 67108860 _/_ 3 _⌋_ ) + 2 [42] _Q_ 43( _⌊_ 67108860 _/_ 3 _⌋_ ) + 2 [13] _Q_ 14( _⌊_ 67108857 _/_ 3 _⌋_ ) _._


The exact scalar check is

4 _J_ up _<_ 3 _·_ 2 [916] _._ (C.countguard)


Equations (C.master)–(C.domain) therefore give


0 _<_ A _bW∗_ _< WF_ [joint] _<_ 2 [916] _[−]_ [4] _[b]_ = 2 _[−]_ [134216812] _<_ 2 _[−]_ [4096] _._ (C.domainguard)


The feasible constant vector supplies this upper bound for the allocation minimum.


The large relative factor has a separate absolute scale. All retained mass bounds are at most _W/µ_, including
(D.refinedmass), so


_c_ comp( _W_ ) _≤_ [32] _[< W]_ (0 _< W_ _≤_ 2 _[−]_ [4096] ) _,_

225 [(] _[e]_ [9] _[W/]_ [4] _[ −]_ [1)] _[ ≤]_ [16] 25 _[W]_


using _e_ _[z]_ _−_ 1 _≤_ _z/_ (1 _−_ _z_ ) _≤_ 2 _z_ for 0 _≤_ _z_ _≤_ 1 _/_ 2. Thus the strengthened **certified** **formula** **itself** remains
smaller than 2 _[−]_ [134216812] . The displayed power is a small-score domain condition, not an evaluation of the
absolute density formula. The further level loss is quantified for the named formulas in (Q.formulascale) and
(Q.refinedscale). Neither statement bounds the actual convergence density from above.


The ordinary root-clock excess over the indexed baseline root _Rs_, whose clock is 2 _s_ + 1, is



_e_ ( _y_ ) + _τ_ 1( _y_ ) _−_ 2 _d_ =








18 _,_ _y_ = 101 _,_

111 _,_ _y_ = 193 _,_

36 _,_ _y_ = 12289 _._







The baseline block is retained, and every seed’s zero block is retained. Thus the largest root is exactly the
largest baseline root, and the largest root clock is exactly the old maximum plus 111. None of the quotient
vectors, residue choices, prefix lengths, or height corrections changes these formulas.


**Consequence** **for** **the** **density** **formula** Apply (D.finitepool) to the completed family with target one, and
apply (Q.cubicscore) directly to the pairs ( _W∗,_ A _bW∗_ ), ( _EbW∗,_ A _bW∗_ ), and (A _bW∗, WF_ [joint] ). Their hypotheses

follow from (C.domainguard), (C.numericguards), and positivity of _Eb_ . With the constants named in
(I.constants), this proves (I.rootdensity). For every _c > c_ 0,



_d_ ( _Gc_ ) _≥_ _c_ FM( _WF_ [joint] ) _> c_ FM(A _bW∗_ ) _>_ 2 _._ 50 _×_ 10 [826] _c_ FM( _W∗_ ) _,_

_c_ FM(A _bW∗_ ) _>_ 2 _._ 01 _×_ 10 [697] _c_ FM( _EbW∗_ ) _._



(C.densitygain)



These compare certified lower-bound formulas at the same analytic envelope and moment tables. They do not
compare actual densities or evaluate the absolute optimized constant. The second line follows from the literal
score pair, not division of independent lower bounds. The primary quantitative improvement of this appendix
is the score guarantee (C.master).


Within these three fixed prefixes and incoming budgets, replacing every selected count and every reciprocal

coefficient by its allowed upper bound changes the additive comparison factor by at most



1 + (4 _/_ 3)( _J_ up _−_ 1)
A _b_



= 1 _._ 1989376587603659 _. . . <_ 1 _._ 199 _._ (C.localceiling)


87


Every block coefficient exceeds 3 _/_ 4, so each contributes less than 4 _/_ 3, and (C.blockcount) bounds the number.
This bounds that additive coefficient comparison only. It does not bound the shared allocation minimum,
other seeds, or a changed height geometry.

The combined refined bound is _d_ ( _Gc_ ) _≥_ _c_ comp( _WF_ [joint] ) for every _c_ _>_ _c_ 0, by (D.finitepool). Equation

(Q.sixteengain) makes it strictly larger than the pure-fractional bound displayed here. The cubic multipliers in (C.densitygain) retain their named _c_ FM meaning; (Q.sixteencubic) supplies the corresponding
comparison for _c_ FM _,_ 16, not for _c_ comp.


**C.8.** **A** **shared-allocation** **example:** **the** **101** **block**


There is a strict gain beyond summing separate minima even before the valuation extension. For the base
block



_Ms_ = [101]




[101] 9 _ϕ_ ( _r_ ) = 128 _[−]_ [1] (101 _r −_ 9) (mod 3 _[q]_ ) _,_

128 _[R][s][ −]_ 128 _[,]_



the affine permutation sends the baseline root residue to the new one. Writing _α_ = 101 _/_ 128, the valuation
identity gives


_ϕ_ _[k]_ ( _r_ ) _−_ _r_ = ( _α_ _[k]_ _−_ 1)( _r_ + 1 _/_ 3) _,_ _ν_ 3( _ϕ_ _[k]_ ( _r_ ) _−_ _r_ ) = 2 + _ν_ 3( _k_ ) ( _k_ _≥_ 1) _._ (C.101orbits)


Indeed _ν_ 3( _α −_ 1) = 3; cubing a unit congruent to one modulo three raises the valuation of its difference from
one by one, and an exponent prime to three preserves it. Also _ν_ 3( _r_ + 1 _/_ 3) = _−_ 1 for every integer _r_ . Thus, for
_q_ _≥_ 3, every unit orbit has length 3 _[q][−]_ [2] .


For _q_ _≥_ 4, 0 _<_ _p_ _≤_ 1, both separate allocation minima uniquely fill the largest roots first, to the common
cap _Bq_ = (2 _/_ 3)2 _[q]_, with at most one partial entry. This follows by transferring mass from a larger reciprocal
cost to a smaller one; all costs are distinct. Their minimizing index vectors therefore agree. A common
residue-labeled minimizer would have to be _ϕ_ -invariant. Its nonempty support has size




- _Kqp_ - _≤⌈_ (3 _/_ 2) _[q]_ _⌉_ _<_ 3 _[q][−]_ [2] _._
_Bq_



For the last inequality, (3 _/_ 2) _[q]_ _/_ 3 _[q][−]_ [2] = 9 _/_ 2 _[q]_ _≤_ 9 _/_ 16 and 3 _[q][−]_ [2] _≥_ 9. Such a support cannot contain a whole
orbit. By (R.jointdominance),


_W{_ [joint] _R,M_ _}_ [(] _[q, p]_ [)] _[ > W]_ [(] _[q, p]_ [) +] _[ W]_ [101][(] _[q, p]_ [)] _[ >]_ [ (1 + 128] _[/]_ [101)] _[W]_ [(] _[q, p]_ [)] _[.]_ (C.strict101)


No invariance of _gN_ under _ϕ_ is used. The strict conclusion excludes _p_ = 0; at _q_ = 1 _,_ 2 the affine map is the
identity. This argument supplies strictness without a numerical lower bound on the extra shared-allocation
gap.


**C.9.** **Limits** **at** **fixed** **height**


The completed construction remains in a specific height geometry. Put _X_ = 16 _[b]_, with the canonical _b_ = 2 [25] .
Its affine blocks have




_[−]_ [1]
_Ms_ = 4 _[s][−][H]_ _n_ + [4] _[s][−][H]_



_._
3




_[−]_ [1] _[−]_ [1]

_,_ _X_ _≤_ _n ≤_ _RH_ = [4] _[X]_
3 3



To preserve exactly the baseline unit index set, one requires _n ≡_ 2 (mod 3), since _H_ _≡_ 2 (mod 3). For an
odd _n_ in this interval, the next odd value is below _X_ exactly when _ν_ 2(3 _n_ + 1) _≥_ 2: valuation one gives a
value exceeding _X_, while valuation at least two gives a value at most _X_, with equality impossible for an odd
output. Hence _n ≡_ 1 (mod 4). As _X_ _≡_ 4 (mod 36), the exact list satisfying these structural conditions is


_[−]_ [4] [+ 32]
_n_ = _X_ + 1 + 12 _j,_ 0 _≤_ _j_ _≤_ _[X]_ _,_ _J_ struct = _[X]_ _._ (C.structuralcount)
36 36


This counts candidates. Convergence and the remaining trajectory-height conditions still require certificates.
Distinct seed descriptions cannot be counted twice if they give the same _n_ .


There is a separate upper bound on the score obtainable within this geometry. For _J_ _≥_ 1 distinct such
complete blocks, put _K_ = _Kq_ = 2 _·_ 3 _[q][−]_ [1] and _ℓ_ = _⌊K/_ (2 _J_ ) _⌋_ . Remove the _ℓ_ smallest-index roots from every
block and exclude all their residue classes. At least _K/_ 2 residues remain, and every root at a remaining
residue is at least _X_ 4 _[ℓ]_ . Assign total mass _KP_ uniformly to the remaining residues. Its entries are at most
2 _P_ _≤_ 2 _≤_ _Bq_, so it is feasible for (R.jointscore). Therefore



_F_ [joint] _≤_ _[KPJ]_



_W_ [joint]



4 _[−][ℓ]_ _._ (C.geometryceiling)
_X_



88


At the canonical level, _N_ _≥_ 17: _VN_ _≤_ 1 cannot hold at _N_ = 16, since _t ≥_ 4 _b_, _λ >_ 1 _/_ 4, and _V_ 16 _>_ 2 [4] _[b][−]_ [32] _>_ 1.
Consequently _q_ _≥_ 17 _b ≥_ 16 _b_, _K_ _≥_ 2 _[q]_ _≥_ _X_ [4], and _J_ _≤_ _J_ struct _≤_ _X_ . It follows that


_ℓ_ _≥_ _K/_ (4 _X_ ) _≥_ 2 [12] _[b][−]_ [2] _,_ _K_ _≤_ _ℓ_ [2] _≤_ 2 _[ℓ]_ _,_ _WF_ [joint] _≤_ 2 _[−][ℓ]_ _≤_ 2 _[−]_ [2][402653182] _._ (C.fixedceiling)



_K_, since _K_ _≥_ _X_ [4] _≥_ 16 _X_ [2] . The integer inequality _ℓ_ [2] _≤_ 2 _[ℓ]_



The floor costs at most a factor two, and _ℓ_ _≥_



_√_



holds for _ℓ_ _≥_ 4. This bounds the stated mean-and-capacity allocation certificate. Since _c_ comp( _W_ ) _< W_ in the
small-score domain, it also bounds that formula. It places no upper bound on the actual density of convergent
integers. Other height geometries or stronger information about the reference marks are outside this counting
ceiling.


**Appendix** **D.** **Further** **consequences** **of** **the** **reference-law** **estimates**


This appendix records consequences of the reference-law estimates beyond the three branches used in the
explicit density recipe (D.densityrecipe). Convex-order inequalities propagate the whole concentration profile,
whose finite allocation problem gives (D.profiledensity). Projectivity and summable mixing also give bounded
relative entropy (F.entropybound). These results require no change to the root or counting constructions; a
strict numerical improvement from the profile remains unproved.


The notation is inherited from Sections 9 and 10: _fn_ has mean one on _Gn_, _Hm_ has mean _µ_ = 8 _/_ 9, and
_L_ = 2 log 2 is the limiting capacity coefficient. In Section D.2, _W_ is a source-family score in the range of
(D.mass), and _pm_ = ( _W_ _−_ _κϵm_ )+ is its coarse marked-mass bound. The symbols _Ds_ ( _n_ ) and _rs_ in Section D.3

denote divergence and its rate; they are unrelated to the seed-prefix depth _D_ in Appendix C.


**D.1.** **Convex-order** **inequalities** **for** **the** **reference** **density** **and** **fan**


The affine mixture (F.mixture), which proves the moment inequality (F.inheritance), also permits a general
convex test.


**Proposition** **D.1** **(convex-order** **inequality).** For every finite convex function Φ : [0 _, ∞_ ) _→_ R and integers
_u, v_ _≥_ 0,



_⟨_ Φ( _fu_ + _v_ ) _⟩u_ + _v_ _≤_ 1 3 _[u]_ [+] _[v]_

_x∈Gu_






_y∈Gv_



Φ( _fu_ ( _x_ ) _fv_ ( _y_ )) _._ (F.convex)



_Proof._ Fix _y_ in (F.mixture). If _fv_ ( _y_ ) _>_ 0, divide its coefficients by their sum _fv_ ( _y_ ) and apply Jensen to the

convex function _z_ _�→_ Φ( _fv_ ( _y_ ) _z_ ). Averaging over the affine permutations of _Gu_ gives



3 _[−][u]_ [�]


_z∈Gu_



Φ( _fu_ + _v_ ( _y_ + 3 _[v]_ _z_ )) _≤_ 3 _[−][u]_ [�]


_x∈Gu_



Φ( _fv_ ( _y_ ) _fu_ ( _x_ )) _._



If _fv_ ( _y_ ) = 0, both sides equal Φ(0). Average over _y_ . The countable mixture can be grouped by the finitely
many values of _fu_, so ordinary finite Jensen suffices. A zero-length block gives equality. 

Both compared distributions have mean one. Thus (F.convex) is a convex-order bound: every convex test has
no larger average for the combined law than for the product of the two independent finite-table variables.
Moment inheritance is its power-function specialization. The positive-part tests used in (D.hinge) will retain
more of the upper tail than one power moment.


The same mixture gives the version needed for the whole fan:



_⟨_ Φ( _Hu_ + _v_ ) _⟩u_ + _v_ _≤_ 1 3 _[u]_ [+] _[v]_

_x∈Gu_






_y∈Gv_



Φ( _fu_ ( _x_ ) _Hv_ ( _y_ )) _._ (F.convexfan)



To prove this, split _fu_ + _v_ +1 into a prefix of length _u_ and a suffix of length _v_ + 1. In the fiberwise proof of
(F.convex), restrict the suffix residue to the 2 mod 3 coset and replace the test by _z_ _�→_ Φ(4 _z/_ 9). The bijections

_ϕu_ + _v_ and _ϕv_ turn the two sides into (F.convexfan). The suffix coset has 3 _[v]_ elements, giving the displayed
normalization. This also covers _v_ = 0, for which the suffix has length one and _H_ 0 = 8 _/_ 9. Both sides have
mean 8 _/_ 9. Repeated application therefore bounds convex tests by product distributions; it need not recover
the exact distribution of _Hu_ + _v_ .


89


**D.2.** **The** **full** **concentration** **profile** **and** **optimal** **residue** **allocation**


The moment-to-mass estimate (D.generalp) is one way to use residue capacity. The following finite optimization
records the strongest bound obtained from the whole marker distribution and that capacity alone.


**Proposition** **D.2** **(optimal** **capacity** **bound).** Fix _m ≥_ 2, put _Q_ = 3 _[m]_, and let 0 _≤_ _p ≤_ _Lµ_ . Define







_Cm_ ( _p_ ) = min



��


_r∈Gm_



_wr_ : 0 _≤_ _wr_ _≤_ _L/Q,_



_wrHm_ ( _r_ ) _≥_ _p_



_._ (D.allocation)



Then




- _p −_ _L⟨_ ( _Hm −_ _t_ )+ _⟩m_






_r∈Gm_





_Cm_ ( _p_ ) = sup

_t>_ 0



+ _,_ 0 _≤Cm_ ( _p_ ) _≤_ _p/µ._ (D.hinge)
_t_



_Proof._ Put _hr_ = _Hm_ ( _r_ ) and _c_ = _L/Q_ . For every admissible allocation and _t >_ 0,



_p ≤_






_r_



_wrhr_ _≤_ _t_






_r_



_wr_ + _c_



�( _hr −_ _t_ )+ _._


_r_



This proves the lower bound by the displayed supremum. To attain it when _p_ _>_ 0, order the entries as
_h_ 1 _≥· · ·_ _≥_ _hQ_ and let _j_ be the least index with _c_ [�] _i≤j_ _[h][i]_ _[≥]_ _[p]_ [.] [Feasibility] [follows] [from] _[c]_ [ �] _i_ _[h][i]_ [=] _[Lµ]_ [,] [and]



_i≤j_ _[h][i]_ _[≥]_ _[p]_ [.] [Feasibility] [follows] [from] _[c]_ [ �]



_h_ 1 _≥· · ·_ _≥_ _hQ_ and let _j_ be the least index with _c_ [�] _i≤j_ _[h][i]_ _[≥]_ _[p]_ [.] [Feasibility] [follows] [from] _[c]_ [ �] _i_ _[h][i]_ [=] _[Lµ]_ [,] [and]

_hj_ _>_ 0. Fill the first _j −_ 1 entries to capacity, allocate ( _p −_ _c_ [�] _i<j_ _[h][i]_ [)] _[/h][j]_ [at] [entry] _[j]_ [,] [and] [leave] [the] [others]



_hj_ _>_ 0. Fill the first _j −_ 1 entries to capacity, allocate ( _p −_ _c_ [�] _i<j_ _[h][i]_ [)] _[/h][j]_ [at] [entry] _[j]_ [,] [and] [leave] [the] [others]

empty. The mass is



_c_ ( _j −_ 1) +



_p −_ _c_ [�] _i<j_ _[h][i]_

_hj_



_._



Choosing _t_ = _hj_ in (D.hinge) gives exactly this number, including ties. Thus there is an optimizer with at
most one partially occupied entry. At _p_ = 0, both sides are zero. The uniform allocation _wr_ = _p/_ ( _Qµ_ ) is
feasible and has mass _p/µ_, proving the upper bound. 

For any finite set _S_ _⊂_ (1 _, ∞_ ) of orders with valid moment ceilings, the allocation optimum dominates all their
capacity lower bounds simultaneously:




 - _≤Cm_ ( _pm_ ) _≤_ _W/µ._ (D.profiledominates)



max




- _{u_ [comp]



_m_ ( _W_ ) _} ∪{vs,m_ ( _W_ ) : _s ∈S}_



The zero-residual case is immediate. Otherwise apply (D.capacity), (D.generalp), and (D.complementexplicit)
to an allocation attaining _Cm_ ( _pm_ ). Its mass is at most _pm/µ_ _≤_ _W/µ_ _<_ _L/_ 2, so the centered inverse uses
exactly the increasing branch justified in (D.inverse). Hölder gives each other branch. There is no implied
ordering of the bounds as _s_ decreases. For example, for a constant marker one, capacity coefficient one and
residual mass 1 _/_ 2, the order 2 _,_ 3 _/_ 2 _,_ 5 _/_ 4 bounds are respectively 1 _/_ 4 _,_ 1 _/_ 8 _,_ 1 _/_ 32.


The feasible range is exact. At _p_ = _Lµ_, all positive-marker entries may be filled and zero-marker entries left
empty. If _p_ _>_ _Lµ_, no allocation is feasible, and the hinge supremum is infinite as _t_ _↓_ 0. Optimality here
concerns the residue-capacity constraints, not realization of an optimizing allocation by integer orbits.


For actual finite source families the coefficient is _TX_ = _TX,_ 3 _m,RX_, not _L_ . If _pX_ _≥_ 0 is a guaranteed coarse
marked mass at that cutoff, the correct finite inequality is







_UX_ _≥_




- _pX_ _−_ _TX_ _⟨_ ( _Hm −_ _t_ )+ _⟩m_



+ _._ (D.finitehinge)
_t_



For fixed _m_, any strict lower bound below _Cm_ ( _pm_ ) can be witnessed by one fixed threshold _t_ _>_ 0. First
choose that threshold, then a sufficiently small fixed graft tolerance, then a cutoff beyond which _TX_ and
the coarse error bound have their required accuracy. This proves the analogue of (D.mass) with _Cm_ ( _pm_ ) in
place of _um_ ( _W_ ). Its radial domain follows from _Cm_ ( _pm_ ) _≤_ _W/µ_ . Consequently (D.radial) also gives the valid
fixed-level bound

_d_ ( _Gc_ ) _≥D_ ( _Cm_ ( _pm_ )) _._ (D.profiledensity)


Only a fixed threshold is needed before the cutoff limit.


The functions _z_ _�→_ ( _z_ _−_ _t_ )+ are increasing and convex. Thus (F.convexfan), and finite pointwise upper
tables with directed rounding, can supply upper bounds for their averages. General convex tests need not be
increasing and cannot automatically use such upper tables. An efficient representation of these propagated
profiles would permit quantitative comparison with the explicit bound _c_ comp and the exact two-sided inverse
in (D.twosidedcapacity).


90


**D.3.** **Rényi** **divergence** **rates** **and** **bounded** **relative** **entropy**


For _s >_ 1 define the Rényi divergence from the uniform law, with relative entropy at order one, by


_Ds_ ( _n_ ) = [log] _[ M][s]_ [(] _[n]_ [)] _,_ _D_ 1( _n_ ) = _⟨fn_ log _fn⟩n,_ 0 log 0 := 0 _._

_s −_ 1


These are normalized using the mean-one density _fn_ .


**Proposition** **D.3** **(rates** **justified** **by** **inheritance).** For every _s ≥_ 1,



_rs_ := lim

_n→∞_



_rs_ := lim



_Ds_ ( _n_ )



= inf
_n_ _n≥_ 1



_n≥_ 1



_Ds_ ( _n_ ) _≥_ 0 _._ (F.divergencerate)

_n_



The rates are nondecreasing in _s_, and lim _s↓_ 1 _rs_ = _r_ 1. For a fixed _s >_ 1, if a block length _ℓ_ _≥_ 1 has certificates
_Ms_ ( _j_ ) _≤_ _Bj_ for 0 _≤_ _j_ _≤_ _ℓ_, with _B_ 0 = 1, then


_Ds_ ( _n_ ) _≤_ _nr_ ¯ _s_ + _Os,ℓ_ (1) _,_ _r_ ¯ _s_ = [log] _[ B][ℓ]_ (F.blockrate)

( _s −_ 1) _ℓ_ _[≥]_ _[r][s][.]_


The implicit constant here also depends on the fixed finite certificates.


_Proof._ For _s >_ 1, (F.inheritance) makes _Ds_ subadditive; Jensen gives nonnegativity. Finite-level differentiation

at order one gives _Ds_ ( _n_ ) _→_ _D_ 1( _n_ ), including zero entries by continuity. Taking this limit in subadditivity
proves it also for _D_ 1. For any nonnegative subadditive sequence _an_, write _n_ = _kℓ_ + _j_, 0 _≤_ _j_ _<_ _ℓ_ . Then
_an_ _≤_ _kaℓ_ + _aj_, so lim sup _an/n_ _≤_ _aℓ/ℓ_ . Taking the infimum over _ℓ_ and using the opposite bound from the
definition of the infimum proves (F.divergencerate). The same division into blocks using log _Bj/_ ( _s −_ 1) proves
(F.blockrate).


For a finite mean-one density, Hölder makes _s �→_ log _⟨f_ _[s]_ _⟩_ convex. Its value at one is zero, so its secant slope
from one, _Ds_, is nondecreasing. Thus _rs_ is nondecreasing, and the two infima commute:



inf

_n≥_ 1 _s>_ [inf] 1



inf [=] [inf]
_s>_ 1 _[r][s]_ _s>_




[inf]

_s>_ 1 _n_ [inf] _≥_ 1



_Ds_ ( _n_ )



_n≥_ 1



= inf
_n_ _n≥_



_s>_ 1



_Ds_ ( _n_ )

= _r_ 1 _._
_n_



This proves the order-one limit. 

For a fixed _s >_ 1, subadditivity gives _Ds_ ( _n_ ) = _nrs_ + _o_ ( _n_ ); by itself it does not upgrade that remainder to _O_ (1)
at the true rate. The block rate _r_ ¯ _s_ is a certified upper bound. At order one, projectivity and the summable
mixing envelope give more.


**Proposition** **D.4** **(bounded** **order-one** **divergence).** For every _n ≥_ 2,


0 _≤_ _D_ 1( _n_ ) _−_ _D_ 1( _n −_ 1) _≤_ min _{_ log 3 _, ϵn−_ 1 _}._ (F.entropyincrement)


Consequently _D_ 1( _n_ ) increases to a finite limit _D_ 1 _[∞]_ [,] [and]



min _{_ log 3 _, C_ 6 _j_ _[−]_ [2314] _[/]_ [25] _} < ∞,_



sup
_n≥_ 0



_D_ 1( _n_ ) = _D_ 1 _[∞]_



1 _[∞]_ _[≤]_ [2] 3 [log 2 +]



_j≥_ 1



0 _≤_ _D_ 1 _[∞]_ _[−]_ _[D]_ [1][(] _[n]_ [)] _[ ≤]_ 
_j≥n_



min _{_ log 3 _, ϵj}_ ( _n ≥_ 1) _,_



(F.entropybound)



_r_ 1 = 0 _,_ lim [= 0] _[.]_

_s↓_ 1 _[r][s]_



_Proof._ Fix _n ≥_ 2 and put _g_ = _fn−_ 1 _◦_ _πn,n−_ 1. By the projectivity following (T.law), _g_ is the average of _fn_ on

each three-point fiber. Nonnegativity gives _fn_ = 0 on a zero- _g_ fiber, and 0 _≤_ _fn/g_ _≤_ 3 on every other fiber.


For 0 _≤_ _u ≤_ 3, define _ϕ_ ( _u_ ) = _u_ log _u_ _−_ _u_ +1, with 0 log 0 = 0. Convexity and its minimum at one give _ϕ_ ( _u_ ) _≥_ 0.
If _u ≤_ 1, then _u_ log _u ≤_ 0, so _ϕ_ ( _u_ ) _≤_ 1 _−_ _u_ . If 1 _≤_ _u ≤_ 3, its chord from one to three gives


_ϕ_ ( _u_ ) _≤_ [3 log 3] _[ −]_ [2] ( _u −_ 1) _≤_ _u −_ 1 _._

2


Here log 3 = (log2 3) log 2 _<_ (8 _/_ 5)(7 _/_ 10) = 28 _/_ 25 _<_ 4 _/_ 3, using the elementary logarithmic inequalities already
established in the construction. Thus 0 _≤_ _ϕ_ ( _u_ ) _≤|u −_ 1 _|_ on the whole interval.


91


On each nonzero fiber, the sum of _fn −_ _g_ is zero and log _g_ is constant. These facts cancel the linear and log _g_
terms in the entropy difference, giving


_D_ 1( _n_ ) _−_ _D_ 1( _n −_ 1) = _⟨gϕ_ ( _fn/g_ ) _⟩n_ _≤⟨|fn −_ _g|⟩n_ _≤_ _ϵn−_ 1 _._


The integrand is defined as zero on zero- _g_ fibers. Its nonnegativity proves the lower bound; the last inequality is
precisely the unhalved bound (T.mix). The same fiber cancellation also writes the increment as _⟨fn_ log( _fn/g_ ) _⟩n_ .
Since _fn/g_ _≤_ 3 wherever _fn_ _>_ 0 and _⟨fn⟩n_ = 1, this is at most log 3, proving (F.entropyincrement).


At level zero _f_ 0 = 1, while the even and odd geometric letters give _f_ 1(0) = 0 _, f_ 1(1) = 1 _, f_ 1(2) = 2.
Hence _D_ 1(0) = 0 and _D_ 1(1) = (2 _/_ 3) log 2. Summing (F.entropyincrement) and using (M.envelope) proves
boundedness, since 2314 _/_ 25 _>_ 1. Summing from _n_ + 1 onward gives the stated tail. Boundedness gives _r_ 1 = 0,
and (F.divergencerate) gives the right-hand limit in the order _s_ . 

For scale, the following values are certified to round to four decimal places; the complete record covers every
0 _≤_ _n ≤_ 16.


_n_ 1 2 4 8 12 16


_D_ 1( _n_ ) 0.4621 0.6304 0.8240 1.0087 1.1008 1.1544
_D_ 1( _n_ ) _/n_ 0.4621 0.3152 0.2060 0.1261 0.0917 0.0721


These are finite-level values, not an estimate of _D_ 1 _[∞]_ [.] [The] [comparison] _[r]_ [¯] 3 _/_ 2 [= (][log] _[ b]_ [12][)] _[/]_ [6] _[ ≈]_ [0] _[.]_ [1247] [is] [a] [certified]

block-rate upper bound from (F.blockrate), not an identified value of _r_ 3 _/_ 2. The proof identifies _r_ 1 = 0.


The computation uses positive upper arrays as in Section 9, rather than treating their rounded entries as the
exact law. For an upper density _h ≥_ _fn_, put _η_ = _⟨h⟩n −_ 1, _B_ = max _h_, and _T_ = _⟨h_ log _h⟩n_ . For 0 _< η_ _<_ 1,


_T_ _−_ _η_ (log _B_ + 1) _≤_ _D_ 1( _n_ ) _≤_ _T_ _−_ _η_ log _η._ (F.entropyrounding)


Indeed, with _d_ = _h −_ _fn_ _≥_ 0, the identity _h_ log _h −_ _fn_ log _fn_ = _d_ log _h_ + _fn_ log( _h/fn_ ) and log(1 + _x_ ) _≤_ _x_
bound this difference above by _d_ (log _B_ + 1) and below by _d_ log _d_ . Zero entries are interpreted by continuity.
Averaging and convexity of _d_ log _d_ prove the two bounds; at _η_ = 0, _h_ = _fn_ . Rational logarithm enclosures and
this correction give intervals of width less than 1 _._ 3 _×_ 10 _[−]_ [7] for the displayed entropies. The archive contains
the rational interval endpoints determining the displayed rounding.


The tail estimate concerns convergence as the level _n_ increases. It gives no quantitative rate as _s_ _↓_ 1, no
conclusion _rs_ = 0 at a fixed _s >_ 1, and no polynomial moment bound at orders 3 _/_ 2 or 2. Nor does it improve
the optimized density constant without a further quantitative capacity comparison. For the fan, whose mean
is _µ_ = 8 _/_ 9, divergence is computed from _Hm/µ_ . The capacity branches retain their residual-mass powers and
capacity coefficient.


**Appendix** **E.** **Primitive** **decay** **from** **the** **original** **pair** **process**


We prove an explicit primitive Fourier-decay estimate for the reference law. The argument uses the pairing

and separated-triangle method of Tao [1, Section 7] and its quantitative development in [3]. Working directly
with the original pair process gives an exact binomial first-passage law. Its exponential moment yields a linear
vertical window and the degree-four recurrence used to specify the coefficient.


**E.1.** **Primitive** **Fourier** **decay** **and** **its** **coefficient**


Let independent positive integers _Ki_ satisfy Pr( _Ki_ = _a_ ) = 2 _[−][a]_, and put



_Xn_ =



_n_



_i_ =1



3 _[i][−]_ [1] 2 _[−]_ [(] _[K]_ [1][+] _[···]_ [+] _[K][i]_ [)] (mod 3 _[n]_ ) _,_ _Fn_ ( _ξ_ ) = E _e_ [2] _[πiξX][n][/]_ [3] _[n]_ _._ (E.law)



This is (T.law), with the unnormalized positive Fourier convention of Section 6. All inverse powers of two are
taken in the indicated residue ring.


For a positive integer _B_, define


_ϵ_ = 2 _[−]_ [78] _,_ _d_ = _ϵ_ [2] _/_ 2 _,_ _η_ = _d/_ (32 _B_ ) _,_ _δ_ = (16 _·_ 10 _[B]_ ) _[−]_ [1] _,_


_K_ = 16( _B_ + 1) _/ϵ_ [2] _,_ _R_ = 4( _K_ + 16( _B_ + 1)) + 1 _,_ _A_ = 64 _/δ,_ _H_ = 2 [17] _A_ [2] _/δ._


92


The symbols _K, R, A, H_ in this appendix are local parameters; in particular _K_ is not a valuation letter _Ki_ .
They are positive integers. Set


_u_ ( _p_ ) = _H_ ( _p_ + 1) [4] _,_ _v_ 0 = _K,_ _vi_ +1 = _vi_ + _u_ ( _vi_ ) + _K_ + 2 (0 _≤_ _i < R_ ) _,_


_P_ = _vR_ + _K_ + 2 _,_ _Z_ = 128 _A_ ( _P_ + 1) [2] _/δ,_



�64 _B/d,_ 20( _P_ + 1) _,_ (2560( _B_ + 1)) [2] _,_ _Z_ [2] _/η,_ 4096�� _,_ _CB_ [loc] [= (3] _[M]_ [)] _[B][.]_ (E.recipe)



_M_ =



�max



This is a finite integer recipe fixed before the level and frequency.


**Theorem** **E.1** **(local** **primitive** **decay).** For every positive integer _B_, every _n ≥_ 1, and every _ξ_ with 3 ∤ _ξ_,


_|Fn_ ( _ξ_ ) _| ≤_ _CB_ [loc] _[n][−][B][.]_ (E.primitive)


For real requested order _b >_ 0, the integer order _B_ = _⌈b⌉_ supplies the same assertion with _n_ _[−][b]_ . We prove the
theorem below.


**E.2.** **Pairing** **and** **the** **discounted** **process**


Fix _n, ξ_ as in the theorem and let _N_ = _⌊n/_ 2 _⌋_ . The case _n_ = 1 follows from _|Fn|_ _≤_ 1; assume _n_ _≥_ 2. Put
_Bj_ = _K_ 2 _j−_ 1 + _K_ 2 _j_ and _Sj_ = _B_ 1 + _· · ·_ + _Bj_, with _S_ 0 = 0. Then


Pr( _Bj_ = _b_ ) = ( _b −_ 1)2 _[−][b]_ ( _b ≥_ 2) _._


Conditional on a pair sum _b_, its first letter is uniform on 1 _, . . ., b −_ 1. The contribution of that pair, after _j_
preceding pairs and total valuation _l_, is


3 [2] _[j]_ 2 _[−][l]_ [�] 2 _[−][a]_ + 3 2 _[−][b]_ [�] _._


The conditional character is a unit-modulus factor times ( _b −_ 1) _[−]_ [1][ �] _[b]_ _a_ _[−]_ =1 [1] _[e]_ [3] _[n]_ [(] _[ξ]_ [3][2] _[j]_ [2] _[−]_ [(] _[l]_ [+] _[a]_ [)][).] [Its] [modulus] [is] [at]

most one. When _b_ = 3, that modulus is cos( _πθ_ ( _j, l_ )), where



_θ_ ( _j, l_ ) = bal




- _ξ_ 32 _j_ 2 _−_ ( _l_ +2)

3 _[n]_




_∈_ ( _−_ 1 _/_ 2 _,_ 1 _/_ 2] (0 _≤_ _j_ _< N,_ _l ∈_ Z) _._ (E.phase)



Here bal selects the balanced representative modulo one. Call a point black if _|θ| ≤_ _ϵ_, and white otherwise.
Since 1 _−_ cos( _πt_ ) _≥_ 2 _t_ [2] for _|t| ≤_ 1 _/_ 2, the pair factor at a white state is at most 1 _−_ 2 _ϵ_ [2] when the next pair
sum is three.


Given the pair sums, different first-letter choices are independent, and the state of each pair depends only on
earlier pair sums. Multiplying these conditional bounds and bounding a possible last odd letter by one gives


_|Fn_ ( _ξ_ ) _| ≤_ _U_ (0 _,_ 0) _,_


where _U_ ( _j, l_ ) is the expectation, from that state, of the product up to column _N_ of


(1 _−_ 2 _ϵ_ [2] ) **[1]** _[W]_ [ (] _[j]_ [+] _[t,l]_ [+] _[S][t]_ [)] **[1]** _[{][Bt]_ [+1=3] _[}]_ _._ (E.kill)


Set _U_ = 1 at and beyond _N_ ; in particular 0 _≤_ _U_ _≤_ 1. At a white state the one-step kernel has total mass
1 _−_ [1] 4 [(2] _[ϵ]_ [2][) = 1] _[ −]_ _[d]_ [.] [For] [products] [of] [the] [discount] [factors] [we] [use] [(1] _[ −]_ [2] _[ϵ]_ [2][)] _[k]_ _[≤]_ _[e][−]_ [2] _[ϵ]_ [2] _[k]_ [.]


**E.3.** **Black** **triangles** **and** **separation**


**Lemma** **E.2** **(geometry).** The black lattice points are partitioned into triangles


∆= _{_ ( _j, l_ ) : _j_ _≥_ _j_ 0 _,_ _l ≤_ _l_ 0 _,_ ( _j −_ _j_ 0) log 9 + ( _l_ 0 _−_ _l_ ) log 2 _≤_ _t},_ (E.triangle)


with integer corners ( _j_ 0 _, l_ 0), _j_ 0 _≥_ 0, and _t ≥_ 0. Every triangle lies in _j_ _≤_ _N_ _−_ 16. Every lattice point in the
state space 0 _≤_ _j_ _< N_, outside a triangle but within distance sixteen of it, is white. Here distance is Euclidean
distance to the triangle’s lattice points. Distinct triangles have disjoint lattice points.


_Proof._ The exact phase relations are


_θ_ ( _j_ + 1 _, l_ ) = 9 _θ_ ( _j, l_ ) (mod 1) _,_ _θ_ ( _j, l −_ 1) = 2 _θ_ ( _j, l_ ) (mod 1) _._ (E.phase-steps)


93


Call a point weakly black if its phase has modulus at most 1 _/_ 100. Three elementary implications will be used.
A weakly black point with a black east or south neighbor is black, since multiplication by nine or two does
not wrap at that size. If east and south neighbors are weakly black, the identity _θ_ = _θ_ east _−_ 4 _θ_ south (mod 1)
first bounds the parent by 5 _/_ 100; its doubled phase then equals the south phase as a real number and bounds
it by 1 _/_ 200. If west and south neighbors are weakly black, the west relation first bounds the parent by 9 _/_ 100;
doubling again bounds it by 1 _/_ 200.


Starting from a black point ( _j, l_ ), move up along its black run to the last black point ( _j, l_ 0), then left along
the black row to its first black point ( _j_ 0 _, l_ 0), possibly at _j_ 0 = 0. The upward run is finite: otherwise its
nonzero phase would halve indefinitely, contradicting its minimum modulus 3 _[−]_ [(] _[n][−]_ [2] _[j]_ [)] . Write _|θ_ ( _j_ 0 _, l_ 0) _|_ = _ϵe_ _[−][t]_ .
Multiplication along the known black row and column does not wrap, so the starting point belongs to
(E.triangle). The same multiplication formula makes every lattice point in that triangle black.


For the collar put _r_ = 16. All amplifications below are at most 18 _[r]_ [+1], and 100 _·_ 18 [17] _<_ 2 [78] . Thus they carry a
phase of modulus at most _ϵ_ to one of modulus less than 1 _/_ 100. For a point southeast of the corner and within
distance _r_, its excess logarithmic weight over the triangle is at most _r_ (log 9 + log 2). Outside the triangle its
phase is therefore strictly between _ϵ_ and 1 _/_ 100, with no wraparound; it is white.


For a northeast point ( _j_ _[′]_ _, l_ _[′]_ ) with _l_ 0 _<_ _l_ _[′]_ _≤_ _l_ 0 + _r_, suppose it were black. Multiply down to height _l_ 0 + 1.
Propagate weak blackness left to column _j_ using east and south neighbors if _j_ _[′]_ _≥_ _j_, or right using west and
south neighbors if _j_ _[′]_ _< j_ . The necessary lower row inside the triangle is black. Beyond its last top-row column
it is still weakly black: at most sixteen additional east steps give modulus at most _ϵ_ 9 [16] _<_ 2 _[−]_ [27] _<_ 1 _/_ 100. The
resulting weakly black point ( _j, l_ 0 + 1), with black south neighbor, is black, contradicting the choice of _l_ 0.

For a point west of the corner, _j_ 0 _−_ _r_ _≤_ _j_ _[′]_ _<_ _j_ 0, suppose it were black. Amplify east to column _j_ 0 _−_ 1. If
_l_ _[′]_ _≥_ _l_ 0, amplify down to _l_ 0; if _l_ _[′]_ _< l_ 0, propagate weak blackness upward using east and south neighbors. The
east column is weakly black throughout the required range because ( _l_ 0 _−_ _l_ _[′]_ ) log 2 _≤_ _t_ + _r_ log 2. The point
( _j_ 0 _−_ 1 _, l_ 0) is weakly black and has a black east neighbor, so is black, contradicting the choice of _j_ 0. There is

no west case when _j_ 0 = 0. These cases prove the collar.


Each lattice triangle is connected to its corner by north and west unit steps. Two intersecting lattice triangles
must have the same lattice set: a path from an intersection to a point in their difference would cross the
white collar. They then have the same extreme corner and, by its phase, the same _t_ . This gives the asserted
partition. Finally the corner phase is at least 3 _[−]_ [(] _[n][−]_ [2] _[j]_ [0][)], whence


_j_ 0 + _t/_ log 9 _≤_ _n/_ 2 + log _ϵ/_ log 9 _._


Since 9 [17] _<_ 2 [78], this places the whole triangle before _j_ = _N_ _−_ 16. 

**E.4.** **First** **passage** **and** **white** **exits**


For integer _s ≥_ 0, let _Js_ = min _{j_ _≥_ 1 : _Sj_ _> s}_ and _Hs_ = _SJs −_ _s_ . Realize each geometric letter as the waiting
time for one success of fair coin tosses. If _Ts_ counts the successes in the first _s_ tosses, then


_Ts_ _∼_ Bin( _s,_ 1 _/_ 2) _,_ _Js_ = _⌊Ts/_ 2 _⌋_ + 1 _._ (E.passage)


Conditional on _Ts_, the overshoot waits for two more successes when _Ts_ is even and one when it is odd. Future
tosses are independent. Consequently, for integers _j, h ≥_ 1, with out-of-range binomial coefficients zero,




- _s_ ��

_._ (E.joint)

2 _j −_ 1



Pr( _Js_ = _j, Hs_ = _h_ ) = 2 _[−][s][−][h]_



�� _s_ 
( _h −_ 1) +

2 _j −_ 2



In particular

_Js_ _≤_ _s/_ 2 + 1 _,_ E _Hs_ _≤_ 4 _,_ Pr( _Hs_ _> h_ ) _≤_ ( _h_ + 1)2 _[−][h]_ _._ (E.overshoot)


For _s ≥_ 1 _, a >_ 0, the variance _s/_ 4 of _Ts_ gives



Pr( _|Js −_ _s/_ 4 _| > a_ _[√]_ _s_ + 1) _≤_ (16 _a_ [2] ) _[−]_ [1] _,_ sup

_j_



Pr( _Js_ = _j_ ) _≤_ 4 _/_ _[√]_ _s._ (E.passage-bounds)




- _/_ 4 _[k]_ _≤_ 1 _/_



_√_



For the atom bound, each atom is the sum of two binomial atoms. The central estimate _k_ _/_ 4 _≤_ 1 _/_ _k_ + 1

follows by induction: its squared step is (2 _k_ + 1) [2] ( _k_ + 2) _≤_ 4( _k_ + 1) [3], with diference 3 _k_ + 2. The odd case
follows from the neighboring even case, so one binomial atom is at most ~~�~~ 2 _/_ ( _s_ + 1), proving the displayed



For the atom bound, each atom is the sum of two binomial atoms. The central estimate



�2 _k_
_k_



follows from the neighboring even case, so one binomial atom is at most ~~�~~ 2 _/_ ( _s_ + 1), proving the displayed

bound.



94


For _s ≥_ 1 and _t ≥_ 0, we also use

Pr( _Ts −_ _s/_ 2 _≥_ _t_ ) _≤_ _e_ _[−]_ [2] _[t]_ [2] _[/s]_ _._ (E.binomial-tail)

Indeed its centered exponential moment is cosh( _a/_ 2) _[s]_ _≤_ _e_ _[sa]_ [2] _[/]_ [8], by integrating tanh _x ≤_ _x_ ; exponential Markov
with _a_ = 4 _t/s_ gives the claim.

Start at ( _j, l_ ) in a triangle with top _l_ 0, and set _s_ = _l_ 0 _−_ _l_ . Except with probability _e_ _[−]_ [8], _Js_ _≤_ _s/_ 4 + _[√]_ _s_ + 1;
for _s_ = 0 this holds deterministically. The top right corner is at least _s_ log 2 _/_ log 9 columns to the right of _j_ .
Since log 2 _/_ log 9 _>_ 5 _/_ 16 and _[√]_ _s ≤_ _s/_ 16 + 4, the exit’s horizontal overshoot past the last top-row lattice point
is less than six. Also _Hs_ _≤_ 8 except with probability 9 _/_ 256. On their intersection the exit lies outside the
triangle within distance ten, and is before _N_ . Its collar makes it white. Thus



�( _j_ + _Js, l_ 0 + _Hs_ ) is white



Pr




- _≥_ 1 _−_ _e_ _[−]_ [8] _−_ 9 _/_ 256 _>_ 15 _/_ 16 _._ (E.white-exit)



**E.5.** **Long** **crossings** **and** **the** **degree-four** **threshold**


Observe the process _p ≥_ 0 steps after that exit. Its position is ( _j_ + _Js_ + _p, l_ 0 + _Vp_ ), where _Vp_ = _Hs_ + _BJs_ +1 +

_· · ·_ + _BJs_ + _p_ . For 1 _< z_ _<_ 2, a geometric letter has moment _z/_ (2 _−_ _z_ ). Conditional on the parity at time _s_, _Vp_
is the sum of either 2 _p_ + 1 or 2 _p_ + 2 fresh geometric letters. Hence E(4 _/_ 3) _[V][p]_ _≤_ 4 _[p]_ [+1] . With _Y_ = _A_ ( _p_ + 1),
using log(4 _/_ 3) _≥_ 1 _/_ 4, log 4 _<_ 2, _A ≥_ 32 and _e_ _[x]_ _≥_ _x_ [2] _/_ 2, we obtain


128 4
Pr( _Vp_ _> Y_ ) _≤_ _e_ _[−]_ [(] _[A/]_ [4] _[−]_ [2)(] _[p]_ [+1)] _≤_ _e_ _[−][A]_ [(] _[p]_ [+1)] _[/]_ [8] _≤_ (E.vertical-tail)
_A_ [2] ( _p_ + 1) [2] _[≤]_ _A_ ( _p_ + 1) [2] _[.]_


Together with (E.passage-bounds), this puts the point in the rectangle

_|x −_ ( _j_ + _s/_ 4 + _p_ ) _| ≤_ _W_ := _A_ ( _p_ + 1) _[√]_ _s_ + 1 _,_ _l_ 0 _< y_ _≤_ _l_ 0 + _Y,_


except with probability 1 _/_ (16 _A_ [2] ( _p_ + 1) [2] ) + 4 _/_ ( _A_ ( _p_ + 1) [2] ). No conditioning on the realized vertical coordinate
is used.

Assume _[√]_ _s ≥_ _Z_ and _p < P_ . The recipe implies _W, Y, p ≤_ _s/_ 64, _Y_ _≤_ _W_ and _W_ _≤_ 2 _A_ ( _p_ +1) _[√]_ _s_ . The horizontal
range of the rectangle, even with _Y_ subtracted at its left end, lies in the old triangle’s top segment: use
log 2 _/_ log 9 _−_ 1 _/_ 4 _>_ 1 _/_ 16 for its right end.


Consider a different triangle of size _t_ _[′]_ _≥_ _u_ = _u_ ( _p_ ) meeting the rectangle at a lattice point ( _x, y_ ), with left
column _a_ . Then _x −_ _Y_ _<_ _a_ _≤_ _x_ . Otherwise ( _x −_ _Y, l_ 0) would lie in both triangles: moving left by _Y_ saves
_Y_ log 9 of weight and moving down costs at most _Y_ log 2. Also _a_ is in the old top segment. Let _b_ _[′]_ be the lower
endpoint of the new triangle’s real vertical section at column _a_ . Disjointness at the lattice point ( _a, l_ 0) gives
_b_ _[′]_ _> l_ 0. Moving from ( _x, y_ ) to ( _a, y_ ) decreases the triangle weight, so _b_ _[′]_ _≤_ _y_ _≤_ _l_ 0 + _Y_ .


At the common integer height _l∗_ = _l_ 0 + _⌈u/_ (2 log 2) _⌉_, each such triangle has a horizontal lattice interval
starting at _a_, of length at least _u/_ 12. Its top, at _b_ _[′]_ + _t_ _[′]_ _/_ log 2, is above _l∗_ . Since _u ≥_ 4 _Y_ log 2 and _u ≥_ 64, the
real section length is



( _l∗_ _−_ _b_ _[′]_ ) log 2




_[Y]_ [log 2] _u_

_≥_ _[u]_
log 9 4 log 9 _[>]_ 10 _[.]_



_b_ ) log 2 [log 2]

_≥_ _[u/]_ [2] _[ −]_ _[Y]_
log 9 log 9



Taking an integer part loses less than one, while _u/_ 10 _−_ 1 _≥_ _u/_ 12. These lattice intervals are disjoint, so their
left columns are separated by at least _u/_ 32.


All such left columns lie in an interval of length at most 2 _W_ + _Y_ + 2. Each makes at most _Y_ + 1 columns of
the rectangle bad, because _x −_ _Y_ _< a ≤_ _x_ . Thus the total number of bad columns is at most


( _Y_ + 1)�1 + 32(2 _W_ + _Y_ + 2) _/u_                 - _≤_ 2 _Y_ + 320 _Y W/u._


This is a deterministic set of columns covering the whole rectangle. Apply the unconditional atom bound in
(E.passage-bounds), then add the rectangle error. Since _u_ ( _p_ ) = _H_ ( _p_ + 1) [4],


Pr(triangle size at _Js_ + _p ≥_ _u_ ( _p_ )) _≤_ [4] _[/A]_ [ + 1] _[/]_ [(16] _[A]_ [2][) + 2560] _[A]_ [2] _[/H]_ + [8] _[A]_ [(] ~~_√_~~ _[p]_ [ + 1)] _._ (E.large-triangle)

( _p_ + 1) [2] _s_



_r≥_ 1 _[r][−]_ [2] _[≤]_ [2,] [�] _r_ _[P]_



Use [�]




_[P]_ _r_ =1 _[r]_ _[≤]_ [(] _[P]_ [+ 1)][2] _[/]_ [2] [and] _[√][s][ ≥]_ _[Z]_ [to] [get]



Pr( _∃p < P_ : triangle size at _Js_ + _p ≥_ _u_ ( _p_ )) _≤_ 2(4 _/A_ + 1 _/_ (16 _A_ [2] ) + 2560 _A_ [2] _/H_ ) + _δ/_ 32 _< δ._ (E.large-union)


95


**E.6.** **White** **visits** **and** **predictable** **cancellation**


For this subsection extend all columns _j_ _≥_ _N_ as white. Write the walk as _zt_ = ( _j_ + _t, l_ + _St_ ). Define its first
entry by _σ_ 1 = inf _{t ≥_ 0 : _zt_ is black _}_ . At an entry _σi_ _< ∞_, let _li_ be the top of its triangle and put


_τi_ = inf _{t > σi_ : _l_ + _St_ _> li},_ _σi_ +1 = inf _{t ≥_ _τi_ : _zt_ is black _},_


with inf ∅ = _∞_ . In particular, a black exit is the next entry at that same time. The top _li_ stays fixed during
its crossing. The gaps before the first entry and between each exit and the next entry are white, and the exit
times are strictly increasing.


By (E.white-exit) and the strong Markov property, the conditional expectation of _e_ _[−]_ **[1]** _[{]_ [white] [exit] _[}]_ at each entry
is at most 1 _−_ (15 _/_ 16)(1 _−_ _e_ _[−]_ [1] ) _≤_ 3 _/_ 4. Iterating with the indicator that the next entry exists gives


Pr( _R_ entries before _P,_ #white states before _P_ _< K_ ) _≤_ _e_ _[K]_ (3 _/_ 4) _[R][−]_ [1] _≤_ _δ._ (E.entries)


The iteration is valid even if entries cease: that path contributes zero to the event of _R_ entries. On the
counted event, the first _R −_ 1 exit factors concern times before _P_, and their white exits are a subset of all
white states. The final bound follows from log(4 _/_ 3) _≥_ 1 _/_ 4, so its logarithm is at most _−_ 16( _B_ + 1), whereas
log(1 _/δ_ ) _<_ 4 + 3 _B_ .


Now start immediately after the long crossing in E.5. Outside the event (E.large-union), every triangle entered
at time _p < P_ has size less than _u_ ( _p_ ). Its top is at distance less than _u_ ( _p_ ) _/_ log 2 _<_ 2 _u_ ( _p_ ), so is passed within
_u_ ( _p_ ) + 1 pair steps. If fewer than _K_ white states occur, the initial gap and each later gap have length at most
_K_ . The recurrence defining _vi_ bounds successive entry and exit times. Fewer than _R_ entries with fewer than
_K_ whites cannot fill _P_ = _vR_ + _K_ + 2 steps. The simultaneous quantifier over all _p_ _<_ _P_ in (E.large-union)
includes the random entry times without another union bound. Consequently


Pr(#white states in these _P_ steps _< K_ ) _≤_ 2 _δ._


At each white state, the next pair sum is sampled freshly and equals three with probability 1 _/_ 4. The state is
known before that sample. The marks at the first _K_ white states are therefore independent Bernoulli (1 _/_ 4)
variables; the white extension makes these sampling times finite. Their lower-tail bound is


Pr(fewer than _K/_ 8 marks among the first _K_ whites) _≤_ _e_ _[−][K/]_ [32] _≤_ _δ._


For completeness, the centered log moment of a Bernoulli variable has second derivative at most 1 _/_ 4; integrating
twice gives an upper bound _a_ [2] _/_ 8. Exponential Markov at deviation _K/_ 8 gives the stated exponent. On _K/_ 8
marked whites, the product in (E.kill) is at most _e_ _[−][ϵ]_ [2] _[K/]_ [4] = _e_ _[−]_ [4(] _[B]_ [+1)] _≤_ _δ_ . We conclude that the auxiliary
product over the _P_ post-exit steps obeys



E



_P −_ 1



_p_ =0



1
(1 _−_ 2 _ϵ_ [2] ) **[1]** _[W]_ [ (] _[z][Js]_ [+] _[p]_ [)] **[1]** _[{][BJs]_ [+] _[p]_ [+1=3] _[}]_ _≤_ 4 _δ_ = 4 _·_ 10 _[B]_ _[.]_ (E.postexit)



**E.7.** **Weighted** **induction** **and** **the** **terminal** **event**


The function _U_ ( _j, l_ ) is periodic in _l_, with period dividing 2 _·_ 3 _[n][−]_ [1] . For 0 _≤_ _m ≤_ _N_, set


_Dm_ = max _[−]_ _[j,]_ [ 1)] _[B][U]_ [(] _[j, l]_ [)] _[.]_
_N_ _−m≤j≤N,_ _l_ mod 2 _·_ 3 _[n][−]_ [1][ max(] _[N]_


Then _D_ 0 = 1, and _Dm_ _≥_ _Dm−_ 1. We prove the reverse inequality when _M_ _≤_ _m_ _≤_ _N_ . Only the new layer
_j_ = _N −_ _m_ needs checking. Put _D_ = _Dm−_ 1 _≥_ 1; it bounds all strictly later states with their displayed weights.


At a white state with remaining distance _r_ _≥_ 8 _B/d_ whose later states are controlled by _D_, the kernel mass
1 _−_ _d_ gives
_U_ ( _j_ _[′]_ _, l_ _[′]_ ) _≤_ (1 _−_ _d_ ) _D_ ( _r −_ 1) _[−][B]_ _≤_ (1 _−_ _d/_ 2) _Dr_ _[−][B]_ _._ (E.white-bound)


Indeed log( _r/_ ( _r −_ 1)) _≤_ 2 _/r_ and _e_ _[d/]_ [4] _≤_ 1 + _d/_ 2. This handles a white state on the new layer.


For a black state let _s_ be its vertical distance to the triangle’s top. If _s ≤_ _ηm_, stop at _Js_ . Deterministically,


_Js/m ≤_ _d/_ (32 _B_ ) _,_ _m −_ _Js_ _≥_ _m/_ 2 _≥_ 8 _B/d,_ (1 _−_ _Js/m_ ) _[−][B]_ _≤_ 1 + _d/_ 8 _._


96


Here _Js_ _≤_ _ηm/_ 2 + 1 and _m ≥_ 64 _B/d_ . This includes _s_ = 0, where _J_ 0 = 1. Discard all factors before the stop.
At white exits use (E.white-bound), and elsewhere use the ordinary later-layer bound. By (E.white-exit),


_U_ ( _j, l_ ) _≤_ _Dm_ _[−][B]_ (1 + _d/_ 8)(1 _−_ 15 _d/_ 32) _< Dm_ _[−][B]_ _._ (E.short)


If _s_ _>_ _ηm_, the recipe gives _[√]_ _s_ _≥_ _Z_ . The triangle fits before _N_, so _s_ log 2 _≤_ _m_ log 9 and _s_ _<_ 16 _m/_ 5. Also
_P_ _≤_ _m/_ 20. Thus _Js_ + _P_ _>_ 9 _m/_ 10 implies _Js_ _>_ 17 _m/_ 20, and (E.passage) gives _Ts −_ _s/_ 2 _> m/_ 10 _−_ 2 _≥_ _m/_ 20.
The binomial tail implies

Pr( _Js_ + _P_ _>_ 9 _m/_ 10) _≤_ _e_ _[−][m/]_ [640] _._ (E.terminal-tail)


On the complementary event all sampled states are before _N_, and the remaining distance is at least _m/_ 10.
Discard factors before _Js_, use (E.postexit), and then the later-layer bound. On the exceptional event use one.
Since _D_ _≥_ 1,



_U_ ( _j, l_ )

[auxiliary] [product] +] _[ m][B][e][−][m/]_ [640] _[≤]_ [1]
_Dm_ _[−][B]_ _[≤]_ [10] _[B]_ [E][[post-exit] 4




[1] [1] (E.long)

4 [+] 4 _[<]_ [ 1] _[.]_



For the second term, log _m ≤_ _[√]_ _m_ and _m ≥_ (2560( _B_ + 1)) [2] give _m_ _[B]_ _e_ _[−][m/]_ [640] _≤_ _e_ _[−][m/]_ [1280] _≤_ 1 _/_ 4. On the good
event, every factor of the auxiliary product is before column _N_ and agrees with the original product. On the
exceptional event, the bound uses _U_ _≤_ 1 and its probability in (E.terminal-tail).


This proves _Dm_ = _Dm−_ 1 for _m ≥_ _M_ . For _m < M_, _U_ _≤_ 1 gives _Dm_ _≤_ _M_ _[B]_ . Hence _U_ (0 _,_ 0) _≤_ _M_ _[B]_ max( _N,_ 1) _[−][B]_ .
Since _⌊n/_ 2 _⌋≥_ _n/_ 3 for _n ≥_ 2, (E.primitive) follows with _CB_ [loc] [= (3] _[M]_ [)] _[B]_ [.] [This] [also] [completes] [the] [odd-length]

case. 


This proves _Dm_ = _Dm−_ 1 for _m ≥_ _M_ . For _m < M_, _U_ _≤_ 1 gives _Dm_ _≤_ _M_ _[B]_ . Hence _U_ (0 _,_ 0) _≤_ _M_ _[B]_ max( _N,_ 1) _[−][B]_ .
Since _⌊n/_ 2 _⌋≥_ _n/_ 3 for _n ≥_ 2, (E.primitive) follows with _C_ [loc] [= (3] _[M]_ [)] _[B]_ [.] [This] [also] [completes] [the] [odd-length]



**E.8.** **Size** **of** **the** **coefficient**


For _B_ = 6409, the scalar definitions give


_K_ _<_ 2 [173] _,_ _R <_ 2 [175] _,_ _A <_ 2 [25646] _,_ _δ_ _[−]_ [1] _<_ 2 [25640] _,_ _H_ + 3 _<_ 2 [77000] _._


Writing _wi_ = _vi_ + 1, we have _wi_ +1 _≤_ ( _H_ + 3) _wi_ [4] [and] _[w]_ [0] _[<]_ [ 2][174][.] [Therefore]


log2 _wR_ _<_ (174 + 77000 _/_ 3)4 _[R]_ _<_ 2 [15] 4 _[R]_ _,_ log2( _P_ + 1) _<_ 2 [16] 4 _[R]_ _._


Also _Z_ _<_ 2 [51293] ( _P_ + 1) [2], _η_ _[−]_ [1] _<_ 2 [175], and _M_ _<_ 2 [102862] ( _P_ + 1) [4] . The deliberately loose last prefactor bounds
every entry in (E.recipe). It follows that



6409 [loc] _[<]_ [ 2][33][4] _[R][,]_ log2 log2 _C_ [loc]



log2 _M_ _<_ 2 [19] 4 _[R]_ _,_ log2 _C_ [loc]



6409 [loc] _[<]_ [ 33 + 2] _[R <]_ [ 2][176] _[.]_ (E.local-size)



For comparison, write the coefficient in [3] as _C_ primitive [Maz] [.] [Its] [finite] [recipe] [is]


_B_ 0 = 6409 _,_ _E_ 0 = 2 [170] _,_ _L_ 0 = 2 [80] _,_ _T_ 0 = 10 _B_ 0 2 [3] _[E]_ [0] _,_ _R_ 0 = 2 _[E]_ [0] ( _T_ 0 + 3 _·_ 8195 + 1) + 1 _,_



_p_ 0 = _T_ 0 _,_ _pi_ +1 = _pi_ + 10 _·_ 8 [32768] ( _pi_ + 1) [3] + 1 + _T_ 0 _,_ _P_ max = _pR_ 0 _−_ 1 _,_ _P_ _[′]_ = _P_ max + 1 _,_ _S_ 0 = 2 [34] _P_ _[′]_ _._
(M.primitiveiteration)
Set



_T_ 1 = (128 _B_ 0 2 [3] _[E]_ [0] ) [2] + 2 _,_ _T_ 2 = max _{_ 2( _T_ 1 + _L_ [2] 0




[2] 0 [+ 1) + 4] _[,]_ [2][8192] _[B]_ [0][ 2][3] _[E]_ [0] _[,]_ [2] _[}][,]_



_T_ 3 _,s_ = 2 + _P_ _[′]_ + _P_ max [10] [+ (8][32768][(1 +] _[ P]_ [max][)][3][)][3][ + (100] _[S]_ [0][)][2] _[,]_



_T_ 3 _,t_ = (2 [38] _B_ 0) [2] + 2 [38] ( _P_ _[′]_ + 65) _,_ _T∗_ = max _{T_ 1 _, T_ 2 _,_ 1 _, T_ 3 _,s, T_ 3 _,t},_ _C_ primitive [Maz] [= (32] _[B]_ [0] _[T][∗]_ [)] _[B]_ [0] _[.]_



(E.mazur-coefficient)
This is the coefficient recipe in [3], used for the numerical comparison below. Put _r_ = _R_ 0 _−_ 1. Then
_r_ _>_ 2 [4] _[E]_ [0], _p_ 0 _≥_ 2, and _pi_ +1 _≥_ _p_ [3] _i_ [,] [so] _[p][r]_ _[≥]_ [2][3] _[r]_ [.] [The] [coefficient] [is] [at] [least] _[p][r]_ [through] [its] _[P]_ [ 10] max [term.] [With]




[3] _i_ [,] [so] _[p][r]_ _[≥]_ [2][3] _[r]_ [.] [The] [coefficient] [is] [at] [least] _[p][r]_ [through] [its] _[P]_ [ 10]



_r_ _>_ 2 [0], _p_ 0 _≥_ 2, and _pi_ +1 _≥_ _pi_ [,] [so] _[p][r]_ _[≥]_ [2] [.] [The] [coefficient] [is] [at] [least] _[p][r]_ [through] [its] _[P]_ [ 10] max [term.] [With]

_L_ 3( _x_ ) = log2 log2 log2 _x_, we obtain



_L_ 3( _C_ [loc]



6409 [loc] [)] _[ <]_ [ 176] _[,]_ _L_ 3( _C_ [Maz]



primitive [Maz] [)] _[ >]_ [ 2][172] _[,]_ _C_ [loc]



6409 [loc] _[< C]_ primitive [Maz] _[.]_ (E.coefficientcomparison)



The comparison follows from the defining recurrences and their growth bounds, without expansion of the
resulting integers.


97


**E.9.** **Mixing** **exponents** **and** **coefficient** **dependence**


For a primitive input of order _β_, the two leading powers of the fixed-width conversion are


_aβ_ ( _v_ ) = _β −_ 2 _−_ [1] 2 [(log 2)] _[v]_ [2] _[,]_ _q_ ( _v_ ) _−_ 1 = _v_ log 2 _−_ 1 _._ (E.budget)


For _β_ _>_ _A∗_ + 2, both exceed _A∗_ precisely on the intersection of [80 _,_ 679 _/_ 5] with (( _A∗_ + 1) _/_ log 2 _,_
�2( _β −_ 2 _−_ _A∗_ ) _/_ log 2). For _β_ _≤_ _A∗_ + 2, the intersection is empty. At width 80 the smallest integral _β_
making both exceed six is

_β_ _≥_ 2227 _._ (E.floor)


At _β_ = 2227, the smaller power is about 6.929. The order-92 seed estimate and geometric level contraction
use the stronger choice _β_ = 6409: the rational width 6749 _/_ 50 gives both powers strictly above 2314 _/_ 25, as in
(M.exponentguards). Thus the entire Section 6 envelope and order-92 seed estimate use the new coefficient

without a change of exponent.


Lower-bound guards and quantitative sensitivity have different roles. For any valid primitive coefficient _C_ _≥_ 1,
the adapter _C_ 6( _C_ ) = 2 _C_ 20 [6409] + 2 satisfies _C_ 6( _C_ ) _>_ 2 [27700], enough for (B.coefficientscope), _S_ 92 _< C_ 6, and
the small-level mixing bound. It remains strictly increasing in _C_ . In particular


_Fb_ ( _C_ ) = 2 [467] _b_ 16 _[b]_ ( _C_ 6( _C_ ) + 1) _,_ _VC_ ( _n_ ) = 2 _[⌈]_ [log][2] _[ F][b]_ [(] _[C]_ [)] _[⌉]_ _T_ 3( _n, λ_ )


are coefficient-dependent, and the envelope decreases when _C_ decreases. The factor 20 [6409] does not erase a
decrease of _C_ . The coefficient comparison can therefore improve certified formulas; Appendix B traces this
dependence through startup, allocation, and the density formula. The clock threshold remains _c_ 0.


**Formalization** **and** **computational** **data**


**Scope** **of** **the** **Lean** **formalization**


A companion Lean 4 development supplies eighteen selected statements. The main convergence theorem
gives one positive lower natural-density constant for every clock strictly above the threshold; the fixed-target
theorem gives one such constant for each positive target not divisible by three. These are existence statements:
the formal release does not claim the complete optimized density formulas of this paper.


The selected results have the following scope.


Result family Formalized conclusion


Collatz convergence to one Common-clock positive lower density, the rational
clock specialization, and selected depth-eleven
second-moment and fractional bounds.
Fixed-target hitting Positive lower density for every positive target not
divisible by three, the exact target criterion, and
corresponding depth-eleven bounds.
Corollaries A positive individual-root consequence and
vanishing-clock-loss statements for convergence to
one and for each admissible target.
Concentration profiles Exact finite fan allocation and its hinge dual, each
real-moment lower bound, and profile-density bounds
at an existential positive paid level.
Reference entropy Increment bounds, a finite monotone limit with an
explicit tail, and zero normalized growth, including
the positive-index normalized infimum.


The primitive Fourier-decay argument of Appendix E is proved within the formal development, including its
all-order coefficient recipe and the order-6409 specialization used in Section 6. The selected proof dependencies
do not assume Mazur’s numerical primitive-decay theorem. Adapted probability and word constructions retain
their original attribution and license notices. The coefficient-size estimate, its comparison with the historical
coefficient, and the resulting optimized-density comparisons remain paper proofs. The other divergence-rate
results, the Rényi-order right limit, complementary capacity, deeper tables, full optimization, and amplified
root families are outside the selected Lean release.


98


The additional results in Section 12 are also outside that release: the coupled seed schedule, persistent-root
prefix score, radius-four terminal family, conditional depth-sixteen certificates, factored and joint counting
formulas, and fresh-source injection. Their exact finite checks support the written proofs; they do not
constitute Lean or registry verification of the stronger constants.


**Source** **record** **and** **Palomar** **registration**


The companion development defines the ordinary Collatz map, logarithmic hitting sets, and lower natural
density directly. Its theorem map records the correspondence with this paper, and its dependencies are pinned
to specified Lean and Mathlib versions. The eighteen selected statements have passed local compilation and
axiom audits.


The formal artifact and any [Palomar](https://palomar-registry.org/) registry record concern the selected statements and their pinned source
revision. This revised source draft makes no registry-verification claim for the new Section 12 bounds. The
scope table above describes the companion development; the manuscript proofs stand independently of
registration.


**Computational** **data** **and** **reproducibility**


The finite certificates are specified by the recurrences, pseudocode, and integer inequalities in Section 9 and
the appendices. The reference-density tables use exact integer arithmetic, upward rounding, and explicit
positive-tail bounds. The depth-sixteen cyclic calculation covers all 3 [16] = 43 _,_ 046 _,_ 721 residues. Fractionalmoment bounds use integer square roots, and entropy values use rational logarithm enclosures. Section 9
specifies the transfer recurrences and certificate inequalities. The supplementary computations also include
scalar comparisons, root-trajectory certificates, and residue-counting calculations used in the explicit bounds;
these broader paper computations should be distinguished from the selected formal proof package.


Section 12 additionally uses two supplementary exact histogram records: the unconditional depth-sixteen
envelope (SHA-256 `39440f290eba119bfb0549588bf77e598c48257b66460b41cdb7ce210efe939d` ) and the
three conditional histograms (SHA-256 `0622b7e5390741e0c3ec287768d7cc6f947951a0bd9472260012bb01`
`8be5aa4e` ). Counts and scaled sums reconstruct the mean-one laws and their rational moment enclosures.
The native recurrence agrees with the retained full-array hashes at every depth through sixteen. This is a
reproducible finite calculation, not a second independent derivation of that recurrence or a formal proof of the
complete optimization.


**Use** **of** **AI-assisted** **tools**


AI-assisted tools were used in manuscript preparation, Lean proof development, code preparation, and editorial
revision.


**References**


1. Terence Tao, _Almost_ _all_ _orbits_ _of_ _the_ _Collatz_ _map_ _attain_ _almost_ _bounded_ _values_, Forum of Mathematics,
Pi 10 (2022), e12. Corrected [author](https://arxiv.org/abs/1909.03562v7) preprint, v7, 16 July 2026.


2. Terence Tao, _Equidistribution_ _of_ _Syracuse_ _random_ _variables_ _and_ _density_ _of_ _Collatz_ _preimages_, 25 January
2020. Author’s [exposition.](https://terrytao.wordpress.com/2020/01/25/equidistribution-of-syracuse-random-variables-and-density-of-collatz-preimages/)


3. L. Mazur, _Explicit_ _Positive-Density_ _Collatz_ _Convergence_ _in_ _Logarithmic_ _Time_, manuscript v2.1, 6
September 2026. Manuscript and [supplementary](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/) material.


4. L. Mazur, _Positive Lower Density of Collatz Predecessors_, manuscript v1.0, 6 September 2026. [Manuscript](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)
and [theorem](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) statements.


5. Alex Kontorovich and Jeffrey C. Lagarias, _Stochastic_ _Models_ _for_ _the_ 3 _x_ + 1 _and_ 5 _x_ + 1 _Problems_, in
Jeffrey C. Lagarias (ed.), _The_ _Ultimate_ _Challenge:_ _The_ 3 _x_ + 1 _Problem_, American Mathematical Society,
2010, pp. 131–188. Author [preprint.](https://arxiv.org/abs/0910.1944)


6. Ilia Krasikov and Jeffrey C. Lagarias, _Bounds_ _for_ _the_ 3 _x_ + 1 _Problem_ _using_ _Difference_ _Inequalities_, Acta
Arithmetica 109 (2003), 237–258. Author [preprint;](https://arxiv.org/abs/math/0205002) [published](https://doi.org/10.4064/aa109-3-4) article.


7. Idris Ali Shaik, _Polylogarithmic_ _Descent_ _for_ _Almost_ _All_ _Collatz_ _Orbits_ _in_ _Natural_ _Density_, preprint, 6
September 2026. SSRN [7290240,](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7290240) [doi:10.2139/ssrn.7290240.](https://doi.org/10.2139/ssrn.7290240)


99


8. Idris Ali Shaik, _Quantitative_ _Endpoint_ _Transport_ _for_ _the_ _Collatz_ _Map_ _with_ _a_ _Natural-Density_ _Descent_
_Application_, preprint, 6 September 2026. SSRN [7341398,](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7341398) [doi:10.2139/ssrn.7341398.](https://doi.org/10.2139/ssrn.7341398)


9. Riho Terras, _A_ _stopping_ _time_ _problem_ _on_ _the_ _positive_ _integers_, Acta Arithmetica 30 (1976), no. 3,
241–252. [doi:10.4064/aa-30-3-241-252.](https://doi.org/10.4064/aa-30-3-241-252)


10. C. J. Everett, _Iteration_ _of_ _the_ _number-theoretic_ _function_ _f_ (2 _n_ ) = _n,_ _f_ (2 _n_ + 1) = 3 _n_ + 2, Advances in
Mathematics 25 (1977), no. 1, 42–45. [doi:10.1016/0001-8708(77)90087-1.](https://doi.org/10.1016/0001-8708(77)90087-1)


11. Ivan Korec, _A_ _density_ _estimate_ _for_ _the_ 3 _x_ + 1 _problem_, Mathematica Slovaca 44 (1994), no. 1, 85–89.
DML-CZ [article](https://dml.cz/handle/10338.dmlcz/133225) record.


12. Jeffrey C. Lagarias, _The_ 3 _x_ + 1 _problem_ _and_ _its_ _generalizations_, American Mathematical Monthly 92
(1985), no. 1, 3–23. [Author’s](https://www.cecm.sfu.ca/organics/papers/lagarias/) article.


13. Manuel Inselmann, _An_ _approximation_ _of_ _the_ _Collatz_ _map_ _and_ _a_ _lower_ _bound_ _for_ _the_ _average_ _total_ _stopping_
_time_, preprint (2024), arXiv:2402.03276. Author [preprint.](https://arxiv.org/abs/2402.03276)


100


