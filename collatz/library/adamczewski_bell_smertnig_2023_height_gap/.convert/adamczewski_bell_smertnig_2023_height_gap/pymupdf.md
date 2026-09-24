J. Eur. Math. Soc. 25, 2525–2571 (2023) DOI 10.4171/JEMS/1244


© 2022 European Mathematical Society

[Published by EMS Press and licensed under a CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/)


Boris Adamczewski · Jason Bell · Daniel Smertnig

# **A height gap theorem for coefficients of Mahler functions**


Received March 31, 2020


**Abstract.** We study the asymptotic growth of coefficients of Mahler power series with algebraic
coefficients, as measured by their logarithmic Weil height. We show that there are five different
growth behaviors, all of which being reached. Thus, there are _gaps_ in the possible growths. In
proving this height gap theorem, we find that a k-Mahler function is k-regular if and only if its
coefficients have height in O.log n/. Moreover, we deduce that, over an arbitrary ground field of
characteristic 0, a k-Mahler function is k-automatic if and only if its coefficients belong to a finite
set. As a by-product of our results, we also recover a conjecture of Becker which was recently
settled by Bell, Chyzak, Coons, and Dumas.


**Keywords.** Mahler functions, k-regular sequences, automatic sequences, Weil heights


**1.** **Introduction**


The study of power series solutions to linear differential equations with coefficients
in QŒz� provides a deep interplay between various fields of mathematics and physics,
including combinatorics and number theory. For instance, the study of generating series
in enumerative combinatorics benefits from the useful dictionary between asymptotics of
coefficients of D-finite power series and the type of singularities of the corresponding
differential equation (see [27]). More surprisingly, prescribing some kind of arithmetic
behavior for coefficients gives rise to powerful number-theoretical consequences, as
first perceived by Siegel [44] when introducing E- and G-functions, and pursued more
recently by André [11, 12] in his study of arithmetic Gevrey series.

This paper deals with the arithmetic behavior of coefficients of _Mahler_ _functions_,
or M _-functions_, which are power series of a very different kind. Unless it is rational,


Boris Adamczewski: Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208,
Institut Camille Jordan, 43 blvd. du 11 novembre 1918, 69622 Villeurbanne Cedex, France;
[boris.adamczewski@math.cnrs.fr](mailto:boris.adamczewski@math.cnrs.fr)


Jason Bell (corresponding author): Department of Pure Mathematics, University of Waterloo,
[Waterloo, ON, Canada N2L 3G1; jpbell@uwaterloo.ca](mailto:jpbell@uwaterloo.ca)


Daniel Smertnig: Institute for Mathematics and Scientific Computing, University of Graz,
[NAWI Graz, Heinrichstrasse 36, 8010 Graz, Austria; daniel.smertnig@uni-graz.at](mailto:daniel.smertnig@uni-graz.at)


_Mathematics Subject Classification (2020)_ : Primary 11J81; Secondary 39A06, 11B85, 11G50


B. Adamczewski, J. Bell, Daniel Smertnig 2526


an M -function never satisfies a linear or even an algebraic differential equation [3].
Instead, M -functions are solutions to linear difference equations with coefficients in QŒz�
associated with the Mahler operator z 7! z [k], where k - 2 is a natural number. Precisely,
a power series f .z/ 2 Q z is a k _-Mahler function_, or for short is k _-Mahler_, if it satisfies

            -             an equation of the form


p0.z/f .z/ C ���C pd .z/f .z [k][d] / D 0 (1.1)



with p0.z/;: : :;pd .z/ 2 QŒz� and p0.z/pd .z/ ¤ 0. A power series is an M -function if it
is a k-Mahler function for some k. The study of M -functions and their values was initiated
at the end of the 1920s by Mahler [31–33], who developed a new direction in transcendental number theory, nowadays known as Mahler’s method. In fact, Mahler only considered
order one equations, but possibly inhomogeneous and also non-linear ones. The interest for M -functions of arbitrary order really took on a new significance at the beginning
of the 1980s after Mendès France popularized among number theorists a result of Cobham [22] stating that _automatic power series_ are M -functions. After recent results [5,42],
the transcendence theory of M -functions mirrors exactly the one of E-functions. Beyond
Mahler’s method and automata theory, it is worth mentioning that M -functions naturally
occur as generating functions in various other topics such as combinatorics of partitions,
numeration, and analysis of algorithms. In particular, the _regular power series_ introduced
by Allouche and Shallit [9] form a distinguished class of M -functions. There is also a
mysterious interplay between G-functions and M -functions that deserves more attention.
Indeed, for some G-functions [P] n [1] D0 [a][n][z][n] [2] [Q] [z] [,] [the] [power] [series] [P] n [1] D0 [v][p][.a][n][/z][n][,]




[1] nD0 [a][n][z][n] [2] [Q][�][z][�][,] [the] [power] [series] [P] n [1]



Indeed, for some G-functions [P] nD0 [a][n][z][n] [2] [Q][�][z][�][,] [the] [power] [series] [P] nD0 [v][p][.a][n][/z][n][,]

where vp.an/ is the p-adic valuation of an, turns out to be p-Mahler. This is likely
related to the fact that Picard–Fuchs differential equations have a strong Frobenius structure for almost all primes. In recent years, there is renewed interest in M -functions, as
evidenced by the flourishing literature on this topic. The latter includes discussions on
various perspectives such as transcendence and algebraic independence, combinatorics
and theoretical computer science, the study of Mahler’s equations and associated Galois
theories, and computational aspects. A number of references can be found in the survey [1]. See also [3, 4, 7, 16] for more recent ones.



_1.1._ _The Height Gap Theorem_

Let us first recall that the coefficients of a k-Mahler function [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] [satisfy]

some recurrence relation of the form



s
X


j D0



an D



s
X


j D1



�˛j an�j C



d
X


i D1



ˇi;j a nk� [i] j [;]



where ˛j and ˇi;j are algebraic numbers, and n is large enough (see (5.1) and Lemma 3.1).
It follows that the field extension of Q generated by all coefficients an is a number field.
In what follows, we will measure the coefficients of an M -function by their logarithmic
Weil height.


A height gap theorem for coefficients of Mahler functions 2527


_1.1.1._ _The_ _logarithmic_ _Weil_ _height._ For a number field, we normalize the non-trivial
absolute values as in [20]. Thus, for Q and p a prime we let jpjp D 1=p; for the
archimedean place of Q we use the usual absolute value. For K a number field and a
place w of K extending a place v of Q, let


j˛jw WD jNKw=Qv.˛/j [1=ŒK] v [W][Q][�] :


Then the set MK of places on K satisfies the product formula. For ˛ 2 Q the _logarithmic_
_absolute Weil height_ is defined by



h.˛/ D log



Y


v2MK



max ¹1; j˛jvº;



where K is any number field containing ˛. The value h.˛/ in this definition does not
depend on the choice of such a number field K. For a=b 2 Q X ¹0º with a, b 2 Z, b ¤ 0,
and gcd.a; b/ D 1,

h.a=b/ D log max ¹jaj; jbjº:


For more properties of the logarithmic Weil height, as well as for comparison with other
notions of height, we refer the reader to [45, Chapter 3].


_1.1.2._ _Landau_ _notation._ Let .an/n�0 be a sequence of non-negative real numbers and
.bn/n�0 be a sequence of eventually positive real numbers. As usual, the notation an 2
O.bn/ means that there exists a positive number c such that an < cbn for every sufficiently
large positive integer n, while the notation an 2 o.bn/ means that an=bn tends to zero as
n tends to infinity. Moreover, sticking to the usual practice in number theory, we write
an 2 �.bn/ when an 62 o.bn/, that is, when there exists a positive number c such that
an - cbn for infinitely many positive integers n. We also write an 2 O \ �.bn/ when
both an 2 O.bn/ and an 2 �.bn/.

We are now ready to state our first main result.

**Theorem 1.1** (Height Gap Theorem). _Let_ f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] _[be an]_ [ M] _[-function.]_

_Then one of the following properties holds._


(1) h.an/ 2 O \ �.n/ _._

(2) h.an/ 2 O \ �.log [2] n/ _._


(3) h.an/ 2 O \ �.log n/ _._


(4) h.an/ 2 O \ �.log log n/ _._


(5) h.an/ 2 O.1/ _._


Theorem 1.1 implies that the coefficients of an M -function can only exhibit certain
specific growth behaviors. For instance, as h.an/ 2 o.n/ forces h.an/ 2 O.log [2] n/, there
cannot be such a power series with h.an/ � log [3] n. Thus, there are _gaps_ in the possible
growths. Let us make a few comments on Theorem 1.1.


- In Section 2, we provide the reader with examples for each of the five growth classes,
thereby showing that all of them occur.


B. Adamczewski, J. Bell, Daniel Smertnig 2528


- There is no chance in general of replacing lower bounds of the type � by stronger ones.
For instance, the 2-Mahler function [P] n [1] D0 [2][n][z][2][n] [belongs] [to] [class] [(3),] [but] [most] [of] [its]

coefficients vanish.


- An M -function f .z/ can be uniquely specified by the finite data consisting of a kMahler equation it satisfies and sufficiently many initial coefficients of the power series.
Assuming the knowledge of such data, we will show that it is decidable which of the
five growth classes in Theorem 1.1 the function f .z/ falls into. This is Theorem 12.1.


_1.2._ _Height and structural properties of_ M _-functions_


We already alluded to the fact that inside the ring of k-Mahler functions two subsets are
usually distinguished, leading to the following hierarchy:


¹k-automatic functionsº ¨ ¹k-regular functionsº ¨ ¹k-Mahler functionsº:


We refer the reader to [8] and Section 3 for precise definitions and more details about
automatic and regular power series. The following result shows that each of these two
subsets can be characterized within the k-Mahler functions by their coefficient growth,
using the refined hierarchy provided by Theorem 1.1.

**Theorem 1.2.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] _[be a]_ [ k] _[-Mahler function. Then the follow-]_

_ing two properties hold._


(a) f .z/ _is_ k _-automatic if and only if_ h.an/ 2 O.1/ _, that is, if and only if the sequence_

an _takes values in a finite set._


(b) f .z/ _is_ k _-regular if and only if_ h.an/ 2 O.log n/ _._


Case (a) of Theorem 1.2 extends to arbitrary ground fields of characteristic 0 (see
Theorem 11.1). This generalizes the well-known fact that k-regular sequences taking only
finitely many values are k-automatic [8, Theorem 16.1.5].

In fact, in proving Theorem 1.1, we will show that each of the five growth classes
corresponds to natural structural properties of the k-Mahler equation, respectively, the
coefficient series. The corresponding results are stated in Theorems 6.1, 7.1, 8.3, and 9.1.
Theorem 1.2 above provides only a sample. In order to get such structural results, we
reinforce the importance of measuring the size of coefficients by their height and not only
by their modulus. For instance, all the three Mahler functions



1
Y .1 � z [2][n] /;


nD0



1
X


nD0



1
2 [�][n] z [2][n] ;
1 � z=2 [�]



1
Y .1 � z [2][n] /


nD0



have bounded rational coefficients, so we cannot distinguish them through the growth
of their coefficients. This is a deficiency, for the first one is automatic, the second one
is regular but not automatic, and the third one is not regular. However, their coefficients
have different height growth behaviors and they can be distinguished by Theorem 1.1.
They belong respectively to classes (1), (3), and (5).


A height gap theorem for coefficients of Mahler functions 2529


The decidability of growth properties of k-regular sequences with respect to the usual
(archimedean) absolute value has recently been considered by Krenn and Shallit [29]. In
contrast to our results, many of these properties become undecidable. For instance, it is
undecidable whether the sequence of coefficients is bounded [29, Theorem D].


_Outline_


This article is organized as follows. Section 2 provides the reader with a collection of
examples, showing that each of the five growth classes in the height gap theorem actually
occurs. In Sections 3 and 4, we give some background about Mahler equations, automatic
and regular power series, and Mahler’s method. Sections 5 to 9 are then devoted to the
proof of Theorem 1.1. In fact, we prove the much more precise Theorems 6.1, 7.1, 8.3,
and 9.1. In Section 10, we discuss how our main results imply Becker’s conjecture. In
Section 11, we characterize those k-Mahler functions which are automatic over an arbitrary ground field of characteristic 0. In the final Section 12, we deal with the question of
decidability in Theorem 1.1.


_Notation_



Throughout the paper, we use the following notation. We let k - 2 be a natural number.
We let †k denote the alphabet ¹0; 1; : : : ; k � 1º and † [�] k [denote the free monoid generated]



We let †k denote the alphabet ¹0; 1; : : : ; k � 1º and †k [denote the free monoid generated]

by †k, with neutral element ". Given a positive integer n, we set hnik WD wr wr�1 ��� w0
for the canonical base-k expansion of n (written from most to least significant digit),
which means that n D [P] i [r] D0 [w][i] [k][i] [with] [w][i] [2][ †][k] [and] [w][r] [6D][ 0][.] [Note] [that] [by] [convention]



which means that n D [P] i [r] D0 [w][i] [k][i] [with] [w][i] [2][ †][k] [and] [w][r] [6D][ 0][.] [Note] [that] [by] [convention]

h0ik WD ". Conversely, if w WD w0 ��� wr is a finite word over the alphabet †k, we set
Œw�k WD [P] i [r] D0 [w][r][�][i] [k][i] [. We let][ U][ �] [Q][ denote the set of all roots of unity. For][ �] [2][ Q][ with]



Œw�k WD [P] i [r] D0 [w][r][�][i] [k][i] [. We let][ U][ �] [Q][ denote the set of all roots of unity. For][ �] [2][ Q][ with]

- ¤ 0, observe that there exists j - 0 with � [k][j] D � if and only if � 2 U and � has order
coprime to k. We let Uk - U denote the set of roots of unity whose order is not coprime
to k.



**2.** **Witnessing examples**


In this section, we provide examples of Mahler functions f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] [for]

each of the five growth classes occurring in the Height Gap Theorem. We recall that a
rational power series is k-Mahler for all k - 2.


_Examples in_ O \ �.n/


The upper bound h.an/ 2 O.n/ holds for every Mahler function, by Theorem 1.1. To
give examples of Mahler functions whose coefficient sequence has growth in O \ �.n/,
it therefore suffices to find examples whose coefficient series has growth in �.n/.


B. Adamczewski, J. Bell, Daniel Smertnig 2530


(a) The coefficients of the rational function



1
1 � 2z [D]


have linear growth since h.2 [n] / D n log 2.



1
X


nD0



2 [n] z [n]



(b) Let a, k - 2 be integers and consider the transcendental infinite product



1
Y


nD0



1
X


nD0



1

[D]
1 � az [k][n]



anz [n] :



This power series is k-Mahler and an is at least as large as the coefficient of z [n] in
1=.1 � az/, that is, an   - a [n] . Hence h.an/ � n log a.

(c) The previous example has poles at a [�][1=k][n] for all n � 1, but it can be refined to one

that is analytic in the open unit disk of C. Let a, k � 2 be integers and let us consider
the infinite product



1
Y


nD0



1

[D]
1 � a [�][1] z [k][n]



1
X


nD0



anz [n] 2 Q�z�:



A partition of n into k-powers is an expression n D j1k [n][1] C ���C jr k [n][r] with r 2 Z�0,
0 � n1 < ��� < nr, and j1; : : : ; jr 2 Z�0. Expanding the factors in the definition of
the infinite product as geometric series, we see that



an D



X


nDj1k [n1] C���Cjr k [nr]



a [�][.j][1][C���C][j][r] [/] ;



where the sum is over partitions of n into k-powers. The partition n D 1 C ���C 1 D
n � k [0] gives a summand a [�][n], and for all other summands j1 C ���C jr < n. Let p be
a prime divisor of a. Then janjp   - p [n], and therefore h.an/ � n log p.


_Examples in_ O \ �.log [2] n/


The following example is typical of the Mahler functions in the class O \ �.log [2] n/. It
will play a prominent role in Section 7.


(d) Let k - 2 be an integer and consider the infinite product of cyclotomic polynomials



1
Y


nD0



1
X


nD0



1

[D]
1 � z [k][n]



anz [n] :



As in (c) above, we see that the integer an is equal to the number of partitions of n
into k-powers. The asymptotics of the coefficient sequence an were first studied by
Mahler [34], who proved that

log an                 - [log][2][ n]

2 log k [�]


A height gap theorem for coefficients of Mahler functions 2531


These results of Mahler have been refined and generalized by de Bruijn [21] and most
recently by Dumas and Flajolet [24].


(e) Multiplying the infinite product in (d) by any non-zero k-regular power series with

positive coefficients provides a transcendental k-Mahler function with the required
growth behavior. In fact, Theorem 3.8 shows that examples in the class O \ �.log [2] n/
are essentially all of that type.


_Examples in_ O \ �.log n/

For every regular sequence .an/n�0, the generating series [P] n [1] D0 [a][n][z][n] [is an][ M] [-function,]

and examples for which h.an/ 2 O \ �.log n/ abound. We give some examples and refer
the reader to [8, Chapter 16.5] and [9, 10] for more.



(f) The rational power series



z
.1 � z/ [2] [D]



1
X


nD0



nz [n] ;



falls into this class, since h.n/ D log n. More generally, if p.z/ is a non-constant
polynomial with integer coefficients, then [P] n [1] D0 [p.n/z][n] [is] [a] [rational] [function] [with]

the required growth behavior.



(g) Let vp.n/ denote the p-adic valuation of the natural number n, where p is a prime



number. The power series 1
X


nD0



vp.nŠ/z [n] ;



is p-regular [9, Example 8]. Moreover, by Legendre’s formula vp.nŠ/ � n=.p � 1/.



(h) Let `n denote the number of positive integers at most equal to n that can be written



as a sum of three squares. The power series [P] n [1] D0 [`][n][z][n] [is] [2][-regular] [[][8][,] [Example]

16.5.2]. Since every integer not of the form 4 [a] .8b C 7/ can be written as a sum of
three squares, the sequence has the required growth behavior.



as a sum of three squares. The power series [P] n [1]



(i) Any linear representation .u; �; v/ on the alphabet †k gives rise to a k-regular

sequence (see Definition 3.4). From our results, we will see that whenever there exists
a word w 2 † [�] k [such that the matrix][ �.w/][ has an eigenvalue that is neither][ 0][ nor a root]

of unity, then the sequence associated with this linear representation has the required
growth behavior.


_Examples in_ O \ �.log log n/


M -functions whose coefficients have growth in O \ �.log log n/ can again be found by
looking at generating functions of suitable k-regular sequences.



(j) The power series 1
X


nD1



.1 C blog2 nc/z [n]



is 2-regular [9, Example 11], and clearly has the required growth behavior.


B. Adamczewski, J. Bell, Daniel Smertnig 2532



(k) Let sn denote the sum of digits in the base-k expansion of n. Then clearly .sn/n�0



is k-regular, and so the power series [P] n [1] D0 [s][n][z][n] [is] [k][-Mahler.] [Since] [s][n] [2] [O.][log][ n/][,]

we see that h.sn/ 2 O.log log n/. Moreover, for e - 0 and n D k [e] - 1 we have sn D
.k � 1/e - .k � 1/ logk n. Hence sn has the required growth behavior.



is k-regular, and so the power series [P] n [1]



_Examples in_ O.1/


By Theorem 1.2, this class of M -functions corresponds exactly to generating series of
automatic sequences. We refer the reader to the monograph [8] for numerous examples,
including the generating series of the Thue–Morse sequence, the Rudin–Shapiro sequence,
the Baum–Sweet sequence, and the paperfolding sequence, to name a few.


**3.** **Preliminaries**


Throughout this section, we let K be a field. We will later restrict ourselves to K D Q.
We recall k-Mahler, k-automatic, k-regular, and k-Becker power series and their relation
to each other.


_3.1._ _Mahler functions, equations, and systems_


Let us recall that a power series f .z/ 2 K z is a k-Mahler function if it satisfies an

                      -                       equation of the form (1.1), that is, if there exist a non-negative integer d and polynomials
p0.z/; : : : ; pd .z/ 2 KŒz�, not all zero, such that

p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0:


It can be shown that every Mahler function satisfies such a functional equation with
p0.z/pd .z/ ¤ 0 and p0.z/; : : : ; pd .z/ coprime [2, Lemma 4.1]. As we will only be
interested in the asymptotic behavior of the coefficients, the following lemma allows a
further simplification of the Mahler equation.




[1] nD0 [a][n][z][n] [2][ K][�][z][�] _[satisfies a Mahler equation]_



**Lemma 3.1.** _Suppose_ f .z/ D [P] n [1]



p0.z/f .z/ D p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / (3.1)



_with_ p0.z/pd .z/ ¤ 0 _and_ p0.z/; : : : ; pd .z/ _coprime. Then there exists_ n0 - 0 _such that_
an0 ¤ 0 _and_ f0.z/ WD [P] n [1] D0 [a][n][C][n] 0 [z][n] _[ satisfies a]_ [ k] _[-Mahler equation]_

q0.z/f0.z/ D q1.z/f0.z [k] / C ���C qd C1.z/f0.z [k][d] [C][1] /


_with polynomials_ q0.z/; : : : ; qd C1.z/ _satisfying the following conditions._


(i) q0.0/ D 1 _._


(ii) _If_ - 2 K X ¹0º _, then_ p0.�/ D 0 _implies_ q0.�/ D 0 _._

(iii) _If_ - 2 K X ¹0º _with_ p0.�/ D 0 _and_ - [k] D � _, then_ qi .�/ ¤ 0 _for some_ i 2 ¹1;: : :;d C 1º _._


_Moreover, if_ f .z/ _has at least two non-zero coefficients, then_ f0.z/ _is non-constant._


A height gap theorem for coefficients of Mahler functions 2533


_Proof._ By [2, Lemma 6.1]; the final statement requires an inspection of the proof.


We also need the following fact, a more general version of which is, for instance,
proved in [2, Proposition 8.1].


**Lemma** **3.2.** _If_ f .z/ 2 K z _is_ k _-Mahler_ _and_ e _is_ _a_ _positive_ _integer,_ _then_ f .z/ _is_ _also_

             -              k [e] _-Mahler._


_3.1.1._ _Linear Mahler systems._ A power series f .z/ 2 K z is k-Mahler if and only if it
andsatisfies a A.z/ 2 _linear_ GLd k.K.z// _-Mahler system_ such that . That is, there exist f1.z/� - WD f .z/; : : : ; fd .z/ 2 K�z�



0



0


B@



f1.z/1



D A.z/

::: CA
fd .z/



1


CA : (3.2)



B@ :::

fd .z [k] /



f1.z [k] /

:::
fd .z [k] /



Indeed, given f .z/ satisfying a k-Mahler equation f .z/ D r1.z/f .z [k] / C ���C
rd .z/f .z [k][d] / with r1.z/; : : : ; rd .z/ 2 K.z/ and rd .z/ ¤ 0, the vector


�f .z/; : : : ; f .z [k][d] [�][1] /�T


satisfies an equation of the form (3.2) with A.z/ a companion matrix. Conversely, iterating an equation of the form (3.2), and using the invertibility of A.z/, it follows
that each fi .z [k][j] / is contained in the finite-dimensional K.z/-vector space spanned
by f1.z/; : : : ; fd .z/. Hence the power series f1.z [k][j] /, j - 0, are linearly dependent
over KŒz�.


_3.1.2._ _Analytic_ _properties._ Let us assume that K D Q. If f .z/ 2 Q z is a k-Mahler
function, then there exists a number field K with f .z/ 2 K z . This� is� so because all

                               -                               sufficiently high coefficients of f .z/ are determined recursively by lower ones (see [23,
Chapitre 3.2.2] or [6]). Let v be a place of K and j�jv be an absolute value associated with v.
We let Kv denote the completion of K with respect to the absolute value j �jv. We also let
Cv denote the completion of the algebraic closure of Kv and K the algebraic closure of K
in Cv. Recall that Cv is both algebraically closed and complete. The power series f .z/ is
analytic in a neighborhood of 0 in Cv (see, for instance, [23, Chapitre 3.3]). The Mahler
equation then implies that f .z/ is meromorphic in the open unit disk Bj�jv.0; 1/ in Cv.


_3.2._ _Automatic and regular power series_


We recall the notion of k-automatic and k-regular sequences. For more background see
Allouche and Shallit [8] or Berstel and Reutenauer [19, Chapter 5].

A sequence .an/n�0 is k _-automatic_ if there exists a finite automaton that, given as
input the base-k representation of n, reaches an output state labeled by an. Equivalently,
the sequence .an/n�0 is k-automatic if and only if its k-kernel is a finite set.


B. Adamczewski, J. Bell, Daniel Smertnig 2534


**Definition 3.3.** Let **a** WD .an/n�0 be a sequence with values in a set S . The k _-kernel_ of **a**
is

¹.ake nCr /n�0 W e 2 Z�0; 0 � r            - k [e]            - 1º:


Let us now restrict to sequences taking values in the field K. Then a sequence .an/n�0
is said to be k _-regular_ if its k-kernel is contained in a finite-dimensional vector subspace of the K-vector space of all K-valued sequences. Obviously k-automatic sequences
are k-regular. A k-regular sequence is k-automatic if and only if it takes only finitely
many values [8, Theorem 16.1.5]. There are several other characterizations of k-regular
sequences [8, Theorems 16.1.3 and 16.2.3]. We recall one characterization that is relevant
for our purpose.



**Definition** **3.4.** A _linear_ _representation_ on the alphabet †k is a triple .u; �; v/ where
u 2 K [1][�][d], v 2 K [d] [�][1], and �W † [�] [!][ K][d] [�][d] [is a monoid homomorphism (][d] [2][ Z][�][0][). The]



u 2 K [1][�][d], v 2 K [d] [�][1], and �W † [�] k [!][ K][d] [�][d] [is a monoid homomorphism (][d] [2][ Z][�][0][). The]

linear representation is _minimal_ if the dimension d is minimal amongst all d [0] - 0 and
d [0] -dimensional linear representations .u [0] ; � [0] ; v [0] / such that u�.w/v D u [0] - [0] .w/v [0] for all
w 2 † [�][. Equivalently,][ u�.†][�][/][ spans][ K][1][�][d] [and][ �.†][�][/v][ spans][ K][d] [�][1][.]




[�] k [/][ spans][ K][1][�][d] [and][ �.†][�] k




[�] k [. Equivalently,][ u�.†][�] k




[�] k [/v][ spans][ K][d] [�][1][.]



**Theorem 3.5.** _Let_ .an/n�0 _be_ _a_ _sequence_ _taking values in_ K _. The following statements_
_are equivalent._


(a) _The sequence_ .an/n�0 _is_ k _-regular._


(b) _There exists a_ ( _minimal_ ) _linear representation_ .u; �; v/ _on the alphabet_ †k _such that_

aŒw�k D u�.w/v _for all words_ w 2 † [�] k _[.]_


_Proof._ The result is proved in [8, Theorem 16.2.3].


A power series f .z/ D [P] n [1] D0 [a][n][z][n] [2] [K][�][z][�] [is] [said] [to] [be] [k] _[-automatic]_ [,] [respectively]

k _-regular_, if the sequence .an/n�0 is k-automatic, respectively k-regular.


_3.3._ _Becker power series_


The connection between k-regular sequences in the sense of Allouche and Shallit and
coefficients of k-Mahler power series was studied by Becker, who proved that k-regular
power series are k-Mahler [14, Theorem 1]. He also showed that the converse is false in
general: a k-Mahler power series need _not_ be k-regular [14, Proposition 1]. However, he
did obtain a partial converse. This motivates the next definition.


**Definition** **3.6.** A power series f .z/ 2 K z is a k _-Becker_ _function_ (or, in short, is
k _-Becker_ ) if there exist a positive integer d� and� polynomials p1.z/; : : : ; pd .z/ 2 KŒz�
such that

f .z/ D p1.z/f .z [k] / C ���C pd .z/f .z [k][d] /:

**Theorem** **3.7** ([14, Theorem 2]). _If_ f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] _[is]_ _[a]_ [k] _[-Becker]_ _[power]_

_series, then it is_ k _-regular._


A height gap theorem for coefficients of Mahler functions 2535


In view of these results, one may also ask for a precise characterization of k-regular
power series in terms of k-Becker power series. This gives rise to a conjecture of Becker,
recently settled in [16], and discussed in Section 10. For Mahler functions, there exists
the following useful decomposition due to Dumas.


**Theorem 3.8** ([23, Théorème 31, p. 153]). _Let_ f .z/ 2 K z _be_ k _-Mahler satisfying an_

                             -                              _equation_

p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0


_with_ p0.z/; : : : ; pd .z/ 2 KŒz� _and_ p0.0/ D 1 _. Then_



g.z/
f .z/ D Q1iD0 [p][0][.z][k][i] [/] ;


_where_ g.z/ 2 K z _is a_ k _-Becker power series._

        -         

_3.4._ _The Mahler denominator_


As is already hinted at by Becker’s result, the polynomial p0.z/ in a Mahler equation
(1.1) will play a prominent role in our arguments. This prompts the following definition.



**Definition 3.9.** Let f .z/ 2 K z be a k-Mahler power series, and let

               -                


:



p.z/ 2 KŒz� W p.z/f .z/ 2



I D



°



1
X



±

KŒz�f .z [k][i] / :



KŒz�f .z [k][i] /



i D1


The k _-Mahler denominator_ of f .z/ is the unique generator d.z/ 2 KŒz� of the ideal I,
with the lowest non-zero coefficient of d.z/ being 1.


Since KŒz� is a principal ideal domain, there indeed exists such a generator. Observe
that f .z/ is k-Becker if and only if d.z/ - 1. It is tempting to hope that the k-Mahler
denominator is equal to the polynomial p0.z/ in the minimal k-Mahler equation, that is,
the equation

p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0


with p0.z/pd .z/ ¤ 0, minimal d, and coprime p0.z/; : : : ; pd .z/. While this is often
the case, in general this is _not_ so. See Example 3.10 for a counterexample. By definition
d.z/ divides p0.z/. It is tempting to hope that, to determine the types of roots of d.z/,
it suffices to consider those of p0.z/. Unfortunately, this hope is also thwarted by the
following example.


**Example 3.10.** The equation


.z � 1=2/f .z/ � .z � 1=8/.z [3]         - 1=2/f .z [3] / D 0


has only one non-zero solution (up to a scalar) and is minimal with respect to this solution.
However, this solution is k-regular because


f .z/ D .z � 1=8/.z [2] C 1=2z C 1=4/.z [9]        - 1=2/f .z [9] /:


The expected pole at 1=2 disappears after one iteration of the equation.


B. Adamczewski, J. Bell, Daniel Smertnig 2536


We will see with Theorems 6.1 and 7.1 that locating the roots of the k-Mahler denominator provides a characterization of those k-Mahler functions with h.an/ 2 O.log [2] n/
and with h.an/ 2 O.log n/. However, given a Mahler function with h.an/ 2 O.log n/,
its Mahler denominator is irrelevant in determining whether h.an/ 2 O.log log n/ or
h.an/ 2 O.1/. For instance, all the three 2-regular functions



1
Y .1 � z [2][n] /;


nD0



1
X


nD0



�2
;



bnz [n] ;




- 1
1 � z



where we let bn denote the number of 0’s in the binary expansion of n (with b0 D 1), have
a trivial Mahler denominator (i.e., d.z/ D 1). However, their coefficients have height in
O.1/, O \ �.log log n/, and O \ �.log n/, respectively.


**4.** **Background about Mahler’s method**


Let us consider a linear k-Mahler system



0



B@



f1.z [k] /

:::
fd .z [k] /



1



0



f1.z/

:::
fd .z/



1


CA D A.z/



B@ :::

fd .z/



CA ; (4.1)



whereofber field K and A.z/ K j�jsuch that thev is a matrix in GL be an absolute value associated with fi .z/d’s belong to.Q.z// and K f1�.z/; : : : ; fz� and v. As before, we let A.z/d .z/ 2 GL 2 Qd�.K.z//z�. There exists a num- Kv. Let denote the com- v be a place
pletion of K with respect to the absolute value j�jv. We also let Cv denote the completion
of the algebraic closure of Kv, and K the algebraic closure of K in Cv.


**Definition** **4.1.** A point ˛ 2 Cv is called _singular_ with respect to (4.1) if there exists a
non-negative integer n such that ˛ [k][n] is a pole of one of the coefficients of the matrix A.z/
or of the matrix A [�][1] .z/. We say that ˛ is _regular_ otherwise, that is, ˛ is regular if both
A.˛ [k][n] / and A [�][1] .˛ [k][n] / are well-defined for every non-negative integer n.


We recall that the power series f1.z/; : : : ; fd .z/ are meromorphic in the open unit
disc of Cv and analytic in some neighborhood of the origin. Moreover, if ˛ is a regular
point such that j˛jv < 1, then the functions f1.z/; : : : ; fd .z/ are well-defined at ˛. We
also recall that given a field K, and elements a1; : : : ; am in some field extension of K,
the notation tr:degK.a1; : : : ; am/ stands for the transcendence degree over K of the field
extension K.a1; : : : ; am/.

_form_ **Theorem** (4.1) _._ **4.2.** _Let_ ˛ _Let_ 2 Kf1.z/; : : : ; f _with_ 0 < jd˛.z/jv <21K _be_ �z _a_ - _regularbe_ _relatedpointbywitha_ _Mahlerrespect_ _tosystemthis_ _system.of_ _the_
_Then_

tr:degK ~~.~~ f1.˛/; : : : ; fd .˛// D tr:degK.z/.f1.z/; : : : ; fd .z//:


A height gap theorem for coefficients of Mahler functions 2537


In the case where j�jv is the usual absolute value on C, this classical result is due to
Nishioka [37]. The proof of Nishioka is based on some techniques from commutative
algebra introduced in the framework of algebraic independence by Nesterenko in the late
seventies. Recently, Fernandes [26] observed that Theorem 4.2 can also be deduced from
a general algebraic independence criterion due to Philippon [40, 41]. This allows her to
extend Nishioka’s theorem to the framework of function fields of positive characteristic.
Using the fact that the criteria obtained by Philippon also apply to any absolute value
associated with a place of a number field (see for instance [40, Theorem 2.11]), we can
argue exactly as in [26, proof of Theorem 1.3] to prove Theorem 4.2.

**Theorem** _form_ (4.1) _._ **4.3.** _Let_ _Let_ ˛ 2 fK1.z/; : : : ; f _with_ 0 < dj˛.z/jv <2 1K _be_ �z� _aberegularrelatedpointby_ _fora_ _Mahlerthis_ _system.systemThenof_ _thefor_
_all homogeneous polynomials_ P.X1; : : : ; Xd / 2 KŒX1; : : : ; Xd - _such that_


P.f1.˛/; : : : ; fd .˛// D 0;


_there_ _exists_ Q.z; X1; : : : ; Xd / 2 KŒz; X1; : : : ; Xd - _,_ _homogeneous_ _in_ X1; : : : ; Xd _,_ _such_
_that_

Q.z; f1.z/; : : : ; fd .z// D 0


_and_

Q.˛; X1; : : : ; Xd / D P.X1; : : : ; Xd /:


_Proof._ In the case where j�jv is the usual absolute value on C, this result is due to Adamczewski and Faverjon [5, Theorem 1.4]. It is obtained as a consequence of the main result
of Philippon [42], which itself is based on Nishioka’s theorem. The strategy to deduce
this result from Nishioka’s theorem is detailed in [5, Proposition 3.1]. The arguments
are based on basic facts from commutative algebra that also apply to our more general
framework. The main two ingredients that we have to be careful about are the following
ones.


(i) A result by Krull saying that if p is a homogeneous ideal in KŒz; X0; : : : ; Xd - that

is absolutely prime, then for all but finitely many ˛ 2 K, the ideal ev˛.p/ is a prime
ideal of KŒX0; : : : ; Xd �. Here, we let ev˛W KŒz� ! K denote the evaluation map at
z D ˛. See [30].


(ii) The fact that the field extension L WD K.z/.f1.z/;: : :;fd .z// is regular, which means

that an element of L is algebraic over K.z/ if and only if it belongs to K.z/.


We can use (i) in our framework, for Krull proved his result for any base field K. To
prove that (ii) also holds true in our framework, we need to know that a k-Mahler function
in K z is either rational or transcendental over K.z/. There are several proofs for this

   -   result. For instance, [38, Theorem 5.1.7] provides a proof in the case where K is any field
of characteristic 0. Then we can argue exactly as in [5, proof of Lemma 3.2] to deduce
that the field extension K.z/.f1.z/; : : : ; fd .z// is regular.


As a corollary of Theorem 4.3, we deduce the following result.


B. Adamczewski, J. Bell, Daniel Smertnig 2538


**Corollary** **4.4.** _Let_ f1.z/; : : : ; fd .z/ 2 K�z� _be_ _related_ _by_ _a_ _Mahler_ _system_ _of_ _the_
_form_ (4.1) _. Assume that_ f1.z/; : : : ; fd .z/ _are linearly independent over_ K.z/ _. Then there_
_exists a real number_ r _,_ 0 < r < 1 _, such that for every_ ˛ 2 K _with_ 0 < j˛jv < r _, the numbers_
f1.˛/; : : : ; fd .˛/ _are well-defined and linearly independent over_ K _._


_Proof._ We first observe that if r is small enough, then ˛ is a regular point with respect
to (4.1) and the numbers f1.˛/; : : : ; fd .˛/ are thus well-defined. Then the result follows
directly from Theorem 4.3.


**5.** **Generic upper bound**



To prove (1) of Theorem 1.1, giving a general upper bound on h.an/ for a Mahler function
f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�][, we use a classical recursion for the sequence][ .a][n][/][n][�][0] [that]

is deduced from the Mahler equation. Since this is somewhat lengthy and the proof of the
upper bound for h.an/ in case (2) of Theorem 1.1, where we assume h.an/ 2 o.n/, works
similarly, we establish both these bounds at the same time.

We need the following lemma. For archimedean absolute values, a more general result
for finitely generated semigroups of matrices can be found in [15].


**Lemma** **5.1.** _Let_ d _be_ _a_ _positive_ _integer._ _Let_ j�j _be_ _an_ _absolute_ _value_ _on_ Q _,_ _and_ _let_ k�k

~~d~~ �d ~~d~~ �d

_be_ _an_ _operator_ _norm_ _on_ Q _with_ _respect_ _to_ j�j _._ _Let_ A 2 Q _be_ _a_ _matrix_ _such_ _that_



~~d~~ �d ~~d~~ �d

_be_ _an_ _operator_ _norm_ _on_ Q _with_ _respect_ _to_ j�j _._ _Let_ A 2 Q _be_ _a_ _matrix_ _such_ _that_

j�j � 1 _for every eigenvalue_ - _of_ A _. Then_



~~d~~ �d
_with_ _respect_ _to_ j�j _._ _Let_ A 2 Q



´



O.n [d] [�][1] / _if_ j�j _is archimedean,_


O.1/ _if_ j�j _is non-archimedean._



kA [n] k 2



~~s~~ �s

_Proof._ It suffices to show the claim for a Jordan block � - I C N 2 Q where s - d,

where j�j � 1, and where N is the s � s matrix with ones on the superdiagonal and zeroes
everywhere else. Then N [i] is the matrix that has ones on the i th superdiagonal and zeroes
everywhere else, with N [i] D 0 for i - s. Thus





 - [n][�][i] N [i] for n � s.



.� - I C N/ [n] D



s�1
X




- n

i



i D0



Now

k.�          - I C N/ [n] k � C max


for some constant C, and the claim follows.




1;
ˇˇˇˇ




- n
s � 1



�ˇˇˇˇ







**Proposition 5.2.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] _[be a]_ [ k] _[-Mahler function. Then the fol-]_

_lowing properties hold._


(1) h.an/ 2 O.n/ _._



(2) _Suppose in addition that all roots of the_ k _-Mahler denominator of_ f .z/ _are contained_

_in_ ¹0º [ U _. Then_ h.an/ 2 O.log [2] n/ _._


A height gap theorem for coefficients of Mahler functions 2539


_Proof._ We may assume f .z/ ¤ 0. The series f .z/ satisfies a k-Mahler equation


p0.z/f .z/ D p1.z/f .z [k] / C ���C pd .z/f .z [k][d] /


with p0.z/ D d.z/ the k-Mahler denominator and d - 1. Extend the sequence an
to rational indices by setting ar D 0 for all r 2 Q X Z�0. Let s D max ¹deg pi .z/ W
i 2 0; : : : ; d º. Let p0.z/ D z [m] .1 C ˛1z C ���C ˛s�mz [s][�][m] / with ˛1; : : : ; ˛s�m 2 Q,
and, for i 2 ¹1; : : : ; d º, let pi .z/ D [P] j [s] D0 [ˇ][i;j][ z][j] [with][ ˇ][i;j] [2][ Q][. Comparing coefficients]

in the Mahler equation, we have



d
X


iD1



s
X


j D0



ˇi;j a n�j for n 2 Z.

k [i]



an�m C



s�m
X


j D1



˛j an�m�j D



Shifting the indices by m, we obtain



an D



s�m
X


j D1



�˛j an�j C



d
X


i D1



s
X


j D0



ˇi;j a nCm�j for n 2 Z. (5.1)

k [i]



m�j for n 2 Z. (5.1)

k [i]



If n > m, then n > .n C m/=2 � .n C m � j/=k [i] for i - 1 and j - 0. Thus, (5.1) allows
the recursive computation of an for n > m from a0;: : :;am. We now write this as a matrix
equation. For i 2 ¹0; : : : ; d º, let



0



1


: (5.2)
CCCA



**a** i .n/ WD



BBB@



an=ki
a.n�1/=ki

:::
a.n�s/=ki



.sC1/�.sC1/

Let A, B1, : : :, Bd 2 Q be given by



0




;



1


and A D
CCCA




- �˛ 0
Is�s 0s�1



Bi D



BBB@



ˇi;0 ˇi;1 : : : ˇi;s
0 0 : : : 0
::: ::: ::: :::
0 0 : : : 0



1�s

where ˛ D .˛1; : : : ; ˛s�m; 0; : : : ; 0/ 2 Q, Is�s is the s � s identity matrix, and 0s�1

is the s � 1 matrix of zeroes. The characteristic polynomial of A is z [s][C][1] C ˛1z [s] C ���C
˛s�mz [m][C][1] D z [m][C][s][C][1] p0.1=z/ 2 QŒz�.

Now



d

**a** 0.n/ D A **a** 0.n � 1/ C X


iD1



Bi **a** i .n C m/ for n > m:



Fix n0 - m. Recursively substituting for **a** 0.n � j/, for n � n0 we get



d
X


i D1



**a** 0.n/ D A [n][�][n][0] **a** 0.n0/ C



n�n0�1
X


j D0



A [j] Bi **a** i .n C m � j/:


B. Adamczewski, J. Bell, Daniel Smertnig 2540


The recursion formula for .an/n�0 implies that there is a number field K containing
all ˛i, ˇi;j and an for n � 0. For each place v of K, let j�jv be the corresponding absolute
value and let k�kv be the induced maximum norm. We also write k�kv for the operator norm
on K [.s][C][1/][�][.s][C][1/] . Let "v.n/ D n if v is archimedean, and "v.n/ D 1 if v is non-archimedean.
Then


k **a** 0.n/kv - "v.dn/ � max ¹kA [n][�][n][0] kv �k **a** 0.n0/kv; kA [j] kv �kBi kv �k **a** i .n C m � j/kvº;

(5.3)


where i 2 ¹1; : : : ; d º and j 2 ¹0; : : : ; n � n0 � 1º. Let S be the _finite_ set consisting of all
places v that are archimedean or for which kAkv > 1, or janjv > 1 for some n 2 ¹0;: : :;n0º,
or kBi kv - 1 for some i 2 ¹1; : : : ; d º. Note that, for v 62 S, also kA [n] kv �kAk [n] v [�] [1][ for]

all n � 1. If v 62 S, then, by induction, the bound in (5.3) implies janjv �k **a** 0.n/kv - 1
for all n � n0. Therefore



h.an/ D log



Y


v2S



max ¹1; janjvº:



To show the claims, it suffices to obtain suitable bounds on janjv for v 2 S . We first prove
the bound in (1).

Let v 2 S . We show janjv   - c [n] for some c 2 R�1 and all n � 1. First enlarge n0   - m
and pick c0 2 R�1 so that dnc [1][C][m=2] - c [n=6] for all c 2 R�c0 and n � n0. Let c 2 R�c0
be sufficiently large so that janjv - c for all n 2 ¹1; : : : ; n0º and so that kBi kv - c for all
i 2 ¹1; : : : ; d º. Enlarging c further, also suppose kAkv - c [1=3], so that kA [n] kv - c [n=3] .

We proceed by induction on n. For 1 � n � n0 the claim is true by choice of c. For
n > n0, the inequality (5.3) gives


k **a** 0.n/kv   - "v.dn/ � c [.n][�][n][0][/=3]   - max ¹k **a** 0.n0/kv; kBi kv �k **a** i .n C m � j/kvº;


where i 2 ¹1; : : : ; d º and j 2 ¹0; : : : ; n � n0 � 1º. By induction hypothesis, we can use
(5.2) to estimate k **a** i .n C m � j/kv - c [.n][C][m/=k] - c [.n][C][m/=2], and therefore


k **a** 0.n/kv   - dn � c [.n][�][n][0][/=3]   - c � c [.n][C][m/=2] D dnc [1][C][m=2]   - c [�][n][0][=3]   - c [5n=6]   - c [n] :


Thus janjv - c [n], as claimed.

To show (2), we now assume in addition that all roots of p0.z/ are contained in
¹0º [ U. Let v 2 S . We show that there exists c 2 R�1 such that janjv � n [c][ log][ n] for all sufficiently large n. To this end, first note that we may choose c0 2 R�1 and enlarge n0 - m
so that dc [3] n [s][C][1] - n [c][ log][.n/] for all n � n0 and c - c0. Now let c 2 R�c0 be sufficiently
large so that janjv - c for all n 2 ¹1; : : : ; n0º and kBi kv - c for all i 2 ¹1; : : : ; d º. By
our assumption on the roots of p0.z/, all the eigenvalues of A are contained in ¹0º [ U.
Thus kA [n] kv 2 O.n [s] / by Lemma 5.1, and we can also assume kA [n] kv - cn [s] for n - 1,
enlarging c if necessary.

Since k  - 2 > 1 C m=n0, enlarging c further, we may also assume


c.log k � log.1 C m=n0// > s C 1


A height gap theorem for coefficients of Mahler functions 2541



and even dc [2] - n [c.] 0 [log][ k][�][log][.1][C][m=n][0][//][�][.s][C][1/] . Then dc [2] - n [c.][log][ k][�][log][.1][C][m=n//][�][.s][C][1/] for all

n � n0.

We show k **a** 0.n/kv � n [c][ log][ n] for all n � n0 by induction. Let n � n0. The bound (5.3)
gives


k **a** 0.n/kv     - "v.dn/cn [s]     - max ¹k **a** 0.n0/kv; kBi kv �k **a** i .n C m � j/kvº;


where i 2 ¹1; : : : ; d º and j 2 ¹0; : : : ; n � n0 � 1º. By induction hypothesis, we can use
(5.2) to estimate



²



�c log. [n][C] k [m] / [³]

:



k **a** i .n C m � j/kv        - max


With the latter bound of the maximum,



c;




- n C m

k



k **a** 0.n/kv - dcn [s][C][1] - c �




- n C m �c log. [n][C] k [m] /

k




- dc [2] n [s][C][1][C][c][ log][.] [n][C] k [m] /




      - dc [2] n [s][C][1][C][c][ log][ n][C][c][ log][.1][C][m=n/][�][c][ log][ k]      - n [c][ log][ n] I


in case k **a** i .n C m � j/kv - c we have


k **a** 0.n/kv            - dc [3] n [s][C][1]            - n [c][ log][ n] :


We have thus established the general growth bound for the coefficients of a Mahler
function: the height of the nth coefficient is at most linear in n.


**6.** **First gap: characterization of totally analytic Mahler functions**


In this section, we characterize k-Mahler functions f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] [with]

h.athatnf .z// 2 o.n/ 2 K. Letz, f .z/and for2 Qevery�z� beplacean Mv of-function.K, we mayThereconsiderexists af .z/numberas a fieldpowerKseriessuch

        -        over the algebraic closure Cv of the completion Kv. Then f .z/ has a positive radius of
convergence, and it is meromorphic in the open unit disk of Cv. Moreover, for all but
finitely many places of K, the radius of convergence of f .z/ is equal to 1. Hence, an
M -function is _globally analytic_ . We say that f .z/ is _totally analytic_ if, for every place v
of K, f .z/ is analytic in the open unit disk of Cv.

**Theorem** **6.1.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] _[be]_ _[a]_ [k] _[-Mahler]_ _[function.]_ _[The]_ _[following]_

_statements are equivalent._


(a) h.an/ 2 o.n/ _._


(b) _Every non-zero root of the_ k _-Mahler denominator of_ f .z/ _belongs to_ U . _i.e., is a root_

_of unity_ / _._


(c) _The power series_ f .z/ _is totally analytic._

(d) h.an/ 2 O.log [2] n/ _._


B. Adamczewski, J. Bell, Daniel Smertnig 2542


The crucial step here lies in showing that all roots of the k-Mahler denominator are
contained in ¹0º [ U. This relies on the deep results on Mahler’s method by Nishioka,
Philippon, Fernandes, as well as by Adamczewski and Faverjon that were recalled in
Section 4. But first we need the following easy lemma.

**Lemma 6.2.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] _[be a power series that is]_ [ not] _[ a polynomial.]_

_If_ h.an/ 2 o.n/ _, then_ f .z/ _has radius of convergence_ 1 _for every absolute value of_ Q _._


_Proof._ Fix an absolute value j�j on Q, and let




  
- D lim sup

n!1




[p] n janj



��1
2 R�0 [ ¹1º



be the radius of convergence of f .z/.



We show  - D 1 by contradiction. Suppose first �> 1. Choose  - [0] 2 R>0 with 1 <

- [0] < �. Since lim supn!1 ~~[p]~~ n janj D 1=�< 1=� [0], we have janj � .1=� [0] / [n] for all sufficiently




- [0] < �. Since lim supn!1 ~~[p]~~ n janj D 1=�< 1=� [0], we have janj � .1=� [0] / [n] for all sufficiently

large n. Since f is not a polynomial, there exist infinitely many such n with an ¤ 0, and
for these jan [�][1][j �] [.�][0][/][n][. One has][ h.a][n][/][ D][ h.a] n [�][1][/][ as a consequence of the product formula.]

It follows that h.an/ D h.an [�][1][/][ �] [log] [j][a] n [�][1][j �] [n] [log] [�][0][, in contradiction to our assumption.]



n [�][1][j �] [.�][0][/][n][. One has][ h.a][n][/][ D][ h.a] n [�][1]



n [�][1][/][ �] [log] [j][a] n [�][1]



It follows that h.an/ D h.an [�][1][/][ �] [log] [j][a] n [�][1][j �] [n] [log] [�][0][, in contradiction to our assumption.]

Suppose now �< 1, and choose �<  - [0] < 1. Then, for all n0  - 0, there exists an
n - n0 such that janj - .1=� [0] / [n] . Hence h.an/ - log janj - n log.1=� [0] / again yields a
contradiction.



We also require the notion of Cartier operators in the next proof.



**Definition 6.3.** For every r 2 †k, we define a _Cartier operator_ �r W Q�z� ! Q�z� by



�r �X [1]



anz [n][�]



aknCr z [n] :



D



1
X



nD0



nD0



Note that if p.z/ 2 QŒz�, then deg.�r .p.z/// � .deg p/=k. Moreover, if j   - 1, then
a short computation yields


�r �p.z/f .z [k][j] /� D �r .p.z// � f .z [k][j] [�][1] /:


**Proposition** **6.4.** _Let_ f .z/ 2 Q z _be_ k _-Mahler_ _and_ _let_ d.z/ 2 QŒz� _be_ _its_ k _-Mahler_
_denominator. If_ - 2 Q _is a root of_ �d�.z/ _, and_ j�j _is an absolute value on_ Q _with_ 0 < j�j < 1 _,_
_then the radius of convergence of_ f .z/ _with respect to this absolute value is strictly less_
_than_ 1 _._


_Proof._ Let us first consider a minimal homogeneous equation associated with f .z/:


p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0: (6.1)


By minimal, we mean that p0.z/pd .z/ ¤ 0, that d is minimal, and that p0.z/;: : :;pd .z/
2 QŒz� are relatively prime. If f .z/ D 0, then we can take d D 0 and p0.z/ D 1. Thus
also d.z/ D 1 and the claim is trivially true. We may assume f .z/ ¤ 0, so that d - 1.


A height gap theorem for coefficients of Mahler functions 2543


As in Section 4, we can assume that there exists a number field K containing � and
all coefficients of f .z/ as well as the coefficients of the polynomials p0.z/; : : : ; pd .z/.
Further, j�j on K arises from a place v of K, and Cv is the algebraic closure of the completion Kv, with K denoting the algebraic closure of K inside Cv.

We claim that f .z/;: : :;f .z [k][d] [�][1] / are linearly independent over K.z/. By way of contradiction, suppose that this is not the case. Then there exist q0.z/; : : : ; qd �1.z/ 2 KŒz�,
not all zero, such that


q0.z/f .z/ C ���C qd �1.z/f .z [k][d] [�][1] / D 0:



Since the coefficients of q0.z/; : : : ; qd .z/ are all algebraic over Q, we can assume
q0.z/; : : : ; qd .z/ 2 QŒz�. Let t 2 ¹0; : : : ; d - 1º be minimal with qt .z/ ¤ 0, say qt .z/ D
PjMDm [b][j][ z][j] [with][ b][m][,][ b][M] [¤][ 0][. Let][ m][ D][ P][1] �D0 [k][�][m][�] [with][ m][�] [2][ †][k] [be the base-][k][ expan-]

sion of m (with all but finitely many m� being zero). Setting � D �mt ı ���ı �m0, we
see �.qt .z// ¤ 0. Then

�.qt .z//f .z/ C ���C �.qd �1.z//f .z [k][d] [�][1][�][t] / D 0


is a k-Mahler equation for f .z/, contradicting the minimality of d . Therefore
f .z/; : : : ; f .z [k][d] [�][1] / must be linearly independent over K.z/, as claimed.



Now
0



f .z/



1



f .z [k] / 1

::: CA
f .z [k][d] /



:::
f .z [k][d] [�][1] /



0


B@



B@



CA D A.z/



with




- [p][1][.z/] - [p][2][.z/] ��� - [p][d] [�][1][.z/] - [p][d][ .z/]
p0.z/ p0.z/ p0.z/ p0.z/
1 0 ��� 0 0



1

CCCCCCCA



0



0 1 ::: ::: :::
::: ::: ::: 0 :::
0 ��� 0 1 0



A.z/ D



BBBBBBB@



2 GLd .K.z//:



By Corollary 4.4, we see that


f .� [k][n] /; f .� [k][n][C][1] /; : : : ; f .� [k][n][C][d] [�][1] /


are linearly independent over K, as long as n is large enough, say n � n0.

Now, iterating (6.1), we obtain an equation of the form


r0.z/f .z/ C r1.z/f .z [k][n0] / C ���C rd .z/f .z [k][n0][C][d] [�][1] / D 0; (6.2)


where we assume without any loss of generality that r0.z/;: : :;rd .z/ 2 KŒz� are relatively
prime. We claim that f .z/ has a pole at �. Let us assume by contradiction that f .z/ is
well-defined at �. Since d.�/ D 0, it follows that r0.�/ D 0 and we get


r1.�/f .� [k][n0] / C ���C rd .�/f .� [k][n0][C][d] [�][1] / D 0:


B. Adamczewski, J. Bell, Daniel Smertnig 2544


Since f .� [k][n0] /; : : : ; f .� [k][n0][C][d] [�][1] / are linearly independent over K, all the ri .z/ should
vanish at �, contradicting the fact that they are relatively prime. Hence, f .z/ has a pole
at � and its radius of convergence is therefore less than 1.


We now have the ingredients to characterize Mahler functions with h.an/ 2 o.n/.

_Proof of_ _Theorem_ 6.1 _._ Let f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] [be][ k][-Mahler.]

(a))(c) Suppose h.an/ 2 o.n/. By Lemma 6.2 the series f .z/ has radius of convergence at least 1 with respect to every absolute value j�j on Q.

(c))(b) Suppose now f .z/ has radius of convergence at least 1 with respect to every
absolute value j�j on Q. Let d.z/ 2 QŒz� be the k-Mahler denominator of f .z/. Suppose
there exists � 2 Q X ¹0º with d.�/ D 0 such that � is _not_ a root of unity. By Kronecker’s
Theorem there exists an absolute value j�j on Q for which j�j < 1. By Proposition 6.4,
the series f .z/ has radius of convergence strictly less than 1 for this absolute value, a
contradiction.

(b))(d) Suppose all roots of the k-Mahler denominator d.z/ 2 QŒz� of f .z/ are
contained in ¹0º [ U. Then h.an/ 2 O.log [2] n/ by Proposition 5.2 (2).

(d))(a) Clearly h.an/ 2 O.log [2] n/ implies h.an/ 2 o.n/.


**7.** **Second gap: characterization of regular Mahler functions**


In this section, we characterize Mahler functions f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] [with][ h.a][n][/]

2 o.log [2] n/. The following result also proves case (b) of Theorem 1.2.

**Theorem** **7.1.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] _[be]_ _[a]_ [k] _[-Mahler]_ _[function.]_ _[The]_ _[following]_

_statements are equivalent._

(a) h.an/ 2 o.log [2] n/ _._


(b) _Every non-zero root of the_ k _-Mahler denominator of_ f .z/ _belongs to_ Uk _._


(c) _The power series_ f .z/ _is_ k _-regular._


(d) h.an/ 2 O.log n/ _._


We already know that if h.an/ 2 o.log [2] n/, then every root � of the k-Mahler denominator d.z/ of f .z/ is in ¹0º [ U. The brunt of the work in this section lies in showing

- 2 ¹0º [ Uk, that is, if � ¤ 0, then � [k][j] ¤ � for all j - 0. This requires a careful analysis
of the asymptotics of f .z/ at such a hypothetical root of d.z/ to establish a contradiction.

We start with some estimates.

**Lemma 7.2.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ R][�][z][�] _[be a power series with non-negative coef-]_

_ficients._ _Suppose_ _there_ _exists_ c 2 R>0 _with_ an - n [c][ log][ n] _for_ _all_ _sufficiently_ _large_ n _._ _Let_
c [0] ; " 2 R>0 _with_ c [0] - 2c _. Then there exists_ t0 2 Œ0; 1/ _such that_



1
X


nDdm log [2] me



ant [n] < " _for all_ t 2 Œt0; 1/ _and_ m � c [0] =.1 � t/:


A height gap theorem for coefficients of Mahler functions 2545


_Proof._ By assumption, for large n,


ant [n]              - exp.c log [2] n C n log t/:


We will show that, for sufficiently large m (ensured by choice of t0) and n � m log [2] m,


c log [2] n C n log t                - [1] 2 [n][ log][ t:] (7.1)


We first show how to conclude the proof using (7.1). We have ant [n] - t [n=2] and




[t/t] [d][m][ log][2][ m][e][=2]

< [2t] [d][m][ log][2][ m][e][=2]
1 � t 1 � t




         1 � t



1
X


nDdm log [2] me



ant [n] - [t] [d][m][ log][2][ m][e][=2]

~~[p]~~




[m][ log][2][ m][e][=2]

D [.1][ C p][t/t] [d][m][ log][2][ m][e][=2]
1 � ~~[p]~~ t 1 � t



We need to bound the right side by a constant. Using m � c [0] =.1 � t/ and t 2 Œ0; 1/, we
have




- 2t dm log2 me=2




- - c0

 - log 2 C [c][0][ log][ t]
2.1 � t/ [log][2] 1 �



log



1 � t



1 � t





 - log.1 � t/: (7.2)



Recall limt !1 log t=.1 � t/ D �1 and log [2] .c [0] =.1 � t// � log [2] .1 � t/ for t ! 1 [�] . Hence
the right side of (7.2) tends to �1 as t ! 1 [�] . Choosing t0 2 Œ0; 1/ sufficiently close to 1,
we get



1
X


nDdm log [2] me



ant [n] - " for t 2 Œt0; 1/ and m � c [0] =.1 � t/.



It remains to show the bound in (7.1). The latter is equivalent to c log [2] nC [1] 2 [n] [log] [t][ �] [0][.]

Since log t - t - 1 ��c [0] =m, it suffices to show



c log [2] n � n 2m [c][0] [�] [0] for n � m log [2] m: (7.3)



We first show this for n D m log [2] m. Now

c log [2] .m log [2] m/ � m.log [2] m/ 2m [c][0] [�] [.c][ �] [c][0][=2/][ log][2][ m]



as a function in m for m ! 1, and c � c [0] =2 is negative by choice of c [0] . Thus, for sufficiently large m, we have c log [2] .m log [2] m/ � m.log [2] m/ 2m [c][0] [�] [0][. We can ensure a large]

enough m by choosing t0 2 Œ0; 1/ sufficiently close to 1.



Now, set g.n/ WD c log [2] n and h.n/ WD n [c][0]



2m [c][0] [. Then][ g][0][.n/][ D] [2c][ log] n [ n], and hence



2c

g [0] .m log [2] m/ D [2c][ log][ m][ C] m log [ 2c][ log][2] m [.][log][2][ m/] - m log m [�]



Thus, choosing m sufficiently large, we may also ensure

g [0] .m log [2] m/ � h [0] .m log [2] m/ D 2m [c][0] [�]


Since g.n/ is concave for n � exp.1/, this ensures g.n/ � h.n/ for n � m log [2] m. This
proves (7.1) and ends the proof of the lemma.


B. Adamczewski, J. Bell, Daniel Smertnig 2546


**Lemma 7.3.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ R][�][z][�] _[be a power series with non-negative coef-]_

_ficients. Let_ a 2 R�0 _and_ b; c 2 R>0 _. Assume that there exist a sequence_ .tj /j �0 ! 1 _in_
Œ0; 1/ _and_ m0 2 Z�0 _such that_


f .tj / � .1 � tj / [a] exp.c log [2] m/tj [mb] _for all_ j       - 0 _and_ m � m0 _._


_Then there exist_ c [0] 2 R>0 _and infinitely many_ n � 1 _with_ an - exp.c [0] log [2] n/ _._


_Proof._ Without any loss of generality we can assume that there exists a constant c [0] - 2c
such that an � exp.c [0] log [2] n/ for all sufficiently large n. Indeed, otherwise the result holds
trivially. By the previous lemma, for all sufficiently large j and m � 3c [0] =.1 � tj /, we have



1
X


nDdm log [2] me



antj [n] [�] [1:]



Let mj D d3c [0] =.1 � tj /e and



�.1 � tj / [a] exp.c log [2] mj /t




- D a log.1 � tj / C c log [2] mj C mj b log tj :



Aj D log



mj b
j



Then, for sufficiently large j,


bmj log [2] mj c
X


nD0



antj [n] [�] [exp][.A][j][ /][ �] [1:]



Since - 3c0

C 1
1 � tj




- 3c [0]
b log tj  - mj b log tj  - b log tj ;

1 � tj




- 3c [0]
b log tj  - mj b log tj  


and ..log tj /=.1 � tj //j �0 ! �1, we find .mj b log tj /j �0 ! �3c [0] b. Since we have
log [2] .1=.1 � tj // D log [2] .1 � tj / and therefore log [2] mj - log [2] .1 � tj /, we see that Aj c log [2] mj . Choosing j sufficiently large, we may assume

Aj               - [c]

2 [log][2][ m][j][ :]


Therefore, again restricting to large enough j for the last inequality,



bmj log [2] mj c
X


nD0



antj [n] [�] [exp][ A][j] [�] [1][ �] [exp]




- c 
:

4 [log][2][ m][j]



By the pigeonhole principle, there exists 0 � nj - mj log [2] mj such that




=.1 C mj log [2] mj /:



anj - exp




- c
4 [log][2][ m][j]



Thus



log anj - [c] 4 [log][2][ m][j] [�] [log][.m][j] [log][2][ m][j] [C][ 1/][ �] [c] 4 [log][2][ m][j][ :]


A height gap theorem for coefficients of Mahler functions 2547


We may assume log anj - 8 [c] [log][2][ m][j][ . To finish, since][ n][j] [�] [m][j] [log][2][ m][j][, we have]


log [2] nj            - log [2] .mj log [2] mj / � log [2] mj :

We may take log [2] nj - 2 log [2] mj, so that log anj - 16c [log][2][ n][j][ . Since log] [a][n][j] [�] 8 [c] [log][2][ m][j]
and .mj /j �0 ! 1, also .nj /j �0 ! 1. Thus there are in fact infinitely many distinct
such nj .


**Lemma 7.4.** _Let_ - 2 C _with_ - [k] D � _. Let_ p.z/ 2 CŒz� _with_ p.0/ D 1 _and_ p.�/ ¤ 0 _. Then_
_there exists_ c 2 R>0 _such that, for all_ t 2 Œ0; 1/ _with_ p.�t [k][n] / ¤ 0 _for all_ n � 0 _,_



ˇˇˇ� Y [1]

nD0



p.�t [k][n] /��1 - j1 � t jc:

ˇˇˇ



_Proof._ The proof is the same as the one of the lower bound in [2, Lemma 9.5 and Proposition 9.2]. Let ˛1; : : : ; ˛s denote the roots of p.z/ (with multiplicity). Then


p.z/ D .1 � ˛1 [�][1][z/][ ���] [.1][ �] [˛] s [�][1][z/:]



It suffices to show the claim for 1 � ˛1 [�][1][z][. Suppose][ t] [2][ Œ0; 1�] [is such that][ �t] [k][n] [¤][ ˛][1] [for]

all n � 0. Then the infinite product [Q] n [1] D0 [.1][ �] [˛] 1 [�][1][t] [k][n][/][�][1] [converges, and]



It suffices to show the claim for 1 � ˛ [�][1]



1 [�][1][t] [k][n][/][�][1] [converges, and]



nD0 [.1][ �] [˛] 1 [�][1]



1
Y



exp.�j˛1 [�][1][j][t] [k][n][/:]



ˇˇˇˇ



1
Y


nD0



1
Y


nD0



nD0



1

      
1 � ˛1 [�][1][�t] [k][n] ˇˇˇˇ



1

[�]
1 C j˛1 [�][1][j][t] [k][n]



Then, by [2, Lemma 9.4],



1
Y


nD0



1

       
exp.�j˛1 [�][1][j][t] [k][n][/][ �] [exp] �j˛1 [�][1][j][.1][ �] [1=k/][�][1] X

nD1



t [n]


n




D .1 � t/



j˛1 [�][1] jk

k�1 :



Let B.�;r/ � C, respectively B.�; r/ � C, denote the open, respectively closed, disc
of radius r 2 R�0 with center � 2 C.


**Lemma** **7.5** (Special case of [2, Lemma 10.2]). _Let_ d 2 Z>0 _,_ _let_ - 2 C X ¹0º _be_ _such_
_that_ - [k] D � _, and let_ AW B.0; 1/ ! C [d] [�][d] _be a continuous, matrix-valued function. Assume_
_that_ w.z/ 2 C z _satisfies the equation_

       -        - [d]

w.�/ D A.�/w.� [k] / _for all_          - 2 B.0; 1/ _._


_Assume also that the following properties hold._


(i) _The coordinates of_ w.z/ _are analytic in_ B.0; 1/ _._


(ii) _The matrix_ A.�/ _is_ not _nilpotent._

(iii) _The set_ ¹w.�/ W � 2 B.0; 1/º _is not contained in a proper vector subspace of_ C [d] _._


_Then there exist_ c 2 R>0 _and a sequence_ .tj /j �0 ! 1 _in_ Œ0; 1/ _such that_


kw.tj �/k > j1 � tj j [c] _for all_ j             - 0:


B. Adamczewski, J. Bell, Daniel Smertnig 2548


_Proof._ This is [2, Lemma 10.2] in the special case - D 0. We do not assume w.z/ to
be continuous in B.0; 1/, but this assumption is never used in the proof and is therefore
superfluous.


**Lemma 7.6.** _Let_ b 2 Z>0 _and_ a _,_ a [0] 2 R _with_ a [0] - a - 0 _. Then there exists_ t0 2 Œ0; 1/
_such that_

.1 � t [1=b] / [a]           - .1 � t/ [a][0] _for all_ t 2 Œt0; 1/ _._


_Proof._ For t 2 Œ0; 1/ we have



1 � t D .1 � t [1=b] /



b�1
X


i D0



t [i=b] - b.1 � t [1=b] /:



Moreover, .1 � t/ [a][0][�][a] < 1=b [a] for t sufficiently close to 1. Then


.1 � t/ [a][0]
.1 � t [1=b] / [a]           - .1 � t/ [a][0][�][a] b [a] [> .1][ �] [t/][a][0][:]


Armed with these estimates, we can finally prove a further restriction on the roots of
the k-Mahler denominator. This is the key step in the current section. The arguments are
in many aspects very similar to those used by Adamczewski and Bell [2, §11].

**Proposition 7.7.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ C][�][z][�] _[be a]_ [ k] _[-Mahler series that is analytic in]_

B.0; 1/ _. Let_ - 2 U _with_ - [k][j0] D � _for some_ j0 - 1 _, and let_ l D k [j][0] _. Suppose there exists_
_an_ l _-Mahler equation_


p0.z/f .z/ D p1.z/f .z [l] / C ���C pd .z/f .z [l] [d] /;


_with_ p0.z/; : : : ; pd .z/ 2 CŒz� _coprime, with_ p0.z/pd .z/ ¤ 0 _, and such that_ p0.�/ D 0 _._

_Then there exist_ a; b; c 2 R>0 _,_ m0 _,_ n0 2 Z�0 _, and a sequence_ .tj /j �0 ! 1 _in_ Œ0; 1/
_such that_



ˇˇˇ



1
X


nD0



anCn0.�tj / [n][ˇˇ] ˇ � .1 � tj / [a] exp.b log [2] m/tj [mc] _for all_ j - 0 _and_ m � m0 _._



_Proof._ Applying Lemma 3.1, there exist n0 � 0 and q0.z/;: : :;qd C1.z/ 2 CŒz� such that
an0 ¤ 0 and



anCn0 z [n]



f0.z/ D



1
X



satisfies



nD0


q0.z/f0.z/ D q1.z/f0.z [l] / C ���C qd C1f0.z [l] [d] [C][1] /;



with q0.0/ D 1, q0.�/ D 0, and qi .�/ ¤ 0 for some i 2 ¹1; : : : ; d C 1º.

Let �i 2 Z�0 be the order of vanishing of qi .z/ at �. Define



r WD min



² �i C .i - 1/�0

W i 2 1; : : : ; d C 1
i



³

2 Q�0:


A height gap theorem for coefficients of Mahler functions 2549


Since �0 - 0 and �i D 0 for some i 2 ¹1; : : : ; d C 1º, we have r < �0. Defining



g.z/ WD f0.�z/



1
Y


nD0



q0.�z [l] [n] /
.1 � z [l] [n] / [r]



we obtain


d C1

g.z/ D X


i D1



1
ri .z/g.z [l] [i] / with ri .z/ D qi .�z/
.1 � z/ [r]



i�1
Y


nD1



q0.�z [l] [n] /
.1 � z [l] [n] / [r] [2][ C][.z/:]



In the expression for ri .z/, the denominator has roots at every ! 2 C for which ! [l] [i] [�][1] D 1.
If ! ¤ 1, then r < �0 guarantees that ri .z/ does not actually have a pole at !. For ! D 1,
this is ensured by ir - �i C .i - 1/�0. Thus, all ri .z/ are in fact polynomials. Moreover,
by choice of r, there exists an i0 2 ¹1; : : : ; d C 1º such that ri0 .1/ ¤ 0.


**Claim.** _There exist_ a 2 R>0 _and a sequence_ .tj /j �0 ! 1 _in_ Œ0; 1/ _with_


jg.tj /j � .1 � tj / [a] :


_Proof_ _of_ _Claim._ First we deal with the degenerate case in which g.z/ is constant. Then
g.z/ D g.0/ and from the definition of g we see g.0/ ¤ 0 since f0.0/ ¤ 0 and q0.0/ D 1.
Choosing a D 1, any sequence .tj /j �0 ! 1 in Œ0; 1/ satisfies jg.tj /j - 1 � tj for sufficiently large j . From now on we may assume that g.z/ is _not_ constant.

We are going to apply Lemma 7.5. Denote by k�k the maximum norm with respect
to j�j. Let w.z/ D .g.z/; g.z [l] /; : : : ; g.z [l] [d] // [T] and



0



BBBBBBBBB@



1

CCCCCCCCCA



A.z/ D



r1.z/ r2.z/ : : : rd �1.z/ rd .z/ rd C1.z/
1 0 : : : 0 0 0
0 1 : : : 0 0 0
::: 0 ::: ::: ::: :::
::: ::: : : : 1 0 0
0 0 : : : 0 1 0



2 C.z/ [.d] [C][1/][�][.d] [C][1/] :



Then w.z/ D A.z/w.z [l] /. The coordinates of A.z/ are polynomials and hence of course
continuous. We verify the conditions of Lemma 7.5.

(i) The coordinates of w.z/ are analytic in B.0; 1/ since g.z/ is analytic in B.0; 1/.
(ii) The characteristic polynomial of A.z/ is


y [d] [C][1]         - r1.z/y [d] ����� rd C1.z/ 2 C.z/Œy�:


Since ri0 .1/ ¤ 0, the matrix A.1/ is not nilpotent.

(iii) Suppose that S D ¹w.�/ W � 2 B.0; 1/º is contained in a proper subspace of C [d] .
Then there exist ˛0;: : :;˛d 2 C, not all zero, such that ˛0g.�/ C ���C ˛d g.� [l] [d] / D 0 for
all � 2 B.0;1/. Since g.z/ is analytic in B.0;1/ this forces ˛0g.z/ C ���C ˛d g.z [l] [d] / D 0.
But then g.z/ is constant by [2, Lemma 7.9], a contradiction. Hence the set S is not
contained in a proper subspace of C [d] .


B. Adamczewski, J. Bell, Daniel Smertnig 2550


Applying Lemma 7.5, there exist a 2 R>0 and a sequence .tj /j �0 ! 1 in Œ0; 1/ such
that

kw.tj /k > .1 � tj / [a] for all j             - 0:


Restricting to a subsequence and making a substitution, we may assume that there exists
i 2 Œ0; d� and b D l [i] such that jg.tj /j > .1 � tj [1=b] / [a] for j - 0. Applying Lemma 7.6 and

replacing a by a slightly larger constant, we may actually take jg.tj /j > .1 � tj / [a] for all
j - 0. (Claim)


By the result of Mahler (see Example (d) in Section 2), there exists a constant c 2 R>0
such that, for some m0 - 0,



1
Y


nD0



.1 � tj [l] [n][/][�][1] [�]



j [l] [n][/][�][1] [�]



1
X


nDm0



exp.c log [2] n/tj [n][:]



Thus
1
Y


nD0



j [l] [n][/][�][1] [�] [exp][.c][ log][2][ m/t] j [m]



.1 � t [l] [n]



j for all m � m0.



The lower bound for g.z/ together with the fact that f0.z/ is analytic in B.0; 1/
implies q0.�tj [l] [n][/][ ¤][ 0][ for all][ n][ �] [0][. By Lemma][ 7.4][, there exists][ a][0] [2][ R][>0] [such that]



 - .1 � tj /a0 for j large enough.
ˇˇˇˇ



.1 � tj [l] [n][/][�][0]



q0.�tj [l] [n][/]



ˇˇˇˇ



1
Y


nD0



With b D �0 � r - 0, we conclude, for m � m0, that



.1 � tj [l] [n][/][r]

q0.�tj [l] [n][/]



jf0.tj �/j D jg.tj /j �

ˇˇˇˇ



1
Y


nD0



 - .1 � tj /aCa0 exp.cb log2 m/tjmb:
ˇˇˇˇ



**Proposition 7.8.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] _[be]_ [ k] _[-Mahler and suppose that]_ [ h.a][n][/][ 2]

o.log [2] n/ _. Then the roots of the_ k _-Mahler denominator of_ f .z/ _are contained in_ ¹0º [ Uk _._



_Proof._ Let d.z/ be the k-Mahler denominator of f .z/. Suppose that � 2 Q X ¹0º is such
that d.�/ D 0. Then � 2 U by Theorem 6.1. We have to show � [k][j] ¤ � for all j - 1.

Suppose to the contrary that � [k][j0] D � for some j0 � 1. Let l D k [j][0] . Then f .z/ is also
l-Mahler by Lemma 3.2. Let p0.z/;: : :;pd .z/ 2 QŒz� be coprime, with p0.z/pd .z/ ¤ 0,
such that

p0.z/f .z/ D p1.z/f .z [l] / C ���C pd .z/f .z [l] [d] /:


Since this is also a k-Mahler equation for f .z/, the k-Mahler denominator d.z/ divides
p0.z/, hence p0.�/ D 0. Fix any embedding Q,! C, and thereby an archimedean absolute value on Q. We apply Proposition 7.7 to conclude that there exist a; b; c 2 R>0,
m0; n0 2 Z�0, and a sequence .tj /j �0 ! 1 in Œ0; 1/ such that


jf0.�tj /j � .1 � tj / [a] exp.b log [2] m/tj [mc] for all j      - 0 and m � m0,


A height gap theorem for coefficients of Mahler functions 2551



where f0.z/ D [P] n [1] D0 [a][n][C][n] 0 [z][n][. Since][ P][1] nD0 [j][a][n][C][n] 0 [j][t] [n] [�j][f][0][.�t/][j][ for][ t] [2][ Œ0; 1/][, the con-]

ditions of Lemma 7.3 are satisfied for [P] n [1] D0 [j][a][n][C][n] 0 [j][z][n][.] [Thus] [there] [exist] [c][0] [2][ R][>0] [such]



where f0.z/ D [P] n [1]




[1]

nD0 [a][n][C][n] 0 [z][n][. Since][ P][1] n



ditions of Lemma 7.3 are satisfied for [P] n [1] D0 [j][a][n][C][n] 0 [j][z][n][.] [Thus] [there] [exist] [c][0] [2][ R][>0] [such]

that janj � exp.c [0] log [2] n/ infinitely often. Thus h.an/ 62 o.log [2] n/; a contradiction.



Once we know that all roots of the k-Mahler denominator of f .z/ are contained in
¹0º [ Uk it is not hard to show that f .z/ is k-regular. This was shown by Dumas [23,
Théorème 30]; see also [16, Proposition 2]. We recall the proof.

Keep in mind that Uk consists of all roots of unity � for which � [k][j] ¤ � for all j  - 1.
In particular, 1 62 Uk. By [2, Proposition 7.8], the infinite product



1
Y .1 � - [�][1] z [k][n] / [�][1]



nD0


is k-regular for � 2 Uk.

**Proposition 7.9.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] _[be a]_ [ k] _[-Mahler series and suppose that]_

h.an/ 2 o.log [2] n/ _. Then_ f .z/ _is a_ k _-regular power series._


_Proof._ Since every polynomial is k-regular, and sums of k-regular sequences are kregular, it suffices to show the claim for [P] n [1] D0 [a][n][C][n] 0 [z][n][ for some][ n][0] [�] [0][. By Lemma][ 3.1]

we may therefore assume d.0/ D 1 for the k-Mahler denominator d.z/ of f .z/. By Proposition 7.8, all roots of d.z/ are contained in Uk. By Theorem 3.8 we can write


g.z/
f .z/ D Q1

nD0 [d][.z][k][n][/]


with a k-Becker series g.z/. By Theorem 3.7, the series g.z/ is k-regular. Because



1
Y .1 � - [�][1] z [k][n] / [�][1]



nD0


is k-regular for - 2 Uk, and products of k-regular series are k-regular, also f .z/ is
k-regular.


Allouche and Shallit [9, Theorem 2.10] show janj 2 O.n [c] / for a C-valued k-regular
sequence. A similar argument bounds the height of the coefficients.

**Lemma 7.10.** _If_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] _[is]_ [ k] _[-regular, then]_ [ h.a][n][/][ 2][ O.][log][ n/] _[.]_

_Proof._ For n 2 Z�0, we recall that hnik 2 † [�] k [is the canonical base-][k][ expansion of][ n][. By]

Theorem 3.5 there exists a linear representation .u; �; v/ (of some dimension d 2 Z�0)
such that an D u�.hnik/v for all n 2 Z�0. Moreover, using basic properties of the logarithmic Weil height (see [45, Chapter 3]), we deduce that


h.u�.w/v/ 2 O.jwj/ for w 2 † [�] k [.]


Noting that jhnikj 2 O.log n/, we obtain h.an/ 2 O.log n/.


At this point, we are ready to prove Theorem 7.1.


B. Adamczewski, J. Bell, Daniel Smertnig 2552


_Proof of Theorem_ 7.1 _._ Let f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] [be a][ k][-Mahler function.]

(a))(b) Suppose h.an/ 2 o.log [2] n/. By Proposition 7.8 all roots of the k-Mahler
denominator of f .z/ are contained in ¹0º [ Uk.

(b))(c) Suppose that all roots of the k-Mahler denominator are contained in
¹0º [ Uk. Then f .z/ is k-regular by Proposition 7.9.

(c))(d) Suppose f .z/ is k-regular. Then h.an/ 2 O.log n/ by Lemma 7.10.
(d))(a) Clearly h.an/ 2 O.log n/ implies h.an/ 2 o.log [2] n/.


**8.** **Third gap: word-convolution products of automatic sequences**


In this section, we characterize Mahler functions f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] [with][ h.a][n][/]

2 o.log n/. The arguments are similar to the ones used in [15, 18]. As before, we actually
prove a more extensive characterization involving a structural property.

Before stating the main result of this section, we first recall the definition of the wordconvolution product following [18].


**Definition 8.1.** Given two sequences of complex numbers .a.n//n�0 and .b.n//n�0, their
_word-convolution product_ is the sequence a ?w b defined by



a ?w b.n/ D



s
X


j D0



a.Œi1 ��� ij �k/b.Œij C1 ��� is�k/;



where hnik D i1 ��� is 2 † [�] k [.]


We also need the notion of tame semigroup of matrices.


**Definition 8.2.** Let d be a positive integer. A semigroup � - K [d] [�][d] of matrices is _tame_
if all eigenvalues of all matrices A 2 � are contained in ¹0º [ U.


We are now ready to state the main result of this section. We already know that a kMahler function with h.an/ 2 O.log n/ is k-regular. The sequence .an/n�0 of coefficients
therefore has a minimal linear representation .u; �; v/ by Theorem 3.5.

**Theorem** **8.3.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] _[be]_ _[a]_ [k] _[-Mahler]_ _[function.]_ _[The]_ _[following]_

_statements are equivalent._


(a) h.an/ 2 o.log n/ _._


(b) _For_ _every_ _minimal_ _linear_ _representation_ .u; �; v/ _of_ .an/n�0 _,_ _the_ _matrix_ _semigroup_

�.† [�] k [/] _[ is tame.]_

(c) _The_ _sequence_ .an/n�0 _is_ _a_ Q _-linear_ _combination_ _of_ _word-convolution_ _products_ _of_

k _-automatic sequences._


(d) h.an/ 2 O.log log n/ _._


Our first goal is to use the additional restriction h.an/ 2 o.log n/ to obtain a restriction
on the possible eigenvalues of the matrices �.w/. The following lemma is similar to

[15, Lemma 2.3].


A height gap theorem for coefficients of Mahler functions 2553


**Lemma 8.4.** _Let_ .an/n�0 _be a_ k _-regular sequence in_ Q _, with a minimal linear represen-_
_tation_ .u; �; v/ _. Suppose_ h.an/ 2 o.log n/ _. Then the finitely generated matrix semigroup_
�.† [�] k [/] _[ is tame.]_



_Proof._ By definition of the linear representation, we have aŒw�k D u�.w/v for all w 2 † [�] k



_Proof._ By definition of the linear representation, we have aŒw�k D u�.w/v for all w 2 †k [.]

Since Œw�k 2 O.k [j][w][j] / for all w 2 - [�] k [,] [our] [assumption] [on] [the] [sequence] [translates] [into]

h.u�.w/v/ 2 o.jwj/.

Write d for the dimension of .u; �; v/. If d D 0, the claim is trivially true. Let
d - 0. Suppose there exist a word w 2 - [�] k [and] [�] [2] [Q][ X ¹][0][º] [not] [a] [root] [of] [unity] d �1 [such]

that - is an eigenvalue of �.w/. Then there exists a non-zero vector v0 2 Q with



d �1

that - is an eigenvalue of �.w/. Then there exists a non-zero vector v0 2 Q with

�.w/v0 D �v0. By minimality of the linear repres ~~d~~ entation, there exist�1 w1; : : : ; wd 2 † [�] k
such that �.w1/v; : : : ; �.wd /v form a basis of Q . Let ˛1; : : : ; ˛d 2 Q be such that



~~d~~ �1

such that �.w1/v; : : : ; �.wd /v form a basis of Q . Let ˛1; : : : ; ˛d 2 Q be such that

v0 D ˛1�.w1/v C ���C ˛d �.wd /v. Again by minimality, the set ¹u�.w [0] / W w [0] 2 - [�][º]



Q ~~1~~ �d . Therefore there exists w0 2 †�k [such that][ u�.w][0][/v][0] [¤][ 0][.]

Now



k [º]



spans Q



d
X



˛i u�.w [0] w [n] wi /v D u�.w [0] /�.w [n] /v0 D � [n] u�.w [0] /v0 ¤ 0:



iD1


Since - is not a root of unity, there exists an absolute value j�j on Q with j�j - 1. We
conclude that there exists an i 2 ¹1; : : : d º with

j˛i u�.w [0] w [n] wi /vj �j�j [n]              - [j][u�.w][0][/v][0][j]

d
for infinitely many n � 0. Hence there exists c [0] 2 R>0 such that, for these n � 0,

h.u�.w [0] w [n] wi /v/ � log ju�.w [0] w [n] wi /vj � nc [0] :


This is a contradiction.


Tame semigroups afford a particular block diagonal decomposition.



~~d~~ �d

**Lemma** **8.5.** _Let_ - - Q _be_ _a_ _finitely_ _generated_ _tame_ _semigroup._ _Then_ _there_ _exist_

d1;: : :;dr 2 Z�0 _with_ d D d1 C ���C dr _, finite semigroups_ �i 2 Qdi �di _for_ i 2 ¹1;: : :;rº _,_



**Lemma** **8.5.** _Let_ - - Q



d1;: : :;dr 2 Z�0 _with_ d D d1 C ���C dr _, finite semigroups_ �i 2 Qdi �di _for_ i 2 ¹1;: : :;rº _,_

_and a matrix_ T 2 GLd .Q/ _such that_



~~d~~ 1�dr


~~d~~ 2�dr


~~d~~ 3�dr



1

CCCCCCCA



:



::: ::: ::: ::: :::

0 0 0 : : : �r



~~d~~ 1�d2 Q



�1 Q



~~d~~ 1�d3 : : : Q

~~d~~ 2�d3 : : : Q



0 �2 Q



T [�][1] �T 


0

BBBBBBB@



0 0 �3 : : : Q ~~d~~ 3�dr



:::



:::



~~d~~ �d, then �.†�



_Proof._ If - spans Q, then �.†k [/] [is] [finite] [[][18][,] [Lemma] [4]] [and] [we] [are] [done.] [Other-]

wise, we iterate [18, Lemma 5] to get a block-upper-triangular decomposition with finite
semigroup diagonals.



_Proof._ If - spans Q



The arguments in the following proof are similar to [15, Theorem 2.6].


B. Adamczewski, J. Bell, Daniel Smertnig 2554



_Proof of Theorem_ 8.3 _._ Let f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] [be][ k][-Mahler.]

(a))(b) Suppose h.an/ 2 o.log n/. Then .an/n�0 is k-regular by Theorem 7.1.
Lemma 8.4 implies that �.† [�][/][ is tame.]



_Proof of Theorem_ 8.3 _._ Let f .z/ D [P] n [1]



Lemma 8.4 implies that �.†k [/][ is tame.]

(b))(d) Let .u; �; v/ be a minimal linear representation of the k-regular sequence
.an/n�0. Suppose �.† [�][/] [is] [tame.] [We] [have] [to] [show] [h.a][n][/] [2] [O.][log log][ n/][.] [For] [this,] [it]



.an/n�0. Suppose �.†k [/] [is] [tame.] [We] [have] [to] [show] [h.a][n][/] [2] [O.][log log][ n/][.] [For] [this,] [it]

suffices to show h.u�.w/v/ 2 O.log jwj/ for non-empty words w 2 † [�] k [.] [We] [can] [apply]

Lemma 8.5. Thus, there exists a finite semigroup � of block-diagonal matrices such that,
after a change of basis, for every w 2 - [�] k [the] [matrix] [�.w/] [is] [of] [the] [form] [D][ C][ N] [with]

D 2 � and N strictly upper triangular. We may assume that � contains the identity matrix.
Since †k is finite, there exists a finite set N of strictly upper triangular matrices such that
�.†k/ � - C N .
Let w D a1 ��� al 2 † [�] [with][ a][1][; : : : ; a][l] [2][ †][k][, and let][ �.a][i] [/][ D][ D][i] [C][ N][i] [with][ D][i] [2][ �]



Let w D a1 ��� al 2 †k [with][ a][1][; : : : ; a][l] [2][ †][k][, and let][ �.a][i] [/][ D][ D][i] [C][ N][i] [with][ D][i] [2][ �]

and Ni 2 N . For J �¹1; : : : ; lº with J D ¹j1 < ��� < jr º define



bJ D uD1 ��� Dj1�1Nj1 Dj1C1 ��� Dj2�1Nj2Dj2C1 ��� Djr �1Njr Djr C1 ��� Dl v:


Then



u�.w/v D u�.a1 ��� al /v D u.D1 C N1/ ��� .Dl C Nl /v D



X


J �¹1;:::;lº



bJ :



Any product that includes d or more of the Ni ’s is 0, and hence bJ D 0 whenever #J - d .
Thus, the previous sum reduces to



X


J �¹1;:::;lº

#J <d



u�.w/v D



bJ :



This sum has at most �d �l 1� C ���C �0l - - Cl [d] [�][1] non-zero terms for some constant

C 2 R>1. As - is a semigroup, each product Dji C1 ��� Dji C1�1 is again contained in
the finite set �. Hence




 - l
d �1



This sum has at most




- C ���C



®



¯




- d #� [d] #N [d] [�][1] < 1:



#



bJ W J �¹1; : : : ; lº



Let K be the number field generated by the finitely many coordinates of u, v, and
�.a/ for a 2 †k. Then bJ 2 K for each J �¹1; : : : ; lº. Since there are only finitely
many of these elements, for every place v of K there exists a constant cv 2 R>0 such that
jbJ jv - cv for all J �¹1; : : : ; lº, and we can take cv D 1 for all but finitely many places.
For m 2 Z�0, let



"v.m/ D



²m if v is archimedean,
1 if v is non-archimedean.



Note [Q]



v2MK ["][v][.m/][ �] [m][ŒK][W][Q][�][. With this definition][ j][u�.w/v][j][v] [�] ["][v][.Cl] [d] [�][1][/c][v][ and]



h.u�.w/v/ D log Y


v2MK



max ¹1; ju�.w/vjvº � log



Y


v2MK



max ¹1; "v.Cl [d] [�][1] /cvº




    
max ¹1; cvº 2 O.log l/:




     - log�.Cl [d] [�][1] / [ŒK][W][Q][�][�]


Since l D jwj this proves the claim.



�Y

C log


v2MK


A height gap theorem for coefficients of Mahler functions 2555


(d))(a) Clearly h.an/ 2 O.log log n/ implies h.an/ 2 o.log n/.
Finally, the equivalence (b),(c) is precisely the equivalence proved by Bell, Coons,
and Hare [18, Theorem 13 (i),(ii)] (which does not require the sequences to be
Z-valued).


**9.** **Fourth gap: characterization of automatic Mahler functions**


In this section, we characterize Mahler functions f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ Q][�][z][�] [with][ h.a][n][/]

2 o.log log n/, extending [17, Theorem 1.1].

**Theorem** **9.1.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] _[be]_ _[a]_ [k] _[-Mahler]_ _[function.]_ _[The]_ _[following]_

_statements are equivalent._


(a) h.an/ 2 o.log log n/ _._

(b) _For every minimal linear representation of_ .an/n�0 _, the matrix semigroup_ �.† [�] k [/] _[ is]_

_finite._


(c) _The power series_ f .z/ _is_ k _-automatic._


(d) h.an/ 2 O.1/ _. Equivalently, the set_ ¹an W n � 0º _is finite._


The following lemma closely follows [17, Lemma 2.1]


**Lemma 9.2.** _Let_ .an/n�0 _be a_ k _-regular sequence in_ Q _with a minimal linear represen-_
_tation_ .u; �; v/ _. If_ h.an/ 2 o.log log n/ _, then the semigroup_ �.† [�] k [/] _[ is finite.]_

_Proof._ Again aŒw�k D u�.w/v for all w 2 † [�] k [. By our assumption]


h.u�.w/v/ 2 o.log jwj/:



Now suppose to the contrary that �.† [�]



Now suppose to the contrary that �.†k [/] [is] [infinite.] [A] [theorem] [of] [McNaughton] [and]

Zalcstein [36] gives a positive answer to the strong Burnside problem for semigroups of
matrices over a field. Since �.† [�] k [/][ is a finitely generated semigroup of matrices, but not]

finite, this theorem implies that there exists w 2 - [�] [such] [that] [�.w][m][/] [¤] [�.w][n][/] [for] [all]



finite, this theorem implies that there exists w 2 - [�] k [such] [that] [�.w][m][/] [¤] [�.w][n][/] [for] [all]

m; n 2 Z�0 with m ¤ n. Fix such a word w.

Set A WD �.w/. By Lemma 8.4 every eigenvalue of A is either 0 or a root of unity. Our
choice of w ensures that there exists at least one non-zero eigenvalue � with a non-trivial
Jordan block. Let B 2 Qd �d be an invertible matrix such that B �1AB is in Jordan normal

form. Without restriction we may assume



Set A WD �.w/. By Lemma 8.4 every eigenvalue of A is either 0 or a root of unity. Our
choice of w ensures that there exists at least one non-zero eigenvalue � with a non-trivial
Jordan block. Let B 2 Qd �d be an invertible matrix such that B �1AB is in Jordan normal



0



1

CCCCCA



B [�][1] AB D



BBBBB@




- 1 0 : : : 0
0 - - : : : 0
0 0 - : : : 0
::: ::: ::: ::: :::
0 0 : : : : : : 


:



The .1; 2/ entry of B [�][1] A [n] B is n� [n][�][1] . Hence h.e1 [T] [B] [�][1][A][n][Be][2][/][ D][ h.n�][n][�][1][/][ �] [log][ n][.]


B. Adamczewski, J. Bell, Daniel Smertnig 2556



Using the minimality of the linear representation, we can write e1 [T] [B] [�][1] [D]

Pdi D1 [�][i] [u�.w][i] [/][ and][ Be][2] [D][ P][d] iD1 [�][i] [�.w] i [0] [/v] [with suitable][ �][i] [; �][i] [2][ Q][ and][ w][i] [; w] i [0] [2][ †][�] k [.]

It follows that



Using the minimality of the linear representation, we can write e [T]



di D1 [�][i] [u�.w][i] [/][ and][ Be][2] [D][ P][d] i



i [0] [/v] [with suitable][ �][i] [; �][i] [2][ Q][ and][ w][i] [; w] i [0]



i [d] D1 [�][i] [�.w] i [0]



i [0] [2][ †][�] k



d

h� X



�i �j u�.wi w [n] wj [0] [/v]





 - log n:



i;j D1


Hence there exist i; j 2 ¹1; : : : ; d º and c 2 R>0 such that


h.u�.wi w [n] wj [0] [/v/ > c][ log][ n] for infinitely many n.


This contradicts h.u�.wi w [n] wj [0] [/v/][ 2][ o.][log][ n/][.]



_Proof of Theorem_ 9.1 _._ Let f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] [be a][ k][-Mahler function.]

(a))(b) Let h.an/ 2 o.log log n/. Then .an/n�0 is k-regular by Theorem 7.1, with a
minimal linear representation .u; �; v/. By Lemma 9.2 the semigroup �.† [�][/][ is finite.]



_Proof of Theorem_ 9.1 _._ Let f .z/ D [P] n [1]



minimal linear representation .u; �; v/. By Lemma 9.2 the semigroup �.†k [/][ is finite.]

(b))(c) Let .u; �; v/ be a minimal linear representation of the regular sequence
.an/n�0. Suppose �.† [�] k [/] [is] [finite.] [Then] [.a][n][/][n][�][0] [takes] [only] [finitely] [many] [values,] [and]

k-regular sequences taking finitely many values are automatic ([8, Theorem 16.1.5] or

[19, Proposition 5.3.3]).

(c))(d) Let .an/n�0 be k-automatic. Then the sequence only takes finitely many
values by definition.

(d))(a) Clearly, if ¹an W n � 0º is finite, then h.an/ 2 o.log log n/.


**10.** **Comments on Becker’s conjecture**


Every k-regular power series is k-Mahler, and as a partial converse Becker showed that
a k-Becker power series is k-regular. He also conjectured a full description of k-regular
power series in terms of k-Becker power series. This conjecture was recently proven by
Bell, Chyzak, Coons, and Dumas [16]. The proof in [16] is stated for K D C, but the
same arguments apply equally well to arbitrary fields of characteristic 0.


**Theorem 10.1** ([16, Theorem 1]). _Let_ K _be a field of characteristic_ 0 _. If_ f .z/ 2 K z _is_
k _-regular, then there exist_ q.z/ 2 KŒz� _with_ q.0/ D 1 _such that_ 1=q.z/ _is_ k _-regular and a_ - _non-negative integer_ - _such_ f .z/=z [�] q.z/ _is a_ k _-Becker Laurent series._


By a k _-Becker Laurent series_, we of course mean a Laurent series satisfying a functional equation as in Definition 3.6. We stress that it is not always possible to obtain a
k-Becker power series of the form f .z/r.z/ with r.z/ a rational function [16, Theorem 14].

The proof of Bell, Chyzak, Coons, and Dumas breaks down into two steps:



(I) First they show that a k-regular f .z/ 2 K z satisfies a k-Mahler equation

                       -                       
p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0;


A height gap theorem for coefficients of Mahler functions 2557


where all roots of p0.z/ belong to ¹0º [ Uk. Equivalently, the k-denominator d.z/
of f .z/ has all its roots in ¹0º [ Uk.


(II) They show that any such series has the required decomposition.


We now give alternative arguments for both of these steps using our results. In particular, for K D Q, step I is immediate from Theorem 7.1 and our argument for step II
is somewhat shorter. We also recover [16, Proposition 2 and Corollary 3] (Corollary 3
follows as in the proof of Proposition 7.9).


_10.1._ _Step (I)_



For K D Q, Theorem 7.1 immediately establishes Step (I). We now show how to extend
the relevant part of Theorem 7.1 to arbitrary fields of characteristic 0.

Let K be a field of characteristic 0 and let f .z/ D [P] n [1] D0 [a][n][z][n] [2][ K][�][z][�] [be][ k][-regular.]

Let d.z/ denote the Mahler denominator of f .z/ over K. We also know that the k-kernel
of f .z/ generates a finite-dimensional K-vector space. In particular, there is some fixed
M - 0 such that for every j 2 ¹0; 1; : : : ; k [M] - 1º, we have



k [e] �1
X


i D0



akM nCj D



X


e<M



cj;i;eake nCi for n � 0.



For some s - 0, the power series f .z/; f .z [k] /; : : : ; f .z [k][s] / satisfy a Mahler system of
the form (3.2) with some invertible matrix A.z/ with entries in K.z/. Let R be a finitely
generated Z-algebra that contains:


(1) a0; : : : ; akM �1;


(2) the roots of d.z/ and the reciprocals of non-zero roots of d.z/;


(3) the structure constants ci;j;e.


(4) the non-zero coefficients and their inverses of each polynomial appearing in either the

numerator or denominator of an entry of A.z/.


Then by construction, f .z/ 2 R z . If p is a prime ideal of R and g.z/ 2 R z, then we

                -                 -                 -                 let gjp.z/ denote the power series in R=p�z� obtained by reducing the coefficients of g.z/
modulo p. Then by construction, fjp.z/ is a regular power series in .Rp=pp/�z�.

**Lemma 10.2.** _Let_ - 2 R _be a non-zero root of_ d.z/ _. Then_ - _is a root of unity._


_Proof._ Suppose that � is not a root of unity. Then, since the coefficients of A.z/ have only
finitely many poles, there is some n such that - [k][n] is a regular point with respect to this
Mahler system. We now take a k-Mahler equation



q0.z/f .z/ D



L
X


iD1



qi .z/f .z [k][i] /; q0.z/; q1.z/; : : : ; qL.z/ 2 KŒz�; (10.1)


B. Adamczewski, J. Bell, Daniel Smertnig 2558


with q0.z/ ¤ 0 and L minimal. Iterating (10.1) we find an equation



r0.z/f .z/ D



LCn�1
X


iDn



ri .z/f .z [k][i] /; (10.2)



where we may assume that the polynomials r0.z/; rn.z/; : : : ; rLCnC1.z/ 2 KŒz� are
coprime. The Mahler denominator d.z/ divides r0.z/ and so r0.�/ D 0. By coprimality of the coefficients, in particular there is some i0 such that ri0 .�/ ¤ 0. Now we adjoin
the coefficients of r0.z/ and rn.z/; : : : ; rnCL�1.z/ to R.

By Noether normalization, there is a positive integer N and x1; : : : ; xd 2 R such that
x1; : : : ; xd are algebraically independent over Q and such that RŒ1=N� is a finite integral
extension of ZŒ1=N�Œx1; : : : ; xd �. Let � denote the set of prime ideals p of RŒ1=N� with
the property that p \ ZŒ1=N�Œx1; : : : ; xd - D .x1 - b1; : : : ; xd - bd / with b1; : : : ; bd
integers. By integrality, there is at least one such prime for each d -tuple .b1; : : : ; bd / of
integers. Moreover, R=p is a finite extension of ZŒ1=N�, generated by at most � elements
for some � that is independent of p (indeed, we may take � to be the cardinality of the set
of generators of RŒ1=N� as a ZŒ1=N�Œx1; : : : ; xd �-module). Hence Rp=pp is a number
field of degree at most � for each p 2 �.

Moreover, the intersection of the prime ideals in  - is .0/. For p 2 �, we let �p D

- C p 2 R=p. Then we reduce (10.2) modulo p and plug in z D �p to obtain



0 D



LCn�1
X


iDn



ri jp.�p/fjp.� [k] p [i] [/;] (10.3)



where the left side follows from the fact that d.z/ divides r0.z/. It is straightforward to see that - [k] p [n] 2 .R=p/p is a regular point of the reduced Mahler system for



where the left side follows from the fact that d.z/ divides r0.z/. It is straightforward to see that - [k] p [n] 2 .R=p/p is a regular point of the reduced Mahler system for

fjp.z/; fjp.z [k] /; : : : ; fjp.z [k][L][�][1] / for p in a Zariski dense subset T of �. Moreover, there is
a Zariski dense subset T [0] of T such that ri0jp.�p/ ¤ 0 for p 2 T [0] . We remark that there
is a Zariski dense subset T [00] such that �p is not a root of unity. To see this, observe that if
p 2 T [0] is such that �p is a root of unity, then Q.�p/ is an extension of degree at most �
and hence there is some fixed M D M.�/ such that � [M] p [D][ 1][. Since][ T] [0] [is Zariski dense,]

this gives that � is a root of unity, which is a contradiction.



fjp.z/; fjp.z [k] /; : : : ; fjp.z [k][L][�][1] / for p in a Zariski dense subset T of �. Moreover, there is
a Zariski dense subset T [0] of T such that ri0jp.�p/ ¤ 0 for p 2 T [0] . We remark that there
is a Zariski dense subset T [00] such that �p is not a root of unity. To see this, observe that if
p 2 T [0] is such that �p is a root of unity, then Q.�p/ is an extension of degree at most �
and hence there is some fixed M D M.�/ such that � [M] [D][ 1][. Since][ T] [0] [is Zariski dense,]



Now for p 2 T [00], we have �p 2 Kp WD .R=p/p. Then there is some place v on the
number field Kp such that j�pjv < 1. Equation (10.3) combined with Theorem 4.3 yields



0 D



LCn�1
X


i Dn



ri jp.z/fjp.z [k][i] /:



By Zariski density of T [00], also 0 D [P] i [L] D [C] n [n][�][1] ri .z/f .z [k][i] / 2 R z \ K z, in contradiction

                              -                               -                               -                               to the minimality of L. The result follows.


By looking at the asymptotic behavior on the unit circle we may once again strengthen
the previous lemma.


A height gap theorem for coefficients of Mahler functions 2559


**Lemma 10.3.** _Let_ - 2 R _be a non-zero root of_ d.z/ _. Then_ - 2 Uk _._


_Proof._ Let - be a non-zero root of d.z/. By the previous lemma - 2 U. Therefore it
suffices to show � [k][j] ¤ � for all j - 1.

Suppose to the contrary that � [k][j] D � for some j   - 1. Since R is finitely generated, it
embeds into C. Let j�j denote the induced absolute value on R. We may now conclude as in
the proof of Proposition 7.8: from Proposition 7.7 we obtain log janj � c log [2] n infinitely
often. However, using the linear representation of a k-regular sequence, we easily obtain
log janj 2 O.log n/ as in Lemma 7.10 (or [9, Theorem 2.10]), a contradiction.


We thus have the following theorem, extending a part of Theorem 7.1 to fields of
characteristic 0 and also generalizing [16, Proposition 2].


**Theorem 10.4.** _Let_ K _be a field of characteristic_ 0 _, let_ f .z/ 2 K z _be_ k _-Mahler, and let_

                                -                                 d.z/ _be the Mahler denominator of_ f .z/ _. Then_ f .z/ _is_ k _-regular if and only if every non-_
_zero_ _root_ _of_ d.z/ ( _in_ _the_ _algebraic_ _closure_ K) _is_ _a_ _root_ _of_ _unity_ _with_ _order_ _not_ _coprime_
_to_ k _._


_Proof._ If f .z/ is k-regular, the claim follows from the previous lemma. The converse
direction follows exactly as in the proof of Proposition 7.9.


_10.2._ _Step (II)_


We now provide a somewhat shorter argument for the second step of [16]. First recall the
following easy lemma.


**Lemma 10.5.** _Let_ K _be a field and let_ f .z/ 2 K z _be a_ k _-Mahler power series solution_

                        -                         _to the equation_


p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0: (10.4)


_If there exists a polynomial_ q.z/ _such that_ p0.z/q.z/ _divides_ q.z [k][j] / _for all_ j _,_ 1 � j - d _,_
_then_ f .z/=q.z/ 2 K..z// _is a_ k _-Becker Laurent series._


_Proof._ Set g.z/ WD f .z/=q.z/. Then (10.4) gives


p0.z/q.z/g.z/ C p1.z/q.z [k] /g.z [k] / C ���C pd .z/q.z [k][d] /g.z [k][d] / D 0:

Thus, g.z/ D � [P][d] i D1 [r][i] [.z/g.z][k][i][ /][, where][ r][i] [.z/][ D][ p][i] [.z/q.z][k][i][ /=.p][0][.z/q.z//][ 2][ KŒz�][.]


_Proof of Becker’s conjecture_ ( _Theorem_ 10.1) _._ Since f .z/ is k-regular, we know, by the
first step, that f .z/ satisfies an equation of the form


p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0;


where all roots of p0.z/ belong to ¹0º [ Uk. Thus, every non-zero root is a primitive
`-root of unity for some ` not coprime to k. For such a natural number `, there exist a
positive integer r and a non-negative integer s such that gcd.`; k [j] / D r for all j - s. Let


B. Adamczewski, J. Bell, Daniel Smertnig 2560


s be minimal with this property. Let A denote the set of non-zero roots of p0.z/, and,
for � 2 A, set a.�/ WD `.�/=r.�/. Let �n.z/ denote the nth cyclotomic polynomial. Then
�`.�/.z/�a.�/.z [k][s] / divides �a.�/.z [k][s][C][j] / for all j - 1. In particular, .z - �/�a.�/.z [k][s] /
divides �a.�/.z [k][s][C][j] / for all j, 1 � j - m. Setting



q.z/ WD



Y �a.�/.z [k][s] /;


�2A



and applying Lemma 10.5, we find that f .z/=z [�] q.z/ is a k-Becker Laurent series, where

- is the valuation of p0.z/. Moreover, 1=q.z/ is a k-Becker power series for

q.z/ [�][1] D [q.z][k][/]

q.z/ [�] [q.z][k][/][�][1]


and by construction q.z/ divides q.z [k] /. In particular, 1=q.z/ is k-regular.


**11.** **Automatic Mahler power series over arbitrary fields**


We first show how to extend our characterization of k-automatic Mahler functions to
arbitrary ground fields of characteristic 0.

**Theorem 11.1.** _Let_ K _be a field of characteristic_ 0 _and let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ K][�][z][�]

_be_ _a_ k _-Mahler_ _power_ _series._ _Then_ .an/n�0 _is_ k _-automatic_ _if_ _and_ _only_ _if_ ¹an W n � 0º _is_
_finite._


In order to prove Theorem 11.1, we use a standard specialization argument.


**Lemma 11.2.** _Let_ K _be a field of characteristic_ 0 _containing_ Q _, and let_ u1; : : : ; ud 2 K _._
_Then there exists a ring homomorphism_ 'W QŒu1; : : : ; ud - ! Q _leaving_ Q _invariant._


_Proof._ This is an easy consequence of the weak Nullstellensatz. A proof can be found in

[25, Lemma 6.3.3].

_Proof of_ _Theorem_ 11.1 _._ Let f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ K][�][z][�] [be a][ k][-Mahler power se][rie][s with]

finite set of coefficients. Replacing K by its algebraic closure, we may assume Q � K.
Let p0.z/; : : : ; pd .z/ 2 KŒz� be such that

p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0:


Let C be the finite set consisting of all coefficients of f .z/ and p0.z/; : : : ; pd .z/.
We apply Lemma 11.2 with the set ¹u1; : : : ; ud º consisting of all c 2 C, all c - d
with c; d 2 C, as well as the inverses of all these elements that are non-zero. Thus
'.c/ ¤ 0 for c ¤ 0 and '.c/ ¤ '.d/ for c ¤ d . The resulting homomorphism extends to
'W QŒu1; : : : ; um��z� ! Q�z�, and

'.p0/.z/ � '.f /.z/ C '.p1/.z/ � '.f /.z [k] / C ���C '.pd /.z/ � '.f /.z [k][d] / D 0


is a k-Mahler equation for '.f /.z/. Thus Theorem 9.1 implies that the sequence
.'.an//n�0 is k-automatic. Since 'W C ! Q is injective, the same is true for .an/n�0.


A height gap theorem for coefficients of Mahler functions 2561


_11.1._ _The case of a base field of positive characteristic_


Theorem 11.1 strongly depends on the characteristic of the field being 0. If K is a field
of characteristic p - 0, we still have a similar result for p-Mahler power series (see
Proposition 11.3), but if k is coprime to p this is no longer true. Indeed, the series



1
Y



.1 � z [k][i] / [�][1] 2 K z

         -         


iD0



is not k-automatic by [14, Proposition 1], despite being k-Mahler with coefficients taking
only finitely many values (because they belong to the prime field).

**Proposition 11.3.** _Let_ K _be a field of characteristic_ p _and let_ f .z/ D [P] n [1] D0 [a][n][z][n][ 2][ K][�][z][�]

_be_ _a_ k _-Mahler_ _power_ _series_ _where_ k _is_ _a_ _power_ _of_ p _._ _Then_ _the_ _sequence_ .an/n�0 _is_
k _-automatic if and only if_ ¹an W n � 0º _is finite._

_Proof._ Let f .z/ D [P] n [1] D0 [a][n][z][n] [2][ K][�][z][�] [be][ p][m][-Mahler for some positive integer][ m][. Let]

us assume that ¹an W n � 0º is finite. Let us consider a non-trivial equation


p0.z/f .z/ C p1.z/f .z [p][m] / C ���C pd .z/f .z [p][md] / D 0:


We let R denote the finitely generated Fp-algebra generated by the coefficients an, the
inverses of all non-zero differences ai - aj, and the coefficients of the polynomials pi .z/,
as well as the inverses of their non-zero coefficients.

Let M be some maximal ideal of R. Then R=M D Fq with q a power of p, say
q D p [`] . Let fjM.z/ WD [P] n [1] D0 [.a][n] [mod][ M][/z][n] [denote the reduction of][ f .z/][ modulo][ M][.]

Then fjM.z/ is p [m] -Mahler and hence it is also p [m`] -Mahler by Lemma 3.2. Thus, we
deduce that fjM.z/ is algebraic over Fq.z/. By Christol’s theorem (see [8, Chapter 12]),
the sequence .an mod M/n�0 is p-automatic. But by definition of R, if ai 6D aj then
ai mod M 6D aj mod M. Thus the sequence .an/n�0 is also p-automatic, and hence p [m] automatic.


**12.** **Decidability**


A k-Mahler function can be uniquely specified by the finite data consisting of a k-Mahler
equation it satisfies and sufficiently many initial coefficients of the power series. Therefore
it is reasonable to ask whether, for a given k-Mahler function, it can be decided which of
the five cases of Theorem 1.1 it falls into. However, we neither try to describe an efficient
algorithm to perform this task, nor do we provide an upper bound for the complexity of
the algorithm that could be extracted from what follows.

**Theorem 12.1.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] _[be a]_ [ k] _[-Mahler function]_ [ (] _[specified by a]_

k _-Mahler equation and sufficiently many initial coefficients_ ) _. Then it is decidable which_
_of the five growth classes in Theorem_ 1.1 _the function_ f _falls into._


B. Adamczewski, J. Bell, Daniel Smertnig 2562


Let f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] [be] [k][-Mahler.] [As] [Theorems] [6.1] [and] [7.1] [show,] [the]

minimal denominator d.z/ 2 QŒz� of f .z/ plays a crucial role in determining the growth
class that f .z/ falls into: the growth depends on whether d.z/ has roots outside ¹0º [ U,
respectively outside ¹0º [ Uk. This raises the question whether there is an effective way
of deciding which of the three cases occurs. Along similar lines, if f .z/ is k-regular, the
question arises whether it is decidable into which of the three cases (k-regular, Q-linear
combination of word-convolution products of k-automatic sequences, and k-automatic)
the coefficients of f .z/ fall. In this section, we establish that all these properties are
decidable.

Suppose f .z/ is specified by a k-Mahler equation and sufficiently many initial
coefficients to determine the solution uniquely. Then we can compute any finite number of initial coefficients by recursion. By work of Adamczewski and Faverjon [6] it
is possible to find a _minimal_ (homogeneous) k-Mahler equation, that is, polynomials
p0.z/; p1.z/; : : : ; pd .z/ 2 KŒz�, where K is a number field,


p0.z/f .z/ C p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / D 0; (12.1)


where d is minimal and p0.z/; : : : ; pd .z/ are coprime.

By definition d.z/ divides p0.z/. It is tempting to hope that, to determine the types of
roots of d.z/, it suffices to consider those of p0.z/. Unfortunately, this hope is thwarted
by Example 3.10. We can however still determine the types of roots of d.z/.


**Proposition 12.2.** _There exists an algorithm to determine whether the_ k _-Mahler denom-_
_inator_ d.z/ _of a_ k _-Mahler function_ f .z/ _has a root outside_ ¹0º [ U _._

_Moreover, if all roots of_ d.z/ _are contained in_ ¹0º [ U _, then we can find an explicit_
k _-Mahler equation_


q0.z/f .z/ D q1.z/f .z [k][n0] / C ���C qd .z/f .z [k][n0][C][d] [�][1] /


_with_ n0 - 1 _, with_ q0.z/; : : : ; qd .z/ 2 QŒz� _and all roots of_ q0.z/ _contained in_ ¹0º [ U _._


_Proof._ Let us consider the minimal equation (12.1). By [6], this equation can be explicitly
determined (this is a variation of [6, Algorithme 1.3]). We may assume that the number
field K contains all coefficients and roots of p0.z/; : : : ; pd .z/. Set


           - WD ¹� W p0.�/pd .�/ D 0º


and



min ¹j�jv W p0.�/pd .�/ D 0º




- D min
v2MK



®



¯:



Now, let n0 be the minimal positive integer such that j� [k][n0] jv < - for all - in - and all
places v such that j�jv < 1 (there are only a finite number of such places). The integer n0
can be explicitly determined. By repeated substitution, we can explicitly determine an
equation

q0.z/f .z/ D q1.z/f .z [k][n0] / C ���C qd .z/f .z [k][n0][C][d] [�][1] / (12.2)


A height gap theorem for coefficients of Mahler functions 2563


for f .z/. Suppose first that q0.z/ does _not_ have a non-zero root - that is not a root of
unity. Then neither does d.z/, because d.z/ divides q0.z/.

Suppose now q0.z/ has a non-zero root � that is not a root of unity. By Kronecker’s
theorem, there exists a place v such that 0 < j�jv < 1. Arguing exactly as in the proof of
Proposition 6.4, we see that � is a pole of f .z/. Thus f .z/ has a radius of convergence
strictly less than 1 with respect to j�jv. By Theorem 6.1 also d.z/ must have a non-zero
root that is not a root of unity.


Assuming d.z/ does not have a root outside of ¹0º [ U, we now want to determine if
it has a root in U X Uk.


**Lemma 12.3.** _Let_ d 2 Z>0 _, let_ - 2 C X ¹0º _be such that_ - [k] D � _, and let_ A.z/ 2 Q.z/ [d] [�][d] _._
_Assume that_ w.z/ 2 C z _satisfies the equation_

            -            - [d]

w.z/ D A.z/w.z [k] /:


_Assume also that the following properties hold._


(i) _The coordinates of_ A.z/ _have no poles at_ - _and no poles in_ B.0; 1/ _._


(ii) _The coordinates of_ w.z/ _are continuous in_ B.0; 1/ _._


_Then there exists_ c 2 R>0 _such that_


kw.t�/k < j1 � t j [�][c] _for all_ t 2 .0; 1/:


_Proof._ Since the map Œ0; 1� ! C [d] [�][d], t 7! A.t�/, is continuous, there exists c0 - 1 such
that kA.t�/k � c0 for all t 2 Œ0; 1�. Let " 2 .0; 1/ and c1 D max ¹kw.t�/k W t 2 Œ0; "�º.

Let t 2 Œ0; 1/, and let n 2 Z�0 be minimal such that t [k][n]   - ". We can obtain an upper
bound on n as follows. The inequality t [k][n] - " is equivalent to k [n] log t - log ", which
is equivalent to k [n] .� log t/ �� log ". In turn, this is equivalent to n C logk.� log t/ �
logk.� log "/. So

n D dlogk.� log "/ � logk.� log t/e:


Thus

n � c2 � logk.� log t/ with c2 D 1 C logk.� log "/.



Now



1 1
k [n] - k [c][2] k [�] [log][k] [.][�] [log][ t/] - k [c][2]

        - log t [�] [k][c][2] 1 � t [;]



where we use log t - t - 1 for the last inequality. We have


w.t�/ D A.t�/A.t [k] �/ ��� A.t [k][n][�][1] �/w.t [k][n] �/;


and thus kw.t�/k � c0 [n][c][1][. Now]


c0 [n][c][1] [D][ c][1][k][n][ log][k][ c][0] [�] [c][1][k][c][2][ log][k][ c][0] [.1][ �] [t/][�] [log][k][ c][0] [:]


The constant may be absorbed by replacing the exponent by a bigger one.


B. Adamczewski, J. Bell, Daniel Smertnig 2564


**Proposition 12.4.** _Let_ f .z/ 2 Q z _be_ k _-Mahler with_ k _-Mahler denominator_ d.z/ _. Sup-_
_pose_ _all_ _roots_ _of_ d.z/ _are_ _contained_ - - _in_ ¹0º [ U _._ _There_ _exists_ _an_ _algorithm_ _to_ _decide_
_whether_ d.z/ _has a root in_ U X Uk _._

_Moreover, if all roots of_ d.z/ _are contained in_ ¹0º [ Uk _, then we can find an explicit_
k _-Mahler equation_

s0.z/f .z/ D s1.z/f .z [k] / C ���C sd .z/f .z [k][d] /


_with_ s0.z/; : : : ; sd .z/ 2 QŒz� _and all roots of_ s0.z/ _contained in_ ¹0º [ Uk _._


_Proof._ Let d.z/f .z/ D p1.z/f .z [k] / C ���C pd .z/f .z [k][d] / with p1.z/;: : :;pd .z/ 2 QŒz�.
Using the condition on d.z/ together with the fact that f .z/ converges in a neighborhood
of 0, this equation implies that f .z/ is analytic in Bj�j.0; 1/ for every absolute value j�j
on Q.

Now let q0.z/f .z/ D q1.z/f .z [k] / C ���C qd .z/f .z [k][d] / with q0.z/;: : :;qd .z/ 2 QŒz�
and q0.z/qd .z/ ¤ 0 be an explicit k-Mahler equation for f .z/. Since d.z/ divides q0.z/,
we only have to check if any of the finitely many roots of q0.z/ in U X Uk are roots
of d.z/.

Suppose � is such a root of q0.z/. Then there exists an (explicitly determinable) integer j0 - 1 such that - [k][j0] D �. Let ` D k [j][0] . Again using [6] we can find an `-Mahler
equation for f .z/, say

r0.z/f .z/ D r1.z/f .z [`] / C ���C re.z/f .z [`][e] / (12.3)


with r0.z/; : : : ; re.z/ 2 QŒz� coprime and r0.z/re.z/ ¤ 0. If r0.�/ ¤ 0, then d.�/ ¤ 0.

Suppose now r0.�/ D 0. We will show d.�/ D 0. Fix any embedding Q,! C, and
thereby an archimedean absolute value j�j on Q. Proposition 7.7 implies that there exist
a; b; c 2 R>0, m0; n0 2 Z�0, and a sequence .tj /j �0 ! 1 in Œ0; 1/ such that



ˇˇˇ



1
X


nD0



anCn0 .�tj / [n][ˇˇ] ˇ � .1 � tj / [a] exp.b log [2] m/tj [mc] for all j - 0 and m � m0.



Define f0.z/ D [P] n [1] D0 [a][n][C][n] 0 [z][n][ and][ m][j] [D d][1=.1][ �] [t][j][ /][e][. Then]

log jf0.�tj /j � a log.1 � tj / C b log [2] d1=.1 � tj /e C d1=.1 � tj /ec log tj :


As in the proof of Lemma 7.3 we see that the right side is asymptotically equivalent to
b log [2] .1 � tj /. Now, if we had d.�/ ¤ 0, then Lemma 12.3 would give log jf0.�tj /j �c log.1 � tj / for some c 2 R>0, a contradiction.
To explicitly find an equation with s0.z/ as desired, note that for each  - 2 U X Uk
that is a root of q0.z/, we have found some k-Mahler equation, (12.3), for f .z/ with
r0.�/ ¤ 0. Taking the greatest common divisor of q0.z/ and all these r0.z/ as - varies
over the roots, we obtain the desired equation.


We have now shown that it is possible to decide algorithmically which of cases (1)
and (2) of Theorem 1.1 a given Mahler function f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q][�][z][�] [falls into.]

Suppose now that f .z/ is k-regular. In this case, we wish to also decide whether f .z/
belongs to class (3), (4), or (5) of Theorem 1.1.


A height gap theorem for coefficients of Mahler functions 2565


_12.1._ _From_ k _-Mahler equations to linear representations_


We have represented an arbitrary k-Mahler function f .z/ by a k-Mahler equation and
sufficiently many initial coefficients. If f .z/ is k-regular, it is more natural to represent
the sequence of coefficients by a linear representation. We show that such a linear representation is computable from a k-Mahler equation satisfied by f .z/. Recall that �r with
r 2 †k denotes the Cartier operators (Definition 6.3).

**Lemma 12.5.** _Let_ f1.z/;: : :;fd .z/ 2 Q z _with_ fi .z/ D [P] n [1] D0 [a][i;n][z][n] _[. Suppose that, for]_

_every_ r 2 †k _and every_ 1 � i - d _, there are explicitly known coefficients_ - - �r;1; : : : ; �r;d
_in_ Q _such that_

�r .fi .z// D �r;1;i f1.z/ C ���C �r;d;i fd .z/:


_Then we get an explicit linear representation for the_ k _-regular sequence_ .a1;n/n�0 _._



_Proof._ Let �W † [�] k [!][ Q]



_Proof._ Let �W † [�]



d �d
be defined by



0



1


CA and let **a** .n/ WD .a1;n; : : : ; ad;n/:



�.r/ WD



B@



�r;1;1 : : : �r;1;d
::: ::: :::
�r;d;1 : : : �r;d;d



Since �r .fi .z// D [P] n [1]



nD0 [a][i;kn][C][r] [z][n][,] [we] [obtain] **[a]** [.kn][ C][ r/] [D] **[a]** [.n/�.r/] [for] [r] [2] [†][k][.]



~~d~~ �1

Finally, let e1 D .1; 0; : : : ; 0/ [T] 2 Q . Then a1;Œw�k D **a** .Œw�k/e1 D **a** .0/�.w/e1 for

all words w 2 † [�][.]



Finally, let e1 D .1; 0; : : : ; 0/ [T] 2 Q



k [.]



**Lemma 12.6.** _Let_ p1.z/; : : : ; pd .z/ 2 QŒz� _with_ e D max ¹deg p1.z/; : : : ; deg pd .z/º _. If_
f .z/ D [P] n [1] D0 [a][n][z][n] [2][ Q] [z] _[satisfies the]_ [ k] _[-Becker equation]_




[1] nD0 [a][n][z][n] [2][ Q][�][z][�] _[satisfies the]_ [ k] _[-Becker equation]_



f .z/ D p1.z/f .z [k] / C ���C pd .z/f .z [k][d] /;



_then_ _a_ _linear_ _representation_ _for_ _the_ k _-regular_ _sequence_ .an/n�0 _is_ _computable_ _from_ a0
_and_ p1.z/; : : : ; pd .z/ _._


_Proof._ Following Becker [14, Theorem 2], we see that the Q-vector space V spanned by
¹z [i] f .z [k][j] / W 0 - i - e; 0 - j - d º is closed under all Cartier operators. Explicitly, if
r 2 †k, 0 � i - e, and j - 1, then

�r .z [i] f .z [k][j] // D �r .z [i] /f .z [k][j] [�][1] / 2 V;


since �r .z [i] / D z [.i][�][r/=k] if i - r mod k and �r .z [i] / D 0 otherwise. If j D 0, then
deg.�r .z [i] pj .z/// � 2e=k - e, and thus



�r .z [i] f .z// D �r �X [d]


j D1




      
z [i] pj .z/f .z [k][j] / D



d
X


j D1



�r .z [i] pj .z//f .z [k][j][ �][1] / 2 V:



Since �r .z [i] pj .z// can be explicitly computed, we may apply Lemma 12.5 to find a linear
representation of .an/n�0. Since 0 [i] f .0 [k][j] / 2 ¹0; a0º, the resulting linear representation
only depends on p1.z/; : : : ; pd .z/ and a0.


B. Adamczewski, J. Bell, Daniel Smertnig 2566


It is rather non-trivial that the convolution product of k-regular sequences is again
k-regular. The standard way to show this uses the module-theoretic characterization of
k-regularity; see [8, Theorem 16.4.1] or [19, Proposition 5.2.7]. To see that a linear representation of the convolution product is computable from linear representations, we need
to revisit this proof.


**Remark 12.7.** Using the growth-based characterization of k-regular sequences in Theorem 6.1, it is easy to show that the convolution product of k-regular sequences is k-regular.
However, since this characterization already makes use of this fact that convolution products of k-regular sequences are k-regular (in Proposition 7.9), this does not actually give
a new, independent proof.


**Lemma 12.8.** _Let_ .a.n//n�0 _and_ .b.n//n�0 _be two_ k _-regular sequences in_ Q _, each being_
_given by a linear representation. Then a linear representation of the convolution product_
.a ? b.n//n�0 _is computable._

Let us recall that by definition a ? b.n/ D [P] i [n] D0 [a.i/b.n][ �] [i/][.]


_Proof of_ _Lemma_ 12.8 _._ For r 2 †k, let .�r .a/.n//n�0 be the sequence defined by
�r .a/.n/ WD a.kn C r/. The key step in the proof of Allouche and Shallit [8, Theorem
16.4.1] is the reduction (with r 2 †k)



�r .a ? b/.n/ D X



X �s.a/ ? �r�s.b/.n/ C X


0�s�r r<s�k



r<s�k�1



�s.a/ ? �kCr�s.b/.n � 1/:


(12.4)



We will adapt this proof to the case where a and b are given by linear representations.
Without restriction we can assume that the linear representations of a and b both have the
same dimension d - 0. After a change of basis, we may take the linear representation of
a to be . **a** .0/; �; e1/, where **a** .0/ D .a1.0/; : : : ; ad .0// with a1.0/ D a.0/, where e1 D

~~d~~ �d

.1; 0; : : : ; 0/ [T], and where �W † [�] [!] [Q] is a monoid homomorphism. Define **a** .n/ WD



~~d~~ �d

.1; 0; : : : ; 0/ [T], and where �W † [�] k [!] [Q] is a monoid homomorphism. Define **a** .n/ WD

**a** .0/�.hnik/, where hnik 2 † [�] k [is the canonical base-][k][ expansion of][ n][. Then, in particular,]


.a1.kn C r/; : : : ; ad .kn C r// D .a1.n/; : : : ; ad .n// �.r/ for r 2 †k.


For b we have a linear representation . **b** .0/; �; e1/ with analogous definitions.

We construct a linear representation for a ? b of dimension 2d [2] . For this, we index
the first set of d [2] coordinates by .i; j/ in lexicographic order, and the second by .i [0] ; j [0] /,
where 1 - i; j - d . That is, the coordinates are indexed by .1; 1/, .1; 2/; : : : ; .d; d/,
.1 [0] ; 1 [0] /, .1 [0] ; 2 [0] /; : : : ; .d [0] ; d [0] /. We use subscripts to indicate the corresponding entry of a
matrix, e.g., �.r/i;j is the entry in the i th row and j th column of �.r/. For 1 � i; j - d
and r, s 2 †k, we get



k [!] [Q]



k [is the canonical base-][k][ expansion of][ n][. Then, in particular,]



�r .ai / ? �s.bj / D �X [d]


`D1



d

- X


mD1



bm�.s/m;j



a`�.r/`;i




?







D



d
X


`;mD1



�.r/`;i �.s/m;j .a` ? bm/:


A height gap theorem for coefficients of Mahler functions 2567


Using (12.4), we obtain



d

�r .ai ? bj /.n/ D X X

0�s�r `;mD1



�.s/`;i �.r - s/m;j .a` ? bm/.n/



d
X


`;mD1



C



X


r<s�k�1



�.s/`;i �.k C r - s/m;j .a` ? bm/.n � 1/



�X



D



d
X



`;mD1




         �.s/`;i �.r    - s/m;j .a` ? bm/.n/
0�s�r




- X


r<s�k�1




         �.s/`;i �.k C r - s/m;j .a` ? bm/.n � 1/:



C



d
X


`;mD1



Further, note that if r - 1, then ai ? bj .kn C r - 1/ D �r�1.ai ? bj /.n/. For r D 0 we
have ai ? bj .kn � 1/ D ai ? bj .k.n � 1/ C .k - 1// D �k�1.ai ? bj /.n � 1/. In this
case, in (12.4), the second sum vanishes, and we again obtain ai ? bj .kn � 1/ as a linear
combination of the a` ? bm.n � 1/, namely,



d
X



�k�1.ai ? bj /.n � 1/ D




- X



`;m



X �.s/`;i �.k � 1 � s/m;j �.a` ? bm/.n � 1/:


0�s�k�1



For two d  - d matrices A, B, the Kronecker product A ˝ B is the d [2]  - d [2] matrix
defined by .A ˝ B/.i;j/;.`;m/ D Ai;`Bj;m. For r 2 †k with r ¤ 0, we define the 2d [2] - 2d [2]

matrix �.r/ by the block structure




   - P
�.r/ WD



r<s�k�1 [�.s/][ ˝][ �.k][ C][ r] [�] [1][ �] [s/]



0�s�r [�.s/][ ˝][ �.r] [�] [s/] P



P0�s�r [�.s/][ ˝][ �.r] [�] [s/] P0�s�r [�.s/][ ˝][ �.r] [�] [1][ �] [s/]

P P




:



r<s�k�1 [�.s/][ ˝][ �.k][ C][ r] [�] [s/] P



Similarly



!



�.0/ WD



�.0/ ˝ �.0/ 0
Pk�1 Pk�1



k�1 Pk�1

sD1 [�.s/][ ˝][ �.k][ �] [s/] sD0



sD0 [�.s/][ ˝][ �.k][ �] [1][ �] [s/]



:



Define for each n � 0 the 2d [2] row vector **v** .n/ by **v** .n/.`;m/ D a` ? bm.n/ and **v** .n/.`0;m0/
D a` ? bm.n � 1/. Then

**v** .kn C r/ D **v** .n/�.r/:


Now **v** .1;1/.n/ D a1 ? b1.n/ D a ? b.n/. Thus, the triple . **v** .0/; �; e.1;1//, where e.1;1/ is
the 2d [2] column vector with 1 in the coordinate .1; 1/ and zeroes everywhere else, is a
linear representation for a ? b.


**Proposition** **12.9.** _Let_ f .z/ D [P] n [1] D0 [a][n][z][n] [2] [Q][�][z][�] _[be]_ [k] _[-regular,]_ _[given]_ _[by]_ _[a]_ [k] _[-Mahler]_

_equation, the minimal_ n0 - 0 _with_ an0 ¤ 0 _, and the value_ an0 _. Then a linear representa-_
_tion for the_ k _-regular sequence_ .an/n�0 _is computable._


B. Adamczewski, J. Bell, Daniel Smertnig 2568


_Proof._ From a linear representation of .an/n�n0 it is easy to find one for .an/n�0. We
may therefore without restriction assume n0 D 0. (An explicit k-Mahler equation for this
power series can be found using [2, Lemma 6.1].)

Using Propositions 12.2 and 12.4, we can further find a k-Mahler equation


p0.z/f .z/ D p1.z/f .z [k] / C ���C pd f .z [k][d] /;


with p0.z/; : : : pd .z/ 2 QŒz�, with p0.z/ and pd .z/ coprime, and with the property that
all roots of p0.z/ are contained in Uk. In particular, we may assume p0.0/ D 1.

Now Theorem 3.8 gives a decomposition



f .z/ D g.z/



�Y [1]


iD0



��1

p0.z [k][i] / ;



where g.z/ is k-Becker, and a k-Becker equation for g.z/ can be computed. Lemma 12.6
yields a linear representation for the coefficient sequence of g.z/. Factoring p0.z/ into
linear factors of the form 1 � z� [�][1] with � 2 Uk, we recall that [Q] i [1] D0 [.1][ �] [z][k][i][ �][�][1][/][�][1] [is]



linear factors of the form 1 � z� [�][1] with � 2 Uk, we recall that [Q] i [1] D0 [.1][ �] [z][k][i][ �][�][1][/][�][1] [is]

k-regular. Indeed, by [2, Proposition 7.8], this infinite product factors as a polynomial and
a k-Becker function (both computable). Using Lemma 12.8 we find a linear representation
for [Q] i [1] D0 [.1][ �] [z][k][i][ �][�][1][/][�][1][.] [Finally,] [Lemma] [12.8] [allows] [us] [to] [find] [a] [linear] [representation]



for [Q] i [1] D0 [.1][ �] [z][k][i][ �][�][1][/][�][1][.] [Finally,] [Lemma] [12.8] [allows] [us] [to] [find] [a] [linear] [representation]

for f .z/ itself.



_12.2._ _Tame and finite semigroups_


From a linear representation, a minimal linear representation is computable, and we may
now assume that the k-regular sequence .an/n�0 is given by such a minimal linear representation .u;�;v/. To decide which of cases (3)–(5) of Theorem 1.1 the sequence belongs
to, it now suffices to decide whether or not the finitely generated matrix semigroup �.† [�] k [/]

is finite, respectively, tame.

For this, we first need the following two lemmas.


~~d~~ �d

**Lemma 12.10.** _Let_ A1;: : :;At 2 Q _. It is possible to decide whether or not the matri-_

_ces_ A1;: : :;At _have a proper non-zero common invariant subspace, and if so, to compute_
_one._


_Proof._ This can be done using exterior powers and Gröbner bases; see Arapura and Peterson [13]. A model-theoretic approach is given by Pastuszak [39]. Both papers discuss the
history of this problem.


**Lemma** **12.11.** _Let_ K _be_ _a_ _number_ _field_ _and_ d - 0 _._ _For_ _every_ r - 0 _,_ _there_ _exists_ _a_
_computable_ n D n.r; K/ _with the following property: if_ - - K [d] [�][d] _is a_ finite _semigroup_
_generated by_ r _matrices, then_ #� - n _._


_Proof._ By a result of Mandel and Simon [35, Theorem 1.2] there exists such a bound
n.r; K; g/, which however also depends on the maximal size g of a subgroup of �. Over


A height gap theorem for coefficients of Mahler functions 2569


a number field, Schur [43] proved that there exists an explicit bound on the size of a
finite subgroup of GLd .K/, so we can bound g independently of �. (See also the (largely
expository) article [28] for this and later results.)


d �d

**Proposition 12.12.** _Let_ - - Q _be a finitely generated matrix semigroup, given by a_

_finite set of generators. It is decidable whether or not_ - _is_


(1) _finite,_


(2) _tame._


_Proof._ Let A1; : : : ; Al be the given set of generators for �, and let K be the number field
generated by all the coefficients of the matrices Ai . Then - - K [d] [�][d] and it suffices to
consider the problem over the field K.

(1) With the bound from Lemma 12.11, one can decide whether or not � is finite.
(2) This problem can be reduced to the finiteness problem using Lemma 8.5. Indeed,
by iterated application of Lemma 12.10, we may decompose K [d] [�][1] D V1 ˚ ���˚ Vs with
each Vi an �-invariant subspace that contains no proper, non-zero �-invariant subspace.
Then Lemma 8.5 implies that - is tame if and only if �jVi is finite for each 1 � i - s.
This can be decided using (1).


_Acknowledgments._ Part of the research was conducted while Smertnig was visiting University of
Waterloo; he would like to extend his thanks for their hospitality.


_Funding._ This project has received funding from the European Research Council (ERC) under the
European Union’s Horizon 2020 research and innovation program under the Grant Agreement No
648132. Smertnig was supported by the Austrian Science Fund (FWF) project J4079-N32.


**References**


[1] Adamczewski, B.: Mahler’s method. Doc. Math. (Extra Volume Mahler Selecta), 95–122

(2019) [Zbl 1451.11002](https://zbmath.org/?q=an:1451.11002)

[2] Adamczewski, B., Bell, J. P.: A problem about Mahler functions. Ann. Scuola Norm. Sup.

Pisa Cl. Sci. (5) **17**, 1301–1355 (2017) [Zbl 1432.11086](https://zbmath.org/?q=an:1432.11086) [MR 3752528](https://mathscinet.ams.org/mathscinet-getitem?mr=3752528)

[3] Adamczewski, B., Dreyfus, T., Hardouin, C.: Hypertranscendence and linear difference equa
tions. J. Amer. Math. Soc. **34**, 475–503 (2021) [Zbl 1479.39004](https://zbmath.org/?q=an:1479.39004) [MR 4280865](https://mathscinet.ams.org/mathscinet-getitem?mr=4280865)

[4] Adamczewski, B., Dreyfus, T., Hardouin, C., Wibmer, M.: Algebraic independence and linear

[difference equations. J. Eur. Math. Soc., to appear; arXiv:2010.09266](https://arxiv.org/abs/2010.09266)

[5] Adamczewski, B., Faverjon, C.: Méthode de Mahler: relations linéaires, transcendance et

applications aux nombres automatiques. Proc. London Math. Soc. (3) **115**, 55–90 (2017)
[Zbl 1440.11132](https://zbmath.org/?q=an:1440.11132) [MR 3669933](https://mathscinet.ams.org/mathscinet-getitem?mr=3669933)

[6] Adamczewski, B., Faverjon, C.: Méthode de Mahler, transcendance et relations linéaires:

aspects effectifs. J. Théor. Nombres Bordeaux **30**, 557–573 (2018) [Zbl 1441.11179](https://zbmath.org/?q=an:1441.11179)
[MR 3891327](https://mathscinet.ams.org/mathscinet-getitem?mr=3891327)

[7] Adamczewski, B., Faverjon, C.: Mahler’s method in several variables and finite automata.

[arXiv:2012.08283 (2020)](https://arxiv.org/abs/2012.08283)

[8] Allouche, J.-P., Shallit, J.: Automatic Sequences: Theory, Applications, Generalizations. Cam
bridge Univ. Press, Cambridge (2003) [Zbl 1086.11015](https://zbmath.org/?q=an:1086.11015) [MR 1997038](https://mathscinet.ams.org/mathscinet-getitem?mr=1997038)


B. Adamczewski, J. Bell, Daniel Smertnig 2570


[9] Allouche, J.-P., Shallit, J.: The ring of k-regular sequences. Theoret. Computer Sci. **98**, 163–

197 (1992) [Zbl 0774.68072](https://zbmath.org/?q=an:0774.68072) [MR 1166363](https://mathscinet.ams.org/mathscinet-getitem?mr=1166363)

[10] Allouche, J.-P., Shallit, J.: The ring of k-regular sequences. II. Theoret. Computer Sci. **307**,

3–29 (2003) [Zbl 1058.68066](https://zbmath.org/?q=an:1058.68066) [MR 2014728](https://mathscinet.ams.org/mathscinet-getitem?mr=2014728)

[11] André, Y.: Séries Gevrey de type arithmétique. I. Théorèmes de pureté et de dualité. Ann. of

Math. (2) **151**, 705–740 (2000) [Zbl 1037.11049](https://zbmath.org/?q=an:1037.11049)

[12] André, Y.: Séries Gevrey de type arithmétique. II. Transcendance sans transcendance. Ann. of

Math. (2) **151**, 741–756 (2000) [Zbl 1037.11050](https://zbmath.org/?q=an:1037.11050) [MR 1765708](https://mathscinet.ams.org/mathscinet-getitem?mr=1765708)

[13] Arapura, D., Peterson, C.: The common invariant subspace problem: an approach via Gröbner

bases. Linear Algebra Appl. **384**, 1–7 (2004) [Zbl 1067.15002](https://zbmath.org/?q=an:1067.15002) [MR 2055339](https://mathscinet.ams.org/mathscinet-getitem?mr=2055339)

[14] Becker, P.-G.: k-regular power series and Mahler-type functional equations. J. Number Theory

**49**, 269–286 (1994) [Zbl 0821.11013](https://zbmath.org/?q=an:0821.11013) [MR 1307967](https://mathscinet.ams.org/mathscinet-getitem?mr=1307967)

[15] Bell, J. P.: A gap result for the norms of semigroups of matrices. Linear Algebra Appl. **402**,

101–110 (2005) [Zbl 1074.15033](https://zbmath.org/?q=an:1074.15033) [MR 2141076](https://mathscinet.ams.org/mathscinet-getitem?mr=2141076)

[16] Bell, J. P., Chyzak, F., Coons, M., Dumas, P.: Becker’s conjecture on Mahler functions. Trans.

Amer. Math. Soc. **372**, 3405–3423 (2019) [Zbl 1475.30006](https://zbmath.org/?q=an:1475.30006) [MR 3988615](https://mathscinet.ams.org/mathscinet-getitem?mr=3988615)

[17] Bell, J. P., Coons, M., Hare, K. G.: The minimal growth of a k-regular sequence. Bull. Austral.

Math. Soc. **90**, 195–203 (2014) [Zbl 1348.11023](https://zbmath.org/?q=an:1348.11023)

[18] Bell, J. P., Coons, M., Hare, K. G.: Growth degree classification for finitely generated semi
groups of integer matrices. Semigroup Forum **92**, 23–44 (2016) [Zbl 1356.20034](https://zbmath.org/?q=an:1356.20034)
[MR 3448399](https://mathscinet.ams.org/mathscinet-getitem?mr=3448399)

[19] Berstel, J., Reutenauer, C.: Noncommutative Rational Series with Applications. Encyclopedia

Math. Appl. 137, Cambridge Univ. Press, Cambridge (2011) [Zbl 1250.68007](https://zbmath.org/?q=an:1250.68007) [MR 2760561](https://mathscinet.ams.org/mathscinet-getitem?mr=2760561)

[20] Bombieri, E., Gubler, W.: Heights in Diophantine Geometry. New Math. Monogr. 4, Cam
bridge Univ. Press, Cambridge (2006) [Zbl 1115.11034](https://zbmath.org/?q=an:1115.11034)

[21] de Bruijn, N. G.: On Mahler’s partition problem. Nederl. Akad. Wetensch. Proc. **51**, 659–669

= Indag. Math. **10**, 210–220 (1948) [Zbl 0030.34502](https://zbmath.org/?q=an:0030.34502) [MR 25502](https://mathscinet.ams.org/mathscinet-getitem?mr=25502)

[22] Cobham, A.: On the Hartmanis–Stearns problem for a class of tag machines. In: Conference

Record of 1968 Ninth Annual Symposium on Switching and Automata Theory, Schenectady,
NY, 51–60 (1968)

[23] Dumas, P.: Récurrences mahlériennes, suites automatiques, études asymptotiques. INRIA,

Rocquencourt (1993) [MR 1346304](https://mathscinet.ams.org/mathscinet-getitem?mr=1346304)

[24] Dumas, P., Flajolet, P.: Asymptotique des récurrences mahlériennes: le cas cyclotomique.

J. Théor. Nombres Bordeaux **8**, 1–30 (1996) [Zbl 0869.11080](https://zbmath.org/?q=an:0869.11080) [MR 1399944](https://mathscinet.ams.org/mathscinet-getitem?mr=1399944)

[25] Evertse, J.-H., Gy˝ory, K.: Unit Equations in Diophantine Number Theory. Cambridge Stud.

Adv. Math. 146, Cambridge Univ. Press, Cambridge (2015) [Zbl 1339.11001](https://zbmath.org/?q=an:1339.11001) [MR 3524535](https://mathscinet.ams.org/mathscinet-getitem?mr=3524535)

[26] Fernandes, G.: Méthode de Mahler en caractéristique non nulle: un analogue du théorème de

Ku. Nishioka. Ann. Inst. Fourier (Grenoble) **68**, 2553–2580 (2018) [Zbl 1436.11087](https://zbmath.org/?q=an:1436.11087)
[MR 3897974](https://mathscinet.ams.org/mathscinet-getitem?mr=3897974)

[27] Flajolet, P., Sedgewick, R.: Analytic Combinatorics. Cambridge Univ. Press, Cambridge

(2009) [Zbl 1165.05001](https://zbmath.org/?q=an:1165.05001) [MR 2483235](https://mathscinet.ams.org/mathscinet-getitem?mr=2483235)

[28] Guralnick, R. M., Lorenz, M.: Orders of finite groups of matrices. In: Groups, Rings and

Algebras, Contemp. Math. 420, Amer. Math. Soc., Providence, RI, 141–161 (2006)
[Zbl 1203.20042](https://zbmath.org/?q=an:1203.20042) [MR 2279238](https://mathscinet.ams.org/mathscinet-getitem?mr=2279238)

[29] Krenn, D., Shallit, J.: Decidability and k-regular sequences. Theoret. Computer Sci. **907**,

34–44 (2022) [Zbl 07477123](https://zbmath.org/?q=an:07477123) [MR 4383214](https://mathscinet.ams.org/mathscinet-getitem?mr=4383214)

[30] Krull, W.: Parameterspezialisierung in Polynomringen. II. Das Grundpolynom. Arch. Math.

(Basel) **1**, 129–137 (1948) [Zbl 0034.16801](https://zbmath.org/?q=an:0034.16801) [MR 32587](https://mathscinet.ams.org/mathscinet-getitem?mr=32587)

[31] Mahler, K.: Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichun
gen. Math. Ann. **101**, 342–366 (1929) [Zbl 55.0115.01](https://zbmath.org/?q=an:55.0115.01)


A height gap theorem for coefficients of Mahler functions 2571


[32] Mahler, K.: Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktio
nen. Math. Z. **32**, 545–585 (1930) [Zbl 56.0186.01](https://zbmath.org/?q=an:56.0186.01) [MR 1545184](https://mathscinet.ams.org/mathscinet-getitem?mr=1545184)

[33] Mahler, K.: Über das Verschwinden von Potenzreihen mehrerer Veränderlichen in speziellen

Punktfolgen. Math. Ann. **103**, 573–587 (1930) [Zbl 56.0185.03](https://zbmath.org/?q=an:56.0185.03) [MR 1512638](https://mathscinet.ams.org/mathscinet-getitem?mr=1512638)

[34] Mahler, K.: On a special functional equation. J. London Math. Soc. **15**, 115–123 (1940)

[Zbl 66.0563.02](https://zbmath.org/?q=an:66.0563.02) [MR 2921](https://mathscinet.ams.org/mathscinet-getitem?mr=2921)

[35] Mandel, A., Simon, I.: On finite semigroups of matrices. Theoret. Computer Sci. **5**, 101–111

(1977/78) [Zbl 0368.20049](https://zbmath.org/?q=an:0368.20049) [MR 473070](https://mathscinet.ams.org/mathscinet-getitem?mr=473070)

[36] McNaughton, R., Zalcstein, Y.: The Burnside problem for semigroups. J. Algebra **34**, 292–299

(1975) [Zbl 0302.20054](https://zbmath.org/?q=an:0302.20054) [MR 374301](https://mathscinet.ams.org/mathscinet-getitem?mr=374301)

[37] Nishioka, K.: New approach in Mahler’s method. J. Reine Angew. Math. **407**, 202–219 (1990)

[Zbl 0694.10035](https://zbmath.org/?q=an:0694.10035) [MR 1048535](https://mathscinet.ams.org/mathscinet-getitem?mr=1048535)

[38] Nishioka, K.: Mahler Functions and Transcendence. Lecture Notes in Math. 1631, Springer,

Berlin (1996) [Zbl 0876.11034](https://zbmath.org/?q=an:0876.11034) [MR 1439966](https://mathscinet.ams.org/mathscinet-getitem?mr=1439966)

[39] Pastuszak, G.: The common invariant subspace problem and Tarski’s theorem. Electron. J.

Linear Algebra **32**, 343–356 (2017) [Zbl 1375.15017](https://zbmath.org/?q=an:1375.15017) [MR 3722552](https://mathscinet.ams.org/mathscinet-getitem?mr=3722552)


[40] Philippon, P.: Critères pour l’indépendance algébrique. Inst. Hautes Études Sci. Publ. Math.

**64**, 5–52 (1986) [Zbl 0615.10044](https://zbmath.org/?q=an:0615.10044) [MR 876159](https://mathscinet.ams.org/mathscinet-getitem?mr=876159)

[41] Philippon, P.: Critères pour l’indépendance algébrique dans les anneaux diophantiens. C. R.

Acad. Sci. Paris Sér. I Math. **315**, 511–515 (1992) [Zbl 0781.13011](https://zbmath.org/?q=an:0781.13011) [MR 1181282](https://mathscinet.ams.org/mathscinet-getitem?mr=1181282)

[42] Philippon, P.: Groupes de Galois et nombres automatiques. J. London Math. Soc. (2) **92**, 596–

614 (2015) [Zbl 1391.11087](https://zbmath.org/?q=an:1391.11087) [MR 3431652](https://mathscinet.ams.org/mathscinet-getitem?mr=3431652)

[43] Schur, I.: Über eine Klasse von endlichen Gruppen linearer Substitutionen. Sitzungsber.

Königl. Preuss. Akad. Wiss. Berlin **1905**, 77–91 [JFM 36.0194.02](https://zbmath.org/?q=an:36.0194.02)

[44] Siegel, C. L.: Über einige Anwendungen diophantischer Approximationen. Abh. Preuss.

Akad. Wiss. Phys.-Math. Kl. **1929**, no. 1, 70 pp. [JFM 56.0180.05](https://zbmath.org/?q=an:56.0180.05)

[45] Waldschmidt, M.: Diophantine Approximation on Linear Algebraic Groups. Grundlehren

Math. Wiss. 326, Springer, Berlin (2000) [Zbl 0944.11024](https://zbmath.org/?q=an:0944.11024) [MR 1756786](https://mathscinet.ams.org/mathscinet-getitem?mr=1756786)


