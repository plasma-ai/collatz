J. Eur. Math. Soc. 25, 2525–2571 (2023) DOI 10.4171/JEMS/1244 © 2022 European Mathematical Society Published by EMS Press and licensed under aCC BY 4.0license Boris Adamczewski · Jason Bell · Daniel Smertnig
# A height gap theorem for coefficients of Mahler functions

Received March 31, 2020

**Abstract.** We study the asymptotic growth of coefficients of Mahler power series with algebraic coefficients, as measured by their logarithmic Weil height. We show that there are five different growth behaviors, all of which being reached. Thus, there are *gaps* in the possible growths. In proving this height gap theorem, we find that a k-Mahler function is k-regular if and only if its coefficients have height in O.log n/. Moreover, we deduce that, over an arbitrary ground field of characteristic 0, a k-Mahler function is k-automatic if and only if its coefficients belong to a finite set. As a by-product of our results, we also recover a conjecture of Becker which was recently settled by Bell, Chyzak, Coons, and Dumas.

**Keywords.** Mahler functions, k-regular sequences, automatic sequences, Weil heights

## 1. Introduction

The study of power series solutions to linear differential equations with coefficients in QŒz provides a deep interplay between various fields of mathematics and physics, including combinatorics and number theory. For instance, the study of generating series in enumerative combinatorics benefits from the useful dictionary between asymptotics of coefficients of D-finite power series and the type of singularities of the corresponding differential equation (see [27]). More surprisingly, prescribing some kind of arithmetic behavior for coefficients gives rise to powerful number-theoretical consequences, as first perceived by Siegel [44] when introducing E- and G-functions, and pursued more recently by André [11,12] in his study of arithmetic Gevrey series. This paper deals with the arithmetic behavior of coefficients of *Mahler functions*, or M*-functions*, which are power series of a very different kind. Unless it is rational,

Boris Adamczewski: Univ Lyon, Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 43 blvd. du 11 novembre 1918, 69622 Villeurbanne Cedex, France; boris.adamczewski@math.cnrs.fr Jason Bell (corresponding author): Department of Pure Mathematics, University of Waterloo, Waterloo, ON, Canada N2L 3G1;jpbell@uwaterloo.ca Daniel Smertnig: Institute for Mathematics and Scientific Computing, University of Graz, NAWI Graz, Heinrichstrasse 36, 8010 Graz, Austria;daniel.smertnig@uni-graz.at

*Mathematics Subject Classification (2020)*: Primary 11J81; Secondary 39A06, 11B85, 11G50

<u>B. Adamczewski, J. Bell, Daniel Smertnig 2526</u> an M -function never satisfies a linear or even an algebraic differential equation <u>[</u>3]. Instead, M -functions are solutions to linear difference equations with coefficients in QŒz associated with the Mahler operator z 7! z
k, where k 2 is a natural number. Precisely, a power series f.z/ 2 QJzK is a k*-Mahler function*, or for short is k*-Mahler*, if it satisfies an equation of the form

k d p₀.z/f.z/ CC pd.z/f.z /D0 (1.1)

with p₀.z/;:::;pd.z/ 2 QŒz and p₀.z/pd.z/ ¤ 0. A power series is an M -function if it is a k-Mahler function for some k. The study of M -functions and their values was initiated at the end of the 1920s by Mahler [31–33], who developed a new direction in transcenden- tal number theory, nowadays known as Mahler’s method. In fact, Mahler only considered order one equations, but possibly inhomogeneous and also non-linear ones. The inter- est for M -functions of arbitrary order really took on a new significance at the beginning of the 1980s after Mendès France popularized among number theorists a result of Cob- ham [22] stating that *automatic power series* are M -functions. After recent results [5,42], the transcendence theory of M -functions mirrors exactly the one of E-functions. Beyond Mahler’s method and automata theory, it is worth mentioning that M -functions naturally occur as generating functions in various other topics such as combinatorics of partitions, numeration, and analysis of algorithms. In particular, the *regular power series* introduced by Allouche and Shallit [9] form a distinguished class of M -functions. There is also a mysterious interplay between G-functions and M -functions that deserves more attention. P₁ n P₁ n Indeed, for some G-functionsnD0anz 2 QJzK, the power seriesnD0vp.an/z, where vp.an/ is the p-adic valuation of an, turns out to be p-Mahler. This is likely related to the fact that Picard–Fuchs differential equations have a strong Frobenius struc- ture for almost all primes. In recent years, there is renewed interest in M -functions, as evidenced by the flourishing literature on this topic. The latter includes discussions on various perspectives such as transcendence and algebraic independence, combinatorics and theoretical computer science, the study of Mahler’s equations and associated Galois theories, and computational aspects. A number of references can be found in the sur- vey [1]. See also [3,4,7,16] for more recent ones.

*1.1. The Height Gap Theorem*
P₁ n Let us first recall that the coefficients of a k-Mahler functionnD0anz 2 QJzK satisfy some recurrence relation of the form

X s X d X s anD ˛jan jC ˇi;ja <u>n j</u>; k i j D1 i D1 j D0

where ˛jand ˇi;jare algebraic numbers, and n is large enough (see (5.1) and Lemma3.1). It follows that the field extension of Q generated by all coefficients anis a number field. In what follows, we will measure the coefficients of an M -function by their logarithmic Weil height.

*1.1.1. The logarithmic Weil height.* For a number field, we normalize the non-trivial absolute values as in [20]. Thus, for Q and p a prime we let jpjpD 1=p; for the archimedean place of Q we use the usual absolute value. For K a number field and a place w of K extending a place v of Q, let
j˛jwWDjNKw=Qv.˛/j 1=ŒK v WQ :

Then the set MK of places on K satisfies the product formula. For ˛ 2 Q the *logarithmic* *absolute Weil height* is defined by Y

h.˛/ D log max ¹1; j˛jvº; v2MK
where K is any number field containing ˛. The value h.˛/ in this definition does not depend on the choice of such a number field K. For a=b 2 Q X¹0º with a, b 2 Z, b ¤ 0, and gcd.a;b/ D 1,

h.a=b/ D log max ¹jaj; jbjº:
For more properties of the logarithmic Weil height, as well as for comparison with other notions of height, we refer the reader to [45, Chapter 3].

*1.1.2. Landau notation.* Let .an/n 0be a sequence of non-negative real numbers and .bn/n 0be a sequence of eventually positive real numbers. As usual, the notation an2
O.bn/ means that there exists a positive number c such that an<cbnfor every sufficiently large positive integer n, while the notation an2 o.bn/ means that an=bntends to zero as n tends to infinity. Moreover, sticking to the usual practice in number theory, we write an2 .bn/ when an62 o.bn/, that is, when there exists a positive number c such that an> cbnfor infinitely many positive integers n. We also write an2O\ .bn/ when both an2 O.bn/ and an2 .bn/. We are now ready to state our first main result.
P₁ n **Theorem 1.1** (Height Gap Theorem). *Let* f.z/ DnD0anz 2 QJzK *be an* M*-function.* *Then one of the following properties holds.*

(1) h.an/2O\ .n/*.*
(2) h.an/2O\ .log² n/*.*
(3) h.an/2O\ .log n/*.*
(4) h.an/2O\ .log log n/*.*
(5) h.an/ 2 O.1/*.* Theorem1.1implies that the coefficients of an M -function can only exhibit certain specific growth behaviors. For instance, as h.an/ 2 o.n/ forces h.an/ 2 O.log² n/, there cannot be such a power series with h.an/ log³ n. Thus, there are *gaps* in the possible growths. Let us make a few comments on Theorem1.1. In Section2, we provide the reader with examples for each of the five growth classes, thereby showing that all of them occur.

There is no chance in general of replacing lower bounds of the type  by stronger ones. P₁ n 2n For instance, the 2-Mahler functionnD02 z belongs to class (3), but most of its coefficients vanish. An M -function f.z/ can be uniquely specified by the finite data consisting of a k- Mahler equation it satisfies and sufficiently many initial coefficients of the power series. Assuming the knowledge of such data, we will show that it is decidable which of the five growth classes in Theorem1.1the function f.z/ falls into. This is Theorem12.1.

*1.2. Height and structural properties of* M*-functions* We already alluded to the fact that inside the ring of k-Mahler functions two subsets are usually distinguished, leading to the following hierarchy: ¹k-automatic functionsº ¨ ¹k-regular functionsº ¨ ¹k-Mahler functionsº: We refer the reader to [8] and Section3for precise definitions and more details about automatic and regular power series. The following result shows that each of these two subsets can be characterized within the k-Mahler functions by their coefficient growth, using the refined hierarchy provided by Theorem1.1.
P₁ n **Theorem 1.2.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function. Then the follow-* *ing two properties hold.*

(a) f.z/ *is* k*-automatic if and only if* h.an/ 2 O.1/*, that is, if and only if the sequence* an*takes values in a finite set.*
(b) f.z/ *is* k*-regular if and only if* h.an/ 2 O.log n/*.* Case(a)of Theorem1.2extends to arbitrary ground fields of characteristic 0 (see Theorem11.1). This generalizes the well-known fact that k-regular sequences taking only finitely many values are k-automatic [8, Theorem 16.1.5]. In fact, in proving Theorem1.1, we will show that each of the five growth classes corresponds to natural structural properties of the k-Mahler equation, respectively, the coefficient series. The corresponding results are stated in Theorems6.1,7.1,8.3, and9.1. Theorem1.2above provides only a sample. In order to get such structural results, we reinforce the importance of measuring the size of coefficients by their height and not only by their modulus. For instance, all the three Mahler functions

|1|1 n|1|
|---|---|---|
|nD0|nD0|nD0|

YnXn <u>1</u> Yn

.1 z² /; 2 z²;.1 z² /
1 z=2

have bounded rational coefficients, so we cannot distinguish them through the growth of their coefficients. This is a deficiency, for the first one is automatic, the second one is regular but not automatic, and the third one is not regular. However, their coefficients have different height growth behaviors and they can be distinguished by Theorem1.1. They belong respectively to classes (1), (3), and (5).

The decidability of growth properties of k-regular sequences with respect to the usual (archimedean) absolute value has recently been considered by Krenn and Shallit [29]. In contrast to our results, many of these properties become undecidable. For instance, it is undecidable whether the sequence of coefficients is bounded [29, Theorem D].

*Outline*

This article is organized as follows. Section2provides the reader with a collection of examples, showing that each of the five growth classes in the height gap theorem actually occurs. In Sections3and4, we give some background about Mahler equations, automatic and regular power series, and Mahler’s method. Sections5to9are then devoted to the proof of Theorem1.1. In fact, we prove the much more precise Theorems6.1,7.1,8.3, and9.1. In Section10, we discuss how our main results imply Becker’s conjecture. In Section11, we characterize those k-Mahler functions which are automatic over an arbi- trary ground field of characteristic 0. In the final Section12, we deal with the question of decidability in Theorem1.1.

*Notation*

Throughout the paper, we use the following notation. We let k 2 be a natural number. We let †kdenote the alphabet ¹0;1;:::;k 1º and † k denote the free monoid generated by †k, with neutral element ". Given a positive integer n, we set hnikWD wrwr 1w₀ for the canonical base-k expansion of n (written from most to least significant digit), Pri D0 i which means that n D wik with wi2 †kand wr6D 0. Note that by convention h0ikWD ". Conversely, if w WD w₀ wris a finite word over the alphabet †k, we set Pri D0 i ŒwkWD wr ik. We let U Q denote the set of all roots of unity. For 2 Q with k j ¤ 0, observe that there exists j >0 with D if and only if 2 U and has order coprime to k. We let UkU denote the set of roots of unity whose order is not coprime to k.

## 2. Witnessing examples

P₁ n In this section, we provide examples of Mahler functions f.z/ DnD0anz 2 QJzK for each of the five growth classes occurring in the Height Gap Theorem. We recall that a rational power series is k-Mahler for all k 2.

## Examples in O \ .n/

The upper bound h.an/ 2 O.n/ holds for every Mahler function, by Theorem1.1. To give examples of Mahler functions whose coefficient sequence has growth in O \ .n/, it therefore suffices to find examples whose coefficient series has growth in .n/.

(a)The coefficients of the rational function
X 1 1n n D 2 z 1 2z nD0

have linear growth since h.2 n / D n log 2.

(b)Let a, k 2 be integers and consider the transcendental infinite product
Y 1 1 X 1 D a z n : 1 azk n n nD0 nD0

This power series is k-Mahler and anis at least as large as the coefficient of z n in 1=.1 az/, that is, ana n. Hence h.an/ n log a. 1=kn

(c)The previous example has poles at a for all n 1, but it can be refined to one that is analytic in the open unit disk of C. Let a, k 2 be integers and let us consider the infinite product
Y 1 <u>1</u> X 1 D a z n 2 QJzK: 1 a1zk n n nD0 nD0

A partition of n into k-powers is an expression n D j₁k n 1CC j r k n rwith r 2 Z 0, 0 n₁ < < nr, and j₁;:::;jr2 Z0. Expanding the factors in the definition of the infinite product as geometric series, we see that X anD a

.j1CCjr/;
nDj1kn1CCjrknr

where the sum is over partitions of n into k-powers. The partition n D 1 CC 1 D n k⁰ gives a summand a n, and for all other summands j₁ CC jr<n. Let p be a prime divisor of a. Then janjpp n, and therefore h.an/ n log p.

## Examples in O \ .log² n/

The following example is typical of the Mahler functions in the class O \ .log² n/. It will play a prominent role in Section7.

(d)Let k 2 be an integer and consider the infinite product of cyclotomic polynomials
Y 1 1 X 1 D a z n : 1 zk n n nD0 nD0

As in(c)above, we see that the integer anis equal to the number of partitions of n into k-powers. The asymptotics of the coefficient sequence anwere first studied by Mahler [34], who proved that

<u>log² n</u> log an 2 log k

These results of Mahler have been refined and generalized by de Bruijn [21] and most recently by Dumas and Flajolet [24].

(e)Multiplying the infinite product in(d)by any non-zero k-regular power series with positive coefficients provides a transcendental k-Mahler function with the required growth behavior. In fact, Theorem3.8shows that examples in the class O \ .log² n/ are essentially all of that type. *Examples in* O \ .log n/
P₁ n For every regular sequence .an/n 0, the generating seriesnD0anz is an M -function, and examples for which h.an/2O\ .log n/ abound. We give some examples and refer the reader to [8, Chapter 16.5] and [9,10] for more.

(f)The rational power series
1 <u>z</u> Xn 2 D nz;

.1 z/ nD0
falls into this class, since h.n/ D log n. More generally, if p.z/ is a non-constant P₁ n polynomial with integer coefficients, thennD0p.n/z is a rational function with the required growth behavior.

(g)Let vp.n/ denote the p-adic valuation of the natural number n, where p is a prime number. The power series
1 X v

p.nŠ/z n;
nD0 is p-regular [9, Example 8]. Moreover, by Legendre’s formula vp.nŠ/ n=.p 1/.

(h)Let `ndenote the number of positive integers at most equal to n that can be written
P₁ n as a sum of three squares. The power seriesnD0`nz is 2-regular [8, Example

16.5.2]. Since every integer not of the form 4
a

.8b C 7/ can be written as a sum of
three squares, the sequence has the required growth behavior.

(i)Any linear representation .u;;v/ on the alphabet †kgives rise to a k-regular sequence (see Definition3.4). From our results, we will see that whenever there exists a word w 2 †
k such that the matrix.w/ has an eigenvalue that is neither 0 nor a root of unity, then the sequence associated with this linear representation has the required growth behavior.

*Examples in* O \ .log log n/

M -functions whose coefficients have growth in O \ .log log n/ can again be found by looking at generating functions of suitable k-regular sequences.

(j)The power series
1 X

.1 Cblog₂ nc/z
n nD1 is 2-regular [9, Example 11], and clearly has the required growth behavior.

(k)Let sndenote the sum of digits in the base-k expansion of n. Then clearly .sn/n 0
P₁ n is k-regular, and so the power seriesnD0snz is k-Mahler. Since sn2 O.log n/, we see that h.sn/ 2 O.log log n/. Moreover, for e 0 and n D k e 1 we have snD

.k 1/e.k 1/ logkn. Hence snhas the required growth behavior.
## Examples in O.1/

By Theorem1.2, this class of M -functions corresponds exactly to generating series of automatic sequences. We refer the reader to the monograph [8] for numerous examples, including the generating series of the Thue–Morse sequence, the Rudin–Shapiro sequence, the Baum–Sweet sequence, and the paperfolding sequence, to name a few.

## 3. Preliminaries

Throughout this section, we let K be a field. We will later restrict ourselves to K D Q. We recall k-Mahler, k-automatic, k-regular, and k-Becker power series and their relation to each other.

*3.1. Mahler functions, equations, and systems* Let us recall that a power series f.z/ 2 KJzK is a k-Mahler function if it satisfies an equation of the form (1.1), that is, if there exist a non-negative integer d and polynomials p₀.z/;:::;pd.z/ 2 KŒz, not all zero, such that
k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0:

It can be shown that every Mahler function satisfies such a functional equation with p₀.z/pd.z/ ¤ 0 and p₀.z/;:::;pd.z/ coprime [2, Lemma 4.1]. As we will only be interested in the asymptotic behavior of the coefficients, the following lemma allows a further simplification of the Mahler equation. P₁ n **Lemma 3.1.** *Suppose* f.z/ DnD0anz 2 KJzK *satisfies a Mahler equation*

k kd p₀.z/f.z/ D p₁.z/f.z / CC pd.z/f.z / (3.1)

*with* p₀.z/pd.z/ ¤ 0 *and* p₀.z/;:::;pd.z/ *coprime. Then there exists* n₀ 0 *such that* P₁ n an0¤ 0 *and* f₀.z/ WDnD0anCn0z *satisfies a* k*-Mahler equation*

k kd C1 q₀.z/f₀.z/ D q₁.z/f₀.z / CC qd C1.z/f₀.z /

*with polynomials* q₀.z/;:::;qd C1.z/ *satisfying the following conditions.*

(i) q₀.0/ D 1*.* (ii) *If* 2 K X¹0º*, then* p₀./ D 0 *implies* q₀./ D 0*.*
(iii) *If* 2 K X¹0º *with* p₀./ D 0 *and* k D*, then*qi./ ¤ 0 *for some* i 2¹1;:::;d C 1º*.* *Moreover, if* f.z/ *has at least two non-zero coefficients, then* f₀.z/ *is non-constant.*

*Proof.* By [2, Lemma 6.1]; the final statement requires an inspection of the proof.

We also need the following fact, a more general version of which is, for instance, proved in [2, Proposition 8.1].

**Lemma 3.2.** *If* f.z/ 2 KJzK *is* k*-Mahler and* e *is a positive integer, then* f.z/ *is also* k e *-Mahler.*

*3.1.1. Linear Mahler systems.* A power series f.z/ 2 KJzK is k-Mahler if and only if it satisfies a *linear* k*-Mahler system*. That is, there exist f₁.z/ WD f.z/;:::;fd.z/ 2 KJzK and A.z/ 2 GLd.K.z// such that
0 1 0 k 1 f₁.z/ f₁.z / B :: C B :: C @ : A D A.z/ @ : A : (3.2) fd.z/ fd.z k /

Indeed, given f.z/ satisfying a k-Mahler equation f.z/ D r₁.z/f.z k / CC k d r

d.z/f.z / with r₁.z/;:::;rd.z/ 2 K.z/ and rd.z/ ¤ 0, the vector
k d 1 T

f.z/;:::;f.z /
satisfies an equation of the form (3.2) with A.z/ a companion matrix. Conversely, iter- ating an equation of the form (3.2), and using the invertibility of A.z/, it follows k j that each fi.z / is contained in the finite-dimensional K.z/-vector space spanned k j by f₁.z/;:::;fd.z/. Hence the power series f₁.z /, j 0, are linearly dependent over KŒz.

*3.1.2. Analytic properties.* Let us assume that K D Q. If f.z/ 2 QJzK is a k-Mahler function, then there exists a number field K with f.z/ 2 KJzK. This is so because all sufficiently high coefficients of f.z/ are determined recursively by lower ones (see [23, Chapitre 3.2.2] or [6]). Let v be a place of K and jjvbe an absolute value associated with v. We let Kvdenote the completion of K with respect to the absolute value jjv. We also let Cvdenote the completion of the algebraic closure of Kvand K the algebraic closure of K in Cv. Recall that Cvis both algebraically closed and complete. The power series f.z/ is analytic in a neighborhood of 0 in Cv(see, for instance, [23, Chapitre 3.3]). The Mahler equation then implies that f.z/ is meromorphic in the open unit disk Bjjv.0;1/ in Cv.
*3.2. Automatic and regular power series* We recall the notion of k-automatic and k-regular sequences. For more background see Allouche and Shallit [8] or Berstel and Reutenauer [19, Chapter 5]. A sequence .an/n 0is k*-automatic* if there exists a finite automaton that, given as input the base-k representation of n, reaches an output state labeled by an. Equivalently, the sequence.an/n 0is k-automatic if and only if its k-kernel is a finite set.

**Definition 3.3.** Let **a** WD .an/n 0be a sequence with values in a set S. The k*-kernel* of **a** is ¹.akenCr/n 0W e 2 Z0; 0 r k e 1º:

Let us now restrict to sequences taking values in the field K. Then a sequence.an/n 0 is said to be k*-regular* if its k-kernel is contained in a finite-dimensional vector sub- space of the K-vector space of all K-valued sequences. Obviously k-automatic sequences are k-regular. A k-regular sequence is k-automatic if and only if it takes only finitely many values [8, Theorem 16.1.5]. There are several other characterizations of k-regular sequences [8, Theorems 16.1.3 and 16.2.3]. We recall one characterization that is relevant for our purpose.

**Definition 3.4.** A *linear representation* on the alphabet †kis a triple .u;;v/ where u 2 K¹ d, v 2 K d 1, and W † k ! K d d is a monoid homomorphism (d 2 Z0). The linear representation is *minimal* if the dimension d is minimal amongst all d⁰ 0 and d⁰-dimensional linear representations .u⁰; 0 ;v⁰/ such that u.w/v D u⁰ 0 .w/v⁰ for all w 2 † k. Equivalently, u.† k / spans K¹ d and.† k /v spans K d 1.

**Theorem 3.5.** *Let*.an/n 0*be a sequence taking values in* K*. The following statements* *are equivalent.*

(a) *The sequence*.an/n 0*is* k*-regular.*
(b) *There exists a* (*minimal*) *linear representation*.u;;v/ *on the alphabet* †k*such that* aŒw k D u.w/v *for all words* w 2 †
k *.*

*Proof.* The result is proved in [8, Theorem 16.2.3]. P₁ n A power series f.z/ DnD0anz 2 KJzK is said to be k*-automatic*, respectively k*-regular*, if the sequence.an/n 0is k-automatic, respectively k-regular.

*3.3. Becker power series* The connection between k-regular sequences in the sense of Allouche and Shallit and coefficients of k-Mahler power series was studied by Becker, who proved that k-regular power series are k-Mahler [14, Theorem 1]. He also showed that the converse is false in general: a k-Mahler power series need *not* be k-regular [14, Proposition 1]. However, he did obtain a partial converse. This motivates the next definition. **Definition 3.6.** A power series f.z/ 2 KJzK is a k*-Becker function* (or, in short, is k*-Becker*) if there exist a positive integer d and polynomials p₁.z/;:::;pd.z/ 2 KŒz such that
k kd

f.z/ D p₁.z/f.z / CC pd.z/f.z /:
P₁ n **Theorem 3.7** ([14, Theorem 2]). *If* f.z/ DnD0anz 2 QJzK *is a* k*-Becker power* *series, then it is* k*-regular.*

In view of these results, one may also ask for a precise characterization of k-regular power series in terms of k-Becker power series. This gives rise to a conjecture of Becker, recently settled in [16], and discussed in Section10. For Mahler functions, there exists the following useful decomposition due to Dumas.

**Theorem 3.8** ([23, Théorème 31, p. 153]). *Let* f.z/ 2 KJzK *be* k*-Mahler satisfying an* *equation* k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z /D0 *with* p₀.z/;:::;pd.z/ 2 KŒz *and* p₀.0/ D 1*. Then*

<u>g.z/</u>
f.z/ D Q₁
i; p₀.zk/ i D0 *where* g.z/ 2 KJzK *is a* k*-Becker power series.*

*3.4. The Mahler denominator* As is already hinted at by Becker’s result, the polynomial p₀.z/ in a Mahler equation (1.1) will play a prominent role in our arguments. This prompts the following definition. **Definition 3.9.** Let f.z/ 2 KJzK be a k-Mahler power series, and let
° X1 i ± I D p.z/ 2 KŒz W p.z/f.z/ 2 KŒzf.z k / : i D1 The k*-Mahler denominator* of f.z/ is the unique generator d.z/ 2 KŒz of the ideal I, with the lowest non-zero coefficient of d.z/ being 1.

Since KŒz is a principal ideal domain, there indeed exists such a generator. Observe that f.z/ is k-Becker if and only if d.z/ 1. It is tempting to hope that the k-Mahler denominator is equal to the polynomial p₀.z/ in the minimal k-Mahler equation, that is, the equation k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z /D0 with p₀.z/pd.z/ ¤ 0, minimal d, and coprime p₀.z/;:::;pd.z/. While this is often the case, in general this is *not* so. See Example3.10for a counterexample. By definition

d.z/ divides p₀.z/. It is tempting to hope that, to determine the types of roots of d.z/, it suffices to consider those of p₀.z/. Unfortunately, this hope is also thwarted by the following example.
## Example 3.10. The equation

.z 1=2/f.z/.z 1=8/.z³ 1=2/f.z³/D0
has only one non-zero solution (up to a scalar) and is minimal with respect to this solution. However, this solution is k-regular because

f.z/ D .z 1=8/.z² C 1=2z C 1=4/.z⁹ 1=2/f.z⁹/:
The expected pole at 1=2 disappears after one iteration of the equation.

We will see with Theorems6.1and7.1that locating the roots of the k-Mahler denom- inator provides a characterization of those k-Mahler functions with h.an/ 2 O.log² n/ and with h.an/ 2 O.log n/. However, given a Mahler function with h.an/ 2 O.log n/, its Mahler denominator is irrelevant in determining whether h.an/ 2 O.log log n/ or

h.an/ 2 O.1/. For instance, all the three 2-regular functions

|1|1 n|
|---|---|
|nD0|nD0 n|

YnX <u>1</u>2

.1 z² /; b z;;
1 z

where we let bndenote the number of 0’s in the binary expansion of n (with b₀ D 1), have a trivial Mahler denominator (i.e., d.z/ D 1). However, their coefficients have height in

O.1/, O \ .log log n/, and O \ .log n/, respectively.
## 4. Background about Mahler’s method

Let us consider a linear k-Mahler system 0 1 0 k 1 f₁.z/ f₁.z / B :: C B :: C @ : A D A.z/ @ : A; (4.1) fd.z/ fd.z k /

where A.z/ is a matrix in GLd.Q.z// and f₁.z/;:::;fd.z/ 2 QJzK. There exists a num- ber field K such that the fi.z/’s belong to KJzK and A.z/ 2 GLd.K.z//. Let v be a place of K and jjvbe an absolute value associated with v. As before, we let Kvdenote the com- pletion of K with respect to the absolute value jjv. We also let Cvdenote the completion of the algebraic closure of Kv, and K the algebraic closure of K in Cv.

**Definition 4.1.** A point ˛ 2 Cvis called *singular* with respect to (4.1) if there exists a k n non-negative integer n such that ˛ is a pole of one of the coefficients of the matrix A.z/ or of the matrix A 1 .z/. We say that ˛ is *regular* otherwise, that is, ˛ is regular if both k n1 kn

A.˛ / and A.˛ / are well-defined for every non-negative integer n. We recall that the power series f₁.z/;:::;fd.z/ are meromorphic in the open unit disc of Cvand analytic in some neighborhood of the origin. Moreover, if ˛ is a regular point such that j˛jv< 1, then the functions f₁.z/;:::;fd.z/ are well-defined at ˛. We also recall that given a field K, and elements a₁;:::;amin some field extension of K, the notation tr:degK.a₁;:::;am/ stands for the transcendence degree over K of the field extension K.a₁;:::;am/. **Theorem 4.2.** *Let* <u>f₁</u>.z/;:::;fd.z/ 2 KJzK *be related by a Mahler system of the* *form* (4.1)*. Let* ˛2K *with* 0 < j˛jv< 1 *be a regular point with respect to this system.* *Then*
tr:degK.f₁.˛/;:::;fd.˛// D tr:degK.z/.f₁.z/;:::;fd.z//:

In the case where jjvis the usual absolute value on C, this classical result is due to Nishioka [37]. The proof of Nishioka is based on some techniques from commutative algebra introduced in the framework of algebraic independence by Nesterenko in the late seventies. Recently, Fernandes [26] observed that Theorem4.2can also be deduced from a general algebraic independence criterion due to Philippon [40,41]. This allows her to extend Nishioka’s theorem to the framework of function fields of positive characteristic. Using the fact that the criteria obtained by Philippon also apply to any absolute value associated with a place of a number field (see for instance [40, Theorem 2.11]), we can argue exactly as in [26, proof of Theorem 1.3] to prove Theorem4.2.

**Theorem 4.3.** *Let* <u>f₁</u>.z/;:::;fd.z/ 2 KJzK *be related by a Mahler system of the* *form* (4.1)*. Let* ˛2K *with* 0 < j˛jv< 1 *be a regular point for this system. Then for* *all homogeneous polynomials* P.X₁;:::;Xd/ 2 KŒX₁;:::;Xd *such that*

P.f₁.˛/;:::;fd.˛// D 0;
*there exists* Q.z;X₁;:::;Xd/ 2 KŒz;X₁;:::;Xd*, homogeneous in* X₁;:::;Xd*, such* *that*

Q.z;f₁.z/;:::;fd.z// D 0
*and*

Q.˛;X₁;:::;Xd/ D P.X₁;:::;Xd/:
*Proof.* In the case where jjvis the usual absolute value on C, this result is due to Adam- czewski and Faverjon [5, Theorem 1.4]. It is obtained as a consequence of the main result of Philippon [42], which itself is based on Nishioka’s theorem. The strategy to deduce this result from Nishioka’s theorem is detailed in [5, Proposition 3.1]. The arguments are based on basic facts from commutative algebra that also apply to our more general framework. The main two ingredients that we have to be careful about are the following ones.

(i)A result by Krull saying that if p is a homogeneous ideal in KŒz;X₀;:::;Xd that is absolutely prime, then for all but finitely many ˛ 2 K, the ideal ev˛.p/ is a prime ideal of KŒX₀;:::;Xd. Here, we let ev˛W KŒz ! K denote the evaluation map at z D ˛. See [30]. (ii)The fact that the field extension L WD K.z/.f₁.z/;:::;fd.z// is regular, which means that an element of L is algebraic over K.z/ if and only if it belongs to K.z/. We can use (i) in our framework, for Krull proved his result for any base field K. To prove that (ii) also holds true in our framework, we need to know that a k-Mahler function in KJzK is either rational or transcendental over K.z/. There are several proofs for this result. For instance, [38, Theorem 5.1.7] provides a proof in the case where K is any field of characteristic 0. Then we can argue exactly as in [5, proof of Lemma 3.2] to deduce that the field extension K.z/.f₁.z/;:::;fd.z// is regular. As a corollary of Theorem4.3, we deduce the following result.

**Corollary 4.4.** *Let* f₁.z/;:::;fd.z/ 2 KJzK *be related by a Mahler system of the* *form* (4.1)*. Assume that* f₁.z/;:::;fd.z/ *are linearly independent over* K.z/*. Then there* *exists a real number* r*,*0<r <1*, such that for every* ˛2K *with* 0< j˛jv<r*, the numbers* f₁.˛/;:::;fd.˛/ *are well-defined and linearly independent over* K*.*

*Proof.* We first observe that if r is small enough, then ˛ is a regular point with respect to (4.1) and the numbers f₁.˛/;:::;fd.˛/ are thus well-defined. Then the result follows directly from Theorem4.3.

## 5. Generic upper bound

To prove(1)of Theorem1.1, giving a general upper bound on h.an/ for a Mahler function P₁ n

f.z/ DnD0anz 2 QJzK, we use a classical recursion for the sequence .an/n 0that is deduced from the Mahler equation. Since this is somewhat lengthy and the proof of the upper bound for h.an/ in case(2)of Theorem1.1, where we assume h.an/ 2 o.n/, works similarly, we establish both these bounds at the same time. We need the following lemma. For archimedean absolute values, a more general result for finitely generated semigroups of matrices can be found in [15]. **Lemma 5.1.** *Let* d *be a positive integer. Let* jj *be an absolute value on* Q*, and let* kk
d d d d *be an operator norm on* Q *with respect to* jj*. Let* A2Q *be a matrix such that* j j 1 *for every eigenvalue of* A*. Then* ´ n

O.n d 1 / *if* jj *is archimedean,*
kA k2

O.1/ *if* jj *is non-archimedean.*
s s *Proof.* It suffices to show the claim for a Jordan block ICN2Q where s d, where j j 1, and where N is the s s matrix with ones on the superdiagonal and zeroes everywhere else. Then N i is the matrix that has ones on the ith superdiagonal and zeroes everywhere else, with N i D 0 for i s. Thus

X s 1 n. I C N/ n D n i N i for n s. i i D0 Now ˇ ˇ n ˇ n ˇ

k. I C N/ k C max 1; ˇˇ ˇˇ
s 1 for some constant C, and the claim follows. P₁ n **Proposition 5.2.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function. Then the fol-* *lowing properties hold.*

(1) h.an/ 2 O.n/*.*
(2) *Suppose in addition that all roots of the* k*-Mahler denominator of* f.z/ *are contained* *in* ¹0º[ U*. Then* h.an/ 2 O.log² n/*.*

*Proof.* We may assume f.z/ ¤ 0. The series f.z/ satisfies a k-Mahler equation

k kd p₀.z/f.z/ D p₁.z/f.z / CC pd.z/f.z /

with p₀.z/ D d.z/ the k-Mahler denominator and d 1. Extend the sequence an to rational indices by setting arD 0 for all r 2 Q X Z0. Let s D max ¹deg pi.z/ W i 2 0;:::;dº. Let p₀.z/ D z m

.1 C ˛1z CC ˛s mz
s m <u>/</u> with ˛1;:::;˛s m2 Q, P j and, for i 2¹1;:::;dº, let pi.z/ Djs D0ˇi;jz with ˇi;j2 Q. Comparing coefficients in the Mahler equation, we have

|s m||d s|
|---|---|---|
|m j|n m j||
|j D1||i D1 j D0|

X X X anC ˛ a D ˇi;ja <u>n j</u> for n 2 Z. k i

Shifting the indices by m, we obtain

s X m X d X s anD ˛jan jC ˇi;ja<u>nCm j</u> for n 2 Z. (5.1) k i j D1 i D1 j D0

If n>m, then n>.n C m/=2.n C m j/=k i for i 1 and j 0. Thus, (5.1) allows the recursive computation of anfor n>m from a₀;:::;am. We now write this as a matrix equation. For i 2¹0;:::;dº, let 0 1 an=ki Ba

.n 1/=ki C
B C **a** i .n/ WD B : C : (5.2) @ :: A

a.n s/=ki
.sC1/.sC1/
Let A, B₁, :::, Bd2 Q be given by 0 1 ˇi;0ˇi;1::: ˇi;s B 0 0 ::: 0 C B C ˛ 0 BiD B : : : : C and A D; @ :: :: : : :: A Is s0s 1 0 0 ::: 0

1 s where ˛ D .˛1;:::;˛s m;0;:::;0/ 2 Q, Is sis the s s identity matrix, and 0s 1 is the s 1 matrix of zeroes. The characteristic polynomial of A is z sC1 C ˛1z s CC ˛s mz mC1 D z mCsC1 p₀.1=z/ 2 QŒz. Now X d **a₀**.n/ D A**a₀**.n 1/ C Bi**a**i.n C m/ for n>m: i D1 Fix n₀ >m. Recursively substituting for **a₀**.n j/, for n n₀ we get

n X n 01Xd **a₀**.n/ D A n n0 **a₀**.n₀/ C A j Bi**a**i.n C m j/: j D0 i D1

The recursion formula for .an/n 0implies that there is a number field K containing all ˛i, ˇi;jand anfor n 0. For each place v of K, let jjvbe the corresponding absolute value and let kkvbe the induced maximum norm. We also write kkvfor the operator norm on K

.sC1/.sC1/. Let "v.n/ D n if v is archimedean, and "v.n/ D 1 if v is non-archimedean.
Then

k**a₀**.n/kv"v.dn/ max ¹kA n n0 k vk**a₀**.n₀/kv; kA j k vkBikvk**a**i.n C m j/kvº; (5.3)

where i 2¹1;:::;dº and j 2¹0;:::;n n₀ 1º. Let S be the *finite* set consisting of all places v that are archimedean or for which kAkv>1, or janjv>1 for some n 2¹0;:::;n₀º, or kBikv> 1 for some i 2¹1;:::;dº. Note that, for v 62 S, also kA n k vkAk n v1 for all n 1. If v 62 S, then, by induction, the bound in (5.3) implies janjvk**a₀**.n/kv1 for all n n₀. Therefore Y

h.an/ D log max ¹1; janjvº:
v2S

To show the claims, it suffices to obtain suitable bounds on janjvfor v 2 S. We first prove the bound in (1). Let v 2 S. We show janjvc n for some c 2 R1and all n 1. First enlarge n₀ >m and pick c₀ 2 R1so that dnc 1Cm=2 c n=6 for all c 2 Rc0and n n₀. Let c 2 Rc0 be sufficiently large so that janjvc for all n 2¹1;:::;n₀º and so that kBikvc for all i 2¹1;:::;dº. Enlarging c further, also suppose kAkvc 1=3, so that kA n k vc n=3. We proceed by induction on n. For 1 n n₀ the claim is true by choice of c. For n>n₀, the inequality (5.3) gives

k**a₀**.n/kv"v.dn/ c

.n n0/=3 max ¹k**a₀**.n₀/kv; kBikvk**a**i.n C m j/kvº;
where i 2¹1;:::;dº and j 2¹0;:::;n n₀ 1º. By induction hypothesis, we can use (5.2) to estimate k**a**i.n C m j/kvc .nCm/=k c .nCm/=2, and therefore

k**a₀**.n/kvdn c

.n n0/=3 c c
.nCm/=2 D dnc 1Cm=2 c n 0 =3 c 5n=6 c n :

Thus janjvc n, as claimed. To show (2), we now assume in addition that all roots of p₀.z/ are contained in ¹0º[ U. Let v 2 S. We show that there exists c 2 R1such that janjvn c log n for all suf- ficiently large n. To this end, first note that we may choose c₀ 2 R1and enlarge n₀ >m so that dc³n sC1 n c log.n/ for all n n₀ and c c₀. Now let c 2 Rc0be sufficiently large so that janjvc for all n 2¹1;:::;n₀º and kBikvc for all i 2¹1;:::;dº. By our assumption on the roots of p₀.z/, all the eigenvalues of A are contained in ¹0º[ U. Thus kA n k v2 O.n s / by Lemma5.1, and we can also assume kA n k vcn s for n 1, enlarging c if necessary. Since k 2>1 C m=n₀, enlarging c further, we may also assume

c.log k log.1 C m=n₀//>s C 1

2 c.log k log.1Cm=n0//.sC1/ 2 c.log k log.1Cm=n//.sC1/ and even dc n₀. Then dc n for all n n₀. We show k**a₀**.n/kvn c log n for all n n₀ by induction. Let n n₀. The bound (5.3) gives

k**a₀**.n/kv"v.dn/cn s max ¹k**a₀**.n₀/kv; kBikvk**a**i.n C m j/kvº;

where i 2¹1;:::;dº and j 2¹0;:::;n n₀ 1º. By induction hypothesis, we can use (5.2) to estimate ²c log.<u>nC</u> k <u>m</u> / ³ <u>n C m</u> k**a**i.n C m j/kvmax c; : k

With the latter bound of the maximum,

c log. <u>nCm</u> / sC1<u>n C m</u> k 2 sC1Cc log. <u>nCm</u> / k**a₀**.n/kvdcn c dc nk k dc²n sC1Cc log nCc log.1Cm=n/ c log k n c log n I

in case k**a**i.n C m j/kvc we have

k**a₀**.n/kvdc³n sC1 n c log n :

We have thus established the general growth bound for the coefficients of a Mahler function: the height of the nth coefficient is at most linear in n.

## 6. First gap: characterization of totally analytic Mahler functions

P₁ n In this section, we characterize k-Mahler functions f.z/ DnD0anz 2 QJzK with

h.an/ 2 o.n/. Let f.z/ 2 QJzK be an M -function. There exists a number field K such that f.z/ 2 KJzK, and for every place v of K, we may consider f.z/ as a power series over the algebraic closure Cvof the completion Kv. Then f.z/ has a positive radius of convergence, and it is meromorphic in the open unit disk of Cv. Moreover, for all but finitely many places of K, the radius of convergence of f.z/ is equal to 1. Hence, an M -function is *globally analytic*. We say that f.z/ is *totally analytic* if, for every place v of K, f.z/ is analytic in the open unit disk of Cv.
P₁ n **Theorem 6.1.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function. The following* *statements are equivalent.*

(a) h.an/ 2 o.n/*.*
(b) *Every non-zero root of the* k*-Mahler denominator of* f.z/ *belongs to* U.*i.e., is a root* *of unity*/*.*
(c) *The power series* f.z/ *is totally analytic.*
(d) h.an/ 2 O.log² n/*.*

The crucial step here lies in showing that all roots of the k-Mahler denominator are contained in ¹0º[ U. This relies on the deep results on Mahler’s method by Nishioka, Philippon, Fernandes, as well as by Adamczewski and Faverjon that were recalled in Section4. But first we need the following easy lemma. P₁ n **Lemma 6.2.** *Let* f.z/ DnD0anz 2 QJzK *be a power series that is* not *a polynomial.* *If* h.an/ 2 o.n/*, then* f.z/ *has radius of convergence* 1 *for every absolute value of* Q*.*

*Proof.* Fix an absolute value jj on Q, and let p n 1 D lim sup janj 2 R0[¹1º n!1

be the radius of convergence of f.z/. We show D 1 by contradiction. Suppose first p > 1. Choose 0 2 R>0with 1 < 0 <. Since lim sup n ja jD 1=<1= 0, we have ja j.1= 0 / n for all sufficiently n!1 n n large n. Since f is not a polynomial, there exist infinitely many such n with an¤ 0, and for these jan 1j. 0 / n. One has h.an/ D h.an 1/ as a consequence of the product formula. It follows that h.an/ D h.an 1/ log jan 1j n log 0, in contradiction to our assumption. Suppose now < 1, and choose < 0 < 1. Then, for all n₀ 0, there exists an n n₀ such that janj .1= 0 / n. Hence h.an/ log janj n log.1= 0 / again yields a contradiction.

We also require the notion of Cartier operators in the next proof.

**Definition 6.3.** For every r 2 †k, we define a *Cartier operator* rW QJzK ! QJzK by

X 1 X 1 ranz n D aknCrz n : nD0 nD0

Note that if p.z/ 2 QŒz, then deg.r.p.z///.deg p/=k. Moreover, if j 1, then a short computation yields

k jkj 1 rp.z/f.z / D r.p.z// f.z /:

**Proposition 6.4.** *Let* f.z/ 2 QJzK *be* k*-Mahler and let* d.z/ 2 Q<u>Œz</u> *be its* k*-Mahler* *denominator. If* 2 Q *is a root of* d.z/*, and* jj *is an absolute value on* Q *with* 0< j j <1*,* *then the radius of convergence of* f.z/ *with respect to this absolute value is strictly less* *than* 1*.*

*Proof.* Let us first consider a minimal homogeneous equation associated with f.z/:

k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0: (6.1)

By minimal, we mean that p₀.z/pd.z/ ¤ 0, that d is minimal, and that p₀.z/;:::;pd.z/ 2 QŒz are relatively prime. If f.z/ D 0, then we can take d D 0 and p₀.z/ D 1. Thus also d.z/ D 1 and the claim is trivially true. We may assume f.z/ ¤ 0, so that d 1.

As in Section4, we can assume that there exists a number field K containing and all coefficients of f.z/ as well as the coefficients of the polynomials p₀.z/;:::;pd.z/. Further, jj on K arises from a place v of K, and Cvis the algebraic closure of the com- pletion Kv, with K denoting the algebraic closure of K inside Cv. k d 1 We claim that f.z/;:::;f.z / are linearly independent over K.z/. By way of con- tradiction, suppose that this is not the case. Then there exist q₀.z/;:::;qd 1.z/ 2 KŒz, not all zero, such that k d 1 q₀.z/f.z/ CC qd 1.z/f.z / D 0:

Since the coefficients of q₀.z/;:::;qd.z/ are all algebraic over Q, we can assume q₀.z/;:::;qd.z/ 2 QŒz. Let t 2¹0;:::;d 1º be minimal with qt.z/ ¤ 0, say qt.z/ D PM j P₁ j Dmbjz with bm, bM¤ 0. Let m DD0k m with m 2 †kbe the base-k expan- sion of m (with all but finitely many m being zero). Setting  D mtıı m0, we see .qt.z// ¤ 0. Then k d 1 t .qt.z//f.z/ CC .qd 1.z//f.z /D0

is a k-Mahler equation for f.z/, contradicting the minimality of d. Therefore k d 1

f.z/;:::;f.z / must be linearly independent over K.z/, as claimed. Now
0 1 0 1

f.z/ f.z
k / B :: C B :: C @ : A D A.z/ @ : A k d 1kd

f.z / f.z /
with 0 p 1 .z/ p2.z/ pd 1.z/ pd.z/ 1 p 0 .z/ p0.z/ p0.z/ p0.z/ B C B 1 0 0 0 C B C B ::: : :: : :: C

A.z/ D B 0 1 C 2 GLd.K.z//: B C B :: : : : : :: C @ : : : 0 : A
0 0 1 0

By Corollary4.4, we see that

k nknC1knCd 1

f. /;f. /;:::;f. /
are linearly independent over K, as long as n is large enough, say n n₀. Now, iterating (6.1), we obtain an equation of the form

k n 0 kn0Cd 1 r₀.z/f.z/ C r₁.z/f.z / CC rd.z/f.z / D 0; (6.2)

where we assume without any loss of generality that r₀.z/;:::;rd.z/ 2 KŒz are relatively prime. We claim that f.z/ has a pole at. Let us assume by contradiction that f.z/ is well-defined at. Since d./ D 0, it follows that r₀./ D 0 and we get

k n 0 kn0Cd 1 r₁./f. / CC rd./f. / D 0:

k n 0 kn0Cd 1 Since f. /;:::;f. / are linearly independent over K, all the ri.z/ should vanish at, contradicting the fact that they are relatively prime. Hence, f.z/ has a pole at and its radius of convergence is therefore less than 1.

We now have the ingredients to characterize Mahler functions with h.an/ 2 o.n/. P₁ n *Proof of Theorem* 6.1*.* Let f.z/ DnD0anz 2 QJzK be k-Mahler.

(a))(c)Suppose h.an/ 2 o.n/. By Lemma6.2the series f.z/ has radius of conver-
gence at least 1 with respect to every absolute value jj on Q.

(c))(b)Suppose now f.z/ has radius of convergence at least 1 with respect to every
absolute value jj on Q. Let d.z/ 2 QŒz be the k-Mahler denominator of f.z/. Suppose there exists 2 Q X¹0º with d./ D 0 such that is *not* a root of unity. By Kronecker’s Theorem there exists an absolute value jj on Q for which j j < 1. By Proposition6.4, the series f.z/ has radius of convergence strictly less than 1 for this absolute value, a contradiction.

(b))(d)Suppose all roots of the k-Mahler denominator d.z/ 2 QŒz of f.z/ are
contained in ¹0º[ U. Then h.an/ 2 O.log² n/ by Proposition5.2(2).

(d))(a)Clearly h.an/ 2 O.log² n/ implies h.an/ 2 o.n/.
## 7. Second gap: characterization of regular Mahler functions

P₁ n In this section, we characterize Mahler functions f.z/ DnD0anz 2 QJzK with h.an/ 2 o.log² n/. The following result also proves case(b)of Theorem1.2. P₁ n **Theorem 7.1.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function. The following* *statements are equivalent.*

(a) h.an/ 2 o.log² n/*.*
(b) *Every non-zero root of the* k*-Mahler denominator of* f.z/ *belongs to* Uk*.*
(c) *The power series* f.z/ *is* k*-regular.*
(d) h.an/ 2 O.log n/*.* We already know that if h.an/ 2 o.log² n/, then every root of the k-Mahler denom- inator d.z/ of f.z/ is in ¹0º[ U. The brunt of the work in this section lies in showing
k j 2¹0º[ Uk, that is, if ¤ 0, then ¤ for all j >0. This requires a careful analysis of the asymptotics of f.z/ at such a hypothetical root of d.z/ to establish a contradiction. We start with some estimates. P₁ n **Lemma 7.2.** *Let* f.z/ DnD0anz 2 RJzK *be a power series with non-negative coef-* *ficients. Suppose there exists* c 2 R>0*with* ann c log n *for all sufficiently large* n*. Let* c⁰;" 2 R>0*with* c⁰ >2c*. Then there exists* t₀ 2 Œ0;1/ *such that*

X ant n <" *for all* t 2 Œt₀;1/ *and* m c⁰=.1 t/: nDdm log2me

*Proof.* By assumption, for large n,

ant n exp.c log² n C n log t/:

We will show that, for sufficiently large m (ensured by choice of t₀) and n m log² m,

c log² n C n log t <u>1</u> 2 n log t: (7.1)

We first show how to conclude the proof using (7.1). We have ant n t n=2 and

X 1 t dm log2me=2

.1 C t/t dm log2me=2
2t dm log2me=2 p ant n p D < 2 1 t 1 t 1 t nDdm log me

We need to bound the right side by a constant. Using m c⁰=.1 t/ and t 2 Œ0;1/, we have dm log2me=2 0 0 2t c log t2c log log 2 C log log.1 t/: (7.2) 1 t 2.1 t/ 1 t

Recall limt !1log t=.1 t/ D1 and log².c⁰=.1 t// log².1 t/ for t ! 1. Hence the right side of (7.2) tends to 1 as t ! 1. Choosing t₀ 2 Œ0;1/ sufficiently close to 1, we get X 1 ant n " for t 2 Œt₀;1/ and m c⁰=.1 t/. nDdm log2me

It remains to show the bound in (7.1). The latter is equivalent to c log² nC <u>1</u> 2 nlogt 0. Since log t t 1 c⁰=m, it suffices to show

2<u>c⁰</u>2 c log n n 0 for n m log m: (7.3) 2m

We first show this for n D m log² m. Now

2 2 2<u>c⁰</u>0 2 c log.m log m/ m.log m/.c c =2/ log m 2m as a function in m for m !1, and c c⁰=2 is negative by choice of c⁰. Thus, for suf- 2 2 2 <u>c</u>0 ficiently large m, we have c log.m log m/ m.log m/ 2m

0. We can ensure a large
enough m by choosing t₀ 2 Œ0;1/ sufficiently close to 1. 2 <u>c</u>00 <u>2c logn</u> Now, set g.n/ WD c log n and h.n/ WD n 2m. Then g.n/ D n, and hence

0 2<u>2c log m C 2c log.log² m/ 2c</u>

g.m log m/ D
2 m log m m log m

Thus, choosing m sufficiently large, we may also ensure

0 2 0 2<u>c⁰</u>

g.m log m/ h.m log m/ D
2m

Since g.n/ is concave for n exp.1/, this ensures g.n/ h.n/ for n m log² m. This proves (7.1) and ends the proof of the lemma.

P₁ n **Lemma 7.3.** *Let* f.z/ DnD0anz 2 RJzK *be a power series with non-negative coef-* *ficients. Let* a 2 R0*and* b;c 2 R>0*. Assume that there exist a sequence*.tj/j 0! 1 *in* Œ0;1/ *and* m₀ 2 Z0*such that*

f.tj/.1 tj/
a exp.c log² m/tjmb*for all* j 0 *and* m m₀*.*

*Then there exist* c⁰ 2 R>0*and infinitely many* n 1 *with* an> exp.c⁰ log² n/*.*

*Proof.* Without any loss of generality we can assume that there exists a constant c⁰ >2c such that anexp.c⁰ log² n/ for all sufficiently large n. Indeed, otherwise the result holds trivially. By the previous lemma, for all sufficiently large j and m 3c⁰=.1 tj/, we have

X 1 antjn1: nDdm log2me

Let mjDd3c⁰=.1 tj/e and

a 2 mjb 2 AjD log .1 tj/ exp.c log mj/t j D a log.1 tj/ C c log mjC mjb log tj:

Then, for sufficiently large j,

bmj X log2mjc antjnexp.Aj/ 1: nD0

Since 0 0 <u>3c 3c</u> C 1 b log tjmjb log tjb log tj; 1 tj1 tj

and ..log tj/=.1 tj//j 0!1, we find .mjb log tj/j 0!3c⁰b. Since we have log².1=.1 tj// D log².1 tj/ and therefore log² mjlog².1 tj/, we see that Aj c log² mj. Choosing j sufficiently large, we may assume

<u>c</u>2 Ajlog mj: 2 Therefore, again restricting to large enough j for the last inequality,

bmj X log2mjc <u>c</u>2 antjnexp Aj1 exp log mj: nD0 4

By the pigeonhole principle, there exists 0 njmjlog² mjsuch that

<u>c</u>2 2 anjexp log mj=.1 C mjlog mj/: 4

Thus <u>c c</u> log anjlog mjlog.mjlog mjC 1/ log mj:

We may assume log anj 8 <u>c</u> log² mj. To finish, since njmjlog² mj, we have

## log² njlog².mjlog² mj/ log² mj:

We may take log²nj2 log²mj, so that log anj 16 <u>c</u> log²nj. Since log anj 8 <u>c</u> log²mj and .mj/j 0!1, also .nj/j 0!1. Thus there are in fact infinitely many distinct such nj.

**Lemma 7.4.** *Let* 2 C *with* k

D*. Let* p.z/ 2 CŒz *with* p.0/ D 1 *and* p./ ¤ 0*. Then*
k n *there exists* c 2 R>0*such that, for all* t 2 Œ0;1/ *with* p.t /¤0 *for all* n 0*,*

ˇ Y1 n1 ˇ ˇkˇc ˇ p.t / ˇ > j1 tj : nD0

*Proof.* The proof is the same as the one of the lower bound in [2, Lemma 9.5 and Propo- sition 9.2]. Let ˛1;:::;˛sdenote the roots of p.z/ (with multiplicity). Then

p.z/ D .1 ˛1 1z/.1 ˛s 1z/:
k n It suffices to show the claim for 1 ˛1 1z. Suppose t 2 Œ0;1 is such that t ¤ ˛1for Q₁ k n1 all n 0. Then the infinite productnD0.1 ˛1 1t / converges, and ˇ Y1ˇ Y 1 Y 1 ˇ <u>1</u> ˇ <u>1</u> 1 kn ˇ ˇ exp.j˛ jt /: ˇ 1 ˛ 1 tk n ˇ 1 Cj˛ 1 jtk n 1 nD0 1 nD0 1 nD0

Then, by [2, Lemma 9.4],

|1|1 1 n|
|---|---|
|nD0 1 1|nD1|

YnX <u>tj˛1</u> 1<u>jk</u> exp.j˛ jt k / exp j˛1 1j.1 1=k/ D .1 t/k 1: n

Let B.;r/ C, respectively B.;r/ C, denote the open, respectively closed, disc of radius r 2 R0with center 2 C.

**Lemma 7.5** (Special case of [2, Lemma 10.2]). *Let* d 2 Z>0*, let* 2 C X¹0º *be such* *that* k D*, and let* AW B.0;1/ ! C d d *be a continuous, matrix-valued function. Assume* *that* w.z/ 2 CJzK d *satisfies the equation*

w./ D A./w.
k / *for all* 2 B.0;1/*.*

*Assume also that the following properties hold.*

(i) *The coordinates of* w.z/ *are analytic in* B.0;1/*.* (ii) *The matrix* A./ *is* not *nilpotent.*
(iii) *The set* ¹w./ W 2 B.0;1/º *is not contained in a proper vector subspace of* C d *.* *Then there exist* c 2 R>0*and a sequence*.tj/j 0! 1 *in* Œ0;1/ *such that*

kw.tj/k > j1 tjj c *for all* j 0:

*Proof.* This is [2, Lemma 10.2] in the special case D 0. We do not assume w.z/ to be continuous in B.0;1/, but this assumption is never used in the proof and is therefore superfluous.

**Lemma 7.6.** *Let* b 2 Z>0*and* a*,* a⁰ 2 R *with* a⁰ > a > 0*. Then there exists* t₀ 2 Œ0;1/ *such that* 1=b a a0

.1 t / >.1 t/ *for all* t 2 Œt₀;1/*.*
*Proof.* For t 2 Œ0;1/ we have

X b 1 1 t D .1 t 1=b / t i=b

b.1 t 1=b /:
i D0 a 0a a Moreover,.1 t/ <1=b for t sufficiently close to 1. Then

a 0 1=b a<u>.1 t/</u>a0

.1 t /
a 0a a>.1 t/ :

.1 t/ b
Armed with these estimates, we can finally prove a further restriction on the roots of the k-Mahler denominator. This is the key step in the current section. The arguments are in many aspects very similar to those used by Adamczewski and Bell [2, §11]. P₁ n **Proposition 7.7.** *Let* f.z/ DnD0anz 2 CJzK *be a* k*-Mahler series that is analytic in* k j 0 j0

B.0;1/*. Let* 2 U *with* D *for some* j₀ 1*, and let* l D k*. Suppose there exists* *an* l*-Mahler equation*
l ld p₀.z/f.z/ D p₁.z/f.z / CC pd.z/f.z /;

*with* p₀.z/;:::;pd.z/ 2 CŒz *coprime, with* p₀.z/pd.z/ ¤ 0*, and such that* p₀./ D 0*.* *Then there exist* a;b;c 2 R>0*,* m₀*,* n₀ 2 Z0*, and a sequence*.tj/j 0! 1 *in* Œ0;1/ *such that* ˇX1ˇ ˇnˇa 2 mc ˇ anCn0.tj/ ˇ.1 tj/ exp.b log m/tj*for all* j 0 *and* m m₀*.* nD0

*Proof.* Applying Lemma3.1, there exist n₀ 0 and q₀.z/;:::;qd C1.z/ 2 CŒz such that an0¤ 0 and X 1 f₀.z/ D anCn0z n nD0 satisfies l ld C1 q₀.z/f₀.z/ D q₁.z/f₀.z / CC qd C1f₀.z /;

with q₀.0/ D 1, q₀./ D 0, and qi./ ¤ 0 for some i 2¹1;:::;d C 1º. Leti2 Z0be the order of vanishing of qi.z/ at. Define ² ³ <u>iC.i 1/0</u> r WD min W i 2 1;:::;d C 1 2 Q0: i

Since0>0 andiD 0 for some i 2¹1;:::;d C 1º, we have r <0. Defining

Y 1 <u>q₀.z</u> l n <u>/</u>

g.z/ WD f₀.z/
l nr nD0

.1 z /
we obtain d X C1 i Y 1 ln l i <u>1 q₀.z /</u>

g.z/ D ri.z/g.z / with ri.z/ D qi.z/
r lnr 2 C.z/:

.1 z/ nD1
.1 z /
i D1 l i 1 In the expression for ri.z/, the denominator has roots at every ! 2 C for which ! D 1. If ! ¤ 1, then r <0guarantees that ri.z/ does not actually have a pole at !. For ! D 1, this is ensured by iriC.i 1/0. Thus, all ri.z/ are in fact polynomials. Moreover, by choice of r, there exists an i₀ 2¹1;:::;d C 1º such that ri0.1/ ¤ 0.

**Claim.** *There exist* a 2 R>0*and a sequence*.tj/j 0! 1 *in* Œ0;1/ *with*

jg.tj/j .1 tj/ a :

*Proof of Claim.* First we deal with the degenerate case in which g.z/ is constant. Then

g.z/ D g.0/ and from the definition of g we see g.0/ ¤ 0 since f₀.0/ ¤ 0 and q₀.0/ D 1. Choosing a D 1, any sequence .tj/j 0! 1 in Œ0;1/ satisfies jg.tj/j > 1 tjfor suffi- ciently large j. From now on we may assume that g.z/ is *not* constant. We are going to apply Lemma7.5. Denote by kk the maximum norm with respect
l ldT to jj. Let w.z/ D .g.z/;g.z /;:::;g.z // and 0 1 r₁.z/ r₂.z/ ::: rd 1.z/ rd.z/ rd C1.z/ B 1 0 ::: 0 0 0 C B C B C B 0 1 ::: 0 0 0 C B :: :: :: ::

C.d C1/.d C1/
A.z/ D B : : C2C.z/ : B : 0 : : : : C B
: : C B : : C @ : : ::: 1 0 0 A 0 0 ::: 0 1 0

Then w.z/ D A.z/w.z l /. The coordinates of A.z/ are polynomials and hence of course continuous. We verify the conditions of Lemma7.5.

(i)The coordinates of w.z/ are analytic in B.0;1/ since g.z/ is analytic in B.0;1/. (ii)The characteristic polynomial of A.z/ is
y d C1 r₁.z/y d r d C1.z/ 2 C.z/Œy:

Since ri0.1/ ¤ 0, the matrix A.1/ is not nilpotent. (iii)Suppose that S D¹w./ W 2 B.0;1/º is contained in a proper subspace of C d. l d Then there exist ˛0;:::;˛d2 C, not all zero, such that ˛0g./ CC ˛dg. /D0 for l d all 2 B.0;1/. Since g.z/ is analytic in B.0;1/ this forces ˛0g.z/ CC ˛dg.z / D 0. But then g.z/ is constant by [2, Lemma 7.9], a contradiction. Hence the set S is not contained in a proper subspace of C d.

Applying Lemma7.5, there exist a 2 R>0and a sequence .tj/j 0! 1 in Œ0;1/ such that kw.tj/k >.1 tj/ a for all j 0:

Restricting to a subsequence and making a substitution, we may assume that there exists i 2 Œ0;d and b D l i such that jg.tj/j >.1 t j1=b / a for j 0. Applying Lemma7.6and replacing a by a slightly larger constant, we may actually take jg.tj/j > .1 tj/ a for all j 0. (Claim)

By the result of Mahler (see Example(d)in Section2), there exists a constant c 2 R>0 such that, for some m₀ 0,

Y 1 nX 1

.1 tjl/ 1
exp.c log² n/tjn: nD0 nDm0

Thus Y 1 n

.1 tjl/ 1
exp.c log² m/tjmfor all m m₀. nD0 The lower bound for g.z/ together with the fact that f₀.z/ is analytic in B.0;1/ n0 implies q₀.t jl /¤0 for all n 0. By Lemma7.4, there exists a 2 R>0such that

ˇ Y1 ln 0 ˇ ˇ<u>.1 t</u> <u>j</u> <u>/</u> ˇ a 0 ˇ n ˇ >.1 t j/ for j large enough. ˇ q .t l / ˇ nD0 0 j

With b D0r >0, we conclude, for m m₀, that ˇ Y1 lnrˇ ˇ<u>.1 t</u> <u>j</u> <u>/</u> ˇ aCa02 jf₀.tj/jDjg.tj/j ˇˇ l n ˇˇ >.1 t j/ exp.cb log m/tjmb: nD0 q₀.t j / P₁ n **Proposition 7.8.** *Let* f.z/ DnD0anz 2 QJzK *be* k*-Mahler and suppose that* h.an/ 2

o.log² n/*. Then the roots of the* k*-Mahler denominator of* f.z/ *are contained in* ¹0º[ Uk*.* *Proof.* Let d.z/ be the k-Mahler denominator of f.z/. Suppose that 2 Q X¹0º is such
k j that d./ D 0. Then 2 U by Theorem6.1. We have to show ¤ for all j 1. k j 0 j0 Suppose to the contrary that D for some j₀ 1. Let l D k. Then f.z/ is also l -Mahler by Lemma3.2. Let p₀.z/;:::;pd.z/ 2 QŒz be coprime, with p₀.z/pd.z/ ¤ 0, such that l ld p₀.z/f.z/ D p₁.z/f.z / CC pd.z/f.z /:

Since this is also a k-Mahler equation for f.z/, the k-Mahler denominator d.z/ divides p₀.z/, hence p<u>0</u>./ D 0. Fix any embedding Q ,! C, and thereby an archimedean abso- lute value on Q. We apply Proposition7.7to conclude that there exist a;b;c 2 R>0, m₀;n₀ 2 Z0, and a sequence .tj/j 0! 1 in Œ0;1/ such that

jf₀.tj/j .1 tj/ a exp.b log² m/tjmcfor all j 0 and m m₀,

P₁ n P₁ n where f₀.z/ DnD0anCn0z. SincenD0janCn0jt jf₀.t/j for t 2 Œ0;1/, the con- P₁ n 0 ditions of Lemma7.3are satisfied fornD0janCn0jz. Thus there exist c 2 R>0such that janj exp.c⁰ log² n/ infinitely often. Thus h.an/ 62 o.log² n/; a contradiction.

Once we know that all roots of the k-Mahler denominator of f.z/ are contained in ¹0º[ Ukit is not hard to show that f.z/ is k-regular. This was shown by Dumas [23, Théorème 30]; see also [16, Proposition 2]. We recall the proof. k j Keep in mind that Ukconsists of all roots of unity for which ¤ for all j 1. In particular, 1 62 Uk. By [2, Proposition 7.8], the infinite product

Y 1 n

.1 1 z k
/ 1 nD0

is k-regular for 2 Uk. P₁ n **Proposition 7.9.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler series and suppose that*

h.an/ 2 o.log² n/*. Then* f.z/ *is a* k*-regular power series.* *Proof.* Since every polynomial is k-regular, and sums of k-regular sequences are k-
P₁ n regular, it suffices to show the claim fornD0anCn0z for some n₀ 0. By Lemma3.1 we may therefore assume d.0/ D 1 for the k-Mahler denominator d.z/ of f.z/. By Propo- sition7.8, all roots of d.z/ are contained in Uk. By Theorem3.8we can write

<u>g.z/</u>
f.z/ D Q₁
k n nD0d.z / with a k-Becker series g.z/. By Theorem3.7, the series g.z/ is k-regular. Because

Y 1 n

.1 1 z k
/ 1 nD0

is k-regular for 2 Uk, and products of k-regular series are k-regular, also f.z/ is k-regular.

Allouche and Shallit [9, Theorem 2.10] show janj2 O.n c / for a C-valued k-regular sequence. A similar argument bounds the height of the coefficients. P₁ n **Lemma 7.10.** *If* f.z/ DnD0anz 2 QJzK *is* k*-regular, then* h.an/ 2 O.log n/*.*

*Proof.* For n 2 Z0, we recall that hnik2 † k is the canonical base-k expansion of n. By Theorem3.5there exists a linear representation .u;;v/ (of some dimension d 2 Z0) such that anD u.hnik/v for all n 2 Z0. Moreover, using basic properties of the loga- rithmic Weil height (see [45, Chapter 3]), we deduce that

h.u.w/v/ 2 O.jwj/ for w 2 †
k.

Noting that jhnikj2 O.log n/, we obtain h.an/ 2 O.log n/.

At this point, we are ready to prove Theorem7.1.

P₁ n *Proof of Theorem* 7.1*.* Let f.z/ DnD0anz 2 QJzK be a k-Mahler function.

(a))(b)Suppose h.an/ 2 o.log² n/. By Proposition7.8all roots of the k-Mahler
denominator of f.z/ are contained in ¹0º[ Uk.

(b))(c)Suppose that all roots of the k-Mahler denominator are contained in
¹0º[ Uk. Then f.z/ is k-regular by Proposition7.9.

(c))(d)Suppose f.z/ is k-regular. Then h.an/ 2 O.log n/ by Lemma7.10.
(d))(a)Clearly h.an/ 2 O.log n/ implies h.an/ 2 o.log² n/.
## 8. Third gap: word-convolution products of automatic sequences

P₁ n In this section, we characterize Mahler functions f.z/ DnD0anz 2 QJzK with h.an/ 2 o.log n/. The arguments are similar to the ones used in [15,18]. As before, we actually prove a more extensive characterization involving a structural property. Before stating the main result of this section, we first recall the definition of the word- convolution product following [18].

**Definition 8.1.** Given two sequences of complex numbers.a.n//n 0and.b.n//n 0, their *word-convolution product* is the sequence a?wb defined by

X s a?wb.n/ D a.Œi₁ ijk/b.Œij C1isk/; j D0

where hnikD i₁ is2 † k.

We also need the notion of tame semigroup of matrices.

**Definition 8.2.** Let d be a positive integer. A semigroup K d d of matrices is *tame* if all eigenvalues of all matrices A 2 are contained in ¹0º[ U.

We are now ready to state the main result of this section. We already know that a k- Mahler function with h.an/ 2 O.log n/ is k-regular. The sequence.an/n 0of coefficients therefore has a minimal linear representation.u;;v/ by Theorem3.5. P₁ n **Theorem 8.3.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function. The following* *statements are equivalent.*

(a) h.an/ 2 o.log n/*.*
(b) *For every minimal linear representation*.u;;v/ *of*.an/n 0*, the matrix semigroup* .† k / *is tame.*
(c) *The sequence*.an/n 0*is a* Q*-linear combination of word-convolution products of* k*-automatic sequences.*
(d) h.an/ 2 O.log log n/*.* Our first goal is to use the additional restriction h.an/ 2 o.log n/ to obtain a restriction on the possible eigenvalues of the matrices .w/. The following lemma is similar to [15, Lemma 2.3].

**Lemma 8.4.** *Let*.an/n 0*be a* k*-regular sequence in* Q*, with a minimal linear represen-* *tation*.u;;v/*. Suppose* h.an/ 2 o.log n/*. Then the finitely generated matrix semigroup* .† k / *is tame.*

*Proof.* By definition of the linear representation, we have aŒw k D u.w/v for all w 2 † k. Since Œwk2 O.k jwj / for all w 2 † k, our assumption on the sequence translates into

h.u.w/v/ 2 o.jwj/. Write d for the dimension of .u;;v/. If d D <u>0,</u> the claim is trivially true. Let d > 0. Suppose there exist a word w 2 †
k and 2 Q X¹0º not a root of unity such d 1 that is an eigenvalue of .w/. Then there exists a non-zero vector v₀ 2 Q with .w/v₀ D v₀. By minimality of the linear representation, there exist w₁;:::;wd2 † k d 1 such that .w₁/v;:::;.wd/v form a basis of Q. Let ˛1;:::;˛d2 Q be such that v₀ D ˛1.w₁/v CC ˛d.wd/v. Again by minimality, the set ¹u.w⁰/ W w⁰ 2 † k º 1 d 0 0 spans Q. Therefore there exists w 2 † k such that u.w /v₀ ¤ 0. Now X d ˛iu.w⁰w n wi/v D u.w⁰/.w n /v₀ D n

u.w⁰/v₀ ¤ 0:
i D1 Since is not a root of unity, there exists an absolute value jj on Q with j j > 1. We conclude that there exists an i 2¹1;::: dº with

0 n n<u>ju.w⁰/v₀j</u> j˛iu.w w wi/vjj j d for infinitely many n 0. Hence there exists c⁰ 2 R>0such that, for these n 0,

h.u.w⁰w n wi/v/ log ju.w⁰w
n wi/vj nc⁰:

## This is a contradiction.

Tame semigroups afford a particular block diagonal decomposition. d d **Lemma 8.5.** *Let* Q *be a finitely generated tame semigroup. Then there exist* d idi d₁;:::;dr2 Z0*with*d <u>D</u>d₁ CC dr*, finite semigroups*i2 Q *for* i 2¹1;:::;rº*,* *and a matrix* T 2 GLd.Q/ *such that* 0 d d d d d d 1 1 2 1 3 1 r 1Q Q ::: Q Bd 2d3d2dr C B 0 2Q ::: Q C B C 1B d3drC T T B 0 03::: Q C : B C B :: :: :: : : :: C @ : : : : : A 0 0 0 :::r d d *Proof.* If spans Q, then .† k / is finite [18, Lemma 4] and we are done. Other- wise, we iterate [18, Lemma 5] to get a block-upper-triangular decomposition with finite semigroup diagonals.

The arguments in the following proof are similar to [15, Theorem 2.6].

P₁ n *Proof of Theorem* 8.3*.* Let f.z/ DnD0anz 2 QJzK be k-Mahler.

(a))(b)Suppose h.an/ 2 o.log n/. Then .an/n 0is k-regular by Theorem7.1.
Lemma8.4implies that.† k / is tame.

(b))(d)Let .u;;v/ be a minimal linear representation of the k-regular sequence
.an/n 0. Suppose .† k / is tame. We have to show h.an/ 2 O.log log n/. For this, it suffices to show h.u.w/v/ 2 O.log jwj/ for non-empty words w 2 † k. We can apply Lemma8.5. Thus, there exists a finite semigroup of block-diagonal matrices such that, after a change of basis, for every w 2 † k the matrix .w/ is of the form D C N with D 2 and N strictly upper triangular. We may assume that contains the identity matrix. Since †kis finite, there exists a finite set N of strictly upper triangular matrices such that .†k/ CN. Let w D a₁ al2 † k with a₁;:::;al2 †k, and let.ai/DDiC Niwith Di2 and Ni2 N. For J ¹1;:::;lº with J D¹j₁ < <jrº define

## bJD uD₁ Dj11Nj1Dj1C1Dj21Nj2Dj2C1Djr1NjrDjrC1Dlv:

Then X

u.w/v D u.a₁ al/v D u.D₁ C N₁/.DlC Nl/v D bJ:
J ¹1;:::;lº

Any product that includes d or more of the Ni’s is 0, and hence bJD 0 whenever #J d. Thus, the previous sum reduces to X

u.w/v D bJ: J ¹1;:::;lº
#J<d

This sum has at most d l 1 CC 0 l Cl d 1 non-zero terms for some constant C 2 R>1. As is a semigroup, each product DjiC1Dji C11is again contained in the finite set. Hence ® ¯ d d 1 # bJW J ¹1;:::;lº d # #N < 1:

Let K be the number field generated by the finitely many coordinates of u, v, and .a/ for a 2 †k. Then bJ2 K for each J ¹1;:::;lº. Since there are only finitely many of these elements, for every place v of K there exists a constant cv2 R>0such that jbJjvcvfor all J ¹1;:::;lº, and we can take cvD 1 for all but finitely many places. For m 2 Z0, let ² m if v is archimedean, " v .m/ D 1 if v is non-archimedean. Q ŒKWQ d 1 Notev2MK"v.m/ m. With this definition ju.w/vjv"v.Cl /cvand Y Y

h.u.w/v/ D log max ¹1; ju.w/vjvº log max ¹1;"v.Cl
d 1 /cvº v2MK v2MK Y log .Cl d 1 / ŒKWQ C log max ¹1;cvº 2 O.log l/: v2MK

Since l Djwj this proves the claim.

(d))(a)Clearly h.an/ 2 O.log log n/ implies h.an/ 2 o.log n/. Finally, the equivalence(b),(c)is precisely the equivalence proved by Bell, Coons,
and Hare [18, Theorem 13 (i),(ii)] (which does not require the sequences to be Z-valued).

## 9. Fourth gap: characterization of automatic Mahler functions

P₁ n In this section, we characterize Mahler functions f.z/ DnD0anz 2 QJzK with h.an/ 2 o.log log n/, extending [17, Theorem 1.1]. P₁ n **Theorem 9.1.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function. The following* *statements are equivalent.*

(a) h.an/ 2 o.log log n/*.*
(b) *For every minimal linear representation of*.an/n 0*, the matrix semigroup*.†
k / *is* *finite.*

(c) *The power series* f.z/ *is* k*-automatic.*
(d) h.an/ 2 O.1/*. Equivalently, the set* ¹anW n 0º *is finite.* The following lemma closely follows [17, Lemma 2.1] **Lemma 9.2.** *Let*.an/n 0*be a* k*-regular sequence in* Q *with a minimal linear represen-* *tation*.u;;v/*. If* h.an/ 2 o.log log n/*, then the semigroup*.†
k / *is finite.*

*Proof.* Again aŒw k D u.w/v for all w 2 † k. By our assumption

h.u.w/v/ 2 o.log jwj/:
Now suppose to the contrary that .† k / is infinite. A theorem of McNaughton and Zalcstein [36] gives a positive answer to the strong Burnside problem for semigroups of matrices over a field. Since .† k / is a finitely generated semigroup of matrices, but not finite, this theorem implies that there exists w 2 † k such that .w m / ¤ .w n / for all m;n 2 Z0with m ¤ n. Fix such a word w. Set A WD.w/. By Lemma8.4every eigenvalue of A is either 0 or a root of unity. Our choice of w ensures that there exists at least one non-zero eigenvalue with a non-trivial d d 1 Jordan block. Let B 2 Q be an invertible matrix such that B AB is in Jordan normal form. Without restriction we may assume 0 1 1 0 ::: 0 B0 ::: 0C B C 1B ::: 0C : C B AB D B0 0 B : : : : : C @ :: :: :: : : :: A 0 0 ::: :::

The.1;2/ entry of B 1 A n B is n n 1. Hence h.e₁ T B 1 A n Be₂/ D h.n n 1 / log n.

Using the minimality of the linear representation, we can write e₁ T B 1 D PdPd 0 0 i D1 iu.wi/ and Be₂ Di D1 i.wi/v with suitablei;i2 Q and wi;wi2 †k. It follows that X d hi ju.wiw n wj0/v log n: i;j D1

Hence there exist i;j 2¹1;:::;dº and c 2 R>0such that

h.u.wiw n wj0/v/>c log n for infinitely many n.
This contradicts h.u.wiw n w j0 /v/ 2 o.log n/. P₁ n *Proof of Theorem* 9.1*.* Let f.z/ DnD0anz 2 QJzK be a k-Mahler function.

(a))(b)Let h.an/ 2 o.log log n/. Then.an/n 0is k-regular by Theorem7.1, with a
minimal linear representation.u;;v/. By Lemma9.2the semigroup.† k / is finite.

(b))(c)Let .u;;v/ be a minimal linear representation of the regular sequence
.an/n 0. Suppose .† k / is finite. Then .an/n 0takes only finitely many values, and k-regular sequences taking finitely many values are automatic ([8, Theorem 16.1.5] or [19, Proposition 5.3.3]).

(c))(d)Let .an/n 0be k-automatic. Then the sequence only takes finitely many
values by definition.

(d))(a)Clearly, if ¹anW n 0º is finite, then h.an/ 2 o.log log n/.
## 10. Comments on Becker’s conjecture

Every k-regular power series is k-Mahler, and as a partial converse Becker showed that a k-Becker power series is k-regular. He also conjectured a full description of k-regular power series in terms of k-Becker power series. This conjecture was recently proven by Bell, Chyzak, Coons, and Dumas [16]. The proof in [16] is stated for K D C, but the same arguments apply equally well to arbitrary fields of characteristic 0.

**Theorem 10.1** ([16, Theorem 1]). *Let* K *be a field of characteristic* 0*. If* f.z/ 2 KJzK *is* k*-regular, then there exist* q.z/ 2 KŒz *with* q.0/ D 1 *such that* 1=q.z/ *is* k*-regular and a* *non-negative integer such* f.z/=z q.z/ *is a* k*-Becker Laurent series.*

By a k*-Becker Laurent series*, we of course mean a Laurent series satisfying a func- tional equation as in Definition3.6. We stress that it is not always possible to obtain a k-Becker power series of the form f.z/r.z/ with r.z/ a rational function [16, Theo- rem 14]. The proof of Bell, Chyzak, Coons, and Dumas breaks down into two steps:

(I)First they show that a k-regular f.z/ 2 KJzK satisfies a k-Mahler equation
k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0;

where all roots of p₀.z/ belong to ¹0º[ Uk. Equivalently, the k-denominator d.z/ of f.z/ has all its roots in ¹0º[ Uk. (II)They show that any such series has the required decomposition. We now give alternative arguments for both of these steps using our results. In par- ticular, for K D Q, step I is immediate from Theorem7.1and our argument for step II is somewhat shorter. We also recover [16, Proposition 2 and Corollary 3] (Corollary 3 follows as in the proof of Proposition7.9).

*10.1. Step (I)* For K D Q, Theorem7.1immediately establishes Step (I). We now show how to extend the relevant part of Theorem7.1to arbitrary fields of characteristic 0.
P₁ n Let K be a field of characteristic 0 and let f.z/ DnD0anz 2 KJzK be k-regular. Let d.z/ denote the Mahler denominator of f.z/ over K. We also know that the k-kernel of f.z/ generates a finite-dimensional K-vector space. In particular, there is some fixed M >0 such that for every j 2¹0;1;:::;k M 1º, we have

k e1 X X akMnCjD cj;i;eakenCifor n 0. e<M i D0 k ks For some s 0, the power series f.z/;f.z /;:::;f.z / satisfy a Mahler system of the form (3.2) with some invertible matrix A.z/ with entries in K.z/. Let R be a finitely generated Z-algebra that contains:

(1) a₀;:::;akM1;
(2)the roots of d.z/ and the reciprocals of non-zero roots of d.z/;
(3)the structure constants ci;j;e.
(4)the non-zero coefficients and their inverses of each polynomial appearing in either the numerator or denominator of an entry of A.z/. Then by construction, f.z/ 2 RJzK. If p is a prime ideal of R and g.z/ 2 RJzK, then we let gjp.z/ denote the power series in R=pJzK obtained by reducing the coefficients of g.z/ modulo p. Then by construction, fjp.z/ is a regular power series in.Rp=pp/JzK. **Lemma 10.2.** *Let* 2 R *be a non-zero root of* d.z/*. Then is a root of unity.* *Proof.* Suppose that is not a root of unity. Then, since the coefficients of A.z/ have only
k n finitely many poles, there is some n such that is a regular point with respect to this Mahler system. We now take a k-Mahler equation

X L i q₀.z/f.z/ D qi.z/f.z k /; q₀.z/;q₁.z/;:::;qL.z/ 2 KŒz; (10.1) i D1

with q₀.z/ ¤ 0 and L minimal. Iterating (10.1) we find an equation

LC X n 1 k i r₀.z/f.z/ D ri.z/f.z /; (10.2) i Dn

where we may assume that the polynomials r₀.z/;rn.z/;:::;rLCnC1.z/ 2 KŒz are coprime. The Mahler denominator d.z/ divides r₀.z/ and so r₀./ D 0. By coprimal- ity of the coefficients, in particular there is some i₀ such that ri0./ ¤ 0. Now we adjoin the coefficients of r₀.z/ and rn.z/;:::;rnCL 1.z/ to R. By Noether normalization, there is a positive integer N and x₁;:::;xd2 R such that x₁;:::;xdare algebraically independent over Q and such that RŒ1=N is a finite integral extension of ZŒ1=NŒx₁;:::;xd. Let denote the set of prime ideals p of RŒ1=N with the property that p \ ZŒ1=NŒx₁;:::;xd D .x₁ b₁;:::;xdbd/ with b₁;:::;bd integers. By integrality, there is at least one such prime for each d -tuple .b₁;:::;bd/ of integers. Moreover, R=p is a finite extension of ZŒ1=N, generated by at most elements for some that is independent of p (indeed, we may take to be the cardinality of the set of generators of RŒ1=N as a ZŒ1=NŒx₁;:::;xd-module). Hence Rp=ppis a number field of degree at most for each p 2. Moreover, the intersection of the prime ideals in is .0/. For p 2, we letpD C p 2 R=p. Then we reduce (10.2) modulo p and plug in z Dpto obtain

LC X n 1 k i 0 D rijp.p/fjp.p/; (10.3) i Dn

where the left side follows from the fact that d.z/ divides r₀.z/. It is straightfor- k n ward to see thatp2 .R=p/pis a regular point of the reduced Mahler system for k kL 1 fjp.z/;fjp.z /;:::;fjp.z / for p in a Zariski dense subset T of. Moreover, there is a Zariski dense subset T 0 of T such that ri0jp.p/¤0 for p 2 T 0. We remark that there is a Zariski dense subset T 00 such thatpis not a root of unity. To see this, observe that if p 2 T 0 is such thatpis a root of unity, then Q.p/ is an extension of degree at most and hence there is some fixed M D M./ such that M pD 1. Since T 0 is Zariski dense, this gives that is a root of unity, which is a contradiction. Now for p 2 T 00, we havep2 KpWD .R=p/p. Then there is some place v on the number field Kpsuch that jpjv<1. Equation (10.3) combined with Theorem4.3yields

LC X n 1 k i 0 D rijp.z/fjp.z /: i Dn

00 PLCnn 1 k i By Zariski density of T, also 0 Di Dri.z/f.z / 2 RJzK \ KJzK, in contradiction to the minimality of L. The result follows.

By looking at the asymptotic behavior on the unit circle we may once again strengthen the previous lemma.

**Lemma 10.3.** *Let* 2 R *be a non-zero root of* d.z/*. Then* 2 Uk*.*

*Proof.* Let be a non-zero root of d.z/. By the previous lemma 2 U. Therefore it k j suffices to show ¤ for all j 1. k j Suppose to the contrary that D for some j 1. Since R is finitely generated, it embeds into C. Let jj denote the induced absolute value on R. We may now conclude as in the proof of Proposition7.8: from Proposition7.7we obtain log janj c log² n infinitely often. However, using the linear representation of a k-regular sequence, we easily obtain log janj2 O.log n/ as in Lemma7.10(or [9, Theorem 2.10]), a contradiction.

We thus have the following theorem, extending a part of Theorem7.1to fields of characteristic 0 and also generalizing [16, Proposition 2].

**Theorem 10.4.** *Let* K *be a field of characteristic* 0*, let* f.z/ 2 KJzK *be* k*-Mahler, and let*

d.z/ *be the Mahler denominator of* f.z/*. Then* f.z/ *is* k*-regular if and only if every non-* *zero root of* d.z/ (*in the algebraic closure* K) *is a root of unity with order not coprime* *to* k*.* *Proof.* If f.z/ is k-regular, the claim follows from the previous lemma. The converse direction follows exactly as in the proof of Proposition7.9.
*10.2. Step (II)* We now provide a somewhat shorter argument for the second step of [16]. First recall the following easy lemma. **Lemma 10.5.** *Let* K *be a field and let* f.z/ 2 KJzK *be a* k*-Mahler power series solution* *to the equation*
k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0: (10.4)

k j *If there exists a polynomial* q.z/ *such that* p₀.z/q.z/ *divides* q.z / *for all* j*,*1 j d*,* *then* f.z/=q.z/ 2 K..z// *is a* k*-Becker Laurent series.*

*Proof.* Set g.z/ WD f.z/=q.z/. Then (10.4) gives

k k kdkd p₀.z/q.z/g.z/ C p₁.z/q.z /g.z / CC pd.z/q.z /g.z / D 0: Pd k iki Thus, g.z/ Di D1ri.z/g.z /, where ri.z/ D pi.z/q.z /=.p₀.z/q.z// 2 KŒz.

*Proof of Becker’s conjecture* (*Theorem* 10.1)*.* Since f.z/ is k-regular, we know, by the first step, that f.z/ satisfies an equation of the form

k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0;

where all roots of p₀.z/ belong to ¹0º[ Uk. Thus, every non-zero root is a primitive `-root of unity for some ` not coprime to k. For such a natural number `, there exist a positive integer r and a non-negative integer s such that gcd.`;k j / D r for all j >s. Let

s be minimal with this property. Let A denote the set of non-zero roots of p₀.z/, and, for 2 A, set a./ WD `./=r./. Letn.z/ denote the nth cyclotomic polynomial. Then .z/.z k s / divides.z k sCj / for all j 1. In particular, .z /.z k s / `./ a./ a./ a./ k sCj dividesa./.z / for all j, 1 j m. Setting Ys

q.z/ WDa./.z
k /; 2A

and applying Lemma10.5, we find that f.z/=z q.z/ is a k-Becker Laurent series, where is the valuation of p₀.z/. Moreover, 1=q.z/ is a k-Becker power series for

1<u>q.z</u> k <u>/</u>k 1

q.z/ D q.z /
q.z/
and by construction q.z/ divides q.z k /. In particular, 1=q.z/ is k-regular.

## 11. Automatic Mahler power series over arbitrary fields

We first show how to extend our characterization of k-automatic Mahler functions to arbitrary ground fields of characteristic 0. P₁ n **Theorem 11.1.** *Let* K *be a field of characteristic* 0 *and let* f.z/ DnD0anz 2 KJzK *be a* k*-Mahler power series. Then*.an/n 0*is* k*-automatic if and only if* ¹anW n 0º *is* *finite.*

In order to prove Theorem11.1, we use a standard specialization argument.

**Lemma 11.2.** *Let* K *be a field of characteristic* 0 *containing* Q*, and let* u₁;:::;ud2 K*.* *Then there exists a ring homomorphism*'W QŒu₁;:::;ud!Q *leaving* Q *invariant.*

*Proof.* This is an easy consequence of the weak Nullstellensatz. A proof can be found in [25, Lemma 6.3.3]. P₁ n *Proof of Theorem* 11.1*.* Let f.z/ DnD0anz 2 KJzK be a k-Mahler power series with finite set of coefficients. Replacing K by its algebraic closure, we may assume Q K. Let p₀.z/;:::;pd.z/ 2 KŒz be such that k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0:

Let C be the finite set consisting of all coefficients of f.z/ and p₀.z/;:::;pd.z/. We apply Lemma11.2with the set ¹u₁;:::;udº consisting of all c 2 C, all c d with c;d 2 C, as well as the inverses of all these elements that are non-zero. Thus '.c/ ¤ 0 for c ¤ 0 and '.c/ ¤ '.d/ for c ¤ d. The resulting homomorphism extends to 'W QŒu₁;:::;umJzK ! QJzK, and k kd '.p₀/.z/'.f/.z/ C '.p₁/.z/'.f/.z / CC '.pd/.z/'.f/.z /D0

is a k-Mahler equation for'.f/.z/. Thus Theorem9.1implies that the sequence .'.an//n 0is k-automatic. Since 'W C ! Q is injective, the same is true for.an/n 0.

*11.1. The case of a base field of positive characteristic* Theorem11.1strongly depends on the characteristic of the field being 0. If K is a field of characteristic p > 0, we still have a similar result for p-Mahler power series (see Proposition11.3), but if k is coprime to p this is no longer true. Indeed, the series
Y 1 i

.1 z k / 1
2 KJzK i D0

is not k-automatic by [14, Proposition 1], despite being k-Mahler with coefficients taking only finitely many values (because they belong to the prime field). P₁ n **Proposition 11.3.** *Let* K *be a field of characteristic* p *and let* f.z/ DnD0anz 2 KJzK *be a* k*-Mahler power series where* k *is a power of* p*. Then the sequence*.an/n 0*is* k*-automatic if and only if* ¹anW n 0º *is finite.* P₁ n m *Proof.* Let f.z/ DnD0anz 2 KJzK be p-Mahler for some positive integer m. Let us assume that ¹anW n 0º is finite. Let us consider a non-trivial equation

pmpmd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0:

We let R denote the finitely generated Fp-algebra generated by the coefficients an, the inverses of all non-zero differences aiaj, and the coefficients of the polynomials pi.z/, as well as the inverses of their non-zero coefficients. Let M be some maximal ideal of R. Then R=M D Fqwith q a power of p, say ` P₁ n q D p. Let fjM.z/ WDnD0.anmod M/z denote the reduction of f.z/ modulo M. Then fjM.z/ is p m -Mahler and hence it is also p m` -Mahler by Lemma3.2. Thus, we deduce that fjM.z/ is algebraic over Fq.z/. By Christol’s theorem (see [8, Chapter 12]), the sequence .anmod M/n 0is p-automatic. But by definition of R, if ai6D ajthen aimod M 6D ajmod M. Thus the sequence.an/n 0is also p-automatic, and hence p m-automatic.

## 12. Decidability

A k-Mahler function can be uniquely specified by the finite data consisting of a k-Mahler equation it satisfies and sufficiently many initial coefficients of the power series. Therefore it is reasonable to ask whether, for a given k-Mahler function, it can be decided which of the five cases of Theorem1.1it falls into. However, we neither try to describe an efficient algorithm to perform this task, nor do we provide an upper bound for the complexity of the algorithm that could be extracted from what follows. P₁ n **Theorem 12.1.** *Let* f.z/ DnD0anz 2 QJzK *be a* k*-Mahler function* (*specified by a* k*-Mahler equation and sufficiently many initial coefficients*)*. Then it is decidable which* *of the five growth classes in Theorem* 1.1 *the function* f *falls into.*

P₁ n Let f.z/ DnD0anz <u>2</u> QJzK be k-Mahler. As Theorems6.1and7.1show, the minimal denominator d.z/ 2 QŒz of f.z/ plays a crucial role in determining the growth class that f.z/ falls into: the growth depends on whether d.z/ has roots outside ¹0º[ U, respectively outside ¹0º[ Uk. This raises the question whether there is an effective way of deciding which of the three cases occurs. Along similar lines, if f.z/ is k-regular, the question arises whether it is decidable into which of the three cases (k-regular, Q-linear combination of word-convolution products of k-automatic sequences, and k-automatic) the coefficients of f.z/ fall. In this section, we establish that all these properties are decidable. Suppose f.z/ is specified by a k-Mahler equation and sufficiently many initial coefficients to determine the solution uniquely. Then we can compute any finite num- ber of initial coefficients by recursion. By work of Adamczewski and Faverjon [6] it is possible to find a *minimal* (homogeneous) k-Mahler equation, that is, polynomials p₀.z/;p₁.z/;:::;pd.z/ 2 KŒz, where K is a number field,

k kd p₀.z/f.z/ C p₁.z/f.z / CC pd.z/f.z / D 0; (12.1)

where d is minimal and p₀.z/;:::;pd.z/ are coprime. By definition d.z/ divides p₀.z/. It is tempting to hope that, to determine the types of roots of d.z/, it suffices to consider those of p₀.z/. Unfortunately, this hope is thwarted by Example3.10. We can however still determine the types of roots of d.z/.

**Proposition 12.2.** *There exists an algorithm to determine whether the* k*-Mahler denom-* *inator* d.z/ *of a* k*-Mahler function* f.z/ *has a root outside* ¹0º[ U*.* *Moreover, if all roots of* d.z/ *are contained in* ¹0º[ U*, then we can find an explicit* k*-Mahler equation*

k n 0 kn0Cd 1 q₀.z/f.z/ D q₁.z/f.z / CC qd.z/f.z /

*with* n₀ 1*, with* q₀.z/;:::;qd.z/ 2 QŒz *and all roots of* q₀.z/ *contained in* ¹0º[ U*.*

*Proof.* Let us consider the minimal equation (12.1). By [6], this equation can be explicitly determined (this is a variation of [6, Algorithme 1.3]). We may assume that the number field K contains all coefficients and roots of p₀.z/;:::;pd.z/. Set

## WD¹ W p₀./pd./ D 0º

and ® ¯ D min min ¹j jvW p₀./pd./ D 0º : v2MK k n 0 Now, let n₀ be the minimal positive integer such that j jv< for all in and all places v such that j jv<1 (there are only a finite number of such places). The integer n₀ can be explicitly determined. By repeated substitution, we can explicitly determine an equation k n 0 kn0Cd 1 q₀.z/f.z/ D q₁.z/f.z / CC qd.z/f.z / (12.2)

for f.z/. Suppose first that q₀.z/ does *not* have a non-zero root that is not a root of unity. Then neither does d.z/, because d.z/ divides q₀.z/. Suppose now q₀.z/ has a non-zero root that is not a root of unity. By Kronecker’s theorem, there exists a place v such that 0 < j jv< 1. Arguing exactly as in the proof of Proposition6.4, we see that is a pole of f.z/. Thus f.z/ has a radius of convergence strictly less than 1 with respect to jjv. By Theorem6.1also d.z/ must have a non-zero root that is not a root of unity.

Assuming d.z/ does not have a root outside of ¹0º[ U, we now want to determine if it has a root in U X Uk.

**Lemma 12.3.** *Let* d 2 Z>0*, let* 2 C X¹0º *be such that* k D*, and let* A.z/ 2 Q.z/ d d *.* *Assume that* w.z/ 2 CJzK d *satisfies the equation*

w.z/ D A.z/w.z
k /:

*Assume also that the following properties hold.*

(i) *The coordinates of* A.z/ *have no poles at and no poles in* B.0;1/*.* (ii) *The coordinates of* w.z/ *are continuous in* B.0;1/*.* *Then there exists* c 2 R>0*such that*
kw.t/k < j1 tj c *for all* t 2 .0;1/:

*Proof.* Since the map Œ0;1 ! C d d, t 7! A.t/, is continuous, there exists c₀ 1 such that kA.t/k c₀ for all t 2 Œ0;1. Let " 2 .0;1/ and c₁ D max ¹kw.t/kW t 2 Œ0;"º. k n Let t 2 Œ0;1/, and let n 2 Z0be minimal such that t ". We can obtain an upper k nn bound on n as follows. The inequality t " is equivalent to k log t log ", which is equivalent to k n. log t/ log ". In turn, this is equivalent to n C logk. log t/ logk. log "/. So n Ddlogk. log "/ logk. log t/e:

Thus n c₂ logk. log t/ with c₂ D1C logk. log "/.

Now n c2logk. log t/ c2<u>1</u>c2<u>1</u> k k k k k; log t 1 t where we use log t t 1 for the last inequality. We have

k kn 1kn

w.t/ D A.t/A.t / A.t /w.t /;
and thus kw.t/k c₀ n c₁. Now

c₀ n c₁ D c₁k n logkc0 c₁k c 2logkc0.1 t/logkc0:

The constant may be absorbed by replacing the exponent by a bigger one.

**Proposition 12.4.** *Let* f.z/ 2 QJzK *be* k*-Mahler with* k*-Mahler denominator* d.z/*. Sup-* *pose all roots of* d.z/ *are contained in* ¹0º[ U*. There exists an algorithm to decide* *whether* d.z/ *has a root in* UXUk*.* *Moreover, if all roots of* d.z/ *are contained in* ¹0º[ Uk*, then we can find an explicit* k*-Mahler equation* k kd s₀.z/f.z/ D s₁.z/f.z / CC sd.z/f.z /

*with* s₀.z/;:::;sd.z/ 2 QŒz *and all roots of* s₀.z/ *contained in* ¹0º[ Uk*.* k kd *Proof.* Let d.z/f.z/ D p₁.z/f.z / CC pd.z/f.z / with p₁.z/;:::;pd.z/ 2 QŒz. Using the condition on d.z/ together with the fact that f.z/ converges in a neighborhood of <u>0</u>, this equation implies that f.z/ is analytic in Bjj.0;1/ for every absolute value jj on Q. k kd Now let q₀.z/f.z/ D q₁.z/f.z / CC qd.z/f.z / with q₀.z/;:::;qd.z/ 2 QŒz and q₀.z/qd.z/ ¤ 0 be an explicit k-Mahler equation for f.z/. Since d.z/ divides q₀.z/, we only have to check if any of the finitely many roots of q₀.z/ in U X Ukare roots of d.z/. Suppose is such a root of q₀.z/. Then there exists an (explicitly determinable) inte- k j 0 j0 ger j₀ 1 such that D. Let ` D k. Again using [6] we can find an `-Mahler equation for f.z/, say ` `e r₀.z/f.z/ D r₁.z/f.z / CC re.z/f.z / (12.3)

with r₀.z/;:::;re.z/ 2 QŒz coprime and r₀.z/re.z/ ¤ 0. If r₀./ ¤ 0, then d./ ¤ 0. Suppose now r₀./ D 0. We will show d<u>./</u> D 0. Fix any embedding Q ,! C, and thereby an archimedean absolute value jj on Q. Proposition7.7implies that there exist a;b;c 2 R>0, m₀;n₀ 2 Z0, and a sequence.tj/j 0! 1 in Œ0;1/ such that ˇX1ˇ ˇnˇa 2 mc ˇ anCn0.tj/ ˇ.1 tj/ exp.b log m/tjfor all j 0 and m m₀. nD0 P₁ n Define f₀.z/ DnD0anCn0z and mjDd1=.1 tj/e. Then

log jf₀.tj/j a log.1 tj/ C b log²d1=.1 tj/eCd1=.1 tj/ec log tj:

As in the proof of Lemma7.3we see that the right side is asymptotically equivalent to b log².1 tj/. Now, if we had d./ ¤ 0, then Lemma12.3would give log jf₀.tj/j c log.1 tj/ for some c 2 R>0, a contradiction. To explicitly find an equation with s₀.z/ as desired, note that for each 2UXUk that is a root of q₀.z/, we have found some k-Mahler equation, (12.3), for f.z/ with r₀./ ¤ 0. Taking the greatest common divisor of q₀.z/ and all these r₀.z/ as varies over the roots, we obtain the desired equation.

We have now shown that it is possible to decide algorithmically which of cases(1) P₁ n and(2)of Theorem1.1a given Mahler function f.z/ DnD0anz 2 QJzK falls into. Suppose now that f.z/ is k-regular. In this case, we wish to also decide whether f.z/ belongs to class(3),(4), or(5)of Theorem1.1.

*12.1. From* k*-Mahler equations to linear representations* We have represented an arbitrary k-Mahler function f.z/ by a k-Mahler equation and sufficiently many initial coefficients. If f.z/ is k-regular, it is more natural to represent the sequence of coefficients by a linear representation. We show that such a linear repre- sentation is computable from a k-Mahler equation satisfied by f.z/. Recall that rwith r 2 †kdenotes the Cartier operators (Definition6.3).
P₁ n **Lemma 12.5.** *Let* f₁.z/;:::;fd.z/ 2 QJzK *with* fi.z/ DnD0ai;nz*. Suppose that, for* *every* r 2 †k*and every* 1 i d*, there are explicitly known coefficients*r;1;:::;r;d *in* Q *such that* r.fi.z// Dr;1;if₁.z/ CCr;d;ifd.z/:

*Then we get an explicit linear representation for the* k*-regular sequence*.a1;n/n 0*.* d d *Proof.* Let W † k ! Q be defined by 0 1 r;1;1:::r;1;d B ::: ::: ::: C .r/ WD @ A and let **a**.n/ WD .a1;n;:::;ad;n/:

r;d;1:::r;d;d P₁ n Since r.fi.z// DnD0ai;knCrz, we obtain **a**.kn C r/ D **a**.n/.r/ for r 2 †k. d 1 Finally, let e₁ D .1;0;:::;0/T 2 Q. Then a1;Œw k D **a**.Œwk/e₁ D **a**.0/.w/e₁ for all words w 2 † k.

**Lemma 12.6.** *Let* p₁.z/;:::;pd.z/ 2 QŒz *with* e D max ¹deg p₁.z/;:::; deg pd.z/º*. If* P₁ n

f.z/ DnD0anz 2 QJzK *satisfies the* k*-Becker equation*
k kd

f.z/ D p₁.z/f.z / CC pd.z/f.z /;
*then a linear representation for the* k*-regular sequence*.an/n 0*is computable from* a₀ *and* p₁.z/;:::;pd.z/*.*

*Proof.* Following Becker [14, Theorem 2], we see that the Q-vector space V spanned by i kj ¹z f.z /W0 i e; 0 j dº is closed under all Cartier operators. Explicitly, if r 2 †k, 0 i e, and j 1, then i kji kj 1 r.z f.z // D r.z /f.z / 2 V;

since r.z i / D z .i r/=k if i r mod k and r.z i /D0 otherwise. If j D 0, then deg.r.z i pj.z/// 2e=k e, and thus

X d jX d j 1 r.z i

f.z// D rz
i pj.z/f.z k / D r.z i pj.z//f.z k / 2 V: j D1 j D1

Since r.z i pj.z// can be explicitly computed, we may apply Lemma12.5to find a linear i kj representation of .an/n 0. Since 0 f.0 / 2¹0;a₀º, the resulting linear representation only depends on p₁.z/;:::;pd.z/ and a₀.

It is rather non-trivial that the convolution product of k-regular sequences is again k-regular. The standard way to show this uses the module-theoretic characterization of k-regularity; see [8, Theorem 16.4.1] or [19, Proposition 5.2.7]. To see that a linear repre- sentation of the convolution product is computable from linear representations, we need to revisit this proof.

**Remark 12.7.** Using the growth-based characterization of k-regular sequences in Theo- rem6.1, it is easy to show that the convolution product of k-regular sequences is k-regular. However, since this characterization already makes use of this fact that convolution prod- ucts of k-regular sequences are k-regular (in Proposition7.9), this does not actually give a new, independent proof.

**Lemma 12.8.** *Let*.a.n//n 0*and*.b.n//n 0*be two* k*-regular sequences in* Q*, each being* *given by a linear representation. Then a linear representation of the convolution product* .a?b.n//n 0*is computable.* Pn Let us recall that by definition a?b.n/ Di D0a.i/b.n i/.

*Proof of Lemma* 12.8*.* For r 2 †k, let.r.a/.n//n 0be the sequence defined by r.a/.n/ WD a.kn C r/. The key step in the proof of Allouche and Shallit [8, Theorem

16.4.1] is the reduction (with r 2 †k)
X X r.a?b/.n/ D s.a/?r s.b/.n/ C s.a/?kCr s.b/.n 1/: 0 s r r<s k 1 (12.4) We will adapt this proof to the case where a and b are given by linear representations. Without restriction we can assume that the linear representations of a and b both have the same dimension d 0. After a change of basis, we may take the linear representation of a to be .**a**.0/;;e₁/, where **a**.0/ D<u>.a₁</u>.0/;:::;ad.0// with a₁.0/ D a.0/, where e₁ D T d d

.1;0;:::;0/, and where W †
k ! Q is a monoid homomorphism. Define **a**.n/ WD

**a**.0/.hnik/, where hnik2 †
k is the canonical base-k expansion of n. Then, in particular,

.a₁.kn C r/;:::;ad.kn C r// D .a₁.n/;:::;ad.n//.r/ for r 2 †k.

For b we have a linear representation.**b**.0/;;e₁/ with analogous definitions. We construct a linear representation for a?b of dimension 2d². For this, we index the first set of d² coordinates by .i;j/ in lexicographic order, and the second by .i⁰;j⁰/, where 1 i;j d. That is, the coordinates are indexed by .1;1/, .1;2/;:::;.d;d/,

.1 0 ;1 0 /, .1 0 ;2
0 /;:::;.d⁰;d⁰/. We use subscripts to indicate the corresponding entry of a matrix, e.g., .r/i;jis the entry in the ith row and j th column of .r/. For 1 i;j d and r, s 2 †k, we get X d X d r.ai/?s.bj/ D a`.r/`;i? bm.s/m;j `D1 mD1 X d

D.r/`;i.s/m;j.a`?bm/: `;mD1

## Using (12.4), we obtain

X X d r.ai?bj/.n/ D.s/`;i.r s/m;j.a`?bm/.n/ 0 s r `;mD1 X X d

C.s/`;i.k C r s/m;j.a`?bm/.n 1/ r<s k 1 `;mD1 X d X
D.s/`;i.r s/m;j.a`?bm/.n/ `;mD1 0 s r X d
X

C.s/`;i.k C r s/m;j.a`?bm/.n 1/: `;mD1 r<s k 1
Further, note that if r 1, then ai?bj.kn C r 1/ D r 1.ai?bj/.n/. For r D 0 we have ai?bj.kn 1/ D ai?bj.k.n 1/ C .k 1// D k 1.ai?bj/.n 1/. In this case, in (12.4), the second sum vanishes, and we again obtain ai?bj.kn 1/ as a linear combination of the a`?bm.n 1/, namely,

X d X k 1.ai?bj/.n 1/ D.s/`;i.k 1 s/m;j.a`?bm/.n 1/: `;m 0 s k 1

For two d d matrices A, B, the Kronecker product A ˝ B is the d² d² matrix defined by.A ˝ B/.i;j/;.`;m/D Ai;`Bj;m. For r 2 †kwith r ¤ 0, we define the 2d² 2d² matrix .r/ by the block structure P P 0 s r.s/ ˝.r s/0 s r.s/ ˝.r 1 s/ .r/ WD P P : r<s k 1.s/ ˝.k C r s/r<s k 1.s/ ˝.k C r 1 s/

Similarly !

.0/ ˝.0/ 0
.0/ WD Pk 1Pk 1:
sD1.s/ ˝.k s/sD0.s/ ˝.k 1 s/

Define for each n 0 the 2d² row vector **v**.n/ by **v**.n/.`;m/D a`?bm.n/ and **v**.n/.`0;m0/ D a`?bm.n 1/. Then

**v**.kn C r/ D **v**.n/.r/:
Now **v**.1;1/.n/ D a₁?b₁.n/ D a?b.n/. Thus, the triple .**v**.0/;;e.1;1//, where e.1;1/is the 2d² column vector with 1 in the coordinate .1;1/ and zeroes everywhere else, is a linear representation for a?b. P₁ n **Proposition 12.9.** *Let* f.z/ DnD0anz 2 QJzK *be* k*-regular, given by a* k*-Mahler* *equation, the minimal* n₀ 0 *with* an0¤ 0*, and the value* an0*. Then a linear representa-* *tion for the* k*-regular sequence*.an/n 0*is computable.*

*Proof.* From a linear representation of .an/n n0it is easy to find one for .an/n 0. We may therefore without restriction assume n₀ D 0. (An explicit k-Mahler equation for this power series can be found using [2, Lemma 6.1].) Using Propositions12.2and12.4, we can further find a k-Mahler equation

k kd p₀.z/f.z/ D p₁.z/f.z / CC pdf.z /;

with p₀.z/;::: pd.z/ 2 QŒz, with p₀.z/ and pd.z/ coprime, and with the property that all roots of p₀.z/ are contained in Uk. In particular, we may assume p₀.0/ D 1. Now Theorem3.8gives a decomposition

Y 1 i1

f.z/ D g.z/ p₀.z
k /; i D0

where g.z/ is k-Becker, and a k-Becker equation for g.z/ can be computed. Lemma12.6 yields a linear representation for the coefficient sequence of g.z/. Factoring p₀.z/ into 1 Q₁ k i1 1 linear factors of the form 1 z with 2 Uk, we recall thati D0.1 z / is k-regular. Indeed, by [2, Proposition 7.8], this infinite product factors as a polynomial and a k-Becker function (both computable). Using Lemma12.8we find a linear representation Q₁ k i1 1 fori D0.1 z /. Finally, Lemma12.8allows us to find a linear representation for f.z/ itself.

*12.2. Tame and finite semigroups* From a linear representation, a minimal linear representation is computable, and we may now assume that the k-regular sequence.an/n 0is given by such a minimal linear repre- sentation.u;;v/. To decide which of cases(3)–(5)of Theorem1.1the sequence belongs to, it now suffices to decide whether or not the finitely generated matrix semigroup.†
k / is finite, respectively, tame. For this, we first need the following two lemmas. d d **Lemma 12.10.** *Let* A₁;:::;At2 Q*. It is possible to decide whether or not the matri-* *ces* A₁;:::;At*have a proper non-zero common invariant subspace, and if so, to compute* *one.*

*Proof.* This can be done using exterior powers and Gröbner bases; see Arapura and Peter- son [13]. A model-theoretic approach is given by Pastuszak [39]. Both papers discuss the history of this problem.

**Lemma 12.11.** *Let* K *be a number field and* d 0*. For every* r 0*, there exists a* *computable* n D n.r;K/ *with the following property: if* K d d *is a* finite *semigroup* *generated by* r *matrices, then* # n*.*

*Proof.* By a result of Mandel and Simon [35, Theorem 1.2] there exists such a bound

n.r;K;g/, which however also depends on the maximal size g of a subgroup of. Over

a number field, Schur [43] proved that there exists an explicit bound on the size of a finite subgroup of GLd.K/, so we can bound g independently of. (See also the (largely expository) article [28] for this and later results.) d d **Proposition 12.12.** *Let* Q *be a finitely generated matrix semigroup, given by a* *finite set of generators. It is decidable whether or not is*

(1) *finite,*
(2) *tame.* *Proof.* Let A₁;:::;Albe the given set of generators for, and let K be the number field generated by all the coefficients of the matrices Ai. Then K
d d and it suffices to consider the problem over the field K.

(1) With the bound from Lemma12.11, one can decide whether or not is finite.
(2) This problem can be reduced to the finiteness problem using Lemma8.5. Indeed,
by iterated application of Lemma12.10, we may decompose K d 1 D V₁ ˚˚ Vswith each Vian-invariant subspace that contains no proper, non-zero-invariant subspace. Then Lemma8.5implies that is tame if and only if jViis finite for each 1 i s. This can be decided using (1).

*Acknowledgments.* Part of the research was conducted while Smertnig was visiting University of Waterloo; he would like to extend his thanks for their hospitality.

*Funding.* This project has received funding from the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation program under the Grant Agreement No 648132. Smertnig was supported by the Austrian Science Fund (FWF) project J4079-N32.

## References

[1]Adamczewski, B.: Mahler’s method. Doc. Math. (Extra Volume Mahler Selecta), 95–122 (2019) Zbl1451.11002 [2]Adamczewski, B., Bell, J. P.: A problem about Mahler functions. Ann. Scuola Norm. Sup. Pisa Cl. Sci. (5) **17**, 1301–1355 (2017) Zbl1432.11086MR3752528 [3]Adamczewski, B., Dreyfus, T., Hardouin, C.: Hypertranscendence and linear difference equa- tions. J. Amer. Math. Soc.**34**, 475–503 (2021) Zbl1479.39004MR4280865 [4]Adamczewski, B., Dreyfus, T., Hardouin, C., Wibmer, M.: Algebraic independence and linear difference equations. J. Eur. Math. Soc., to appear; arXiv:2010.09266 [5]Adamczewski, B., Faverjon, C.: Méthode de Mahler: relations linéaires, transcendance et applications aux nombres automatiques. Proc. London Math. Soc. (3) **115**, 55–90 (2017) Zbl1440.11132MR3669933 [6]Adamczewski, B., Faverjon, C.: Méthode de Mahler, transcendance et relations linéaires: aspects effectifs. J. Théor. Nombres Bordeaux **30**, 557–573 (2018) Zbl1441.11179 MR3891327 [7]Adamczewski, B., Faverjon, C.: Mahler’s method in several variables and finite automata. arXiv:2012.08283(2020) [8]Allouche, J.-P., Shallit, J.: Automatic Sequences: Theory, Applications, Generalizations. Cam- bridge Univ. Press, Cambridge (2003) Zbl1086.11015MR1997038

[9]Allouche, J.-P., Shallit, J.: The ring of k-regular sequences. Theoret. Computer Sci.**98**, 163– 197 (1992) Zbl0774.68072MR1166363 [10]Allouche, J.-P., Shallit, J.: The ring of k-regular sequences. II. Theoret. Computer Sci. **307**, 3–29 (2003) Zbl1058.68066MR2014728 [11]André, Y.: Séries Gevrey de type arithmétique. I. Théorèmes de pureté et de dualité. Ann. of Math. (2) **151**, 705–740 (2000) Zbl1037.11049 [12]André, Y.: Séries Gevrey de type arithmétique. II. Transcendance sans transcendance. Ann. of Math. (2) **151**, 741–756 (2000) Zbl1037.11050MR1765708 [13]Arapura, D., Peterson, C.: The common invariant subspace problem: an approach via Gröbner bases. Linear Algebra Appl.**384**, 1–7 (2004) Zbl1067.15002MR2055339 [14]Becker, P.-G.: k-regular power series and Mahler-type functional equations. J. Number Theory **49**, 269–286 (1994) Zbl0821.11013MR1307967 [15]Bell, J. P.: A gap result for the norms of semigroups of matrices. Linear Algebra Appl.**402**, 101–110 (2005) Zbl1074.15033MR2141076 [16]Bell, J. P., Chyzak, F., Coons, M., Dumas, P.: Becker’s conjecture on Mahler functions. Trans. Amer. Math. Soc.**372**, 3405–3423 (2019) Zbl1475.30006MR3988615 [17]Bell, J. P., Coons, M., Hare, K. G.: The minimal growth of a k-regular sequence. Bull. Austral. Math. Soc.**90**, 195–203 (2014) Zbl1348.11023 [18]Bell, J. P., Coons, M., Hare, K. G.: Growth degree classification for finitely generated semi- groups of integer matrices. Semigroup Forum **92**, 23–44 (2016) Zbl1356.20034 MR3448399 [19]Berstel, J., Reutenauer, C.: Noncommutative Rational Series with Applications. Encyclopedia Math. Appl. 137, Cambridge Univ. Press, Cambridge (2011) Zbl1250.68007MR2760561 [20]Bombieri, E., Gubler, W.: Heights in Diophantine Geometry. New Math. Monogr. 4, Cam- bridge Univ. Press, Cambridge (2006) Zbl1115.11034 [21]de Bruijn, N. G.: On Mahler’s partition problem. Nederl. Akad. Wetensch. Proc.**51**, 659–669 = Indag. Math.**10**, 210–220 (1948) Zbl0030.34502MR25502 [22]Cobham, A.: On the Hartmanis–Stearns problem for a class of tag machines. In: Conference Record of 1968 Ninth Annual Symposium on Switching and Automata Theory, Schenectady, NY, 51–60 (1968) [23]Dumas, P.: Récurrences mahlériennes, suites automatiques, études asymptotiques. INRIA, Rocquencourt (1993) MR1346304 [24]Dumas, P., Flajolet, P.: Asymptotique des récurrences mahlériennes: le cas cyclotomique.

J. Théor. Nombres Bordeaux **8**, 1–30 (1996) Zbl0869.11080MR1399944
[25]Evertse, J.-H., Gyory, K.: Unit Equations in Diophantine Number Theory. Cambridge Stud. ˝ Adv. Math. 146, Cambridge Univ. Press, Cambridge (2015) Zbl1339.11001MR3524535 [26]Fernandes, G.: Méthode de Mahler en caractéristique non nulle: un analogue du théorème de Ku. Nishioka. Ann. Inst. Fourier (Grenoble) **68**, 2553–2580 (2018) Zbl1436.11087 MR3897974 [27]Flajolet, P., Sedgewick, R.: Analytic Combinatorics. Cambridge Univ. Press, Cambridge (2009) Zbl1165.05001MR2483235 [28]Guralnick, R. M., Lorenz, M.: Orders of finite groups of matrices. In: Groups, Rings and Algebras, Contemp. Math. 420, Amer. Math. Soc., Providence, RI, 141–161 (2006) Zbl1203.20042MR2279238 [29]Krenn, D., Shallit, J.: Decidability and k-regular sequences. Theoret. Computer Sci. **907**, 34–44 (2022) Zbl07477123MR4383214 [30]Krull, W.: Parameterspezialisierung in Polynomringen. II. Das Grundpolynom. Arch. Math. (Basel) **1**, 129–137 (1948) Zbl0034.16801MR32587 [31]Mahler, K.: Arithmetische Eigenschaften der Lösungen einer Klasse von Funktionalgleichun- gen. Math. Ann.**101**, 342–366 (1929) Zbl55.0115.01

[32]Mahler, K.: Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktio- nen. Math. Z.**32**, 545–585 (1930) Zbl56.0186.01MR1545184 [33]Mahler, K.: Über das Verschwinden von Potenzreihen mehrerer Veränderlichen in speziellen Punktfolgen. Math. Ann.**103**, 573–587 (1930) Zbl56.0185.03MR1512638 [34]Mahler, K.: On a special functional equation. J. London Math. Soc.**15**, 115–123 (1940) Zbl66.0563.02MR2921 [35]Mandel, A., Simon, I.: On finite semigroups of matrices. Theoret. Computer Sci.**5**, 101–111 (1977/78) Zbl0368.20049MR473070 [36]McNaughton, R., Zalcstein, Y.: The Burnside problem for semigroups. J. Algebra **34**, 292–299 (1975) Zbl0302.20054MR374301 [37]Nishioka, K.: New approach in Mahler’s method. J. Reine Angew. Math.**407**, 202–219 (1990) Zbl0694.10035MR1048535 [38]Nishioka, K.: Mahler Functions and Transcendence. Lecture Notes in Math. 1631, Springer, Berlin (1996) Zbl0876.11034MR1439966 [39]Pastuszak, G.: The common invariant subspace problem and Tarski’s theorem. Electron. J. Linear Algebra **32**, 343–356 (2017) Zbl1375.15017MR3722552 [40]Philippon, P.: Critères pour l’indépendance algébrique. Inst. Hautes Études Sci. Publ. Math. **64**, 5–52 (1986) Zbl0615.10044MR876159 [41]Philippon, P.: Critères pour l’indépendance algébrique dans les anneaux diophantiens. C. R. Acad. Sci. Paris Sér. I Math.**315**, 511–515 (1992) Zbl0781.13011MR1181282 [42]Philippon, P.: Groupes de Galois et nombres automatiques. J. London Math. Soc. (2) **92**, 596– 614 (2015) Zbl1391.11087MR3431652 [43]Schur, I.: Über eine Klasse von endlichen Gruppen linearer Substitutionen. Sitzungsber. Königl. Preuss. Akad. Wiss. Berlin **1905**, 77–91 JFM36.0194.02 [44]Siegel, C. L.: Über einige Anwendungen diophantischer Approximationen. Abh. Preuss. Akad. Wiss. Phys.-Math. Kl.**1929**, no. 1, 70 pp. JFM56.0180.05 [45]Waldschmidt, M.: Diophantine Approximation on Linear Algebraic Groups. Grundlehren Math. Wiss. 326, Springer, Berlin (2000) Zbl0944.11024MR1756786
