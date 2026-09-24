Results in Mathematics
Vol. 25 (1994)



0378-6218/94/020001 -12$1.50+0.20/0
(c) 1994 Birkhauser Verlag, Basel



FUNCTIONAL EQUATIONS
CONNECTED WITH THE COLLATZ PROBLEM


Lothar Berg and Gunter Meinardus


Abstract. _In_ _this_ _paper,_ _some_ _aspects_ _of the_ _famous_ 3n + 1 _problem,_ _due_ _to_ _L._ _Collatz,_ _are_ _stu-_
_died._ _Introducing_ _generating functions_ _for_ _the_ _iterated_ _mappings,_ _we derive_ _certain_ _linear_ _recursion_
_formulae_ _and_ _investigate_ _their_ _properties._ _For_ _the_ _still_ _unproved_ _conjecture_ _of_ _L._ _Collatz_ _we_ _state_

_two_ _equivalent_ _analytic_ _versions,_ _concerning_ _the_ _rational_ _character_ _of some_ _generating_ _functions,_
_and_ _the_ _set_ _of solutions_ _of_ a _linear_ _functional_ _equation,_ _respectively._
Math. Subject Classification: llB37,39B32
Keywords: _3n_ + 1 _problem,_ _Collatz_ _Conjecture,_ _generating_ _functions_


1 Preliminaries


The mapping _T_ : N -t N, defined, for _n_ E N, by



In
_T(n)_ = 2

{ _3n_ + 1



for _n_ == 0 mod 2

for _n_ == 1 mod 2



was introduced by L. Collatz and named after him, for the history d. J. C. Lagarias [7].
Since, for odd _n,_ the expression _3n_ + 1 is always even, we will consider a modified mapping
_t,_ which is under all aspects equivalent to the Collatz mapping _T_ _._ Most investigations are
a bit easier to work out on _t_ than on _T,_ however. In addition, we continue _t_ to the set of
integers Z, i.e. the mapping _t_ : Z -t Z is defined, for nEZ, by



In
_t(n)_ = { ~(3n + 1)



for _n_ == 0 mod 2

for _n_ == 1 mod 2



or by


1
_t(n)_ = 4 _{4n_ + 1 - _(-It(2n_ + I)}


The iterates of this mapping are defined recursively by


_to(n)_ = _n,_ _tm(n)_ = _t(tm_1(n))_


for m :::: 1. Already as a student about 1930, L. Collatz [3] has stated the


Conjecture 1. _For_ _every_ _number_ _n_ E N _there_ _exists_ _a_ _number_ m( _n)_ _with_ _the_ _property_



(1)


(2)


(3)


(4)


2 Berg and Meinardus


This conjecture, usually called the _3n_ + 1 Conjecture, has now been verified up to
_n_ = 5.6 x 10 [13 ], d. G. Leavens and M. Vermeulen [8], but a general proof of it is still
open. However, there exists a series of papers dealing with the Collatz problem and its
generalizations, where the problem is attacked by combinatorical, number theoretical, and
also by stochastical methods in connection with Diophantine equations and ergodic theory,
d . e.g, R. Terras [11], R. E. Crandall [4] and K. R. Matthews [9]. In the following we use
analytical methods by considering generating functions and functional equations. The basic
ideas and equivalent versions of the main results with _T_ instead of _t_ are already contained
in the preprint G. Meinardus [10] .

The mapping _t_ possesses the only fixed points 0 and -1 in Z. Furthermore, there exist
the three cycles


1,2,1,
-5, -7, -10, -5,
-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34, -17


of period 2,3 and 11, respectively. A generalization of Conjecture 1 is that the iterates (3)
of the positive integers always enter into the first cycle, and of the negative integers into -1
or into one of the last two cycles, d. C. Bohm and G. Sontacchi [2].


2 Elementary properties


The mapping _t_ is a linear function of the discrete variable nEZ, depending on the residue
class of _n_ modulo 2. Hence, the iterates _t_ _m_ with m ~ 1 have the analogous property on the
residue class of _n_ modulo 2 [m] - In order to find an explicit representation for _t_ _m_ _,_ we introduce
the functions _xm(n)_ with values 0 and 1 by


(5)



They have the property



_xAn_ + 2



m



) = _xj(n)_



for j < m. Then, according to R. Terras [10] and J. C. Lagarias [7], we have the


Lemma 1. _The_ _iterates_ _tm possess_ _the_ _representation_

_tm(n)_ = 21m _(amvn_ + _bmv)_ _for_ _n_ == _v_ mod 2m


_and_ 0 5 _v_ < _n_ _with_ _the_ _coefficients_


m-l
#### amv = 3:r [o(] v)+ ···+:r [m-] dv), bmv = L x;(v)2; · 3:ri+d [v] )+···+:r [m ] - [1] (v)

;=0



(6)


(7)



_and_ _the_ _initial_ _values_



_amO_ = 1, _bmo_ = 0 .



_The_ _first_ _coefficients_ _in_ (7) _are amv_ = 3" _for_ _exactly_ (':) _values u,_



A simple consequence of (6) is


Berg and Meinardus 3


Lemma 2. _The_ _iterates_ _t_ _m_ _possess_ _the_ _property_



_tm(2_ _[m]_ _k_ + _v)_ = _amvk_ + _tm(v)_

_Furthermore,_ _they_ _satisfy_ _the_ _difference_ _equation_



(8)


(9)



_tm(n_ - 2m



) + _tm(n_ + 2 [m] ) = _2tm(n)_



Equation (6) gives for m = 2, in particular,

~n for _n_ == 0 mod 4



_H3n_ + 1) for _n_ == 1 mod 4
_t_ _2(n) -_




_-_ _H3n_ + 2) for _n_ == 2 mod 4


# 1



_H9n_ + 5) for _n_ == 3 mod 4
Lemma 3. _The_ _Collatz_ _mapping_ _t_ _has_ _only_ _one_ _proper_ _cycle_ _with_ _the_ _period_ 2, _namely_ _the_
_cycle_ _1,2,1._

Proof. We have to discuss the equation _t_ _2_ _(n)_ = _n,_ i.e. the four equations

_n_ = _4n,_ _3n_ + 1 = _4n,_ _3n_ + 2 = _4n_ and _9n_ + 5 = _4n_ _,_

which have the solutions 0,1,2 and -1, respectively. Since 0 and -1 are fixed points, we
have proved the lemma For more informations about cycles d. R. Terras [11] and L. E. Garner [6] . By means
of the discrete Fourier transform, we can easily generalize (2) to


Lemma 4. _The_ _iterates_ _tm_ _have_ _the_ _unique_ _representation_



1 2 [m_l]
###### tm(n) = ~ L (aml'n + PmI') (::,n

4 1'=0


**2'"_1** **2'"_1**
###### amI' = L amv(~I'V, PmI' = L bm v(~I'V

_v=o_ _v=o_



(10)


(11)



For the proof it is only necessary to replace the coefficients in (10) by (11), and to use
the orthogonality relations



2 [m_l] { 2m _r_ - d 2m
###### L (::,(n- v) = tor n = v mo



1'=0 0 else .



In what follows we need an estimate for the iterates.


Lemma 5. _For_ _all_ _natural_ _numbers_ m, _n_ _we_ _have_

_tm(n)_ ::; m _(n_ + 1)               - 1 (12)
## a)

Proof. From (1) we easily obtain

3
_tm+I(n)_ + 1 ::; 2 _(tm(n)_ + 1)

and according to the initial ~al ue _to(n)_ = _n,_ this inequality implies (12) 

4 Berg and Meinardus


3 Generating functions


It is useful to introduce the two generating functions for the modified Collatz mapping _t_


00
##### fm(z) = L tm(n)zn, (13)

n=O


00
###### gn(w) = L tm(n)w [m ] (14)

m=O


with integers m, _n_ and complex variables _z, w._ In view of Lemma 5, the first series converges
for Izl < 1, and the second one for Iwl < 2/3.


Theorem 2. _The functions fm(z)_ _are_ _rational functions_ _of the form_


(15)


_with the numerator_


2m+'_1
###### Pm(z) = L em"z" (16)

,,=1


_and the coefficients_


for _v_ = 1, 2, ... _,2_ _[m ]_ _,_
(17)
for _v_ = 2 [m ] + 1, ... _,2_ _[m]_ _+!_                           - 1

Proof. For Izi < 1 we consider the product


**2m** _**2**_ _**[m]**_ _**+**_ _**[1 ]**_
_L_ _tm(n)Zn_ + _L_ _(tm(n)_         - _2tm(n_         - _2m)) zn+_
_n=1_ _n=2_ _[m]_ _+l_
f: _(tm(n)_             - _2tm(n_             - _2m)_ + _tm(n_             - _2m+!)) zn_ _,_
_n=2_ _[m]_ _+'+1_

where we have used that _tm(O)_ = O. According to (9) we have


Hence, the last series vanishes, and also the term of the second series with _n_ = _2_ _[m]_ _+!,_ so
that we have proved (16) with (17) Analogously, we can prove, cf. a theorem of W. B. Ford [5]:

Corollary 1. _For_ Izi - 1 _the function_ (15) _has the expansion_


00
#### fm(z) = - L tm( _n)z-n

_n=1_


Berg and Meinardus 5


The leading coefficient of (16) is equal to _-tm(-_ _I )_ = 1, so that _Pm(z)_ has the exact
degree 2 [m] +! - 1. Special examples are

_fo(z)_ = (1~Z)2


_2z±z2±z3_
_f_ 1 _[(][z )]_ [ -]        - _(1_z2)2_


By substitution of (6) into (13) we obtain the decomposition


(18)


By substitution of (10) into (13) we find the complete decomposition into partial fractions


m_1
### 1 2 (om" 13m" - om,,)
_fm(z)_ = 4m ~ (1 - _C::'z)2_ + 1 - _C::'z_


About the functions _g"_ we state the


Conjecture 2. _The_ _functions_


00
###### g,,(w) = L tm(n)w [m]

m=O

_from_ (14) _are_ _rational_ _functions_ _of_ _the_ _form_



_q,,(w)_
_g"_ ( _w_ ) [_]                   - _1-w2_


_where q"(w)_ _are_ _polynomials_ _with_ _integer_ _coefficients._


Special examples are _go(w)_ = 0,



(19)



_gl(W)_
_g2(W)_
_g3(W)_
_g4(W)_
_gs(w)_



_=_ _1±2w_
_1-w_ _[2]_
~
= _1-w_ _[2]_ _,_
3 + _5w_ + _8w_ _[2]_ + _4w_ _[3]_ + 2~~t,~5
= 4 + _2w±w_ _[2]_



_1-w_ _[2]_ _,_
= 5 + _8w_ + _4w_ _[3]_ + _2w_ _[3±w'][2]_



_1-w_ _[2]_



Theorem 3. _Conjecture_ 1 _and_ 2 _are_ _equivalent._


Proof. If _tk(n)_ = 1 for a fixed _n_ E N, then

_k-1_ _w_ _[k]_ + _2w_ _k±1_
#### g,,(w) = L tm(n)w [m] + 1 _ w2

m=O


6 Berg and Meinardus


i.e. _gm_ is of the form (19). Conversely, if _gm_ possesses the representation (19) with a
polynomial _qn(w)_ of degree _k_ + 1, then we can write it in the form


and the coefficients in (14) have the cycle _do,_ db _do._ Since both coefficients _d,_ = _tm(k_ + i)
are positive, one of the numbers _do_ _,_ dt must be equal to 1 according to Lemma 3 We also introduce the generating function



00
_F(z, w)_ = _L_ _tm(n)znwm_,

**m,n=O**



(20)



which is a holomorphic function of 2 variables in the polydisk Hz, w)llzl < 1, Iwl < D, and
can also be represented as



00
_F( z, w)_ = _L_ _fm(z)w_ _[m]_,
m=O


00
_F(_ _z,w)_ = _Lgn(W)zn_

n=O


4 Functional equations


In what follows, we use the notation


and the Heeke operator _H3,_ defined for a function _u(z)_ by


cr. G. E. Andrews [1] .



(21)


(22)


(23)



Theorem 4. _The_ _generating_ _functions_ (13),(14) _and_ _(20)_ _satisfy_ _the_ _linear_ _functional_
_equations_


(24)



_g2n(W)_ = _2n_ + _wgn(w)_,


_g2n-t(W)_ = _2n_ - 1 + _wg3n-t(W)_,



(25)


(26)


Berg and Meinardus


Proof. From (13) we obtain


00 00
###### fm+l(z) = E tm(t(n)) zn = fm(z2) + E tm(3k - I)Z2k-l

n=O k=l


On the other side, we have


00
###### = E t m (3k _1)z6k-3,

k=l
so that both equations imply (24).

From _tm(2n)_ = _tm-1(n)_ and therefore


00
_92n(W)_ = _2n_ + E _tm_1(n)w_ _[m]_

m=l

it follows (25), and from _tm(2n_ -1) = _tm_1(3n_ -1) and therefore


00
###### 92n-l(W) = 2n -1 + E t";'_1(3n - l)w [m]

m=l



7


(27)



it follows (26), where in both cases we have used _to(n)_ = _n._

Finally, multiplying (24) by _w_ _[m]_ and summing over m, we obtain (27) in view of _fo(z)_ _=_
_z/(1_ - _Z)2_ _•_
Obviously, the homogeneous equation


corresponding to (27) cannot have a nontrivial solution, which is holomorphic with respect
to _w_ in the neighbourhood of _w_ = 0, and for a fixed _z_ "# O. Hence, we get the


Corollary 2. _The_ _equation_ (27) _determines_ _the function_ _F(z,w)_ _from_ _(20)_ _uniquely._


A simple consequence of (24) is the formula


(28)


with m:::: 1.

Now, we consider the functional equation


(29)


8 Berg and Meinardus


which is the homogeneous equation corresponding to (27) in the case _w_ = 1. This equation
is equivalent to the system of equations



_h(z)+h(-z)_ _=2h(Z2)_,


which we find, if we replace _z_ by _-z_ in (29), cf. (28). We consider the series


00
###### h(z) = E hnz [n],

n=O

which shall be convergent for Izi < l.


Lemma 6. _The_ _function_ (32) _is_ _a_ _solution_ _of (30),_ _if and_ _only_ _if_ _for_ _all_ _n_ E N


_The_ _function_ (32) _is_ _a_ _solution_ _of_ (31), _if and_ _only_ _if for_ _all_ _n_ E N


_The_ _function_ (32) _is_ _a_ _solution_ _of_ (29), _if and_ _only_ _if for_ _all_ _n_ E N



(30)


(31)


(32)


(33)


(34)


(35)



Proof. The first statement is obvious, the second can be proved analogously as (24), and
the third follows from the equivalence of (35) and the system (33), (34) If we introduce the function



00

_f3(z)=L.._ '"' _z_ 2n _,_
n=O



(36)



which satisfies the functional equation _f3(_ _z)_ = _z_ + _f3( Z2)_ and has the unit circle as natural
boundary, then the general solution of (30) is



00
_h(z)_ = ho +E _h2n+lf3_ _(Z2_ _[n+l)]_

n=O


The solutions of (34) are


_hSn+3_ = h12 n+5 = h1Sn+S,


and generally



(37)


Berg and Meinardus 9


for 0 < m < _k_ with _k_ 2': 1, _n_ 2': 0 and _n_ _=F_ 3p + 1. This can easely be checked, since every
positive odd number can uniquely be written in the form _2_ _[k(2n]_ + 1) - 1, and for _n_ = _3p_ + 1
we have the identity _2_ _[k(6p]_ +3) = 3 · _2_ _[k(2p]_ + 1). Hence, the solutions of (31) have the form

_h(z)_ = ho + _hI(z_ + _z2)_ + _h3(Z3_ + ZS + _z8)_ + _h4z_ _[4]_ + _h6z_ _[6]_ + _h7(z7_ + Zll + zI7 + _Z26)_ 38
_+h9(z9_ + zI4) + hlOz [IO] + h12z [I2] + hI3(zI3 + _z20)_ + hIS(zIS + _z23_ + z3S + zS3 + _Z80)_ +...( )


Finally, it can easily be checked that



_Z_
_ho+hI--_
_1-_ _z_


is a solution of (29) for arbitrary constants ho and hI .


Conjecture 3. _Besides_ _of_ (39), _there_ _exist_ _no_ _further_ _solutions_ _of_


_which_ _are_ _holomorphic_ _for_ Izi < 1.


Theorem 5. _Conjecture_ 1 _and_ _Conjecture_ 3 _are_ _also_ _equivalent._



(39)



Proof. If Conjecture 1 is true, then we find _hn_ = hI for all _n_ E N, and we have the property
(35).

Now, we assume the existence of a number _v_ E N with


for all mEN. Let _M_ be the set of all these numbers _u._ We consider the function


00
##### h(z) = L z" = L hnz [n]

"eM n=I



with



_h_ _ { 1 for _n_ EM,

n  - 0 else .



Obviously, these coefficientshave the property (35), so that _h(z)_ is a solution of (29) holomorphic for Izi < 1. But in view of 1 ¢ _M,_ _h(z)_ has not the form (39) 

5 The polynomials _Pm(z)_


Replacing (15) into (28), we find


(40)


This equation implies that


10


is an odd polynomial, d. (17) .


Theorem 6. _The_ _polynomials_ _Pm_ _(z)_ _have_ _the_ _property_



Berg and Meinardus


(41)


(42)


(43)



_where_



_Pm_ _(Zmk)_ = Pm-l (Z~k) + 3 _Wmk_ Pm-l _(Wmk)_

_Zmk_


_Zmk_ = exp ( ~ _[2][7r][ik)]_ _,Wmk_ = exp (( _Pmk_ + 2m-1 _k_ ) """'3"27ri)



_for_ m ~ 1,0::; _k_ < m, _and_ P = _Pmk_ _is_ a _solution_ _of the_ _congruence_

2 [m ]              - [1] P + _k_ == 0 mod 3 .


Proof. Replacing (15) into (24), we obtain after simple changes



with _W v_ = _)..vZ_ _2/ 3 ._ For _Z_ -+ _Zmk_ we have _W v_ -+ _Wmk_ and _)..V/_ _Z l / 3_ -+ _Wmk/Zmk '_ Moreover, we
find easily



m

1 - Z2 ={ 3 in case?f (43)

1 - w~m-l 0 else,



lim 1 - Z2



so that the theorem is proved The condition (43) means that W~::-l = 1. The solutions _J1._ = _J1.mk_ of (43) are


_Pmk_ = 0 for _k_ == 0 mod 3,

_Pmk_ = 1 for _k_ == 1 mod 3 and m == 0 mod 2, or _k_ == 2 mod 3 and m == 1 mod 2

_Pmk_ = 2 for _k_ == 1 mod 3 and m == 1 mod 2, or _k_ == 2 mod 3 and m == 0 mod 2

For _k_ = 0 we have _ZmO_ = _WmO_ = 1, so that (41) turns into


According to _Po(1)_ = 1, we obtain the solution



(44)


for m ~ 0, which also can be checked by means of (7) and (18).

For _k_ = 2 [m]  - [1] we have _Zmk_ = -1 and _Pmk_ = 2, hence _Wmk_ = 1, so that (41) turns into


and in view of (44) into the result


(45)


Berg and Meinardus 11


for m 2: 1, which also follows from (40) and (44). For _k_ = 2 [m ] - [2] and m 2: 2 we have _Zmk_ = i
and _J-Lmk_ = 1, hence _Wmk_ = -1, so that (41) turns into

_Pm(i)_ = (1 + _3i)Pm_l_ (-1)


and in view of (45) into


(46)

for m 2: 2. Of course, _Pm(-i)_ is the corresponding conjugate value. Generally, for _k_ = _2_ _[m]_ _-_ _[lq]_

with _q_ odd and m 2: _t,_ the value _Zmk_ is a root of 1 of order _2_ _[l]_ _,_ and both _z;'k_ and _Wmk_ are
roots of 1 of order _2_ _[l ]_ _-_ _[1]_ _•_ Hence, we obtain by induction the


Corollary 3. _For_ _every_ tEN _and_ _q_ _odd_ _there_ _exists_ _a_ _complex_ _number_ _rql_ _not_ _depending_
_on_ m _with_


(47)

_for_ m 2: _t._


Remarks. Let us mention that the functions (13) have also the representation



1 _m-4_ 1 m-l _r,,(z)_
_fm(z)_ = (1 _ _z)2_ + 4(1 - _z)_ + 4" ?; (1 + _z2")2_



(48)



where _r.,(z)_ is a polynomial of degree 2"+1 -1 with integer coefficients, i.e. that the functions


(49)


have the form


(50)


In view of (39), the last term of (49) is a solution of (29), hence, (49) is also a solution of
(24) with _dm_ instead of _1m,_ and (50) can be proved by induction beginning with

_z-1_
_do(z)_ = 4(1 + _Z)2_



In the decompositions



_P2m(Z)_ + _Plm(Z)_
_f_ m [(] _z_ [)][ =] (1 _ _z2_ _[m)2]_ 1 _ _Z2_ _[m]_



_P2m(Z)_ + _Plm(Z)_
_f_ m [(] _z_ [)][ =] (1 _ _z2_ _[m)2]_ 1 _ _Z2_ _[m]_

_d_ _(z)_ = _r2m(z)_ _rlm(z)_

m (1 + _Z2_ _[m]_ _)2_ + 1 + _z2_ _[m]_



_d_ _(z)_ = _r2m(z)_ _rlm(z)_



where the numerators are polynomials of degree 2 [m] -1, we find according to (18), (49) and
am+t,,, - 2am" = -(-I)"m("lam" with _xm(v)_ defined by (5) that



2 [m_l] 1 2 [m_l]
###### P2m(z) = L am"z", r2m(z) = -2 L (-lt [m] ("l am"zv

,,=0,,=0



(51 )


12 Berg and Meinardus



Another relation is




[P2.m+I(z)][ -] _[2P2m(z)(1]_ [ +] _[ Z2]_
( ) [_]



_m_



r2m ( _z_ - 2(1 _ _Z2m)_ _)_



_m_

since, in view of (47) and _Pm(Zlq)_ = _P2m(Zlq),_ the numerator vanishes for _z2_ = 1. This

relation implies



since, in view of (47) and _Pm(Zlq)_ = _P2m(Zlq),_ the numerator vanishes for _z2_



_P2.m+v(z)_ = _P2m(z)(1_ + _3z_ _[2][m)]_ +rom(z)(1 _ _Z2_



_m_



_)_,



where _rOm(z)_ = _P2m(z)_ + _2r2m(Z)_ are lacunary polynomials. Some examples are



roo(z) = _rOl(z)_ = 0
_r02(z)_ = _6z_ _,_
_r03(z)_ = _6z_ _[2]_,
r04(z) = _6(9z_ _[9]_ + _9z_ _[7]_ + ZS + _Z4_ + _3z)_

Acknowledgement. The authors thank the referee for his helpful suggestions, in particular for refering to the paper [81 .


References




[1] G. E. ANDREWS, _The_ _Theory_ _of Partitions._ Addison-Wesley Publ. Co. Reading, Mass.,

1976.

[2] C. BClHME and G. SONTACCHI, On _the_ _existence_ _of_ _cycles_ _of given length_ in _integer sequences_

_like_ Xn+l = _xn/2_ _if_ _X n_ _even,_ _and_ Xn+l = _3x_ _n_ +1 _otherwise._ Atti Accad . Naz. Lincei Rend .
Cl. Sci. Fis. Mat. Natur.64 (1978) 260-264.

[3] L. COLLATZ, _About_ _the_ _motivation_ _of_ _the_ _(3n_ + _I)-problem_ _(Chinese)._ J. Qufu Norm.



Univ., Nat . Sci. 3 (1986) 9-11.




[4] R. E. CRANDALL, On _the_ _«3x_ + 1 « _problem._ Math. Compo 32 (1978) 1281-1292.



(5) W. B. FORD, _Studies_ _on_ _Divergent_ _Series_ _and_ _Summability_ and _The_ _Asymptotic_ _Develop-_

_ments_ _of Functions_ _Defined_ _by_ _Maclaurin_ _Series ._ Clesea Publ. Comp o New York, N. Y.,
1960, p. 205-211.

[6] L. E. GARNER, On _the_ _Collatz_ _3n_ + 1 _algorithm._ Proc. Amer . Math. Soc. 82 (1981)

19-22.

[7] J. C. LAGARIAS, _The_ _3x_ + 1 _problem_ _and_ _its_ _generalizations._ Amer. Math. Monthley 92

(1985), 3-23.

[8] G. LEAVENS and M. VERMEULEN, _3x_ + 1 _search programs._ Compo Math. Appl. 24 (1992)

79-99.

[9] K. R. MATTHEWS, _Some_ _Borel_ _measure_ _associated_ _with_ _the_ _generalized_ _Collatz_ _mapping._

ColI. Math. 63 (1992) 191-202.


[10] G. MEINARDUS, _Uber das_ _Syracuse-Problem._ Preprint Nr. 67, Mannheim 1987.


[11] R. TERRAS, _A_ _stopping_ _time_ _problem_ on _the_ _positive_ _integers._ Acta Arith. 30 (1976)
211-252.



Lothar Berg
Fachbereich Mathematik
Universitat Rostock
D-18051 Rostock



Gunter Meinardus
Fakultat fiir Mathematik und Informatik
Universitat Mannheim
D-68131 Mannheim


Eingegangen am 1. Juni 1993


