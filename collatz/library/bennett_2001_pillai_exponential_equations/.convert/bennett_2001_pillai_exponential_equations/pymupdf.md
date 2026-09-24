Canad. J. Math. Vol. **53** (5), 2001 pp. 897–922

# On Some Exponential Equations of S. S. Pillai


Michael A. Bennett


_Abstract._ In this paper, we establish a number of theorems on the classic Diophantine equation of
S. S. Pillai, _a_ _[x]_       - _b_ _[y]_ = _c_, where _a_, _b_ and _c_ are given nonzero integers with _a_, _b_ ≥ 2. In particular, we
obtain the sharp result that there are at most two solutions in positive integers _x_ and _y_ and deduce a
variety of explicit conditions under which there exists at most a single such solution. These improve or
generalize prior work of Le, Leveque, Pillai, Scott and Terai. The main tools used include lower bounds
for linear forms in the logarithms of (two) algebraic numbers and various elementary arguments.


**1** **Introduction**


In a series of papers in the 1930’s and 1940’s, S. S. Pillai [Pi1], [Pi2], [Pi3], [Pi4]
studied the Diophantine equation


(1.1) _a_ _[x]_     - _b_ _[y]_ = _c_


in positive integers _a_, _b_, _x_ and _y_, where _c_ is a fixed nonzero integer. Indeed, his famous
conjecture that, for each such _c_, equation (1.1) has at most finitely many solutions in
integers _a_, _b_, _x_ and _y_ exceeding unity appears for the first time in [Pi2]. This remains
an outstanding open problem, though the case _c_ = 1 (Catalan’s Conjecture) was
essentially solved by Tijdeman [Ti] (see Mignotte [Mi2] for an excellent survey of
recent developments on this front).

In this paper, we will address the rather more modest problem of equation (1.1)
when all three of _a_, _b_ and _c_ are fixed nonzero integers with _a_, _b_ ≥ 2 (this is, in
fact, the situation considered by Pillai in [Pi1] and [Pi2]). Here, we can relax the
conditions on _x_ and _y_ to include the potential solutions _x_ = 1 or _y_ = 1. Already
in this case, from work of Polya [Po], it was known that equation (1.1) could possess
at most finitely many integral solutions. This result was subsequently quantified by
Herschfeld [He] (applying arguments of Pillai [Pi1]) who demonstrated that at most
nine pairs of positive ( _x_, _y_ ) may satisfy (1.1), provided _c_ is sufficiently large relative
to _a_ and _b_ and gcd( _a_, _b_ ) = 1. Subsequently, Pillai [Pi2] showed that this equation
has, again if _c_ is sufficiently large and gcd( _a_, _b_ ) = 1, at most one such solution.
His proof of this result relies upon Siegel’s sharpening of Thue’s theorem on rational
approximation to algebraic numbers and is hence ineffective (in the sense that, _a_
_priori_, there is no way to quantify the term “sufficiently large”). With a modicum
of computation, we can, in fact, find a number of examples where there are two


Received by the editors October 5, 2000; revised February 12, 2001.
Supported in part by NSF Grant DMS-9700837.
AMS subject classification: Primary: 11D61, 11D45; secondary: 11J86.

⃝c Canadian Mathematical Society 2001.


897


898 Michael A. Bennett


solutions to (1.1) in positive integers _x_ and _y_, corresponding to the following set of
equations:


3 − 2 = 3 [2]                 - 2 [3] = 1


2 [3]                 - 3 = 2 [5]                 - 3 [3] = 5


2 [4]                 - 3 = 2 [8]                 - 3 [5] = 13


2 [3]                 - 5 = 2 [7]                 - 5 [3] = 3


13 − 3 = 13 [3]                - 3 [7] = 10



(1.2)



91 − 2 = 91 [2]   - 2 [13] = 89


6 − 2 = 6 [2]   - 2 [5] = 4


15 − 6 = 15 [2]   - 6 [3] = 9


280 − 5 = 280 [2]  - 5 [7] = 275


4930 − 30 = 4930 [2] - 30 [5] = 4900


6 [4]  - 3 [4] = 6 [5]  - 3 [8] = 1215.



There exist no examples of triples ( _a_, _b_, _c_ ) for which equation (1.1) has three positive solutions; this is the content of our first result:


_**Theorem 1.1**_ _If a, b and c are nonzero integers with a_, _b_ ≥ 2 _, then equation (1.1) has_
_at most two solutions in positive integers x and y._


This theorem sharpens work of Le ([Le, Theorem 2]; see also Shorey [Sh]) who
obtained a similar result under the hypotheses min{ _a_, _b_ } ≥ 10 [5], min{ _x_, _y_ } ≥ 2 and
gcd( _a_, _b_ ) = 1 (in case gcd( _a_, _b_ ) - 1, a like result is claimed in [Le], but no proof is
provided). We note that the condition min{ _x_, _y_ } ≥ 2 is actually very restrictive (as
is evident from the examples in (1.2)) and appears crucially in the arguments of [Le].
While Theorem 1.1 is essentially sharp, as indicated by (1.2), one might, in light of
Pillai’s work, believe that something rather stronger is true. We formulate this in the
following:


_**Conjecture 1.2**_ If _a_, _b_ and _c_ are positive integers with _a_, _b_ ≥ 2, then equation (1.1)
has at most one solution in positive integers _x_ and _y_, except for those triples ( _a_, _b_, _c_ )
corresponding to (1.2).


As evidence for this, we provide a number of results, the first two of which indicate
that Conjecture 1.2 is true if _c_ is either “sufficiently large” or “sufficiently small”, with
respect to _a_ and _b_ . The first of these is an explicit version of the aforementioned
theorem of Pillai, valid additionally for pairs ( _a_, _b_ ) which fail to be relatively prime
(we note that Pillai’s treatment of this latter situation in [Pi2] is inadequate).


_On Some Exponential Equations of S. S. Pillai_ 899


_**Theorem 1.3**_ _If a, b and c are positive integers with a_, _b_ ≥ 2 _and_


_c_ ≥ _b_ [2] _[a]_ [2][ log] _[ a]_ ( _or, if a is prime, c_ ≥ _b_ _[a]_ ),


_then equation (1.1) has at most one solution in positive integers x and y._


We take this opportunity to observe that the exponents above are artifices of our
proof and may be somewhat reduced, via more precise application of lower bounds
for linear forms in logarithms of algebraic numbers.

If, instead, we suppose that _c_ is suitably small, relative to _a_ and _b_, elaborating an
argument of Terai [Te], we may derive a complementary result to Theorem 1.3. To
state our result concisely, we require some notation. Let us define, given _a_ and _b_
integers exceeding unity, _a_ 0 to be the largest positive integral divisor of _a_ satisfying
gcd( _a_ 0, _b_ ) = 1 and write


δ( _a_, _b_ ) = [log] _[ a]_ [0] and δ [∗] ( _a_, _b_ ) = max{δ( _a_, _b_ ), 1 − δ( _a_, _b_ )}.

log _a_


_**Theorem 1.4**_ _If a, b and c are positive integers with a_, _b_ ≥ 2 _, then equation (1.1) has_
_at most one solution in positive integers x and y with_

_b_ _[y]_ ≥ 6000 _c_ [1][/δ][∗][(] _[a]_ [,] _[b]_ [)] .


Terai [Te, Theorem 3] obtained a result of this shape, under the additional assumptions that ( _x_, _y_ ) = (1, 1) is a solution of (1.1) and that gcd( _a_, _b_ ) = 1. His
stated constant is 1697 rather than 6000, which reflects both the further constraints
imposed and discrepancies between the lower bounds for linear forms in two logarithms used in [Te] and in the paper at hand. We note that the constant 6000 may be
readily reduced by arguing somewhat more carefully.

In case _c_ = 1, Conjecture 1.2 is a well known theorem of Leveque [Lev] (proved,
independently, by Cassels [Ca]). Terai (Theorem 4 of [Te]) considered the case _c_ = 2
under the restrictive (and, as it transpires, unnecessary) condition that ( _x_, _y_ ) = (1, 2)
is a solution to (1.1). In fact, one may derive an efficient procedure for testing the
validity of this conjecture for any fixed _c_, thereby generalizing Leveque’s theorem; for
small values, we have:


_**Theorem 1.5**_ _If a, b and c are integers with a_, _b_ ≥ 2 _and_ 1 ≤ _c_ ≤ 100 _, then equa-_
_tion (1.1) has at most one solution in positive integers x and y, except for triples_ ( _a_, _b_, _c_ )
_satisfying_


( _a_, _b_, _c_ ) ∈{(3, 2, 1), (2, 3, 5), (2, 3, 13), (4, 3, 13), (16, 3, 13),


(2, 5, 3), (13, 3, 10), (91, 2, 89), (6, 2, 4), (15, 6, 9)}.


_In each of these cases, (1.1) has precisely two positive solutions._


Finally, if we restrict our attention to prime values of _a_ (where we assume that _c_
is positive), we may verify Conjecture 1.2 for a number of fixed values of _a_ . The first
result of this nature was obtained by Scott [Sc] in the case _a_ = 2 (we will discuss this
in more detail in Section 2). We prove:


900 Michael A. Bennett


_**Theorem 1.6**_ _If_ _a_, _b_ ≥ 2 _and_ _c_ _are_ _positive_ _integers,_ _with_ _a_ _prime_ _and_ _b_ ≡±1
(mod _a_ ) _, then (1.1) has at most one positive solution_ ( _x_, _y_ ) _unless_


( _a_, _b_, _c_ ) ∈{(3, 2, 1), (2, 3, 5), (2, 3, 13)}.


_In each of these cases, there are precisely two such solutions._


An (almost) immediate corollary of this, which proves Conjecture 1.2 for _a_ =
2 _[n]_ + 1 prime ( _i.e._, for the Fermat primes; a presumably finite set), is the following:


_**Corollary 1.7**_ _If a_ ∈{3, 5, 17, 257, 65537} _and b_ ≥ 2 _,_ _then (1.1) has at most one_
_positive solution_ ( _x_, _y_ ) _unless_ ( _a_, _b_, _c_ ) = (3, 2, 1) _, in which case there are two solutions_
( _x_, _y_ ) = (1, 1) _and_ ( _x_, _y_ ) = (2, 3) _._


It appears to be difficult to prove Conjecture 1.2 for an infinite family of values
of _a_ or, for that matter, for even a single fixed _b_ . We note that Conjecture 1.2, in
the special case where (1.1) possesses a minimal solution ( _x_, _y_ ) = (1, 1), has been
considered from a rather different viewpoint by Mignotte and Peth˝o [MP], motivated by computations of Fielder and Alford [FA]. Additionally, results of Mordell

[Mo] and Pint´er [Pin] on elliptic Diophantine equations may be recast as cases of
Conjecture 1.2, where we specify values of positive solutions ( _x_ 1, _y_ 1) and ( _x_ 2, _y_ 2) as
( _x_ 1, _y_ 1, _x_ 2, _y_ 2) = (1, 1, 2, 3) and (2, 1, 3, 2), respectively. Further, (1.1) is a simple example of an _S_ -unit equation. Though general bounds for the number of solutions to
such equations have reached an admirable state of refinement (see _e.g._ Beukers and
Schlickewei [BS]) or Shorey and Tijdeman [ShTi]), we feel there is still some merit in
careful examination of a restricted situation.


**2** **Elementary Results**


Before we proceed with the proofs of our Theorems, we will mention a related result
due to Scott [Sc]. By applying elementary properties of integers in quadratic fields,
Scott proved the following (an immediate consequence of Theorems 3 and 4 of [Sc]):


_**Proposition 2.1**_ _If b_    - 1 _and c are positive integers and a is a positive rational prime,_
_then_ _equation (1.1)_ _has at most one solution_ _in positive_ _integers x_ _and_ _y_ _unless either_
( _a_, _b_, _c_ ) = (3, 2, 1), (2, 3, 5), (2, 3, 13) _or_ (2, 5, 3) _,_ _or_ _a_     - 2 _,_ gcd( _a_, _b_ ) = 1 _and_ _the_
_smallest t_ ∈ N _such that b_ _[t]_ ≡ 1 (mod _a_ ) _satisfies t_ ≡ 1 (mod 2) _._ _In these situations,_
_the given equation has at most two such solutions._ _If equation (1.1), with the above hy-_
_potheses, has distinct positive solutions_ ( _x_ 1, _y_ 1) _and_ ( _x_ 2, _y_ 2) _, then y_ 2 − _y_ 1 ≡ 1 (mod 2) _,_
_unless_ ( _a_, _b_, _c_ ) = (3, 2, 1), (2, 3, 5), (2, 3, 13), (2, 5, 3) _or_ (13, 3, 10) _._


This result establishes Conjecture 1.2 in the case _a_ = 2 and includes the pairs
( _a_, _b_ ) = (3, 2) and (2, 3) as special cases (Conjecture 1.2 for these pairs was an old
question of Pillai [Pi2], resolved via the theory of linear forms in logarithms of algebraic numbers by Stroeker and Tijdeman [StTi]; see also Chein [Ch] and Herschfeld

[He]). From Proposition 2.1, we can, in the proof of Theorem 1.1, restrict attention


_On Some Exponential Equations of S. S. Pillai_ 901


to those _a_ that possess at least two distinct prime factors (so that _a_ ≥ 6). For Theorems 1.3, 1.4 and 1.5, we will also suppose that _a_ ≥ 6, an assumption we will not
justify until Section 7 (the proof of Theorem 1.6 will not rely upon any prior results).
In all cases, we will henceforth assume, without loss of generality, that _a_ and _b_ are not
perfect powers and that _c_ is positive.


**3** **Proof of Theorem 1.1**


In this section, we will prove that equation (1.1) has at most two positive solutions
( _x_, _y_ ), provided _a_, _b_ and _c_ are positive integers with _a_, _b_ ≥ 2. Let us suppose that, in
fact, there are three such solutions ( _xi_, _yi_ ) in positive integers, where


_x_ 1 < _x_ 2 < _x_ 3 and _y_ 1 < _y_ 2 < _y_ 3.


We begin by noting that, for _i_ = 1, 2, we have


(3.1) _yi_ +1 _xi_     - _xi_ +1 _yi_     - 0.


To see this, observe that the function _A_ _[x]_    - _B_ _[x]_ is monotone increasing for _x_ ≥ 1,
provided _A_    - _B_    - 1, and so



_xi_ +1

_a_ _[x][i]_ [+1] - _b_ _[y][i]_ _xi_ - _c_ = _a_ _[x]_ _i_ +1 - _b_ _[y]_ _i_ +1.



It follows that _yi_ +1 _xi_ - _yixi_ +1, as desired. Inequality (3.1), though extremely simple,
will prove to be of crucial importance in establishing a “gap principle” for the solutions ( _xi_, _yi_ ); _i.e._, a result which guarantees that these solutions do not lie too close
together. In the context of equation (1.1), this inequality occurs first in work of Terai

[Te].

We first suppose that gcd( _a_, _b_ ) > 1. There thus exists a prime _p_ dividing _a_ and _b_,
say with ord _p a_ = α ≥ 1 and ord _p b_ = β ≥ 1. Since


_a_ _[x][i]_ ( _a_ _[x][i]_ [+1][−] _[x][i]_           - 1) = _b_ _[y][i]_ ( _b_ _[y][i]_ [+1][−] _[y][i]_           - 1),


it follows that α _xi_ = β _yi_ for _i_ = 1, 2, whereby



_x_ 1
_y_ 1



= _[x]_ [2]

_y_ 2



= [β]

α [,]



contradicting (3.1). We will therefore assume, for the remainder of this section, that
gcd( _a_, _b_ ) = 1.

Let us write

Λ _i_ = _xi_ log _a_         - _yi_ log _b_,



whereby


and so



_e_ [Λ] _[i]_ - 1 = _[c]_

_b_ _[y][i]_




.



log |Λ _i_ | < log




_c_
_b_ _[y][i]_


902 Michael A. Bennett


We will use this inequality to show, at least for _i_ ≥ 2, that |Λ _i_ | is “small”. From this,
we will (eventually) derive a contradiction. Arguing crudely, since _x_ 3     - _x_ 2     - _x_ 1, we
have

_a_ _[x]_ [3] ≥ _a_ _[x]_ [1][+2]             - _a_ [2] _c_ and _a_ _[x]_ [2] ≥ _a_ _[x]_ [1][+1]             - _ac_,



whence


It follows that


and so



_a_ _[x][i]_ _a_ _[x][i]_

_b_ _[y][i]_ [=] _a_ _[x][i]_



_a_ _[x][i]_



_a_ _[x][i]_ _a_ _[i]_ [−][1]

_a_ _[x][i]_ - _c_ [<] _a_ _[i]_ [−][1] 


for 2 ≤ _i_ ≤ 3.
_a_ _[i]_ [−][1] - 1



_a_ _[i]_ [−][1]
_b_ _[y][i]_ < _a_ _[x][i]_ <

_a_ _[i]_ [−][1]      - 1 _[b][y][i]_




_a_ _[i]_ [−][1] _c_ _[c]_
( _a_ _[i]_ [−][1]  - 1) _a_ _[x][i]_ [,] _b_ _[y][i]_



_b_ _[y][i]_




         -          - ��

_a_ _[i]_ [−][1] _c_

(3.2) log |Λ _i_ | < log min _[c]_



log |Λ _i_ | < log





min



for 2 ≤ _i_ ≤ 3. Let us also note that


_yi_ +1Λ _i_           - _yi_ Λ _i_ +1 = ( _xi yi_ +1 − _xi_ +1 _yi_ ) log _a_ ≥ log _a_,


where the inequality follows from (3.1). Since Λ _i_ +1 - 0, we thus have



_xi_ +1
log _b_ [>] log _[y][i]_ [+1]




_[y][i]_ [+1] [1]

log _a_ [>] Λ _i_



Λ _i_



(3.3) [>] [>] .



The following is the Corollary to Theorem 2 of Mignotte [Mi]; here, _h_ (α) denotes
the absolute logarithmic Weil height of α, defined, for an algebraic integer α, by



1
_h_ (α) =

[Q(α) : Q] [log]






σ



max{1, |σ(α)|},



where σ runs over the embeddings of Q(α) into C.


_**Lemma 3.1**_ _Consider the linear form_


Λ = _b_ 2 log α2 − _b_ 1 log α2


_where b_ 1 _and b_ 2 _are positive integers and_ α1 _,_ α2 _are nonzero, multiplicatively indepen-_
_dent algebraic numbers. Set_


_D_ = [Q(α1, α2) : Q]/[R(α1, α2) : R]


_and let_ ρ _,_ λ _, a_ 1 _and a_ 2 _be positive real numbers with_ ρ ≥ 4 _,_ λ = log ρ _,_


_ai_ ≥ max{1, ρ| log α _i_ | − log |α _i_ | + 2 _Dh_ (α _i_ )} (1 ≤ _i_ ≤ 2)


_and_

_a_ 1 _a_ 2 ≥ max{20, 4λ [2] }.


_On Some Exponential Equations of S. S. Pillai_ 903


_Further suppose h is a real number with_




_b_ 1
_a_ 2



+ _[b]_ [2]

_a_ 1




,




- + log λ + 1.377 + 0.023



_h_ ≥ max




- 3.5, 1.5λ, _D_ log



χ = _h_ /λ _and_ υ = 4χ + 4 + 1/χ _. We may conclude, then, that_


log |Λ| ≥−( _C_ 0 + 0.06)(λ + _h_ ) [2] _a_ 1 _a_ 2,


_where_




1
2 +
2χ(χ + 1)




1
_a_ 1



3υ [2][√] _a_ 1 _a_ 2



2




- []



3 [+]



+ [1]

_a_ 2













.



_C_ 0 = λ [1][3]












+ [32]



√



2(1 + χ) [3][/][2]



 [1]




1 [4][λ]
9 [+] 3υ



We apply this lemma to |Λ3| where, in the notation of Lemma 3.1, we have


_D_ = 1, α1 = _b_, α2 = _a_, _b_ 1 = _y_ 3, _b_ 2 = _x_ 3


and, since we assume _b_ ≥ 2 and _a_ ≥ 6, may take


_a_ 1 = (ρ + 1) log _b_, _a_ 2 = (ρ + 1) log _a_ .


Choosing ρ = 4.74, it follows that _a_ 1 _a_ 2 ≥ max{20, 4λ [2] }. Let



_h_ = max




- 9.365, log _x_ 3
log _b_




- + 0.788 .



That this is a valid choice for _h_ follows from the inequality

log _x_ 3 _b_ [>] log _y_ 3 _a_ [.]


We will treat the two possible choices for _h_ in turn. Suppose first that



_h_ = log




_x_ 3
log _b_




+ 0.788



whereby we have


_x_ 3
(3.4) log _b_ [>][ 5308][.]


If _b_ = 2, from Proposition 2.1, we may assume that _a_ ≥ 15, while, for _b_ ≥ 3,
we may suppose that _a_ ≥ 6. It follows that _a_ 11 [+] _a_ [1] 2 [and] _a_ 11 _a_ 2 [are] [both] [maximal] [for]

( _a_, _b_ ) = (15, 2) and hence, in Lemma 3.1, we have _C_ 0 < 0.615. Applying this lemma,
we conclude that




     
log |Λ3| > −22.24 log




_x_ 3
log _b_




+ 2.345



�2
log _a_ log _b_ .


904 Michael A. Bennett


Combining this with (3.2), we find, since _a_ ≥ 6, that




_x_ 3
log _b_




+ 2.345



�2
.



_x_ 3 log _c_

[log(36][/][35)]
log _b_ [<] log _a_ log _b_ [+] log _a_ log _b_ [+ 22][.][24]





log



Since ( _x_ 1, _y_ 1) is a solution to equation (1.1), it follows that _c_ < _a_ _[x]_ [1] and so, in conjunction with log _a_ log _b_ ≥ log 2 log 15, we have



�2
.



_x_ 3 − _x_ 1

< 0.01 + 22.24
log _b_




- 
_x_ 3

log

log _b_




+ 2.345



From (1.1), we obtain


(3.5) _a_ _[x][i]_ [+1][−] _[x][i]_ ≡ 1 (mod _b_ _[y][i]_ ) and _b_ _[y][i]_ [+1][−] _[y][i]_ ≡ 1 (mod _a_ _[x][i]_ )



and, consequently,



_a_ _[x]_ [3][−] _[x]_ [2] - _b_ _[y]_ [2] - _b_ _[y]_ [1] _a_ _[x]_ [1] .



It follows that _x_ 3 − _x_ 1 - _x_ 1 and so

           
_x_ 3
log _b_ [<][ 0][.][02 + 44][.][48] log


contradicting (3.4).




_x_ 3
log _b_




+ 2.345



�2
,



We therefore have that _h_ = 9.365, whereby


_x_ 3
(3.6) log _b_ [<][ 5309][.]


Since (3.2) and (3.3) yield




  - _a_ _[x]_ [2][−] _[x]_ [1]  - 1,
_c_



_x_ 3

[1]
log _b_ [>] Λ2




- _[b][y]_ [2]




_[y]_ [2] [−] _[a][x]_ [1]

 - _[a][x]_ [2]
_c_ _c_



where the last two inequalities follow from _a_ _[x]_ [2] - _a_ _[x]_ [1] < _b_ _[y]_ [2] < _a_ _[x]_ [2] and _a_ _[x]_ [1] - _c_, we may
thus conclude that

_a_ _[x]_ [2][−] _[x]_ [1] ≤ 5309.


Since _a_ ≥ 6 and (via Proposition 2.1) ω( _a_ ) ≥ 2 ( _i.e._, _a_ possesses at least two distinct
prime factors), we are left to consider



(3.7)



_x_ 2 − _x_ 1 = 1 6 ≤ _a_ ≤ 5308
_x_ 2 − _x_ 1 = 2 6 ≤ _a_ ≤ 72
_x_ 2 − _x_ 1 = 3 6 ≤ _a_ ≤ 15
_x_ 2 − _x_ 1 = 4 _a_ = 6.



To deal with the remaining cases, we first note that, from (3.2), we have



log _b_
����
log _a_ [−] _[x]_ _y_ _[i]_ _i_



log _b_ _c_

(3.8) <

���� ����
log _a_ [−] _[x]_ _y_ _[i]_ _i_ _yib_ _[y][i]_ log _a_ [.]



_yi_


_On Some Exponential Equations of S. S. Pillai_ 905



We may thus conclude that _[x][i]_



pansion to [log] log _[ b]_ _a_ [, provided]



_y_ _[i]_ _i_ [is] [a] [convergent in] [the] [simple] [continued fraction] [ex-]



_c_ 1
_yib_ _[y][i]_ log _a_ [<] 2 _yi_ [2]



_i.e._, if


In particular, since (3.5) yields


we have



_b_ _[y][i]_ log _a_

_cyi_




- 2.



_b_ _[y][i]_ [+1][−] _[y][i]_ - _a_ _[x][i]_ - _b_ _[y][i]_,



_b_ _[y]_ [3] log _a_

_cy_ 3




- _[b][y]_ [3][−] _[y]_ [2][+] _[y]_ [1]

_y_ 3



1
2 _[y]_ [3][+][ 1] 2 [+] _[y]_ [1]

log _a_ ≥ _[b]_

_y_ 3



log _a_ - 2,



where the last inequality follows from _yi_ +1 ≥ 2 _yi_ + 1 (whereby _y_ 3 ≥ 7) and _b_ ≥ 2.
Thus _[x]_ _y_ [3] 3 [is a convergent in the simple continued fraction expansion to] log [log] _a_ _[ b]_ [.] [On the]

other hand, if _pr_ / _qr_ is the _r_ -th such convergent, then



log _b_
����
log _a_ [−] _q_ _[p]_ _r_ _[r]_



1

 ����
( _ar_ +1 + 2) _q_ [2] _r_



where _ar_ +1 is the ( _r_ + 1)-st partial quotient to [log] log _[ b]_ _a_



where _ar_ +1 is the ( _r_ + 1)-st partial quotient to log _a_ [(see] _[ e.g.]_ [[Kh]).] [It follows, then, if]

_x_ 3

_[p][r]_
_y_ 3 [=] _qr_ [, that]




_[r]_

_qr_ [, that]



_ar_ +1 - _[b][y]_ [3][ log] _[ a]_



1
2 _[y]_ [3][+][ 1] 2 [+] _[y]_ [1]



_y_ 3



(3.9) _ar_ +1 - - 2 > log _a_ - 2.



_cy_ 3




- 2 > _[b]_



For each 1 ≤ _x_ 2 − _x_ 1 ≤ 4 and each _a_ in the ranges given in (3.7) we compute, for
each _b_ dividing _a_ _[x]_ [2][−] _[x]_ [1] - 1, the initial terms in the infinite simple continued fraction
expansion to [log] log _[ b]_ _a_ [.] [To carry out this calculation,] [we utilize Maple V and find, in all]

cases except ( _a_, _b_ ) = (3257, 148), (4551, 25) and (5261, 526), that the denominator
of the 19-th convergent to [log] log _[ b]_ _a_ [satisfies] _[q]_ [19] [≥] [5309 log] _[ a]_ [.] [Since] [3257 and] [5261] [are]

prime and 25 = 5 [2], these cases are excluded by hypothesis. It follows from


log _y_ 3 _a_ [<] log _x_ 3 _b_




_[x]_ [3] _[p][r]_

_y_ 3 [=] _qr_



and (3.6) that _y_ 3 < 5309 log _a_ and so we necessarily have _[x]_ [3]




_[r]_ [≤] [18.]

_qr_ [with 1][ ≤] _[r]_


906 Michael A. Bennett


The only _a_ and _b_ under consideration for which we find a partial quotient _ak_ with
_k_ ≤ 19 and _ak_ ≥ 100000 are given in the following table



(3.10)



_a_ _b_ _ak_
1029 257 _a_ 4 = 146318
1837 204 _a_ 16 = 1859087
2105 526 _a_ 14 = 149863
2179 33 _a_ 8 = 169118
2194 731 _a_ 4 = 251316
3741 5 _a_ 14 = 197241
4348 621 _a_ 15 = 132488.



On the other hand, (3.9) implies, since _b_ ≥ 2 (and _a_ ≥ 15 if _b_ = 2), that _ar_ +1    100000 provided _y_ 3 ≥ 38. It follows that _y_ 3 ≤ 37 in all cases (since a much stronger
result is a consequence of (3.9) for those ( _a_, _b_ ) listed in (3.10)). Since

log _y_ 3 _a_ [>] _[ a][x]_ [2][−] _[x]_ [1] [−] [1][,]


we have ( _a_ _[x]_ [2][−] _[x]_ [1]   - 1) log _a_ < 37, whereby 6 ≤ _a_ ≤ 14 and _x_ 2   - _x_ 1 = 1 (whence
( _a_, _b_ ) ∈{(6, 5), (10, 3), (14, 13)}). For these three cases, we find that _qk_ ≥ 5309 log _a_
with _k_ = 12, 9 and 9, respectively and the largest partial quotient under consideration
is _a_ 3 = 34 to [log 13] log 14 [. Together with (3.9), this contradicts]


_y_ 3 ≥ 2 _y_ 2 + 1 ≥ 4 _y_ 1 + 3 ≥ 7,


completing the proof of Theorem 1.1.


**4** **Effective Pillai**


One deficiency in the main theorem of Pillai [Pi2] is the ineffectivity stemming from
the application of Siegel’s Theorem. In this section, we will derive an effective (indeed, explicit) version, valid, additionally, for pairs ( _a_, _b_ ) which fail to be relatively
prime.

We will have use of the following result (see Ribenboim [Ri, (C6.5), pp. 276–278]
for a proof); to state it, we require some notation. If gcd( _a_, _b_ ) = 1, define _m_ ( _a_, _b_ )
and _n_ ( _a_, _b_ ) to be positive integers such that


_b_ _[n]_ [(] _[a]_ [,] _[b]_ [)] = 1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)]


with _l_ an integer, gcd( _l_, _a_ ) = 1, _m_ ( _a_, _b_ ) ≥ 2 and _n_ ( _a_, _b_ ) minimal. That such _m_ ( _a_, _b_ )
and _n_ ( _a_, _b_ ) exist follows from _e.g._ Ribenboim [Ri, (C6.5)]. We have


_**Lemma 4.1**_ _Suppose_ _that_ _a_ _and_ _b_ _are_ _relatively_ _prime_ _integers_ _with_ _a_, _b_ ≥ 2 _._ _If_
_N_, _M_ ≥ 2 _are positive integers with M_ ≥ _m_ ( _a_, _b_ ) _and b_ _[N]_ ≡ 1 (mod _a_ _[M]_ ) _, then N_ _is_
_divisible by n_ ( _a_, _b_ ) _a_ _[M]_ [−] _[m]_ [(] _[a]_ [,] _[b]_ [)] _._


_On Some Exponential Equations of S. S. Pillai_ 907


In essence, this follows from the well known fact that, if _x_ and _y_ are non-zero,
relatively prime integers and _n_     - 1, then



gcd




- _x_  - _y_, _[x][n]_ [ −] _[y][n]_ = gcd( _x_  - _y_, _n_ ).

_x_     - _y_



To apply this lemma, we require an upper bound for _m_ ( _a_, _b_ ).


_**Lemma 4.2**_ _If a_, _b_ ≥ 2 _are relatively prime integers, then_


_m_ ( _a_, _b_ ) < φ( _a_ [2] ) [log] _[ b]_

log 2 [,]


_where_ φ _denotes Euler’s totient function._



**Proof** We follow work of Pillai [Pi2, see the erratum on p. 215]. Let us begin by
writing



_a_ = _p_ [α][1]




[α] 1 [1] _[p]_ 2 [α][2] [· · ·] _[ p]_ _r_ [α] _[r]_ [,]



where _p_ 1, . . ., _pr_ are distinct primes and α _i_ ∈ N, and choosing _t_ 1 ∈ N minimal such
that

_b_ _[t]_ [1] ≡ 1 (mod _a_ [2] ).



We thus have



_b_ _[t]_ [1] = 1 + _M_ 1 _p_ [β] 1 [1] _[p]_ 2 [β][2] [· · ·] _[ p]_ _r_ [β] _[r]_ _[a][s]_ [1]



where _s_ 1 ≥ 2, _M_ 1 ∈ N, gcd( _M_ 1, _a_ ) = 1 and β _i_ ≤ α _i_ - 1 for at least one value of
1 ≤ _i_ ≤ _r_ . If _r_ = 1 and _a_ ≥ 3, it follows that


_b_ _[t]_ [1] _[p]_ [α] 1 [1][−][β][1] = 1 + _M_ 2 _a_ _[s]_ [1][+1]


where gcd( _M_ 2, _a_ ) = 1, and so _m_ ( _a_, _b_ ) ≤ _s_ 1 + 1. By the definition of _t_ 1, we have
_t_ 1 ≤ φ( _a_ [2] ) and so, since _a_ _[s]_ [1] < _b_ _[t]_ [1],



_m_ ( _a_, _b_ ) < φ( _a_ [2] ) [log] _[ b]_




[log] _[ b]_

log _a_ [+ 1][ < φ][(] _[a]_ [2][)log] log 2 _[ b]_



log 2 [.]



On the other hand, if _a_ = 2, then necessarily β1 = 0 and so


_m_ ( _a_, _b_ ) = _s_ 1 < φ( _a_ [2] ) [log] _[ b]_

log 2 [.]


If _r_ ≥ 2, then arguing as in (C6.5) of Ribenboim [Ri, see pp. 275–276], if _k_ ∈ N is
minimal such that β _i_ < _k_ α _i_ for 1 ≤ _i_ ≤ _r_, we have


_m_ ( _a_, _b_ ) ≤ _s_ 1 + _k_ + 1.


Suppose, without loss of generality, that ( _k_ - 1)α1 ≤ β1 < _k_ α1, so that



_a_ _[s]_ [1] < ( _M_ 1 _p_ [β] 1 [1]




[β] 1 [1] _[p]_ 2 [β][2] [· · ·] _[ p]_ _r_ [β] _[r]_ [)][−][1] _[b][t]_ [1] [<] _[p]_ [−] 1 [(] _[k]_ [−][1)][α][1]




[−] 1 [(] _[k]_ [−][1)][α][1] _b_ _[t]_ [1] .


908 Michael A. Bennett



From _t_ 1 ≤ φ( _a_ [2] ), we have


whereby



_a_ _[s]_ [1] < _p_ [−] 1 [(] _[k]_ [−][1)][α][1] _b_ [φ][(] _[a]_ [2][)]



_s_ 1 log _a_ + ( _k_               - 1)α1 log _p_ 1 < φ( _a_ [2] ) log _b_ .


Since we assume that _r_ ≥ 2, we thus have _a_ ≥ 6, whence


_s_ 1 log 6 + ( _k_                - 1) log 2 < φ( _a_ [2] ) log _b_ .


Using that _s_ 1 ≥ 2, we conclude that


_m_ ( _a_, _b_ ) ≤ _s_ 1 + _k_ + 1 < φ( _a_ [2] ) [log] _[ b]_

log 2 [,]


as desired.


We will first prove Theorem 1.3 in the situation where δ( _a_, _b_ ) = 0. In this case,
something stronger is true.


_**Lemma 4.3**_ _If a,_ _b and c_ _are positive_ _integers with_ _a_, _b_ ≥ 2 _and_ δ( _a_, _b_ ) = 0 _,_ _then_
_equation (1.1) has at most a single solution in positive integers_ ( _x_, _y_ ) _._


**Proof** To prove this, note first that δ( _a_, _b_ ) = 0 implies gcd( _a_, _b_ ) - 1. If (1.1) has
two distinct positive solutions (say ( _x_ 1, _y_ 1) and ( _x_ 2, _y_ 2), with _x_ 2 - _x_ 1), then from


_a_ _[x]_ [2]            - _b_ _[y]_ [2] = _a_ _[x]_ [1]            - _b_ _[y]_ [1] = _c_            - 0,


if _p_ is a prime dividing gcd( _a_, _b_ ), with ord _p a_ = α and ord _p b_ = β, we have


(4.1) _x_ 1α = _y_ 1β


and, by (3.1),

_x_ 2α < _y_ 2β.


It follows that


(4.2) ord _p c_ = _x_ 2α.


Since we have assumed that δ( _a_, _b_ ) = 0, every prime dividing _a_ also divides gcd( _a_, _b_ )
and thus _a_ _[x]_ [2] divides _c_ = _a_ _[x]_ [1] - _b_ _[y]_ [1], contradicting _x_ 2 - _x_ 1.


If δ( _a_, _b_ ) > 0, Theorem 1.3 is a consequence of the following result.


_**Proposition 4.4**_ _If a, b and c are positive integers with a_, _b_ ≥ 2 _and_ δ( _a_, _b_ ) > 0 _, then_
_equation (1.1) has at most a single solution in positive integers_ ( _x_, _y_ ) _with_


_x_ ≥ _[m]_ [(] _[a]_ [0][,] _[ b]_ [) + 5] .

δ( _a_, _b_ )


_On Some Exponential Equations of S. S. Pillai_ 909


**Proof** The constant 5 on the right hand side of the above inequality may likely be
replaced by 0, with a certain amount of effort; we will not undertake this here. Since
δ( _a_, _b_ )    - 0, we have 2 ≤ _a_ 0 ≤ _a_ . Let us suppose that we have two solutions to (1.1)
in positive integers, say ( _x_ 1, _y_ 1) and ( _x_ 2, _y_ 2), with

_x_ 2                 - _x_ 1 = _[m]_ [(] δ _[a]_ ( [0] _a_ [,] _[ b]_, _b_ [) +] ) _[ k]_,


where _k_ ≥ 5. From the equation


_a_ _[x]_ [1] ( _a_ _[x]_ [2][−] _[x]_ [1]              - 1) = _b_ _[y]_ [1] ( _b_ _[y]_ [2][−] _[y]_ [1]              - 1),



it follows that



_b_ _[y]_ [2][−] _[y]_ [1] ≡ 1 (mod _a_ _[x]_ 0 [1] [)]



and so Lemma 4.1 implies that _a_ 0 _[x]_ [1][−] _[m]_ [(] _[a]_ [0][,] _[b]_ [)] divides _y_ 2 − _y_ 1. Thus



(4.3) _y_ 2 - _a_ 0 δ(0 _a_, _b_ ) - _m_ ( _a_ 0, _b_ ) = ( _a_ / _a_ 0) _[m]_ [(] _[a]_ [0][,] _[b]_ [)] _a_ _[k]_ ≥ _a_ [5] .



_y_ 2 - _a_



_m_ ( _a_ 0, _b_ )+ _k_



On the other hand, _c_ < _a_ _[x]_ [1], so


log _c_ < _x_ 1 log _a_ =




- _m_ ( _a_ 0, _b_ ) + _k_ log [2] _a_

log _a_ 0



.



The first inequality in (4.3) thus implies that



2 log _b_

  - [(] _[a]_ [/]   - _[a]_ [0][)] _[m]_ [(] _[a]_ [0][,] _[b]_ [)] _[a][k]_ [ log]   - _[ a]_ [0][ log] _[ b]_
log _c_ _m_ ( _a_ 0, _b_ ) + _k_ log [2] _a_



_a_ _[k]_ log _b_
≥ - _m_ ( _a_ 0, _b_ ) + _k_ log _a_ [.]



_y_ 2 log _b_




log [2] _a_



From Lemma 4.2, we have



_m_ ( _a_ 0, _b_ ) < [φ][(] _[a]_ 0 [2]




[2] 0 [) log] _[ b]_ < _[a]_ 0 [2]

log 2




[2] 0 [log] _[ b]_

≤ _[a]_ [2][ log] _[ b]_
log 2 log 2



log 2



and so



2 log _b_ _a_ _[k]_

  -   log _c_ _a_ [2] _k_
log 2 [+] log _b_



_y_ 2 log _b_




log _a_



(4.4) - - - - 73,

[2]



where the second inequality follows from _k_ ≥ 5, _a_ ≥ 6 and _b_ ≥ 2. We will use
(4.3) and (4.4) to deduce absolute upper bounds upon _a_ and _y_ 2, in conjunction with
Lemma 3.1.

Let us write

Λ2 = _x_ 2 log _a_            - _y_ 2 log _b_,


where, in the notation of Lemma 3.1, we have


_D_ = 1, α1 = _b_, α2 = _a_, _b_ 1 = _y_ 2, _b_ 2 = _x_ 2, _a_ 1 = (ρ + 1) log _b_, _a_ 2 = (ρ + 1) log _a_ .


910 Michael A. Bennett


Further, take ρ = 4.1 and



_h_ = max




- 9, log _x_ 2
log _b_




- + 0.9 .



As before, these are valid choices in Lemma 3.1. Suppose first that




  
_h_ = log _x_ 2

log _b_




+ 0.9,



whereby we have


_x_ 2
(4.5) log _b_ [>][ 3294][.]


By Proposition 2.1 and our assumption that _a_ ≥ 6, it follows that



1
_a_ 1



+ [1]

_a_ 2



1
and
_a_ 1 _a_ 2



are both maximal for ( _a_, _b_ ) = (6, 2) and hence, in Lemma 3.1, we have _C_ 0 < 0.87.
Applying this lemma, we conclude that




_x_ 2
log _b_




- �2
+ 2.4 log _a_ log _b_ .



log |Λ2| > −24.2





log



Combining this with (3.2), we find, since _a_ ≥ 6, that




_x_ 2
log _b_




+ 2.4




            -            -            - �2

(4.6) _x_ 2 [<] [log(6] _[c]_ [/][5)] [+ 24][.][2] log _x_ 2 + 2.4 .



_x_ 2

[log(6] _[c]_ [/][5)]
log _b_ [<] log _a_ log _b_



log _a_ log _b_ [+ 24][.][2]





log



Since



_x_ 2 _y_ 2

[73 log(] _[c]_ [)]
log _b_ [>] log _a_ [>] log _a_ log _b_ [,]



where the latter inequality follows from (4.4), (4.6) thus implies (with _a_ ≥ 6 and
_b_ ≥ 2) that




_x_ 2
log _b_




+ 2.4



�2



log _x_ 2 _b_ [<][ 0][.][2 + 24][.][6]





log



which contradicts (4.5). We therefore have

log _y_ 2 _a_ [<] log _x_ 2 _b_ [<][ 3295][.]


From inequality (4.3), it follows that


_a_ [5]

log _a_ [<][ 3295][.]


Since _a_ ≥ 6, this contradiction completes the proof of Proposition 4.4.


_On Some Exponential Equations of S. S. Pillai_ 911


We will now prove Theorem 1.3. As previously mentioned, the cases _a_ = 3 and
_a_ = 5 will be treated in Section 7. From Proposition 2.1, we therefore assume _a_ ≥ 6.
If δ( _a_, _b_ ) = 0, then the desired conclusion is immediate from Lemma 4.3. Let us
suppose that _a_, _b_ and _c_ are positive integers with _a_, _b_ ≥ 2, δ( _a_, _b_ )    - 0 and _c_ ≥
_b_ [2] _[a]_ [2][ log] _[ a]_, for which equation (1.1) possesses distinct positive solutions ( _x_ 1, _y_ 1) and
( _x_ 2, _y_ 2) (with _x_ 2     - _x_ 1). Since _a_ _[x]_ [1]     - _c_, we thus have _x_ 1     - 2 _a_ [2] log _b_ . On the other
hand, Lemma 4.2 gives



≤ _[a]_ [2][ log] _[ b]_

log 2



_m_ ( _a_ 0, _b_ )



( _a_ 0, _b_ )

_[m]_ [(] _[a]_ [0][,] _[ b]_ [) log] _[ a]_
δ( _a_, _b_ ) [=] log _a_ 0



0 [log] _[ b]_ [ log] _[ a]_

< _[a]_ [2]

log 2 log _a_ 0



log _a_ 0



and so



_x_ 1 − _[m]_ [(] _[a]_ [0][,] _[ b]_ [)]

δ( _a_, _b_ ) [>]




1
2 −
log 2




_a_ [2] log _b_ .



Since _a_ ≥ 6, _b_ ≥ 2 and _a_ 0 ≥ 2, this last quantity exceeds [5 log] log _a_ _[ a]_ 0 [, completing the proof]

of Theorem 1.3, in case _a_ is composite.

Let us now suppose that _a_ ≥ 7 is prime, _b_ ≥ 2 and _c_ ≥ _b_ _[a]_ . Since δ( _a_, _b_ )  - 0,
it follows that gcd( _a_, _b_ ) = 1. We begin by calculating _m_ ( _a_, _b_ ) more precisely in this
situation. Choose _n_ to be the smallest positive integer such that _b_ _[n]_ ≡ 1 (mod _a_ ) and
write _b_ _[n]_ = 1 + _ja_ . If gcd( _j_, _a_ ) = 1, then




     -     _a_

_b_ _[an]_ ≡ 1 + _ja_ [2] + _j_ [2] _a_ [2] (mod _a_ [3] ).

2



Since _a_ - 2 is prime, it follows that _b_ _[an]_ ≡ 1 + _ja_ [2] (mod _a_ [3] ), whence



gcd




- _an_
_b_  - 1
, _a_ = 1
_a_ [2]



and therefore _m_ ( _a_, _b_ ) = 2. If, on the other hand, gcd( _j_, _a_ ) - 1 (so that _a_ divides

_j_ ), then we can write _b_ _[n]_ = 1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)] . Since _n_ divides φ( _a_ ) = _a_ - 1 and, via
Proposition 2.1, we may assume that _n_ is odd, we have _n_ ≤ _[a]_ [−] 2 [1] and so



_a_ _[m]_ [(] _[a]_ [,] _[b]_ [)] < _b_ _[n]_ ≤ _b_



_a_ −1

2 .



It follows that




log _b_
2, _[a]_ [ −] [1]
2 log _a_




           -            log _b_

(4.7) _m_ ( _a_, _b_ ) < max 2, _[a]_ [ −] [1] .



_m_ ( _a_, _b_ ) < max



Now



_a_ - 1 log _b_

2 log _a_ [≥] [2]



for _a_ ≥ 7 prime, unless _b_ = 2 and 7 ≤ _a_ ≤ 17 or ( _a_, _b_ ) = (7, 3). From Proposition 2.1, if ( _a_, _b_ ) = (7, 2), since _a_ _[x]_ [1] - _c_ ≥ _b_ _[a]_, (4.7) implies that _x_ 1 - 2 _m_ ( _a_, _b_ ) and
thus Lemma 4.1 yields



_y_ 2 - _a_ _[x]_ [1][−] _[m]_ [(] _[a]_ [,] _[b]_ [)] ≥ _a_



_x_ 1+1

2 .


912 Michael A. Bennett


Applying the arguments immediately preceding and following (4.6), we obtain log _y_ 2 _a_ [<]
3295. If _a_ ≥ 47, this implies that _x_ 1 ≤ 4, contradicting _x_ 1     - 2 _m_ ( _a_, _b_ ) ≥ 4. Similarly,
we have _x_ 1 ≤ 9 (if _a_ = 7), _x_ 1 ≤ 7 (if 11 ≤ _a_ ≤ 13), _x_ 1 ≤ 6 (if 17 ≤ _a_ ≤ 19) and
_x_ 1 ≤ 5 (if 23 ≤ _a_ ≤ 43). Since _a_ _[x]_ [1]    - _c_ ≥ _b_ _[a]_, we derive the inequalities _b_ ≤ 12 (if
_a_ = 7), _b_ ≤ 4 (if _a_ = 11), _b_ ≤ 3 (if _a_ = 13), _b_ = 2 (if _a_ = 17 or 19) and a contradiction for larger values of _a_ . After applying Proposition 2.1, we are left to consider only
the pairs ( _a_, _b_ ) = (7, 11), (11, 3) and (13, 3). In each case, we have _m_ ( _a_, _b_ ) = 2 and
so the inequalities


_a_ _[x]_ [1][−] _[m]_ [(] _[a]_ [,] _[b]_ [)] < 3295 log _a_, _a_ _[x]_ [1]       - _c_ ≥ _b_ _[a]_ and _x_ 1 ≥ 2 _m_ ( _a_, _b_ ) + 1 = 5


lead to immediate contradictions. Finally, if we suppose that ( _a_, _b_ ) = (7, 2), then


(−1) _[y]_ [1] ≡ (−1) _[y]_ [2] (mod 3),


which implies that _y_ 1 ≡ _y_ 2 (mod 2), contradicting Proposition 2.1.


**5** **Generalizing Terai**


In [Te], Terai obtains a result which implies Conjecture 1.2 in case equation (1.1)
has the solution ( _x_, _y_ ) = (1, 1) and ( _a_, _b_, _c_ ) are relatively prime, positive integers
with _a_ ≥ 2 and _b_ ≥ 1697 _c_ . In this section, we will generalize this to include the
possibility that gcd( _a_, _b_ )     - 1 and eliminate any suppositions about the size of the
smallest solution ( _x_, _y_ ).

Suppose that _a_, _b_ and _c_ are positive integers, with _a_, _b_ ≥ 2, for which we have two
positive solutions ( _x_ 1, _y_ 1) and ( _x_ 2, _y_ 2) to (1.1), with _x_ 1 < _x_ 2 and

_b_ _[y]_ [2]                - _b_ _[y]_ [1] ≥ 6000 _c_ [1][/δ][∗][(] _[a]_ [,] _[b]_ [)],



where



δ [∗] ( _a_, _b_ ) = max{δ( _a_, _b_ ), 1 − δ( _a_, _b_ )}.



Let us define, as in Section 1, _a_ 0 and _b_ 0 to be the largest positive integral divisors of
_a_ and _b_, respectively, relatively prime to _b_ and _a_, respectively. From (4.2) and the
arguments preceding it, we have that ( _a_ / _a_ 0) _[x]_ [2] divides _c_ and so


_c_ ≥ _a_ [(1][−][δ][(] _[a]_ [,] _[b]_ [))] _[x]_ [2] .


Since


(5.1) _a_ _[x]_ [1] - _b_ _[y]_ [1] - 6000 _c_ [1][/δ][∗][(] _[a]_ [,] _[b]_ [)],



it follows that



_x_ 1 



- 1 − δ( _a_, _b_ )

δ [∗] ( _a_, _b_ ) _x_ 2.



From _x_ 2 - _x_ 1 and the definition of δ [∗] ( _a_, _b_ ), we thus have δ( _a_, _b_ ) - 1/2 and so
δ [∗] ( _a_, _b_ ) = δ( _a_, _b_ ). From (4.1),


( _a_ / _a_ 0) _[x]_ [1] = ( _b_ / _b_ 0) _[y]_ [1]


_On Some Exponential Equations of S. S. Pillai_ 913


and so _b_ _[y]_ [1]    - 6000 _c_, _a_ _[x]_ [1] = _b_ _[y]_ [1] + _c_ and _a_ _[x]_ [2][−] _[x]_ [1] ≡ 1 (mod _b_ 0 _[y]_ [1][) together imply that]

_a_ _[x]_ [2][−] _[x]_ [1]             - _b_ 0 _[y]_ [1] [>] [6000] 0 [=] [6000]

6001 _[a][x]_ [1] 6001 _[a]_ [δ][(] _[a]_ [,] _[b]_ [)] _[x]_ [1][.]


We may therefore conclude that



(5.2) _x_ 2 - 1 + δ( _a_, _b_ ) _x_ 1 − .
log _a_



_x_ 2 



- 1 + δ( _a_, _b_ ) _x_ 1 − [log(6001][/][6000)]



Since δ( _a_, _b_ )  - 1/2, _a_ and _b_ are necessarily multiplicatively independent and we
may again apply Lemma 3.1 to Λ2 = _x_ 2 log _a_ - _y_ 2 log _b_, where we take


_D_ = 1, α1 = _b_, α2 = _a_, _b_ 1 = _y_ 2, _b_ 2 = _x_ 2, _a_ 1 = (ρ + 1) log _b_, _a_ 2 = (ρ + 1) log _a_ .


Choosing ρ = 4.7 and




   -   
_h_ = max 9.45, log _x_ 2

log _b_




+ 0.79




.



we argue as in Section 3 (with _a_ [1] 1 [+] _a_ [1] 2 [and] _a_ 11 _a_ 2 [maximal for (] _[a]_ [,] _[ b]_ [)] [=] [(6][,][ 2), whence]

_C_ 0 < 0.65). Our conclusion is that, if



we argue as in Section 3 (with [1]




[1] [1]

_a_ 1 [+] _a_



_h_ = log




_x_ 2
log _b_




+ 0.79,



whence


_x_ 2
(5.3) log _b_ [>][ 5767][,]



we have


From (5.1),



_c_ < 6000 [δ][(] _[a]_ [,] _[b]_ [)] _a_ [δ][(] _[a]_ [,] _[b]_ [)] _[x]_ [1]




_x_ 2
log _b_




+ 2.4



�2
.



_x_ 2

[log(6] _[c]_ [/][5)]
log _b_ [<] log _a_ log _b_ [+ 23][.][1]





log



and so, combining this with (5.2) and using that δ( _a_, _b_ ) > 1/2, we find that

log _x_ 2 _b_ [−] log [log(6] _a_ log _[c]_ [/][5)] _b_ [>] 1 + δ1( _a_, _b_ ) log _x_ 2 _b_ [,]



whereby




_x_ 2
log _b_




+ 2.4



�2
.



log _x_ 2 _b_ [<][ 23][.][1]




- - [�]
1 + δ( _a_, _b_ ) log



Since δ( _a_, _b_ ) ≤ 1, this contradicts (5.3). It follows that




 _x_ 2

log

log _b_




+ 0.79 < 9.45,


914 Michael A. Bennett


or
log _x_ 2 _b_ [<][ 5768][.]


On the other hand, (3.2) and (3.3) imply that



_x_ 2

[1]
log _b_ [>] Λ1




- _[b][y]_ [1] - 6000,

_c_



which yields the desired contradiction.


**6** **Small Values of** _c_


In this section, we will prove Conjecture 1.2 for all 1 ≤ _c_ ≤ 100, including cases with
gcd( _a_, _b_ ) > 1. Our proof will, in contrast to those of Leveque [Lev] and Cassels [Ca]
for _c_ = 1, rely upon lower bounds for linear forms in logarithms. It does not appear
to be a routine matter to extend their arguments to larger values of _c_ .

Suppose first that gcd( _a_, _b_ ) = 1 and that we have two positive solutions ( _x_ 1, _y_ 1)
and ( _x_ 2, _y_ 2) to (1.1), with _x_ 1 < _x_ 2 and _y_ 1 < _y_ 2. Once again, applying Lemma 3.1 to


Λ2 = _x_ 2 log _a_               - _y_ 2 log _b_,


we may choose ρ = 5.11 and



_h_ = max




- - 8.56, log _x_ 2 + 0.773
log _b_




.



If we have


then



_h_ = log




_x_ 2
log _b_




+ 0.773,



_x_ 2
(6.1) log _b_ [>][ 2409]



and thus, since [1]



and thus, since _a_ [1] 1 [+] _a_ [1] 2 [and] _a_ 11 _a_ 2 [are maximal for (] _[a]_ [,] _[ b]_ [)][ =][ (7][,][ 2),] _[ C]_ [0] [<][ 0][.][556. Applying]

Lemma 3.1, we conclude that




[1] [1]

_a_ 1 [+] _a_




- _x_ 2 + 2.405
log _b_



�2
log _a_ log _b_ .



log |Λ2| > −22.997





log



Combining this with (3.2), we find, since _a_ ≥ 6, that



�2
.



_x_ 2

[log(6] _[c]_ [/][5)]
log _b_ [<] log _a_ log _b_ [+ 22][.][997]




- 
_x_ 2

log

log _b_




+ 2.405



From 1 ≤ _c_ ≤ 100 and log _a_ log _b_ ≥ log 7 log 2, we thus have



�2
,



log _x_ 2 _b_ [<][ 3][.][715 + 22][.][997]




- 
_x_ 2

log

log _b_




+ 2.405


_On Some Exponential Equations of S. S. Pillai_ 915


contradicting (6.1). It follows that

(6.2) _bc_ _[y]_ [1] < log _x_ 2 _b_ [<][ 2410][.]


For each value of 1 ≤ _c_ ≤ 100, this provides an upper bound upon _b_ _[y]_ [1] and, via
_a_ _[x]_ [1] = _b_ _[y]_ [1] + _c_, upon _a_ _[x]_ [1] . To complete the proof of Theorem 1.5 for relatively prime _a_
and _b_, we will argue as in Section 3. Let us first suppose that



_b_ _[y]_ [2] log _a_

_cy_ 2




- 2,




_[x]_ _y_ [2] 2 [is] [a] [convergent] [in] [the] [simple] [continued] [fraction] [expansion] [to] [log] log _[ b]_ _a_



so that _[x]_ [2]



so that _y_ [2] 2 [is] [a] [convergent] [in] [the] [simple] [continued] [fraction] [expansion] [to] log _a_ [,] [say]

_x_ 2
_y_ 2 [=] _q_ _[p]_ _r_ _[r]_ [. In fact, we must have] _[ x]_ [2] [=] _[p][r]_ [and] _[ y]_ [2] [=] _[ q][r]_ [. If not, then gcd(] _[x]_ [2][,] _[ y]_ [2][)][ =] _[ d]_ [ >][ 1]



_xy_ 22 [=] _qr_ _[r]_ [. In fact, we must have] _[ x]_ [2] [=] _[p][r]_ [and] _[ y]_ [2] [=] _[ q][r]_ [. If not, then gcd(] _[x]_ [2][,] _[ y]_ [2][)][ =] _[ d]_ [ >][ 1]

and so, writing _x_ 2 = _dx_ and _y_ 2 = _dy_,




   - _d_ −1

_a_ _[x]_ [2] - _b_ _[y]_ [2] = ( _a_ _[x]_ - _b_ _[y]_ ) ·


_i_ =0



_a_ _[ix]_ _b_ [(] _[d]_ [−] _[i]_ [−][1)] _[y]_ = _c_ .



It follows that


     - _d_ −1

(6.3) _a_ _[ix]_ _b_ [(] _[d]_ [−] _[i]_ [−][1)] _[y]_ ≤ _c_ .


_i_ =0


If _x_ 1 = 1, this is an immediate contradiction, since _a_ - _a_ - _b_ _[y]_ [1] = _c_ . Similarly, if
_x_ 1 = 2, we have _x_ 2 ≥ 3 and so _a_ [(] _[d]_ [−][1)] _[x]_ - _a_ [2] - _b_ _[y]_ [1] . We may thus assume that _x_ 1 ≥ 3
(so that _x_ 2 ≥ 4). If _d_ = 2 and _x_ 2 = 4, we have _y_ 2 ≥ 6, whereby inequality (6.3)
implies that _a_ [2] + _b_ [3] ≤ _c_ ≤ 100. Since we assume that _a_ and _b_ are not perfect
powers, with gcd( _a_, _b_ ) = 1, Proposition 2.1 implies ( _a_, _b_ ) = (7, 2), contradicting
0 < _a_ [4] - _b_ _[y]_ [2] ≤ 100. If _d_ = 2 and _x_ 2 ≥ 6, then _y_ 2 ≥ 4 and so _a_ [3] + _b_ [2] ≤ 100,
contradicting _a_ ≥ 6. Finally, if _d_ ≥ 3 and _x_ 2 ≥ 4, then ( _d_ - 1) _x_ ≥ 3 and so _a_ [3] < 100,
again contradicting _a_ ≥ 6.

We thus have



_ar_ +1 - _[b][y]_ [2][ log] _[ a]_




- 2 = _[b][q][r]_ [ log] _[ a]_



_cqr_



(6.4) _ar_ +1 - - 2 = - 2.



_cy_ 2



For each pair ( _a_, _b_ ) under consideration, we compute the initial terms in the continued fraction expansions to [log] log _[ b]_ _a_ [via Maple V and check to see if there exists a conver-]

gent _pr_ / _qr_ with _pr_ < 2410 log _b_, _pr_ ≥ 2, _qr_ ≥ 3 and related partial quotient _ar_ +1
satisfying (6.4). This is a relatively substantial calculation, as there are roughly seven
million pairs ( _a_, _b_ ) to treat. We find that the numerators _pr_ satisfy _p_ 16 - 2410 log _b_,
with precisely three exceptions corresponding to ( _a_, _b_ ) = (98, 17), (108, 53) and
(165, 91). In the first of these, we have _p_ 18 - 2410 log _b_, while in the second and
third, we have _p_ 17 - 2410 log _b_ . The largest partial quotient we encounter, associated with a convergent for which _pr_ < 2410 log _b_, is _a_ 8 = 15741332, corresponding


916 Michael A. Bennett


to ( _a_, _b_ ) = (1968, 1937) (this contradicts (6.4), however). In fact, the only ( _a_, _b_ ) not
excluded by Proposition 2.1 for which we find convergents and partial quotients satisfying all the desired properties have either ( _pr_, _qr_ ) = (2, 3) or are as given in the
following table:



(6.5)



_a_ _b_ _r_ _ar_ _pr_ _qr_ _c_
23 2 4 10 2 9 15, 17, 19, 21
45 2 3 30 2 11 29, 37, 41, 43
91 2 4 31 2 13 87, 89
13 3 4 79 3 7 10, 88
47 3 4 54 2 7 22, 38, 44
421 3 4 1034 2 11 94
56 5 4 228 2 5 11, 31, 51
130 7 4 175 2 5 93
6 11 3 21 4 3 95
3 13 3 79 7 3 14, 68, 74.



Since a theorem of Mordell [Mo] ensures that the Diophantine equation


_a_               - _b_ = _a_ [2]               - _b_ [3]


has precisely the solutions


( _a_, _b_ ) ∈{(−14, 6), (−2, 2), (0, −1),(0, 0), (0, 1), (1, −1), (1, 0),


(1, 1), (3, 2), (15, 6)},


we may restrict attention to ( _a_, _b_, _c_ ) in (6.5). It is easily checked that amongst these,
there exist positive integers _x_ 1 < _pr_ and _y_ 1 < _qr_ with


_a_ _[p][r]_             - _b_ _[q][r]_ = _a_ _[x]_ [1]             - _b_ _[y]_ [1]             - 0


only for ( _a_, _b_, _c_ ) = (91, 2, 89) and (13, 3, 10).

Next suppose that



_b_ _[y]_ [2] log _a_



(6.6) ≤ 2.



_cy_ 2



Since _a_ ≥ 6, _y_ 2 ≥ 3 and 1 ≤ _c_ ≤ 100, we thus have 2 ≤ _b_ ≤ 7. More precisely, if
_b_ = 7, it follows that _y_ 2 = 3 and _y_ 1 = 1, whereby _a_ _[x]_ [1] divides 48. This implies that
_c_ ≤ 41, contradicting (6.6). Similarly, if _b_ = 6, _y_ 2 = 3, _y_ 1 = 1, 35 is divisible by _a_ _[x]_ [1]
and so _c_ ≤ 29, again contrary to (6.6). If _b_ = 5, _y_ 1 = 1, _y_ 2 = 3 or 4 and _a_ _[x]_ [1] divides 24
or 124, respectively. We thus have _a_ _[x]_ [1] ∈{6, 12, 24} if _y_ 2 = 3 or _a_ _[x]_ [1] ∈{31, 62, 124},
if _y_ 2 = 4, in each case contradicting (6.6). If _b_ = 3, then Proposition 2.1 implies that
we may assume _a_ ≥ 10, so (6.6) and _c_ ≤ 100 yield _y_ 2 ≤ 5, whence _a_ _[x]_ [1] divides 8 (if
( _y_ 1, _y_ 2) = (1, 3)), 26 (if ( _y_ 1, _y_ 2) = (1, 4) or (2, 5)) or 80 (if ( _y_ 1, _y_ 2) = (1, 5)). The
first of these is excluded by Proposition 2.1, the second and third by inequality (6.6).


_On Some Exponential Equations of S. S. Pillai_ 917


If _b_ = 2, _a_ ≥ 7 and so _y_ 2 ≤ 10. It follows that _a_ _[x]_ [1] divides 2 _[y]_ [2][−] _[y]_ [1]      - 1, where
2 ≤ _y_ 2 − _y_ 1 ≤ 9. From _a_ ≥ 6 and


_a_ [2] ≤ _a_ _[x]_ [2] ≤ 2 _[y]_ [2] + 100 ≤ 1124,


whereby _a_ ≤ 33, we have that _a_ _[x]_ [1] is equal to one of 7 (with _y_ 2 − _y_ 1 ∈{3, 6, 9}), 15
( _y_ 2     - _y_ 1 ∈{4, 8}), 17 ( _y_ 2     - _y_ 1 = 8), 21 ( _y_ 2     - _y_ 1 = 6) or 31 ( _y_ 2     - _y_ 1 = 5). The
cases _a_ _[x]_ [1] = 17 and 21 immediately contradict (6.6). If _a_ _[x]_ [1] = 7 then (6.6) implies
( _y_ 1, _y_ 2) = (1, 4) so that 7 _[x]_ [2] = 21. Similarly, _a_ _[x]_ [1] = 15 leads to 15 _[x]_ [2] = 45 and _a_ _[x]_ [1] = 31
implies 31 _[x]_ [2] = 93. These contradictions complete the proof of Theorem 1.5 for pairs
( _a_, _b_ ) with gcd( _a_, _b_ ) = 1.

Finally, we turn our attention to triples ( _a_, _b_, _c_ ) with gcd( _a_, _b_ )      - 1 and 1 ≤ _c_ ≤
100. If the equation at hand has two positive solutions, then, from


_a_ _[x]_ [1] ( _a_ _[x]_ [2][−] _[x]_ [1]              - 1) = _b_ _[y]_ [1] ( _b_ _[y]_ [2][−] _[y]_ [1]              - 1),


if ord _p a_ = α and ord _p b_ = β, equations (4.1) and (4.2) are necessarily satisfied. For
fixed _c_, this yields bounds upon α and _x_ 2, and hence upon _x_ 1, _y_ 1 and β. Since


(6.7) _y_ 2β ≥ _x_ 2α + 1,


the equation


_x_ 2
(6.8) ( _b_ _[y]_ [1] + _c_ ) _x_ 1     - _b_ _[y]_ [2] = _c_


provides explicit bounds upon _b_ and, via _a_ _[x]_ [1] = _b_ _[y]_ [1] + _c_, upon _a_ .

By way of example, we will give our arguments in detail for _c_ = 4, 8 and 9, noting
that we need not consider squarefree values of _c_ . If _c_ = 4, then gcd( _a_, _b_ ) > 1 implies
gcd( _a_, _b_ ) = 2 and so, from (4.2), _x_ 2 = 2 and α = 1. Equation (4.1) thus implies that
_x_ 1 = _y_ 1 = β = 1 and so, from (6.7) and (6.8),


( _b_ + 4) [2]                       - _b_ [3] ≥ 4.


This implies that _b_ ≤ 3. Since 2 divides _b_, it follows that _b_ = 2. We thus have
2 _[y]_ [2] = 32 and so _y_ 2 = 5, corresponding to 6 − 2 = 6 [2]    - 2 [5] = 4.
If _c_ = 8, we have, if gcd( _a_, _b_ ) > 1, that gcd( _a_, _b_ ) = 2, _x_ 2α = 3 (so that _x_ 2 = 3 and
α = 1) and _x_ 1 ∈{1, 2}. In the first case (where we have _y_ 1 = β = 1), we are led to


( _b_ + 8) [3]                       - _b_ [4] ≥ 8,


whereby _b_ ≤ 7. Since ord2 _b_ = β = 1, in this situation, we thus have _b_ = 2 or _b_ = 6,
whence 2 _[y]_ [2] = 992 or 6 _[y]_ [2] = 2736, both contradictions. If, instead, _x_ 1 = 2, then (4.1)
implies that _y_ 1β = 2. In case _y_ 1 = 1, we have, from _y_ 2 ≥ 2 _y_ 1 + 1,


( _b_ + 8) [3][/][2]                      - _b_ [3] ≥ 8,


918 Michael A. Bennett


and so _b_ ≤ 3, contradicting β = 2. If _y_ 1 = 2, _y_ 2 ≥ 5 and


( _b_ [2] + 8) [3][/][2]                      - _b_ [5] ≥ 8,


whence _b_ ≤ 2 (so that _b_ = 2). Since 12 is not a square, we conclude that equation (1.1) has at most one positive solution ( _x_, _y_ ) provided _c_ = 8 and gcd( _a_, _b_ ) > 1.

Similarly, if we consider _c_ = 9 with gcd( _a_, _b_ )      - 1, then necessarily _x_ 1 = _y_ 1 =
α = β = 1 and _x_ 2 = 2, so that


( _b_ + 9) [2]                       - _b_ [3] ≥ 9.


This implies that _b_ ≤ 6. Since 3 divides _b_, we are thus left with the cases _b_ = 3 and
_b_ = 6. In the former, (6.8) yields 3 _[y]_ [2] = 135, a contradiction, while the latter leads
to 6 _[y]_ [2] = 216; _i.e._, to the known example 15 − 6 = 15 [2]     - 6 [3] = 9. Arguing similarly
for the remaining 36 non-squarefree values of _c_ ≤ 100, we find no other additional
triples ( _a_, _b_, _c_ ) for which (1.1) has two positive solutions and gcd( _a_, _b_ )     - 1. This
completes the proof of Theorem 1.5.


**7** **Prime Values of** _a_


In the previous section, we studied the problem of deducing Conjecture 1.2 for fixed
values of _c_ . Essentially, we used the fact that Theorem 1.4 enables one to bound _a_ and
_b_ explicitly in terms of _c_ . If instead, we suppose that _a_ is fixed (where _c_ is positive),
we cannot usually obtain such bounds upon _c_, solely in terms of _a_ . In the special case
where _a_ = 2, however, Conjecture 1.2 is a consequence of Proposition 2.1. We will
now extend this to include all primes of the form _a_ = 2 _[n]_ +1, for _n_ ∈ N. Unfortunately,
this is, in all likelihood, just the set


_a_ ∈{3, 5, 17, 257, 65537}


( _i.e._, the known Fermat primes). From Proposition 2.1, if _a_ is prime and _s_ is the
smallest positive integer such that _b_ _[s]_ ≡ 1 (mod _a_ ), then Conjecture 1.2 obtains provided _s_ is even. Theorem 1.6 will therefore follow from showing that a like conclusion
is valid for _s_ = 1. We suppose, then, that _a_ ≥ 3 is prime and _b_ ≡ 1 (mod _a_ ). Further, assume, as usual, that we have distinct positive solutions ( _x_ 1, _y_ 1) and ( _x_ 2, _y_ 2) to
(1.1), with _x_ 2     - _x_ 1. From Section 4, either _b_ = 1 + _ja_ with gcd( _j_, _a_ ) = 1 (whereby
_n_ ( _a_, _b_ ) = _a_ and _m_ ( _a_, _b_ ) = 2) or _b_ = 1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)] for some positive integer _l_ with
gcd( _l_, _a_ ) = 1. In the first case, _a_ _[x]_ [1]    - _b_ _[y]_ [1] ≥ _b_    - _a_ and so _x_ 1 ≥ 2. Lemma 4.1 thus
implies that _a_ _[x]_ [1][−][1] divides _y_ 2     - _y_ 1. In the second, since _a_ _[x]_ [1]     - _b_     - _a_ _[m]_ [(] _[a]_ [,] _[b]_ [)], we have
_x_ 1 ≥ _m_ ( _a_, _b_ ) + 1 and _y_ 2 − _y_ 1 divisible by _a_ _[x]_ [1][−] _[m]_ [(] _[a]_ [,] _[b]_ [)] .

Arguing as in previous sections, we find, if _x_ 2 ≥ 2410 log _b_, that




_ac_ /( _a_ - 1)




_x_ 2
log _b_




+ 2.405



(7.1) _x_ 2 [<] [log] - _ac_ /( _a_ - 1)� + 22.997 �log - _x_ 2 - + 2.405�2 .



_x_ 2

[log]
log _b_ [<]







+ 22.997
log _a_ log _b_





log



Since _c_ < _a_ _[x]_ [1],



log




_ac_ /( _a_ - 1)



_ac_ /( _a_ - 1)

< [log(3][/][2)]
log _a_ log _b_ log 3 log 7







(7.2) log log _ac a_ /( log _a_ - _b_ 1) < log 3 log 7 [log(3][/][2)] [+] log _x_ 1 _b_ [<][ 0][.][19 +] log _x_ 1 _b_ [.]


_On Some Exponential Equations of S. S. Pillai_ 919


Let us first suppose that _b_ = 1 + _ja_ with gcd( _j_, _a_ ) = 1 (so that we may write
_y_ 2    - _y_ 1 = _ta_ _[x]_ [1][−][1] for _t_ a positive integer and _x_ 1 ≥ 2). If _x_ 1 = 2, then _b_ ≥ 7, with
(7.1) and (7.2), contradicts _x_ 2 ≥ 2410 log _b_ and hence


(7.3) _y_ 2 _x_ 2 or _y_ 2 < 2410 log _a_ .
log _a_ [<] log _b_ [<][ 2410]


From _b_   - _a_, we have _y_ 1 = 1, 1 ≤ _j_ ≤ _a_   - 1 and, via Proposition 2.1, may assume
that _y_ 2 is even (so that _t_ is odd). It follows that _x_ 2 is odd, since otherwise, writing
_x_ 2 = 2 _x_ and _y_ 2 = 2 _y_,


_a_ [2]              - _b_ = _a_ [2] _[x]_              - _b_ [2] _[y]_ ≥ _a_ _[x]_ + _b_ _[y]_              - _a_ [2] .


We may thus restrict attention to those pairs ( _a_, _b_ ) for which the smallest positive
integer _s_ with _a_ _[s]_ ≡ 1 (mod _b_ ) is odd. In particular, this enables us to suppose that
1 < _j_ < _a_    - 1, since _a_ _[s]_ ≡ 1 (mod _a_ [2]    - _a_ + 1) implies _s_ ≡ 0 (mod 6), while _a_ _[s]_ ≡
1 (mod _a_ + 1) implies _s_ ≡ 0 (mod 2). Further, considering the equation


(7.4) _a_ [2]     - (1 + _ja_ ) = _a_ _[x]_ [2]     - (1 + _ja_ ) _[y]_ [2]


modulo 3 and modulo 8 implies that _a_ ≡ 2 (mod 3), _b_ ≡ 2 (mod 3) and either
_a_    - _j_ ≡ 1 (mod 8) or _j_ ≡−1 (mod 8). Similarly, working modulo _a_ [4], we find that


(1 + _ta_ )

(7.5) _t j_ [2] _a_ + 1 + _t j_ ≡ 0 (mod _a_ [2] ).
2


In particular, _a_ divides 1 + _t j_ and thus, since _j_ < _a_    - 1, it follows that _t_ ≥ 3.
Inequality (7.3) thus yields _ta_ < 2410 log _a_, whence 3 ≤ _a_ ≤ 7121. For each prime _a_
between 3 and 7121, we search, via Maple V, for integers _j_ and _t_ ( _i.e._, for quadruples
( _a_, _b_, _c_, _y_ 2)) which satisfy the above elementary constraints. We find none.

We argue similarly for larger values of _x_ 1, where we again deduce


(7.6) _a_ _[x]_ [1][−][1] < _y_ 2 < 2410 log _a_,


so that 3 ≤ _x_ 1 ≤ 8 and 3 ≤ _a_ ≤ 103. We search for quadruples ( _a_, _b_, _c_, _y_ 2) satisfying
_b_ = 1 + _ja_, _y_ 2 = _y_ 1 + _ta_ _[x]_ [1][−][1], _c_ = _a_ _[x]_ [1]    - _b_ _[y]_ [1] and, analogous to (7.5),


( _ta_ _[x]_ [1][−][1] + 2 _y_ 1 − 1)

_t j_ [2] _a_ + 1 + _t j_ ≡ 0 (mod _a_ [2] ).
2


Here, _j_ and _t_ are integers with gcd( _j_, _a_ ) = 1, _t_ odd and



1 ≤ _j_ ≤ _a_



_x_ 1− _y_ 1

_y_ 1, 1 ≤ _t_ < [2410 log] _[ a]_ .
_a_ _[x]_ [1][−][1]



For each of these quadruples, we obtain congruence conditions upon _x_ 2 such that
_a_ _[x]_ [2] = _b_ _[y]_ [2] + _c_, by considering the equation modulo _m_ for _m_ ∈{3, 4, 5, 7, 11, 13}. In
conjunction with the fact that _x_ 2 ≡ _x_ 1 (mod _s_ ) where _s_ is the smallest positive integer


920 Michael A. Bennett


such that _a_ _[s]_ ≡ 1 (mod _b_ ), these conditions lead to contradictions in all cases except
( _a_, _b_, _c_, _y_ 2) = (79, 243321, 249718, 6242). For this quadruple ( _a_, _b_, _c_, _y_ 2), we have
_b_ _[y]_ [2] + _c_ ̸ ≡ 0 (mod _a_ [6] ), and hence conclude as desired.

Now, let us turn our attention to those _b_ ≡ 1 (mod _a_ ) of the form _b_ = 1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)],
for _l_ ∈ N with gcd( _l_, _a_ ) = 1. As mentioned previously, we may write _x_ 1 = _m_ ( _a_, _b_ )+ _k_
and _y_ 2 − _y_ 1 = _ta_ _[k]_, where _k_ and _t_ are positive integers and _m_ ( _a_, _b_ ) < [log] log _[ b]_ _a_ [.] [Again, if]

_x_ 2 ≥ 2410 log _b_, we have (7.1) and, from (7.2),




_ac_ /( _a_ - 1)



log







(7.7) log log _ac a_ /( log _a_ - _b_ 1) < 0.19 + log _x_ 1 _b_ [<][ 0][.][19 +] log1 _a_ [+] log _k b_ [.]



Since _y_ 2 - _a_ _[k]_, _b_ - _a_ _[m]_ [(] _[a]_ [,] _[b]_ [)] and log _x_ 2 _b_ [>] log _y_ 2 _a_ [, we find that]


(7.8) _x_ 2 - _m_ ( _a_, _b_ ) _a_ _[k]_ .


Combining (7.1), (7.7) and (7.8), from _a_ ≥ 3, we find that _x_ 2 < 2410 log _b_, contrary
to our assumptions. It follows that necessarily _y_ 2 < 2410 log _a_ .

Consider now equation (1.1), or, in our case,


(7.9) _a_ _[m]_ [(] _[a]_ [,] _[b]_ [)+] _[k]_ - (1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)] ) _[y]_ [1] = _a_ _[x]_ [2] - (1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)] ) _[y]_ [2] .


Since (3.5) implies _a_ _[x]_ [2][−] _[x]_ [1] - _b_ _[y]_ [1], we have


_x_ 2          - ( _y_ 1 + 1) _m_ ( _a_, _b_ ) + _k_ ≥ 2 _m_ ( _a_, _b_ ) + _k_,


and so, expanding (7.9) by the binomial theorem, we find that




_y_ 1
_r_



��
_l_ _[r]_ _a_ _[rm]_ [(] _[a]_ [,] _[b]_ [)] ≡ 0 (mod _a_ [2] _[m]_ [(] _[a]_ [,] _[b]_ [)+] _[k]_ ).





 


_a_ _[m]_ [(] _[a]_ [,] _[b]_ [)+] _[k]_ +




- _y_ 2


_r_ =1



��
_y_ 2
_r_



Since _y_ 2 − _y_ 1 = _ta_ _[k]_, if α is the largest nonnegative integer such that _a_ [α] divides _r_ !, we

��       -       -       - [�]

find that _a_ [β] divides _y_ 2 - _y_ 1 _a_ _[rm]_ [(] _[a]_ [,] _[b]_ [)], for _r_ ≥ 3, where



��
_y_ 2
_r_





 



_y_ 1
_r_




- [�]
_a_ _[rm]_ [(] _[a]_ [,] _[b]_ [)], for _r_ ≥ 3, where



_r_
β ≥ _rm_ ( _a_, _b_ ) + _k_ - α > _rm_ ( _a_, _b_ ) + _k_ _a_                  - 1 [>][ 2] _[m]_ [(] _[a]_ [,] _[ b]_ [) +] _[ k]_ [.]



From _y_ 2
2


we conclude that





 



_y_ 1
2




= [(] _[y]_ [1][ +] _[ y]_ [2][ −] [1)] _ta_ _[k]_,

2



(7.10) 1 + _tl_ ≡ 0 (mod _a_ _[m]_ [(] _[a]_ [,] _[b]_ [)] ).


Further, _b_ = 1 + _la_ _[m]_ [(] _[a]_ [,] _[b]_ [)] < _a_ _[x]_ [1] = _a_ _[m]_ [(] _[a]_ [,] _[b]_ [)+] _[k]_, whereby _l_ < _a_ _[k]_ and so the above congruence implies the inequality _y_ 2 − _y_ 1 + 1 > _a_ _[m]_ [(] _[a]_ [,] _[b]_ [)] . We conclude, therefore, that


(7.11) _a_ [max][{] _[m]_ [(] _[a]_ [,] _[b]_ [)][,] _[k]_ [}] < _y_ 2 < 2410 log _a_,


_On Some Exponential Equations of S. S. Pillai_ 921


whence 3 ≤ _a_ ≤ 103, 1 ≤ _k_ ≤ 7 and 2 ≤ _m_ ( _a_, _b_ ) ≤ 7.

To eliminate the remaining possibilities, we begin by supposing that 23 ≤ _a_ ≤
103, whence, from (7.11), 1 ≤ _k_ ≤ 2, _m_ ( _a_, _b_ ) = 2, and necessarily _y_ 1 = 1. Again,
since we may assume that _y_ 2 is even, necessarily _x_ 2 is odd. There are precisely 69
triples ( _a_, _t_, _l_ ) for the primes _a_ under consideration with _t_ odd and satisfying (7.10)
and (7.11) (30 with _k_ = 1 and 39 with _k_ = 2). For the examples corresponding to
_k_ = 1, we deduce a contradiction to the parity of _x_ 2 by considering the equation _a_ _[x]_ [2] =
_b_ _[y]_ [2] + _c_ modulo one of 3, 4, 5 or 7, unless ( _a_, _b_, _c_, _y_ 2) = (59, 83545, 121834, 8556) or
(83, 385785, 186002, 10210), where a like contradiction is obtained modulo 13 and
11, respectively. For the examples with _k_ = 2, we have that the smallest _s_ ∈ N with
_a_ _[s]_ ≡ 1 (mod _b_ ) is even (again, contrary to the fact that _x_ 2 is odd) for all but the case
( _a_, _b_, _c_, _y_ 2) = (23, 25393, 254448, 5820), which leads to a contradiction modulo 3.




- We may thus suppose that 3� ≤ _a_ ≤ 19. It is easy to see that we have _y_ 1 = 1 unless
_a_, _m_ ( _a_, _b_ ), _k_ is in the set


{(3, 2, 3), (3, 3, 4), (5, 2, 3), (3, 2, 4), (3, 3, 5), (5, 2, 4), (3, 2, 5), (3, 2, 6), (3, 2, 7)}

                      -                      
in which case we can have _y_ 1 = 2 (or _y_ 1 = 3 if _a_, _m_ ( _a_, _b_ ), _k_ = (3, 2, 5)). Again,

we use (7.10) and (7.11) to reduce the set of possible quadruples to a manageable
level and then eliminate those remaining with local arguments (though we could
just as easily check to see if, in any case, _b_ _[y]_ [2] + _c_ is a perfect power). Considerations
modulo 3, 4, 5, 7, 8, 11 and 13 suffice to deal with all quadruples ( _a_, _b_, _c_, _y_ 2) other
than ( _a_, _b_, _c_, _y_ 2) = (5, 74376, 3749, 2626) and (17, 751401, 668456, 4914). For these
we obtain contradictions modulo 19 and 16, respectively. This completes the proof of
Theorem 1.6. Corollary 1.7 is now immediate upon noting, if _a_ = 2 _[k]_ +1 is prime with
_k_ ∈ N, that the desired result follows from Proposition 2.1, unless _b_ ≡ 1 (mod _a_ ). In
this latter case, we apply Theorem 1.6 to obtain the stated conclusion.



in which case we can have _y_ 1 = 2 (or _y_ 1 = 3 if




_a_, _m_ ( _a_, _b_ ), _k_



**8** **Concluding Remarks**


Arguments similar to those in this paper may be applied to sharpen results of Le [Le]
and Shorey [Sh] on the somewhat more general Diophantine equation


_ra_ _[x]_                     - _sb_ _[y]_ = _c_,


where _a_, _b_, _c_, _r_ and _s_ are given positive integers (again, with _a_, _b_ ≥ 2). It is also worth
noting that the finiteness of the list of exceptions to Conjecture 1.2 may be shown to
follow in somewhat nontrivial fashion from the _abc_ -conjecture of Masser-Oesterl´e.


**References**


[BS] F. Beukers and H. P. Schlickewei, _The equation x_ + _y_ = 1 _in finitely generated groups._ Acta Arith.
(2) **78** (1996), 189–199.

[Ca] J. W. S. Cassels, _On the equation a_ _[x]_     - _b_ _[y]_ = 1 _._ Amer. J. Math. **75** (1953), 159–162.

[Ch] E. Z. Chein, _Some remarks on the exponential diophantine equation._ Notices Amer. Math. Soc.
**26** (1979), A-426, A-427.

[FA] D. C. Fielder and C. O. Alford, _Observations from computer experiments on an integer equation._
In: Applications of Fibonacci numbers, Vol. 7 (Graz, 1996), Kluwer Acad. Publ., Dordrecht,
1998, 93–103.


922 Michael A. Bennett


[He] A. Herschfeld, _The equation_ 2 _[x]_     - 3 _[y]_ = _d._ Bull. Amer. Math. Soc. **42** (1936), 231–234.

[Kh] A. Y. Khinchin, _Continued Fractions._ 3rd edition, P. Noordhoff Ltd., Groningen, 1963.

[Le] M. Le, _A note on the diophantine equation ax_ _[m]_     - _by_ _[n]_ = _k._ Indag. Math. (N.S.) **3** (1992), 185–191.

[Lev] W. J. Leveque, _On the equation a_ _[x]_     - _b_ _[y]_ = 1 _._ Amer. J. Math. **74** (1952), 325–331.

[Mi] M. Mignotte, _A corollary to a theorem of Laurent-Mignotte-Nesterenko._ Acta Arith. **86** (1998),
101–111.

[Mi2], _Catalan’s equation just before 2000._ Preprint.

[MP] M. Mignotte and A. Peth˝o, _On the Diophantine equation x_ _[p]_    - _x_ = _y_ _[q]_    - _y._ Publ. Math.
**43** (1999), 207–216.

[Mo] L. J. Mordell, _On the integer solutions of y_ ( _y_ + 1) = _x_ ( _x_ + 1)( _x_ + 2) _._ Pacific J. Math. **13** (1963),
1347–1351.

[Pi1] S. S. Pillai, _On the inequality_ 0 < _a_ _[x]_     - _b_ _[y]_ ≤ _n._ J. Indian Math. Soc. **19** (1931), 1–11.

[Pi2], _On a_ _[x]_     - _b_ _[y]_ = _c._ J. Indian Math. Soc. (N.S.) **2** (1936), 119–122, and 215.

[Pi3], _On a_ _[X]_     - _b_ _[Y]_ = _b_ _[y]_ ± _a_ _[x]_ _._ J. Indian Math. Soc. (N.S.) **8** (1944), 10–13.

[Pi4], _On the equation_ 2 _[x]_     - 3 _[y]_ = 2 _[X]_ + 3 _[Y]_ _._ Bull. Calcutta Math. Soc. **37** (1945), 18–20.

[Pin] ´A. Pint´er, _On a diophantine problem of P. Erd˝os._ Arch. Math. **61** (1993), 64–67.

[Po] G. P´olya, _Zur Arithmetische Untersuchung der Polynome._ Math. Z. **1** (1918), 143–148.

[Ri] P. Ribenboim, _Catalan’s Conjecture._ Academic Press, London, 1994.

[Sc] R. Scott, _On the equations_ _p_ _[x]_     - _b_ _[y]_ = _c and a_ _[x]_ + _b_ _[y]_ = _c_ _[z]_ _._ J. Number Theory **44** (1993), 153–165.

[Sh] T. N. Shorey, _On the equation ax_ _[m]_     - _by_ _[n]_ = _k._ Indag. Math. **48** (1986), 353–358.

[ShTi] T. N. Shorey and R. Tijdeman, _Exponential Diophantine Equations_ . Cambridge, 1986.

[StTi] R. J. Stroeker and R. Tijdeman, _Diophantine Equations._ In: Computational Methods in Number
Theory, Math. Centre Tracts **155**, Centr. Math. Comp. Sci., Amsterdam, 1982, 321–369.

[Te] N. Terai, _Applications of a lower bound for linear forms in two logarithms to exponential_
_Diophantine equations._ Acta Arith. **90** (1999), 17–35.

[Ti] R. Tijdeman, _On the equation of Catalan._ Acta Arith. **29** (1976), 197–209.


_Department of Mathematics_
_University of Illinois_
_Urbana, IL_ _61801_
_USA_
_email:_ _mabennet@math.uiuc.edu_


